# ideia
## A good question is one that makes a design die
In the first minutes of a case you can still design almost anything. Database or files, one machine or a hundred, an answer at once or overnight. Each answer you obtain takes some of those designs off the table. When one is left, or two similar ones, you can start.

::: definicao A question that eliminates
Let $\mathcal{D}$ be the set of designs you are still considering. A question **eliminates** if there is at least one possible answer to it that would make you remove some design from $\mathcal{D}$. If no answer removes anything, the question may be polite, interesting or necessary for something else, but it does not help you choose.
:::

The definition belongs to this lesson, and it has an uncomfortable consequence: to know whether a question is good, you need to have at least two designs in mind before asking it. "How many users?" is only worth something to someone who knows what they would do differently with a thousand and with a million. Without that, the answer goes into the notebook and dies there.

Samuel, in the first pass, had two designs when he asked who opens the photos: keep everything in the same fast place, or move the old ones somewhere cheap. That is why the words "almost never" were worth so much. They killed the first.

```svg alt="Four possible designs in a row. The first question, who opens the photos, crosses out the one that keeps everything in the fast class. The limit, editing is out, crosses out the one with an editor. The estimate of 14 a second crosses out the one built for thousands a second. One is left: fast class and cold class." legenda="Read from top to bottom. Each row is something Samuel did, and the red stroke shows the design it takes off the table."
<svg viewBox="0 0 400 316" font-family="system-ui"><rect width="400" height="316" fill="#0f1419"/><text x="10" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">at the start, four alive</text><rect x="8" y="36" width="92" height="36" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="54" y="59" font-size="15" text-anchor="middle" fill="#e6edf3">all fast</text><rect x="105" y="36" width="92" height="36" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="151" y="59" font-size="15" text-anchor="middle" fill="#e6edf3">with editor</text><rect x="202" y="36" width="92" height="36" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="248" y="59" font-size="14" text-anchor="middle" fill="#e6edf3">for thousands</text><rect x="299" y="36" width="92" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="345" y="59" font-size="15" text-anchor="middle" fill="#e6edf3">fast + cold</text><text x="10" y="102" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">ask: who opens them later?</text><rect x="8" y="112" width="92" height="36" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="54" y="135" font-size="15" text-anchor="middle" fill="#94a3b8">all fast</text><path d="M14 144L94 116" stroke="#fb8b8b" stroke-width="3"/><rect x="105" y="112" width="92" height="36" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="151" y="135" font-size="15" text-anchor="middle" fill="#e6edf3">with editor</text><rect x="202" y="112" width="92" height="36" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="248" y="135" font-size="14" text-anchor="middle" fill="#e6edf3">for thousands</text><rect x="299" y="112" width="92" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="345" y="135" font-size="15" text-anchor="middle" fill="#e6edf3">fast + cold</text><text x="10" y="178" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">set a limit: editing is out</text><rect x="8" y="188" width="92" height="36" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="54" y="211" font-size="15" text-anchor="middle" fill="#94a3b8">all fast</text><path d="M14 220L94 192" stroke="#fb8b8b" stroke-width="3"/><rect x="105" y="188" width="92" height="36" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="151" y="211" font-size="15" text-anchor="middle" fill="#94a3b8">with editor</text><path d="M111 220L191 192" stroke="#fb8b8b" stroke-width="3"/><rect x="202" y="188" width="92" height="36" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="248" y="211" font-size="14" text-anchor="middle" fill="#e6edf3">for thousands</text><rect x="299" y="188" width="92" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="345" y="211" font-size="15" text-anchor="middle" fill="#e6edf3">fast + cold</text><text x="10" y="254" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">estimate: 14 a second</text><rect x="8" y="264" width="92" height="36" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="54" y="287" font-size="15" text-anchor="middle" fill="#94a3b8">all fast</text><path d="M14 296L94 268" stroke="#fb8b8b" stroke-width="3"/><rect x="105" y="264" width="92" height="36" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="151" y="287" font-size="15" text-anchor="middle" fill="#94a3b8">with editor</text><path d="M111 296L191 268" stroke="#fb8b8b" stroke-width="3"/><rect x="202" y="264" width="92" height="36" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="248" y="287" font-size="14" text-anchor="middle" fill="#94a3b8">for thousands</text><path d="M208 296L288 268" stroke="#fb8b8b" stroke-width="3"/><rect x="299" y="264" width="92" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="345" y="287" font-size="15" text-anchor="middle" fill="#e6edf3">fast + cold</text></svg>
```

## Three jobs in five minutes
Asking, setting limits and estimating look like stages. They are three ways of doing the same thing: reducing $\mathcal{D}$.

- **Asking** uses what the other person knows.
- **Setting a limit** uses an agreement. "Editing photos is out" discovers nothing about the world; it agrees that one part of it will not be dealt with.
- **Estimating** uses arithmetic. The figure of 14 photos a second eliminated, on its own, every design built to receive thousands.

The difference between the three matters when something changes later. If the fact was wrong, you correct the sum. If the limit has changed, you renegotiate. If the sum was wrong, you redo it. Someone who writes the three down mixed together does not know which of these to do. That is why Samuel wrote "assumption" in front of the peak.

## Five minutes inside thirteen
The lesson [aula:metodosd] reserves eight minutes for scope and five for the estimate. This one speaks of five. Both are right, because they speak of different things: the five minutes are the first complete **lap**. You ask the essentials, agree the limit, do one sum and say out loud what it pointed to. What is left of the thirteen serves for the second lap, when the sum has already taught you what is worth asking.

In a half-hour conversation, the first lap may be all you have. It needs to work on its own.

## Where the idea comes from that the problem is decided at the beginning
In 1957 A. W. Kimball gave a name to a failure he saw in statistical consulting. The field already spoke of errors of the first and second kind; he described one of the **third kind**, with real examples, and attributed part of it to training, which hardly prepared students for consulting [@kimball1957]. Those who cite him usually sum up the idea as the right answer to the wrong question. We read the abstract of the article, which does not give the definition in those words.

Software engineering reached the same place by another road. Research on requirements elicitation has studied, for decades, the conversation between someone who needs a system and someone who will build it. Two portraits help to size the problem.

In Brazil and Germany, a survey in 2014 and 2015 asked companies for their five biggest problems with requirements. Of the 74 Brazilian answers used, 32 cited communication flaws with the customer, 31 cited incomplete or hidden requirements, and another 31, underspecified requirements [@fernandez2015, p. 1-3]. These are answers from companies that agreed to take part, without random selection, so the figure describes that group.

A 2023 master's dissertation from the University of Brasília gathered 54 studies on elicitation techniques in agile development and surveyed professionals, most of them in Brazil. The interview was the best-known technique: 80% declared good or excellent knowledge of it. Among the disadvantages people pointed out are two that matter here: it does not reach what is implicit, and it depends heavily on the skill of the person asking [@mesquita2023, p. 76, 79].

Keep that combination in mind. The best-known technique is also the one that depends most on who uses it, and it is the one you practise in the five minutes.

## The brief is a beginning, not an order form
There are two ways of regarding what the person says in the first minute. In the first, the requirements already exist in someone's head, and your job is to extract them. In the second, they take shape in the conversation, and sometimes change because you asked.

The technical vocabulary itself, "gather", "elicit", carries the first. Research on design favours the second. In the study by Dorst and Cross, taken up by Mary Shaw and Marian Petre, experienced professionals proposed a partial solution and, through it, saw the problem differently [@shaw2024, p. 5]. Shaw and Petre also recall that choosing a point of view already reduces the set of solutions one can reach [@shaw2024, p. 1].

The difference changes what you do in the five minutes.

| If requirements are extracted | If requirements take shape |
|---|---|
| a good question is complete | a good question is useful now |
| a changed answer is a fault in whoever asked for the system | a changed answer is a sign that the conversation worked |
| scope is closed before the drawing | scope is firm enough to begin |

This lesson keeps the second column and saves one thing from the first: some facts are not negotiable. Thirty thousand inspections a day is a fact. That they must be kept for five years is a rule somebody wrote. That they should open within a second is a wish. Asking "**who says so?**" separates the three, and only the third changes with a good conversation.

## What this lesson does not cover
- Proving how errors combine in a product, and how much to widen a range, belongs to [aula:ordemgrandeza]. Here we use the result.
- Reading the clues already in the brief belongs to [aula:decodificar] and [aula:pistas].
- Writing quality requirements with a number and a condition is in [aula:atributos].
- Turning assumptions into a cost estimate is in [aula:premissas].

# imagine
## The paint is right about the order and hides the conversation
Measuring the wall before buying paint is right about two things. The measurement comes before the spending, and the question "indoors or outdoors?" removes whole tins from the shelf, which no measurement would do.

The image misleads because the wall stands still and has no opinion. Whoever brings a case may not know the answer, may answer something else and may change their mind on hearing their own reply. Measuring a wall is reading. Opening a case is conversation, and conversation alters what is being measured.

It also hides the cost. Measuring again takes a minute. Asking again, halfway through the interview, costs time and a little of the trust of someone who thought it had been agreed.

# preveja
## A good question is recognised more readily than invented
If someone shows you a list of questions about the insurer, you will probably point to the best ones. Inventing them on the spot is another story. There is an almost exact experiment on this.

Anselm Rothe, Brenden Lake and Todd Gureckis used a game of battleships in which each person could ask one question, in ordinary language, about the hidden board. With a mathematical model they calculated how much each question reduced uncertainty. Forty people produced creative and useful questions, and almost never the best one. How often a question was asked had no relation to its quality [@rothe2018, p. 75, 82]. Then other people received ready-made questions and put them in order. The order they gave followed the model closely, with an average correlation of 0.89 [@rothe2018, p. 84].

It is a game, with people hired over the internet. Even so, the suggestion for someone going to an interview is a good one: **do not count on inspiration**. Bring a short prepared list, and use your free attention for the part you are good at, which is choosing which of them suits the case.

## The first number pulls the ones that follow
Beatriz said "30 thousand inspections a day". What if she had said first, "I think it's about 300 thousand, but I don't know"? That guess ought to be discarded. It almost never is.

Jorge Aranda and Steve Easterbrook asked 23 people, professionals and graduate students, to estimate the length of a project from the same document. The only difference was one sentence from a manager who said he had no experience in the subject. With the guess "2 months", the average estimate was 6.8 months. With no guess, 8.3. With "20 months", 17.4 [@aranda2005, p. 5]. The effect also appeared among people who had estimated real projects, and the confidence range they gave did not make up for the shift [@aranda2005, p. 5, 8].

There are few people per group, and the subject was duration, not volume. The direction fits a great deal of research on the first number heard. Two defences for the five minutes:

1. Before asking for a number, write down your own guess. When the answer comes, the difference between the two is information.
2. Treat "I think" as a guess, even when it comes from the person leading. "Is that number measured, or an impression?" fits into five seconds.

## "Anything else?" almost always brings a no
Medicine has studied the opening of a conversation more than any other profession. A known problem there is the person leaving the consultation without having said everything that brought them. John Heritage and colleagues tested a one-word repair, with 20 practitioners and 224 patients. After the main complaint, half of a group of physicians asked "is there **anything** else you want to address?"; the other half asked "is there **something** else?". The second form eliminated 78% of the concerns that would have gone unmet; the first could not be told apart from asking nothing [@heritage2007].

In a case interview, the equivalent we suggest goes one step further: replace "anything else?" with "**what else** should I know before I draw?". The first asks for permission to move on. The second supposes that something is missing, which is almost always true.

## "If I know the subject, I ask better"
Knowing the subject helps you ask precisely, and it creates a risk of its own: thinking you have understood. In the set of interviews by Alessio Ferrari and colleagues, conversations with computing people, the analyst's own field, had more cases of two possible readings and of wrong readings noticed at once. Conversations with specialists from other fields had more passages the analyst did not understand, and also more wrong readings that only came to light later: 7% against 1% [@ferrari2016, p. 18 of the manuscript]. The authors warn that these numbers describe their own material and do not allow a general conclusion [@ferrari2016, p. 17 of the manuscript].

For the five minutes, the care you take changes with the case. In a subject of your own, distrust the words that seem obvious. In someone else's subject, distrust the sentence you understood too quickly, and hand it back in other words: "so the inspection only matters if there is a claim; is that it?".

## How the scope is announced changes what people imagine
Rahul Mohanani, Burak Turhan and Paul Ralph ran two experiments with 42 and 34 participants. Everyone received the same list of wishes for an app. For some, the list was called "requirements"; for others, "ideas". Those who read "requirements" produced, on average, less original and more practical concepts [@mohanani2021, p. 1].

Nothing in the content changed. The reading that helps in an interview is ours: repeat the brief as a need, not as a list of parts. "I need the inspection photo to be available when someone disputes the claim" leaves more designs alive than "I need a photo server". If the case asks for a known and safe solution, the closed list helps; the study itself found it more practical.

# rodar
## Another brief, another five minutes
Samuel found that the problem was space. To avoid learning the wrong lesson, "it's always space", see the same opening in a case where volume presses on nothing. All of it is invented: the city, the people and the numbers. Nair is the candidate. Tomás leads.

**The brief:** "Make an app that tells families when the school bus is about to arrive. It is for the city council of Serra Clara."

### First minute: what it is for
**Nair:** "Today, without the app, what goes wrong?"

**Tomás:** "The child waits in the street. Sometimes forty minutes, sometimes in the dark."

**Nair:** "So the aim is to cut the time in the street, not to show a bus moving on a map. What would be worse: the alert not arriving, or arriving wrong?"

**Tomás:** "Wrong. If the family trusts it and the bus has already gone, the child misses school. If it alerts too early, she waits all the same."

*What died:* the design centred on a live map, attractive and expensive. What matters is one correct alert, once.

### Second minute: what is out of scope
**Nair:** "Does the council want to manage drivers, fuel, routes? Or only the alert?"

**Tomás:** "Only the alert. The route already exists in another system."

**Nair:** "Who can see where the bus is? I ask because it is the location of children."

**Tomás:** "Good point. Nobody had mentioned that. Only that pupil's family, I think."

**Nair:** "I will treat it as *only the family, and only their stop*, and mark that the rule needs confirming with whoever looks after data protection."

*What died:* any design with a public link or with the whole fleet visible. Brazilian law requires the data of children and adolescents to be processed in their best interest [@lgpd, art. 14], and that comes in as a requirement, not as an item on the last slide. The detail is in [aula:lgpd].

### Third minute: the arrivals sum
**Nair:** "How many buses and how many pupils?"

**Tomás:** "Three hundred buses, twelve thousand pupils."

**Nair:** "If each bus sends its position every ten seconds, that is thirty positions a second. Running four hours a day, four hundred and thirty-two thousand positions. At a hundred bytes each, forty-three megabytes a day. **That fits on a mobile phone.** Volume is not the problem."

### Fourth minute: the sum that matters
**Nair:** "Let me find what is tight. A bus at thirty kilometres an hour covers about eight metres a second. In ten seconds, eighty metres. Fine. But if it loses signal for three minutes, that is fifteen hundred metres. An alert five minutes ahead is equivalent to two and a half kilometres. Three minutes without signal eat more than half of the alert."

**Tomás:** "And does it lose signal?"

**Nair:** "That was my next question. Is there a rural area?"

**Tomás:** "A third of the routes."

### Fifth minute: the sentence that opens the drawing
**Nair:** "What is tight is knowing what to say when I do not know where the bus is. It is thirty messages a second, anything can take it. I would start with the *no signal* state: for how long I trust the last position, what the family reads in the meantime and who at the council gets to know."

Notice that the sum Nair used at the end was on no list. She first did the usual one, saw that it did not press, and asked where else a number might hurt. **The first sum serves to eliminate the obvious. The second, to find the problem.**

```svg alt="Comparison of two cases. The insurer's photos: arrivals of 14 a second, 1,095 terabytes stored, space is tight. School bus: arrivals of 30 a second, 43 megabytes a day, loss of signal is tight, 1,500 metres without knowing." legenda="Read by column. The two arrival rates are similar and small. What is tight is different, and only shows in the second sum."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><rect x="8" y="10" width="188" height="238" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="102" y="36" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Insurer's photos</text><rect x="204" y="10" width="188" height="238" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="298" y="36" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">School bus</text><text x="102" y="66" font-size="15" text-anchor="middle" fill="#a9b7c6">arrivals at peak</text><text x="102" y="92" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">14 a second</text><text x="298" y="66" font-size="15" text-anchor="middle" fill="#a9b7c6">arrivals at peak</text><text x="298" y="92" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">30 a second</text><text x="102" y="126" font-size="15" text-anchor="middle" fill="#a9b7c6">stored</text><text x="102" y="152" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">1,095 TB in 5 years</text><text x="298" y="126" font-size="15" text-anchor="middle" fill="#a9b7c6">stored</text><text x="298" y="152" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">43 MB a day</text><text x="102" y="186" font-size="15" text-anchor="middle" fill="#a9b7c6">what is tight</text><rect x="14" y="194" width="176" height="50" rx="6" fill="#3a2f0b" stroke="#facc15" stroke-width="2"/><text x="102" y="224" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">idle space</text><text x="298" y="186" font-size="15" text-anchor="middle" fill="#a9b7c6">what is tight</text><rect x="210" y="194" width="176" height="50" rx="6" fill="#3a2f0b" stroke="#facc15" stroke-width="2"/><text x="298" y="214" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">3 min, no signal</text><text x="298" y="234" font-size="15" text-anchor="middle" fill="#facc15">= 1,500 m blind</text></svg>
```

## The opening that goes wrong without anyone noticing
Bruno received the same brief about the bus. He is competent, and anyone listening from a distance thinks he is doing well.

**Bruno:** "How many concurrent users?"

**Tomás:** "I don't know. There are twelve thousand pupils."

**Bruno:** "I'll take a hundred thousand, to have some slack. Do you need high availability?"

**Tomás:** "I think so."

**Bruno:** "Ninety-nine point nine nine, then. Do you have a preferred cloud? Can the database be non-relational?"

**Tomás:** "You decide."

**Bruno:** "Great. I'll start with an event bus, to receive the positions in real time."

That was five questions in two minutes, and none eliminated anything. See what each one did.

- The first asked for a number nobody has, in a unit that only interests the person designing.
- The slack multiplied a known number by eight, and from there on nobody will remember that it was slack. Slack goes in at the end of the sum, with a name, not at the beginning.
- "High availability?" has only one polite answer. The number that came next was chosen by him, and it will be expensive.
- The last two are about the solution. Whoever brings the problem has no way of answering them, and "you decide" was the kind way of saying so.

What was missing was not knowledge. It was having two designs in mind. Bruno had one, from the first sentence, and the questions served to confirm it. If you recognise yourself in him, the repair fits in one line before you open your mouth: *if it is not what I have imagined, what else could it be?*

## The same opening, when the role is principal
Nair's questions would suit a senior. For a role above that, the person leading usually expects the problem to be seen as an organisation's decision too. The time is the same; the content of two questions changes.

**Nair:** "Who decides whether this app worked, and by looking at which number?"

**Tomás:** "The head of education. Today she looks at the number of complaints."

**Nair:** "Then I would propose another number from the start: how many minutes, on average, a child waits in the street. Complaints also fall when families give up complaining."

**Tomás:** "Makes sense. Anything more?"

**Nair:** "Has it been tried before?"

**Tomás:** "It has. A company did it, and it stopped when the contract ended. Nobody at the council knew how to maintain it."

*What died:* every design the council cannot maintain on its own. That answer is worth more than the sums of the next two minutes. It eliminates the bespoke piece, favours an ordinary text message in place of a dedicated app, and puts the handover to the local team inside the scope.

Three questions tend to do this work: who decides whether it worked, what has been tried already, and who looks after this two years from now. None is about technology, and all of them change the technology.

## What each question is worth, in money
Back to Samuel, now with a tool. The value of a question can be worked out before asking it, provided you have the designs, the costs and a guess about the answers.

Ronald Howard proposed this sum in 1966, in an article that opens with a criticism. Information theory measures how surprising an answer is, and ignores what is gained from it. For someone who decides, he argued, two things have to be joined: the uncertainty and the consequences [@howard1966].

The program compares two of Samuel's designs, everything in the fast class or the split between fast and cold. The prices are those of the first pass. Two new numbers come in, also invented: keeping the moving rule costs 15 thousand a month and, if old photos are opened every day, reading from the cold class is charged for. There are three things Samuel does not know yet: the retention period, how often photos are opened and the size of the peak.

```python rodar
from itertools import product
from math import log2

# (value, chance) of each answer we do not have yet
facts = {
    "retention": ((5, 0.5), (1, 0.5)),
    "access": (("rare", 0.7), ("daily", 0.3)),
    "peak": ((5, 0.5), (10, 0.5)),
}
names = list(facts)
RUNNING = 15_000  # monthly cost of the moving rule


def cost(design, world):
    total = 0.6 * 365 * world["retention"]
    if design == "all fast":
        return total * 100
    old = total - 54
    reading = 0
    if world["access"] == "daily":
        reading = 0.06 * 30 * 50
    return 54 * 100 + old * (20 + reading) + RUNNING


worlds = []
for combination in product(*facts.values()):
    chance = 1
    for _, p in combination:
        chance *= p
    values = [v for v, _ in combination]
    worlds.append((dict(zip(names, values)), chance))


def best(group):
    return min(sum(p * cost(d, w) for w, p in group) for d in ("all fast", "fast and cold"))


without_asking = best(worlds)


def value(questions):
    groups = {}
    for w, p in worlds:
        key = tuple(w[q] for q in questions)
        groups.setdefault(key, []).append((w, p))
    return without_asking - sum(best(g) for g in groups.values())


for name in names:
    bits = -sum(p * log2(p) for _, p in facts[name])
    worth = f"{value([name]):,.0f} a month"
    print(f"{name}: {bits:.2f} bit, worth {worth}")
both = value(["retention", "access"])
print(f"retention and access: {both:,.0f} a month")
```

Read the result twice.

**The question about the peak has the most surprise and is worth zero.** Before hearing the answer, 5 or 10 times are equally likely: a whole bit of information. And neither changes the design. Beatriz tested Samuel on exactly this, and he answered without redoing anything.

**The question about access surprises less and is worth more than the others.** Samuel already suspected that old photos were almost never opened. Even so, in the three cases in ten in which he would be wrong, the chosen design would cost much more. It was the first thing he asked.

**The values do not add up.** Separately, the two useful questions are worth 3,128 and 6,309. Together, 6,939. Once you know one, the other helps less. Howard's abstract points to the same phenomenon: eliminating several uncertainties at once can have a value different from the sum [@howard1966]. That is why the tenth question usually yields little, even when it is good.

Nobody does this sum in an interview. Do it once at home, with a case of your own, to train the eye. What you take into the room is the short version: *if the answer is A, what do I do? And if it is B?* When both lead to the same thing, the question can wait.

# linhas
## What each question eliminates
Samuel's sheet had six lines. The table below is the catalogue they came from. The middle column is the one that matters: it says why to ask. If, in your case, none of the answers touches the design, skip the row.

| Question | What it eliminates | If nobody knows, assume |
|---|---|---|
| What goes wrong today? | solutions to a problem nobody has | the verb in the brief is the aim |
| Who uses it, and when? | whole screens, channels and hours | one audience, in office hours |
| How many a day, and in what unit? | one machine or many | an order of magnitude from the size |
| How big is each one? | database or files | a similar case you have already seen |
| How long must it be kept? | type of storage and deletion routine | the period the sector's rule asks for |
| Who opens it later, and how often? | a fast tier for everything | access falls with age |
| How soon must it answer? | batch or immediate processing | what a person waits for without complaint |
| What is worse: late, wrong or stopped? | half of the consistency options | wrong is worse when there is money or safety |
| Which data is sensitive? | copies, regions and open access | everything that identifies someone is |
| What exists already and will not change? | designs that start from scratch | there is an old system in the way |
| How much can be spent, and who maintains it? | too many parts for the team | a small team |
| What is out of scope? | functions nobody asked for | only what the brief says |

Twelve rows do not fit in five minutes, and they are not meant to. **Choose four or five**: the first, the last and those that separate the two designs you have in mind. The last column exists so that a missing answer does not stop the conversation.

The list was put together for this lesson, from teaching experience. It is not a validated questionnaire, and the order is not compulsory.

## When a question is worth zero, with a proof
The first pass said that between 14 and 20 photos a second nothing changes. That can be turned into an exact criterion.

::: teorema Value of a question
Let $d \in \mathcal{D}$ be the designs, $\omega$ the state of the world, with known probabilities, and $c(d, \omega)$ the cost. A question $Q$ has answers $q$ with positive probability. Define the value of $Q$ as the fall in the lowest expected cost:
$$ V(Q) = \min_{d} E[c(d,\omega)] - \sum_q \Pr[q]\, \min_{d} E[c(d,\omega) \mid q] $$
Then $V(Q) \ge 0$. Moreover, $V(Q) = 0$ if, and only if, there is a design that is optimal for **every** answer.
:::
::: demonstracao
Let $d^*$ be a design that minimises the expected cost without the question. By the law of total expectation, $E[c(d^*,\omega)] = \sum_q \Pr[q]\, E[c(d^*,\omega) \mid q]$. For each $q$, $E[c(d^*,\omega)\mid q] \ge \min_d E[c(d,\omega)\mid q]$. Multiplying by $\Pr[q]$ and adding, $V(Q) \ge 0$.

If $V(Q) = 0$, the sum of these non-negative differences is zero and, since $\Pr[q] > 0$, each one is zero: $d^*$ is optimal for every $q$. Conversely, if some $d_0$ is optimal for every $q$, then $\sum_q \Pr[q] \min_d E[c(d,\omega)\mid q] = E[c(d_0,\omega)] \ge \min_d E[c(d,\omega)]$, which gives $V(Q) \le 0$. With the first part, $V(Q) = 0$. $\blacksquare$
:::

The second half is the one you use. **A question does not help you choose exactly when you would do the same thing with any answer.** It does not matter how technical it sounds.

The theorem has three hypotheses that life breaks. It supposes that the answer is true, that asking is free and that you have already listed the possible designs. Questions of zero value still serve to gain trust, to discover a design you had not imagined and to show respect for the problem. "Who suffers from this today?" almost never separates two designs, and I would ask it all the same.

## How many questions are enough, at best
::: teorema Limit of elimination
With $k$ yes or no questions, answered one after another, it is impossible to identify with certainty one among more than $2^k$ designs. With questions of up to $m$ answers, the limit is $m^k$.
:::
::: demonstracao
The sequence of answers determines what you conclude. There are at most $m$ answers at each step, even if the next question depends on the earlier ones, so there are at most $m^k$ sequences. If there were more designs than sequences, two of them would produce the same sequence, and you would have no way of separating them. $\blacksquare$
:::

The result is old and belongs to the same family as Shannon's measure of information, which the book by Provost and Fawcett presents to people choosing variables: the gain is how much uncertainty falls, on average, after the answer [@provost2013, p. 52-53]. Two practical readings:

- **Open questions yield more per minute.** "Is the peak high?" has two answers. "What is the peak, and when?" has hundreds. In five minutes, prefer those that give back a number or a story.
- **Cut down the middle.** A yes or no question yields the most when both answers are equally likely. "Is it for more than one city?" is good if you have no idea, and weak if the brief has already said "national".

Children learn this gradually. In guessing games the youngest ask about an object, "is it the apple?", and with age they come to ask about a feature, "is it a fruit?" [@ruggeri2021]. The authors recall that the specific question also has its place: when one hypothesis is far more likely than the others, it informs more. In an interview case, the apple version is "do you use such and such a product?". Ask it only when you have a strong reason to expect a yes.

## The napkin, with the shortcuts and the error of each
The sum has to fit into speech. These shortcuts trade precision for speed, and the third column says how much.

| Instead of | Use | The error it causes |
|---|---|---|
| 86,400 seconds a day | 100 thousand | the rate comes out 14% lower |
| 365 days | 400 | the total comes out 10% higher |
| 5 years, 1,825 days | 2 thousand | the total comes out 10% higher |
| 1 a second | 100 thousand a day | 16% higher |
| 1 MB a second, all day | 100 GB a day | 16% higher |
| 1 Mbit a second, all day | 10 GB a day | 7% lower |

With them, Samuel's sum goes like this: 30 thousand times 8, 240 thousand photos. Over 100 thousand, 2.4 a second; times 5, 12. The exact value is 13.9. And 240 thousand times 2.5 MB is 600 GB a day; times 2 thousand days, 1,200 TB, against 1,095. **None of these errors changes the design**, and that is what authorises the shortcut.

Say the shortcut out loud: "a day has almost a hundred thousand seconds". The person leading can follow, and the rounding stops looking like a mistake.

## Where to get the peak from
The peak multiplier is the most invented number in any interview. "Five times the average" comes out with no origin. It can be derived from a question that whoever brings the case knows how to answer: **what part of the day's work happens in which hours?**

If a fraction $p$ of the day's volume falls in $h$ hours, the rate in those hours is
$$ \frac{p\,V}{h} \div \frac{V}{24} = \frac{24\,p}{h} $$
times the day's average. The volume $V$ drops out of the sum.

| What the person tells you | Multiplier |
|---|---|
| "almost all in office hours": 90% in 10 hours | 2.2 |
| "half of it at lunchtime": 50% in 2 hours | 6 |
| "everyone at eight": 80% in 1 hour | 19 |
| "the sale opens and it's gone": 100% in 10 minutes | 144 |

```svg alt="Bars on a logarithmic scale with the peak as a multiple of the average: office hours 2.2; lunchtime 6; everyone at eight 19; flash sale 144." legenda="The size of the service appears nowhere. What makes the peak is people's habits. The scale is logarithmic: each step multiplies."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="12" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">peak, times the day's average</text><text x="12" y="53" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">office hours</text><rect x="12" y="59" width="49" height="14" rx="4" fill="#f472b6"/><text x="69.10821887774702" y="72" font-size="16" text-anchor="start" fill="#f472b6" font-weight="700">2.2</text><text x="12" y="97" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">lunchtime</text><rect x="12" y="103" width="112" height="14" rx="4" fill="#f472b6"/><text x="131.59781189749486" y="116" font-size="16" text-anchor="start" fill="#f472b6" font-weight="700">6</text><text x="12" y="141" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">everyone at eight</text><rect x="12" y="147" width="183" height="14" rx="4" fill="#f472b6"/><text x="203.39121572062132" y="160" font-size="16" text-anchor="start" fill="#f472b6" font-weight="700">19</text><text x="12" y="185" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">flash sale</text><rect x="12" y="191" width="310" height="14" rx="4" fill="#f472b6"/><text x="329.53947742254616" y="204" font-size="16" text-anchor="start" fill="#f472b6" font-weight="700">144</text></svg>
```

The people who carry out inspections for Campo Firme work in the daytime. If 90% of the photos arrive in ten hours, the multiplier is 2.2, not 5. Samuel's guess was generous, and the slack did no harm, because nothing was tight there. In the bus case the alerts are concentrated: if half of the day's 24 thousand alerts go out within an hour, that is 12 times the average and, even so, little more than three a second.

The formula gives the average **inside** the window. Within the busy hour some seconds are still worse than others, and how much that weighs depends on the size of the window, as [aula:ordemgrandeza] shows. For the five minutes, state the window as well: "a peak of six times, at lunchtime".

## The sum done backwards
Estimating the load and comparing it with the limit is the common path. The reverse is often faster: start with the limit, work out **what value would break it** and ask only which side reality is on.

In the challenge of the first pass, Samuel could have asked "how long does each upload take?" and heard "it depends". The backward sum starts from the server that takes 200 open uploads and from 14 arrivals a second: $200 / 14 \approx 14$ seconds. The question becomes "do uploads take longer than fourteen seconds?". Anyone who has been out to the fields answers without measuring anything: "much longer, on a rainy day".

The method has three advantages. The question becomes a yes or no one, and someone who does not know the number usually knows the side. The answer arrives already tied to a decision. And you avoid the false precision of carefully estimating something that is far from the limit.

It also shows when a number is worth fighting for. In Samuel's case, the choice between one place and two flips at 242 TB. Divided by 0.6 TB a day, that is about 400 days. "Is retention longer than a year and a month?" settles the whole choice. **Five years, seven or ten give the same design**; one year does not.

## Start with one machine
A third sum saves a great deal of conversation: **does this fit on a single machine?** The design script published by Google's reliability team first asks whether the design is possible without worrying about limits, then whether it can be improved, and only then moves on to increasing the load and distributing it [@google2018]. Their worked example does this with the sums in view.

For the five minutes, the short version is to compare three numbers from the case with three sizes.

| What to compare | Serra Clara | Campo Firme |
|---|---|---|
| Data that must be at hand | position of 300 buses: 30 KB | inspection records, without the photos: about 20 GB a year, at 2 KB each |
| Arrivals a second at the peak | 30 | 14 |
| Total stored | 43 MB a day | 1,095 TB |

In both cases the first two rows fit on a modest machine. On the third, only Serra Clara fits. That already gives the shape of the design: a small service in both, and a separate place for the photos in one of them.

Fitting on one machine does not mean using only one. Serra Clara may want two, so that maintenance on one does not leave children without an alert. The difference is that the second machine comes in because of **failure**, not volume, and you know how to explain why.

## The error range, said in one sentence
A number without a range sounds like certainty. A range without a number sounds like evasion. The format that fits in the conversation has three pieces: **value, give or take, and what that does not change**.

"About a thousand terabytes. It could be half or double. In all three cases the design is the same."

Where does "half or double" come from? The errors of a product combine in squares, with the proof in [aula:ordemgrandeza]. The program applies the formula to Samuel's sheet, with error factors he would declare.

```python rodar
from math import exp, log, sqrt

# central value and 90% error factor of each number
numbers = {
    "inspections a day": (30_000, 1.2),
    "photos per inspection": (8, 1.25),
    "MB per photo": (2.5, 1.6),
}
DAYS = 5 * 365

centre = DAYS / 1e6
for value, _ in numbers.values():
    centre *= value
squares = {n: log(f) ** 2 for n, (_, f) in numbers.items()}
factor = exp(sqrt(sum(squares.values())))

print(f"centre {centre:.0f} TB, factor {factor:.2f}")
print(f"range {centre / factor:.0f} to {centre * factor:.0f} TB")
for name, q in squares.items():
    print(f"{name}: {q / sum(squares.values()):.0%} of the doubt")

# above how many TB splitting into two classes pays off
flip = 54 + 15_000 / (100 - 20)
print(f"the design flips at {flip:.0f} TB")
```

It is from 631 to 1,900 TB. What turns that into a decision is the last line. With the invented costs of the previous program, splitting into two classes pays off above 242 TB. **The whole range is on the same side of the flip**, so nobody needs a better number in order to choose. If the flip were at 1,500 TB, the honest answer would be another: "the sum does not decide; I need to measure the size of the photos, which accounts for almost three quarters of the doubt".

```svg alt="Logarithmic ruler from 100 to 10,000 terabytes. The design flips at 242. The estimate ranges from 631 to 1,900, centred on 1,095, entirely to the right of the flip." legenda="The blue bar is the 90% range. The yellow line is where the choice changes. As long as the bar does not touch the line, improving the sum does not improve the decision."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><rect x="30" y="70" width="65" height="70" fill="#2a2033"/><rect x="95" y="70" width="275" height="70" fill="#10302a"/><path d="M30 140H370" stroke="#94a3b8" stroke-width="2"/><path d="M30 135V146" stroke="#94a3b8" stroke-width="2"/><text x="32" y="164" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><path d="M200 135V146" stroke="#94a3b8" stroke-width="2"/><text x="200.0" y="164" font-size="15" text-anchor="middle" fill="#a9b7c6">1,000</text><path d="M370 135V146" stroke="#94a3b8" stroke-width="2"/><text x="362" y="164" font-size="15" text-anchor="middle" fill="#a9b7c6">10,000</text><path d="M95 44V140" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><text x="95.24861221667328" y="34" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">the design flips: 242</text><rect x="166" y="98" width="81" height="18" rx="5" fill="#6aaeff"/><circle cx="207" cy="107" r="6" fill="#0f1419"/><text x="166.00499107150284" y="90" font-size="15" text-anchor="middle" fill="#e6edf3">631</text><text x="247.3881121619809" y="90" font-size="15" text-anchor="middle" fill="#e6edf3">1,900</text><text x="206.70040025994334" y="132" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">1,095</text><text x="62.62430610833664" y="187" font-size="15" text-anchor="middle" fill="#c084fc">one place</text><text x="232.62430610833664" y="187" font-size="15" text-anchor="middle" fill="#34d399">two places</text><text x="200" y="214" font-size="15" text-anchor="middle" fill="#a9b7c6">TB stored, logarithmic scale</text></svg>
```

## In an addition, only the large part deserves care
Not every sum is a product. The space of an inspection is the photo, plus the thumbnail, plus the record. Here the errors behave differently, and the difference is in your favour.

::: teorema Error of an addition
If $X = X_1 + \dots + X_n$, with $X_i > 0$ and $m_i / f \le X_i \le m_i f$ for every $i$, then $\sum m_i / f \le X \le f \sum m_i$. An addition of positive parts never has an error factor greater than that of its worst part.

Moreover, if one part is left out and it is worth at most a fraction $\varepsilon$ of the others added together, the total without it is wrong by a factor of at most $1 + \varepsilon$.
:::
::: demonstracao
Add the inequalities $m_i/f \le X_i \le m_i f$ over $i$ and factor out $f$. For the second part, let $S$ be the sum of the others and $x \le \varepsilon S$ the one left out; then $S \le S + x \le (1+\varepsilon) S$. $\blacksquare$
:::

A photo of 2.5 MB, a thumbnail of 0.15 MB and a record of 2 thousand bytes. You can be wrong about the record by ten times: the total does not notice. Spending twenty seconds estimating the record is spending time on the part that does not decide.

The opposite also holds, and it is the most expensive mistake of the five minutes. **What multiplies cannot be forgotten.** Three copies of the data triple everything; Samuel's sum did not include them. He should say: "that is one copy; with three, it is three petabytes, and the design stays the same". Before closing the sum, ask yourself whether a part or a multiplier is missing. The second question is the one that matters.

## A five-minute script, with lines
| Minute | What to do | Line that opens it |
|---|---|---|
| 1 | aim and pain | "What goes wrong today? What would be worse: late or wrong?" |
| 2 | limits | "I assume this and this are out. Do you agree?" |
| 3 | volume | "How many a day, of what size, and is that measured?" |
| 4 | the sum that presses | "The arrivals are small. Let me see where else it hurts." |
| 5 | hand back and confirm | "What I understood is this. What else should I know?" |

The script shrinks and stretches without losing its order.

- **In one minute:** "I understood that it is for this. I assume this volume and this period. If either is wrong by ten times, interrupt me." Then draw.
- **In two:** the pain, the limit and one sum said out loud.
- **In fifteen**, at the start of a real project: the same sequence, with the people who use it, pay for it and run it in the room. The fourth minute becomes five, because there each person knows a different limit. Invite whoever will answer the telephone when it goes wrong; they are the one who knows last year's worst day.

The one-minute version is the most useful at work. It fits at the start of any meeting to which someone has already come with the solution.

The fifth minute is the one most often skipped. Muneera Bano and colleagues followed 28 groups of master's students conducting their first requirements interview with a customer played by a member of staff. They found 34 kinds of mistake. The three most frequent were asking vague questions, which happened in 21 of the 28 groups, ending the interview badly and not building a relationship with the person [@bano2019, p. 11-12]. Ending badly, there, means finishing without summarising what was understood. The authors observe that the summary often prompts further clarification from the customer [@bano2019, p. 29].

Thirty seconds are enough: aim, limit, number, pressure. "Keep inspection photos for five years for when there is a dispute. Editing and recognising pests are out. It is 14 a second at the peak, no problem, and a petabyte almost nobody opens, which is the problem. What else should I know?"

## In what order to ask, if only two fit
The value of a question depends on those you have already asked, as the program showed. That gets in the way of the obvious recipe, "ask the most valuable first". Think of three questions. The first, on its own, is worth 10. The second and third are worth 4 each, but only when asked together do they reveal something worth 15. Someone who picks the best question each time starts with the first and ends with 14. Someone who looks at pairs would ask the second and the third, and have 15.

With half a dozen questions one could test every combination on a computer. In the room, two rules come close:

1. **The question that opens others comes before the one that closes.** "What goes wrong today?" changes the value of all the following ones. "What is the file size?" changes the value of none.
2. **Between two that close, first the cheaper to answer.** The one the person knows by heart costs five seconds. The one that means consulting somebody becomes an assumption on the spot, and you can already move on.

The numerical example is invented to show that the problem exists. We know of no measurement of how much is lost by asking in the wrong order in an interview.

## The sheet, with three columns
Take notes while you ask. Three columns separate what must not be mixed.

| They said | We agreed | I assume |
|---|---|---|
| 30 thousand inspections a day | no photo editing | peak of 5 times the average |
| 8 photos, 2.5 MB each | no pest recognition | one copy in the sum; three in the design |
| 5-year retention; old photos almost never opened | | the budget of a medium-sized company |

Courtney Schriek's thesis, at Utrecht, gives a reason for the column to exist on paper, not in memory. Six student groups designed with cards that reminded them to question assumptions, risks and trade-offs; another six, without them. Those with the cards identified more assumptions, a significant difference [@schriek2016, p. 37]. A physical reminder was enough to change what was said. The empty column plays that part: it looks at you.

Point to the third column when you change subject. It is what allows you, at minute 30, to answer "that was there as an assumption; let's change the number". Without the column, the same scene sounds like a mistake.

# quebre
## The same brief, the opposite design
Mixing up megabytes and megabits breaks the sum. There is a more expensive mistake: doing the right sum about the wrong use. A public case shows the size of the difference.

In 2010, engineers at Facebook described Haystack, the system that stored the network's photos. The brief would fit in the same sentence as the insurer's: keep the photos. The numbers were others. More than 260 billion images, 20 petabytes, a billion new photos a week, adding up to 60 terabytes, and more than a million images served per second at the peak [@beaver2010, p. 1].

Do the division: 60 terabytes over a billion gives 60 KB per photo, forty times less than the inspector's. What was tight there was not space. Each read needed several trips to the disk to find out where the photo was, before reading the photo. The authors say that this search for metadata was the bottleneck. And access to old photos, although each was seen little, added up to a significant part of the traffic [@beaver2010, p. 1-2].

| | Fictional insurer | Social network, 2010 |
|---|---|---|
| Size of a photo | 2.5 MB | about 60 KB |
| Reads at the peak | almost none | more than 1 million a second |
| Old photos | asleep | add up to much access |
| What is tight | idle space | disk trips per read |
| The design that follows | a cold class for the old | the whole index in memory |

Copying the network's design for the insurer would mean paying for speed on photos nobody opens. Doing the opposite would bring the network down. **The two questions that separate the cases fit in ten seconds:** who opens them later, and how many times?

The comparison belongs to this lesson. The network's system has changed since then; the text is worth reading for the reasoning it records, not as a current portrait.

## A vague question gives back a vague answer
In the study by Bano and colleagues, assessors noted examples of questions the customer could not answer. Among them, what the impact of the project on the business was, and what the major constraints were [@bano2019, p. 13]. Notice that these are legitimate questions. The defect is asking for a synthesis the person has never made.

| Vague | What it receives | Replace with |
|---|---|---|
| "What are the non-functional requirements?" | silence, or "it has to be fast" | "If it takes ten seconds, does anyone give up?" |
| "Does it need to scale?" | "yes" | "What was the worst day last year?" |
| "Are there any constraints?" | "the usual" | "What exists already and cannot change?" |
| "How critical is it?" | "very" | "If it stops on a Tuesday at ten, who rings whom?" |
| "Is it secure?" | "of course" | "Who must never see this?" |

The right-hand column has a pattern: it asks for a fact, a day, a person. Whoever brings the case has memories, not categories. Turning the memory into a requirement is your job.

## The misunderstanding nobody notices
Asking clearly does not protect you from understanding wrongly. Alessio Ferrari, Paola Spoletini and Stefania Gnesi conducted 34 simulated requirements interviews and classified the ambiguities. The most dangerous one they call undetected incorrect disambiguation: the listener understands one thing, finds it reasonable and moves on.

Their example is a customer who wanted an automatic baby swing and said that her daughter was soothed by the novelty of the movement. The analyst understood a change of frequency and did not ask. Later, from the description of the screen, he found out that she meant direction [@ferrari2016, p. 16 of the manuscript].

The other side of their finding is optimistic. When ambiguity appears and someone stops at it, what often comes out is knowledge the person had and had not told [@ferrari2016, p. 1 of the manuscript]. So when a word in the brief admits two meanings, do not choose in silence. "Does *keep* mean being able to open it at once, or being able to retrieve it if someone asks?" In a case about photos, that word is worth a petabyte of difference.

::: exemplo Three meanings of "real time"
"The dashboard has to be in real time." It may mean: updated before the nine o'clock meeting; updated while I look; or able to trigger an action with nobody looking. Those are three systems. The question that separates the three: "what does somebody do, and how soon, when the number changes?".
:::

## Eight photos is an average, and an average sends no photos
"Each inspection has eight photos." For space, the average is the right number: 30 thousand times 8 gives the total, even if no inspection has exactly eight. For everything that happens to **one** inspection, it misleads.

Suppose nine in ten inspections have three photos and one in ten has fifty-three. The average is eight: $\text{0.9} \times 3 + \text{0.1} \times 53 = 8$. The space is the same as in Samuel's case. But the person with fifty-three photos and a weak signal spends, at four seconds a photo, three and a half minutes standing on the road. The design needs to accept an interrupted upload, and the average did not say so.

The question that avoids the stumble takes three seconds: "**and in the normal worst case, how many?**". "Normal" matters. The absolute record may be a data entry error. The normal worst case is what somebody faces every week. When to use an average, a median or an extreme in a sum is in [aula:ordemgrandeza].

## "Five years" is also a question about people
Samuel heard "keep for five years" and did the space sum. There was another question there: keep **what**, about **whom**, and what happens on the day after the period ends.

An inspection photo shows the crop, and may show the house, the car's number plate, the person who signed. Under the Brazilian data protection law, personal data must be deleted once processing ends, with exceptions that include complying with a legal or regulatory obligation [@lgpd, art. 16]. So the period presses from both sides. Keeping less than the sector's rule is a problem. Keeping more, with no reason, may be one too.

That changes the design in the first minutes: the deletion routine stops being an operational detail and becomes a box, with an owner. And it puts to better use the sentence "I'll keep everything, because space is cheap". Cheap for whoever pays for the disk; the risk stays with the person in the photo.

This is not legal advice. In the interview, what is expected is that you raise the question, say what you would assume and whom you would consult. The lesson [aula:regula60] shows how to do this in one minute.

## Stopping too early has rules of its own
When does a person decide that they have asked enough? Mitzi Pitts and Glenn Browne studied 54 practising systems analysts in a laboratory. They used different stopping rules, experience influenced which one, and the choice affected the quantity and completeness of the requirements obtained [@pitts2004].

In five minutes, the rule almost everyone uses without noticing is "I can already draw something". It stops at the first possible design, not at the first chosen one. Two better rules, proposed by this lesson:

- **Stop when two answers in a row do not touch the design.** They tell you that you have begun asking about what does not decide.
- **Stop when the next question depends on something only the drawing shows.** Then it is time to draw and come back.

And one stop that is not negotiable: the clock. At the end of the fifth minute, what is missing becomes a written assumption.

## Asking can also silence
The opening conversation has an asymmetry. The person leading knows the answer they expect; the person asking risks looking unprepared. Some people learned, elsewhere, that asking is admitting they do not know. Others grew up hearing that asking is what competent people do. Neither attitude measures the ability to design.

If you lead, one sentence at the start changes the game for everyone: "the brief is incomplete on purpose; the questions count". Saying it to some people and not to others is what creates unfairness.

If you are the candidate and hear "you decide" to every question, that is an answer too. Decide, say why and move on: "I decide on five years, because of claim disputes; with one year, I would simplify like this".

## If you are the one leading
Whoever writes the brief decides which questions are possible. A good case for assessing the opening has four properties, which follow from what this lesson has shown.

1. **Two defensible designs, separated by a fact that is not in the text.** If there is only one good design, you measure memory. Write the fact on a card: "old photos are almost never opened". If the person asks, answer. If they do not, note it.
2. **A number that does not matter.** Include a striking figure that changes nothing, and see whether the person notices. It is not a trap if you accept their saying "that does not change the design".
3. **Ready answers for some fifteen topics.** Without them, the first candidate receives one case and the last receives another, because you keep improving the answers. Comparing people depends on their having heard the same thing; the full argument is in [aula:contratar].
4. **An honest "I don't know".** Decide beforehand what your character does not know. Real life has that, and what the person does with the "I don't know" informs more than the question.

Avoid letting slip a number of your own to help. The experiment by Aranda and Easterbrook showed how far a guess by someone who does not know the subject shifts the estimate of someone who does [@aranda2005, p. 5]. Your guess, coming from the person who gives the mark, has reason to shift it even more. That last part is our inference.

And count questions by what they eliminate, not by how many there are. A person who asked three and killed two designs opened the case better than another who asked twelve.

## Language models skip the opening
Anyone who uses a coding assistant has seen the scene: the request was incomplete, and a whole program came back all the same. Sanidhya Vijayvargiya and colleagues measured this by removing information from real programming tasks. The models assessed tended not to ask unless instructed to, and most did not distinguish well between a complete request and an incomplete one. When they did ask, they recovered a good part of what was missing, with a gain of up to 74% over not interacting [@vijayvargiya2025, p. 1-2]. Another assessment, with eleven agents, found the same kind of gap, with particular difficulty over ambiguous terms [@li2026, p. 2].

Models change fast, and these numbers will age. What remains is the reason for keeping the opening with you. If you use an assistant to practise, ask it to **ask questions before answering**, and compare its list with yours. If you use one to design, the three-column sheet is the best start to a request you can give it.

## When not to open like this
- **The brief is already a page long.** Read out what you understood and ask only about what contradicts or is missing.
- **The problem is a decision, not a system.** "Do we migrate or not?" asks for criteria and consequences. The volume sum comes later, if it comes.
- **It is a real emergency.** With the system down, the first question is what is broken now, and the second is what changed. [aula:primeirahora] deals with that.
- **The person wants to see you draw.** State three assumptions in thirty seconds, draw, and ask through the drawing.

# agora
::: exercicio Warm-up
In your head, with the shortcuts in the table: an app for a street market receives 2 million product photos a day, at 200 KB each, and keeps them for a year. Give the average rate, the space and the error the shortcuts caused.
:::
::: solucao
Rate: 2 million over 100 thousand is 20 a second. The value with 86,400 is 23.1; the shortcut was 14% too low. Space: 2 million times 200 KB is 400 GB a day. Times 400 days, 160 TB; with 365, 146 TB, and the shortcut was 10% too high.

State the two things the sum left out: copies and peak. With three copies, close to half a petabyte.
:::

::: exercicio Who dies with each answer
Brief: "Store the medical images of the city's clinics." You have two designs in mind: (A) everything in one central place; (B) each clinic keeps its own, with a central index. Write three questions that separate A from B and one that does not, and say why.
:::
::: solucao
**They separate:**

1. "How often does one clinic open an image made at another?" If it is every day, A. If it is rare, B stays alive.
2. "What is the internet like at the clinics?" If it is poor, sending heavy images to the centre holds up appointments, and B wins.
3. "Who answers for it if an image disappears?" If each clinic answers for its own, B matches the responsibility; if it is the council, A.

**It does not separate:** "how many images a day?". Volume sizes both in the same way. It becomes worth asking again later, to know how much disk to buy. Nor does "is the data sensitive?" separate them. It is, in both. That creates obligations for A and for B, and does not choose between them.
:::

::: exercicio The sum done backwards
A parking ticket service runs on a database that takes 400 writes a second. The city has 60 thousand paid spaces. You do not know how many times a day each space changes cars. (a) What turnover would break the database, supposing that half of the changes happen within 2 hours? (b) What yes or no question would you ask?
:::
::: solucao
(a) With turnover $g$, there are $\text{60,000}\,g$ writes a day, half of them in 7,200 seconds: $\text{30,000}\,g / \text{7,200} \approx \text{4.17}\,g$ a second. The limit of 400 is reached at $g = 96$ changes per space per day. If each change makes two writes, one in and one out, it is 48.

(b) "Does any space change cars more than forty times a day?" Nobody needs to consult a report: it does not. The database leaves the list of worries in ten seconds, without anyone having estimated the turnover. The next question goes elsewhere, such as what happens when the driver's phone has no signal.
:::

::: exercicio Product or addition
The daily space of a recorded lessons service is: lessons a day (500, error factor 1.3) times minutes per lesson (50, factor 1.2) times MB per minute (15, factor 2), plus the subtitles, at 40 KB per lesson (factor 5). What are the centre and the factor, and where would you spend a minute of investigation?
:::
::: solucao
The product gives $500 \times 50 \times 15 = \text{375,000}$ MB, or 375 GB a day. The factor is
$$ \exp\sqrt{(\ln \text{1.3})^2 + (\ln \text{1.2})^2 + (\ln 2)^2} \approx \text{2.15} $$
The subtitles add $500 \times 40$ KB, 20 MB. Even wrong by five times they would be 100 MB, less than 0.03% of the total: by the theorem on additions, the factor changes by less than $\text{1.0003}$. The doubt lives in MB per minute, which accounts for $(\ln 2)^2 / (\text{0.069} + \text{0.033} + \text{0.480}) \approx 83\%$ of the squared error. Ask for the video resolution.
:::

::: exercicio More information, less value
Show with an example that one question can give more bits of information than another and be worth less. Then say in which case the two measures always agree.
:::
::: solucao
The program in the section "Watch it unfold" is one example: the peak gives 1 bit and is worth zero; access gives 0.88 bit and is worth 6,309.

A minimal one: two designs and two independent facts. The first fact is heads or tails, and enters no cost. The second has probability 0.1 and, when it occurs, makes the second design cost 100 less than the first; when it does not, it makes it cost 1 more. The first question gives 1 bit and is worth 0, because the same design is optimal with any answer. The second gives $-\text{0.1}\log_2 \text{0.1} - \text{0.9}\log_2 \text{0.9} \approx \text{0.47}$ bit. Without asking, the second design has relative cost $\text{0.1}\times(-100) + \text{0.9}\times 1 = -\text{9.1}$ and is chosen. By asking, you avoid paying 1 in 90% of cases: the value is 0.9. Fewer bits, more value.

The two agree when the aim **is** the information. Dennis Lindley proposed Shannon's measure for comparing experiments in which one wants to know the world, not to decide something [@lindley1956]. If the cost is logarithmic, that is, if you pay $-\log_2$ of the probability you had given to the true state, the fall in expected cost is the reduction in entropy itself. Outside that, information and value are different things.
:::

::: exercicio The case with no answers
You ask three times, and the person leading answers "whatever you think best". Three of the five minutes remain. Write what you say, in up to six sentences, for the brief "a queue ticket system for the neighbourhood health centre".
:::
::: solucao
"I will assume, and say what would change. I assume one health centre, with some 300 people a day and half arriving in the first hour: that is 150 an hour, one every 24 seconds, and any computer can take it. What is tight, then, is working when the internet goes down, because the queue is still there. I assume there is priority by law and by severity, and that nursing staff decide severity, not the system. If it is fifty centres with a single queue, the design changes and I come back here. I start with what happens without internet."

Six sentences, four labelled assumptions, one sum, one pressure and one trigger. Notice that the sum served to take volume off the table in one line.
:::

::: exercicio Qualifying level: the opening meeting
A fictional credit cooperative wants "an app for renegotiating debts". In five minutes you heard:

- The commercial director: "it's about 200 thousand members in arrears; we want to recover 30%".
- The customer service manager: "today we get 400 calls a day, and half are to find out the amount of the debt".
- The data person: "the records have 60 thousand active arrears; the 200 thousand is since 2019, counting those who have already paid".
- Legal did not come.

There are three designs on the table: (A) a complete app with automatic offers; (B) a page that shows the amount of the debt and books a conversation; (C) correct the records first. Say (a) what the numbers say, (b) which two questions you would ask now and what each answer eliminates, (c) where you would start and what would change your mind. One page.
:::
::: solucao
**One defensible solution, with the criteria at the end.**

*(a)* The 200 thousand and the 60 thousand do not contradict each other: they measure different things. The number that sizes today's problem is 60 thousand; the other is historical. The director's would pull everything upwards if I wrote it down first. The calls are the figure closest to the pain: some 200 a day only to find out the amount. In 20 working days that is 4 thousand a month, at most 7% of the 60 thousand, if each person calls once. Most of those who owe are not calling, and I do not know why. No volume sum presses: 60 thousand people in a month is fewer than two a minute.

*(b)* First: "when people know the amount, what stops them paying?". If it is not having the money within that term, B alone does not solve it, and what is left is A or a change of policy. If it is not knowing the amount or being ashamed to call, B solves a good part and A is excessive. Second: "out of every hundred amounts in the records, how many are wrong?". If it is many, showing the wrong amount to someone who owes is worse than not showing it: A and B die until C has moved forward. If it is few, C can go on in parallel.

*(c)* I would start with a sample of a hundred records checked by hand, which takes a day or two, and by listening to ten members. With good records, B. I would not propose A without legal: an automatic debt offer has rules on information, consent and data processing that nobody in the room has confirmed. I would change my mind if the conversation showed that the obstacle is the repayment term, because then the app is not the problem.

**Marking criteria.** More credit goes to those who (1) notice that 200 thousand and 60 thousand have different definitions; (2) ask questions in which each answer eliminates a design, and say which; (3) note legal's absence and treat it as an assumption, not as permission; (4) use the sum to take volume off the table; (5) remember that on the other side there are people in debt, and ask about them. Those who calculate servers lose credit. Starting with the whole of C is also defensible, if the answer explains how long it takes and what the cooperative does while it waits.
:::

## A small piece of research that fits in a semester
**Question.** Does bringing a list of twelve ready-made questions change the quality of those a person asks in the five minutes?

**Basis.** People assess questions better than they invent them, in a game [@rothe2018, p. 84]. We looked for the same test with architecture cases and did not find it, which does not prove that it does not exist.

**Method.** Thirty people, two fictional cases of equal difficulty, random order. In one of the cases the person receives the list; in the other, not. Whoever answers follows a script with ready answers for each topic, so that nobody gains by luck.

**Measure.** Before the test, three specialists write four possible designs per case and mark, for each answer in the script, which designs it eliminates. Each person's mark is the number of designs eliminated in five minutes.

**Analysis.** Since each person does both cases, compare the difference within the person. Report also the time spent reading the list: if it eats up two minutes, the list got in the way.

**Threats.** The list may teach in the first case and help in the second; that is why the order is random, and it is worth showing the result of the first alone. The mark depends on the designs the specialists imagined. And a question that discovers a new design, the best of all, scores nothing in this scheme. Note those cases separately.

# lembrar
## What is firm and what is practice
**Proved, with the hypotheses stated:** a question has no value for the choice exactly when the same design is best with any answer. With $k$ yes or no questions, no more than $2^k$ designs can be separated. In an addition of positive parts, the error factor does not exceed that of the worst part.

**Measured, with limits:** people recognise good questions better than they produce them [@rothe2018, p. 84]. A guess heard beforehand shifts the estimate, even for people with experience [@aranda2005, p. 5]. Those who are starting to conduct requirements interviews ask vaguely and finish without summarising [@bano2019, p. 11-12].

**Teaching practice:** the list of twelve questions, the three-column sheet, the minute-by-minute split.

::: debate Ask a lot or draw soon?
**Ask.** The right answer to the wrong question, the error of the third kind that Kimball named [@kimball1957], is the hardest to repair at the end.

**Draw soon.** Some questions only appear because of the drawing. Someone who insists on closing the scope before sketching the first box may spend the five minutes on what does not decide.

A review of studies on requirements elicitation helps little to break the tie: it found that interviews, preferably structured, are among the most effective techniques, and that showing intermediate representations during the conversation had no significant positive effect. The authors themselves warn that the studies have hardly been repeated and that the conclusions are provisional [@davis2006]. Our reading: five minutes of questions, an ugly drawing and a second round of questions. The mistake is choosing one of the two and never going back.
:::

::: debate Information or decision?
Lindley measured the value of an experiment by the uncertainty it removes, for cases in which the aim is to know [@lindley1956]. Howard argued that, in order to decide, the measure has to include what is at stake [@howard1966].

In an interview you do both. You need to understand the world of whoever brings the case, and you need to choose. It is the proportion that matters: one question for understanding at the beginning and one at the end, and in between those that decide.
:::

## Open problems
::: aberto Teaching someone to ask better
Bano and colleagues followed three interviews in a row by the same groups, with feedback between them. People went on having difficulty in formulating questions, in not forgetting topics and with the order [@bano2019, p. 1]. What does teach, then? *How to investigate:* compare three forms of training with the same load (more interviews, analysis of one's own recordings, exercises in listing designs before asking) and measure how many designs each question eliminates. *Threat to validity:* whoever plays the customer also learns from the repetitions. *What would change the conclusion:* if listing designs beforehand were enough to improve the questions, the problem would not be one of conversation but of repertoire.
:::

::: aberto Knowing that information is missing
The coding agents assessed in 2025 and 2026 had difficulty in noticing that a request was incomplete [@vijayvargiya2025, p. 8; @li2026, p. 2]. Noticing the gap comes before asking well, and that holds for people too. *How to investigate:* give people and agents the same briefs, half of them complete and half with one decisive piece of information removed, and measure who notices the difference. *Threat:* knowing that half are incomplete already teaches suspicion. *What would change the conclusion:* if specialists also failed half of the time, the prepared list would stop being a beginner's support and become everyone's equipment.
:::

## For Monday
1. Choose a system you know and write two different designs for it. Then write three questions that separate the two.
2. Practise the napkin shortcuts until you can say the sum without paper: a hundred thousand seconds in a day, four hundred days in a year.
3. At the next project meeting, use the three-column sheet. At the end, read out the third column and see who disagrees.
4. Replace "anything else?" with "what else should I know?" for a week, and count what comes up.
5. When you hear a number, ask whether it is measured or an impression.

## What to take to a panel
Arrive with four or five questions that kill designs. Say what is out of scope before they ask. Do the first sum to take the obvious off the table and the second to find what is tight. Give the range along with the number, and say at what value you would change your mind. Keep the assumptions in a column of their own. And close the fifth minute by handing back what you understood: if you heard wrongly, that is where it is still cheap to put right.
