# ideia
## An anti-pattern has to look like a good idea
Everyone recognises a mistake after it has happened. An **anti-pattern** is something else, and the difference lies in where the word came from. Martin Fowler tells us that Andrew Koenig coined it in 1995, in an article that is not on the internet. The idea: an anti-pattern is like a pattern, except that where the solution should be it offers something that looks like one and is not. Fowler regrets that the term has become a synonym for any bad idea, because the danger is in the appearance. Sensible people take that path and only find the problem after a lot of effort [@fowler2015].

Take this to the repository at Campo Novo University. Nobody decided "let us spend 700 hours on a useless catalogue". Someone said "we need to know what we have", and that is a sensible sentence. Nobody decided to publish an orphan rule. Someone said "let us publish now and sort out who owns it next week". A well-described anti-pattern has to begin with the sensible sentence.

Fowler adds a second caution: the same solution can be good in one context and bad in another [@fowler2015]. A complete application catalogue is waste for a team of two that makes three decisions a year. It is a duty for those who must respond to a security incident within hours.

::: definicao Enterprise architecture anti-pattern, in this lesson
A practice that **looks** as if it solves a problem, that recurs in different organisations, and that, in a stated **context**, produces more cost than help through a **mechanism** we can explain. A good description has five fields: the sensible sentence that starts it, the context in which it fails, the mechanism, the observable signal and the way out.
:::

The definition belongs to this lesson. It demands the mechanism on purpose. Without one, a list of anti-patterns becomes a catalogue of things its author dislikes.

| Word | What it names | At Campo Novo |
|---|---|---|
| Mistake | An act that turned out differently from what was intended | Typing the wrong server into the record |
| Smell | A sign that suggests a problem without proving it | 40 readings and no decisions |
| Debt | A shortcut whose cost grows until it is paid | Two integrations built outside the standard, waiting to be fixed |
| Anti-pattern | An attractive solution that fails for a known reason | Cataloguing everything before knowing what for |
| Incident | The day the cost shows up | The ownerless standard breaks enrolment |

Research in the field began with smells. Johannes Salentin and Simon Hacks started from 56 code smells already described in the literature and translated what they could to enterprise architecture models. They reached 45 [@salentin2020, p. 7]. The paper itself warns that the translation looks at the structure of the **models**, leaves out aspects of management and brings no wide evaluation [@salentin2020, p. 3 and 5]. Five years on, the catalogue had 63 items, and a dissertation defended in Vienna records that most of them still have no precise definition and no concrete way of being detected [@alexanian2025, p. xi].

Hold on to that absence. The two ailments of the first pass, the unused document and the rule nobody answers for, are ailments of **management**. They do not show in any drawing, however correct it may be. To understand them we have to leave engineering and ask those who study organisations.

## They are two ailments, with two causes
Organisational sociology has a name for the distance between what is declared and what is done: **decoupling**. Patricia Bromley and Walter Powell reviewed decades of this literature and showed that the word hides two phenomena. In the first, the policy exists and practice does not follow it. In the second, practice follows the policy to the letter, and the link between what is done and what was meant to be achieved is weak. They argue that the second is more common and more serious today, because the pressure to be accountable pushes organisations to do in earnest what they promised. The result is ever more complex internal structures, perpetual reform and resources diverted from the core goal [@bromley2012].

The distinction fits the Campo Novo repository perfectly.

| | Rule followed | Rule bypassed |
|---|---|---|
| **Helps to decide** | Alive: the capability map | Decoupled from practice: the standard that 9 of 12 projects avoid |
| **Does not help to decide** | Decoupled from the end: the catalogue with 100% of its records | Dead: the process model nobody opened |

```svg alt="Three boxes in a row: the end, the rule and the practice. At the top, the link between end and rule is broken; below, the link between rule and practice is broken" legenda="The two ailments break different links. At the top, the team does what is written and it helps nobody decide. Below, what is written would help, and nobody does it. Asking for more discipline only mends the lower case."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="12" y="30" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">1. Means without an end</text><rect x="12" y="44" width="100" height="42" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2.5"/><text x="62" y="71" font-size="16" text-anchor="middle" fill="#e6edf3">the end</text><path d="M112 65H123M139 65H150" stroke="#fb8b8b" stroke-width="4"/><path d="M125 56l12 18M137 56l-12 18" stroke="#fb8b8b" stroke-width="3"/><rect x="150" y="44" width="100" height="42" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="71" font-size="16" text-anchor="middle" fill="#e6edf3">the rule</text><path d="M250 65H288" stroke="#34d399" stroke-width="4"/><rect x="288" y="44" width="100" height="42" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="338" y="71" font-size="16" text-anchor="middle" fill="#e6edf3">practice</text><text x="200" y="114" font-size="15" text-anchor="middle" fill="#a9b7c6">People comply; no decision is helped</text><text x="12" y="158" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">2. Rule without practice</text><rect x="12" y="172" width="100" height="42" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2.5"/><text x="62" y="199" font-size="16" text-anchor="middle" fill="#e6edf3">the end</text><path d="M112 193H150" stroke="#34d399" stroke-width="4"/><rect x="150" y="172" width="100" height="42" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="199" font-size="16" text-anchor="middle" fill="#e6edf3">the rule</text><path d="M250 193H261M277 193H288" stroke="#fb8b8b" stroke-width="4"/><path d="M263 184l12 18M275 184l-12 18" stroke="#fb8b8b" stroke-width="3"/><rect x="288" y="172" width="100" height="42" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="338" y="199" font-size="16" text-anchor="middle" fill="#e6edf3">practice</text><text x="200" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">It would help; nobody complies</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M288 65H252"/></circle><text x="200" y="284" font-size="15" text-anchor="middle" fill="#e6edf3">Enforcement only mends the second.</text></svg>
```

Notice what this does to the remedy. When a rule is bypassed, enforcement helps, if the rule is good. When a rule is followed and serves no purpose, **enforcement makes things worse**: the more discipline, the more hours in the catalogue. The dashboard that measured "fields filled in" did exactly that. It treated the second ailment with the remedy for the first.

## A rival theory: the gap can pull you forward
Not everyone sees illness in the distance between what is written and what is done. Lars Thøger Christensen, Mette Morsing and Ole Thyssen looked at companies that talk about social responsibility more than they practise it. Instead of treating the difference as hypocrisy to be removed, they argue that talk that runs ahead towards an ideal can be a resource for change, even while the organisation has not got there yet [@christensen2013]. Whoever makes a public declaration acquires a standard to be held to.

Does this apply to architecture? In part. "Every new application will have an owner" may be false in January and true in December, precisely because it was written down. What separates the promise that pulls from the rule that rots can be observed: the first has a date, someone who asks about it and a gap that **shrinks**. At Campo Novo there were 1, 4 and 9 deviations. The gap is growing. There is no aspiration there; there is neglect.

## Why intelligent people keep what they do not use
There is an uncomfortable and well-established explanation. Martha Feldman and James March noted in 1981 that organisations systematically gather more information than they use and, even so, keep asking for more. The simple theory of decision does not explain this, because information costs money. Their answer is that the use of information sits inside social norms that make it highly symbolic [@feldman1981].

Translated to the vice-chancellor's office: having a catalogue of 600 applications says "we are a serious university". Asking for the catalogue before deciding says "I decide with care". The sentence holds even if nobody opens page 2. The document works, only in another role: it **signals**.

This reading protects us from a hasty judgement. Rui, who looks after the catalogue, is neither lazy nor naive. He is answering a real request from the organisation, which is to look organised. If you archive the catalogue and offer no other way to show care, it will be back in two years with a new cover.

## "Supported a decision" is only one of the possible uses
The first pass used a direct yardstick: how many decisions did the item support? It is a good place to start, and its limit has been known since 1979. Carol Weiss wanted to know whether social research was used by those who govern, and realised that the question was badly put: the verb "to use" covered at least **seven** different meanings in the literature. Many quarrels about whether something is useful came from that confusion [@weiss1979].

An architecture item can also be used in ways that never become a line in a decision record. The list below is this lesson's, inspired by her question.

- **Deciding.** The map points to where to invest, and somebody invests.
- **Understanding.** A new colleague reads the diagram and stops asking the wrong questions. No decision was recorded.
- **Talking.** Two departments at odds discover that they were using one word for different things.
- **Justifying.** The decision had already been taken, and the document serves as a shield.
- **Proving.** The auditors ask for the list, and it exists.
- **Signalling.** The item on the shelf shows that this is a serious house.

The first three are benefits. The fourth is the most dangerous, because it inflates the count of decisions supported: the document is cited and changed nothing. The fifth may be compulsory. The sixth has value, and there is almost always a cheaper way to get it.

The lesson's question then gains a more demanding version: "**what would have been different without this?**". It knocks down justification and leaves understanding standing.

## Rules are born bad or go bad
The second ailment, the rule nobody answers for, has its own research tradition. In 1993 Barry Bozeman defined red tape as rules that stay in force, are laborious to comply with and do not serve the purpose they were created for. He separated two origins: rules that are **born bad** and good rules that **go bad** over time. Anyone who reads this story in a recent review will also find the strongest objection: useless to whom? The same rule may serve one group and hinder another, and Bozeman himself came to accept that [@perez2022, p. 1-2].

Leisha DeHart-Davis turned the question inside out: what do rules that **work** have in common? From a study of city employees in the United States, she proposed five conditions that must appear together [@dehart2009]. The right-hand column applies each one to the data exchange standard; that part is this lesson's.

| Condition of an effective rule | Question for the Campo Novo standard |
|---|---|
| It is written down | Is there a single text, with a date? |
| The means leads to the end | Does following the standard really prevent conflicting data? |
| Control is proportionate | Does a three-week project need the same ten pages? |
| It is applied consistently | Does the vice-chancellor's project comply too? |
| Those who comply understand the reason | Can anyone outside architecture explain what it is for? |

Notice what is missing from the list: **nobody answers for the rule**. And that is exactly what ties the five together. Without someone responsible, nobody corrects the text, nobody notices that the means has stopped leading to the end, nobody decides exceptions by the same criterion and nobody explains the reason. The vacant post is not a sixth defect. It is what stops you mending the other five.

## The law has already solved the case of the orphan rule
Public bodies are abolished, merged and renamed. Their rules stay in force. Brazil had to write down what to do in that case, and the solution serves any organisation.

Decree 10,139 of 2019 ordered a review of every federal rule below decree level. It set three steps of competence: the body that issued the rule reviews it; if that body is gone, the one that inherited its duties does; if even that cannot be found out, the one with competence over the **subject** does [@decreto10139, art. 6]. The decree was replaced in 2024 by Decree 12,002, which keeps the same ladder and adds a duty of upkeep: whoever issues a new rule on the subject updates the consolidated text, and each body carries out periodic reviews under a work plan [@decreto12002, art. 65 and 67].

The third step is the most useful. When nobody knows whose rule it is, the question stops being "who wrote it?" and becomes "**who suffers if it is wrong?**". At Campo Novo, data exchange hits the academic registry first. The registry does not need to know how to write the standard. It needs the power to summon those who do.

There is a stern lesson about silence as well. In Brazilian law, a statute with no end date stays in force until another changes or revokes it [@lindb, art. 2]. Disuse does not erase it. In organisations the equivalent sentence is often forgotten: the rule nobody follows is **still written down**, and one day someone uses it against a project they dislike. We shall come back to that.

## This lesson's neighbours
Choosing between a list, a matrix and a drawing belongs to [aula:catalogos]. Choosing indicators and measuring the practice is [aula:medirea]. Writing principles with a reason and an implication is in [aula:principios]. The forum's deadlines and authority are in [aula:board], and retiring a service that others depend on is in [aula:depreciar]. This lesson looks after one question: **what is alive, what is unwell and how to tell**.

# imagine
## The club corridor, seen slowly
**Where the picture is right.** Both extinguishers pass an inspection that looks at the wrong thing. One is shiny. The other is in its place. Neither is tested against the question that matters: does it put out the fire? It is the same failure as the dashboard of completed records.

**Where it misleads.** An extinguisher has a single job and a printed date. An application catalogue has several jobs, and nobody prints on it the date on which it stops being valid. Besides, an expired extinguisher can be swapped for an identical one. The archived process model takes with it what two people learnt in a year of interviews, and part of that was never on paper.

**What it hides.** The picture suggests that the extinguisher behind the chairs is the staff's fault. Look again. Someone put the chairs there because there was nowhere else to keep them. If the management only asks for "more attention", the chairs will be back at Saturday's party. The way out is a store for the chairs **and** a named person on the board. Almost every anti-pattern has a chair: a real problem that somebody solved as best they could.

One more thing is missing from the photo. An extinguisher is almost never used, and that does not make it useless. If you applied the rule "archive whatever went a year without use", the club would lose both. The sum that shows why is a little further on, in Watch it run.

# preveja
## Three guesses that often fail
**"It was read 40 times, so it is useful."** Forty readings may be forty people helped. They may be forty people who opened it, did not trust it and went to ask a colleague. The number is the same. To tell the cases apart, ask five of those people what they did **after** closing the page. It is an afternoon's work and worth more than a year of access statistics.

**"There is a name on the record, so it has an owner."** The catalogue and the model have Rui. In both cases he keeps them, and nobody said he may change, cut or retire them. A name without power is an address for complaints.

**"It is broken, so let us complete it."** This is the most expensive, and it deserves a section.

## The remedy that does not come to mind is taking away
Gabrielle Adams and colleagues ran a series of experiments on how people improve objects, texts and situations. People look first for what to add, and they often leave aside what they could remove. In one of the data sets, the new president of a university had asked the community for suggestions. Only 11% of the answers proposed getting rid of an existing rule, practice or programme [@meyvis2021, p. 189].

The detail that matters: people were not rejecting removal after thinking about it. **It did not occur to them.** When the instructions mentioned that taking away was allowed, or when there was more time and more attempts, subtractive solutions appeared more often [@meyvis2021, p. 189].

Tom Meyvis and Heeyoung Yoon, who commented on the study in the same journal, add social reasons. Those who propose removal expect less credit, assume the thing is there for a reason and feel sorry for the effort already spent. They also recall the limit: in some situations, imagining the removal may be even more natural than imagining something new [@meyvis2021, p. 189-190].

Read the three options of the first pass again. "Complete and update everything" and "start again with another tool" add. Only "archive, reduce and name an owner" subtracts. In an ordinary meeting the first two turn up within minutes, and the third may never turn up at all. The correction costs one line on the agenda: **"what can we stop maintaining?"**, written before "what is missing?".

::: limite Where that number comes from
The 11% comes from an archive of suggestions at one university in the United States. The experiments used building blocks, grid patterns and texts. None tested architecture teams. We read the commentary published in the same issue, not the full paper. Carrying the finding over to repositories is this lesson's hypothesis.
:::

## "Someone must be looking after that"
The data exchange standard was read 90 times. Ninety chances for someone to ask "who answers for this?". Nobody asked, or nobody wrote it down. For half a century social psychology has studied why many people watching can end with nobody acting.

Peter Fischer and colleagues gathered 105 measurements of the phenomenon, with more than 7,700 participants. On average, the presence of others lowers the chance that a person will help, with an effect of moderate size ($g = -0.35$). The effect **shrinks** when the situation is clearly dangerous [@fischer2011]. A standard with nobody in charge is the opposite of a clear emergency. It fails slowly, without smoke.

There is a result that seems to contradict the last one. Richard Philpot and colleagues analysed 219 real conflicts in streets in the United Kingdom, the Netherlands and South Africa, recorded by security cameras. In nine out of ten, at least one person did something to help. And the more people were present, the **greater** the chance that someone acted [@philpot2020].

Both can be true, because they measure different things. One measures the chance that **each** person acts. The other measures the chance that **anyone** acts. With more people, each may act less and the group may still act more. For the Campo Novo standard the right question is the second, and the answer depends on the problem being visible. In the next part, game theory helps to show why.

# rodar
## A year without use proves less than it seems
The triage of the first pass starts with "did it support a decision?". It treats zero as a sign of illness. For the catalogue that makes sense: applications are bought and renewed all the time, and it had many chances to help. For a disaster recovery plan it makes no sense at all. The chance of needing it in a given year is small, and on the day it is missing the damage is enormous.

We can put a number on that intuition. Suppose an item really is useful and the occasion to use it arrives at random, on average once every $k$ years. The chance of going $t$ years with no use at all is:

$$ \Pr[\text{no use in } t \text{ years}] = e^{-t/k} $$

This is the Poisson model, the simplest one for rare and independent events. The table does the sum for five items, from the most used to the rarest.

| One occasion for use every | No use in 1 year | No use in 3 years | How long to watch to be wrong only 5% of the time |
|---|---|---|---|
| Three months | 2% | 0% | 0.7 years |
| 1 year | 37% | 5% | 3.0 years |
| 2 years | 61% | 22% | 6.0 years |
| 5 years | 82% | 55% | 15.0 years |
| 10 years | 90% | 74% | 30.0 years |

Check the 5-year row with a calculator. In 1 year, $t/k = 1/5 = 0.2$, and $e^{-0.2} \approx 0.82$. In 3 years, $t/k = 0.6$, and $e^{-0.6} \approx 0.55$. The last column comes from the theorem below.

```svg alt="Two curves that fall over time. The one for an item used every year falls fast; the one for an item used once every five years is still above 80% after one year" legenda="Height is the chance that a useful item has not been used yet. Yellow is yearly use; blue is use every five years. At the dashed line, one year of waiting barely separates the rare and useful from the useless."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M52 30V214H388" fill="none" stroke="#64748b" stroke-width="2"/><path d="M52.0 38.0 L58.6 69.9 L65.2 96.0 L71.8 117.4 L78.4 134.9 L85.0 149.3 L91.6 161.0 L98.2 170.6 L104.8 178.5 L111.4 184.9 L118.0 190.2 L124.6 194.5 L131.2 198.0 L137.8 200.9 L144.4 203.3 L151.0 205.2 L157.6 206.8 L164.2 208.1 L170.8 209.2 L177.4 210.1 L184.0 210.8 L190.6 211.4 L197.2 211.8 L203.8 212.2 L210.4 212.6 L217.0 212.8 L223.6 213.0 L230.2 213.2 L236.8 213.3 L243.4 213.5 L250.0 213.6 L256.6 213.6 L263.2 213.7 L269.8 213.8 L276.4 213.8 L283.0 213.8 L289.6 213.9 L296.2 213.9 L302.8 213.9 L309.4 213.9 L316.0 213.9 L322.6 214.0 L329.2 214.0 L335.8 214.0 L342.4 214.0 L349.0 214.0 L355.6 214.0 L362.2 214.0 L368.8 214.0 L375.4 214.0 L382.0 214.0" fill="none" stroke="#facc15" stroke-width="4"/><path d="M52.0 38.0 L58.6 44.9 L65.2 51.5 L71.8 57.9 L78.4 64.0 L85.0 69.9 L91.6 75.6 L98.2 81.0 L104.8 86.2 L111.4 91.2 L118.0 96.0 L124.6 100.6 L131.2 105.1 L137.8 109.4 L144.4 113.5 L151.0 117.4 L157.6 121.2 L164.2 124.8 L170.8 128.3 L177.4 131.7 L184.0 134.9 L190.6 138.0 L197.2 141.0 L203.8 143.9 L210.4 146.6 L217.0 149.3 L223.6 151.8 L230.2 154.2 L236.8 156.6 L243.4 158.8 L250.0 161.0 L256.6 163.1 L263.2 165.1 L269.8 167.0 L276.4 168.8 L283.0 170.6 L289.6 172.3 L296.2 173.9 L302.8 175.5 L309.4 177.0 L316.0 178.5 L322.6 179.9 L329.2 181.2 L335.8 182.5 L342.4 183.7 L349.0 184.9 L355.6 186.0 L362.2 187.1 L368.8 188.2 L375.4 189.2 L382.0 190.2" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M85 30V214" stroke="#e6edf3" stroke-width="2" stroke-dasharray="5 5"/><circle cx="85" cy="69.9" r="6" fill="#6aaeff"/><circle cx="85" cy="149.3" r="6" fill="#facc15"/><text x="97" y="61.903387458275205" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">82%</text><text x="97" y="145.25321835382616" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">37%</text><text x="48" y="42" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><text x="48" y="218" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="85" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="217" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="382" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="220" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">years with no use at all</text><text x="384" y="92" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">used every 5 years</text><text x="164" y="197" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">used every year</text><circle class="pulso" r="5" fill="#fff"><animateMotion dur="5s" repeatCount="indefinite" path="M52.0 38.0 L68.5 54.7 L85.0 69.9 L101.5 83.6 L118.0 96.0 L134.5 107.3 L151.0 117.4 L167.5 126.6 L184.0 134.9 L200.5 142.4 L217.0 149.3 L233.5 155.4 L250.0 161.0 L266.5 166.0 L283.0 170.6 L299.5 174.7 L316.0 178.5 L332.5 181.8 L349.0 184.9 L365.5 187.7 L382.0 190.2"/></circle><text x="200" y="286" font-size="15" text-anchor="middle" fill="#e6edf3">A year of zero says little about a rare item.</text></svg>
```

A useful item that is needed every five years has an 82% chance of showing up as "unused" in its first year of measurement. Archiving by that criterion condemns four in every five items of that kind, and among them are the most expensive to lose.

::: teorema How long to watch before concluding
If the occasion for use follows the model above, with one occasion every $k$ years on average, the observation window that leaves a 5% chance of condemning a useful item is $t = k \ln 20 \approx 3k$.
:::

::: demonstracao
We want $e^{-t/k} = 0.05$. Taking logarithms on both sides, $-t/k = \ln 0.05 = -\ln 20$. So $t = k \ln 20$, and $\ln 20 \approx 2.996$.
:::

The rule of thumb is short: **watch for three times the interval at which the item ought to be used.** A monthly item, three months. An item tied to the yearly budget, three years. For a disaster item, do not wait for use: rehearse. A two-hour drill produces the occasion that nature would take a decade to bring.

::: limite What the model assumes
Independent occasions with a constant rhythm. In real life they come in clusters: one change of supplier brings another. The model also assumes that use was recorded. An item consulted by telephone has zero on paper and is alive.
:::

## Archiving wrongly and keeping wrongly do not cost the same
The other half of the decision is still missing. Every item can be misjudged in two ways: archiving what was useful and keeping what serves no purpose. The second mistake costs hours every year. The first costs whatever is lost on the day the item is missing.

Start with belief. Before watching, you think the chance that the item is useful is $\pi$. After $t$ years without use, Bayes' rule updates that chance to:

$$ p = \frac{\pi\, e^{-t/k}}{\pi\, e^{-t/k} + 1 - \pi} $$

Archive when the expected loss, $p \cdot L$, is smaller than the cost of keeping, $m$. The numbers below are invented, with $\pi = 0.2$ and one year without use.

| Item | Expected use | $p$ | Loss if missing, $L$ | $p \cdot L$ | Keeping it for a year, $m$ | Decision |
|---|---|---|---|---|---|---|
| Process model | every year | 8% | 900 hours to redo it | 76 h | 300 h | Archive |
| The same, with a copy kept | every year | 8% | 20 hours to reopen it | 2 h | 300 h | Archive without worry |
| Disaster plan | every 5 years | 17% | 5,000 hours of systems down | 850 h | 16 h | Keep |

The middle row is the one that changes the conversation. Keeping a copy does not alter the chance of being wrong. It alters the **price** of being wrong, from 900 hours to 20. That is why the first pass insisted on archiving with a date instead of deleting. When someone resists the clear-out, do not argue about probability. Lower the price of going back.

The bottom row shows the opposite: with a rare and serious item, even being 83% sure that it is useless does not justify the cut. The model assumes that losses and hours add up in the same unit. If there is risk to life on the other side, the sum does not apply, and the item stays.

## When everyone is responsible, the sums push towards nobody
Suppose the data exchange standard has a mistake and $n$ people know. If someone fixes it, everyone gains $b$. Whoever fixes it pays a cost $c$, smaller than $b$: an afternoon's work and the argument that comes with it. If nobody fixes it, nobody gains anything. Andreas Diekmann described this game in 1985 under the name **volunteer's dilemma** and linked it to diffusion of responsibility [@diekmann1985].

No single move is always the best. If you knew that someone else would fix it, you would wait. If you knew that nobody would, you would fix it. The equilibrium in which all behave alike is the one in which each person fixes it with a certain probability.

::: teorema More unnamed owners, more chance that nobody acts
In the symmetric equilibrium in which each of the $n \ge 2$ people fixes the mistake with the same probability $p$, the chance that nobody does is $(c/b)^{n/(n-1)}$. It **grows** with $n$ and approaches $c/b$.
:::

::: demonstracao
Whoever fixes it receives $b - c$. Whoever waits receives $b$ if at least one of the other $n-1$ people fixes it, which happens with probability $1 - (1-p)^{n-1}$. Each person will only randomise between the two actions if they pay the same:
$$ b - c = b\,[1 - (1-p)^{n-1}] \;\Rightarrow\; (1-p)^{n-1} = \frac{c}{b} $$
So $1 - p = (c/b)^{1/(n-1)}$. The chance that nobody fixes it is $(1-p)^n = (c/b)^{n/(n-1)}$. The exponent $n/(n-1) = 1 + 1/(n-1)$ falls as $n$ rises. Since $0 < c/b < 1$, a smaller exponent gives a larger value. In the limit the exponent is 1 and the chance is $c/b$.
:::

If fixing costs half of what it yields, the chance that nobody does is 25% with two people, 42% with five and 46% with ten. Lengthening the list of "owners" makes the forecast worse. Replacing ten owners with **one** named person changes the game: that person no longer has anyone to wait for.

::: debate The theory predicts, and the laboratory partly disagrees
Anita Kopányi-Peuker took the game into the laboratory, in Spain, with groups of 3, 15, 39 and about 100 people. In groups of 3 there was a volunteer in 67% of cases with low cost and in 41% with high cost. In the larger groups there was **always** at least one. People stepped forward more than the equilibrium predicts, and group size did not have an effect in one direction only [@kopanyi2018, p. 1 and 8].

Who is right? In the laboratory the problem is visible, there is a single choice and it happens now. There was one group of 39 and one of about 100 per condition, which is few. In a repository the mistake is invisible to most, the task comes back every year and there is no appointed hour. This lesson's reading: good people volunteer for **one** urgent fix. What nobody takes on for free is the care that returns every month.
:::

## Bypassing architecture can be the sensible choice
The interview question of the first pass asks you to investigate why teams bypass the architecture function. A small model organises the investigation. Waiting for an answer costs $W$ days, and each day of delay costs $d$. Bypassing avoids the wait and carries a chance $q$ of being found out, with rework that costs $F$. A rational team bypasses when:

$$ d\,W > q\,F $$

| Situation, with invented numbers | $d\,W$ | $q\,F$ | What to expect |
|---|---|---|---|
| Answer in 2 days, every project reviewed | 2 thousand | 0.9 × 30 thousand = 27 thousand | Asks for advice |
| Answer in 30 days, every project reviewed | 30 thousand | 27 thousand | Bypasses, narrowly |
| Answer in 30 days, one project in ten reviewed | 30 thousand | 0.1 × 30 thousand = 3 thousand | Bypasses without hesitating |

The most common reaction is to raise $F$, through punishment, or $q$, through inspection. Both work on the right-hand side and cost trust. The cheap lever is on the left: answer in two days. The forum's deadlines and authority belong to [aula:board] and [aula:relogiodecisao].

There is field evidence that the wait matters. Svyatoslav Kotusev and Sherah Kurnia studied an Australian government department with more than 14,000 people, where the relationship with architecture was poor. From nine interviews and an analysis of the documents, they found 16 factors that drove people away. Among those at work in projects: the answer came too late, and managers had reason to avoid architects if they wanted to deliver on time. A lack of decisiveness weighed too, with every option analysed and no recommendation [@kotusev2019eng, p. 5-6 and 10].

On the side of those who go around, a survey of 345 people who use technology at work in Nigeria linked the use of unauthorised tools first to **overload** ($\beta = 0.225$) and, with a much smaller effect, to a lack of access to official tools ($\beta = -0.087$) [@alaba2025]. It is a snapshot of one moment, based on people's own answers, and it does not prove cause. It suggests that before calling it indiscipline it is worth asking how much work was on the desk.

In Brazil, Gabriela Mallmann devoted a doctoral thesis at the Federal University of Rio Grande do Sul to the use of unauthorised technology. She notes that studies looked at the individual and that the **group** had been left out [@mallmann2020]. The remark fits the challenge of the first pass: when 9 of 12 projects deviate, you are looking at a custom, and a custom is not corrected with nine individual warnings.

## How often to review a rule
"Yearly review" is what people write out of habit. Medicine, which publishes written recommendations and can kill with an outdated one, has measured how long they last.

Laura Martínez García and colleagues took 113 recommendations from four clinical guidelines of the Spanish health system and searched later literature for evidence that would change each one. After four years, 25 needed updating. The survival analysis gives the chance that a recommendation is still valid: 92% after one year, 85.7% after two, 81.3% after three and 77.8% after four. Their conclusion: waiting more than three years may be too long [@garcia2014]. The work of checking was measured as well: 43 people and 1,170.9 hours [@garcia2014].

Two numbers from the same study pull against each other. Reviewing early is costly, and reviewing late keeps a wrong rule in use. When two costs pull in opposite directions, we can look for the point of balance.

::: teorema A review interval that balances the two costs
Suppose a rule goes wrong at random, at a small rate $\lambda$ per year; that each review costs $R$; and that keeping the wrong rule costs $h$ per year until the next review. With reviews every $T$ years and $\lambda T$ small, the average yearly cost is approximately $R/T + h\lambda T/2$, and the lowest cost occurs at $T = \sqrt{2R/(h\lambda)}$.
:::

::: demonstracao
In a cycle of $T$ years the rule breaks with probability close to $\lambda T$. When it breaks, the moment is roughly uniform over the interval, and it stays wrong for $T/2$ on average. The expected harm in the cycle is $h \cdot \lambda T \cdot T/2$. Dividing the cost of the cycle, $R + h\lambda T^2/2$, by $T$ gives $R/T + h\lambda T/2$. The derivative in $T$ is $-R/T^2 + h\lambda/2$, which vanishes at $T^2 = 2R/(h\lambda)$. The second derivative, $2R/T^3$, is positive, so it is a minimum.
:::

Take a rate of $\lambda = 0.07$ per year and a review that costs $R = 20$. The sum $2R/\lambda$ gives $40/0.07 \approx 571$. What remains is to divide by the yearly harm and take the square root.

| Rule | Harm per year, $h$ | $571/h$ | Review every |
|---|---|---|---|
| Field name | 5 | 114 | 10.7 years |
| Data exchange standard | 50 | 11.4 | 3.4 years |
| Access rule for health data | 500 | 1.14 | 1.1 years |

The rate of 0.07 per year comes from the medical data: with it, $e^{-0.21} \approx 81\%$ of recommendations survive three years. The costs are invented. What is interesting is the shape, not the number. **A rule ten times more harmful calls for review about three times as often**, not ten, because of the square root. And a yearly review for every rule is wrong for almost all of them: here it suits only the most serious one and spends too much on the other two. Read the 10.7 years as an order of magnitude, because there $\lambda T$ reaches 0.75 and is no longer small, as the theorem requires.

::: limite Borrowing numbers from another field
A clinical recommendation ages because science moves on. A data standard ages because a supplier, a law or a new volume arrives. In this search we did not find a survival study of architecture standards. Use 0.07 as a starting point and replace it with your own history: how many rules really changed over the last three years?
:::

# linhas
## Eight anti-patterns, each with its sensible sentence
The first pass showed two. The table gathers eight that turn up often in writing on the field and in reported practice. The arrangement in columns is this lesson's. Read the second column carefully: if the sentence does not sound reasonable, the description is poor.

| Name | The sentence that sounds good | Why it fails | Signal you can observe |
|---|---|---|---|
| Total catalogue | "We need to know everything we have" | The collection has no question, so it has no end and no cut-off | Complete records, no decision changed |
| Orphan rule | "Publish now; we will sort out the owner later" | Nobody corrects, explains or retires it | Questions about the rule circulate unanswered |
| Ivory tower | "The best people design calmly, away from the rush" | Those who design do not see the constraints of those who build | Projects avoid asking for advice |
| Eternal exception | "Only this once, we will tidy it up later" | The way back has no date, owner or money | Expired deviations never reviewed |
| Rubber-stamp committee | "More eyes, less risk" | Everyone approves, nobody answers | An approval rate close to 100% |
| Saviour tool | "The right tool will solve it" | The habit that let the list die carries on | Third migration of the same catalogue |
| A standard for everything | "One way is tidier" | The cost of complying exceeds the benefit in small cases | Deviations concentrated in small projects |
| Future without a bridge | "The target first, the route later" | The target does not say what the first step is on Monday | The 2030 drawing and the budget never mention each other |

::: limite What this table is
A working synthesis, not a research result. In this search we did not find a study that counted how often each one occurs in a sample of organisations. What exists are catalogues of smells in models [@salentin2020; @alexanian2025] and case studies of difficulties. Use the table to ask questions. Do not use it to mark anyone.
:::

The ivory tower deserves an extra line, because the phrase has become an insult. Kotusev and Kurnia describe it precisely: architects who exist apart from the rest of the organisation and produce idealised architectures, far from real problems, that end up on a shelf [@kotusev2019eng, p. 3]. In the department they studied, an earlier team of three or four people had ended exactly like that and been disbanded. Yet the new team, which lived in no tower at all, still faced the mistrust left by the old one [@kotusev2019eng, p. 7 and 11]. An anti-pattern leaves an inheritance.

## The function falls ill too: Bia's year in five scenes
The eight anti-patterns are about things: a catalogue, a rule, a committee. The architecture function has its own. The model is the author's, with five ways of failing, and the table with the cures is in [aula:arqpapeis]. Here they appear as Bia lived them in her first year, each with its sensible sentence. Nobody behaved badly in any of the scenes.

**March: invisible.** Bia has been mapping capabilities for three months. "I will show it when it is complete." In the corridor, the head of the academic registry asks whether the architecture area still exists. The next day, Bia publishes one page: the three systems that hold enrolment, and where they disagree. It is ugly and unfinished. It receives two corrections before lunch, and that is how the capability map starts to be used.

**May: blocking.** The data exchange standard now requires a review of every project. "It is there to guarantee quality." The library, with a three-week project, waits for two. The next time, it does not say anything. Bia goes over and asks: "which part held you up?". It was filling in ten pages. She puts together a ready-made example that can be copied in an hour.

**July: a side taken.** The vice-chancellor's office asks Bia to present to the faculties the system that the office has already chosen. "It is only a presentation." After that, two faculties stop calling her. To find her way back, Bia writes the criteria before the next choice, publishes them and applies the same ones to the vice-chancellor's project, which loses points on one. The low mark, said out loud, does more for trust than any speech.

**September: the wrong language.** Bia warns the council that there is "coupling between registers". Everybody agrees, and nobody changes anything. In October she returns with the same warning: "Every semester, two people spend three weeks correcting enrolments. With the change, that ends in March. Without it, the next correction falls in exam week". The council's next question is about the date.

**November: only reacting.** There were 41 requests in the month, all of them answered. "I am helping everyone." Rui asks what has happened to the roadmap, and she has not opened it since August. Bia looks at the list: 12 of the 41 were the same question. She writes the answer once, in the place where people ask, and closes two mornings a week for her own agenda.

Some of these scenes have an echo in research. In the 18 interviews by Sherah Kurnia and colleagues, enterprise architects named as obstacles a reputation for blocking, difficulty in finding a language for talking to senior leaders and too much focus on the technical side [@kurnia2020, p. 5588-5589]. The answer that comes too late is in the Australian study seen earlier, in the sum about those who go around. For the side taken and for the week spent only reacting, we rely on the author's experience.

### Propose or react, be seen or vanish
Bia draws a table with the months of her year. It too is the author's model.

| | Hardly visible | Visible |
|---|---|---|
| **Proposes** | March: good intentions nobody saw | October: a reference, with an agenda of her own |
| **Only reacts** | Rui, at ten at night, mending enrolment without telling anyone | November: a capable firefighter, tired and with no roadmap |

The table describes a month, not a person. Bia passed through three quadrants in a year. To move up from reacting to proposing, she looked for the request that kept repeating and dealt with the cause. To stop being hardly visible, she let the result be told by whoever used it: "the registry closed enrolment with no corrections".

Rui's corner calls for another reading. His work exists, it holds the university up, and hardly anyone recognises it. That is the organisation's problem before it is his. Bia takes the night repair to the meeting, with Rui's name and the hours, and asks two things: why the fault keeps coming back, and who will share the on-call duty. The lesson [aula:arquetipos] deals with this work that holds everything up and does not promote.

There are two limits. Being seen is not advertising: it means letting the people affected know in time to disagree. And there are weeks when reacting is right. In enrolment week, the best architect in the university answers the telephone.

## Triage with five questions
Two questions were enough for four items. For a real repository, the order has to protect what is rare and what is compulsory. Each question below has a way out.

1. **Does any law, contract or audit require this item?** If so, it stays. Note which one and in which clause. Then ask whether there is a cheaper way to meet the same requirement.
2. **How often ought it to be used?** Compare that with how long you have watched. If you watched for less than three times that interval, you do not know yet. Mark it "under observation" or hold a rehearsal.
3. **What would have been different without it?** Ask for an example with a date. "It is important to have" does not count as an example.
4. **Who suffers if it is wrong?** That person is the natural candidate to answer for it.
5. **Does that person have the power to change, cut and retire it?** If not, grant the power or choose someone else.

Applied to Campo Novo, the sequence changes one detail of the first pass. The process model is archived, as before. For the catalogue, the second question reveals something the count was hiding: 80 of the 600 applications have a contract or personal data, and for those the occasion for use is frequent. The other 520 never had their occasion. The cut from 600 to 80 stops being "a number that fits two people" and acquires a reason.

## Archiving has a procedure
"Archiving" can mean three things, and confusing them is what makes people resist.

- **Taking out of sight.** The item leaves the main list. Whoever looks for it finds it.
- **Closing.** The item is given an end date and a reason. Nobody updates it any more, and the page says so at the top.
- **Disposing.** The content is deleted. That only makes sense when keeping it has a cost or risk of its own, such as personal data.

Campo Novo closed the model and disposed of nothing. The sentence "nothing was deleted", in the first pass, settles half of the objections.

For rules the case is more delicate, because someone may depend on them without your knowing. The Brazilian decree of 2019 offers a mature procedure. It made it **compulsory** to revoke expressly any rule whose need or meaning could not be identified [@decreto10139, art. 8, III]. Recognise how strong that is: when in doubt, the rule falls, rather than stays. For acts that were old and hard to trace, it allowed revoking in one go everything before a certain date, with two safeguards: the date could not be later than 5 October 1988, and the revocation would only take effect after at least three months [@decreto10139, art. 8, § 2]. The decree now in force keeps this block revocation, with the same safeguards [@decreto12002, art. 66].

The three months are the brilliant part. They turn an impossible question, "does anyone still use this?", into one that answers itself: "will anyone complain by April?". Copy the design:

1. Announce the closure with a date, a reason and an address for objections.
2. Notify by name whoever appears as a user in the latest records. Nobody reads a general notice.
3. Wait for longer than the cycle of use. A rule tied to enrolment waits for one enrolment.
4. If an objection comes with a concrete case, the rule returns **with the objector's name** as the first candidate to answer for it.
5. If there is no objection, close it and keep the copy.

Step 4 is this lesson's suggestion, and it carries a risk: punishing whoever speaks up. Agree that the name is an invitation, with paid time for the task.

## Who answers: four verbs, and rarely the same person
"Giving the rule a name" seems to solve it, and may create a second decorative item. Unfold the word "owner" into four verbs.

| Verb | What the person does | At Campo Novo |
|---|---|---|
| **Rules** | May change, suspend and close the rule | Head of the academic registry |
| **Explains** | Answers questions within two days and records the answer | Bia, from architecture |
| **Maintains** | Updates the text and the examples | Rui, two hours a month |
| **Feels** | Is told of every change and may veto the date | Teams that integrate systems |

Only the first verb has to belong to **one** person. The volunteer theorem explains why. The third needs hours in the calendar, and this is where most organisations cheat without noticing: they put the name down and take nothing off the diary. Two hours a month for twelve months are three working days a year. If the rule is not worth three days a year, it was not worth the reading time of the ninety who opened it.

## "I'll take the name, if the power comes with it"
The table of the four verbs looks settled on paper. See how it reached the desk of Odete, who heads the academic registry at Campo Novo.

**Pro-vice-chancellor, Wednesday:** "Odete, the auditors arrive on Monday and the data exchange standard has nobody responsible. As the registry is hit hardest, I put your name down. It's only a formality."

Odete answered neither "yes" nor "no". She rang Bia: "what happens if the standard breaks enrolment in February and my name is there?".

### Blame travels with the task
Björn Bartling and Urs Fischbacher took that question to a laboratory in Zurich. One person could choose between a fair split and an unfair one, or pass the choice on. Those who lost out could spend points on punishment. When the first person chose the unfair split, they received 4.27 punishment points on average. When they passed the choice on and the second person did the same, the first received 1.31, and the second, 3.96 [@bartling2011, p. 10 of the preliminary version]. The outcome for those who lost was identical. The face changed.

Read the evidence against the fear as well. The first person did not come out clean, and in another version of the game the second person's punishment fell to 2.85, when the first could only be fair or pass the choice on [@bartling2011, p. 27 of the preliminary version]. These are students and points, in a single round. I read the design and the results, and not the proofs. Nobody there had a colleague to meet again in the corridor.

For an orphan rule, the reading belongs to this lesson: a name put down in a hurry may serve the person who puts it there more than it serves the rule.

### What each of them is trying to protect
The pro-vice-chancellor is not setting a trap. He has four days, an audit and an empty field, and Odete really is the one who suffers most when the standard fails. Fábio, the technology director, was against it: "a technical rule in the hands of someone who doesn't program?". His fear is concrete, because it is his team that will be woken up if somebody changes a format without understanding it. Odete wants enrolment to work, and has already seen two colleagues answer for things they could not change.

Bia, who would gain from having the field filled in, was the one who suggested that Odete set conditions. The two of them wrote the answer together:

"I agree to be in charge of this rule, if four things are written down. **One:** I can suspend it, enrolment week included. **Two:** a change of format goes out only with a technical opinion from Fábio's team, within five days, and the final decision is mine. **Three:** Rui has two hours a month for the text, taken from another task, and you say which one. **Four:** whatever happened before today is recorded as earlier."

### The pro-vice-chancellor's choice
He could have turned down the conditions and written his own name in the field, for a month. It is a decent way out, one that tells the truth about who answers today. He could have insisted on the formality, and he would have had a full field and a rule as orphaned as before. He accepted the conditions, with one change: suspending the rule in enrolment week means telling him and Fábio within the hour.

**The price.** The auditors found "person responsible named three days ago, terms under review", and wrote it down. Fábio lost the veto that had never been written and gained a deadline. Rui's other task, the glossary review, stopped, and someone will complain in April. And Odete now answers for real: if she suspends the rule at the wrong moment, she can no longer say that nobody listened to her.

::: exercicio I accept, if
You have been asked to answer for something nobody looks after today: a register, a rule, an old service. Write your answer with up to four conditions. Each one should say what you will be able to do, with how many hours, or what does not fall on you. Then mark the condition you would give up first.
:::

::: solucao
One example, for a supplier register: "I accept, if I can block a record with no owner; if four hours a month come with it, taken from invoice reconciliation; if duplicates from before today are counted separately; and if there is a review in six months, with the right to hand it back." The first to give up: the separate count. The old number is annoying, and one can live with it. Without the power to block, the name is no use at all.

**Marking, from 0 to 5.** There is a condition about power, with a concrete verb (1). There is one about time, and it says where the time comes from (1). It separates the past from what starts today (1). Some condition protects another person's concern (1). It chooses what to give up, with a reason (1).
:::

**One step up.** Before suggesting a name, a principal asks "what will this person be able to do on Tuesday that they can't do today?". If the answer is "nothing", she does not suggest it. The pro-vice-chancellor has a harder reading available. The standard lost its owner in the reorganisation he himself signed, two years earlier, and nobody asked him which rules would be left behind. The auditors were the first to ask. An empty field that only an audit can see says that management never opens that page. Putting a name on it in four days hides that. Putting the list of whatever has no owner on his own agenda, once a semester, shows it.

## How a rule becomes an orphan
Hardly anyone publishes a rule without an owner on purpose. The post falls vacant at four moments, and all of them have a known date. The list is this lesson's, and it helps you act beforehand.

- **The reorganisation.** The department changes its name, and the page goes on citing the old one. This is the case the Brazilian decree foresaw with its three steps.
- **The end of the project.** The standard was born in a project, with a team and a budget. The project delivers, the team disperses, and the rule remains.
- **Someone leaving.** She was the only one who knew why the limit is 48 hours and not 24. The name disappears from the record or, worse, stays there.
- **Collective authorship.** A "working group" signs. The group meets for the last time on the day it publishes.

Each moment calls for one line in a process that **already exists**: the reorganisation form asks which rules move along; a project only closes with a recipient for each standard; the leaving conversation includes "which rule do you explain today?". None of these steps needs a tool. All of them cost minutes, because the question arrives while there is still somebody to answer it.

## The deviation also needs an owner, a date and a way back
A standard with no exceptions at all is either too rigid or silently ignored. A recorded deviation is a good instrument: it lets a project move on and leaves a debt written down. The difference between the healthy exception and the eternal one lies in three fields.

| Field | Healthy deviation | Eternal exception |
|---|---|---|
| Reason | "The supplier only delivers the new version in August" | "Deadline" |
| Expiry | 30 September, with who reassesses it | Blank |
| Way back | Three steps and the money | "Tidy up later" |

It looks like little, and the next part brings a federal agency with a written process and a dedicated team in which none of the deviations examined had the third field.

## Nine out of twelve: when the exception is the rule
The challenge of the first pass uses half as the cut-off: above it, review the standard. The cut-off is a convention. With 12 projects a year, chance weighs, and it is worth knowing how much. Suppose each project deviates with the same unknown chance $\theta$ and that, before looking, every value of $\theta$ seems equally possible. After seeing $k$ deviations out of 12, Bayes' theory gives the chance that $\theta$ is above half.

| Year | Deviations | Share seen | Chance that the majority really is deviating |
|---|---|---|---|
| 2024 | 1 of 12 | 8% | 0.2% |
| 2025 | 4 of 12 | 33% | 13% |
| 2026 | 9 of 12 | 75% | 95% |

In 2026 the conclusion is firm even with a small sample. The most instructive number is in the middle: in 2025, with a third deviating, there was already a 13% chance that the majority was outside. A fixed cut-off at 50% would say "deal with the case" and carry on. **The rise from 1 to 4 deserved a conversation a year earlier.**

```svg alt="Three rows, 2024 to 2026, with 12 squares each. First 1, then 4, then 9 are marked; beside them, the chances 0.2 per cent, 13 per cent and 95 per cent" legenda="Each square is a project; those marked with an X deviated. On the right, the chance that the majority really is deviating, under this lesson's model."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="12" y="70" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">2024</text><rect x="60" y="55" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M64 60l9 9M73 60l-9 9" stroke="#fff" stroke-width="2"/><rect x="81" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="102" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="123" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="144" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="165" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="186" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="207" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="228" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="249" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="270" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="291" y="55" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="388" y="71" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">0.2%</text><text x="12" y="126" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">2025</text><rect x="60" y="111" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M64 116l9 9M73 116l-9 9" stroke="#fff" stroke-width="2"/><rect x="81" y="111" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M85 116l9 9M94 116l-9 9" stroke="#fff" stroke-width="2"/><rect x="102" y="111" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M106 116l9 9M115 116l-9 9" stroke="#fff" stroke-width="2"/><rect x="123" y="111" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M127 116l9 9M136 116l-9 9" stroke="#fff" stroke-width="2"/><rect x="144" y="111" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="165" y="111" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="186" y="111" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="207" y="111" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="228" y="111" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="249" y="111" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="270" y="111" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="291" y="111" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="388" y="127" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">13%</text><text x="12" y="182" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">2026</text><rect x="60" y="167" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M64 172l9 9M73 172l-9 9" stroke="#fff" stroke-width="2"/><rect x="81" y="167" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M85 172l9 9M94 172l-9 9" stroke="#fff" stroke-width="2"/><rect x="102" y="167" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M106 172l9 9M115 172l-9 9" stroke="#fff" stroke-width="2"/><rect x="123" y="167" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M127 172l9 9M136 172l-9 9" stroke="#fff" stroke-width="2"/><rect x="144" y="167" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M148 172l9 9M157 172l-9 9" stroke="#fff" stroke-width="2"/><rect x="165" y="167" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M169 172l9 9M178 172l-9 9" stroke="#fff" stroke-width="2"/><rect x="186" y="167" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M190 172l9 9M199 172l-9 9" stroke="#fff" stroke-width="2"/><rect x="207" y="167" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M211 172l9 9M220 172l-9 9" stroke="#fff" stroke-width="2"/><rect x="228" y="167" width="17" height="19" rx="3" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><path d="M232 172l9 9M241 172l-9 9" stroke="#fff" stroke-width="2"/><rect x="249" y="167" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="270" y="167" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="291" y="167" width="17" height="19" rx="3" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="388" y="183" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">95%</text><text x="186" y="30" font-size="15" text-anchor="middle" fill="#a9b7c6">12 projects a year</text><text x="388" y="30" font-size="15" text-anchor="end" fill="#facc15">majority?</text><text x="200" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">The warning was there in 2025.</text></svg>
```

The sum says that the standard has lost the majority. It does not say why, and there are three quite different reasons.

- **The rule is bad.** The means does not lead to the end. Rewrite it or close it.
- **The rule is good and hard.** A ready example, a library or time is missing. Invest in support, not in enforcement.
- **The rule is unknown.** Nobody read it. Ask three teams what it says.

To tell them apart, read the nine recorded reasons. If they repeat, the rule is wrong for one kind of project. If each is different, support is missing. If there are no recorded reasons, you have found a fourth ailment.

## Medicine has already studied the rule almost everyone bypasses
There is a place where rules are issued by the thousand and each deviation is recorded: the electronic prescribing system in hospitals. When a combination of medicines is risky, an alert appears. The prescriber follows the warning or overrides it.

Heleen van der Sijs and colleagues reviewed 17 papers. Leaving aside serious overdose alerts, warnings were overridden **49% to 96%** of the time. The conclusion is surprising: overriding was often right, because the alert did not suit that patient. The authors recommend tackling the conditions that produce the error, such as imprecise warnings and needless interruption, instead of demanding obedience [@sijs2006].

In the doctoral thesis that came out of this work, in Rotterdam, the chain is clearer. Too many warnings use up attention. Spent attention makes people ignore the important warning as well [@sijs2009, p. 195]. She tested two remedies that seemed natural, and both proved troublesome.

- **Switching off the useless ones.** Prescribers did not agree on which they were. A quarter preferred to switch off none hospital-wide, partly for fear that less experienced colleagues would go wrong [@sijs2009, p. 198-199].
- **Explaining better.** Showing the seriousness at the top of the warning **raised** the share overridden, from 10.8% to 12.8% of orders [@sijs2009, p. 199].

Three lessons carry over well to architecture standards, by analogy and not by proof. A rule ignored by almost everyone may be right in content and wrong in its **target**. A useless rule is not harmless, because it teaches people to ignore the others. And the remedy needs testing, because "communicating better" can make things worse.

# quebre
## Ten years, 379 million dollars and the missing question
The dashboard that passes everything has a real case on a scale that is hard to imagine. The United States Department of Defense keeps an enterprise architecture for its business systems, as required by law. In 2013 the audit body of Congress, the GAO, recorded that the department had spent more than ten years and at least 379 million dollars on it. The ability to use it to guide and constrain investment was still limited [@gao2013].

In 2015 the GAO did what the Campo Novo dashboard did not: it asked those who were meant to use it. The 24 portfolio managers of the military departments replied, every one of them. The law set out what the architecture should achieve, and the survey asked whether it was effective on each point [@gao2015, p. 17-18].

| What the law expected of the architecture | Said it is effective |
|---|---|
| Enable compliance with applicable laws | 50% |
| Guide the implementation of interoperable systems | 38% |
| Produce reliable, timely financial information for management | 25% |
| Integrate budget, accounting and programmes | 21% |
| **Constrain** the implementation of systems | 13% |

```svg alt="Five horizontal bars: comply with the law, 50 per cent; guide systems, 38; inform management, 25; integrate, 21; constrain systems, 13" legenda="Each bar is the share of the 24 managers who found the architecture effective for that aim. The longest is complying with the law. The shortest is saying no to a system, which is the hardest decision. Data: GAO, 2015, table 4."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="12" y="27" font-size="15" text-anchor="start" fill="#e6edf3">Comply with the law</text><rect x="12" y="33" width="320" height="18" rx="4" fill="#1d2733"/><rect x="12" y="33" width="160.0" height="18" rx="4" fill="#6aaeff"/><text x="386" y="48" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">50%</text><text x="12" y="75" font-size="15" text-anchor="start" fill="#e6edf3">Guide interoperable systems</text><rect x="12" y="81" width="320" height="18" rx="4" fill="#1d2733"/><rect x="12" y="81" width="121.60000000000001" height="18" rx="4" fill="#6aaeff"/><text x="386" y="96" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">38%</text><text x="12" y="123" font-size="15" text-anchor="start" fill="#e6edf3">Inform management in time</text><rect x="12" y="129" width="320" height="18" rx="4" fill="#1d2733"/><rect x="12" y="129" width="80.0" height="18" rx="4" fill="#6aaeff"/><text x="386" y="144" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">25%</text><text x="12" y="171" font-size="15" text-anchor="start" fill="#e6edf3">Integrate budget and programmes</text><rect x="12" y="177" width="320" height="18" rx="4" fill="#1d2733"/><rect x="12" y="177" width="67.2" height="18" rx="4" fill="#6aaeff"/><text x="386" y="192" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">21%</text><text x="12" y="219" font-size="15" text-anchor="start" fill="#e6edf3">Constrain systems</text><rect x="12" y="225" width="320" height="18" rx="4" fill="#1d2733"/><rect x="12" y="225" width="41.6" height="18" rx="4" fill="#fb8b8b"/><text x="386" y="240" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">13%</text><path d="M172 31v22" stroke="#facc15" stroke-width="2.5"/><path d="M172 79v22" stroke="#facc15" stroke-width="2.5"/><path d="M172 127v22" stroke="#facc15" stroke-width="2.5"/><path d="M172 175v22" stroke="#facc15" stroke-width="2.5"/><path d="M172 223v22" stroke="#facc15" stroke-width="2.5"/><text x="172" y="268" font-size="15" text-anchor="middle" fill="#facc15">half</text><text x="200" y="290" font-size="15" text-anchor="middle" fill="#a9b7c6">share of the 24 managers who say: effective</text></svg>
```

Read the table from top to bottom. The item helped people more to **comply** than to **decide**. It is the decoupling between means and ends that Bromley and Powell describe, measured from the inside. One manager remarked that the architecture was a standalone effort that did not drive the management of the portfolio. Another said that it was too large to review and was not connected with what went on during the rest of the year [@gao2015, p. 18].

The case has a side that critics tend to leave out. Two managers gave examples of gains: 10 million dollars a year from a single military housing system and 11.5 million from retiring 48 systems. At least two proposals for new systems were stopped, partly because the architecture review showed that the function already existed [@gao2015, p. 19]. There was real instrumental use. It was small next to the cost.

What got in the way most? The top places went to a compliance tool that was hard to use (79%), frequent changes to the architecture itself (75%) and a shortage of training and of skilled people (71% each) [@gao2015, p. 19-20]. None of these is "incomplete content".

And afterwards? The GAO follows up its recommendation in public. In August 2026, eleven years later, it was still open and partly addressed. In April of that year the department published a guidebook on developing, maintaining and applying the architecture, which took in results of the survey, without yet showing how and when the improvements would be made ([follow-up page](https://www.gao.gov/products/gao-15-627)).

::: limite What this case proves
There are 24 people, everyone who held the post, so there is no sampling error. There is opinion: "effective" is their word, not a measure of results. The organisation is military, enormous and governed by its own law. We do not know what would have happened without the architecture. The case shows that an audit can ask about use, and that the answer may surprise after ten years of record keeping.
:::

## A complete process, and no way back
This case comes from Canada's border agency and is about deviations. The internal audit, published in 2019, found things many organisations would envy: a written policy, its own compliance team, a register of deviations, a one-year expiry. Between September 2017 and March 2019 the team reviewed 481 releases [@cbsa2019, § 37-41].

There were 91 active deviations. The audit took a sample of 20 and followed up each one [@cbsa2019, § 43-46].

- Of the 20, 12 had a recorded approval. Six had expired, and for two no decision could be found.
- Ten were more than a year old and should have been reassessed. **One** had been.
- **None** of the 20 had the plan that would bring the solution back to the standard, although the house method required one.

One detail in the report explains more than the numbers. Deviations were examined as part of releasing software. The audit points out the risk: they lose importance and go unchallenged, so as not to delay the scheduled release [@cbsa2019, § 47]. The right person, in the wrong meeting, decides wrongly.

The same report has the yearly review that never happened. The architecture principles had been approved in 2017, subject to review every year. There was no sign of a single one [@cbsa2019, § 55]. A date written on a page summons nobody. The meeting has to exist in someone's calendar.

In fairness to the agency: once told, it sent 38 expired or unapproved deviations for review, and all but one were settled while the audit was still going on [@cbsa2019, § 45]. The repair was quick. What was missing was someone looking.

## Brazil ordered the revocation of what nobody understands
The 2019 decree gave every federal body a deadline. Each had to publish the full list of its acts in force and then the results of the review in stages [@decreto10139, art. 12 and 14]. The first step is hard enough: before reviewing, you have to know what exists.

IBGE, the national statistics office, published the table for one of the stages. It examined 58 acts: 26 service orders, 22 circular memoranda and 10 service rules. It revoked **58**. Two remained in force, already consolidated [@ibgeatos].

It is a supplementary stage, so the result does not describe the whole body of the institute's rules. It illustrates something else: there are drawers from which everything can go, and nobody finds out until someone is obliged to open them. We looked for a national tally, with the total of acts examined and revoked, and did not find it in this search. It would be the most interesting measure, because the decree was in practice a clear-out on a national scale.

The adoption of standards tells the other half. Laura Macedo and Simone Dufloth reviewed 18 Brazilian academic studies on interoperability in public services since the creation of the federal standard, e-PING. The contributions concentrate on the **barriers** to adoption, linked to rules, technologies, structures, ingrained behaviour and operation [@macedo2025, p. 83 and 94]. Publishing the rule was the quick part.

## Rules pile up faster than people to look after them
There is an underlying force behind all these cases. Xavier Fernández-i-Marín and colleagues followed 21 rich countries for more than 40 years, in social and environmental policy. Governments create more policies than they can implement, and the distance between burden and capacity varies from one country to another [@fernandez2023, p. 1240].

What explains the variation should interest any architect. The distance is smaller where those who **write** the rule take part in applying it, and where those who **apply** it can carry their difficulties back to those who write [@fernandez2023, p. 1240]. They are two channels, one in each direction. The ivory tower cuts both.

The study is about states, with decades of data, and carrying it over to a university is this lesson's step. It suggests a cheap test before publishing any standard: whoever wrote it applies it to **one** project, right to the end, before it binds the others. And it suggests a ceiling: if the team can look after fifteen rules, the sixteenth comes in when one goes out.

## Does giving a rule an owner really help?
The first pass recommends a name. It is time to ask what evidence supports that. The place where the question has been measured most is code, where the log shows who touched what.

| Study | What it examined | Result |
|---|---|---|
| Bird and others (2011), cited by Greiler | Windows programs | No clear owner, more prone to defects [@greiler2015] |
| Foucault and others, cited by Greiler | Open source projects | Results that cast doubt on the relation [@greiler2015] |
| Greiler and others (2015) | Four Microsoft products | Confirms the relation found in 2011 [@greiler2015] |
| Koana and others (2024) | Nine projects at a digital health company | No strong relation between occasional contributors and defects [@koana2024, p. 1] |

The same 2024 team reviewed 79 papers and found that only three offered code and data for a repeat [@koana2024, p. 1].

What can we conclude? That the relation appeared inside one company and was not clearly repeated outside it. That it is correlation: difficult modules attract more people **and** more defects. And that nobody measured this for architecture rules, which have no such clean record of changes.

This lesson's recommendation rests on another, more modest base. Without a person with power, certain actions **have no way** of happening: deciding the exception, closing the rule, changing the text. It is an argument about possibility. An owner does not guarantee a good rule. The lack of one guarantees that the bad rule stays.

## Do smells do harm? The answer took time and came back divided
If a catalogue of anti-patterns is good for something, its items ought to predict trouble. Software engineering tested this with code smells, and the result advises humility.

Dag Sjøberg and colleagues hired six developers to maintain four equivalent systems and measured the effort on each file. After allowing for file size and the number of changes, **none** of the 12 smells examined was linked to more effort [@sjoberg2013]. Zéphyrin Soh and colleagues went back to the same data with another hypothesis: total effort hides different activities. Once reading, editing, searching and navigating were separated, effects appeared in some of them [@soh2016, p. 1].

That is six people and four systems, and the second analysis uses the same data as the first. The lesson in method is worth more than the score: a smell may be real and **small**, or matter only in one kind of task. For enterprise architecture anti-patterns we did not find even the first round of this debate.

A neighbouring finding reinforces the caution. Tony Hope, Eng Chew and Rajeev Sharma compared architecture programmes that succeeded with programmes that failed, in a case study. Three success factors tied to tools did not separate the two groups. Three tied to the way of implementing did. Their conclusion: **how** it is practised matters more than **what** is practised [@hope2017]. A catalogue of anti-patterns that only looks at artefacts is searching in the wrong place.

## The word "anti-pattern" also wounds
Calling someone's work an anti-pattern ends the conversation. The name has an air of science, and whoever uses it tends to have more power in the room. Three kinds of harm appear often, and this section is the lesson's argument.

**It erases the reason.** The process model was requested by a management team that has since left. Rui delivered. Two years later the item becomes an example of waste on a slide, and his name is on the record. The management's is not.

**It punishes the record.** Whoever documented 700 hours appears on the chart of wasted hours. Whoever spent 700 hours in meetings with no minutes does not. If the clear-out rewards silence, next year nobody writes anything down.

**It confuses a sign with a sentence.** A smell calls for investigation. Saying "this is an anti-pattern" sounds like a conclusion.

The rule nobody follows creates an even more serious harm, and criminal law has studied it. Joel Johnson describes laws that are openly broken and hardly ever enforced, and shows that keeping them has wide and harmful effects, among them stigma and use as a **pretext**: the forgotten law is remembered against someone already in the sights [@johnson2022, p. 98-100]. The scale is different and the shape is the same. A standard that 9 of 12 projects ignore can still be quoted to block the thirteenth. As long as it exists on paper, whoever keeps it decides alone against whom it applies.

That is why closing a dead rule is also a matter of justice, and not only of tidiness.

::: debate Measure by use or by meaning?
**For counting decisions.** It is the hardest question to fool with effort. The American case shows a decade of investment before it was put systematically to the users.

**For looking further.** Weiss showed that "using" has several senses [@weiss1979], and Feldman and March that symbolic value exists [@feldman1981]. A yardstick made only of decisions kills the diagram that teaches newcomers.

**Where each is right.** To decide **what to spend hours on**, count decisions and ask what would have been different. To decide **what to delete**, listen to those who learn from the item. Campo Novo kept the two apart: it stopped spending hours on the model and it kept the model.
:::

# agora
## A two-week plan
It suits a repository of up to a hundred items and two people. The timings are this lesson's suggestion.

1. **Monday, one hour.** List the items in four columns: name, for which decision, who can change it, latest example of use with a date. Fill in what you know by heart. The gaps are the first day's result.
2. **Tuesday and Wednesday.** Talk for 15 minutes with five people who opened an item. Ask: "what did you do next?".
3. **Thursday.** Apply the five triage questions. Sort into four groups: alive, under observation, needs someone, to be closed.
4. **Friday.** Take to the meeting **three** items to close and **one** rule to adopt. More than that does not fit into one conversation.
5. **Second week.** Publish the closure notice with a date. Put the first review of the adopted rule into the calendar of whoever answers for it, with the interval worked out from the harm and not from habit.

The sample notice below is filled in with the fictional case.

| Field | Text |
|---|---|
| What will be closed | Model of every process, 2024 version |
| Reason | No recorded use in 24 months; the management team that asked for it no longer exists |
| What happens | It stops being updated. It stays readable in the archive, with this page on top |
| When | 1 April, after first-semester enrolment |
| How to object | Write to Bia by 20 March and describe a case in which you needed it |
| What we learnt | The enrolment chapter helped when the system was replaced; it was copied into the registry's guide |
| Thanks | To those who gave interviews and those who wrote the 240 records |

The second-to-last line is the most important. It forces you to look for what is good before you shut the door.

::: exercicio 1. Which link broke?
Say whether the broken link is between the rule and practice, or between practice and the end. (a) Every team fills in a risk form with "not applicable" in every field. (b) The standard asks for a daily backup, and half of the systems do a weekly one. (c) Every project draws the compulsory diagram once finished, for approval.
:::

::: solucao
(a) Both, and the second one rules. The form is handed in, so the rule is followed in form, and it helps nobody to see any risk. Demanding "serious" answers without showing who reads the result produces longer and equally empty texts.

(b) Between the rule and practice. The end is clear, and the daily backup leads to it. Here it makes sense to ask what is in the way, and to insist.

(c) Between practice and the end. The diagram exists to help decide, and it arrives after the decision. Either it moves to another moment or it changes purpose: it may be a good record for whoever maintains the system, and then the standard of quality is a different one.
:::

::: exercicio 2. How long to watch
A plan for changing payment supplier is used, on average, once every four years. It has gone two years without use. What is the chance of that happening with a useful plan? How long would you have to wait to be wrong only 5% of the time? What would you do?
:::

::: solucao
$e^{-2/4} = e^{-0.5} \approx 0.61$. In 61% of cases a useful plan would look exactly like this. The 5% window is $4 \times \ln 20 \approx 12$ years, which nobody will wait for.

The answer is to replace waiting with rehearsal. Bring people together for two hours, pretend that the supplier has given 90 days' notice and follow the plan step by step. In an afternoon you will find out whether it is any good, and probably that the contact's telephone number has changed.
:::

::: exercicio 3. Ten owners
An access rule has ten "co-owners". Correcting it costs 8 units of effort and yields 10 to each of them. According to the volunteer model, what is the chance that nobody corrects it? And with three? What is the strongest criticism of using this number in a meeting?
:::

::: solucao
$c/b = 0.8$. With ten: $0.8^{10/9} \approx 0.78$. With three: $0.8^{3/2} \approx 0.72$. Going from ten to three hardly helps. Naming one person is a different category of change, because it undoes the waiting.

The criticism: the laboratory experiment with groups of 15 or more always had a volunteer, contrary to the prediction. The number serves to explain **why** the long list is fragile, not to forecast your organisation.
:::

::: exercicio 4. Twelve projects, two kinds
In 2026, of the 12 projects, 7 were small and 5 were large. The 9 deviations split like this: 7 small and 2 large. What changes in the diagnosis? Write the decision.
:::

::: solucao
All the small ones deviated, and 2 of the 5 large ones. "The standard is out of date" stops being the best explanation. The strong hypothesis is that the cost of complying does not fit a small project: control out of proportion, the third condition of an effective rule.

A possible decision: create a short version for projects of up to three weeks, with one page and a ready example; keep the full one for large projects; deal with the two large deviations case by case; review in a year, to see whether small projects have come to follow the short version. Mind the limit: 2 out of 5 is too few to claim that the standard is doing well among the large ones.
:::

::: exercicio 5. Read the study as a reviewer
A consultancy claims: "organisations with a complete application catalogue make decisions 30% better". The basis is 60 answers from architecture managers, who scored the completeness of their own catalogue and the quality of the company's decisions. List four problems and say which study would convince you.
:::

::: solucao
1. **The same person measures both things.** Whoever is satisfied gives high marks to both. Research on red tape has received the same criticism for relating perceptions to each other.
2. **The respondents have an interest.** The question assesses the work of those who answer it.
3. **Direction.** Well-organised companies may have good catalogues **and** good decisions without one causing the other.
4. **"30% better" with no unit.** Better at what, measured how?

A convincing study: about twenty departments with similar catalogues; half of them, drawn by lot, cut the catalogue down to what has a contract or personal data; after a year, outsiders who do not know the group count decisions that cite the catalogue, time to find an owner in a simulated incident and hours spent on upkeep.
:::

## Qualifying question: the hospital clear-out
::: exercicio 6. Decide and defend
Vale Azul Hospital is fictional. A new director asks to "clean up the architecture in 60 days". The survey:

| Item | Readings in 12 months | Named owner | Decisions cited | Remark |
|---|---|---|---|---|
| Patient identification standard | 310 | "Committee", 11 people | 14 | 6 of 20 projects deviated, no deviation with an end date |
| Total power failure plan | 0 | Nobody | 0 | Written 4 years ago, never rehearsed |
| Catalogue of 900 connected devices | 25 | A technician who retires in March | 2 | Required by contract with the insurer |
| Patient journey map | 5 | One analyst | 0 | Nursing uses a photo of it in training |
| 2016 rule on the use of fax | 0 | Abolished department | 0 | Quoted last month to reject a project |

Write the recommendation for the five items, what to do in the first 60 days, what **not** to do and what information would change your mind.
:::

::: solucao A defensible answer, with comments
**Fax rule: close it now.** It is the most harmless in appearance and the only one that did recent damage. The department is gone, so whoever has competence over the subject decides, probably the operations director. First, read last month's case: if the rule was hiding a legitimate concern, such as confidentiality, the concern gets a new text.

**Power plan: do not archive.** Zero in a year, for a once-in-a-decade event, is what we expect in 90% of cases. The problem is that nobody answers for it and there has never been a rehearsal. Name someone with power, who should come from hospital operations, and hold a two-hour rehearsal within the 60 days. It is the most urgent item on the table.

**Identification standard: alive and poorly looked after.** Fourteen decisions prove its usefulness. The "Committee" of 11 has to become one person with power, with the committee advising. The six deviations are given a date and a way back. The 30% rate does not condemn the standard: under this lesson's model, the chance that the majority is deviating is small, about 4%.

**Device catalogue: compulsory, and at risk.** The contract requires it. In March the knowledge walks out of the door. The action is to hand it over, with paid hours and an overlap, before any improvement. In parallel, read the contract: does it require all 900 or only the critical ones?

**Journey map: alive through a use nobody recorded.** The number says zero; nursing says otherwise. Hand it to those who run the training, in the format they use, and stop updating the original.

**What not to do.** Do not buy a tool. Do not announce a "clean-up" under that name to people who spent years writing. Do not delete anything in 60 days.

**What would change my mind.** If the insurer accepts a list of the critical devices only, the catalogue shrinks. If the six deviations from the standard all come from the same supplier, the problem is the contract and not the rule.

**Another answer that holds up.** Concentrate the 60 days on two items, power and catalogue, and leave the rest as it is, arguing that they are the only ones where delay cannot be undone. Whoever chooses this has to explain why the fax rule may go on being used against projects for another two months.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Rare use | Archives the power plan | Keeps it out of prudence | Works out or explains why zero proves nothing, and proposes a rehearsal |
| Ownership | Writes a name | Chooses someone with power | Separates who rules from who maintains, and grants hours |
| Dead rule | Ignores the fax | Closes it | Sees its use as a pretext and looks for the concern behind it |
| Evidence | Repeats the table | Doubts a number | Says what information would change each decision |
| People | Talks of "clearing liabilities" | Minds the tone | Treats the retirement as a handover of knowledge |

::: experimento A research project that fits into a master's degree
**Question.** How long does an architecture rule live, and what kills it: revision, replacement or neglect?

**Method.** Survival analysis, like the one on clinical guidelines. Gather the standards published by three or four public bodies since a given date. For each, record creation, revisions and revocation. Those still in force enter as censored cases.

**Data.** Official gazettes and pages of normative acts are public. The list that the 2019 decree ordered to be published is a good starting point.

**Threats to validity.** A rule revoked in a block during a clear-out did not age on that day. A rule in force on paper may be dead in practice: interview a sample of teams. Bodies that publish well may also look after their rules better.

**What you would learn.** A Brazilian rate to put in place of the 0.07 borrowed from medicine.
:::

# lembrar
## What is firm and what is not
| Claim | Basis | Confidence |
|---|---|---|
| Organisations keep more information than they use, partly for symbolic reasons | A theory four decades old with many followers [@feldman1981] | Good |
| People forget to propose removals | A series of experiments and one real archive [@meyvis2021] | Good in the laboratory; a hypothesis for repositories |
| A useful, rare item looks dead in the short run | Mathematical consequence of the model | Certain, if occasions are rare and independent |
| Deviations without a date and a plan pile up | One audit, a sample of 20 [@cbsa2019] | A well-documented case |
| Having an owner improves quality | Code studies that disagree with each other | Weak as a measured effect |
| Architecture anti-patterns predict failure | We found no test | Unknown |

The last line is no reason to give up the idea. It is a reason to treat it as what it is: organised experience, useful for asking and not enough to condemn.

## Why old rules become impossible to mend
There is a theoretical explanation for the rule that nobody revises and that one day is thrown out whole. Studies of rule change found a strange pattern. As time goes by, the chance of a small **revision** falls and the chance of a complete **suspension** rises. Martin Schulz built a simulation to understand it and arrived at tolerance: the organisation accepts a little obsolescence, then a little more, until the rule is too old to repair [@schulz2003].

The message for Campo Novo is practical. The data exchange standard still has 7 supported decisions and can be revised. Three more years with nobody in charge and the only option will be to start again, with 90 readers caught in the middle. **The window for the cheap repair closes in silence.**

## Compulsory adoption does not solve it either
It would be comforting to think that what is missing is a mandate. Finland made enterprise architecture compulsory by law in 2011, for central government and municipalities. In the doctoral thesis he defended in Jyväskylä three years later, Ville Seppänen recorded modest results and most organisations still struggling with adoption [@seppanen2014]. The text uses the word *shelfware* for the fate of many deliverables, and notes that nothing guarantees that they will not end up that way [@seppanen2014, p. 57 and 223].

The American law, the Canadian policy and the Finnish law tell the same story from three angles. The mandate produces the document. Use depends on the person who decides finding there, on the day she needs it, something that changes her choice.

## Three open questions
::: aberto How many items in a repository change a decision?
**Why it is open:** the American audit measured managers' opinions [@gao2015], and we found no study that traces decisions back to the document.
**Method:** for a quarter, follow every investment decision and record which documents were opened in the two previous weeks and what the person says they changed.
**Data:** access logs, minutes and short interviews straight after the decision.
**Threat:** being observed changes what people cite. Compare with an earlier period, using the access logs alone.
**What would change the conclusion:** if items with zero citations are often opened before good decisions, the first triage question is badly put.
:::

::: aberto Does closing with notice and a deadline do harm?
**Why it is open:** the Brazilian procedure reached every federal body, and we found no evaluation of what happened afterwards.
**Method:** follow revoked acts for a year and look for queries, reissues and cases that mention them.
**Data:** the official gazette, filing systems and freedom of information requests.
**Threat:** the harm may fall on people who do not complain, because they did not know that a right of theirs was written there.
**What would change the conclusion:** a high rate of reissue would say that three months is too short.
:::

::: aberto Do language models bring dead rules back to life?
**Why it is open:** this is the lesson's own question; we found no study of it. Assistants that read the whole repository do not know that the fax rule has died, unless the page says so.
**Method:** set up a repository with live and closed items, with and without a visible closure mark, and put the same questions to several models.
**Data:** how many answers cite a closed item as valid.
**Threat:** the result ages with the model; publish the questions so that it can be repeated.
**What would change the conclusion:** if the mark at the top of the page is enough, closing properly starts paying twice.
:::

## What would change this lesson's mind
Three results. A study showing complete catalogues with no known use **preventing** losses, for instance in incidents. An experiment in which rules with a named owner aged as badly as the orphans. A follow-up in which periodic clear-outs cost more than the build-up. None of the three is absurd.

## For Monday
Choose one item. Ask the five questions. If the answer is to close it, write the "what we learnt" line before you set the date. If it is to adopt it, take out of someone's diary the time you are asking for.

**When not to use this lesson.** If an incident is under way, deal with the incident. If the team has recently been through redundancies, a "clear-out" will sound like the next list; begin with an item of your own. And if your repository has six pages that everyone reads, close this lesson and go and work on something else.
