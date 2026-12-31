# ideia
## The message is a clue, not a verdict
You already know how to find three things in an error message: the type, the line and the cause. This longer part deals with what comes next. What do you do when the message points to one place and the fault is in another? And what do you do with the urge to close the red window?

In one sentence: the message tells you exactly **where Python stopped** and **why it could not go on**. It does not know what you meant to write. That part is yours.

::: definicao Error and error message
The **error** is the gap between what the program does and what you wanted. The **error message** is the report Python writes when it cannot read or run a line. An error can come without a message: the program runs to the end and shows the wrong thing.
:::

Hold on to the second half of that definition. It will turn up in this lesson's story, on a big screen, in front of two sets of supporters.

## Python has two moments for complaining
When you run a file, two things happen, in this order.

1. Python reads the **whole** file and checks that the sentences are well formed. If it finds a malformed one, it stops here and no line runs. This family of errors is called `SyntaxError`. Syntax is the set of rules for building sentences.
2. Once the file is approved, Python runs the lines, one by one. A problem at this moment is called an **exception** [@pytutorial, section 8.2]. The lines above have already happened. The ones below are not going to.

```svg alt="The file goes through a check. If badly written, a SyntaxError comes out and nothing runs. If well written, Python runs line by line, and may stop at an exception or reach the end" legenda="Follow the middle downwards. Each branch is a place where the program can stop. Reaching the end still calls for a look at the screen."
<svg viewBox="0 0 400 432" font-family="system-ui"><rect width="400" height="432" fill="#0f1419"/><rect x="60" y="14" width="280" height="46" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(72 25) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="108" y="43" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Your file</text><path d="M200 60L200 79" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 88L194 77L206 77z" fill="#b9c5d2"/><rect x="60" y="92" width="280" height="62" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(72 110) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /></g><text x="108" y="118" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Checks all of it</text><text x="108" y="140" font-size="15" text-anchor="start" fill="#b9c5d2">before running</text><path d="M200 154L200 243" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M200 252L194 241L206 241z" fill="#34d399"/><text x="212" y="186" font-size="15" text-anchor="start" fill="#34d399">well written</text><path d="M90 154L90 187" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M90 196L84 185L96 185z" fill="#fb8b8b"/><rect x="14" y="200" width="160" height="44" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(22 210) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="52" y="227" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">SyntaxError</text><rect x="60" y="256" width="280" height="62" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(72 274) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7l5 5l-5 5" /><path d="M12 19l7 0" /></g><text x="108" y="282" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Runs line by line</text><text x="108" y="304" font-size="15" text-anchor="start" fill="#b9c5d2">from top to bottom</text><path d="M120 318L120 343" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M120 352L114 341L126 341z" fill="#facc15"/><path d="M290 318L290 343" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M290 352L284 341L296 341z" fill="#34d399"/><rect x="14" y="356" width="196" height="62" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(22 374) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="52" y="382" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Exception</text><text x="52" y="404" font-size="15" text-anchor="start" fill="#b9c5d2">lines above are out</text><rect x="226" y="356" width="160" height="62" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(234 374) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="264" y="382" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">The end</text><text x="264" y="404" font-size="15" text-anchor="start" fill="#b9c5d2">check the screen</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="1.8s" begin="-0s" repeatCount="indefinite" path="M200 60L200 88"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.4s" begin="-0s" repeatCount="indefinite" path="M200 154L200 252"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="1.8s" begin="-0s" repeatCount="indefinite" path="M290 318L290 352"/></circle></svg>
```

There is a quick sign of which moment you are in. If the message starts with the word `Traceback`, the program did start running. A traceback is a trail back: the list of places Python was in when it stopped.

**In one sentence:** without `Traceback`, repair the writing; with `Traceback`, also ask what had already happened before the stop.

## The difficulty is old, and research has a name for it
In 2019, Brett Becker and colleagues gathered more than three hundred works on error messages, spanning over fifty years. Their general conclusion is that the messages cause real difficulty, above all for beginners [@becker2019]. If you read a message and do not understand it, that says nothing about your ability. It says you have met a technical text, written by people who already knew the subject.

# imagine
## The note is right about the place and hides who wrote it
The seamstress's note gets two things right: it is not a telling-off, and it says where to look. It misleads in two others.

- The seamstress **saw** the trousers and knows how trousers should be. Python knows only the rules of the language. It does not know that the match kicks off at 9, or that a team is missing from the list.
- The note speaks of the fault. The message speaks of the point where the reading **got stuck**. Often it is the same place. Sometimes it is not.

A better comparison for that second case is someone reading aloud from a recipe with a missing page. They stop at the top of the next page and say "this makes no sense here". They point at the right sentence for their stumble. The missing page comes before it.

# preveja
## Many people do not even read it, and there is a reason
Tobias Kohn taught Python for years in Swiss schools. At first, many students told him they did not read the error messages because these were in English and their own language was German. He adds that the language is not the whole problem. Even translated, a phrase such as "syntax error" means nothing to someone who has never heard it [@kohn2017, p. 15].

His solution was to change the messages. Yours, for now, is a different one: learn about ten words. They are in a table further down, and they come round again and again.

## Those who do read tend to read too much into the highlight
Guillaume Marceau, Kathi Fisler and Shriram Krishnamurthi studied students who used an environment made for beginners. In it, the problem area was shown in colour. In interviews, some said that at the start they took the colour as an order: "change this bit". Its true meaning was subtler [@marceau2011, p. 3].

They also gave a short quiz on the vocabulary of the messages at three universities, with 163 responses. Only four words were recognised by more than half of the students, all of whom had used that environment for at least a couple of months [@marceau2011, p. 5]. The advice holds for Python's little `^` arrow: it shows **where the reading stopped**. That may be the place to repair. It may not.

## Experienced people read slowly too
Titus Barik and colleagues sat 56 students from undergraduate and graduate software engineering courses in front of a Java program with common faults. A device recorded where their eyes went. Between 13% and 25% of the pauses of the gaze fell on the error messages, which are very short next to the code [@barik2017, p. 1]. Reading the message was as hard as reading the program. In one of the tasks, a single person reached the right repair [@barik2017, p. 6].

So the next time you need to read the same line three times, do not conclude that you are slow. It is what people with years of study do.

# rodar
## Sunday, 8.20 am: Rui changes one word on the scoreboard
*The league, the teams and the people in this story are invented.*

Rui, from the example in the first pass, is 23 and an intern at Barranco League, which runs neighbourhood football for eight teams. Celeste is the league secretary and Rui's mentor. Anselmo looks after the big screen.

The screen's program has four lines. It worked last Sunday. Today the round starts at 9 rather than 10, so Rui opens the file and changes the second line. In his hurry he deletes a bracket. When he runs it, the screen shows this:

```python rodar falha
print("Round 5")
print("Kick-off at 9"
print("Pitch 1: Alliance v Newtown")
print("Pitch 2: Highland v Union")
```

The message is perfect: type, cause and place. Rui sees red, feels his stomach tighten and closes the window. He has not read it.

## 8.25 am: the repair in the wrong place
He remembers the word "line" and a bracket. A bracket is missing, so he adds one. He adds it at the end of line 3, though, which is the one he happens to be looking at.

```python rodar falha
print("Round 5")
print("Kick-off at 9"
print("Pitch 1: Alliance v Newtown"))
print("Pitch 2: Highland v Union")
```

The message has changed. Now it asks whether you forgot a comma. Read the code the way Python does. The bracket opened on line 2 is still open. Inside it there is a text and, right after it, another `print`. Two neighbours inside brackets usually have a comma between them. The guess is reasonable for someone who knows only the rules, and terrible for someone who knows the fixture list.

## 8.35 am: the error goes, and the problem stays
Rui obeys and adds the comma. The message vanishes. He breathes out and sends it to the big screen.

```python rodar
print("Round 5")
print("Kick-off at 9", print("Pitch 1: Alliance v Newtown"))
print("Pitch 2: Highland v Union")
```

Compare that with what he wanted. Pitch 1 has jumped ahead of the kick-off time, and the time has gained a strange word, `None`. It is Python's word for "no value", and the lesson [aula:print] shows where it comes from when one `print` sits inside another.

The program gave no error at all. It is wrong all the same.

```svg alt="Sunday's timeline: 8.20 a bracket is missing, 8.25 a bracket in the wrong place, 8.35 the message goes and the screen is wrong, 9.05 the big screen says None, 9.15 Celeste asks and the repair takes three minutes" legenda="Follow the hours down. The error grew dearer at each stop, and the message that would have settled it was at the first."
<svg viewBox="0 0 400 374" font-family="system-ui"><rect width="400" height="374" fill="#0f1419"/><path d="M76 40V330" stroke="#b9c5d2" stroke-width="3"/><text x="60" y="55" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">8.20</text><circle cx="76" cy="49" r="7" fill="#fb8b8b"/><rect x="94" y="22" width="294" height="56" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(104 38) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="138" y="45" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">A bracket is missing</text><text x="138" y="67" font-size="15" text-anchor="start" fill="#b9c5d2">closes the window unread</text><rect class="move" x="94" y="22" width="294" height="56" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.1;0.2;1" values="0;1;0;0"/></rect><text x="60" y="125" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">8.25</text><circle cx="76" cy="119" r="7" fill="#fb8b8b"/><rect x="94" y="92" width="294" height="56" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(104 108) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="138" y="115" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Bracket in the wrong place</text><text x="138" y="137" font-size="15" text-anchor="start" fill="#b9c5d2">the message changes</text><rect class="move" x="94" y="92" width="294" height="56" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.2;0.3;0.4;1" values="0;0;1;0;0"/></rect><text x="60" y="195" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">8.35</text><circle cx="76" cy="189" r="7" fill="#facc15"/><rect x="94" y="162" width="294" height="56" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(104 178) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="138" y="185" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Comma: the message goes</text><text x="138" y="207" font-size="15" text-anchor="start" fill="#b9c5d2">the screen is wrong</text><rect class="move" x="94" y="162" width="294" height="56" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.4;0.5;0.6;1" values="0;0;1;0;0"/></rect><text x="60" y="265" font-size="16" text-anchor="end" fill="#f472b6" font-weight="700">9.05</text><circle cx="76" cy="259" r="7" fill="#f472b6"/><rect x="94" y="232" width="294" height="56" rx="9" fill="#3a1f31" stroke="#f472b6" stroke-width="2"/><g transform="translate(104 248) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="138" y="255" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">The big screen says None</text><text x="138" y="277" font-size="15" text-anchor="start" fill="#b9c5d2">the team goes for coffee</text><rect class="move" x="94" y="232" width="294" height="56" rx="9" fill="none" stroke="#f472b6" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.6;0.7;0.8;1" values="0;0;1;0;0"/></rect><text x="60" y="335" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">9.15</text><circle cx="76" cy="329" r="7" fill="#34d399"/><rect x="94" y="302" width="294" height="56" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(104 318) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /></g><text x="138" y="325" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Celeste asks</text><text x="138" y="347" font-size="15" text-anchor="start" fill="#b9c5d2">repaired in 3 minutes</text><rect class="move" x="94" y="302" width="294" height="56" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.8;0.9;1" values="0;0;1;0"/></rect></svg>
```

## 9.05 am: "Who is None?"
The Alliance coach reads the screen, takes it to mean that the kick-off has been cancelled and leads the team off for coffee. The match on Pitch 1 starts twenty minutes late. Someone in the stand asks whether None is the new referee, and people laugh.

Anselmo asks what happened. "The computer had an error," says Rui. Celeste arrives soon after, with no hurry in her voice, and asks one question:

**"What did the first message say?"**

Rui does not know. He closed it. And while he looks for an answer, he realises that what he told Anselmo is not true. The computer spoke up at 8.20. The one who did not listen was him.

"I changed it three times without reading," he says. "The first message has gone, and I didn't keep it."

Celeste fetches the previous Sunday's printout, which has the program that worked. The two of them compare it line by line, undo the comma and the misplaced bracket, and put the missing bracket on line 2. It takes three minutes. The error was worth three minutes at 8.20 as well.

## What changed in the way Rui works
On Monday he wrote down what he would do differently. The sheet is stuck beside his monitor:

1. **Copy the message before touching the code.** All of it, word for word.
2. **Say it aloud: type, line, cause.** In my own words.
3. **Change one thing, and run.**
4. **When the message goes, check the screen** against what I wanted to see.

Step 4 was born on the big screen. A vanished message means that Python managed to read and run the program. Whether that is what you wanted to show, only you can say.

Notice what grew in him. Rui did not learn much more Python that Sunday. He became more **autonomous**: next time he will settle the three-minute errors alone, and bring Celeste the exact text when he meets a thirty-minute one.

# linhas
## A whole message, from the bottom up
The first pass showed a shortened copy. Here is a real one, of the type that appears at the second moment.

```python rodar falha
print("Round 5")
prnt("Pitch 1")
print("Pitch 2")
```

```svg alt="An error message with four marks: 1 on the last line, with the type and cause; 2 on the line number; 3 on the underlined piece; 4 on what had already come out" legenda="The numbers give the reading order, which is not the order on the screen: start at the bottom and climb."
<svg viewBox="0 0 400 340" font-family="system-ui"><rect width="400" height="340" fill="#0f1419"/><rect x="12" y="14" width="376" height="176" rx="9" fill="#17202c" stroke="#33445a" stroke-width="2"/><text font-family="monospace" xml:space="preserve" x="24" y="40" font-size="15" text-anchor="start" fill="#b9c5d2">Round 5</text><text font-family="monospace" xml:space="preserve" x="24" y="66" font-size="15" text-anchor="start" fill="#b9c5d2">Traceback ...</text><text font-family="monospace" xml:space="preserve" x="24" y="92" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">  File ..., line 2</text><text font-family="monospace" xml:space="preserve" x="24" y="118" font-size="15" text-anchor="start" fill="#6aaeff">    prnt("Pitch 1")</text><text font-family="monospace" xml:space="preserve" x="24" y="134" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">    ^^^^</text><text font-family="monospace" xml:space="preserve" x="24" y="170" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">NameError: name 'prnt' ...</text><circle cx="368" cy="164" r="13" fill="#fb8b8b"/><text x="368" y="170" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">1</text><circle cx="28" cy="218" r="12" fill="#fb8b8b"/><text x="28" y="224" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">1</text><text x="50" y="224" font-size="15" text-anchor="start" fill="#e6edf3">the type and the cause</text><rect class="move" x="12" y="202" width="376" height="31" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.125;0.25;1" values="0;1;0;0"/></rect><circle cx="368" cy="86" r="13" fill="#34d399"/><text x="368" y="92" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">2</text><circle cx="28" cy="250" r="12" fill="#34d399"/><text x="28" y="256" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">2</text><text x="50" y="256" font-size="15" text-anchor="start" fill="#e6edf3">the line number</text><rect class="move" x="12" y="234" width="376" height="31" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.25;0.375;0.5;1" values="0;0;1;0;0"/></rect><circle cx="368" cy="118" r="13" fill="#6aaeff"/><text x="368" y="124" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">3</text><circle cx="28" cy="282" r="12" fill="#6aaeff"/><text x="28" y="288" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">3</text><text x="50" y="288" font-size="15" text-anchor="start" fill="#e6edf3">the piece that failed</text><rect class="move" x="12" y="266" width="376" height="31" rx="9" fill="none" stroke="#6aaeff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.5;0.625;0.75;1" values="0;0;1;0;0"/></rect><circle cx="368" cy="34" r="13" fill="#b9c5d2"/><text x="368" y="40" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">4</text><circle cx="28" cy="314" r="12" fill="#b9c5d2"/><text x="28" y="320" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">4</text><text x="50" y="320" font-size="15" text-anchor="start" fill="#e6edf3">what had already come out</text><rect class="move" x="12" y="298" width="376" height="31" rx="9" fill="none" stroke="#b9c5d2" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.75;0.875;1" values="0;0;1;0"/></rect></svg>
```

Read in this order:

1. **The last line.** Before the colon, the type. After it, the cause. If there is a question at the end, it is a guess.
2. **The line number.** It comes after the word `line`. The file name comes before it, and helps you check that you are looking at the right file.
3. **The snippet and the marks beneath it.** Since version 3.11, Python has kept a record of the column where each piece starts and ends, so that it can underline the part of the line that failed rather than the whole line [@pep657].
4. **What appeared on the screen before.** `Round 5` came out. `Pitch 2` did not.

The official tutorial sums up the first rule: the last line says what happened, and the part above shows the context [@pytutorial, section 8.2].

## Ten messages that cover almost all of your first month
Every row was run on Python 3.13. You have not met some of these subjects yet. Use the table as you would a phrase book.

| The message says | In plain words | Look first at |
|---|---|---|
| `'(' was never closed` | a bracket opened and never closed | the end of the line it names |
| `unmatched ')'` | a bracket closes without one having opened | extra brackets at the end |
| `unterminated string literal` | a text opened its quotes and never closed them | the closing quotation mark |
| `invalid character '“'` | there is a sign that does not belong in code | curly quotes, pasted from a word processor |
| `invalid syntax` | the sentence breaks the rules | what sits right before the arrow |
| `Missing parentheses in call to 'print'` | the `print` has no brackets | an old example, from Python 2 |
| `unexpected indent` | there are extra spaces at the start of the line | the left margin |
| `name 'x' is not defined` | the name does not exist | a wrong letter, a capital, missing quotes |
| `can only concatenate str (not "int") to str` | you tried to join text to a number with `+` | the type on each side |
| `division by zero` | something was divided by zero | the bottom number of the division |

The full list of types is in the documentation [@pyexcecoes]. Nobody learns it by heart. People who have done this for years look things up too.

## Finding a missing bracket is counting
How does Python know on which line the bracket was left open? It keeps notes. At each `(`, it writes down where it was. At each `)`, it crosses out the latest note. If the file ends and a note is left over, there is the bracket without a partner.

The program below is a small version of that. It uses features you have not seen yet. Read only the output: the number of the line where an open bracket was left over.

```python rodar
def find_open(lines):
    opened = []
    for number, line in enumerate(lines, 1):
        for sign in line:
            if sign == "(":
                opened.append(number)
            elif sign == ")" and opened:
                opened.pop()
    return opened


program = [
    'print("Round 5")',
    'print("Kick-off at 9"',
    'print("Pitch 1")',
]
print(find_open(program))
```

You can do the same sum with a pencil: a stroke for each `(`, a cut through the stroke for each `)`. The real program is more careful. It skips brackets that sit inside quotation marks, and this one does not. One of the exercises shows where it goes wrong.

## Python has no way of knowing what you meant
This part climbs a little. It explains why no message, however good, can replace your own reading.

Look at the line `print((2 + 3 * 4)`. A bracket is missing. Where does it go?

::: teorema The broken text does not determine the repair
There are texts with a writing error for which more than one single-character repair exists, and the repairs do different things.
:::
::: demonstracao
One example proves that they exist. In `print((2 + 3 * 4)`, add a `)` right after the 3: you get `print((2 + 3) * 4)`. The sum is done first, and the result is $5 \times 4 = 20$. Now add the `)` at the end instead: you get `print((2 + 3 * 4))`. The multiplication is done first, and the result is $2 + 12 = 14$.

Both programs are well written, and each differs from the broken text by one character. Someone holding only the broken text has no information that separates one from the other. So no program that looks at the text alone can be right every time. $\blacksquare$
:::

```svg alt="The sum with a missing bracket splits into two repairs: closing after the 3 gives 20, closing at the end gives 14" legenda="Follow each side to its result. Both repairs use one character, and only you know which sum you wanted."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><rect x="70" y="14" width="260" height="46" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(80 25) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text font-family="monospace" xml:space="preserve" x="214" y="44" font-size="19" text-anchor="middle" fill="#e6edf3" font-weight="700">(2 + 3 * 4</text><path d="M100 60L100 103" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M100 112L94 101L106 101z" fill="#6aaeff"/><path d="M300 60L300 103" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M300 112L294 101L306 101z" fill="#c084fc"/><text x="112" y="92" font-size="15" text-anchor="start" fill="#6aaeff">after the 3</text><text x="290" y="92" font-size="15" text-anchor="end" fill="#c084fc">at the end</text><rect x="14" y="116" width="176" height="46" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text font-family="monospace" xml:space="preserve" x="102" y="146" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">(2 + 3) * 4</text><rect x="210" y="116" width="176" height="46" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text font-family="monospace" xml:space="preserve" x="298" y="146" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">(2 + 3 * 4)</text><path d="M102 162L102 181" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M102 190L96 179L108 179z" fill="#6aaeff"/><path d="M298 162L298 181" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M298 190L292 179L304 179z" fill="#c084fc"/><text x="102" y="226" font-size="32" text-anchor="middle" fill="#6aaeff" font-weight="700">20</text><text x="298" y="226" font-size="32" text-anchor="middle" fill="#c084fc" font-weight="700">14</text><text x="200" y="262" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">the broken text is the same</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M100 60L100 112"/></circle><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M300 60L300 112"/></circle><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="1.6s" begin="-0s" repeatCount="indefinite" path="M102 162L102 190"/></circle><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="1.6s" begin="-0s" repeatCount="indefinite" path="M298 162L298 190"/></circle></svg>
```

Marceau and colleagues reached similar advice by watching people: messages in a beginners' environment **should not propose the repair**, because beginners treat the computer as an oracle and follow the suggestion even when it leads to the wrong place [@marceau2011, p. 9]. The students they interviewed asked for the opposite. Today's Python has chosen a middle way: it offers its guess as a question. The question is yours to answer.

# quebre
## Four ways a correct message can lead to the wrong place
**Where it stopped is not where to repair.** The official tutorial warns of this in its very first example: the arrow marks where the error was detected, and that is not always the place to fix [@pytutorial, section 8.1]. If the line it names looks fine, look at the one above.

**The guess solves another problem.** That was the case with Rui's comma. Here is a shorter one. He wanted to write the name of the pitch and forgot the quotation marks:

```python rodar falha
print(Pitch 2)
```

The suggestion is a comma. The repair is a pair of quotation marks. If you add the comma, the error changes to "name is not defined", and you have moved sideways.

**The right hint, taken another way.** Kohn describes someone who was told, in his environment, that brackets were missing after a function's name. They put the brackets around the name [@kohn2017, p. 108]. The hint was right, and that reading of it was possible too. When a hint does not work, reread the hint before you blame the code.

**The error that waits its turn.** A misspelt name is noticed only when its line is run. If that line sits in a part that rarely runs, the fault stays there, quietly [@kohn2017, p. 71]. One run without an error proves that **that path** worked.

## Does a better explanation help? It depends on what you measure
If the messages are hard, the natural way out is to rewrite them. Many have tried, and the results do not agree.

| Study | Who | What they compared | What they found |
|---|---|---|---|
| Zhou and colleagues, China [@zhou2021] | 68 pupils in year 7, in two classes | the ordinary message and an improved one, in Python | no difference: 45.5% and 47.3% of errors improved at the next attempt |
| Charles and Gwilliam, United Kingdom [@charles2023] | first-year physics students; 46 and 21 replies to two surveys | feelings before and after a tool that puts the message into plain English | less frustration and anxiety, by the students' own account |
| Araujo and colleagues, Brazil [@araujo2024] | one introductory Python course | the use of improved messages, tests and chat | people liked them, and 54% of the messages did not help to solve the problem |

```svg alt="Two nearly equal bars: 45.5% with the ordinary message and 47.3% with the improved one" legenda="Compare the length of the bars. They stand for 35 and 33 pupils in the study by Zhou, Wang and Qian, and chance could explain the difference."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#b9c5d2">Errors repaired at the next attempt</text><g transform="translate(14 48) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7l5 5l-5 5" /><path d="M12 19l7 0" /></g><text x="46" y="66" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Ordinary message</text><rect x="14" y="80" width="330" height="26" rx="5" fill="#1c2530"/><rect class="move" x="14" y="80" width="150" height="26" rx="5" fill="#6aaeff"><animate attributeName="width" dur="6s" repeatCount="indefinite" keyTimes="0;.02;.35;1" values="150;0;150;150"/></rect><text x="174.15" y="99" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">45.5%</text><g transform="translate(14 132) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="46" y="150" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Improved message</text><rect x="14" y="164" width="330" height="26" rx="5" fill="#1c2530"/><rect class="move" x="14" y="164" width="156" height="26" rx="5" fill="#facc15"><animate attributeName="width" dur="6s" repeatCount="indefinite" keyTimes="0;.02;.35;1" values="156;0;156;156"/></rect><text x="180.08999999999997" y="183" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">47.3%</text><text x="14" y="226" font-size="15" text-anchor="start" fill="#b9c5d2">0</text><text x="344" y="226" font-size="15" text-anchor="end" fill="#b9c5d2">100%</text><text x="14" y="256" font-size="15" text-anchor="start" fill="#34d399">nearly equal: the reading is still yours</text></svg>
```

All three may be right. Zhou measures **repair**. Charles and Gwilliam measure **feeling**, without a comparison group, and warn that the class was also learning as the course went on. Araujo shows the two apart within one course. A kind message can keep you trying, which is worth a great deal, and still not tell you where to change the code.

There is one more possible reason, and it has to do with reading. At the Federal University of Amazonas, a group set out to check whether the extended messages of an automatic marker were being **seen**. They found differences in reading time between the groups [@oliveira2020]. The best explanation in the world does not help if the window has been closed.

## Asking artificial intelligence: the answer pleases more than it repairs
It is now common to copy the message and paste it into an assistant. Eddie Antonio Santos and Brett Becker measured this with 106 students on an introductory course, who repaired six programs in C. For each one, a draw decided whether the person saw the original message, an explanation written by a human or one written by GPT-4 [@santos2024].

The machine's explanation beat the original message on **one** of the six tasks. The human one did best. People preferred reading GPT-4 to reading the original message, and it always carried the right repair. Even so, they did not repair faster [@santos2024, p. 6].

::: limite What that study does not say
It was one class, at one European university, with faults prepared for the study. Whoever wrote the human explanations also prepared the faults, which gave them an advantage. And the model was that of 2024. The result does not prove that assistants get in the way. It shows that "I liked the explanation" and "I solved it" are different measures.
:::

If you are learning to read messages, use this order:

1. **Read it and write down your own hypothesis** before pasting. One line: "I think a bracket is missing on line 2".
2. **Ask for the translation, and not the repair.** "Explain this message in plain words, piece by piece. Do not correct the code."
3. **Compare** it with your hypothesis. If they match, do the repair yourself. If they differ, find out which one fits the line it names.
4. **Do not hand the machine** the ten messages in the table. Those are the ones you need to recognise at a glance, even with no internet, at 8.20 on a Sunday morning.

And watch what goes along with it. The message usually carries the path of the file, with the name of a person or a client. Delete that before you paste.

## "There was an error" is a bad message too
Go back to 9.05. Anselmo asked what had happened and was told "the computer had an error". Do to that sentence what you do to Python's: look for a type, a place and a cause. There are none.

The sentence protected Rui for two minutes. The price fell on Anselmo, who did not know whether to switch the screen off, and on the coach, who had nobody to ask. At 8.35 Rui had at least two honest ways out:

| Way out | What it gains | What it costs |
|---|---|---|
| Go back to last Sunday's sheet and put the new time on a handwritten sign | the right information on show by 8.40 | the screen keeps the old time, and everyone sees that something failed |
| Call Celeste, with the message copied | a repair in three minutes | Celeste stops checking the team sheets, and he shows that he could not do it |

Neither is free. The one he chose, repairing in silence until the message went away, looked the cheapest because the bill was sent to other people.

Celeste has a share in it too. Nobody but Rui had ever looked at the program before it went up on the big screen. On Monday she suggested that the two of them look at it together at 8.40, every Sunday, for two minutes.

```svg alt="A note in five parts: the exact text of the message, the place, what I understood, what I have tried and the hurry" legenda="Copy the five headings and swap the example. Whoever receives it can answer without asking anything."
<svg viewBox="0 0 400 342" font-family="system-ui"><rect width="400" height="342" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#b9c5d2">What Rui could have sent at 8.21</text><rect x="14" y="42" width="372" height="50" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(24 55) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="58" y="63" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">The exact text</text><text x="58" y="83" font-size="15" text-anchor="start" fill="#e6edf3">'(' was never closed</text><rect class="move" x="14" y="42" width="372" height="50" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.1;0.2;1" values="0;1;0;0"/></rect><rect x="14" y="100" width="372" height="50" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(24 113) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 12a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M7 12a5 5 0 1 0 10 0a5 5 0 1 0 -10 0" /><path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0" /></g><text x="58" y="121" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">The place</text><text x="58" y="141" font-size="15" text-anchor="start" fill="#e6edf3">scoreboard.py, line 2</text><rect class="move" x="14" y="100" width="372" height="50" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.2;0.3;0.4;1" values="0;0;1;0;0"/></rect><rect x="14" y="158" width="372" height="50" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(24 171) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="58" y="179" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">What I understood</text><text x="58" y="199" font-size="15" text-anchor="start" fill="#e6edf3">a bracket opened and never closed</text><rect class="move" x="14" y="158" width="372" height="50" rx="9" fill="none" stroke="#6aaeff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.4;0.5;0.6;1" values="0;0;1;0;0"/></rect><rect x="14" y="216" width="372" height="50" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(24 229) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /></g><text x="58" y="237" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">What I have tried</text><text x="58" y="257" font-size="15" text-anchor="start" fill="#e6edf3">nothing yet; I may have deleted one</text><rect class="move" x="14" y="216" width="372" height="50" rx="9" fill="none" stroke="#c084fc" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.6;0.7;0.8;1" values="0;0;1;0;0"/></rect><rect x="14" y="274" width="372" height="50" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(24 287) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="58" y="295" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">The hurry</text><text x="58" y="315" font-size="15" text-anchor="start" fill="#e6edf3">the big screen goes on at 8.40</text><rect class="move" x="14" y="274" width="372" height="50" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.8;0.9;1" values="0;0;1;0"/></rect></svg>
```

## Searching for the message without getting lost
Sooner or later you will search for a message. The trick is to separate what belongs to **everyone** from what is **only yours**.

Look at `NameError: name 'prnt' is not defined`. The words `NameError`, `name` and `is not defined` are the same on any computer. `prnt` is yours, and nobody else on the planet has your misplaced letter. Search for the common part, with the word `Python` in front, and leave out your name, the path of the file and the line number.

On the page you open, check three things before you copy any line:

- **The version.** If the example has `print` without brackets, it is from Python 2, and the rest may be out of date too.
- **The cause.** Did the person asking have the same problem, or only the same message? An undefined name can come from a misplaced letter, forgotten quotation marks or a line out of order.
- **The reason for the repair.** An answer that says only "put this" leaves you where Rui was with the comma. Look for the one that says why.

Start with the official documentation. It is drier, and it speaks for the language you are using.

## The conversation Celeste had, and the one she nearly had
Celeste could have repaired the program in a minute, in silence. The match would have started sooner. Rui would have learnt that Celeste repairs things.

She chose to ask questions, and their order works for any error. If you are helping a colleague, use the same one:

1. "What did you want to see on the screen?"
2. "What appeared? Read it to me, aloud."
3. "Which line does it name? What is on that line?"
4. "What have you changed since it last worked?"
5. "What do you think it is?"

The second question settles a good share of cases on its own. Reading aloud forces you through every word, including the ones the fright skipped.

The price of her choice was real: five questions use up more minutes than one repair, and a team was waiting. When the kitchen is on fire, you put the fire out first. Celeste had Anselmo write the right time on a sign, and only then sat down with Rui. The questions fitted in **after** the urgency was out of the way.

What Celeste does is make room for the reading. What she does not do is read in his place. And the part only Rui can do is to arrive with the text saved.

# agora
## Exercises
Try to answer before you open the solution.

::: exercicio Before or during?
One message starts with `Traceback` and ends with `NameError`. Another has no `Traceback` and ends with `SyntaxError`. In which of the two may some line of the program have appeared on the screen?

::: solucao
In the first. `Traceback` comes with errors during the run, and the lines above have already run. With `SyntaxError`, the file was turned down while being read, and nothing ran.
:::
:::

::: exercicio Translate and repair
What does this program's message say, in plain words? What is the repair?

```python
print("Championship final"))
```

::: solucao
```python rodar falha
print("Championship final"))
```

There is a `)` that closes although nothing was opened for it. The repair is to delete the last one. The arrow points at exactly the character left over.
:::
:::

::: exercicio Is the guess any use?
The message suggests a comma. Accept or refuse the guess, and say why.

```python
print(Good luck)
```

::: solucao
Refuse it. The person wanted to show a phrase, and a phrase needs quotation marks: `print("Good luck")`. With the comma, Python would look for two names, `Good` and `luck`, and stop at the first. To decide, ask: "what did I want to see on the screen?".
:::
:::

::: exercicio The message has gone. Finished?
Rui changes a line, runs the program, and no error appears. Name two things he still has to check.

::: solucao
Whether the screen shows what he wanted, in the order he wanted. And whether the lines he did **not** touch are still right. On the Sunday of the story, the first check would have shown the `None` before it reached the big screen.
:::
:::

::: exercicio Where our counter goes wrong
The program `find_open` counts brackets. Write one **correct** line of Python for which it would report a bracket without a partner.

::: solucao
One with a lone bracket inside the quotation marks, such as `print("We lost :(")`. Inside the quotes, `(` is text. The counter does not know that.

```python rodar
line = 'print("We lost :(")'
print(line.count("("), line.count(")"))
```

Two open and one closes, and the program works. That is why Python separates the texts first and checks the pairs only afterwards.
:::
:::

::: exercicio Write the request for help
A library's program shows the message below. You have already checked the bracket on line 4, and it is there. Write the message to your mentor, in no more than five lines.

`File "notice.py", line 4` and, below it, `SyntaxError: unterminated string literal (detected at line 4)`
:::
::: solucao
One version: "Hi, Lúcia. `notice.py` stops before it starts, with `SyntaxError: unterminated string literal`, on line 4. I take it that a text opened its quotes and never closed them. I checked the bracket, and it is fine. The line has an apostrophe, in `don't`, and I suspect that. Is that it? I can wait until 3 pm; the notice goes out tomorrow."

**Marking, from 0 to 5.** Gives the exact text of the message (1). Names the line (1). Says in plain words what you understood (1). Says what you have tried and what your hypothesis is (1). Says how urgent it is (1). "I got a syntax error, can you look?" scores zero: Lúcia would have to ask for everything again.
:::

## Your week, in minutes
| Day | What to do | Minutes |
|---|---|---|
| Monday | copy the table of ten messages by hand, in your own words | 15 |
| Tuesday | damage a working program on purpose, one character at a time, and note the message each time | 20 |
| Wednesday | at the first error of the day, write your hypothesis before changing anything | 5 |
| Thursday | swap with a colleague: each of you damages one of the other's programs | 20 |
| Friday | reread your notes and mark which messages you now recognise at a glance | 10 |

That makes 70 minutes. Tuesday's are the most useful. When you cause the error yourself, you know the answer, and can give all your attention to the message.

## A study that fits in one term
**Question.** Does writing the hypothesis before changing anything reduce the number of attempts to a repair?

**Method.** Forty people at the start of a course, with consent, split by a draw. Both halves get the same eight programs with one fault each. One half writes a sentence before each change. The other works as it likes.

**Data.** Attempts and minutes to the repair, and how many programs end up showing the right screen. That last number stops a case like Rui's from counting as a success.

**Threat.** Writing takes time, so the minutes may get worse while the attempts improve. Say before you start which of the two measures decides.

# lembrar
## What is firm and what is not
**Firm.** Python checks the writing of the whole file before running it, and the place it points to is not always the place to repair [@pytutorial]. Error messages are hard for beginners, across many languages and decades [@becker2019]. A broken text can have more than one repair, and that is proved above.

**In dispute.** Whether it is worth rewriting the messages. One study finds no effect on repair, one finds an effect on feelings, and in one the human explanation beat the machine's.

**No answer in this search.** We did not find a study with Portuguese speakers that compared Python messages in English and translated, measuring repair weeks later.

**How far we read.** Of the 12 works in this lesson, three were read only as abstracts: Becker, Araujo and Oliveira. The lesson states only what those abstracts say.

::: aberto Should the message suggest the repair?
Marceau and colleagues say no, and the students they listened to say yes [@marceau2011, p. 9]. **How to investigate:** two versions of the same environment, with and without the guess, used by classes chosen by a draw. **Data:** the time to repair and, a month later, performance **without** the guess. **Threat:** those who see the guess repair faster today and may learn less. **What would change the conclusion:** if the guess group matched the other a month later, the fear of the oracle would lose its force.
:::

## One step up
**On the junior step**, the message is rarely this short. It crosses several files, some of them written by other people. The gesture is the same: last line first, then climb to the first line that is **yours**. Whoever arrives there with the habit of copying the exact text already saves somebody an afternoon a month. Later on you will write the messages that someone else reads, and the lesson [aula:excecao] covers what the program does after an error.

**Whoever is in charge** hears "the computer had an error" and should ask what happened the last time someone said "it was me, I changed it without reading". If the answer was a telling-off, the next message will also arrive without a line and without a cause. At Barranco League, two minutes at the screen at 8.40 cost next to nothing. What costs something is for the league secretary to hear "I got it wrong" and carry on with "then let's look at the message".
