# ideia
## Four different changes share one name
"The number changed" is a short sentence for four events. Each one calls for different work, and anyone who mixes them up either apologises without having been wrong, or passes off a mistake as news.

::: definicao Four changes, in this lesson
**Correction:** the value was already wrong on the day it was written, and that could have been known. **Update:** the value was right and the world changed afterwards. **Revision:** the value was the best estimate available and better data arrived. **Withdrawal:** the value does not hold up and nothing takes its place.
:::

The names are the lesson's own; the borders have owners. The international committee of medical journal editors, the ICMJE, asks for a correction when there are errors of fact that should have been noticed at the time of publication. What changes because science has moved on, or because there is debate, is not an error, and belongs in letters or new articles [@icmje]. A retraction, in the vocabulary of NISO, the United States body for information standards, warns that the conclusions cannot be relied on. It covers fraud and honest mistakes alike [@niso2024, p. 2-3].

| Question | Correction | Update | Revision | Withdrawal |
|---|---|---|---|---|
| Was the old value right on that day? | No | Yes | It was the best possible | No |
| Who needs to review their process? | Whoever wrote it | Nobody, perhaps the rereading interval | Whoever uses it without saying it is an estimate | Whoever wrote it and whoever accepted it |
| Do past decisions stand? | Only after being redone | Yes, up to the date of the change | Yes, with the stated margin | No, if they depended on the value |
| An honest sentence | "I made a mistake" | "It changed in May" | "More data came in" | "Stop using this" |

And Iracema's case? Her sheet says the price is **now** 26. It does not say since when. If the list changed yesterday, it was an update. If the price was already 26 on the day of the proposal and she copied it from an old page, it was a correction, and the next question is how many other prices came from the same page. She can only find out by looking at the effective date the supplier publishes. Without it, the honest entry is "I do not know since when".

## Two dates, and almost everyone keeps one
Iracema's sheet says 26 December 2026. That is the day she **found out**. The day the price **took effect** is another piece of information. The two answer different questions:

- *What was right in November?* You need the date it took effect.
- *What did we know in November?* You need the date it was read.

An auditor asks the second. A customer disputing a bill asks the first. People who work with databases know the pair as valid time and recorded time, and [aula:saldoreal] shows what happens to a balance when only one of them exists. On a sheet of paper, the solution costs one column.

```svg alt="Timeline with three marks: the November reading with value 20, the price change on an unknown day and the rereading on 26 December with value 26; the stretch between the change and the rereading is dashed" legenda="Read from left to right. The red stretch is the time when the proposal was wrong and nobody knew. Without the date it took effect, its length cannot be measured."
<svg viewBox="0 0 400 194" font-family="system-ui"><rect width="400" height="194" fill="#0f1419"/><path d="M24 104H190" stroke="#34d399" stroke-width="6"/><path d="M190 104H300" stroke="#fb8b8b" stroke-width="6" stroke-dasharray="9 5"/><path d="M300 104H376" stroke="#6aaeff" stroke-width="6"/><circle cx="52" cy="104" r="10" fill="#0f1419" stroke="#34d399" stroke-width="4"/><circle cx="190" cy="104" r="10" fill="#0f1419" stroke="#fb8b8b" stroke-width="4"/><circle cx="300" cy="104" r="10" fill="#0f1419" stroke="#6aaeff" stroke-width="4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M24 104H376"/></circle><text x="24" y="60" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">read in November</text><text x="24" y="80" font-size="15" text-anchor="start" fill="#e6edf3">value: 20</text><text x="190" y="28" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">the price changes</text><text x="190" y="47" font-size="15" text-anchor="middle" fill="#fb8b8b">day unknown</text><path d="M190 53V92" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 4"/><text x="386" y="60" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">reread on 26 Dec</text><text x="386" y="80" font-size="15" text-anchor="end" fill="#e6edf3">value: 26</text><path d="M190 124V136H300V124" fill="none" stroke="#fb8b8b" stroke-width="2"/><text x="245" y="158" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">wrong, unaware</text><text x="245" y="178" font-size="15" text-anchor="middle" fill="#a9b7c6">how long? the sheet does not say</text></svg>
```

## Changing your mind has a theory, and it explains why you keep the parts
Since the 1980s there has been a branch of logic devoted to one question: how does a rational person change what they believe when a fact arrives that does not fit the rest? The landmark is the 1985 paper by Carlos Alchourrón, Peter Gärdenfors and David Makinson, known by the initials AGM. They studied two operations: removing a statement from a theory, and adding a new one without leaving a contradiction. To remove, they start from the largest sets of beliefs that no longer **imply** the thing to be removed [@agm1985].

There is strong Brazilian research on the subject. At the University of São Paulo, Márcio Ribeiro showed that the AGM model does not work for several logics used in ontologies, the formal vocabularies of the web, and proposed how to adapt it [@ribeiro2010]. Paulo de Tarso Guerra Oliveira took the same theory into the verification of programs, and sums up one of its principles like this: when new information arrives, the agent should not give up beliefs needlessly [@oliveira2016].

What does this have to do with a proposal for 40 TB? Take a case where the news arrives at the far end. Iracema believes three things: the price is 20, the volume is 40, and the bill is price times volume. Then an invoice for £1,040 turns up, with no breakdown. One of the beliefs has to go. Which?

::: demonstracao One piece of news admits more than one minimal correction
Let the beliefs be $p = 20$, $v = 40$ and the rule $c = p \cdot v$. Together they imply $c = 800$. The fact $c = 1{,}040$ arrives.

The three beliefs and the fact cannot all hold, because $800 \neq 1{,}040$. Remove one belief at a time and see whether the rest is coherent:

1. Without the price, $v = 40$ remains, and the rule gives $p = 1{,}040/40 = 26$. Coherent.
2. Without the volume, $p = 20$ remains, and the rule gives $v = 1{,}040/20 = 52$. Coherent.
3. Without the rule, $p = 20$ and $v = 40$ remain, and the bill gains another component, for instance a fee of 240. Coherent.

Each way out gives up a single belief, so none of them is larger than the others. Coherence, on its own, does not choose. Outside data is needed: reopen the price list, measure the volume or read the contract. $\blacksquare$
:::

The proof is the lesson's own and uses three sentences, far from the generality of the original work. It justifies a practical rule: **anyone who keeps only the total does not know what to correct**. With the price, the volume and the rule on record, each with its source, the new fact points to where to look. That is why the first line of the proposal gives the two inputs, and not only the 800.

## Those who publish estimates learned to number the versions
Statistical offices live with this. A quarter's GDP comes out early, on incomplete data, and changes several times. Dean Croushore and Tom Stark, of the Federal Reserve Bank of Philadelphia, built a collection of the American figures **as they stood** in the middle of each quarter since November 1965. They called each snapshot a *vintage*, as with wine [@croushore2000, p. 4].

Their example is startling. American business investment in the first half of the 1990s grew 5.7% a year according to the 1995 vintage. According to the 1999 vintage, the same half-decade grew 2.7% [@croushore2000, p. 9]. Nobody had lied. Much of the difference came from another way of calculating prices. A thesis written in 1996 and another written in 2000 would disagree about a past that was already over, both with the official figure in hand.

Jon Faust, John Rogers and Jonathan Wright separate two reasons for a revision. With **news**, the first figure already used everything that was known, and the change came from new information. With **noise**, the first figure had a measurement error, and part of the correction was predictable [@faust2000, p. 2-3]. They tested the seven G7 countries. In the United States, the revisions were almost unpredictable. In Italy, Japan and the United Kingdom, about half the variation in the revisions could be predicted on the day of the first announcement [@faust2000].

Take the question to your own work: *do my corrections nearly always go the same way?* If the deadline always slips and the cost always rises, the change has stopped being news. It is noise with a direction, and the estimate is born crooked. The lessons [aula:calibrar] and [aula:taxabase] deal with that adjustment.

## The book that is born with a column for mistakes
There is a Brazilian institution that solved nearly all of this on paper, and everyone born in the country depends on it: the *cartório*, the public registry office. The Public Records Act, Law 6,015 of 1973, orders each page of the book to be divided into three parts. The number goes on the left. The record goes in the centre. The part on the right is left **empty on purpose**, reserved for notes, endorsements and rectifications [@lei6015, art. 36].

```svg alt="Page of a registry book with three columns: number, record and margin; in the margin of record 412 a dated rectification corrects the year, and the original text is untouched" legenda="Record 412 was neither scraped off nor rewritten. The correction lives beside it, with a date. The margin of 413 waits, empty. The name and dates are invented."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="14" y="14" width="372" height="196" rx="4" fill="#e9e2cf"/><path d="M78 14V210M262 14V210" stroke="#9a8f74" stroke-width="2.5"/><path d="M22 74H70M86 74H254M270 74H378" stroke="#cfc5aa" stroke-width="1.5"/><path d="M22 98H70M86 98H254M270 98H378" stroke="#cfc5aa" stroke-width="1.5"/><path d="M22 122H70M86 122H254M270 122H378" stroke="#cfc5aa" stroke-width="1.5"/><path d="M22 146H70M86 146H254M270 146H378" stroke="#cfc5aa" stroke-width="1.5"/><path d="M22 170H70M86 170H254M270 170H378" stroke="#cfc5aa" stroke-width="1.5"/><path d="M22 194H70M86 194H254M270 194H378" stroke="#cfc5aa" stroke-width="1.5"/><text x="46" y="38" font-size="15" text-anchor="middle" fill="#4a4030" font-weight="700">no.</text><text x="170" y="38" font-size="15" text-anchor="middle" fill="#4a4030" font-weight="700">record</text><text x="324" y="38" font-size="15" text-anchor="middle" fill="#7a1f1f" font-weight="700">margin</text><text x="46" y="68" font-size="15" text-anchor="middle" fill="#1d232b">412</text><text x="92" y="68" font-size="15" text-anchor="start" fill="#1d232b">Born on 3 May</text><text x="92" y="92" font-size="15" text-anchor="start" fill="#1d232b">1991, in Santos,</text><text x="92" y="116" font-size="15" text-anchor="start" fill="#1d232b">Ivete...</text><text x="272" y="92" font-size="15" text-anchor="start" fill="#7a1f1f">Rectified on</text><text x="272" y="116" font-size="15" text-anchor="start" fill="#7a1f1f">2 Aug 2019: the</text><text x="272" y="140" font-size="15" text-anchor="start" fill="#7a1f1f">year is 1990.</text><text x="46" y="164" font-size="15" text-anchor="middle" fill="#1d232b">413</text><text x="92" y="164" font-size="15" text-anchor="start" fill="#1d232b">Born on 9...</text><text x="200" y="236" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">the place for the error was already there</text></svg>
```

Stop for a moment at that design. Whoever made it did not suppose that people would seldom make mistakes. They supposed the mistake would come, and had its place ready before the first line.

Three other rules in the same Act complete the system:

- The correction is made **in the margin** of the record, with the necessary details, and the original stays legible [@lei6015, art. 109].
- A later amendment that does not follow the form set by law is treated as **non-existent**, with no legal effect [@lei6015, art. 41]. The silent change is more than bad manners. It does not count.
- An evident error, one that needs no investigation, is corrected by the registrar, without a judge [@lei6015, art. 110]. Everything else goes through a procedure.

The last rule is the one companies most often lack. It separates the cheap correction from the expensive one. When everything needs approval, nobody corrects the comma or the price. When nothing does, anyone can rewrite the past.

## What is left to the neighbouring lessons
- Knowing whether a source is any good, before using it, belongs to [aula:avaliarfonte]. Here the source has already been accepted, and it **changed**.
- Writing beside each number whether it is a source, your own sum or a hypothesis is [aula:tresmarcas]. Separating fact from opinion is [aula:evidencia].
- When two current numbers disagree, and neither has changed, the way through is [aula:conflitonumero].
- When the mistake has already left the building and other people have decided with it, see [aula:posmortemdado]. The studies of what happens to those who received it are there.

# imagine
## The label gets three things right and hides another three
The label at the bus stop is a good correction. It gives the new value, says since when and leaves the old one in sight. Whoever arrives knows what to do.

It hides, first, the people who **do not pass** the stop. The neighbour who photographed the timetable in March still has the photograph. A correction stuck on the source only reaches those who go back to the source.

It also hides **who stuck it there**. The label may be from the bus company or from a helpful, mistaken passenger. A correction is a claim like any other, and needs an author.

And it hides **the sums done with the old time**: the hour to wake up, the lift arranged, the appointment booked. The stop shows ten minutes. The real change is in each person's routine, and nobody but them knows how to redo it. Work is the same: you correct the price, and only those who used the price know what else has to change. That is why telling people is part of the correction.

# preveja
## We predict that the page is still the same
Hardly anyone goes back to a link they have already read. The hidden assumption is that it still shows what it showed.

Shawn Jones and colleagues tested this on a large scale. They started from scientific articles published between 1997 and 2012 that cited ordinary web pages: projects, blogs, manuals. In internet archives, they looked for a snapshot of each page near the date of the article and compared its text with the live page. Of 241,091 references with a reliable snapshot, only 57,026, or 23.65%, were still the same. The other 76.35% had changed. The sum does not even include 67,071 pages that no longer opened [@jones2016].

Two limits. A reliable snapshot existed for only about 30% of the references, and archived pages may differ from forgotten ones. And "changed" includes small edits that may not touch the passage cited. Even so, the order of magnitude contradicts intuition. An earlier study by the same group found the problem in one article in five, and in seven out of ten among those that cited web pages [@klein2014].

## We predict that we copied it correctly
The other assumption is that the error, if there is one, is in the source. Often it is in our reading of it.

The first pass cites a 2015 review: across 28 studies of medical articles, 25.4% of the quotations had some problem [@jergas2015]. We did with it what this lesson asks for and **reopened the source**. The same pair, Christopher Baethge and Hannah Jergas, published an update in 2025, with 46 studies and 32,074 quotations. The new figure is 16.9%, with an interval from 14.1% to 20.0%. Serious errors went from 11.9% to 8.0% [@baethge2025].

The temptation is to conclude that people have started quoting better. **That is not what happened.** The analysis over time showed no improvement: the slope is practically zero. What changed was the calculation. Several studies counted errors per work cited, and not per time it was cited. The authors estimated the missing denominator in 22 studies, and in those the rate was 12.7%. In the 24 without that estimate, it was 21.5% [@baethge2025].

So our own line in the log looks like this:

| Field | Content |
|---|---|
| Old value | 25.4% of quotations with a problem (2015, 28 studies) |
| New value | 16.9%, interval from 14.1 to 20.0 (2025, 46 studies) |
| Type | Revision: more studies and another denominator |
| Does not mean | That quoting has improved |
| Effect on the lesson | None on the advice: one in six is still a reason to reopen |
| When we knew | 30 December 2026 |

Notice the fourth line. Saying what the change does **not** mean keeps the next reader from telling the wrong story. Variation matters too: from one study to another, the expected rate runs from 5% to 46% [@baethge2025]. The value for your own field may be anywhere in that range.

## We predict that a small change has a small effect
Six pounds seems little. The size of a change, though, says nothing on its own. What matters is the distance to the point where the final sentence flips.

In Iracema's proposal, the conclusion "within the ceiling" flips when the price goes above $900/40 = 22.50$. The slack was 2.50, or 12.5%. A rise of 12% would have changed nothing. One of 13% would have brought the proposal down. The price rose by 30%.

## We predict that without the number the idea falls too
It sounds logical: if the basis goes, the belief goes. Craig Anderson, Mark Lepper and Lee Ross showed that this is not always so. They gave volunteers two short cases suggesting a link between liking risk and being a good firefighter. Half the people saw a positive link, and half a negative one. Then the researchers told them everything: the cases were made up. The belief survived the debunking. And what seemed to hold it up was the **explanation** people had built for the link themselves [@anderson1980].

Think of how a proposal is written. The 800 appears in the first line. Over the next ten pages, someone explains why keeping everything is cheap, modern and prudent. When the 800 falls, the ten pages are still there, well written, and go on persuading.

Two practical consequences, which are the lesson's own reading. Correct the explanation, and not only the number: mark the paragraphs that exist only because the bill was 800. And, before defending the old conclusion with a new argument, take an honest test: *if I had seen 26 from the start, would I have proposed this?*

## We predict that admitting it will cost us dearly
It usually costs less than people fear. In five experiments with 2,420 members of the public, the scientist who said "it looks like I was wrong" was judged more trustworthy than the one who refused or kept quiet [@evans2025]. These are written scenarios, and not Abel's office, where someone loses a budget. The lesson [aula:historiaserro] examines this research with care, including the cases where it does not hold.

# rodar
## How much the conclusion can take before it flips
Iracema redid the sum after finding the new price. There is a better way: work out **beforehand** how far each input can move without bringing down the final sentence. With that in hand, rereading becomes a comparison of two numbers.

The monthly bill is $c = p \cdot v + t$, with price $p$, volume $v$ and fixed fee $t$. The conclusion "within the ceiling" holds while $c \le 900$. Move one input at a time, with the others still:

| Input | Value in the proposal | The conclusion flips at | Slack |
|---|---|---|---|
| Price per TB | £20 | £22.50 | 12.5% |
| Volume | 40 TB | 45 TB | 12.5% |
| Fixed fee | £0 | £100 | £100 |

This is the line missing from almost every proposal: *valid while the price stays below 22.50 and the volume below 45*. On its own, it answers the interview question from the first pass, about the number being out of date.

The table has a hole in it. It assumes that only one thing changes. If price and volume rise together, by the same proportion $x$, the bill becomes $800(1+x)^2$, and the ceiling gives way at

$$ x = \sqrt{\frac{900}{800}} - 1 \approx 6.07\% $$

Each input could take 12.5% alone. The two together can take 6%. It is the warning from the first-pass exercise in the form of a formula: two corrections that each "fit" may not fit when added.

```svg alt="Graph with price on the horizontal axis and volume on the vertical; a curve separates the region where the bill fits within 900 from the region where it does not; the proposal at 800 is inside, the point at 1,040 is outside and the one at 884 is inside, right against the curve" legenda="Below the yellow curve, the bill fits. The blue point is the approved proposal. The red one is the new price with 40 TB. The green one is the option of keeping 34 TB, almost on the curve."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M96.4 33.8L101.6 39.1L106.7 44.2L111.9 49.1L117.0 53.9L122.2 58.6L127.3 63.1L132.5 67.5L137.7 71.8L142.8 75.9L148.0 80.0L153.1 83.9L158.3 87.8L163.4 91.5L168.6 95.2L173.8 98.8L178.9 102.2L184.1 105.6L189.2 108.9L194.4 112.1L199.5 115.3L204.7 118.4L209.8 121.4L215.0 124.3L220.2 127.2L225.3 130.0L230.5 132.7L235.6 135.4L240.8 138.1L245.9 140.6L251.1 143.2L256.2 145.6L261.4 148.0L266.6 150.4L271.7 152.7L276.9 155.0L282.0 157.2L287.2 159.4L292.3 161.6L297.5 163.7L302.7 165.7L307.8 167.7L313.0 169.7L318.1 171.7L323.3 173.6L328.4 175.5L333.6 177.3L338.8 179.1L343.9 180.9L349.1 182.6L354.2 184.3L359.4 186.0L364.5 187.7L369.7 189.3L374.8 190.9L380.0 192.5L380.0 230.0L50.0 230.0L50.0 30.0Z" fill="#12302a"/><path d="M96.4 33.8L101.6 39.1L106.7 44.2L111.9 49.1L117.0 53.9L122.2 58.6L127.3 63.1L132.5 67.5L137.7 71.8L142.8 75.9L148.0 80.0L153.1 83.9L158.3 87.8L163.4 91.5L168.6 95.2L173.8 98.8L178.9 102.2L184.1 105.6L189.2 108.9L194.4 112.1L199.5 115.3L204.7 118.4L209.8 121.4L215.0 124.3L220.2 127.2L225.3 130.0L230.5 132.7L235.6 135.4L240.8 138.1L245.9 140.6L251.1 143.2L256.2 145.6L261.4 148.0L266.6 150.4L271.7 152.7L276.9 155.0L282.0 157.2L287.2 159.4L292.3 161.6L297.5 163.7L302.7 165.7L307.8 167.7L313.0 169.7L318.1 171.7L323.3 173.6L328.4 175.5L333.6 177.3L338.8 179.1L343.9 180.9L349.1 182.6L354.2 184.3L359.4 186.0L364.5 187.7L369.7 189.3L374.8 190.9L380.0 192.5" fill="none" stroke="#facc15" stroke-width="3.5"/><path d="M50 24V230H384" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="70.625" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="173.75" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="276.875" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">25</text><text x="380.0" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="42" y="197.5" font-size="15" text-anchor="end" fill="#a9b7c6">30</text><text x="42" y="135.0" font-size="15" text-anchor="end" fill="#a9b7c6">40</text><text x="42" y="72.5" font-size="15" text-anchor="end" fill="#a9b7c6">50</text><text x="384" y="272" font-size="15" text-anchor="end" fill="#a9b7c6">price per TB, in pounds</text><text x="8" y="16" font-size="15" text-anchor="start" fill="#a9b7c6">volume, in TB</text><path d="M173.75 130.0H287.5" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><circle cx="173.8" cy="130.0" r="8" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><circle cx="297.5" cy="130.0" r="8" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><circle cx="297.5" cy="167.5" r="8" fill="#34d399" stroke="#0f1419" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M173.75 130.0H297.5V167.5"/></circle><text x="161.75" y="136.0" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">800</text><text x="310.5" y="132.0" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">1,040</text><text x="285.5" y="187.5" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">884</text><text x="112" y="212" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">within 900</text><text x="330" y="52" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">over 900</text></svg>
```

Keeping 34 TB costs £884. Notice in the drawing how close it is to the curve: the slack is £16 a month. With the price at 26, the ceiling only holds 34.6 TB. Whoever recommends that way out should say that the next rise, of 48 pence per TB, brings everything down again.

## How many conclusions flip when a source falls
The slack table works for one sum. What about a conclusion resting on several studies? A 2025 team measured this in medicine, with an enormous natural experiment: what happens when a clinical trial used as evidence is retracted.

Chang Xu and colleagues found 1,330 retracted trials and 847 reviews that had pooled them. They redid 3,902 syntheses without them. In 8.4%, the effect changed direction. In 16.0%, the statistical verdict changed, from significant to not significant or the reverse. In 15.7%, the size of the effect changed by more than half [@xu2025].

Read the other side as well: most of them stood. What separates one group from the other? The number of studies pooled. Between syntheses with 10 studies and with 20 or more, the odds ratio for changing direction was 2.63 [@xu2025]. A conclusion with many independent supports loses one and carries on. One with two or three falls with the first.

The same goes for a proposal. Iracema's has a single price, from a single supplier. There is no other support. It belongs to the fragile group, and that is why rereading on the eve was so valuable.

## The Brazilian figure that changes sign
The direction of a number is the part people remember best. Rafael Cusinato, André Minella and Sabino Pôrto Júnior, at Brazil's central bank, compared the first announcement of quarterly GDP with the final value, between 1996 and 2008. In 16% of quarters the sign was the wrong way round: announced growth turned into a fall, or the reverse. In 26%, the revision was larger than the growth itself [@cusinato2010, p. 14-15].

The same study offers some relief. An upward revision tends to be followed by a downward one in the next quarter. When you add up the year, part of the swing cancels out [@cusinato2010, p. 15]. The lesson for anyone presenting: **an aggregate number ages better than a detailed one**. If the decision allows you to use the annual figure, use it. [aula:metricadado] shows what the same revisions did to the measure used to set interest rates.

## Which source to reopen first
A serious proposal has ten or twenty sources, and there is not time for all of them. Intuition says to reread the oldest, or the one that changes most. Both are wrong, because neither looks at the conclusion.

For each source, gather four guesses: the chance $q$ that it has changed, the chance $r$ that the change flips the conclusion, the loss $L$ from going ahead with the wrong conclusion and the time $c$ that rereading takes. The expected gain from rereading is $qrL$. Sort by the ratio $qrL/c$, from largest to smallest, and reread in that order until time runs out.

::: demonstracao Why the ratio, and not the gain
Suppose sources can be partly reread, one page at a time, with a gain in proportion to the time. Take a plan that spends some time on source $B$ and leaves an unread stretch of source $A$, with $g_A/c_A > g_B/c_B$, where $g = qrL$. Move a small piece of time $\varepsilon$ from $B$ to $A$. The gain changes by

$$ \varepsilon\left(\frac{g_A}{c_A} - \frac{g_B}{c_B}\right) > 0 $$

The plan improved, so it was not the best one. In the best plan, then, nobody spends time on a source with a smaller ratio while a stretch remains of one with a larger ratio. $\blacksquare$
:::

Real sources are not reread by halves. With whole sources, sorting by the ratio is a good rule and can fail at the end of the list, when the time left does not fit the next one. The argument also assumes that the gains add up, which stops being true when two sources threaten the same conclusion.

The four guesses are rough, and the order usually survives that. Doubling the loss for every source moves none of them. What changes the order is the relation between them, and a team can talk about that: *the exchange rate changes every day, and has it ever changed our decision?*

## How often to reopen
"Always reopen" is impossible advice. Those who maintain reviews of medical evidence learned this the hard way. Cochrane began by updating whenever a new study appeared, moved to every two years and ended up deciding by need and priority. The group that wrote the guidance on updating says in so many words that keeping everything up to date all the time is neither possible nor sensible [@garner2016].

So, when? A small model can be built. Suppose that:

- each rereading costs $c$ (someone's time, in pounds);
- the source changes at random, on average $\lambda$ times a month;
- once it has changed, each month of not knowing costs $L$.

You reread every $T$ months. Which $T$ costs least?

::: teorema The rereading interval
If $\lambda T$ is small, the average monthly cost is approximately $\dfrac{c}{T} + \dfrac{\lambda L T}{2}$, and the best interval is
$$ T^{*} = \sqrt{\frac{2c}{\lambda L}} $$
:::

::: demonstracao First the time spent wrong, then the minimum
Call $S$ the moment of the first change after a rereading. With random changes at a constant rate, $\Pr[S > s] = e^{-\lambda s}$. Within an interval of length $T$, the time lived with an old value is $T - \min(S, T)$. The mean of $\min(S,T)$ is the area under $\Pr[S>s]$ from $0$ to $T$:

$$ \mathbb{E}[\min(S,T)] = \int_0^T e^{-\lambda s}\,ds = \frac{1 - e^{-\lambda T}}{\lambda} $$

The exact cost per month is then

$$ C(T) = \frac{c}{T} + \frac{L}{T}\left(T - \frac{1 - e^{-\lambda T}}{\lambda}\right) $$

For small $\lambda T$, $e^{-\lambda T} \approx 1 - \lambda T + \lambda^2T^2/2$, and the bracket is worth about $\lambda T^2/2$. That leaves $C(T) \approx c/T + \lambda L T/2$. Differentiating and setting to zero, $-c/T^2 + \lambda L/2 = 0$, which gives $T^{*}$. The second derivative, $2c/T^3$, is positive, so it is a minimum. $\blacksquare$
:::

The form is the same as the economic order quantity in purchasing, and the general problem of when to inspect something that fails silently is an old one in reliability engineering. Its use here is the lesson's own, with invented numbers. See how far off the approximation is:

```python rodar
import math


def cost(T, c, lam, L):
    right = (1 - math.exp(-lam * T)) / lam
    return (c + L * (T - right)) / T


def best(c, lam, L):
    grid = [t / 100 for t in range(5, 2400)]
    return min(grid, key=lambda T: cost(T, c, lam, L))


c = 15
for name, lam, L in [
    ("changes once a year, costly error", 1 / 12, 240),
    ("changes once a year, smaller error", 1 / 12, 140),
    ("changes once in 3 years", 1 / 36, 240),
    ("changes every 3 months", 1 / 3, 240),
]:
    T = best(c, lam, L)
    approx = math.sqrt(2 * c / (lam * L))
    print(f"{name}: exact {T:.1f}, formula {approx:.1f} months")
    print(
        f"  cost {cost(T, c, lam, L):.0f} a month; rereading once a year, {cost(12, c, lam, L):.0f}"
    )
```

What the model teaches is worth more than the numbers:

1. **The square root softens things.** If the source starts changing four times as often, the interval halves; it does not drop to a quarter.
2. **The interval depends on the damage, and not only on age.** The same price deserves a monthly rereading in a large contract and a yearly one in a leaflet. That is why a single team rule, "a price lasts three months", is a start and not an end.
3. **If you do not know $\lambda$, you do not know the interval.** Note how many times each source has changed since you began following it. After a year, you have an estimate of your own.

## You reopened it and found something new: is it worth redoing the work?
Reading again is cheap. Redoing a whole analysis is not. Paul Garner's group proposed, for medical reviews, three questions in order, with permission to stop at any of them [@garner2016]. They travel well to a technology proposal:

1. **Does the question still matter?** The group gives the example of a review on a rehydration solution the whole world has already adopted. The subject is still sound and no longer needs an answer. If the school network has given up on the videos, the new price is a curiosity.
2. **Is there new information that counts?** Data, methods or studies. A price list with a new design and the same prices does not count.
3. **Does it affect the result or the credibility?** Both are in. A famous figure that was left out may not change the conclusion and still make people doubt it.

The group recommends also publishing the decision **not** to update, with the reason. It sounds like bureaucracy. Think of someone who arrives in March, sees a proposal from November and cannot tell whether it was forgotten or checked. One line settles it: *reread on 26 December; nothing changed; next rereading in February.*

## Reopening at the moment of decision
The calendar has a better rival when the decision has a set date: reopen **on the eve of the commitment**. Then the question is different. It is worth spending $c$ now if the chance of the conclusion flipping, times the loss, is greater than $c$.

In Iracema's contract, the loss from signing with the wrong price is £140 a month, or £1,680 in a year. Ten minutes of work, say £15. Rereading pays if the chance that the price has gone above 22.50 is greater than $15/1{,}680$, less than 1%. With a price that changes on average once a year, read three months ago, the chance that there has been **some** change is already $1 - e^{-3/12} \approx 22\%$. Not all changes cross the limit, but the sum is not close.

That is why the advice fits in one sentence: **reread by the calendar what stays published, and reread on the eve what you are about to sign.** The full reasoning, with the value of information before a choice, is in [aula:medirea].

::: limite Where the model fails
Real changes come on dates: a January price review, a law at the end of the year, a new list at the supplier's conference. The model assumes constant chance. When you know the source's calendar, use the calendar. And some damage does not fit in $L$: a dose of medicine, a person's right. In those cases, always reread.
:::

# linhas
## What four institutions demand of a correction
Iracema's sheet has a date, an old value, a new value, a place and an effect. It looks like the intuition of a careful person. It is also, almost item by item, what organisations that correct things every day have written into their rules.

| Requirement | ICMJE, medical journals | SciELO, journals from Latin America and other countries | Crossref, article registry | NISO, retractions |
|---|---|---|---|---|
| Its own notice, separate from the corrected text | Yes | Yes, with an identifier of its own | Yes | Yes |
| What changed, in words | Yes | Yes, in the form "where it read, read instead" | Type of change | Reason recommended |
| Date | Date of each change | Date of approval | The page we read gives no detail | Date on the first page |
| Old version kept | All previous ones | The original remains | Earlier record linked to the new one | The text stays there, marked |
| Links both ways | Citation of the original | Each points to the other | Yes | Yes, at the top of the page |

The table is the lesson's own summary, made from [@icmje], [@scielo2025, p. 3-9], [@crossref] and [@niso2024, p. 6-7]. The four agree on the essential point: **a correction is a document, and not an edit.** Crossref advises against changing the content in place without a separate notice, because whoever downloaded the file earlier cannot tell which version they are holding [@crossref].

The Brazilian guide brings a nuance the others do not show. Certain data have to change **inside** the original, because other systems copy them: author's name, institution, abstract, reference. A table or a paragraph with an error, on the other hand, stays as published, and it is the erratum that tells of the change [@scielo2025, p. 4-5]. The rule behind it suits any company: correct in place what machines will read, and tell alongside what people will read. In both cases, with a notice.

The same guide lists what does **not** call for an erratum: a missing italic, a spelling slip that does not change the meaning [@scielo2025, p. 3]. A log full of commas hides the price that went up.

::: exemplo Even the guide to correction needs close reading
The cover of the guide we read says May 2025. The footer of every page says "August 2025 version". To cite it, we noted both dates and the day we read it, 30 December 2026. It is a small case of this lesson's problem: a document that changed, and not all of its parts were told.
:::

## Lines 1 and 3: the sum and the conclusion are separate parts
"40 TB at £20" is input. "£800" is a result. "Within the ceiling" is a conclusion. They are three layers, and each correction climbs through them until it stops:

- it stopped at the **input**: the supplier's name was misspelt;
- it stopped at the **result**: the £15 fee took the bill to 815, and the conclusion stayed;
- it reached the **conclusion**: the price of 26 brought the sentence down;
- it reached the **decision**: tomorrow's signing has to be reconsidered.

How high the change climbs settles who has to be told, and how urgently.

| How far it climbed | What to do | Whom to tell | Reasonable deadline |
|---|---|---|---|
| Input | Correct and note it | Nobody in particular | In the next version |
| Result | Correct, note, republish | Whoever keeps the number | A few days |
| Conclusion | Rewrite the sentence | Whoever read the conclusion | The same day |
| Decision | Stop and propose ways out | Whoever decides and whoever is affected | Before the next step |

The deadlines are the lesson's suggestion. What has a basis is the idea of levels. The ICMJE uses the same ladder: an error that changes neither direction nor implications calls for a correction; one that overturns results and conclusions may call for a retraction. In between lies a less familiar way out, retraction **with republication**, for an honest mistake that changes a great deal in work whose basis is still valid [@icmje]. In a company, it is the equivalent of recalling the proposal and handing in another, with the explanation on the first page.

## Line 4: the date of whoever read it
The first version of this lesson said that the date showed how long the old proposal had been right. **That was wrong, and we corrected it on 30 December 2026.** Line 4 gives the day of reading. The price may have changed weeks earlier. A good line separates the two dates and admits when one is missing: *read on 26 December 2026; effective date not given in the list.*

## Two dates at work: the correction that corrects the correction
Corrections also arrive out of order. Suppose that, on 28 December, the supplier replies: the price went to 25 on 15 November and to 26 on 1 December. The sheet with two dates takes it all in without erasing anything:

| Line | We learned it on | In force since | Price |
|---|---|---|---|
| 1 | 12 Nov | not given | 20 |
| 2 | 26 Dec | not given | 26 |
| 3 | 28 Dec | 15 Nov | 25 |
| 4 | 28 Dec | 1 Dec | 26 |

Now ask three questions, and notice that the answers do not contradict one another:

- *Which price was in force on 20 November?* **25**, from line 3.
- *Which price did we think was in force on that day?* **20**, the only line there was.
- *On 27 December, what would we have said about 20 November?* **I do not know.** Line 2 had already arrived, without saying since when.

The third answer is the one that protects people. If someone asks why the proposal of 12 November used 20, the sheet shows that on that day the price had not changed yet. It was an **update**, and Iracema made no mistake. If line 3 said "since 1 November", it would have been a correction. The same log decides between the two, months later, without relying on anyone's memory.

## Line 5: writing down what stayed the same
"Volume: still 40 TB" looks like a waste of ink. It says that someone **looked**. Without that line, the person checking in March cannot tell whether the volume was verified or forgotten.

There is a second, more logical reason. In the proof in "The idea", a bill of 1,040 allowed three explanations. Stating that the volume is still 40, with the date on which it was measured, rules one of them out.

## Stopping is safe when the value comes out the same
The ladder carries a hidden promise: if the correction stopped at the result, nobody above it has to touch anything. Is that always true?

::: demonstracao The change dies where the value does not change
Arrange the proposal in stages. Each value $x$ is calculated by a fixed rule from other values: $x = f(y_1, \dots, y_k)$. One input has been corrected. Redo the stages in order, each after the ones that feed it.

If, on redoing, all the $y_i$ used by $x$ came out the same as before, then $f(y_1,\dots,y_k)$ is equal to the old value, because the rule is the same. By induction on the order of the stages, every value whose paths back to the corrected input pass through points that did not change stays as it was. $\blacksquare$
:::

The proof is short, and it is the **premises** that teach. There are two, and each has a well-known way of failing.

*All the paths are written down.* In the schools' case, the £15 fee took the bill to 815, and the sentence "within the ceiling" stood. But Neide, the head teacher, had written in her notebook "£100 left for subtitles". That value also depended on the bill, and it was not on the sheet. Now there is £85 left.

*The rule is fixed.* If Abel approved because the bill was "about 800", his rule was not "less than 900". It was a feeling, and feelings change at 815. Ask the people who decided which rule they used. Sometimes even they did not know there was one.

## Copying five times is betting five times
The wrong number in the "Break it on purpose" section had been typed in. Every typed copy is a chance to forget. If the person correcting gets each copy right with a 90% chance, independently of the others, getting all of them right has these chances:

| Copies of the number | Chance of correcting them all |
|---|---|
| 1 | 90% |
| 3 | 73% |
| 5 | 59% |
| 8 | 43% |

With five copies, one slip in ten turns into almost a coin toss. The 90% is invented, and the decline does not depend on it. There are two remedies: have a single place and point the others to it, which is the lesson [aula:umafonte]; or, when the slide needs the number written out, keep the "where it appeared" list. The first remedy avoids the work. The second only organises it.

## Citing in a way that makes the change show
You can prepare for the correction before it exists. An international research data group, the Research Data Alliance, wrote 14 recommendations for citing data that change. They rest on four ideas: keep versions; mark the time of each change; keep the query that produced the extract, with the time it was run; and keep a fingerprint of the result, a short code that changes if the content changes [@rauber2021, p. 2-3].

The group had huge databases in mind. The office version fits on one line:

| Recommendation | In the database | In your proposal |
|---|---|---|
| Version | Earlier states can be retrieved | PDF of the price list in the folder |
| Time | Every addition and deletion marked | "Read on 26 December 2026, 2 pm" |
| Query | Query stored | "Row 'standard storage', South region, full price" |
| Fingerprint | Code of the result | The three neighbouring numbers, copied too |

The last row is a trick done by hand. If you note, besides the 20, the prices in the rows above and below, the next person finds out in seconds whether they are looking at the same list. And the third row settles the most common doubt: *did the price change, or am I looking at another product?*

## A complete entry, filled in
Copy it and adapt it. The case is the lesson's.

```text
CORRECTION 03 | proposal "Lesson videos", version 2
What changed      price per TB: from £20 to £26
Type              not known: update or correction
Read on           26 December 2026, 2 pm, by Iracema
In force since    not given; question sent to the supplier
Source            supplier's public list, copy attached
Still the same    volume, 40 TB, measured on 26 December 2026
Sum               40 × 26 = £1,040 a month (was £800)
Old conclusion    "within the £900 ceiling"
New conclusion    £140 a month over the ceiling
Flips again if    price below 22.50 or volume up to 34.6 TB
Where it appeared slide 4, cost spreadsheet, email of 12 Dec
Told              Abel (in person, 3 pm); Neide and 3 more (4 pm)
Still open        reply from 2 people; check on 27 December
```

Three fields are often missing from real logs, and they are the ones that help most:

- **Copy attached.** The supplier's page will change again. There is an internet standard for asking a page for its state on a given date, Memento, which names the original resource, its past versions and the service that finds the right version [@rfc7089]. It depends on someone having kept the snapshot. Keep yours.
- **Where it appeared.** This is the list that prevents the half-done correction in "Break it on purpose".
- **Still open.** A correction with nothing written as pending looks finished before it is.

```svg alt="Four rising steps: input, result, conclusion and decision; a dashed arrow for the fee of 15 stops at the second step and a solid arrow for the price of 26 reaches the fourth" legenda="Each correction climbs until it stops. The fee of 15 changes the result, and the sentence still stands. The price of 26 reaches the decision. The height tells you who needs to know today."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><rect x="20" y="186" width="88" height="36" rx="5" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><text x="64" y="211" font-size="15" text-anchor="middle" fill="#94a3b8" font-weight="700">input</text><rect x="112" y="142" width="88" height="80" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="156" y="167" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">result</text><rect x="204" y="98" width="88" height="124" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="248" y="123" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">conclusion</text><rect x="296" y="54" width="88" height="168" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="340" y="79" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">decision</text><path d="M64 172L64 160L152 116" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="6 4"/><circle cx="156" cy="114" r="7" fill="#6aaeff"/><text x="20" y="64" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">a fee of 15</text><text x="20" y="82" font-size="15" text-anchor="start" fill="#6aaeff">stops at the result</text><path d="M44 172V150L300 22" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="304" cy="20" r="7" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M44 172V150L300 22"/></circle><text x="20" y="20" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">a price of 26</text><text x="20" y="38" font-size="15" text-anchor="start" fill="#fb8b8b">reaches the decision</text></svg>
```

## The conversation with someone who has already approved, sentence by sentence
Abel said "that was already approved". He is not being stubborn for nothing: he approved in public and will have to go back on it in public. The order of the sentences helps.

1. **The fact, with a date.** "I reopened the list today. The price is 26, and the proposal used 20." No adjective and no "unfortunately".
2. **The effect, in the unit he uses.** "The bill goes to 1,040. The ceiling you approved is 900." Abel did not approve a price per TB. He approved a ceiling.
3. **What still stands.** "The volume is confirmed, and the schools' need has not changed." People who hear a correction tend to assume that everything has fallen.
4. **The ways out, with the cost of each.** Two or three, and your recommendation.
5. **The next step and the time.** "I need your choice by 5 pm, because the signing is tomorrow."

One sentence is missing, and many people forget it: **"your decision was a good one with the number I gave you"**. If it is true, say it. It separates Abel's choice, which was right, from the input that changed. And it leaves the door open for him to agree without contradicting himself.

If the answer is "leave it as it is", put the conversation on record: what was reported, to whom, when, and what the person decided. It is not a threat. It is the same sheet, with one more line. Disagreeing and going along with the decision has a lesson of its own, [aula:discordar].

## The log also serves people who write programs
The same sheet has technical relatives. The architecture decision record keeps the old decision and points to the one that replaced it, instead of deleting it: see [aula:adrvivo]. The version history of code says who changed what, and does not always say why: see [aula:rastrearmudanca]. Neither tells the people who used the value. That part is still human work.

# quebre
## The correction nobody announces
The example in the first pass has a worse relative: the correction done in full, correctly, and **in silence**. The number becomes right and the history becomes false.

René Aquarius and colleagues looked for this behaviour in scientific articles already published. They found 131 that had been altered with no notice at all, between 2005 and 2024. In 92, what changed was the content: figures, data, text. Four later received an official notice, and 11 ended up retracted [@aquarius2025]. That number is not a rate. The authors gathered cases that they and others had already noticed, and a perfect alteration leaves no trace. It is a floor.

Why is it so bad, if the final value is right? Because those who read it before and those who read it after now disagree without knowing why. And because the most useful information for the next person disappears: *there was once a problem here*. The authors point out that a future reader would examine less critically a paper whose flaws had been wiped away [@aquarius2025].

## The note that corrected without saying there had been an error
The 2007 report of the United Nations climate panel, the IPCC, said in one of its volumes that the Himalayan glaciers had a very high likelihood of disappearing by 2035. The sentence was wrong. How it got past reviewers and editors is told in [aula:avaliarfonte]. What matters here is what happened **afterwards**.

The error became news. The panel took more than a month to publish a statement. An independent committee, set up by the academies of science at the request of the United Nations, read that statement and recorded the flaw: it did not say whether there had been an error, or whether an erratum would be issued [@iac2010, p. 54]. The committee pointed to causes common in any organisation. The communications post was vacant. The team that wrote the volume had already been disbanded. Nobody had clear power to approve a small correction between two yearly meetings. The recommendations included an executive committee with authority to do so [@iac2010].

Compare other errors in the same report. When the next complaints came, the panel answered faster, sometimes explaining why the news story was wrong, sometimes admitting the mistake [@iac2010, p. 55].

The general conclusion about human influence on the climate did not depend on the glacier sentence, and many scientists said so. Even so, the committee reports opinion polls showing a fall in confidence over the period [@iac2010, p. 2]. There is no telling how much of that fall came from the error, how much from the statement and how much from another controversy of the time.

**Three questions for your team**, drawn from this case: who can approve a correction today, without waiting for a meeting? Who answers when the team that wrote it no longer exists? Does our note use the word "error" when there was an error?

## The August email that was still speaking in December
In 2006, an estate in Scotland was looking for a tenant for a game bird moor. A manager wrote an email in August with an estimate of the bird population, to reassure someone who was interested. The counts had been made in the most populated areas, and the estimate came out far above reality. The interested party dropped out.

Another appeared. The same information was passed on to him at the start of October. He set up a company to do the deal, and the lease was signed between December and January. The bird population was much smaller than promised.

The lower courts found that the company could not complain: when the email was sent, it did not even exist. In 2014 the Supreme Court of the United Kingdom decided the opposite. A statement made to persuade someone into a contract **goes on being made** until signature, unless it is withdrawn or the other party discovers the truth. Whoever made it remains responsible for its accuracy [@cramaso2014, paragraphs 16 to 30]. The judge notes that the rule also covers the sentence that was true when spoken and stopped being so before the contract [@cramaso2014, paragraph 22].

Read Iracema's afternoon again with that idea in mind. November's slide said "within the ceiling". As long as nobody withdraws it, it is still saying so.

In Brazil, the Civil Code comes close by another route. The parties must observe probity and good faith in concluding and performing the contract (article 422). And **intentional** silence about a fact the other party does not know is fraudulent omission, if it is proved that without it the deal would not have been done (article 147) [@codigocivil]. For listed companies, the Brazilian securities commission includes changes to projections already published among its examples of facts that may be material, and it can order information to be corrected or republished [@cvm44, art. 2 and 3].

::: limite This is not legal advice
The Scottish case concerns a contract between parties, and not an internal slide. Countries differ. If an old statement of yours may have led someone to sign, see a lawyer before you write the correction.
:::

## Judging yesterday's decision with today's number
There is an injustice that a correction makes possible. In December, with 26 on the screen, someone asks: "how did you approve a proposal that did not fit the ceiling?". In November it did.

Croushore and Stark built their collection of vintages precisely because this mistake was common in research. A forecasting method would be tested on data already revised, which nobody had at the time, and a conclusion drawn about its quality. The authors' warning is to be very careful in choosing which vintage will be called "reality", because definitions and methods change between them [@croushore2000, p. 11].

To assess a **decision**, use the number that existed on the day. To assess the **situation**, use today's best number. A meeting that mixes the two punishes those who decided well on bad data and absolves those who decided badly and were lucky. The corrections sheet is what allows the two conversations to be kept apart, and so it also protects whoever approved. Tell Abel that.

## Almost everyone keeps the doubt to themselves
In an anonymous survey of 316 scientists, 44% said they had lost confidence in at least one finding of their own. Only 17% of those cases were public. The sample does not represent all scientists, and the authors say so [@rohrer2021]. The project that produced the data is in [aula:historiaserro]. What matters here is the reasons for the silence, because each one can be solved by design:

| Reason given | How many | What your team can change |
|---|---|---|
| Was not sure enough | 68% | Accept an entry marked "still investigating" |
| Thought it unnecessary, little attention | 46% | Write down in advance what deserves a notice |
| Did not want to hurt colleagues | 33% | Talk about the number, and not about who typed it |
| There was nowhere to publish it | 25% | Have a fixed corrections page |
| Did not know how to say it | 25% | Have a ready template, like the one in this lesson |

Notice that almost nothing on that list calls for courage. It calls for a form and an agreement.

## Those who correct themselves pay less than those who are corrected
Susan Lu and colleagues followed what happens to an author's **earlier** work after one of their papers is retracted. Citations to it fall, on average, by 6.9% a year, compared with similar papers. When the authors themselves reported the error, that loss did not appear [@lu2013].

It is encouraging, with a trap. Only 21.9% of the retractions were self-reported [@lu2013]. People who report themselves may differ in other ways: a milder error, a firmer reputation, a better journal. The study compares; it does not randomise. The safe reading is that self-correction **goes along with** less damage.

In Brazil, Priscila Rubbo examined 238 retractions in engineering in the Web of Science database. In most cases, it was the editors who retracted, one to two years after publication [@rubbo2018]. Among Xu's 1,330 clinical trials, only 9.2% of the retractions were started by the authors [@xu2025]. Spontaneous correction is the exception everywhere it has been measured.

## Correcting others is expensive, and the bill goes to whoever complains
David Allison and colleagues spent 18 months trying to fix serious errors in articles on nutrition and obesity. They dealt with more than 25 and stopped: there was no time left. One journal took 11 months to decide. Others charged to publish the letter pointing out the error; in one case, 1,716 dollars [@allison2016]. It is an account of experience, from a single group, and not a measurement of the system.

Something similar happens in newspapers. Across 2,700 stories in American dailies, only about one in ten news sources who noticed an error told the newsroom. Many thought a correction would do no good, or feared reprisals [@maier2007].

If few corrections reach you, there are two explanations: your work is excellent, or complaining is hard work. A channel with a name, a deadline and a reply lets you find out which of the two is true.

## The one who pays for the correction is rarely the one who made the mistake
The first pass asks who pays: the videos, the budget or the deadline. It is worth insisting, because every correction redistributes costs.

If you keep 34 TB, the people in the videos that are cut pay. If the choice is "the least watched", the first to go are the small school's lessons, the subject with few students, the video with subtitles for those who cannot hear. Each has few views for the same reason that makes it necessary. The £884 bill does not show that.

There is also the cost of being the one who speaks up. The intern who finds the wrong price and the director who finds it have the same data and get different reactions. If only people with a title manage to open a correction, the errors seen from below stay where they are.

Three precautions fit on the sheet. Write down **who is affected** beside who decides. Listen to that person before choosing the way out, and not after. And accept a correction without asking the job title of whoever brought it.

## The assistant that learned the wrong version
A correction reaches those who go back to the source. What about those who ask a language model, trained on copies?

Sébastien Gracia measured this in October 2026 with rare material: texts with a wrong version and a right version that are both **official**. They are corrections to European Union law, acknowledged errors in internet standards and retracted articles. In a public set of laws used to train models, 95.5% of the 2,082 corrections that could be tested had not arrived: the text was still as first published [@gracia2026].

Then he asked five models about 59 corrected errors. When the answer took a side, it gave the wrong version 45% of the time. A single answer, out of 295, said it did not know. Now comes the useful part. With both versions on the screen, unlabelled, the models got 53% right, almost a coin toss. When each version carried **the date and the word that signals a correction**, the four larger models got 99% to 100% right [@gracia2026].

There are reasons for caution. It is a text without peer review, by a single author, linked to a company. The answers were judged by another model, and the most frequent class of error is the most debatable. The author says all of this, and also that he did not prove the answers came from those data.

A peer-reviewed study points the same way. Mike Thelwall and colleagues asked a model to assess 217 articles that had been retracted or had serious problems, 30 times each. None of the 6,510 reports mentioned the retraction [@thelwall2025].

Take from this a new reason for an old rule. The date and type of the change, written **next to the number**, help people and machines. A dashboard with the right value and no history leaves the company's assistant tossing a coin. What to declare when an assistant helped you is in [aula:usoia].

## Too much correction also breaks things
The opposite excess exists. A team that republishes the report at every wobble teaches people to wait for the next version, and to use none. In Croushore and Stark's study, replacing the data of the time with revised data changed a single forecast a great deal. On average over long periods, the quality of the forecasts hardly depended on the vintage [@croushore2000, p. 15].

The way out comes from those who publish a lot: **fixed dates for revisions, and an immediate notice only for errors**. The reader knows when to expect normal change. Outside the calendar, a change draws attention, as it should.

And the correction itself can be wrong. If the 26 Iracema saw were for another storage category, she would have brought down a good proposal. The sheet with a source and an attached copy protects in both directions: it allows you to undo.

# agora
## Exercises, from classification to proof
::: exercicio 1. What type of change is it?
Classify each case as correction, update, revision or withdrawal. Say what information is missing, if any.
1. The neighbourhood's population was 41,000 by the estimate; the census counted 38,000.
2. The minimum wage in the document is last year's.
3. The spreadsheet added up one row too few.
4. The study behind the 30% gain was retracted for invented data.
5. The price in the proposal is 20; today's list shows 26.
:::
::: solucao
1. Revision: the estimate was the best available, and a count arrived. 2. It depends on the date of the document. If it was written last year, an update; if it was written now, a correction. 3. Correction: it could have been known on the day. 4. Withdrawal: no other number takes its place, and the sentence that depended on it goes. 5. It cannot be said without the effective date. Anyone who answered "update" assumed what was not written.
:::

::: exercicio 2. Find the point where the sentence flips
A migration will take 320 hours at £150, plus a licence of £12,000. The ceiling is £65,000, and the proposal says "it fits". Work out the limit of each input, with the others still. Then, by how much can the hours and the hourly rate rise **together**, in the same proportion?
:::
::: solucao
The sum is $320 \times 150 + 12{,}000 = 60{,}000$. The slack is 5,000.
- Hours: $(65{,}000 - 12{,}000)/150 = 353.3$, or 10.4% more.
- Hourly rate: $53{,}000/320 = 165.63$, also 10.4%.
- Licence: $65{,}000 - 48{,}000 = 17{,}000$, or 41.7% more.
- Hours and rate together: $48{,}000(1+x)^2 = 53{,}000$, so $x = \sqrt{53/48} - 1 \approx 5.1\%$.

The licence is the input most discussed in meetings and the one that least threatens the conclusion.
:::

::: exercicio 3. Choose what to reopen first
You have one hour before the meeting and three sources to reread, 30 minutes each. The chance that each has changed, and the chance that the change flips the conclusion if there is one, are the team's guesses.

| Source | Changed? | If so, does it flip the conclusion? |
|---|---|---|
| Supplier's price | 40% | 50% |
| Measured volume | 30% | 10% |
| Today's exchange rate | 90% | 5% |

Which two do you reread? What does the exchange rate teach?
:::
::: solucao
Multiply: price $0.4 \times 0.5 = 20\%$; volume $3\%$; exchange rate $4.5\%$. Reread the price and the exchange rate. The exchange rate almost always changes, and so it seems urgent. The price changes less and threatens more. If the three possible losses differ in size, multiply by the loss as well. And say in the meeting that the volume was not reread.
:::

::: exercicio 4. Mend the notice
Rewrite: *"We have updated the report. Please disregard previous versions."*
:::
::: solucao
One possible answer: *"We have corrected page 3 of the cost report. The price per TB was 20 and is 26; the mistake was ours, we copied an old list. The monthly bill goes from £800 to £1,040 and is above the £900 ceiling. If you used the 800 in any request, it has to be redone. The old version is still in the folder, marked as such. Questions to Iracema by Thursday."*

The original hides five things: what changed, by how much, why, what to do and whom to talk to. And the word "updated" disguises a correction.
:::

::: exercicio 5. Prove the interval rule
In the rereading model, show that, at the best approximate interval, the spending on rereading equals the spending on unnoticed error. Then work out $T^{*}$ for $c = 30$, $\lambda = 1/6$ a month and $L = 500$ a month, and say why you should distrust the result.
:::
::: solucao
At $T^{*} = \sqrt{2c/(\lambda L)}$, the first term is $c/T^{*} = \sqrt{c\lambda L/2}$. The second is $\lambda L T^{*}/2 = \sqrt{c \lambda L/2}$. They are equal. If in your team one of the two is much larger than the other, the interval is wrong, even if you do not know $\lambda$ precisely.

With the numbers, $T^{*} = \sqrt{60 \cdot 6/500} \approx 0.85$ months, about 26 days. Distrust it because $\lambda$ is a guess and because the model assumes random changes. The root helps: if $\lambda$ is really double, the right interval drops to 18 days, and not to 13.
:::

::: exercicio 6. Two changes that hide each other
Show with numbers that two corrections can leave the total the same and still leave the proposal wrong. What does that say about checking only the total?
:::
::: solucao
Price from 20 to 25, volume from 40 to 32: $25 \times 32 = 800$, the same total. The sentence "within the ceiling" is still right. But eight TB of videos were left out, and the promise to the schools was to keep 40. In general, any pair with $p \cdot v = 800$ passes a check of the total. Checking the total tests one equation with two unknowns. Check the inputs.
:::

## A qualifying case: the January food boxes
The fictional town of Serra Clara is about to contract food boxes for 12 months. You wrote the technical note on 10 November: **1,200 families, £85 a box, £1,224,000 a year, within the ceiling of £1,300,000**. The local paper published that figure. The signing is the day after tomorrow. Today, on reopening the sources, you find:

- an email from the supplier, **dated 28 October**, with a price of £92, which nobody had opened;
- the social register with 1,350 families, as of 20 December;
- a warning from the register team: between 60 and 130 records may be duplicates;
- a request from the department: "do not touch anything until the signing".

**Task.** In no more than two pages: (a) classify each change; (b) redo the sum with the range of uncertainty; (c) say what must be known before signing and what can wait; (d) write the notice to the paper, in three sentences; (e) reply to the department.

::: solucao
**(a)** The price is a **correction**: the information was in the inbox before the note. The register is an **update**: in November there were 1,200, in December there are more. The range of duplicates is a **revision** in progress.

**(b)** Taking out the duplicates, there are from 1,220 to 1,290 families.

| Price | 1,220 families | 1,290 families |
|---|---|---|
| 85 | 1,244,400 | 1,315,800 |
| 92 | 1,346,880 | 1,424,160 |

At £92, the ceiling gives way across the **whole** range, and it would give way even with the original 1,200 families, at 1,324,800. The price decides on its own. The duplicates do not change the verdict; they change the size of the budget request.

**(c)** Before signing: confirm in writing whether 92 still stands. Can wait: the final clean-up of the register. Whoever proposed postponing everything until the register was perfect chose the wrong uncertainty.

**(d)** *"The note of 10 November contained an error of ours: the price of a box is £92, and not £85. With it, the yearly cost goes above the ceiling of £1,300,000. We will publish the corrected note, with the sum laid open, by Friday."* Without the final figure, because it does not exist yet.

**(e)** There is no single right answer. A defensible one: *"I will not alter the note without a record, and I cannot let it support the signing. I am bringing three ways out today: ask for more money, negotiate the price, or start with 1,170 families and a public priority rule."* Another, also defensible, postpones the signing by a week and pays for one-off boxes in January. Both say who goes without food, and that is compulsory.
:::

| Criterion | Insufficient | Good | Excellent |
|---|---|---|---|
| Classification | Calls everything an update | Separates price and register | Uses the date of the email to show it was an error |
| Sum | A single number | Shows the range | Shows that the price decides on its own |
| Priority | Waits for everything | Separates what decides | Gives the cost of waiting, in boxes |
| Notice | "We updated the value" | Gives old and new values | Admits the error without inventing the final total |
| Pressure | Obeys or accuses | Refuses and explains | Refuses, offers ways out and records the request |
| People | Do not appear | Mentioned | The way out says who waits, for how long and by what rule |

## In the interview: telling a correction in one minute
Interviewers often ask about a number that changed. The answer has five parts, in the same order as the sheet: *what I had said, what I found, what the change did to the conclusion, whom I told and what I now do differently.*

With the lesson's case: "I proposed storing 40 TB for £800 a month. On the eve, I reopened the list and the price had gone from 20 to 26. The bill went over the ceiling. I told the board the same day, with two ways out ready. Since then, every proposal of mine gives the price at which the conclusion flips."

It takes about 30 seconds. If they ask for more, you have the sheet. Telling a mistake in more depth is the subject of [aula:historiaserro].

## A research project that fits in one semester
**Question.** In republished public reports, how many changes of number come with a notice, and how many affect the conclusion?

**Method.** A documentary study. First choose a list of 40 to 60 reports by public bodies that publish in PDF, with copies in an internet archive. Compare the first version with the current one. Two people classify each change, without conferring, on the lesson's ladder: input, result, conclusion, decision.

**Data.** Pairs of versions, with the date of capture. Record the identical pairs too: they are the denominator.

**Analysis.** The proportion of changes without notice, with a confidence interval. Agreement between the two people. Compare bodies that have an errata page with those that do not.

**Threats to validity.** The archive keeps more of the pages people visit. A change between two captures does not show. Bodies with an errata page may be more careful in everything, so the comparison does not prove that the page causes the care.

**Ethics.** Tell each body before publishing a case, with time to reply. It is the rule you are asking them to follow.

# lembrar
## What is firm and what is choice
**Firm.** Cited pages change often [@jones2016]. Quoting wrongly is common, even among specialists, and has not improved over recent decades in medicine [@baethge2025]. Conclusions with few supports flip more often when one support falls [@xu2025]. These are measured results, each in its own field.

**Likely.** Admitting the mistake usually protects trust more than denying it, in experiments with scenarios [@evans2025]. It has still to be tested where there is money and hierarchy.

**Choice.** The four names, the ladder of four steps and the notice deadlines belong to this lesson. Another team may cut them differently. What does not change is the need to have a cut agreed beforehand, and not in the heat of the moment.

## Debates that continue
**Change in place or publish alongside?** Crossref prefers the separate document [@crossref]. The ICMJE asks for both: a notice and a new version, with the old ones kept [@icmje]. SciELO divides by type of data [@scielo2025, p. 4-5]. All three cases assume a text that ends. A dashboard that changes every day has no "published version", and the log has to become part of the data. That is the road of [aula:saldoreal].

**Correct everything or leave the past?** The ICMJE accepts that, for work more than ten years old, an editor may reasonably decide that a correction is not warranted: the people and the data have gone and the effect is smaller [@icmje]. The objection is strong: an old, heavily used source may do more harm than a new, forgotten one. The lesson's criterion would be use, and not age.

**Whose trust does a correction raise?** The experiments with scientists are optimistic [@evans2025]. A survey of Swedish citizens about the news is less so: there is little tolerance of errors, and only those who already trust the press appreciate corrections [@karlsson2016]. The two can live together. In the first case, people were judging someone they did not know, compared with another who denied it. In the second, they were speaking of an institution about which they already had an opinion. If your team is already regarded with suspicion, do not count on the notice to mend the relationship. Give notice because someone may be using the number.

**Who should pay?** Today the person who finds the error pays, in hours and sometimes in fees [@allison2016]. A company can reverse this with a cheap rule: whoever points out an error with evidence gets a reply within two days and appears in the acknowledgements.

## Three open questions
::: aberto Does giving the limit in advance prevent attachment to the number?
**Why it is open:** the studies read here examine correction after the error. We did not find, in this search, a test of the advance notice "the conclusion flips at 22.50" in company decisions.
**Method:** randomise teams that receive the same proposal, half with the limit line. Weeks later, change the price.
**Data:** how many redo the conclusion, how quickly, and how many defend the old number.
**Threat:** in an exercise, nobody loses their job for insisting.
**What would change the lesson:** if the line makes no difference, it becomes a courtesy, and not protection.
:::

::: aberto How many corrections never come to exist?
**Why it is open:** the work on silent alterations gathers cases that were found, without a rate [@aquarius2025], and the survey on loss of confidence used a sample that does not represent scientists [@rohrer2021].
**Method:** keep daily copies of a random sample of pages and compare them for a year.
**Data:** changes with and without notice, by type.
**Threat:** changes of format look like changes of content; human reading is needed.
**What would change the lesson:** a very low rate would make the rereading interval less urgent than care in copying.
:::

::: aberto Does a person remove the belief or only add the new one?
**Why it is open:** logical theory says how a rational agent ought to change [@agm1985; @oliveira2016]. People tend to keep the old beside the new, as [aula:posmortemdado] discusses.
**Method:** give a number, correct it and, days later, ask for decisions that depend on it without mentioning it.
**Data:** how many decisions use the old value, with and without an explanation of why it changed.
**Threat:** remembering the test changes the behaviour.
**What would change the lesson:** if explaining the reason helps a great deal, the "type" field becomes the most important on the sheet.
:::

## What would make this lesson change its advice
It advises recording, redoing the conclusion and telling people. It would change if a study with real teams showed that frequent notices make people ignore the serious ones. In that case, the advice would be to give notice less often, with a written threshold, and to publish the rest on a page nobody is obliged to read. The lesson itself has already changed twice through reopening sources: the figure for mistaken quotations and the sentence about the date. Both changes are told in the text, and not hidden.

## Take this into Monday
1. Open your latest proposal. Write under the conclusion: *flips if...*
2. Find the source of the most important number and read it again, today. Note the date of reading and the date it took effect.
3. Look for that number in three other places: slide, spreadsheet, email.
4. Agree with the team who can approve a correction without a meeting.
5. Create the corrections page **before** you need it. The first line can be small.

**When not to use all this.** A draft that only you have read needs no log: mend it and carry on. Nor does a text with letters swapped. And if the old number did not support any decision, one dated line is enough. The care grows with the possible damage.
