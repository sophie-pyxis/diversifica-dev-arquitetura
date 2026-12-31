# ideia
## Three places, and a commit looks only at the middle one
A file that Git tracks lives in three places at once. In the **folder**, where you edit. In the **staging area**, which holds the version chosen for the next photo. And in the **history**, where the photos already taken are kept. Almost all early confusion comes from imagining that there are two.

```svg alt="Three boxes from top to bottom: folder, staging and history. git add goes from folder to staging, git commit goes from staging to history. On the right, git diff compares the folder with staging, and git diff --staged compares staging with history" legenda="Go down to record. The brackets on the right show what each question compares: the purple one looks before git add, and the pink one after."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><rect x="16" y="20" width="232" height="62" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(32 37) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2" /></g><text x="72" y="47" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">Folder</text><text x="72" y="68" font-size="15" text-anchor="start" fill="#e6edf3">what you edit</text><path d="M60 82L60 115" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M60 124L54 113L66 113z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M60 82L60 120"/></circle><text x="76" y="109" font-family="monospace" font-size="15" text-anchor="start" fill="#6aaeff">git add</text><rect x="16" y="124" width="232" height="62" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(32 141) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><text x="72" y="151" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">Staging</text><text x="72" y="172" font-size="15" text-anchor="start" fill="#e6edf3">what goes in next</text><path d="M60 186L60 219" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M60 228L54 217L66 217z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-1s" repeatCount="indefinite" path="M60 186L60 224"/></circle><text x="76" y="213" font-family="monospace" font-size="15" text-anchor="start" fill="#facc15">git commit</text><rect x="16" y="228" width="232" height="62" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(32 245) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><text x="72" y="255" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">History</text><text x="72" y="276" font-size="15" text-anchor="start" fill="#e6edf3">what has been recorded</text><path d="M252 34H270V146H252" fill="none" stroke="#c084fc" stroke-width="3"/><text x="278" y="86" font-family="monospace" font-size="14" text-anchor="start" fill="#c084fc">git diff</text><text x="278" y="106" font-size="15" text-anchor="start" fill="#b9c5d2">edited and not</text><text x="278" y="124" font-size="15" text-anchor="start" fill="#b9c5d2">chosen</text><path d="M252 160H270V250H252" fill="none" stroke="#f472b6" stroke-width="3"/><text x="278" y="188" font-family="monospace" font-size="14" text-anchor="start" fill="#f472b6">git diff</text><text x="278" y="206" font-family="monospace" font-size="14" text-anchor="start" fill="#f472b6">--staged</text><text x="278" y="226" font-size="15" text-anchor="start" fill="#b9c5d2">chosen and not</text><text x="278" y="244" font-size="15" text-anchor="start" fill="#b9c5d2">recorded</text></svg>
```

`git add` copies from the first place to the second. `git commit` turns the second into a photo and keeps it in the third. It does not look at the folder. If you changed a file and did not choose it, the photo comes out without the change, and Git does not consider that an error.

::: definicao Commit
The record of the state of the project that was in the staging area, with a message, an author, a date and the address of the previous commit. The word is used both for the act of recording and for the record itself [@gitglossary].
:::

In the documentation, the staging area goes by two names: *staging area* and *index*. They are the same thing.

## The photo carries the whole project, not only what changed
The first pass says that you choose what goes in the photo. That is worth completing: what you choose are the **changes**. The photo that comes out shows the whole project, with the unchanged files as they were. Git's glossary is clear about this: it stores states, not changes [@gitglossary].

```svg alt="Three photos side by side. The first has bed and tasks, both new. The second has both, and only bed changed. The third has all three, and only map is new" legenda="Each photo carries the whole project. The yellow boxes are what you chose to change; the grey ones came from the photo before. The arrow points to the previous photo."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><rect x="14" y="50" width="116" height="176" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="72" y="34" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">photo 1</text><g transform="translate(60 58) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><rect x="22" y="94" width="100" height="32" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="72" y="115" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">bed</text><rect class="move" x="22" y="94" width="100" height="32" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.167;0.333;1" values="0;1;0;0"/></rect><rect x="22" y="136" width="100" height="32" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="72" y="157" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">tasks</text><rect class="move" x="22" y="136" width="100" height="32" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.167;0.333;1" values="0;1;0;0"/></rect><path d="M142 140L139 140" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M130 140L141 146L141 134z" fill="#b9c5d2"/><rect x="142" y="50" width="116" height="176" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="200" y="34" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">photo 2</text><g transform="translate(188 58) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><rect x="150" y="94" width="100" height="32" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="200" y="115" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">bed</text><rect class="move" x="150" y="94" width="100" height="32" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.333;0.5;0.667;1" values="0;0;1;0;0"/></rect><rect x="150" y="136" width="100" height="32" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="200" y="157" font-size="15" text-anchor="middle" fill="#b9c5d2">tasks</text><path d="M270 140L267 140" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M258 140L269 146L269 134z" fill="#b9c5d2"/><rect x="270" y="50" width="116" height="176" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="328" y="34" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">photo 3</text><g transform="translate(316 58) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><rect x="278" y="94" width="100" height="32" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="328" y="115" font-size="15" text-anchor="middle" fill="#b9c5d2">bed</text><rect x="278" y="136" width="100" height="32" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="328" y="157" font-size="15" text-anchor="middle" fill="#b9c5d2">tasks</text><rect x="278" y="178" width="100" height="32" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="328" y="199" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">map</text><rect class="move" x="278" y="178" width="100" height="32" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.667;0.833;1" values="0;0;1;0"/></rect><rect x="20" y="246" width="18" height="14" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="46" y="258" font-size="15" text-anchor="start" fill="#facc15">changed or born in this photo</text><rect x="20" y="272" width="18" height="14" rx="3" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="46" y="284" font-size="15" text-anchor="start" fill="#b9c5d2">same as the photo before, and still in it</text></svg>
```

Check it. The second commit touches a single file, and the photo has both:

```shell rodar
git init -q garden
cd garden
echo "lettuce" > bed.txt
echo "water early" > tasks.txt
git add bed.txt tasks.txt
git commit -q -m "Start the garden"
echo "kale" >> bed.txt
git add bed.txt
git commit -q -m "Plant kale"
echo "What changed:"
git show --format= --name-only HEAD
echo "What is in the photo:"
git ls-tree --name-only HEAD
```

`HEAD` is the name of the commit you are on, usually the last one. Git works out "what changed" by comparing two photos, at the moment you ask. Keeping the whole photo looks wasteful, and it is not: a file that is the same as before is not copied again. The deepest part of this lesson shows why.

## Before the first photo, say who is holding the camera
On your computer, the first `git commit` may stop and ask you to introduce yourself. Every commit carries a name and an email address. It takes two lines, once per machine:

```shell
git config --global user.name "Nilza"
git config --global user.email "nilza@example.com"
```

This block is for reading and does not run here. Use an address that may be seen. In a public project, it stays in the history for good.

# imagine
## The album is right about the caption and misleading in three ways
The garden's album gets the most important thing right: someone chooses, records and explains. Where it misleads:

- You can take a photo out of the middle of a paper album and nobody notices. In Git, each photo keeps a mark of the one before, and a swap shows in all those that follow.
- A camera records what is in front of it now. A commit records what you **put in staging**, which may be the version from ten minutes ago.
- An album sits on a single shelf. A copy of the repository takes the whole album with it.

The second difference is the one that trips most people up. The next part deals with it.

# preveja
## Editing after add: the photo comes out with the old version
Make your prediction before you read the output. Someone chooses the file, remembers one more thing, edits it and records. What is in the photo?

```shell rodar
git init -q garden
cd garden
echo "lettuce" > bed.txt
git add bed.txt
echo "kale" >> bed.txt
git commit -q -m "Record the bed"
echo "In the photo:"
git show HEAD:bed.txt
echo "In the folder:"
cat bed.txt
git status --short
```

The kale was left out. `git add` copied the file as it was **at that moment**. The ` M` on the last line warns that the folder has something the photo does not.

This stumble has been observed in people who already used Git. Santiago Perez De Rosso and Daniel Jackson, at MIT, asked 11 people to create a file, tell Git to track it, edit it again and record everything. Nine managed it. One forgot to choose the second edit, and another recorded too soon [@perezderosso2016, p. 305]. These are few people, all linked to the same university, and the number cannot be used to work out a frequency. It can stop you from taking this mistake as proof that you have no gift for it.

The authors go further: they say the difficulty comes from the design of the tool. A "tracked" file sounds like "whatever I change in it goes along", and that is not what happens [@perezderosso2016, p. 298].

## Three predictions and the missing rule
| Prediction | What happens | Rule |
|---|---|---|
| saving the file already records it | nothing enters the history | saving belongs to the folder, recording to Git |
| one `git add` holds for ever | it holds for the version of that moment | edited again, choose again |
| an empty folder goes in the photo | it does not even appear in `git status` | Git tracks files, not folders |

The third surprises anyone who wants to show the team a set of folders that is still empty. The custom is to put some file inside each one.

# rodar
## On Friday, Nilza recorded "everything"
Nilza and Caio are interns at the same co-operative, which is fictional, and share a computer. Both work on the program that adds up the weighing slips. On Friday, at 17:50, Nilza has two things ready: she has fixed a total that skipped the last slip, and she has added to the list the words Osvaldo uses at the scales. She wants to go home with everything stored. She types `git add .`, which chooses everything in the folder, and records it with the message `everything`.

The folder also held a draft of Caio's.

```shell rodar
git init -q coop
cd coop
echo "total without the last slip" > total.txt
echo "mixed" > words.txt
git add .
git commit -q -m "Start the slips program"
echo "total with every slip" > total.txt
echo "dirty" >> words.txt
echo "Caio's idea, half done" > draft.txt
git add .
git commit -q -m "everything"
git show --format="%an: %s" --name-only HEAD
```

`%an` is the name of whoever recorded it. In this example the name is Ana, because this page always runs with the same identity. On the co-operative's computer, it was Nilza. Caio's half-done idea is in the history under her name.

## On Monday, each person wanted a piece
**Fábio**, who closes the pay run, needs the right total today. The list of words is of no interest to him.

**Tainá** wants to deliver the total and hold back the list, because Marlene has not checked the words yet. Both are in the same record. One cannot go without the other.

**Caio** opens the history and sees his idea under someone else's name, and in a state he would show to nobody. He is upset for two opposite reasons: he did not want it seen, and he did not want to lose the credit.

Tainá and Nilza spend an hour and forty minutes separating what would have taken five minutes to be born separate. The numbers are invented; the proportion will not surprise anyone who has done it.

```svg alt="At the top, a Friday commit with three mixed subjects: sum, list and Caio's draft. Below, three separate strips: the fix to the total, Osvaldo's words and the draft, dashed, which goes back to Caio" legenda="What changes is the cut, not the work. Below, each strip can go, wait or return without dragging the others along."
<svg viewBox="0 0 400 368" font-family="system-ui"><rect width="400" height="368" fill="#0f1419"/><text x="20" y="26" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Friday: one commit called everything</text><rect x="20" y="36" width="360" height="52" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(34 50) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="62" y="67" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">sum</text><g transform="translate(150 50) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="178" y="67" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">list</text><g transform="translate(266 50) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="294" y="67" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">Caio</text><text x="20" y="116" font-size="15" text-anchor="start" fill="#b9c5d2">Fábio wants only the sum.</text><path d="M200 88L200 131" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 140L194 129L206 129z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M200 88L200 136"/></circle><text x="20" y="160" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Monday: one subject per record</text><rect x="20" y="172" width="360" height="50" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(32 185) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="66" y="193" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Fix the total of the slips</text><text x="66" y="212" font-size="15" text-anchor="start" fill="#e6edf3">ready, goes to Fábio today</text><rect class="move" x="20" y="172" width="360" height="50" rx="9" fill="none" stroke="#6aaeff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.167;0.333;1" values="0;1;0;0"/></rect><rect x="20" y="234" width="360" height="50" rx="9" fill="#3a1f31" stroke="#f472b6" stroke-width="2"/><g transform="translate(32 247) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="66" y="255" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">Add Osvaldo's words</text><text x="66" y="274" font-size="15" text-anchor="start" fill="#e6edf3">ready, waiting for a check</text><rect class="move" x="20" y="234" width="360" height="50" rx="9" fill="none" stroke="#f472b6" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.333;0.5;0.667;1" values="0;0;1;0;0"/></rect><rect x="20" y="296" width="360" height="50" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(32 309) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="66" y="317" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">Caio's draft</text><text x="66" y="336" font-size="15" text-anchor="start" fill="#e6edf3">leaves the history, back to him</text><rect class="move" x="20" y="296" width="360" height="50" rx="9" fill="none" stroke="#c084fc" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.667;0.833;1" values="0;0;1;0"/></rect></svg>
```

The repair is to go back to the point before `everything`, without losing the work in the folder, and choose again. The command that does this, `git reset`, is the subject of [aula:desfazer]. What matters here is the result:

```shell rodar
git init -q coop
cd coop
echo "total without the last slip" > total.txt
echo "mixed" > words.txt
git add total.txt words.txt
git commit -q -m "Start the slips program"
echo "total with every slip" > total.txt
echo "dirty" >> words.txt
echo "Caio's idea, half done" > draft.txt
git add total.txt
git commit -q -m "Fix the total that skipped the last slip"
git add words.txt
git commit -q -m "Add the words used at the scales"
git log --oneline --stat
git status --short
```

The total goes to Fábio. The list waits for Marlene. The draft appears with `??` and still belongs to Caio.

## The conversation about the draft
She still had to talk to him. Nilza had two honest ways out. She could remove the draft from the history and tell Caio. Or she could ask whether he wanted the credit and record the idea under his name, with `--author`. The first protects someone who did not want to show it. The second protects someone who does not want to be forgotten. Only Caio knows which of the two hurts less.

She asked: "Your draft went into my commit on Friday. I was the one who put everything in without looking. Do you want it out, or do you want it to stay under your name?". He asked for it to come out, and for her to remember the idea when the time came to show it. The price of that answer is real: for a few weeks, nobody but the two of them knows whose idea it was. So she wrote the date and his name in the notebook they share.

## Record a subject once it is proven
The habit that prevents that Monday is a **practice of the course's author**: store each subject when it is ready and checked, not everything at the end of the day. The question that reveals the mixture is short. Try to say the commit in one sentence. If the sentence asks for an "and", there are probably two.

```svg alt="Timeline with four marks: try, proven, try, proven. The proven marks say record" legenda="The dot moves through time. The green marks are the commits: right after the proof, one for each subject."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><path d="M30 70H370" stroke="#64748b" stroke-width="3"/><text x="200" y="28" font-size="15" text-anchor="middle" fill="#b9c5d2">When to record</text><circle cx="60" cy="70" r="16" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><g transform="translate(50 60) scale(0.833)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="60" y="110" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">try</text><text x="60" y="130" font-size="15" text-anchor="middle" fill="#e6edf3">nothing</text><text x="60" y="148" font-size="15" text-anchor="middle" fill="#e6edf3">ready</text><circle cx="153" cy="70" r="16" fill="#12302a" stroke="#34d399" stroke-width="3"/><g transform="translate(143 60) scale(0.833)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="153" y="110" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">proven</text><text x="153" y="130" font-size="15" text-anchor="middle" fill="#e6edf3">record</text><text x="153" y="148" font-size="15" text-anchor="middle" fill="#e6edf3">subject 1</text><circle cx="246" cy="70" r="16" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><g transform="translate(236 60) scale(0.833)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="246" y="110" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">try</text><text x="246" y="130" font-size="15" text-anchor="middle" fill="#e6edf3">another</text><text x="246" y="148" font-size="15" text-anchor="middle" fill="#e6edf3">subject</text><circle cx="339" cy="70" r="16" fill="#12302a" stroke="#34d399" stroke-width="3"/><g transform="translate(329 60) scale(0.833)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="339" y="110" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">proven</text><text x="339" y="130" font-size="15" text-anchor="middle" fill="#e6edf3">record</text><text x="339" y="148" font-size="15" text-anchor="middle" fill="#e6edf3">subject 2</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="6s" begin="-0s" repeatCount="indefinite" path="M30 70L370 70"/></circle><text x="20" y="186" font-size="15" text-anchor="start" fill="#b9c5d2">Record each subject once it is proven,</text><text x="20" y="206" font-size="15" text-anchor="start" fill="#b9c5d2">not all of them at the end of the day.</text></svg>
```

The best-known study on this is by Kim Herzig and Andreas Zeller. In five open projects, they classified more than 7,000 changes by hand. Among those that mentioned a task, between 6% and 12% mixed subjects. Where there was a mixture, 73% of the time it was of two [@herzig2013, section VI]. Mixtures are a minority, and almost always small: one "and", not a list.

The same paper carries the sentence that cools the enthusiasm: for its authors, a mixed change causes no trouble to the people developing. It misleads those who analyse the history afterwards, for example to count defects per file [@herzig2013, section I]. Tainá's Monday is an invented counterexample, not a measurement. What the study proves is smaller than what it is often quoted for: that mixing exists and that it spoils the count.

**When not to separate:** if one subject does not work without the other, they are one. A new screen, the rule it uses and the test for that rule can go together. Cutting by file, one commit for each, is the opposite mistake.

# linhas
## The short status gives two answers per line
The two letters of `git status --short` are two columns. The first compares staging with the last photo. The second compares the folder with staging [@gitstatus].

```svg alt="The letters M M before the name slips.txt; the first points to staging and the second to the folder. Below, five combinations with their meaning" legenda="Read the two letters as two answers. The raised dot marks an empty column, which is a space on the screen."
<svg viewBox="0 0 400 350" font-family="system-ui"><rect width="400" height="350" fill="#0f1419"/><text x="60" y="48" font-family="monospace" font-size="40" text-anchor="start" fill="#34d399">M</text><text x="100" y="48" font-family="monospace" font-size="40" text-anchor="start" fill="#facc15">M</text><text x="150" y="48" font-family="monospace" font-size="20" text-anchor="start" fill="#e6edf3">slips.txt</text><path d="M72 58L72 77" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M72 86L66 75L78 75z" fill="#34d399"/><path d="M112 58L112 74L250 74L250 77" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M250 86L244 75L256 75z" fill="#facc15"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M72 58L72 82"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0s" repeatCount="indefinite" path="M112 58L112 74L250 74L250 82"/></circle><text x="20" y="106" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Column 1</text><text x="20" y="126" font-size="15" text-anchor="start" fill="#e6edf3">what is in staging</text><text x="210" y="106" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Column 2</text><text x="210" y="126" font-size="15" text-anchor="start" fill="#e6edf3">what is only in the folder</text><rect x="20" y="146" width="360" height="32" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="34" y="168" font-family="monospace" font-size="18" text-anchor="start" fill="#34d399">?</text><text x="48" y="168" font-family="monospace" font-size="18" text-anchor="start" fill="#facc15">?</text><text x="80" y="167" font-size="15" text-anchor="start" fill="#e6edf3">Git does not track it yet</text><rect x="20" y="186" width="360" height="32" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="34" y="208" font-family="monospace" font-size="18" text-anchor="start" fill="#34d399">A</text><text x="48" y="208" font-family="monospace" font-size="18" text-anchor="start" fill="#facc15">·</text><text x="80" y="207" font-size="15" text-anchor="start" fill="#e6edf3">new, chosen for the photo</text><rect x="20" y="226" width="360" height="32" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="34" y="248" font-family="monospace" font-size="18" text-anchor="start" fill="#34d399">·</text><text x="48" y="248" font-family="monospace" font-size="18" text-anchor="start" fill="#facc15">M</text><text x="80" y="247" font-size="15" text-anchor="start" fill="#e6edf3">changed, and not chosen</text><rect x="20" y="266" width="360" height="32" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="34" y="288" font-family="monospace" font-size="18" text-anchor="start" fill="#34d399">M</text><text x="48" y="288" font-family="monospace" font-size="18" text-anchor="start" fill="#facc15">·</text><text x="80" y="287" font-size="15" text-anchor="start" fill="#e6edf3">changed, and chosen</text><rect x="20" y="306" width="360" height="32" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="34" y="328" font-family="monospace" font-size="18" text-anchor="start" fill="#34d399">M</text><text x="48" y="328" font-family="monospace" font-size="18" text-anchor="start" fill="#facc15">M</text><text x="80" y="327" font-size="15" text-anchor="start" fill="#e6edf3">chosen, then changed again</text></svg>
```

```shell rodar
git init -q garden
cd garden
echo "lettuce" > bed.txt
echo "water early" > tasks.txt
git add .
git commit -q -m "Start the garden"
echo "kale" >> bed.txt
git add bed.txt
echo "parsley" >> bed.txt
echo "add compost in May" >> tasks.txt
echo "north" > map.txt
git status --short
```

`MM` is the case of the kale and the parsley: one change that was chosen and another, later, that was not. If you record now, the kale goes in and the parsley stays behind.

## Two diffs, two questions
`git diff` on its own shows what you changed and **have not chosen yet**. After `git add` it comes out empty, and many people think their work has vanished. To see what is going into the photo, use `git diff --staged`.

```shell rodar
git init -q garden
cd garden
echo "lettuce" > bed.txt
git add bed.txt
git commit -q -m "Start the garden"
echo "kale" >> bed.txt
git add bed.txt
echo "Not chosen:"
git diff
echo "Chosen:"
git diff --staged
```

This is the best minute of your working day: reading `git diff --staged` before every commit, line by line, as if it were somebody else's. That is where the forgotten `print` turns up, or a person's name, or the line you do not remember writing. If you cannot explain a line, it is not ready yet.

When two subjects land in the **same file**, `git add -p` shows one piece at a time and asks whether it goes in. Answer `y` for yes and `n` for no. It is worth practising in a toy repository before you need it.

## Inside, a commit is a small text
From here on the lesson climbs. You can come back later without missing what is at the end.

Git lets you read the inside of a commit:

```shell rodar
git init -q garden
cd garden
echo "lettuce" > bed.txt
git add bed.txt
git commit -q -m "Start the garden"
echo "kale" >> bed.txt
git add bed.txt
git commit -q -m "Plant kale"
git cat-file -p HEAD
```

It is a few lines long. `tree` points to the list of files in the photo. `parent` points to the previous commit. `author` is whoever wrote the change, and `committer` is whoever recorded it. The large number is the date, counted in seconds since the start of 1970. At the end comes the message. The long codes are the names of the things stored, and the official Git book describes the whole as a store where you hand over some content and receive a key to fetch it with [@progit, section 10.2].

## The name of each thing comes from what it contains
Where does the key come from? From a sum done on the content itself. That sum is called a **hash function**: it turns any text into a code of fixed length, and one changed letter changes the whole code. Git usually uses one called SHA-1, over a small header plus the content [@progit, section 10.2]. You can redo it in Python:

```python rodar
import hashlib


def name(kind, content):
    data = content.encode("utf-8")
    header = f"{kind} {len(data)}\0".encode()
    return hashlib.sha1(header + data).hexdigest()


print(name("blob", "lettuce\n"))
print(name("blob", "lettucc\n"))
```

```shell rodar
echo "lettuce" | git hash-object --stdin
```

The first code from Python and the one from Git are the same. `blob` is what Git calls the content of a file, without its name.

This settles the doubt about waste. Two identical files have the same name in the store, so they are kept only once. Photo one hundred of a file that never changed points to the same place as photo one.

## Touching the past changes every name from there on
Each commit contains the name of the previous one, and a commit's name comes from its content. Put the two together:

```python rodar
import hashlib


def chain(messages):
    previous, names = "", []
    for text in messages:
        data = (previous + "|" + text).encode("utf-8")
        previous = hashlib.sha1(data).hexdigest()[:7]
        names.append(previous)
    return names


print(chain(["plant lettuce", "plant kale", "water"]))
print(chain(["plant lettuce", "plant KALE", "water"]))
```

The first name is the same in both lists. The second changed, because the text changed. The third changed **without anyone touching it**, because it carries the name of the second.

```svg alt="Three commits linked in a row. One letter was changed in the first. The old name of each is crossed out and a new one appears below" legenda="Follow the dot down: the first name goes into the sum for the second, and the second into the third."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="20" y="18" width="250" height="64" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(32 38) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="66" y="45" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Commit 1</text><text x="66" y="66" font-size="15" text-anchor="start" fill="#b9c5d2">someone changes a letter</text><g transform="translate(288 24) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16.555 3.843l3.602 3.602a2.877 2.877 0 0 1 0 4.069l-2.643 2.643a2.877 2.877 0 0 1 -4.069 0l-.301 -.301l-6.558 6.558a2 2 0 0 1 -1.239 .578l-.175 .008h-1.172a1 1 0 0 1 -.993 -.883l-.007 -.117v-1.172a2 2 0 0 1 .467 -1.284l.119 -.13l.414 -.414h2v-2h2v-2l2.144 -2.144l-.301 -.301a2.877 2.877 0 0 1 0 -4.069l2.643 -2.643a2.877 2.877 0 0 1 4.069 0" /><path d="M15 9h.01" /></g><text x="318" y="42" font-family="monospace" font-size="14" text-anchor="start" fill="#b9c5d2">9ad1</text><text x="318" y="68" font-family="monospace" font-size="14" text-anchor="start" fill="#facc15">41c7</text><path d="M316 37H352" stroke="#fb8b8b" stroke-width="2"/><path d="M100 82L100 101" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M100 110L94 99L106 99z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-0.0s" repeatCount="indefinite" path="M100 82L100 106"/></circle><text x="112" y="101" font-size="15" text-anchor="start" fill="#b9c5d2">the name goes into the sum</text><rect x="20" y="110" width="250" height="64" rx="9" fill="#3a1f31" stroke="#f472b6" stroke-width="2"/><g transform="translate(32 130) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="66" y="137" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">Commit 2</text><text x="66" y="158" font-size="15" text-anchor="start" fill="#b9c5d2">keeps the name of 1</text><g transform="translate(288 116) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16.555 3.843l3.602 3.602a2.877 2.877 0 0 1 0 4.069l-2.643 2.643a2.877 2.877 0 0 1 -4.069 0l-.301 -.301l-6.558 6.558a2 2 0 0 1 -1.239 .578l-.175 .008h-1.172a1 1 0 0 1 -.993 -.883l-.007 -.117v-1.172a2 2 0 0 1 .467 -1.284l.119 -.13l.414 -.414h2v-2h2v-2l2.144 -2.144l-.301 -.301a2.877 2.877 0 0 1 0 -4.069l2.643 -2.643a2.877 2.877 0 0 1 4.069 0" /><path d="M15 9h.01" /></g><text x="318" y="134" font-family="monospace" font-size="14" text-anchor="start" fill="#b9c5d2">5e08</text><text x="318" y="160" font-family="monospace" font-size="14" text-anchor="start" fill="#f472b6">b3f2</text><path d="M316 129H352" stroke="#fb8b8b" stroke-width="2"/><path d="M100 174L100 193" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M100 202L94 191L106 191z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-0.7s" repeatCount="indefinite" path="M100 174L100 198"/></circle><text x="112" y="193" font-size="15" text-anchor="start" fill="#b9c5d2">the name goes into the sum</text><rect x="20" y="202" width="250" height="64" rx="9" fill="#3a1f31" stroke="#f472b6" stroke-width="2"/><g transform="translate(32 222) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="66" y="229" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">Commit 3</text><text x="66" y="250" font-size="15" text-anchor="start" fill="#b9c5d2">keeps the name of 2</text><g transform="translate(288 208) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16.555 3.843l3.602 3.602a2.877 2.877 0 0 1 0 4.069l-2.643 2.643a2.877 2.877 0 0 1 -4.069 0l-.301 -.301l-6.558 6.558a2 2 0 0 1 -1.239 .578l-.175 .008h-1.172a1 1 0 0 1 -.993 -.883l-.007 -.117v-1.172a2 2 0 0 1 .467 -1.284l.119 -.13l.414 -.414h2v-2h2v-2l2.144 -2.144l-.301 -.301a2.877 2.877 0 0 1 0 -4.069l2.643 -2.643a2.877 2.877 0 0 1 4.069 0" /><path d="M15 9h.01" /></g><text x="318" y="226" font-family="monospace" font-size="14" text-anchor="start" fill="#b9c5d2">c770</text><text x="318" y="252" font-family="monospace" font-size="14" text-anchor="start" fill="#f472b6">08da</text><path d="M316 221H352" stroke="#fb8b8b" stroke-width="2"/><text x="20" y="294" font-size="15" text-anchor="start" fill="#e6edf3">The first changed, so every name changed.</text><text x="20" y="314" font-size="15" text-anchor="start" fill="#e6edf3">The codes in this drawing are invented.</text></svg>
```

The program simplifies the content of a commit, and the principle is the same. The practical consequence: there is no such thing as "editing an old commit". There is making another one, with another name, and remaking all those that follow. Alone, on your own computer, that troubles nobody. When other people already have the old names, it becomes a problem, which [aula:desfazer] explains.

The guarantee has a limit. The names show that something changed, not who changed it or whether the author's name is true. As you saw, authorship is a text field that anyone can fill in.

# quebre
## The dot in git add also chooses what you forgot
`git add .` is convenient and blind. It takes along a colleague's draft, the test file, the spreadsheet with people's names and, on the worst day, the file with the password. What has entered the history is still there after being deleted from the folder:

```shell rodar
git init -q workshop
cd workshop
echo "monthly spending" > accounts.txt
echo "safe: 0000" > secret.txt
git add .
git commit -q -m "Store the accounts"
rm secret.txt
git commit -q -a -m "Delete the secret"
ls
echo "In the previous commit:"
git show HEAD~1:secret.txt
```

The folder is clean, and the invented password is still one command away. `HEAD~1` is the commit before the last. If this ever happens with a real password, the first move is to tell someone and **change the password**; cleaning the history comes later. The order and the reason are in [aula:segredovazado].

A file called `.gitignore`, at the root of the project, lists what Git should leave aside. It helps with what is not tracked yet. For something already in a photo, it has no effect.

## A commit is not a backup
The album is in the hidden folder `.git`, inside your project. Whoever deletes the project folder deletes the album with it. A computer that breaks takes both. Until you send your commits somewhere else, a subject that begins when you work with the team, only one copy exists.

The misunderstanding has a historical root. Alberto Kummer Neto's dissertation, at the Federal University of Santa Maria in Brazil, recalls that these systems were born as a way to keep copies of code and later gained a history you can move through [@kummer2017, p. 21]. The two ideas stayed locked in the same command.

## Saving often and telling it well pull in opposite directions
Perez De Rosso and Jackson put a name to the discomfort. A commit serves two purposes: saving work and gathering changes that belong together. The first asks you to record early and often. The second asks you to wait until the subject is whole [@perezderosso2016, p. 297]. The two do not fit in one gesture.

Experienced people settle this in different ways. Some record drafts freely and tidy up before showing them. Others record only what is ready and accept the risk. For someone on an internship, this lesson suggests a middle way: small subjects, of half an hour to two hours. That way, "early" and "whole" almost coincide.

## When the machine records for you
An assistant that writes code also knows how to run `git add` and `git commit`. In one session it fixes five things and, if you let it, hands over a single bundle. While you are learning, the split can be this:

- **Ask the machine:** "Look at `git diff` and say how many subjects there are. List the files in each."
- **Check it yourself:** does its list have every file? Is there one you do not recognise? Do two subjects it separated depend on each other?
- **Do it yourself:** `git add` with the names written out, one by one, and the reading of `git diff --staged`.
- **Do not hand over yet:** the decision about what counts as a subject. That is what teaches you to see the parts of a piece of work.

The commit goes out under your name. Whoever asks about that line three months from now will ask you, and "it was the tool" is no answer. [aula:iacodigo] continues this conversation.

# agora
## Exercises
::: exercicio Read the letters
`git status --short` shows the four lines below. Say what goes in if you run `git commit` now, and what stays out.

```
A  diary.txt
 M accounts.txt
MM list.txt
?? photo.png
```
:::
::: solucao
In go `diary.txt`, which is new and was chosen, and the first part of the changes to `list.txt`. Left out are `accounts.txt`, which changed without being chosen, the second part of `list.txt`, and `photo.png`, which Git does not even track.
:::

::: exercicio One "and" too many
Say how many commits you would make in each case, and why.
1. Correct the price of a product and rename the price file.
2. Create the function that works out change and the test for that function.
3. Replace "Wenesday" with "Wednesday" in eight files.
:::
::: solucao
1. Two. The price may need to go back without undoing the name. There is another reason: if you rename a file and change much of it in the same commit, Git may treat the case as one file deleted and another created, and its story becomes hard to follow [@perezderosso2016, p. 295].
2. One. The test proves the function. Apart, one of the two commits makes no sense.
3. One. It is eight files and a single subject. Cutting by file would help nobody.
:::

::: exercicio Predict the photo
Without running it, say what the last command shows. Then run it and check.

```shell
git init -q choir
cd choir
echo "samba" > list.txt
git add list.txt
echo "choro" > list.txt
git commit -q -m "First list"
git show HEAD:list.txt
```
:::
::: solucao
```shell rodar
git init -q choir
cd choir
echo "samba" > list.txt
git add list.txt
echo "choro" > list.txt
git commit -q -m "First list"
git show HEAD:list.txt
```
It shows `samba`. The `>` replaced the content in the folder, and the chosen version stayed in staging. The word `choro` exists only in the folder.
:::

::: exercicio Separate two subjects
Create a repository with two files already recorded. Change both and create a third. Make two commits about different subjects and leave the third file out. Prove with a command that it stayed out.
:::
::: solucao
The route is that of the second program in "Watch it run". The proof can be `git status --short`, which shows the third with `??`, or `git ls-tree --name-only HEAD`, where its name does not appear. The second is stronger: it looks at the photo, not at the folder.
:::

::: exercicio Monday's conversation (spoken answer, two minutes)
You recorded, under your name, a file belonging to a colleague that was in the folder. Other people have already seen it and praised it. He does not know yet. What do you say, to whom and in what order?
:::
::: solucao
One point for each item, from 0 to 5:
1. You talk to the colleague **before** correcting it in public.
2. You state the fact without decoration: "your file went into my commit".
3. You ask what he prefers, with at least two ways out.
4. You tell the people who praised it whose work it is, through the same channel as the praise, if he agrees.
5. You say what has changed in how you work: reading `git diff --staged` and choosing by name.

Anyone who corrects it in public first and tells the colleague later settles the credit and takes the choice away from him. Anyone who only apologises in private leaves the praise in the wrong place.
:::

## Your week with commits, in minutes
| Day | What to do | Minutes |
|---|---|---|
| Monday | Create a repository for the course exercises and make the first commit | 10 |
| Tuesday | Before each commit, read `git diff --staged` under your breath | 5 |
| Wednesday | Cause an `MM` on purpose and explain the two letters | 10 |
| Thursday | Split in two a piece of work you would have done as one | 10 |
| Friday | Read the week's `git log --oneline` and mark the commits with an "and" | 5 |

# lembrar
## What is firm and what is under debate
**Firm:** what a commit stores, what the letters mean and how the name comes from the content. It is in the documentation, and you redid the sum.

**Measured, with limits:** mixing subjects happens in a small part of the changes, in five projects in a single language. Stumbling over staging happens even to people who use Git. That is 11 people.

**Practice of the author:** one subject per record, once it is proven.

::: debate Does the staging area help or get in the way?
Perez De Rosso and Jackson built a version of Git without it. The 11 people in the test found that version less trouble to learn. Some said they would miss staging [@perezderosso2016, p. 303]. Both reactions make sense: the waiting room is a burden for someone with one subject in the folder and worth gold to someone with three.
:::

::: debate Where should teaching begin?
Gerit Wagner and Laureen Thurner argue for starting with branches, which are parallel lines of work, and teaching the commit only afterwards. Their argument is that the overall map gives meaning to the commands [@wagner2025, p. 5 and 6]. It is the experience of people who teach, with no comparison group. This course does the opposite: you record your own work now and meet branches when there is another person working on the same project, in [aula:branch]. The price of our choice is using the word `HEAD` for a while without seeing the whole map.
:::

## What grows in you with this subject
**Delivery** grows. Someone who records by subject can say, on any day, what is ready and what is not. Care for **people** grows too: a commit has an owner, and looking at what you record is a way of respecting the work that shares the folder with yours.

## One step up
**At the junior step**, the history stops being yours alone. Someone will read your commits in order to approve your change, and the cut into subjects becomes a kindness to the reader.

**Whoever is in charge** sees that Friday differently. Two people shared one computer and one folder, and the demand was "leave everything stored before you go". A request like that produces a commit called `everything`. A second machine, or one folder per intern, would have cost less than the Monday mornings.
