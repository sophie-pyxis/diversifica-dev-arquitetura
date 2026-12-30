# ideia
## An ontology is a small theory, and the questions are its test
The lesson treated the ontology as a list of allowed relationships. That is a good start. What remains is to say precisely what such a list claims, because that is where the surprises of the next parts come from.

A formal ontology has a **vocabulary** and a set of **axioms**. The vocabulary holds names of types (Person, Workshop, Room) and of relationships (runs, takes_place_in). An axiom is a sentence that holds in every case: "whoever runs something is a person", "nothing is both a person and a room". The facts about Nara and Room 2 live somewhere else.

::: definicao Ontology, facts and certain answer
Let $T$ be the set of axioms and $A$ the set of facts. A **world** is a complete description: for each thing and each pair of things, it says which types and relationships they belong to. A world is a **model** of $T \cup A$ when no sentence of $T$ or of $A$ is false in it.

A sentence $q$ is a **consequence** of $T \cup A$, written $T \cup A \models q$, when $q$ is true in **every** model. For a question with a gap, $q(x)$, the **certain answer** is the set of names $a$ such that $T \cup A \models q(a)$.
:::

The word that decides everything is "every". An answer is certain only if no situation compatible with what you wrote contradicts it. When some models say yes and others say no, the honest answer is "there is no way of knowing".

The definition also separates two things that the short code put together. Checking whether the relationship exists in `model` tests the **vocabulary**: are there words for asking the question? Checking whether $T \cup A \models q(a)$ tests the **theory with the data**: is there an answer? The first condition is necessary. It is not sufficient, as we shall see in "Break it on purpose".

## Three definitions, three consequences for whoever designs
The field has no single definition. The three below disagree on something that changes the work.

| Who | What an ontology is | What that asks of you |
|---|---|---|
| Gruber | an explicit specification of a conceptualisation | write down what the group assumes, with the least commitment that will do |
| Guarino | a logical theory that accounts for the intended meaning of a vocabulary | approximate, with axioms, what people mean |
| Grüninger and Fox | a formal description of things, properties, relationships and constraints, judged by the questions it answers | start with the questions and finish by proving that they are answered |

Gruber treats the ontology as a designed object, with criteria that compete with one another. One of them is minimal commitment: claim as little as possible about the world, enough for the parties to exchange knowledge. He also warns that adopting a common ontology guarantees consistency between the parties, and not that anyone can answer everything [@gruber1995, p. 2 and 3 of the report].

Guarino finds Gruber's definition incomplete. A relationship, he says, is not the list of pairs that hold today; it is the rule that says which pairs would hold in each possible situation. The ontology reaches that only indirectly. Its axioms let a set of worlds through, and the best one can do is bring that set close to the one the group had in mind [@guarino1998, p. 3 and 4].

```svg alt="Three regions, one inside the other: every imaginable world, those the axioms allow and, smallest, those the group meant. A red dot sits between the last two: a room that runs a workshop" legenda="The red dot is allowed and was not wanted. Each new axiom tightens the blue region; the green one exists only in the minds of those who agreed the meaning."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="10" y="10" width="380" height="242" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><ellipse cx="200" cy="146" rx="172" ry="92" fill="#1e3a5f" stroke="#6aaeff" stroke-width="3"/><ellipse cx="238" cy="160" rx="100" ry="48" fill="#123a2e" stroke="#34d399" stroke-width="3"/><g font-size="16" text-anchor="middle"><text x="200" y="36" fill="#a9b7c6">every world you can imagine</text><text x="200" y="94" fill="#6aaeff" font-weight="700">what the axioms allow</text><text x="238" y="156" fill="#34d399" font-weight="700">what the group</text><text x="238" y="178" fill="#34d399" font-weight="700">meant</text></g><g><circle cx="78" cy="146" r="8" fill="#fb8b8b"/><path d="M78 154V206" stroke="#fb8b8b" stroke-width="2"/><rect x="24" y="206" width="136" height="28" rx="6" fill="#0f1419" stroke="#fb8b8b"/><text x="92" y="225" font-size="15" text-anchor="middle" fill="#fb8b8b">room runs it</text></g></svg>
```

The drawing explains a common failure in integration. Two systems use the same words and even compatible axioms, and still mean different things: the allowed sets overlap and the intended ones do not [@guarino1998, p. 7]. No automatic test between the two files shows that. What shows it is a concrete question, answered by both teams, with the same case in hand.

### Where the three disagree in practice
For Gruber, too many axioms get in the way, since each one drives away a possible user. For Guarino, too few axioms get in the way, since they let absurd worlds through. Both are right under different conditions, and Guarino himself offers the way out: a detailed **reference** ontology, consulted to settle doubts about meaning; and another, **light**, used by systems day to day among people who already agree on the meaning [@guarino1998, p. 6]. The competency questions tell you which of the two you need.

## The questions were born in a simulated company
The method came from the TOVE project, at the University of Toronto, which modelled companies: activities, resources, costs, authority. In 1995, Michael Grüninger and Mark Fox described the procedure in six steps [@gruninger1995, p. 2 and 3]:

1. scenarios that motivate the ontology, told as real problems;
2. informal competency questions, in ordinary language;
3. vocabulary in logic;
4. the same questions, now written with that vocabulary;
5. axioms, added until the questions have an answer;
6. theorems that say under which conditions the answers are complete.

Two details tend to be lost when the method is summarised.

**Every part needs a question.** For each object, attribute, relationship or axiom proposed, there must first be a question that requires it [@gruninger1995, p. 3]. That is the rule that removed the colour of the room in this lesson's challenge.

**Lookup questions alone are not enough.** The authors write that an ontology in which every question is a direct lookup is not well designed. The questions should form layers, in which the upper ones use the answers of the lower ones [@gruninger1995, p. 3]. "Who runs the workshop?" is a lower one. "Who can stand in for Nara on Thursday, in a room with a ramp?" is an upper one.

Recent papers date the first mention to 1996, in an article by Uschold and Grüninger [@keet2024, p. 2; @lippolis2025, p. 3]. The text of April 1995 already has the name, the procedure and examples. A year's difference matters little. The lesson is larger: it pays to open the source, because the advice about layers is there and is rarely repeated.

## Not every question serves the same purpose
Keet and Khan separate questions by the work they do [@keet2024, p. 5 to 10]. The arts centre examples are this lesson's.

| Type | What it is for | Example in the arts centre | Who answers |
|---|---|---|---|
| Scoping | saying what the ontology is about | "Which workshops exist?" | there may be no answer yet |
| Validating | testing the content | "Which workshops take place in a room with a ramp?" | the ontology with the data |
| Foundational | fitting a type into general categories | "Does a workshop unfold in time, like an event?" | whoever models |
| Relationship | deciding how a relationship behaves | "If A stands in for B, does B stand in for A?" | whoever models |
| Property of the type | knowing whether the type is permanent | "Is every instructor an instructor for life?" | whoever models |

The distinction settles a frequent quarrel. A scoping question may be vague, since it is there for conversation. A validating question has to fit the chosen language and have an answer; if it does not fit, it will never be tested, and keeping it on the list of tests only misleads [@keet2024, p. 6 and 7].

There is also what looks like a competency question and is not one. "Can a room run a workshop?" checks a constraint. Keet and Khan place it among the queries that verify rules [@keet2024, p. 14]. It deserves a test, but on another list: that of the validation rules, which we shall see further on.

::: debate Is a question a lookup or a request for explanation?
In the commonest practice, the question becomes a query: you look for a pattern and return a list. According to Keet and Khan, Guizzardi and Guarino dispute that use. For them, the value of the question lies in asking for an explanation, and treating it as a search wastes that [@keet2024, p. 3].

The thesis behind this is that a diagram does not explain itself. The two authors propose revealing what, in the world, makes each drawn relationship true [@guizzardi2023, p. 1 and 8]. In "Nara runs Guitar", what makes the sentence true? A contract? A term? Having taught the first class? If it is a contract, perhaps a `Contract` type is missing, with a start and an end.

The two readings live together well at different moments. Explanation helps to **discover** the model. The query helps to **test** it every night. This division is the lesson's, not the authors'.
:::

## Five neighbours an ontology is confused with
| Neighbour | What it says | What it lacks to be an ontology |
|---|---|---|
| Glossary | what each word means, in prose | relationships and rules that a machine can check |
| Taxonomy | what is a subtype of what | relationships beyond "is a" |
| Database schema | which data fit in each column | meaning that does not depend on that storage |
| Knowledge graph | who is linked to whom | what the types and verbs mean in general |
| Metrics layer | how a number is calculated | what the counted things are |

The border with the glossary is that of the lesson [aula:linguagem]: there the language is agreed in conversation, here it gains a form that can be checked. The graph with facts, dates and paths is the subject of the next lesson, [aula:grafoconhecimento]. The single definition of a number is in [aula:semantica].

With the database schema the difference is subtler and matters more. The introduction to OWL 2, the W3C's ontology language, warns that it is not a database framework. A fact missing from a database is usually treated as false. In OWL, it is left open [@owlintro, section 2]. The next prediction tests that difference.

# imagine
## The floor plan gets the order right and hides who lives in the house
The comparison with the refurbishment gets two things right. The questions come before the furniture. And the plan is not the house: the same plan serves several houses, as the same ontology serves several sets of data.

It misleads on three points.

**The whole family is in the living room.** The architect listens to those who are going to live there. In a company, whoever will ask the hard question two years from now has not been hired yet. We shall see that two specialists, reading the same request, write lists of questions with almost no repetition between them.

**The plan forbids; the axiom does not always.** A wall prevents passage. An ontology axiom may do the opposite of what you expect: instead of stopping a strange record, it draws conclusions from it. The part "Line by line" shows that happening.

**A gap in the plan is visible.** Looking at the paper, you notice that there is no bathroom. In an ontology, absence has no shape. It appears when someone asks the question that nobody wrote down.

# preveja
## Between yes and no there is a third answer
We know one thing: Room 1 has a ramp. Nothing has been noted about Room 2. Does it have a ramp?

The experiment builds every world compatible with what we know, using two rooms and two facilities. It then asks the question in each one. Predict the three answers for Room 2: with no rule at all; with the rule "there is at most one ramp"; and with the notice "the list is complete".

::: experimento Asking in every possible world
```python rodar
from itertools import combinations

known = {("Room 1", "Ramp")}
possible = [(s, r) for s in ("Room 1", "Room 2") for r in ("Ramp", "Piano")]


def worlds(rule):
    free = [f for f in possible if f not in known]
    for n in range(len(free) + 1):
        for extra in combinations(free, n):
            world = known | set(extra)
            if rule(world):
                yield world


def answer(fact, rule):
    seen = {fact in m for m in worlds(rule)}
    if seen == {True}:
        return "yes"
    return "no" if seen == {False} else "unknown"


anything = lambda m: True
one_ramp = lambda m: sum(r == "Ramp" for _, r in m) <= 1
closed = lambda m: m == known

for name, rule in [
    ("no rule", anything),
    ("at most one ramp", one_ramp),
    ("complete list", closed),
]:
    n = len(list(worlds(rule)))
    print(f"{name}: possible worlds = {n}")
    for room in ("Room 1", "Room 2"):
        print("  ", room, "->", answer((room, "Ramp"), rule))
```
:::

With no rule, there are 8 worlds: three open facts, each present or absent, give $2^3$. In four of them Room 2 has a ramp. The answer is "unknown", and no cleverer program would change that, since the information is not there.

With the rule, the worlds with two ramps disappear. The "no" becomes a **deduction**, guaranteed in every world that remains. With the complete list, one world is left, and the "no" comes from a **promise** by whoever supplied the data.

The two readings have names. In the **open world**, what has not been said is open. In the **closed world**, what has not been said is false. Most databases work in the second; OWL, in the first [@owlintro, section 2; @krotzsch2012, p. 10].

The short code in this lesson uses the closed world without saying so. `relationship in model` returns false when the relationship is not in the list. For the vocabulary, that is correct: the list of relationships is yours, and you know that it is complete. For the facts about rooms, it almost never is. "There is no record of a ramp" and "there is no ramp" lead a person who uses a wheelchair to different decisions.

The choice is not between right and wrong. It follows from one question: does whoever supplied the list guarantee that it is complete? If so, close it. If not, show "no record". The missing value in SQL, from the lesson [aula:null], is a close relative of this third answer.

## What is known about who gets modelling wrong
Prediction errors in this subject have been observed, although in small studies.

**The open world deceives even those who study logic.** Krötzsch, Simančík and Horrocks give an example: the ontology mentions one child of Julia's, and that does not stop her from having three. They attribute a significant number of modelling errors to mistakes of this kind [@krotzsch2012, p. 12]. It is the authors' experience, not a measurement.

**Different types seem to be separate without anyone saying so.** Without a disjointness axiom, nothing prevents something from being a person and a room. The same goes for names: OWL does not assume that two names are two things [@owlintro, sections 4.3 and 4.7]. In a dissertation at the Technical University of Vienna, the commonest beginners' errors were of readability, of disjointness between types, of undeclared inverse relationships and of confusion between logical "and" and "or" [@orsa2023, abstract].

**Experience helps less than you would expect.** Keet, Suárez-Figueroa and Poveda-Villalón ran an automatic detector over 406 ontologies: 23 by students, 21 well known and mature, and 362 submitted by users. The differences between the groups were small. The commonest warnings were missing descriptions, missing domain and range, and problems with inverses [@keet2013, p. 1 and 2]. A warning is not a confirmed error, and the sample came from a single course and from people who already used the tool.

**Perceived difficulty is a useful signal.** In a study with 19 people who checked whether questions had an answer in ontologies, the harder the task seemed, the lower the accuracy, with a correlation of $-0.47$ [@lippolis2025, p. 13]. There are 20 questions, and the relationship weakens when the cases in which an assistant gave a wrong suggestion are separated out. Even so, there is a cheap practice there: ask each person to mark the difficulty from 1 to 5, and review the high marks in pairs.

# rodar
## A question is only as strong as all of its parts together
The loop in the lesson answers with "answers" or "missing". For planning, a model with numbers is handy. Suppose that a question requires $k$ parts: types, relationships or facts. Suppose that each part is present with probability $p$, independently. The question has a complete answer only if all of them are:

$$ \Pr[\text{complete answer}] = p^k $$

::: experimento What it costs to depend on many parts
The program calculates $p^k$ and checks the result by adding up, one by one, all the combinations of present and absent parts.
```python rodar
from itertools import product


def all_parts(p, k):
    return p**k


def check(p, k):
    total = 0
    for found in product([True, False], repeat=k):
        weight = 1
        for a in found:
            weight *= p if a else 1 - p
        total += weight * all(found)
    return total


print("parts  p=0.95  p=0.90  p=0.70")
for k in (1, 2, 3, 5, 8):
    row = [f"{all_parts(p, k):6.1%}" for p in (0.95, 0.9, 0.7)]
    assert all(abs(all_parts(p, k) - check(p, k)) < 1e-12 for p in (0.95, 0.9, 0.7))
    print(f"{k:5}", *row, sep="  ")

print(f"target of 90% with 5 parts: {0.9 ** (1 / 5):.1%} in each")
```
:::

```svg alt="Three curves that fall as the question needs more parts. With 8 parts, the one at 95 per cent per part reaches 66, the one at 90 reaches 43 and the one at 70 reaches 6" legenda="The height is the chance of a complete answer. The label on the right is the coverage of each part. From 95% to 90% looks small, and the difference goes from 5 to 23 points with 8 parts."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><g stroke="#2b3a4d" stroke-width="1"><path d="M60 218H340"/><path d="M60 173H340"/><path d="M60 128H340"/><path d="M60 83H340"/><path d="M60 38H340"/></g><g font-size="15" fill="#a9b7c6" text-anchor="end"><text x="52" y="223">0%</text><text x="52" y="133">50%</text><text x="52" y="43">100%</text></g><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="60" y="238">1</text><text x="100" y="238">2</text><text x="140" y="238">3</text><text x="180" y="238">4</text><text x="220" y="238">5</text><text x="260" y="238">6</text><text x="300" y="238">7</text><text x="340" y="238">8</text><text x="200" y="260">parts the question needs</text></g><polyline points="60,47.0 100,55.6 140,63.7 180,71.4 220,78.7 260,85.7 300,92.3 340,98.6" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="60" cy="47.0" r="4" fill="#34d399"/><circle cx="100" cy="55.6" r="4" fill="#34d399"/><circle cx="140" cy="63.7" r="4" fill="#34d399"/><circle cx="180" cy="71.4" r="4" fill="#34d399"/><circle cx="220" cy="78.7" r="4" fill="#34d399"/><circle cx="260" cy="85.7" r="4" fill="#34d399"/><circle cx="300" cy="92.3" r="4" fill="#34d399"/><circle cx="340" cy="98.6" r="4" fill="#34d399"/><text x="350" y="104" font-size="15" font-weight="700" fill="#34d399">95%</text><polyline points="60,56.0 100,72.2 140,86.8 180,99.9 220,111.7 260,122.3 300,131.9 340,140.5" fill="none" stroke="#facc15" stroke-width="3"/><circle cx="60" cy="56.0" r="4" fill="#facc15"/><circle cx="100" cy="72.2" r="4" fill="#facc15"/><circle cx="140" cy="86.8" r="4" fill="#facc15"/><circle cx="180" cy="99.9" r="4" fill="#facc15"/><circle cx="220" cy="111.7" r="4" fill="#facc15"/><circle cx="260" cy="122.3" r="4" fill="#facc15"/><circle cx="300" cy="131.9" r="4" fill="#facc15"/><circle cx="340" cy="140.5" r="4" fill="#facc15"/><text x="350" y="146" font-size="15" font-weight="700" fill="#facc15">90%</text><polyline points="60,92.0 100,129.8 140,156.3 180,174.8 220,187.7 260,196.8 300,203.2 340,207.6" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle cx="60" cy="92.0" r="4" fill="#fb8b8b"/><circle cx="100" cy="129.8" r="4" fill="#fb8b8b"/><circle cx="140" cy="156.3" r="4" fill="#fb8b8b"/><circle cx="180" cy="174.8" r="4" fill="#fb8b8b"/><circle cx="220" cy="187.7" r="4" fill="#fb8b8b"/><circle cx="260" cy="196.8" r="4" fill="#fb8b8b"/><circle cx="300" cy="203.2" r="4" fill="#fb8b8b"/><circle cx="340" cy="207.6" r="4" fill="#fb8b8b"/><text x="350" y="213" font-size="15" font-weight="700" fill="#fb8b8b">70%</text></svg>
```

Two readings follow. The first: with 90% of each part, a question with five parts is complete in 59% of cases. A dashboard that shows "90% of fields filled in" describes the parts, and whoever asks feels the answers. The second turns the sum round: to answer 90% of the five-part questions, each part needs 97.9%.

Independence is the fragile assumption. If the gaps are concentrated in the same rooms, the real coverage of the questions is better than $p^k$; if each team forgot a different part, it may be worse. The model gives the order of magnitude and shows what to measure: the **coverage per question**, and not the coverage per field.

### The same effect appears in a test with nine language models
Li, Wang, Garijo and Poveda-Villalón asked nine language models to propose the vocabulary required by 99 questions, taken from six ontologies. The overall score on the terms, measured by F1, was between 59.1% and 66.5%. Counted by question, 89.2% had at least one correct term, mean coverage was 54.8%, and only 23.5% had all the terms they needed [@li2026, p. 11]. When the task came to require the axioms as well, complete coverage fell to 2.1% [@li2026, p. 12].

The formula does not explain these numbers on its own, since terms of the same question are not independent. It explains the direction: the overall measure looks reasonable, and the measure per question collapses.

## How many questions have not been asked yet?
The program in the lesson starts from three ready-made questions. Where do they come from, and when should you stop looking?

Alharbi, Tamma, Payne and de Berardinis ran a controlled experiment with a single request, about a music collection. Two experienced people wrote questions without talking to each other, 44 and 54. Another person filled in sentence templates, and two language models generated theirs. Three assessors judged the 204 questions [@alharbi2025, p. 4, 5 and 9].

| Source | Questions | Accepted by the majority |
|---|---|---|
| Specialist 1 | 44 | 91% |
| Specialist 2 | 54 | 98% |
| Sentence templates | 38 | 50% |
| GPT 4.1 | 26 | 85% |
| Gemini 2.5 Pro | 42 | 67% |

The most instructive result lies in the comparison between the two specialists. Same request, accepted questions on both lists, and the overlap was 15.3%. It was the **largest** of all the pairs [@alharbi2025, p. 13]. The authors measured similarity with a text model and a cut-off of 0.75, so that close sentences may have been counted as different.

::: experimento A sum from ecology applied to questions
Biologists estimate how many fish there are in a lake with two catches: they mark those of the first and count how many marked ones come back in the second. The same idea gives an order of magnitude here. With $n_1$ and $n_2$ questions on each list and $m$ in common, Chapman's estimator is
$$ \hat N = \frac{(n_1 + 1)(n_2 + 1)}{m + 1} - 1 $$
The study gives two counts for $m$: 20.5% of the 44 are 9, and 11.1% of the 54 are 6.
$$ \frac{45 \cdot 55}{10} - 1 \approx 247 \qquad \frac{45 \cdot 55}{7} - 1 \approx 353 $$
:::

Read it with care. The sum is this lesson's, and not the study's. The estimator assumes that every question has the same chance of being remembered, which is false: central questions occur to everyone. And the similarity cut-off alters $m$. What holds is qualitative: two almost disjoint lists are a sign that there is a lot outside both. The practice that follows is to ask different people for **separate** lists before bringing them together, and to look at the overlap. If it is high, the search is close to its end.

That uncertainty shows up in real work. Among 63 practitioners consulted in a survey led by researchers at the Federal University of Espírito Santo, in Brazil, the difficulty most often cited, by 77.8%, was making sure that the questions are the necessary and sufficient ones [@monfardini2023, p. 10]. Half, 50.8%, said that they always use competency questions, and lack of time was the reason most often cited for not using them, at 27% [@monfardini2023, p. 7]. It was a convenience sample with many academics, as the authors warn [@monfardini2023, p. 11 and 15]. Since 84.1% used no supporting tool [@monfardini2023, p. 8 to 10], a test file like the one in this lesson is already a step forward.

# linhas
## From question to test there are five translations, and each can lose something
The `questions` dictionary links a sentence to a relationship. Behind that line there is a longer road. Follow one arts centre question until it becomes a test.

| Stage | Result | What tends to get lost |
|---|---|---|
| Sentence from whoever asks | "Can Dona Célia do pottery here?" | the reason: she uses a wheelchair |
| General question | "Which workshops take place in a room with a ramp?" | lift, narrow door, toilet |
| Vocabulary | Workshop, Room, Facility, takes_place_in, offers | synonyms: studio, space, atelier |
| Query | workshops linked to rooms linked to a ramp | dates: which room, on which day? |
| Case with expected answer | "Pottery: no. Guitar: yes." | the rare case, which nobody included |

The last row is the most forgotten and the cheapest. Without an expected answer, the test proves only that the query runs.

How much is lost along the way? Wiśniewski, Potoniec, Ławrynowicz and Keet gathered 234 questions from five ontologies and tried to write the query for each one. They managed 131, or 56%. Either the ontology lacked vocabulary or the question was too vague [@wisniewski2018, p. 14].

```svg alt="Bars by ontology: data types, 13 of 14; stuff, 9 of 11; dementia, 60 of 107; wildlife, 7 of 14; software, 42 of 88" legenda="The blue part is what could be translated. The two ontologies with the most questions stayed close to half."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6">Questions that became a query</text><text x="12" y="60" font-size="15" fill="#e6edf3">Data types</text><rect x="150" y="43" width="160" height="24" rx="4" fill="#17202c" stroke="#a9b7c6"/><rect x="150" y="43" width="148.6" height="24" rx="4" fill="#6aaeff"/><text x="318" y="60" font-size="15" font-weight="700" fill="#6aaeff"> 13 of 14</text><text x="12" y="100" font-size="15" fill="#e6edf3">Stuff</text><rect x="150" y="83" width="160" height="24" rx="4" fill="#17202c" stroke="#a9b7c6"/><rect x="150" y="83" width="130.9" height="24" rx="4" fill="#6aaeff"/><text x="318" y="100" font-size="15" font-weight="700" fill="#6aaeff"> 9 of 11</text><text x="12" y="140" font-size="15" fill="#e6edf3">Dementia</text><rect x="150" y="123" width="160" height="24" rx="4" fill="#17202c" stroke="#a9b7c6"/><rect x="150" y="123" width="89.7" height="24" rx="4" fill="#6aaeff"/><text x="318" y="140" font-size="15" font-weight="700" fill="#6aaeff"> 60 of 107</text><text x="12" y="180" font-size="15" fill="#e6edf3">Wildlife</text><rect x="150" y="163" width="160" height="24" rx="4" fill="#17202c" stroke="#a9b7c6"/><rect x="150" y="163" width="80.0" height="24" rx="4" fill="#6aaeff"/><text x="318" y="180" font-size="15" font-weight="700" fill="#6aaeff"> 7 of 14</text><text x="12" y="220" font-size="15" fill="#e6edf3">Software</text><rect x="150" y="203" width="160" height="24" rx="4" fill="#17202c" stroke="#a9b7c6"/><rect x="150" y="203" width="76.4" height="24" rx="4" fill="#6aaeff"/><text x="318" y="220" font-size="15" font-weight="700" fill="#6aaeff"> 42 of 88</text></svg>
```

The authors also show that there is no fixed correspondence between sentence and query. The same form of question leads to different queries, and the same query serves different sentences, because the same idea can be modelled in several ways [@wisniewski2018, p. 2]. "Is this program free?" may become a true-or-false property, or a link to a type of licence [@wisniewski2018, p. 3]. The consequence for your project: write the question **before** the model and in the words of whoever asks. If the sentence already quotes names of relationships, it describes the model instead of testing it.

## New facts never remove a certain answer
In the open world, a property holds that the closed world does not have.

::: teorema Certain answers only grow
If $T \cup A \models q$ and $A \subseteq A'$, then $T \cup A' \models q$. The same holds when axioms are added.
:::
::: demonstracao
Let $M$ be any model of $T \cup A'$. In it, every sentence of $T$ and of $A'$ is true. Since $A \subseteq A'$, every sentence of $A$ is true too. Hence $M$ is a model of $T \cup A$. By hypothesis, $q$ is true in every model of $T \cup A$, and therefore in $M$. Since $M$ was arbitrary, $T \cup A' \models q$. For new axioms, swap the roles of $T$ and $A$. $\blacksquare$
:::

The property is called monotonicity, and it is a classic result of logic. It explains why the open world suits data that arrive from many sources: nothing that you have already concluded has to be undone when another team adds a record.

In the closed world it fails. "Which rooms do **not** have a ramp?" returns Room 2 today and stops returning it tomorrow, when someone records the ramp. Every question with "not", "none", "only" or "how many in all" depends on closing the world at some point. Mark those questions on your list. They are the ones that need an answer to "who guarantees that the list is complete?".

## Domain and range draw conclusions instead of blocking
Here is the surprise that costs most in real projects. In the part "Break it on purpose", the swapped record said that Room 2 runs the guitar workshop. Anyone who knows databases expects that declaring "whoever runs something is a person" will make the system refuse the record. In RDFS and OWL, the declaration is an axiom: if something runs a workshop, **then** it is a person.

::: experimento The room that became a person
The program applies the declarations of domain (what is at the source of the verb) and of range (what is at the target). Predict what it deduces about Room 2.
```python rodar
domain = {"runs": "Person", "takes_place_in": "Workshop"}
range_of = {"runs": "Workshop", "takes_place_in": "Room"}
types = {
    ("Nara", "Person"),
    ("Guitar", "Workshop"),
    ("Room 2", "Room"),
}
facts = [("Nara", "runs", "Guitar"), ("Room 2", "runs", "Guitar")]


def deduce(types, facts):
    new = set(types)
    for source, verb, target in facts:
        new.add((source, domain[verb]))
        new.add((target, range_of[verb]))
    return new


all_types = deduce(types, facts)
print("deduced:", sorted(all_types - types))


def clashes(types, apart):
    return [(x, a, b) for a, b in apart for x, t in sorted(types) if t == a and (x, b) in types]


print("without disjointness:", clashes(all_types, []))
print("with disjointness:", clashes(all_types, [("Person", "Room")]))
```
:::

The system refused nothing. It deduced that Room 2 is a person, and remained satisfied. Only with the disjointness axiom, "nothing is a person and a room", does a contradiction appear. And a contradiction has a radical effect. If there is no model, any sentence is true in every model, for want of a counterexample. An inconsistent ontology answers "yes" to everything.

```svg alt="The same fact, Room 2 runs Guitar, follows two paths. In deduction the room becomes a person. In validation the record returns with the reason" legenda="Same sentence, two tasks. On the left the rule adds knowledge. On the right the rule demands that it already be there."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="60" y="12" width="280" height="42" rx="9" fill="#3b3413" stroke="#facc15" stroke-width="2"/><text x="200" y="39" font-size="16" font-weight="700" text-anchor="middle" fill="#e6edf3">Room 2 runs Guitar</text><path d="M130 56L104 88M270 56L296 88" stroke="#a9b7c6" stroke-width="3"/><rect x="12" y="92" width="180" height="74" rx="9" fill="#1e3a5f" stroke="#6aaeff" stroke-width="2"/><g text-anchor="middle"><text x="102" y="118" font-size="17" font-weight="700" fill="#6aaeff">Deduction</text><text x="102" y="146" font-size="15" fill="#e6edf3">runners are people</text></g><path d="M102 168v28M96 189l6 8 6-8" stroke="#a9b7c6" stroke-width="3" fill="none"/><rect x="12" y="202" width="180" height="74" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g text-anchor="middle" font-size="15" fill="#e6edf3"><text x="102" y="232">Room 2 becomes</text><text x="102" y="256">a person</text></g><rect x="208" y="92" width="180" height="74" rx="9" fill="#123a2e" stroke="#34d399" stroke-width="2"/><g text-anchor="middle"><text x="298" y="118" font-size="17" font-weight="700" fill="#34d399">Validation</text><text x="298" y="146" font-size="15" fill="#e6edf3">needs type Person</text></g><path d="M298 168v28M292 189l6 8 6-8" stroke="#a9b7c6" stroke-width="3" fill="none"/><rect x="208" y="202" width="180" height="74" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><g text-anchor="middle" font-size="15" fill="#e6edf3"><text x="298" y="232">the record returns</text><text x="298" y="256">with the reason</text></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M130 56L104 88V198"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M270 56L296 88V198"/></circle></svg>
```

## Validating is another task, with another question behind it
The repair in the lesson compares the recorded type with the required type and refuses what does not match. That is **validation**, and the W3C has a language for it, SHACL.

Bogaerts, Jakubowski and Van den Bussche explain the difference precisely. For OWL, the data are a **theory**: sentences that restrict the possible worlds. For SHACL, the data are **one world**: a description that is already given. OWL's task is to deduce; SHACL's is to check whether that world obeys the rules. They add a nuance: SHACL closes the world as regards relationships, and not as regards the existence of other things [@bogaerts2022, p. 3].

| | Deduction (OWL) | Validation (SHACL) |
|---|---|---|
| The data are | sentences about many possible worlds | a single world |
| "Every workshop has a room", and the room is missing | there is a room, it is not known which | error: the room is missing |
| "Whoever runs is a person", and the source is a room | the room is a person | error: wrong type |
| Result | new knowledge | report of violations |
| Used for | bringing incomplete sources together | accepting or refusing a batch |

The same paper argues that SHACL is, at bottom, a description logic, the family on which OWL rests [@bogaerts2022, p. 1]. Defenders of each side sometimes treat them as rivals. The authors' reading is more useful: the same language underneath, different tasks. A project can use both, first validating what comes in and then deducing.

You do not need SHACL to apply the idea. A validation rule is a query that ought to return **zero** rows.

::: experimento Two rules of the model written in SQL
Three defects have been planted. The first rule looks for links that the model does not allow. The second looks for workshops without a room. Find all three before running it.
```sql rodar
CREATE TABLE thing (name VARCHAR, kind VARCHAR);
INSERT INTO thing VALUES
  ('Nara', 'Person'), ('Ivo', 'Person'),
  ('Guitar', 'Workshop'), ('Pottery', 'Workshop'),
  ('Room 2', 'Room');
CREATE TABLE fact (
  source VARCHAR, verb VARCHAR, target VARCHAR);
INSERT INTO fact VALUES
  ('Nara', 'runs', 'Guitar'), ('Room 2', 'runs', 'Guitar'),
  ('Guitar', 'takes_place_in', 'Room 2'),
  ('Ivo', 'runs', 'Pottery'), ('Lia', 'runs', 'Pottery');
CREATE TABLE model (
  from_kind VARCHAR, verb VARCHAR, to_kind VARCHAR);
INSERT INTO model VALUES
  ('Person', 'runs', 'Workshop'),
  ('Workshop', 'takes_place_in', 'Room');

SELECT 'forbidden link' AS rule, f.source AS place,
       coalesce(o.kind, 'no type') AS found
FROM fact AS f
LEFT JOIN thing AS o ON o.name = f.source
LEFT JOIN thing AS d ON d.name = f.target
WHERE NOT EXISTS (
  SELECT 1 FROM model AS m
  WHERE m.from_kind = o.kind AND m.verb = f.verb
    AND m.to_kind = d.kind)
UNION ALL
SELECT 'workshop without room', c.name, 'none'
FROM thing AS c
WHERE c.kind = 'Workshop' AND NOT EXISTS (
  SELECT 1 FROM fact AS f
  WHERE f.source = c.name AND f.verb = 'takes_place_in')
ORDER BY rule, place;
```
:::

Lia appears because she runs a workshop and was not registered as anything. Room 2 appears because of the swapped order. The pottery workshop appears because of an absence: there is no wrong record, there is a missing record. Presence rules make sense only in the closed world, and that is why OWL does not offer them: the introduction to OWL 2 warns that there is no way of requiring that a piece of information be written down [@owlintro, section 2].

The decision to block, alert or set aside what failed is that of the lesson [aula:gate].

::: limite What the validation standard leaves open
A rule may mention itself: "a safe room is linked only to safe rooms". The SHACL of 2017 leaves the effect of these recursive rules to each program [@shacl, section 3.4.3]. Eight years later, a group with authors from the Semantic Web and database communities records that there is still no consensus on what they mean [@ahmetaj2025, p. 2]. If your model needs this, test it in the program that you are going to use.
:::

## Inside a reasoner: marking types until nothing changes
How does a program conclude something about **every** world, if there are infinitely many? For a family of axioms called EL, there is a method that never looks at the worlds. It allows only "is a", "and also" and "has at least one". Baader, Brandt and Lutz showed that a richer version, EL++, remains tractable in polynomial time, and that almost every usual addition beyond it spoils this [@baader2005, p. 1].

Rewrite each axiom in one of four forms, creating new names if need be:

1. every $A$ is a $B$;
2. whatever is an $A$ and also a $B$ is a $C$;
3. every $A$ has at least one $r$ link to a $B$;
4. whatever has an $r$ link to an $A$ is a $B$.

The method keeps, for each name $X$, a set $S(X)$ of types known to contain $X$, and pairs $R(r)$ of linked names. It starts with $S(X) = \{X\}$ and $R(r)$ empty. It applies the forms for as long as something changes:

- form 1: if $A \in S(X)$, put $B$ in $S(X)$;
- form 2: if $A, B \in S(X)$, put $C$ in $S(X)$;
- form 3: if $A \in S(X)$, put $(X, B)$ in $R(r)$;
- form 4: if $(X, Y) \in R(r)$ and $A \in S(Y)$, put $B$ in $S(X)$.

::: experimento Who found out that the guitar class is accessible?
Nobody wrote that the guitar class is accessible. The program starts from six axioms and shows each deduction, with the reason.
```python rodar
# (A, B): every A is a B
simple = [("GuitarClass", "Workshop"), ("GroundRoom", "Room")]
# (A, r, B): every A has at least one r link to a B
exists = [
    ("GuitarClass", "takes_place_in", "GroundRoom"),
    ("GroundRoom", "offers", "Ramp"),
]
# (r, A, B): whatever has an r link to an A is a B
back = [
    ("offers", "Ramp", "AccessiblePlace"),
    ("takes_place_in", "AccessiblePlace", "InAccessiblePlace"),
]
# (A, B, C): whatever is both A and B is a C
both = [("Workshop", "InAccessiblePlace", "AccessibleWorkshop")]


def saturate():
    names = {n for a, b in simple for n in (a, b)}
    names |= {n for a, _, b in exists for n in (a, b)}
    s = {n: {n} for n in names}
    links, reasons, changed = set(), [], True
    while changed:
        changed = False
        for a in sorted(names):
            new = [(b, "A is B") for x, b in simple if x in s[a]]
            new += [(c, "both") for x, y, c in both if x in s[a] and y in s[a]]
            new += [
                (c, f"through {r}")
                for r, x, c in back
                for src, q, to in sorted(links)
                if src == a and q == r and x in s[to]
            ]
            for kind, why in new:
                if kind not in s[a]:
                    s[a].add(kind)
                    reasons.append((a, kind, why))
                    changed = True
            for x, r, b in exists:
                if x in s[a] and (a, r, b) not in links:
                    links.add((a, r, b))
                    changed = True
    return reasons


for a, kind, why in saturate():
    print(f"{a} is {kind}  ({why})")
```
:::

The last line is the answer to the three-relationship question in the lesson's challenge, obtained without a single room or person having been registered. It is a conclusion about types: it holds for every guitar class, including those that do not exist yet.

::: teorema The method stops, and gets it right
With $n$ names and $m$ relationships, the method makes at most $n^2(1 + m)$ additions. When it stops, $B \in S(X)$ if and only if every $X$ is a $B$ in every model.
:::
::: demonstracao
**It stops.** Nothing is removed. There are at most $n^2$ pairs (name, type) and $n^2 m$ links. Each useful round adds at least one.

**It does not invent.** We show, by induction on the steps, that in every model: (a) if $B \in S(X)$, every $X$ is a $B$; (b) if $(X, Y) \in R(r)$, every $X$ has an $r$ link to some $Y$. At the start there is only $X \in S(X)$, and (a) holds. Forms 1 to 3 preserve (a) and (b) by a direct reading of the axiom. In form 4, every $X$ has an $r$ link to some $Y$ by (b), that $Y$ is an $A$ by (a), and then the axiom says that $X$ is a $B$.

**It does not forget.** Suppose that the method has stopped and $B \notin S(X)$. We build a model in which some $X$ is not a $B$. The things in this world are the names themselves. The thing $Z$ is of type $A$ when $A \in S(Z)$, and $Z$ has an $r$ link to $Y$ when $(Z, Y) \in R(r)$. The axioms hold there. Form 1: if $Z$ is an $A$, then $A \in S(Z)$, and since nothing changes any more, $B \in S(Z)$. Form 2 is the same. Form 3: if $Z$ is an $A$, then $(Z, B) \in R(r)$, and the thing $B$ is of type $B$, since $B \in S(B)$. Form 4: if $Z$ has an $r$ link to $Y$, and $Y$ is an $A$, then $A \in S(Y)$ and $B \in S(Z)$. It is a model. In it the thing $X$ is of type $X$ and is not of type $B$. $\blacksquare$
:::

The result for the full language belongs to Baader, Brandt and Lutz [@baader2005, p. 3 and 4]; the proof above is this lesson's and covers the four forms, without negation. The trick in the third part deserves attention: **a single world**, made of names, serves as a counterexample to everything that was not deduced. That is why there is no need to look at the others. When the language gains "or", that single world no longer exists, and the program has to start exploring cases.

## Every extra word in the language has a price
Full OWL 2 is far more expressive than EL, and the standard states what that costs in the worst case. It defines three cut-down versions, called profiles, for those who need a guarantee [@owlperfis, sections 1 and 5].

| Language | Checking consistency, in the worst case | Made for |
|---|---|---|
| OWL 2 (direct semantics) | N2EXPTIME-complete | expressing almost everything, at the risk of delay |
| EL profile | PTIME-complete | many types, such as health vocabularies |
| QL profile | NLOGSPACE-complete | many facts in a relational database |
| RL profile | PTIME-complete | rules over facts |

PTIME is the class of what can be solved in polynomial time. N2EXPTIME admits doubly exponential time, $2^{2^n}$, with lucky guesses. These are worst-case limits, measured on the total size of axioms and facts. Real ontologies tend to stay far from the worst case, and nothing in the table says how long yours will take.

The QL profile has a property that is useful in this part of the course. The question can be rewritten with the axioms inside it and sent to an ordinary relational database, without touching the data [@owlintro, section 10.2]. If "Instructor" and "Assistant" are subtypes of "Person", the question about people becomes a union of three queries.

The practical rule is an old one and applies here: choose the poorest language that answers your questions. The competency questions tell you which one that is.

## A relationship with more than two participants becomes a type
The model in the lesson has only relationships between two things. The question "Who runs Guitar **on Thursdays, this term**?" brings a day and a period. Where should they be kept?

In RDF and OWL, a relationship links exactly two things. A W3C note deals with the case, and the first pattern it proposes is to create a type for the relationship itself [@nary, pattern 1]. Instead of Nara `runs` Guitar, a new thing appears, the **Class group**, which links Nara, Guitar, the room, the day and the period.

| Design | Answers | Does not answer |
|---|---|---|
| Person `runs` Workshop, Workshop `takes_place_in` Room | who runs it, where it happens | in which room Nara gives the Thursday class |
| Class group `has_instructor` Person, `is_of` Workshop, `uses` Room, `on_day` Day | all three | none of these is missing |

The first row hides a loss of information. If Guitar has two class groups, with Nara in Room 1 and Ivo in Room 2, the separate relationships keep {Nara, Ivo} and {Room 1, Room 2}. When you put them together, four combinations come out, two of them false. It is the same defect as the join that multiplies rows, from the lesson [aula:joindup], now inside the model.

The note tells how the need usually arises: people find out later that a relationship that seemed to have two participants needed one more [@nary, use cases]. The questions bring that discovery forward. If one of them contains "when", "since", "according to whom" or "with what certainty", the relationship is asking to become a type.

## Growing without changing what was already an answer
The ontology is going to receive axioms from other teams. The theorem at the start guarantees that nothing is lost. It does not guarantee that nothing **appears**. One team adds "every step-free workshop takes place on the ground floor" for its own use, and old reports begin to include second-floor workshops that have a lift.

::: definicao Conservative extension
$T'$ contains $T$. The extension is **conservative** when every sentence of the kind "every $A$ is a $B$", written only with the vocabulary of $T$, that follows from $T'$ already followed from $T$ [@ghilardi2006, p. 188]. The original definition also allows compound types in place of $A$ and $B$; here we stay with names.
:::

Ghilardi, Lutz and Wolter proposed this check with a question in the title: did I damage my ontology? For a description logic with "and", "or" and "not", ALC, they showed that it is decidable and 2EXPTIME-complete, harder than the usual tasks. The algorithm even returns an example of what changed [@ghilardi2006, p. 187]. For your team, a partial rule costs much less.

::: teorema Defining on top is safe
In the four forms of this lesson, add axioms of forms 1, 2 and 4 whose conclusion is always a **new** name. The extension is conservative.
:::
::: demonstracao
Run the method on the extended ontology and watch only the old names $X$. A new axiom adds a new name to $S(X)$, and never an old one. The old axioms have old premises, so a new name in $S(X)$ activates none of them. The links that leave $X$ come only from form 3, which was not added, and they lead to old names, for which the same argument holds. Hence the old part of $S(X)$ is the same before and after. By the theorem of the method, the conclusions "every $X$ is a $B$" with old names are the same. $\blacksquare$
:::

In project terms: another team can create `WorkshopForOlderPeople` from your types without asking leave. When its axiom **concludes** something about one of your types, the change has to go through you. It is the same border that data contracts draw between whoever publishes and whoever uses, in the lesson [aula:contrato]. For the remaining cases, there is a cheap test: keep the answers to all the questions before the change and compare them afterwards.

# quebre
## The test passes and the answer does not exist
The loop in the lesson shows "answers" when the relationship is in the model. Three defects slip through that test.

**The path does not fit together.** `runs` goes from Person to Workshop; `offers` goes from Room to Facility. Both relationships exist. A question that uses only those two, "which people run workshops with a ramp?", has nowhere to pass, since `takes_place_in` is missing. Checking relationships one at a time does not see the hole. You have to check that the target of each step is the source type of the next.

**The vocabulary exists and the data do not.** The `offers` relationship is in the model and no room has been filled in. The vocabulary test passes for ever.

**The answer exists and is wrong.** The query returns a plausible list, and whoever asked disagrees. Only comparison with an expected answer, given by that person, reveals it.

They are three different tests: there are words, there are data, the answer matches. An honest report shows the three columns for each question.

## Would your questions catch a planted error?
A list of questions that passes may be good or may be slack. There is a way of finding out: damage the ontology on purpose and see whether any question complains. This is **mutation testing**, which came from software engineering. At the Federal University of Paraná, in Brazil, Alex Porn and Leticia Peres defined eight kinds of damage for ontologies in OWL and propose using competency questions as test cases [@porn2017, p. 3 and 4].

::: experimento Ten kinds of damage and four questions
Two questions expect "yes": is the guitar class in a step-free place? Is the ground-floor room? Two expect the sentence **not** to follow: is every workshop step-free? Is every room on the ground floor? Each line damages one axiom. `missing` means that a "yes" disappeared; `extra`, that an undue conclusion appeared.
```python rodar
base = [
    ("is", "Guitar", "Workshop"),
    ("is", "GroundRoom", "Room"),
    ("has", "Guitar", "held_in", "GroundRoom"),
    ("has", "GroundRoom", "offers", "Ramp"),
    ("if", "offers", "Ramp", "StepFree"),
    ("if", "held_in", "StepFree", "InStepFree"),
    ("both", "Workshop", "InStepFree", "OpenWorkshop"),
]


def deduces(axioms, x, target):
    s, links, before = {}, set(), -1
    while before != sum(map(len, s.values())) + len(links):
        before = sum(map(len, s.values())) + len(links)
        for n in {x} | {b for _, _, b in links}:
            t = s.setdefault(n, {n})
            for a in axioms:
                if a[0] == "is" and a[1] in t:
                    t.add(a[2])
                elif a[0] == "both" and {a[1], a[2]} <= t:
                    t.add(a[3])
                elif a[0] == "has" and a[1] in t:
                    links.add((n, a[2], a[3]))
                elif a[0] == "if" and any(
                    src == n and r == a[1] and a[2] in s.get(b, {b}) for src, r, b in links
                ):
                    t.add(a[3])
    return target in s[x]


yes = [("Guitar", "OpenWorkshop"), ("GroundRoom", "StepFree")]
no = [("Workshop", "OpenWorkshop"), ("Room", "GroundRoom")]

damage = {f"without: {' '.join(a)}": [b for b in base if b != a] for a in base}
for a in base[:2]:
    flipped = [("is", a[2], a[1]) if b == a else b for b in base]
    damage[f"flipped: {' '.join(a)}"] = flipped
damage["loose: Workshop becomes OpenWorkshop"] = [
    *base[:-1],
    ("is", "Workshop", "OpenWorkshop"),
]

for name, axioms in damage.items():
    missing = any(not deduces(axioms, *p) for p in yes)
    extra = any(deduces(axioms, *p) for p in no)
    print(
        f"{name:44} {'missing' if missing else '-':6}",
        "extra" if extra else "-",
    )
```
:::

The two "yes" questions catch seven of the ten. The ones they miss are the worst: axioms that conclude **too much**. With the two "no" questions, it rises to nine. The one left over, "every ground-floor room is a room", is defended by nobody. Either a question is missing, or the axiom is like the colour of the room in the lesson's challenge.

The lesson about "no" questions has support at scale. Álvez, Lucio and Rigau tested versions of a general ontology with more than 7,000 questions, separated into truth tests and falsity tests. Earlier versions deduced that tables can eat and did not deduce that people can reason [@alvez2015, p. 1]. They use three results, passing, non-passing and **unknown**, because the program may not finish [@alvez2015, p. 3]. Your test report deserves that third colour too.

Writing and running these tests by hand is tiring, and the lack of an integrated tool is the reason Fiorela Ciroku gives, in her thesis at the University of Bologna, for the step being overlooked. She proposes running them alongside the code repository [@ciroku2023, abstract].

## The questions can also contradict one another
The family at the start of the lesson may ask for a wall and an opening in the same place. The same happens with questions, and the conflict stays hidden because each one seems reasonable.

Camila Bezerra da Silva studied this problem in her doctorate at the Federal University of Pernambuco, in Brazil. One of her examples, in short: the answer to one question says that only margherita pizza has a topping; the answer to another says that ice cream has a lemon topping; and someone declared that ice cream is not pizza. Together, the answers make it impossible for any ice cream to exist [@bezerra2019, p. 88 to 90]. The thesis's tool turns each answer into axioms, calls a reasoner and points out **which questions** caused the clash.

The idea is a strong one: find the contradiction before there is an ontology, when putting it right costs a conversation. The evidence is early. The evaluation questionnaire had 8 participants, five of them students in one class, and measured opinion [@bezerra2019, p. 102]. The author herself lists the small sample and her own presence during the experiment among the threats [@bezerra2019, p. 99].

## Two areas, one word, and nobody wants to let go of it
Bezerra deals with answers that contradict one another inside the logic. In a company, the contradiction tends to arrive wearing a staff badge. The scene is composite and fictional, with made-up numbers.

The board of a publishing house asks: "how many new **titles** did we launch this year?". Yolanda, from author rights, answers 17. Cassiano, from sales, answers 43. The board wants "the right number" by Thursday, and Inaê, who designs the ontology, inherits the problem.

Inaê asks each of them for a case, not a definition. The same novel came out in hardback, in paperback and in digital form. For Yolanda, that is one title: there was one contract with the author. For Cassiano, it is three: there are three prices and three sales codes. In all, the house has 812 works under contract and 1,946 items on sale. And there is a box set with three novels: a single item, with three works inside.

Both counts are right. They are two things with the same name.

### What each of them loses if the word changes
**Cassiano** has a target of 40 new titles a year, and 43 meets it. If "title" comes to mean the work, he ends the year on 17, without having sold one book fewer. His team is assessed by it too.

**Yolanda** has 812 contracts signed with the word "title". If it comes to mean the item, every author may ask, quite fairly, whether the box of three counts once or three times.

Neither says so in the meeting. Cassiano talks about "the language of the market", and Yolanda about "rigour". Inaê notices when she asks: "what stops working for you if the word belongs to the other side?". That is a competency question too, asked about the word.

### How another team got out of this place
David Ribes and Geoffrey Bowker spent three years following earth scientists who were building shared ontologies. In one of the meetings, the dispute was between two names for a geological period. One was the most used in the larger institution, and the other in the speciality that would do the research. Deciding the word meant deciding **whose** knowledge the model would keep [@ribes2009, p. 11 and 12 of the manuscript].

The authors describe four ways out that the modellers proposed [@ribes2009, p. 12 of the manuscript]. The publishing examples are ours.

| Way out | In the publishing house | What it costs |
|---|---|---|
| Move up to a more general term | "publication" suits both | it doesn't answer the board: 17 or 43? |
| A working agreement, valid for one question | "in this report, a title is a work" | the next question reopens the quarrel |
| Leave it for later | Thursday arrives with no number | the board chooses for them |
| Represent the disagreement in the model | both senses go in, under different names | more types, and a translation to maintain |

The fourth was a promise that the researchers **did not see in use** there. In another dispute, about map colours, the group kept both conventions and let each person choose [@ribes2009, p. 11 and 12 of the manuscript]. And there wasn't always a way out: in one meeting they did not attend, the session is said to have ended with no agreement [@ribes2009, p. 11 of the manuscript]. It is a single project, of scientists, watched closely. Nobody there had a sales target, and in a company the money weighs more.

### The word leaves the model and stays on the screen
Inaê proposes two types, `Work` and `Edition`, with `Edition contains Work`. The box of three novels stops being an exception. "Title" **does not enter** the shared model. On each area's screens it carries on, with a note: "title, in Rights, is a Work; in Sales, it is an Edition".

The board's report now carries two numbers, each with its own name: 17 new works and 43 new editions. And the proposal has one condition that isn't technical. Cassiano's target has to be rewritten as "40 editions" **before** the ontology goes live, and it is senior management that signs the target. Without that, asking him to accept the model is asking him to accept a cut.

The price: the publisher loses the short phrase, "how many titles?", and newcomers have to learn three words instead of one. Someone maintains the translation. And the board, which wanted one number, gets two and an explanation.

::: exercicio Write the definition both would sign
In a teaching hospital, Education counts as a "student" anyone enrolled, and Security anyone with a valid badge. There are 640 enrolments and 705 badges. Senior management asks for "the number of students". Write an answer of up to six sentences that both areas would sign.
:::
::: solucao
One version: "We have 640 people enrolled and 705 with a valid student badge. The numbers answer different questions: who studies here and who may come in. The smallest possible difference is 65 badges with no enrolment, and it may be larger if some enrolled people have no badge. In the model we will use 'enrolment' and 'access permit', and each area keeps its own screen. For placement places, use the first; for the building's capacity, the second. Education and Security will check both lists by the 20th, and answer for that sum together."

**Marking, from 0 to 5.** Gives both numbers under different names (1). Says which decision each one serves (1). Calls neither of them wrong (1). Notices that 65 is the minimum number of badges with no enrolment, not the total of differences (1). Says who checks and by when (1).
:::

**One step up.** When a principal sees two areas fighting over a word, she looks for what is hanging from it: a target, a contract, a budget. A director realises that the fight was created by a target written with a word nobody defined, and that whoever signed the target is the one who can end it.

## A role is not a type, and swapping them erases people
One error survives all the tests above. Someone writes "Instructor is a subtype of Person", which is right, and stores the people in `Instructor`. In July, Nara stops teaching. The record leaves `Instructor`. Has Nara ceased to exist?

The criterion comes from philosophy. A type is **rigid** when everything that belongs to it does so for as long as it exists: being a person. It is **anti-rigid** when any member could stop belonging without ceasing to exist: being a student, being an instructor. A rule follows that can be checked by hand: a rigid type cannot be a subtype of an anti-rigid one, since nobody is born and dies a student [@keet2020, p. 103 and 104]. Giancarlo Guizzardi's thesis, defended at the University of Twente, built on distinctions like this one a theory for evaluating whole modelling languages [@guizzardi2005, p. 28 to 35].

In practice, turn the role into a relationship with a period: Nara `runs` Guitar, from March to July. The person stays, the link ends. That is the bridge to [aula:grafoconhecimento].

## A high score can come from someone who always answers "yes"
Checking whether an ontology answers hundreds of questions is tiring, and the temptation to hand it to a language model is great. The largest data set we read for this task has 1,393 cases: in 1,204 the question is answered, in 189 it is not [@lippolis2025, p. 6].

::: experimento The assessor who never reads
Before looking at any result, calculate the score of someone who answers "yes" to everything. F1 combines the hits and omissions of each class, and the mean of the two classes gives the same weight to "no", which is rare.
```python rodar
def f1(vp, fp, fn):
    return 2 * vp / (2 * vp + fp + fn) if vp else 0.0


yes, no = 1204, 189
total = yes + no

# someone who answers "yes" to everything
accuracy = yes / total
f_yes = f1(vp=yes, fp=no, fn=0)
f_no = f1(vp=0, fp=0, fn=no)
print(f"accuracy: {accuracy:.1%}")
print(f"F1 for yes: {f_yes:.2f}, F1 for no: {f_no:.2f}")
print(f"mean F1 of the two classes: {(f_yes + f_no) / 2:.2f}")

# someone who misses 1 in 5, in both classes
vp, vn = 0.8 * yes, 0.8 * no
f_yes = f1(vp, fp=no - vn, fn=yes - vp)
f_no = f1(vn, fp=yes - vp, fn=no - vn)
print(f"accuracy of 80%: mean F1 {(f_yes + f_no) / 2:.2f}")
```
:::

Whoever never reads is right 86.4% of the time. The mean F1 exposes the trick: 0.46. Now the results of the study on the full set: 0.48 for GPT-4o, 0.58 for o3-mini and 0.66 for o1-preview [@lippolis2025, p. 12]. The paper compares with a random draw, which gives 0.43. The comparison with "always yes" is this lesson's and leaves the first model almost level with someone who does not read. The lessons in level 12 deal with these models; what matters here is the lesson about measurement: always compare with the laziest answer.

### When the suggestion helps and when it hinders
The same study set 19 people from eight institutions to check 20 questions, half of them with a suggestion from a model. With a correct suggestion, accuracy went from 70.5% to 83.2%. With a wrong one, it fell from 71.9% to 43.9%. Overall, the difference was not statistically significant [@lippolis2025, p. 12].

A break-even point can be drawn from that. If the assistant is right a fraction $c$ of the time, the mean effect is

$$ 12.7\,c - 28.1\,(1 - c) $$

points, which is positive only when $c$ exceeds 28.1 / 40.8, about 69%. The sum is this lesson's and assumes that the two effects do not change with the accuracy rate, which is doubtful: whoever notices many errors starts to distrust. The authors suggest checking the proposed query against the ontology before showing it [@lippolis2025, p. 14]. It is a good general rule: the part that a machine can check should not reach a person unchecked.

### Generating questions is less work than generating the right ones
Language models also write questions from a finished ontology. Alharbi, Tamma, Grasso and Payne show that this recovers almost all the original questions, with coverage above 95% in the combinations tested, and produces many extra ones: in one case, 4,536 raw questions for an ontology about games [@alharbi2023, p. 6]. It is useful for understanding an ontology that arrived without documentation.

For designing a new one, the path is circular. Questions taken from the model always have an answer in the model. They do not reveal what is missing, and revealing what is missing was the reason for writing them.

## Evaluation is rare, even where ontology is taken seriously
In biomedicine, with decades of investment in shared vocabularies, Amith and colleagues examined a sample of 200 ontologies from a large repository. Only 15 had any evaluation documented in the paper that introduced them [@amith2018, abstract]. There may have been unrecorded evaluation; for anyone who wants to reuse them, it comes to the same thing.

Lack of a recorded reason has the same effect. Jordana Salamon mapped, in her master's dissertation at the Federal University of Espírito Santo, approaches for integrating existing ontologies. Only one, 7% of the set, used competency questions, and none started from goals [@salamon2018, p. 56]. She argues that the questions state the scope of an ontology, and not the why of it, and proposes deriving them from a model of goals [@salamon2018, p. 17]. A minimal version of that fits in one column: next to each question, write **which decision** changes with the answer.

## "Tripled the accuracy" depends on what you compare with
A current argument in favour of ontologies comes from tests with language models. Sequeda, Allemang and Jacob gave 43 insurance questions to GPT-4. Writing SQL from the table definitions, it got 16.7% right. Writing queries from an ontology linked to the same tables, 54.2% [@sequeda2023, p. 9 and 10].

::: limite What this result proves
The gain is real in that test. Three cautions before taking it into a buying decision. The test used a single model, with a direct request, without examples [@sequeda2023, p. 8 and 17]. The ontology contained business context that the table definitions did not have; the authors themselves conclude that what decides is investing in context, and the ontology was the form chosen to supply it [@sequeda2023, p. 15]. And the experiment ran on the platform of the company where they worked, which sells this kind of solution [@sequeda2023, p. 7].

The missing question is another one: with the **same** context written as comments on the tables, how much of the difference disappears? The paper does not test that. You can test it with ten questions of your own.
:::

## When to stop before the formal ontology
A formal ontology charges in three currencies: someone to maintain it, a language for the team to learn and meetings to decide meanings. Consider staying with a list of questions, a glossary and validation rules in SQL when:

- a single system uses the data, and the same team produces and consumes them;
- no question needs deduction, that is, every answer is written in some record;
- nobody accepts responsibility for deciding what a "workshop" is.

The third item weighs most. The axioms record an agreement. Without someone who can close the agreement, the ontology becomes one more opinion in a file. These criteria are this lesson's design judgement; we did not find, in this search, a controlled study that compares the two paths.

# agora
## Exercises from basic to qualifying level
Try each one before opening the solution. The numbers were checked by execution.

::: exercicio Translating a whole question
Dona Célia asks: "Who on my street takes a class in the same room as I do?". Write the types, the relationships and the path. Which part does not exist in the model of the lesson? What is the case with an expected answer?
:::
::: solucao
Types: Person, Street, Workshop, Room. Relationships: Person `lives_on` Street, Person `attends` Workshop, Workshop `takes_place_in` Room. The path leaves Célia through `attends` and `takes_place_in` as far as the room and comes back, in reverse, through `takes_place_in` and `attends` to other people. A second path, through `lives_on`, requires the same street.

`lives_on`, `attends` and the type Street are missing. A test case: Célia and Ivo live on Rua das Flores and use Room 2 in different workshops; Lia uses Room 2 and lives on another street. Expected: Ivo.

The case reveals two decisions that the sentence hides. Should Célia appear in her own answer? And does "same room" count on different days? Ask her. Note too that an address is personal data, and the question deserves the analysis of the lesson [aula:lgpd] before it enters the model.
:::

::: exercicio Yes, no or unknown
Axioms: whoever runs something is a person; nothing is a person and a room. Facts: Nara runs Guitar; Tower is a room. In the open world, answer: (a) Is Nara a person? (b) Does Tower run Guitar? (c) Does only Nara run Guitar? (d) Is Guitar a workshop? Which answers change if the facts are a complete list?
:::
::: solucao
(a) Yes: it follows from the first axiom. (b) No: if it did, it would be a person, and it is a room. It is a guaranteed "no", without closing the world. (c) Unknown: nothing prevents another person from running it too. (d) Unknown: no axiom speaks of the target of `runs`.

With a complete list, (c) becomes "yes" and (d) becomes "no", since no record says that Guitar is a workshop. Case (d) shows the risk of closing early: the answer "no" is false in real life and was born of a missing registration.
:::

::: exercicio Marking types by hand
Axioms: every Assistant is a Person; every Assistant accompanies some Child; whoever accompanies a Child is a Carer; whoever is a Person and a Carer is an EmergencyContact. Apply the four-form method starting from Assistant. Then say why it does not follow that every EmergencyContact is an Assistant.
:::
::: solucao
$S(\text{Assistant})$ starts with Assistant. Form 1: Person goes in. Form 3: the link (Assistant, Child) goes into `accompanies`. Form 4: Child is in $S(\text{Child})$, so Carer goes in. Form 2: Person and Carer are there, so EmergencyContact goes in. Nothing else changes.

$S(\text{EmergencyContact})$ contains only its own name. In the world made of names, the thing EmergencyContact is not an Assistant, and that is a counterexample. In words: the axioms say what makes someone an emergency contact, and not that this is the only way.
:::

::: exercicio The missing rule
Write, in SQL, a third validation rule for the experiment in this lesson: no workshop may have two rooms. Does it make sense in the open world?
:::
::: solucao
```sql rodar
CREATE TABLE fact (
  source VARCHAR, verb VARCHAR, target VARCHAR);
INSERT INTO fact VALUES
  ('Guitar', 'takes_place_in', 'Room 2'),
  ('Guitar', 'takes_place_in', 'Room Two'),
  ('Pottery', 'takes_place_in', 'Room 1');

SELECT source, count(DISTINCT target) AS rooms
FROM fact WHERE verb = 'takes_place_in'
GROUP BY source HAVING count(DISTINCT target) > 1;
```
In validation, two names count as two rooms, and the workshop is returned as an error. In OWL, the axiom "at most one room" would lead to another conclusion: Room 2 and Room Two are **the same room**. Without the declaration that the names refer to different things, that is the correct deduction. Here, by chance, it is the truth: someone wrote the name in full.
:::

::: exercicio The smallest model that answers everything
Each question $q$ requires a set of relationships $R_q$, and only one. (1) Prove that there is a unique smallest model that answers them all. (2) Now suppose that a question can be answered by alternative paths: "how do I contact her?" works with a telephone **or** with an email address. Show that the smallest model may not be unique.
:::
::: solucao
(1) Let $U$ be the union of the $R_q$. $U$ answers them all, since it contains each $R_q$. If $M$ answers them all, then $R_q \subseteq M$ for every $q$, hence $U \subseteq M$. So $U$ is contained in every sufficient model: it is the smallest, and unique.

That is what the challenge in the lesson calculates. `used` is $U$, and `model - used` is what is left over.

(2) One question, with the alternatives {telephone} and {email}. There are two smallest models, of size 1. With many questions of this kind, finding the smallest is the problem of choosing a set that touches every list of alternatives, known as minimum hitting set, hard in the general case. The design lesson: alternatives in a question are a **decision** to be taken with whoever asked, and not a detail for the program to settle.
:::

::: exercicio Qualifying level: choosing what fits the budget
There is time to maintain only $k$ relationships. Each question requires a set of them. We want to answer as many questions as possible. (1) Show, with an example, that adding at each step the relationship that most increases the number of questions answered can end up far from the best. (2) Prove that deciding whether at least $t$ questions can be answered with $k$ relationships is NP-complete. (3) What does that change in your work?
:::
::: solucao
(1) The program compares the step-by-step choice with the full search.
```python rodar
from itertools import combinations

questions = {
    "what is the phone number": {"has_phone"},
    "how much is it": {"has_price"},
    "what colour is the room": {"has_colour"},
    "who teaches whom": {"runs", "attends"},
    "who uses each room": {"attends", "takes_place_in"},
    "who needs the key": {"runs", "takes_place_in"},
    "whom to tell if the room shuts": {
        "runs",
        "attends",
        "takes_place_in",
    },
}
relations = sorted(set().union(*questions.values()))


def answered(model):
    return [q for q, needs in questions.items() if needs <= set(model)]


def greedy(budget):
    model = set()
    while len(model) < budget:
        rest = [r for r in relations if r not in model]
        model.add(max(rest, key=lambda r: len(answered(model | {r}))))
    return model


for budget in range(1, len(relations) + 1):
    best = max(
        combinations(relations, budget),
        key=lambda m: len(answered(m)),
    )
    print(
        budget,
        "relations:",
        "best",
        len(answered(best)),
        "| greedy",
        len(answered(greedy(budget))),
    )
```
With three relationships, the step-by-step choice takes phone, price and colour, which yield one question each, and answers 3. The three relationships `runs`, `attends` and `takes_place_in` yield nothing on their own, and together they answer 4. With four or five relationships the gap is two questions. The gain lies in the combination, and whoever looks one step at a time does not see it.

(2) The problem is in NP: given the set of $k$ relationships, the questions contained in it can be counted in polynomial time.

For the hardness, we start from the clique problem, which is NP-complete: given a graph $G$ and a number $k$, are there $k$ vertices all linked to one another? Create a relationship for each vertex of $G$ and, for each edge $\{u, v\}$, a question that requires $u$ and $v$. Ask for $t = k(k-1)/2$ questions with $k$ relationships. The construction is polynomial.

If $G$ has a clique of size $k$, choose the relationships of its vertices: the $k(k-1)/2$ edges between them are answered questions. In the other direction, suppose that $k$ relationships, or fewer, answer $t$ questions. The answered questions are edges between the chosen vertices. Among $j$ vertices there are at most $j(j-1)/2$ edges, so $j = k$ and all the edges exist. The vertices form a clique. $\blacksquare$

(3) There is no quick recipe that always finds the best, unless P = NP. In practice, lists of questions have dozens of relationships, and good search programs cope with sizes like that. The larger gain comes from elsewhere: group the questions that share relationships and decide by group. Giving each question a weight, for the decision it supports, does not make the problem any lighter and improves the answer.
:::

## A piece of research that fits in four weeks
**Question.** In your setting, how many questions does a second person add, and how many of them change the model?

**Why it matters.** The study we found with independent lists has two people, one request and one domain [@alharbi2025]. It does not measure the effect of the new questions on the model.

**Method.**
1. Week 1: choose a real, short request. Invite four people: two who know the work and two who know the data. Each writes questions alone, for 40 minutes.
2. Week 2: two people merge the questions with the same meaning, separately, and record when they disagree. Calculate the overlap of each pair and Chapman's estimate.
3. Week 3: build the model with the first list. Add one list at a time, in different orders, and count new types and relationships.
4. Week 4: take the unanswered questions to whoever decides, and record how many would change a decision.

**Threats.** Four people are not a sample. Whoever merges the questions influences the overlap. And questions written under observation tend to be better behaved than those of a bad day at work.

**What would change the conclusion.** If the second list brings many questions and no new relationship, the diversity lies in the wording, and one attentive person would be enough.

# lembrar
## What is proved, what was measured and what is choice
| Claim | What kind it is | How far it holds |
|---|---|---|
| New facts do not remove certain answers | theorem | open world, classical logic |
| The four-form method stops and gets it right | theorem | axioms of the four forms |
| Choosing relationships on a budget is NP-complete | theorem | worst case |
| 131 of 234 questions became a query | measurement | five ontologies, one group of authors |
| Two people coincide in 15.3% of the questions | measurement | one request, similarity cut-off of 0.75 |
| A wrong suggestion lowers accuracy by 28 points | measurement | 19 people, 20 questions |
| "Start with the questions" | recommendation of method | supported by practice and opinion; no experiment comparing it |

The last row deserves honesty. Competency questions have been recommended for three decades. Those who use them report benefits: 92.1% say that they help to define the scope and 82.5% that they help with evaluation [@monfardini2023, p. 10]. A report from people who have already chosen to use something is not proof of effect, and the authors ask for the method to be compared with other ways of gathering requirements [@monfardini2023, p. 12 and 16]. The closest thing to an experiment that we read is about writing tests before the axioms: in a user study, those who used the testing tool made fewer errors and spent less time than with the usual editor [@keet2018, abstract]. It compares tools; it does not compare working with questions and working without them.

::: debate One large ontology for everyone or several small ones?
Guarino argues for agreeing on a common upper level, since joining local ontologies can produce apparent agreement [@guarino1998, p. 7]. The practice of autonomous teams goes the other way: each context with its own model and explicit translations between them, as in the lesson [aula:contexto2].

The two positions answer different costs. The common level pays off when many sources have to be consulted **together**, and the price is a long negotiation. Local models pay off when each team changes quickly, and the price is maintaining the translations. Competency questions help you decide: count how many cross more than one team. If they are few, translate. If they are the majority, negotiate the common level only with the types that they mention.
:::

## Open problems and how to attack them
::: aberto What is a good question?
Alharbi and colleagues record that there is no consensus on a definition of quality for competency questions, and that is why they measure several characteristics [@alharbi2025, p. 5]. Keet and Khan say that it is still unclear what an exemplary question would look like [@keet2024, p. 2].

*How to investigate.* Take finished projects, with the original questions and the history of the model. Measure whether characteristics of the question, such as length, vagueness and number of relationships, anticipate later changes in the model. *Threat:* projects that publish their questions are the best organised ones. *It would change the conclusion:* if no characteristic of the text anticipates anything, the quality lies in the conversation that produced the question, and not in the sentence.
:::

::: aberto From vocabulary to structure
In the test with nine language models, the names of types were recovered with a mean F1 of 59.7%, and the deduced hierarchy with 16.7% [@li2026, p. 11]. The authors point to three weaknesses: shallow hierarchies, unstable relationships and questions half served [@li2026, p. 12].

*How to investigate.* Give the model, instead of another go, the report of which questions failed and for want of which part. Compare with the same number of blind attempts. *Threat:* the ontologies in the test are public and may have been seen in training. *It would change the conclusion:* an equal gain in both groups would show that the effect comes from trying more times.
:::

::: aberto The meaning of rules that mention themselves
There is no agreement on the semantics of recursive SHACL [@ahmetaj2025, p. 2]. There are different proposals, and they may disagree about the same graph.

*How to investigate.* Gather real recursive rules and check in how many the proposals diverge. *Threat:* whoever knows that recursion is undefined avoids writing it, and the collection ends up small. *It would change the conclusion:* if they almost never diverge in real cases, the choice can be made by running cost.
:::

## How to go on studying
Read the ten-page paper by Grüninger and Fox first, and redo the procedure with a subject of your own. For the logic, the introduction by Krötzsch, Simančík and Horrocks assumes no prior knowledge [@krotzsch2012]. Maria Keet's open book has exercises and the evaluation methods [@keet2020]. Then choose: Guizzardi's thesis, if your doubt is what each type means [@guizzardi2005]; or the paper that compares the three rule languages for graphs, if your doubt is how to validate [@ahmetaj2025].

The next step in the course is in [aula:grafoconhecimento]. With the types and verbs agreed here, what remains is to keep who did what, when, and to ask about paths.
