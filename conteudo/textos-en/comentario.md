# ideia
## A comment keeps what the line cannot say
A program shows what the computer must do. It does not show what was nearly done, what someone tried and gave up on, or the house rule that forced a number to be 6.40. Those things live in the head of whoever wrote it. The comment is how you get them out.

In one sentence: if the information is already in the line, do not repeat it; if it exists only in your memory, write it down.

::: definicao Comment
In Python, a comment is the stretch that starts at a hash `#` outside a text in quotation marks and runs to the end of that line. The rules of the language ignore what is there [@pylex, section 2.1.3].
:::

The definition has a consequence that this lesson will follow to the end. **If Python ignores the comment, it does not check the comment either.** A wrong time in the code shows up on the screen, and somebody complains. A wrong time in the comment shows up nowhere. It sits there, looking true, until the day someone believes it.

## Four things worth a comment
| What it is | The question it answers | Example |
|---|---|---|
| Reason | why like this, and not another way? | `# The gate closes at 7.` |
| Limit | how far does this hold? | `# Only while the canteen is being rebuilt.` |
| Care | what breaks if someone changes it? | `# Another program reads this line. Tell the front desk.` |
| Pending | what is missing, and who settles it? | `# January price missing. Ask Ivo by 10 December.` |

What the line **does** has been left out of the table. The reader can find that out alone. And if they cannot, the better repair is usually in the line itself, with a clearer name. The lesson [aula:nomes] takes care of that.

# imagine
## The pencil on the score gets the tone right and hides the date
The comparison with the score gets two things right: the note does not turn into sound, and whoever writes it is thinking of tomorrow's rehearsal.

It hides the dangerous part. On the score, the music does not change. The note "breathe here" will still be right in twenty years. In a program, the line changes and the pencil stays. It is as if someone replaced the music overnight and left the old notes on top.

A better picture for that side is a "wet paint" sign. It is useful today. Next week the wall is dry, and the sign still sends people the long way round.

# preveja
## Whoever reads the comment first believes it
Try a test with the code below. Before you look calmly at the second line, answer: at what time does the lane open?

```python
# Lane 4 opens at 5 pm.
print("Lane 4: 6 pm to 8 pm")
```

If you hesitated, you have seen the whole problem in two lines. The comment is in ordinary English and comes first. The code asks for more attention. It is natural to trust what you understand first.

Notice too what you do **not** know: which of the two lines is right. The code is what the screen shows. The comment may be what somebody wanted. Perhaps the person changed the time and forgot the note. Perhaps they mistyped the time, and the note is the only clue. The program runs well in both cases.

## Our opinion of comments is better than their measured effect
Sebastian Nielebock and colleagues asked 277 people, 50 novices and 227 professionals, to do small tasks on short programs. There were three versions of the same code: without comments, with comments beside the lines and with documentation comments, which describe a whole part. The effect on getting it right and on time taken was next to nothing [@nielebock2018, p. 19].

The curious part comes next. When asked, people said that comments help. Among the professionals, 132 thought they cut the time moderately or greatly, and 37 did not [@nielebock2018, p. 22].

::: limite What that study does not entitle anyone to say
The programs had fewer than thirty lines and did familiar calculations. In a program like that there is little to explain. The authors themselves say that comments are still useful and that too much should not be asked of them [@nielebock2018, p. 27]. The study did not test the case in this lesson: a reason that is **not in** the code and that nobody can work out.
:::

Keep two ideas. Filling a short, clear program with comments does not make it any clearer. And the feeling that it helped does not prove that it did.

# rodar
## Thursday, 2 pm: Davi finds two truths
*The pool, the people and the times in this story are invented.*

Davi is 19 and an intern in the office of Hillside Pool, which is public and has six lanes. A small program prints the timetable for the gate. Soraia, who wrote it, is Davi's mentor and is off until Monday. His task is to print Friday's sheet.

He opens the file and reads:

```python rodar
print("HILLSIDE POOL, FRIDAY")
print("Lanes 1 to 3: 7 am to 8 pm")
# Lane 4 opens at 5 pm.
print("Lane 4: 6 pm to 8 pm")
print("Lanes 5 and 6: 7 am to 4 pm")
```

The comment says 5. The screen says 6. Davi reasons like this: "a person wrote the comment, taking their time; the number must have been typed in a hurry". It sounds sensible. He changes the 6 to a 5, prints the sheet and pins it to the gate. He is pleased: he has found a mistake on his own.

## Friday, 5 pm: 22 people in swimming caps
The aqua aerobics class for lane 4 arrives at 5, because the sheet said 5. There are 22 of them. The floor is covered in soap, and Juarez, the cleaner, is in the middle of it with a brush.

Juarez explains that cleaning on that side finishes at 5.45, and has done since October. Before that it was done in the morning. The class waits, standing, in caps, for an hour. One woman goes home, because her grandson comes out of school at 6. Juarez finishes in a rush and goes without his break.

```svg alt="Four moments: in September the 5 pm note is true; in October the line changes to 6 pm and the note stays; on Friday Davi believes the note and 22 people find a soapy floor; on Monday the new note gives the reason" legenda="Follow time downwards. The note was born true and became false without anyone touching it."
<svg viewBox="0 0 400 370" font-family="system-ui"><rect width="400" height="370" fill="#0f1419"/><rect x="14" y="12" width="372" height="70" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><g transform="translate(26 34) scale(1.17)" fill="none" stroke="#b9c5d2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><text x="68" y="32" font-size="15" text-anchor="start" fill="#b9c5d2" font-weight="700">September</text><text x="68" y="53" font-size="15" text-anchor="start" fill="#e6edf3">the note says 5 pm, and is true</text><text x="68" y="73" font-size="15" text-anchor="start" fill="#b9c5d2">cleaning is in the morning</text><rect class="move" x="14" y="12" width="372" height="70" rx="9" fill="none" stroke="#b9c5d2" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.125;0.25;1" values="0;1;0;0"/></rect><path d="M200 82L200 93" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 102L194 91L206 91z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.0s" repeatCount="indefinite" path="M200 82L200 102"/></circle><rect x="14" y="104" width="372" height="70" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(26 126) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="68" y="124" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">October</text><text x="68" y="145" font-size="15" text-anchor="start" fill="#e6edf3">the line changes to 6 pm</text><text x="68" y="165" font-size="15" text-anchor="start" fill="#b9c5d2">the note stays at 5 pm</text><rect class="move" x="14" y="104" width="372" height="70" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.25;0.375;0.5;1" values="0;0;1;0;0"/></rect><path d="M200 174L200 185" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 194L194 183L206 183z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.4s" repeatCount="indefinite" path="M200 174L200 194"/></circle><rect x="14" y="196" width="372" height="70" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(26 218) scale(1.17)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="68" y="216" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Friday, 5 pm</text><text x="68" y="237" font-size="15" text-anchor="start" fill="#e6edf3">Davi believed the note</text><text x="68" y="257" font-size="15" text-anchor="start" fill="#b9c5d2">22 people and a soapy floor</text><rect class="move" x="14" y="196" width="372" height="70" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.5;0.625;0.75;1" values="0;0;1;0;0"/></rect><path d="M200 266L200 277" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 286L194 275L206 275z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.8s" repeatCount="indefinite" path="M200 266L200 286"/></circle><rect x="14" y="288" width="372" height="70" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(26 310) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="68" y="308" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Monday</text><text x="68" y="329" font-size="15" text-anchor="start" fill="#e6edf3">the new note gives the reason</text><text x="68" y="349" font-size="15" text-anchor="start" fill="#b9c5d2">floor washed until 5.45 pm</text><rect class="move" x="14" y="288" width="372" height="70" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.75;0.875;1" values="0;0;1;0"/></rect></svg>
```

## What each of them saw
Davi messages Soraia, day off or not: "Your comment was right, and it all went wrong". She replies at 7: "The comment was from September. In October I changed the line and not the note. It is my fault too".

It is worth looking at the scene from three places.

- **Davi** saw two pieces of information that contradicted each other and picked one. He did not pick badly. He picked **alone**, without telling anyone there was a choice.
- **Soraia** did the hard part, changing the time, and forgot the light one. She did not reread the line above because she knew by heart what it said. What she no longer knew was that it was false.
- **Juarez** had known the answer since October. Nobody asked him, because nobody imagines that cleaning has anything to do with the program.

## The note that was missing
On Monday the three of them meet at the front desk for ten minutes. Juarez gives the rule, and Davi writes:

```python rodar
print("HILLSIDE POOL, FRIDAY")
print("Lanes 1 to 3: 7 am to 8 pm")
# Floor cleaning ends at 5.45 pm. Before that it is slippery.
# If the cleaning time changes, change this (Juarez will say).
print("Lane 4: 6 pm to 8 pm")
print("Lanes 5 and 6: 7 am to 4 pm")
```

The screen is the same as on Thursday. What has changed is the next person. Anyone who wants to bring the lane forward to 5 now knows **what they will find on the floor**, and whom to talk to.

Compare the two notes. The old one repeated the time, and so it aged along with it. The new one does not say when the lane opens. It says why it does not open sooner. If someone changes 6 to 6.30 tomorrow, the note is still true.

**In one sentence:** a comment that repeats the number ages with the number; a comment that gives the reason lasts longer.

# linhas
## What Python does with the note
Before running, Python cuts the text into pieces and builds a structure from them, which says what will be done and in what order. It is called a **syntax tree**. The comment is seen while the text is being cut and does not make it into the tree.

```svg alt="A stretch with a note and an order splits in two. The order goes to the tree and runs. The note goes to people, and nobody checks whether it is true" legenda="The blue side belongs to Python. The yellow side belongs to the reader, and ends in the dashed box: the check exists only if somebody does it."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><rect x="14" y="14" width="372" height="58" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text font-family="monospace" xml:space="preserve" x="26" y="38" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700"># cleaning ends at 5.45 pm</text><text font-family="monospace" xml:space="preserve" x="26" y="60" font-size="15" text-anchor="start" fill="#b9c5d2">print("Lane 4: 6 to 8 pm")</text><path d="M110 72L110 113" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M110 122L104 111L116 111z" fill="#6aaeff"/><path d="M290 72L290 113" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M290 122L284 111L296 111z" fill="#b9c5d2"/><text x="122" y="102" font-size="15" text-anchor="start" fill="#6aaeff">the order</text><text x="280" y="102" font-size="15" text-anchor="end" fill="#b9c5d2">the note</text><rect x="14" y="126" width="178" height="82" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(26 154) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M3 19a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M17 19a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M6.5 17.5l5.5 -4.5l5.5 4.5" /><path d="M12 7l0 6" /></g><text x="66" y="156" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Tree</text><text x="66" y="178" font-size="15" text-anchor="start" fill="#b9c5d2">what will be</text><text x="66" y="198" font-size="15" text-anchor="start" fill="#b9c5d2">done</text><rect x="208" y="126" width="178" height="82" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(220 154) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="260" y="156" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">People</text><text x="260" y="178" font-size="15" text-anchor="start" fill="#b9c5d2">who changes</text><text x="260" y="198" font-size="15" text-anchor="start" fill="#b9c5d2">it tomorrow</text><path d="M103 208L103 231" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M103 240L97 229L109 229z" fill="#34d399"/><rect x="14" y="244" width="178" height="44" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(26 254) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7l5 5l-5 5" /><path d="M12 19l7 0" /></g><text x="60" y="272" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">runs</text><path d="M297 208L297 231" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M297 240L291 229L303 229z" fill="#fb8b8b"/><rect x="208" y="244" width="178" height="44" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(220 254) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="254" y="272" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">nobody checks</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M110 72L110 122"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M290 72L290 122"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="1.8s" begin="-0s" repeatCount="indefinite" path="M103 208L103 240"/></circle></svg>
```

You can check. The program below builds the tree for two versions of the same line, one with two comments and one with none, and asks whether they are equal. Read only the answer: `True` means "yes, they are equal".

```python rodar
import ast

noted = """# Cleaning ends at 5.45 pm
print("Lane 4: 6 pm to 8 pm")  # slippery before that
"""
plain = """print("Lane 4: 6 pm to 8 pm")
"""
print(ast.dump(ast.parse(noted)) == ast.dump(ast.parse(plain)))
```

If the tree is the same, what the program does is the same. That gives you a good guarantee: **you can add a comment to a working program without fear of breaking it**. It is one of the first contributions anyone can make to code they do not yet fully understand, as long as what they write is true.

## The exception that fits on one line
Almost every rule has an odd corner, and so does this one. If a comment on the first or second line has the form `coding:` followed by a name, Python reads it. It uses the name to know which table of letters the file was saved with [@pylex, section 2.1.4].

The file below was saved in the usual way, in UTF-8, and the comment names a different table:

```shell rodar
printf '# coding: latin-1\nprint("Café")\n' > notice.py
python3 notice.py
```

The comment lied about the table, and the accent came out spoilt. The lesson [aula:print] explains where those two signs in place of the `é` come from. You will hardly ever write that line. If you find it in an old file, you now know it is the only one that cannot be deleted without thinking.

## Three slips with the hash
**The bracket left inside the note.** Everything after the `#` disappears, including what was needed:

```python rodar falha
print("Lane 4: 6 pm to 8 pm"  # closes early)
```

The person sees a `)` at the end of the line. Python does not, because it is inside the comment. The repair is to close the bracket **before** the hash.

**The note that takes several lines.** A comment ends at the end of its line. The line below needs its own hash. Almost every editor can add and remove the hash on several lines at once; look for the command in the menu of yours.

**The three quotation marks.** In texts on the internet you will see notes between `"""` and `"""`. That is not a comment: it is a text, which Python reads and holds for a moment without showing it. It works, and it has another use later in the course. For a note, use `#`.

## Where to put it, and in which language
Python's style guide, called PEP 8, gives advice that almost every team follows. The note goes right above the line it explains, with the same margin. A comment at the end of a line is used sparingly. The sentences are complete. And the strongest rule of all: a comment that contradicts the code is worse than no comment, and updating the comments is a priority when the code changes [@pep8, section on comments].

The same guide asks for comments in English, unless you are almost certain that only speakers of your own language will read them. It was written for the code of the language itself, read all over the world. At a pool in Brazil, the readers would be the local office and whoever comes after them. Portuguese would be the right choice there. At work, ask what the house has agreed and follow it.

## Do I really need this comment?
```svg alt="Four questions in a row: does the line already say this, would a better name settle it, is this a history of what changed, am I making an apology. Each yes leads to a way out. Four noes lead to writing the reason and whom to tell" legenda="Answer from top to bottom. A comment is born only after four noes."
<svg viewBox="0 0 400 410" font-family="system-ui"><rect width="400" height="410" fill="#0f1419"/><rect x="14" y="14" width="212" height="60" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="24" y="39" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Does the line</text><text x="24" y="61" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">already say this?</text><path d="M226 44L253 44" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M262 44L251 38L251 50z" fill="#6aaeff"/><text x="232" y="34" font-size="15" text-anchor="start" fill="#6aaeff">yes</text><rect x="266" y="14" width="122" height="60" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="276" y="39" font-size="15" text-anchor="start" fill="#e6edf3">do not</text><text x="276" y="61" font-size="15" text-anchor="start" fill="#e6edf3">write it</text><path d="M120 74L120 87" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M120 96L114 85L126 85z" fill="#b9c5d2"/><text x="132" y="91" font-size="15" text-anchor="start" fill="#b9c5d2">no</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.0s" repeatCount="indefinite" path="M120 74L120 96"/></circle><rect x="14" y="98" width="212" height="60" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="24" y="123" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Would a better</text><text x="24" y="145" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">name settle it?</text><path d="M226 128L253 128" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M262 128L251 122L251 134z" fill="#c084fc"/><text x="232" y="118" font-size="15" text-anchor="start" fill="#c084fc">yes</text><rect x="266" y="98" width="122" height="60" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="276" y="123" font-size="15" text-anchor="start" fill="#e6edf3">change</text><text x="276" y="145" font-size="15" text-anchor="start" fill="#e6edf3">the name</text><path d="M120 158L120 171" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M120 180L114 169L126 169z" fill="#b9c5d2"/><text x="132" y="175" font-size="15" text-anchor="start" fill="#b9c5d2">no</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.4s" repeatCount="indefinite" path="M120 158L120 180"/></circle><rect x="14" y="182" width="212" height="60" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="24" y="207" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Is this a history</text><text x="24" y="229" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">of what changed?</text><path d="M226 212L253 212" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M262 212L251 206L251 218z" fill="#facc15"/><text x="232" y="202" font-size="15" text-anchor="start" fill="#facc15">yes</text><rect x="266" y="182" width="122" height="60" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="276" y="207" font-size="15" text-anchor="start" fill="#e6edf3">goes with</text><text x="276" y="229" font-size="15" text-anchor="start" fill="#e6edf3">the hand-in</text><path d="M120 242L120 255" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M120 264L114 253L126 253z" fill="#b9c5d2"/><text x="132" y="259" font-size="15" text-anchor="start" fill="#b9c5d2">no</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.8s" repeatCount="indefinite" path="M120 242L120 264"/></circle><rect x="14" y="266" width="212" height="60" rx="9" fill="#3a1f31" stroke="#f472b6" stroke-width="2"/><text x="24" y="291" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Am I making</text><text x="24" y="313" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">an apology?</text><path d="M226 296L253 296" fill="none" stroke="#f472b6" stroke-width="2.5"/><path d="M262 296L251 290L251 302z" fill="#f472b6"/><text x="232" y="286" font-size="15" text-anchor="start" fill="#f472b6">yes</text><rect x="266" y="266" width="122" height="60" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="276" y="291" font-size="15" text-anchor="start" fill="#e6edf3">repair</text><text x="276" y="313" font-size="15" text-anchor="start" fill="#e6edf3">the line</text><path d="M120 326L120 339" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M120 348L114 337L126 337z" fill="#b9c5d2"/><text x="132" y="343" font-size="15" text-anchor="start" fill="#b9c5d2">no</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-1.2000000000000002s" repeatCount="indefinite" path="M120 326L120 348"/></circle><rect x="14" y="350" width="372" height="46" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(24 361) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16 18a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2m0 -12a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2m-7 12a6 6 0 0 1 6 -6a6 6 0 0 1 -6 -6a6 6 0 0 1 -6 6a6 6 0 0 1 6 6" /></g><text x="58" y="379" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Write the reason and whom to tell</text></svg>
```

The first question in the drawing cuts out most poor comments. The last one stops the note from turning into an excuse. "This part is confusing, sorry" uses up a line and leaves the confusion where it was.

# quebre
## Code and comment drift apart, and this has been measured
The pool is a common case. Fengcai Wen and colleagues examined the full history of 1,500 systems to see when a change in the code comes with a change in the comment, and they describe in which kinds of change the two tend to part company [@wen2019].

A review by Pooja Rani and colleagues started from 2,353 papers on the quality of comments and kept 47. It found 21 different qualities that a comment ought to have. The one research studies most is precisely its **consistency** with the code [@rani2022, p. 1 and 2]. Almost all the studies are about Java, so less is known about Python.

## An out-of-date note travels with defects
Shiva Radmanesh and colleagues looked at eight open projects and asked: when a change leaves the comment behind, is a defect more likely soon afterwards? The answer was yes, with a size that depends on the window [@radmanesh2024, p. 14].

| Time after the change | Odds ratio |
|---|---|
| one week | 1.52 |
| two weeks | 1.14 |

The **odds ratio** is a measure that misleads at a quick reading, so it is worth opening up. In the paper's general table for two weeks, among the changes linked to an out-of-date comment, 7,021 were followed by a defect and 6,654 were not. Among the normal ones, 102,076 were and 110,542 were not. Divide within each group:

$$ \frac{7021}{6654} \approx 1.055 \qquad \frac{102076}{110542} \approx 0.923 \qquad \frac{1.055}{0.923} \approx 1.14 $$

Now the same thing as percentages: 51.3% against 48.0%. That is a little over three points of difference. It is real, and it is much less than "14% more defects" makes it sound.

::: debate Does the old comment cause the defect?
The study shows that the two things go together, not that one produces the other. The false note may mislead someone, as it misled Davi. Or haste may do both at once: forget the comment and get the line wrong. The authors used a language model to decide which comments were out of date, and they warn that it makes mistakes too [@radmanesh2024, p. 17]. For your daily work the conclusion is the same either way: a comment that does not match the code is a sign to stop and look.
:::

## Switched-off code is a note too, and nearly always a silent one
The first pass taught you to switch off a line with `#`. Tri Minh Triet Pham and Jinqiu Yang studied this in six projects. In some periods up to 20% of the changes touched switched-off code, above all early in the project. Most of what is switched off ends up removed, and only about 10% was ever switched back on [@pham2020, p. 1 and 2].

That fits the advice in the first pass. Switching a line off for an afternoon, to test, is part of the work. If the line is going to spend the night switched off, it needs a note with three things: **why** it went, **what** would bring it back and **who** decides. Without that, nobody turns it on and nobody deletes it, because everyone imagines that someone else knows.

## "To do" without a name is not a pending task
Many people mark what is missing with the word `TODO`. Haoye Wang and colleagues read 2,863 such notes in one hundred well-known projects and rated 46.7% as low quality: ambiguous, incomplete or of no use [@wang2024].

| Note | Problem | A version someone can settle |
|---|---|---|
| `# TODO fix` | fix what? | `# The 20 November holiday is missing. Ask the front desk.` |
| `# TODO check with Ivo` | check what, and by when? | `# Ivo confirms the January price by 10 December.` |
| `# temporary` | temporary until when? | `# Holds until the canteen reopens, due in March.` |

## Asking artificial intelligence to write the comments
It is tempting to paste the program into an assistant and ask: "comment this code". Sungmin Kang and colleagues checked by hand 540 comments made that way by three models. In the best of them, about one in five stated something wrong about what the program does [@kang2024, p. 1].

```svg alt="Fifty squares, each standing for two in every hundred comments. Nine are marked in red with an x: 18% with a wrong statement" legenda="Count the squares marked with an x. From the outside, the wrong ones looked like the rest. Data from Kang, Milliken and Yoo, with GPT-4."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#b9c5d2">Comments written by the best of three models</text><rect x="22" y="44" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M28 54h14M28 62h9" stroke="#34d399" stroke-width="2.5"/><rect x="59" y="44" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M65 54h14M65 62h9" stroke="#34d399" stroke-width="2.5"/><rect x="96" y="44" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M102 54h14M102 62h9" stroke="#34d399" stroke-width="2.5"/><rect x="133" y="44" width="26" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M140 52l12 12M152 52l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect class="move" x="130" y="41" width="32" height="34" rx="6" fill="none" stroke="#facc15" stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;0" /></rect><rect x="170" y="44" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M176 54h14M176 62h9" stroke="#34d399" stroke-width="2.5"/><rect x="207" y="44" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M213 54h14M213 62h9" stroke="#34d399" stroke-width="2.5"/><rect x="244" y="44" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M250 54h14M250 62h9" stroke="#34d399" stroke-width="2.5"/><rect x="281" y="44" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M287 54h14M287 62h9" stroke="#34d399" stroke-width="2.5"/><rect x="318" y="44" width="26" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M325 52l12 12M337 52l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect class="move" x="315" y="41" width="32" height="34" rx="6" fill="none" stroke="#facc15" stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;0" /></rect><rect x="355" y="44" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M361 54h14M361 62h9" stroke="#34d399" stroke-width="2.5"/><rect x="22" y="82" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M28 92h14M28 100h9" stroke="#34d399" stroke-width="2.5"/><rect x="59" y="82" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M65 92h14M65 100h9" stroke="#34d399" stroke-width="2.5"/><rect x="96" y="82" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M102 92h14M102 100h9" stroke="#34d399" stroke-width="2.5"/><rect x="133" y="82" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M139 92h14M139 100h9" stroke="#34d399" stroke-width="2.5"/><rect x="170" y="82" width="26" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M177 90l12 12M189 90l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect class="move" x="167" y="79" width="32" height="34" rx="6" fill="none" stroke="#facc15" stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;0" /></rect><rect x="207" y="82" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M213 92h14M213 100h9" stroke="#34d399" stroke-width="2.5"/><rect x="244" y="82" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M250 92h14M250 100h9" stroke="#34d399" stroke-width="2.5"/><rect x="281" y="82" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M287 92h14M287 100h9" stroke="#34d399" stroke-width="2.5"/><rect x="318" y="82" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M324 92h14M324 100h9" stroke="#34d399" stroke-width="2.5"/><rect x="355" y="82" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M361 92h14M361 100h9" stroke="#34d399" stroke-width="2.5"/><rect x="22" y="120" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M28 130h14M28 138h9" stroke="#34d399" stroke-width="2.5"/><rect x="59" y="120" width="26" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M66 128l12 12M78 128l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect class="move" x="56" y="117" width="32" height="34" rx="6" fill="none" stroke="#facc15" stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;0" /></rect><rect x="96" y="120" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M102 130h14M102 138h9" stroke="#34d399" stroke-width="2.5"/><rect x="133" y="120" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M139 130h14M139 138h9" stroke="#34d399" stroke-width="2.5"/><rect x="170" y="120" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M176 130h14M176 138h9" stroke="#34d399" stroke-width="2.5"/><rect x="207" y="120" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M213 130h14M213 138h9" stroke="#34d399" stroke-width="2.5"/><rect x="244" y="120" width="26" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M251 128l12 12M263 128l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect class="move" x="241" y="117" width="32" height="34" rx="6" fill="none" stroke="#facc15" stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;0" /></rect><rect x="281" y="120" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M287 130h14M287 138h9" stroke="#34d399" stroke-width="2.5"/><rect x="318" y="120" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M324 130h14M324 138h9" stroke="#34d399" stroke-width="2.5"/><rect x="355" y="120" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M361 130h14M361 138h9" stroke="#34d399" stroke-width="2.5"/><rect x="22" y="158" width="26" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M29 166l12 12M41 166l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect class="move" x="19" y="155" width="32" height="34" rx="6" fill="none" stroke="#facc15" stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;0" /></rect><rect x="59" y="158" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M65 168h14M65 176h9" stroke="#34d399" stroke-width="2.5"/><rect x="96" y="158" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M102 168h14M102 176h9" stroke="#34d399" stroke-width="2.5"/><rect x="133" y="158" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M139 168h14M139 176h9" stroke="#34d399" stroke-width="2.5"/><rect x="170" y="158" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M176 168h14M176 176h9" stroke="#34d399" stroke-width="2.5"/><rect x="207" y="158" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M213 168h14M213 176h9" stroke="#34d399" stroke-width="2.5"/><rect x="244" y="158" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M250 168h14M250 176h9" stroke="#34d399" stroke-width="2.5"/><rect x="281" y="158" width="26" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M288 166l12 12M300 166l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect class="move" x="278" y="155" width="32" height="34" rx="6" fill="none" stroke="#facc15" stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;0" /></rect><rect x="318" y="158" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M324 168h14M324 176h9" stroke="#34d399" stroke-width="2.5"/><rect x="355" y="158" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M361 168h14M361 176h9" stroke="#34d399" stroke-width="2.5"/><rect x="22" y="196" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M28 206h14M28 214h9" stroke="#34d399" stroke-width="2.5"/><rect x="59" y="196" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M65 206h14M65 214h9" stroke="#34d399" stroke-width="2.5"/><rect x="96" y="196" width="26" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M103 204l12 12M115 204l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect class="move" x="93" y="193" width="32" height="34" rx="6" fill="none" stroke="#facc15" stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;0" /></rect><rect x="133" y="196" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M139 206h14M139 214h9" stroke="#34d399" stroke-width="2.5"/><rect x="170" y="196" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M176 206h14M176 214h9" stroke="#34d399" stroke-width="2.5"/><rect x="207" y="196" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M213 206h14M213 214h9" stroke="#34d399" stroke-width="2.5"/><rect x="244" y="196" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M250 206h14M250 214h9" stroke="#34d399" stroke-width="2.5"/><rect x="281" y="196" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M287 206h14M287 214h9" stroke="#34d399" stroke-width="2.5"/><rect x="318" y="196" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M324 206h14M324 214h9" stroke="#34d399" stroke-width="2.5"/><rect x="355" y="196" width="26" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M362 204l12 12M374 204l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect class="move" x="352" y="193" width="32" height="34" rx="6" fill="none" stroke="#facc15" stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;0" /></rect><g transform="translate(14 242) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="48" y="260" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">18% said something wrong</text><text x="48" y="282" font-size="15" text-anchor="start" fill="#e6edf3">each square stands for 2 in every 100</text></svg>
```

The authors also tested nine techniques that try to find out by themselves whether a comment matches the code. No reliable link with being right appeared [@kang2024, p. 1]. In other words, neither the machine that writes gives a guarantee, nor the machine that checks. A newer model may make fewer mistakes. Measure before you trust.

There is one limit that no new version removes. The reason behind lane 4 is on the wet floor and in Juarez's head. **It is not in the code.** An assistant that receives only the code can describe the line, and you already know that this is the part that needs no comment. If it writes a reason, it has made it up.

What is worth asking for, and how to check it:

1. **"List the comments that seem to contradict the line below them. Do not change anything."** You read each one on the list. The search is the machine's, and the decision is yours.
2. **"What questions should I ask the person who wrote this?"** The questions tend to be better than the answers.
3. **"Is this note of mine clear to someone who has never seen the pool?"** You have written the reason, and it helps with the wording.

Do not ask it to comment the whole program while you are learning. Explaining a line in your own words is the exercise. If the machine does it, you are left with a file full of notes and without the explanation.

## What Davi could have done on Thursday at 2 pm
There was more than one way, and each cost something.

| Way | What it gains | What it costs |
|---|---|---|
| Leave the 6 pm already in use, and ask on Monday | nobody is caught out on Friday | if the comment were right, the lane would sit empty for an hour |
| Send Soraia a message on her day off | the answer comes from the author | it disturbs someone who is resting, over a doubt that another person could settle |
| Go down to the pool and look at lane 4 at 5 pm, or ask someone who works there | the answer comes from the floor, not from the paper | twenty minutes, and the awkwardness of saying you do not know the timetable |

The third is the one usually missing. When the code and the comment disagree, **neither of them is proof**. The proof is outside the program.

If none of that were possible, the shortest way out remained: change nothing, and write the doubt down. "I printed 6 pm, as it was. The comment says 5 pm. Which is right?" That is fifteen words. They deliver the work and show the choice instead of hiding it.

::: exercicio Write Davi's question
It is Thursday, 2 pm. Soraia is off, and Juarez is at the pool. Write the message Davi sends to Juarez, who does not program, in no more than three sentences.
:::
::: solucao
One version: "Hi, Juarez, it's Davi from the office. I am about to print Friday's timetable and found two different times for lane 4: one says it opens at 5 pm, and the other says 6 pm. Do you know which is right, and why?"

**Marking, from 0 to 5.** Says what the answer is for (1). Shows both times without choosing (1). Does not mention code or comments (1). Asks for the reason too (1). Fits in three sentences (1). Whoever wrote "lane 4 opens at 5 pm, right?" loses two points: the question already pushes the answer, and many people say "right" to be kind.
:::

# agora
## Exercises
Try to answer before you open the solution.

::: exercicio How many lines appear?
```python
# print("Lane 1")
print("Lane 2")  # print("Lane 3")
print("# Lane 4")
```

::: solucao
Two. The whole first line is a comment. In the second, what comes after the `#` disappears. In the third, the hash is inside the quotation marks and is text.

```python rodar
# print("Lane 1")
print("Lane 2")  # print("Lane 3")
print("# Lane 4")
```
:::
:::

::: exercicio Stay, change or go?
Decide what happens to each note and give the reason.

1. `# shows the address` above `print("40 Flower Street")`
2. `# The number changed in May. 38 is the house next door.` above the same line
3. `# do not touch!!!` above the same line

::: solucao
The first **goes**: it repeats the line. The second **stays**: it explains a number that someone might "correct" to 38. The third **changes**: it warns of a danger and does not say which. Its author needs to finish it: do not touch why, and who may?
:::
:::

::: exercicio Which ages first?
Two notes for the line `print("Workshop: 12 places")`. The first says `# There are 12 places.` The second says `# Each table seats 4, and there are 3 tables.` Next week another table arrives, and someone changes 12 to 16. What happens to each note?

::: solucao
Both become wrong if nobody rereads them. The first merely contradicts the line. The second does more: it shows **where the 12 came from**, and whoever changes the number sees that the 3 has to become a 4. A reason ages too. It helps more when the time comes to change, because it says what to check.
:::
:::

::: exercicio Find the bracket
Why does this line fail, if there is a `(` and a `)`?

`print("Room 2"  # up the stairs)`

::: solucao
The `)` is after the hash, inside the comment. For Python the line ends at `"Room 2"` with the bracket open. The right version is `print("Room 2")  # up the stairs`.
:::
:::

::: exercicio The defect sum
In an imaginary set, 60 out of 100 changes with an old comment led to a defect, and so did 50 out of 100 normal changes. Work out the difference in points and the odds ratio. Which of the two would you take into a conversation?

::: solucao
The difference is 10 points: 60% against 50%. The odds are $60/40 = 1.5$ and $50/50 = 1$, and the ratio is 1.5. Someone who hears "1.5 times" may imagine 75%, which is 50% times 1.5, and would be wrong. Take the two percentages: they need no explanation. The odds ratio is useful for comparing studies, and whoever uses it has to say what it is.
:::
:::

## The blank note, for you to copy
Choose one reason per note, and delete the lines you do not use.

```python
# Reason: ______ (the rule, person or fact that forces this)
# Holds while: ______
# If it changes, tell: ______
```

Filled in, for the pool:

```python
# Reason: the floor by lane 4 is washed until 5.45 pm.
# Holds while: the cleaning is done in the afternoon.
# If it changes, tell: Juarez, at the front desk.
```

## Your week, in minutes
| Day | What to do | Minutes |
|---|---|---|
| Monday | read a program you wrote last month and mark each comment: stay, change or go | 15 |
| Tuesday | write down one reason that exists only in your head today | 5 |
| Wednesday | ask someone outside computing for the reason behind a number in the program | 10 |
| Thursday | swap files with a colleague and look for a note that contradicts its line | 15 |
| Friday | tell your mentor what you found, without settling alone what was a doubt | 10 |

That makes 55 minutes. Wednesday's is the strangest and the one that teaches most.

## A study that fits in one term
**Question.** Does a comment giving the reason prevent more wrong changes than a comment that repeats the line?

**Method.** Sixty people, with consent, in three groups chosen by a draw. All of them get the same timetable program and a sensible request that runs into a hidden rule, such as bringing the lane forward. One group sees the reason, another sees the note that repeats, and the third sees no comment.

**Data.** How many people make the change, how many ask first, and how long they take.

**Threat.** In a test, everyone suspects a trap. Mix the request with four others that hide nothing.

# lembrar
## What is firm and what is not
**Firm.** Python ignores the comment, with the exception of the `coding:` line [@pylex]. So nothing in the program gives a warning when it becomes false. Code and comment do drift apart in real projects [@wen2019].

**Measured, within limits.** In small tasks, comments barely changed how much people got right or how long they took [@nielebock2018]. An out-of-date comment appears together with slightly more defects, with no proof that it causes them [@radmanesh2024].

**Advice from experience.** Write the why, and not the what. Python's guide and many teams recommend it. In this search we did not find an experiment that compares the two kinds directly with beginners. It is the study suggested above.

**How far we read.** Of the 10 works in this lesson, three were read only as abstracts: Wen, Wang and Luz Junior. The lesson states only what those abstracts say.

::: aberto Can the computer check the reason?
A dissertation defended in Londrina, Brazil, in 2013 proposed writing business rules as marks inside the code, which a tool turns into documents for people who do not program [@luz2013]. The idea brings Juarez closer to the program. It does not solve the ageing: the mark can be left behind too. **How to investigate:** put the rule into a form that the program tests, and compare it with the ordinary note. **Data:** how many expired rules are discovered, and in how many days. **Threat:** a testable rule takes more work to write, and people may write fewer rules.
:::

## One step up
**On the junior step**, you will change lines that other people commented. The new gesture is to reread the note above **every time** you touch the line below it, and to say so when you hand the work over. The history of what changed, with date and name, goes somewhere else, and the lesson [aula:comentarioatual] shows where.

**Whoever runs** the pool heard on Monday that an intern had got a time wrong. The short reading is "not enough attention". The long reading is that the most important rule about lane 4 was not written anywhere the office would read it, and that the person who knew it had not been told there was a program. Telling Davi off costs a minute. Bringing Juarez into the conversation each time the timetable changes costs ten, and works.
