# ideia
## The question missing from Breno's chart: what was the original reason?
Breno brought six practices and the phrase "this is what a large bank does". Téo added up hours. Jandira looked at the team's level. Wilma opened the regulation. The three of them repaired the plan, and nobody asked the question that would explain the whole of it: **why does the large bank do it this way?**

An architecture board is born when thirty teams make decisions that cut across each other and nobody can see the whole. A rule tested in the pipeline is born when a hundred people change the same code and do not fit in one room. Take away the cause, and a habit is left. Ipê's five people are already in the same room. The board would solve a problem they do not have.

Three sister lessons look after parts of this conversation. [aula:ajuste14] deals with the core that is not negotiable in a distributed system. [aula:ajuste17] asks what each practice assumes. [aula:ajuste18] shows how far to turn each dial when the subject is management. This one keeps what belongs to solution architecture: documents, diagrams, checks and controls that exist to **protect decisions**. And it keeps a case the others left aside, that of the small organisation that receives a large organisation's requirement.

::: definicao Function, form and proof of an architecture practice
The **function** is the harm the practice prevents or the question it answers. The **form** is the way it is done: board, spreadsheet, pipeline, conversation. The **proof** is what an outsider can check afterwards.

To adapt is to change the form while keeping the function and leaving some proof. If the function has gone, the practice was abandoned. If the proof has gone, nobody can say which of the two happened.
:::

Apply it to what Ipê decided. The function of the access review is to remove permissions that were left over. The form may be a tool that compares systems or a spreadsheet read aloud once a month. The proof is the list of what was removed, with a date and a name. A signed spreadsheet from which **nothing is ever removed** keeps the form and the proof, and may have lost the function. The test is to ask which permission was the last to go.

## Law already has three questions for measuring excess
"This is too much for us" is a sentence that comes up in every meeting about controls. It is usually said as a feeling. Public law had to turn it into a method, because judges decide every day whether a measure taken by the State went too far.

The Brazilian law on administrative proceedings requires a fit between means and ends, and forbids imposing an obligation beyond what is strictly necessary to the public interest [@lei9784, art. 2, sole paragraph, VI]. The theory behind it has three tests, taken in order. Is the measure **suitable**, that is, does it help to reach the end? Is it **necessary**, that is, is there no other way to reach the same end with less weight? And, all things considered, does the gain justify the restriction? [@rosa2024, p. 82].

Maria Fernanda Rosa and Rafael Simioni read how courts use these words in Brazil and made a criticism that serves our meetings. Very often, they say, "proportional" appears as a rhetorical token: it decorates a decision that had already been made, without the tests being carried out [@rosa2024, p. 78]. How many times have you heard "let us be proportionate" followed by the cheapest option?

Bring the three tests to the table, one at a time.

| Test | The question for a practice | The board at Ipê | The access review at Ipê |
|---|---|---|---|
| Suitability | Does it attack the harm that worries us? | No. The harm would be teams that do not talk | Yes. A forgotten permission is an open door |
| Necessity | Is there a lighter form with the same effect? | The chat in the corridor already does it | A monthly spreadsheet can do what the tool would |
| Final weighing | Is the gain worth what it takes away? | 16 of the 20 hours | 4 hours for one of the most used doors |

The order matters. Whoever starts with the final weighing argues about the price of a useless thing. Whoever stops at suitability buys the most expensive version of a useful one. **The second question is the one almost nobody asks**, and it is where adaptation lives.

The use this lesson makes of the tests is an analogy. They were made for the State when it limits rights, and not for a credit union choosing tools. The structure travels; the legal authority does not.

## Excess has a sibling, and it does not show up at the meeting
The same legal tradition has an idea that is seldom remembered: beside the ban on excess stands the ban on **deficient protection** [@rosa2024, p. 82]. Doing too little also breaks the duty.

Notice how that changes the conversation. At Ipê, everyone knew how to complain about excess. There was a sum of hours, 38, against a ceiling, 20. Deficiency had no sum. Jandira's plan, with the ADR and the diagram, looked prudent because what was missing took up no space on the chart. It only appeared when someone read another document.

A practical consequence: every proposal to reduce a practice carries two lines, and not one. *What we stop spending.* *What stops being protected, and who loses if it goes wrong.* If the second line is blank, the text is not ready.

## High-risk engineering grades its rigour in writing
How do fields where mistakes kill go about it? They do not apply everything to everything. They grade, and they publish the ruler.

**The nuclear field** calls it a graded approach. The definition in the international agency's glossary says that the rigour of the controls follows the likelihood and the consequences of losing control, *as far as is practicable* [@iaea1980, p. 5]. The method has three steps: say what the decision is, collect and rank the factors that weigh on it, and bring them together to decide how much resource to give [@iaea1980, p. 6]. The introduction admits something uncomfortable: in review missions, most countries received a recommendation or suggestion on the subject, and there are countries that report difficulty in grading in a systematic and documented way [@iaea1980, p. 1]. If those who supervise reactors stumble over this, Ipê has nothing to be ashamed of.

**The United States space agency** publishes the ruler for software. There are six classes. In A is whatever keeps people alive in space. In F, business systems. A table says which requirements apply to each one [@nasa7150, p. 55 and 79]. We counted the marks in that table, one by one.

```svg alt="Six bars: classes A and B with 100 requirements, C with 92, D with 64, E with 12 and F with 65" legenda="Read from left to right. The class comes from what the software is used for, not from the size or experience of the team. This lesson's own count from the matrix in the rule."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">requirements by software class</text><path d="M20 200H380" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><rect x="30" y="60" width="40" height="140" rx="4" fill="#6aaeff" /><text x="50" y="52" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">100</text><text x="50" y="220" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><rect x="90" y="60" width="40" height="140" rx="4" fill="#6aaeff" /><text x="110" y="52" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">100</text><text x="110" y="220" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">B</text><rect x="150" y="71.2" width="40" height="128.8" rx="4" fill="#6aaeff" /><text x="170" y="63.2" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">92</text><text x="170" y="220" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">C</text><rect x="210" y="110.4" width="40" height="89.6" rx="4" fill="#6aaeff" /><text x="230" y="102.4" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">64</text><text x="230" y="220" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">D</text><rect x="270" y="183.2" width="40" height="16.8" rx="4" fill="#34d399" /><text x="290" y="175.2" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">12</text><text x="290" y="220" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">E</text><rect x="330" y="109" width="40" height="91" rx="4" fill="#f472b6" /><text x="350" y="101" font-size="16" fill="#f472b6" text-anchor="middle" font-weight="700">65</text><text x="350" y="220" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">F</text><text x="150" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">engineering: crewed to exploratory</text><text x="350" y="242" font-size="15" fill="#f472b6" text-anchor="middle">business</text><text x="200" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">the rule has 100; each class receives a share</text></svg>
```

Class E, for exploratory software, receives 12 of the 100 requirements. Among those that drop out is the one on recording the software's architecture: it applies to classes A, B and C, and not to D, E or F. **The organisation that sends rockets into space excuses itself from documenting architecture when the software is an experiment.** Anyone who says "the space agency requires it" without naming the class is telling half the rule.

Three details of that rule are worth more than the table, and they return in the "Line by line" part. The class comes from what the software is **used** for and who depends on it; the rule also weighs criticality, complexity and investment. The team's size and experience do not count. When more than one class seems to fit, the higher one applies. And no reduction happens in silence: the request carries the reason, the risk assessment and the signature of whoever answers for the field.

## The rival tradition: there is a right amount, and it is a number
Not everyone accepts "it depends" as an answer. One line of systems engineering went looking for the optimum. Eric Honour gathered 48 programmes from 16 organisations and compared the effort spent on systems engineering, which includes architecture and technical coordination, with cost and schedule overruns. The presentation of the study points to a target: about **14.4%** of the programme's cost [@honour2013, slides 5, 8 and 11].

It is a tempting number to take to the directors. First, read the rest of the same presentation. Almost all the activities went along with better control of cost and schedule. As for the technical quality of the system delivered, the summary says that **none** went along with it [@honour2013, slides 6 and 12]. The detail is a little less stark: the link between total effort and quality sits at the edge of chance, and only the experience of whoever leads and the understanding of the requirements show a slight connection [@honour2013, slides 15 and 22]. Programmes that did more engineering finished closer to what was agreed, with no clear sign of a better product. The author himself points out that correlation does not show cause [@honour2013, slide 21].

The programmes in the sample had a median of 14.4 million dollars; that this equals the percentage is a coincidence. Ipê spends 20 hours a month. Carrying the 14.4% over is copying with decimal places. [aula:arqagil] presents an opposite theory, built with 36 organisations, in which forces in the context decide how much to design in advance, and discusses the study of cost by size that started this search.

What is left of the number is a good question: **more architecture improves what, exactly?** If the answer is "schedule and cost", measure schedule and cost. If it is "the system gets better", the study gives no support, and you need other evidence.

# imagine
The three kitchens get the main point right. The paperwork grows with whoever depends on it: those who eat, those who take turns, those who inspect. The factory's batch record exists for the day a child falls ill and someone has to find the other four hundred slices.

The picture misleads in three places.

**The home kitchen has no inspector, and Ipê has one.** It is small and it looks after other people's money. You would have to imagine a home kitchen that sells to the school: the oven is a domestic one, and the batch sheet is compulsory. It is the most uncomfortable of the three cases, and the most common in Brazil.

**Size does not change by itself in the drawing.** In life, the home kitchen accepts a large order on a Tuesday, and nobody tells the fridge. The recipe under its magnet is still there, serving forty people. The paperwork should have changed on the day of the order, and not on the day of the food poisoning.

**The story hides who writes the sheets.** At the factory, someone is paid to do it. At home, the same person cooks, cleans and takes notes, at eleven at night. When someone says "it is a small spreadsheet", it is worth asking whose hour it will take, and which one.

# preveja
## How much does the same requirement weigh in a small organisation?
The two required practices add up to 8 hours a month. At Ipê, with 20, they take 40%. Think of an institution with 400 hours a month for architecture and the same set of requirements. What share of its time would go to them? Write it down before you look.

```svg alt="Three bars: 8 hours are 40% of 20, 10% of 80 and 2% of 400" legenda="The dark band is all the time the organisation has for architecture. The coloured part is what the rule has already taken. Invented figures."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">the same 8 hours of requirements</text><text x="14" y="60" font-size="15" fill="#e6edf3" text-anchor="start">team with 20 hours a month</text><rect x="14" y="66" width="300" height="26" rx="4" fill="#24303f" /><rect x="14" y="66" width="120" height="26" rx="4" fill="#fb8b8b" /><text x="326" y="85" font-size="17" fill="#fb8b8b" text-anchor="start" font-weight="700">40%</text><text x="14" y="122" font-size="15" fill="#e6edf3" text-anchor="start">team with 80 hours a month</text><rect x="14" y="128" width="300" height="26" rx="4" fill="#24303f" /><rect x="14" y="128" width="30" height="26" rx="4" fill="#facc15" /><text x="326" y="147" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">10%</text><text x="14" y="184" font-size="15" fill="#e6edf3" text-anchor="start">team with 400 hours a month</text><rect x="14" y="190" width="300" height="26" rx="4" fill="#24303f" /><rect x="14" y="190" width="6" height="26" rx="4" fill="#34d399" /><text x="326" y="209" font-size="17" fill="#34d399" text-anchor="start" font-weight="700">2%</text><text x="200" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">the work is equal, the weight is not</text></svg>
```

The answer depends on a hidden assumption: that the work does not grow with size. It is never wholly true. Reviewing the access of 5 people takes less than reviewing that of 500. Learning how to review, writing the procedure and preparing the report take almost the same.

Has anyone measured it? Thomas Siems used ten years of a yearly questionnaire with community banks in the United States, from 2015 to 2024, answered by about 10% of them each year. In the quarter of banks with the fewest assets, between 11.0% and 15.5% of spending on staff went on complying with rules. In the largest quarter, between 5.6% and 9.6%. In data processing, 16.5% to 22.4% against 10.1% to 14.0%. The difference appeared in four of the five categories; in legal expenses, it did not [@siems2025, p. 11 and 13 and abstract].

Read it with two cautions. The banks estimated their own spending, and anyone who complains about a rule has a reason to round up. And the work came from an association of state supervisors, which argues for regulation made to measure. The direction of the result is plausible, because it comes from a division. The exact size deserves reserve.

For Jandira, the reading is this: the feeling that "the rule weighs more on us" **is not an excuse, it is arithmetic**. The arithmetic, though, is not an answer to the rule. It says where to look for relief: in sharing with other organisations the part of the work that does not depend on size.

## "Small ones will adopt it once there is a model for small ones"
Another common prediction. Carlos Rombaldo Junior, Ingolf Becker and Shane Johnson gathered 132 studies on security in small and medium enterprises, published between 2017 and 2024. About a quarter of them touched on the lack of tailored solutions, and all of those agreed that the existing ones do not suit. Only three tried to describe what exists. **None explained why** what exists does not serve [@junior2026, p. 10].

It is a consensus without an investigation. The same review points to another root: limited knowledge of security would lie behind both the failure to notice the risk and the lack of money for it [@junior2026, abstract]. If that is right, a thinner model, handed to someone who does not know what it is for, becomes the same drawer with fewer sheets.

Test it at home. Before asking for "a version for our size", explain the function of the practice in one sentence, without looking it up. If it does not come out, what is missing is not size.

## "We will document it later"
The third prediction belongs to those in a hurry. Renata Souza, Orges Cico and Ivan Machado heard from 140 people who develop software in Brazilian startups. At the start and in the validation phase, practices were chosen case by case, from what the team already knew. When the company began to grow, recognition came: it would have been worth adopting better practices **earlier** [@souza2021, abstract].

Carmine Giardino and colleagues saw the same movement from the inside, with interviews in 13 startups. One of them explained the lack of documents with an honest argument: they would have to be updated at every change, and there is no time. The debt sent its bill later, when it was time to grow [@giardino2016, p. 10 of the open version].

Both studies describe those who survived long enough to be interviewed. A company that documented everything and closed for lack of customers is in neither of them. So this lesson's conclusion is narrow: **do not document more; document what will be expensive to rediscover**. With five people, that fits on one page per decision, and that is why the ADR entered the plan at maturity 1.

# rodar
## Three months in a row: how long will Ipê wait?
The agreed rule for moving up asks for three complete months **in a row**, and not three months in total. The short part showed one half-year. What is missing is what the rule does over many of them. Suppose that each month is complete with the same chance, and that no month influences another. Those are two simplifications, and we will come back to them.

```python rodar
def wait(p, k):
    """months, on average, until k complete months in a row"""
    return (1 - p**k) / (p**k * (1 - p))


def up_within(months, p, k=3):
    """chance of already having k in a row after so many months"""
    state = [1.0] + [0.0] * k
    for _ in range(months):
        new = [0.0] * k + [state[k]]
        for run in range(k):
            new[0] += state[run] * (1 - p)
            new[run + 1] += state[run] * p
        state = new
    return state[k]


print("complete month   wait    up in 6    up in 12")
for p in (0.50, 0.72, 0.80, 0.90, 0.95):
    line = f"{p:14.0%} {wait(p, 3):6.1f}"
    print(line, f"{up_within(6, p):10.0%} {up_within(12, p):11.0%}")
```

The 72% row deserves attention. It is what you get if the access review happens in 90% of months, the ADR in 80%, and neither depends on the other: $0.9 \times 0.8 = 0.72$. Two good habits, each looked at alone, make a pair that waits **six months** on average. The rule seems to ask for three and asks for six.

Now read the first row from the other side. A team that misses half its months has a 31% chance of meeting the rule within half a year, and 58% within a year. The rule is not a detector of maturity. It is a filter with known holes. If moving up is expensive, ask for more than three. If it is cheap and you can go back, three will serve.

```svg alt="Five bars: at 50%, 14 months; 72%, 6; 80%, 4.8; 90%, 3.7; 95%, 3.3" legenda="The rule is the same in every bar. A team that misses half its months waits, on average, more than a year. Averages hide luck: some move up early."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">months, on average, to three in a row</text><path d="M20 200H380" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><rect x="30" y="60" width="46" height="140" rx="4" fill="#fb8b8b" /><text x="53" y="52" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">14</text><text x="53" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">50%</text><rect x="102" y="140" width="46" height="60" rx="4" fill="#facc15" /><text x="125" y="132" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">6</text><text x="125" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">72%</text><rect x="174" y="152.3" width="46" height="47.7" rx="4" fill="#6aaeff" /><text x="197" y="144.3" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">4.8</text><text x="197" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">80%</text><rect x="246" y="162.8" width="46" height="37.2" rx="4" fill="#6aaeff" /><text x="269" y="154.8" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">3.7</text><text x="269" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">90%</text><rect x="318" y="166.7" width="46" height="33.3" rx="4" fill="#6aaeff" /><text x="341" y="158.7" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">3.3</text><text x="341" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">95%</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">chance that a month is complete</text><text x="200" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">the weak habit waits four times longer</text></svg>
```

The rule has a virtue the sum does not show. It turns "I think we are ready" into a chart that anyone can read. Téo did not lose an argument in March. He lost a count.

::: experimento Measure your own complete month
Choose two habits that your team says it has. Look at the last twelve months and mark, for each one, whether **both** happened. Divide the number of complete months by twelve and find the nearest row in the table. Most people expect 90% and find something near half; that is a guess by this lesson, which is why it is worth measuring.
:::

## Can five people separate duties?
Separating duties means stopping the same person from requesting, approving and carrying out. In a large bank, that becomes three departments. With five people, the common answer is "impossible, there are too few of us". Is it? The program looks for the smallest team that withstands absences, with the rule placed in two ways.

```python rodar
from itertools import combinations


def covers(people, tasks, missing, fixed):
    """fixed: each person can hold only one task, always the same.
    free: anyone can do any of them, one per request."""
    team = [n % tasks for n in range(people)]
    for absent in combinations(range(people), missing):
        present = [n for n in range(people) if n not in absent]
        if fixed:
            ok = len({team[n] for n in present}) == tasks
        else:
            ok = len(present) >= tasks
        if not ok:
            return False
    return True


print("three conflicting tasks: smallest team")
print("absences   fixed task   task per request")
for missing in (0, 1, 2):
    smallest = {}
    for fixed in (True, False):
        n = 3
        while not covers(n, 3, missing, fixed):
            n += 1
        smallest[fixed] = n
    print(f"{missing:8} {smallest[True]:12} {smallest[False]:18}")
```

With a fixed task, each person belongs to one of the three duties, always the same one. For nobody to be irreplaceable, **six** people are needed. Ipê has five: some duty is left without a backup, and one day of leave forces the rule to be broken.

With a task per request, anyone can carry out any duty, as long as they do not do two **on the same request**. Now four people withstand one absence, and five withstand **two**. Nothing has been loosened. The rule still says that nobody approves what they requested. It left the organisation chart and moved to the request.

```svg alt="Above, two people per task for two tasks and only one for the third, with an empty place; below, three people acting and two as backup" legenda="Each colour is a task: request, approve, carry out. They are the same five people in both drawings. What changes is where the rule was placed."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">five people, three conflicting tasks</text><text x="14" y="58" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Each person has one fixed task</text><g opacity="1"><circle cx="40" cy="84" r="9" fill="#6aaeff"/><path d="M26 114q0 -18 14 -18t14 18z" fill="#6aaeff"/></g><g opacity="1"><circle cx="96" cy="84" r="9" fill="#6aaeff"/><path d="M82 114q0 -18 14 -18t14 18z" fill="#6aaeff"/></g><g opacity="1"><circle cx="152" cy="84" r="9" fill="#facc15"/><path d="M138 114q0 -18 14 -18t14 18z" fill="#facc15"/></g><g opacity="1"><circle cx="208" cy="84" r="9" fill="#facc15"/><path d="M194 114q0 -18 14 -18t14 18z" fill="#facc15"/></g><g opacity="1"><circle cx="264" cy="84" r="9" fill="#f472b6"/><path d="M250 114q0 -18 14 -18t14 18z" fill="#f472b6"/></g><circle cx="320" cy="84" r="9" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/><path d="M306 114q0 -18 14 -18t14 18z" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/><text x="14" y="142" font-size="15" fill="#fb8b8b" text-anchor="start">one missing: no backup for the third task</text><path d="M14 158H386" fill="none" stroke="#334155" stroke-width="2" stroke-linecap="round" /><text x="14" y="184" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">The task changes with each request</text><g opacity="1"><circle cx="40" cy="210" r="9" fill="#6aaeff"/><path d="M26 240q0 -18 14 -18t14 18z" fill="#6aaeff"/></g><g opacity="1"><circle cx="96" cy="210" r="9" fill="#facc15"/><path d="M82 240q0 -18 14 -18t14 18z" fill="#facc15"/></g><g opacity="1"><circle cx="152" cy="210" r="9" fill="#f472b6"/><path d="M138 240q0 -18 14 -18t14 18z" fill="#f472b6"/></g><g opacity="0.55"><circle cx="208" cy="210" r="9" fill="#a9b7c6"/><path d="M194 240q0 -18 14 -18t14 18z" fill="#a9b7c6"/></g><g opacity="0.55"><circle cx="264" cy="210" r="9" fill="#a9b7c6"/><path d="M250 240q0 -18 14 -18t14 18z" fill="#a9b7c6"/></g><text x="14" y="268" font-size="15" fill="#34d399" text-anchor="start">three act, and two are left as backup</text></svg>
```

It is the best example of adaptation this lesson knows. The same function, the same strength, another form. The price is clear too. The system has to remember who did what on each request and refuse a repeat. Five people have to learn three jobs. And a group of three who agree to commit fraud can do so, in either form.

::: limite What the program does not see
That two people in the team are married, or that one is the other's manager and "approve" means obey. That emergency access, used at three in the morning, usually skips all three duties. Separating tasks protects against one person's error and one person's temptation. Against a group, something else is needed.
:::

## Ipê's plan, redone with the three questions
Go back to the six-line chart and add the missing column, that of the lightest form with the same effect.

| Practice | Function | Light form at Ipê | Proof left behind |
|---|---|---|---|
| ADR | Not arguing again in six months | One page, written in the meeting itself | The file, with a date and a trigger |
| Context diagram | Knowing who is affected when something changes | One diagram, reviewed when a supplier joins | The date of the last check |
| Access review | Removing what was left over | A spreadsheet read aloud | The list of what went |
| Penetration test | Hearing where we are open from someone who does not know us | Hired, with the scope on what is ours | A report and a plan for fixes |
| Rule in the pipeline | Catching the error before it goes live | One fixed question in the review of each change | The answer, written beside the change |
| Board | Seeing the whole | The last ten minutes of Monday's meeting | The ADRs opened there |

The last two rows had been turned down, and they came back at a cost of minutes. Ipê did not need the board. It needed the board's **function**, and that fitted into ten minutes. The rule in the pipeline is still postponed as automation and begins to exist as a question. A question fails more often than a test, because it depends on memory. It also finds things the test would not, and it teaches the team how to write the test when the time comes.

## Ipê's half-year, after the meeting
A plan only shows its worth when it meets a bad month. Here is what happened to Ipê's, in an invented half-year.

**January.** The first access review takes seven hours, and not four. Three went on finding out how many systems the credit union has. There were eleven; the team had bet on seven. The context diagram, made in the same week, gains four boxes. The two practices, which seemed separate, fed each other.

**March.** The penetration test report arrives with 23 findings. Only two are serious, and one of them is in a system that was not on January's list. Téo spends the month's four hours reading with the firm they hired, and not following it from a distance.

**April.** One person goes on leave for three weeks. The plan had 14 hours out of 20, and now there are 16. It still fits. With the 24 hours that Breno wanted to add to the plan, April's review would not have happened. **The slack was the part of the plan that nobody had defended.**

**May.** The third complete month. Ipê can move up, and Jandira asks what for. It is the best question of the half-year. Moving up means turning a question into an automatic test, and the candidate already exists: the question "does this data leave our network?" caught the same error three times. They automate **that** rule, and not the ten in Breno's model.

**June.** The review fails. Nobody knocked it down: the person who did it was moving a supplier across. Ipê agrees with the neighbouring credit union to swap reviewers in peak months. The repair was not "more discipline". It was not depending on one name.

Notice how many decisions came from numbers the plan did not have: eleven systems, 23 findings, three repeats. A small plan under way produces the information that the large plan pretended to have.

# linhas
## The regulation read with a ruler in hand: what it lets you adjust
Wilma read two articles aloud. It is worth reading the rest with three pens, one for each kind of sentence. This is a reading of Resolução CMN 4.893 in the wording in force since the change of December 2025, made on 29 December 2026. Confirm with your legal team whether it covers you and what has changed since.

| What the regulation says | What kind of sentence it is | What Ipê adjusts |
|---|---|---|
| The policy must suit size, risk profile, business model and data sensitivity (art. 2, § 1) | **Graded** | The length and detail of the document |
| A cooperative credit system may have a single policy (art. 2, § 2, II) | **Shareable** | Who writes and maintains it |
| The controls include, at a minimum, fourteen items, from authentication to intelligence in the cyber environment (art. 3, § 2) | **Floor** | The form of each one, and not the list |
| The review of permissions is periodic and timely, especially for outsourced staff (art. 3, § 9, II) | **Floor without a number** | The interval, with a written reason |
| The penetration test is done at least once a year (art. 22-A, I) | **Floor with a number** | Nothing in the deadline; the scope, yes |
| It is done independently, by a person or company hired for the purpose (art. 22-A, II) | **Floor with a condition** | Whom to hire |
| Whoever hires cloud or relevant data processing remains responsible for the service (art. 14) | **Not transferable** | Nothing |
| Policy and plan are reviewed at least once a year (art. 10) | **Floor with a number** | Nothing in the deadline |

All the rows come from the same text [@cmn4893]. The exercise is worth more than the result. A person in a hurry reads the regulation and returns "we have to do all this". Read with the three pens, it has one row that is graded, one that is shared and several that do not move. **Ipê's relief is in the second row**, and nobody at the meeting had seen it.

The sheet in the short part was also an extract. The same regulation asks for an incident response plan (art. 6), a responsible director (art. 7), a yearly report (art. 8) and a public summary of the policy (art. 5). Six lines on a chart are never "everything the regulation asks for", and the chart needs to say so.

## Sharing what does not depend on size
The single policy for the cooperative system is not an informal favour. Whoever uses that option has to make it formal at a meeting of the board of directors or, if there is none, of the executive management (art. 2, § 3). The minutes stay at the disposal of Brazil's central bank for five years (art. 23, II) [@cmn4893]. The lighter road leaves proof too.

The rule on risk management has a similar door: a cooperative system may have a centralised management structure, and institutions in the smallest segment follow a simplified structure, which must be proportional to the size of the exposure [@cmn4557, art. 3 and 4]. The two regulations say the same in different words: **the small one may share and simplify, and may not disappear**.

What can be shared? Split the work in two. The **fixed** part is the same for 5 or 500 people: reading the regulation, writing the policy, drawing up the script for the review, choosing who runs the test. The part that is **your own** grows with the organisation: checking each permission, fixing each flaw found. Only the first gets cheaper when shared. If 5 of the 8 required hours are fixed and 3 are your own, sharing the fixed part among four credit unions takes the bill from 8 to 4.25 hours, plus the time spent agreeing.

That time spent agreeing is the limit of the trick. Every extra organisation in the group brings another diary and another opinion. And there is a risk that does not appear on the spreadsheet: if all four use the same script and the script forgets something, **all four forget it**. [aula:cincofitness] proves that a shared part puts a floor under the chance of all of them failing together. Sharing the writing and keeping one person from each organisation asking "does this suit us?" costs minutes and breaks part of that floor.

The state of Washington, which audits tiny local governments, reached the same idea by another road. Its guide, made for bodies in which one person sometimes does everything, suggests seeking independent oversight from someone elected or from a neighbouring community with which the task of supervising can be **swapped** [@washington2019]. You review my access, and I review yours. It costs no money, and nobody reviews themselves.

## When the original form does not fit: the control that compensates
The American catalogue of controls, already cited in the short part, has a word for changing the form: a **compensating** control. It comes in place of another when the original is technically unfeasible, too expensive or gets in the way of the mission, and the protection is still needed [@nist80053b, p. 13].

The text gives an example that seems written for Ipê. In a small organisation, more frequent auditing, training by role or more careful screening of staff may stand in for the separation of duties. And well-defined procedures, with training and more frequent auditing, may take the place of an automated mechanism [@nist80053b, p. 13, note 33]. The document itself recognises that its starting points assume an organisation with dedicated staff, and that small towns and small businesses may not have them [@nist80053b, p. 9, note 22].

Two demands come with it. You must write down why the substitute fulfils the function and why the original could not be done. And the next note closes the door on the shortcut: a compensating control is not a way to escape the requirement [@nist80053b, p. 13, note 34].

The document applies to the government of the United States. In Brazil it lends its vocabulary and does not change a comma of the regulation: a well-written compensating control does not authorise Ipê to skip the yearly test.

## What the space agency does when it wants to skip a line
Go back to the table of six classes. The part that teaches most is in the exception procedure [@nasa7150, sections 2.2.5 to 2.2.8].

1. The request carries the reason, the risk assessment and the references that support it.
2. Whoever asks tells the level above **in good time**, and the areas that could be affected have to agree.
3. Approval belongs to the technical authority named on the line, and not to the manager who would gain time from the waiver.
4. If the system changes its use and moves to a higher or lower class, the plan is redone.

The fourth item is the one most often missing elsewhere. A class E experiment that becomes an operational tool changes class **on the day someone starts to depend on it**. At Ipê, that would be the simulation spreadsheet that Téo made in an afternoon and that management began to use for approving loans. The file is the same. The class is another. Nobody sent a notice, because nothing in the file had changed.

Translate the four items for five people, and they fit in a note: *what we are skipping, why, who would be affected, who agreed, what would make us go back*. It is an ADR. The small organisation does not need an exception process, because it already has one.

## The proof of the six months
The program used a formula for the wait. It deserves a demonstration, because intuition gets it wrong by half.

::: teorema Waiting for a run
Each month is complete with chance $p$, where $0 < p < 1$, and the months are independent. The average number of months until $k$ complete ones appear in a row is
$$ E_k = \frac{1 - p^k}{p^k\,(1 - p)} $$
:::
::: demonstracao
Let $E_k$ be the average wait. To reach $k$ in a row, you must first reach $k-1$, which takes $E_{k-1}$ months on average. Then comes one more month. With chance $p$ it is complete, and you are done. With chance $1-p$ it fails, and the count returns to zero, with $E_k$ more months ahead on average. So
$$ E_k = E_{k-1} + 1 + (1-p)\,E_k, \qquad \text{that is,} \qquad E_k = \frac{E_{k-1} + 1}{p}. $$
With $E_0 = 0$, we have $E_1 = 1/p$, $E_2 = 1/p + 1/p^2$ and, repeating, $E_k = 1/p + 1/p^2 + \dots + 1/p^k$. It is a geometric sum, and equals $\frac{1}{p^k}\cdot\frac{1-p^k}{1-p}$. The average is finite because, in every block of $k$ months, there is a chance of at least $p^k$ of finishing.
:::

The sum $1/p + 1/p^2 + 1/p^3$ shows where the weight comes from. The last month is the most expensive of all, because losing it throws away the ones before. With $p = 0.72$: $1.39 + 1.93 + 2.68 = 6.0$.

In life, months are not independent. A team that missed July because of holidays is more likely to miss August, and one that has formed the habit misses less each month. The first effect lengthens the wait, and the second shortens it. The formula gives the order of magnitude and warns that "in a row" is an expensive phrase.

## The proof of the five people
::: teorema Separating by post or by request
There are $k$ tasks, and nobody may do two of them on the same request. The team must work with any $a$ people absent.

**By post:** if each person may hold only one task, always the same, the smallest size is $k(a+1)$.

**By request:** if each person knows all $k$ tasks and may do any of them, one per request, the smallest size is $k + a$.
:::
::: demonstracao
*By post.* If some task has $a$ people or fewer, they may be exactly the ones absent, and the task is left with nobody. Each task needs at least $a+1$ people. As nobody belongs to two tasks, the groups do not overlap, and the total is at least $k(a+1)$. With exactly $a+1$ in each task, one is always left in each: the number is attained.

*By request.* A request uses $k$ different people. With $a$ absent, $k$ must remain, and the total is at least $k+a$. With $k+a$ people who know everything, $k$ remain in any absence, and each receives a task.
:::

The difference between the two is $a(k-1)$. With no absence there is no difference: that is why the rule by post looks the same on paper and breaks in January. For Ipê, with three tasks and one absence, it is 6 against 4.

The proof uses a strong assumption, that **everyone** knows how to do everything. If only two people know how to carry out the request, the team stops when both are away, however many people there are. Training is part of the control, and not an extra. It is also what [aula:pessoachave] asks for, for another reason.

## The design adapts too: the Sunday stop
So far we have spoken of paper and checking. The solution changes size as well, and the biggest discount is usually in a question nobody asks: **may the system stop?**

A good part of this level's migration block exists to change the parts with everything running: two versions of the same table, continuous copying, shadow traffic, a way back tested live. It is what you do when stopping is expensive. Ipê has an internal system for loan proposals that nobody uses on Sundays. With a four-hour stop, the change becomes: warn, close, copy, check, open. The way back is Saturday's file.

Put it through the three tests. Migration without a stop is suitable. It is not necessary, because the window reaches the same end with less weight. And what it takes away, weeks of work from five people, would come out of the access review.

The same reasoning gives another answer in the part next door. The app that receives members' payments has no Sunday. There are availability targets in regulation for those who take part in the payment scheme, and [aula:ajuste14] shows how the band follows the volume. **Two systems in the same organisation, with the same five people, call for different architectures.** Whoever applies a "company" standard gets one of the two wrong.

Three questions trade a lot of engineering for a conversation.

- *May it stop? When, for how long, and who needs to know?*
- *May the data arrive late, if the person sees its time?*
- *If it goes wrong, can it be redone by hand? How many cases a day?*

A "yes" to any of them takes one part out of the design. Write the answer down with a date, because it expires. Ipê's Sunday ends on the day the app offers loan proposals at ten at night.

## How many decision levels fit into five people?
The lesson [aula:adr] presents a ladder of five levels for the records, an original model by Sophie Pyxis, the author of the course: operational, component, platform, strategic and principle. Breno would put the whole of it on his chart. Ask what was asked of the other practices: what is its function? A level exists to change **who signs** or **what the page has to contain**. If two levels have the same people and the same page, they are one level with two names.

Téo counts the half-year's decisions. The figures are invented.

| Level | Decisions | At Ipê, who signs | What the page contains |
|---|---|---|---|
| **1 operational** | 18 | whoever did it | one line beside the change |
| **2 component** | 5 | another person, who did not propose it | one page |
| **3 platform** | 0 | nobody: there is only one team | asleep, until there is a second team |
| **4 strategic** | 3 | Téo and Jandira | cost over 3 years and personal data, with Wilma reading |
| **5 principle** | 0 | the board, by joining the single policy | the decision to join, minuted at a meeting |

Three levels are awake. The third is asleep, because the neighbour it protects does not exist. The fifth exists and takes almost no work: Ipê shares it with the other credit unions in the system.

The gain is in the first row. If all 26 decisions went through Monday's meeting, each of the 18 operational ones would wait three and a half days on average, 63 days added together, to hear "go ahead". The risk is in the second. Among five people, the temptation is to sign your own idea. Signing is one more task **within the request**, as in the proof of the five people: whoever proposes does not sign, and any of the other four will do.

**When should the third wake up?** When one team's decision surprises another for the second time. The Ipê that takes over Jatobá, in the final exercise, will have thirteen people and two sites. There, level 3 comes back on the first day.

Research gives short ladders modest support. In a company where fifteen teams were interviewed, each team decided what was its own, and only what went beyond it moved up to an architecture group or a committee [@dasanayake2017, p. 5]. That makes two steps, in an organisation much larger than Ipê. The study describes the custom and does not test whether another number would be better.

::: limite What a short ladder hides
With fewer steps, an expensive decision may slip down so as not to wait. "It is operational" becomes the sentence to watch. Once a quarter, read ten level 1 decisions and ask which would be expensive to undo. If one turns up, move it up. If three do, the rule for the level is not clear.
:::

## The whole level on one sheet: the smallest form that still works
This level has almost a hundred lessons. Nobody applies them all. The table gives, for each block, the smallest form that keeps the function in a small organisation, the sign that it has become too small and the sign that it can go. It is a judgement by this lesson, made from what each one teaches, and not the result of a study.

| Practice in the level | Smallest living form | Increase it when | Retire it when |
|---|---|---|---|
| Decision record ([aula:adr]) | One page per decision that is expensive to undo | Someone from outside asks "why is it like this?" twice | Never delete; mark as superseded |
| Out of scope ([aula:naoescopo]) | Three lines in the request | The same refused request returns under another name | The project ends |
| Options matrix ([aula:tradeoff]) | Two criteria and the option turned down | The decision changes with one point of weight | The choice can be undone in a day |
| C4 context ([aula:c4ctx]) | One diagram, with people and neighbouring systems | A new supplier joins | The system goes offline |
| Containers ([aula:c4cont]) | One diagram per system that keeps data | Two people draw different versions from memory | There is one part, and everyone knows it |
| Tested rule ([aula:fitness]) | One fixed question in the review | The question catches the same error for the third time | The rule fails nothing in a year and nobody knows its function |
| Splitting into services ([aula:micro]) | Do not split; modules with a boundary | Two teams need to release at different rhythms | The parts only ever change together |
| Mesh and gateway ([aula:mesh], [aula:gateway]) | One front door, no mesh | The same retry code appears in five services | The door only passes things on |
| Gradual diversion ([aula:strangler]) | One journey, with a date to switch off the old one | The first one finishes | The legacy is switched off |
| Daily check during migration | Count and add up on both sides | A difference takes more than a day to explain | The migration ends, and not before |
| Threat model | Four questions about the context diagram | Sensitive data or outside access arrives | Never; the frequency changes |
| Least privilege | A monthly spreadsheet of what was used | The list takes more than an hour to read | Never |
| Real time | Tell the person the time of the data | Someone loses money by reading an old number | The use ends |

The fourth column is the one nobody writes. A practice with no exit condition only grows. The three that say "never" protect things that do not end: the memory of decisions and the front door.

The third column has a pattern. The signs say nothing of the number of people or of maturity. They speak of **something that repeated itself**. A question asked twice, an error caught three times, a difference that took too long. The right size shows itself in use.

# quebre
## The column vanished, and the chart became more convincing
Breno removed the "required" mark to clean up the page. The damage did not come from bad faith. It came from a principle of good presentation applied to the wrong column.

The chart without the column has a dangerous property: it is **coherent**. Each practice waits its turn, the ladder is handsome and the footnote gives a reason. Whoever receives it among the directors has no way to notice the gap, because what is missing leaves no hole. The ugly chart, with a mark spoiling the order, was what forced people to ask.

The structural repair is small. Put things of different kinds on two sheets. On the first, the requirements: name, article, chosen form, date. On the second, the choices: function, hours, maturity. Nobody can "wait for maturity" on a sheet where that column does not exist.

## A real case: the light version nobody had defined
In the 1990s, the United States space agency made a large adaptation. Instead of a few enormous missions, many smaller ones, with less money and less ceremony. The motto promised to do things faster, better and cheaper. In 1999, two missions to Mars were lost in under three months.

The first loss became famous for a mix-up of units of measurement, which other lessons in the course tell. What matters here is what the inquiries found around it.

The independent team that assessed the whole programme made a search that looked bureaucratic: for the definition of the motto. **It found no established one**, and had to write its own to be able to assess anything [@mpiat2000, p. 11 of the PDF]. For years, each project had decided for itself what to cut. The same team calculated that the project behind the two missions received at least 30% less money than it needed [@mpiat2000, p. 25 of the PDF].

The other inquiry, the one into the accident, described the movement in terms that fit any company: scope and novelty grew while cost fell, until the risk went beyond the acceptable on some projects [@mib2000, p. 11]. And it stated that the processes already existed: most lost missions and serious errors came from a failure of communication or from not following them [@mib2000, p. 7-8].

The outcome surprises anyone who expects praise for bureaucracy. The independent team **kept the idea**. It said that the light way works if properly applied, and recommended continuing with it [@mpiat2000, p. 9 of the PDF]. The software rule with classes, read in the sections above, does what was missing: it says in writing what may be left undone, in what kind of system and with whose signature. That link between the case and the rule is this lesson's reading; the inquiries did not mention it.

Bring it to five people. "Here we do the lean version" is a sentence without content until someone writes down **what the lean version left out**. Write the list of what will not be done, as [aula:naoescopo] teaches. If it alarms whoever reads it, that is because it was working as a secret.

::: limite What the case does not prove
There are two missions, judged after the loss, by people who already knew the ending. Other missions run in the same light way went well. The case does not show that a missing definition causes accidents. It shows that, without one, nobody could say whether a cut had gone too far.
:::

## Exempting small ones has side effects too
"Then the law should excuse those who are small." It is a serious position, and there is evidence on both sides.

In the United States, a law of 2002 began to require listed companies to assess their own internal controls. The smallest were given more time, with a cut-off at 75 million dollars of shares in circulation. The cut-off created an experiment by accident.

::: debate The same rule for all, or an exemption for small ones?
**The rule weighed.** Peter Iliev compared companies on either side of the cut-off. The requirement led to more conservatively reported earnings, as intended. It also brought real costs. On balance, it reduced the market value of small firms [@iliev2010].

**The exemption weighed too.** Feng Gao, Joanna Wu and Jerold Zimmerman looked at those left out. Some companies now had a reason to **stay small**: they invested less, paid out more cash to shareholders and disclosed more bad news than the comparison firms [@gao2009].

**Where that leaves Ipê.** Both effects come from the same design, a step. Whoever is near it pays or shrinks. A rule that follows size gradually, like the Brazilian one when it speaks of a policy that *suits*, avoids the step and creates other work: someone has to argue what is suitable, and write it down. We read the abstracts of the two studies, on listed companies in another country.
:::

[aula:ajuste18] brings the Brazilian case of a cut-off by number of employees. The general pattern is that every ruler with a step also becomes an incentive.

## The light control that controls nothing
The monthly spreadsheet is a good light form. It is also the place where control dies without a sound. Four common deaths, with the sign of each.

| How it dies | The sign | The repair |
|---|---|---|
| **Every month the same.** The list is signed and nothing goes | Twelve months without a removal | Plant a test permission and see whether anyone notices |
| **The reviewer is the one who grants.** In practice, people approve themselves | The same name in both columns | Swap reviewers with the neighbouring organisation |
| **The list arrives wrong.** The system exports only the users active in the central register | Someone signs in to a system that is not on the list | Start from the systems, and not from the people |
| **The reason became a code.** "Kept, in line with policy" | No sentence that another person could understand | Demand the name of the task that uses the permission |

The first repair deserves a word. Planting a known error is the cheapest way to test a human check, and [aula:antiadr] shows how to estimate what got through from what was found. Give notice beforehand that this sometimes happens. A secret trap teaches the team to distrust you, and not the spreadsheet.

## Row 14 of the spreadsheet is Jandira
The first of the four deaths has a version that does not fit in the table. The list is read, permissions are removed, and there is **one row that nobody reads aloud**.

February, a Monday. The five people in technology at Ipê and the general manager are around the table. Nilo, who joined last, reads the spreadsheet.

"Row 12, Rúbia, account look-up, used yesterday." Kept.

"Row 13, test user, not used since August." Removed.

"Row 14, Jandira. Approves supplier payments. Makes supplier payments. Last used in November."

Nobody speaks. Jandira is looking at her phone. Téo says: "Next".

### Five people who like one another
There is a good story behind the silence. In November two people were on leave, and the data centre's electricity bill fell due that afternoon. Jandira asked for the access, approved, paid and saved the day. Then she forgot. It was also she who defended, before the governing board, the 20 hours of architecture a month. Téo knows this, and thinks it ugly to correct the person who protects him.

Nilo saw the pause. In three seconds he learnt a rule that is written nowhere: the spreadsheet applies as far as row 13.

It remains to say what the row allows. To approve and make the same payment is what separation by request forbids to any of the five. If Jandira's password is stolen, Ipê's whole control falls through there. And on the day money goes missing, the first question will be for her, and she will have no way of proving that it was not her.

A small organisation reviews itself with people who have lunch together. Yuyan Guan and colleagues looked at a much weaker tie. In China, they compared audits in which the auditor had been to the same university as the executives of the company audited. In those cases favourable opinions were more frequent, above all for companies in difficulty, and the accounts were corrected downwards more often later on [@guan2016]. We read the abstract. It is an association, in company audits in another country, and it does not speak of credit unions. It serves as a warning: **if the same university already weighs, the same table weighs more**, and nobody has to lie for that to happen.

### Three ways of going back to row 14
Nilo could have asked on the spot. That would be correct, and it would leave him alone, with the manager on one side and the silence of four colleagues on the other.

Téo could speak to her in private and delete the permission that afternoon. It is kind, and it hides the repair. Nilo would go on thinking that row 14 is forbidden.

What Téo does joins the two. That afternoon he goes to her office. "I skipped your row today, and the mistake was mine. You have been able to approve and make payments since November. May I ask for something? In March we start with you, and you are the one who reads."

Jandira laughs, gives up the access there and then, and agrees. In March she opens the meeting like this: "Row 1, me. There was something here that should not have been, since November. It is gone. Who is next?". It took twenty seconds. Nilo laughed too.

There remains the month in which she does not feel like laughing. So Ipê makes an arrangement with the neighbouring credit union: the manager over there reads the rows of the leadership here, and the other way round. That makes 5 hours a month in place of 4, and the plan goes from 14 to 15 of the 20.

**What was lost.** One hour of slack, and a little intimacy. An outsider now knows who can do what at Ipê, and it had to be written down what she may keep. Téo had a bad afternoon before knocking on that door.

::: exercicio You are Nilo
You read the row of the most powerful person in the room, and someone says "next". Write what you say there, in up to three sentences. Then write what you do if she herself answers: "You can leave that one".
:::
::: solucao
In the room: "So that I fill it in properly: do I put kept or removed? If it is kept, I need the name of the task that uses it". If she answers "you can leave that one": "Right. I will write 'kept, on request, no task given', with today's date, and we will look at it again in March".

After the meeting, a word with whoever runs the review, and not with colleagues over coffee.

**Marking, from 0 to 5.** Asks about the field in the spreadsheet, and not about anyone's honesty (1). Makes the same demand as on the other rows (1). Does not argue with the boss in public (1). Leaves the decision recorded as it was (1). Takes the matter to whoever can change the order of reading (1).
:::

**One step up.** A principal does not measure the review by what was removed. They pay attention to **how the row of the person in charge was read**: in the same tone, or in a pause. Those who run the organisation may find an old sentence of their own there. In Ipê's first year, Jandira said fondly: "Between us, there is no need for that formality". That was the sentence Téo obeyed when he said "next".

## Hiring takes away the work and leaves the responsibility
Small organisations buy ready-made. It is a good choice, and the one that produces the most misunderstanding: thinking that the risk left with the work.

The review of small enterprises found that misunderstanding in two studies of the cloud. They suggest that companies perceive less risk for two reasons: they assume the provider looks after what is theirs, and they do not see the new risks of putting their infrastructure in someone else's house. The review warns that no paper tested these hypotheses [@junior2026, p. 13]. The same page brings the other side, with studies in which outsourcing improved availability and incident response. Both can be true in the same company, in the same month.

For relevant cloud and data processing services, the Brazilian regulation settles the responsibility part in one sentence. The institution that hires answers for the reliability, integrity, availability, security and secrecy of the service it hired. It must also have its **own competence** to manage what it hired [@cmn4893, art. 12, § 4, and 14]. Nobody can outsource the ability to understand the report.

For Ipê, the same logic rewrites the 4 hours of the penetration test. The extension is this lesson's own: those two articles do not speak of it. The hours are not for "following it". They are for someone in the organisation to read each finding and be able to say what it would allow. If nobody can, the first question to the firm should be: "how much does it cost to explain it to us?".

## A small organisation can also copy the wrong small one
The neighbouring credit union has five people, ten years behind it and a system it bought. Ipê has five people, a system of its own and two new suppliers. The neighbour's plan looks more trustworthy than the bank's, because the size matches. What decides the architecture, though, is what each has **built and exposed**.

The vice has a sign. The conversation ends with the sentence "they are our size". Ask for three more facts before copying: what they built in-house, who comes in from outside and what they would lose on a bad day. If all three are similar, copy with gratitude. [aula:ajuste14] tells what research found about those who imitate.

## The ladder can turn into a promise about people
"We are level 1" begins as a description of habits. Repeated for six months, it becomes a description of people. Téo starts to hear that the team "is not mature", and the phrase enters the conversation about pay.

The scale in this lesson measures one thing: how many months in a row two habits happened. It does not know whether Téo is a good architect. It does not know whether one of the five was caring for a parent in June, the month the review failed. Use the number to decide the size of the next step, and never to compare people or organisations. [aula:medonumero] shows what happens to the record when it starts to judge whoever keeps it.

## When a client's demand is greater than the law's
There is a third kind of kitchen, which the picture did not show: the small one that sells to a large one. The contract arrives with an annex of two hundred questions and a demand for a board, a forty-page policy and a certificate.

Three honest ways out, from the most used to the least.

- **Answer with the function.** "We have no board. Expensive decisions are recorded on one page and reviewed by another person; three examples attached." Many people who send the questionnaire accept, because what they needed was an answer that would survive an audit.
- **Accept with a date.** "We will have an outside review by June." It holds if the contract's money pays for the work, and if the date is true.
- **Turn it down.** A contract that demands 30 hours a month from someone who has 20 is a request to lie.

The dishonest way out is to write the forty-page policy that nobody will follow. It settles the sale and creates evidence against you on the day of the incident. The security block of this level has a lesson on answering these questionnaires by linking each answer to a piece of evidence.

## When copying it whole is the best adaptation
After so many warnings, the opposite has to be said too. Do not adapt encryption, the way passwords are stored, authentication protocols or the message format of a network you take part in. In those cases the function depends on the exact form, and a small change destroys everything without a sign.

Nor should you adapt what you do not yet understand. A practice with a known result, copied whole for three months, teaches more than a version invented on the first day. This lesson's rule: **adapt what you can explain; copy what you cannot yet; and turn down what nobody can explain**.

# agora
## For Monday: one sheet with two faces
It takes an hour and needs three people: someone who does the work, someone who decides and someone who reads the regulation or the contract.

1. **Ten minutes.** Write the ceiling: the hours a month that truly exist, after leave and on-call duty.
2. **Twenty minutes, first face.** List what is required, with the article or clause. Colour each line: floor, graded, shareable or not transferable. Put down the chosen form and the date.
3. **Fifteen minutes, second face.** List the practices you have chosen or want to choose. For each one, the function in a sentence. Whoever cannot write the function crosses the practice out until they can.
4. **Ten minutes.** Add up. If it goes over the ceiling, do not cut from the first face. Look for a lighter form, or for someone to share the fixed part.
5. **Five minutes.** Write what would make each line on the second face grow and what would retire it. Mark who looks again, and when.

A sheet filled in by one person alone will not do. The value lies in the moment when someone says "I thought that was compulsory" and another replies "and I thought it was not".

## The conversation Téo needs to have with Jandira
Téo wants to reduce a practice. Compare two ways of saying it.

*The first:* "Jandira, there are five of us. We cannot keep doing an access report every month."

*The second:* "Jandira, the access review stops someone who has left from still getting in. Today it takes me four hours, and two of those go on gathering the lists. I propose reviewing monthly the systems that touch money and quarterly the others. What becomes less protected: a forgotten access in the notices system could last up to three months. If one such case turns up, I go back to monthly. The regulation asks for it to be periodic and timely, and Wilma would read it with me to see whether three months can be defended."

The first is true and asks for trust. The second can be contested in every sentence. **That is what makes it good.** Jandira can say that the notices system holds everyone's telephone number, and the proposal improves on the spot.

## Exercises
People, organisations and figures are fictional. Answer in writing before you open the solution.

::: exercicio 1. Basic: function, form or proof?
Classify each sentence: (a) "the board meets on Tuesdays"; (b) "nobody releases without another person having read it"; (c) "the minutes with three names are in the folder"; (d) "the diagram is on the corridor wall"; (e) "we know who is affected if the supplier goes down".
:::
::: solucao
(a) form. (b) function, stated as a rule; the form may be a review in the tool, by e-mail or side by side. (c) proof. (d) form, and perhaps proof, if it has a date. (e) function: it is the question the context diagram answers.

Notice that (b) and (e) stay true in an organisation of five or of five hundred. The other three change. If you took (a) for function, go back to the first section: meeting on Tuesdays prevents no harm.
:::

::: exercicio 2. Basic: with how many should you share?
The two required practices cost 8 hours a month: 5 fixed, which can be shared, and 3 of your own. Each extra organisation in the group adds half an hour of agreeing for everyone. How many give the lowest cost for each? Is it worth going from three to four?
:::
::: solucao
The cost for each is $c(m) = 5/m + 3 + 0.5\,(m-1)$. With one, 8.00. With two, 6.00. With three, $1.67 + 3 + 1 = 5.67$. With four, 5.75. With five, 6.00. Three is the best number, by very little.

Almost all the gain is in the **first** partnership: two hours a month. From the second to the third it is twenty minutes. A credit union that waits to form a group of five before starting loses what it could already have with one neighbour and a coffee. And the sum does not see the shared risk: with three using the same script, one oversight counts for three.
:::

::: exercicio 3. Intermediate: the spreadsheet that changed class
Téo wrote a spreadsheet in an afternoon to simulate instalments. Management liked it. Eight months later, it decides whether a loan request goes to analysis or is refused at once. Nobody changed a formula. What changed, which practices now apply and who should have noticed?
:::
::: solucao
The use changed, and the class comes from the use. Before, an error annoyed Téo. Now, it refuses credit to a person who will not know why.

What now applies, in its smallest form: an ADR saying that the spreadsheet decides and what it does not consider; a second person who can read it; ten known cases to check at every change; a record of who was refused and under which rule; and a way for the person to ask for a review. Brazil's data protection law has rules on automated decisions, and Wilma needs to join the conversation.

Who should have noticed is not a person. It is a question at Monday's meeting: "has anyone started to depend on something that was a draft?". Blaming management or Téo leaves the hole open for the next spreadsheet.
:::

::: exercicio 4. Intermediate: three in a row or three in four?
Jandira proposes loosening the rule: a team moves up with three complete months **in any window of four**. With $p = 0.72$, the average wait falls from 6.0 to 4.6 months. With $p = 0.50$, the chance of moving up within six months goes from 31% to 48%. Which rule do you defend for (a) giving up a manual check and (b) starting to write ADRs in two systems instead of one?
:::
::: solucao
Both rules err, in different directions. The harder one makes those who already have the habit wait. The looser one lets through almost half the teams that miss every other month.

(a) Keep the hard one, and perhaps ask for four. Giving up a check is difficult to notice when it goes wrong, and the harm shows up far away. It is worth paying in waiting. (b) Use the loose one, or none. Writing one more record costs an hour and can be undone in a day. Demanding six months of proof for that is protecting the organisation from a good habit.

The right rule depends on the cost of erring to each side. It is the same logic as [aula:reversivel], applied to the team itself.
:::

::: exercicio 5. Advanced: not everyone can carry it out
At Ipê, all five people can request, four can approve and only two know how to carry out the request. Nobody does two tasks on the same request. (a) Does the team withstand any one absence? (b) And two? (c) What training, and of how many people, would make it withstand two? Prove it.
:::
::: solucao
Call R, A and C the groups that can request, approve and carry out, with 5, 4 and 2 people. A request can be served when three different people can be chosen, one from each group. Hall's theorem says when that happens: every set of tasks must have, counting those who can do any of them, at least as many people as there are tasks.

(a) Yes. With one absence, at least 1 remains in C, 3 in A and 4 in R. A single task: there is someone. Two tasks: the union has at least 3 people. All three: 4 people. The condition holds.

(b) No. If both people in C are away, nobody carries out the request.

(c) Two absences leave C with at least one person if C has three. So the smallest change is to train **one** person. Check the rest: A keeps at least 2, R keeps 3, the union of A and C at least 2, and the three together 3. The condition holds.

This lesson's theorem asked that everyone know everything. Hall's shows that one more person in a single place already reaches the same resistance. Well-placed training costs less than training for all.
:::

::: exercicio 6. Advanced: how many spreadsheets equal a tool?
An undue permission arises on some day. A review every $T$ days finds it with chance $q$; if it does not, it tries again next time. (a) Show that the average time of exposure is $T\left(\frac{1}{2} + \frac{1-q}{q}\right)$. (b) Compare the monthly spreadsheet with $q = 0.7$, the fortnightly one with the same $q$ and a weekly tool with $q = 0.95$. (c) Does the fortnightly spreadsheet compensate for the missing tool?
:::
::: solucao
(a) From the moment it arises to the first review, half an interval goes by on average. The number of reviews that fail before the first that finds it averages $(1-q)/q$, and each failure costs another $T$ days. Add the two.

(b) Monthly, with 30 days: $30 \times (0.5 + 0.429) = 27.9$ days. Every 15 days: $15 \times 0.929 = 13.9$. Tool: $7 \times (0.5 + 0.053) = 3.9$.

(c) In part. Doubling the frequency halves the exposure, and doubles the work. To equal the tool with $q = 0.7$, the spreadsheet would have to be done every 4.2 days. Nobody will. An honest text would say: "the review every 15 days brings average exposure from 28 days down to 14; the tool would bring it down to 4; we accept the difference until December, in writing".

The fragile assumption is an equal $q$ on every attempt. If the exported list forgets a system, a permission in that system has $q = 0$, and the exposure never ends. Checking the **list** is worth more than checking more often.
:::

::: exercicio 7. Advanced: write the refusal
A large client demands "an architecture board with monthly minutes" from a company of nine people. Write the reply in up to six lines, without lying and without losing the client.
:::
::: solucao
One possible reply: "There are nine of us and we have no board. What we understand it would guarantee you: that expensive decisions are reviewed by more than one person and can be consulted later. We do that with a one-page record per decision, reviewed by someone who did not propose it. The last four are attached, with third parties' names removed. If your audit needs the word 'minutes', we can gather the month's records into one dated file. Is there a decision of ours that you would like to see before it is made?"

A good reply has four parts: the truth about the form, a reading of the function, the proof and an offer that costs little. The last question is the strongest, because it exchanges paper for participation. Points are lost by whoever promises the board and by whoever answers with irony about bureaucracy.
:::

## A qualifying question: two credit unions become one
::: exercicio 8. The ninety-day plan
Ipê is going to take over Jatobá, a fictional credit union with 8 people in technology. Together they have 65 hours a month for architecture: 20 from Ipê and 45 from Jatobá. The takeover is in 90 days, and the two systems will live side by side for a year. Facts on the table:

1. Jatobá says it is at level 3. It has twelve practices in a manual. In the last quarter, five happened.
2. Jatobá's last penetration test was done by its own team. Ipê hired out its own.
3. In the access review, Ipê removed four permissions last month. Jatobá, none in fourteen months.
4. Both belong to the same cooperative system and say they use the single policy. Nobody can find the minutes.
5. Jatobá has 40 rules in its pipeline. In a year, 31 never failed anything, 6 failed something and were always waived, 3 failed something and led to a fix.
6. Breno proposes, "now that there are thirteen of us", a 16-hour board and Jatobá's manual for everyone. His plan adds up to 92 hours.
7. Two people from Jatobá have asked to speak in private.

Write the plan, with hours, and say what you still do not know.
:::
::: solucao
**What the sum already decides.** 92 hours do not fit into 65. The conversation about preference was over before it began.

**The requirements, first.** Jatobá's penetration test: what the team did may be useful, and it does not meet the condition of independence in article 22-A. Hire now, 4 hours, plus 4 for Ipê. Access review in both, 4 and 6 hours. The minutes for the single policy: search for a week and, if they do not turn up, take the matter to the board of directors and make it formal; about 3 hours, once. Subtotal: 21.

**What the takeover creates.** A shared context diagram, with both systems and whoever depends on them, 4 hours. Decision records, 4, now with level 3 awake, because there are two teams. A daily check between the systems while they coexist, 16. It is the most expensive practice and the only one neither of them had. Subtotal: 24.

**The 40 rules.** Keep the 3 that led to a fix. The 6 always waived have two explanations: the rule is wrong, or the waiver is. Look at the last six cases of each. The 31 silent ones may be protecting something or may be switched off; introduce an error on purpose in a rehearsal environment and see which react. Three hours a month.

**Sum:** $21 + 24 + 3 = 48$. That leaves 17 in the first month and 20 in the following ones, when the minutes leave the bill. What is left is the reserve for whatever coexistence brings.

**What is turned down, and why.** The board: thirteen people in two towns may need its function, seeing the whole, and a weekly half-hour meeting with the records open fulfils that for three months. The manual of twelve practices: five are real. Ask which and why they survived; they know something.

**The most important fact** may be the seventh. Two people who ask to speak in private, in an organisation that says it is level 3 and has not removed a permission in fourteen months, may want to tell you why. Listen before writing the plan, and protect whoever spoke.

**What is not known.** Whether Jatobá has live access for people who have left. What the internal test found and whether it was fixed. Whether the rule that covers the credit union changes after the takeover. What the people at Jatobá think they are going to lose.

**Marking criteria.** (1) Put the requirements before the sum and noticed the lack of independence in the test: 2 points. (2) Treated "level 3" as a claim to check, and not as a fact: 2. (3) Saw that zero removals in fourteen months is an alarm: 1. (4) Included the daily check, which nobody asked for: 2. (5) Separated the three groups of rules and proposed how to test the silent ones: 1. (6) Gave the board's function somewhere to go, instead of only turning the board down: 1. (7) Listened to the two people before closing the plan: 1. Postponing the takeover can also be defended, for the same mark, if the text shows what would be gained and who would pay. A plan of exactly 65 hours loses a point: without a reserve, the first surprise knocks over a requirement.
:::

## A research project that fits into a semester
**Question.** Does writing down the function of a practice before discussing its form make small teams choose lighter forms without losing protection?

**Who.** From 24 to 30 teams of 3 to 10 people, from cooperatives, clinics and small software companies, randomly allocated to two groups.

**Design.** The teams receive the same fictional requirement and the same ceiling of hours. One group fills in the sheet of function, form and proof. The other receives a ready-made model of a light practice and adapts it. Six weeks later, a person who does not know the group introduces an agreed problem, such as an account with no owner, with the management's permission.

**Measure.** Hours spent, whether the problem was found and in how many days, and whether the practice was still happening at the end.

**Threats.** A team that agrees to take part already cares about the subject. Six weeks measure a beginning, and not a habit. And the planted problem may be more visible than real ones.

**What would change the conclusion.** If the group with the ready-made model finds the problem at the same rate, this lesson's sheet is a step you can do without, and it would be better to hand out good models.

# lembrar
## What is firm and what is a bet
| Statement | Standing |
|---|---|
| A requirement does not wait for maturity | the text of the regulation, read, for those it covers |
| A cooperative system may have a single policy, with the option on record | the text of the regulation |
| Compliance takes a larger share of spending in smaller banks | measured for ten years in one country, with figures the banks declared themselves |
| Three months in a row take much longer than three months | proved here, with independent months |
| Separating by request needs fewer people than separating by post | proved here, if everyone knows the tasks |
| More systems engineering goes along with better schedule and cost | an association in 48 programmes; no clear relation to technical quality |
| Ready-made solutions do not suit small companies | repeated in a quarter of the literature; the cause was not investigated |
| The table of smallest living forms | a judgement by this lesson |
| Writing the function before the form improves the choice | a bet by this lesson, with a test proposed |

## What is in dispute today
::: debate Who should prove that the light form works?
**Whoever proposes it.** It is the space agency's position: the request carries reason, risk and signature [@nasa7150, section 2.2.5]. Without that, "we adapted it" becomes the polite name for "we did not do it".

**Whoever demands the heavy one.** If three quarters of organisations cannot meet a form, the form is badly designed, and the cost of arguing always falls on those with the fewest people. The review of small enterprises shows the gap: many texts say the solutions do not suit, and none investigates why [@junior2026, p. 10].

**This lesson's position.** The proof stays with whoever proposes, and it has to fit on one page. A request for an exception that takes longer than the requirement is a refusal in disguise.
:::

::: debate Does sharing controls among small organisations raise or lower the risk?
**It lowers it.** Those who would have had no review at all now have one, done by someone from outside. It is the swap suggested by the Washington guide [@washington2019, p. 6].

**It raises it.** The same script, the same provider and the same mistake now apply to everyone on the same day. What was an incident in one organisation becomes an incident in twenty.

**Where each side is right.** Share what is **knowledge**: models, scripts, readings of the regulation. Think twice before sharing what is **operation**: the same key, the same server, the same person on call. In the first case, a common mistake can be corrected by anyone who notices it. In the second, everyone stops together.
:::

## Open questions, and how to investigate each one
::: aberto Why do ready-made solutions not suit?
The 2026 review shows that this is asserted and not explained [@junior2026, p. 10]. **Question:** what gets in the way, among time, money, language and the assumption that there is a department? **Method:** follow ten organisations while they try to apply the same model, noting where they stop. **Threat:** those who are watched try harder. **Would change the conclusion:** if all stopped at the same point, the problem would lie with the model, and not with size.
:::

::: aberto How much weight does the Brazilian grading really take off?
Brazilian regulation grades and allows sharing [@cmn4557, art. 3 and 4]. In this search we found no study that measured the hours a small credit union spends on complying with the technology part. Emelly de Lima studied operational risks in one credit union and found cybersecurity among the most important, beside people management. She also saw that each manager ranked different things first, and recommended aligning the strategy [@lima2023, abstract]. **Question:** does sharing the policy through the cooperative system reduce hours, or only change who spends them? **Method:** a diary of hours in credit unions with their own policy and with a single one. **Threat:** those who join the single policy were already different before.
:::

::: aberto When does a light form stop working?
The signs in this lesson's table speak of things that repeat. **Question:** how many repeats come before a real incident? **Method:** read incident records from small organisations and look, in the six months before, for repeated questions and errors. **Data:** existing records, with names removed. **Threat:** after the incident, every sign looks clear; periods without an incident must be read too, without knowing which is which.
:::

## What would make this lesson change its advice
- A study with small organisations showing that the heavy form, copied whole, protects more than the light one explained. The rule of adapting what you can explain would fall.
- A change in the regulation that removed the cooperative system's single policy or set a fixed interval for the access review. Read the text in force again before using the table.
- Evidence that separating by request is easier to get round in practice than separating by post. The theorem would still be right, and the recommendation would not.

## Four questions to take with you
1. **What harm does this practice prevent, in one sentence?**
2. **Is there a lighter form with the same effect, and what proof does it leave?**
3. **What did the rule fix, what did it grade and what does it let you share?**
4. **What, on repeating itself, will tell us that it has become too small?**

If there is room for only one, take the first. Breno could not answer it for the board, and the whole meeting would have lasted five minutes.

The next lesson, [aula:revisao15], takes the labels off. Decisions, diagrams and migrations appear together, and the first task will be to find out which of them the problem belongs to.
