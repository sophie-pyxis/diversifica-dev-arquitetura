# ideia
## A well-restrained agent can still be wrong
The first pass built the controls: the agent reads and proposes, a person decides, the dangerous tool does not exist, and every step goes on the record. Its tests prove that the agent cannot **do** what it must not. The other half is missing: is its proposal any good? And who is authorised to say so?

::: definicao Readiness of an AI workflow
A workflow is **ready for a stage** when three things exist at the same time: a measure of the error that matters most, taken in conditions similar to those of use; a target written **before** the measure; and a person with authority who accepts, in writing, the error that remains. If any one is missing, the answer is "not yet".
:::

Notice the phrase "for a stage". Readiness is not a quality of the model. The same model may be ready to work in silence and far from ready to decide alone.

The AI risk management framework from NIST, the United States standards institute, has parts for all three. It asks for performance demonstrated in conditions similar to those of use, with documented measures [@nist1001, p. 29]. It asks that somebody determine whether the system does what it set out to do and whether its use should proceed [@nist1001, p. 32]. And it says that executive leadership takes responsibility for decisions about the risks [@nist1001, p. 23]. What it does not give is the number: it states that it does not prescribe risk tolerance [@nist1001, p. 7]. Your organisation writes the number. That is where technique meets politics.

## The case: the message that could not wait
Leave the bank. Águas da Serra Clara is a fictional water company, and all its numbers are invented. It receives 300 messages a day. Twenty-two people read each one and choose the queue: bill, no water, ordinary leak or **risk**. Risk means water near electricity, sewage inside the home, water that smells of chemicals. It is close to 2% of messages, about six a day. A risk message in an ordinary queue waits until the next day.

The proposal is an agent like the one in the first pass: it reads the message, consults the guide, proposes the queue. Four people have something to gain or lose.

- **Helena** runs customer service. She saw the demonstration, liked it and told the board that the system would be live in March.
- **Cecília** answers for the workflow. She is the one who will say whether it is ready.
- **Josué** coordinates the 22 people who answer messages.
- **Rosana** has been answering for eleven years. She is the one colleagues turn to when a message is odd.

The test used 120 old messages, chosen with more risk cases than the queue usually has. The model got the queue right in 106, or **88%**. Of the 14 risk messages, it found **9**.

Helena read the first sentence. Rosana read the second.

```svg alt="Four stacked blocks: yardstick at the base, then measure, stages and signature at the top, each with a phrase" legenda="Each block rests on the one below. A signature on a wrong measure, or a measure on wrong labels, falls with what is underneath."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="80" y="14" width="240" height="58" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="200" y="39" font-size="18" fill="#f472b6" text-anchor="middle" font-weight="700">signature</text><text x="200" y="60" font-size="15" fill="#e6edf3" text-anchor="middle">who accepts what remains</text><rect x="60" y="81" width="280" height="58" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="200" y="106" font-size="18" fill="#c084fc" text-anchor="middle" font-weight="700">stages</text><text x="200" y="127" font-size="15" fill="#e6edf3" text-anchor="middle">a gate between them</text><rect x="40" y="148" width="320" height="58" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="173" font-size="18" fill="#6aaeff" text-anchor="middle" font-weight="700">measure</text><text x="200" y="194" font-size="15" fill="#e6edf3" text-anchor="middle">the costly error, with a range</text><rect x="20" y="215" width="360" height="58" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="240" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">yardstick</text><text x="200" y="261" font-size="15" fill="#e6edf3" text-anchor="middle">labels and rule checked</text></svg>
```

The rest of the lesson goes through the figure from bottom to top: first the yardstick, then the measure, then the stages, and at the top the signature. The lessons [aula:confusao], [aula:limiar] and [aula:golden] treat each part alone. Here they have to fit into one decision, with a date.

# imagine
The tag with a question mark gets the main thing right: a proposal is not a handover. It is also right about who answers for it. If the umbrella ends up with the wrong person, the supervisor does not say it was the tag.

It misleads on a point this lesson pursues. At the counter, the supervisor sees the object **and** the tag, and has time for both. After two hundred correct tags, she starts to read only the tag. The second pair of eyes is still there, and no longer looks.

There is also something the analogy does not show. Somebody wrote the old tags, the ones the new attendant learned from. If some of them were wrong, he learned the mistake perfectly. And nobody asked that person what she thinks of teaching someone who may end up with her place.

# preveja
## Fourteen out of fourteen is not yet proof
The target for risk messages is to find 90%. Predict what each result allows you to say: 9 in 14; 14 in 14; 35 in 35; 71 in 73. Which approves, which rejects and which leaves the question open?

```python rodar
from math import sqrt


def wilson(right, cases, z=1.96):
    p, z2 = right / cases, z * z
    centre = p + z2 / (2 * cases)
    slack = z * sqrt(p * (1 - p) / cases + z2 / (4 * cases**2))
    base = 1 + z2 / cases
    return (centre - slack) / base, (centre + slack) / base


def verdict(right, cases, target):
    low, high = wilson(right, cases)
    if high < target:
        return "fails"
    return "passes" if low >= target else "more evidence"


measures = [
    ("overall", 106, 120, 0.80),
    ("risk found", 9, 14, 0.90),
    ("risk, repaired", 14, 14, 0.90),
    ("risk, more cases", 35, 35, 0.90),
    ("risk, more cases", 71, 73, 0.90),
]
for name, right, cases, target in measures:
    low, high = wilson(right, cases)
    print(
        f"{name:18} {right:3}/{cases:<3} "
        f"{low:4.0%} to {high:4.0%}  target {target:.0%}: "
        f"{verdict(right, cases, target)}"
    )
```

The program uses the **Wilson interval**, the range of rates compatible with what was seen. Lawrence Brown, Tony Cai and Anirban DasGupta recommend this interval, among others, for small samples, instead of the one introductory books teach [@brown2001]. The rule compares the whole range with the target. If even the high end falls below, it fails. If even the low end reaches it, it passes. In between, more evidence is needed.

Three surprises come out of the table.

**Nine in fourteen already fails.** The range runs from 39% to 84%. It is very wide, and still fits entirely below 90%. A small set can say no.

**Fourteen in fourteen does not approve.** After the repair, the model may find all 14 and remain compatible with a real rate of 78%. The team that celebrates here is celebrating 14 messages.

**Thirty-five without an error scrape through, and 71 in 73 pass too.** With more cases, the evidence survives two errors. Demanding perfection on a small sample buys less safety than accepting two errors on a larger one.

## The sum that says how many cases are missing
The answer "we need more cases" irritates people with a date, and rightly so, if it comes without a number. The number exists.

::: teorema The minimum number of cases without an error
If no failure appeared in $n$ cases, Wilson's upper limit for the failure rate is $\dfrac{z^2}{n+z^2}$. So, to claim that the rate is below $\varepsilon$, you need at least $n \ge z^2\,\dfrac{1-\varepsilon}{\varepsilon}$ cases, even if the model never errs.
:::

::: demonstracao
Wilson's upper limit, for an observed proportion $\hat p$, is
$$ \frac{\hat p + \frac{z^2}{2n} + z\sqrt{\frac{\hat p(1-\hat p)}{n} + \frac{z^2}{4n^2}}}{1 + \frac{z^2}{n}}. $$
With $\hat p = 0$, the root equals $\frac{z}{2n}$. The numerator becomes $\frac{z^2}{2n} + \frac{z^2}{2n} = \frac{z^2}{n}$. Dividing by $1 + \frac{z^2}{n}$ and multiplying top and bottom by $n$ leaves $\frac{z^2}{n+z^2}$. Requiring $\frac{z^2}{n+z^2} \le \varepsilon$ is the same as $z^2 \le \varepsilon n + \varepsilon z^2$, that is, $n \ge z^2\frac{1-\varepsilon}{\varepsilon}$.
:::

With $z = 1.96$, that is 35 cases to claim less than 10% missed, 73 for less than 5% and 189 for less than 2%. Another well-known sum, the exact one for a single side, asks for 59 cases for 5%. Both are honest and answer slightly different questions. **Choose the sum before you see the data**, because afterwards you will choose the one that approves.

::: limite What the interval does not know
It assumes independent cases that resemble those to come. If ten of the 35 messages are about the same burst pipe, they count for little more than one. Evan Miller shows, for evaluations of language models, that the error calculated with groups of linked questions may be more than three times what the naive sum gives [@miller2024, p. 4]. And no sum repairs a sample taken from last year for a system that will serve next year.
:::

## The prediction serious people get wrong: "there's a person looking"
Ben Green examined 41 policies that require human oversight of government algorithms. He concluded that they rest on an assumption hardly anyone tested, that people are able to oversee well. The research he gathered points to people generally being unable to. A second flaw follows: the requirement lends legitimacy to bad systems and lets buyers and sellers escape responsibility [@green2022, p. 1, 2].

The section "Line by line" puts that assumption into a table. First, take a guess: if the model finds 90% of the risks and the person alone finds 94%, do the two together find more than 94%?

# rodar
## Before blaming the model, check the yardstick
Cecília does not open a discussion about changing the model. She takes the 120 messages and asks two people to classify them again, without seeing the old label and without talking to each other. One of them is Rosana.

Four things appear: wrong labels, repeated messages, cases where the two disagree and cases where the guide does not help. In the author's practice, this review comes **before** any repair. The sum is redone in three ways, and the question is whether the verdict changes.

```python rodar
# old label, revised label, model, repeated?, how many
GROUPS = [
    ("risk", "risk", "risk", False, 7),
    ("risk", "risk", "risk", True, 2),
    ("risk", "risk", "common", False, 3),
    ("risk", "common", "common", False, 2),
    ("common", "common", "common", False, 95),
    ("common", "risk", "common", False, 2),
    ("common", "common", "risk", False, 4),
    ("common", "risk", "risk", False, 1),
    ("common", "common", "wrong queue", False, 4),
]


def measure(column, with_repeats):
    cases = right = risks = found = 0
    for group in GROUPS:
        label, model, repeated, n = group[column], *group[2:]
        if repeated and not with_repeats:
            continue
        cases += n
        right += n * (label == model)
        risks += n * (label == "risk")
        found += n * (label == model == "risk")
    return (
        f"overall {right}/{cases} = {right / cases:.0%}, risk {found}/{risks} = {found / risks:.0%}"
    )


print("old labels:     ", measure(0, True))
print("revised labels: ", measure(1, True))
print("without repeats:", measure(1, False))
```

The detail changed a good deal. Two old "risks" were not risks, three common messages were, and one message appeared three times. Overall accuracy hardly moved. Risk found stayed between 62% and 67%. **The verdict holds**: in all three sums, even the high end of the range falls below 90%. Now Cecília can say "it fails" without somebody replying "your labels are wrong".

The problem is general. Curtis Northcutt, Anish Athalye and Jonas Mueller estimated at least 3.3% wrong labels, on average, in the test sets of ten widely used collections. In some cases, correcting the labels reverses which model looks better [@northcutt2021, p. 1]. Here it was five in 120, or 4%.

When two people disagree about a label, the temptation is to measure agreement and move on. Ron Artstein and Massimo Poesio warn that, with rare cases, the coefficient corrected for chance may stay low even when almost every item matches [@artstein2008, p. 573]. With 2% risk, that happens. Look at the list of disagreements, and not only at the coefficient. [aula:operacional] shows how it is calculated.

## Two rules for the same job
With the yardstick checked, Cecília sets side by side two texts nobody had read together: the instruction given to the model and the guide for the people who answer.

| situation | model's instruction | staff guide |
|---|---|---|
| message with two subjects | "classify by the main subject" | "the worst fact counts, even if it comes last" |
| what counts as risk | "accidents" | a list: electricity, sewage inside the home, chemical smell |
| when in doubt | nothing | "ask the colleague next to you" |

Of the five risk messages missed, three began with the water bill and ended in a wet socket. The model obeyed. **What was missing was the rule, and not the intelligence.** The third row is the most interesting: the guide assumes somebody alongside. The model has nobody alongside, and the instruction made no room for the answer "I don't know".

Each error receives a single cause, out of four: instruction, label, borderline case or model. Three were the instruction. The other two were sentences no rule foresaw, such as "the fuse box is dripping".

## The Monday when 88% looked ready
The meeting is with Helena. She opens: "88%. New staff don't manage that in their first month. Why isn't it live?"

Part of her sentence is right. The fair comparison is with the people who do the work today, and not with perfection. NIST deals with this too: managing the risk of an AI that helps or replaces human activity calls for a baseline measure of people, and the framework admits that this is difficult [@nist1001, p. 6]. Cecília did not have that measure. She went and got it: in a month of messages classified again, the team let 6% of the risks through. The model let through 36%.

There is also what enthusiasm does not see. Inioluwa Deborah Raji, Elizabeth Kumar, Aaron Horowitz and Andrew Selbst gathered cases of systems that did not do what they promised. They call it a fallacy to assume that the AI works and to discuss only the rest [@raji2022, p. 1, 2]. And NIST's profile for generative AI recommends not extrapolating performance from assessments that are narrow, unsystematic or based on loose cases [@nist6001, p. 31]. A demonstration is exactly that.

### The interests, stated generously
**Helena** is not naive. Customer service has a backlog, the budget is not growing, and she took a solution to the board when others took problems. If she goes back on it, she loses credit she would use to hire people.

**Cecília** will be the person they look for if a family gets an electric shock. She also knows that "not yet", repeated, becomes "never", and that they will call her the brake.

**Josué** wants a shorter backlog and nobody dismissed. He fears that only the first part will be written down.

| answer | in favour | what is lost |
|---|---|---|
| switch it on for every message in March | the promise, and relief for the backlog | one risk missed in every three, with nobody looking |
| refuse until the model is better | no new risk | months, Helena's credit and the chance to learn from real messages |
| switch it on **in silence** in March and open each stage with a gate | something is live in March, and evidence accumulates | the first quarter's savings; and Helena has to explain to the board what "live" means |

The second answer can be defended if the error is irreversible and there is no way to observe without acting. Here there is. Cecília proposes the third.

```svg alt="Four stages from top to bottom: silence, suggestion, automatic for the common only and widen, with a gate written in red between each" legenda="Read from top to bottom. The red text is the evidence that the stage above has to produce for the one below to open."
<svg viewBox="0 0 400 420" font-family="system-ui"><rect width="400" height="420" fill="#0f1419"/><rect x="24" y="12" width="352" height="60" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="40" y="37" font-size="17" fill="#a9b7c6" text-anchor="start" font-weight="700">1. silence</text><text x="40" y="59" font-size="15" fill="#e6edf3" text-anchor="start">people decide; it only records</text><path d="M60 74V110" stroke="#a9b7c6" stroke-width="2.5"/><path d="M53 107h14l-7 11z" fill="#a9b7c6"/><text x="80" y="102" font-size="15" fill="#fb8b8b" text-anchor="start">gate: risk found above target</text><rect x="24" y="120" width="352" height="60" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="40" y="145" font-size="17" fill="#6aaeff" text-anchor="start" font-weight="700">2. suggestion</text><text x="40" y="167" font-size="15" fill="#e6edf3" text-anchor="start">person decides, seeing the proposal</text><path d="M60 182V218" stroke="#a9b7c6" stroke-width="2.5"/><path d="M53 215h14l-7 11z" fill="#a9b7c6"/><text x="80" y="210" font-size="15" fill="#fb8b8b" text-anchor="start">gate: the pair beats the person</text><rect x="24" y="228" width="352" height="60" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="40" y="253" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">3. automatic, common only</text><text x="40" y="275" font-size="15" fill="#e6edf3" text-anchor="start">a sample checked every day</text><path d="M60 290V326" stroke="#a9b7c6" stroke-width="2.5"/><path d="M53 323h14l-7 11z" fill="#a9b7c6"/><text x="80" y="318" font-size="15" fill="#fb8b8b" text-anchor="start">gate: hardly any hidden risk</text><rect x="24" y="336" width="352" height="60" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="40" y="361" font-size="17" fill="#34d399" text-anchor="start" font-weight="700">4. widen</text><text x="40" y="383" font-size="15" fill="#e6edf3" text-anchor="start">one subject at a time</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M60 74V384"/></circle></svg>
```

Her sentence does not begin with no: "In March it goes in and reads everything. For three weeks, nobody sees its proposal, and we compare it with what the team decided. That is about 126 risk cases, nine times what we have today. What I can't do is promise today what that evidence will say."

Helena asks: "and what do I tell the board?" It is a good question, and Cecília has brought the answer in writing: "The system goes in for observation in March. In April I shall bring the number of risks found and the decision on the next stage. In the first version, it missed one risk in every three; the reason was found, and the repair is being tested." Helena strikes out the last sentence. Cecília asks for it to stay: "if it comes out later, through somebody else, it will cost you more". It stays.

# linhas
## Ask the model about its behaviour, and not only its score
An average score says how many it got right. It does not say **what** it knows. Marco Tulio Ribeiro and colleagues proposed testing a language model as you test a program, with three types of case [@ribeiro2020, p. 4904]:

- **minimum**: a short case that nobody should get wrong;
- **invariance**: change something that does not matter, such as the order of the sentences, and demand the same answer;
- **direction**: add something that matters, such as a spark, and demand that the answer move the right way.

The program compares the two instructions from the earlier table, in miniature. The two "models" are make-believe rules. They imitate obeying "main subject" and "worst fact".

```python rodar
SIGNS = {"socket": "risk", "spark": "risk", "bill": "bill", "dry": "no water"}
ORDER = ["risk", "no water", "bill"]


def first_subject(text):
    seen = [(text.lower().find(s), queue) for s, queue in SIGNS.items() if s in text.lower()]
    return min(seen)[1] if seen else "other"


def worst_fact(text):
    queues = {q for s, q in SIGNS.items() if s in text.lower()}
    return next((q for q in ORDER if q in queues), "other")


base = [
    "The bill is high. The tap is dry.",
    "The tap is dry.",
    "The bill is high. Water comes out of the socket.",
    "The fuse box is dripping.",
]


def reverse(text):
    parts = text.replace(". ", ".|").split("|")
    return " ".join(reversed(parts))


def check(model):
    order = [t for t in base if model(reverse(t)) != model(t)]
    tone = [t for t in base if model(t.upper()) != model(t)]
    grave = [t for t in base if model(t + " There was a spark.") != "risk"]
    minimum = [t for t in base[2:] if model(t) != "risk"]
    return order, tone, grave, minimum


for model in (first_subject, worst_fact):
    print(model.__name__)
    names = ("reverse the order", "shout", "add a grave fact", "evident risk")
    for name, failures in zip(names, check(model)):
        count = len(failures)
        print(f"  {name:17} failures: {count}", *failures[-1:])
```

Changing the rule clears three of the four rows, and the last still has one failure: "the fuse box is dripping" contains no known word. **A behavioural test finds what you managed to imagine.** That sentence came from a real message Rosana remembered, and that is why it is on the list.

In the paper, the team responsible for a commercial sentiment-analysis system, already heavily tested, found new faults with the method. In a study with 18 participants, those who used the checklist created more tests and found almost three times as many faults as those who did not [@ribeiro2020, p. 4902, 4909]. That is 18 people and two hours. It is a good reason to try, and not a guarantee.

A real model brings one more complication: the same question may receive different answers. Run each case several times and record how many times it was right, and not only the last. Miller shows that repeating helps up to a point: beyond it, what is missing is different cases, and not more repetitions [@miller2024, p. 5].

## Two pairs of eyes may see less than one
Go back to the guess in the section "Predict". The person alone misses 6% of the risks. With the right suggestion on the screen, she misses half of that. With the wrong suggestion, she sometimes follows it.

```python rodar
ALONE = 0.06  # the person misses, with no suggestion
HELPED = 0.03  # misses, when the suggestion is right


def pair(model_misses, follows_error):
    wrong = follows_error + (1 - follows_error) * ALONE
    return model_misses * wrong + (1 - model_misses) * HELPED


print("model misses  follow 20%  follow 50%  follow 80%")
for misses in (0.36, 0.10, 0.03):
    row = [pair(misses, s) for s in (0.2, 0.5, 0.8)]
    print(f"{misses:12.0%}" + "".join(f"{v:12.1%}" for v in row))
print(f"person alone: {ALONE:.1%}")
```

Read the middle row. The model finds 90% of the risks, and meets the target. If the person follows half of the wrong suggestions, the pair misses **8%**, more than the 6% of the person alone. The target was met, somebody is looking, and the service got worse.

```svg alt="Chart with the pair's misses rising as the person follows more of the model's errors; the line for the model that misses 10 per cent crosses the person-alone line at 29 per cent" legenda="To the right of the yellow dot, having the suggestion is worse than not having it. With a model that misses 3%, the blue line stays below the green one throughout. Invented numbers."
<svg viewBox="0 0 400 372" font-family="system-ui"><rect width="400" height="372" fill="#0f1419"/><text x="200" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Risks missed by the pair</text><path d="M64 45H98" stroke="#fb8b8b" stroke-width="3"/><text x="108" y="50" font-size="15" fill="#fb8b8b" text-anchor="start">with a model that misses 10%</text><path d="M64 66H98" stroke="#6aaeff" stroke-width="3"/><text x="108" y="71" font-size="15" fill="#6aaeff" text-anchor="start">with a model that misses 3%</text><path d="M64 87H98" stroke="#34d399" stroke-width="3" stroke-dasharray="7 5"/><text x="108" y="92" font-size="15" fill="#34d399" text-anchor="start">person alone: 6%</text><path d="M60 112V308H372" stroke="#a9b7c6" stroke-width="2" fill="none"/><text x="52" y="313" font-size="15" fill="#a9b7c6" text-anchor="end">0%</text><text x="52" y="253.0" font-size="15" fill="#a9b7c6" text-anchor="end">4%</text><text x="52" y="193.0" font-size="15" fill="#a9b7c6" text-anchor="end">8%</text><text x="52" y="133.0" font-size="15" fill="#a9b7c6" text-anchor="end">12%</text><text x="60" y="329" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="210.0" y="329" font-size="15" fill="#a9b7c6" text-anchor="middle">50%</text><text x="360" y="329" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="210" y="358" font-size="15" fill="#a9b7c6" text-anchor="middle">share of the model's errors the person follows</text><path d="M60 218H360" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M60 258L360 118" stroke="#fb8b8b" stroke-width="3"/><path d="M60 262L360 219" stroke="#6aaeff" stroke-width="3"/><circle cx="146" cy="218" r="7" fill="#facc15"/><text x="140.1" y="204.0" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">29%</text></svg>
```

The turning point comes from the same sum. With $m$ for what the model misses, $h$ for the person, $c$ for the person when helped and $s$ for the share of errors she follows, the pair wins only when
$$ m\,[\,s + (1-s)\,h\,] + (1-m)\,c \;<\; h. $$
With $m = 10\%$, that gives $s < 29\%$. The values are invented; the inequality is not. It says there is something left to measure that no model report brings: **how often the person disagrees when she should**.

Research points the same way. Michelle Vaccaro, Abdullah Almaatouq and Thomas Malone gathered 106 experiments. On average, the combination of people and AI did **worse** than the better of the two alone. The loss was concentrated in tasks of deciding between options, which is the case of a queue. When the person was better than the AI, the combination helped [@vaccaro2024, p. 1, 3]. These are averages of very different studies, and the authors warn that results without an effect may not have been published.

How do you measure $s$? Waiting for the model to err takes a long time, because its errors are few. The way out is to plant some wrong suggestions, on messages a second person has already checked, and count how many are corrected. Do it **with the team knowing** that there will be planted cases, without saying which, and with the result by shift, and not by person. Done in secret, it becomes a trap, and the next evaluation will measure fear.

## Each stage produces the evidence the next one demands
| stage | who decides | what must be proved in order to enter | what makes it stop |
|---|---|---|---|
| 1. silence | people only | the first-pass controls, with the tests green | the record not working |
| 2. suggestion | person, with the proposal on the screen | risk found with the whole range above 90%; no minimum test failing | the pair misses more than the person alone |
| 3. automatic for the common | model, only where it finds the case clear | checks on automatic messages with hardly any hidden risk | one risk found too late |
| 4. widen | the same, with other subjects | all of it again, by subject and by style of writing | a fall in any group |

In stage 1, the evidence comes almost free: the team already classifies everything, and the model classifies alongside. With 126 risks in three weeks, finding 121 puts the whole range above 90%. Finding 120, by a hair, does not.

In stage 2, half of the messages, chosen at random, appear without a suggestion. Without that half, nobody will know whether the help helped.

Stage 3 has a trap that its name hides. "Automatic only for the common" sounds safe. But **a missed risk is precisely a message the model thought was common**. The two errors live in the same place. The way out is to check part of what went through alone. By the sum in the section "Predict", to claim that less than 0.5% of those messages hide a risk, you have to check 765 and find none. That is people reading what everybody promised nobody would read. Put that work in the plan, or the savings of stage 3 will be false.

There is a branch of research on models that can say "I don't know". Yonatan Geifman and Ran El-Yaniv show how to choose, from a trained model, a rule for declining that guarantees an error level with high probability, in exchange for answering fewer cases [@geifman2017, p. 1]. The guarantee holds for cases from the same source as those used in tuning. In January it rains, and the messages change.

**Two published systems climbed by stages.** Microsoft's, for routing Azure incidents, recommends up to five teams to the person on call. Later, some teams connected it to the automatic flow: rules they wrote decide first, and the model's recommendation comes in when no rule fits [@deeptriage2020, p. 7, 8]. Uber's suggests three options to support staff. A test that assigned thousands of agents at random measured 10% less time per case, with no fall in satisfaction [@cota2018, p. 8]. Both accounts come from the companies that built the systems. Neither measures the rare and grave error, which is ours.

## The readiness sheet, filled in
This is a template of the author's, with ten rows. It fits on one page, and every row has an owner.

| row | at Águas da Serra Clara |
|---|---|
| 1. Use | proposes the queue; those who suffer from the error are the people who live in the home |
| 2. Errors, from costliest to cheapest | risk in an ordinary queue; ordinary message in risk; wrong queue. Owner of the order: Helena |
| 3. Targets, written on 12 February | risk found: whole range from 90% up. Guard: at most 5% of common messages marked as risk. By group: the same target for messages with many spelling mistakes |
| 4. Yardstick | two people reviewed 120 labels; 5 corrected, 2 repeats taken out |
| 5. Uncertainty | a range beside each number; at least 35 **new** risk cases still missing |
| 6. Behaviour | order, tone and grave fact: no failure; minimum: one known failure |
| 7. Causes | 3 instruction, 2 borderline, 0 model |
| 8. Repetition | each case run five times |
| 9. Stage requested | silence, from 3 to 24 March |
| 10. Limits | says nothing about a flood day, voice messages or another language |

Row 5 says "new" because the earlier 14 messages have already served to repair the instruction. They cannot also serve to approve it. Row 10 is the one most often cut, "so as not to alarm anybody". It is also the only one that protects Helena from promising by mistake.

# quebre
## Four honest ways to approve what is not ready
Nobody in these examples lies. Each one does something reasonable, in the wrong order.

1. **The target written afterwards.** The result was 86%, and somebody remembers that "we agreed on about 85%". That is why the sheet has a date in row 3.
2. **The set that became training.** The instruction was corrected by looking at the 14 risk messages. Finding all 14 now proves that the repair works for them. The evidence needs messages nobody used for repairing.
3. **The average that hides the group.** 91% overall, and 70% in messages written with many mistakes. People who write like that are already heard less.
4. **The good run.** They ran it three times and showed the best. The record from the first pass settles this, if somebody opens it.

## "Is this to replace us?"
At the stage 1 training session, Rosana raises her hand. Twenty-two people wait. Josué does not know the answer, because nobody has decided.

Look at what she is being asked for. The labels that repaired the yardstick are hers. The sentence about the fuse box is hers. **The project depends on the care of the person with most to fear from it.** If she labels in a hurry, or keeps back the sentence only she knows, no test will show it.

The fear has grounds and has limits. The best-known study of customer service with generative AI followed 5,172 support agents at one company. With the assistant, people resolved 15% more cases per hour, on average. Almost all the gain went to those with less experience; among the most experienced, the gain in speed was small, and quality fell a little [@brynjolfsson2023, p. 1]. The authors warn that the study does not show the effect on jobs and wages, and say that a company may respond by hiring more or by seeking systems that replace the work [@brynjolfsson2023, p. 3]. They also ask whether those who produce the examples the model learns from should be paid for it [@brynjolfsson2023, p. 4].

There is also a smaller study, with 120 people. Those who felt more strongly that their own job could be replaced by technology had less commitment to the organisation and more intention to leave [@brougham2017]. It is an association, at a single moment; we read the abstract. But a practical question comes out of it: if the most experienced people leave during the project, who will check the model?

| Josué's answer | in favour | what is lost |
|---|---|---|
| "Nobody will be dismissed, don't worry" | relief in the room | he cannot guarantee it; if it proves false, his word is gone for good |
| "Let's focus on the training" | the meeting ends on time | the room takes it as a yes, and the news travels without him |
| "It isn't decided. Here is what I know, what I don't, who decides and when" | respects the person who asked | the room leaves worried, and Helena really does have to decide by that date |

He picks the third: "Rosana, I don't know, and I won't make something up. What is decided: until June, every message still goes through a person, and there are no cuts in this half-year's plan. What is not: what happens to the time that is freed, if any is. Helena decides, and I have asked her to come here on the 20th to answer. What I propose: labelling hours count as work, with the name of whoever did it, and two people from here join the group that decides the gates."

Then he rings Helena, **before** she hears of it from somebody else. She does not like the date. She goes.

Note the two limits. Josué said "no cuts this half-year" only because he had checked. And joining the group cannot be decoration: if the two members of staff can never stop a gate, the room will notice within a month. Changes of role, hours or numbers of posts involve the law, contracts and, in many cases, a union: that is a conversation with human resources and with a lawyer, before any announcement.

## Who signs
Three weeks later, the model has found 121 of 126 risks, and the fuse box sentence no longer fails the minimum test. It passed. In the meeting, Helena turns: "Cecília, if you approve, we go."

It looks like trust. Notice what the sentence does. Cecília knows how to measure the rate. What she lacks is the authority to decide that the company will live with the risks that remain, and the budget to reduce them. If she signs alone, she keeps the blame, and the decision stays with somebody else.

NIST separates the two. Measuring and documenting is one job; deciding whether the system proceeds is another; and the risk that remains, after treatment, should be documented, because it directly affects those who use the system and those it touches [@nist1001, p. 8, 32]. Accepting the risk is among the possible responses, beside reducing, transferring and avoiding it [@nist1001, p. 32]. Accepting is a decision, with an author. Forgetting is not.

Cecília replies: "I'll sign the measure. The acceptance is yours, and I have brought it in five lines so that you can see what you are accepting."

- **What remains:** out of every hundred risk messages, the model misses about four, and the evidence allows for up to nine. The person checking catches some of them.
- **Who suffers:** residents, above all those who write little or in a hurry.
- **What we have done to reduce it:** new instruction, a list of risks with Rosana, an emergency number at the top of the screen.
- **Valid for:** a suggestion on the screen, until 30 April. Not valid for automatic replies.
- **Stops if:** the pair misses more than 6%, or one risk case waits more than two hours.

Helena reads "misses about four" and goes quiet. Then she says: "I didn't enjoy seeing that in writing." She signs and adds a line: one more person on duty on days of heavy rain. **The paper did what the percentage did not.** It put the person with a budget in front of the error that only a budget reduces.

The signature has a known weakness, and it is as well to say so. It may become a rite, a name at the end of a document nobody read. Two signs help you see: the acceptance has an expiry date, and somebody has at some point refused one.

## When it is the "not yet" that is wrong
Cecília has interests too. An error by the model will have her name near it; the delay will have nobody's name. While the model stays silent, the team goes on missing 6% of the risks, and perhaps the pair would miss fewer. **Waiting has victims too, and they do not appear in the report.**

That is why her "not yet" follows three rules: it says what is missing, with a number; it says until when; and it says what will change it to "yes" without a new discussion. Without all three, it is a refusal that lacked the courage to introduce itself.

Bogdana Rakova and colleagues interviewed 26 people who work on responsible AI in 19 organisations. The most common picture: the company reacts when pressure comes from outside, there are no measures that show the value of the work, and the effort falls on the individual. Among the recommendations is giving a power of veto to people at several levels, because sometimes the right question is whether there should be a system at all [@rakova2021, p. 6, 10, 12, 17]. These are accounts by people who do this work, and not a measure of results. Designing gates is one way to have that veto without depending on a brave person: what says no is a rule everybody wrote beforehand.

::: limite What this evaluation cannot tell you
It does not predict the message that has never appeared, nor the day when fifty districts write at the same time. It does not measure what happens to the team's skill after a year of accepting suggestions. And it does not answer whether the best investment was a model or a button saying "there is danger now" at the top of the screen. That last question costs less than all the others. Ask it first.
:::

# agora
## Exercises
::: exercicio 1. Read three results
The target is to find 90% of grave cases. Without running anything, say whether each result fails, passes or leaves the question open, and then check with the program in the section "Predict": (a) 17 in 20; (b) 45 in 50; (c) 30 in 30.
:::
::: solucao
(a) The range runs from 64% to 95%: **open**. (b) From 79% to 96%: **open**, although 45 in 50 is exactly 90%. Hitting the target in the sample never proves it. (c) From 89% to 100%: **open**, by very little. Five cases were missing. Anyone who answered "passes" in (c) has learned the most useful part of the lesson: zero errors have a range too.
:::

::: exercicio 2. One cause for each error
Classify the main cause as instruction, label, borderline or model: (a) the guide says a smell of chlorine is normal, the instruction says "any smell is a risk", and the model marked risk; (b) two experienced people disagree on whether "the street is sinking" is a leak or a risk; (c) the message says "there is a cable in the water", the instruction mentions electricity, and the model answered "bill"; (d) the old label says "bill", and the whole message is about sewage in the kitchen.
:::
::: solucao
(a) **Instruction**: it contradicts the guide. (b) **Borderline**: a rule is missing, and the person who should write it is the guide's owner, and not whoever looks after the model. (c) **Model**: the rule was there and was not followed. (d) **Label**. Only (c) improves by changing the model. It is common to spend months on that change with three of the four causes untouched.
:::

::: exercicio 3. Three runs
A grave case is recognised in each run with a chance of 70%. A common message is marked as grave, by mistake, with a chance of 4%. The team wants to run three times and treat the case as grave if **any one** says so. (a) Work out the two new rates, assuming independent runs. (b) With 300 messages a day and 2% grave, how many false alarms appear per day, before and after? (c) Which assumption is the most fragile?
:::
::: solucao
(a) $1 - 0.3^3 = 97.3\%$ of the grave ones, and $1 - 0.96^3 \approx 11.5\%$ of the common ones. (b) There are 294 common messages: from 12 false alarms a day to 34. (c) Independence. Runs of the same model, with the same instruction, err **together** on the difficult cases: if the word "dripping" means nothing to it, it will not mean anything the third time. The real gain will be smaller, and the cost in alarms almost whole. Measure both before promising 97%.
:::

::: exercicio 4. The turning point
Use $m[s + (1-s)h] + (1-m)c < h$, with $h = 6\%$ and $c = 3\%$. (a) If the model misses 3%, is there any $s$ that makes the pair worse? (b) If it misses 36%, how many of its errors can the person follow? (c) What does that say about the order of the work?
:::
::: solucao
(a) The turning value goes past 100%: even somebody who follows every error stays at 5.9%, below 6%. The suggestion always helps, but by very little in the worst case. (b) Up to about 6%: the help pays only if the person is hardly ever carried along, which is not realistic. (c) With a poor model, training people to be suspicious does not save the design. First improve $m$ in silence, and only then show the suggestion. Look at $c$ too: if the helped person does not improve when the suggestion is right, there is no gain to protect.
:::

::: exercicio 5. Write the "not yet" (written answer)
A vice-president has announced an assistant that answers questions about medicines on its own, in a chain of pharmacies, for next month. The test showed 92% right answers in 50 questions. Six questions dealt with dangerous combinations of medicines, and one was answered wrongly. Write to him, in up to 130 words.
:::
::: solucao
One version: "We can have the assistant next month, with one change: it writes, and the pharmacist sends. Replies with nobody in between, not yet. The reason: of the six questions on dangerous combinations, one came out wrong. With six cases, the real rate of right answers may be close to 44% or to 97%, and I can't tell you which. I ask for two weeks and the real questions from the counter, to reach at least 73 such cases without an error. Until then, any question naming two medicines goes straight to a person. You can announce: 'faster answers, checked by pharmacists'. May I bring the page of numbers tomorrow at 10 am? The person who should decide the next stage with us is the responsible pharmacist."

**Marking, from 0 to 5.** Begins with what is possible (1). Puts the costly error ahead of the average, with the count (1). Says what is missing in number and in time (1). Offers a sentence he can use in public without lying (1). Says who has to take part in the decision, and protects users in the meantime (1). Promising the date with no condition scores zero, and teaching statistics to the vice-president loses two points.
:::

::: exercicio 6. Answer Rosana (spoken answer)
You are Josué. Record up to one minute. A member of staff asks in front of everyone: "if I teach this machine well, do I lose my job?" You do not know. Nobody above you has decided.
:::
::: solucao
One route: "Thank you for asking here, and not in the corridor. I don't know, and the people who could know haven't decided. What is certain today: until June, a person reads every message. What is open is what happens to the time that is freed. I'll ask Helena to answer here, on the 20th; if she can't, I'll come back with whatever I have, on the same day. Meanwhile, labelling is work, it counts in your hours and carries your name. And if you would rather not label for now, that won't count against you."

**Marking, from 0 to 5.** Says "I don't know" without going round it (1). Separates what is decided from what is not (1). Gives a date and who will answer (1). Recognises the value of her work with something concrete (1). Neither promises what he does not control nor asks for enthusiasm (1). The last sentence of the version holds only if he agreed it with his manager beforehand: promising protection that does not exist loses two points.
:::

::: exercicio 7. Approve, reject or wait? (qualifying level)
A city wants an agent that reads requests for tree pruning and proposes the priority. "High" is a tree at risk of falling on people. The facts: in 400 test requests, 88% right; 40 were high, and the agent found 37. The labels came from a single engineer, the same one who wrote the instruction. The test is entirely from dry months. Today, people find 85% of the high ones, and the queue is nine weeks behind. The city secretary wants to switch it on before the rains, with the agent ordering the queue alone. The public servants' union asks who answers if a tree falls. Write the recommendation, in up to one page.
:::
::: solucao
**What the numbers say.** 37 in 40 gives a range from 80% to 97%. It does not prove 90%, nor does it prove that the agent is better than the people's 85%, which lies inside the range. The overall 88% does not help to decide.

**What the numbers hide.** The same person made the rule and the yardstick: agreeing with her is not being right. Dry months do not teach what a tree is after three days of rain.

**What weighs on the other side.** Nine weeks of queue are a real risk. A high-priority tree forgotten in week seven falls all the same. Waiting for perfect evidence also chooses who suffers.

**A defensible recommendation.** Switch it on now, to **reorder** the queue, without taking anybody out of it: what the agent calls high is seen within two days by a person; what it calls common stays in order of arrival, with a daily sample checked. That way its error does not make anybody's wait worse than it already is, except for the time the false highs take up; measure that. Two people from outside redo 100 labels in the first week. Review date: three weeks after the first heavy rain.

**Another defensible answer.** Two weeks in silence first, if there are not enough people for inspections within two days. Ordering better a queue that does not move protects nobody.

**Who answers.** The secretary accepts, in writing and with an expiry date, the risk that remains. The engineer answers for the guide. The operator answers for the measure. The reply to the union is that sheet, and not the sentence "the system is only a support tool".

**Marking.** Works out the range and compares it with today's people, and not only with the target (2). Points out that rule and label came from the same hand (1) and that the rainy season is missing (1). Treats the queue as a risk, and not as political haste (2). Proposes a use in which the new error does not worsen the position of those already waiting, or explains why that is not possible (2). Says who accepts what, and until when (1). Answers the union by naming roles (1).
:::

## A small study that fits into six weeks
**Question.** Does showing, beside the suggestion, the sentence in the message that prompted it reduce the share of the model's errors that people follow?

**Method.** Put together 300 invented messages, with labels agreed by three people. Prepare suggestions with 10% planted errors. Invite 20 to 30 people who do similar work. Each sees half with the sentence and half without, in random order. All of them know there are planted errors. Measure the share of errors followed, the share of right suggestions refused and the time.

**What to record beforehand.** The main measure, the size of difference that would matter and what will be done if the result is "no difference".

**Threats.** An invented message is cleaner than a real one. Knowing there are planted errors raises attention: the effect at real work tends to be smaller. And thirty people detect a large difference, and not a modest one. Vaccaro and colleagues observed that showing explanations or the model's confidence did not clearly change the pair's performance [@vaccaro2024, p. 2]: start by expecting little.

# lembrar
## Discussions that continue
::: debate Whom does the person at the end of the line protect?
**On one side**, Brazilian law gives those affected the right to ask for a review of decisions taken solely by automated processing, as the first pass showed. A doctoral thesis at UERJ, by Maria Regina Korkmaz, investigates whether that review, as the law has it, is real protection or only formal [@korkmaz2022]. **On the other**, Green argues that requiring a person at the end often gives an appearance of safety, and proposes reversing the order: first the institution justifies the use, with evidence that oversight works, and only then uses it [@green2022, p. 1, 3]. The positions add up more than they clash. The right to a review belongs to the person who was hit, and it still stands. It does not replace the gate that should have stopped the error earlier.
:::

::: debate Compare with the target or with people?
An absolute target, such as 90%, protects those affected and may bar a system that is better than today's work. Comparing with people allows quick improvement and may settle everybody into a poor standard. The sheet uses both: the target to enter, the comparison to continue. When they diverge, the question becomes who chose the target, and whom they talked to.
:::

::: aberto What the suggestion does to skill over a year
Vaccaro's review gathers experiments, and not years of work. Brynjolfsson's study brings an encouraging sign: during system outages, those who had already used it kept part of the gain [@brynjolfsson2023, p. 3]. It is one company and a task in which an error seldom hurts anybody. *How to investigate:* one day a month without suggestions, drawn at random, in teams with and without the system, for a year. *Threat:* those who leave halfway through are not like those who stay. *What would change this lesson:* skill falling even where the pair does well.
:::

::: aberto Which risk acceptance changes anything
The frameworks ask for the remaining risk to be documented. In this search we found no study comparing projects with a signed acceptance and an expiry date to projects without one. *How to investigate:* gather the sheets of a large organisation and see how many were refused, how many expired without review and what changed after each incident. *Threat:* organisations that keep such sheets are already more careful.
:::

## One step up
**A principal** does not ask whether the model is good. She asks which decision it changes, who is left with the error and on what date the permission expires. And she takes the same ten-row sheet to the other teams, so that the next director enchanted by a demonstration finds a path, and not a wall.

**A director** looks at the sentence "if you approve, we go" and sees a design of roles. Helena gained from the date. Cecília lost from the error. Rosana taught without knowing what for. While that is so, enthusiasm will always arrive before evidence, and blame will always travel down. Three decisions change it, and only those at the top can take them: announce stages, and not arrival dates; put the same person in front of both the gain and the remaining risk; and answer the question about jobs before asking for the first hour of help.

## For Monday
1. Choose an AI workflow already in use. Write down the costliest error and how many cases of it are in the test. If there are fewer than 35, you do not know yet.
2. Put the date beside each target. If the target is newer than the result, start again.
3. Read the model's instruction and the staff guide side by side, out loud, with the people who answer.
4. Ask how many times, this month, somebody disagreed with the suggestion. "None" is an alarm.
5. Look for the acceptance of the remaining risk. Does it have a name, an expiry date and a stopping condition?
6. Ask the people who label what they think will happen to their work. Take the answer to somebody who can decide.

## What to say when presenting the project
"The agent does not have the dangerous tool, and I test that at every change. That proves it is restrained, and not that it is right. On being right: in three weeks of silence, it found 121 of 126 grave cases; the range runs from 91% to 98%, above the target written a month earlier. The person who receives the suggestion follows some of its errors, and I measure how many. The remaining risk was accepted by the director, until 30 April. What I don't know is how it behaves in a flood." Interviewers usually press on the last sentence. That is why it is there.
