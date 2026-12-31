# ideia
## The weekend when Jandira wrote 41 rules
A technical standard is the small set of choices a team has agreed not to argue about again with every change. This lesson tells how a brand-new tech lead wrote too many rules, watched nobody follow them and started again with six.

Everything here is invented. The **Maré Alta Network** takes books to coastal towns in 14 buses. The system that records the loans is looked after by six people: **Jandira**, a senior developer until the other day and now tech lead; **Cosme**, the longest-serving; **Aurora**, senior; **Teodoro**, mid-level; **Lívia**, junior; **Benjamim**, the intern. **Zuleica** is the manager. **Otoniel** looks after product.

On Monday 15 March 2027, at 6.30 pm, 37 readers got the message "your book is overdue". It was not. They had until 9.30 that night, and many were on their way to the bus with the book in their bag. The computer on the bus stored the time on the wall, without saying where that wall was. The central computer read the same figure as universal time, three hours ahead. The gap turned into an accusation.

Jandira took it home with her. Over Saturday and Sunday she wrote the document that, in her mind, would stop the next mistake: 41 rules, from time zones to the length of a line. It looked good. On Monday she told the team.

```svg alt="Timeline from March to June 2027: false notices, 41 rules, more false notices, the meeting, the check and an empty list" legenda="The rule existed on paper on 12 April. The mistake stopped once it had a reason, a sensible size and a check. Read from top to bottom."
<svg viewBox="0 0 400 354" font-family="system-ui"><rect width="400" height="354" fill="#0f1419"/><path d="M124 30V320" stroke="#64748b" stroke-width="3"/><text x="104" y="35" font-size="15" text-anchor="end" fill="#b9c5d2">15 Mar</text><circle cx="124" cy="30" r="7" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><g transform="translate(142 18) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v10a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-10" /><path d="M3 7l9 6l9 -6" /></g><text x="174" y="28" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">37 false notices</text><text x="174" y="48" font-size="15" text-anchor="start" fill="#b9c5d2">the hour with no time zone</text><text x="104" y="93" font-size="15" text-anchor="end" fill="#b9c5d2">22 Mar</text><circle cx="124" cy="88" r="7" fill="#b9c5d2" stroke="#0f1419" stroke-width="2"/><g transform="translate(142 76) scale(1)" fill="none" stroke="#b9c5d2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="174" y="86" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">41 rules announced</text><text x="174" y="106" font-size="15" text-anchor="start" fill="#b9c5d2">written by one person</text><text x="104" y="151" font-size="15" text-anchor="end" fill="#b9c5d2">12 Apr</text><circle cx="124" cy="146" r="7" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><g transform="translate(142 134) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v10a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-10" /><path d="M3 7l9 6l9 -6" /></g><text x="174" y="144" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">12 false notices</text><text x="174" y="164" font-size="15" text-anchor="start" fill="#b9c5d2">same mistake, another file</text><text x="104" y="209" font-size="15" text-anchor="end" fill="#b9c5d2">14 Apr</text><circle cx="124" cy="204" r="7" fill="#facc15" stroke="#0f1419" stroke-width="2"/><g transform="translate(142 192) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="174" y="202" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">The scars meeting</text><text x="174" y="222" font-size="15" text-anchor="start" fill="#b9c5d2">41 become 6</text><text x="104" y="267" font-size="15" text-anchor="end" fill="#b9c5d2">10 May</text><circle cx="124" cy="262" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><g transform="translate(142 250) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="174" y="260" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">The machine starts blocking</text><text x="174" y="280" font-size="15" text-anchor="start" fill="#b9c5d2">27 old faults on the list</text><text x="104" y="325" font-size="15" text-anchor="end" fill="#b9c5d2">28 Jun</text><circle cx="124" cy="320" r="7" fill="#34d399" stroke="#0f1419" stroke-width="2"/><g transform="translate(142 308) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="174" y="318" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Old list down to zero</text><text x="174" y="338" font-size="15" text-anchor="start" fill="#b9c5d2">seven weeks later</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="6.6000000000000005s" begin="-0s" repeatCount="indefinite" path="M124 30L124 320"/></circle></svg>
```

Three weeks later the same mistake came back, in another file, and sent 12 more false notices. The rule that would have prevented it was number 17.

**In one sentence.** Writing the rule and having the rule are two different jobs.

## A standard has four parts, and her document had one
A team rule should fit in four lines: what we do, why we do it, when it is right to do otherwise, and how we find out that somebody did not do it.

::: definicao A team rule, in this lesson
A short agreement with a **rule** (the action expected), a **reason** (the damage it avoids, ideally damage that has already happened), an **exception** (when leaving the rule is right, and what you write when you do) and a **check** (who or what notices the lapse, and when). Without the check, it is advice. Without the reason, it is an order.
:::

```svg alt="Four cards for rule R1: rule, reason, exception and check" legenda="The four parts of a rule. Remove the check and you have advice; remove the reason and you have an order. The outline lights up in reading order."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><rect x="8" y="8" width="384" height="61" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(20 20) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="60" y="35" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Rule</text><text x="60" y="57" font-size="15" text-anchor="start" fill="#e6edf3">Every instant is stored with a zone.</text><rect class="move" x="8" y="8" width="384" height="61" rx="9" fill="none" stroke="#6aaeff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6.4s" repeatCount="indefinite" keyTimes="0;0.125;0.25;1" values="0;1;0;0"/></rect><rect x="8" y="79" width="384" height="82" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(20 91) scale(1.17)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v10a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-10" /><path d="M3 7l9 6l9 -6" /></g><text x="60" y="106" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Reason</text><text x="60" y="128" font-size="15" text-anchor="start" fill="#e6edf3">49 readers were told off three hours</text><text x="60" y="149" font-size="15" text-anchor="start" fill="#e6edf3">before their books were due.</text><rect class="move" x="8" y="79" width="384" height="82" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6.4s" repeatCount="indefinite" keyTimes="0;0.25;0.375;0.5;1" values="0;0;1;0;0"/></rect><rect x="8" y="171" width="384" height="82" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(20 183) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M5 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M15 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M7 8l0 8" /><path d="M9 18h6a2 2 0 0 0 2 -2v-5" /><path d="M14 14l3 -3l3 3" /></g><text x="60" y="198" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Exception</text><text x="60" y="220" font-size="15" text-anchor="start" fill="#e6edf3">A date with no time. An old device,</text><text x="60" y="241" font-size="15" text-anchor="start" fill="#e6edf3">with a note beside it and an end date.</text><rect class="move" x="8" y="171" width="384" height="82" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6.4s" repeatCount="indefinite" keyTimes="0;0.5;0.625;0.75;1" values="0;0;1;0;0"/></rect><rect x="8" y="263" width="384" height="61" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(20 275) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="60" y="290" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Check</text><text x="60" y="312" font-size="15" text-anchor="start" fill="#e6edf3">The machine blocks and says what to do.</text><rect class="move" x="8" y="263" width="384" height="61" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6.4s" repeatCount="indefinite" keyTimes="0;0.75;0.875;1" values="0;0;1;0"/></rect></svg>
```

The document of 41 had the first line of each and nothing more. "Always use a time zone." A reader would not learn about the 37 people. They would not know whether it covers a date of birth, which has no time. And nobody would find out if the rule was broken.

The line between obligation and advice is an old one in internet engineering. Since 1997, a short document has fixed the sense of "must", "should" and "may" in specifications. *Should* was given a precise meaning: there may be a valid reason not to do it, but the person has to understand and weigh the consequences first. The same text asks for the strong words to be used with care and sparingly, only where the parties need them to understand each other or to limit harm [@bradner1997, sections 3 and 6]. A standard in which everything is compulsory spends that force on the space after a comma.

## Neighbours that are not the same thing
Four things get mixed up with the team's standard, and the mix-up is what fattens the document.

- **Guide.** Explains a good way of working. It does not bind. "The industry does it this way" lives here, with a source and a date.
- **Decision.** Records a choice between options, with what was given up. The record itself belongs to [aula:adr].
- **Format.** Spaces, quotation marks, the order of imports. A program tidies it, and nobody needs to memorise it.
- **Law and contract.** The team complies and does not vote.

Keeping good practice apart from house decisions is **the author's own practice**. A supplier's advice does not bind someone who never agreed to it. If it has become a rule here, somebody writes the decision, with a name and a day.

The style guide for the Python language reaches the same idea by another road. Consistency within a project weighs more than consistency with the general guide, and you need to know when to be inconsistent, because sometimes the recommendation does not apply [@pep8, introduction]. The document many people use to close an argument opens by giving permission to leave it.

**In one sentence.** A rule is what gets checked; the rest is a guide, a decision, a format or the law.

## What belongs to the tech lead here
The tech lead answers for the team **having** a standard that works. She does not answer for being its author.

There are three jobs. She **calls the meeting**: nobody else is in the habit of stopping the team for an hour to talk about rules. She **cuts**: every conversation about standards tends to grow, and somebody has to ask what goes. And she **submits**: the rule applies to her first.

The third teaches the most. One Friday in May, at 5.10 pm, the check blocked a change of Jandira's own. One line was missing its time zone. Otoniel had a demonstration at 5.30 with the council of one of the towns. She had permission to override it, with a click only she could see.

She did not. She warned Otoniel of the delay, fixed the line and waited for the check to run again. The demonstration began at 5.50, with the council looking at the clock. Otoniel was annoyed, and rightly so.

On Monday, Teodoro remarked: "I saw in the history that it blocked you." He said nothing more. From that week on, he stopped asking her to wave his changes through.

The price was twenty minutes of a client's time and a displeased colleague. In a real emergency, with readers at the door of the bus, she would use the written exception, with her name on it. A demonstration was not one.

**In one sentence.** A standard is worth what it is worth for the person who could escape it.

# imagine
## The restaurant kitchen has six rules on the wall
Think of the kitchen of a seaside restaurant. There is a short poster on the wall: a dirty knife does not go back on the bench; raw chicken has its own board; you announce a hot pan out loud. Each line remembers a cut, an upset stomach, a burn.

How to chop an onion is not on the wall. Newcomers learn by watching, and the chef corrects them on the spot.

The picture is right about size and origin: few lines, each one paid for by an accident. It misleads on one point. In a kitchen, everybody sees the dirty knife. In code, the hour with no zone sits quietly for three weeks and turns up on a reader's phone. That is why a software team needs a fourth part, the check, which a kitchen gets for free.

# preveja
## How many rules fit in the head of somebody in a hurry?
Before you see the numbers, take a guess: of the 41 rules, how many did the team follow without being chased?

Jandira counted. In the three weeks after the announcement, 26 changes came in. The page with the standard was opened by three people. Seventeen changes broke at least one rule. One of them, by Teodoro, got 23 comments from her in a single afternoon.

Twenty-one were about form: names, spaces, ordering. Two were about the hour with no zone, the only thing there that could hurt a reader. Teodoro fixed nineteen, answered "ok" to the rest and merged the code. Among those that slipped by were the two that mattered. On Monday 12 April, the 12 false notices went out.

Jandira had written the rule, pointed out the lapse and lost. What killed the right warning was the company of the other twenty-one.

## Every rule charges rent, even when nobody reads it
Intuition says one rule too many does no harm: at worst, it goes unused. People who have kept style guides for years disagree. Google's book on software engineering lists, among the principles behind its rules, that each one has to pull its weight. Asking everybody to learn and adapt to a new rule has a cost. With too many rules it becomes hard to remember the ones that matter, and newcomers learn more slowly. So they leave out what they expect to be self-evident [@schwartz2020].

That is a company's account of itself, not a measurement. A measurement of another kind points the same way. Cathal Boogerd and Leon Moonen compared, in one industrial program, where a standard of 72 rules was broken and where the defects appeared. **Nine** rules pointed to faulty lines better than chance. **Twenty-nine** never hit one. And since every fix has some chance of introducing a mistake, enforcing the useless rules may leave the program worse off [@boogerd2008, p. 14, 17]. It was a single project, in C. The lesson that travels is the question: has this rule, here, ever caught anything?

## Silence after the announcement looks like agreement
When Jandira announced the 41, she asked if there were any questions. Nobody spoke. She wrote down: "team agrees".

Four people had four different reasons to keep quiet. Cosme had already seen two standards born and buried. Aurora thought criticism would sound like sour grapes. Teodoro had not read it. Lívia had read all of it and was frightened.

Some questions do not let silence pass for a yes. "Which of these will you **not** manage to follow next week?" asks for an answer with a rule's name in it. "If you had to drop ten, which would they be?" gives permission to criticise. "Any questions?" does neither.

## "The review will catch it" is the most expensive guess
The other common bet is that human review makes the standard stick. DongGyun Han and colleagues looked at 16,442 reviews in four open projects. Style violations **built up** as the code grew, even though everything went through review. In 1,268 reviews where some violation went away, they read case by case: only a minority had gone because somebody pointed it out. And when somebody did, the median wait for the comment was over 24 hours [@han2020, p. 1, 7].

Notice what that does to a person's week. The author waits a day to hear that a bracket is missing. A machine would say so in seconds, with no irony and no audience.

::: debate So is review useless for the standard?
It is useful for the part that calls for judgement. Han and colleagues conclude that people are neither effective nor consistent at preventing violations of form [@han2020]. That says nothing about the rule "the due date is worked out in one place only", which means understanding what a due-date calculation is.

How this lesson divides it: what a machine sees without error stays with the machine; what needs reading stays with people, in small amounts. What to do with the review that remains is in [aula:tlrevisao].
:::

**In one sentence.** One rule too many hides the one that mattered.

# rodar
## Wednesday 14 April: everybody brings a scar
Two days after the second false notice, Jandira closed the document of 41 and booked an hour with the team. She sent a short message: "I got the size wrong. Please each bring **one** thing that has gone wrong here and that you do not want to see again. No names of culprits."

She opened with her own account, not other people's: "I wrote 41 rules. I spent two of my comments on what mattered and twenty-one on what did not. I would like to redo it with you."

The scars came out. Teodoro brought the time bus 3 spent two days sending nothing, because an error was being swallowed in silence. Aurora brought the due date worked out one way on the screen and another on the server. Benjamim, embarrassed, said he did not know how to undo a change to a table and had asked for help on the side.

Cosme waited for everybody else to speak. "The time zone has been in my notebook since 2023," he said. "Nobody asked."

There was a silence. Jandira said what she could: "I should have asked before I wrote. May I see the notebook?"

And Lívia, right at the end: "I thought we had to memorise the 41. I stopped sending small changes, so as not to get it wrong." She had not sent one in two weeks. Nobody had noticed.

That sentence cost Jandira more than the 12 notices. The standard that was meant to make beginners feel safe had made the newest person vanish.

## Where the 41 went
They did not go in the bin. They went to four places, and each has a different cost.

```svg alt="Bars: 22 rules became format, 8 were deleted, 5 became a guide and 6 stayed" legenda="Where the 41 rules went. More than half was work for a machine. Compare the lengths and read the note on the right."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><text x="8" y="25" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Format</text><text x="392" y="25" font-size="15" text-anchor="end" fill="#b9c5d2">a program tidies it</text><rect x="8" y="34" width="254" height="24" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="270" y="52" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">22</text><circle class="pulso" r="4" fill="#6aaeff"><animateMotion dur="2.6s" begin="-0.0s" repeatCount="indefinite" path="M12 46L254 46"/></circle><text x="8" y="91" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Deleted</text><text x="392" y="91" font-size="15" text-anchor="end" fill="#b9c5d2">nobody knew the reason</text><rect x="8" y="100" width="92" height="24" rx="5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="108" y="118" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">8</text><circle class="pulso" r="4" fill="#fb8b8b"><animateMotion dur="2.6s" begin="-0.4s" repeatCount="indefinite" path="M12 112L92 112"/></circle><text x="8" y="157" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Guide</text><text x="392" y="157" font-size="15" text-anchor="end" fill="#b9c5d2">advice, not binding</text><rect x="8" y="166" width="58" height="24" rx="5" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="74" y="184" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">5</text><circle class="pulso" r="4" fill="#c084fc"><animateMotion dur="2.6s" begin="-0.8s" repeatCount="indefinite" path="M12 178L58 178"/></circle><text x="8" y="223" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Rules</text><text x="392" y="223" font-size="15" text-anchor="end" fill="#b9c5d2">stay on the wall</text><rect x="8" y="232" width="69" height="24" rx="5" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="85" y="250" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">6</text><circle class="pulso" r="4" fill="#34d399"><animateMotion dur="2.6s" begin="-1.2000000000000002s" repeatCount="indefinite" path="M12 244L69 244"/></circle></svg>
```

**Twenty-two** were format. A program began tidying the text on save, and that was the end of it. **Eight** were deleted: nobody in the room could say what problem they avoided. **Five** became a guide, a page you read when you want to. **Six** stayed.

Aurora asked the question that cut the most: "If somebody breaks this one, who rings up to complain?" If the answer was "nobody", the rule came off the wall.

## The six that stayed
Maré Alta's poster fits on one screen:

| Rule | Reason | Exception | Who notices |
|---|---|---|---|
| **R1** Time is stored with a zone | 49 false notices in March and April | a date with no time, such as a birthday | machine, blocks |
| **R2** An error is never swallowed | bus 3 was mute for two days | none in the sync; on screen, only with a message | machine, blocks |
| **R3** Due dates are worked out in `domain`, which knows neither screen nor database | two sums, two due dates | none so far | machine, blocks |
| **R4** A change to a loan rule brings a test that used to fail | a fix that undid another fix | urgency on a stop night: the test comes within 2 working days | people, in review |
| **R5** A reader's name and phone number stay out of the run log | the law and the reader's trust | none, and the team cannot change this one alone | machine, warns |
| **R6** A new table can be undone | Benjamim stuck on a Friday | adding an empty column | machine, blocks |

The table shows **the author's own practice**: few rules, each with the reason and the exception written beside it. A rule with no written exception gets broken in secret. With one, a person knows when they are outside it and what they have to say. The warning sign is practical too: with more than two exceptions to the same rule, the rule is probably wrong.

## The conversation with Cosme, the next day
Cosme's notebook was an unpaid bill. Jandira went to see him alone, on Thursday morning, with a coffee and one question.

"You knew about the time zone in 2023. What would have made you tell me?"

He took his time. "In 2023 I did tell. I told the person who had your job. He said he would look into it."

She did not defend herself, nor her predecessor. "And what else is in that notebook?"

There were eleven notes. Seven were about things the new system had already solved. Four still held. One of them became R2. Cosme agreed to have the notebook copied into the repository, on one condition: that the notes kept their original dates. "I do not want it to look as if I only remembered now."

The question "what would have made you tell me?" works because it treats silence as a fault in the path, not in the person. "Why did you not say so?" asks for an excuse. Spreading what lives in one head alone is a bigger job, and it is in [aula:tlsozinho].

## Rule R1 in code, for you to run
A rule a machine can see becomes a small program. The one below reads a file as a tree, not as text, and looks for two actions: asking for the time without naming the zone, and catching an error in order to do nothing.

```python rodar
import ast

FILE = """
from datetime import datetime, timezone

def record(book):
    return book, datetime.now()

def send(batch):
    try:
        batch.post()
    except Exception:
        pass

def stamp():
    return datetime.now(timezone.utc)
"""


def r1(node):
    return (
        isinstance(node, ast.Call)
        and ast.unparse(node.func) == "datetime.now"
        and not node.args
        and not node.keywords
    )


def r2(node):
    return isinstance(node, ast.ExceptHandler) and all(isinstance(x, ast.Pass) for x in node.body)


RULES = [
    ("R1", r1, "instant with no zone; use timezone.utc"),
    ("R2", r2, "error swallowed; log it or let it rise"),
]


def check(text):
    found = []
    for node in ast.walk(ast.parse(text)):
        for name, test, advice in RULES:
            if test(node):
                found.append((node.lineno, name, advice))
    return sorted(found)


for line, name, advice in check(FILE):
    print(f"line {line}: {name}, {advice}")
```

Look at the message. It gives the place, the name of the rule and what to do. Somebody reading it at eleven at night does not need to open the poster.

The program makes mistakes too, and it is worth knowing where. If somebody writes `from datetime import datetime as d` and calls `d.now()`, it sees nothing. It catches carelessness, not cunning. For a team of six people acting in good faith, that settles nearly everything.

## R3 does not need a program of your own
For "the domain knows neither screen nor database" there is a ready-made tool. Import Linter reads a list of layers, from top to bottom, and refuses an import that climbs, including one that goes through a module in between [@importlinter]. The extract below is for reading only and was not run here:

```ini
[importlinter]
root_package = mare

[importlinter:contract:layers]
name = R3 due dates live in the domain
type = layers
layers =
    mare.screen
    mare.services
    mare.domain
```

The name of the contract is the name of the rule. When it fails, the person reads "R3" and knows which line of the poster holds the reason. Why layers are kept apart belongs to [aula:camadas]; when to turn architecture into a test, to [aula:fitness].

**In one sentence.** A good rule starts with damage told out loud and ends with a message that says what to do.

# linhas
## The machine blocks, warns or stays silent
Not every check deserves the same force. There are three, and the choice depends on how often the machine is wrong and how much a missed fault costs.

```svg alt="Grid of the six rules: R1, R2, R3 and R6 block; R5 warns; R4 is read by people" legenda="Who notices each fault. Only one of the six depends on somebody remembering to look. Read one row at a time."
<svg viewBox="0 0 400 370" font-family="system-ui"><rect width="400" height="370" fill="#0f1419"/><g transform="translate(186 8) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 13a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v6a2 2 0 0 1 -2 2h-10a2 2 0 0 1 -2 -2v-6" /><path d="M11 16a1 1 0 1 0 2 0a1 1 0 0 0 -2 0" /><path d="M8 11v-4a4 4 0 1 1 8 0v4" /></g><text x="198" y="52" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">blocks</text><g transform="translate(263 8) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="275" y="52" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">warns</text><g transform="translate(340 8) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="352" y="52" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">people read</text><text x="8" y="83" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">R1</text><text x="8" y="102" font-size="15" text-anchor="start" fill="#b9c5d2">hour with zone</text><rect x="163" y="64" width="71" height="44" rx="7" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="198" y="92" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">yes</text><rect x="240" y="64" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="275" y="92" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect x="317" y="64" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="352" y="92" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect class="move" x="161" y="62" width="230" height="48" rx="8" fill="none" stroke="#ffffff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="9.0s" repeatCount="indefinite" keyTimes="0;0.083;0.167;1" values="0;1;0;0"/></rect><text x="8" y="133" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">R2</text><text x="8" y="152" font-size="15" text-anchor="start" fill="#b9c5d2">silent error</text><rect x="163" y="114" width="71" height="44" rx="7" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="198" y="142" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">yes</text><rect x="240" y="114" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="275" y="142" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect x="317" y="114" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="352" y="142" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect class="move" x="161" y="112" width="230" height="48" rx="8" fill="none" stroke="#ffffff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="9.0s" repeatCount="indefinite" keyTimes="0;0.167;0.25;0.333;1" values="0;0;1;0;0"/></rect><text x="8" y="183" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">R3</text><text x="8" y="202" font-size="15" text-anchor="start" fill="#b9c5d2">due date in domain</text><rect x="163" y="164" width="71" height="44" rx="7" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="198" y="192" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">yes</text><rect x="240" y="164" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="275" y="192" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect x="317" y="164" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="352" y="192" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect class="move" x="161" y="162" width="230" height="48" rx="8" fill="none" stroke="#ffffff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="9.0s" repeatCount="indefinite" keyTimes="0;0.333;0.417;0.5;1" values="0;0;1;0;0"/></rect><text x="8" y="233" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">R4</text><text x="8" y="252" font-size="15" text-anchor="start" fill="#b9c5d2">test with a fix</text><rect x="163" y="214" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="198" y="242" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect x="240" y="214" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="275" y="242" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect x="317" y="214" width="71" height="44" rx="7" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="352" y="242" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">yes</text><rect class="move" x="161" y="212" width="230" height="48" rx="8" fill="none" stroke="#ffffff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="9.0s" repeatCount="indefinite" keyTimes="0;0.5;0.583;0.667;1" values="0;0;1;0;0"/></rect><text x="8" y="283" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">R5</text><text x="8" y="302" font-size="15" text-anchor="start" fill="#b9c5d2">data in the log</text><rect x="163" y="264" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="198" y="292" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect x="240" y="264" width="71" height="44" rx="7" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="275" y="292" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">yes</text><rect x="317" y="264" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="352" y="292" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect class="move" x="161" y="262" width="230" height="48" rx="8" fill="none" stroke="#ffffff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="9.0s" repeatCount="indefinite" keyTimes="0;0.667;0.75;0.833;1" values="0;0;1;0;0"/></rect><text x="8" y="333" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">R6</text><text x="8" y="352" font-size="15" text-anchor="start" fill="#b9c5d2">table can go back</text><rect x="163" y="314" width="71" height="44" rx="7" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="198" y="342" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">yes</text><rect x="240" y="314" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="275" y="342" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect x="317" y="314" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="352" y="342" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect class="move" x="161" y="312" width="230" height="48" rx="8" fill="none" stroke="#ffffff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="9.0s" repeatCount="indefinite" keyTimes="0;0.833;0.917;1" values="0;0;1;0"/></rect></svg>
```

**Block.** The change does not go in. This only works when the machine practically never accuses the innocent. R1, R2, R3 and R6 are here.

**Warn.** The change goes in, with an automatic comment beside the line. This works when mistakes are possible. R5 lives here: the word "name" turns up in file names, town names, bus names.

**People read.** R4 depends on somebody understanding whether that test proves anything. A person can look after one or two rules like that per review. Not eleven.

Teams that do this on a large scale arrived at a useful measure. A warning is an **effective false alarm** when the person did nothing good after it, even if it was technically right. At Google, a new check only enters review if fewer than 10% of its warnings are false alarms of that kind [@sadowski2020]. For anything that stops the build, the ceiling is zero [@sadowski2018, p. 62]. The judge is whoever receives the warning, not whoever wrote the rule.

Jandira measured R5 for three weeks, with the sound off: 14 warnings, 6 of which led to a fix. Effective false alarms of 8 in 14, or 57%. Switched on like that, within a month nobody would look. She swapped the list of words for two exact fields, `reader.name` and `reader.phone`. In the next count, 5 warnings and 5 fixes. The numbers are invented and small. The method can be copied: three weeks of silence, count, and only then switch it on.

## The past is not mended in a day: the ratchet
On Monday 10 May, the first sweep found 27 old faults: 19 of R1 and 8 of R2. There were two bad roads. Blocking everything would stop the team until somebody cleaned the whole code base. Forgiving the old faults for ever would teach that the rule is decoration.

The third road is called a **ratchet**. The list of what was already wrong is kept in a file. A new fault is blocked. An old fault is tolerated. And the list may only **shrink**: when somebody mends one, its place disappears.

```python rodar
from collections import Counter

BASE = {("sync.py", "R1"): 3, ("screens.py", "R1"): 2}


def ratchet(base, found):
    today = Counter(found)
    new = {c: n for c, n in today.items() if n > base.get(c, 0)}
    if new:
        return "block", new, base
    smaller = {c: today[c] for c in base if today[c]}
    return "pass", {}, smaller


day1 = [("sync.py", "R1")] * 3 + [("booking.py", "R1")]
day2 = [("sync.py", "R1")] * 1 + [("screens.py", "R1")] * 2
day3 = [("sync.py", "R1")] * 2 + [("screens.py", "R1")] * 2

base = BASE
for name, found in [("day 1", day1), ("day 2", day2), ("day 3", day3)]:
    answer, new, base = ratchet(base, found)
    print(name, answer, new, "| base:", sum(base.values()))
```

Read the third day slowly. There are two faults in `sync.py`, fewer than the three at the start. It blocks all the same, because by the second day only one was left. Whoever cleaned up did not do it for nothing.

```svg alt="Weekly columns: 27, 24, 24, 17, 11, 6, 2 and 0 old faults" legenda="The list may only go down. The third column repeats the second: a still week is allowed; a rise is not. The white dot walks down the steps."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><rect x="20" y="40" width="38" height="150" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="39" y="32" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">27</text><text x="39" y="212" font-size="15" text-anchor="middle" fill="#b9c5d2">10/5</text><rect x="66" y="57" width="38" height="133" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="85" y="49" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">24</text><text x="85" y="212" font-size="15" text-anchor="middle" fill="#b9c5d2">17/5</text><rect x="112" y="57" width="38" height="133" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="131" y="49" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">24</text><text x="131" y="212" font-size="15" text-anchor="middle" fill="#b9c5d2">24/5</text><rect x="158" y="96" width="38" height="94" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="177" y="88" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">17</text><text x="177" y="212" font-size="15" text-anchor="middle" fill="#b9c5d2">31/5</text><rect x="204" y="129" width="38" height="61" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="223" y="121" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">11</text><text x="223" y="212" font-size="15" text-anchor="middle" fill="#b9c5d2">7/6</text><rect x="250" y="157" width="38" height="33" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="269" y="149" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">6</text><text x="269" y="212" font-size="15" text-anchor="middle" fill="#b9c5d2">14/6</text><rect x="296" y="179" width="38" height="11" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="315" y="171" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">2</text><text x="315" y="212" font-size="15" text-anchor="middle" fill="#b9c5d2">21/6</text><rect x="342" y="190" width="38" height="2" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="361" y="182" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">0</text><text x="361" y="212" font-size="15" text-anchor="middle" fill="#b9c5d2">28/6</text><path d="M12 191H392" stroke="#b9c5d2" stroke-width="2"/><text x="200" y="236" font-size="15" text-anchor="middle" fill="#b9c5d2">old faults, by week of 2027 (day/month)</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="7s" begin="-0s" repeatCount="indefinite" path="M20 40L58 40L66 57L104 57L112 57L150 57L158 96L196 96L204 129L242 129L250 157L288 157L296 179L334 179L342 190L380 190"/></circle></svg>
```

The list took seven weeks to reach zero. Notice the still week, from 24 to 24: that was Otoniel's release, and nobody touched the old files. The ratchet accepts a still week. It does not accept a rise.

There is a price. Whoever opens an old file to change one line finds faults that are not theirs. Maré Alta's agreement: whoever touches the file mends the faults **in the function they changed**, not in the whole file. Without that limit, a small change turns into spring cleaning, and everybody avoids the old files.

## What R4 costs, in hours
A rule that depends on people has a monthly price, and it can be worked out. R4 asks for a test with every change to a loan rule.

There were **8** changes of that kind in April. Teodoro timed himself and said the test costs about 1 hour. The reviewer spends another 10 minutes working out whether it proves anything. The sum for the month: $8 \times (60 + 10) = 560$ minutes, a little over 9 hours.

On the other side, the fix that undid another fix, in February, took two of Aurora's days: 16 hours. How many of those does the rule need to avoid to pay for itself? $560 / 960 \approx 0.58$ a month, or seven a year.

Seven a year is a lot. Written like that, the sum is honest and a little uncomfortable. In a calm year, R4 does **not** pay for itself in programming hours. It pays if the reader enters the sum: one wrong due date sends a message to dozens of people.

Jandira took both numbers to the fortnightly meeting without choosing for them. The team kept R4 and wrote beside it: "worth it for the reader, not for our hours". People who know why they follow a costly rule complain about it less, and complain better.

## The exception is written where it happens
Someone who leaves the rule puts three things beside the line: the rule, the reason and what would bring the exception to an end.

```python
# exception R1: the old card reader only accepts local time.
# ends when bus 9 gets a new reader (planned: 30/06/2027).
# accepted by: Aurora, 17/05/2027
hour = datetime.now()
```

"For now" is not a reason. It is a deadline with no date. The field most often missing is the end.

There is research on what people silence. Georgios Liargkovas and colleagues classified, by hand, silenced warnings in Java projects. False alarms were the smallest share, 4% to 5%. Between a quarter and a third were real problems, left for later. The largest group, above 60%, was of warnings that called for no action in that place, as in test code [@liargkovas2023, p. 7]. For a lead, the reading is twofold. Silencing is usually reasonable. And part of what was silenced is debt nobody wrote down.

John Banja described, in hospitals, the phrases with which conscientious people abandon a rule: it is silly and slows us down; I did not know about it; I am doing it for the patient's good; it will not happen to me; nobody had the courage to speak [@banja2010]. None of them is bad faith. All of them turn up in software teams in other clothes. The written exception gives those phrases an honest place to live.

## Every week, the machine reads the exceptions aloud
A dated note only helps if somebody comes back to it. Nobody does so out of goodwill. A short program makes the rounds on Mondays:

```python rodar
import re
from datetime import date

NOTES = """
exception R1: old card reader | ends 2027-06-30 | Aurora
exception R4: stop night | ends 2027-05-21 | Teodoro
exception R6: test table | for now | Benjamim
"""

SHAPE = re.compile(r"exception (R\d): (.+?) \| ends (\d{4}-\d\d-\d\d) \| (\w+)")


def review(notes, today):
    for line in notes.strip().splitlines():
        match = SHAPE.fullmatch(line)
        if not match:
            print("no end or no name ->", line)
            continue
        rule, reason, end, person = match.groups()
        left = (date.fromisoformat(end) - today).days
        state = "expired" if left < 0 else f"{left} days left"
        print(f"{rule}: {state}; talk to {person}")


review(NOTES, date(2027, 6, 7))
```

The program does not close exceptions or chase anybody. It says whom to talk to. The conversation that follows has two ways out: renew, with another date and another reason, or fix it. Renewing for the third time is a sign that the rule needs to change, and then the matter stops being the person's and becomes the team's.

Benjamim's note shows up because it says "for now". Jandira did not correct it for him. She sent him the line and asked: "What day are you deleting that table?" He answered "Friday", and deleted it on Thursday.

## Who may change the rule
A standard that only the lead can change is her opinion in a frame. A standard anybody changes at will is not a standard.

```svg alt="Sequence: the proposer brings a case to the team, the team answers within five days, decides at the fortnightly meeting and calls Jandira only if stuck" legenda="The route of a rule change. The tech lead comes in at step four, and only when the team cannot settle it. Follow the white dot."
<svg viewBox="0 0 400 364" font-family="system-ui"><rect width="400" height="364" fill="#0f1419"/><path d="M66 70V354" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 5"/><path d="M200 70V354" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 5"/><path d="M333 70V354" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 5"/><rect x="10" y="8" width="112" height="60" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(54 13) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="66" y="60" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Proposer</text><rect x="144" y="8" width="112" height="60" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(188 13) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="200" y="60" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Team</text><rect x="277" y="8" width="112" height="60" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(321 13) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="333" y="60" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Jandira</text><rect x="4" y="89" width="260" height="21" fill="#0f1419"/><text x="134" y="105" font-size="15" text-anchor="middle" fill="#e6edf3">1. rule, swap and one real case</text><path d="M69 116L188 116" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M197 116L186 110L186 122z" fill="#6aaeff"/><rect x="4" y="141" width="309" height="21" fill="#0f1419"/><text x="159" y="157" font-size="15" text-anchor="middle" fill="#e6edf3">2. five days: what if it breaks here?</text><path d="M197 168L78 168" fill="none" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M69 168L80 174L80 162z" fill="#34d399"/><rect x="4" y="193" width="293" height="21" fill="#0f1419"/><text x="150" y="209" font-size="15" text-anchor="middle" fill="#e6edf3">3. adjusts, takes it to the meeting</text><path d="M69 220L188 220" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M197 220L186 214L186 226z" fill="#6aaeff"/><rect x="119" y="245" width="277" height="21" fill="#0f1419"/><text x="258" y="261" font-size="15" text-anchor="middle" fill="#e6edf3">4. only if stuck after 20 minutes</text><path d="M203 272L321 272" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M330 272L319 266L319 278z" fill="#34d399"/><rect x="128" y="297" width="268" height="21" fill="#0f1419"/><text x="262" y="313" font-size="15" text-anchor="middle" fill="#e6edf3">5. decides and writes the reason</text><path d="M330 324L212 324" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M203 324L214 330L214 318z" fill="#facc15"/><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="7.5s" begin="-0s" repeatCount="indefinite" path="M66 80L66 116L200 116L200 168L66 168L66 220L200 220L200 272L333 272L333 324L200 324"/></circle></svg>
```

Maré Alta's agreement has five steps:

1. **Anybody may propose**, interns included. In three lines: today's rule, what we would do instead, and why, with a real case.
2. The proposal stays open for **five working days**. Whoever disagrees writes the case in which the change hurts.
3. The team decides at the fortnightly meeting, in **20 minutes** at most. Agreement means "I can keep to this", not "I prefer this".
4. If there is no agreement, **Jandira decides** and writes down the reason and what would make her go back.
5. R5 is different. It comes from the law. The team may propose a better way to comply. The one who changes it is Zuleica, with the person who answers for data protection.

Elinor Ostrom spent decades studying groups that looked after water, fishing grounds and forests with neither boss nor market. In those that lasted, most of the people affected by a rule could help make and change it, penalties started small, and there was a quick, cheap place to settle a quarrel [@ostrom2009, p. 422]. In one experiment she reports, villagers either talked among themselves or were given a ready-made rule, rarely enforced. The rule from outside yielded less than the talking did [@ostrom2009, p. 425-426].

Code is not a forest, and a team has a boss. The bridge is this lesson's inference: **whoever helped write the rule has more reason to follow it when nobody is looking**. The example is in the room. R6 exists because Benjamim told the story of his Friday. It was the rule he defended most.

Google's book adds a filter at the door: the proposal starts from a problem that exists in the code, not an imagined one, and the decision weighs gains and costs rather than taste [@schwartz2020]. There, a small group of owners has the last word. At Maré Alta, with six people, the last word stays with the team and only goes up when they are stuck.

**In one sentence.** Choose the force by the rate of false alarms, treat the past with a ratchet, and write down who may change what.

# quebre
## Five ways for a standard to die
**1. The standard that is a portrait of its author.** The 41 rules described how Jandira liked to program. When she became lead, taste became law, and nobody told her. The sign: the words "I prefer" vanish from conversation and "the standard says" comes in.

**2. The hard rule in the wrong place.** In June, Aurora proposed "nobody changes production data by hand". Before you ban something, ask **what the rule protects and whether something else already protects it**. There was a log of everything and an hourly backup. The rule became "preferably through a reviewed program; by hand, with two people and a note". A ban that gets in the way of an emergency is ignored, and drags down the ones that mattered. This is **the author's own practice**; we did not find, in this search, a study measuring that contagion in software teams.

**3. The rule nobody understands at the moment it accuses.** Twenty people who program told Brittany Johnson and colleagues why they did not use analysis tools. All of them thought the tools useful. False alarms and the way warnings were shown were among the barriers [@johnson2013]. We read only the abstract.

**4. The well-meaning metric.** Somebody suggests a dashboard: faults per person. The next day written exceptions disappear, because to write is to turn yourself in. Count faults per **rule**, never per person.

**5. The eternal standard.** R3 may stop making sense when the system changes. Once every six months, each rule answers one question: what has it caught since last time? If nothing, there are two readings. Either nobody gets it wrong any more, and it teaches newcomers. Or it is watching for a danger that has gone.

## The message that accuses and the message that helps
The same fault can be stated in several ways, and the way decides whether the person fixes it or goes around it.

| Message | What the person does | Why |
|---|---|---|
| "Violation of rule 17." | looks for the document, gives up | it says neither where nor how |
| "Incorrect time. Read the standard." | distrusts the machine | "incorrect" does not point to the fault |
| "line 5: R1, instant with no zone; use timezone.utc" | fixes it in a minute | place, fault and way out |
| "line 5: R1... If the device only accepts local time, write the exception like this: ..." | fixes it or declares it | it shows the honest door as well |

The last one is best for somebody who arrived yesterday. It teaches that leaving the rule is allowed and has a form. Lívia said later that it was this message, not the meeting, that got her sending small changes again: "If I get it wrong, it tells me what to do and nobody finds out."

## The standard copied from a company a hundred times bigger
Teodoro brought in the style guide of a famous company: dozens of pages, well written. "Why not use this one? It is ready."

It is a good question. A public guide saves work on **format**, and the team adopted that company's for this purpose, with the program that tidies by itself. The rest does not travel. Those rules were paid for by other people's accidents, with thousands of people in the same code. One forbids a language feature Maré Alta does not even use. Another assumes a team whose only job is the tools.

Ask three questions before copying a rule from outside: *what accident created it?*, *can it happen here?*, *do we have somebody to maintain the check?* Two answers of "no" send the rule to the guide.

## Many departures from the same rule: punishment or warning?
In May, three exceptions to R4 in two weeks. Teodoro signed all three. Jandira's first reading was "he does not like tests".

She held the sentence back and opened all three. Every one was on a stop night, with readers at the door of the bus. Every one was his because he was on call all three times. And in every one the test arrived afterwards, on the second day.

A pile of departures from the same rule can say two opposite things. The standard may be a **distant destination** the team has not reached yet. Or the **rule is wrong** for that place. The author's public project, [ADR Hub](https://github.com/sophie-pyxis/adr_hub), suggests suspecting the rule first. Ask where the departures happen, not who signs them.

The way out was to change the text: the stop-night exception became automatic, with a reminder for the next day. The number of departures fell to zero because what had been a departure became an expected path.

::: debate Does a high standard get in the way of fast people?
**Teodoro** thinks so. He delivers in one day what others deliver in three, and R4 costs him an hour per change. That is true, and the hour exists.

**Aurora** recalls that the February fix that undid another fix cost her two days. That is true too.

They are both right about different sums: he sees his own day, she sees the team's. A lead puts both sums on the same table. If in three months R4 has prevented nothing, Teodoro wins the argument, and that should be in writing.
:::

## When the team works with machines that write code
Half the team's changes now begin with help from an assistant. It writes fast and copies what it finds. If it finds 19 hours with no zone, it produces the twentieth, nicely worded.

Three agreements helped:

- **The whole poster goes into the assistant's instructions.** Six rules fit. Forty-one would compete with the task.
- **The check does not trust the instructions.** Telling the assistant the rule reduces lapses, and only the block guarantees it. The same machine that blocks people blocks the machine.
- **The assistant does not sign exceptions.** It may propose the wording. A person adds the name.

Research on this is at an early stage. Pham The Phong and Phan Duy Hung compared architecture decisions given to an automatic reviewer as prose and as a structured list of constraints. The structured form did slightly better, 0.746 against 0.675 on a scale up to 1, with a lot of variation, on five tasks from a single project. With neither, the reviewer pointed to no constraint at all [@phong2026, p. 301, 306]. The authors themselves call it a pilot. This lesson's inference: a rule with its reason, exception and check kept apart serves the machine too. The agreement on who reads and who signs belongs to [aula:tlagentes].

## Who loses with the standard
Every standard takes freedom from somebody. Cosme wrote the sync in a way of his own, old and good, and R2 made him touch eight places that had never failed. Lívia and Benjamim gained more than he did.

Jandira told him so, with no trimmings: "You pay more and get less out of this one. I want you to know that I know." And she asked for the reason line of R1 to cite his notebook, with the date of 2023. Credit does not give the hours back. It says whose knowledge it was.

**One step up.** A staff engineer looks at five teams' posters and hunts for the two rules that appear on all of them: those deserve a shared tool. People who run the company tend to ask why the standard did not prevent the mistake. A more useful question is another: did the person who had known about the time zone since 2023 have anywhere to say so? If the knowledge spent four years in a notebook, what was missing was not a rule. The company rewarded people who put out fires and never asked the one who had seen the smoke.

**In one sentence.** Read the departure as information about the rule before you read it as a flaw in the person.

# agora
## A script for the hour in which the team writes its own standard
Copy the words and change what is yours. The meeting fits in 60 minutes.

| Minutes | What happens | What is said |
|---|---|---|
| 0 to 5 | Jandira tells her own mistake | "I came with too many rules. Today you bring them." |
| 5 to 20 | one scar per person, newest first, longest-serving last | "What has gone wrong here that you do not want to see again?" |
| 20 to 35 | each scar goes through three questions | "Who rings to complain? Would a machine notice? When would it be right not to follow it?" |
| 35 to 50 | choose up to six, out loud | "Can you keep to this next week? What gets in the way?" |
| 50 to 60 | who writes each check, and the review day | "Who loses most with this one?" |

Starting with the newest person is not politeness. Once Cosme has spoken, Lívia adds nothing.

**What not to say.** "You only have to follow it." "Everybody knows that." "We will see about exceptions later." The first hides the cost, the second silences whoever did not know, the third never comes.

## The rule card, filled in and blank
R1 in full, as it stands in Maré Alta's repository:

- **Rule.** Every instant is stored with a zone, in universal time. The screen converts it to local time.
- **Reason.** On 15 March and 12 April 2027, 49 readers got an overdue notice three hours before the deadline. Cosme had noted the risk in 2023.
- **Exception.** A date with no time. A device that only accepts local time, with a note beside the line and an end date.
- **Check.** The `check_rules` program, on every change. Blocks. Message: "instant with no zone; use timezone.utc".
- **Who changes it.** The team, at the fortnightly meeting.
- **Review in** October 2027, or sooner if there are three exceptions.

```texto
Rule [code]: [who] [does what]
Reason: on [day], [what happened] to [how many people]
Exception: [situation]; whoever leaves writes [what] in [where]
Check: machine blocks | machine warns | people read
  Message: "[what is wrong]; [what to do]"
Measured in silence: [number] warnings, [number] useful
Who changes it: [team | person | law]
Review in: [day], or at [number] exceptions
```

## Three chairs, three jobs
**Jandira does this:** calls the meeting, cuts, writes the check for the first two rules, decides when the team is stuck and says why. **Zuleica does this:** sets aside two of the team's days for the first clean-up, looks after R5 with whoever answers for the law, and lets nobody use fault counts in appraisals. **The team does this:** brings the scars, proposes changes and signs its own exceptions.

**What one does not do for the other.** Zuleica does not write technical rules, even when asked. Jandira does not promise the two days before talking to Zuleica. And neither signs somebody else's exception without reading it.

## The week ahead, in minutes
- **Monday, 20 minutes.** Count the rules your team has in writing and those a machine checks. Note both numbers.
- **Tuesday, 15 minutes.** Ask somebody new which rules they remember, without looking. What they do not remember governs nothing.
- **Wednesday, 60 minutes.** The scars meeting.
- **Thursday, 90 minutes.** Write the check for **one** rule and let it run with the sound off.
- **Friday, 10 minutes.** Count the warnings. How many would lead to a fix? Choose the day to switch it on.

## The conversation with somebody who breaks the same rule three times
Sometimes the problem is the person, not the rule. Before she concludes that, Jandira needs to have looked at all three cases. If it still is, the conversation is private, short, and opens with the fact:

"In the changes of 3, 11 and 18 May, the time went in with no zone and the check was switched off on the line, with no note. I would like to understand what happened there."

Silence. Let the person answer. Three answers are common, and each asks for a different move:

- **"I did not know how to do it the right way."** Sit beside them for fifteen minutes. Go back to the check's message: did it explain?
- **"It was a lot of work in that file."** That may be true. Look at the file together. Perhaps a ready-made function is missing, and the rule is charging each person for what the team should have done once.
- **"I think the rule is wrong."** Good, and the way forward is to propose the change. "Until it changes, I need you to follow it or write the exception. Can I count on that from today?"

The last question asks for a yes. If a fourth time comes after it, the subject is no longer a technical standard. It is a broken agreement, and the conversation continues with Zuleica informed. The script for that case is in [aula:feedbackdificil].

## Exercises
::: exercicio Basic: where each one lives
For each sentence, say whether it is a rule, a guide, a format or the law, and who notices the lapse. (a) "Variables are named in English." (b) "Prefer short functions." (c) "A reader's receipt is kept for five years." (d) "A catalogue query has a two-second time limit, because in January one query jammed a bus's queue."
:::
::: solucao
(a) Format or guide: a machine cannot tell English reliably; people read it, if the team thinks it is worth it. (b) Guide: "short" cannot be checked, and nobody rings to complain. (c) Law or contract: the team complies, and only the way of complying changes. (d) Rule: it has an action, a reason and a number, and the machine notices. What is missing is the exception: an overnight report, for example.

Anyone who made (b) a rule would probably write it with a number, "up to 20 lines". Ask what problem the number 20 has ever prevented.
:::

::: exercicio Intermediate: switch it on or not
Over three weeks, a new check gave 30 warnings. Twenty-four led to a fix. Three were wrong. Three were right, and nobody did anything. What is the rate of effective false alarms? Would you let it block, warn, or not switch it on at all?
:::
::: solucao
Effective false alarms count the wrong ones and the right ones nobody used: 6 in 30, or 20%. To block, the ceiling used at Google is zero; to warn, 10% [@sadowski2018, p. 62; @sadowski2020]. Neither will do today. Read the three warnings that were right and ignored: if the message did not say what to do, mend the message before the rule. Then measure again.

The 10% ceiling is one company's choice. A team of six may accept 20% for a month, as long as it says until when.
:::

::: exercicio Intermediate: the R4 sum with other numbers
In another team there are 20 changes a month, the test costs 30 minutes and the review 5. Each fix that undoes another takes 24 hours. How many must the rule prevent each month to break even in hours? What does this sum leave out?
:::
::: solucao
Cost: $20 \times 35 = 700$ minutes a month. One prevented fix is worth $24 \times 60 = 1440$ minutes. Break-even at $700 / 1440 \approx 0.49$ a month, that is, six a year.

Left out are the harm to the people who use the system, what the test's author learns, the confidence to change the code later, and the fact that test-writing time falls with practice. A cost is left out as well: bad tests need upkeep. The sum tells you on which side the burden of proof lies; it does not decide alone.
:::

::: exercicio To defend out loud: the standard and the person who missed the job
Aurora also wanted to be tech lead. At the fortnightly meeting she proposes changing R4: tests only for due dates and fines, not for every loan rule. Teodoro backs her at once. Cosme looks at the table. You are Jandira. Write, in up to 200 words, what you say and what you do before the next meeting.
:::
::: solucao
A strong answer treats the proposal as a proposal. "Which of last month's changes would have gone without a test?" It brings the list of 26 changes, separates those outside due dates and fines, and looks for any that broke. It asks Cosme, in private or in writing, what he sees, because his silence has been expensive once already. If the list shows no damage, Aurora's proposal goes through, with her name on it.

A weak answer reads the scene as a fight over position and defends R4 so as not to lose. There may even be such a fight. That is dealt with in another conversation, and the proposal may be right all the same.

**Marking, from 0 to 5.** One point for each: answers on the merits with a real case; says what evidence would change her mind; seeks the view of the person who kept quiet, without exposing him; sets the day and form of the decision; gives credit to the proposer. No marks at all for attributing to Aurora an intention she did not state.
:::

# lembrar
## What is firm and what is habit
| Claim | Where it comes from | Confidence |
|---|---|---|
| Human review lets violations of form through | 16,442 reviews in four open projects [@han2020] | good, for style in Java |
| Few rules of a large standard point to defects | one industrial project in C [@boogerd2008] | medium, in one case |
| A warning that is often wrong gets ignored | one company's account [@sadowski2018] and 20 interviews [@johnson2013] | medium |
| Those affected keep better to a rule they helped make | common resources [@ostrom2009] | good there, inference here |
| Six rules, 20 minutes, five days | practice and an invented case | habit; change them |

We did not find, in this search, a study that follows teams before and after they cut their own standard. The closest research asked people who use checkers in JavaScript: 15 interviews, more than 9,500 configuration files and 337 replies, with a list of the rules people most often switch on and off [@tomasdottir2020]. We read the abstract. In Brazilian teaching, Francisco Pereira studied style analysers on students' programs, in a dissertation at the State University of Feira de Santana [@pereira2025]. Again, only the abstract. Neither says how many rules a team can bear.

## An open question that fits in a quarter
**Does cutting rules change how well the remaining ones are followed?** *Method:* two similar teams; one goes from many rules to few, the other only automates. *Data:* faults per rule, time to the first comment, small changes sent by the newest people. *Threat:* the team that cuts has also talked, and the talking may be what worked. *What would change this lesson:* if compliance rose equally with 41 automated rules, Jandira's problem was never the number, but who did the chasing.

## What Jandira learnt
In July, Lívia proposed a new rule and the removal of R6, because the new database already refused a table that could not be undone. She brought the card filled in. Jandira read it, did not change a comma and put it to the vote.

On the way out she told Zuleica it had been the best fortnight of the quarter. "And what did you do?" asked the manager. "Nothing. That was why."

**In one sentence.** The standard is alive when the person who was afraid of it proposes the next change.
