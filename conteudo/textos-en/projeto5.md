# ideia
## What someone else can trust your command to do
The first pass ended with a command that works. The important word in the title of this lesson is the other one: **published**. To publish is to promise. From the moment somebody writes your command inside a script, every visible detail becomes a promise that this person has started to use, sometimes without you knowing.

::: definicao Contract of a command
The contract is everything that a caller can observe and use: the name, the options and their default values, what goes to the normal output, what goes to the error output, the exit code and what changes on disk. Whatever is outside the contract may change without notice. Whatever is inside it changes only with a new version and a warning.
:::

The most widely used versioning standard says the same thing in other words. Anyone who adopts it has to declare a public interface, and an incompatible change to that interface raises the first number of the version [@semver]. Changing the meaning of an exit code alters no name and breaks no import test. It is an incompatible change all the same, and one of the worst: whoever depended on the number carries on running, with the wrong answer.

## Zero, one and two form a ladder
The `repeats` command answers a question with three possible outcomes: I checked and it is clean, I checked and there are repeats, I could not check. What happens when it receives three files instead of one? Three answers have to be combined into a single number.

| Rule for combining | Saturday clean, Sunday with repeats | The flaw |
|---|---|---|
| keep the last code | depends on the order | a clean file at the end hides the others |
| add the codes | 1 | two files with repeats add up to 2, which means "I could not check" |
| keep the **largest** | 1 | neither of these |

```python rodar
from itertools import permutations

codes = [1, 2, 0]  # Saturday, children, Sunday


def combine(values):
    return max(values, default=0)


print("keep the last:", codes[-1])
print("sum of two files with repeats:", 1 + 1)
print("keep the largest:", combine(codes))
print("in any order:", {combine(order) for order in permutations(codes)})
print("no files:", combine([]))
```

::: teorema The largest code respects the order of severity
If 0, 1 and 2 are in increasing order of severity, then the largest of them (a) does not depend on the order of the files, (b) does not depend on how they were divided into groups and (c) is 0 if, and only if, every file was read and is clean.
:::

::: demonstracao
The maximum of two numbers does not change when they swap places, and $\max(\max(a,b),c)=\max(a,\max(b,c))$, because both sides are the largest of the three. This gives (a) and (b). For (c): if all of them are 0, the maximum is 0. If any is greater than 0, the maximum is at least that value, and so it is not 0.
:::

Item (b) is worth more than it seems. It allows you to check ten files on ten machines and combine the answers afterwards. Item (c) is what CI needs to know.

```svg alt="Three files with codes 1, 2 and 0 lead down to a box that keeps the largest, 2, with the words I could not check everything" legenda="Swap the files around: the result is the same. The text on the screen has to say which file failed, because the number does not."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><rect x="20" y="14" width="112" height="60" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="76" y="37" font-size="16" text-anchor="middle" fill="#e6edf3">Saturday</text><text x="76" y="63" font-size="20" text-anchor="middle" fill="#facc15" font-weight="700">1</text><path d="M76 76V100" stroke="#a9b7c6" stroke-width="2"/><rect x="144" y="14" width="112" height="60" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="37" font-size="16" text-anchor="middle" fill="#e6edf3">children</text><text x="200" y="63" font-size="20" text-anchor="middle" fill="#fb8b8b" font-weight="700">2</text><path d="M200 76V100" stroke="#a9b7c6" stroke-width="2"/><rect x="268" y="14" width="112" height="60" rx="8" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="324" y="37" font-size="16" text-anchor="middle" fill="#e6edf3">Sunday</text><text x="324" y="63" font-size="20" text-anchor="middle" fill="#34d399" font-weight="700">0</text><path d="M324 76V100" stroke="#a9b7c6" stroke-width="2"/><path d="M76 100H324M200 100V116" stroke="#a9b7c6" stroke-width="2"/><path d="M193 112l7 10 7-10z" fill="#a9b7c6"/><rect x="100" y="126" width="200" height="56" rx="8" fill="#3a1d22" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="149" font-size="16" text-anchor="middle" fill="#e6edf3">the largest wins</text><text x="200" y="173" font-size="20" text-anchor="middle" fill="#fb8b8b" font-weight="700">2</text><text x="200" y="208" font-size="16" text-anchor="middle" fill="#a9b7c6">I could not check everything</text></svg>
```

The ladder has a cost that should be stated: with the largest code, an unreadable file hides the fact that another one has repeats. The number loses that information, and so the text on the screen has to carry it, file by file.

## Are "Ana Reis" and "ana reis" the same entry?
The heart of the program decides when two entries are equal. The first pass solved it by removing spaces and evening out the letters. That trick has a name and a guarantee.

::: definicao Key
A key is a function that turns each name into a standardised text. Two names are "equal for the command" when their keys are identical.
:::

Comparing by key always divides the list into groups that do not overlap. Every name is equal to itself; if A equals B, B equals A; if A equals B and B equals C, all three have the same key. In mathematics this is an **equivalence relation**. The property that the alternatives tend to lack is the last one, transitivity. See what happens with a rule that looks cleverer, accepting one letter of difference:

```python rodar
def similar(a, b):
    changes = sum(x != y for x, y in zip(a, b))
    return len(a) == len(b) and changes <= 1


names = ["lia", "lea", "leo"]
print("lia and lea:", similar("lia", "lea"))
print("lea and leo:", similar("lea", "leo"))
print("lia and leo:", similar("lia", "leo"))
```

Lia looks like Lea, Lea looks like Leo, and Lia does not look like Leo. How many people are there in this list? The rule does not answer. The result comes to depend on who was compared first, and a program whose answer changes with the order of the list is no good for blocking an entry. "Similar" helps to **suggest** pairs for somebody to look at. To **decide** by itself, the command needs a key.

## Five people around thirty lines
The running group Passo Junto is fictional, and so are the people.

| Who | What they do | What they are protecting this week |
|---|---|---|
| **Tainá** | joined the project two months ago; wrote the command and asked for the review | finishing her first delivery |
| **Osvaldo** | has maintained the repository for six years; reviews at night, after work | nobody having to wake him on race day |
| **Mirela** | wrote the name cleaning, in a branch that was left standing | her work not disappearing |
| **Bira** | has the race numbers printed with a script | the script not stopping on Friday |
| **Samira** | coordinates the race | having the list on Thursday |

On Tuesday night, Osvaldo left the first comment on Tainá's change:

"Finding repeats is what this command was made to do. If it did the job, the code is 0. I won't approve it with 1."

Tainá read it on the bus. She had chosen 1 on purpose, had tested it and had written the reason in the README. Her first impulse was to answer at once: "It's in the README." Her second was to change it to 0 and be done with it.

Hold on to this scene. Its technical question is a truly good one, because there are famous programs on both sides. And Tainá's two first impulses are the two most common ways of losing a good discussion: answering in order to win and giving in to make it stop.

Receiving criticism of your own work is the subject of [aula:projeto3]; disagreeing and then upholding the decision, of [aula:discordar]; and a conflict that has already become personal, of [aula:conflitotime]. Here the subject is review as a relationship: two people who will meet again at the next request, and at the one after that.

::: definicao Review as a relationship
A review produces two things at once: a decision about the code and a memory of what it was like to decide with that person. The second enters the room before the first in every request that comes afterwards.
:::

# imagine
## The box helps until somebody changes what is inside it
The first-aid kit is right that the project is used by a nervous person, far from whoever packed it. It hides three things.

- **The kit has no dependants.** Changing the brand of plaster breaks nobody's house. Changing the exit code breaks Bira's script.
- **The kit has one owner.** In the project, the people who write, approve, maintain and use are different people, in different kinds of hurry.
- **The box does not show who filled it.** In Git, it shows. The history keeps names, and the choice of a button at merge time can erase some of them.

A second image covers what is missing: a restaurant's recipe book, written by several hands. The recipe has to work on Friday night, and whoever changed it signs beside it. If somebody makes a clean copy and signs alone, the food is still good and one person stops writing in the book.

# preveja
## Four predictions about the same line
The command returns 1 when it finds repeats. Bira is going to use it inside a script. Before running it, say what happens in each case: (1) the command alone; (2) inside a script with `set -e`, which orders a stop at the first command that fails; (3) with the output passing through `tee`, which shows it on the screen and writes it to a file; (4) the same as 3, with `pipefail` switched on.

The program below is a short imitation of `repeats`, written in shell so that it fits here.

```shell rodar
printf 'ana reis\nlia souza\nana reis\n' > list.txt
cat > repeats <<'END'
[ -r "$1" ] || { echo "could not read $1" >&2; exit 2; }
found=$(sort "$1" | uniq -d)
echo "${found:-no repeats}"
[ -z "$found" ]
END
echo "1. alone"
bash repeats list.txt; echo "   code $?"
echo "2. with set -e"
bash -c 'set -e
bash repeats list.txt
echo "printed the numbers"'; echo "   code $?"
echo "3. with tee"
bash repeats list.txt | tee copy.txt; echo "   code $?"
echo "4. with tee and pipefail"
bash -c 'set -o pipefail
bash repeats list.txt | tee copy.txt'; echo "   code $?"
```

Case 2 stops before printing, and that is what Bira wants this Friday. Case 3 is the frightening one: **the same list with repeats became 0**. The number of a sequence of commands joined by `|` is, by custom, that of the last one, and `tee` did its job. The `pipefail` option makes the sequence take all of them into account, and it entered the 2024 edition of the POSIX standard [@posixshell, section 2.9.2]. A perfect exit code can be lost by whoever calls it. The README needs an example with `|`, and not only the table of numbers.

## What people predict about their own writing
The other prediction in this lesson is about comments. You write "why didn't you use `Counter`?" out of sincere curiosity. How much of that arrives?

Justin Kruger and colleagues ran five experiments with e-mail messages. People believed that they conveyed tone, such as sarcasm or humour, better than they really did. The proposed explanation is that the writer "hears" their own voice when rereading, and cannot switch that voice off to imagine the other person's reading [@kruger2005]. The experiments are about e-mail, not code review. The bridge is this lesson's, and the condition is the same: short text, with no face and no intonation.

Raymond Friedman and Steven Currall went further, in a theoretical article: they proposed that the very structure of e-mail favours the escalation of a dispute, and that knowing the other person well softens this [@friedman2003]. These are propositions to be tested, not results.

## What people predict about who causes the delay
Ask a team why changes take so long, and many people will say: "because nobody reviews". A team at Microsoft read by hand 200 changes that had been standing for at least 14 days, to find out who had to take the next step. In 70, it was the reviewer. In the other 130, it was **the person who had written the change** [@maddila2023, table 3].

This is a sample of one company's repositories, containing only very late changes. It does not prove that your team works like that. It proves that the usual answer deserves checking before it becomes an accusation. Osvaldo commented on Tuesday. If Tainá replies on Friday, those three days are hers, even if it feels as though Osvaldo is holding her back.

# rodar
## The path from `repeats` being typed to the number returned
When somebody installs the package and types `repeats entries.txt`, no file with that name was written by you. The installer created it. The line `repeats = "repeats:main"` in `pyproject.toml` is an **entry point** in the `console_scripts` group, and for it the installer generates a small program that calls the function [@entrypoints]. In practice, this program imports `main` and hands whatever it returns to `sys.exit`.

The passage through `sys.exit` has rules of its own. Predict the right-hand column before running it:

```python rodar
import subprocess
import sys


def code(returned):
    program = f"import sys; sys.exit({returned})"
    r = subprocess.run([sys.executable, "-c", program], capture_output=True)
    return r.returncode


for returned in ("None", "True", "'done'", "3", "256"):
    print(f"main returns {returned:>8}: code {code(returned)}")
```

| What `main` returns | What the system receives | The defect this hides |
|---|---|---|
| nothing (`None`) | 0 | forgetting the `return` becomes "it is clean" |
| `True` | 1 | "it worked" becomes a failure, because `True` is worth 1 |
| a text | 1, and the text goes to the error output | "I read the file" becomes a failure |
| 256 | 0 | **counting repeats in the exit code** |

The last row deserves a pause. Somebody proposes returning the number of repeats, because "that way the number says more". It works with 3. With 256 repeats, the system keeps only the remainder of the division by 256, and a list full of problems comes out as clean. The Python documentation warns that most systems require values from 0 to 127 and that outside this the result is undefined [@pysys]. Quantity goes in the text. The exit code says which of the situations happened.

## Two ways out, for two readers
The result leaves by the normal output, and the log by the error output. The separation lets you write `repeats entries.txt > names.txt` and have only names in the file, while the log stays on the screen.

Choosing what goes into the log is also a choice about people. The lesson's solution records `lines=4 repeats=1`, and never "ana reis". A log is often kept for longer, in more places and with more readers than the result. People who entered a race did not authorise their names to sit on a CI server for a year. The lesson [aula:logseguro] shows how to allow fields by list.

## What changes when the list grows
The first version calls `count` for every name. With $n$ names and no repeats, that is $n$ searches of $n$ comparisons, or $n^2$. With 800 entries, 640,000 comparisons: nobody notices. With 100,000, ten billion. The solution's version uses `Counter`, which goes through the list once and keeps the count in a dictionary. The average work grows along with $n$, plus the sorting of the few names found.

Slowness, however, is not what matters most among the things that grow with the square. That is the number of **pairs of different people with the same name**.

```python rodar
EQUAL = 1 / 50_000  # chance that two people have the
#                      same name; invented number


def pairs(n):
    return n * (n - 1) // 2


for n in (80, 400, 800, 1600):
    expected = pairs(n) * EQUAL
    print(f"{n:>5} entries: {pairs(n):>8} pairs, {expected:5.2f} of namesakes")
```

::: teorema Doubling the race quadruples the false alarms
If every pair of entries from different people has the same chance $q$ of bringing equal names, the expected number of pairs of namesakes among $n$ entries is $q\,n(n-1)/2$.
:::

::: demonstracao
There are $n(n-1)/2$ pairs. Give each one the value 1 if the names coincide and 0 if not. The expected value of each is $q$. The expected value of the sum is the sum of the expected values, **even if the pairs are not independent**, and that gives $q\,n(n-1)/2$. When $n$ doubles, the product $n(n-1)$ becomes a little more than four times larger.
:::

```svg alt="Four bars: 80 entries, 0.1 expected pair; 400, 1.6; 800, 6.4; 1,600, 25.6" legenda="In the last two steps the race doubles and the pairs quadruple. The first step, from 80 to 400, is five times. The chance of 1 in 50,000 is invented."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#a9b7c6">expected pairs of namesakes</text><path d="M40 210H385" stroke="#33465a" stroke-width="2"/><rect x="56" y="207" width="52" height="3" rx="3" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2.5"/><text x="82" y="197" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">0.1</text><text x="82" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">80</text><rect x="140" y="201" width="52" height="9" rx="3" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2.5"/><text x="166" y="191.04" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">1.6</text><text x="166" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">400</text><rect x="224" y="174" width="52" height="36" rx="3" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2.5"/><text x="250" y="164.216" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">6.4</text><text x="250" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">800</text><rect x="308" y="67" width="52" height="143" rx="3" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2.5"/><text x="334" y="56.75200000000001" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">25.6</text><text x="334" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">1,600</text><text x="200" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">entries</text></svg>
```

The chance of 1 in 50,000 is invented, and so is the assumption that it is the same for all pairs: common names repeat far more. The shape of the curve does not depend on the number. A neighbourhood race with 80 people will almost never see the problem. The same race two years later, with 1,600, will see dozens per edition.

This changes what the command can promise. **An equal name is a reason to look, not proof that somebody entered twice.** If Bira connects the command to an automatic removal, the second Ana Reis arrives on Sunday with her family, in her trainers, and her name is not on the list. Nobody there will blame a function. The README has to say it in full: "points out entries to check; do not delete them without speaking to the person".

# linhas
## Line 4: equal for whom?
Line 4 uses `strip().lower()`. It treats "Ana" and " ana " as the same person. There are two cases it gets wrong in silence, one in each direction.

```python rodar
import unicodedata as u


def key(name):
    return u.normalize("NFC", " ".join(name.split()).casefold())


def no_accents(name):
    letters = u.normalize("NFD", key(name))
    return "".join(c for c in letters if not u.combining(c))


a, b = "José Lima", "Jose\u0301 Lima"
print(a, "|", b, "| lengths", len(a), len(b))
print("does lower match them?", a.lower() == b.lower())
print("does the key match them?", key(a) == key(b))
print(
    "João and Joao: key",
    key("João") == key("Joao"),
    "| no accents",
    no_accents("João") == no_accents("Joao"),
)
print("Lais and Laís: no accents", no_accents("Lais") == no_accents("Laís"))
```

**First mistake: failing to find.** The two "José" are identical on the screen and different in memory. In one, the "é" is a single character. In the other, it is an "e" followed by a separate accent, a form that appears in some systems and forms. The Unicode standard calls the two canonically equivalent: they represent the same text and should look and behave the same way. The normalised form NFC brings the two together [@uax15, sections 1.1 and 1.2]. `casefold` also goes further than `lower`: the Python documentation describes it as more aggressive, made to remove every difference between capitals and small letters [@pystr].

**Second mistake: finding too much.** Removing the accent joins "João" and "Joao", which are usually the same person on two forms. It also joins "Lais" and "Laís", who may be two.

The W3C guide to names points out that people in Brazil may have three or four family names, in an order that varies, and that forms go wrong when they assume a single model [@w3cnomes]. No key repairs that. What you choose is **which mistake costs more**.

| If the command... | who pays | what it costs to undo |
|---|---|---|
| lets a repeat through | Bira, with one race number too many | a few pence |
| joins two different people, and somebody looks | whoever checks, with a phone call | two minutes |
| joins two different people, and the script deletes | one of them, on race day | it cannot be undone |

The team settled on the key that keeps accents, by default. Removing accents became an idea recorded for later. The criterion is not technical, although the implementation is: between two mistakes, the tool should prefer the one that the person affected can see and correct.

## The conversation about code 1, comment by comment
Go back to Osvaldo's comment: "If it did the job, the code is 0. I won't approve it with 1." In [aula:revisar], a comment is classified as a defect, a risk or a matter of taste. His looks like taste. It is not, and finding that out took one question.

Tainá waited for the bus to arrive and wrote:

"Osvaldo, I want to understand what the 1 breaks for you. Do you have a particular script in mind? From my side: I chose 1 because Bira wants the printing to stop when there is a repeat. If I return 0, his script has to read the text on the screen."

He answered the following night: "I was thinking of the Monday report. It runs ten commands with `set -e`. The day somebody puts yours in there, the first list with a repeat brings down the other nine. I have already lost a night to that, with another command."

Now there is a **risk**, with a scenario. And there are two legitimate interests: Bira needs the script to **stop**; Osvaldo needs the report **not to stop**. The same number cannot serve both.

Tainá went to see how other programs had solved it. Both sides have precedent:

| Program | Found what it was looking for | Did not find it | Error |
|---|---|---|---|
| `grep` | 0 | 1 | greater than 1 [@posixgrep] |
| `git diff`, no option | 0 | 0 | another number |
| `git diff --exit-code` | 1, if there is a difference | 0 | another number [@gitdiff] |

Git is the most instructive case. The ordinary behaviour does not report the difference in the code, and an **option** changes that for those who want to automate. What Osvaldo was asking for and what Tainá had made are the same design, with the default swapped.

## The decision, with the price written down
| Option | Gains | Costs |
|---|---|---|
| always 0 | no script stops by mistake | Bira has to interpret text; a careless script carries on with the dirty list |
| 1 when there are repeats | stopping is the natural behaviour | every script that chains several commands has to handle the 1 |
| 0 by default, an option to return 1 | surprises nobody who already uses it | whoever forgets the option is not protected |
| **1 by default, `--list-only` returns 0** | whoever forgets the option stops, and does not carry on | one more option to test, explain and maintain for years |

The last one won. Whoever forgets the option will see a noisy stop, instead of a wrong and silent print run. The price is real, and most of it is Osvaldo's: he will be maintaining the option long after Tainá has moved to another project. That is why the record of the decision has his name on the argument that changed it:

"Code 1 when there are repeats. **Osvaldo's objection:** it brings down the Monday report, which uses `set -e`. **Answer:** `--list-only` returns 0 whenever the reading has finished; the report uses this option, and there is a test for it. **What we lose:** one more option in the contract. **We review it if:** two or more scripts need the option, a sign that the default is the wrong way round."

```svg alt="Bira needs the script to stop and Osvaldo needs the report not to stop; one number cannot serve both; the way out is code 1 by default and an option that returns 0" legenda="From top to bottom: the interests, the deadlock and the decision. The deadlock goes away when you ask what each person wants the number for."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><rect x="10" y="12" width="182" height="72" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="101.0" y="34" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">Bira</text><text x="101.0" y="55" font-size="15" text-anchor="middle" fill="#e6edf3">the script must</text><text x="101.0" y="74" font-size="15" text-anchor="middle" fill="#e6edf3">stop</text><rect x="208" y="12" width="182" height="72" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="299.0" y="34" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">Osvaldo</text><text x="299.0" y="55" font-size="15" text-anchor="middle" fill="#e6edf3">the report must</text><text x="299.0" y="74" font-size="15" text-anchor="middle" fill="#e6edf3">not stop</text><path d="M101 86V112M299 86V112M101 112H299M200 112V126" stroke="#a9b7c6" stroke-width="2" fill="none"/><text x="200" y="146" font-size="16" text-anchor="middle" fill="#a9b7c6">one number cannot serve both</text><path d="M200 154V168M101 168H299M101 168V182M299 168V182" stroke="#a9b7c6" stroke-width="2" fill="none"/><rect x="10" y="184" width="182" height="54" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="101.0" y="206" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">code 1</text><text x="101.0" y="227" font-size="15" text-anchor="middle" fill="#e6edf3">by default</text><rect x="208" y="184" width="182" height="54" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="299.0" y="206" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">--list-only</text><text x="299.0" y="227" font-size="15" text-anchor="middle" fill="#e6edf3">returns 0</text></svg>
```

Osvaldo did not get what he asked for. He got his reason resolved. The community that writes the standards of the internet has a text about this difference. A technical objection has to be **addressed**, which does not oblige anyone to **accommodate** it. And counting votes does not replace the answer: the majority may be in agreement and still owe an explanation to whoever disagrees [@resnick2014, sections 3 and 6]. The same text criticises giving in out of tiredness, because the objection is still there, unanswered [@resnick2014, section 2]. That is what would have happened if Tainá had changed it to 0 "and been done with it".

## How to disagree in writing with someone you will meet again
The conversation between Tainá and Osvaldo can be taken apart into five moves. The model is this lesson's, built on the sources cited.

1. **Say what the other person is protecting, in their words.** "You want to keep the Monday report from falling over." If you cannot write that sentence, it is not yet time to disagree. It is time to ask.
2. **Put the fact where it can be checked.** A command that the person can run is worth more than three paragraphs. Google's review guide says that technical facts and data weigh more than opinion and preference, and that, if the author shows that several approaches are equally good, the author's preference prevails [@googlecr].
3. **Bring an option that costs you something.** Tainá offered to write the new option and the test for the report. A proposal that only the other person pays for is an order with good manners.
4. **Say what would change your mind.** "If more than one script is in this situation, I will swap the default."
5. **Agree when, and who decides.** "If we haven't settled it by noon on Thursday, Samira chooses between the two, because the race is hers." A discussion with no deadline is decided by whoever holds the approval button.

A question from the same text on internet standards works as a shortcut. Instead of "does everybody agree?", ask: "is there anyone who **cannot live** with this? Why?" [@resnick2014, section 2]. The first question collects preferences. The second collects defects.

And there is a limit to the number of rounds. In the Google study that we will see below, the median review had 3 batches of comments, and the longest tenth had 9 or more [@egelman2020, section 2.3]. A rule of thumb from this lesson: on the third round about the **same** point, change channel. Ten minutes of conversation, and then a written summary in the request, for those who were not there. The summary is not optional: without it, the decision disappears, and the next person reopens the discussion.

## Who signs when several commits become one
The change was approved on Wednesday. Osvaldo pressed the usual button, which joins all the commits of the branch into one. See what happens to the names:

```shell rodar
git init -q race && cd race
echo "def repeats(): pass" > repeats.py
git add . && git commit -q -m "start the project"
git switch -q -c command
echo "# clean names" >> repeats.py
git commit -q -a --author="Mirela <mirela@example.com>" -m "clean names"
echo "# read arguments" >> repeats.py
git commit -q -a --author="Tainá <taina@example.com>" -m "create the command"
echo "on the branch:"
git log --format='  %an: %s' main..command
git switch -q main
git merge -q --squash command > /dev/null
git commit -q -m "repeats becomes a command"
echo "on the main line:"
git log -1 --format='  %an: %s'
echo "who blame points to, line by line:"
git blame --line-porcelain repeats.py | sed -n 's/^author /  /p'
```

The final file is identical. The two authors have vanished, and the main line says that Ana wrote everything. Ana is the name of whoever pressed the button in this simulation. The Git manual explains why: `--squash` prepares the result of the merge and does **not** record that there was a merge, and the commit that follows is an ordinary commit, by whoever makes it [@gitmerge]. The GitHub documentation lists this among the disadvantages: you lose the information about who wrote the squashed commits [@ghjuntar].

```svg alt="The branch has one commit by Mirela and one by Tainá; on the main line there is one, with the name of whoever pressed the button; the Co-authored-by line brings Mirela's name back" legenda="Follow the arrow. The code arrives whole and the names do not. The green line is typed into the commit message."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#a9b7c6">branch</text><circle cx="130" cy="50" r="17" fill="#c084fc" fill-opacity=".3" stroke="#c084fc" stroke-width="3"/><text x="130" y="90" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">Mirela</text><circle cx="260" cy="50" r="17" fill="#facc15" fill-opacity=".3" stroke="#facc15" stroke-width="3"/><text x="260" y="90" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">Tainá</text><path d="M147 50H243M260 98V120" stroke="#a9b7c6" stroke-width="2"/><path d="M253 116l7 10 7-10z" fill="#a9b7c6"/><text x="246" y="116" font-size="15" text-anchor="end" fill="#a9b7c6">squash into one</text><text x="14" y="150" font-size="16" text-anchor="start" fill="#a9b7c6">main</text><path d="M100 176H380" stroke="#a9b7c6" stroke-width="2"/><circle cx="130" cy="176" r="12" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><circle cx="260" cy="176" r="17" fill="#6aaeff" fill-opacity=".3" stroke="#6aaeff" stroke-width="3"/><text x="260" y="216" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">only whoever pressed the button</text><text x="200" y="246" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">+ Co-authored-by: Mirela</text></svg>
```

Osvaldo did not mean to take anything from anyone. He wants a main line with a readable history, and he is right: nobody needs to read "fix comma" two years from now. The remedy is not to forbid the button. It is to write the names in the message, in lines that programs recognise:

```shell rodar
git init -q race && cd race
echo "def repeats(): pass" > repeats.py && git add .
git commit -q --author="Tainá <taina@example.com>" -m "Turn repeats into a command

The printing script has to stop when there are repeats.

Co-authored-by: Mirela <mirela@example.com>
Reviewed-by: Osvaldo <osvaldo@example.com>"
git shortlog -s --group=author --group=trailer:co-authored-by HEAD
echo "reviewed by: $(git log -1 --format='%(trailers:key=Reviewed-by,valueonly)')"
```

The `Co-authored-by` line is a custom that GitHub understands and adds to the person's profile, provided the address is the one on their account [@ghcoautoria]. The `Reviewed-by` line gives a name to work that almost never shows. Writing them takes a minute. Ask first which address the person wants to use, because it will be public for good.

There is a second eraser, a more discreet one. Automatic formatting of the whole project makes `git blame` point to whoever ran the tool. Git accepts a list of commits to ignore, and the current version of the manual names the file `.git-blame-ignore-revs`, at the root of the project, read by default [@gitblame]. The name of the command, incidentally, is misleading: it is better for finding **whom to ask** than whom to blame.

## Credit is memory, and memory leans to one side
Mirela saw the change on the main line and said nothing. On Thursday she asked Tainá in private: "Wasn't that cleaning mine?" Tainá said yes, and thought that everybody knew. Nobody knew.

Before looking for a culprit, consider what is known about memory in groups. Juliana Schroeder, Eugene Caruso and Nicholas Epley showed that, when each person estimates their own share of a piece of work, the total tends to exceed 100%. The excess grows with the size of the group. It fell considerably when people thought **first** about what the others had contributed [@schroeder2014]. Each one remembers what they did, and did not see what the others did.

The remedy comes out of the result itself: before writing the commit message, list what the **others** did.

And code is not the only contribution. Jean-Gabriel Young and colleagues compared thousands of projects that write down every kind of contribution with what GitHub shows by itself. The record kept by the community makes visible work such as having the idea and finding the defect. It has holes too: there are projects in which people with commits do not appear in the hand-made list [@young2021, sections IV and V]. Neither system is enough alone.

John Meluso and colleagues asked 142 people from open projects. They reported receiving credit for about half of their tasks, and that two in every three are not fully visible [@meluso2025, section 4]. The participants came from an invitation on social media, and the number is a perception, not a measurement. Science is trying another way out: listing **roles** (who designed, who programmed, who analysed) instead of a row of names [@holcombe2019].

For `repeats`, three lines in the README will do: "Command: Tainá. Name cleaning: Mirela. Design of the exit codes: discussion with Osvaldo in request 31."

## One step up
A **principal** notices that the five people behaved well and that a name vanished all the same. She does not ask for more attention: she changes the merge message template so that it already carries the list of co-authors, and writes down once, for every command in the house, what each exit code means. The next pair will not need to have this conversation again.

A **director** looks at Osvaldo. Six years, one person, reviewing at night, after work. His strictness is what is left of a service with no hours and no substitute. Her question is not "why is he so hard?" but "why does the organisation depend on his evenings?". The decision that belongs to her is to give review time during working hours and to give a second person the power to approve. On this list, she is the only one who can do that.

# quebre
## Two green requests, and a red Friday
On Friday at 3 pm, three changes want to enter the main line, and the numbers are to be printed at 5 pm.

- **Tainá**, request 31: creates the command, with the option `--minimum`. Green.
- **Osvaldo**, request 32: standardises the option names in the house commands. Green. He renamed `--minimum` to `--times`.
- **Bira**, request 33: the printing script, which calls `repeats --minimum 2`. Green.

Each one was tested against yesterday's main line. Together they break, and Git reports no conflict, because nobody touched the same lines. The lesson [aula:trunk] shows why separate tests do not guarantee the sum and what a merge queue solves. What matters here is the question the tool does not ask: **who redoes the work?**

Whoever goes in first redoes nothing. Whoever goes in last redoes it for everyone. Osvaldo has administrator permission and tends to go in first, without noticing that this is a privilege: he reviews at night, when nobody else is there, and merges his own work while he is at it. Tainá, who depends on his approval, is always at the end.

It can be measured. Suppose that $\lambda$ changes a day enter the main line, and that each has a chance $p$ of forcing you to redo something. If your request waits $d$ days, the expected number of times you redo it is $\lambda p d$. With four changes a day and $p = 0.1$, invented numbers:

| Wait | Times redone, on average | Chance of redoing it at least once |
|---|---|---|
| 1 day | 0.4 | 33% |
| 3 days | 1.2 | 70% |
| 5 days | 2.0 | 86% |

The last column is $1 - e^{-\lambda p d}$, and it assumes that changes arrive and get in the way independently. The sum says something that the complaint "nobody reviews" does not: **waiting produces work, and it falls on the person who waited**. Whoever reviews slowly does not see this cost, because it turns up in somebody else's afternoon.

```svg alt="Curve that rises with the days of waiting: 33% at one day, 70% at three and 86% at five" legenda="The person who waits is the person who redoes the work. Four merges a day and a 10% chance of each getting in the way, invented numbers."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#a9b7c6">chance of redoing it at least once</text><path d="M50 40V210H376" stroke="#33465a" stroke-width="2" fill="none"/><path d="M50 210 L56 203 L62 197 L69 191 L75 185 L81 179 L87 174 L93 168 L100 163 L106 159 L112 154 L118 149 L124 145 L131 141 L137 137 L143 133 L149 130 L155 126 L162 123 L168 120 L174 116 L180 113 L186 111 L193 108 L199 105 L205 103 L211 100 L217 98 L224 95 L230 93 L236 91 L242 89 L248 87 L255 85 L261 84 L267 82 L273 80 L279 79 L286 77 L292 76 L298 74 L304 73 L310 72 L317 70 L323 69 L329 68 L335 67 L341 66 L348 65 L354 64 L360 63" stroke="#fb8b8b" stroke-width="4" fill="none"/><circle cx="112" cy="154" r="6" fill="#fb8b8b"/><text x="124" y="167.95440782605868" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">33%</text><text x="112" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">1</text><circle cx="236" cy="91" r="6" fill="#fb8b8b"/><text x="246" y="111.20301602507433" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">70%</text><text x="236" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">3</text><circle cx="360" cy="63" r="6" fill="#fb8b8b"/><text x="356" y="51.00699815022415" font-size="17" text-anchor="end" fill="#e6edf3" font-weight="700">86%</text><text x="360" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">5</text><text x="200" y="256" font-size="16" text-anchor="middle" fill="#a9b7c6">days waiting for the review</text></svg>
```

On that Friday, the best order was one that nobody had asked for: Tainá, Bira and, on Monday, Osvaldo. His request had no deadline, and the other two had. The cost is an honest one: Osvaldo redoes the renaming on Monday, now with two more files, and keeps the old name working for one version, because `--minimum` is already in the contract. Samira asked him in one sentence: "Can you wait until Monday? The numbers go out at 5 pm, and yours is the only change without a date." He could. Nobody had asked.

## When review hurts: what has been measured
Carolyn Egelman and colleagues, at Google, studied reviews in which the author felt pushed back: approval withheld without need, excessive demands, personal conflict. 1,317 people answered. Three numbers help to put the scene in its place.

**It is rare per review.** In ordinary changes, with no warning sign, 2% of authors reported personal conflict [@egelman2020, section 3.1].

**It is common per person.** At the same time, 26% said they had a bad experience with review at least once a month. The authors of the study warn that this question was an open one: most of it is probably delay, and not conflict [@egelman2020, section 3.1].

**You can switch on an alert, but not pass judgement.** Reviews that were very long in the reviewer's time, in the author's time and in the number of rounds brought at least one of these feelings in 49% of cases, against 7% in the others [@egelman2020, table 3]. The alert catches almost all the bad cases, between 87% and 100%. And it errs a great deal the other way: out of every 100 alerts for a given feeling, only 6 to 11 are right [@egelman2020, table 4].

```svg alt="One hundred circles: ten filled, with conflict, and ninety empty, with no conflict" legenda="Each circle is a review the alert pointed at. Precision of 0.10, from table 4 of Egelman and colleagues, 2020. It serves to offer help, not to assess anyone."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#a9b7c6">100 alerts of personal conflict</text><circle cx="56.0" cy="52" r="6" fill="#fb8b8b"/><circle cx="71.2" cy="52" r="6" fill="#fb8b8b"/><circle cx="86.4" cy="52" r="6" fill="#fb8b8b"/><circle cx="101.6" cy="52" r="6" fill="#fb8b8b"/><circle cx="116.8" cy="52" r="6" fill="#fb8b8b"/><circle cx="132.0" cy="52" r="6" fill="#fb8b8b"/><circle cx="147.2" cy="52" r="6" fill="#fb8b8b"/><circle cx="162.4" cy="52" r="6" fill="#fb8b8b"/><circle cx="177.6" cy="52" r="6" fill="#fb8b8b"/><circle cx="192.8" cy="52" r="6" fill="#fb8b8b"/><circle cx="208.0" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="223.2" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="238.4" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="253.6" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="268.8" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="284.0" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="299.2" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="314.4" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="329.6" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="344.8" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="56.0" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="71.2" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="86.4" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="101.6" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="116.8" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="132.0" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="147.2" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="162.4" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="177.6" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="192.8" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="208.0" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="223.2" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="238.4" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="253.6" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="268.8" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="284.0" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="299.2" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="314.4" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="329.6" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="344.8" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="56.0" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="71.2" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="86.4" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="101.6" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="116.8" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="132.0" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="147.2" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="162.4" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="177.6" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="192.8" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="208.0" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="223.2" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="238.4" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="253.6" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="268.8" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="284.0" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="299.2" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="314.4" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="329.6" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="344.8" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="56.0" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="71.2" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="86.4" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="101.6" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="116.8" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="132.0" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="147.2" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="162.4" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="177.6" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="192.8" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="208.0" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="223.2" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="238.4" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="253.6" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="268.8" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="284.0" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="299.2" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="314.4" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="329.6" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="344.8" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="56.0" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="71.2" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="86.4" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="101.6" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="116.8" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="132.0" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="147.2" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="162.4" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="177.6" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="192.8" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="208.0" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="223.2" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="238.4" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="253.6" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="268.8" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="284.0" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="299.2" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="314.4" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="329.6" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="344.8" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><text x="56" y="184" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">● 10 with conflict</text><text x="56" y="208" font-size="16" text-anchor="start" fill="#a9b7c6" font-weight="700">○ 90 with no conflict</text></svg>
```

Read the drawing like someone who finds this dashboard on their desk. Used to offer help ("this review is getting long, would you like to talk?"), an alert that is wrong nine times in ten costs little. Used to grade reviewers, it accuses nine innocent people for every real case. The same number serves one purpose and not the other. The authors themselves propose the first use.

The study comes from a single company, and they ask for replication before anyone generalises.

## Disagreement about ideas is neither always good nor always bad
A much repeated piece of advice says that conflict about the task improves the result, and that only personal conflict does damage. The meta-analyses complicate the sentence.

In 2003, De Dreu and Weingart found a strong negative association with performance for **both** types [@dedreu2003]. In 2012, de Wit, Greer and Jehn gathered 116 studies, with 8,880 groups. Relationship conflict remained associated with worse results. Task conflict did not: the strong negative link disappeared, and it was more favourable in studies where the two types went together only a little [@dewit2012].

This lesson's reading: discussing code 1 did `repeats` good **because** the discussion did not turn into "Osvaldo is stubborn" or "Tainá knows nothing about scripts". The two conflicts do not separate by themselves. That is what the five moves of the previous part try to protect. These are correlations between groups, and not proof of cause.

In the interviews by Pavlína Wurzel Gonçalves and colleagues, with 22 people who review code, almost all had been through conflict in review, and many treated it as normal. Among the bad effects were withdrawing and losing trust in the process. Among the good ones, better code, new standards and solutions that nobody had brought [@goncalves2022, sections 4.1 and 4.3]. The same process yields both results.

## What people with power do not see
Isabella Ferreira and colleagues read 1,545 e-mails about rejected changes to the Linux kernel. They looked for a link between rudeness and topic, person or the presence of an argument, and did not find one: any subject could be handled with civility or without it. What followed rudeness was, most often, silence. The person on the receiving end stopped replying [@ferreira2021, p. 2 and 3 of the manuscript].

Silence is the practical problem. Whoever was harsh sees a discussion closed and concludes that they convinced. The missing fact, "she left", appears nowhere. In a survey of 93 practitioners, more than half had received vague negative criticism in the past year, and almost a quarter had received inconsiderate criticism [@gunawardena2022].

Does hiding the author's name solve it? Google tried it in 5,217 reviews, with 300 people. Reviewers could frequently guess who the author was. The weight of hierarchy fell, and direct conversation between the two became harder [@murphyhill2022]. It is a trade: less weight from rank, less contact. In a project of five people, the guess is almost certain.

## Lack of attention has an address too
Before concluding that Osvaldo "did not read it properly", see where the defect was. Enrico Fregnan and colleagues put two mistakes in different files and swapped their order for 106 participants. One of the mistakes was found by 34 of 56 people when its file came first, and by 18 of 50 when it came last. The other mistake did not change with position [@fregnan2022, section 5]. Tools tend to show files in alphabetical order.

You decide what is read with a rested mind. Open your request with a sentence: "start with `repeats.py`, in the `main` function; the rest is tests and text".

And do other people's comments get in the way? In an experiment with 85 people, seeing a comment already written did not distract reviewers from other defects. It helped them to find one more of the same type, when it was a type that people tend to forget [@spadini2020]. Reading what has been said before commenting spares the author and does not narrow your view, at least in that short task.

## When the conversation is no longer about code
Everything here assumes two people of good faith. If a request stands still for reasons that are never stated, if the demand changes at every round, if the tone is harsh with one person only, gather three examples with dates and take them to whoever coordinates, speaking of the effect: "this request waited eleven days; the others, two". Start with the simplest explanation, which is usually workload.

Humiliation, threats or remarks about who you are cannot be solved with review technique. Keep the messages and use the channel that the organisation has for this. The lesson [aula:assedio] explains the paths.

# agora
## Exercises
::: exercicio 1. Which number is it?
Say the exit code of each situation and who reads the message: (a) the file exists and is empty; (b) the option is `--minimum two`; (c) there are repeats, and the person used `--list-only`; (d) one of two files did not open, and the other is clean; (e) one of two files did not open, and the other has repeats.
:::

::: solucao
(a) 0. Nobody repeats in an empty list. It is worth printing "0 lines", because an empty list on a Thursday is often the wrong file. (b) 2. The one who answers is `argparse` itself, on the error output. (c) 0, because the reading finished and that is what the option asked for. (d) 2: you cannot say that it is clean. (e) 2, by the rule of the largest, and the screen has to show the repeats from the file that did open. Whoever answered 1 in (e) made a defensible choice, provided it is written in the README: what will not do is to depend on the order.
:::

::: exercicio 2. The "count and add" rule
Somebody proposes adding up the codes of the files. (a) With how many files with repeats, and no reading errors, is the result read as "I could not check"? (b) Is there a quantity at which the sum reaches the system as 0? (c) Which property of the theorem does the sum keep and which does it lose?
:::

::: solucao
(a) With two. (b) Yes, with 256 files with repeats, because the system keeps the remainder of the division by 256. (c) The sum does not depend on the order or on the groups, so it keeps (a) and (b) of the theorem. It loses (c), because of the system's limit, and it loses the **meaning** of the numbers before that: 1 + 1 is not "twice repeated", it is another category.
:::

::: exercicio 3. Namesakes in the big race
Suppose that the chance of two people having the same key is 1 in 50,000 with accents and 1 in 30,000 without them (invented numbers). For 1,200 entries: (a) how many pairs of namesakes do you expect in each case? (b) Each pair takes two minutes on the phone. How much extra time does removing the accents cost? (c) What is still needed to decide?
:::

::: solucao
(a) There are $1200 \cdot 1199 / 2 = 719{,}400$ pairs. With accents, 14.4; without accents, 24.0. (b) About 9.6 more pairs, or 19 minutes. (c) The other side of the scales is missing: how many **truly** repeated entries appear only without the accents. Ask for last year's list and count. If there are thirty, 19 minutes on the phone are cheap. If there is one, they are not.
:::

::: exercicio 4. Rewrite four comments
Rewrite each one in up to 35 words, without losing the demand where there is one. State the severity: defect, risk or taste.
(a) "This here is wrong."
(b) "Who uses `count` inside a loop in 2026?"
(c) "I prefer `clean_names`. Change it everywhere."
(d) "No test again. I've already mentioned this."
:::

::: solucao
Possible versions:

(a) "**Defect.** With a missing file, `main` returns 0: I ran `repeats nothing.txt; echo $?`. CI will approve a list that nobody read. Could it return 2?"
(b) "**Risk.** `count` in the loop makes about $n^2$ comparisons. With 80 entries it makes no difference. Do you imagine anyone using it with 100,000? If so, `Counter` solves it."
(c) "**Taste**, feel free to ignore: I would read `clean_names` faster than `clean`."
(d) "**Defect** by our agreement: the test for the empty file is missing. It is the second time this month. Is something getting in the way? I can show you what I use, in ten minutes."

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| evidence | none | described | can be run, or points to the rule |
| severity | absent | suggested | stated, and matches the content |
| target | the person | mixed | the code and its effect |
| way out | none | an order | a question or a path that the other can refuse with a reason |

From 6 to 8 on each is good. In (c), whoever kept "change it everywhere" confused taste with rule. In (d), whoever erased the repetition in order to be kind lost the main piece of information.
:::

::: exercicio 5. Written answer: disagree with the person who approves
You proposed that `repeats` should delete nothing, only point things out. The person who maintains the project wrote: "Makes no sense. Users want the clean list ready. Add a `--delete` and let's move on." You think that deleting is dangerous because of the namesakes. Write the reply in up to 120 words.
:::

::: solucao
A possible reply: "You want Bira not to have to clean the list by hand, and I agree that it takes up his time today. What worries me: with 800 entries, our sum gives about six pairs of namesakes. With `--delete`, one of them arrives on Sunday without a number. I propose `--write clean.txt`, which writes a new list, leaves the original as it is and puts the doubtful cases in a separate file. I will write and test it by Wednesday. I would change my mind if we had a piece of data that told people apart, such as date of birth. If we haven't settled it by noon on Thursday, could Samira choose between the two?"

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| says what the other person is protecting | does not say | says it vaguely | says it in a way the person would sign |
| shows the risk | "it's dangerous" | tells the case | tells the case with a number or an example |
| proposes something | only refuses | proposes work for the other person | proposes and takes on a share |
| says what would change their mind | no | "if you convince me" | a piece of data that can be obtained |
| closes | left open | has a deadline | has a deadline and who decides |

From 8 to 10, the conversation moves. Zero in the first row calls for a rewrite, whatever the total.
:::

::: exercicio 6. Spoken answer: the missing name
You merged the change and only afterwards noticed that Mirela's name did not stay in the history. The main line has already been published, and rewriting it would get in everybody's way. Speak to her, in up to 60 seconds.
:::

::: solucao
A version that works: "Mirela, the name cleaning in `repeats` is yours, and the history does not say so. I was the one who joined everything into one commit and left out the co-authorship. I can't rewrite the main line without getting in other people's way. What I have already done is put your name in the README and in the notes for version 0.1.0. Today I am changing the message template, so that it doesn't happen to anyone else. Would you like me to tell the group, or is this all right as it is?"

*Criteria.* States the fact and who made the mistake in the first sentences. Does not explain the tool before recognising the work. Brings something already done, and not only a promise. Says honestly what will not be repaired. Leaves her the choice about making it public. Marks are lost by starting with "Git did this" and by asking her to say that it doesn't matter.
:::

::: exercicio 7. Qualifying exam: the reviewer who "holds everyone up"
Fictional case. A community library maintains a system with six people. **Zoraide** reviews almost everything. There is a proposal to remove her mandatory approval. The figures for one quarter:

| Measure | Zoraide | The other three who review |
|---|---|---|
| requests reviewed | 96 | 24, adding up all three |
| median time to first comment | 26 h | 7 h |
| rounds per request, median | 4 | 2 |
| defects found after merging | 3 in 96 | 4 in 24 |
| requests touching the lending module | 71 | 2 |

**Hermes**, who coordinates, shows the two rows in the middle. **Iracema**, newly arrived, says that she had a request with seven rounds and almost gave up. **Davi**, from the front desk, recalls that the last mistake in lending made the library charge a fine to people who did not owe it. Zoraide says: "If you want to approve without me, go ahead." What do you recommend, with what sums, and in what order do you speak to people?
:::

::: solucao
**What the numbers support.** The defect rate is 3.1% for Zoraide and 16.7% for the others. The difference looks large. It is 3 and 4 cases: one more or one fewer changes the picture a great deal. And the comparison favours the others, because Zoraide gets the hardest module, in 71 of 96 requests.

**What they do not support.** You cannot say that she is slow. She has 96 requests in a quarter, 80% of the total, and a person with four times as many requests as three colleagues together takes longer, even when working the same way. Nor can you say that the extra rounds prevent defects: a hard module produces both things.

**A defensible recommendation.** Keep her approval on lending, for six weeks, and open the rest to any of the four. The 25 requests outside lending leave her queue. Iracema reviews lending **together** with Zoraide, in one request a week, so that there is a second capable person. On the third round about the same point, a live conversation. Review it with the same five numbers, plus one: defects in lending.

**Another, also defensible.** Remove the obligation from everything and require tests in lending. It gains speed and takes Zoraide out of the bottleneck at once. It risks the wrong fine, which falls on people outside the room. It will do only if the tests exist before the change, and somebody has to verify that.

**The order of the conversations.** Zoraide first, in private, before any table goes to the group. "You reviewed 96 out of 120" is both recognition and a request for help, and her sentence sounds more like tiredness than a threat. Then Iracema, to read the seven rounds with her and separate defect from taste. Hermes last, with a proposal he can take forward.

**Marks are lost** by comparing 26 h with 7 h without looking at the load; by treating 3 in 96 against 4 in 24 as proof; by taking Zoraide's sentence literally; by giving Iracema no word at all; and by not saying who pays if the bet goes wrong.
:::

## A small study that fits in a month
**Question.** Does a sentence saying where to start reading change what the review finds? **Method.** Prepare a change with three similar files and one defect in each. Divide people into two groups at random: one receives only the change, the other receives "start with `repeats.py`, in the `main` function". Everyone has 20 minutes. **Data.** Which defect each person found, and in what order they opened the files. **Size.** With 30 people per group, only a large difference shows up reliably, of the order of the one Fregnan and colleagues saw in one of the two defects. Say so before you start. **Threats.** People who know they are in a study read more carefully; the defect in the first file may be more visible, so swap the defects around in half of the cases. **Ethics.** Nobody is graded, and names are not kept with the results.

# lembrar
## What is still under discussion
::: debate Does the author decide, or the maintainer?
Google's guide settles the tie in the author's favour, if there are several equally good approaches and this is shown [@googlecr]. The opposite argument is Osvaldo's: the author stays for weeks, the maintainer stays for years, and "equally good" tends to be measured on the day of the merge. The two rules serve different situations. Inside a function, the author. In the command's contract, which somebody will have to keep up, the cost of maintaining enters the sum and has to be stated by whoever pays it. What will not do is to discover the rule in the middle of the argument.
:::

::: debate Is it worth researching people in code review?
Deepika Badampudi, Michael Unterkalmsteiner and Ricardo Britto mapped 244 studies on review and asked practitioners what mattered. Opinion was positive about research on product quality and **negative** about research on human factors [@badampudi2023, abstract]. It is worth taking seriously: perhaps the questions studied do not help those in the middle of the work. It is also worth being wary: those who answered are those who stayed in the profession. The opinion of people who left after a bad review is not in that sum. This second reading is this lesson's.
:::

::: aberto How much credit does squashing commits erase?
The tools' documentation admits the loss of authorship, and we know that the automatic record leaves contributions out. In this search we did not find a study that says how many people vanish from the history because of merging into a single commit, or whether this changes invitations, promotions or staying. **How to investigate:** in open projects that merge this way, compare the authors of the commits in the request with the names on the main line, before and after a message template with co-authorship. **Threat:** projects that adopt the template may already have taken better care of credit.
:::

::: aberto Do more people in the review help or delay?
In Eduardo Santos's dissertation, at the Federal University of Rio Grande do Sul, reviews involving more teams and more cities generally received more contributions from reviewers, and took longer to finish [@santos2021, abstract]. Both things are true at the same time. At Google, the median is one person reviewing, with changes of 24 lines [@sadowski2018, section 5]. What is missing is to know when the second opinion pays for the wait it causes, and for whom.
:::

## For Monday
- Write the table of exit codes before the code. Show it to somebody who will use the command in a script and ask what they expect.
- Run your command with `| cat; echo $?` and watch the number disappear.
- Before answering a harsh comment, ask a question about the scenario: "in which script would this break?".
- On the third round about the same point, talk, and write the summary.
- Before merging, list what the other people did. Then write the message.
- Ask whoever has the least permission how many times they redid their work this month because of waiting.

## What to take to an interview
"Tell me about a technical disagreement" is a question about method. Say what the other person was protecting, the fact that changed the conversation, what you gave up, what was recorded and what would cause the decision to be reviewed. If they press you with "and who was right?", answer as Tainá would: "he was, about the report; I was, about the printing; and the option exists because both things were true".
