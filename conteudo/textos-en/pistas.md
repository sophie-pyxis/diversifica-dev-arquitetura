# ideia
## A vague word still says something
"Millions" does not say how many. It is not empty either: it rules out ten thousand and it rules out ten billion. Anyone who reads the word as decoration throws that information away. Anyone who reads it as a number invents one it does not have.

Philosophy separates two defects that conversation mixes up. An **ambiguous** word has different meanings, and the speaker knows which one they wanted: a "bank" to sit on or to keep money in. A **vague** word has a single meaning, with borderline cases that nobody can decide, not even the speaker [@sorensen2022, sections 1 and 2]. Are four million a day "millions"? Yes. And nine hundred thousand? There is no right answer waiting for you.

The difference changes the question. Faced with an ambiguous word, ask **which**: "is real time at once, or before the nine o'clock meeting?". Faced with a vague one, asking "what do you mean by critical?" tends to yield another vague word. What works is to offer a point and let the person push it: "would one failure in every thousand be serious?".

::: definicao Translating a clue
To translate a vague word is to say four things: the **ruler**, that is, what is measured; the **range** of values the word admits in that context; the **fold**, the value at which the design changes; and the **question** that says which side of the fold reality is on.
:::

The definition belongs to this lesson. The third part is the one most often forgotten, and it is the one that tells you when to stop. Nádia translated "millions" as 4 million a day. Otto spoke of 8, and nothing changed. The value at which she would start again was 400 million. The word's whole range, for that company, lay on one side of the fold.

```svg alt="Ruler with the peak in checks a second, on a logarithmic scale, from 10 to 100 thousand. The range of the word millions goes from 70 to 690. The fold of the design is near 10 thousand. As the range does not touch the fold, the word needs no more precision." legenda="The blue bar is everything 'millions' can mean at Linha Sol, from 1 to 10 million a day, with a peak of 6 times. The yellow line is where the design would change, a value assumed by Nádia. Bar and line do not touch: you can go on."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><text x="12" y="26" font-size="15" fill="#a9b7c6">peak, in checks a second</text><path d="M30 130H380" stroke="#94a3b8" stroke-width="2"/><path d="M30 124V136M117 124V136M204 124V136M291 124V136M378 124V136" stroke="#94a3b8" stroke-width="2"/><text x="30" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="117" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><text x="204" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">1,000</text><text x="291" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">10,000</text><text x="364" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">100,000</text><rect x="103" y="92" width="87" height="22" rx="6" fill="#6aaeff"/><text x="146" y="82" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">"millions"</text><path d="M291 50V130" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><text x="291" y="44" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">the fold</text><text x="200" y="192" font-size="15" text-anchor="middle" fill="#e6edf3">range and fold do not touch: go on</text></svg>
```

## Hardly any vague word does damage
Guides on writing requirements tell you to hunt down weak words: "fast", "adequate", "friendly". Two people who worked with cars went to see whether the hunt pays. Jennifer Krisch and Frank Houdek analysed requirements from passenger car development at Mercedes-Benz and concluded that weak words were problematic in about **12% of the times** they appeared. In the rest, context settled it [@krisch2015].

It is a single company, with people who have known the product for years and work side by side. A brief read by someone who has never seen the company has less context, and the percentage there should be higher; that part is our inference. Even so, the number corrects the reflex of translating everything. **The job is not to get rid of vague words. It is to find the one in eight that decides.**

On the other side is the research the first pass cited. In 11 industrial specifications, of the quality requirements that described behaviour, only 18.2% mentioned time or probability [@eckhardt2016, p. 7 of the open version]. When the word that decides is "fast" or "nearly always", the custom is to leave it without a number.

## A design that works under every reading needs no question
There is a theory of vagueness with an intimidating name, supervaluation, and a useful idea. A sentence with a vague word can be true even when nobody knows where the word's limit lies: it is true when it comes out true under **all** the acceptable ways of making the word exact [@sorensen2022, section 5].

Bring this to design. List the acceptable readings of "critical" for Linha Sol: 99.5%, 99.9%, 99.95%. If your design works under all three, the word can stay vague, and you can say: "under any reasonable reading of critical, this will do". If it works under two, you have found the question that matters.

The care lies in "acceptable". If someone puts 100% on the list, no design works, as the first pass showed. Taking a reading off the list is a decision, and it is made out loud: "I am leaving 100% out, because with it not even the replacement you are asking for could begin. Agreed?".

## The same word changes size with the speaker
"Tall" for a six-year-old and "tall" for a building use different rulers. Part of philosophy thinks every vague word is like this: the rule of use is one, and what it applies to changes with the context [@sorensen2022, section 7].

In the first pass, Raul and Zeni use "critical" and are not talking about the same thing. For him the ruler is time without stopping. For her it is the queue at the door at seven. Neither is being imprecise. They have different rulers, and the design needs to know which of them it will be held to.

So before the number comes the phrase **"critical for whom, and when?"**. It chooses the ruler. An exact number on the wrong ruler is the most expensive way of being wrong, because it looks like rigour.

## Brazilian law deals with vague words in four ways
Those who write rules have the same problem as you, with greater consequences. Four texts show four answers.

**Fix the number.** The law on small businesses defines a microenterprise by gross revenue: up to 360,000 reais a year. A small enterprise goes from there to 4.8 million [@lc123, art. 3]. You gain certainty and lose good sense at the edge: one real more changes the category.

**Name the ruler and leave the value open.** The data protection authority's rule for small organisations says that processing is **large scale** when it covers a significant number of people, considering also the volume of data, the duration, the frequency and the geographical extent [@anpd2, art. 4, § 1]. That is five rulers and no number. Whoever applies it has to argue.

**Tell the user to define it.** The National Monetary Council's rule on cyber security requires each institution to set the time for resuming relevant services that have been interrupted [@cmn4893, art. 20, II]. The regulator demands that a number exist, written by whoever answers for it.

There is a fourth way, the **list**. The law that regulates strikes does not define "essential" by degree; it enumerates. Public transport is on the list, and so is data processing linked to essential services. During a stoppage, whatever would put people's survival, health or safety in imminent danger if it were missing has to go on [@lei7783, art. 10 and 11]. For Linha Sol's buses this changes the conversation: "essential" already has a written meaning, and it speaks of people, not of machines.

All four serve in an interview. Fix the number when it is cheap to correct. Name the rulers when you cannot choose alone. Hand it back to whoever answers for it when the number is a business decision: "who here signs for how long the gate can be out?". And make the list when the ruler does not help: "what cannot stop is these three screens; the rest waits until morning".

## What stays with the neighbouring lessons
- Saying what kind each **sentence** is, and finding the missing goal, belongs to [aula:decodificar]. Here the unit is the word.
- Estimating with ranges and combining errors belongs to [aula:ordemgrandeza]. Getting the peak from "which part of the day happens in which hours" is in [aula:abrircaso].
- Writing the full requirement, with source, condition and measure, belongs to [aula:atributos].
- The account of errors allowed over the month, and what it authorises, is in [aula:sla].
- The techniques for replacing in steps are in [aula:strangler] and [aula:ondas].

# imagine
## The suitcase gets the exchange right and hides the weight
"Hills, three days, rain likely" becomes a coat, three changes of clothes and a raincoat. The image gets two things right: each word pulls in an item, and if the word changes, so does the item.

It hides the fact that the suitcase has a limit. Someone who packs a raincoat, an umbrella, boots and a second raincoat in case arrives tired. In a design, each word translated into a requirement takes up room: one more part, one more team on call, one more month. Translating everything with rigour and adding it all up without choosing produces a suitcase nobody can carry.

And it misleads on one point. In the hills, the weather decides without you. In the brief, the person who said "critical" is right there. Before packing the second raincoat, ask whether it is really going to rain.

# preveja
## Hunting for the keyword is a known mistake
This lesson teaches you to look at the words in the brief. There is a bad way of doing that, studied for decades in maths classrooms. The child sees "more" and adds, sees "fewer" and subtracts. "Ana has 5 stickers, 3 **fewer** than Beto. How many does Beto have?" The word says subtract, and the right answer is 8.

Mary Hegarty, Richard Mayer and Christopher Monk followed the eye movements of people who got many right and people who got many wrong. Those who went wrong built their plan from numbers and keywords taken from the text. Those who got it right first built a model of the **situation** and drew the plan from it [@hegarty1995].

How much does the keyword strategy yield? Sarah Powell and colleagues went and counted, in large-scale tests in the United States. In one-step problems, the word led to the right operation less than half of the time. In multi-step ones, less than 10% [@powell2022, p. 2].

An architecture brief has many steps. "Millions, therefore microservices" and "critical, therefore two regions" are the adult version of "more, therefore add". The antidote fits in a rule of order: **first the scene, then the word, then the number**. Nádia only knew what "critical" called for when she asked what happens to the person at the gate. The scene answered, and the word on its own would have sent her to buy redundancy.

## We expect the word to have the same number in every head
Brazilian accounting has a rule in which a word is worth money. Depending on whether losing a lawsuit is "probable", "possible" or "remote", the company sets the amount aside, only discloses it, or says nothing. Fabiana Poeta asked 174 accounting students at a federal university to mark, from 0 to 100%, where one word ends and the next begins.

On average, "possible" became "probable" at 66%. The average hides the interesting part: the standard deviation was 13.5 points, and someone put the limit at 10% [@poeta2012, p. 84]. For 86% of the group, adding numbers to the standard would make interpretation easier [@poeta2012, p. 89]. They were students, not professionals with years of practice.

Other studies found the same pattern. Thomas Wallsten and colleagues measured the meaning of probability terms and found differences that were large between people, and **stable** within each one [@wallsten1986]. Every head has its own dictionary, and it is a coherent one. A study in many countries on climate reports showed that readers pull the words towards the middle of the scale, closer to 50% than was intended [@budescu2014].

This explains why a whole room can agree that "the system is critical" and fall out three months later. Nobody changed their mind. There were different dictionaries from the start, and the agreement was about the word.

## "24 months" sounds more exact than "two years"
The two expressions state the same quantity. Charles Zhang and Norbert Schwarz tested what people conclude from each. An estimate given in a smaller unit, "365 days" in place of "one year", was seen as more precise and more trustworthy. The effect disappeared when there was reason to doubt that the speaker was being cooperative [@zhang2011].

Read the Linha Sol brief with this in mind. "24 months" invites you to think that someone counted. Perhaps they did: the old contract ends on a date. Perhaps somebody said "about two years" in a meeting, and someone else, writing it down, converted it. The unit is a clue about the **origin**, and a weak one. The five-second question: "24 months counted from when, and because of what?".

It applies to you too. If you say "278 checks a second", you will sound as if you had measured. "About three hundred" is the honest phrase for one assumption multiplied by another.

# rodar
## A brief in which the word that decides is "crisis"
The Linha Sol case turns on volume and deadline. In this one, they hardly matter. Everything is invented: the company, the people and the numbers. Lívia is the candidate. Tomé leads.

**Brief:** "Água Clara supplies water to a **medium-sized** region. After last summer's **crisis**, it needs **modern** monitoring, ready **in time for next summer** and at **low cost**."

### "Medium-sized"
**Lívia:** "Sized by what? By people served, by pipes, by staff or by money?"

**Tomé:** "There are 180,000 water connections. The technology team has six people."

**Lívia:** "The two answers pull in different directions, and the second is tighter. I assume 900 measuring points, one reading every five minutes: three a second. Volume is not an issue. Six people is: I cannot leave anything behind that needs someone awake at night with a rota of its own."

### "Crisis"
**Lívia:** "What happened in the summer?"

**Tomé:** "Eleven neighbourhoods went five days without water."

**Lívia:** "And what hurt more, the shortage or not knowing?"

**Tomé:** "The company knew from the first day. It only told people on the third. There were people buying water by the tanker in the dark, a health centre closing. The regulator issued a fine for that."

**Lívia:** "So the brief says *monitoring*, and the crisis was one of **warning**. I will translate it like this: when pressure drops in a neighbourhood, whoever lives there gets a message within an hour, with whatever forecast there is, and a record is kept of who knew what and when."

### "In time for next summer"
**Lívia:** "Today it is April. Summer here begins in December, and the heat sometimes comes earlier. I count seven months, and I want two of them with the warning running, to find the wrong phone numbers. That leaves five to build. What is not ready in five months waits until after the summer, and I will say now what it is: the pretty dashboard."

### "Modern" and "low cost"
**Lívia:** "*Modern* changes nothing I have said. I will ask once: will anyone reject a proposal for using text messages?"

**Tomé:** "No. Modern is a manner of speaking. They meant *different from that*."

**Lívia:** "And *low cost*: low compared with what? How much was the fine?"

**Tomé:** "Two million."

**Lívia:** "Then I have a ruler. A proposal at £400,000 a year is expensive to someone comparing it with the current system and cheap to someone comparing it with last summer. I would show both comparisons."

Five words, and only two moved the design: "crisis", which changed the product, and "size", which came from the team and not from the population. Had Lívia begun with the word that looks most technical, "monitoring", she would have designed sensors.

## When the clue changes in mid-conversation
Whoever leads often swaps a clue to see what happens. What is being assessed there is the link between the word and the design. Tomé did it twice.

**Tomé:** "I have changed my mind about the size. It is not 180,000 connections; it is 3 million."

**Lívia:** "Then there are some 15,000 measuring points, 50 a second. Still not volume. What changes is the **warning**: if a large burst affects 400,000 homes, I have to send 400,000 messages in an hour, 111 a second, and the phone company has a contractual limit. I would ask for that limit before promising *an hour*. Does the team stay at six?"

**Tomé:** "It does."

**Lívia:** "Then I keep the design and change the promise: hospitals, health centres and anyone who depends on equipment at home within fifteen minutes; the rest within three hours."

**Tomé:** "Now the deadline. It is not next summer. It is six weeks from now, because the press has booked a report."

**Lívia:** "Six weeks is not enough to connect sensors to the warning. It is enough for the part that hurt most: a list of phone numbers by neighbourhood and one person with the authority to send the message, from what the field team already knows. It is ugly and it works. The automatic part comes later. And I would tell the press exactly that, because promising the full thing recreates the crisis."

Compare the two changes. The first multiplied the number by almost seventeen and left the design standing; it touched a promise. The second touched no number in the system and replaced the whole solution. **The size of the change in the word says nothing about the size of the change in the design.** What does is the distance to the fold.

Notice also what Lívia did not do: she did not defend her earlier answer. The old assumption fell, and she said what fell with it and what stayed. Had nothing changed either time, Tomé would have found out that the clues were decoration in her speech.

## The same words, when the post is principal
For a more senior post, you are expected to read what the words tell you about the organisation as well. Lívia would have two more minutes.

**Lívia:** "The text says *the crisis*, without explaining which. Whoever wrote it assumes that everyone knows. Has the company written down, somewhere, what happened and what changed?"

**Tomé:** "There is a report. It says the problem was a pump."

**Lívia:** "And you told me that the company knew and took two days to warn people. Does the report mention that?"

**Tomé:** "No."

**Lívia:** "Then my proposal has to solve what the report does not say, without accusing whoever wrote it. I would make the warning the first delivery, with the reason given in the regulator's fine, which is public. And I would ask who, today, can send the message without asking permission. If the answer is *nobody*, the fastest system in the world will wait two days for a signature."

The word "crisis" led to a requirement that is not about software: **someone with the authority to warn**. A well-translated clue sometimes points outside the design, and saying so is part of the answer.

## Which word deserves the next question
You can put Lívia's reasoning into a small program. Each word gets a range of acceptable readings and the fold, the value at which the design would change. The program says which can stay vague. The values are those of Linha Sol, and the folds are Nádia's assumptions.

```python rodar
# word: (lowest reading, highest reading, fold, unit)
clues = {
    "millions": (70, 690, 10_000, "a second at the peak"),
    "critical": (400, 20_000, 4_000, "failures a day"),
    "24 months": (18, 24, 20, "months to the end"),
    "several cities": (5, 40, 3, "cities"),
}

for word, (low, high, fold, unit) in clues.items():
    if low < fold < high:
        verdict = "ASK"
    else:
        verdict = "can stay vague"
    print(f"{word}: {low} to {high} {unit}")
    print(f"  fold at {fold}: {verdict}")
```

"Millions" impresses and can stay vague. So can "several cities": any reading is above three, and with more than three cities it is already worth changing one at a time. Nádia's two questions should go to "critical" and to the deadline. That was where Otto pressed.

The program does not discover the folds for you. It forces you to write them down, and that is when you notice that some thinking was missing.

## The same 99.9% allows 4000 stumbles or seven minutes
Nádia translated "critical" as 99.9% correct checks. The number has two readings, and they are not equivalent.

Google's availability table converts 99.9% into 43.2 minutes of downtime a month, for a service that is either up or down. Right below it, it warns that counting the **fraction of operations that failed** is more useful when load varies through the day [@google2017]. At Linha Sol, it varies a great deal.

Do the sum. There are 4 million a day, 120 million in a 30-day month. One in a thousand is **120,000 failures allowed a month**. Now suppose the system goes down at seven in the morning, with 278 checks a second. The 120,000 run out in 432 seconds: **seven minutes and twelve seconds**.

If the team used the reading by time, it would think it had 43 minutes. A stop of that length, at the peak, would bring down 720,000 checks, six times the allowance. The factor of six is no coincidence: it is the peak itself, six times the average.

```svg alt="Two horizontal bars. The top one, failures allowed in the month, 120 thousand. The bottom one, six times larger, failures from a stop of 43.2 minutes at the peak, 720 thousand. A marker shows that 120 thousand run out in 7 minutes and 12 seconds." legenda="The same 99.9% target, read in two ways. Count minutes and a 43-minute stop seems to fit. Count people and you see that it spends six months of failures."
<svg viewBox="0 0 400 206" font-family="system-ui"><rect width="400" height="206" fill="#0f1419"/><text x="12" y="28" font-size="15" fill="#e6edf3" font-weight="700">failures that fit in the month</text><rect x="12" y="38" width="62" height="34" rx="4" fill="#34d399"/><text x="84" y="61" font-size="17" fill="#34d399" font-weight="700">120,000</text><text x="388" y="61" font-size="15" text-anchor="end" fill="#a9b7c6">gone in 7 min 12 s</text><text x="12" y="106" font-size="15" fill="#e6edf3" font-weight="700">a 43-minute stop at seven</text><rect x="12" y="116" width="372" height="34" rx="4" fill="#fb8b8b"/><text x="198" y="139" font-size="17" text-anchor="middle" fill="#0f1419" font-weight="700">720,000</text><path d="M74 116V180" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="82" y="180" font-size="15" fill="#facc15">from here on, over the target</text></svg>
```

The sentence for the room: "99.9% of checks, counted by month. That gives me seven minutes of total stop at the peak, or some seven hours in the middle of the night". The second part assumes that the night has a tenth of the average traffic, 4.6 checks a second. Seven minutes or seven hours, with the same target: whoever hears it understands that the **time of day** of the changeover matters more than another nine after the decimal point.

# linhas
## A catalogue of clues, by family
Nádia's sheet translated three words. The table below gathers the families that appear most often in briefs. The third column is the one that matters. If no value in the range moves your design, skip it.

| Family | Words | What tends to fold the design | Question that offers a point |
|---|---|---|---|
| Size | millions, national, medium, leading | one machine or many; who runs it | "is it closer to 1 or to 10 million a day?" |
| Severity | critical, essential, cannot stop | redundancy, a way back, on-call | "does one failure in a thousand hurt anyone?" |
| Crisis | after the incident, win back trust | warning, record, evidence | "what hurt more, the failure or the silence?" |
| Deadline | 24 months, by the summer, urgent | scope of the first delivery | "what happens the day after the date?" |
| Pace | gradual, no impact, transition | coexistence and a way back | "what has to work in both at the same time?" |
| Public | everyone, older people, partners | channel, language, support | "what do those without a mobile do?" |
| Money | low cost, efficient, lean | parts and people on call | "cheap compared with what?" |
| Fashion | modern, smart, in the cloud | almost nothing | "would anyone refuse a solution without it?" |

The list was put together for this lesson, from teaching experience. It is not a validated questionnaire. Mark Richards and Neal Ford have a related table, linking business concerns to architecture characteristics, and give a warning that serves here: translating "reach the market soon" as agility alone is a trap, because without ease of testing and deploying, haste does not turn into delivery [@richardsford2020, p. 67].

## When the word can stay vague, with proof
The rule "if the range does not touch the fold, go on" deserves careful writing, because it has a hypothesis.

::: teorema The worst reading decides
Suppose each acceptable reading of a word is a number $a$ in a set $A$, and that larger readings demand more: every design that works for $a$ also works for any $a' \le a$. If $A$ has a largest reading $a^*$, then a design works under all readings if, and only if, it works under $a^*$.
:::
::: demonstracao
If it works under all, it works under $a^*$, which is one of them. Conversely, if it works under $a^*$, take any $a \in A$. Since $a \le a^*$, the hypothesis says it works under $a$. $\blacksquare$
:::

The result authorises a shortcut: for "millions", test the design with 10 million a day and forget the other readings. Look at the two conditions, because life breaks both.

**Demand does not always grow in one direction.** "Many cities" calls for automation and, at the same time, makes a control room of your own cheaper per city. A longer deadline gives slack and lengthens the time with two systems running. In those cases, testing only one end misleads, and you have to look at both.

**Working under the worst reading may cost too much.** The theorem speaks of working, not of being worth it. The design that holds 10 million works for 1 million, and may cost twice what is needed. If the price difference is large, the word deserves the question once more. The full criterion is in [aula:abrircaso]: ask when the answer changes the choice, costs included.

## The range has soft edges
So far a reading was either acceptable or not. The study by Wallsten and colleagues suggests something finer: for each person, a value belongs to the word **to some degree**, from zero to one, and that degree rises and falls gradually [@wallsten1986]. "Probable" fits very well at 75%, more or less at 60% and hardly at all at 40%.

This helps when the range touches the fold. Take "critical", with four possible readings and how well Nádia thinks each matches what she heard from Otto.

| Reading | Failures a day | Fits | Does the current design work? |
|---|---|---|---|
| 99.5% | 20,000 | a little (0.2) | yes |
| 99.9% | 4000 | very well (1.0) | yes |
| 99.95% | 2000 | fairly (0.6) | no |
| 99.99% | 400 | a little (0.2) | no |

The degrees are invented. They add up to 2.0, and the readings under which the design fails add up to 0.8: forty per cent of the weight lies on the wrong side of the fold. This is not a probability, because degrees of fit need not add up to one or measure frequency. It is a way of ranking doubts. A word with forty per cent of its weight on the wrong side deserves the question before one with five.

In the room, nobody adds up degrees. The version that fits into speech is: "my bet is 99.9; if it is a little tighter than that, my design changes. Which is it closer to?".

## Size: four measures that disagree
"Large" may mean people served, money moved, staff available or extent on the map. The four rarely go together, and each folds the design in a different place.

- **People served** sizes the volume, and nearly always disappoints. Ten million checks a day, with a peak of six times, are fewer than 700 a second.
- **Money** sizes the damage of each error. A system with a thousand operations a day may deserve more care than one with millions.
- **Staff** sizes what can be kept going. It is the measure briefs leave out and the one that eliminates most designs.
- **Extent** sizes variety: local laws, fares, poor networks.

Faced with "large", ask about the third. The others tend to come free in conversation.

The energy regulator gives an example of size with a number. To compare distribution companies, the Brazilian agency calls large any with more than 400,000 consumer units [@aneel2025]. The line does not say that 399,000 is few. It says that, for **that** comparison, a cut had to be made somewhere. When you hear "large" in a regulated sector, ask whether the regulator has already made the cut.

## Crisis: the word that brings two opposite requests
An organisation that has been through a crisis asks for change and for guarantees at the same time. In 1981 Barry Staw, Lance Sandelands and Jane Dutton gathered signs that, under threat, people, groups and organisations tend to restrict the information they consider and to concentrate control [@staw1981]. The effect has a name, threat rigidity, and the paper discusses when it helps and when it gets in the way. We read the abstract, which presents the argument and not the size of the effects.

If this holds for whoever wrote the brief, you can predict what comes after the word "crisis", and the three translations below are the lesson's:

1. **More approvals.** The design needs small steps, which someone who is afraid can bring themselves to approve.
2. **Evidence, not promises.** A record of what happened, a rehearsal people can watch, a report an outsider understands.
3. **Something visible early.** Within a few weeks, an improvement that those who suffered can notice.

And there is Lívia's question, which separates two whole projects: **what hurt more, the failure or the silence?** If it was the failure, the money goes into preventing. If it was the silence, it goes into warning. The brief nearly always asks for the first.

## Deadline: the date is the least informative part
"Within 24 months" brings three questions inside it. Who set it? A law, a contract that ends, a public promise and a wish have different strengths. What happens the next day? If the answer is "nothing", it is a target. And is the deadline for the **end** or for the **start of the benefit**? Linha Sol may need every city in 24 months, or the first one in six.

A tight deadline also changes the quality of what is delivered. Miikka Kuutila and colleagues reviewed 102 papers on time pressure in software. The most common effect was to raise efficiency **and lower quality**. Light to moderate pressure helped; very high pressure brought no further gain. They cite estimation errors among the frequent causes of pressure, and warn that studies with no effect may have had less chance of being published [@kuutila2020, p. 48-50 of the open version]. When the brief puts "critical" and "urgent" together, you are facing two words that pull against each other. Say so: "with that deadline I deliver fewer functions, not worse ones".

Nádia answered with four waves of five months and four of slack. How much safety does that give? The program assumes that each wave takes four, five, six or eight months, with invented chances, and does the exact sum.

```python rodar
from itertools import product

# months in a wave and the chance of each length
wave = {4: 0.20, 5: 0.40, 6: 0.25, 8: 0.15}


def chance(waves, limit, spent=0):
    total = 0
    for case in product(wave, repeat=waves):
        if spent + sum(case) <= limit:
            p = 1
            for months in case:
                p *= wave[months]
            total += p
    return f"{total:.0%}"


mean = sum(m * p for m, p in wave.items())
print(f"a wave takes {mean:.1f} months on average")
print("done in 20 months, as planned:", chance(4, 20))
print("done in 24, using the slack:", chance(4, 24))
print("if the first took 4:", chance(3, 24, spent=4))
print("if the first took 8:", chance(3, 24, spent=8))
```

The 20-month plan is met three times in ten. The slack takes the chance to 84%. **The slack is not fat; it is what holds the promise up.** And the first wave tells you a lot: if it takes four months, the chance rises to 95%; if it takes eight, it falls to 54%, and the conversation about scope needs to happen there, with three waves still ahead.

The program assumes that the waves do not influence each other. In practice, whatever delayed the first tends to delay the second, and the real chance is worse. How to handle this is in [aula:pert].

## Pace: gradual along what?
The first pass showed that gradual is about going back. What is still missing is **along which axis** the step is taken. There are at least four, and each protects against a different risk.

| Axis | Example at Linha Sol | Protects against | What it demands |
|---|---|---|---|
| Place | one city at a time | a failure that hits everyone | two systems, in different cities |
| Public | students first | a mistake in a fare rule | knowing who is who at the gate |
| Function | top-ups first, then checks | a misunderstood integration | the two systems talking |
| Volume | 5% of checks, then 20% | performance | deciding on the spot who goes where |

The common price is **coexistence**: while the replacement lasts, the two systems have to agree on each person's balance. Someone who tops up in the old one and travels on the new one crosses the border. That is where most of the work lives, and it is what the word "gradual" does not tell you.

```svg alt="Four rows, one per axis. Place: squares lit one by one, city A, B, C, D. Public: students, then older people, then everyone. Function: top-ups, then checks. Volume: 5, 20, 50 and 100 per cent." legenda="The same 'gradual' along four axes. Yellow is the first step, the one that can still be undone with little harm. To choose the axis is to choose who takes that first step."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="10" y="28" font-size="16" fill="#6aaeff" font-weight="700">place</text><rect x="92" y="8" width="66" height="34" rx="6" fill="#facc15"/><rect x="166" y="8" width="66" height="34" rx="6" fill="#1b2f4a" stroke="#6aaeff"/><rect x="240" y="8" width="66" height="34" rx="6" fill="#1b2f4a" stroke="#6aaeff"/><rect x="314" y="8" width="76" height="34" rx="6" fill="#1b2f4a" stroke="#6aaeff"/><g font-size="15" text-anchor="middle"><text x="125" y="31" fill="#0f1419">A</text><text x="199" y="31" fill="#e6edf3">B</text><text x="273" y="31" fill="#e6edf3">C</text><text x="352" y="31" fill="#e6edf3">D</text></g><text x="10" y="92" font-size="16" fill="#34d399" font-weight="700">public</text><rect x="92" y="72" width="90" height="34" rx="6" fill="#facc15"/><rect x="190" y="72" width="104" height="34" rx="6" fill="#173a30" stroke="#34d399"/><rect x="302" y="72" width="88" height="34" rx="6" fill="#173a30" stroke="#34d399"/><g font-size="15" text-anchor="middle"><text x="137" y="95" fill="#0f1419">students</text><text x="242" y="95" fill="#e6edf3">older people</text><text x="346" y="95" fill="#e6edf3">everyone</text></g><text x="10" y="156" font-size="16" fill="#c084fc" font-weight="700">function</text><rect x="92" y="136" width="145" height="34" rx="6" fill="#facc15"/><rect x="245" y="136" width="145" height="34" rx="6" fill="#241a33" stroke="#c084fc"/><g font-size="15" text-anchor="middle"><text x="164" y="159" fill="#0f1419">top-ups</text><text x="317" y="159" fill="#e6edf3">checks</text></g><text x="10" y="220" font-size="16" fill="#f472b6" font-weight="700">volume</text><rect x="92" y="200" width="66" height="34" rx="6" fill="#facc15"/><rect x="166" y="200" width="66" height="34" rx="6" fill="#3a1f30" stroke="#f472b6"/><rect x="240" y="200" width="66" height="34" rx="6" fill="#3a1f30" stroke="#f472b6"/><rect x="314" y="200" width="76" height="34" rx="6" fill="#3a1f30" stroke="#f472b6"/><g font-size="15" text-anchor="middle"><text x="125" y="223" fill="#0f1419">5%</text><text x="199" y="223" fill="#e6edf3">20%</text><text x="273" y="223" fill="#e6edf3">50%</text><text x="352" y="223" fill="#e6edf3">100%</text></g></svg>
```

The idea has a history in Brazil. A 2005 dissertation from the Federal University of São Carlos, done with a software company, already proposed modernising old applications little by little, because replacing everything is expensive and the company needs to make use of what it has invested [@fontanette2005]. The argument there is money. In ticketing, it is people on the pavement. The word is the same, and the reason chooses the axis.

## Public and money: the short words that exclude most
"**Everyone**" is the vaguest word in a brief, because it seems to have no range. "An app for all passengers" leaves out those without a mobile, those without data at the end of the month, those who do not read well, those who lent their card to a daughter. The question that offers a point: "if ten in every hundred cannot use it, what do those ten do?". The answer tends to create a part that was not in the design: a counter, a card with no name on it, a phone line.

"**Partners**" and "**users**" hide a number of kinds, not of people. Three partner companies with systems of their own cost more design than thirty thousand identical passengers.

"**Low cost**" asks for three questions in one. The cost of what: of building or of keeping? Compared with what: with today, with the competitor, with the fine? And paid by whom? A solution that is cheap for the company may pass the expense to the passenger, who now needs a better phone. When you hear "lean", look at who was left with the work that disappeared.

"**Efficient**" is the most slippery, because everybody agrees with it. Swap it for a ratio with two units: pounds per check, minutes per enquiry, people on call per city. If nobody can name the unit underneath, the word is decoration.

## Severity: ask about the consequence, not the degree
"Is it critical?" has only one possible answer for those who depend on the system. The United States government's standard for classifying systems gets around that. It does not ask how much the system matters. It asks what happens if the information leaks, is altered or becomes unavailable, in three levels. The high level describes severe or catastrophic harm, such as failing to perform a primary function, major loss of money or danger to life [@fips199, p. 3].

Two gains come from asking this way. **The consequence splits.** At Linha Sol, being down costs revenue. Charging twice costs trust. Leaking a person's journeys may cost them their safety. Three consequences, three demands, and the word "critical" was hiding all three. **And the consequence has an owner.** Whoever answers "the gate opens and we charge later" is someone from operations, not from the board.

When "critical" comes, swap it for three short questions: *what if it stops? what if it is wrong? what if it leaks?* The one with the worst answer chooses the ruler.

## When two clues pull against each other
"Critical", "at low cost" and "within six months" fit in the same sentence, and the design does not serve all three with the same strength. Whoever wrote it may not have noticed. Your job is to show the clash with a number on each side, and not with an adjective.

An invented example, with Linha Sol. For the 99.9% target, one installation with a rehearsed way back costs £60,000 a month. For 99.99%, it takes two installations in different cities and people on call: £210,000. The difference, £150,000 a month, avoids 108,000 failures. That comes to **£1.39 per failure avoided**.

Now the word "critical" has something to be compared with. If a failure makes the gate open and the £5 fare is charged later in nine cases out of ten, each failure costs some 50 pence. Paying £1.39 to avoid 50 pence does not stand up. If a failure leaves someone on the pavement at five in the morning, the sum in money is not the one that decides, and £1.39 looks small.

Three sentences settle it in the room: "these two words are fighting"; "this is the price of keeping the first"; "who chooses?". Choosing alone, in silence, is the only bad way out.

## Who has already translated "must not run out" into a number
The Brazilian power sector has lived for decades with Nádia's question. How much lack of electricity is acceptable? The regulator's answer uses **two rulers at once**. One counts how many hours, on average, each consumer unit was without power. The other counts how many times [@aneel2026]. The Portuguese acronyms are DEC and FEC, and in 2024 the national average was 10.24 hours and 4.89 interruptions per consumer [@aneel2025].

Why two? Because ten hours at a stretch and ten hours in a hundred cuts of six minutes are different problems. One spoils the food in the fridge; the other burns out the fridge's motor and everyone's patience. A single ruler would let the company choose which of the two pains to hide.

There is a second precaution. A national average does not pay for a neighbourhood's loss. So there are also **individual** limits on duration and frequency: anyone who goes over them gets an automatic discount on the bill, with no need to ask. In 2024 there were 27.3 million such compensations, worth 1.122 billion reais in total [@aneel2025].

Bring the three ideas to the gate:

1. **Duration and frequency, both.** Seven minutes stopped once, or one refusal in every thousand all month?
2. **Collective and individual.** The 99.9% target can be met with every failure falling on the same route, in the same neighbourhood. Ask about the worst point.
3. **Automatic consequence.** If the target is missed, what happens without anyone complaining? A translation of "critical" that does not provide for this is a wish.

## The full sentence, out loud
Join the four parts of the definition and the origin, and the translation fits in ten seconds:

"*Millions*: I assume 4 a day, about 300 a second at the peak. **Between 1 and 10 million, I do the same.** Above a hundred, stop me."

"*Critical*: I take it to mean the bus does not stop because of us. One failure in a thousand, counted over the month. **If a failure leaves someone on the pavement, I tighten it ten times.**"

"*24 months*: I assume a contract ending. Four waves and four months of slack. **If the date is a wish, I use the first wave to negotiate the rest.**"

The part in bold is the fold. It is what invites the other person to correct what matters, and to let go of what does not. Without the fold, every assumption seems to call for debate, and the conversation gets lost in the four million.

# quebre
## Gradual, in Rio de Janeiro, came down to two Saturdays
The city of Rio changed its transport ticket. The annual report of its transport department tells what the brief for a replacement like that would not.

There are about 2.7 million journeys per working day [@smtr2026, p. 66]. The word is "millions", and the sum gives 31 a second on average. With Nádia's peak of six times, which is our assumption, it would be under 200. Volume, once again, is not the monster.

The replacement was gradual along the axis of the **public**. From 5 July 2025, only the new ticket was valid for people entitled to free travel. On 2 August, for everyone [@smtr2026, p. 65]. The same report says elsewhere that the system had been fully active since the middle of 2024 [@smtr2026, p. 45]. The two statements can live together if read like this: for about a year, the new one worked and the old one was still accepted. That reading is ours, because the report does not explain.

There are three lessons in translation here.

**The last step is hardly ever gradual.** Coexisting for a year is gradual. Ceasing to accept the old card has a date. Anyone who hears "gradual" and designs only the coexistence forgets the day of the cut.

**The axis chooses who goes first.** Starting with free travel is starting with a smaller group, about 700,000 registrations out of more than four million [@smtr2026, p. 66]. It is also starting with older people, students and others who may have fewer alternatives if something fails. The report records staff on hand at boarding points and in communities, in August [@smtr2026, p. 48]. It was written by those who carried out the change, and says little about queues and complaints. You cannot conclude from it whether it was done well or badly.

**Coexisting is tiring too.** In Porto Alegre, an interview study on the introduction of electronic ticketing reports that passengers resisted while tokens and card worked side by side, and adapted once the tokens were gone [@lubeck2012, p. 42]. The people interviewed were from the companies and the consortium, not passengers. Even so, it gives pause to anyone who thinks that a longer coexistence is always kinder.

## Translating everything is another way of not choosing
Bruno read this lesson halfway through and got carried away. From the Linha Sol brief he drew eleven requirements: scalable, resilient, secure, auditable, extensible, observable, portable, accessible, testable, configurable and economical. For each, a number.

Richards and Ford describe this mistake as attempting a generic architecture, one that serves every characteristic. Each one complicates the whole, and their suggestion is to keep the list short, asking those who know the business for the three most important, in no order [@richardsford2020, p. 65-66].

The test fits on one line: **for each requirement you drew from a word, what would be different in the design without it?** If the answer is "nothing", it was already there, as common care. Say so, "I treat security as hygiene, with no special part", and move on. Eleven numbers gave Bruno eleven things to defend and no priority.

## Three weak translations, and how to mend each
The mistake is rarely in the sum. It is in the form. Compare what is heard in interviews with a version that invites correction.

| What was said | What is missing | A better version |
|---|---|---|
| "Millions, so it needs to scale." | ruler and range | "I assume about 300 a second. Up to ten times that, I do the same." |
| "As it is critical, I put it in two regions." | consequence | "If it goes down, does the gate open? Then one region with a quick way back will do to start." |
| "24 months is fine, with room to spare." | origin of the date and the sum for the slack | "Four waves of five months. If the first takes eight, I come back here to cut scope." |

The three weak versions have something in common: **nobody can disagree with them using a fact**. Otto can only agree or pull a face. Those on the right bring a point he can push, and the conversation moves. It is also what a panel can assess. A sentence that cannot be wrong does not show what you know.

## Asking for the number can break an agreement
You ask, in front of everyone, "critical means how many failures?". Raul goes quiet, Zeni looks at the floor. What happened?

In 1984 Eric Eisenberg defended an idea that bothers people who design: in organisations, clarity is not always what people seek, nor what works best. Ambiguity can be **strategic**. It lets people with different goals walk together, and makes change smoother. The same abstract recalls that it also preserves positions of privilege [@eisenberg1984].

"Critical" may have entered the brief because it was the only word the board and operations signed together. Demanding the number in public forces someone to lose. Three precautions, suggested by this lesson:

- **Offer the number as your own.** "I will work with one in a thousand, and change it whenever you like" does not force anyone to commit on the spot.
- **Ask about the consequence, not the degree.** "What happens at the gate?" is a fact, and a fact takes no sides.
- **Take the disagreement to whoever decides**, with both readings and the cost of each. One sheet, no audience.

The limit is ethical. When the vague word hides a risk to people who are not in the room, such as a passenger who may be charged twice, the peace of the meeting is not worth more than they are. Then the number has to appear, even if it hurts.

## The number you invented starts a life of its own
Nádia said "I assume 4 million". Two weeks later the number is in a presentation, without the "I assume". In a month, someone signs a contract with it. The vague word had an advantage the number loses: nobody mistook it for a measurement.

The path by which an assumption becomes a fact is in [aula:tresmarcas]. For clues, the prevention is to write the fold next to the number, always: "4 million, holds from 1 to 10". A range resists copying better than a value, because whoever copies it has to choose what to cut.

## The program has its dictionary too
Two tools promise to do this lesson for you, and both have measured limits.

The first marks suspicious words in a text. Henning Femmer and colleagues built one and tested it in three companies and a university. On average, 59% of what it pointed out really was a problem, and it found 82% of those that existed, with much variation between cases [@femmer2017, p. 1 of the open version]. It is good for not forgetting. It is no good for deciding: it sees the word and not the scene.

The second is asking a language model to turn the word into a number. A 2026 paper put eleven expressions of uncertainty to nineteen models. They respected the order of the words and came close to human averages, with an upward pull on negative expressions such as "unlikely". The one that varied most between models was "possible", the same one that divides people [@petridis2026, p. 1].

Read the result with care. The model gives back the **average** reading of many people, and you need Otto's. Ask it for different and plausible readings of "critical" for a ticketing system, with what each would change. That widens your list. The number comes from the person who will hold you to the result.

## The missing clue speaks too
A brief for a public service that does not mention people without a mobile. One for replacing a system that does not name the current team. One in health that does not speak of privacy. The silence may be an oversight, may be a delicate subject, or may be that the writer thought it went without saying.

You cannot tell which, and so the silence counts as a question, and never as proof. "I noticed that the text does not mention the team that looks after the old system. Is that because it is staying?" is a good sentence. "You forgot the team" is a bad one, and may be wrong.

Use it in moderation: choose **one** silence. A list of ten absences sounds like marking an exam.

## The nines have a price, and someone pays it
Translating "critical" upwards is tempting, because it looks like diligence. Here is what each nine allows, over 30 days, if the failure is a total stop.

| Target | Down per month | Failures in 120 million checks |
|---|---|---|
| 99% | 7.2 hours | 1.2 million |
| 99.9% | 43.2 minutes | 120,000 |
| 99.99% | 4.32 minutes | 12,000 |
| 99.999% | 25.9 seconds | 1200 |

The times are from Google's table [@google2017]; the failures, from the Linha Sol sum. On the third row, nobody fixes anything by hand: four minutes are not enough for a person to wake up, understand and act. From there on, everything has to be automatic, rehearsed and watched. It is another team and another budget.

Ask too where the rest of the experience comes from. If the bus is late on one journey in ten, the passenger does not notice the difference between one gate failure in a thousand and one in ten thousand. The money for that last nine might serve better elsewhere. The comparison is the lesson's, and the figure for lateness is invented.

## When to leave the word in peace
- **It changes nothing.** "Modern" and "robust", nearly always. Note it and move on.
- **Context has already answered.** People who work there know what "the peak on the 5th" is.
- **It is early.** In the first conversation of a long project, a vague word keeps room for what is still to be found out. Mark the date by which it has to become a number.
- **The number belongs to someone else.** How much risk the city accepts is a decision for whoever answers for it. Bring the options and the cost, not the answer.

# agora
::: exercicio Warm-up: vague, ambiguous or both
Classify each and write the right question for it: (a) "a **quick** report"; (b) "tell the **customer**", in a company that sells to shops; (c) "**few** users"; (d) "keep the **history**".
:::
::: solucao
(a) Both. Ambiguous between being ready fast and being short to read; ask which. Then vague: "would ten seconds be quick?".

(b) Ambiguous: the shop, or whoever buys in the shop? Offering a number here does not help.

(c) Vague. Offer a point: "closer to 20 or to 2000?".

(d) Ambiguous before vague: the history of what changed, of who changed it or of whole versions? Then comes "for how long?", which is vague and tends to have a rule behind it.
:::

::: exercicio The keyword that misleads
For each sentence, say what the keyword hunt would conclude and what the scene calls for: (a) "The site gets **millions** of visits on the day exam results come out." (b) "It is a **small** system, three screens, that releases controlled medicines." (c) "We need **real-time** data for the board, which meets on Mondays."
:::
::: solucao
(a) Hasty conclusion: many machines all year round. The scene: one day, one page that is the same for almost everyone. A ready-made copy of the page, served from near the reader, solves nearly everything. What is tight is the hour of the announcement.

(b) Hasty conclusion: a small project, little care. The scene: a mistake hurts someone. Three screens and a demand for records, double checking and restricted access.

(c) Hasty conclusion: a continuous stream. The scene: data closed on Sunday night, checked, the same for everyone in the room. "Real time" there means "not out of date".
:::

::: exercicio Seven minutes
An enrolment service receives 600,000 requests a month. The target is 99.5% of requests correct in the month. On the first day, at eight, 50 arrive every second. (a) How many failures fit in the month? (b) How long is a total stop at eight on the first day before it uses them up? (c) How much would the reading by time say? (d) What would you tell the school?
:::
::: solucao
(a) $600{,}000 \times 0.005 = 3000$.

(b) $3000 / 50 = 60$ seconds.

(c) 0.5% of 30 days is 3.6 hours. The difference is 216 times, because the first day's traffic is 216 times the average: 600,000 in 2,592,000 seconds is 0.23 a second.

(d) "The 99.5% target looks generous, and at opening time it lasts one minute. Either we spread the opening by class, or we treat the first hour as an event, with people watching, or we agree that a request that fails goes into a queue and nobody loses a place because of it." The third way out changes what "failure" means, and tends to be the cheapest.
:::

::: exercicio Where the fold is
Two ways of keeping receipts: (A) in the database that already exists, for £2000 a month plus 50 pence per gigabyte; (B) in a place of their own for files, for £5000 a month plus 10 pence per gigabyte. The brief says "large volume". (a) Find the fold. (b) Someone says "a few terabytes, I think". Do you need to ask more? (c) And if they said "a few gigabytes a day, kept for years"? The prices are invented.
:::
::: solucao
(a) $2000 + 0.5\,x = 5000 + 0.1\,x$, so $x = 3000 / 0.4 = 7500$ gigabytes.

(b) You do. "A few terabytes" goes, say, from 2 to 9, and 7.5 is inside.

(c) From 3 to 8 gigabytes a day, for five years, is from 5.5 to 14.6 terabytes. The range still contains the fold, but now you can see what to ask: for how many years. With two years, at most 5.8, and A wins. With ten, at least 11, and B wins. The word that decides was not "large"; it was "years".
:::

::: exercicio When the worst reading misleads
Give an example in which a design works under the largest and the smallest reading of a word, and fails under a reading in between. Which hypothesis of the theorem does it break?
:::
::: solucao
A meal delivery service for "groups". The design: up to 5 people, a motorbike; above 40, a van. It works for 3 and for 60. For 18, the motorbike cannot carry it and the van goes out empty and too expensive for the contract.

It breaks the hypothesis that working for a larger reading implies working for the smaller ones. That fails whenever the solution comes in steps, with a minimum size to be worth it. In software, it happens with parts that only pay off above a certain volume. In such cases, test the ends and at least one value on each step.
:::

::: exercicio Two rulers for the same word
At Linha Sol, the board wants to measure "critical" by minutes of downtime; operations, by people stuck at the door. Write an event in which the first ruler gives a top mark and the second a terrible one, and another the other way round. Which would you propose?
:::
::: solucao
**Board happy, operations furious:** the system is up all month, and at seven in the morning each check takes four seconds instead of half a second. Zero minutes down, a queue on the pavement.

**The other way round:** the system goes down for three hours in the middle of the night. Many minutes, almost nobody at the door.

I would propose a measure both can recognise: the fraction of checks that end correctly within one second, counted over the month, with a separate look at the window from six to nine. It catches slowness, which the first ruler does not see, and weighs each hour by the number of people. And I would keep the minutes of downtime in a corner of the dashboard, because the board answers for them to somebody.
:::

::: exercicio Qualifying level: the brief with five strong words
The fictional Rota Azul runs ferries between three islands and the mainland. Brief: "After the **crisis** of confidence, we want a **robust** and **inclusive** booking platform for **thousands** of passengers, delivered in an **agile** way."

You ask and are told:

- 5200 passengers a day on average over the year; 14,000 on the twelve festival days;
- each ferry carries 300 people, and one island has no other link to the mainland;
- the crisis: in January the company sold 1100 more seats than it had, in two days. Residents missed medical appointments;
- 38% of the residents of the isolated island buy at the counter, in cash;
- the director says "agile means live before December"; the head of operations says "agile means being able to go back to paper if it goes wrong";
- today it is July.

On one page: (a) translate the five words, with ruler, range, fold and question where there is one; (b) say which of them decides the design; (c) propose the first delivery and what stays out; (d) say how you would handle the two readings of "agile".
:::
::: solucao
**One defensible solution, with the criteria at the end.**

*(a)* **Thousands:** 14,000 a day at the year's peak. Even if half book within an hour, that is about two requests a second. The fold, in volume, is very far away; the word can stay vague. **Crisis:** the ruler is seats sold that do not exist. There were 1100 in two days. The translation is "never sell a seat twice", with zero as a target for a **rule**, not for availability. **Robust:** I split it into three. If it stops, the counter has to go on selling without duplicating. If it is wrong, someone is stuck on the island. If it leaks, it is names and journeys. The worst answer is the second. **Inclusive:** 38% at the counter, in cash. The ruler is the fraction of residents who get a seat without a mobile, and the fold shows up at once: an app-only platform shuts out more than a third of the island that has no alternative. **Agile:** two readings, dealt with in *(d)*.

*(b)* "Crisis". It demands a single count of seats, used by the counter, the phone and the internet. The rest is arranged around that. "Inclusive" comes close behind, because it stops you solving the count by closing the counter.

*(c)* First delivery, by the end of September: the single count, with the **counter** using the new system, on the isolated island, plus a quota of seats reserved for residents. If the link goes down, the counter sells a fixed share of the seats, already set aside, which prevents double selling even with no communication. Internet sales come in October. Out until after the festivals: a loyalty scheme, choice of seat and variable pricing.

*(d)* The readings do not fight: the director is talking about a **date**, and operations about a **way back**. I would write both into the same commitment, "live before December, and with a return to paper rehearsed in October". The counter's separate quota is already the return to paper. If only one would fit, I would keep the way back, because the crisis was people stuck on the island, and I would take that choice to the director in writing.

What would change my mind: if the 1100 seats came from a deal with agencies, and not from a counting failure, the new system repeats the crisis more elegantly. I would ask for the two days in January, sale by sale, before starting.

**Marking criteria.** More credit to those who (1) dismiss volume with a sum; (2) translate crisis by what happened, and not as "transparency"; (3) use the 38% as a limit on the design; (4) separate a rule target, zero duplicates, from an availability target; (5) reconcile the two readings of agile or choose one and say why; (6) doubt the cause of the crisis. Starting with another island is defensible, if the answer weighs risk and learning. Those who translate all five words with the same care and do not say which one rules lose marks.
:::

## A small piece of research that fits in a term
**Question.** In interview briefs, what fraction of the vague words changes the design?

**Basis.** In car requirements, about 12% of weak words were problematic [@krisch2015]. We did not find the same count for short briefs, read by people who do not know the company. That does not prove it does not exist.

**Method.** Gather thirty public or practice briefs, licensed for use. Two people mark the vague words, separately, with a written definition. Three architects receive, for each word, a low reading and a high one, drawn from a range agreed beforehand, and say whether the design would change and in what.

**Measure.** The fraction of words for which at least two of the three would change the design. Report also the agreement between the three, because it may be low, and that would already be a result.

**Analysis.** A proportion with a confidence interval, by family of word. Each brief brings several words, which are not independent; group by brief.

**Threats.** Practice briefs are written to contain clues, and the fraction should come out higher than in real life. The range agreed beforehand carries the opinion of whoever agreed it. And "the design would change" depends on the repertoire of whoever answers.

# lembrar
## What is firm and what is practice
**Proven, with the hypotheses stated:** when demanding more only makes a design more capable, working under the largest acceptable reading is the same as working under all of them. The same 99.9% target allows stops of different lengths depending on the traffic at that hour, and the ratio between them is the peak itself.

**Measured, with limits:** following keywords leads to errors in multi-step problems [@powell2022, p. 2], and those who get it right first build the situation [@hegarty1995]. People give different, and stable, numbers to the same word [@wallsten1986; @poeta2012, p. 84]. Most weak words in requirements cause no problem, at one car maker [@krisch2015].

**Teaching practice:** the four parts of a translation, the catalogue by family, the three questions on severity, the four axes of gradual.

::: debate Make everything exact, or live with the word?
**Make it exact.** A requirement without a measure is hard to test, and in the specifications studied the measure was nearly always missing [@eckhardt2016, p. 7 of the open version]. Accounting students, faced with words that are worth money, asked for numbers [@poeta2012, p. 89].

**Live with it.** Only one weak word in eight caused trouble where someone counted [@krisch2015], and ambiguity may be what keeps an agreement standing [@eisenberg1984].

The two sides measure different things. The first looks to whoever will test, at the end. The second, to those who need to walk together, at the start. Our position: the word may come into the conversation vague, and may not leave the contract vague. In between, the fold says which to convert first.
:::

::: debate The range or the number?
Giving a range is more honest. Giving a number is clearer, and people put more trust in expressions that look exact [@zhang2011]. In an interview, someone who says "between 1 and 10 million" may sound unsure next to someone who says "4.2".

The way out we propose is to say the number and the fold: "4 million; from 1 to 10, I do the same". The number gives something to disagree with. The fold shows that you know what would happen if they disagreed. We know of no test comparing the two forms in front of a panel.
:::

## Open problems
::: aberto Who sets the fold
This lesson's program receives the folds ready-made, and in life they are the hard part. *Question:* do experienced architects agree on the value at which a design stops working? *How to investigate:* give the same design to twenty people and ask, for volume, failure and deadline, for the value at which they would change solution. Measure the spread. *Threat to validity:* each one imagines a different context; it has to be fixed in writing. *What would change the conclusion:* if the folds vary by factors of ten, asking for precision in the word is diligence in the wrong place.
:::

::: aberto How long to coexist
The Porto Alegre case suggests that coexistence between old and new may feed resistance [@lubeck2012, p. 42], and technical caution asks for more coexistence. *Question:* is there a length that balances the two? *How to investigate:* compare cities that changed their ticket with different periods of coexistence, using complaints per thousand journeys and failures per week. *Threat:* those who choose to coexist for longer tend to be those who had more problems, and the comparison confuses cause and effect. *What would change the conclusion:* if complaints grow with the length of coexistence even where nothing failed, the reason would be the waiting itself.
:::

## For Monday morning
1. Choose a strong word from your last project, "critical", "urgent" or "strategic", and ask three people for the number it has for each of them. Bring the three answers to the same table.
2. Take an availability target you already use and work out how many minutes it gives at the worst hour.
3. When you state an assumption, add the fold: "holds from this to that".
4. Next time you hear "gradual", ask along which axis and who goes first.
5. Count the vague words in a document and mark those that would change something. See whether it comes close to one in eight.

## What to take to a panel
Look first at the scene, then at the word, then at the number. Translate the two or three words that move the design and say why you left the others. Give the number, the range in which nothing changes and the point at which you would start again. Swap "is it critical?" for "what if it stops, is wrong, or leaks?". Count failures by person, and not only by minute. And when the person leading changes a clue, change the design in front of them: that is why they changed it.
