# ideia
## A file with nine comments, and a clean-up
Travessia do Canal is a fictional ferry company. Two boats carry cars and lorries from one bank to the other, eight times a day. A small program says where each vehicle goes, so that the ferry does not lean to one side.

Caíque, a junior for three months, opened that program's file one Monday. He found this:

```python
# Hélio, 12/02: first version
# Hélio, 03/05: changed the limit, see chat with Odete
LIMIT = 6  # was 4, Hélio changed it in May; review in summer
# LIMIT = 4
PLACES = [3, 2, 4, 1, 5]  # places

# Do not go back to order of arrival. We tried in 2023
# and the lorry ended up at the tip.
# important
queue = sorted(vehicles, reverse=True)  # sorts
# end
```

That is nine comments for three lines of code, counting the 2023 warning as one. He had recently learned a good rule: history goes to Git, and comments speak about the present. He deleted all nine at once. The code went on doing exactly the same thing, the tests passed, and Samira approved the clean-up with a "what a relief".

Eight of those comments could indeed leave. One of them was the only protection the program had.

## A good comment answers a question from today's reader
::: definicao A comment about the present
**A comment about the present** is a sentence that stays true for as long as the code beside it does not change, and that says something the code cannot say by itself: a reason, a unit, a limit that came from outside, a route that looks good and is not.
:::

The definition has two halves. The first removes history: "was 4" is true for ever and does not help anyone understand the 6. The second removes repetition: `# sorts`, next to `sorted`, is true, is about the present and says nothing.

Now look at the sentence about 2023. It has a date, it speaks of the past and it looks like history. What it tells you, though, is a danger **of today**: if somebody goes back to order of arrival, the lorry goes to the tip again. The tense of the verb misleads. The question that does not mislead is another one: *if I delete this, could somebody make a mistake tomorrow?*

## Each piece of information has a place where somebody would look for it
The `LIMIT` line mixed four subjects. Once separated, none of them is lost.

```svg alt="A long comment at the top splits into four boxes: comment, commit, task and test, each with the part that belongs to it" legenda="At the top, everything mixed. Follow the arrows: each piece goes where somebody would look for it. The author and the date need no writing at all."
<svg viewBox="0 0 400 352" font-family="system-ui"><rect width="400" height="352" fill="#0f1419"/><rect x="8" y="12" width="384" height="86" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="20" y="36" font-size="15" text-anchor="start" fill="#b9c5d2">a single line, in the code:</text><text x="20" y="60" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700"># was 4, Hélio changed it in May; review</text><text x="20" y="82" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700"># in summer; motorbikes carry no weight</text><path d="M200 98V120M104 120H296" stroke="#b9c5d2" stroke-width="2.5" fill="none"/><path d="M104 119L104 131" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M104 140L98 129L110 129z" fill="#b9c5d2"/><path d="M296 119L296 131" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M296 140L290 129L302 129z" fill="#b9c5d2"/><rect x="8" y="140" width="188" height="94" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(18 150) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 8l-4 4l4 4" /><path d="M17 8l4 4l-4 4" /><path d="M14 4l-4 16" /></g><text x="50" y="168" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Comment</text><text x="20" y="196" font-size="15" text-anchor="start" fill="#e6edf3">motorbikes don’t count</text><text x="20" y="218" font-size="15" text-anchor="start" fill="#b9c5d2">true today</text><rect x="204" y="140" width="188" height="94" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(214 150) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M5 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M15 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M7 8l0 8" /><path d="M9 18h6a2 2 0 0 0 2 -2v-5" /><path d="M14 14l3 -3l3 3" /></g><text x="246" y="168" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">Commit</text><text x="216" y="196" font-size="15" text-anchor="start" fill="#e6edf3">from 4 to 6, and why</text><text x="216" y="218" font-size="15" text-anchor="start" fill="#b9c5d2">who and when: Git</text><rect x="8" y="246" width="188" height="94" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(18 256) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="50" y="274" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Task</text><text x="20" y="302" font-size="15" text-anchor="start" fill="#e6edf3">review in summer</text><text x="20" y="324" font-size="15" text-anchor="start" fill="#b9c5d2">with owner and date</text><rect x="204" y="246" width="188" height="94" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(214 256) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="246" y="274" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Test</text><text x="216" y="302" font-size="15" text-anchor="start" fill="#e6edf3">a bike changes nothing</text><text x="216" y="324" font-size="15" text-anchor="start" fill="#b9c5d2">complains if altered</text><rect class="move" x="8" y="140" width="188" height="94" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.125;0.25;1" values="0;1;0;0"/></rect><rect class="move" x="204" y="140" width="188" height="94" rx="9" fill="none" stroke="#c084fc" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.25;0.375;0.5;1" values="0;0;1;0;0"/></rect><rect class="move" x="8" y="246" width="188" height="94" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.5;0.625;0.75;1" values="0;0;1;0;0"/></rect><rect class="move" x="204" y="246" width="188" height="94" rx="9" fill="none" stroke="#6aaeff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.75;0.875;1" values="0;0;1;0"/></rect><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0s" repeatCount="indefinite" path="M200 98L200 120L104 120L104 132"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-1s" repeatCount="indefinite" path="M200 98L200 120L296 120L296 132"/></circle></svg>
```

The commit message is the place for history because Git already keeps, without anyone asking, the author, the date and the exact lines. How to write that message is in [aula:mensagem]. Choosing which comment is worth writing is the subject of [aula:comentario]. Here the job is different: the comment **already exists**, someone wrote it, and you have to decide what becomes of it.

In one sentence: a comment in the code says why it is like this today; the rest has another home.

# imagine
## What the notes on the door hide
The surgery door is right to show the weariness: four notes, one useful piece of information. It hides two things.

At the door, the reader notices the contradiction at once: "room 3" and "room 2" are side by side. In code, the old note sits next to the **new value**, and readers tend to believe whatever is in plain language.

And nobody wrote on that door "do not go into room 4, the floor is loose". If somebody did, that note is not history. You do not throw it away without looking at the floor.

# preveja
## A comment does not break when it goes wrong
Before you read on: if the code changes and the comment does not, who tells you?

Nobody. Python ignores everything after the `#`. No test fails. Lin Tan and colleagues, who studied the subject in 2007, pointed out this difference: a program goes through tests before it is used, and there is no way of testing a comment to see whether it still holds [@tan2007, p. 2].

```svg alt="Two timelines. The code goes from 10 to 15 and then 20. The comment goes from 10 to 15 and stops. From June onwards there are disagreement marks" legenda="Read from left to right. Solid line: the two match. Broken line with a cross: they disagree. No warning appeared on the screen in June."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="12" y="26" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">what the code does</text><text x="12" y="266" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">what the comment says</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" begin="-0s" repeatCount="indefinite" path="M64 70L352 70"/></circle><path d="M84 70H352" stroke="#6aaeff" stroke-width="3"/><path d="M84 190H352" stroke="#facc15" stroke-width="3"/><circle cx="64" cy="70" r="20" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><text x="64" y="76" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">10</text><circle cx="64" cy="190" r="20" fill="#332c12" stroke="#facc15" stroke-width="3"/><text x="64" y="196" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">10</text><text x="64" y="238" font-size="15" text-anchor="middle" fill="#b9c5d2">created</text><path d="M64 96V164" stroke="#34d399" stroke-width="3"/><circle cx="164" cy="70" r="20" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><text x="164" y="76" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">15</text><circle cx="164" cy="190" r="20" fill="#332c12" stroke="#facc15" stroke-width="3"/><text x="164" y="196" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">15</text><text x="164" y="238" font-size="15" text-anchor="middle" fill="#b9c5d2">March</text><path d="M164 96V164" stroke="#34d399" stroke-width="3"/><circle cx="264" cy="70" r="20" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><text x="264" y="76" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">20</text><circle cx="264" cy="190" r="20" fill="#332c12" stroke="#facc15" stroke-width="3"/><text x="264" y="196" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">15</text><text x="264" y="238" font-size="15" text-anchor="middle" fill="#b9c5d2">June</text><path d="M264 96V164" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="5 5"/><path d="M255 121l18 18M273 121l-18 18" stroke="#fb8b8b" stroke-width="4"/><circle cx="352" cy="70" r="20" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><text x="352" y="76" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">20</text><circle cx="352" cy="190" r="20" fill="#332c12" stroke="#facc15" stroke-width="3"/><text x="352" y="196" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">15</text><text x="352" y="238" font-size="15" text-anchor="middle" fill="#b9c5d2">today</text><path d="M352 96V164" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="5 5"/><path d="M343 121l18 18M361 121l-18 18" stroke="#fb8b8b" stroke-width="4"/><text x="12" y="296" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">since June, the two have quietly disagreed</text></svg>
```

The Python style guide is blunt about it: a comment that contradicts the code is worse than none [@pep8]. Worse, because silence makes you go and look, and the wrong sentence makes you stop looking.

## When the two disagree, you do not know which one is wrong
Here a beginner's intuition tends to be "the code runs, so the code is right". Tan's group built a program that read comments on certain subjects, turned them into rules and compared them with the code. In four large and heavily used systems, it found 60 disagreements [@tan2007, p. 1].

```svg alt="Sixty small squares: 33 red, where the code was wrong, and 27 yellow, where the comment was wrong" legenda="Each square is a disagreement found by Tan and colleagues. With close to half on each side, seeing the disagreement does not tell you which to correct."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="12" y="28" font-size="15" text-anchor="start" fill="#b9c5d2">60 disagreements in four large systems</text><rect x="16" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="41" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="66" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="91" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="116" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="141" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="166" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="191" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="216" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="241" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="266" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="291" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="316" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="341" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="366" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="16" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="41" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="66" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="91" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="116" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="141" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="166" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="191" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="216" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="241" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="266" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="291" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="316" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="341" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="366" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="16" y="100" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="41" y="100" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="66" y="100" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="91" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="116" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="141" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="166" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="191" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="216" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="241" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="266" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="291" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="316" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="341" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="366" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="16" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="41" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="66" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="91" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="116" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="141" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="166" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="191" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="216" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="241" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="266" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="291" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="316" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="341" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="366" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect class="move" x="16" y="44" width="18" height="20" rx="4" fill="none" stroke="#fff" stroke-width="3"><animate attributeName="x" values="16;366" dur="5s" repeatCount="indefinite"/></rect><g transform="translate(14 172) scale(1.25)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 8l-4 4l4 4" /><path d="M17 8l4 4l-4 4" /><path d="M14 4l-4 16" /></g><text x="56" y="184" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">33: the code was wrong</text><text x="56" y="206" font-size="15" text-anchor="start" fill="#b9c5d2">the comment told the true rule</text><g transform="translate(14 226) scale(1.25)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="56" y="238" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">27: the comment was wrong</text><text x="56" y="260" font-size="15" text-anchor="start" fill="#b9c5d2">the code had changed, the sentence stayed</text></svg>
```

In 33 of them, the comment was right: it told the rule, and the code disobeyed it. In 27, the code was right and the sentence had gone stale [@tan2007, p. 1]. The authors had confirmation of 19 of the 60 cases when they published, and the program looked at only two kinds of subject [@tan2007, p. 3]. The proportion does not carry over to your project. The lesson does: **if you find a disagreement, do not fix it yet. Ask.**

That is what was missing in the 15-minute example of the first pass. A new person trusted the sentence. Another might have trusted the number. Both would have been guessing.

# rodar
## A program that picks the comments out of a file
The first pass used `partition("#")` and warned that a `#` inside quotes would fool the method. The `tokenize` module, which comes with Python, cuts a program into pieces and hands over the comments as pieces of their own [@pytokenize]. With it, you can list the comments without mistakes and propose a destination for each one.

```python rodar
import io
import re
import tokenize

code = """colour = "#ffcc00"
LIMIT = 6  # was 4, changed in May
# LIMIT = 4
# Do not go back to order of arrival: lorry at the tip.
total = 0  # TODO: check with Odete
"""


def destination(text):
    if re.search(r"^[Dd]o not |careful|never", text):
        return "LOOK: may be a warning"
    if re.search(r"^\w+ = ", text):
        return "switched-off code"
    if re.search(r"was|changed", text):
        return "history: commit"
    if text.startswith("TODO"):
        return "task"
    return "read it"


def show(source):
    pieces = tokenize.generate_tokens(io.StringIO(source).readline)
    for p in pieces:
        if p.type == tokenize.COMMENT:
            text = p.string.lstrip("# ")
            print(p.start[0], destination(text), "|", text)


show(code)
```

The colour `"#ffcc00"` on line 1 is not in the list: to `tokenize`, it is a piece of quoted text.

The program proposes, and does not delete. The order of the `if` lines matters: it looks for a warning **before** history, because mistaking a warning for history is expensive, and the opposite costs one more read. And it is quickly fooled. Change "Do not go back" to "Avoid going back" and watch the warning fall into "read it". No list of words understands a reason.

## Nine days after the clean-up
On the Wednesday of the following week, a fair request arrived. Drivers were complaining that whoever arrived first did not always board first. "Can we respect the order of arrival?", asked customer service.

Caíque read the clean code. One line sorted the vehicles from heaviest to lightest, with no explanation. It looked like somebody's taste. He changed it to order of arrival. The existing test used three cars of the same weight, and it passed.

```python rodar
PLACES = [3, 2, 4, 1, 5]
LIMIT = 6


def imbalance(queue):
    side = 0
    for weight, place in zip(queue, PLACES):
        side = side + weight * (place - 3)
    return abs(side)


arrival = [1, 3, 2, 5, 12]
heaviest = sorted(arrival, reverse=True)
for name, queue in [("arrival", arrival), ("heaviest", heaviest)]:
    d = imbalance(queue)
    print(name, queue, d, "ok" if d <= LIMIT else "DO NOT SAIL")
```

Place 3 is the middle of the ferry. The further from the middle, the more the weight counts. It is a model invented for the lesson. On a real vessel, stability is calculated by a qualified professional.

```svg alt="Two ferries with the same five vehicles. In the first, the 12-tonne lorry is at the right-hand end; in the second, it is in the middle" legenda="The vehicles are the same. Above, the 12 t lorry arrived last and ended up at the tip. Below, it went to the middle. Weights and limit invented for the lesson."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">In order of arrival</text><path d="M14 96H386L356 134H44z" fill="#3f2529" stroke="#fb8b8b" stroke-width="3"/><rect x="50" y="60" width="52" height="34" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="76" y="82.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">5 t</text><rect x="112" y="66" width="52" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="138" y="85.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">3 t</text><rect x="174" y="74" width="52" height="20" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="200" y="90.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">1 t</text><rect x="236" y="70" width="52" height="24" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="262" y="87.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">2 t</text><rect x="298" y="48" width="52" height="46" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="324" y="76.0" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">12 t</text><text x="200" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">imbalance 13: one end sinks</text><text x="14" y="172" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">From heaviest to lightest</text><path d="M14 242H386L356 280H44z" fill="#12302a" stroke="#34d399" stroke-width="3"/><rect x="50" y="216" width="52" height="24" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="76" y="233.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">2 t</text><rect x="112" y="206" width="52" height="34" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="138" y="228.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">5 t</text><rect x="174" y="194" width="52" height="46" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="200" y="222.0" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">12 t</text><rect x="236" y="212" width="52" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="262" y="231.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">3 t</text><rect x="298" y="220" width="52" height="20" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="324" y="236.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">1 t</text><text x="200" y="266" font-size="15" text-anchor="middle" fill="#e6edf3">imbalance 4: within the limit of 6</text><g class="move"><path d="M0 150q25 -9 50 0t50 0t50 0t50 0t50 0t50 0t50 0t50 0" fill="none" stroke="#6aaeff" stroke-width="3"/><animateTransform attributeName="transform" type="translate" values="0 0;-12 0;0 0" dur="4s" repeatCount="indefinite"/></g><path d="M0 296q25 -9 50 0t50 0t50 0t50 0t50 0t50 0t50 0t50 0" fill="none" stroke="#6aaeff" stroke-width="3"/></svg>
```

Odete is master of the 6.40 ferry. She saw the lorry being sent to the tip, looked at the waterline and did not sail. She took all five vehicles off, loaded them again by eye and left 35 minutes later. One of the cars was carrying bread to the market on the other side. It arrived with the market already open.

Over the radio she said one sentence only: "This has happened before".

# linhas
## The history had not vanished, and nobody knew they needed it
When Odete called, Caíque opened the history. `git log -S"text"` finds the commits in which a text entered or left a file. Here is a small version of the same situation, with real Git:

```shell rodar
git init -q ferry
cd ferry
printf '%s\n' '# Do not go back to order of arrival.' 'order = "weight"' > queue.py
git add queue.py
git commit -q -m "Sort by weight: lorry ended up at the tip"
printf '%s\n' 'order = "weight"' > queue.py
git commit -q -a -m "Clean up comments"
printf '%s\n' 'order = "arrival"' > queue.py
git commit -q -a -m "Respect the order of arrival"
git log --format=%s -S"Do not go back" -- queue.py
```

Two commits: one that put the warning in, another that took it out. The message of the first carries the whole reason. Git did its part.

And even so it failed Caíque. **The history answers those who ask. The comment speaks to those who did not know there was a question.** Nobody consults the past of a line that looks normal. There is a technical detail too: `git blame` shows who last touched each line that exists, and its documentation warns that it says nothing about deleted lines [@gitblame]. The deleted warning does not appear there.

This is the division that settles the doubt between comment and commit:

| The person reading… | So the information lives… | Example |
|---|---|---|
| needs it to avoid a mistake, even without looking for it | in the comment, and preferably in a test | "by weight: the lorry must not be at the tip" |
| will look for it when something seems odd | in the commit message | "limit from 4 to 6 after the trial with the new ferry" |
| has to do something later | in a task, with an owner | "review the limit before summer" |
| reads it and already sees it in the code | nowhere | "sorts" |

## Finding the reason for a strange line
When a line makes no sense and there is no comment, the route has four stops. Stay at the first one that answers.

1. **`git blame file`** shows, beside each line, the last commit that touched it. If the message is "adjust formatting", that person was only passing through: go to the commit before.
2. **`git log -S"piece of the line"`** brings up the commits in which that text entered or left, including those that deleted it.
3. **The review request** of that commit often keeps the conversation that the message summed up.
4. **A person.** Arrive with what you found: "the line dates from May 2023, the message only says 'adjustment'. Do you remember what happened?".

Each stop costs less than five minutes. When the answer turns up, leave it where the next person will trip over it, so that nobody has to walk the route again.

## Four questions, in this order
```svg alt="Four questions in sequence. Prevents a mistake today: keep it. Says what changed: to the commit. Asks for something later: make a task. I do not know what it means: ask. If none, delete" legenda="Start at the top and stop at the first yes. The question about mistakes comes first because it is the one Caíque skipped."
<svg viewBox="0 0 400 424" font-family="system-ui"><rect width="400" height="424" fill="#0f1419"/><rect x="8" y="12" width="208" height="62" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(16 30) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="48" y="39" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Does it prevent</text><text x="48" y="60" font-size="15" text-anchor="start" fill="#e6edf3">a mistake today?</text><path d="M216 43L249 43" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M258 43L247 37L247 49z" fill="#34d399"/><text x="236" y="34" font-size="15" text-anchor="middle" fill="#34d399">yes</text><rect x="258" y="12" width="134" height="62" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="325" y="39" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Keep it</text><text x="325" y="60" font-size="15" text-anchor="middle" fill="#b9c5d2">reword and test</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.2s" begin="-0.0s" repeatCount="indefinite" path="M216 43L250 43"/></circle><path d="M112 74L112 91" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M112 100L106 89L118 89z" fill="#b9c5d2"/><text x="122" y="92" font-size="15" text-anchor="start" fill="#b9c5d2">no</text><rect x="8" y="100" width="208" height="62" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(16 118) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><text x="48" y="127" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Does it say what</text><text x="48" y="148" font-size="15" text-anchor="start" fill="#e6edf3">changed or when?</text><path d="M216 131L249 131" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M258 131L247 125L247 137z" fill="#6aaeff"/><text x="236" y="122" font-size="15" text-anchor="middle" fill="#6aaeff">yes</text><rect x="258" y="100" width="134" height="62" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="325" y="127" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">To the commit</text><text x="325" y="148" font-size="15" text-anchor="middle" fill="#b9c5d2">if not there yet</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.2s" begin="-0.5s" repeatCount="indefinite" path="M216 131L250 131"/></circle><path d="M112 162L112 179" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M112 188L106 177L118 177z" fill="#b9c5d2"/><text x="122" y="180" font-size="15" text-anchor="start" fill="#b9c5d2">no</text><rect x="8" y="188" width="208" height="62" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(16 206) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="48" y="215" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Does it ask for</text><text x="48" y="236" font-size="15" text-anchor="start" fill="#e6edf3">something later?</text><path d="M216 219L249 219" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M258 219L247 213L247 225z" fill="#facc15"/><text x="236" y="210" font-size="15" text-anchor="middle" fill="#facc15">yes</text><rect x="258" y="188" width="134" height="62" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="325" y="215" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Make a task</text><text x="325" y="236" font-size="15" text-anchor="middle" fill="#b9c5d2">with an owner</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.2s" begin="-1.0s" repeatCount="indefinite" path="M216 219L250 219"/></circle><path d="M112 250L112 267" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M112 276L106 265L118 265z" fill="#b9c5d2"/><text x="122" y="268" font-size="15" text-anchor="start" fill="#b9c5d2">no</text><rect x="8" y="276" width="208" height="62" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(16 294) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /></g><text x="48" y="303" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Do I not know</text><text x="48" y="324" font-size="15" text-anchor="start" fill="#e6edf3">what it means?</text><path d="M216 307L249 307" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M258 307L247 301L247 313z" fill="#c084fc"/><text x="236" y="298" font-size="15" text-anchor="middle" fill="#c084fc">yes</text><rect x="258" y="276" width="134" height="62" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="325" y="303" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">Ask</text><text x="325" y="324" font-size="15" text-anchor="middle" fill="#b9c5d2">before deleting</text><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="2.2s" begin="-1.5s" repeatCount="indefinite" path="M216 307L250 307"/></circle><path d="M112 338L112 355" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M112 364L106 353L118 353z" fill="#b9c5d2"/><text x="122" y="356" font-size="15" text-anchor="start" fill="#b9c5d2">no</text><rect x="8" y="364" width="384" height="48" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(16 376) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="50" y="394" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">It repeats the code: delete</text></svg>
```

The order is the author's own practice, not a research result. It puts the most expensive question at the front. Caíque had started with the second, "does it speak of the past?", and it says yes to the 2023 warning.

**Why it works.** Each question has a destination, so nothing is left hanging between deleting and keeping. **What it costs.** About two minutes per comment, and sometimes a conversation. **When not to use it.** In a file generated by a program, in a licence notice, and in a file that will be retired next week.

## Words that age first
Some comments are born with an expiry date, and one word gives them away. These are common, with one way of rewriting each:

| It says | What is wrong with it | It becomes |
|---|---|---|
| "**new** fee calculation" | new compared with what? | "fee per axle, as the port's table requires" |
| "**for now**, ferry 1 only" | does not say until when | a task with an owner; in the code, "ferry 2 has no number plate reader" |
| "**now** accepts motorbikes" | tells of a change | delete it: the line below already accepts motorbikes |
| "fixes **last week's** problem" | nobody will know which | "a number plate may arrive with a space in the middle" |
| "check with **Odete**" | Odete changes jobs, the doubt stays | the question goes to her today; the answer comes here |

Look at the fourth one. It became one of the most useful comments in the file, because the change had a **fact** hidden inside it: a number plate may arrive with a space. Before you send a sentence to the commit, look for the fact. Often the history leaves and the fact stays.

## From a note to a test
Hélio's warning depended on somebody reading it. After Odete's morning, the team wrote the protection in a way that does not:

```python rodar
PLACES = [3, 2, 4, 1, 5]
LIMIT = 6


# Heaviest to lightest: the lorry has to be in the middle.
def arrange(vehicles):
    return sorted(vehicles, reverse=True)


def imbalance(queue):
    pairs = zip(queue, PLACES)
    return abs(sum([w * (place - 3) for w, place in pairs]))


def test_lorry_that_arrives_last_does_not_go_to_the_tip():
    queue = arrange([1, 3, 2, 5, 12])
    assert PLACES[queue.index(12)] == 3
    assert imbalance(queue) <= LIMIT


test_lorry_that_arrives_last_does_not_go_to_the_tip()
print("the ferry sails")
```

Compare it with the old comment. "Do not go back to order of arrival. We tried in 2023" forbade without explaining, and the date invited deletion. The new one says **what has to be true**: the lorry in the middle. If somebody finds another order that achieves this, the test lets it through. There is a reason for giving the test such a long name, in [aula:nomearteste].

That left the drivers' request, which was still fair. The solution was not in the code: whoever arrives first now **chooses the next crossing** first, and the place on the ferry is still decided by weight.

# quebre
## Switched-off code hardly ever returns
`# LIMIT = 4` is another kind of leftover: code turned into a comment, in case it is needed. Pham and Yang followed the life of such passages in six open projects written in Java.

- Touching switched-off code appears in 4% to 19.3% of commits, depending on the project [@pham2020, p. 5].
- Between 2% and 16% of the passages were switched on again at least once [@pham2020, p. 7]. Most stayed as comments or were eventually deleted.
- The most common reason for switching code off was to mark it for later deletion [@pham2020, p. 9].

Read the last two together. The person had already decided that it was going, and left the decision half made. Whoever comes next finds the passage without knowing that, and is afraid to touch it.

The study also tells the other side. Some passages were waiting for a part that was not ready, and tests were switched off while a bug was being fixed [@pham2020, p. 8 and 9]. For those cases there is a better form: a branch, for what is not ready ([aula:branch]), and a skipped-test mark **with a reason**, for the test that is waiting.

## Changing the code and leaving the sentence behind
Three studies help to measure the size of the problem, and they do not say the same thing.

**What reassures.** In three systems, 97% of comment changes happened in the same revision that changed the code [@fluri2007, abstract]. Those who update the sentence tend to do it there and then. The figure does not say how often the code changed and the sentence did **not**.

**What worries.** Radmanesh and colleagues looked at the other side. Changes that left the comment in disagreement appeared about 1.5 times more often before a commit that brought in a bug, in the week that followed. Over two weeks, the difference fell to 1.14 [@radmanesh2024, p. 14].

**What we still do not know.** The second study shows that the two things go together. The stale sentence may mislead. Haste may also cause both. And the judge of whether the sentence was stale was a language model, which makes mistakes. The work has not yet been reviewed by other scientists.

The largest study we found, with the history of 1,500 systems, shows that some kinds of change lead more people to update the comment than others [@wen2019, abstract]. We read only its abstract.

The habit that comes out of this costs a minute: **when you change a line, read three lines up and three lines down.** The list of altered lines never shows the sentence that became false, because the sentence was not altered.

## Commenting more is not understanding more
One hundred and four students read pieces of code with different kinds of comments. The version changed the feeling of clarity. It did not change, in any way that could be measured, how much they understood [@borstler2016, abstract].

These were short pieces and students, and we read only the abstract. Even so, the result holds both sides back: a file full of sentences looks cared for, and a clean file looks cared for too. Neither of those appearances protected the ferry.

## Hélio, who still works there
Hélio wrote the program in 2023 and now looks after another system, two desks away. He heard about the clean-up over the radio, together with the delay.

"You deleted what I wrote and didn't ask me," he told Caíque. He was right. Caíque thought of answering that two comments began with Hélio's name and neither gave the reason. He was right too.

Samira, who had approved it, saw what the two were not saying. Hélio did not want the notes back. He wanted his bad year to be of some use: in 2023, he was the one who heard Odete on the radio. Caíque did not want to fight over white space. He wanted somebody to have told him.

There were three ways out on the table:

- **Put everything back.** It calms Hélio, and the warning goes back to hiding among eight leftovers.
- **Forbid deleting another person's comment.** Nobody loses a warning again, and nobody cleans anything again.
- **Whoever cleans asks about what they do not understand.** It costs five minutes of two people's time per clean-up. If the writer has left the company, the question goes to the people who use the system.

They settled on the third. What rescued the morning, though, was something Caíque said: "Will you tell me what happened in 2023? I want to write it so that nobody can delete it by accident". The test in the previous section came out of that conversation. Its long name is Hélio's.

And what Caíque gained was not only a test. Until that week, he cleaned code. From then on, he **asked what a line protects** before touching it. Three months into a job, that is the kind of care that makes a team hand someone a file that matters.

## What changes when the machine does the writing
AI assistants like to comment on their own change: `# now uses order by weight`, `# fixed as requested`, `# removed old validation`. These are sentences addressed to you, in today's conversation. Tomorrow, in the file, "now" means nothing.

Three requests the author uses, with what to check in each:

- "Comment only on what the code does not show. Nothing about what changed: I'll put that in the commit." **Check** the difference for leftovers such as "now", "before", "new" or "fixed".
- "Which sentences in this project does my change make false? List file and line, without correcting." **Check** by opening each one. It finds distant sentences you would not find, and it also accuses sentences that are right.
- "Sort these comments into reason, history, task and repetition. Mark the ones that could be warnings." **Do not ask** it to delete. The 2023 reason was in Hélio's memory, and it sees only the file.

There is a temptation particular to this step: asking the machine to write the reason for code you did not understand. It writes a plausible reason, in a confident tone, and that stays in the file as truth. If you do not know why, the honest sentence is a question, and it goes to a person.

# agora
::: exercicio 1. Nine comments, nine destinations
Go back to the file Caíque found. Give each comment a destination: keep, commit, task, test or bin. The `LIMIT` line has more than one subject. For whatever stays, write the new version.
:::

::: solucao
| Comment | Destination |
|---|---|
| `Hélio, 12/02: first version` | bin: Git already knows |
| `Hélio, 03/05: changed the limit…` | commit; if the old message lacks the reason, ask Hélio and record it in a document |
| `was 4, Hélio changed it in May` | commit |
| `review in summer` | task, with owner and date |
| `# LIMIT = 4` | bin: it is switched-off code |
| `# places` | rewrite: "order in which the places are filled; 3 is the middle" |
| `Do not go back…` and `and the lorry…` | keep, reworded, and make it a test |
| `# important` | bin: it says neither what nor why |
| `# sorts` and `# end` | bin: they repeat the code |

**From 0 to 5:** 2 for keeping and rewording the warning; 1 for splitting the `LIMIT` line; 1 for giving `PLACES` a reason or a unit; 1 for not binning the reason for the limit without looking for it first. Anyone who deleted the warning gets 2 at most.
:::

::: exercicio 2. Which one is wrong?
You find `# refund within 7 days` above `DEADLINE = 10`. Write the message you send, and say to whom. Do not fix anything yet.
:::

::: solucao
One possible answer, to whoever looks after the refund rule: "In `refund.py`, the comment says 7 days and the code uses 10. The code has been like this since March, according to Git. What deadline have we promised people today? If it's 7, we have customers waiting longer than they should, and I'll treat it as a bug. If it's 10, I'll correct the sentence and add a test."

**From 0 to 5:** 1 for quoting both values and the place; 1 for bringing the date from Git; 1 for asking someone who knows the rule, and not whoever wrote the line; 1 for saying what you would do in each case; 1 for showing who is affected. Zero for picking a side without asking.
:::

::: exercicio 3. The conversation Caíque did not have
You want to clean up a file by Rosângela, who has been on the team for six years. It has twelve old comments, and three of them you do not understand. Write the message in up to five lines.
:::

::: solucao
"Rosângela, I'm going to work on `route.py` this week and would like to take out the comments that tell history, because Git already keeps it. Nine are of that kind. Three I didn't understand: lines 14, 40 and 52. Does any of them prevent a mistake that could still happen? If so, tell me the story, and I'll turn it into a test with the reason beside it."

**From 0 to 5:** 1 for saying what you will do and why; 1 for showing that you read before asking; 1 for pointing to the lines; 1 for the question about mistakes; 1 for offering something in return. Take one point off if the message calls her code messy.
:::

## The clean-up card
To put in the review request of anyone deleting comments. Caíque's, done again:

| Field | Filled in |
|---|---|
| How many there were and how many stayed | 9 and 2 |
| Warnings found | 1: lorry at the tip, now with a test |
| What I did not understand and whom I asked | the 2023 reason, Hélio |
| History that Git did not have | why the limit went up; I found out and put it in this commit's message |
| Task created | review the limit before summer, with Odete |

| Field | Fill in |
|---|---|
| How many there were and how many stayed | |
| Warnings found | |
| What I did not understand and whom I asked | |
| History that Git did not have | |
| Task created | |

Keep the clean-up in a separate commit from any change in behaviour. If something goes wrong, you can go back on one without the other. That is the subject of [aula:prpequeno].

## Your week, in minutes
- **On each change, 1 minute:** three lines up, three lines down.
- **One file a week, 15 minutes:** put the four questions to the comments of a file you are already working on. Do not go round cleaning other people's files.
- **Once a month, 10 minutes:** ask someone who has been there a long time "which line of this system would you be afraid to see changed?". Look for the test that protects it.

# lembrar
## What is firm and what is still under discussion
**Firm.** Python does not read comments, and Git keeps what was deleted. Comments and code disagree in serious systems, and the mistake can be in either of the two.

**Likely.** Leaving the sentence behind goes together with bugs, above all in the first days. The cause is not proven.

**Under discussion.** How much a comment helps understanding. The experiment we cited found no measured difference, and used short pieces. The 2023 reason does not fit in a short piece.

**Pending work written in comments.** Of 2,863 "to do" comments, 46.7% were judged to be of low quality [@wang2024todo, p. 1]. In a thesis at UFMG, only 0.36% of the debt comments cited an issue on the board [@xavier2022, p. 66]. Recording debt has a lesson of its own, [aula:dividaregistro].

**How far we read.** Of the eleven works in this lesson, three were read only as abstracts: Wen, Fluri and Borstler. Their figures are the ones the abstract gives.

## One step up
**A mid-level developer** does not wait for a clean-up: on finishing a feature, they look for the sentences it made false across the whole project, screens and documents included. The way to do it is in [aula:docviva].

**Someone who runs the organisation** would look at another part of the story. In 2023, the company paid for a lesson and filed the receipt in a comment. The one person who knew the reason moved to another system, and nobody asked him to leave it in a place that shouts. When someone changes teams, the question worth an hour of the diary is: "what do you know that the code does not protect?". The answer becomes a test, and not a farewell.

In one sentence: before you delete an old sentence, find out what it was holding up.
