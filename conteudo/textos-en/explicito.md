# ideia
## Explicit means visible at the place where somebody decides
The first pass showed a result that changes while the call does not. What is missing is a definition that can judge less obvious cases: a decorator, an environment variable, a parameter with a default value. "Explicit" is not a way of writing. It is a property of the relation between what the code uses and what a person can see.

::: definicao Hidden input
A function receives arguments $a \in A$ and runs in a state $s \in S$: global variables, files, the clock, configuration, everything it reaches without receiving. Its result is $f(a, s)$. The function has a **hidden input** when there are an argument $a$ and two possible states $s \ne s'$ with $f(a, s) \ne f(a, s')$. It is **explicit in its result** when there is a $g$ such that $f(a, s) = g(a)$ for every $a$ and every possible $s$.
:::

The word "possible" does important work. `SLICES = 8` sits outside the function and can be read by it. If nobody alters that value, there is only one possible state, and the function remains explicit in its result. That is why a global constant is not a problem, and a global dictionary that changes is.

The definition also separates two faults that tend to arrive together. **Reading** something hidden makes the result vary. **Writing** something hidden makes other people's results vary. A function that only reads `config` is a victim; the one that alters `config` is the cause. Finding the victim is the quicker part, because that is where the symptom shows.

## Four degrees of visibility
Between "it is in the call" and "it is magic" there is a staircase. The classification is this lesson's own, and the question that orders it is: **what does a person have to do to find out what the result depends on?**

```svg alt="Staircase of four bands: in the call, read the line; in the signature, open the definition; by searching, read the body; only by running, execute" legenda="On the left, where the dependency shows. On the right, what a person has to do to find it. Going down a step charges the reader more searching."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><rect x="16" y="44" width="368" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" /><text x="30" y="69" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">in the call</text><text x="374" y="69" font-size="15" fill="#e6edf3" text-anchor="end">read the line</text><rect x="46" y="90" width="338" height="38" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="60" y="115" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">in the signature</text><text x="374" y="115" font-size="15" fill="#e6edf3" text-anchor="end">open the definition</text><rect x="76" y="136" width="308" height="38" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="90" y="161" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">by searching</text><text x="374" y="161" font-size="15" fill="#e6edf3" text-anchor="end">read the body</text><rect x="106" y="182" width="278" height="38" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2" /><text x="120" y="207" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">only by running</text><text x="374" y="207" font-size="15" fill="#e6edf3" text-anchor="end">execute</text><text x="16" y="28" font-size="15" fill="#a9b7c6" text-anchor="start">where the deciding value is</text><text x="200" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">each step costs more searching</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M8 50V70L38 116L68 162L98 214"/></circle></svg>
```

| Degree | Example | How it is found | Who notices a gap |
|---|---|---|---|
| In the call | `bake("cake", degrees=180)` | reading the line | the reader |
| In the signature | `def bake(dough, degrees=180)` | opening the definition | the reader or the checker |
| By searching | `config["degrees"]` in the body | reading the whole body | whoever searches |
| Only by running | `globals()["price_" + kind]` | executing with that value | whoever debugs |

Each step adds a searching cost. The study of notations, a line of work started by Thomas Green, has a name for this: a **hidden dependency**, the relation between two components in which one depends on the other and the dependency is not fully visible. Its cost grows with the length of the trail, the number of branches and the effort of following each link [@green1998, p. 17]. The authors' favourite example is the spreadsheet: a cell shows a number, and does not show which other cells use it.

The same tutorial makes a proviso that the phrase "explicit beats magic" wipes out. Hidden dependencies are acceptable when you write something for the first time or explore a small idea. They are harmful when you **modify** [@green1998, p. 17]. The rule matters more for code that is going to last.

## Where the sentence comes from, and what it does not say
"Explicit is better than implicit" is the second line of the Zen of Python, a list of aphorisms written by Tim Peters [@pep20]. An aphorism is not a rule. In the same list the author says that practicality beats purity, and that special cases are not special enough to break the rules. The three sentences live together because they are advice to be weighed.

The idea is older and has been treated in three ways.

- **As a problem of names.** In 1978 John Reynolds described *interference*: in languages with assignment and procedures, two different identifiers may refer to the same storage, or to procedures whose effects get in each other's way. He proposed restrictions on writing so that interference between different names would be forbidden and, where it existed, would stay inside a collection with a single name [@reynolds1978]. The aim was not to abolish state. It was to make state show in the name.
- **As a problem of security.** In 1975 Saltzer and Schroeder recommended keeping to a minimum the mechanism shared between users, because every shared variable is a possible information path between them [@saltzer1975, principle g].
- **As a problem of authority.** Mark Miller, in a thesis at Johns Hopkins, compared two commands that copy files. We shall come back to it with code.

All three agree on the diagnosis and prescribe different remedies: Reynolds changes the language, Saltzer and Schroeder change the system, Miller changes the way permission is handed over. Python adopts none of the three in full. In Python, being explicit is a discipline of the team, helped by tools.

# imagine
## The oven gets memory right and simplifies the discovery
The analogy gets the essential point right: the oven keeps what somebody did before, and the next person inherits it. It simplifies two points.

- **The oven's knob is in plain sight.** Célia could have looked. In a program, the hidden temperature may be in another file, in a system variable or in whatever an earlier test left behind. Nobody knows there is a knob to look at.
- **The bakery has one oven and one person at a time.** A server deals with several people at once using the same memory. There, Tadeu can turn the knob while Célia's cake is in the oven.

# preveja
## The prediction fails because memory keeps the call, and not the state
Many people get the cake question right and the next one wrong. A team found `magic` slow and added a cache: on the second call with the same argument, the answer comes from memory. Then the temperature changes to 240. Which one shows the right value?

```python rodar
from functools import lru_cache

config = {"degrees": 180}


@lru_cache
def magic(dough):
    return f"{dough} at {config['degrees']}"


@lru_cache
def explicit(dough, degrees):
    return f"{dough} at {degrees}"


print(magic("cake"), "|", explicit("cake", config["degrees"]))
config["degrees"] = 240
print(magic("cake"), "|", explicit("cake", config["degrees"]))
```

The magic version answered 180 with the oven at 240. The cache uses the arguments as its key. The temperature was not an argument, so memory had no way of knowing that something had changed. The explicit version received 240, did not find that key and computed again.

The case teaches something general. **Every tool that reasons from the signature inherits the signature's lie.** Cache, type checker, test with fixed values, parallel execution, retry of a failed task: all of them assume that what is in the call is what matters.

## Three places where state does not look like state
**A default value that changes.** Predict the second line before you read the output.

```python rodar
def note(order, orders=[]):
    orders.append(order)
    return orders


print(note("cake"))
print(note("bread"))
print(note.__defaults__)


def note_new(order, orders=None):
    orders = [] if orders is None else orders
    return orders + [order]


print(note_new("cake"), note_new("bread"))
```

The parameter's list is born once, when the function is defined, and is kept inside it. The third `print` shows where: in `__defaults__`. The signature displays `orders=[]`, which looks like an empty list on every call. Here the state is written in the signature and it still misleads. **Visible does not guarantee understood.**

**Clock and random numbers.** `datetime.now()` and `random.random()` read something that changes on its own. The function has no parameter, and two calls in a row differ. The remedy is the same: receive the instant or the generator.

**Current folder.** `open("recipes.txt")` depends on where the program was started. It works on your machine and fails in the scheduled job.

# rodar
## A small tool lists what the function does not tell you
In Python, the compiled body of a function keeps the names it looks up outside. They can be listed without running the function.

```python rodar
import builtins

source = """
config = {"degrees": 180}
SLICES = 8
def bake_magic(dough):
    return f"{dough} at {config['degrees']}"
def bake(dough, degrees):
    return f"{dough} at {degrees}"
def portions(cakes):
    return len(cakes) * SLICES
"""


def hidden(function):
    global_names = function.__globals__
    return [n for n in function.__code__.co_names if n in global_names and not hasattr(builtins, n)]


world = {}
exec(source, world)
for name in ["bake_magic", "bake", "portions"]:
    found = [f"{n} ({type(world[n]).__name__})" for n in hidden(world[name])]
    print(name, "reads", ", ".join(found) or "nothing")
```

`bake_magic` reads a dictionary, which may change. `portions` reads an integer, which does not change inside, though its name can be pointed elsewhere. `bake` reads nothing from outside. The type in brackets serves as triage: dictionaries, lists, sets and objects deserve attention first.

The tool has limits, and they are instructive. It does not see what is read by a function called inside the function. It does not see files, the clock or the network. It does not see a name assembled from text. An empty result means "nothing found by this method", and not "nothing hidden".

## One global variable can tie up the whole program
How much does a global variable cost? Binkley and others measured it in 21 programs, with a little over 50,000 lines in all. They took one variable at a time out of the analysis and saw how many dependences between pieces disappeared. More than half of the programs had at least one global with a large impact. In a quarter of them, a **single** global was responsible for a dependence cluster, that is, a group of pieces in which everything depends on everything else [@binkley2010].

The figure changes the priority. Counting globals says little. One or two tend to cause almost all the damage, and it pays to find them before replacing everything.

The **singleton** is the well-dressed version of the same problem: a class that allows only one object and hands it to whoever asks. It has a name, a type and documentation. It also has an existence that nobody received as a parameter, and a state that outlives the test. Zhang's study records a case from the field. An Eclipse library allowed only one display object at a time. Tests that created the display and did not dispose of it made another **49** fail, all for the same cause. The library's behaviour was the intended one; the mistake lay with whoever assumed the display was free [@zhang2014, p. 388].

The useful question about a singleton has two parts. Is the resource truly unique, like a screen or a printer? Then uniqueness is a fact, and the object should be created once, at the entry point, and handed over. Is it unique only for convenience? Then the global access is standing in for a parameter that nobody wrote.

## When order matters, half of the orders fail
The most common symptom of a hidden input in a real project is the test that passes alone and fails in company. It is possible to say how often it fails. There are three roles: the test that **dirties** the state, the one that **cleans** it and the **victim**, which assumes the initial state.

```python rodar
from itertools import permutations


def dirty(oven):
    oven["degrees"] = 240
    return True


def clean(oven):
    oven["degrees"] = 180
    return True


def victim(oven):
    return oven["degrees"] == 180


def failures(tests):
    orders = list(permutations(tests))
    bad = []
    for order in orders:
        oven = {"degrees": 180}
        if not all([test(oven) for test in order]):
            bad.append([test.__name__ for test in order])
    return len(bad), len(orders), bad


print(failures([dirty, victim])[:2])
print(failures([dirty, clean, victim]))
```

With two tests, one order out of two fails. With one test that cleans, two out of six. The general rule fits on one line.

::: teorema Chance of the victim failing in a random order
Take one victim, one test that dirties and $k$ tests that clean, in a random order with equal chances. There may be any number of tests that do not touch the state. The victim fails with probability
$$ p = \frac{1}{k+2}. $$
:::

::: demonstracao
Neutral tests do not alter the state, so only the relative order of the remaining $k+2$ matters, and all $(k+2)!$ of their orders are equally likely. The victim fails when the last test to touch the state before it is the one that dirties. That is the same as saying that, in the relative order, the dirtying test comes immediately before the victim. Treat the two, in that sequence, as a single piece. There remain $k+1$ pieces, which can be arranged in $(k+1)!$ ways. The probability is $(k+1)!/(k+2)! = 1/(k+2)$.
:::

```svg alt="Six rows, one per order of the three tests. In two of them, dirty comes immediately before the victim and the victim fails" legenda="Each row is one possible order, from left to right. Only two of the six fail. Whoever always runs the same row never finds out about the others."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><rect x="14" y="16" width="80" height="30" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="54" y="36.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">dirty</text><rect x="102" y="16" width="80" height="30" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2" /><text x="142" y="36.5" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">victim</text><rect x="190" y="16" width="80" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="230" y="36.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">clean</text><text x="290" y="36.5" font-size="15" fill="#fb8b8b" text-anchor="start">fails</text><rect x="14" y="54" width="80" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="54" y="74.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">clean</text><rect x="102" y="54" width="80" height="30" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="142" y="74.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">dirty</text><rect x="190" y="54" width="80" height="30" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2" /><text x="230" y="74.5" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">victim</text><text x="290" y="74.5" font-size="15" fill="#fb8b8b" text-anchor="start">fails</text><rect x="14" y="92" width="80" height="30" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="54" y="112.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">dirty</text><rect x="102" y="92" width="80" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="142" y="112.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">clean</text><rect x="190" y="92" width="80" height="30" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" /><text x="230" y="112.5" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">victim</text><text x="290" y="112.5" font-size="15" fill="#34d399" text-anchor="start">passes</text><rect x="14" y="130" width="80" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="54" y="150.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">clean</text><rect x="102" y="130" width="80" height="30" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" /><text x="142" y="150.5" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">victim</text><rect x="190" y="130" width="80" height="30" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="230" y="150.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">dirty</text><text x="290" y="150.5" font-size="15" fill="#34d399" text-anchor="start">passes</text><rect x="14" y="168" width="80" height="30" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" /><text x="54" y="188.5" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">victim</text><rect x="102" y="168" width="80" height="30" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="142" y="188.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">dirty</text><rect x="190" y="168" width="80" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="230" y="188.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">clean</text><text x="290" y="188.5" font-size="15" fill="#34d399" text-anchor="start">passes</text><rect x="14" y="206" width="80" height="30" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" /><text x="54" y="226.5" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">victim</text><rect x="102" y="206" width="80" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="142" y="226.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">clean</text><rect x="190" y="206" width="80" height="30" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="230" y="226.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">dirty</text><text x="290" y="226.5" font-size="15" fill="#34d399" text-anchor="start">passes</text><text x="200" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">it fails when dirty comes right before the victim</text></svg>
```

Two practical consequences come out of the formula.

**Repeating in the same order reveals nothing.** If the order is fixed, the victim always passes or always fails. The defect sleeps until somebody adds a test, renames a file or divides the run between machines.

**Randomising the order reveals it quickly.** Over $r$ runs in random order, the chance of never seeing the failure is $(1-p)^r$. To bring it below 5%, you need 5 runs with no cleaning test, 8 with one and 29 with eight.

The model assumes a single dirtying test and a single victim. With several that dirty, the chance of failure grows.

The assumption that few tests are involved has support. Among 96 dependent tests reported in Java projects, at least 82% show themselves with two tests or fewer [@zhang2014, p. 387]. Searching for pairs settles most of them.

## There are two ways of depending on order, and the repair differs
Research separates the **victim**, which passes alone and fails after somebody else, from the **brittle** test, which fails alone and passes only after somebody prepares the state [@gruber2021, p. 2]. In Python, of the 4,461 order dependences found, 3,168 were victims and 738 were brittle; the rest could not be analysed [@gruber2021, table VII].

| | Victim | Brittle |
|---|---|---|
| Running alone | passes | fails |
| What brings it down | somebody dirtied beforehand | nobody prepared beforehand |
| Hidden input | a value it assumed untouched | a value it assumed ready |
| Where to repair | the one that dirties, or the victim creates its own state | the test itself, which starts preparing what it uses |

The diagnosis costs one run: execute the test alone. The same reasoning is useful outside tests. A function that works only after `start()` is brittle. One that works until somebody calls `configure()` is a victim.

# linhas
## Being explicit is equivalent to being safe to remember
The cache example was no accident. It is a characterisation: a function is explicit in its result exactly when keeping answers by argument never misleads.

::: teorema Correct cache and explicit result
Let $f(a, s)$ be a function that does not alter the state, and let $S$ be the set of possible states, where the state may move from any one to any other between two calls. A cache that uses $a$ as its key returns the right value in every sequence of calls if, and only if, $f$ is explicit in its result.
:::

::: demonstracao
*If it is explicit, the cache is right.* The value stored for $a$ was $f(a, s) = g(a)$ in some state $s$. In any later state $s'$, the right value is $f(a, s') = g(a)$. They are equal.

*If the cache is always right, it is explicit.* Fix $a$ and two states $s$ and $s'$. Call the function in $s$; the cache stores $f(a, s)$. Change the state to $s'$ and call again with $a$. The cache returns $f(a, s)$, and by hypothesis that is the right value, $f(a, s')$. So $f(a, s) = f(a, s')$. Since $s$ and $s'$ were arbitrary, $f$ depends only on $a$. Define $g(a)$ as that common value.
:::

The theorem gives a quick mental test. Ask: "would I put a cache on this function?". If the answer is "only if I remember to clear it when such-and-such changes", such-and-such is the hidden input. It ought to be a parameter, or part of the key.

The same property authorises three other operations: running again after a failure, running in parallel and swapping the order of two calls. They all depend as well on the hypothesis of **not altering the state**, which the statement kept separate. A function may always return the same thing and still leave the oven dirty for the others.

## Receiving the object is more explicit than receiving its name
Miller compares two Unix commands. `cp foo.txt bar.txt` receives two pieces of text and looks for the files with those names. To work, it needs access to everything the person can open. `cat < foo.txt > bar.txt` receives two files already open. The names were resolved beforehand, by the caller, and the program needs access to exactly those two [@miller2006, p. 17-18].

```svg alt="On the left, cp receives names and can reach all six of the person's files. On the right, cat receives two open files and can reach only those two" legenda="Both copy the same file. The one that receives names needs access to the whole folder. The one that receives files already open cannot touch the others."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><path d="M200 14V226" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 6"/><rect x="58" y="30" width="84" height="32" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="100" y="52" font-size="18" fill="#6aaeff" text-anchor="middle" font-weight="700">cp</text><path d="M24 110h30l14 12v26H24z" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M100 62L46 107" stroke="#fb8b8b" stroke-width="2.5"/><path d="M78 110h30l14 12v26H78z" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M100 62L100 107" stroke="#34d399" stroke-width="2.5"/><path d="M132 110h30l14 12v26H132z" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M100 62L154 107" stroke="#34d399" stroke-width="2.5"/><path d="M24 162h30l14 12v26H24z" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M78 162h30l14 12v26H78z" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M132 162h30l14 12v26H132z" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><rect x="258" y="30" width="84" height="32" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="300" y="52" font-size="18" fill="#6aaeff" text-anchor="middle" font-weight="700">cat</text><path d="M224 110h30l14 12v26H224z" fill="#17202c" stroke="#4b5563" stroke-width="2.5"/><path d="M278 110h30l14 12v26H278z" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M300 62L300 107" stroke="#34d399" stroke-width="2.5"/><path d="M332 110h30l14 12v26H332z" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M300 62L354 107" stroke="#34d399" stroke-width="2.5"/><path d="M224 162h30l14 12v26H224z" fill="#17202c" stroke="#4b5563" stroke-width="2.5"/><path d="M278 162h30l14 12v26H278z" fill="#17202c" stroke="#4b5563" stroke-width="2.5"/><path d="M332 162h30l14 12v26H332z" fill="#17202c" stroke="#4b5563" stroke-width="2.5"/><rect x="16" y="98" width="176" height="106" rx="10" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="104" y="226" font-size="15" fill="#fb8b8b" text-anchor="middle">reaches all</text><text x="300" y="226" font-size="15" fill="#34d399" text-anchor="middle">reaches two</text><text x="100" y="21" font-size="15" fill="#a9b7c6" text-anchor="middle">receives names</text><text x="300" y="21" font-size="15" fill="#a9b7c6" text-anchor="middle">receives files</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M300 62L300 106"/></circle></svg>
```

The same reasoning holds inside a program.

```python rodar
from io import StringIO


def lines_by_name(path):
    with open(path) as file:
        return len(file.readlines())


def lines(file):
    return len(file.readlines())


print(lines(StringIO("cake\nbread\n")))
try:
    print(lines_by_name("recipes.txt"))
except FileNotFoundError:
    print("needs a real file to test")
```

`lines` receives something that can be read. The test passes a text held in memory. `lines_by_name` receives a name, and underneath it receives the whole file system, without the signature saying so. Notice the difference in degree: both have one parameter, and only one of them tells everything.

Miller takes this to its conclusion and removes from his model static variables that can change, such as those of Java and Smalltalk, because they let two objects communicate without either having been given the other [@miller2006, p. 63]. This lesson does not ask for that much. His question, though, is excellent for reviewing code: **what could this function do that its signature does not announce?**

## Context that travels: hidden, but with an owner
There are values that almost every function in a server needs: the person in the session, the identifier of the request, the deadline. Passing them through twenty signatures is tiring. An ordinary global fails as soon as two people are served at the same time. The example uses two tasks that take turns.

```python rodar
import asyncio
from contextvars import ContextVar

current = {"person": None}
person = ContextVar("person")


async def serve(name):
    current["person"] = name
    person.set(name)
    await asyncio.sleep(0)
    seen = f"global {current['person']}, context {person.get()}"
    return f"order from {name}: {seen}"


async def shop():
    for line in await asyncio.gather(serve("Célia"), serve("Tadeu")):
        print(line)


asyncio.run(shop())
```

Célia stored her name in the global, gave up her turn, Tadeu stored his, and Célia came back reading Tadeu. In a real system, it would be somebody else's session. The context variable kept one value per task. The Python documentation recommends this feature, in place of per-thread storage, so that state does not leak into other code when there is concurrency [@contextvars].

By the definition at the start, a context variable is still a hidden input. What it repairs is the reach: the value lives in one task, and not in the program. A reasonable rule of use: put in the context whatever serves logging and tracing, and pass as a parameter whatever changes the result. If the person in the session decides how much they pay, the pricing rule should receive that person.

## There are languages in which the effect enters the signature
Python's signature does not say whether a function alters state, reads a file or fails. Three lines of research put that in the type.

**Monads.** Philip Wadler describes both sides of being explicit with candour. In a pure functional language, all flow of data shows, and so replacing equals with equals is always valid. That flow can also be painfully explicit: the essence of the algorithm gets buried under the plumbing that carries each piece of data from where it is born to where it is used [@wadler1995, p. 2]. He shows an expression evaluator in three versions, one that handles errors, one that counts divisions and one that records the steps. Each version forces a complete rewrite. The monad gathers the plumbing into two operations. The type moves from "returns an integer" to "performs a computation that returns an integer", and the effect is in view without being passed by hand [@wadler1995, p. 6-7]. The author himself says that this eases the tension between explicit and brief, and does not remove it.

**Types with effects.** In the Koka language, a function's type carries a list of what it may do: throw an exception, fail to terminate, read or write state, talk to the world. The compiler infers the list. A function that squares a number is *total*. If somebody adds a line that shows text, the type changes on its own [@leijen2014, p. 100-102]. And the list is a guarantee: without the exception effect in its type, the function lets no exception escape.

**Algebraic effects.** Here the program does not carry out the effect. It **requests** an operation, such as reading or showing, and a surrounding *handler* decides what that means: read from the keyboard, always return the same value, gather everything that would be shown into one text [@pretnar2015, p. 3-5]. The checker can then list the operations nobody has handled yet.

Python checks none of this, but the idea of handlers fits in a generator. The program requests with `yield`, and whoever runs it answers.

```python rodar
def order_cake():
    degrees = yield ("read", "degrees")
    yield ("show", f"cake at {degrees}")
    return degrees


def run(program, read, show):
    answer = None
    while True:
        try:
            operation, value = program.send(answer)
        except StopIteration as end:
            return end.value
        answer = read(value) if operation == "read" else show(value)


oven = {"degrees": 240}
print("value:", run(order_cake(), oven.get, print))

diary = []
print("value:", run(order_cake(), lambda name: 180, diary.append))
print("diary:", diary)
```

`order_cake` neither reads the oven nor shows anything. In the first run, the requests went to the real oven and to the screen. In the second, the reading returned 180 and the text went into a list. No global was swapped, and no parameter crossed the function. It is an imitation of the mechanism: here nothing stops somebody from hiding a `print` in the middle.

| Technique | What becomes visible | What it charges |
|---|---|---|
| parameter | what the result depends on | plumbing along the way |
| monad | that there is an effect, and of what kind | another way of chaining steps |
| type with effects | each effect, inferred by the compiler | a language that has it |
| effect with a handler | each operation requested | jumps the reader has to learn to follow |

## Dependency injection: when the gap shows
Martin Fowler compared two ways for an object to find what it needs. With a **service locator**, it asks a central registry. With **injection**, it receives it through the constructor. The difference, according to him, is that with injection you look at the constructor and see the dependencies, while with the locator you have to search the code for calls to the registry [@fowler2004].

```python rodar
services = {}


class MagicTill:
    def charge(self, amount):
        return services["bank"].debit(amount)


class Till:
    def __init__(self, bank):
        self.bank = bank

    def charge(self, amount):
        return self.bank.debit(amount)


till = MagicTill()
print("magic till assembled")
try:
    till.charge(40)
except KeyError as error:
    print("failed when charging:", error)
try:
    Till()
except TypeError as error:
    print("failed when assembling:", error)
```

Fowler does not conclude that injection always wins. To him, inside an application in which all the classes belong to the same team, depending on the locator is no great problem. The difference weighs when you hand a component to applications written by other people, who may have another locator. He also rejects the most repeated argument for injection, the one about tests: both ways allow the service to be replaced by a stand-in, as long as the locator was built for it [@fowler2004, section on choosing between the two]. And he points out a price of injection: inversion of control tends to be hard to understand and to debug.

Back to the example. Both versions were wrong in the same way: the bank was missing. The explicit one failed at assembly, on the line of whoever forgot. The other was assembled without complaint and failed when charging, perhaps days later, in front of a customer. **Being explicit brings the error forward**, and that is often the gain people notice first.

# quebre
## What has been measured about hidden state
**In tests.** Three studies looked at flaky tests, those that pass and fail with no change to the code, or at dependent ones, and arrived at different figures for order dependence.

| Study | How it searched | Order dependence |
|---|---|---|
| Luo and others, 2014 | read 161 fixes of flaky tests in open projects | 12% of the fixes [@luo2014, p. 5] |
| Gruber and others, 2021 | ran 876,186 tests from 22,352 Python projects | 59% of the 7,571 flaky tests [@gruber2021] |
| Zhang and others, 2014 | read 96 dependent tests reported in five issue trackers | 61% of them through a shared static variable [@zhang2014, p. 387] |

::: debate Twelve or fifty-nine per cent?
The first two figures do not contradict each other, because they count different things. Luo and colleagues started from what somebody **noticed and fixed**. Gruber and colleagues ran the tests, including in a changed order, and found what **exists**, noticed or not. If the project's order is fixed, the dependence sleeps and never becomes a fix.

There is another difference: language and type of project. The Python study itself stresses that the causes there differ from those reported for Java [@gruber2021]. These data do not allow the effect of the method to be separated from the effect of the language. The safe sentence is: in Python, with the order changed, order dependence was the most common cause.
:::

Scale matters too. In the Python study, each project ran 200 times in the same order and 200 in a changed order. The flaky tests were 0.86% of the total, in 4.5% of the projects, and the more mature projects had more of them, partly because they test more [@gruber2021, p. 5-7]. It is a problem of few tests that spoils many days.

The third study adds severity. Almost all of the 96 cases were false alarms. In two, the test **hid** a defect that existed: a library in the Apache project read a static variable before anybody had filled it, and other tests filled it by chance. The defect was reported in March 2004 and resolved in March 2007 [@zhang2014, p. 388].

What the teams did with these tests is telling. In 38 cases there was a repair, and in 28 of them the solution was to **fix the order** in a script. Another 49 were given a comment warning of the dependence [@zhang2014, p. 387]. Both ways out make the dependence explicit to the reader and leave it in place. They are reasonable when the shared state is expensive to recreate. Otherwise, they put off the bill.

There is also a limit of principle. Deciding whether a test depends on another, in the general case the authors define, is an NP-complete problem [@zhang2014, p. 389]. No known shortcut solves every case quickly. The common case, one that dirties and one that suffers, is what a random order catches.

**In notebooks.** Pimentel and others tried to run again Jupyter notebooks published on GitHub. Of 863,878 attempts, 24.11% finished without an error and 4.03% gave the same result [@pimentel2019, p. 1]. Hidden state is one of the explanations: cells run out of order, edited or deleted leave in memory values that the notebook no longer shows [@pimentel2019, p. 3]. It is not the only one. Missing packages are among the most frequent errors. The figure measures reproducibility, and not the isolated effect of state.

**In configuration.** Xu and others analysed one commercial storage system and six open-source servers. They found 743 points at which a wrong setting leads to a bad reaction, and some of these are silent: the value is ignored or altered without warning [@xu2013, p. 1 and 8]. The paper's title sums up its position: do not blame the person who configures. It is the oven's misspelt letter on the scale of a server.

## Successful magic exists, and its price is known
It would be convenient to conclude that everything should go in the call. The Scala language offers a counterexample with data. There, a parameter can be marked as implicit, and the compiler fills it in by looking for a value of the right type.

Křikava, Miller and Vitek analysed 7,280 projects: 98.2% use the feature, and close to 27.2% of the calls go through it [@krikava2019, p. 3]. This lesson's reading is that the magic caught on because it earns what it charges: it removes repetition, and the compiler rejects the program when it cannot find the value. The resolution is hidden from the eye and **checked** by the tool.

The price is documented too. When it works, nobody notices. When it fails, the person suddenly has to understand the code the compiler added. The authors mention a project that became about a thousand times faster on discovering an implicit conversion that swapped collections without warning [@krikava2019, p. 2 and 7].

From this comes a yardstick for acceptable magic. It has four questions, and the synthesis is this lesson's own.

1. Is the rule the same across the project, and is it written down?
2. Does a tool show what was filled in?
3. Does a gap show up before the program serves anybody?
4. Can it be replaced by an explicit version at one point, without rewriting the rest?

`@app.get` in a web framework passes all four. `globals()["price_" + kind]` fails every one.

## The decorator that spares three people and stops the fourth
The four-question yardstick judges the magic. It doesn't say **for whom** it is magic. Whoever wrote it sees through the shortcut, and whoever arrived yesterday walks into it. The station, the people and the numbers below were made up for the lesson.

At a radio station, every programme slot is a function marked with `@on_air`. The mark books the studio, writes the log and, if the slot fails, puts a song in its place. Betânia wrote it after a night with four minutes of silence on air. In two years and 64 slots, the silence hasn't come back. Three people use the mark without giving it a thought.

Gildo joined in August. Betânia told her manager, Otília, that his first slot would be ready in two days. It took nine, and it was wrong: Gildo asked for 30 minutes, and 29 went out. The mark takes off one minute for the adverts. That is in a 40-page manual, on page 31.

"It's in the manual", says Betânia. "Let's get rid of this magic", writes Gildo in the team channel.

### Apply the yardstick, and not the opinion
| Question | `@on_air` |
|---|---|
| Is the rule the same everywhere, and written down? | yes, on page 31 |
| Does a tool show what was filled in? | no |
| Does the gap show up before going on air? | no, the slot comes out shorter |
| Can it be swapped for an explicit version in one place? | yes |

There are two "no" answers, and both fall on whoever doesn't know the rule yet. Betânia is right to say that the mark protects the station. Gildo is right to say that it lies about the minutes. What each needs to hear from the other is precisely the half they are missing.

Betânia fears going back to that night. If each person looks after their own silence, someone will forget. Gildo fears looking slow. He spent four of the nine days trying to find out by himself, because the two-day forecast, made in public, turned the question into something like a confession.

### Why those who know get the forecast wrong
Pamela Hinds asked experts, intermediate users and novices to predict how long novices would take over a complex task. **Those who knew more predicted worse**, and resisted the techniques designed to correct the underestimate. Those at an intermediate level may be the most accurate [@hinds1999]. We read the abstract.

Jonathan Tullis and Brennen Feder found something similar in another task. The same people estimated how many others would be able to answer general knowledge questions, before and after learning the answers. As they learned, the estimates got worse. And the cause didn't seem to be too much weight given to their own experience: what they used as a clue became less informative [@tullis2022]. That changes the advice. Asking Betânia to "put herself in Gildo's shoes" tends to yield little, because the clue she would have to use has already faded. Neither study looked at programming, and that application is ours.

### What stays hidden and what moves up to the call
Removing the mark would please Gildo and expose 64 slots. Leaving it as it is would please the three and charge every new person nine days. The lesson has already given the criterion, in the part on context: whatever serves to log and protect can stay hidden, and whatever **changes the result** goes in the call.

The mark still takes care of the studio, the log and the song. The deduction now shows: `@on_air(advert_minutes=1)`. A new command displays the day's schedule with the minutes that will go out.

Nobody gets off free. There are 64 lines to alter, two days of Betânia's time, and three people who will read, every day, a number they didn't need. Betânia accepts, in public, that her mark had a defect. Gildo accepts that it stays. From now on, the forecast for the next newcomer comes from Gildo, who still remembers.

::: exercicio Report the stumble
You are the new person and you lost days to a piece of the project's magic. Write the message to the team in up to six sentences, without apologising for not knowing and without attacking whoever wrote it.
:::
::: solucao
One version: "I took nine days over my first slot, and four went on a single question: why did I ask for 30 minutes and get 29? The mark takes off a minute for adverts, and that shows neither in the call nor in the output. I understand that it exists so there is no silence on air, and I would keep that part hidden. I suggest showing in the call whatever changes the length. I can make the change in the 64 slots, with someone reviewing. Does anyone who uses it daily see a reason for the number to stay hidden?"

**Marking, from 0 to 5.** States the cost with a number and isolates the cause (1). Recognises what the magic protects (1). Asks for a change the size of the problem, and not the removal of everything (1). Takes on part of the work (1). Asks those who know the history, in a way that allows a contrary answer (1). "This is confusing" scores nothing: it describes the reader, and not the code.
:::

**One step up.** A principal measures an internal tool by two sums: what it prevents and what the next person costs. Otília had only the first. She celebrated two years without silence and, on the same wave, cut the induction week, because "the tool does it all". Gildo's nine days are, in part, that week charged later.

## Reflection and annotations: what is lost and what is gained
**Reflection** is a program examining and calling itself by names assembled on the spot, like the `globals()["price_" + kind]` of the challenge. Landman, Serebrenik and Vinju analysed its use in open Java projects. In 78% of them there was at least one use of the parts that analysis tools cannot resolve with certainty [@landman2017, p. 7]. The effect does not stay at the point of use. A single dynamic call may, in principle, reach any method in the system, and that blurs the entire call map [@landman2017, p. 2]. It is the same reason why the search for `price_half` found nothing.

**Annotations** sit halfway: the mark is in view, and the behaviour is not. Yu and others studied 1,094 Java projects. Almost three quarters of the values written in annotations, 73.71%, were text, which the compiler does not check. Among the annotations removed, 24.5% were wrong, notably those for dependency injection and data mapping. And, against intuition, annotated code tended to have **fewer** defects, in a small relationship [@yu2021, p. 2]. The people who knew the file best were also those who annotated most, so part of the effect may come from who does the writing.

And reading? Guerra and others, in a group with several Brazilian universities, showed 332 people 15 pairs of equivalent fragments, with and without annotations. There was no consensus in any of the five categories of use, not even when the answers were split by experience. About half had a firm preference, one way or the other [@guerra2024, p. 1-3 and 22-23]. The study measures what people find more readable, and not how long they take or how often they go wrong.

Taking the three together, the argument "decorators are ugly" is not settled by taste. Ask what the tool can still see. An annotation with a typed value remains checkable. One with free text has become reflection under another name.

## Dependency injection has been measured, and the gain is modest
The common argument says that injecting reduces coupling. Razina and Janzen compared 20 pairs of similar open projects, one with injection and one without. They found no correlation with coupling or cohesion, and noted only a trend towards lower coupling in projects with 10% or more of injection [@razina2007].

Sun and others returned to the question with 18 projects and a tool of their own. In the subset where they controlled for size, coupling **rose** with the proportion of injection. Their explanation is that the traditional measure does not distinguish who creates a dependency from who receives it [@sun2022, p. 7-10]. They propose another, which discounts injected dependencies. Notice the risk: a measure that subtracts injection will improve when there is more injection, by construction. This criticism is the lesson's own.

What remains in favour of injection is not coupling. It is what the till example showed: the gap appears at assembly, and the signature says what the object needs. The cost is in Laigner's catalogue, below, and in the difficulty of debugging that Fowler pointed out.

## Two incidents in which the implicit was expensive
**One flag with two meanings.** On 1 August 2012 the brokerage firm Knight Capital lost more than 460 million dollars in about 45 minutes. The order from the United States regulator describes the mechanism. The new program **reused** a flag that had once switched on an old function, abandoned years before and still present in the code. The installation missed one of the eight servers. There, the same flag, with the same value, switched on the old function [@sec2013, p. 5-6].

Read it with the definition from the start. The request was the same. The result depended on an input nobody could see: the version installed on that machine. The attempted repair removed the new code from the other seven servers, and the old function began to run on all of them [@sec2013, p. 8]. The report also points to the lack of a second person in the review and of an automatic brake. The flag was not the only cause.

**A query that relied on what it did not say.** On 18 November 2025 a good part of the traffic that goes through Cloudflare failed for about three hours. A query listed the columns of a table without saying in which database. It worked because the account could see only one. A change of permissions made a second one visible, the list came back with repeated rows, and the generated configuration file went over the limit of 200 items the program accepted [@cloudflare2025]. The query had a hidden input, the permissions of whoever ran it. An irony of the case: the change existed to make **explicit** an access that had been implicit.

The general figures point the same way. In 546 real configuration errors, between 70.0% and 85.5% were parameter values, and 12.2% to 29.7% of those came from values that did not agree with each other. Messages that pinpointed the error shortened the diagnosis by 3 to 13 times compared with ambiguous ones [@yin2011, p. 1-2]. At Facebook, 16% of the serious incidents in one quarter were related to configuration, and in 22% of those the configuration was **right**: it exposed a defect in the code [@tang2015, p. 12].

A cheap defence is to make the configuration say where each value came from and refuse unknown names.

```python rodar
layers = [
    ("command line", {}),
    ("environment", {"degrees": "240"}),
    ("file", {"degrees": "180", "degree_minimum": "100"}),
    ("default", {"degrees": "160", "minutes": "40"}),
]
KNOWN = {"degrees", "minutes"}


def assemble(layers):
    final, warnings = {}, []
    for origin, values in layers:
        for name, value in values.items():
            if name not in KNOWN:
                warnings.append(f"{name} in {origin}: unknown name")
            elif name not in final:
                final[name] = (value, origin)
    return final, warnings


final, warnings = assemble(layers)
for name, (value, origin) in final.items():
    print(f"{name} = {value} ({origin})")
print(warnings)
```

The temperature 240 came from the environment and beat the file. Without the origin on screen, somebody would spend the afternoon editing the file. The misspelling in `degree_minimum` became a warning, instead of silence.

## Too much explicitness also breaks things
**The chain of parameters.** A value crosses five functions that do not use it, to reach the sixth. Each one gained a dependency that is not its own. The symptom shows when the value changes type and six signatures change. The way out is to assemble, near the program's entry point, an object that already holds the value, and hand over the object. The lesson [aula:inverter] shows how that object is requested by contract.

**The fifteen-argument signature.** Everything is visible, and nobody can read it. If the arguments always travel together, they form a concept that deserves a name.

**Injection done badly.** Laigner and others, at PUC-Rio in Brazil, catalogued twelve ways of going wrong with dependency injection. Among them: asking through injection for something that is never used, handing a class too many dependencies, and calling the container directly, which brings the locator back through the back door [@laigner2022, p. 10]. At least nine of the twelve appeared frequently in the projects analysed [@laigner2022]. Using an injection framework does not make code explicit.

**The context object that carries everything.** `def charge(ctx)` has one parameter, and the signature tells you nothing. It is a global under another name. Ask for what you use: `charge(bank, amount)`.

## Two defences against the misspelt letter, and what neither sees
The repair in the first pass was `slots=True`, which rejects an unknown attribute on the spot. A type checker does the same without running. How much does that yield? Khan and others added annotations to code from 210 Python projects and checked whether `mypy` would have flagged defects that ended up being reported: 15% of them could have been prevented [@khan2022]. It is a real gain, and it leaves 85% to other defences.

Neither of the two flags the global that changes. `config["degrees"]` has the right type, the right name and the wrong value. For that case, the defence is to take the value out of the global or stop it from changing.

# agora
## Exercises, from basic to qualifying level
::: exercicio Classify the input
State the degree of visibility of each dependency and whether it is a hidden input by the definition: (a) `def postage(weight, rate=12)`; (b) `TAX = 0.1`, read by `def total(v)` and never altered; (c) `os.environ["RATE"]`, read inside the function.
::: solucao
(a) In the signature. It is not hidden: the default is fixed and immutable, and the result depends only on the arguments. Someone who reads only the call `postage(3)` still does not see the rate; that is why the second degree exists. (b) By searching, in the body. It is not hidden as long as the value does not change, because there is only one possible state. (c) By searching. It is hidden: the same argument gives different results on different machines. Read the variable once, at the program's entry point, and pass the value.
:::
:::

::: exercicio Repair the clock
`def overdue(bill): return bill["day"] < date.today()` fails in the test at midnight. Rewrite it so that the test does not depend on the day, and say who now calls the clock.
::: solucao
`def overdue(bill, today): return bill["day"] < today`. The edge of the program calls `date.today()` once and hands over the value. There is a further gain: a report that goes through a thousand bills uses the same day for all of them, even if it starts at 23:59.
:::
:::

::: exercicio How many runs?
A project has one test that dirties the state, three that clean it and one victim. How many runs in random order are needed for the chance of not seeing the failure to fall below 1%?
::: solucao
$p = 1/(3+2) = 0.2$. We want $(0.8)^r < 0.01$, that is, $r > \ln 0.01 / \ln 0.8 \approx 20.6$. That makes 21 runs. Note that the cleaning tests **hide** the defect: without them, seven would be enough, because $0.5^7 \approx 0.008$.
:::
:::

::: exercicio Several that dirty
Generalise the theorem: $m$ tests that dirty, $k$ that clean and one victim.
::: solucao
Look at the relative order of the $m+k+1$ tests. If the victim comes first, which has chance $1/(m+k+1)$, it passes. Otherwise the test immediately before it is, by symmetry, any of the $m+k$ with the same chance, and it fails if that is one of the $m$. So
$$ p = \frac{m+k}{m+k+1}\cdot\frac{m}{m+k} = \frac{m}{m+k+1}. $$
With $m = 1$, we recover $1/(k+2)$. With $k = 0$ and a large $m$, $p$ approaches 1: almost every order fails, and the team concludes that the victim "is broken", when the problem lies in the others.
:::
:::

::: exercicio Qualifying level: composition
Let $f$ and $h$ be functions that may read and write the state. (a) Show that, if both are explicit in their result and neither alters the state, the composition $h(f(a))$ is explicit and both calls can be cached. (b) Give an example in which both are explicit in their result, one alters the state, and swapping the order of two calls changes the result of the **program**. (c) What does this say about the definition?
::: solucao
(a) There are $g_f$ and $g_h$ with $f(a,s) = g_f(a)$ and $h(b,s) = g_h(b)$. The composition equals $g_h(g_f(a))$, which does not mention $s$. By the cache theorem, each one can be stored, and so can the composition.

(b) Let `f(a)` be the function that always returns `a` and first sets the oven to 240. Let `h(b)` be the one that always returns `b`. Both are explicit in their result. The program calls `f` and `bake_magic`, in different orders. `bake_magic` sees 240 in one order and 180 in the other. The result of `f` never changed; that of the program did.

(c) Being explicit in the result protects **whoever calls the function**. The absence of writing protects **everybody else**. A complete signature would tell both: what the result depends on and what gets altered. Python's signature has no place for the second. The function's documentation has to say it.
:::
:::

## A small research plan
**Question:** in your project, how many tests depend on order, and how long has that been so?

1. Run the suite 20 times in random order, keeping the seed of each run. Also run it 20 times in the original order.
2. Set aside the tests that fail only in random order.
3. For each one, cut the list of preceding tests in half, again and again, until you find the one that dirties.
4. Classify the shared state: module variable, cache, file, database, environment variable.
5. In the history, find the day on which the second of the two tests arrived. The difference to today is how long the defect slept.

The main threat: 20 runs may miss a victim protected by many cleaning tests. With $k = 8$, the chance of not seeing it is $0.9^{20} \approx 12\%$. Write that figure in the report.

# lembrar
## What is still under discussion
**Should the language enforce it?** In Koka, the compiler infers and checks the effects [@leijen2014]. Python leaves the decision to the team. The argument for enforcement is the cache theorem: tools become able to trust the signature. The argument against appears in the Scala data: when a language offers a way of leaving things out, almost every project uses it [@krikava2019, p. 3]. Writing everything is tiring, and tiredness is a real cost.

**Magic for whom?** A decorator is transparent to someone who uses the framework every day and opaque to someone who arrived yesterday. The searching cost depends on the person. This lesson's staircase of visibility measures what the **code** shows, and not what the person already knows. The study of annotations with 332 people found firm and opposite preferences [@guerra2024], which fits this reading. In this search we did not find a study that measures comprehension time while varying only the degree of visibility.

::: aberto How much reading time does each step of the staircase cost?
*Question:* how much longer does it take to find what a result depends on at each degree? *Method:* the same function in four versions, assigned at random to participants, with the task of predicting the output after a change. *Data:* time and correctness. *Threat:* in one-page programs, searching costs almost nothing, and the real effect appears in large projects; the experiment needs code with dozens of files.
:::

::: aberto Which signs in a test warn that it will depend on order?
Iraneide Lima, in a dissertation at the Federal University of Ceará, started from 82 Java projects with flaky tests to investigate whether bad habits in test code influence flakiness, and records that few studies address this relation [@lima2024]. *Question:* in Python, does a list of hidden names like the one our program makes predict which tests depend on order? *Method:* compute the list for each test and compare it with the result of randomising the order. *Threat:* the program does not see what the called functions read, and that hides precisely the hardest cases.
:::

## What would change this lesson's mind
- A measurement, in large projects, in which code with fewer hidden inputs is neither quicker to modify nor less prone to flaky tests. Only the argument from caching and retrying would remain.
- A tool that showed in the editor, next to each call, everything it reads and alters. The degree "by searching" would become worth almost as much as "in the call", and the parameter would lose part of its reason to exist.

For tomorrow's work, an order of priority. First, take out of the global whatever **changes**. Then read configuration, clock and random numbers once, at the entry point. Only after that worry about the constants. They are hardly ever the problem.
