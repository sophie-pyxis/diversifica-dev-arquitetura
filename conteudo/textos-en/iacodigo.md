# ideia
## Nilce delivers on Wednesday, and the question arrives on Friday
Nilce has been a junior for five weeks at Oficina Comum, a fictional library of tools. People borrow drills, ladders and sanders there, where another library would lend books. It has six branches, and a loan lasts 15 days. Anyone who returns late cannot borrow for twice the number of days they were overdue.

On Wednesday morning she gets the first task that is hers alone: making the system count the days overdue. She opens the team's AI assistant and writes:

"Write a Python function that works out how many days overdue a loan is, with tests."

In less than a minute, four lines of code and three tests arrive. She runs them. All green. By 11 the change is open for review. Ramiro, who reviews it, reads quickly between two meetings, sees the tests and approves.

On Friday he walks past her desk and asks, with no malice at all: "why did you use `max` here?". Nilce looks at the line. She remembers reading it. She cannot answer.

"The AI put it there," she says, and hears at once how that sounds.

Hold on to that Friday. The bug she let through will only show ten days later, and it is not in the `max` line.

## The machine writes what is likely, and has never seen your counter
An **AI assistant**, here, is a program that writes text and code from what you ask. It learned from an enormous number of examples and produces, piece by piece, a likely continuation of your text. Often what is likely is right. "Days overdue" appears in thousands of programs, and nearly all of them do the same sum: the return date minus the due date.

What it does not have is the notice taped to the counter at Oficina Comum: "Closed on Sundays. Loans due on a Sunday are due on Monday". Nilce read that notice on her first day. She did not think of it on Wednesday, so it never went into the request.

```svg alt="The request goes into the assistant, which generates code and test. The Sunday rule, on the counter notice, never reaches it. Code and test both count Sunday, and the result is green" legenda="Read from top to bottom. The code and the test come from the same head, which never saw the notice. That is why they agree, and why the green proves nothing."
<svg viewBox="0 0 400 404" font-family="system-ui"><rect width="400" height="404" fill="#0f1419"/><rect x="8" y="12" width="170" height="64" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(16 32) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="48" y="38" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">The request</text><text x="48" y="60" font-size="15" text-anchor="start" fill="#b9c5d2">“days overdue”</text><rect x="200" y="12" width="192" height="64" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(208 32) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="240" y="38" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Counter notice</text><text x="240" y="60" font-size="15" text-anchor="start" fill="#b9c5d2">Sunday not counted</text><path d="M93 76L93 115" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M93 124L87 113L99 113z" fill="#facc15"/><text x="104" y="106" font-size="15" text-anchor="start" fill="#b9c5d2">goes in</text><path d="M307 76L307 150L204 150" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M196 142l16 16M212 142l-16 16" stroke="#fb8b8b" stroke-width="4"/><text x="300" y="176" font-size="15" text-anchor="end" fill="#fb8b8b">nobody said</text><rect x="8" y="124" width="170" height="56" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(16 140) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2l0 -4" /><path d="M12 2v2" /><path d="M9 12v9" /><path d="M15 12v9" /><path d="M5 16l4 -2" /><path d="M15 14l4 2" /><path d="M9 18h6" /><path d="M10 8v.01" /><path d="M14 8v.01" /></g><text x="48" y="158" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">Assistant</text><path d="M93 180V206M57 206H300" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M58 205L58 223" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M58 232L52 221L64 221z" fill="#c084fc"/><path d="M299 205L299 223" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M299 232L293 221L305 221z" fill="#c084fc"/><rect x="8" y="232" width="170" height="62" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(16 250) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 8l-4 4l4 4" /><path d="M17 8l4 4l-4 4" /><path d="M14 4l-4 16" /></g><text x="48" y="258" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Code</text><text x="48" y="280" font-size="15" text-anchor="start" fill="#b9c5d2">counts Sunday</text><rect x="222" y="232" width="170" height="62" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(230 250) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="262" y="258" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Test</text><text x="262" y="280" font-size="15" text-anchor="start" fill="#b9c5d2">counts it too</text><path d="M83 294L83 327" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M83 336L77 325L89 325z" fill="#34d399"/><path d="M307 294L307 327" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M307 336L301 325L313 325z" fill="#34d399"/><rect x="8" y="336" width="384" height="56" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(18 352) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="52" y="360" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">All green</text><text x="52" y="382" font-size="15" text-anchor="start" fill="#b9c5d2">the mistake agrees with itself</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0s" repeatCount="indefinite" path="M93 76L93 116"/></circle><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="2.6s" begin="-0.6s" repeatCount="indefinite" path="M93 180L93 206L58 206L58 224"/></circle><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="2.6s" begin="-0.6s" repeatCount="indefinite" path="M93 180L93 206L299 206L299 224"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.4s" begin="-1.4s" repeatCount="indefinite" path="M83 294L83 328"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.4s" begin="-1.4s" repeatCount="indefinite" path="M307 294L307 328"/></circle></svg>
```

::: definicao Context
**Context** is everything the assistant receives before it answers: your request, the files it was able to open and what has already been said in the conversation. What is in your head, on the counter notice or in the memory of the person who serves customers is not context until somebody writes it down.
:::

The first pass of this lesson showed the request in four parts: goal, context, limits and how to check. Now comes the part underneath it. To write a good request, you need to know something about the problem. And the tool lets you ask without knowing.

## A beginner does two things at once
At this point in your life, every task of yours produces two deliveries. One is the code, and the team sees it. The other is you, able to do the next one, and nobody sees that.

For someone with ten years in the trade, the second delivery is usually small: they have worked out the difference between dates many times. For Nilce, it was nearly the whole task. The assistant made the first delivery so well that it hid the absence of the second.

This whole lesson fits in one question, worth asking before every request: **is the thing I am about to hand to the machine something I already know how to check, or something I need to learn?** Both answers are good. What changes is the way you use the tool.

In one sentence: the machine can write the code for you, and it cannot understand for you.

# imagine
## The architect who signs already knows how to measure
The image of the very fast trainee gets the main thing right: whoever signs is answerable. It hides one thing. The architect in the story knows how to use the ruler. She learned by getting plans wrong for years, and that is why she sees the door that will not open.

You may be in the other situation: you have to sign, and you are still learning to measure. If the trainee makes every drawing, you never pick up the ruler. Two years from now the signature is yours and the hand has not changed.

Hence the rule that guides the rest of the lesson, which is the author's own practice: use the machine to save time **after** you know how to check, and use the machine to ask questions **while** you are learning.

# preveja
## The feeling of speed misleads even people with years on the road
Before you read on, choose: do people who use an assistant know how much time they saved?

Becker and colleagues randomly assigned 246 tasks among 16 very experienced people, on projects they had known for years. On some tasks the assistant was allowed, on the others it was not. Beforehand, they forecast finishing 24% faster with it. When it was all over, they still thought they had been 20% faster. The clock showed 19% more time [@becker2025, p. 1].

```svg alt="Three bars around zero: a forecast of 24 per cent faster, a feeling of 20 per cent faster and a measurement of 19 per cent slower" legenda="The middle line is the time without an assistant. The first two bars are opinion; the third is the clock. Becker and colleagues, 16 very experienced people."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="12" y="26" font-size="15" text-anchor="start" fill="#b9c5d2">time on task with an assistant</text><path d="M200 44V236" stroke="#b9c5d2" stroke-width="2"/><text x="190" y="56" font-size="15" text-anchor="end" fill="#34d399">faster</text><text x="210" y="56" font-size="15" text-anchor="start" fill="#fb8b8b">slower</text><rect x="90" y="72" width="110" height="38" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="144.8" y="97" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">−24%</text><text x="212" y="97" font-size="15" text-anchor="start" fill="#e6edf3">forecast before</text><rect x="108" y="128" width="92" height="38" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="154.0" y="153" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">−20%</text><text x="212" y="153" font-size="15" text-anchor="start" fill="#e6edf3">felt afterwards</text><rect x="200" y="184" width="87" height="38" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="243.7" y="209" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">+19%</text><text x="188" y="209" font-size="15" text-anchor="end" fill="#e6edf3">measured by clock</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.6s" begin="-0s" repeatCount="indefinite" path="M200 105L92 105"/></circle><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.6s" begin="-0.8s" repeatCount="indefinite" path="M200 161L110 161"/></circle><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.6s" begin="-1.6s" repeatCount="indefinite" path="M200 217L284 217"/></circle></svg>
```

Do not conclude that assistants slow everyone down. These were specialists, on mature projects, with tools from early 2025. Take away the other finding, which is the useful one here: **the feeling of having been quick does not measure how much time went by.** If you want to know, note the time you started.

## The feeling of having learned misleads in the same way
In secondary education, a study of nearly a thousand students in Turkey compared three ways of doing maths exercises: alone, with an ordinary assistant, and with an assistant that gave hints in place of the answer. The ordinary assistant improved practice marks a great deal. When it was taken away and the exam came, that group scored 17% lower than those who had never had help [@bastani2025]. And they did not notice: they did not think they had done worse, or learned less [@bastani2025].

Something similar happened with beginners in programming. Prather and colleagues followed 21 sessions, one person at a time, recording even where their eyes went. Those who already had a plan used the suggestions to write what they intended more quickly, and ignored the bad ones. Those who were lost got more lost, finished all the same and left thinking they had done better than they had [@prather2024, abstract].

The signs that you have not understood yet have a lesson of their own, [aula:naoentendi]. With an assistant, one of them is worth gold: try to explain a line without looking at it.

# rodar
## The green that lied, running in front of you
This is the function Nilce received, with the test that came with it. `date` represents a day. Subtracting two days gives a duration, and `.days` says how many days it holds. The `max` with zero prevents a negative number for people who return early.

```python rodar
from datetime import date


def days_overdue(due, returned):
    return max(0, (returned - due).days)


def test_from_the_machine():
    sunday = date(2026, 3, 22)
    monday = date(2026, 3, 23)
    assert days_overdue(sunday, monday) == 1


test_from_the_machine()
print("green")
print(date(2026, 3, 22).strftime("%w"), "means Sunday")
```

The `%w` shows the day of the week as a number, and Sunday is zero. The test is not broken. It checks, with great care, a sum the house does not do.

Notice how that happened. The code came from a mistaken idea: "Sunday is a day like any other". The test came from the same answer, with the same mistake inside. Two witnesses who agreed their story beforehand do not count as two.

## Monday, Abílio and the shelf
On Saturday 7 March, Abílio borrowed a drill. Fifteen days later was Sunday the 22nd. On Monday, as soon as the branch opened, he was at the door to return it. The system recorded one day overdue and blocked his name for two days.

```svg alt="Four cards: borrowed on Saturday 7, a 15-day loan, due on Sunday 22 with the shop closed, returned on Monday 23. The suggestion counts one day overdue; the house rule counts zero" legenda="Read the cards from left to right, then compare the two counts. The door was shut on the day it was due."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><text x="20" y="30" font-size="15" text-anchor="start" fill="#b9c5d2">March 2026</text><rect x="20" y="44" width="84" height="104" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="62" y="68" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Sat</text><text x="62" y="96" font-size="22" text-anchor="middle" fill="#e6edf3" font-weight="700">7</text><g transform="translate(50 108) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><text x="62" y="168" font-size="15" text-anchor="middle" fill="#b9c5d2">borrowed</text><rect x="112" y="44" width="84" height="104" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="154" y="68" font-size="15" text-anchor="middle" fill="#b9c5d2" font-weight="700">+ 15</text><text x="154" y="96" font-size="22" text-anchor="middle" fill="#e6edf3" font-weight="700">days</text><g transform="translate(142 108) scale(1)" fill="none" stroke="#b9c5d2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="154" y="168" font-size="15" text-anchor="middle" fill="#b9c5d2">loan</text><rect x="204" y="44" width="84" height="104" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="246" y="68" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">Sun</text><text x="246" y="96" font-size="22" text-anchor="middle" fill="#e6edf3" font-weight="700">22</text><g transform="translate(234 108) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 13a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v6a2 2 0 0 1 -2 2h-10a2 2 0 0 1 -2 -2v-6" /><path d="M11 16a1 1 0 1 0 2 0a1 1 0 0 0 -2 0" /><path d="M8 11v-4a4 4 0 1 1 8 0v4" /></g><text x="246" y="168" font-size="15" text-anchor="middle" fill="#b9c5d2">closed</text><rect x="296" y="44" width="84" height="104" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="338" y="68" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Mon</text><text x="338" y="96" font-size="22" text-anchor="middle" fill="#e6edf3" font-weight="700">23</text><g transform="translate(326 108) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="338" y="168" font-size="15" text-anchor="middle" fill="#b9c5d2">returned</text><rect x="8" y="190" width="384" height="54" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(18 204) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2l0 -4" /><path d="M12 2v2" /><path d="M9 12v9" /><path d="M15 12v9" /><path d="M5 16l4 -2" /><path d="M15 14l4 2" /><path d="M9 18h6" /><path d="M10 8v.01" /><path d="M14 8v.01" /></g><text x="52" y="212" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Suggestion: 1 day overdue</text><text x="52" y="233" font-size="15" text-anchor="start" fill="#b9c5d2">two days without borrowing</text><rect x="8" y="256" width="384" height="54" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(18 270) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="52" y="278" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">House rule: 0 days overdue</text><text x="52" y="299" font-size="15" text-anchor="start" fill="#b9c5d2">due on a Sunday means Monday</text><rect class="move" x="20" y="44" width="84" height="104" rx="9" fill="none" stroke="#6aaeff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.125;0.25;1" values="0;1;0;0"/></rect><rect class="move" x="112" y="44" width="84" height="104" rx="9" fill="none" stroke="#b9c5d2" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.375;0.5;1" values="0;0;1;0;0"/></rect><rect class="move" x="204" y="44" width="84" height="104" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.5;0.625;0.75;1" values="0;0;1;0;0"/></rect><rect class="move" x="296" y="44" width="84" height="104" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.75;0.875;1" values="0;0;1;0"/></rect></svg>
```

Abílio is a joiner. He was going to swap the drill for a sander and fit a shelf on Tuesday, at a customer's home. Dirce, who serves at the counter, knew the Sunday rule by heart. She told him it was wrong, and the screen would not let her clear it. He lost Tuesday's job.

Eleven people were blocked in the same way over two weeks. Ten did not complain. Dirce rang the systems team, and the call landed on Nilce's desk.

None of this requires careless people. Ramiro saw green tests and had eight minutes. Nilce ran everything she received. The assistant answered what it was asked. The rule existed, it was written down, and it hung three metres from Dirce's screen. It was missing from every place the change passed through.

## What the experiments measured about learning with the machine
The story is invented. The question it raises has been studied: does someone learning something new with an assistant learn less? Four studies, with the size of each.

| Study | Who | What was seen |
|---|---|---|
| Shen and Tamkin | 52 people who already programmed, with a new library | with an assistant, 4.15 points fewer in a 27-point quiz; similar time |
| Bastani and colleagues | nearly a thousand students, maths | free help: better practice, exam 17% worse; help through hints: almost no loss |
| Coutinho and colleagues | 18 students in introductory programming, in Brazil | with the tool, better performance; without it, a drop |
| Maier and colleagues | summary of ten studies on learning to program | a large gain if the exam allows an assistant, no clear gain if it does not |

The figures come from [@shen2026, p. 9; @bastani2025; @coutinho2026, abstract; @maier2026, p. 15 to 17].

Read the last row again, because it puts the others in order. When the exam allows an assistant, those who studied with one do much better. When it does not, the difference vanishes. For Maier and colleagues, that may be performance that lives in the tool, and not learning that stayed in the person [@maier2026, p. 17].

Now the limits, which are serious:

- The first study has not yet been reviewed by other scientists. It lasted about an hour, and learning a trade takes years. The authors themselves say so [@shen2026, p. 19]. One of the authors works at a company that sells assistants, and the other did the research on a fellowship from it. The result goes against the company's interest, which does not remove the need for another group to repeat it.
- The second is about maths at school. Programming at work may be different.
- The third has 18 people, and we read only its abstract.
- In the fourth, the studies it combines disagree a great deal with one another.

None of them says "do not use it". What recurs is something else: **the way you use it weighs more than whether you use it.**

## Six ways of using it, and what stayed in each head
Shen and Tamkin watched the screen recordings and sorted the people with an assistant into six groups [@shen2026, p. 13 and 14].

```svg alt="Bars of quiz scores for six groups: 86, 68 and 65 per cent for those who asked; 39, 35 and 24 per cent for those who handed over the thinking" legenda="The bar is the score in a quiz taken without the assistant; on the right, the minutes spent on the task. Figures from Shen and Tamkin. The groups were formed afterwards, from the videos: a clue, not proof."
<svg viewBox="0 0 400 408" font-family="system-ui"><rect width="400" height="408" fill="#0f1419"/><text x="12" y="26" font-size="15" text-anchor="start" fill="#b9c5d2">quiz score, without help</text><text x="12" y="58" font-size="15" text-anchor="start" fill="#e6edf3">Asked for code, then asked questions (2 people)</text><rect x="12" y="66" width="250" height="20" rx="4" fill="#1c2530"/><rect x="12" y="66" width="215" height="20" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="272" y="82" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">86%</text><text x="388" y="82" font-size="15" text-anchor="end" fill="#b9c5d2">24 min</text><rect class="move" x="12" y="66" width="8" height="20" fill="#34d399" opacity=".8"><animate attributeName="x" values="12;219;219" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/></rect><text x="12" y="112" font-size="15" text-anchor="start" fill="#e6edf3">Asked for code with an explanation (3)</text><rect x="12" y="120" width="250" height="20" rx="4" fill="#1c2530"/><rect x="12" y="120" width="170" height="20" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="272" y="136" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">68%</text><text x="388" y="136" font-size="15" text-anchor="end" fill="#b9c5d2">24 min</text><rect class="move" x="12" y="120" width="8" height="20" fill="#34d399" opacity=".8"><animate attributeName="x" values="12;174;174" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/></rect><text x="12" y="166" font-size="15" text-anchor="start" fill="#e6edf3">Asked about ideas only, wrote it alone (7)</text><rect x="12" y="174" width="250" height="20" rx="4" fill="#1c2530"/><rect x="12" y="174" width="162" height="20" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="272" y="190" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">65%</text><text x="388" y="190" font-size="15" text-anchor="end" fill="#b9c5d2">22 min</text><rect class="move" x="12" y="174" width="8" height="20" fill="#34d399" opacity=".8"><animate attributeName="x" values="12;166;166" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/></rect><path d="M12 209H388" stroke="#64748b" stroke-width="2" stroke-dasharray="6 6"/><text x="12" y="232" font-size="15" text-anchor="start" fill="#e6edf3">Handed it all over (4)</text><rect x="12" y="240" width="250" height="20" rx="4" fill="#1c2530"/><rect x="12" y="240" width="98" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="272" y="256" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">39%</text><text x="388" y="256" font-size="15" text-anchor="end" fill="#b9c5d2">19.5 min</text><rect class="move" x="12" y="240" width="8" height="20" fill="#fb8b8b" opacity=".8"><animate attributeName="x" values="12;102;102" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/></rect><text x="12" y="286" font-size="15" text-anchor="start" fill="#e6edf3">Began by asking, ended by handing over (4)</text><rect x="12" y="294" width="250" height="20" rx="4" fill="#1c2530"/><rect x="12" y="294" width="88" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="272" y="310" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">35%</text><text x="388" y="310" font-size="15" text-anchor="end" fill="#b9c5d2">22 min</text><rect class="move" x="12" y="294" width="8" height="20" fill="#fb8b8b" opacity=".8"><animate attributeName="x" values="12;92;92" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/></rect><text x="12" y="340" font-size="15" text-anchor="start" fill="#e6edf3">Asked for fix after fix (4)</text><rect x="12" y="348" width="250" height="20" rx="4" fill="#1c2530"/><rect x="12" y="348" width="60" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="272" y="364" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">24%</text><text x="388" y="364" font-size="15" text-anchor="end" fill="#b9c5d2">31 min</text><rect class="move" x="12" y="348" width="8" height="20" fill="#fb8b8b" opacity=".8"><animate attributeName="x" values="12;64;64" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/></rect><text x="12" y="394" font-size="15" text-anchor="start" fill="#b9c5d2">24 people in very small groups</text></svg>
```

Three things stand out.

**Asking for code was not the problem.** The group with the best score asked for finished code. Then it asked questions until it understood. From outside, it looks almost the same as the group that handed everything over and stopped there. The difference is the questions at the end.

**Asking for fix after fix was the worst of both worlds.** That was the slowest group and the one with the lowest score. Paste the error, receive a patch, paste the next error: it looks like work, it is as tiring as work, and it teaches nothing.

**Copying by hand did not help.** Those who typed out the machine's code letter by letter scored no better than those who pasted it [@shen2026, p. 15]. We learn from the effort of thinking, not from the effort of the fingers.

There is a fourth finding, half hidden. People working without an assistant met more errors on the way: three, against one, for the middle person of each group. And it was precisely in the questions about finding bugs that they did better [@shen2026, p. 11 and 17]. The error that annoys you on the screen is part of the lesson. Reading that error is the subject of [aula:lererro].

The groups hold between two and seven people and were formed afterwards, from the videos. Perhaps those who ask more already knew more. Treat the figure as a suggested habit, not as a law.

# linhas
## The same task, done again in one morning
Nilce asked to fix it herself. Ramiro sat beside her for the first half hour and then left, on purpose. The morning went like this. It is the script the author uses with people who are starting out, with invented times.

| Time | Nilce | The assistant |
|---|---|---|
| 9.00 | writes, without help, what she understood of the task and how she will prove it | closed |
| 9.20 | asks it to explain the file and put three questions to her | explains and asks |
| 9.45 | takes to Dirce the question she cannot answer | closed |
| 10.00 | writes four cases with the right result beside each | closed |
| 10.20 | runs the cases on the old function and sees a red | closed |
| 10.30 | asks for the smallest change that settles the red case | writes two lines |
| 10.45 | reads the whole difference and marks what she cannot explain | explains; she checks in the documentation |
| 11.15 | undoes the change in a copy and sees the red come back | closed |
| 11.30 | opens the review: what changed, the proof, what the machine wrote | drafts; she rewrites |

Count how often "closed" appears: five times, in nine rows. In those five lies the part that was hers.

## Ask for questions before you ask for code
The 9.20 request is the one that most changes a beginner's day, and it fits in two sentences:

"Explain what this file does, in up to ten lines, to someone who started a month ago. Then ask me three questions about the rule that I need to be able to answer before I change anything."

The second question that came back was: "what happens when the due date falls on a day the branch is closed?". The machine did not know the answer. It knew that this is a common question in lending systems. Nilce did not remember either. She got up and went to ask someone who knew.

**Why it works.** You change its role, from the one who answers for you to the one who shows you what is missing. **What it costs.** Ten to twenty minutes in which no code appears, which can make you anxious. **When not to use it.** On a task you have done many times. There the questions become decoration.

Other requests that teach, to keep near the keyboard:

- "Do not write code. Which ideas do I need to know to solve this?"
- "I am going to explain this function in my own words. Tell me where I went wrong."
- "Give me a hint, one only, without the solution."
- "Show me a similar example, on another subject, for me to adapt."
- "Why this line, and not the longer version I would write?"

The third is what the students in Turkey received in the group that lost nothing in the exam: hints in place of the answer [@bastani2025]. There, teachers prepared the hints for each exercise. Asking an ordinary assistant for this comes close, and nobody guarantees it will comply. If the whole solution arrives, close the window and try again on your own.

## The right result comes from you, and it comes first
At 10.00 Nilce wrote the table in her notebook, with Dirce beside her:

| Due | Returned | Days overdue | Who said so |
|---|---|---|---|
| Tuesday 17 | Tuesday 17 | 0 | Nilce, from the loan rule |
| Tuesday 17 | Friday 20 | 3 | Nilce, counting on her fingers |
| Sunday 22 | Monday 23 | 0 | Dirce, from the counter notice |
| Sunday 22 | Tuesday 24 | 1 | Dirce, counting from Monday |

The last column looks like excessive care. It is the lock. If the answer is "the assistant said so", the case does not count as proof. Choosing good cases is the subject of [aula:casos].

You may ask the machine for ideas of cases, and it helps: it recalls situations you forgot. The **right result** of each case is yours, or belongs to whoever knows the rule.

## Red, green and red once more
Now the four cases against the old function and the new one. `weekday()` returns 6 on a Sunday, and `timedelta(days=1)` is a duration of one day.

```python rodar
from datetime import date, timedelta


def old(due, returned):
    return max(0, (returned - due).days)


def new(due, returned):
    if due.weekday() == 6:
        due = due + timedelta(days=1)
    return max(0, (returned - due).days)


cases = [(17, 17, 0), (17, 20, 3), (22, 23, 0), (22, 24, 1)]


def check(name, function):
    for d, r, right in cases:
        got = function(date(2026, 3, d), date(2026, 3, r))
        colour = "green" if got == right else "RED"
        print(name, d, r, "got", got, "right", right, colour)


check("old", old)
check("new", new)
```

Look at the first two cases: they are green for both functions. They cannot see the change. They are still useful, because they warn you if somebody breaks the rest. But if Nilce had only those two, she would have sent for review a change with no proof whatsoever, and a screen full of green.

```svg alt="Vertical sequence: red lamp, the change, green lamp, undo in a copy, red lamp once more" legenda="Follow the column down. The second red is the one hardly anybody looks for, and it is the one that shows the test is worth having."
<svg viewBox="0 0 400 450" font-family="system-ui"><rect width="400" height="450" fill="#0f1419"/><circle cx="60" cy="50" r="24" fill="#3f2529" stroke="#fb8b8b" stroke-width="4"/><circle class="move" cx="60" cy="50" r="12" fill="#fb8b8b"><animate attributeName="opacity" values="1;.35;1" dur="3s" repeatCount="indefinite"/></circle><text x="100" y="44" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Red</text><text x="100" y="66" font-size="15" text-anchor="start" fill="#b9c5d2">the new case fails, as it should</text><path d="M60 76L60 107" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M60 116L54 105L66 105z" fill="#b9c5d2"/><rect x="12" y="116" width="376" height="56" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(22 132) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 8l-4 4l4 4" /><path d="M17 8l4 4l-4 4" /><path d="M14 4l-4 16" /></g><text x="58" y="140" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">The change</text><text x="58" y="161" font-size="15" text-anchor="start" fill="#b9c5d2">the smallest that settles the case</text><path d="M60 172L60 197" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M60 206L54 195L66 195z" fill="#b9c5d2"/><circle cx="60" cy="232" r="24" fill="#12302a" stroke="#34d399" stroke-width="4"/><circle class="move" cx="60" cy="232" r="12" fill="#34d399"><animate attributeName="opacity" values="1;.35;1" dur="3s" repeatCount="indefinite"/></circle><text x="100" y="226" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Green</text><text x="100" y="248" font-size="15" text-anchor="start" fill="#b9c5d2">every case passes</text><path d="M60 258L60 289" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M60 298L54 287L66 287z" fill="#facc15"/><rect x="12" y="298" width="376" height="56" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(22 314) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><text x="58" y="322" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Undo it, in a copy</text><text x="58" y="343" font-size="15" text-anchor="start" fill="#b9c5d2">take out the change only and run</text><path d="M60 354L60 379" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M60 388L54 377L66 377z" fill="#facc15"/><circle cx="60" cy="414" r="24" fill="#3f2529" stroke="#fb8b8b" stroke-width="4"/><circle class="move" cx="60" cy="414" r="12" fill="#fb8b8b"><animate attributeName="opacity" values="1;.35;1" dur="3s" repeatCount="indefinite"/></circle><text x="100" y="408" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Red once more</text><text x="100" y="430" font-size="15" text-anchor="start" fill="#b9c5d2">the test can see the change</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M60 76L60 108"/></circle><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2s" begin="-0.5s" repeatCount="indefinite" path="M60 172L60 198"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-1s" repeatCount="indefinite" path="M60 258L60 290"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-1.5s" repeatCount="indefinite" path="M60 354L60 380"/></circle></svg>
```

The practice has a short name: **the proof has to fail without the change.** Ask for the test first, see the red, make the change, see the green. Then, in a copy, take the change out and see whether the red returns. It costs five minutes. It is no use when the change does not alter what the program does, such as renaming something. The full cycle is in [aula:tdd].

## Nobody shortens the ruler to pass
A dangerous request, and a very common one: "make the tests pass". There are two roads to green. One fixes the code. The other changes the expected result in the test. The second is shorter, and the assistant may take it with no ill intent at all, because that is what you asked for.

Ask in a different way: "this case is right and the code does not meet it. Change only the code. If you think the case is wrong, stop and tell me why".

And, when you read, begin with the test files. An expected value that changed needs a person who can say why. This is one of the author's practices. The reason for it is Wednesday's story: a test adjusted to the code agrees with any code.

## Read the whole difference, in five passes
The **difference** is the list of lines that changed. People with years of practice may choose what to read more slowly. People who are learning read all of it, and that is a privilege: this is the last period in which the whole difference fits in your morning.

1. **The size.** You asked for two lines and forty arrived? Stop. Ask what the rest is, or start again with a smaller request.
2. **The tests.** Did any old expected value change? Did any test disappear?
3. **Line by line.** Beside each one, put a mark: I can explain it, or I cannot.
4. **The ones you cannot.** Ask the machine, and check its answer in the official documentation. It explains with the same assurance when it is right and when it is making things up.
5. **What is missing.** Which case in your notebook did nobody deal with?

At 10.45 Nilce marked one line only: `due.weekday() == 6`. Why 6? The assistant said that the week starts on Monday with zero. The Python documentation confirmed it. She also found out that there is an `isoweekday()`, in which Sunday is 7. One line, two minutes, and Friday's question would never again take her by surprise.

## Who does what
```svg alt="Two columns joined by arrows. On the left, what the assistant can do; on the right, what stays with the person: checking, cutting, stating the right result, reading and answering for it" legenda="Read across each row. For every kind of help on the left there is an action on the right that nobody does for you."
<svg viewBox="0 0 400 386" font-family="system-ui"><rect width="400" height="386" fill="#0f1419"/><text x="120" y="28" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">It can help</text><text x="306" y="28" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">Still yours</text><g transform="translate(108 36) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2l0 -4" /><path d="M12 2v2" /><path d="M9 12v9" /><path d="M15 12v9" /><path d="M5 16l4 -2" /><path d="M15 14l4 2" /><path d="M9 18h6" /><path d="M10 8v.01" /><path d="M14 8v.01" /></g><g transform="translate(294 36) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><rect x="12" y="72" width="176" height="46" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="22" y="101" font-size="15" text-anchor="start" fill="#e6edf3">explain a file</text><rect x="212" y="72" width="176" height="46" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="222" y="101" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">check the explanation</text><path d="M188 95L203 95" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M212 95L201 89L201 101z" fill="#b9c5d2"/><rect class="move" x="212" y="72" width="176" height="46" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.1;0.2;1" values="0;1;0;0"/></rect><rect x="12" y="128" width="176" height="46" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="22" y="157" font-size="15" text-anchor="start" fill="#e6edf3">propose four steps</text><rect x="212" y="128" width="176" height="46" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="222" y="157" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">cut what is extra</text><path d="M188 151L203 151" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M212 151L201 145L201 157z" fill="#b9c5d2"/><rect class="move" x="212" y="128" width="176" height="46" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.2;0.3;0.4;1" values="0;0;1;0;0"/></rect><rect x="12" y="184" width="176" height="46" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="22" y="213" font-size="15" text-anchor="start" fill="#e6edf3">suggest a case</text><rect x="212" y="184" width="176" height="46" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="222" y="213" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">state the right result</text><path d="M188 207L203 207" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M212 207L201 201L201 213z" fill="#b9c5d2"/><rect class="move" x="212" y="184" width="176" height="46" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.4;0.5;0.6;1" values="0;0;1;0;0"/></rect><rect x="12" y="240" width="176" height="46" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="22" y="269" font-size="15" text-anchor="start" fill="#e6edf3">write the change</text><rect x="212" y="240" width="176" height="46" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="222" y="269" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">read line by line</text><path d="M188 263L203 263" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M212 263L201 257L201 269z" fill="#b9c5d2"/><rect class="move" x="212" y="240" width="176" height="46" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.6;0.7;0.8;1" values="0;0;1;0;0"/></rect><rect x="12" y="296" width="176" height="46" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="22" y="325" font-size="15" text-anchor="start" fill="#e6edf3">draft the request</text><rect x="212" y="296" width="176" height="46" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="222" y="325" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">answer for it</text><path d="M188 319L203 319" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M212 319L201 313L201 325z" fill="#b9c5d2"/><rect class="move" x="212" y="296" width="176" height="46" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.8;0.9;1" values="0;0;1;0"/></rect><text x="200" y="370" font-size="15" text-anchor="middle" fill="#b9c5d2">the arrow does not come back by itself</text></svg>
```

A research group in Recife interviewed thirteen people working as interns or juniors in Brazil. What decided between using the machine or not, in almost every account, was neither the deadline nor the difficulty. It was the chance to check: they used it where they could judge the result, and avoided it where they could not [@bastos2026, p. 6]. One of them handed the machine a business rule they had not mastered. The customer was the one who noticed the error, and the team had to undo the operation [@bastos2026, p. 6].

These are thirteen people, reached through the researcher's own contacts [@bastos2026, p. 4]. We cannot say how many juniors work this way. We can copy their question: **if this comes back wrong, will I notice?**

# quebre
## The package that does not exist, always under the same name
The first pass showed an invented function. With packages there is an aggravating factor. Spracklen and colleagues repeated ten times each request that had produced an invented name. In 43% of cases, the same false name came back all ten times [@spracklen2024, p. 9]. A mistake that repeats is a mistake somebody can foresee, register and fill with malicious code.

That is why "the package exists in the index" does not prove it can be trusted: it may have been created yesterday, to wait for you [@spracklen2024, p. 2]. Before installing something the machine suggested, one first question has an exact answer: does this already come with Python?

```python rodar
import sys

suggested = ["datetime", "calendar", "quick_overdue"]
for name in suggested:
    if name in sys.stdlib_module_names:
        print(name, "-> already comes with Python")
    else:
        print(name, "-> STOP: who maintains it? since when?")
```

We invented `quick_overdue`. For anything that does not come with Python, find the project's official page, see who maintains it and for how long, and ask someone on the team before you install it.

## The safer it looks, the more it is worth checking
In one experiment, 47 people did security-related tasks, some with an assistant and some without. Those who had the assistant wrote less secure code. They were also more likely to believe it was secure [@perry2023, p. 1 and 3]. It dates from 2023, with a tool of that time, and the group without an assistant had only 14 people. The lesson that does not age is the combination: confidence went up as quality went down.

Passwords, permissions, people's data and money are the four subjects in which, at this step, you trust neither the machine nor yourself alone. Call someone.

## The second conversation with Ramiro
Back to Dirce's call. Nilce found the cause in twenty minutes. The hard part was the conversation that came next.

There were three things she could say to Ramiro. "It was the AI" is true and helps nobody: the machine is not going to apologise to Abílio. "You approved it" is also true, and the conversation would end there. She chose the third:

"I've found what caused the block. A loan due on a Sunday should be due on Monday, and the function counts it as overdue. I was the one who asked without stating that rule, and the test that came with it repeated the mistake. Eleven people are affected. Dirce can clear them by hand now if you use your access. I'll send the fix today, with cases I wrote myself and checked with her."

Ramiro was quiet for a moment. "I saw green and moved on," he said. "And I didn't ask where the tests came from."

The team had three ways out, and each one makes something worse:

- **Ban the assistant for juniors.** It protects for a month. After that someone uses it in secret, and then nobody helps them use it well.
- **Leave things as they are and ask for more care.** It costs nothing today. Care requested in a meeting lasts until the first busy week.
- **Change what "done" means.** Whoever sends a change explains three lines chosen by someone else and says where each expected result came from. Deliveries get slower.

They chose the third, for everybody. A surprise followed: in the first week, two colleagues with years in the house also got stuck explaining a line. It hurt them more than it hurt Nilce.

There was one loss nobody had foreseen. Before the assistant, Nilce used to ask Ramiro about ten small questions a week. Now most of them went to the machine. He missed them and did not say so, because it seemed silly. The small questions were how he knew what she was thinking about. They agreed on fifteen minutes every Thursday, for her to tell him one thing she had learned and one she still does not understand. The change shows up in the Brazilian interviews too: in place of "how do I do this?", the question to the experienced colleague becomes "is what I did right by the company's rule?" [@bastos2026, p. 6].

## When to leave the window closed
- **The first time you study an idea.** Try for 20 minutes, get it wrong, and only then ask for a hint. The limit is the author's own arrangement, not a figure from research.
- **When the doubt is about the business rule.** Dirce is the one who knows. The machine will answer anyway, in a handsome sentence.
- **With people's data.** Name, telephone, the history of who borrows what: none of it goes into the conversation. Swap in invented data. And find out what your organisation allows.
- **With a password or key.** Never, not even "only to test". What to do when one escapes is in [aula:segredovazado].
- **At five in the afternoon, with a large difference.** When you are tired, you approve. Leave it for the next morning.
- **Once a week, on purpose.** Rebuild the hardest part of the week from memory. It is uncomfortable, and it is the best thermometer there is. The reason is in [aula:recordar].

# agora
In the solutions, compare the reasoning, not the words.

::: exercicio 1. Wednesday's request
Rewrite Nilce's request in four parts: goal, context, limits and how to check. Include the Sunday rule, and ask the assistant to stop if something is unclear.
:::

::: solucao
**Goal:** count the days a loan is overdue. **Context:** the branches close on Sundays; a loan due on a Sunday is due on Monday; returning early means zero days overdue. **Limits:** only the library that comes with Python; change one function, and no existing test. **Check:** due Sunday 22/3/2026 and returned Monday 23/3 gives 0; returned Tuesday 24/3 gives 1; due Tuesday 17/3 and returned Friday 20/3 gives 3. "If a rule is missing, ask before you write."

**From 0 to 5:** one point for each part, and one for the instruction to stop and ask. If the Sunday rule is missing, the highest mark is 3: that was the one nobody had mentioned.
:::

::: exercicio 2. Which cases prove anything?
A colleague asked the machine for the bank holiday fix: if a loan is due on a bank holiday, it is due the next day. He shows three green tests: due on an ordinary day and returned that day; due on an ordinary day and returned two days later; due on an ordinary day and returned early. What do you write in the review?
:::

::: solucao
All three cases use an ordinary day. They pass with the fix and would pass without it, so none of them proves the change. The bank holiday case is missing, and so are the edges: a holiday on the day before a Sunday, and two holidays in a row.

A possible comment: "the three tests stay green if I take the change out. Could you include a loan due on a bank holiday, with the result Dirce confirms? And what happens if the holiday is on a Saturday, given that Sunday is closed?".

**From 0 to 5:** 2 for noticing that no test can see the change; 1 for asking for the holiday case; 1 for an edge; 1 for asking who supplies the right result. Take one point off if the comment is about the person and not the test.
:::

::: exercicio 3. Explaining three lines
Take a change of yours from the past week, made with an assistant. Ask someone to pick three lines. Explain each one aloud, without opening the conversation with the machine: what it does, why it is there and what would happen without it.
:::

::: solucao
There is no answer key, and there is a scale. **From 0 to 5:** one point for each line for which you said what it does; one point if, for at least two, you said what would happen without it; one point if you admitted clearly what you did not know.

Below 3, the change is not yours yet. Go back to the 10.45 step. Scoring 2 this week and 4 a month from now is exactly what we expect of someone who is starting out.
:::

## The card that travels with the change
Four lines, in the text of the review. This is Nilce's:

| Field | Filled in |
|---|---|
| What the machine did | explained the file; wrote the two Sunday lines; drafted this text |
| What I did | the four cases and their results; the full reading; checking `weekday` in the documentation |
| Who confirmed the rule | Dirce, at the branch, on Tuesday 24 March |
| What I still do not know | what to do when a loan is due on a bank holiday |

And this is yours, to copy:

| Field | Fill in |
|---|---|
| What the machine did | |
| What I did | |
| Who confirmed the rule | |
| What I still do not know | |

The last line takes courage the first time. It is the one that most helps the reviewer, because it says where to look.

## Your week, in minutes
- **Every day, 5 minutes:** before the first request, write without help what you understood of the task.
- **On each task, 10 minutes:** ask for the three questions and take one of them to a person.
- **On each change, 5 minutes:** take the change out in a copy and look for the red.
- **On Thursday, 15 minutes:** tell someone one thing you learned and one you still do not understand.
- **On Friday, 40 minutes:** rebuild the hardest part of the week from memory, without an assistant.

That is close to two hours in a week with three tasks. It is the price of the second delivery, the one nobody sees.

# lembrar
## What is firm and what is still under discussion
**Well supported.** An assistant improves performance while it is switched on. Performance with help does not show what stayed in the person. The user's own feeling is a poor measure of time and of learning.

**Likely, with few studies.** Asking, requesting an explanation and receiving hints preserve more than handing over the task. The basis is small groups, one school and an hour of work.

**Open.** What happens to people who spend years starting out this way. The studies we read last from one hour to a few months. Shen and Tamkin call for long studies, in real work, and with assistants that do the whole task alone [@shen2026, p. 19].

**Experience, and many people agree.** The order of the morning, the 20 minutes and the three questions are the author's practices. In this search we did not find an experiment that tests the set.

One piece of good news for anyone studying. In a small study at the Federal University of Minas Gerais, three people with different levels of experience tried to build the same application with the same assistant. The novice could not finish, and the most experienced wrote the best code [@silva2025, abstract]. Three people are too few for a conclusion. Even so, it is good to remember on a discouraging day: the tool was the same, and what changed the result was what each person knew.

## One step up
**A mid-level developer** hands the machine the whole task and finds its mistake before the reviewer does. That comes from many mornings like Nilce's. The next step is [aula:iaparalelo], in which the work is divided among several assistants.

**Someone who runs the organisation** would read this story from another place. The system rewarded the code opened at 11 on Wednesday. Nobody measured the three unexplained lines, or the eight minutes Ramiro had. If the plan counts on the machine's speed and sets aside no hours for reviewing and learning, the bill arrives: today at Dirce's counter, and some years from now in the shortage of people who know how to check. The question for a director is not "how many already use it?". It is "what did a person read, understand and approve?".

In one sentence: use the machine to ask more questions, and sign only what you can explain.
