# ideia
## When you press Enter, four things go to work
The first pass said that a terminal is always inside a folder. It did not say who is in there. The word "terminal" tends to cover several different parts, and telling them apart helps you know which one to question when something goes wrong.

- **You** type a line of text.
- The **terminal** is the window. It takes key presses and draws letters. It understands nothing of what is written.
- The **shell** is the program that reads the line, works out which command you want and prepares the words that command will receive.
- The **command** is another program, such as `cat` or `find`. It does the work and ends.

```svg alt="Four boxes from top to bottom: you, terminal, shell and command, joined by arrows; a dashed arrow goes back from the command to the terminal with the text of the reply" legenda="Go down the arrows to watch the line become work. The green arrow is the way back: the command writes, and the terminal draws the letters."
<svg viewBox="0 0 400 362" font-family="system-ui"><rect width="400" height="362" fill="#0f1419"/><rect x="20" y="16" width="312" height="58" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(32 33) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="68" y="41" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">You</text><text x="68" y="61" font-size="15" text-anchor="start" fill="#e6edf3">type the line and press Enter</text><path d="M80 74L80 95" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M80 104L74 93L86 93z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2s" begin="-0.0s" repeatCount="indefinite" path="M80 74L80 100"/></circle><text x="94" y="94" font-size="15" text-anchor="start" fill="#b9c5d2">key presses</text><rect x="20" y="104" width="312" height="58" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(32 121) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7l5 5l-5 5" /><path d="M12 19l7 0" /></g><text x="68" y="129" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Terminal</text><text x="68" y="149" font-size="15" text-anchor="start" fill="#e6edf3">the window: takes and draws text</text><path d="M80 162L80 183" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M80 192L74 181L86 181z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-0.5s" repeatCount="indefinite" path="M80 162L80 188"/></circle><text x="94" y="182" font-size="15" text-anchor="start" fill="#b9c5d2">the whole line</text><rect x="20" y="192" width="312" height="58" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(32 209) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="68" y="217" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">Shell</text><text x="68" y="237" font-size="15" text-anchor="start" fill="#e6edf3">reads the line, decides what to call</text><path d="M80 250L80 271" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M80 280L74 269L86 269z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="2s" begin="-1.0s" repeatCount="indefinite" path="M80 250L80 276"/></circle><text x="94" y="270" font-size="15" text-anchor="start" fill="#b9c5d2">a name and finished words</text><rect x="20" y="280" width="312" height="58" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(32 297) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 6a1 1 0 0 1 1 -1h12a1 1 0 0 1 1 1v12a1 1 0 0 1 -1 1h-12a1 1 0 0 1 -1 -1l0 -12" /><path d="M9 9h6v6h-6l0 -6" /><path d="M3 10h2" /><path d="M3 14h2" /><path d="M10 3v2" /><path d="M14 3v2" /><path d="M21 10h-2" /><path d="M21 14h-2" /><path d="M14 21v-2" /><path d="M10 21v-2" /></g><text x="68" y="305" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Command</text><text x="68" y="325" font-size="15" text-anchor="start" fill="#e6edf3">a program that does the work</text><path d="M332 309L362 309L362 133L341 133" fill="none" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M332 133L343 139L343 127z" fill="#34d399"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3.2s" begin="-0s" repeatCount="indefinite" path="M332 309L362 309L362 133L338 133"/></circle><text transform="rotate(90 376 214)" x="376" y="214" font-size="15" text-anchor="middle" fill="#34d399">the text of the reply</text></svg>
```

The paper that introduced Unix dates from 1974. In the version its authors later revised, the shell appears like this: a program that reads what the person types and takes each line as a request to run other programs. When the command has finished, the shell shows a sign to say that it is ready again [@ritchie1974, section VI]. That sign is called the **prompt**. On your computer it may be `$`, `%` or `>`, often with the name of the folder before it. When a book shows `$ ls`, the `$` is the prompt. You type only `ls`.

::: definicao Shell
The program that reads a line of text, replaces certain signs with other text, looks the command up by name and runs it with the words that are left. Bash and zsh are two common shells on Linux and macOS. On Windows, PowerShell plays this part with rules of its own.
:::

If the letters are too small, that is a matter for the terminal. If you see `command not found`, the shell is speaking: it looked for a program with that name and found none. If you see `cat: samba.txt: No such file or directory`, then `cat` was found, ran, and did not find the file. The name before the colon tells you who is complaining.

## A path is a set of directions
You have already built paths in Python, in [aula:caminho]. In the terminal the idea is the same, and now we can state the whole rule. The standard that describes systems of this kind is called **POSIX**. It says that a path beginning with `/` starts at the **root**, the folder that contains all the others. That is an **absolute path**. A path that does not begin with `/` starts at the program's current folder. That is a **relative path** [@posixcaminho, section 4.16].

Two names exist in every folder. One dot, `.`, is the folder itself. Two dots, `..`, are the folder above. At the root, which has nothing above it, `..` may point to the root itself [@posixcaminho, section 4.16]. There is also the tilde, `~`, which the shell replaces with your personal folder.

```svg alt="Tree with the root, the slips folder and, inside it, the may and practice folders; the file test-1.csv is in practice. A green dot leaves the root and a pink one leaves may, and both reach the file" legenda="Both dots reach the same file. The green one always leaves from the root. The pink one leaves from where you are, goes up one folder and down another."
<svg viewBox="0 0 400 420" font-family="system-ui"><rect width="400" height="420" fill="#0f1419"/><rect x="20" y="20" width="70" height="40" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><g transform="translate(28 29) scale(0.917)" fill="none" stroke="#b9c5d2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2" /></g><text x="56" y="46" font-family="monospace" font-size="15" text-anchor="start" fill="#e6edf3">/</text><rect x="20" y="96" width="128" height="40" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><g transform="translate(28 105) scale(0.917)" fill="none" stroke="#b9c5d2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2" /></g><text x="56" y="122" font-family="monospace" font-size="15" text-anchor="start" fill="#e6edf3">slips</text><rect x="20" y="172" width="120" height="40" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(28 181) scale(0.917)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2" /></g><text x="56" y="198" font-family="monospace" font-size="15" text-anchor="start" fill="#e6edf3">may</text><rect x="236" y="172" width="130" height="40" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><g transform="translate(244 181) scale(0.917)" fill="none" stroke="#b9c5d2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2" /></g><text x="272" y="198" font-family="monospace" font-size="15" text-anchor="start" fill="#e6edf3">practice</text><rect x="222" y="262" width="164" height="40" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(230 271) scale(0.917)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="258" y="288" font-family="monospace" font-size="15" text-anchor="start" fill="#e6edf3">test-1.csv</text><path d="M55 60V96M80 136V172M148 116H301V172M301 212V262" fill="none" stroke="#64748b" stroke-width="2"/><text x="20" y="234" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">you are here</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="4s" begin="-0s" repeatCount="indefinite" path="M55 60L55 116L301 116L301 262"/></circle><circle class="pulso" r="5" fill="#f472b6"><animateMotion dur="4s" begin="-2s" repeatCount="indefinite" path="M80 172L80 124L293 124L293 262"/></circle><text x="20" y="330" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Absolute: starts at the root</text><text x="20" y="352" font-family="monospace" font-size="14" text-anchor="start" fill="#34d399">/slips/practice/test-1.csv</text><text x="20" y="384" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">Relative: starts where you are</text><text x="20" y="406" font-family="monospace" font-size="14" text-anchor="start" fill="#f472b6">../practice/test-1.csv</text></svg>
```

Notice what changes between the two. An absolute path works from anywhere on **this** machine, and usually fails on another one, where the folders have other names. A relative path works on any machine, as long as you are in the right place. That is why a project used by several people writes relative paths, while an instruction for a single machine can use the absolute one.

## The current folder is older than paths
It seems natural that folders and paths were born together. Dennis Ritchie, one of the authors of Unix, says they were not. In the first version, made for a machine called the PDP-7, the current folder already existed, and **paths did not**. Every name counted only for the folder the person was in. Working with one folder inside another was so much trouble that, in practice, nobody did it. Full paths came with the next version, for the PDP-11 [@ritchie1984].

This is the account of someone who took part, written years later. Even so, it teaches something useful: "where am I?" is the oldest question in this way of using a computer. Paths came along so that you would not have to move folder for every request.

# imagine
## The library is right about the room and misleading about the person at the desk
The picture of the rooms gets the main thing right: the same request, made in two rooms, brings different books. It misleads in three ways.

- In a library, the person at the desk knows you and would question a strange request. The shell questions nothing. "Throw away the books in this room" is carried out in the wrong room at the same speed.
- A person can see the room they are in. In the terminal the room is invisible, unless the prompt shows it or you ask.
- A book thrown away can be fetched out of the bin. The command `rm`, which deletes files, uses no bin.

Use the picture to remember the question "where am I?". Do not use it to judge the risk.

# preveja
## Finding things by their place is a human habit, and it usually works
If you predicted that `ls` would show everything, perhaps you were thinking of folders as you see them in a window, with your eye wandering from one to the next. That kind of wandering has been studied. Ofer Bergman and colleagues asked 296 people to open files of their own that they had used recently. There were 1,131 files. People found 94% of them, in about 15 seconds each. The files lived near the surface: on average, fewer than three folders deep [@bergman2010, p. 2].

The study used windows, not a terminal, and recent files. It does not say how long you would take with `cd`. It does say that remembering **where** something was put is a strong route for memory, and that people prefer shallow arrangements, with few folders inside folders. The same caution applies in the terminal: three levels with clear names help more than seven.

When the memory of the place fails, searching comes in. The same authors recall, from earlier work, that search tends to be a last resort, used once the person has forgotten where the file is [@bergman2010, p. 5]. `cd` and `ls` are for wandering. `find` and `grep` are for people who are lost. There is no shame in either.

## Four predictions that almost everyone gets wrong once
| Prediction | What happens | The missing rule |
|---|---|---|
| `cd` on its own does nothing | it takes you to your personal folder | with no destination, the destination is home |
| `ls *.txt` also looks in the folders inside | it looks only in the current folder | the `*` does not go down |
| `>` adds to the file | it replaces the whole content | the one that adds is `>>` |
| no message means something went wrong | it almost always went well | many commands speak only when there is a problem |

The last row unsettles people who come from programs with windows, which say "saved successfully". In the terminal, silence is the normal answer. It is also the answer of a command that has successfully done the wrong thing. The next part tells one such story.

# rodar
## Nilza deleted Caio's morning without seeing a single message
Nilza is the intern you met in [aula:chegarestagio]. Caio is the other intern at the co-operative, which is fictional. The week's weighing slips are typed into files, one per day, in the folder `may`. Beside it is a folder called `practice`, full of old tests. Tainá, who supervises them both, asks Nilza: "delete the tests, please".

Nilza goes into `practice`. She remembers that she needs to look up a name in `may`, goes there, checks, and the phone rings. When she returns to the screen, her mind is in `practice`. The terminal is in `may`. She types `rm *.csv`, which means "delete every name ending in `.csv`".

```shell rodar
mkdir -p slips/may slips/practice
cd slips/practice
echo "test" > test-1.csv
echo "test" > test-2.csv
cd ../may
echo "7 slips" > day-04.csv
echo "9 slips" > day-05.csv
echo "6 slips" > day-06.csv
rm *.csv
ls ../practice
echo "Left in may:"
ls
```

`rm` said nothing. Nor did the last `ls`, because there is nothing to show. The three files for May are gone, and the tests are still there. The only sign of the mistake is a list that does not match what she expected.

```svg alt="Timeline from 14:05 to 14:45 with six moments: wrong folder, the rm command, an ls that does not match, the talk with Tainá and Caio, the nightly copy and the third day typed again" legenda="Four minutes pass between the mistake and the conversation, and thirty-five from there to the end. The case is invented."
<svg viewBox="0 0 400 374" font-family="system-ui"><rect width="400" height="374" fill="#0f1419"/><path d="M96 30V340" stroke="#64748b" stroke-width="3"/><text x="80" y="36" font-size="15" text-anchor="end" fill="#b9c5d2">14:05</text><circle cx="96" cy="30" r="7" fill="#6aaeff"/><g transform="translate(114 16) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2" /></g><text x="152" y="28" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Wrong folder</text><text x="152" y="48" font-size="15" text-anchor="start" fill="#e6edf3">Nilza thinks she is in practice</text><text x="80" y="98" font-size="15" text-anchor="end" fill="#b9c5d2">14:06</text><circle cx="96" cy="92" r="7" fill="#fb8b8b"/><g transform="translate(114 78) scale(1.17)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="152" y="90" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">rm *.csv</text><text x="152" y="110" font-size="15" text-anchor="start" fill="#e6edf3">three files go, with no warning</text><text x="80" y="160" font-size="15" text-anchor="end" fill="#b9c5d2">14:08</text><circle cx="96" cy="154" r="7" fill="#facc15"/><g transform="translate(114 140) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /></g><text x="152" y="152" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">The list looks wrong</text><text x="152" y="172" font-size="15" text-anchor="start" fill="#e6edf3">practice is still full</text><text x="80" y="222" font-size="15" text-anchor="end" fill="#b9c5d2">14:10</text><circle cx="96" cy="216" r="7" fill="#f472b6"/><g transform="translate(114 202) scale(1.17)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="152" y="214" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">She tells Tainá</text><text x="152" y="234" font-size="15" text-anchor="start" fill="#e6edf3">and, right after, Caio</text><text x="80" y="284" font-size="15" text-anchor="end" fill="#b9c5d2">14:20</text><circle cx="96" cy="278" r="7" fill="#34d399"/><g transform="translate(114 264) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6a8 3 0 1 0 16 0a8 3 0 1 0 -16 0" /><path d="M4 6v6a8 3 0 0 0 16 0v-6" /><path d="M4 12v6a8 3 0 0 0 16 0v-6" /></g><text x="152" y="276" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">The nightly copy</text><text x="152" y="296" font-size="15" text-anchor="start" fill="#e6edf3">brings back two of three days</text><text x="80" y="346" font-size="15" text-anchor="end" fill="#b9c5d2">14:45</text><circle cx="96" cy="340" r="7" fill="#c084fc"/><g transform="translate(114 326) scale(1.17)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="152" y="338" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">The third day</text><text x="152" y="358" font-size="15" text-anchor="start" fill="#e6edf3">six slips typed in again</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="7s" begin="-0s" repeatCount="indefinite" path="M96 30L96 340"/></circle></svg>
```

## Four minutes between noticing and telling
Nilza stares at the screen. She thinks of searching the internet. She thinks of typing it all in again during tomorrow's lunch break and saying nothing. It is 14:08.

What she does at 14:10 has three sentences: "Tainá, I have deleted the three files for May. I thought I was in the practice folder. I have not touched anything since." The third sentence is the most useful. Whoever is going to repair it needs to know that the place is as it was left.

Tainá fetches the copy from the night before. It brings back days 4 and 5. Day 6 had been typed that morning, by Caio, and was in no copy at all. That is six slips, at about four minutes each. The bill is 24 minutes, and he was the one who would pay it.

::: exemplo The same afternoon through three people
**Caio** listens and answers curtly: "That was my morning". He is right. It was not a lack of team spirit; it was work thrown away.

**Tainá** remembers that she asked someone who had never deleted anything to delete files, without sitting beside her and without saying that `may` was copied only at night. Part of the mistake is hers, and she says so to both of them.

**Nilza** wants to type the six slips on her own, as a punishment. Caio would rather read them out while she types: it is faster, and he checks. She agrees. At 14:45 the file exists again, with both names on the line that says who checked it.
:::

There was another reasonable way out: Nilza types everything alone and Caio goes back to his work. It saved Caio's time and cost a check. Reading aloud took more of his time and gave back a file they both trust. There is no single right answer. There is a bad one, and it is silence. How to report a mistake of yours before anyone finds it is the subject of the scene in [aula:projeto3].

## Look, list and only then act
The habit Nilza took from that afternoon fits on three lines. The secret is to use in `ls` **the same pattern** you are about to use in the dangerous command.

```shell rodar
mkdir -p slips/practice
cd slips/practice
echo "test" > test-1.csv
echo "test" > test-2.csv
echo "note the weight of the box" > reminder.txt
pwd
ls *.csv
rm *.csv
ls
```

`pwd` answers where. `ls *.csv` answers which ones. Only then comes `rm`, with the pattern you have now seen working. In the terminal, the up arrow brings back the previous line: you can change `ls` to `rm` without retyping the rest, so no new mistake slips in.

```svg alt="Staircase with three steps: where am I, with pwd; which ones, with ls and the pattern; and now yes, with rm and the same pattern" legenda="The steps light up in order. Only the third one changes anything on the disk."
<svg viewBox="0 0 400 352" font-family="system-ui"><rect width="400" height="352" fill="#0f1419"/><rect x="20" y="20" width="278" height="74" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(32 32) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /></g><text x="72" y="48" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">Where am I?</text><text x="72" y="70" font-size="15" text-anchor="start" fill="#e6edf3">read the whole path</text><text x="72" y="87" font-family="monospace" font-size="14" text-anchor="start" fill="#6aaeff">pwd</text><rect class="move" x="20" y="20" width="278" height="74" rx="9" fill="none" stroke="#6aaeff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.167;0.333;1" values="0;1;0;0"/></rect><path d="M46 94L46 155L51 155" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M60 155L49 149L49 161z" fill="#b9c5d2"/><rect x="60" y="118" width="278" height="74" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(72 130) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="112" y="146" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">Which ones?</text><text x="112" y="168" font-size="15" text-anchor="start" fill="#e6edf3">the same pattern, no danger</text><text x="112" y="185" font-family="monospace" font-size="14" text-anchor="start" fill="#facc15">ls *.csv</text><rect class="move" x="60" y="118" width="278" height="74" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.333;0.5;0.667;1" values="0;0;1;0;0"/></rect><path d="M86 192L86 253L91 253" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M100 253L89 247L89 259z" fill="#b9c5d2"/><rect x="100" y="216" width="278" height="74" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(112 228) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="152" y="244" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">Now, yes</text><text x="152" y="266" font-size="15" text-anchor="start" fill="#e6edf3">only after reading the list</text><text x="152" y="283" font-family="monospace" font-size="14" text-anchor="start" fill="#34d399">rm *.csv</text><rect class="move" x="100" y="216" width="278" height="74" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.667;0.833;1" values="0;0;1;0"/></rect><text x="20" y="318" font-size="15" text-anchor="start" fill="#b9c5d2">If the list surprises you, stop on the second</text><text x="20" y="338" font-size="15" text-anchor="start" fill="#b9c5d2">step. Nothing has changed yet.</text></svg>
```

This is a **practice of the course's author**, not the result of a study: first an order that only shows what would be done, then the order that does it. In this search we found no experiment that measured the gain from this habit in the terminal. The argument in its favour is the sum: listing costs two seconds, and Nilza's afternoon cost three people 40 minutes. When not to use it: in small, repeated tasks that can be redone with no loss. Checking everything, always, teaches you to check without looking.

# linhas
## The shell replaces the asterisk before the command starts
Here the lesson climbs a little. Line 10 of the first pass has `"*.txt"` in quotation marks, and they are not decoration.

When the shell meets a `*` without quotation marks, it looks for the matching names in the folder itself and writes them in place of the asterisk. This step is called **filename expansion**. Only then is the command called. The `rm` in Nilza's story never saw an asterisk: it received three names, as if she had typed them.

```svg alt="Three stages: the line rm asterisk dot csv, the shell box with three file names lighting up, and the rm command receiving the three names in full" legenda="Read from top to bottom. The swap happens in the middle, before the command starts."
<svg viewBox="0 0 400 388" font-family="system-ui"><rect width="400" height="388" fill="#0f1419"/><text x="20" y="28" font-size="15" text-anchor="start" fill="#b9c5d2">What you typed</text><rect x="20" y="38" width="360" height="42" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(30 47) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="66" y="65" font-family="monospace" font-size="17" text-anchor="start" fill="#e6edf3">rm *.csv</text><path d="M200 80L200 107" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 116L194 105L206 105z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M200 80L200 112"/></circle><rect x="20" y="116" width="360" height="96" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(30 126) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="66" y="144" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">The shell replaces the asterisk</text><text x="36" y="172" font-size="15" text-anchor="start" fill="#e6edf3">with the names that exist here:</text><text x="36" y="198" font-family="monospace" font-size="14" text-anchor="start" fill="#facc15">day-04.csv</text><rect class="move" x="30" y="182" width="106" height="24" rx="5" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="4.5s" repeatCount="indefinite" keyTimes="0;0.167;0.333;1" values="0;1;0;0"/></rect><text x="150" y="198" font-family="monospace" font-size="14" text-anchor="start" fill="#facc15">day-05.csv</text><rect class="move" x="144" y="182" width="106" height="24" rx="5" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="4.5s" repeatCount="indefinite" keyTimes="0;0.333;0.5;0.667;1" values="0;0;1;0;0"/></rect><text x="264" y="198" font-family="monospace" font-size="14" text-anchor="start" fill="#facc15">day-06.csv</text><rect class="move" x="258" y="182" width="106" height="24" rx="5" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="4.5s" repeatCount="indefinite" keyTimes="0;0.667;0.833;1" values="0;0;1;0"/></rect><path d="M200 212L200 239" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 248L194 237L206 237z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-1s" repeatCount="indefinite" path="M200 212L200 244"/></circle><text x="20" y="270" font-size="15" text-anchor="start" fill="#b9c5d2">What rm received</text><rect x="20" y="280" width="360" height="66" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(30 300) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7l5 5l-5 5" /><path d="M12 19l7 0" /></g><text x="66" y="308" font-family="monospace" font-size="14" text-anchor="start" fill="#e6edf3">rm day-04.csv day-05.csv</text><text x="66" y="332" font-family="monospace" font-size="14" text-anchor="start" fill="#e6edf3">day-06.csv</text><text x="20" y="372" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">rm never knew there was an asterisk.</text></svg>
```

You can watch the replacement by putting `echo` in front. `echo` does nothing but show the words it received.

```shell rodar
echo x > day-04.csv
echo x > day-05.csv
echo rm *.csv
echo rm "*.csv"
echo rm *.xls
```

In the first line of output, the replacement happened. In the second, the quotation marks prevented it. In the third, there was no `.xls` at all, and the pattern stayed as it was: the standard says to leave the text unchanged when nothing matches [@posixshell, section 2.14.3]. Zsh, which comes with macOS, usually stops with a warning in that case.

Now the quotation marks in `find` make sense. `find` has its own way of comparing names and wants to receive the `*` whole. Without quotation marks, the shell would swap the asterisk for the names in the current folder, and `find` would look for the wrong thing in the folders inside.

## Spaces separate words; quotation marks hold them together
The shell cuts the line at the spaces. A file with a space in its name becomes two words, and two files that do not exist.

```shell rodar
echo "weight 148" > "slip 12.txt"
cat slip 12.txt
echo "With quotation marks:"
cat "slip 12.txt"
```

The two complaints from `cat` show the cut: it looked for `slip` and it looked for `12.txt`. With `cat`, the slip-up is only a nuisance. With `rm`, a stray space can delete another file that really is called `slip`. Two defences: quotation marks around names with spaces, and no spaces in the names of files you create.

The order of the steps is written in the standard: first the tilde and the values kept with `$`, then the cutting into words, then the swapping of the `*`, and last the removal of the quotation marks [@posixshell, section 2.6]. You do not have to memorise it. You have to remember that **the command receives the result**, not what you typed.

## cd had to live inside the shell
Almost every command is a separate program. `cd` is an exception, and the story of how that was discovered is worth reading.

Ritchie tells how Unix began to run each command in a new **process**, that is, in a separate copy of a running program. Everything worked, except changing folder. The command changed the folder of its own process, ended, and the shell stayed where it was. It took a good deal of code reading to understand. The way out was for the shell itself to handle the change [@ritchie1984].

You can repeat the defect of those days. Brackets ask the shell to do the work in a copy:

```shell rodar
mkdir may
(cd may; echo "inside the brackets:"; pwd)
echo "after them:"
pwd
```

The copy changed folder and ended. The original never moved. The general rule is: **each program has its own current folder**. That is why two terminal windows can be in different folders, and why a Python program opened from the terminal starts in the folder you were in, not in the folder where the `.py` file lives. This is behind many a "file not found" in [aula:lerarquivo].

## Inside a path: one step per name
You can skip this section on a first reading. It shows what the system does with `../practice/test-1.csv`.

The standard describes a walk, not a search. The system picks the starting point: the root, if the path begins with `/`, or the current folder, if it does not. Then it takes one name at a time. Each name is looked up **only** in the folder the walk has reached. If one of them is missing, the whole thing fails [@posixcaminho, section 4.16]. In Python, with pretend folders made of dictionaries, it looks like this:

```python rodar
root = {"slips": {"may": {}, "practice": {"test-1.csv": "test"}}}


def walk(path, current):
    trail = [] if path.startswith("/") else list(current)
    for name in path.split("/"):
        if name in ("", "."):
            continue
        if name == "..":
            trail = trail[:-1]
            continue
        trail.append(name)
        place = root
        for step in trail:
            if step not in place:
                return "does not exist: /" + "/".join(trail)
            place = place[step]
    return "/" + "/".join(trail)


here = ["slips", "may"]
print(walk("../practice/test-1.csv", here))
print(walk("/slips/practice", here))
print(walk("practice/test-1.csv", here))
print(walk("../../../..", here))
```

The third line is the most common mistake of the first month. The file exists, and the walk stopped at the first name, because `may` has no `practice` inside it. The system does not look around to help: it reports that this walk has no end. The one that looks around is `find`. The fourth line shows that climbing past the root takes you nowhere.

The program is a simplification. It ignores permissions and **links**, which are names that point to another folder. With a link along the way, `..` can take you somewhere surprising: the folder above the destination, not the folder you came from.

The work can be measured. A path with $n$ names needs $n$ lookups, however many files lie outside it. A search with `find` visits every folder below the starting point. Suppose 3 names in the path and 5,000 folders on the machine: that is 3 lookups against 5,000. Knowing the place is cheap for the machine too.

## A pipe joins one program's output to another's input
The bar `|` is called a **pipe**. The shell starts both programs and connects the output of the first to the input of the second [@ritchie1974, section 6.2]. Nobody writes a file along the way.

The pipe reached Unix in 1972, at the insistent suggestion of Douglas McIlroy, who wanted to slot programs into one another [@ritchie1984]. The idea changes the way you work: instead of one program that does everything, several small ones, each with a single job.

```shell rodar
printf 'paper\nglass\npaper\ntin\npaper\nglass\n' > batch.txt
sort batch.txt | uniq -c | sort -r | sed 's/^ *//'
```

Read it from left to right. `sort` puts equal lines together. `uniq -c` counts repeats that sit side by side. The second `sort` puts the biggest count at the top. `sed` removes spaces from the start. You did this count with a dictionary in [aula:contar]. Here it came out in one line, and the question "which is better?" has an answer: the line is for looking once; the program is for something another person will use, test and change.

## A program has two outputs, and the greater-than sign diverts one
There is **standard output**, where the answer goes, and **standard error**, where complaints go. Both usually end up on the same screen, which is why they look like one. The `>` sign diverts only the first. For the second, you write `2>`.

```svg alt="The find program with two pipes: the green one takes the answer to a file and the red, dashed one takes complaints to the screen" legenda="The greater-than sign diverts only the green pipe. That is why a complaint still appears when the answer goes to a file."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><rect x="20" y="84" width="132" height="76" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(32 96) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7l5 5l-5 5" /><path d="M12 19l7 0" /></g><text x="64" y="114" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">find</text><text x="32" y="146" font-size="15" text-anchor="start" fill="#b9c5d2">searches</text><path d="M152 104L196 104L196 52L241 52" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M250 52L239 46L239 58z" fill="#34d399"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.4s" begin="-0s" repeatCount="indefinite" path="M152 104L196 104L196 52L246 52"/></circle><path d="M152 140L196 140L196 200L241 200" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M250 200L239 194L239 206z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.4s" begin="-1s" repeatCount="indefinite" path="M152 140L196 140L196 200L246 200"/></circle><rect x="250" y="22" width="134" height="62" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(260 40) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="292" y="48" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">File</text><text x="292" y="68" font-size="15" text-anchor="start" fill="#b9c5d2">list.txt</text><rect x="250" y="170" width="134" height="62" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(260 188) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="292" y="196" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Screen</text><text x="292" y="216" font-size="15" text-anchor="start" fill="#b9c5d2">you read</text><text x="20" y="42" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Output 1: answer</text><text x="20" y="62" font-family="monospace" font-size="15" text-anchor="start" fill="#34d399">> list.txt</text><text x="20" y="204" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Output 2: trouble</text><text x="20" y="224" font-family="monospace" font-size="15" text-anchor="start" fill="#fb8b8b">goes to the screen</text></svg>
```

```shell rodar
echo "weight 148" > slip.txt
cat slip.txt missing.txt > together.txt
echo "In the file:"
cat together.txt
cat slip.txt missing.txt 2> trouble.txt
echo "The complaints:"
cat trouble.txt
```

On the second line, the complaint escaped to the screen, and it is good that it did. The revised version of the Unix paper gives this reason: that way, diagnostic messages do not end up hidden in the output file [@ritchie1974, section 6.1].

Every command also returns a number when it ends. Zero means "it went well". Any other number means "something failed". `&&` uses that number: the second part happens only if the first went well. `cd practice && rm test-1.csv` is safer than the two orders on their own, because if the `practice` folder does not exist, `rm` does not run.

# quebre
## The greater-than sign erases before the command runs
One trap catches even experienced people. Someone wants to sort a list and keep it in the same file:

```shell rodar
printf 'glass\ntin\npaper\n' > words.txt
sort words.txt > words.txt
echo "After sort:"
cat words.txt
echo "End of file."
```

Nothing is left. The shell prepares the diversion **before** it calls `sort`. Preparing means opening the destination file and emptying it. By the time `sort` came to read, there was nothing there. The fix is to write to another name and only then swap.

The shell has a guard for this sign. With `set -C`, the `>` refuses to write over an ordinary file that already exists [@posixshell, section 2.7.2]:

```shell rodar falha
set -C
echo "mixed" > words.txt
echo "dirty" > words.txt
```

The guard covers only `>` and only that window. It does not protect you from `rm`, `mv` or `cp`. It is a seat belt, not a brake.

## rm asks in only two cases
Many people expect an "are you sure?". Under the standard, `rm` asks when you request it with `-i`, or when you have no permission to write to that file and are sitting at a terminal. The `-f` option turns both questions off [@posixrm]. Otherwise, it deletes and stays quiet.

`rm -r` deletes a folder with everything inside it. Put the two together and you have `rm -rf`, the line that turns up most often in recipes on the internet and forgives least. While you are learning, adopt a short rule: **do not run an `rm -rf` that came from someone else until you have said aloud what each word does**.

For anyone afraid of deleting, there is a step in between: moving. `mkdir bin-week` and `mv *.csv bin-week/` get the files out of the way, and there is a way back. The following week you delete the `bin-week` folder at your leisure.

## Yes number forty
If asking prevents accidents, why not ask every time? Because the answer turns into a habit. An invented case, based on a practice of the author: at a photography club, the computer asks for confirmation for every file moved, copied or deleted. Rui answers "yes" some forty times an afternoon. One of those yeses deletes a wedding album.

Asking for **two** confirmations would not solve it: the second would be the same as the first. The club removed the question from actions that can be undone and kept a single one, on the action with no way back, with the list of files written on the screen. Rui began to take longer over that one. On some days work runs late, and the club accepted that.

The difference lies in what the question shows. "Are you sure?" asks for faith. "I am going to delete these 212 files from the wedding folder" asks you to read. That is why `ls` with the same pattern works better than `-i` in a folder with a hundred files.

## A file name can fool the pipe
A pipe carries text, and many commands assume one line per file. A file name can contain a space, can start with a hyphen and can even have a line break in the middle. That is when the assumption breaks.

```shell rodar
echo "148" > "slip 1.txt"
echo "Through the pipe:"
find . -name "*.txt" | xargs cat
echo "Without the pipe:"
find . -name "*.txt" -exec cat {} +
```

`xargs` takes the lines that arrive and turns them into words for the next command. It cut `slip 1.txt` at the space, and `cat` looked for two files that do not exist. With `-exec`, `find` itself calls `cat` and hands over each name whole. Swap `cat` for `rm` and the difference stops being a detail.

The lesson reaches beyond the terminal: when two programs agree to separate things with a sign, one day somebody puts that sign inside one of the things. You will meet this again with commas in [aula:csv].

## Asking the machine for the command, and reading before running
An artificial intelligence assistant writes terminal lines in seconds. It is worth using, with a caution that has a number attached. Westenfelder and colleagues put together 600 pairs of request and command, checked by hand, and tested several models. The best result was 74% correct [@westenfelder2025, p. 8]. Roughly one in four came out wrong. The models are from 2024, and today's may do better. The study did not measure people using them, only the answers.

One example from that work is alarming. The request was to delete empty folders. The model returned the right command and, stuck on the end, an `rm -f` nobody had asked for, aimed at a file belonging to the system itself. The authors recommend that no generated command be used without a person checking it, and that it be tested first in a separate environment [@westenfelder2025, p. 9].

While you are learning, set these terms with the machine:

1. **Ask for the explanation as well.** "Write the command and say what each word does. Say also what it changes on the disk."
2. **Ask for the version that only shows.** Instead of `find` with `-delete`, first the same `find` without it.
3. **Run it in a toy folder**, with three invented files.
4. **Do not hand it the question "where am I?".** The machine cannot see your folder unless you tell it. That was Nilza's mistake, and no polished answer would have prevented it.

And there is one thing not worth delegating yet: reading the error message. Read it first, write down in one sentence what you think it says, and only then ask. Those are the minutes that teach.

# agora
## Exercises
::: exercicio Who is complaining?
For each message, say whether the shell or the command is speaking, and what the first move is.
1. `grpe: command not found`
2. `cat: notice.txt: No such file or directory`
3. No message at all, and the list came out empty.
:::
::: solucao
1. The shell. There is no program with that name. The move is to reread the word: it should have been `grep`.
2. `cat`. It ran and did not find the file in the current folder. The move is `pwd` and then `ls`.
3. Nobody complained, and that is information. Either the pattern matches nothing, or you are in another folder. The move is `pwd`.
:::

::: exercicio The shortest path
You are in `choir/scores`. You want to see the file `june.txt`, which is in `choir/notices`. Write the command with a relative path, without leaving the folder. Then say why it fails if you are in `choir`.
:::
::: solucao
`cat ../notices/june.txt`. The two dots go up to `choir`, and the rest goes down to `notices`. From `choir`, the two dots would climb one level too many, to the folder that contains `choir`, and there is no `notices` there.
:::

::: exercicio Finding without knowing the name
Create three folders with one text file each. Write the word `glass` in two of them. With one line, show in order the names of the files that contain the word. With another, count how many there are.
:::
::: solucao
```shell rodar
mkdir -p a b c
echo "glass 12" > a/mon.txt
echo "paper 30" > b/tue.txt
echo "glass 7" > c/wed.txt
grep -rl "glass" . | sort
grep -rl "glass" . | grep -c ""
```
`grep -c ""` counts lines, because every line matches empty text. The command people use most for this is `wc -l`, which on some systems puts spaces before the number.
:::

::: exercicio Repairing without deleting what belongs to others
A folder holds `report 1.txt`, `report.txt` and `1.txt`. Someone wants to delete the first and types `rm report 1.txt`. What happens? Write the correct line and the line that checks beforehand.
:::
::: solucao
The shell cuts at the space. `rm` receives `report` and `1.txt`. The first does not exist under that exact name, and `rm` complains. The second exists and is deleted. The person has lost one file and still has the one they wanted to delete.

To check: `ls "report 1.txt"`. To delete: `rm "report 1.txt"`.
:::

::: exercicio The 14:10 message (spoken or written answer)
You ran `mv *.txt old/` in the wrong folder and moved 40 files belonging to a colleague. Nothing was deleted. She is in a meeting until 16:00, and at 15:00 someone will need one of the files. Write the message you send now, and say whether you repair it before she answers.
:::
::: solucao
Give one point for each item, from 0 to 5:
1. It says what happened, with the command and the time.
2. It says what did **not** happen: nothing was deleted, and all 40 are in `old`.
3. It says who may be affected, and when: the person at 15:00.
4. It says what you are going to do and what you expect from her.
5. It does not explain itself for three paragraphs and does not blame the terminal.

On repairing first, there are two answers you can defend. Put them back now, because the way back is clear and someone needs one at 15:00. Or put back only the 15:00 file and wait for her, because `old` may already have held files with similar names, and you cannot tell hers apart. The second is better if `ls old` shows more than 40 files. Anyone who repairs without looking at that loses point 4.
:::

## Your week with the terminal, in minutes
| Day | What to do | Minutes |
|---|---|---|
| Monday | Open the terminal, run `pwd` and `ls`, and draw three levels of your folders on paper | 10 |
| Tuesday | Redo the first pass from memory, with other names | 15 |
| Wednesday | Create a toy folder and practise looking, listing and deleting | 10 |
| Thursday | Use `grep -rl` to find a word in files of your own | 10 |
| Friday | Explain to someone the difference between a terminal and a shell | 5 |

# lembrar
## What is firm and what is shaky
**Firm:** the rules for paths, for the asterisk, for `>` and for the questions `rm` asks, because they are written in a standard. The story of `cd` and of the pipe is the account of someone who was there.

**Reasonable:** that people find their own files by place. The study is large, and it was done with windows.

**Practice, with no study found:** listing with the same pattern before deleting. We also looked for a Brazilian thesis or dissertation on people learning the terminal and found none in this search.

**Under discussion:** whether beginners need the terminal. Windows show you where you are and ask before deleting. The terminal demands memory at first and gives back three things: the order can be repeated, can be sent to someone in writing and can be slotted into another. A survey of three old sets of logs, from 263 people in all, showed that looking after files was the most common activity, with `ls` and `cd` among the most used commands [@gharehyazie2016, p. 1 and 4]. The same study warns that a long line is no sign of someone who knows more. The few commands in this lesson are the ones you will type most.

## What grows in you with this subject
**Autonomy** grows, in a way you can see. At first, "I can't find the file" is a cry for help. After a few weeks, you arrive with: "I am in `slips/may`, `find` does not find it, and yesterday it was here". That second sentence can be answered in a minute.

The **people** around you grow too. A terminal line can be copied into a message. Whoever helps you sees exactly what was done, and whoever comes next uses the same line.

## One step up
**At the junior step**, nobody sits beside you when you delete. What is expected is that the dangerous command comes with its list, and that the way back has been thought through beforehand.

**Whoever is in charge** looks at the afternoon of 14:05 and sees something else. The morning's work was in no copy at all until night, and a person a few weeks into the place had permission to delete it. Telling Nilza to pay attention is free and changes nothing. An hourly copy and a folder that interns can only read cost money and a decision. It was the person in charge who left both for later.
