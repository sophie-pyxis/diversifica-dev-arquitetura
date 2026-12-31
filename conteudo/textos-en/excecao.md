# ideia
## Handling an error means looking after what comes next
You have already seen `except` receive an error and the program carry on. What is missing is the question that decides whether that was a good thing: **what became true on the next line?** If the answer is "nothing I can vouch for", the error was not handled. It was silenced.

Compare two reactions to the same failed conversion. In the first, the program skips the text it did not understand and says how many it skipped. The total that follows is true: the sum of those that were read. In the second, the program puts 0 in place of the text. The total that follows looks the same, and now claims something nobody reported.

::: definicao Exception, raise and handle
An **exception** is a notice that an operation could not do what it promised. Whoever notices the problem **raises** the exception, and execution leaves the normal path. To **handle** it is to choose, in an `except`, a reaction that keeps true everything the program will claim afterwards. An `except` that only makes the message vanish receives the exception and does not handle it. The first part is the language; the demand about what comes next is this lesson's own test.
:::

The word "exception" misleads a little. In 1975, John Goodenough published one of the first studies of the subject, with a definition of exception conditions and a list of what a language has to offer to deal with them in an orderly way [@goodenough1975]. The concern was already **order**: who notices, who decides, where execution goes. Half a century later, that is still where people go wrong.

## Four honest reactions
Faced with an expected failure, there are few ways out that do not lie. The name of the error helps you choose, and the final decision depends on the work the program does.

| Reaction | When it works | What has to be written down |
|---|---|---|
| **skip and count** | each item stands on its own, like a line in a list | how many were left out, and which |
| **ask again** | someone is on the other side, right now | what was not understood, and an example of what will do |
| **take an agreed second route** | somebody decided beforehand what applies in its absence | that the second route was the one used |
| **let it rise** | there is not enough information here to decide | nothing: write no `except` |

The last row is the one most often missing from code by people who are starting out. Having no `except` is a decision too. The error moves on and reaches someone who knows more, or stops the program with a message that points to the cause.

```svg alt="From the box Something failed come four routes: skip and count, ask again, an agreed second route and let it rise, each with the condition in which it works" legenda="The four honest reactions. Choose by the lower line in each box: if none of the first three is true, the last one applies."
<svg viewBox="0 0 400 396" font-family="system-ui"><rect width="400" height="396" fill="#0f1419"/><rect x="110" y="10" width="180" height="46" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><g transform="translate(120 21) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="152" y="39" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Something failed</text><path d="M200 56V72M24 72H200M24 72V354" stroke="#b9c5d2" stroke-width="2" fill="none"/><path d="M24 120L41 120" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M50 120L39 114L39 126z" fill="#34d399"/><rect x="50" y="88" width="340" height="64" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(62 108) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 4h16v2.172a2 2 0 0 1 -.586 1.414l-4.414 4.414v7l-6 2v-8.5l-4.48 -4.928a2 2 0 0 1 -.52 -1.345v-2.227" /></g><text x="98" y="114" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">skip and count</text><text x="98" y="137" font-size="15" text-anchor="start" fill="#e6edf3">those left out have a name</text><rect class="move" x="50" y="88" width="340" height="64" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.125;0.25;1" values="0;1;0;0"/></rect><path d="M24 196L41 196" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M50 196L39 190L39 202z" fill="#6aaeff"/><rect x="50" y="164" width="340" height="64" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(62 184) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="98" y="190" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">ask again</text><text x="98" y="213" font-size="15" text-anchor="start" fill="#e6edf3">someone is there to answer now</text><rect class="move" x="50" y="164" width="340" height="64" rx="9" fill="none" stroke="#6aaeff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.25;0.375;0.5;1" values="0;0;1;0;0"/></rect><path d="M24 272L41 272" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M50 272L39 266L39 278z" fill="#c084fc"/><rect x="50" y="240" width="340" height="64" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(62 260) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 19a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M19 7a2 2 0 1 0 0 -4a2 2 0 0 0 0 4" /><path d="M11 19h5.5a3.5 3.5 0 0 0 0 -7h-8a3.5 3.5 0 0 1 0 -7h4.5" /></g><text x="98" y="266" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">an agreed second route</text><text x="98" y="289" font-size="15" text-anchor="start" fill="#e6edf3">somebody decided this beforehand</text><rect class="move" x="50" y="240" width="340" height="64" rx="9" fill="none" stroke="#c084fc" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.5;0.625;0.75;1" values="0;0;1;0;0"/></rect><path d="M24 348L41 348" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M50 348L39 342L39 354z" fill="#facc15"/><rect x="50" y="316" width="340" height="64" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(62 336) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><text x="98" y="342" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">let it rise</text><text x="98" y="365" font-size="15" text-anchor="start" fill="#e6edf3">I can't tell here: the caller decides</text><rect class="move" x="50" y="316" width="340" height="64" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.75;0.875;1" values="0;0;1;0"/></rect></svg>
```

## What belongs to the neighbouring lessons
Raising your own error is [aula:raise]. Closing files and giving back borrowed things, even when it goes wrong, is [aula:finally]. Giving an error a new name is [aula:excpropria]. What to do when a setting is missing is in [aula:semremendo], and how to make sure the failure shows in a report is in [aula:falhavisivel]. Here we stay with one decision: **which error to catch, where, and what to do with it.**

# imagine
## The umbrella is right about the plan and hides who gets wettest
The comparison gets two things right. The plan is made before the rain, and it works for one problem with a name. It misleads in two.

- The person who opens the umbrella is the one who would get wet. In a program, whoever writes the `except` is hardly ever the one who suffers from it. The person reading the total, days later, does not know that it rained.
- A broken bridge can be seen from afar. An `except` that is too wide wipes the bridge out of the landscape: the program walks over the gap and reports that it has arrived.

Keep the second one. It is the story of this lesson.

# preveja
## Nearly everyone gets the basics right and slips on the name
Ilana Lavy and Rami Rashkovits gave a questionnaire about exceptions to 40 students in the final year of a systems engineering degree in Israel. The language was Java, which has `try` and `catch` in place of `try` and `except`. In the first group of questions, raising and receiving an error, 37 of the 40 were right [@rashkovits2012, p. 342]. The more the questions asked for, the fewer people were right, and few reached the highest level [@rashkovits2012, p. 327].

The detail that matters lies in the **right** answers. Some people replaced the error they had been asked for with the general category, which receives nearly everything. It worked for the exercise. The two researchers point out that, if a division by zero turned up in there, the printed reaction would have nothing to do with the problem [@rashkovits2012, p. 342]. The study covers a single school and does not say how often this happens elsewhere. It shows that the habit exists before the first job.

## Three predictions that tend to fail
Make yours before running it. The program reads two texts; the second is not a number.

```python rodar
value = 99
for text in ["12", "seven"]:
    try:
        print("before converting", text)
        value = int(text)
        print("after converting", text)
    except ValueError:
        print("in the except, value =", value)
print("end, value =", value)
```

| Common prediction | What happens | Rule |
|---|---|---|
| the `try` undoes what it had already done | `before converting seven` stayed on the screen | what took place before the failure stays done |
| `value` is empty after the failure | it is still 12, from the previous turn | with no conversion there is no assignment |
| after the `except`, it goes back to the line that failed | it carries on after the whole `try` block | there is no way back; to try again, use a loop |

The first row weighs more than it seems. A `try` is not an eraser. If the program wrote half a file before failing, that half is written.

# rodar
## Van 12 carried 35 people, and the program counted zero
Boa Subida is a fictional cooperative of 14 vans linking a hilltop neighbourhood to the railway station. Every day, at 7 pm, each driver sends by phone how many people they carried in the morning peak. **Jurema** is in her second month as a junior and wrote the program that adds them up. **Nair** draws up the rota: if the total passes 400, she puts on an extra van the next morning. **Aderbal** drives van 12. **Josué** reviews Jurema's code.

On Tuesday, Aderbal wrote `31 + 4`: thirty-one people seated and four standing. This is the heart of the program that was live.

```python rodar
texts = ["28", "31", "25", "33", "30", "27", "29", "32", "26", "31", "28", "31 + 4", "30", "27"]
total = 0
for text in texts:
    try:
        passengers = int(text)
    except ValueError:
        passengers = 0
    total = total + passengers
print("Total:", total)
print("Extra van?", total > 400)
```

The true total was 412. The program said 377, and Nair did not call the extra van. On Wednesday, at 6.50 am, the queue at the top stop went round the corner. Those who did not fit waited for the next run, 40 minutes. Aderbal heard the complaints, because his is the face the passengers see.

Notice what there was **not**: no message, no red line, no failing test.

## The fix that turned everything green and nothing right
The story had begun a week earlier. Jurema's first version said `except:`, with no name at all. The tool that examines the code warned that it caught too many errors. She asked an AI assistant for help, and it changed the line to `except ValueError:` and kept `passengers = 0`. The warning went away, the tests passed, and Josué approved it in two minutes. He read the line that had changed. The next line, the one with the zero, had not.

The three versions fit in one picture. The middle one looks like the fix and keeps the defect.

```svg alt="Three versions of the same handler. The first catches everything and adds zero, with a warning from the tool. The second uses ValueError, the warning goes and it still adds zero. The third notes the van and reports that 12 is missing" legenda="Compare the red line in the first two: it did not change. The warning vanished in the second, and the defect stayed."
<svg viewBox="0 0 400 440" font-family="system-ui"><rect width="400" height="440" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#b9c5d2">The text 31 + 4 arrives, and int refuses it.</text><rect x="8" y="40" width="384" height="120" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="20" y="65" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">1. Catches everything</text><rect x="20" y="76" width="206" height="72" rx="6" fill="#0f1419"/><text x="30" y="104" font-size="15" font-family="monospace" fill="#e6edf3">except:</text><text x="30" y="130" font-size="15" font-family="monospace" fill="#fb8b8b">  passengers = 0</text><g transform="translate(238 78) scale(0.917)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="266" y="95" font-size="15" text-anchor="start" fill="#b9c5d2">warning</text><g transform="translate(238 118) scale(0.917)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="266" y="135" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">adds 0</text><rect class="move" x="8" y="40" width="384" height="120" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="7.5s" repeatCount="indefinite" keyTimes="0;0.167;0.333;1" values="0;1;0;0"/></rect><rect x="8" y="172" width="384" height="120" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="20" y="197" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">2. Right name, same zero</text><rect x="20" y="208" width="206" height="72" rx="6" fill="#0f1419"/><text x="30" y="236" font-size="15" font-family="monospace" fill="#e6edf3">except ValueError:</text><text x="30" y="262" font-size="15" font-family="monospace" fill="#fb8b8b">  passengers = 0</text><g transform="translate(238 210) scale(0.917)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="266" y="227" font-size="15" text-anchor="start" fill="#b9c5d2">no warning</text><g transform="translate(238 250) scale(0.917)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="266" y="267" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">adds 0</text><rect class="move" x="8" y="172" width="384" height="120" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="7.5s" repeatCount="indefinite" keyTimes="0;0.333;0.5;0.667;1" values="0;0;1;0;0"/></rect><rect x="8" y="304" width="384" height="120" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="20" y="329" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">3. Says what is missing</text><rect x="20" y="340" width="206" height="72" rx="6" fill="#0f1419"/><text x="30" y="368" font-size="15" font-family="monospace" fill="#e6edf3">except ValueError:</text><text x="30" y="394" font-size="15" font-family="monospace" fill="#34d399">  note the van</text><g transform="translate(238 342) scale(0.917)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="266" y="359" font-size="15" text-anchor="start" fill="#b9c5d2">no warning</text><g transform="translate(238 382) scale(0.917)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="266" y="399" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">12 missing</text><rect class="move" x="8" y="304" width="384" height="120" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="7.5s" repeatCount="indefinite" keyTimes="0;0.667;0.833;1" values="0;0;1;0"/></rect></svg>
```

At 7.20 on Wednesday, Nair rang to ask why the sum had come to 377 if the vans had gone out full. Jurema opened the texts received and found van 12 in five minutes. Then she had to choose what to write.

| What she could do | What it gains | What it costs |
|---|---|---|
| fix it quietly | nobody asks anything today | Nair goes on trusting old numbers that may hold the same zero |
| ask Aderbal to write only the number | his case goes away | the next unexpected format becomes zero again, and the blame stays with the driver |
| say what happened and go over the past days | Nair knows what to trust | a morning of checking and the discomfort of saying "it was me" |

She wrote at 7.40, in the channel Nair reads: "Yesterday's total was wrong. The right figure is 412, not 377. The program replaced van 12's answer with zero, because it came as 31 + 4. The mistake is the program's, not Aderbal's. I am checking the other days since last week and will reply by 11."

By 10.30 there was one more wrong day, with no effect on the rota. The price was the whole morning and a conversation with Josué, who was uncomfortable too: the approval was his. The two agreed on a question for every review with an `except`: **which number comes out of here when it goes wrong, and who will read that number?**

## The version that does not know and says so
The new program does not try to guess that `31 + 4` is 35. It could be a slip of the thumb. It separates what it read from what it did not, and uses what it knows to answer Nair.

```python rodar
texts = ["28", "31", "25", "33", "30", "27", "29", "32", "26", "31", "28", "31 + 4", "30", "27"]
total = 0
unread = []
for van, text in enumerate(texts, start=1):
    try:
        passengers = int(text)
    except ValueError:
        unread.append((van, text))
    else:
        total = total + passengers

read = len(texts) - len(unread)
print(f"At least {total}, from {read} of {len(texts)} vans")
for van, text in unread:
    print(f"Ring van {van}: it sent {text!r}")
if total > 400:
    print("Extra van: yes")
elif unread:
    print("Extra van: can't say yet")
else:
    print("Extra van: no")
```

There are three possible answers, and the middle one is new: **can't say yet**. As nobody carries a negative number of people, the total read is a floor. If the floor is already above 400, the answer is yes, even with a van missing. If it is not and a van is missing, the honest answer is to ring Aderbal.

The `else` of the `try` has made its first appearance. It runs only when the `try` ended without an error. That way the sum stays outside the guarded stretch, and a defect in the sum will not be mistaken for a bad text.

# linhas
## `else` keeps the guarded stretch as small as it can be
The Python style guide recommends putting the least code necessary in the `try`, so as not to hide defects, and gives an example with `else` [@pep8]. The reason is a count of possibilities. Every line inside the `try` brings **its own** errors. If three lines can give a `KeyError`, `except KeyError` does not know which of the three failed, and the message you wrote will blame one of them.

```python rodar
prices = {"adult": 5}


def charge(kind):
    return prices[kind] * discounts["Tuesday"]


discounts = {}
try:
    print(charge("adult"))
except KeyError:
    print("unknown kind of ticket")

try:
    print(charge("adult"))
except KeyError as error:
    print("the missing key was", error)
```

The first message lies: `adult` exists. It was the Tuesday discount that was missing. The second shows what Python knew all along.

## Python looks for the `except` in two directions
When something fails, the search follows a fixed order [@pycompound]. First it goes down: it looks at the `except` clauses of that `try`, from top to bottom, and keeps the **first** that matches. If none matches, it goes up: it leaves the block, tries the surrounding code, then the function that made the call, and so on to the top. An error that reaches the top without being received stops the program.

```svg alt="Three stacked boxes. At the bottom, read has except KeyError and does not match. In the middle, add_up has no except. At the top, the program has except ValueError and takes the error, which rises along the side" legenda="Read from the bottom up. The error starts in read and follows the yellow line to the first except that matches."
<svg viewBox="0 0 400 396" font-family="system-ui"><rect width="400" height="396" fill="#0f1419"/><rect x="20" y="20" width="250" height="84" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(32 34) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="66" y="52" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">the program</text><text x="34" y="84" font-size="15" text-anchor="start" fill="#34d399">except ValueError: takes it</text><rect x="20" y="140" width="250" height="84" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><g transform="translate(32 154) scale(1)" fill="none" stroke="#b9c5d2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7l5 5l-5 5" /><path d="M12 19l7 0" /></g><text x="66" y="172" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">add_up</text><text x="34" y="204" font-size="15" text-anchor="start" fill="#b9c5d2">no except: passes through</text><rect x="20" y="260" width="250" height="84" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(32 274) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 4h16v2.172a2 2 0 0 1 -.586 1.414l-4.414 4.414v7l-6 2v-8.5l-4.48 -4.928a2 2 0 0 1 -.52 -1.345v-2.227" /></g><text x="66" y="292" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">read</text><text x="34" y="324" font-size="15" text-anchor="start" fill="#fb8b8b">except KeyError: no match</text><path d="M320 302L320 182L270 182" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M320 182V62" stroke="#facc15" stroke-width="2.5"/><path d="M320 62L279 62" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M270 62L281 68L281 56z" fill="#facc15"/><path d="M270 302L320 302" fill="none" stroke="#facc15" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" begin="-0s" repeatCount="indefinite" path="M145 330L270 302L320 302L320 62L280 62"/></circle><text x="392" y="250" font-size="15" text-anchor="end" fill="#facc15">rises</text><text x="145" y="382" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">int fails: ValueError</text><path d="M145 366L145 353" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M145 344L151 355L139 355z" fill="#fb8b8b"/></svg>
```

```python rodar
def read(text):
    try:
        return int(text)
    except KeyError:
        print("read: not mine")


def add_up(texts):
    total = 0
    for text in texts:
        total = total + read(text)
    return total


try:
    print(add_up(["12", "seven"]))
except ValueError as error:
    print("the caller of add_up received:", error)
```

`read` has an `except`, and it is no use, because the name is another. `add_up` has none. The error passes through both functions and reaches the third place. On the way, the `total` that `add_up` was building is lost. That is why the place of the `except` matters: whoever receives it up there does not know how many texts had already been read.

::: definicao Where to put the `except`
Put it at the lowest point where someone **knows what to do**, and not at the lowest point where the error appears. `read` knows that the text is not a number. Only someone who knows Nair's rota knows what an unread van means.
:::

## A name catches its children too
Python's errors have families. `ValueError` is a kind of `Exception`. `FileNotFoundError` is a kind of `OSError`, which is a kind of `Exception`. An `except` receives the error with that name and all those that descend from it, and does not receive the ones above [@pyexceptions].

```svg alt="Tree of errors. BaseException at the top, with KeyboardInterrupt and Exception below. From Exception descend ValueError, KeyError and OSError; from OSError descends FileNotFoundError. A dashed line surrounds Exception and its descendants" legenda="Each name takes its own box and everything hanging from it. Nothing takes what is above."
<svg viewBox="0 0 400 384" font-family="system-ui"><rect width="400" height="384" fill="#0f1419"/><rect x="8" y="118" width="384" height="206" rx="14" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="8 6"/><path d="M200 48V68M96 68H306M96 68V72M306 68V130M306 168V188M76 188H330M76 188V204M206 188V204M330 188V204M330 242V272" stroke="#b9c5d2" stroke-width="2" fill="none"/><rect x="120" y="10" width="160" height="38" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="200.0" y="35" font-size="15" text-anchor="middle" fill="#e6edf3">BaseException</text><rect x="10" y="72" width="172" height="38" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="96.0" y="97" font-size="15" text-anchor="middle" fill="#e6edf3">KeyboardInterrupt</text><rect x="236" y="130" width="140" height="38" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="306.0" y="155" font-size="15" text-anchor="middle" fill="#e6edf3">Exception</text><rect x="16" y="204" width="116" height="38" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="74.0" y="229" font-size="15" text-anchor="middle" fill="#e6edf3">ValueError</text><rect x="144" y="204" width="116" height="38" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="202.0" y="229" font-size="15" text-anchor="middle" fill="#e6edf3">KeyError</text><rect x="272" y="204" width="112" height="38" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="328.0" y="229" font-size="15" text-anchor="middle" fill="#e6edf3">OSError</text><rect x="212" y="272" width="172" height="38" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="298.0" y="297" font-size="15" text-anchor="middle" fill="#e6edf3">FileNotFoundError</text><text x="20" y="146" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">except Exception</text><text x="20" y="166" font-size="15" text-anchor="start" fill="#facc15">takes the dashed area</text><text x="20" y="350" font-size="15" text-anchor="start" fill="#b9c5d2">except OSError takes both lilac boxes.</text><text x="20" y="372" font-size="15" text-anchor="start" fill="#fb8b8b">Control-C stays outside the net, on purpose.</text><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="3.2s" begin="-0s" repeatCount="indefinite" path="M330 272L330 188L306 188L306 168"/></circle></svg>
```

At the top is `BaseException`. From it descend `Exception` and a few that stand aside on purpose, such as `KeyboardInterrupt`, which is born when the person presses Control-C. The documentation explains why: that way, code that catches `Exception` does not prevent the program from being interrupted by accident [@pyexceptions]. The unnamed `except:`, on the other hand, catches everything, those included [@pep8]. A loop with `except: continue` may refuse to stop when you tell it to.

## The order of the `except` clauses decides who gets to work
As the first match wins, a general name written earlier takes the place of the specific one.

```python rodar
def open_note(first, second):
    try:
        open("note.txt")
    except first:
        print("caught by the first:", first.__name__)
    except second:
        print("caught by the second:", second.__name__)


open_note(OSError, FileNotFoundError)
open_note(FileNotFoundError, OSError)
```

In the first call, the specific line exists and will never work. It can be proved that this always holds, and not only in this example.

::: teorema The hidden specific clause
If an `except A` comes before `except B` in the same `try`, and B descends from A, then the block of `except B` is never executed.
:::

::: demonstracao
Suppose the block of `except B` ran because of an error $e$. Then $e$ matches B: it is of type B or of a descendant of B. As B descends from A, $e$ is also of a descendant of A, and therefore matches A. The search examines the `except` clauses from top to bottom and keeps the first that matches. `except A` comes earlier, so the search would have stopped there, and B's block would not run. Contradiction. $\blacksquare$

The proof uses two rules of the language, the ordered search [@pycompound] and the one about descendants [@pyexceptions]. The argument was written for this lesson.
:::

In practice: from the most specific to the most general, from top to bottom.

## Ask first, or try and apologise
There are two styles. In the first, you check beforehand with an `if`. In the second, you try and handle the failure. The Python glossary names both. The second is called EAFP, short for "easier to ask for forgiveness than permission", and is common in the language [@pyglossary].

The choice has consequences. Checking first requires your check to be the same as Python's, and that fails in cases that surprise people:

```python rodar
for text in ["12", " 12 ", "-3", "1_000", "²"]:
    try:
        converted = int(text)
    except ValueError:
        converted = "error"
    print(repr(text), text.isdigit(), converted)
```

`isdigit` says no to three texts that `int` accepts, and says yes to `²`, which `int` refuses. Whoever checks with one ruler and converts with another is wrong in both directions.

There is a second reason, which shows up with files and with several things happening together. Between "does it exist?" and "open it", the file may vanish. The glossary shows the same risk with a dictionary changed by two parts of the program: the key was there at the `if` and is gone on the next line [@pyglossary]. Those who try and handle have no such gap.

The `if` is still better when the condition is a rule of yours, and not a failure of the operation. "Age cannot be negative" is an `if`. That is the subject of [aula:raise].

## A `try` without an error costs almost nothing
Since Python 3.11, running a `try` in which nothing fails has had almost no cost [@py311]. How that is done can be seen from the inside. Python translates your code into small instructions, and the `dis` module shows them. From here the reading goes deeper; skip it if you like, and come back later.

```python rodar
import dis


def read(text):
    try:
        return int(text)
    except ValueError:
        return None


names = [i.opname for i in dis.get_instructions(read)]
print("SETUP_FINALLY" in names, "CHECK_EXC_MATCH" in names)
print("bytes in the table:", len(read.__code__.co_exceptiontable) > 0)
```

There is no instruction for "enter the `try`". Python keeps a **table** next to the code: "if something fails between this instruction and that one, go to that other one". While all goes well, the table is not even consulted. When something fails, the search you saw above starts from it, and `CHECK_EXC_MATCH` compares the error with the name you wrote.

The practical consequence comes in two parts. Do not avoid `try` out of fear that the normal path will be slow. And do not use an exception as a **frequent** path in a loop of millions of turns without measuring: there the price is that of the failure, which is higher.

# quebre
## Three good-looking ways to silence an error
None of the three shows a message. All of them get through a hurried review.

```python rodar
def mean_a(values):
    try:
        return sum(values) / len(values)
    except Exception:
        return 0


def mean_b(values):
    try:
        return sum(values) / len(values)
    except ZeroDivisionError:
        return 0


def mean_c(values):
    try:
        return sum(values) / len(values)
    except ZeroDivisionError:
        return None


for mean in (mean_a, mean_b, mean_c):
    print(mean.__name__, mean([]))
print(mean_a(["8", "9"]))
```

`mean_a` catches everything, and so returns 0 even for a list of texts, which is a defect in the caller. `mean_b` has the right name and the wrong answer: the mean of no marks is not zero. `mean_c` returns `None`, "there isn't one", and the problem now belongs to whoever receives it. It is better than the other two, and it works only if the receiver looks. In [aula:opcional] you will see how to make a tool insist on that look.

Notice that replacing `mean_a` with `mean_b` is the fix nearly everyone recommends. It solves one defect and leaves the other.

## What studies found in real code
Guilherme Bicalho de Pádua and Weiyi Shang examined 16 open projects in Java and C#. In each project, they measured the share of handling blocks with each bad habit. Catching the general category appears in 31.9% of the blocks, at the median of the projects. The **median** is the value in the middle: half the projects have more than that. The empty block, which receives and does nothing, was rare [@padua2017, p. 2]. Mary Beth Kery and colleagues looked at many projects in Java and called both of them widespread [@kery2016]. The two papers count different projects and blocks. What they share is the general category.

There is less research on Python. A group from two universities in north-eastern Brazil, UFPE and UFAL, built a tool that looks for these habits in three languages and applied it to 11 projects. In Python they appeared about as often as in TypeScript; in Java, up to four times more [@souza2024].

### And does it cause defects?
Here the answer is less tidy than what gets taught. Felipe Ebert, Fernando Castor and Alexander Serebrenik put together a survey of 154 people who program and 220 exception-handling bugs in two large programs, Eclipse and Tomcat. People named the empty block as a cause of bugs they had fixed. In the records, only 2 of the 220 came from an empty block, and few came from the general category [@ebert2015, p. 83]. The study began in Ebert's master's dissertation, at the Federal University of Pernambuco [@ebert2013].

There are at least two readings. Perhaps the habit is less dangerous than it looks. Or perhaps a silenced error produces fewer records, because nobody notices it in order to complain: van 12's zero would not have opened a ticket either. The study does not separate the two, and the second is this lesson's reading.

## Clearing the warning is not fixing
What happened to Jurema was measured in December 2026, with AI assistants. Three researchers set up Python functions whose documentation said that an invalid value **must** raise an error, and whose code swallowed it. They asked agents to turn the automatic check green. In functions taken from real projects, under the usual check, the seven agents left the error swallowed in 9.7% to 51.5% of cases [@chen2026, p. 4]. In the cases set up in the laboratory, 62% of the wrong fixes had the same shape: narrowing the name in the `except` and keeping the made-up value [@chen2026, p. 4].

The study's limit matters. It measures what happens when the trap is **already** in the code, and not how often it appears [@chen2026, p. 3]. It has not been through a journal's review yet; the version read is the second, of 4 December 2026. And it makes no comparison with people: Josué, who is one, approved the same change.

What helped the agents also helps whoever reviews. Asking them to reread the function's documentation before handing over reduced the problem in all of them. A test that exercises the promised error reduced it further, where one could be written [@chen2026, p. 4].

## What not to hand to the machine in this lesson
Another, older study saw three recurring failures in models writing error handling in Java: leaving cases out, catching the wrong error, and using `try` where an `if` would do [@ren2023]. That is exactly what you are learning to decide. A possible arrangement:

- **You write** the list of what may fail and the reaction to each item. It is the part that teaches.
- **Ask the AI** for cases you did not think of: "which texts would make `int` fail, or give a number nobody wanted?".
- **Check** with one question per `except`: what value comes out of here, who reads it, and how would that person know that something was missing?
- **Say in the review** what came from the machine and which error case you ran with your own hands.

## When catching everything is right
"Never use `except Exception`" is a good rule for starting out and false as a law. The style guide accepts the unnamed `except` in two cases: when the handler shows or records the full error, and when it does some cleaning up and lets the error carry on [@pep8].

In October 2024, two members of the Python team proposed forbidding the unnamed `except:` in the language [@pep760]. The proposal was withdrawn. The text itself acknowledges correct uses, such as undoing a half-finished operation and raising the error again, and only asked people to write `except BaseException:` to make the intention clear.

The place where catching everything makes sense is the edge of the program: the highest point, which serves one request at a time and cannot fall because of one of them. Even there, three conditions: record the whole error, answer that it failed, and make up no result.

```python rodar
import traceback


def serve(request):
    return 100 / request


for request in [4, 0, 5]:
    try:
        print("ok", serve(request))
    except Exception:
        last = traceback.format_exc().splitlines()[-1]
        print("FAILED request", request, "|", last)
```

# agora
## Exercises
::: exercicio 1. Which error, which reaction
For each situation, name the error you expect and one of the four reactions: skip and count, ask again, agreed second route, let it rise. (a) A file with the list of vans does not exist. (b) The person types `twelve` when the program asks for a quantity on the screen. (c) One line out of 3,000 in a file of measurements has text where a number should be. (d) The optional note of the day was not written.
:::

::: solucao
(a) `FileNotFoundError`, let it rise. Without the list there is no work, and a made-up empty list would have the program say that no van ran. (b) `ValueError`, ask again, with an example: "use digits, such as 12". (c) `ValueError`, skip and count, keeping the line number. Agree on a limit as well: if 1,500 of the 3,000 fail, the problem is the file, and skipping has stopped being honest. (d) `FileNotFoundError`, agreed second route: show "no note". The same error as in (a) calls for another reaction, because the name of the error does not decide alone.
:::

::: exercicio 2. Find what was silenced
This function should count how many registrations are from adults. Run it in your head. What does it return, and which **two** problems did the `except` hide?

```python rodar
def count_adults(forms):
    adults = 0
    for form in forms:
        try:
            if form["age"] >= 18:
                adults = adults + 1
        except Exception:
            pass
    return adults


forms = [{"age": 40}, {"age": "35"}, {"name": "Rui"}]
print(count_adults(forms))
```
:::

::: solucao
It returns 1. The second form holds the age as text, and comparing text with a number gives a `TypeError`. The third has no age, and gives a `KeyError`. These are different causes with different owners: the first belongs to whoever read the file and forgot to convert; the second, to whoever filled in the form.

```python rodar
def count_adults(forms):
    adults = 0
    no_age = 0
    for form in forms:
        try:
            age = form["age"]
        except KeyError:
            no_age = no_age + 1
            continue
        if int(age) >= 18:
            adults = adults + 1
    return adults, no_age


print(count_adults([{"age": 40}, {"age": "35"}, {"name": "Rui"}]))
```

The conversion stayed **outside** the `try`. If `"thirty"` arrives, the program stops and shows the text. Counting the unreadable forms would also be acceptable; what will not do is `pass`.
:::

::: exercicio 3. How far the total can decide
At Boa Subida, each van takes 36 people at most. The program read $n$ vans out of 14, with sum $S$. Write a rule that answers "yes", "no" or "can't say yet" to the question "is the total above 400?". Apply it to Tuesday.
:::

::: solucao
$14 - n$ vans are missing, and each carried from 0 to 36 people. The true total $T$ obeys

$$ S \le T \le S + 36\,(14 - n) $$

If $S > 400$, the answer is yes. If $S + 36(14 - n) \le 400$, it is no. Between the two, it can't be said. On Tuesday, $S = 377$ and $n = 13$: the ceiling is $377 + 36 = 413$. As 377 is not above 400 and 413 is, someone has to ring.

```svg alt="Two bands on a line. The blue one runs from 377 to 413 and crosses the limit line at 400. The green one runs from 360 to 396 and lies wholly before the limit" legenda="Each band is where the true total may lie. Only the one that crosses 400 forces the phone call."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">One van is missing; it takes 0 to 36 people</text><path d="M20 172H384" stroke="#b9c5d2" stroke-width="2"/><path d="M280 60V190" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="280" y="212" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">400</text><text x="280" y="54" font-size="15" text-anchor="middle" fill="#facc15">limit</text><rect x="188" y="84" width="144" height="26" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="182" y="102" font-size="15" text-anchor="end" fill="#6aaeff">377</text><text x="338" y="102" font-size="15" text-anchor="start" fill="#6aaeff">413</text><rect x="120" y="128" width="144" height="26" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="114" y="146" font-size="15" text-anchor="end" fill="#34d399">360</text><text x="284" y="146" font-size="15" text-anchor="start" fill="#34d399">396</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-0s" repeatCount="indefinite" path="M194 97L326 97"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-0s" repeatCount="indefinite" path="M126 141L258 141"/></circle><g transform="translate(16 232) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="48" y="250" font-size="15" text-anchor="start" fill="#6aaeff">crosses the limit: ring van 12</text><g transform="translate(16 264) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="48" y="282" font-size="15" text-anchor="start" fill="#34d399">does not cross: no extra van, for certain</text></svg>
```

The ceiling adds a "no" that can be trusted. If the sum of the 13 were 360, the maximum would be 396, and Nair could go to bed without Aderbal's answer. The lesson's program had no such way out: it would answer "can't say yet" needlessly.
:::

::: exercicio 4. Prove it or bring it down
"Replacing `except Exception` with `except (TypeError, KeyError)` never makes a program worse." True or false? Give an argument or a counterexample.
:::

::: solucao
False as written. Imagine a program that serves a hundred requests in a loop, with a full record of the error in the `except Exception`. With the replacement, a `ValueError` in request 3 brings the loop down, and 97 people get no answer. What can be claimed is more modest: the replacement never **hides** an error that used to show, because every error received by the new list was already received by the old one. It can only show more. Showing more is usually good, and the price is stopping more.
:::

::: exercicio 5. The 7.40 message
You find out that a program of yours has been replacing with zero, for four days, the measurements it could not read. A colleague has already used the totals in a report. Write the message to them, in no more than six sentences. Mark yours from 0 to 5, one point per item.
:::

::: solucao
1. It says what is wrong and **since when**, with the right number if you already have it.
2. It says what the person needs to do or not do now: "please don't send the report until I confirm".
3. It owns the defect without blaming whoever typed: "the program replaced it with zero", and not "they sent it wrong".
4. It separates what you know from what you are still checking.
5. It gives a time for the next piece of news.

A 5-point example: "The totals from Monday to Thursday may be lower than they should be. My program replaced with zero the measurements it could not read. Please hold the report. I have confirmed the mistake on Tuesday: the right figure is 412, not 377. I will check the other three days by 11 and write either way, with or without a full answer."

Take a point off if the message holds more apology than information. One short apology fits; three take the place of what the person needs to know.
:::

## A small study that fits in a month
**Question:** in your own code, or in that of an open project, what comes out of each `except`? **Method:** find every line with `except` and put each block into one of the four reactions, or into "silenced". Ask another person to classify twenty of them without seeing your answer, and compare. **Data:** the count and the agreement between the two of you. **Threat:** a block may look silent and have a notice somewhere else; write down the cases in which you had to open another function to decide.

# lembrar
## What grew in Jurema
She did not learn a new command that week. `ValueError` was already there. What changed was the question. Before, it was "how do I keep the program from stopping?". Afterwards, "what will this person decide with what comes out of here?". It is the difference between finishing the writing and answering for the task, which is the subject of [aula:chegarjunior].

Her judgement with AI changed too. The warning that vanished had looked like an answer. Now she runs the error case with her own hands before asking for a review.

## One step up
A mid-level developer would read the same scene and ask how many other programs in the cooperative put a zero when they do not know. Whoever runs the place needs to see something else: Nair decided on a van from a single number, with no field for "we don't know", and the team treated green as proof. Jurema fixed the `except`. It is up to those in charge to ask that every total arrive with a count of what was left out, and not to reward the report that never brings a doubt.

## What is still open
- **How much silenced errors cost.** Bug records hardly show any empty blocks [@ebert2015, p. 83], and nobody knows whether that is because they are harmless or because nobody sees them. One way in: inject failures into real programs and measure how many someone notices. Finding that nearly all of them surface elsewhere would change the conclusion.
- **How to check the promise, and not the warning.** The study with agents built a generator of tests from the documentation. It gave almost no false alarms and let many cases through, finding 64% of the violations [@chen2026, p. 4].

## How far we read
Of the 15 works in this lesson, four were read only in the abstract or on the journal's page: [@goodenough1975], [@kery2016], [@souza2024] and the dissertation [@ebert2013], of which we opened the abstract and used the article that grew out of it. The studies of projects are nearly all in Java and C#; in Python, there is one with 11 projects and the one with agents. The cooperative, the people and the van numbers are made up.

## For Monday
1. Open your latest program and look for `except`. Next to each one, write: what value comes out of here? (10 minutes)
2. Replace one made-up value with a count of what was left out. (20 minutes)
3. Run the error case on purpose, once, and read what appears as if you were the person who decides. (5 minutes)
