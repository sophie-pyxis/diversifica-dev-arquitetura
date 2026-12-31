# ideia
## A type is an agreement about what you can do with a value
You already know that `12` is an `int` and that `12.0` is a `float`. One question is left: what is the use of knowing the type?

It lets you predict. Every value in Python has a **type**, and the type tells you which calculations that value accepts and what each one gives back. The same sign can do different things, depending on the type it meets.

```python rodar
print(12 * 2)
print(12.0 * 2)
print("12" * 2)
```

All three lines ask for "times 2". The first gives back a whole number. The second gives back a decimal. The third repeats the text, because for text `*` means repeat. None of them is an error. That is why the type matters: it decides what happens even when the screen does not complain.

```svg alt="Three values, 12, 12.0 and 12 in quotation marks, go through the same instruction, times 2, and come out as 24, 24.0 and 1212" legenda="Read each row from left to right. The instruction is the same in all three. What changes the result is the type of the value going in."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="164" y="16" width="72" height="238" rx="12" fill="#322a46" stroke="#c084fc" stroke-width="3"/><text x="200" y="145" text-anchor="middle" font-family="monospace" font-size="26" font-weight="700" fill="#e6edf3">* 2</text><g stroke-width="3" fill="none"><path d="M116 60H156" stroke="#6aaeff"/><path d="M116 135H156" stroke="#34d399"/><path d="M116 210H156" stroke="#facc15"/><path d="M244 60H284" stroke="#6aaeff"/><path d="M244 135H284" stroke="#34d399"/><path d="M244 210H284" stroke="#facc15"/></g><g stroke-width="2.5"><rect x="16" y="34" width="100" height="52" rx="26" fill="#12304f" stroke="#6aaeff"/><rect x="16" y="109" width="100" height="52" rx="26" fill="#123328" stroke="#34d399"/><rect x="16" y="184" width="100" height="52" rx="6" fill="#3a3110" stroke="#facc15"/><rect x="286" y="34" width="100" height="52" rx="26" fill="#12304f" stroke="#6aaeff"/><rect x="286" y="109" width="100" height="52" rx="26" fill="#123328" stroke="#34d399"/><rect x="286" y="184" width="100" height="52" rx="6" fill="#3a3110" stroke="#facc15"/></g><g font-family="monospace" font-size="21" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="66" y="61">12</text><text x="66" y="136">12.0</text><text x="66" y="211">"12"</text><text x="336" y="61">24</text><text x="336" y="136">24.0</text><text x="336" y="211">1212</text></g><g font-size="15" text-anchor="middle"><g fill="#6aaeff"><text x="66" y="79">whole</text><text x="336" y="79">whole</text></g><g fill="#34d399"><text x="66" y="154">decimal</text><text x="336" y="154">decimal</text></g><g fill="#facc15"><text x="66" y="229">text</text><text x="336" y="229">repeated</text></g></g><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.4s" repeatCount="indefinite" path="M116 60H284"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.4s" repeatCount="indefinite" path="M116 135H284"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M116 210H284"/></circle></svg>
```

::: definicao Type
A **type** is a set of values together with the operations that work on them. `int` holds the whole numbers, positive and negative, with no size limit beyond the memory of the computer. `float` holds numbers with a decimal part, stored in a space of fixed size [@pystdtypes].
:::

The word *float* comes from "floating point". The point can move: 2.5, 250.0 and 0.0025 use the same digits with the point in different places. The second part of this lesson shows what that fixed space costs.

## Counting and measuring is a good first question, not a law
The rule from the first pass ("counted, `int`; measured, `float`") is right almost every time. It is worth knowing where it comes from and where it fails.

In 1946 the psychologist S. S. Stevens proposed sorting numbers by what they represent. Some are only names, like the number on a football shirt. Others show an order. Others are true quantities, with a zero that means "none". For each group, he said which calculations make sense. The classification found its way into many statistics textbooks [@velleman1993].

Paul Velleman and Leland Wilkinson disagreed. They tell the story of a reception where each person was given a ticket at the door, numbered in sequence. The winning ticket was 126. One participant looked at her own ticket to see whether she had won. There, 126 was a name. Then she looked round the room and was puzzled, because there did not seem to be 126 people in it. Now the same 126 was a count. The authors conclude that what a number means also depends on the question you ask of it [@velleman1993].

Both sides help you. From Stevens, keep the question: **what does this number represent?** From the critics, keep the caution: the answer is not inside the number. Python does not know it either. It knows that `126` is an `int`. Whether it is a ticket, people or kilos, only you know.

## A code made of digits is not a quantity
Phone numbers, membership numbers and slip numbers use digits, but nobody adds two phone numbers together. They are names. Store them as text, in quotation marks.

The practical reason is the zero on the left. For a quantity, `0412` and `412` are the same thing. For a code, they are two different slips. Python will not even accept a zero in front of a whole number:

```python rodar falha
slip = 0412
```

The message says that leading zeros are not permitted in a whole number, and suggests another spelling, used for a base other than 10. Here the suggestion does not help. The fix is `slip = "0412"`.

JSON, a text format widely used to send data from one program to another, has the same ban for numbers [@rfc8259, section 6]. Anyone who sends the slip as a number loses the zero before the message leaves.

A quick test to help you decide: **does it make sense to ask "what is half of this?"**. Half of 40 kilos, yes. Half of slip 0412, no.

# imagine
## The tape measure gets the difference right and hides two things
The fabric shop is right about the main point: people are counted, cloth is measured. But the picture misleads in two ways.

- **The tape looks continuous.** Between two marks you can always imagine another point. With a `float`, you cannot: there is a next neighbour, and nothing between the two. The distance between neighbours is tiny near 1 and grows with the number.
- **The tape has its unit printed on it.** It is in centimetres, and everybody can see that. A number in Python carries no unit at all. `2.5` could be metres, kilos or hours, and the calculation comes out the same.

The first point explains the surprises in the next part. The second has already cost a spacecraft, and the story is further down.

# preveja
## The right answer to this prediction used to be different
If you predicted `2` for the last line of the first pass, your answer was once correct. In Python 2, `10 / 5` gave `2`, and `7 / 2` gave `3`. Two whole numbers gave back a whole number, and the remainder vanished without warning.

Guido van Rossum, who created Python, says that he copied this rule from the C language and later came to see it as a design mistake with huge consequences. The reason is that every other calculation gives the same value with `10` and with `10.0`. Only division changed, and it changed in silence. He was caught by it himself, in a program that drew a clock with hands: the position was wrong, and you could only notice at certain times of day [@rossum2009].

The change met resistance. Some people thought that discovering whole-number division was a kind of rite of passage for programmers [@rossum2009]. The proposal that settled the matter dates from 2001. It separated two signs: `/` for ordinary division and `//` for the one that keeps only the whole part. The new `/` became the standard in Python 3 [@pep238].

Notice the principle that won: **the type of the result should depend on the calculation, not on an accident in the values**. With `/`, the result is always a `float`. You know that before you know the numbers.

## In other languages the surprise is still there
A group at the University of São Paulo examined 2,233 programs by engineering students who were retaking the introductory course. Among those using C, expecting a decimal result from dividing two whole numbers appeared nine times. In one of them the student never solved it. The repair took 3.3 submissions on average [@bosse2021, table 1].

The number is small, and the group is a particular one: only 34 people were using C, and all of them had already failed once. It shows that the stumble exists, not how common it is.

Tobias Kohn, in a thesis describing a teaching environment built on Python 2, replaced its division with the behaviour of Python 3. The reason he gives is prediction: by looking at the name of a variable, nobody can tell whether there is a whole number or a decimal inside, so nobody can tell what the calculation will give [@kohn2017, p. 34].

## Four predictions that often fail
| Calculation | Common prediction | What comes out | Rule |
|---|---|---|---|
| `6 / 3` | `2` | `2.0` | `/` gives back a `float` |
| `0.5 + 0.5` | `1` | `1.0` | two `float` values give a `float`, even when the value is whole |
| `2 * 3.0` | `6` | `6.0` | in a mixture, the whole number becomes a `float` |
| `6 == 6.0` | `False` | `True` | the `==` sign compares the value, not the type |

The last row uses a sign you will meet soon: `==` asks whether two values are equal. The types are different and the value is the same. Both statements are true.

# rodar
## An int gets more room; a float gets a case of fixed size
From here on the text climbs a little. If this is your first reading, look at the drawings, run the programs and come back another day for the calculations.

A computer stores numbers with zeros and ones. Each 0 or 1 is a **bit**. Python's `int` uses as many bits as it needs. A larger number takes up more memory, and that is all:

```python rodar
print(2**10)
print(2**100)
```

The `**` sign is a power: 2 multiplied by itself, 10 times and 100 times. The second result has 31 digits, all of them right.

`float` makes another choice. On almost every machine today it follows a standard that sets aside 53 bits for the digits of the number [@pyfloating]. That is 53 whether you store the weight of an ant or the distance to the Sun. In return, the arithmetic is fast, and the size in memory is always the same.

```svg alt="At the top, a train that can take more wagons stands for int. Below, a closed suitcase with 53 spaces stands for float" legenda="The `int` train takes on another wagon when the number grows. The `float` suitcase always has 53 spaces: what does not fit is rounded."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#17202c"/><text x="16" y="30" font-size="18" font-weight="700" fill="#6aaeff">int: grows when it needs to</text><path d="M0 116H400" stroke="#64748b" stroke-width="4"/><path d="M0 122H400" stroke="#33445a" stroke-width="3" stroke-dasharray="10 8"/><g><path d="M20 96V62h34V50h26v46z" fill="#fb8b8b"/><rect x="60" y="56" width="14" height="14" fill="#17202c"/><rect x="26" y="44" width="10" height="18" fill="#fb8b8b"/><g fill="#6aaeff"><rect x="90" y="60" width="62" height="36" rx="4"/><rect x="162" y="60" width="62" height="36" rx="4"/><rect x="234" y="60" width="62" height="36" rx="4"/></g><g fill="#e6edf3"><circle cx="34" cy="104" r="9"/><circle cx="66" cy="104" r="9"/><circle cx="106" cy="104" r="9"/><circle cx="138" cy="104" r="9"/><circle cx="178" cy="104" r="9"/><circle cx="210" cy="104" r="9"/><circle cx="250" cy="104" r="9"/><circle cx="282" cy="104" r="9"/></g></g><g class="move"><rect x="314" y="60" width="62" height="36" rx="4" fill="none" stroke="#6aaeff" stroke-width="3" stroke-dasharray="6 4"/><text x="345" y="86" text-anchor="middle" font-size="24" font-weight="700" fill="#6aaeff">+</text><animateTransform attributeName="transform" type="translate" values="8 0;-6 0;8 0" dur="2.8s" repeatCount="indefinite"/></g><text x="16" y="160" font-size="18" font-weight="700" fill="#c084fc">float: the case always has 53 spaces</text><path d="M120 186v-12h54v12" fill="none" stroke="#c9a86a" stroke-width="6"/><rect x="16" y="184" width="262" height="84" rx="12" fill="#8a5a35" stroke="#c9a86a" stroke-width="4"/><g stroke="#f3ead2" stroke-width="7" stroke-dasharray="7 5"><path d="M34 208H262M34 226H262M34 244H226"/></g><g class="move"><rect x="306" y="204" width="34" height="38" rx="5" fill="#facc15"/><text x="323" y="231" text-anchor="middle" font-size="22" font-weight="700" fill="#14181d">3</text><animateTransform attributeName="transform" type="translate" values="0 0;10 5;0 0" dur="2.4s" repeatCount="indefinite"/></g><text x="339" y="266" text-anchor="middle" font-size="15" fill="#facc15">did not fit</text></svg>
```

In base 10, 53 bits amount to about 15 or 16 digits. For measuring cloth, land or time, that is plenty. Here is what happens when it is not:

```python rodar
large = 9007199254740993
print(large)
print(float(large))
```

`float(...)` asks Python for the decimal version of the number. The 3 at the end turned into a 2. There was no error on the screen. The number did not fit into 53 bits, and Python stored the nearest neighbour that did.

## The neighbours move apart as the number grows
Imagine a staircase whose lower steps are very shallow and whose upper steps are tall. A `float` is like that. It can only stand on the steps. Near 1, the next step is at a distance no weighing scale would notice. Near nine quadrillion, the next step is 2 units away.

```svg alt="A staircase whose steps get taller. Near 1 the step is almost invisible, near a million it is still tiny and near nine quadrillion it is 2" legenda="Not to scale. A `float` can only stand on the steps. The larger the number, the bigger the jump to the next neighbour."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M14 250V240H44V232H74V222H104V206H150V186H196V156H250V114H306V56H386V250z" fill="#12304f" stroke="#6aaeff" stroke-width="3"/><g stroke="#facc15" stroke-width="2.5" fill="none"><path d="M296 114V56M290 62l6-7 6 7M290 108l6 7 6-7"/></g><g font-size="16"><text x="16" y="156" fill="#34d399">near 1</text><text x="16" y="178" fill="#34d399" font-size="15">next to nothing</text><text x="190" y="92" fill="#facc15" font-weight="700">a jump of 2</text></g><g font-size="15" fill="#e6edf3" text-anchor="middle"><text x="60" y="270">1</text><text x="180" y="270">1 million</text><text x="330" y="270">9 quadrillion</text></g><circle class="move" cx="0" cy="0" r="9" fill="#f472b6"><animateMotion dur="6s" repeatCount="indefinite" path="M30 230 L58 222 L90 212 L126 196 L172 176 L222 146 L276 104 L344 46 L344 46"/></circle><text x="16" y="32" font-size="17" font-weight="700" fill="#e6edf3">A float only stands on steps</text></svg>
```

The program below measures the size of the step. It uses features you have not studied yet. Read it like a table: on the left, the number; on the right, the distance to the next `float`.

```python rodar
import math

for x in (1.0, 1000.0, 1000000.0, 2.0**53):
    print(x, math.ulp(x))
```

The notation `e-16` means "move the point 16 places to the left". The first step is 0.0000000000000002, rounded.

## In other languages, a whole number travels in a case too
A whole number without a limit is a choice made by Python, not a law of computers. In the beginning the language had two types of whole number. The ordinary one had a fixed size, usually 32 or 64 bits, and gave an error when a calculation went past the limit. A proposal from 2001 joined the two. One of the arguments was made with you in mind: it is one thing less to learn before you start [@pep237].

Many programs and databases still store whole numbers in 32 bits. With one bit for the sign, the largest possible value is this:

```python rodar
largest = 2**31 - 1
print(largest)
print(largest + 1)
```

That is a little over two billion. Python adds 1 without a second thought. In a 32-bit field the next number does not exist, and the system refuses, stops or shows a value that makes no sense, depending on the language. Keep this question for the day your number leaves Python and goes to live somewhere else: **what is the largest value that fits there?**

## Where this shows up in real work
Almost nobody counts up to nine quadrillion. But many systems give every order, message or customer a huge identification number. If that number passes through a `float` on the way, the last digits may change, and one person's order becomes someone else's.

The JSON standard gives a warning: only whole numbers from $-(2^{53}-1)$ to $2^{53}-1$ are guaranteed to arrive unchanged in programs that store numbers in this format [@rfc8259, section 6]. It is the same frontier as in our example. The way out is also the same as for slip 0412: an identifier is a name, and names travel as text.

# linhas
## In a mixture, the whole number gives way
The documentation describes the rule with an image of width: when the two sides of a calculation have different types, the narrower one is widened to the type of the other. Between `int` and `float`, the one that changes is the `int` [@pystdtypes].

Does that make sense? The other way round, `10 + 2.5` would lose the half. The whole number can become `10.0` without losing anything, as long as it is not too large. "Too large" has an exact value, and you can prove what it is.

::: teorema How far every whole number fits
Every whole number from 0 to $2^{53}$ has a `float` exactly equal to it. The whole number $2^{53}+1$ does not.
:::

::: demonstracao
A positive `float` has the form $m \times 2^{e}$, where $m$ is a whole number smaller than $2^{53}$ (those are the 53 bits) and $e$ is a whole number that says where the point moves. The limits on $e$ are wide and do not get in the way here.

*First part.* If $n$ is smaller than $2^{53}$, choose $m = n$ and $e = 0$. That gives $n \times 1 = n$. If $n$ equals $2^{53}$, choose $m = 2^{52}$ and $e = 1$. That gives $2^{52} \times 2 = 2^{53}$.

*Second part.* Suppose that $2^{53}+1 = m \times 2^{e}$. There are two cases. If $e$ is 1 or more, the right-hand side is even, and $2^{53}+1$ is odd. That cannot be. If $e$ is 0 or negative, then $m = (2^{53}+1) \times 2^{-e}$, which is at least $2^{53}+1$. But $m$ has to be smaller than $2^{53}$. That cannot be either. So this `float` does not exist. $\blacksquare$
:::

The number in the program, 9007199254740993, is exactly $2^{53}+1$. The proof was written for this lesson; the result is well known and lies behind the warning in the JSON standard.

## The type can change halfway through the program
A variable has no fixed type. What has a type is the value stored in it. Follow `total` in this program for a vegetable garden, in kilos:

```python rodar
total = 0
print(total, type(total))
total = total + 12
print(total, type(total))
total = total + 3.5
print(total, type(total))
total = total - 0.5
print(total, type(total))
```

In the first two lines on the screen, `total` is a whole number. In comes 3.5 and it becomes a `float`. At the end the value is round again, 15, and the screen shows `15.0`. **Once a decimal has entered the calculation, adding and subtracting do not bring the whole number back.** You have to ask for it, with `int` or `round`.

This gives you a way to investigate. When a `.0` appears where you did not expect one, go back line by line and look for the first place where a point or a `/` came in. A `print(type(total))` along the way shows which side of the change you are on. Delete that line afterwards: it is a torch, not part of the house.

## Back to a whole number: cutting is different from rounding
Sometimes you have 3.9 and want a whole number. Python offers two ways, and they disagree:

```python rodar
print(int(3.9))
print(round(3.9))
print(int(-3.9))
```

`int` cuts off what comes after the point and keeps what was in front of it. `round` looks for the nearest whole number. If the question is "how many whole metres do I already have?", cut. If it is "about how many metres?", round. The lesson [aula:dinheiro] deals with the case where the difference between the two is a matter of pence and somebody pays for it.

# quebre
## The sign that groups thousands in one place marks decimals in another
In the United Kingdom, a comma groups the thousands and a point marks the decimals: 1,250.75. In Brazil it is the other way round: 1.250,75. Python uses the point for decimals and accepts neither a point nor a comma as a thousands separator. If you want to group digits, use an underscore: `1_250`.

| You type | Python understands | Any warning? |
|---|---|---|
| `1250` | one thousand two hundred and fifty | correct |
| `1_250` | one thousand two hundred and fifty | correct |
| `1.250` | one and a quarter | no |
| `1,250` | two numbers, 1 and 250 | no |

The last two rows are dangerous because the program carries on.

Is there a worldwide rule? There is an agreement. The official document of the International System of Units accepts a point **or** a comma as the decimal marker, following the custom of the language. To group digits in threes, it asks for a space, and never a point or a comma [@bipm2019, section 5.4.4]. With the space, 1 250 cannot be read in two ways. It is a good choice for a sheet that several people will read.

## The sheet on the gate told less than a third of the truth
Nilza is in the second month of her internship at Volta Inteira, a recycling co-operative in Brazil. The place, the people and the numbers are invented. That morning three lorries went over the scales. Their slips said `1.250`, `980` and `1.100`, in kilos. Nilza copied the numbers as they stood:

```python rodar
load1 = 1.250
load2 = 980
load3 = 1.100
print(load1 + load2 + load3)
```

The program ran without an error. Fábio, who closes the pay run, was in a hurry and asked for a printed sheet. At 8 am it went up on the gate: "Morning total: 982.35 kg".

```svg alt="A lorry on the scales, with 1.250 on the display. On the left, Marlene reads one thousand two hundred and fifty kilos. On the right, Python reads one and a quarter" legenda="The same display reaches two readers. Each uses the point in its own way, and neither tells the other."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#17202c"/><rect x="90" y="110" width="220" height="12" rx="3" fill="#a9b7c6"/><g><rect x="112" y="42" width="116" height="50" rx="4" fill="#34d399"/><path d="M232 92V56h30l20 20v16z" fill="#facc15"/><path d="M242 62h16l12 14h-28z" fill="#17202c"/><g fill="#0a0e12" stroke="#e6edf3" stroke-width="3"><circle cx="140" cy="98" r="11"/><circle cx="200" cy="98" r="11"/><circle cx="258" cy="98" r="11"/></g><path d="M156 76l14-22 14 22zM170 58" fill="none" stroke="#17202c" stroke-width="4"/></g><rect x="140" y="130" width="120" height="42" rx="6" fill="#0a0e12" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="160" text-anchor="middle" font-family="monospace" font-size="25" font-weight="700" fill="#fb8b8b">1.250</text><g fill="none" stroke-width="3"><path d="M140 152H86V194" stroke="#34d399"/><path d="M260 152H314V194" stroke="#c084fc"/></g><g stroke-width="2.5"><rect x="12" y="196" width="180" height="80" rx="10" fill="#123328" stroke="#34d399"/><rect x="208" y="196" width="180" height="80" rx="10" fill="#322a46" stroke="#c084fc"/></g><g><circle cx="36" cy="222" r="10" fill="#8a5a35"/><path d="M22 250c0-22 28-22 28 0z" fill="#f472b6"/><rect x="220" y="214" width="30" height="24" rx="3" fill="#0a0e12" stroke="#e6edf3" stroke-width="2"/><path d="M214 244h42" stroke="#e6edf3" stroke-width="4"/></g><g font-size="16" fill="#e6edf3"><text x="60" y="226">Marlene</text><text x="264" y="226">Python</text></g><g font-size="19" font-weight="700"><text x="60" y="256" fill="#34d399">1 250 kg</text><text x="264" y="256" fill="#c084fc">1.25</text></g><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.4s" repeatCount="indefinite" path="M140 152H86V194"/></circle><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="2.4s" repeatCount="indefinite" path="M260 152H314V194"/></circle></svg>
```

At 11 am Marlene, who works on the sorting line, called Nilza over. She does not read code. This is what she said: "One of those lorries brings nearly that much by itself. There were three".

Nilza gave the answer many people give: "The program is right, I checked the sum". The sum was indeed right. What was wrong had got in before it.

Look at what each person was holding. Fábio had a deadline and a sheet that looked clean. Nilza had a program with no error message and used that as proof. Marlene had years of watching lorries. She was the only one who compared the number with the world.

Nilza did the sum again with `1250` and `1100` and got 3330. Now what? Fábio suggested swapping the sheet quietly: nobody had been paid on that number, and a notice would cause alarm for nothing. He had a point. Too many notices wear people out as well. But two members had already read the sheet and gone to lunch believing that the morning had brought in less than a third of what it had. A silent swap would mend the paper and leave those two with the old number in their heads.

She changed the sheet and wrote at the bottom, by hand:

"The 8 am sheet was wrong. The total is 3 330 kg, not 982.35. I read 1.250 as one and a quarter. Nobody was paid on that number. Marlene spotted it. Nilza, 11.20 am."

It came at a price. A colleague spent the afternoon calling her "Mrs Decimal". And the next sheet came out twenty minutes later than usual, because someone now checks it first. What she gained only shows later: people began to bring her their doubts, because they had seen what she does with a mistake.

The habit Nilza kept has nothing to do with Python. **Before she prints a total, she says out loud roughly what it should be.** Three lorries, each of them close to a thousand kilos: about three thousand. If the screen shows 982, the conversation starts there, and not at the gate.

## One paper in five, with the same kind of mistake
Programs that guess the type for you carry a risk of their own. In 2016 three researchers examined spreadsheets attached to genetics papers. Genes have short names, and some look like dates: one was called SEPT2. Excel, with its default settings, turns that text into 2 September. Identification codes with an E in the middle become numbers with an exponent. Out of 3,597 papers with gene lists, 704 had the fault: 19.6% [@ziemann2016].

The warning travelled round the world. Five years later, a group repeated the search with a broader sample, from 2014 to 2020. They found the problem in 3,436 of 11,117 papers, or 30.9% [@abeysooriya2021].

```svg alt="Two rows of ten sheets. In the 2016 row, two sheets are marked, 19.6%. In the 2021 row, three sheets are marked, 30.9%" legenda="Each sheet stands for roughly a tenth of the papers with gene lists. Those marked with ! have altered names. The two samples differ, so the figure does not show an increase."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="14" y="32" font-size="17" font-weight="700" fill="#e6edf3">2016 study: 19.6%</text><text x="14" y="138" font-size="17" font-weight="700" fill="#e6edf3">2021 study: 30.9%</text><path d="M16 50h18l8 8v28h-26z" fill="#fb8b8b"/><path d="M21 64h14M21 71h14M21 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M53 50h18l8 8v28h-26z" fill="#fb8b8b"/><path d="M58 64h14M58 71h14M58 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M90 50h18l8 8v28h-26z" fill="#5b6b80"/><path d="M95 64h14M95 71h14M95 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M127 50h18l8 8v28h-26z" fill="#5b6b80"/><path d="M132 64h14M132 71h14M132 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M164 50h18l8 8v28h-26z" fill="#5b6b80"/><path d="M169 64h14M169 71h14M169 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M201 50h18l8 8v28h-26z" fill="#5b6b80"/><path d="M206 64h14M206 71h14M206 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M238 50h18l8 8v28h-26z" fill="#5b6b80"/><path d="M243 64h14M243 71h14M243 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M275 50h18l8 8v28h-26z" fill="#5b6b80"/><path d="M280 64h14M280 71h14M280 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M312 50h18l8 8v28h-26z" fill="#5b6b80"/><path d="M317 64h14M317 71h14M317 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M349 50h18l8 8v28h-26z" fill="#5b6b80"/><path d="M354 64h14M354 71h14M354 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M16 156h18l8 8v28h-26z" fill="#fb8b8b"/><path d="M21 170h14M21 177h14M21 184h9" stroke="#14181d" stroke-width="2.5"/><path d="M53 156h18l8 8v28h-26z" fill="#fb8b8b"/><path d="M58 170h14M58 177h14M58 184h9" stroke="#14181d" stroke-width="2.5"/><path d="M90 156h18l8 8v28h-26z" fill="#fb8b8b"/><path d="M95 170h14M95 177h14M95 184h9" stroke="#14181d" stroke-width="2.5"/><path d="M127 156h18l8 8v28h-26z" fill="#5b6b80"/><path d="M132 170h14M132 177h14M132 184h9" stroke="#14181d" stroke-width="2.5"/><path d="M164 156h18l8 8v28h-26z" fill="#5b6b80"/><path d="M169 170h14M169 177h14M169 184h9" stroke="#14181d" stroke-width="2.5"/><path d="M201 156h18l8 8v28h-26z" fill="#5b6b80"/><path d="M206 170h14M206 177h14M206 184h9" stroke="#14181d" stroke-width="2.5"/><path d="M238 156h18l8 8v28h-26z" fill="#5b6b80"/><path d="M243 170h14M243 177h14M243 184h9" stroke="#14181d" stroke-width="2.5"/><path d="M275 156h18l8 8v28h-26z" fill="#5b6b80"/><path d="M280 170h14M280 177h14M280 184h9" stroke="#14181d" stroke-width="2.5"/><path d="M312 156h18l8 8v28h-26z" fill="#5b6b80"/><path d="M317 170h14M317 177h14M317 184h9" stroke="#14181d" stroke-width="2.5"/><path d="M349 156h18l8 8v28h-26z" fill="#5b6b80"/><path d="M354 170h14M354 177h14M354 184h9" stroke="#14181d" stroke-width="2.5"/><g font-size="19" font-weight="700" fill="#facc15" text-anchor="middle"><text x="29" y="106">!</text><text x="66" y="106">!</text><text x="29" y="212">!</text><text x="66" y="212">!</text><text x="103" y="212">!</text></g><rect class="move" x="10" y="46" width="34" height="44" rx="5" fill="none" stroke="#facc15" stroke-width="2.5"><animateTransform attributeName="transform" type="translate" values="0 0;333 0;0 0" dur="7s" repeatCount="indefinite"/></rect></svg>
```

::: limite Did it really get worse?
You cannot conclude that by comparing 19.6% with 30.9%. The second study used a different collection of journals and recognised more forms of the error. The authors themselves point out these two differences. What you can say is that, within the period from 2014 to 2020, the proportion did not fall in any substantial way, despite the warning in 2016 [@abeysooriya2021].
:::

The ending has something to teach about working together. The committee that names genes decided to change the names: SEPT1 became SEPTIN1 [@abeysooriya2021]. Changing the names of the genes was more workable than changing everybody's habits. Sometimes the best repair is to make the mistake impossible, instead of asking for more attention.

## The right type with the wrong unit
In September 1999 a NASA spacecraft reached Mars and was lost. The board that investigated named the root cause: a computer file gave the force of the small thrusters in English units, and the reader expected metric units. The effect of the thrusters was underestimated by a factor of 4.45 [@nasa1999, sections 2 and 4].

The type was perfect on both sides. They were numbers with decimals. What was missing does not fit in a `float`: the word that says *of what*.

The report also tells the human part. Months earlier, people on the team had seen that the figures did not agree. The difference was mentioned informally, by email, and did not go into the system for recording problems [@nasa1999, section 5]. There was a Marlene there. What was missing was a place where her sentence would become somebody's task.

The repair within your reach today costs three letters: put the unit in the name. `load_kg` instead of `load`. `loan_days` instead of `loan`. Python does not check the unit, but the person reading the program starts to. The lesson [aula:nomes] says more about this.

# agora
## Before you add up, three questions
Take this chart with you the next time somebody hands you a column of numbers.

```svg alt="Four paths from the question what is this number: it counts people or things, int; it measures, float; it is money, pence or Decimal; it is a code, text" legenda="Start with the question at the top and go down through the picture that matches your number. The last row says what to use."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="80" y="12" width="240" height="42" rx="21" fill="#322a46" stroke="#c084fc" stroke-width="2.5"/><text x="200" y="39" text-anchor="middle" font-size="18" font-weight="700" fill="#e6edf3">What is this number?</text><g fill="none" stroke="#a9b7c6" stroke-width="2.5"><path d="M200 54V76H54V96M200 76H152V96M200 76H248V96M200 76H346V96"/></g><g stroke-width="2.5"><rect x="10" y="98" width="88" height="86" rx="10" fill="#12304f" stroke="#6aaeff"/><rect x="108" y="98" width="88" height="86" rx="10" fill="#123328" stroke="#34d399"/><rect x="204" y="98" width="88" height="86" rx="10" fill="#3a3110" stroke="#facc15"/><rect x="302" y="98" width="88" height="86" rx="10" fill="#3a2226" stroke="#fb8b8b"/></g><g><g fill="#6aaeff"><circle cx="36" cy="120" r="8"/><path d="M24 148c0-24 24-24 24 0z"/><circle cx="70" cy="120" r="8"/><path d="M58 148c0-24 24-24 24 0z"/></g><rect x="120" y="120" width="64" height="20" fill="#34d399"/><path d="M130 120v10M142 120v14M154 120v10M166 120v14M176 120v10" stroke="#14181d" stroke-width="2.5"/><circle cx="240" cy="132" r="16" fill="#e0a45a" stroke="#7a4a18" stroke-width="3"/><circle cx="260" cy="124" r="16" fill="#facc15" stroke="#7a4a18" stroke-width="3"/><path d="M318 114h50l8 14-8 14h-50z" fill="#fb8b8b"/><text x="342" y="134" text-anchor="middle" font-family="monospace" font-size="16" font-weight="700" fill="#14181d">0412</text></g><g font-size="16" fill="#e6edf3" text-anchor="middle"><text x="54" y="174">a count</text><text x="152" y="174">a measure</text><text x="248" y="174">money</text><text x="346" y="174">a code</text></g><g font-size="17" font-weight="700" text-anchor="middle"><text x="54" y="220" fill="#6aaeff" font-family="monospace">int</text><text x="152" y="220" fill="#34d399" font-family="monospace">float</text><text x="248" y="214" fill="#facc15" font-size="16">pence</text><text x="248" y="234" fill="#facc15" font-size="15">or Decimal</text><text x="346" y="220" fill="#fb8b8b" font-size="16">text " "</text></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M200 54V76H54V96"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M200 54V76H346V96"/></circle></svg>
```

1. **What is it?** A counted quantity, a measurement, money or a code?
2. **Of what?** What is the unit, and is it in the name of the variable?
3. **Does it fit the world?** Roughly what should it come to, before you run it?

## With an AI assistant
An assistant can help with this work, and the risk is the same as with the spreadsheet: it picks one reading and carries on. So ask it to show the reading **before** the sum. Here is a request that works better than "add up these weights":

"These slips are from Brazil, in kilos. The point separates thousands. Write a Python program that stores each load as a whole number. Before the total, show one line per load with the value you read. If any value can be read in two ways, stop and ask me."

To check, compare each line with the slip and the total with your estimate. There is one thing worth keeping out of the machine's hands for now: predicting the type. Say `int` or `float` out loud before you run. It is a few seconds of practice, and it is what lets you notice when a ready-made answer is wrong.

## Exercises
::: exercicio Four values, four types
Which type would you use for the number of chairs in a room; the temperature of an oven; the number of flat 07; the height of a door?
:::
::: solucao
Chairs: `int`, because they are counted. Temperature and height: `float`, because they are measured. The flat: text, `"07"`, because it is a name and the zero is part of it. If the whole building uses numbers without a zero and someone wants to know which floor is the highest, the answer may change. Remember ticket 126: the question counts too.
:::

::: exercicio Predict without running
Write down the value and the type of each calculation: `4 + 4.0`, `9 / 3`, `9 - 3`, `1_000 * 2`, `3 * 0.5`.
:::
::: solucao
`8.0` (`float`), `3.0` (`float`), `6` (`int`), `2000` (`int`), `1.5` (`float`).

```python rodar
print(4 + 4.0)
print(9 / 3)
print(9 - 3)
print(1_000 * 2)
print(3 * 0.5)
```
:::

::: exercicio The wall that grew
A building program has `height = 1,10` and then `print(height * 2)`. The screen shows `(1, 10, 1, 10)`. Explain to someone who does not program what happened, in two sentences, and fix it.
:::
::: solucao
"Python uses a point for decimals, and the comma is there to separate things. It stored two numbers, the 1 and the 10, and repeated them both." The fix is `height = 1.10`, and the screen then shows 2.2. If you explained it without the word "tuple", better still: the person did not need it.
:::

::: exercicio Estimate first
Five sacks weigh `2.300`, `1.900`, `850`, `1.050` and `2.000` grams on Brazilian slips. First say roughly what the total should be. Then say what Python would show if someone copied the numbers as they stand. What is the clue that something went wrong?
:::
::: solucao
Estimate: 2,000 + 2,000 + 1,000 + 1,000 + 2,000, about 8,000 grams. The correct sum is 8,100. Copied as they stand:

```python rodar
print(2.300 + 1.900 + 850 + 1.050 + 2.000)
print(2300 + 1900 + 850 + 1050 + 2000)
```

There are two clues. The total is close to a single sack, the one of 850, and a point appeared in a sum that should have been all whole numbers.
:::

::: exercicio Find where the type changed
A program counts boxes: `boxes = 48`, `boxes = boxes / 2`, `boxes = boxes + 6`, `print(boxes)`. The screen shows `30.0`, and the person in the stockroom asks what half a box is. On which line did the type change? Give two repairs and say when each one is right.
:::
::: solucao
It changed on the second line, because of the `/`. First repair: `boxes // 2`, which keeps the whole part. It is right when half a box does not exist and what is left over can be seen in another calculation. Second: `int(boxes)` when you show it. It is right when you already know that the division is exact. With 49 boxes, both show 30 and hide one box. The lesson [aula:contas] shows how not to lose what is left over.
:::

::: exercicio Write the notice
You posted on a club noticeboard that the swimming pool had 12.5 visitors a day. The right number was 125: you divided by 10 by accident. The sheet was up for two days. Write the notice in four sentences at most.
:::
::: solucao
One version: "Tuesday's sheet was wrong. The pool had 125 visitors a day, not 12.5. I divided by 10 by accident. The lifeguards' rota does not change, because it was made with the right number."

**Marking, from 0 to 5.** Says there was a mistake, without going round the houses (1). Gives the right number and the old one, side by side (1). Gives the cause in everyday words (1). Says who is affected, or that nobody is (1). Does not blame the program or another person (1). You may apologise; three lines of apology hide the number.
:::

::: exercicio How far the case reaches
The theorem is about whole numbers up to $2^{53}$. Prove that, between $2^{53}$ and $2^{54}$, only the even whole numbers have a `float` equal to them.
:::
::: solucao
Let $n$ be a whole number between $2^{53}$ and $2^{54}$, not counting the ends.

If $n$ is even, write $n = 2k$. Then $k$ is smaller than $2^{53}$, and we can use $m = k$ and $e = 1$. The `float` exists.

If $n$ is odd, repeat the second part of the proof. With $e$ of 1 or more, $m \times 2^{e}$ would be even. With $e$ of 0 or less, $m$ would have to be at least $n$, which is larger than $2^{53}$. Neither is possible.

That is why the step in this range is 2, as the program showed. The ends are even and fit as well.
:::

# lembrar
## What is firm and what is not
**Firm.** Python's type rules are in the documentation, and you can check each one on your own machine. The limit of $2^{53}$ is proved above. The suspect gene spreadsheets were opened and checked by the authors of both studies before they went into the count.

**Less firm.** We did not find, in this search, a study that measures how often beginners swap the point and the comma in Python. The São Paulo catalogue comes from a small class, in another language. The scene at the co-operative is invented: it shows a mechanism, not a statistic.

**Opinion with good arguments.** Counting is `int` and measuring is `float`: a practical rule, with exceptions. Storing identifiers as text is a well-supported habit, and there are systems that use whole numbers without trouble because they never pass through a `float`.

## One step up
What grows in you with this lesson is **technique** and **direction**. Technique, because you start to name the type before you run. Direction, because you start to ask who will read the number and what they will do with it.

Someone one step up would read the scene at the gate differently. They would not only ask why Nilza got it wrong. They would ask why a sheet goes from the printer to the gate without anyone who knows lorries looking at it. And whoever runs the co-operative would notice something else: it was their own hurry over the pay run that took those five minutes out of the way.

## Next week
- **Monday, 10 minutes.** Open one of your programs and put the unit in the names of three variables.
- **Wednesday, 5 minutes.** Before you run a calculation, write down the type and the approximate value. Compare.
- **Friday, 10 minutes.** Show one of your totals to someone who knows the subject and does not program. Ask: "Does this number make sense to you?".

Before you close the page, answer from memory: why is `1.250` more dangerous than an error on the screen?
