# ideia
## A branch keeps files apart, and it also keeps people apart
The Miramar Line is an invented suburban railway with 22 stations and one Lost Property desk. Whatever people leave on a seat ends up there: umbrellas, rucksacks, dentures, a guitar. Five people look after the system that records the items and searches for their owners.

| Who | What they do | What they fear most |
|---|---|---|
| **Jovelina** | a junior for four months | showing ugly code |
| **Dorival** | has programmed for six years, picks up what the desk asks for | doing work that ends in the bin |
| **Eleutério** | the longest-serving, reviews almost everything | being the person who holds others up |
| **Marlúcia** | an intern who started in February | asking what everyone already knows |
| **Filomena** | coordinates the team | hearing about the delay on Friday |

On the other side is **Benvinda**, who has served at the desk for seventeen years.

On 1 March, Jovelina was given her biggest task so far: when an item matches a search, send its owner a message. She created a branch called `notice` and worked on it for ten days. She broke nothing that belonged to anyone. She also told nobody what was in there.

The branch did both things. The first is its job. The second is the hidden subject of this lesson.

::: definicao A branch, read in two ways
**To Git**, a branch is a name that points to a commit and moves when you make another one. **To the team**, a branch is work that exists and that the others do not have yet. The first reading costs almost nothing. The second gets dearer every day.
:::

## The name is light; the distance is what weighs
Git's glossary says that a branch is a line of development, that its most recent commit is the tip, and that a name marks the tip and moves forward with the work [@gitglossary]. Notice what the sentence leaves out: it says nothing about a copy. Creating a branch does not duplicate the project. You will check this in "Watch it run", by counting the stored objects before and after.

A common confusion starts here. If creating one is so cheap, keeping one looks cheap too. Yet the price of a branch is not in its name. It is in how far the main line has moved without it, and in how much work nobody has seen.

```svg alt="Three commits in a row. The main label points to the second, and the notice label moves on to the third" legenda="The labels are the branches. The pink one moves on when a commit is made; the blue one stays put."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#b9c5d2">each circle is a commit</text><path d="M75 120L185 120" stroke="#b9c5d2" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M200 120L315 120" stroke="#b9c5d2" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="70" cy="120" r="15" fill="#1c2530" stroke="#b9c5d2" stroke-width="3"/><text x="70" y="125" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">1</text><circle cx="190" cy="120" r="15" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><text x="190" y="125" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">2</text><circle cx="320" cy="120" r="15" fill="#3a1f31" stroke="#f472b6" stroke-width="3"/><text x="320" y="125" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">3</text><rect x="140" y="168" width="100" height="32" rx="7" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(147 174) scale(0.833)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="173" y="190" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">main</text><path d="M190 168L190 147" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M190 138L196 149L184 149z" fill="#6aaeff"/><g class="move"><rect x="268" y="48" width="108" height="32" rx="7" fill="#3a1f31" stroke="#f472b6" stroke-width="2"/><g transform="translate(275 54) scale(0.833)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M5 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M15 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M7 8l0 8" /><path d="M9 18h6a2 2 0 0 0 2 -2v-5" /><path d="M14 14l3 -3l3 3" /></g><text x="301" y="70" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">notice</text><path d="M320 80L320 93" fill="none" stroke="#f472b6" stroke-width="2.5"/><path d="M320 102L314 91L326 91z" fill="#f472b6"/><animateTransform attributeName="transform" type="translate" dur="5s" repeatCount="indefinite" keyTimes="0;.35;.65;1" values="-130 0;0 0;0 0;-130 0"/></g><text x="200" y="232" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">new commit: only one name moves</text><text x="200" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">no file was copied</text></svg>
```

## What stays with the neighbouring lessons
When both sides change the same line, the story is [aula:conflito]. Asking someone to read the branch is [aula:pr]. Splitting a branch that has grown too big is [aula:prpequeno]. Choosing the branching flow for a whole team is a decision for people who already run the system, and it lives in [aula:trunk]. Here we stay with one branch, yours, from its creation to the day its name is deleted.

# imagine
## The test bus has passengers, and your branch has none
The bus picture gets one important point right: people on the usual route never notice the trial. A mistake on the new route delays nobody.

It misleads on another. The test bus runs in the street, with people on board. On the first day, somebody complains that the stop is a long way from the gate. A branch kept on your computer has no passengers. You can go round the wrong route ten times, and the whole city still thinks there is no trial at all.

You are the one who gives the branch its passengers, when you publish it. That is a separate act from programming, and almost nobody teaches that it exists.

# preveja
## We predict that the team knows what we are working on
At the meeting every morning, Jovelina said: "still on the notice, nearly done". To her, that covered everything. To the others, it did not say whether it was a text message or an email, whether the wording existed, whether it needed an hour or a week.

Georgios Gousios, Margaret-Anne Storey and Alberto Bacchelli asked 645 people who contribute to open projects how they prepare. Before starting, most look for similar work that somebody has already done. Once the code is ready, most say they do **not** look again. And while they work, they rarely tell the team what they intend to change. The authors call this a paradox: each person finds it important to know what is going on in the project, and few spend time so that others know too [@gousios2016, sections 4 and 5.1].

These are people from open projects, who often do not know one another, and they reported what they do in a questionnaire. A team of five in the same room should do better. Jovelina's team did not.

## We predict that twin branches only happen to careless people
The name for it is a duplicate pull request: two people deliver the same improvement without knowing about each other. A group led by Zhixing Li studied the matter in 26 well-known GitHub projects. Duplicates use up the time of those who write, those who review and the machines that run the tests. They appear more among people with less experience, and in tasks that were already recorded, in plain sight [@li2022]. In Brazil, Cleyciane Lima and Daricélio Soares looked at almost 50,000 requests from six projects and also saw inexperience among the features that go with duplicates [@lima2022]. We read the abstracts of these two studies.

"Less experience" does not mean "less careful". One possible reading, which belongs to this lesson: a newcomer feels more embarrassed to say they have started, and knows fewer people to ask. So the remedy is not to pay more attention. It is to make telling cheap.

## What Jovelina predicted on the Thursday
On 4 March, at 5.40 pm, Dorival wrote in the team channel: "Benvinda has asked again for a notice to people who lost something. Is anyone on it? If not, I'll start on Monday."

Jovelina read it on Friday, at 8.10 am. She typed "I am, nearly done". She looked at her own code, saw three functions with makeshift names and a failing test, and thought about what Dorival would say if he asked to see it. She deleted the message. She would finish over the weekend and reply on Monday with everything tidy.

Before you read the next part, predict: who pays for that deleted message, and how much?

# rodar
## Creating two branches stored nothing new
The program counts how many objects Git holds before and after creating two branches. Then it lists where each name points.

```shell rodar
git init -q lost && cd lost
echo "black umbrella" > items.txt
git add . && git commit -q -m "first item"
before=$(git count-objects | cut -d' ' -f1)
git branch notice
git branch photos
after=$(git count-objects | cut -d' ' -f1)
echo "objects: $before before, $after after"
list='%(refname:short) points to %(objectname:short)'
git for-each-ref --format="$list"
echo "you are on: $(git symbolic-ref --short HEAD)"
git switch -q notice
echo "blue rucksack" >> items.txt
git commit -q -am "second item"
git for-each-ref --format="$list"
```

Three objects before, three after. All three names point to the same commit. When a new commit is made on `notice`, only that name moves. `HEAD` is the word Git uses for "where you are". It nearly always holds the name of a branch, and that is how a commit knows which name to push forward.

## Measure the distance with two numbers
"My branch is behind" is a feeling. Git gives you the measurement: how many commits you have that `main` lacks, and how many it has that you lack.

```shell rodar
git init -q lost && cd lost
step() {
  echo "$1" > "$1.txt"; git add .; git commit -q -m "$1"
}
count() {
  set -- $(git rev-list --left-right --count main...notice)
  echo "notice: $2 ahead, $1 behind"
}
step base
git switch -q -c notice; step wording; step hours
git switch -q main; step label; step search; step photo
count
git switch -q notice
git merge -q -m "bring main into the branch" main
count
git switch -q main
git merge -q --ff-only notice
count
```

At the first measurement, the branch has two commits of its own and is three behind. It then **receives** `main`, inside the branch itself. It ends up three ahead, because the merge is also a commit, and zero behind. Finally, `main` receives the branch without creating anything: only the name moves forward.

Keep the order in mind. First the branch receives the main line, and you sort out the surprises there, on your own, with the tests at hand. Only then does the main line receive the branch.

## Ten days in the dark, day by day
On paper, Jovelina's branch looked like this. The middle column is the program's second number.

| Day | Commits behind `main` | What happened outside the branch |
|---|---|---|
| Mon 1 | 2 | Jovelina creates `notice` |
| Thu 4 | 8 | Dorival asks in the channel |
| Fri 5 | 10 | she deletes her reply |
| Tue 9 | 15 | Dorival finishes his version, in two days |
| Wed 10 | 18 | Dorival's version goes into `main` |
| Fri 12 | 23 | the desk has been using the notice for two days |

```svg alt="Jovelina spends ten days on an unpublished branch. Dorival asks on the 4th, rebuilds the work on the 8th and 9th and merges on the 10th. Below, the commits missing from her branch climb from 2 to 23" legenda="Read from top to bottom. The yellow arrow is the question that got no answer. The bars are the distance from main."
<svg viewBox="0 0 400 384" font-family="system-ui"><rect width="400" height="384" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">Jovelina</text><rect x="18" y="36" width="352" height="40" rx="9" fill="#3a1f31" stroke="#f472b6" stroke-width="2"/><g transform="translate(26 44) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="60" y="61" font-size="15" text-anchor="start" fill="#e6edf3">ten days on the branch, unpublished</text><text x="14" y="104" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Dorival</text><rect x="126" y="112" width="30" height="40" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(129 120) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><rect x="198" y="112" width="66" height="40" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(219 120) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 8l-4 4l4 4" /><path d="M17 8l4 4l-4 4" /><path d="M14 4l-4 16" /></g><rect x="270" y="112" width="30" height="40" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(273 120) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M5 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M15 12a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M7 8l0 8" /><path d="M7 8a4 4 0 0 0 4 4h4" /></g><text x="141" y="172" font-size="15" text-anchor="middle" fill="#facc15">asks</text><text x="231" y="172" font-size="15" text-anchor="middle" fill="#6aaeff">rebuilds</text><text x="314" y="172" font-size="15" text-anchor="middle" fill="#34d399">goes in</text><g class="move"><path d="M141 112L141 87" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 4"/><path d="M141 78L147 89L135 89z" fill="#facc15"/><animate attributeName="opacity" dur="4s" begin="-0s" repeatCount="indefinite" values="1;.45;1"/></g><text x="14" y="204" font-size="15" text-anchor="start" fill="#b9c5d2">commits missing from her branch</text><rect x="19" y="320" width="28" height="8" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="33" y="312" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">2</text><text x="33" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">1</text><rect x="55" y="312" width="28" height="16" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="69" y="304" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">4</text><text x="69" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">2</text><rect x="91" y="308" width="28" height="20" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="105" y="300" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">5</text><text x="105" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">3</text><rect x="127" y="296" width="28" height="32" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="141" y="288" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">8</text><text x="141" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">4</text><rect x="163" y="288" width="28" height="40" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="177" y="280" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">10</text><text x="177" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">5</text><rect x="199" y="276" width="28" height="52" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="213" y="268" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">13</text><text x="213" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">8</text><rect x="235" y="268" width="28" height="60" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="249" y="260" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">15</text><text x="249" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">9</text><rect x="271" y="256" width="28" height="72" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="285" y="248" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">18</text><text x="285" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">10</text><rect x="307" y="248" width="28" height="80" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="321" y="240" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">20</text><text x="321" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">11</text><rect x="343" y="236" width="28" height="92" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="357" y="228" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">23</text><text x="357" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">12</text><path d="M14 328L386 328" stroke="#b9c5d2" stroke-width="2" fill="none" stroke-linecap="round"/><text x="200" y="372" font-size="15" text-anchor="middle" fill="#b9c5d2">working days in March</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="8s" begin="-0s" repeatCount="indefinite" path="M20 328L380 328"/></circle></svg>
```

On Monday the 15th, Jovelina opened her request for review. Thirty-one commits. The first line of Eleutério's reply was a question: "Did you see that this already exists?"

## Who was right about what
Nobody there acted in bad faith, and each of them holds a piece of the bill.

- **Dorival** asked before starting and waited three days. He spent two days on the notice and then watched the team debate whether his or hers would stay. "I did ask," he said. That is true.
- **Jovelina** worked for ten days on something more complete. Her notice sent nothing between 10 pm and 7 am, and it let people opt out. Dorival's sent messages at any hour.
- **Eleutério** had asked "all well with the notice?" three times and accepted "nearly done" three times. He never asked to see it.
- **Benvinda** only wanted the owner of the guitar to know that the guitar was there.

There were three ways out. Replacing Dorival's version with Jovelina's would give more features and stop, for days, a notice that already worked. Throwing hers away would be quick and would wipe out two good ideas. The team chose the one in the middle: Dorival's version stays live, and Jovelina carries the quiet hours and the opt-out into it, in two small branches.

The choice had a price. Most of her ten days of work went unused. She heard this in front of four people, with her head down, and spent the afternoon thinking she was not cut out for the job. On Wednesday the two small branches went into `main`. On Thursday, a message that would have gone out at 11 pm went out at 7 am.

What she learnt was not "program faster". It was that one sentence on the Friday, "I'm on it, it's ugly, this is missing", would have cost a minute of embarrassment and saved Dorival two days.

# linhas
## When merging only moves the name
The result you saw at the second measurement, `0 behind`, has a reason that fits on half a page. It is worth understanding, because it also explains when a branch is safe to delete.

Call $A(x)$ the set made of commit $x$ and all those that came before it, following the parents. These are the commits you can **reach** from $x$. If $y$ is in $A(x)$, then everything you can reach from $y$ you can also reach from $x$: you walk a little further back along the same path.

::: teorema Zero behind means the name can move forward alone
Let $m$ be the tip of `main` and $r$ the tip of the branch. Moving the name `main` from $m$ to $r$ makes no commit vanish from `main` if, and only if, the branch is zero commits behind.
:::

::: demonstracao
"Zero behind" means that there is no commit in $A(m)$ outside $A(r)$; in other words, $A(m) \subseteq A(r)$. Once the name has moved, `main` reaches $A(r)$. If $A(m) \subseteq A(r)$, everything it used to reach is still there. If not, some commit in $A(m)$ lies outside $A(r)$, and `main` no longer reaches it.
:::

That is why Git calls this move a *fast-forward* and does it without creating a commit [@gitglossary]. When the branch is behind, moving the name would lose other people's work. In that case the merge needs a new commit, with two parents.

## The `main` on your computer is a memory
So far, everything has happened in a single folder. At work there are at least three copies: the server's, yours and Dorival's. When you create a branch from `main`, it starts from **your** `main`, which may be old.

The program imitates this with two folders and a pretend server.

```shell rodar
git init -q --bare server.git
git clone -q server.git jovelina 2> /dev/null
cd jovelina
echo "umbrella" > items.txt; git add .
git commit -q -m "base"; git push -q origin main
cd ..; git clone -q server.git dorival; cd dorival
echo "notice" > notice.txt; git add .
git commit -q -m "Dorival's notice"; git push -q origin main
cd ../jovelina
behind() { git rev-list --count "main..$1"; }
echo "before fetching: $(behind origin/main) behind"
git fetch -q
echo "after fetching: $(behind origin/main) behind"
[ -f notice.txt ] || echo "notice.txt is not here yet"
git merge -q --ff-only origin/main
echo "and now? $(ls notice.txt)"
```

Before fetching, Git answered "0 behind", and Dorival's work was already on the server. Git did not lie. It compared with `origin/main`, which is the **latest news** your folder had of the server. `git fetch` updates the news without touching your files. `git merge` or `git pull` brings in the content.

This changes two habits. Before creating a branch, fetch. And when you measure the distance, measure to `origin/main`, and not to your own `main`. Jovelina measured once, on Thursday the 11th. It said zero. She had not fetched for nine days.

The opposite direction needs a gesture too. Your branch only reaches the server with `git push -u origin notice`. The `-u` makes Git remember the link, and from then on `git push` alone will do. Until you send it, the branch does not exist for anyone. And if the computer breaks, it does not exist for you either.

## Deleting the name does not delete the work, most of the time
The same idea answers a frightening question: "if I delete the branch, do I lose the code?"

::: teorema When deleting a name is safe
Deleting the name of a branch whose tip is $r$ leaves no commit unreachable if, and only if, $r$ can be reached from another name.
:::

::: demonstracao
If another name reaches $r$, it also reaches everything in $A(r)$, and nothing is lost. If no other name reaches $r$, then commit $r$ itself is left with no path to it.
:::

The command `git branch -d` makes a check of this kind: it requires the branch to be fully inside the remote branch it follows or, if there is none, inside the place where you are. The capital `-D` is the same command without the check [@gitbranch]. If `-d` refuses, do not reach for the capital letter by reflex. It has told you that some commits exist only there.

And if you already have? Watch.

```shell rodar
git init -q lost && cd lost
step() {
  echo "$1" > "$1.txt"; git add .; git commit -q -m "$1"
}
step base
git switch -q -c notice; step wording; step hours
git switch -q main
git branch -d notice 2> /dev/null || echo "-d: Git refused"
git branch -q -D notice && echo "-D: Git obeyed"
echo "--- where you have been:"
git reflog --format='%gd  %gs'
git branch notice 'HEAD@{1}'
echo "--- the branch is back:"
git log --format='%s' notice
```

The **reflog** is the diary of where you have been on this computer. `HEAD@{1}` is "where I was one step ago". A `git branch` with that address puts the name back. It happened to Marlúcia in April, and it took four minutes, because Jovelina already knew the command.

```svg alt="At the top, main and notice reach their commits. Below, without the name notice, two commits are dashed, and the reflog still points to them" legenda="Deleting the name does not delete the circles. It removes the path to them. The local diary keeps the address for a while."
<svg viewBox="0 0 400 360" font-family="system-ui"><rect width="400" height="360" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#b9c5d2" font-weight="700">1. two names</text><path d="M60 70L140 70" stroke="#b9c5d2" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M140 70L220 104" stroke="#f472b6" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M220 104L300 104" stroke="#f472b6" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="60" cy="70" r="15" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><circle cx="140" cy="70" r="15" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><circle cx="220" cy="104" r="15" fill="#3a1f31" stroke="#f472b6" stroke-width="3"/><circle cx="300" cy="104" r="15" fill="#3a1f31" stroke="#f472b6" stroke-width="3"/><rect x="170" y="38" width="92" height="32" rx="7" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(177 44) scale(0.833)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="203" y="60" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">main</text><path d="M155 62L170 56" stroke="#6aaeff" stroke-width="2" fill="none" stroke-linecap="round"/><text x="322" y="96" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">notice</text><path d="M14 140L386 140" stroke="#334155" stroke-width="2" fill="none" stroke-linecap="round"/><text x="14" y="170" font-size="15" text-anchor="start" fill="#b9c5d2" font-weight="700">2. one name deleted</text><path d="M60 212L140 212" stroke="#b9c5d2" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M140 212L220 246" stroke="#b9c5d2" stroke-width="2" fill="none" stroke-linecap="round" stroke-dasharray="5 5"/><path d="M220 246L300 246" stroke="#b9c5d2" stroke-width="2" fill="none" stroke-linecap="round" stroke-dasharray="5 5"/><circle cx="60" cy="212" r="15" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><circle cx="140" cy="212" r="15" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><g class="move"><circle cx="220" cy="246" r="15" fill="#1c2530" stroke="#b9c5d2" stroke-width="3" stroke-dasharray="5 5"/><circle cx="300" cy="246" r="15" fill="#1c2530" stroke="#b9c5d2" stroke-width="3" stroke-dasharray="5 5"/><animate attributeName="opacity" dur="4s" begin="-0s" repeatCount="indefinite" values="1;.45;1"/></g><rect x="170" y="180" width="92" height="32" rx="7" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(177 186) scale(0.833)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="203" y="202" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">main</text><path d="M155 204L170 198" stroke="#6aaeff" stroke-width="2" fill="none" stroke-linecap="round"/><text x="322" y="241" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">no</text><text x="322" y="260" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">name</text><rect x="14" y="284" width="372" height="62" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(26 303) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><text x="60" y="310" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">the reflog still knows the way</text><text x="60" y="332" font-size="15" text-anchor="start" fill="#b9c5d2">on this computer only, for a while</text><path d="M300 284L300 273" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M300 264L306 275L294 275z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0s" repeatCount="indefinite" path="M300 284L300 266"/></circle></svg>
```

The diary has limits. It is local: it does not help someone who deleted the folder. And it expires: by default, records of commits that no name reaches may be cleared after 30 days [@gitgc]. Work that never became a commit is not in it.

## The commit ended up on `main`
The short part showed the mistake. Here is the repair, for when you notice **before sending** it to the server:

```shell rodar
git init -q lost && cd lost
step() {
  echo "$1" > "$1.txt"; git add .; git commit -q -m "$1"
}
step base; step label
step "notice test"
git branch notice
git reset -q --hard HEAD~1
echo "main:"; git log --format='  %s' main
echo "notice:"; git log --format='  %s' notice
```

The order protects you. First the new name, `notice`, holds on to the commit. Only then does `main` step back. With the two lines swapped, the commit would be left without a name, and you would depend on the reflog. `git reset --hard` also throws away changes that are not yet a commit: run `git status` first. The differences between the ways of undoing are in [aula:desfazer]. If the commit has already been sent, stop and call someone, because other people may have built on it.

## The branch sheet, filled in
After the 15th, the team agreed on a four-line sheet. It goes in the description of the request for review, opened as a **draft** on the first day. On GitHub, a draft cannot be merged, and it serves to show work in progress without formally asking for a review [@ghpr].

| Line | Example from the `quiet` branch |
|---|---|
| What will change for the people who use it | a message after 10 pm waits until 7 am |
| What already works | it holds the message; the 11 pm test passes |
| What is ugly or missing | makeshift names; I don't know what to do about time zones |
| What I want from you now | only this: does the 7 am rule hold on Sundays? |

And the same sheet, blank, for you to copy:

| Line | Your branch |
|---|---|
| What will change for the people who use it | |
| What already works | |
| What is ugly or missing | |
| What I want from you now | |

The third line is the hardest to write and the one that protects you most. Someone who reads "makeshift names" will not spend a comment on the names. And you stop carrying the embarrassing part on your own.

```svg alt="Three rising steps: day 1, publish with the sheet; day 2, tell in one line; day 3, ten minutes to cut" legenda="Each step is a small gesture. The third happens only if the branch is still open."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#b9c5d2">how long has the branch been open?</text><rect x="14" y="212" width="116" height="104" rx="8" fill="#3a1f31" stroke="#f472b6" stroke-width="2"/><g transform="translate(26 224) scale(1.08)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="60" y="243" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">day 1</text><text x="26" y="274" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">publish</text><text x="26" y="296" font-size="15" text-anchor="start" fill="#b9c5d2">with the sheet</text><rect class="move" x="14" y="212" width="116" height="104" rx="8" fill="none" stroke="#f472b6" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.167;0.333;1" values="0;1;0;0"/></rect><rect x="142" y="146" width="116" height="170" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(154 158) scale(1.08)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="188" y="177" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">day 2</text><text x="154" y="208" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">tell</text><text x="154" y="230" font-size="15" text-anchor="start" fill="#b9c5d2">one line</text><rect class="move" x="142" y="146" width="116" height="170" rx="8" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.333;0.5;0.667;1" values="0;0;1;0;0"/></rect><rect x="270" y="80" width="116" height="236" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(282 92) scale(1.08)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="316" y="111" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">day 3</text><text x="282" y="142" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">cut</text><text x="282" y="164" font-size="15" text-anchor="start" fill="#b9c5d2">ten minutes</text><rect class="move" x="270" y="80" width="116" height="236" rx="8" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.667;0.833;1" values="0;0;1;0"/></rect></svg>
```

The agreement has three dates. On the **first day**, the branch is published, even with a single commit. On the **second**, one line says what has moved. On the **third**, if it is still open, there are ten minutes of conversation about how to cut what is left. The third-day conversation is not a telling-off: it is when two heads find a piece that can already go in.

This is the script that Jovelina and Dorival use on the third day. Five questions, in this order:

1. "If you stopped now, what would the people who use it already gain?"
2. "What in that piece still prevents a merge today?"
3. "Does the rest depend on it, or can it come in another branch?"
4. "Is anyone waiting for this, or working in the same place?"
5. "What do you want me to read, and what do you not?"

The listener does not take the keyboard. The last question hands control of the conversation back to the person who wrote the code. The first time, with the `quiet` branch, the answer to question 1 was "nothing". The answer to question 3 showed that time zones could wait, because the whole Miramar Line lives in the same one. The branch went into `main` that afternoon. Dorival was tempted to say "leave it, I'll finish it". He held back, and that too is something you learn.

Three days is this team's choice, and not a number from science. DORA, a group that researches software delivery, recommends no more than three active branches and merging at least once a day [@doratbd]. A team that is starting out may not have tests fast enough for that. Choose a number, write it down and look at it again in a month.

# quebre
## What passes through the branch's wall
A branch isolates commits. A great deal slips underneath.

```shell rodar
git init -q lost && cd lost
echo "black umbrella" > items.txt
git add . && git commit -q -m "first item"
git switch -q -c notice
echo "draft of the notice" >> items.txt
git switch main 2>&1
echo "last line: $(tail -1 items.txt)"
```

Jovelina went back to `main`, and the draft came with her. The `M` in the output is the warning: a file has been modified. A change without a commit belongs to your folder, and not to the branch. Git refuses the switch only when it would make you lose something [@gitswitch]. So before changing branches, make a commit, even one titled "draft: notice still has no test".

Other things a branch does not separate:

- **The test database.** If your branch changes a table and everyone uses the same database, you have broken the others without merging anything.
- **Files that Git ignores**, such as settings and generated results. They stay in the folder when you switch.
- **The real message.** A test on the `notice` branch that uses the real service sends a message to a real person. The owner of the guitar does not know what a branch is.

## The fear of merging grows by itself
Martin Fowler describes a loop in teams that have been through bad merges. Out of fear, they merge less often. Merging less, each merge gets bigger and worse. The fear grows [@fowlerbranching]. Jovelina's loop was similar, with embarrassment in place of fear. The bigger the branch grew, the more finished she thought it had to be before anyone saw it. And the bigger it grew.

In large companies, the delay appears even with no embarrassment at all. Christian Bird and Thomas Zimmermann simulated the removal of the branches that cost a lot and protected little in the development of Windows. Each change would have saved 8.9 days of waiting, with 0.04 extra conflicts on average [@bird2012]. We read the abstract. It is an enormous project, with branches for entire teams, and not a team of five. The direction still helps: separation has a cost even when nobody makes a mistake.

::: limite Isolation has value too
The same research group compared parts of Windows Vista and Windows 7 and found that the way branches are organised goes together with quality. The worst situation was that of branches that do not follow the way people are organised [@shihab2012, abstract]. The useful question is not "are branches good or bad?". It is "does this branch separate people who need to talk?".
:::

## When showing early gets in the way
The new agreement almost died in its second week. Marlúcia published her first draft at 10 am. By 11 there were eight comments: names, spaces, a better way to write a loop. None answered what she had asked. In the afternoon, she told Jovelina that she would rather finish at home and show it when it was done.

There is research on Marlúcia's side. Ethan Bernstein followed a mobile phone factory in China. Four assembly lines were surrounded by a curtain, and 28 stayed in full view. The four got as far as producing 10% to 15% more after the first week and kept ahead for the remaining five months of the experiment [@bernstein2012, results section]. When watched, people spent effort hiding the adjustments they made. Behind the curtain, they could experiment.

It looks like an argument against a draft on the first day. Look at the detail that changes the conclusion: the curtain went round the **whole line**. Inside, the adjustments became more visible to colleagues. The privacy belonged to the group, and not to each person [@bernstein2012, section on what changed on the lines].

The translation to a software team belongs to this lesson, and a factory is not a repository. It suggests two rules. The draft is for the people who work with you, and not a dashboard for the directors. And, inside it, the fourth line of the sheet is what counts.

**The rule Jovelina proposed:** on a draft, people comment only on what the person asked. The exception is risk: passenger data exposed, real messages being sent, a key in the code. The rest waits for the request for review. Eleutério thought he would lose the chance to correct things early, and he was partly right: two design problems surfaced only at the end. The team accepted that price so that drafts would go on existing.

```svg alt="At the top, three isolated people, each behind their own curtain. Below, one curtain around all three, who can see each other" legenda="The dashed line is the curtain. The factory in the study looks like the lower picture."
<svg viewBox="0 0 400 358" font-family="system-ui"><rect width="400" height="358" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">each person behind their own</text><rect x="24" y="44" width="104" height="84" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><g transform="translate(58 66) scale(1.5)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><rect x="148" y="44" width="104" height="84" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><g transform="translate(182 66) scale(1.5)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><rect x="272" y="44" width="104" height="84" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><g transform="translate(306 66) scale(1.5)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="200" y="152" font-size="15" text-anchor="middle" fill="#b9c5d2">nobody sees anybody, not even who could help</text><path d="M14 172L386 172" stroke="#334155" stroke-width="2" fill="none" stroke-linecap="round"/><text x="14" y="202" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">a single one, around the team</text><rect x="24" y="218" width="352" height="100" rx="12" fill="#12302a" stroke="#34d399" stroke-width="3" stroke-dasharray="7 5"/><g transform="translate(58 248) scale(1.5)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><g transform="translate(182 248) scale(1.5)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><g transform="translate(306 248) scale(1.5)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><path d="M104 266L174 266" stroke="#34d399" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M228 266L298 266" stroke="#34d399" stroke-width="3" fill="none" stroke-linecap="round"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M104 266L174 266"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-1s" repeatCount="indefinite" path="M298 266L228 266"/></circle><text x="200" y="342" font-size="15" text-anchor="middle" fill="#b9c5d2">inside, all is visible; outside, what was agreed</text></svg>
```

## What to ask of the machine, and what not to hand over
An AI assistant creates, merges and deletes branches for you. While you are still learning, keep three uses apart.

**Ask it to explain.** Paste the output of `git status` or `git log --oneline --graph --all` and ask: "which branch am I on, what has no commit yet, and what does `main` have that I don't?". Before you read the answer, write your own. Then check with `git rev-list --left-right --count main...HEAD`. If the two disagree, Git decides.

**Ask for the sheet, and correct it.** It reads the changes and proposes the first two lines. The third and fourth are yours: the machine does not know what embarrasses you or what you want to ask.

**Do not hand over the scissors.** `reset --hard`, `branch -D`, `push --force` and `clean` delete or rewrite. If the assistant proposes one of them, stop, say out loud what will vanish, and first keep a name: `git branch spare`. It takes a second and holds everything that already has a commit. What has none, it does not hold.

There is one new thing to watch. Some assistants work on several branches at once. Ten branches opened in an afternoon are ten things that somebody on the team will have to read. Telling people what you have started has become more important, and not less. How to divide work between assistants is the subject of [aula:iaparalelo].

# agora
## Exercises
Give yourself 0 to 5 on each one, using the criteria that come with the solution.

::: exercicio 1. The two numbers
`main` has commits A, B, C, D. The `search` branch left from B and has E and F. (a) How many ahead and how many behind is it? (b) Can `main` receive the branch by moving the name alone? (c) You bring `main` into the branch. What are the numbers now?
:::

::: solucao
(a) Two ahead, E and F, and two behind, C and D. (b) No: C and D would vanish from `main`. (c) Three ahead, because the merge commit counts too, and zero behind. **Marks:** 2 for (a), 1 for (b) with the reason, 2 for (c). If you answered "two ahead" in (c), you forgot the merge: take 1 off.
:::

::: exercicio 2. Save the branch
Dorival deleted the `photos` branch with `-D` ten minutes ago. Since then he has changed branch once and made one commit. Write the steps to recover the work, and say in which case it would not work.
:::

::: solucao
Run `git reflog`, find the last line where he was on `photos`, and create the name again with `git branch photos` followed by the code of that commit. The number between braces will not be 1, because he has moved since: read the description instead of memorising the number. It would not work if the work had never become a commit, if the folder had been deleted, or if he waited for months. **Marks:** 2 for the reflog, 1 for creating the name from the right commit, 2 for the limits (1 for each, up to 2).
:::

::: exercicio 3. The 8.10 message
Write the reply that Jovelina should have sent Dorival on the Friday. Up to four sentences. She may not lie about the state of the code.
:::

::: solucao
One version: "I've been on it since Monday, on the `notice` branch, which I have now published. It already sends the message; quiet hours are missing, and one test is failing. The code is still ugly. If Benvinda needs it before Wednesday, could you help me separate the part that is already usable?" **Marks:** 1 for saying she is doing it, 1 for saying where to look, 1 for the true state, including what fails, 1 for a question or offer that Dorival can answer, 1 for apologising no more than once. "Nearly done" without an explanation scores zero on the third point.
:::

::: exercicio 4. Spoken, with someone
Ask someone to play Eleutério. They ask: "all well with the branch?". You have one minute to answer without using "nearly", "only needs" or "done". Record it, or ask them to note down what they understood.
:::

::: solucao
A good answer leaves the other person able to say three things: what already works, what is missing, and whether you need them. **Marks:** 1 for each of the three they can repeat, 1 if you named a risk to the date, 1 if it fitted into a minute. If all they can repeat is "it's going well", the score is zero, and that teaches more than a five.
:::

## The week ahead, in minutes
| Day | Action | Minutes |
|---|---|---|
| Monday | publish the branch as a draft, with the sheet | 8 |
| Tuesday | one line on what has moved; bring `main` in | 10 |
| Wednesday | ten minutes with someone: what can already go in? | 10 |
| Thursday | list your branches and delete those that have gone in | 5 |
| Friday | note down what you almost didn't tell anyone this week | 5 |

For Thursday, `git branch --merged main` lists the branches that are already entirely in `main`. They can be deleted with `-d`.

# lembrar
## What grew in Jovelina
It was not the list of commands. It was **autonomy**, which changed meaning. In March, being autonomous meant not bothering anyone. In April, it meant that the team knew where she was without having to ask. The other thing was **people**: when Marlúcia wanted to hide her draft, Jovelina was the one who changed the rule, because she knew what it was like on that side.

## One step up
**A mid-level developer** reads the story and looks for the cut. The notice fitted into three branches: send the message, respect the hours, allow people to stop. The first would have been live on the third day. Choosing that order before starting is work for the next step, and [aula:prpequeno] already begins to teach it.

**A director** looks at the "nearly done" repeated three times. A junior who hides code for ten days has learnt, somewhere, that showing something ugly costs dearly. If the last person who did so was met with a joke, the management caused part of those ten days. The director's question is "what happened here the last time somebody showed something unfinished?".

## What is firm and what belongs to the lesson
**Firm:** what Git does with names, commits and the reflog, which you ran and which the documentation describes. **An indication:** long branches and hidden work cost dearly; the studies come from open projects and one enormous company, and for four of them we read only the abstract. **From the lesson:** the four-line sheet, the three days and the rule about drafts. They are practices to try out, and not results.

In this search we found no study that measured the effect of publishing a draft on the first day in small teams. If you would like to help, spend a month noting the age of each branch and how many times somebody said "I didn't know you were on that".

## If you keep three sentences
A branch is a name, and the distance is what weighs. Bring `main` into the branch before you take the branch to `main`. Work that nobody can see has not started yet, for the people who depend on it.
