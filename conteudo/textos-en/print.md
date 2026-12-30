# ideia
## Showing is an effect: the program is unchanged after the print
You already know what appears when Python meets a `print`. What is still missing is what happens to the program. The answer is: nothing. `print` sends a copy of the text outside, and everything the program knew before, it still knows afterwards. What changes is the screen.

In computing, an action that alters something outside the calculation in progress is called an **effect**. Showing on the screen is an effect. So is saving a file or sending a message. By contrast, `2 + 3` produces a **value**, 5, and that value can go into another calculation. Keep the difference between effect and value in mind. It returns in almost every topic of this course.

::: definicao print
`print` is a function that comes with Python, that is, a named instruction that is already installed. It receives zero or more items, turns each one into text, puts a separator between them, adds an ending and hands the result to a destination. If you say nothing else, the separator is a space, the ending is a line break and the destination is the program's standard output [@pyprint].
:::

`print()` with nothing inside shows an empty line, and now we can say why: with no items, only the ending is left. The definition also explains why `print("2 + 3 =", 2 + 3)` shows `2 + 3 = 5`, with a space before the 5 that nobody typed. That is the separator.

**Standard output** is the channel a program uses, by custom, to speak to whoever started it. Often that channel ends at a screen. It can also end in a file or in another program. `print` does not know where the channel ends, and this will explain, later on, a behaviour that confuses even experienced people.

## The first "hello, world" had to be cut into three
The tradition of starting with a greeting has a document and a date. In January 1973, Bell Laboratories published a report on the language B, with a tutorial by Brian Kernighan [@johnson1973]. In it, the first program that shows text writes `hi!`. Soon after comes one that writes `hello, world!`, and it stores the phrase in three pieces: `hell`, `o, w` and `orld` [@kernighan1973, sections 6 and 7].

The reason is concrete. In that language, a character constant held from one to four characters [@kernighan1973, section 6]. The phrase did not fit, so it was divided among three names. The example was not even there to say welcome: the section taught external variables, a feature for sharing values between parts of a program.

In Kernighan's tutorial on the language C, from 1974, the phrase already appears whole, inside double quotation marks, and it fills the first program in the text [@kernighan1974]. That is the position that became famous. Notice what changed across the two documents: in one, the greeting illustrates an advanced feature; in the other, it opens the door.

The two texts also show that the line break is a choice made by whoever designs the language. The C tutorial warns that no line break comes out unless you ask for one [@kernighan1974]. Python chose the opposite: it puts the break at the end, and it is the person who does not want it who has to say so [@pyprint].

## Python's own print has changed, and old texts are still around
Up to Python 2, `print` was not a function. It was a command with rules of its own, and people wrote it without brackets: `print "Hi"`. The proposal that turned it into a function dates from 2006 and took effect in Python 3.0. One of the arguments was that a function can be replaced by another with far less effort, without inventing new rules for each option [@pep3105].

For you, the consequence is practical. If a book or a page shows `print` without brackets, the text was written for Python 2. In today's Python, that line is a writing error.

## Showing, storing and returning are three things
Beginners often fold into a single idea three actions that the machine keeps apart. You have not studied the last two yet. The table is a map for when you get there.

| Action | Who notices | Can the value be used later? | Where the course covers it |
|---|---|---|---|
| show (`print`) | the person at the screen | no: once it is out, it is out | in this lesson |
| store (variable) | the program | yes, through its name | in the lesson on variables |
| return (function) | the part of the program that asked | yes, in place of the request | in the lesson on functions |

One odd line shows the separation. Read it from the inside out: the inner `print` shows `Hi`; the outer one shows what the inner one returned.

```python rodar
print(print("Hi"))
```

`None` is Python's word for "no value". The inner `print` did its work on the screen and returned nothing that could be used.

# imagine
## The sign gets the audience right and hides the route
The bus analogy is right about the main point: someone writes the instruction, and someone else sees only the result. It misleads in three places.

- A sign changes its text and the previous one vanishes. The terminal, the text window where the program runs, accumulates: each new line goes below the old ones.
- The sign is always wired to the control panel. A program's output can be diverted to a file, and then there is no screen at all.
- Between the panel and the sign there seems to be nothing. Between `print` and the screen there is a translation into numbers, a queue and another program, which draws the letters.

A simplified explanation of the computer, made on purpose for teaching, has a name in research: a **notional machine**. An international group that reviewed the subject describes it as a teaching device that brings a hidden aspect of programs into focus. It also noted that only about half of the papers it reviewed said what they meant by the term [@fincher2020, section 3.4]. The sign is a notional machine. It is a good one as long as you remember what it leaves out.

# preveja
## Quotation marks are a measured stumbling block, in Brazil too
If you got the question about the quotation marks wrong, you are in plentiful company. Yorah Bosse's doctoral thesis, at the University of São Paulo, examined programs by students on introductory courses. Forgetting the quotation marks in the function that shows text is in its list of recurring mistakes for both C and Python. In Python there were five recorded cases, all corrected, with an average of 1.8 submissions until the fix [@bosse2020, p. 80]. The number of cases is small. It proves that the mistake exists and recurs, not that it is the most common one.

Tobias Kohn, in a thesis at ETH Zurich, kept a journal for four years of the mistakes of high-school classes learning Python. He reports that telling a name apart from a text in quotation marks was surprisingly difficult at first. One person even put quotation marks round the name of a function they were creating [@kohn2017, p. 69]. The author warns that he was looking for variety of mistakes, not for frequency [@kohn2017, p. 67].

The language Hedy, created to teach programming a little at a time, took this difficulty seriously. At the first level, you write `print` and the text, with no quotation marks and no brackets. The quotation marks arrive only at the third level of the 2020 version, when variables already exist and a name has to be told apart from a text. The brackets wait until level 11 [@hermans2020, section 3.2].

The delay helped, but it did not dissolve the problem. In a study of 39 Dutch children, with an average age of 12.8, no frustration with the strictness of the language was seen at the first levels. It appeared at the level with quotation marks. Some children wanted to go back to the previous level and were not convinced that the quotation marks were worth the effort [@gilsing2021]. The study has no comparison group, so it describes how those classes reacted and does not measure whether the language teaches better than another.

## Why quotation marks look useless until the day you miss them
The children in the study had a good argument. When only text exists, quotation marks tell nothing apart. They start to work when the same word can be two things.

Compare `print("Destination")` with `print(Destination)`. In the first line, `Destination` is the text itself. In the second it is a name, and Python goes looking for whatever was stored under it. As we have not stored anything yet, the second line fails:

```python rodar falha
print("Destination")
print(Destination)
```

Notice too what did **not** fail: `Destination` appeared on the screen before the message. This error is different from the writing error in the first pass. Here the sentence is well written, the program started, and it stopped only when it looked for a name that does not exist.

## Four wrong predictions and the rule each one ignores
| Common prediction | What happens | Rule ignored |
|---|---|---|
| `print("2 + 3")` shows 5 | it shows `2 + 3` | nothing is calculated inside quotation marks |
| `print("2" + "3")` shows 5 | it shows `23` | with texts, `+` joins |
| `2 + 3` alone in a file shows 5 | it shows nothing | a file shows only what you tell it to show |
| the screen shows the quotation marks | it shows only the content | the marks set the limits of the text |

The third row has a research record. In the study diaries Bosse analysed, some students thought that whoever uses the program would see the results without the program being told to show them [@bosse2020, p. 58]. Kohn gives a clue to the origin. Many people try Python in an **interactive console**, a window that answers each line as you type it. There, `2*3` and `print` of `2*3` produce the same screen. In a file, only the second shows anything [@kohn2017, pp. 11 and 12]. The environment that helps on the first day hides a rule that is needed on the second.
# rodar
## There are six stops between the quotation mark and the screen
The step-by-step above shows the line happening all at once. Inside, the text changes form several times.

```svg alt="Six numbered boxes linked by arrows in a zigzag: a file with the phrase Route 408, Python separating the pieces, the characters R o u t e, the bytes 52 6f 75, a queue that waits, and a terminal that draws the letters" legenda="Follow the numbers. Up to stop 3 the text is made of characters. From stop 4 onwards, only of numbers. The letters exist again at stop 6, drawn by another program."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><g fill="#17202c" stroke-width="2.5"><rect x="14" y="16" width="162" height="80" rx="10" stroke="#6aaeff"/><rect x="224" y="16" width="162" height="80" rx="10" stroke="#6aaeff"/><rect x="224" y="124" width="162" height="80" rx="10" stroke="#facc15"/><rect x="14" y="124" width="162" height="80" rx="10" stroke="#f472b6"/><rect x="14" y="232" width="162" height="80" rx="10" stroke="#f472b6"/><rect x="224" y="232" width="162" height="80" rx="10" stroke="#34d399"/></g><g fill="#e6edf3" font-size="17" font-weight="700"><text x="28" y="46">1. File</text><text x="238" y="46">2. Python reads</text><text x="238" y="154">3. Characters</text><text x="28" y="154">4. Bytes</text><text x="28" y="262">5. Queue</text><text x="238" y="262">6. Terminal</text></g><g fill="#a9b7c6" font-size="15"><text x="28" y="76" font-family="monospace">"Route 408"</text><text x="238" y="76">separates the parts</text><text x="238" y="184" font-family="monospace">R o u t e</text><text x="28" y="184" font-family="monospace">52 6f 75 74 …</text><text x="28" y="292">waits for its turn</text><text x="238" y="292">draws the letters</text></g><g stroke="#a9b7c6" stroke-width="2.5" fill="none"><path d="M178 56H216M305 98V116M222 164H184M95 206V224M178 272H216"/></g><g fill="#a9b7c6"><path d="M214 50l10 6-10 6zM299 114l6 10 6-10zM186 158l-10 6 10 6zM89 222l6 10 6-10zM214 266l10 6-10 6z"/></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M95 56H305V164H95V272H305"/></circle></svg>
```

You already know stop 1. Stop 2 is left for the part about the lines. Here we go from 3 to 6.

## Every character has a number agreed worldwide
The computer stores numbers, not letters. To store text, someone has to agree which number stands for which letter. In 1969, a document from the network that gave rise to the internet proposed using the ASCII code, with 7 bits, to exchange text between different machines [@rfc20]. A **bit** is the smallest unit, a 0 or a 1. With 7 bits there are 128 combinations. That is enough for the English alphabet, the digits and the punctuation, and it leaves no room for the `é` in `Café`.

The **Unicode** standard solves this with a much longer list. Each character receives a number called a **code point**. The standard sets aside room from 0 to 1,114,111, and it describes characters, not drawings: the letter `A` is a single one, in any typeface [@unicode2, section 2.2.3]. The number is usually written with `U+` in front and in base 16, where the digits run from 0 to 9 and then from a to f. The `é` is `U+00E9`, which is 233 in base 10.

::: definicao String
Text, in Python, is a sequence of code points, in order. The technical name is a **string**, short for a string of characters. The quotation marks are not part of the sequence: they are the mark, in the program, of where it starts and ends.
:::

## UTF-8 turns each number into one to four bytes
The computer's channels carry **bytes**, groups of 8 bits. A byte goes from 0 to 255, and 233 would fit in one. But `U+1F68C`, the bus 🚌, is the number 128,652, and it does not fit. We need a rule that turns numbers of any size into bytes. That rule is an **encoding**. The one Python assumes when it reads your program's file is called **UTF-8** [@pylex].

| Code point | Bytes | Format, in bits | Free bits |
|---|---|---|---|
| 0 to 127 | 1 | `0xxxxxxx` | 7 |
| 128 to 2,047 | 2 | `110xxxxx 10xxxxxx` | 11 |
| 2,048 to 65,535 | 3 | `1110xxxx 10xxxxxx 10xxxxxx` | 16 |
| 65,536 to 1,114,111 | 4 | `11110xxx 10xxxxxx 10xxxxxx 10xxxxxx` | 21 |

The `x`s receive the number in base 2 [@rfc3629, section 3]. The limits in the first column come from the last: with 7 free bits you reach 127, with 11 you reach 2,047, with 16 you reach 65,535. With 21 bits it would be possible to go past 1,114,111, but the standard stops there. The range from `D800` to `DFFF` is also left out, because it was reserved for another encoding [@unicode3, definitions D76 and D92].

::: exemplo The é, step by step
The number 233 in base 2 is `11101001`, with 8 digits. It does not fit in the 7 bits of the first format, so it goes to the second, which has 11. We fill with zeros on the left: `00011101001`. We cut it into 5 and 6: `00011` and `101001`. We slot them into the formats: `110` + `00011` and `10` + `101001`. The two bytes are `11000011` and `10101001`, which in base 16 are `c3` and `a9`.
:::

```svg alt="The number 233 written in eleven bits, 00011 101001. The first five drop into a byte that starts with 110 and the last six into a byte that starts with 10. The resulting bytes are c3 and a9" legenda="The coloured digits are the letter's number. The grey ones are the packaging: 110 says that there are two bytes, and 10 says that this one is a continuation."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="200" y="36" text-anchor="middle" fill="#e6edf3" font-size="19" font-weight="700">é = 233 = 00011101001</text><g font-family="monospace" font-size="21" font-weight="700"><text x="62" y="92" fill="#facc15">00011</text><text x="262" y="92" fill="#34d399">101001</text></g><g fill="none" stroke-width="2.5"><path d="M93 102V130" stroke="#facc15"/><path d="M300 102V130" stroke="#34d399"/></g><rect x="22" y="138" width="166" height="50" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><rect x="212" y="138" width="166" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><g font-family="monospace" font-size="21" font-weight="700"><text x="44" y="170" fill="#a9b7c6">110</text><text x="86" y="170" fill="#facc15">00011</text><text x="240" y="170" fill="#a9b7c6">10</text><text x="268" y="170" fill="#34d399">101001</text></g><g fill="#e6edf3" font-size="17" text-anchor="middle"><text x="105" y="222">first byte: c3</text><text x="295" y="222">second byte: a9</text></g></svg>
```

The program below checks the table with one character of each size. It uses features you have not seen yet. Read it as you would read a caption: each line of the output gives the character, the code point, how many bytes it takes and which ones they are.

```python rodar
for letter in "Aé€🚌":
    b = letter.encode("utf-8")
    print(letter, f"U+{ord(letter):04X}", len(b), b.hex(" "))
```

One consequence shows up as soon as you write a borrowed word or somebody's name. `Café` has 4 characters and takes 5 bytes. When a system limits a field to 20 bytes, "20 letters" may not fit. The lesson on accents and encoding returns to this with files.

## print hands over the text in pieces
The destination of `print` can be anything that knows how to receive text [@pyprint]. This lets us put an observer where the screen would be. The next program creates a "notebook" that writes down each piece it receives. What matters is the last line of the output.

```python rodar
class Notebook:
    def __init__(self):
        self.pieces = []

    def write(self, text):
        self.pieces.append(text)


notebook = Notebook()
print("Route", 408, file=notebook)
print(file=notebook)
print(notebook.pieces)
```

The first `print` handed over four pieces: the text, the separator, the number already turned into text, and the ending. The second handed over only the ending. `\n` is how the line break character is written in code. The division into pieces is what this version of Python does. The documentation guarantees the result, not how many deliveries it takes.

## A queue saves a trip for every word
An ordinary program does not write to the screen with its own hands. It asks the **operating system**, the program that manages the machine, by means of a **system call**. In systems of the Unix family, such as Linux and macOS, the call is named `write`: it receives a destination, a place in memory and a number of bytes, and it attempts to write them [@posixwrite].

Each request has a fixed cost, whatever the size of the text. So Python gathers the bytes in an area of memory and makes a request only when it is worth it. That area is the **buffer**; here we will also call it the queue.

When is it worth it? That depends on who is at the other end. If the output is connected to a terminal, the queue is sent off at every line. If it is connected to a file or to another program, it is sent off only when it fills up or when the program ends [@pysys]. That makes sense: with a person watching, delay is a nuisance; with a file, nobody is waiting.

::: experimento The order that changes though nobody moved the lines
The program `order.py` uses two routes. Lines 1 and 3 use `print`, which goes through the queue. Line 2 uses `os.write`, which makes its request directly to the system. What runs it here is another program, so the output is not connected to a terminal.

```shell rodar
cat > order.py <<'END'
import os
print("1. through the queue")
os.write(1, "2. direct\n".encode())
print("3. through the queue")
END
echo "As it is:"
python3 order.py
echo "Without the queue:"
python3 -u order.py
```

In the first run, line 2 jumps ahead: the other two were still in the queue when it left. With `-u`, which turns the queue off, the order in the code and the order on the screen match again. If you run `python3 order.py` directly in the terminal, you will also see the right order, because there the queue is sent off at every line.
:::

```svg alt="On the left, three numbered lines of code. Lines 1 and 3 go into a box called queue. Line 2 follows a direct route to the output. On the right, the output shows the order 2, 1, 3" legenda="The upper route is direct and arrives first. The lower one goes through the queue, which leaves only when the program ends. The order of the code stays the same; the order of arrival changes."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><g fill="#a9b7c6" font-size="15"><text x="16" y="28">code</text><text x="184" y="118">queue</text><text x="328" y="28">output</text></g><g fill="#17202c" stroke-width="2.5"><rect x="14" y="40" width="84" height="42" rx="8" stroke="#6aaeff"/><rect x="14" y="98" width="84" height="42" rx="8" stroke="#facc15"/><rect x="14" y="156" width="84" height="42" rx="8" stroke="#6aaeff"/><rect x="156" y="128" width="100" height="70" rx="10" stroke="#f472b6" stroke-dasharray="7 5"/><rect x="318" y="40" width="68" height="158" rx="10" stroke="#34d399"/></g><g font-size="17" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="56" y="67">1 print</text><text x="56" y="125">2 direct</text><text x="56" y="183">3 print</text><text x="206" y="170">1 and 3</text><text x="352" y="76">2</text><text x="352" y="126">1</text><text x="352" y="176">3</text></g><g fill="none" stroke-width="2.5"><path d="M98 119H130V68H310" stroke="#facc15"/><path d="M98 61H116V148H150M98 177H150" stroke="#6aaeff"/><path d="M256 163H310" stroke="#f472b6"/></g><path d="M308 62l10 6-10 6z" fill="#facc15"/><path d="M148 142l10 6-10 6zM148 171l10 6-10 6z" fill="#6aaeff"/><path d="M308 157l10 6-10 6z" fill="#f472b6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M98 119H130V68H310"/></circle></svg>
```

### How many requests the queue saves
The gain can be predicted with a calculation. Suppose $n$ messages of $m$ bytes each and a queue with room for $B$ bytes, where $B \ge m$. Each trip holds $\lfloor B/m \rfloor$ whole messages, where $\lfloor\ \rfloor$ means "round down". The number of requests is

$$ P = \left\lceil \frac{n}{\lfloor B/m \rfloor} \right\rceil $$

where $\lceil\ \rceil$ means "round up", because the last trip may go half empty. If each request costs $c$ and each byte costs $d$, the total cost is $c \cdot P + d \cdot n \cdot m$. The queue touches only the first term. That is why it helps a lot with short texts and little with one enormous text.

The program below replaces the screen with a counter of requests and compares the count with the formula, for a thousand messages of 10 bytes. That is the size of `Route 408` with its line break. The columns are: room in the queue, requests counted, requests predicted.

```python rodar
import io, math


class Counter(io.RawIOBase):
    requests = 0

    def writable(self):
        return True

    def write(self, data):
        self.requests += 1
        return len(data)


def count(room, messages, size):
    output = Counter()
    queue = io.BufferedWriter(output, room)
    for _ in range(messages):
        queue.write(b"x" * size)
    queue.flush()
    return output.requests


for room in (10, 64, 256, 1024, 8192):
    print(room, count(room, 1000, 10), math.ceil(1000 / (room // 10)))
```

From a thousand requests down to two. The price is delay: while the queue has not left, nobody sees anything. If you need the text out now, `print("Hi", flush=True)` sends the queue off at once [@pyprint]. The model counts requests, not seconds. The value of $c$ depends on the machine and was not measured here.

## The terminal is another program, and it is the one that draws
When the bytes reach the terminal, your program's work is over. The terminal decodes the bytes, finds the characters and looks up the drawing of each one in the installed font. If the font does not have that drawing, a small box appears, or nothing at all, even though the text is correct.

Some characters have no drawing. They are commands. ASCII already set aside places for moving down a line, returning to the start and even ringing a bell [@rfc20]. The ECMA-48 standard defines dozens of others, such as changing colour and moving the cursor [@ecma48]. When a program shows coloured text in the terminal, the command to change colour travels like this, mixed in with the text.
# linhas
## Python cuts the line into pieces before it acts
Python reads the whole program before it runs the first line. During that reading, one part, called the **lexical analyser**, decodes the file and cuts the text into pieces, and another part checks whether the pieces form valid sentences [@pylex]. You can see the cut with a tool that comes with Python. Read only the output:

```python rodar
import io, tokenize

line = 'print("Have a good trip!")\n'
for piece in tokenize.generate_tokens(io.StringIO(line).readline):
    print(tokenize.tok_name[piece.type], repr(piece.string))
```

There are four pieces you will recognise: a name, a bracket, a text and another bracket. The last two are markers for the end of the line and the end of the program. Notice that `"Have a good trip!"`, spaces included, is **one** single piece. That is the work of the quotation marks: they tell the analyser that, in there, spaces, punctuation and even the word `print` have no special meaning.

This also explains why one missing quotation mark brings down the whole program. The analyser opens a text, looks for the mark that closes it and reaches the end of the line without finding one. Without that piece there is no sentence, and without all the sentences nothing runs. Kohn observes that even the machine cannot know for certain where the mark should have been. On the other hand, beginners soon learn to repair it, with help from the colours in the editor [@kohn2017, p. 85].

## The line break is a character nobody sees
`print` does not "move down a line". It sends a character, number 10, and it is the terminal that moves down. The program below shows the bytes that leave a `print`, in base 16.

```shell rodar
python3 -c 'print("Route 408")' | od -An -tx1 | xargs
```

The first nine are the letters, the space and the digits. The last one, `0a`, is 10 in base 16: the line break.

The history of this character still shows in the standards. On machines that printed on paper, feeding the paper and returning the carriage to the start of the line were two movements. ASCII has a code for each [@rfc20], and ECMA-48 defines the feed as going to the **corresponding** position on the following line, that is, moving down without going back [@ecma48, section 8.3.74]. So why does the second `print` start at the left margin? Because, on Unix systems, the part of the system that looks after the terminal can be set to swap the break for two codes: go back and move down [@posixterm]. You ask for one thing, and a layer on the way completes the gesture.

## The bytes of a text can be cut in only one way
UTF-8 mixes characters of one, two, three and four bytes with no separator at all. How does the reader know where one ends and the next begins? The answer is a small proof, and it uses only the table of formats.

::: teorema Unique reading
A sequence of bytes that came from a text in UTF-8 corresponds to a single text.
:::

::: demonstracao
Look at how each byte in the table starts. The first byte of a character starts with `0`, `110`, `1110` or `11110`. Every byte that is not the first starts with `10`. No first byte starts with `10`. So, knowing nothing else, we can mark every beginning: they are the bytes that do not start with `10`.

The beginnings cut the sequence into groups, and that cut depends only on the bytes. There is no choice. Within each group, the start of the first byte says which row of the table was used. Once the fixed prefixes are removed, what remains is the bits of the number, in order. A set of bits in base 2 is worth one number only, and each number is one code point only. Therefore each group gives one character, and the sequence gives one text. $\blacksquare$
:::

### Why an accented letter is never mistaken for a quotation mark
The property is well known and is among those listed for the design: character boundaries can be found from any point in the sequence [@rfc3629, section 1]. The proof above was written for this lesson.

It has a consequence for quotation marks. The double quotation mark is character 34, below 128, and it takes one byte that starts with `0`. Inside an `é`, a `ç` or a bus, every byte starts with `1`. So a program that looks for the quotation mark byte by byte never mistakes a piece of an accented letter for it. Ken Thompson created UTF-8 in September 1992, from criteria set by Rob Pike, to go into an existing system without breaking what already worked [@rfc3629, section 1].

# quebre
## The same slip with quotation marks gives different messages
Each row of the table is a file with a single line, run in Python 3.13. The last column explains the cause.

| You wrote | Python answered | What happened |
|---|---|---|
| `print("Hi)` | `unterminated string literal` | the mark opened and did not close |
| `print('Hi")` | `unterminated string literal` | it opened with one kind and tried to close with another |
| `print(Hi)` | `name 'Hi' is not defined` | without quotation marks, it became a name |
| `print(Good trip!)` | `invalid syntax. Perhaps you forgot a comma?` | without quotation marks, two words in a row do not form a sentence |
| `print(“Hi”)` | `invalid character '“' (U+201C)` | curly marks, common in word processors and on phones |
| `print "Hi"` | `Missing parentheses in call to 'print'` | Python 2 style |
| `Print("Hi")` | `name 'Print' is not defined` | a capital letter changes the name |

The fourth row deserves care. The message suggests a comma, and the right repair is quotation marks. Python points to the place where the reading failed and ventures a guess. The place usually helps; the guess can be wrong.

The message also brings a reading difficulty. In the Hedy study, children read error messages aloud, and many skipped the punctuation marks quoted in them, such as a comma between quotation marks. The sentence lost its meaning [@gilsing2021]. The advice holds: when you read an error message, say the names of the marks. "Quotation mark", "bracket", "comma".

## The most frequent mistake is not the most serious
The scientific source in the first pass analysed one year of programs in Java by more than 250,000 students. The category that groups unmatched brackets of every kind and quotation marks was the most common of the 18 they looked for: 793,232 cases, from 119,407 people. The median time to the repair was 17 seconds. **Median** means that half took less than that. Swapping `=` for `==`, which is also a writing error, took 111 seconds [@altadmri2015, table 1].

The authors conclude that this category is frequent and fairly unproblematic, and that errors of meaning, where the program runs and does something else, weigh more [@altadmri2015].

::: limite What these numbers do not say
The data are from Java, and the category does not separate quotation marks from brackets. The time runs from the appearance of the mistake to its repair, without knowing whether the person was thinking or making a cup of tea, and it is cut off at a thousand seconds. Those who gave up the course drop out of the count. The study describes many people from far away, and the theses by Bosse and Kohn describe few people from close by. Both distances show quotation marks and mismatched pairs at the start of learning, and neither measures how much this weighs in the decision to carry on.
:::

## The right bytes with the wrong table become "CafÃ©"
If the writer uses one encoding and the reader uses another, no byte is lost and the text comes out damaged. The program writes in UTF-8 and reads as Latin-1, an old table in which each byte is one character:

```python rodar
print("Café".encode("utf-8").decode("latin-1"))
```

Now you can read the damage. The `é` became two bytes, `c3` and `a9`, and each was read as a character. Two strange characters in place of one accented letter are the typical sign of UTF-8 read by mistake.

The other defect is output that has no way of representing the letter. Here we force Python to use ASCII for its output:

```shell rodar falha
PYTHONIOENCODING=ascii python3 -c 'print("Café")'
```

The message says that the character at position 3 (counting from zero) does not fit in the table, which goes up to 127. It calls it `\xe9`: that is our 233, written in base 16. The line of the program is perfect. The defect is in the environment. This kind of problem has become rarer: since version 3.15 Python uses UTF-8 by default on every system, a change that mostly affects Windows [@pep686].

## The mistake went up on the display, in front of everyone
Tainá is in her second week at a neighbourhood cinema. The cinema, the people and the numbers in this scene are fictional. She wrote the program that puts the times on the display at the entrance. On her computer, the line came out perfectly. At 6.40 pm, the display showed this:

```python rodar
print("Café opens at 7 pm".encode("utf-8").decode("latin-1"))
```

Gil, from the box office, took a photo and sent it to the group chat of the fourteen people who work there, with a laughing face. Tainá felt her cheeks burn and wrote: "it works on my computer".

The sentence is true. So is the photo. You already know why: the right bytes went out, and the display used another table to read them. Nobody lied, and the conversation still started badly. "It works on mine" answers an accusation nobody made. What was missing was a piece of information: **on which screen** it went wrong.

Look at what each person wanted at that moment. Gil has a queue in front of him and found the word funny. He did not even know who had written the program. Otávio looks after the equipment, knows the display and has ten minutes before he starts the projector. Tainá wants to fix it, and wants nobody to think they hired the wrong person.

She had three ways out:

| Way out | What it gains | What it costs |
|---|---|---|
| Take the accents out of the text | the display is readable in a minute | "Cafe" becomes the house style, the film "Amélie" turns into "Amelie", and the cause is still there |
| Fix it alone, in silence | nobody sees her ask | she does not know the display, and could spend the evening on it |
| Tell the group and ask Otávio | the answer comes from someone who knows | she asks in front of people who have been laughing, and the display waits |

Tainá chose the third. To the group she wrote one line: "That was me. I'm sorting it out with Otávio, and the café does open at 7". Look at the second half. People in the queue do not need to hear about bytes. They need to know whether they can get a coffee.

To Otávio she sent another: "The text is right on my computer and wrong on the display. It shows `CafÃ©` instead of `Café`. Which table of letters does the display use?"

He answered quickly: "Latin-1, it's old. Change the encoding on the way out". She did not understand, and said so: "I didn't understand the second part. What do I change, and where?". That cost Otávio forty seconds. Pretending to understand would have cost Tainá her evening, and perhaps another message at 10 pm.

The choice had a price. The display stayed wrong until 7.10 pm, and people arriving for the first film saw it. Taking out the accents would have been quicker. For a safety notice, readable and ugly now is worth more than handsome in half an hour.

### How many people really noticed
That evening, Tainá thought all fourteen people were talking about her. Thomas Gilovich, Victoria Medvec and Kenneth Savitsky studied that feeling. They asked people to put on a T-shirt with a potentially embarrassing picture and walk into a room. The wearers thought more people would remember the picture than really did. The same happened with what each person said in a group discussion [@gilovich2000]. It feels as if there were a spotlight on us, and it is weaker than it feels.

One result pulls the other way. When people **do not notice** something about themselves, they err in reverse and think nobody else has noticed. Ceylan Ozdem-Mertens and colleagues saw this with smells. People warned beforehand that there might be something they were missing were less far off [@ozdem2022]. This work has not yet been peer reviewed.

We read the abstract of both. Neither is about work or programming, and the link is ours. Together they suggest two precautions. If you have already seen your mistake, it probably takes up more room in your head than in anyone else's. And if the mistake is on a screen you cannot see, ask for a photo. Gil's photo, laughing face and all, was what showed the fault.

If the laughing is repeated and turns into a nickname, that is another conversation. Tell Gil, and only Gil, that you would rather get the photo directly. If it goes on, speak to whoever runs the team.

::: exercicio Ask for help from someone with ten minutes
Your program shows `Crème` on your screen and `CrÃ¨me` on the display of a snack bar. Rosa looks after the display and is leaving for lunch. Write to her in up to four sentences.
:::
::: solucao
One version: "Rosa, the display shows `CrÃ¨me` instead of `Crème`. On my screen the same program looks right, so I think the display reads with another table of letters. Do you know which one it uses? After lunch is fine: until then I'll put up a card with the price."

**Marking, from 0 to 5.** Shows what appeared and what should have appeared (2). Says where it is right and where it is wrong (1). Asks a question that can be answered in one line (1). Says whether it is urgent, and what you will do while you wait (1). "It doesn't work, can you help?" scores zero, polite as it is: Rosa would have to ask all the questions for you.
:::

**One step up.** A principal notices that the program had never been seen on the display before it went live, and asks for a test line with every accent, on the real screen. A director looks at the photo. If a newcomer's first mistake becomes a joke, the second will be hidden, and a wrong display that nobody mentions costs more than a laugh.

## The text that print wrote and nobody saw
If the queue leaves only at the end, what happens when there is no end? The program below is shut down by force, with no chance to say goodbye:

```shell rodar
cat > cut.py <<'END'
import os
print("I got this far")
os._exit(0)
END
echo "Without flush:"
python3 cut.py
echo "With flush:"
sed 's/far")/far", flush=True)/' cut.py > cut2.py
python3 cut2.py
```

In the first case the text stayed in the queue and vanished with it. This has a serious consequence for anyone investigating faults. It is common to scatter `print` through a program to find out how far it got. When the output goes to a file and the program dies suddenly, the missing phrase does **not prove** that the line was never run. If in doubt, use `flush=True`.

## Two words that look the same on screen can be different texts
The `é` can be a single character or the letter `e` followed by an accent that combines with it. Unicode accepts both forms and declares them equivalent [@unicode2, section 2.2.8]. When Python compares, it looks at the code points:

```python rodar
joined = "Café"
separate = "Cafe\u0301"
print(joined, separate)
print(joined == separate)
print(len(joined), len(separate))
```

The screen shows the same drawing, and the program says they are different texts, with 4 and 5 characters. The screen is not proof of what is stored.

The same gap between drawing and content has already been used for an attack. Nicholas Boucher and Ross Anderson showed, in 2021, that invisible characters, created to mix scripts written from left to right with scripts written from right to left, can reorder the code of a program on the screen. The reviewer reads one thing, and the machine runs another. They gave examples that worked in twelve languages, Python among them [@boucher2021].

## "Hello, world" has also been accused of getting in the way
In 2001, Ralph Westfall published an opinion article whose title is already the thesis: "Hello, world" considered harmful [@westfall2001]. In 2003, Mahesh Dodani criticised, in professional training, exercises that are short and out of context. He grants that they are good for a first contact and argues for exercises tied to a realistic case in order to build working skill [@dodani2003]. Both texts are expert opinion. Neither measures classes.

::: debate Is starting with print a good choice?
**For.** The first instruction should bring little new writing and a visible result. Hermans starts from the idea of a spiral course, proposed by Shneiderman in 1977: begin with input and output and add a little at a time. The first level of Hedy is precisely `print` [@hermans2020, sections 2.4 and 3.2].

**Against.** When all you see is what was shown, it is hard to notice what was calculated. Kohn reports that students had difficulty separating showing from returning, and for that reason he gave his environment a window used only for the output of `print` [@kohn2017, pp. 11 and 12].

**What the data allow us to say.** That the first line is a good test of the environment and that the confusion exists. In this research we did not find an experiment that compares classes that started with `print` with classes that started another way and follows both for months. Anyone who claims that one order is better goes beyond the evidence gathered here.
:::
# agora
## Exercises, from the first day to a qualifying paper
Try to answer before you open the solution. The first three use only the first pass. The rest use the long text.

::: exercicio Counting lines
How many lines does the screen use, from the first text to the last?

```python
print("Saturday market")
print()
print()
print("See you soon")
```

::: solucao
Four. The first and the last have text, and each empty `print()` contributes one empty line.

```python rodar
print("Saturday market")
print()
print()
print("See you soon")
```
:::
:::

::: exercicio Finding the mark that closes
The line `print('Don't run')` gives an error about a text with no end, and the little arrow points to the **last** mark, not the first. Why? Repair it.

::: solucao
The second single mark, the one in `Don't`, closed the text. Python read the piece `'Don'`, then the words `t run`, and then met a new mark, which opens a second text and never closes it. That is the mark it complains about. The repair is to use double marks on the outside:

```python rodar
print("Don't run")
```
:::
:::

::: exercicio Predicting the separator
What changes on the screen between `print("High", "Street")` and `print("High" + "Street")`?

::: solucao
The first receives two items, and `print` puts a space between them. The second receives one item, already joined by the `+`.

```python rodar
print("High", "Street")
print("High" + "Street")
```
:::
:::

::: exercicio Counting bytes
How many characters and how many bytes in UTF-8 does `Crème brûlée` have? Work it out before you run it.

::: solucao
There are 12 characters, including the space. Nine of them are below 128 and take 1 byte. `è`, `û` and `é` are in the second range and take 2. The total is $9 + 3 \times 2 = 15$.

```python rodar
text = "Crème brûlée"
print(len(text), len(text.encode("utf-8")))
```
:::
:::

::: exercicio Decoding by hand
Which letter is in the bytes `c3 bc`?

::: solucao
In base 2, `c3` is `11000011` and `bc` is `10111100`. The first starts with `110`, so there are two bytes. We remove the prefixes: `00011` and `111100` are left. Together, `00011111100`, which is $128 + 64 + 32 + 16 + 8 + 4 = 252$, or `U+00FC`: the letter `ü`.

```python rodar
print(bytes([0xC3, 0xBC]).decode("utf-8"), ord("ü"))
```
:::
:::

::: exercicio Sizing the queue
A program writes 5,000 messages of 40 bytes to a file, with a queue of 4,096 bytes. How many requests to the system does the model predict? And if every message needs `flush=True`?

::: solucao
Each trip holds $\lfloor 4096/40 \rfloor = 102$ messages. That makes $\lceil 5000/102 \rceil = 50$ requests, because 49 trips carry 4,998 messages and 2 are left over. With `flush=True` on all of them, each message leaves alone: 5,000 requests, a hundred times as many. That is the price of making sure nothing is lost in the queue.
:::
:::

::: exercicio Losing a byte on the way
One byte of a text in UTF-8 is lost in transmission. Prove that at most one character is damaged. Then show that an encoding in which every character takes two bytes, with no markers, does not have that guarantee.

::: solucao
There are three cases. Let $c$ be the character the byte belonged to.

1. $c$ had a single byte. It disappears, and its neighbours are intact, because their bytes are still together and in order.
2. The lost byte was the first one of $c$. What remains is bytes that start with `10`. The previous character already has the number of bytes that its first byte announced, so the reader knows that the leftovers do not belong to it and marks them as invalid. The next one has its own first byte and is read normally.
3. The lost byte was a continuation of $c$. The reader expects one more byte with `10` and meets a beginning, or the end of the text. It marks $c$ as invalid and starts again there.

In every case only $c$ is affected. In the two-byte encoding with no markers, pairs are formed by counting. If the first byte goes missing, every pair after it is shifted, and the whole text changes. The program shows both situations with `Crème`. The diamond is the sign for "invalid character". In the second line we count how many letters survived in the right place.

```python rodar
word = "Crème"
eight = word.encode("utf-8")
print((eight[:2] + eight[3:]).decode("utf-8", "replace"))
sixteen = word.encode("utf-16-be")
read = sixteen[1:].decode("utf-16-be", "replace")
print(sum(a == b for a, b in zip(word, read)), "letters right out of", len(word))
```
:::
:::

## A research plan that fits in one semester
The question: does predicting the output before running improve accuracy with quotation marks one week later?

1. **Participants.** People who have never programmed, with written consent and the freedom to leave at any moment.
2. **Groups.** Two, by random draw. Both receive the same eight snippets with `print`. One group writes down a prediction before running. The other runs and then explains in writing what it saw, so that study time is similar.
3. **Measure.** Seven days later, twelve new snippets: say what the output is, or say that there is an error. Whoever marks them does not know which group each sheet came from.
4. **Analysis.** The difference between the averages, with a confidence interval, that is, the range of values compatible with the data. The criterion is written before the data are collected.

How many people? To see a difference of half a standard deviation, with a 5% risk of a false alarm and an 80% chance of noticing the effect if it exists, the usual calculation gives

$$ n = \frac{2\,(1.96 + 0.84)^2}{0.5^2} \approx 63 \text{ per group} $$

The standard deviation measures how far the marks spread around the average. With 20 people per group, a difference of that size would often go unnoticed. The main threat is contact between the groups during the week. The second is a test so undemanding that everyone gets everything right.

# lembrar
## Reading before writing is a good bet with incomplete proof
This course asks you to predict before running and to read before writing. The idea has support in research, and it is worth knowing how much.

The PRIMM method organises a lesson into predict, run, investigate, modify and make. It was evaluated in 13 schools with 493 students aged 11 to 14 and a comparison group, over 8 to 12 weeks. The classes that used the method did better in the final test [@sentance2019]. The structure of the lessons here is a relative of that one.

Benjamin Xie and colleagues proposed teaching four skills in sequence: reading what the code does, writing the correct form, recognising ready-made templates and using templates to solve problems. The test had nine people, five in one group and four in the other. The group with the sequence completed more exercises, but the difference in the final test was not statistically significant, and the authors say that the sample does not allow quantitative conclusions. One detail touches this lesson: in the unit on `print`, both groups did well. The gap opened only later [@xie2019].

Max Fowler and colleagues repeated, with more than 600 students, a study that had 38 and that supported a ladder of skills. The original ladder was not among the best models, although similar ones were. What matters most is the warning they give about their own work and the work before it: tests taken at a single moment show that the skills go together, not in which order to teach them [@fowler2022].

::: debate What each study supports
Sentance, Waite and Kallia compare groups and see a gain, but from a whole package. There is no telling how much comes from predicting, from talking or from modifying. Xie tests the order, with few people. Fowler has many people and no comparison between orders. Together, they make it reasonable to read before writing. None proves that this is the best order for you. This synthesis is the lesson's, not the authors'.
:::

## When a machine writes the code, reading weighs more
A 2025 study asked 32 students who had finished an introductory Python course to read functions generated by a language model and say what the output was. The success rate per task was 32.5%. With the description of the problem in English, in place of the code, it was 59.4% [@zi2025]. They all came from a single university, and the authors recognise that getting the output right may not be the same as understanding.

In Brazil, Valéria Cavalcanti and Wilkerson Andrade proposed, in 2026, a model for diagnosing code comprehension in three dimensions. Their argument is that marks and correct answers, on their own, hide each person's difficulty. The results are still preliminary [@cavalcanti2026].

For someone on their first line, this lesson's reading is the following: predicting what `print("2 + 3")` shows is a small exercise in the skill that is missing when the code arrives ready-made.

## Learning with words from another language has a cost, and its measure varies
`print` is an English word that today prints nothing on paper. Does this get in the way of people who speak other languages? Three studies answer different questions.

- Philip Guo gathered 840 responses from people in 86 countries, with 74 native languages. Those who were not native speakers of English reported barriers to reading material, talking about programming, and reading and writing code [@guo2018].
- Vilma Lappi and colleagues repeated an experiment on which words seem intuitive in a programming language. Among people with good English, native language made little difference [@lappi2023].
- In the study of 32 students, those who did not speak English in childhood understood the problem descriptions less well. For reading the code, the same could not be concluded [@zi2025].

All three can be right at once. The weight seems to lie less in half a dozen words such as `print` and more in everything around them: explanations, error messages, conversations. This reconciliation is a hypothesis of the lesson. If it is true, translating messages and material would help more than translating the language.

## Three questions that are still open
::: aberto In which order to teach
Fowler and colleagues say that the experiment comparing teaching orders is missing [@fowler2022, section 6.2]. **Method:** assign classes or people at random to different sequences and follow them through the course. **Data:** performance in each skill, measured several times. **Threat:** four skills alone already give 24 orders, and testing all of them takes a great many people. **What would change the conclusion:** if writing first tied with reading first months later, the structure of this page would lose part of its justification.
:::

::: aberto When to introduce quotation marks
Gilsing and Hermans saw the frustration arise at the level where quotation marks become compulsory, and they suggest an intermediate level, where they would be allowed but not required [@gilsing2021]. **Method:** two versions of the language, with and without that step. **Data:** mistakes per program and retention weeks later. **Threat:** the novelty of the tool and the enthusiasm of whoever teaches. **What would change the conclusion:** a step that reduced frustration and increased mistakes later on would be a poor bargain.
:::

::: aberto How to measure whether someone has understood
Getting the output of a `print` right can come from understanding or from a good guess. Zi and colleagues treat this as a threat to their own study [@zi2025], and the proposal by Cavalcanti and Andrade grows out of this problem [@cavalcanti2026]. **Method:** combine prediction, explanation in one's own words and repair of a mistake, with the same people. **Data:** how many get the output right and the explanation wrong. **Threat:** explaining in writing also measures fluency in writing.
:::

## What to take from this page to the next lessons
You wrote one line and crossed, without seeing them, a cut into pieces, a worldwide table of characters, an encoding from 1992, a queue and a second program that draws letters. None of this is needed to use `print` tomorrow. It is there for the day when an accent comes out wrong, the order of the lines looks impossible or the phrase does not appear. On that day, ask at which of the six stops the text was lost.
