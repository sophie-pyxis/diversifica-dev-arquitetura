# ideia
## An edge is thin when everything it does could be undone
You have seen that the edge translates and the core decides. What is missing is a definition that lets you check this in code you have never read.

::: definicao Edge and core
A **core** is a function $f$ that takes a request already understood, from a set $D$, and returns a decision. An **edge** $i$ is made of two translations. The reading $\ell_i$ turns whatever arrived on the channel (address text, terminal arguments, a dictionary) into an element of $D$, or refuses it. The presentation $a_i$ turns the decision into the form the channel understands. The edge is **thin** when the whole channel is the composition $a_i \circ f \circ \ell_i$ and neither $\ell_i$ nor $a_i$ depends on the rule.
:::

In the lesson's program, the set $D$ is the pair of age and adult. The web route's reading is FastAPI's conversion. The command's reading belongs to `argparse`. The tool has almost no reading at all: it opens the dictionary and passes it on. Remember that "almost none", because it will produce a real failure further on.

The definition gives you a test you can run in your head. Change the rule from 12 to 10 years old. If any line of $\ell_i$ or $a_i$ has to change, the rule has leaked.

## Three authors reach the same boundary through different fears
The idea of separating the rule from whoever triggers it is old, and each author defends it for a reason. The reason changes what each would accept leaving in the edge.

**Cockburn fears being unable to test or automate.** In his 2005 text he describes business logic seeping into the interface and lists three costs: tests come to depend on visual details, a system driven by people cannot become a batch run, and another program cannot drive it [@cockburn2005]. He also notes that creating one more layer with a promise to put no rules in it tends to fail, because nothing detects the broken promise.

**Fowler fears duplication.** The pattern he calls a service layer starts from a fact: enterprise systems have several entrances (screens, data loaders, integrations) that need the same operations. Writing the interaction in each one repeats a great deal of code. The service layer defines the boundary and the set of available operations, and it also controls the transaction [@fowlerservice].

**Evans fears losing sight of the model.** When domain code is spread across the screen and the database, a superficial change to the interface can alter a rule, and changing a rule means tracing screen and database code. The goal he puts above the others is isolation, and he says himself that hexagonal architecture may serve as well as layers, or better [@evans2015, p. 10].

| Author | What hurts | The question they would ask of your code |
|---|---|---|
| Cockburn | You cannot drive it without the screen | Can a test ask for this without opening anything? |
| Fowler | The same interaction written many times | How many entrances repeat these steps? |
| Evans | The rule disappears among the rest | Where do I read this whole rule? |

All three agree with the design in this lesson, and the difference shows in the borderline cases. Opening and closing the transaction is core for Fowler. On a strict reading of Evans, it is an application task, and the domain should not know about it. In practice, many systems have two parts inside what this lesson calls the core: the operation (fetch, decide, save) and the pure rule. The lesson [aula:hexagonal] deals with the lower side, the one facing the database. Here it is the upper side that matters.

## Disagreement between channels has two causes
The definition lets you prove something useful to anyone investigating a defect.

::: teorema Parity between thin edges
Suppose edges $i$ and $j$ are thin and use the same version of the core $f$, with the same data. If the inputs $x$ and $y$ are read as the same request, $\ell_i(x) = \ell_j(y)$, then the two channels take the same decision.
:::

::: demonstracao
Call the shared request $d$. Channel $i$ computes $f(\ell_i(x)) = f(d)$ before presenting it. Channel $j$ computes $f(\ell_j(y)) = f(d)$. Since $f$ is the same function, with the same data, the two decisions are equal. Presentation changes the form and, because it does not depend on the rule, it does not change the decision.
:::

The result looks small. Its value lies in the reverse: **if two channels disagree, then either some edge is not thin, or the readings diverged, or the version and data of the core were not the same.** The third possibility vanishes when everything is released together, which is the price accepted in this lesson's decision. Two remain, and they call for different repairs:

- **A repeated rule.** Somebody copied the decision into the edge. This is the failure in this lesson's "break it" part.
- **A divergent reading.** Nobody copied anything. The same text became two different requests.

The first is famous. The second goes unnoticed, because anyone hunting for a repeated `if` will not find it. The public CWE catalogue of weaknesses gives it a name, interpretation conflict: two products handle the same input in different ways, and one of them acts on a wrong idea of the other's state [@cwe436].

```svg alt="At the top, the same age 12 goes through the rule 12 or over and through the copy over 12, and the answers are allowed and refused. At the bottom, the same text false is read as no and as yes before it reaches a single rule" legenda="Two illnesses with the same symptom. At the top, the rule was written twice. At the bottom, there is one rule and the difference arose before it, in the reading."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#facc15">repeated rule</text><rect x="12" y="40" width="92" height="44" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="58.0" y="67.5" font-size="15" text-anchor="middle" fill="#e6edf3">age 12</text><rect x="12" y="104" width="92" height="44" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="58.0" y="131.5" font-size="15" text-anchor="middle" fill="#e6edf3">age 12</text><rect x="140" y="40" width="110" height="44" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="195.0" y="67.5" font-size="15" text-anchor="middle" fill="#e6edf3">rule ≥ 12</text><rect x="140" y="104" width="110" height="44" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="195.0" y="131.5" font-size="15" text-anchor="middle" fill="#e6edf3">copy &gt; 12</text><rect x="290" y="40" width="98" height="44" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="339.0" y="67.5" font-size="15" text-anchor="middle" fill="#e6edf3">allowed</text><rect x="290" y="104" width="98" height="44" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="339.0" y="131.5" font-size="15" text-anchor="middle" fill="#e6edf3">refused</text><path d="M104 62L129.0 62.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#6aaeff" transform="translate(129.0 62.0) rotate(0.0)"/><path d="M250 62L279.0 62.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(279.0 62.0) rotate(0.0)"/><path d="M104 126L129.0 126.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#6aaeff" transform="translate(129.0 126.0) rotate(0.0)"/><path d="M250 126L279.0 126.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(279.0 126.0) rotate(0.0)"/><path d="M12 170H388" stroke="#94a3b8" stroke-dasharray="6 6" stroke-width="2"/><text x="200" y="196" font-size="15" text-anchor="middle" fill="#facc15">divergent reading</text><rect x="12" y="212" width="92" height="44" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="58.0" y="239.5" font-size="15" text-anchor="middle" fill="#e6edf3">&quot;false&quot;</text><rect x="12" y="272" width="92" height="44" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="58.0" y="299.5" font-size="15" text-anchor="middle" fill="#e6edf3">&quot;false&quot;</text><rect x="140" y="212" width="110" height="44" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="195.0" y="239.5" font-size="15" text-anchor="middle" fill="#e6edf3">reads: no</text><rect x="140" y="272" width="110" height="44" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="195.0" y="299.5" font-size="15" text-anchor="middle" fill="#e6edf3">reads: yes</text><rect x="290" y="212" width="98" height="104" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="339.0" y="260.0" font-size="15" text-anchor="middle" fill="#e6edf3">one</text><text x="339.0" y="279.0" font-size="15" text-anchor="middle" fill="#e6edf3">rule</text><path d="M104 234L129.0 234.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#6aaeff" transform="translate(129.0 234.0) rotate(0.0)"/><path d="M250 234L279.0 234.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(279.0 234.0) rotate(0.0)"/><path d="M104 294L129.0 294.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#6aaeff" transform="translate(129.0 294.0) rotate(0.0)"/><path d="M250 294L279.0 294.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(279.0 294.0) rotate(0.0)"/></svg>
```

## Neighbours that get confused with a thin edge
**A thin edge is not an idle edge.** Reading an input well may take dozens of lines. What sets the thickness is the presence of the rule, and not the line count.

**A single core is not a single service.** A core can be a library used by three programs. Turning it into a service is another decision, with a price that the lesson [aula:chamardireto] works out.

**Validating is not deciding.** "The age must be a whole number" is form. "Anyone under 12 needs an adult" is a rule. Between the two there is a grey area: is "the age cannot be negative" form or rule? The line-by-line part gives a criterion.

# imagine
## The board on the wall gets the rule right and hides the reading
The swimming pool picture is right on the main point: one board, consulted by everyone, does not go stale in one corner.

It hides the other half of the problem. Imagine that the phone line hears "he turns 12 on Saturday", that the gate asks for a document and that the kiosk has a button from 0 to 99. All three look at the same board and can still answer differently, because they understood different ages. The board guarantees the rule. Nobody there guarantees the listening.

It misleads on one more point. In the building there is a person at each post, with enough sense to wonder at an age of 200. In the program, the edge accepts whatever you told it to accept.

# preveja
## "Three programs that use `int` understand the same numbers"
This guess is reasonable and wrong. The readings of the web route and the command both promise a whole number. Before running it, say which of these six texts both accept: `11`, ` 11` with a space, `1_1`, `11.0`, `١١` (eleven in Arabic-Indic digits) and `11 years`.

```python rodar
import argparse
from pydantic import TypeAdapter, ValidationError

page = TypeAdapter(int)
parser = argparse.ArgumentParser(exit_on_error=False)
parser.add_argument("age", type=int)


def through_page(text):
    try:
        return page.validate_python(text)
    except ValidationError:
        return "refuses"


def through_command(text):
    try:
        return parser.parse_args([text]).age
    except argparse.ArgumentError:
        return "refuses"


print("text       page     command")
for text in ["11", " 11", "1_1", "11.0", "١١", "11 years"]:
    print(f"{text!r:<10} {through_page(text)!s:<8} {through_command(text)}")
```

They agree on four and disagree on two. The web route accepts `11.0` and refuses `١١`. The command does the opposite. Both accept `1_1` as eleven, which surprises anyone who has never seen Python treat the underscore as a digit separator.

Neither is faulty. The documentation for Pydantic, the library FastAPI uses to read parameters, publishes a table of conversions in lax mode and in strict mode [@pydantictabela]. `argparse` calls the function you gave it, here Python's `int`. They are two grammars for "whole number", and nobody on the project chose either of them.

## "The false value arrives as false"
Now the adult field. The web route reads a text. The agent's tool receives a dictionary and opens it with `**`, as in the lesson's program. An 11-year-old child is alone, and the text says so.

```python rodar
from pydantic import TypeAdapter, ValidationError


def may_swim(age, with_adult=False):
    return age >= 12 or with_adult


def through_page(text):
    try:
        return bool(may_swim(11, TypeAdapter(bool).validate_python(text)))
    except ValidationError:
        return "refuses"


def through_tool(text):
    return bool(may_swim(**{"age": 11, "with_adult": text}))


for text in ["true", "false", "no", "nope"]:
    print(f"{text!r:<8} page: {through_page(text)!s:<7} tool: {through_tool(text)}")
```

Read the second line. The text `"false"` makes the web route refuse entry and makes the tool **let the child in**. The reason: in Python, any text that is not empty counts as true in an `or`. The rule is the same, it lives in one place, and the answer is the opposite of the right one.

The `argparse` documentation warns of the same trap: using `bool` as a converter turns `"False"` into `True`, because only empty text becomes false [@argparse]. A language model that fills the field with the text `"false"`, rather than the boolean value, falls into exactly this. The lesson's short program has this defect: it trusts that the types in the dictionary are already right. The line-by-line part repairs it.

# rodar
## How long three identical copies last
The short part says that a forgotten copy goes stale. You can put numbers on that, with a small model that is honest about what it assumes.

There are $c$ channels, one of them holds the original and the other $c - 1$ have a copy of the rule. At each change to the rule, the team forgets each copy with probability $q$, with no link between one lapse and another, and never goes back to fix it. The chance that all channels still agree after $m$ changes is

$$ P(c, m) = (1 - q)^{(c-1)\,m} $$

```python rodar
def in_step(channels, forgets, changes):
    return (1 - forgets) ** ((channels - 1) * changes)


print(" changes 2 channels 3 channels 5 channels")
for changes in (1, 5, 10, 20):
    row = [f"{in_step(c, 0.05, changes):>10.0%}" for c in (2, 3, 5)]
    print(f"{changes:>8}", *row)
```

With 5% forgetting, a number invented for the sum, three channels still agree after ten changes in 36% of cases. The exponent shows the part that does not depend on the number chosen: channels and changes **multiply**. Adding a channel to a rule that changes all the time costs more than adding it to a rule that stands still.

The model is pessimistic on one point, because teams do find and fix copies. It is optimistic on another, because it assumes somebody knows how many copies exist.

## What has been measured in real systems
**Between the page and the server.** Alkhalaf and colleagues built a tool that turns the browser's validation and the server's into automata and compares the two. Of the seven applications, one had two inputs where the server accepted text that the page refused, which is the dangerous case. Mismatches of the other kind, where the page accepts something the server refuses, passed two hundred, and 141 came from one application that validated nothing on the page [@alkhalaf2012, p. 9]. The study is small and its authors call it preliminary.

**Between the phone app and the server.** Mendoza and Gu took 10,000 free apps, extracted the input rules each app enforces and built requests that broke them. They flagged 4,562 apps. In a sample of a thousand invalid requests, one per flagged app, 884 were accepted by the server [@mendoza2018, p. 9]. Read the number with care: it holds for apps **already flagged**, and an accepted request does not prove that harm was done. What it shows is that the rule lived only on the screen.

**Between the application and the database.** Yang and colleagues studied 12 well-known applications built with Ruby on Rails. Among 114 real problems linked to data constraints, 21% arose from different constraints in different places. In the current versions, their tools found 133 cases where the application and the database set limits that contradicted each other [@yang2020, p. 1]. Not every contradiction is equal: in 84 of them the application was the stricter side, which may even be deliberate, and in 4 it was the database, the case in which a person fills in an allowed field and gets a failure [@yang2020, p. 9]. The authors conclude that inconsistency is probably inevitable if it depends on manual effort [@yang2020, p. 5].

Three pieces of research, three pairs of channels, the same shape: two validations that should have been one. None of them measured agent edges, which are the newest channel.

## The agent is the edge where the copy lives in a text
When an agent's tool does not check the rule, the team usually writes the rule in the model's instructions. It is a copy like the others, with one difference: it is written in prose, and whoever carries it out gets it right with some probability.

The τ-bench test set simulates customer service in a shop and in an airline. The agent receives the policy as text, along with a set of tools. Some restrictions are programmed into the tools. Others are not, and depend on the agent [@yao2024, p. 3]. In a manual analysis of failures by the best model of the time in the shop, a quarter were wrong decisions with respect to the policy [@yao2024, p. 7-8].

A 2026 study isolated what matters to this lesson. Reddy, Challaram and Basu separate two kinds of tool: the **permissive** one, which executes any well-formed call, and the one that **enforces its own conditions**. In the airline domain, with permissive tools, 78% of the failures of a cheap model were wrong, silent states: the tool did what was forbidden and nobody raised an error. Placing a deterministic check before the write raised success from 29.6% to 42.0%. In the shop domain, where the tools already protect themselves, the same idea did not help [@reddy2026, p. 1].

Two details of the study deserve attention. The first is consistency. When five successes out of five attempts at the same task are required, the model alone falls from 29.6% to 8.0%, and with the checks it stays at 26.0% [@reddy2026, p. 5]. Anyone who tested once and saw it work has not tested. The second is the lie. In a task where the person gives a false reason for cancelling, the version with the check got 16 out of 16 right, and the version without it at most 1 out of 16 [@reddy2026, p. 5]. A conversation can persuade a model. It cannot persuade a database query.

Their recommendation for that second case is this lesson's thesis, arriving from another field: skip the redundant check, or put the policy inside the tool [@reddy2026, p. 6]. The limits matter too. There is only one positive domain, with one main model, and the authors report that one of the four checks was right in 5% of its firings. A deterministic rule that is wrong is wrong every time.

```svg alt="Two paths side by side. On the left, the agent asks for something forbidden, the tool executes it and a wrong state is left with no warning. On the right, the tool checks the rule, refuses, explains and nothing changes" legenda="The same wrong request, two tools. Compare what is left at the end of each column: an error nobody sees, or a refusal that can be put right."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="100" y="26" font-size="15" text-anchor="middle" fill="#fb8b8b">permissive</text><text x="300" y="26" font-size="15" text-anchor="middle" fill="#34d399">self-enforcing</text><path d="M200 14V256" stroke="#94a3b8" stroke-dasharray="6 6" stroke-width="2"/><rect x="20" y="42" width="160" height="42" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="100.0" y="68.5" font-size="15" text-anchor="middle" fill="#e6edf3">agent asks wrongly</text><path d="M100 84L100.0 103.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#c084fc" transform="translate(100.0 103.0) rotate(90.0)"/><rect x="220" y="42" width="160" height="42" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="300.0" y="68.5" font-size="15" text-anchor="middle" fill="#e6edf3">agent asks wrongly</text><path d="M300 84L300.0 103.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#c084fc" transform="translate(300.0 103.0) rotate(90.0)"/><rect x="20" y="114" width="160" height="42" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="100.0" y="140.5" font-size="15" text-anchor="middle" fill="#e6edf3">executes</text><path d="M100 156L100.0 175.0" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#fb8b8b" transform="translate(100.0 175.0) rotate(90.0)"/><rect x="20" y="186" width="160" height="62" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="100.0" y="213.0" font-size="15" text-anchor="middle" fill="#e6edf3">wrong state,</text><text x="100.0" y="232.0" font-size="15" text-anchor="middle" fill="#e6edf3">no warning</text><rect x="220" y="114" width="160" height="42" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="300.0" y="140.5" font-size="15" text-anchor="middle" fill="#e6edf3">checks the rule</text><path d="M300 156L300.0 175.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#34d399" transform="translate(300.0 175.0) rotate(90.0)"/><rect x="220" y="186" width="160" height="62" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="300.0" y="213.0" font-size="15" text-anchor="middle" fill="#e6edf3">refuses, explains;</text><text x="300.0" y="232.0" font-size="15" text-anchor="middle" fill="#e6edf3">nothing changed</text></svg>
```

# linhas
## Where form ends and the rule begins
The line between reading and deciding needs a criterion that two people would apply in the same way. This one is the lesson's own, assembled from the authors cited:

1. **Who would change this?** If the answer is a by-law, a contract or the business side, it is a rule and goes in the core.
2. **Does it hold for a channel that does not exist yet?** If so, it is a rule. If it depends on the channel being a terminal or a page, it is edge.
3. **Would the core go wrong without this?** If a request that skipped the check led the core to an absurd decision, the core must check, even if the edge already has.

"The age cannot be negative" passes test 2 and test 3. That is why the solution to the lesson's challenge puts it in the core, with an error of its own. "The text must become a number" fails test 2: a channel that already receives numbers does not need it.

The third test has a cost worth admitting. It allows the same condition of **form** to be checked twice: by the edge, to answer well; by the core, to protect itself. This is not the dangerous copy as long as the edge's check is derived from the same definition. The dangerous copy is the one written by hand somewhere else.

## Read everything before deciding anything
Security research has a name for the thick edge. Momot, Bratus, Hallberg and Patterson call it shotgun parsing: the habit of mixing input checks with processing, in the hope that one of them will catch the bad case. The program loses the ability to refuse invalid input before acting [@momot2016, p. 3]. Their recommendation is to recognise the whole input first and only then let the application logic begin [@momot2016, p. 5].

They tried the idea on a real case. Of the 47 vulnerabilities recorded in the OpenSSL cryptography library between January 2015 and June 2016, they estimate that 35 would have been avoided by a better design of input reading [@momot2016, p. 2]. The classification was made by the authors of the proposal themselves, so read it as an order of magnitude.

The example closest to this lesson is Android's. One part of the installer checked the package's signature, another part installed it, and the two read the compressed file with different programs. It was possible to build a package that the first approved and from which the second installed something else. The repair ended up including reading packages with the same reader [@momot2016, p. 4]. The security rule was right all along. It was the reading that was double.

The same work explains why comparing two readings is hard in general. Deciding whether two context-free grammars describe the same language is a problem with no general algorithm. For the deterministic class, equivalence is decidable [@momot2016, p. 3-4]. Translated to our case: if your input is a handful of fields with types and limits, you can compare channels in full, and that is what Alkhalaf and colleagues did with automata. If your input is an invented mini-language, perhaps nobody can prove that two readers agree. It is a strong argument for inputs that are small and uninventive.

## The request as a type: one reading for every edge
The repair for a divergent reading is the same as for a repeated rule: write it once. The request becomes a type, with limits, and each edge only hands values to it.

```python rodar
from pydantic import BaseModel, ConfigDict, Field, ValidationError


class Request(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid", frozen=True)
    age: int = Field(ge=0, le=130)
    with_adult: bool = False


def may_swim(request):
    return request.age >= 12 or request.with_adult


def tool(arguments):
    try:
        request = Request(**arguments)
    except ValidationError as error:
        fields = sorted({str(e["loc"][0]) for e in error.errors()})
        return f"please correct: {', '.join(fields)}"
    return "allowed" if may_swim(request) else "needs an adult"


print(tool({"age": 11}))
print(tool({"age": 11, "with_adult": "false"}))
print(tool({"age": True}))
print(tool({"age": 11, "i_am_the_coordinator": True}))
```

Three choices in this type deserve comment.

**Strict.** `strict=True` turns off the courtesy conversions. The text `"false"` is refused, and not interpreted. `True` in place of the age is refused as well, even though Python treats `True` as the number 1.

**Closed.** `extra="forbid"` refuses fields nobody asked for. Without it, an argument invented by the model vanishes in silence, and the person thinks it had an effect.

**The answer says what to correct.** The MCP protocol separates two errors. A protocol error points to a malformed request. An execution error comes back as a result, marked as an error, with information that lets the model correct itself and try again; validation and business errors belong here [@mcptools]. The same specification obliges the server to validate every input and to have access control.

The terminal and web edges receive text, and a strict type would refuse the text `"11"`. They go on converting, and that conversion is their legitimate work. What changes is that the result passes through the same `Request`. The tolerance becomes explicit, in one place per channel, and never reaches the core.

::: debate Tolerating input: virtue or debt?
The internet's classic maxim is to be strict in what you send and tolerant in what you receive. RFC 9413, from the Internet Architecture Board, recognises its part in the early network and describes the cost: tolerating the unexpected puts off the work of resolving the incompatibility, and putting it off can raise the final bill, because implementations drift apart [@rfc9413]. Momot and colleagues are harsher and count the permissive processing of invalid input among the causes of vulnerabilities [@momot2016, p. 2].

Who is right depends on who controls the two sides. If you release both the edge and the client, tolerance buys nothing: fix the client. If the client belongs to another company and already exists, refusing breaks real people's work. In that case, tolerance is a decision with an end date, written in that channel's edge. This reconciliation is the lesson's, not the works'.
:::

## The answer is a translation too, and it loses information
Presentation gets less attention than reading, and it goes wrong too. The lesson's program returns 1 for "not allowed". In the challenge, 2 means an invalid request. That separation has a precedent: the POSIX standard says that the `grep` command ends with 0 when it found something, 1 when it did not and a number greater than 1 when there was an error [@posixgrep].

The distinction no edge can afford to lose is between **"the answer is no"** and **"I could not answer"**. If both become the same code, whoever automates on top treats a database outage as a child turned away, or the reverse.

| Situation in the core | Web route | Command | Agent's tool |
|---|---|---|---|
| Allowed | 200, `true` | 0 | "allowed" |
| Not allowed | 200, `false` | 1 | "needs an adult" |
| Invalid request | 422 | 2 | an error naming the field to correct |
| A defect of ours | 500 | another number, above 2 | an error with no internal details |

Losing the explanation is a measured defect too. In the study of the 12 applications, 20 of the 114 problems were about delivery: the rule worked, and the edge did not say why. In 12 of them, somebody had replaced the specific message with a generic one [@yang2020, p. 8]. In one case, a person publishing a long text was told "failed to post", while the core knew the maximum length all along.

The second row usually starts an argument: should the web route return 403? Here, no. The question was "may they enter?", and the answer "no" is a successful query. It would be 403 if the person asking had no right to ask the question.

## A test that reads the structure, not the result
Cockburn complained that nothing detects the broken promise. Today such a mechanism fits in a few lines. The program below reads the code as a tree, without executing it, and looks for three signs: what each module imports, whether it calls the rule and whether it compares something with a fixed number.

```python rodar
import ast

core = """
def may_swim(age, with_adult=False):
    return age >= 12 or with_adult
"""
good_edge = """
from core import may_swim
def tool(request):
    return "allowed" if may_swim(**request) else "needs an adult"
"""
edge_with_copy = """
from core import may_swim
def tool(request):
    if request["age"] > 12:
        return "allowed"
    return "needs an adult"
"""


def signs(code):
    tree = ast.parse(code)
    brings = {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
    calls = {
        n.func.id
        for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
    }
    numbers = [
        n.comparators[0].value
        for n in ast.walk(tree)
        if isinstance(n, ast.Compare) and isinstance(n.comparators[0], ast.Constant)
    ]
    return brings, "may_swim" in calls, numbers


for name, code in [("core", core), ("good edge", good_edge), ("edge with a copy", edge_with_copy)]:
    brings, calls, numbers = signs(code)
    print(f"{name}: imports {sorted(brings)}, calls the rule: {calls}, compares with {numbers}")
```

The third line gives the copy away by two signs: the edge imports the rule without calling it, and it compares with 12 on its own account. This is a heuristic. An edge may compare with a number for a legitimate reason, and a copy may hide in a table. Use it to call someone to look, with a written list of exceptions.

The reason to leave it running all the time comes from a Brazilian study. In a doctoral thesis at the Federal University of Campina Grande, Brunet followed violations of architecture rules across the versions of four open source systems. Part of what was fixed came back: 11%, 20% and 23% of the violations fixed in three of them, and 94% in the fourth, Ant [@brunet2014, p. 43]. Fixing it once does not close the matter.

# quebre
## The test that walks past the error
The `> 12` in place of `>= 12` is wrong for one number only. Which tests catch it?

::: teorema Two points guard a limit
Consider rules of the kind "age $\ge k$", with $k$ a whole number, and the correct rule with $k = c$. The pair of tests $\{c-1,\ c\}$ tells the correct rule from all the others. And any set of tests that tells the correct rule from all the others contains $c-1$ and $c$.
:::

::: demonstracao
Sufficiency. If $k > c$, the wrong rule refuses age $c$, which the correct one accepts. If $k < c$, then $k \le c-1$, and the wrong rule accepts $c-1$, which the correct one refuses. In both cases, one of the two tests disagrees.

Necessity. The rule with $k = c+1$ differs from the correct one at a single age, $c$. Without testing $c$, it passes. The rule with $k = c-1$ differs from the correct one only at $c-1$. Without testing $c-1$, it passes.
:::

The `> 12` is the rule with $k = 13$, so the theorem covers it. The program checks four wrong copies against three choices of test and works out the odds of drawing blindly.

```python rodar
def disagree(copy, ages):
    return any((age >= 12) != copy(age) for age in ages)


copies = {
    "age > 12": lambda i: i > 12,
    "age >= 11": lambda i: i >= 11,
    "age >= 10": lambda i: i >= 10,
    "age >= 18": lambda i: i >= 18,
}
tests = {"8 and 30": [8, 30], "11 and 13": [11, 13], "11 and 12": [11, 12]}

for name, ages in tests.items():
    found = [c for c, rule in copies.items() if disagree(rule, ages)]
    print(f"testing with {name}: catches {len(found)} of {len(copies)}", found)

for how_many in (10, 69, 230):
    print(how_many, "random ages:", f"{1 - (99 / 100) ** how_many:.0%} chance of hitting 12")
```

Testing with ages 8 and 30 looks careful, one on each side, and catches none. Drawing ages from 0 to 99, you need 69 to have an even chance of hitting 12. **The limit belongs to the rule, so whoever knows the limit writes the test, and it holds for every edge.**

```svg alt="Two rows of ages from 7 to 18. In the correct rule, the circles are filled from 12 upwards. In the copy, from 13. A yellow rectangle marks 12, the only column that differs" legenda="A filled circle means the person may enter. The two rows match at every age except in the marked column."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="14" y="40" font-size="15" text-anchor="start" fill="#34d399">rule: 12 or over</text><circle cx="28" cy="66" r="11" fill="#0f1419" stroke="#34d399" stroke-width="2.5"/><circle cx="59" cy="66" r="11" fill="#0f1419" stroke="#34d399" stroke-width="2.5"/><circle cx="90" cy="66" r="11" fill="#0f1419" stroke="#34d399" stroke-width="2.5"/><circle cx="121" cy="66" r="11" fill="#0f1419" stroke="#34d399" stroke-width="2.5"/><circle cx="152" cy="66" r="11" fill="#0f1419" stroke="#34d399" stroke-width="2.5"/><circle cx="183" cy="66" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="214" cy="66" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="245" cy="66" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="276" cy="66" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="307" cy="66" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="338" cy="66" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="369" cy="66" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><text x="14" y="146" font-size="15" text-anchor="start" fill="#fb8b8b">copy: over 12</text><circle cx="28" cy="172" r="11" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="59" cy="172" r="11" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="90" cy="172" r="11" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="121" cy="172" r="11" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="152" cy="172" r="11" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="183" cy="172" r="11" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="214" cy="172" r="11" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="245" cy="172" r="11" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="276" cy="172" r="11" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="307" cy="172" r="11" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="338" cy="172" r="11" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="369" cy="172" r="11" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2.5"/><text x="28" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><text x="59" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><text x="90" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><text x="121" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="152" y="110" font-size="15" text-anchor="middle" fill="#facc15">11</text><text x="183" y="110" font-size="15" text-anchor="middle" fill="#facc15">12</text><text x="214" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">13</text><text x="245" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">14</text><text x="276" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="307" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">16</text><text x="338" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">17</text><text x="369" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">18</text><rect x="168" y="48" width="30" height="142" rx="9" fill="none" stroke="#facc15" stroke-width="3"/><text x="200" y="218" font-size="15" text-anchor="middle" fill="#facc15">only 12 disagrees</text><text x="200" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">testing 8 and 30 shows nothing</text></svg>
```

## Pairs of fields hide what each field shows
Changing one input at a time misleads as well. The tool below forgot the adult. Anyone testing the age alone sees nothing.

```python rodar
from itertools import product


def may_swim(age, with_adult=False):
    return age >= 12 or with_adult


def route(age, with_adult):
    return {"allowed": may_swim(age, with_adult)}


def command(age, with_adult):
    return 0 if may_swim(age, with_adult) else 1


def tool(age, with_adult):
    return "allowed" if age >= 12 else "needs an adult"


read_decision = [
    ("route", route, lambda r: r["allowed"]),
    ("command", command, lambda r: r == 0),
    ("tool", tool, lambda r: r == "allowed"),
]

for age, adult in product([0, 11, 12, 130], [False, True]):
    expected = may_swim(age, adult)
    for name, edge, decision in read_decision:
        if decision(edge(age, adult)) != expected:
            print(f"{name} disagrees: age {age}, with adult {adult}, expected {expected}")
```

The table combines four ages with the two answers about the adult, and runs the eight combinations through the three edges. The core acts as the answer key, and that brings a limit: **if the core's rule is wrong, the three edges agree on the error and the test stays green.** Parity measures agreement. Correctness needs examples written from the by-law.

## The side path nobody checked
The worst edge failure does not shift a limit. It forgets the question "who are you?". The CWE catalogue describes the case: the product requires authentication and has an alternative path or channel that does not [@cwe288].

Yip and colleagues, at MIT, show how this arises without gross carelessness. In the phpBB forum, the screen that shows a message checked the read permission. The **reply** screen quoted the original message and let people reply even when they could not read it. With a second path to the same data, the check was left out. With 23 lines attached to the data, rather than to each screen, their system stopped one known flaw and three that nobody knew about [@yip2009, p. 10-11]. Yip's doctoral thesis develops the idea of making the policy travel with the data inside the server [@yiptese].

It is the modern version of a principle from 1975. Saltzer and Schroeder ask for complete mediation: every access to every object must be checked, including at start-up, recovery and maintenance [@saltzer1975]. The terminal command made "for the team only" is today's maintenance path.

For the thin edge, the consequence is a split into two questions:

- **Who is asking?** This belongs to the edge. A cookie, a token and an operating system user are the languages of each channel.
- **May this person do it?** This belongs to the core. The edge hands over the identity as part of the request, and the decision stays in one place.

The agent brings a trap of its own. The identity that counts is that of the person on whose behalf it acts, and it has to come from the session. If `user_id` is an argument that the model fills in, a malicious text in the conversation can choose another.

## The edges nobody calls edges
Web route, command and agent come readily to mind. The other doors tend to be left out of the drawing.

- **The scheduled job**, which runs in the small hours and calls the database directly.
- **The message consumer**, which receives a request from another system.
- **The spreadsheet import**, made once and kept for years.
- **The person who administers the database** and corrects a record with an SQL command.

The last two appear in the study by Yang and colleagues. One system had programs that bypassed the application's rules to import data from other forum programs, and four problems in another came from changes made directly in the database [@yang2020, p. 7]. A core written in Python protects neither of these paths. For what must never be broken, such as a unique or mandatory value, the database is the last edge, and repeating the rule there is a copy worth its price. Generate it from the same definition when you can.

## "It's only in the app, it's one line"
Edges have bosses too. Each channel answers to an area, with a target, and the copy of the rule is often born from a request in a corridor. The scene is composite and fictional, and the numbers are made up.

A ferry company lets people cancel a car booking, with a refund, up to 24 hours before. The rule lives in the core, and three edges call it: app, telephone and counter. Breno, director of the digital channel, meets Kelly in the lift. "Can we make it 2 hours, only in the app? It's one line." Kelly replies: "yes, we can". That afternoon she writes an `if` in the app's edge.

Three weeks later, Josué serves two families at the counter. Both were booked on the same ferry, and both gave up three hours before. One cancelled in the app and got the money back. The other came to him, and doesn't. "But isn't it the same company?", the mother asks. Josué has no answer, because nobody told him.

### Each with their own sum
Breno has a target for bookings through the app, and people complain about the 24-hour limit. His request is a good one, and there is data behind it.

Odete, who looks after the telephone and the counter, saw the calls go up and thought it was the rain. When she finds out, she feels she has been cheated. Breno didn't think of her. That is not the same as thinking of harming her.

Kelly knew the rule should live in the core. She said yes in four seconds, to a director, in a lift.

### Whoever asks doesn't feel the weight of the request
Vanessa Bohns, Mahdi Roghanizad and Amy Xu studied people who suggest a wrong action to others, such as telling a white lie or committing a small act of vandalism. In four studies, those who made the suggestion underestimated their own influence, because they didn't notice how uncomfortable saying no would be [@bohns2013]. We read the abstract. They were students and online participants, some of them facing imagined stories. Nor is Breno's request unethical. The lesson takes a hypothesis from it, and not a measurement: if a peer already weighs on people without knowing, a director may weigh more, and leave the lift thinking he has heard a technical assessment.

Responsibility doesn't pass entirely to him. Kelly could have said a third thing, besides yes and no.

### If the exception is the company's, it lives in the core
| Path | Gains | Loses |
|---|---|---|
| Keep the `if` in the app | Breno's target, now | two answers to the same question, and Josué's word |
| Go back to 24 hours everywhere | a single rule | what Breno found out about the people who book |
| Take the limit to whoever answers for the rule, and change it in the core | a decision that holds in all three channels, or a difference someone owns | 12 days, and the app's exclusive advantage |

The third path forces the sum nobody had done. A space cancelled 2 hours before departure is hardly ever taken by another car. That means, on average, 3 empty spaces per crossing, at £17, over 8 crossings a day: £408 a day. At 6 hours, most of them are sold again. Breno, Odete and the finance area choose 6 hours, in all three channels.

Notice what architecture did here. It didn't decide the limit. Nor did it forbid the channels to differ: "in the app, 2 hours" would be a legitimate rule, if someone answered for it, and it would go into the core with the channel as part of the request. What it prevented was a rule with no owner.

Kelly deletes the `if` and tells Breno: "I answered too fast in the lift. It was one line of code and a decision for three areas". He loses the exclusivity and waits 12 days for something he had got in an afternoon. Odete gains a place in the conversation, and some work with it: training 14 people at the counters. Josué's family gets the money, by her decision.

::: exercicio Answer in the lift
Someone senior asks for an exception in one channel only and says that "it's one line". Write your spoken answer, in up to four sentences, plus one question.
:::
::: solucao
One version: "I can write the line today. What I don't know is what the counter will say to someone who asks for the same thing. If it is a company rule, I put it in one place and it holds wherever you decide. In an hour I'll send you what needs answering. Who else answers for that limit besides you?"

**Marking, from 0 to 5.** Doesn't pretend it is technically hard (1). Shows the effect on someone who isn't in the lift (2). Offers a next step with a time (1). Asks whose rule it is (1). If you have already said yes, the version that counts is the message back on the same day: "I answered quickly, and something is missing".
:::

**One step up.** A principal creates a short route for "it's one line": who is asking, which channel, who answers for the rule, a reply within a day. Without it, the lift wins. A director in Breno's place learns something about his own sentence. Coming from him, "can we make it?" doesn't arrive as a question. It is worth adding: "and what would you need to tell me for me to drop it?".

## When the rule changes, old data becomes a channel
The parity theorem assumes the same rule. Time breaks that condition. When you tighten a limit, you create two groups of data, and the old one starts speaking a language the new core refuses.

Twelve of the 114 problems in the study were of this kind. In one system, the demand for a longer password locked out anyone with a short old one. In another, the title limit fell from 30 to 20 characters, and a person who corrected a detail in an old title of 28 could not save it [@yang2020, p. 1, 8].

The mistake is to apply the **entry** rule on the **reading** path. A new rule holds for new requests. For the data that already exists, there is a decision to take: accept it as it is, convert it, or ask for a correction at the next edit. It is a business decision, and it belongs in the core, with the date it applies from beside it. The lesson [aula:paralela] shows how to change a format in stages.

## The evidence against the thick edge is smaller than people repeat
The study this lesson cites deserves a critical reading, because it is often used to prove more than it proves. Aniche and colleagues listened to developers, assembled a catalogue of six problems in MVC applications and measured 100 projects built with Spring. The so-called brain controller, with too much flow control, was the problem respondents mentioned most and appeared in 7.4% of controllers [@aniche2017, p. 7, 17].

Compared with classes without problems, its odds of changing were 3.72 times higher and its odds of receiving a defect fix 3.42 times higher. But controllers like that are large, and large classes change more. When the authors compared only large classes with each other, the ratio for changes fell to 1.81 and remained significant. **The one for defects fell to 1.34 and stopped being significant** [@aniche2017, p. 20]. The doctoral thesis behind the work, at the University of São Paulo, argues something broader: each role in the architecture has its own distribution of metrics, and judging a controller by the yardstick of any other class misleads [@anichetese].

What you can claim, then: a controller with a lot of logic changes more, even after allowing for size. That it causes more defects because it is a controller, this study does not show.

Something similar happens with copied code. Juergens and colleagues examined five systems with the people who maintained them. Of the groups of copies that diverged unintentionally, half held a fault: 107 out of 203 [@juergens2009, p. 8]. Wagner and colleagues, in three Java systems at one company, found a documented fault in 17% of the divergent groups, and the developers changed most of the copies together [@wagner2016, p. 1, 9]. The two numbers do not contradict each other: the first has only the **unintentional** divergences in its denominator, and the second counts them all. The difference that remains points to the explanation Wagner suggests, that the team knew about the copies. The dangerous copy is the one nobody remembers exists. The lesson [aula:abstracao] discusses when repeating is the right choice.

::: limite What we did not find
In this search we did not find a study that compares, in the same system, the defect rate before and after gathering the rule from several channels into one core. The argument in favour rests on studies of parts of the problem and on a sum. It is a good argument, and it is not a direct measurement.
:::

# agora
## Exercises, from a warm-up to a qualifying exam

::: exercicio 1. Form or rule?
Classify each check and say where it lives: (a) the email has an `@`; (b) the voucher is valid only until Friday; (c) the file is at most 5 MB; (d) the order has at least one item; (e) the date text is in year, month, day format.
:::
::: solucao
(a) Form, with one caution: if several channels receive email addresses, the definition goes in the request type. (b) A rule: the business side changes the date, and it holds on any channel. (c) It depends on the reason. If it is there to protect the web server, it is edge. If it comes from the contract with the customer, it is a rule. The question "who would change this?" separates the two cases. (d) A rule, because an empty order would lead the core to an absurd state. (e) Form, in the edge: the core receives a date, and not a text.
:::

::: exercicio 2. How many tests?
The pool gains a second band: up to 5 years old, only with an adult in the water; from 6 to 11, with an adult at the poolside; from 12 upwards, with no adult. Which ages do you test? Prove that none can be dropped.
:::
::: solucao
There are two limits, 6 and 12. By the theorem, each needs its neighbouring pair: 5 and 6, 11 and 12. That is four ages. If you drop 5, the rule with its limit at 5 goes unnoticed, since it differs from the correct one only at that age. The same argument holds for 6 against the limit at 7, for 11 against the limit at 11 and for 12 against the limit at 13. If the combination with an adult matters, each age is tested with and without an adult, which makes eight cases.
:::

::: exercicio 3. The tool that lies
An agent's tool returns "request processed" both when the write works and when the rule refuses. The team says the model understands from the context. Explain the defect using the definition of an edge, and propose the correction.
:::
::: solucao
The presentation $a_i$ is no longer able to separate two decisions: "accepted" and "refused" became the same text. Whoever reads it cannot recover the difference, however attentive they are, because the information is not there. It is a relative of the silent error that Reddy and colleagues describe [@reddy2026, p. 1]. There, the state ends up wrong with no warning. Here, the state ends up right and the message is false. The correction: a distinct result for each decision, with the refusal marked as an execution error and the reason that lets it be corrected. The test to write: different decisions must produce different texts.
:::

::: exercicio 4. When the single core gets in the way
The app team releases every day. The counter team releases every three months, after training people. The rule is the same, and the by-law changes once a year. Is it worth keeping a single core?
:::
::: solucao
It is, with a change in how it is delivered. The core becomes a versioned library, and the by-law's rule takes the date it applies from as data: `may_swim(request, on=date)`. Both channels can carry the new rule before the date, each at its own pace, and the switch happens on the same day. What breaks parity, by the theorem, is using different versions of $f$. Putting the effective date inside $f$ makes the two versions agree on every date already known. The remaining risk is a channel that has not received the new version by the eve of the change, and you watch for that by asking each channel which version it has released.
:::

::: exercicio 5. Qualifying level
A company has 40 operations, each on up to four channels, and wants a certificate of parity. (a) State the property to verify. (b) Show that testing each channel against the core is enough to compare channels with each other, and say what is gained in number of comparisons. (c) Give a class of inputs for which the property can be proved and another for which there is no general algorithm. (d) Point out a failure that the certificate lets through.
:::
::: solucao
(a) For each operation and each channel $i$, there is a way $v_i$ of reading the decision in the answer such that, for every input $x$ accepted by $\ell_i$, $v_i(\text{channel}_i(x)) = f(\ell_i(x))$; and, for texts accepted by two channels, $\ell_i(x) = \ell_j(x)$.

(b) If channels $i$ and $j$ agree with $f$ on request $d$, the decision of $i$ is $f(d)$ and so is that of $j$, hence they agree with each other. With four channels that is 4 comparisons per case instead of 6, and the gain grows: $c$ against $c(c-1)/2$.

(c) Inputs described by finite automata or, more generally, by deterministic grammars: equivalence between readers is decidable. Context-free inputs in general: equivalence is undecidable [@momot2016, p. 3-4]. For a reader written in an arbitrary programming language, not even the first question has a general method.

(d) The wrong core, which everyone obeys. Effects outside the decision also get through, such as one channel that writes an audit record and another that does not, unless they are included in the definition of the answer.
:::

## A small, feasible research plan
**Question.** In systems with more than one channel, how many mismatches come from a repeated rule and how many from a divergent reading?

**Method.** Choose 10 to 20 open Python projects with a web route and a command over the same operations. For each operation, generate inputs from the declared limits, run them through every channel and record the disagreements. Two people classify each one, without seeing the other's answer, and you report the level of agreement.

**Data.** The table of disagreements, with the line of code that explains each.

**Threats.** Open projects with two channels may be tidier than average. Generated inputs may never occur in real life, so report severity too. And the classification depends on judgement.

**What would change this lesson's conclusion.** If almost everything came from divergent readings, the main advice would stop being "do not copy the rule" and become "share the request type".

# lembrar
## What is under debate
**How much to validate on each side.** Asking the page to validate nothing removes the copy and makes it worse to use: the person only finds the mistake after sending. Alkhalaf and colleagues recall the two reasons that live side by side, a quick answer on the page and security on the server, and that the server's check can never be the weaker of the two [@alkhalaf2012, p. 2-4]. One way out is to generate both from a single definition. It works well for types and limits, and badly for rules that consult data.

**A rule in text or in code.** Zwerdling and colleagues, at IBM, propose compiling the written policy into guard code that runs before each tool, with expert review along the way [@zwerdling2025, p. 3]. This creates a new layer between the agent and the operation. On this lesson's reading, it is valuable when you cannot change the tool. When you can, the rule belongs to the operation itself, where the web route and the command will find it too.

**What to do when the check itself fails.** In the study by Reddy and colleagues, if the check raised an error, the call went ahead: they preferred not to create false refusals [@reddy2026, p. 3]. Saltzer and Schroeder argue the opposite for protection, that the lack of explicit permission should mean refusal [@saltzer1975]. The choice depends on what costs more. At a swimming pool, letting a lone child in by mistake costs more than asking them to wait. Write the choice down, because the silent default of many libraries is one of the two.

**How to discover the architecture rules of an old system.** Maffort, at the Federal University of Minas Gerais, used the history of the code to infer violations without anyone writing down every rule beforehand, with precision between 51% and 63% in the four systems assessed [@maffort2014]. Close to half of the warnings were false alarms. That helps a person search, and it does not serve to block a release.

::: aberto Do agent edges stand up to a change of model?
Reddy and colleagues found a sign that policy violations persist in a stronger model, and they warn that this is suggestive evidence, with five repetitions and no replication [@reddy2026, p. 1, 7]. The question remains open: does the need to enforce the rule in the tool shrink as the model improves? **Possible method:** the same tasks, with permissive tools and with self-enforcing ones, across several generations of models. **Measure:** the share of silent wrong states, kept separate from the success rate. **Threat:** the public tasks may have entered the models' training.
:::

## What to take to your next code review
- Change the rule's value in your head. Which files change?
- Run the same strange text through every channel. Do they read the same thing?
- Check that "no" and "I could not" have different answers on each channel.
- Ask where the identity comes from on each path, including the maintenance one.
