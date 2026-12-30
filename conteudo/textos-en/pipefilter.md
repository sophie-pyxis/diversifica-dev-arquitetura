# ideia
## The hose came eight years before the pipe
On 11 October 1964, Doug McIlroy closed an internal Bell Labs memo with a four-point summary. The first point asked for a way to connect programs as you would screw on another length of garden hose, whenever the data needs working on in a different way [@mcilroy1964]. Unix did not exist yet. Work ran in batches, with cards and tapes carried from one machine to another.

Pipes only appeared in Unix in 1972. Dennis Ritchie tells the story of the delay without sparing himself. McIlroy sketched the idea on a blackboard, and it intrigued the group without moving anyone to act. The objections still sound reasonable: the notation was strange, it was not clear how to tell a parameter from a file, and a model with one input and one output seemed too tight. Years later, Ritchie calls this a failure of imagination [@ritchie1984].

The first notation reused the sign for redirecting to a file:

```text
sort input >pr>opr>
```

It lasted a few months. Passing a parameter to `pr` needed quotation marks, and the same line could be written in several ways. Then came a sign used only to separate stages [@ritchie1984]. McIlroy adds a measure of the gain: the explanation took almost a page of the manual in the third edition and fitted into four sentences in the fourth [@mcilroy1987, p. 8 of the PDF].

Installation was quick. McIlroy reports that Ken Thompson wrote the system call, changed the command interpreter and adapted several utilities in one night, and that the next day was one of euphoria over one-line programs [@mcilroy1987, p. 9 of the PDF]. The pipe was cheap because the expensive work was already done: input and output could be swapped from outside without the program knowing.

::: limite Who tells this story
Both sources are participants, writing years later. They agree on the essentials. Neither is an independent study, and Ritchie himself records a precedent the group did not know about: the communication files of the Dartmouth system did almost the same thing [@ritchie1984].
:::

The lesson for architecture lies in a comparison Ritchie draws with Multics. There, too, you could slot a module into the path of the data, but the module had to be written in a special way and was good for nothing else. In Unix, the sequence is assembled from **the very same commands** people already used on their own [@ritchie1984]. The style did not win because it had pipes. It won because the everyday part already fitted into them.

## The shape had already been described in a compiler
In 1963, Melvin Conway published the design of a COBOL compiler made to fit into memories of a few thousand words. He calls a program **separable** when its modules obey three restrictions: they exchange only discrete items of information; each item follows a fixed, one-way path; and the whole program can be drawn from left to right, with the input at one end and the output at the other [@conway1963, p. 396].

Under those conditions, he says, each module can be written as if it were the main program, treating its neighbours as reading and writing routines. None of them is in charge. Conway named this a **coroutine** and recorded that Joel Erdwinn had reached the same idea at about the same time [@conway1963, p. 396].

Ritchie makes the link: for him, the sequence of commands is a particular form of coroutine, and McIlroy had long argued for this kind of control without a hierarchy [@ritchie1984]. If you have taken the lesson [aula:gerador], you have already used the version of it that lives inside a single program: each generator pauses, and carries on when someone asks for the next value.

Notice Conway's motive. He was not talking about reuse or about teams. He was talking about **memory**: a separable program can run all at once or in several passes, with partial results kept on tape, without changing the modules. Choosing how many parts are active at the same time becomes an installation decision. That freedom is still the least remembered benefit of the style.

## Two prohibitions make the style
In the 1990s, David Garlan and Mary Shaw put the arrangement into a catalogue of styles. Their definition has one part that everyone remembers and two prohibitions that hardly anyone checks.

::: definicao Pipe-and-filter, according to Garlan and Shaw
Each component, the **filter**, reads streams of data on its inputs and produces streams on its outputs, usually transforming a little at a time, so that output begins before the input has ended. Each connector, the **pipe**, carries the output of one filter to the input of another. Two conditions must hold: filters share no state with one another, and no filter knows the identity of its neighbours. Besides, the result must not depend on the order in which the filters carry out their steps [@garlanshaw1994, p. 6].
:::

The last sentence is the strongest. It promises that two runs give the same result, even on machines of different speeds. That is not automatic: it depends on what each filter is allowed to do with its inputs. The part on how it works inside brings the proof and a counterexample.

The authors name three variants. The **straight line** allows a single path. The **bounded pipe** restricts how much may wait at each crossing. The **typed pipe** demands a defined format for the data [@garlanshaw1994, p. 6]. Almost every production system uses all three restrictions at once, and many drawings forget to say so.

They also set apart a case that looks like the style and isn't: when each stage processes the whole input before passing anything on, the pipe loses its purpose, and the system is **batch sequential** [@garlanshaw1994, p. 7]. The drawing on the board is identical. The behaviour is not.

```svg alt="Two timelines with four letters and three stages. In the batch, each stage handles all four before passing anything on and ends at time 12. In the stream, the stages overlap and end at time 6" legenda="Each square is one letter in one stage, for one unit of time. The dashed line marks the first finished letter. The boxes and arrows in the architecture drawing would be the same in both cases."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="12" y="24" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">batch sequential</text><text x="12" y="54" font-size="15" fill="#a9b7c6" text-anchor="start">clean</text><rect x="88" y="36" width="22" height="24" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><text x="99" y="53" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="112" y="36" width="22" height="24" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="1.5"/><text x="123" y="53" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="136" y="36" width="22" height="24" rx="3" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="147" y="53" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="160" y="36" width="22" height="24" rx="3" fill="#3a3312" stroke="#facc15" stroke-width="1.5"/><text x="171" y="53" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><text x="12" y="82" font-size="15" fill="#a9b7c6" text-anchor="start">filter</text><rect x="184" y="64" width="22" height="24" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><text x="195" y="81" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="208" y="64" width="22" height="24" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="1.5"/><text x="219" y="81" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="232" y="64" width="22" height="24" rx="3" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="243" y="81" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="256" y="64" width="22" height="24" rx="3" fill="#3a3312" stroke="#facc15" stroke-width="1.5"/><text x="267" y="81" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><text x="12" y="110" font-size="15" fill="#a9b7c6" text-anchor="start">number</text><rect x="280" y="92" width="22" height="24" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><text x="291" y="109" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="304" y="92" width="22" height="24" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="1.5"/><text x="315" y="109" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="328" y="92" width="22" height="24" rx="3" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="339" y="109" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="352" y="92" width="22" height="24" rx="3" fill="#3a3312" stroke="#facc15" stroke-width="1.5"/><text x="363" y="109" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><path d="M303 32V122" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="12" y="142" font-size="15" fill="#e6edf3" text-anchor="start">first letter done at time 9; last at 12</text><text x="12" y="178" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">pipe-and-filter</text><text x="12" y="208" font-size="15" fill="#a9b7c6" text-anchor="start">clean</text><rect x="88" y="190" width="22" height="24" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><text x="99" y="207" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="112" y="190" width="22" height="24" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="1.5"/><text x="123" y="207" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="136" y="190" width="22" height="24" rx="3" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="147" y="207" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="160" y="190" width="22" height="24" rx="3" fill="#3a3312" stroke="#facc15" stroke-width="1.5"/><text x="171" y="207" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><text x="12" y="236" font-size="15" fill="#a9b7c6" text-anchor="start">filter</text><rect x="112" y="218" width="22" height="24" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><text x="123" y="235" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="136" y="218" width="22" height="24" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="1.5"/><text x="147" y="235" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="160" y="218" width="22" height="24" rx="3" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="171" y="235" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="184" y="218" width="22" height="24" rx="3" fill="#3a3312" stroke="#facc15" stroke-width="1.5"/><text x="195" y="235" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><text x="12" y="264" font-size="15" fill="#a9b7c6" text-anchor="start">number</text><rect x="136" y="246" width="22" height="24" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><text x="147" y="263" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="160" y="246" width="22" height="24" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="1.5"/><text x="171" y="263" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="184" y="246" width="22" height="24" rx="3" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="195" y="263" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="208" y="246" width="22" height="24" rx="3" fill="#3a3312" stroke="#facc15" stroke-width="1.5"/><text x="219" y="263" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><path d="M159 186V276" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="12" y="296" font-size="15" fill="#e6edf3" text-anchor="start">first letter done at time 3; last at 6</text></svg>
```

## What changes from author to author
| Who | What the part is | What it demands | What it doesn't demand |
|---|---|---|---|
| Conway, 1963 | A module of a program | Discrete items, one way | Separate processes |
| Unix, 1972 | An operating system process | Read from standard input, write to standard output | An agreed format: the pipe only carries bytes |
| Garlan and Shaw, 1994 | An abstract component | No shared state, no knowledge of neighbours | Technology or machine |
| Hohpe and Woolf | A step over messages | The same interface in and out | That the stages be up together |
| Microsoft's guide, 2026 | A deployed stage | An input and output contract, safe repetition | One machine per stage |

The last row shows how far the word has travelled. The Azure guide discusses partial failure, repeated messages, tracking identifiers and stages that undo others [@azurepipes]. None of that existed in the Unix pipe, where all the processes are born together, on the same machine, and die together. When someone says "it's only a pipeline", ask which row of the table they mean. The cost changes a great deal.

Hohpe and Woolf's version uses message channels in place of pipes and calls the connection between filter and channel a **port**. What you gain is the ability to add, remove or reorder stages without touching the others, as long as they all speak the same interface [@hohpewoolf2003, p. 71-72]. What you pay for is running the channels, the subject of the lesson [aula:fila].

The book also limits its own advice. Each channel costs memory, processor time and the conversion of the data on the way in and on the way out. If the stages live on the same machine, an in-memory queue serves better. Hence the recommendation to program the filter against an abstract pipe and choose the real pipe later [@hohpewoolf2003, p. 72]. It is Conway's freedom again, forty years on.

Two architecture books disagree about what this style can bear. For Hohpe and Woolf, each filter can have its own process, and the slowest gets copies [@hohpewoolf2003, p. 73-74]. Mark Richards and Neal Ford, in 2020, give the style the lowest mark for scalability and elasticity and say it doesn't tolerate faults, because they assume everything is deployed as a single program [@richardsford2020, p. 146-148]. The mark judges the assumed **deployment**, and not the form. Their own example, which reads from Kafka, already shows that the pipe can leave the process [@richardsford2020, p. 145-146]. Before using a table of marks per style, ask how it was deployed.

## Four neighbours that get mistaken for it
**Layers.** These are stacked stages too, but the conversation goes back and forth: the one above calls and waits for an answer. In a stream of filters, whoever delivers waits for no answer at all.

**Events.** The publisher doesn't know who is listening, as here. The difference is the role of what passes through: an event announces a fact and may have many listeners; the item in the pipe is raw material, consumed once. The lesson [aula:eventos] deals with the first.

**Orchestration.** In a graph of tasks, a scheduler knows all the stages, decides when each one starts and keeps the status of each run. The dependency is on **completion**, not on flow. That is the subject of the lesson [aula:dag].

**Stream processing.** Engines such as Flink and Kafka Streams run graphs of filters with state, windows and recovery. They are direct heirs, with problems of their own, covered from the lesson [aula:lote] onwards.

A quick test separates the four: ask what happens when the second stage receives its first item. If the first stage is still working on the next ones, there is a stream. If it has already finished everything, there is a batch. If it is waiting for the answer, there is a call.

## One classic problem, four solutions
The catalogue becomes concrete with an example that Garlan and Shaw reuse from David Parnas: an index that reads lines, produces every rotation of the words in each one and prints everything in alphabetical order. They compare four solutions. The one made of filters has four parts: read, rotate, sort and write [@garlanshaw1994, p. 20].

In their assessment, it copes well with a change of algorithm, a new function and reuse. It does badly when the **data representation** changes, because every filter knows it, and it uses more space, because each one copies everything to its output. And interactive editing, such as deleting a line, is almost impossible without creating a common place for the data, which breaks the rule of the style [@garlanshaw1994, p. 21-22].

The comparison is an expert judgement, summed up in a table of pluses and minuses. Nothing was measured. Even so, it points to something that enthusiasm hides: the filter doesn't remove coupling. It **moves** it, from the call to the format. The lesson [aula:modular] deals with Parnas's question, which is what decision each part hides. In the museum of the lesson, the decision no stage hides is that the unit is a line of text.

# imagine
## What the laundry shows and what it hides
The laundry gets two things right. Whoever folds doesn't know which machine did the washing, and the pile grows in front of the slow stage. Those are Garlan and Shaw's second prohibition and the rule of throughput, in clothes.

It hides three things.

The first is the **size of the unit**. The washing machine works on a basket, not on a sock. No shirt starts to dry until the whole basket has finished washing. So the laundry is batch sequential, with small batches. A smaller basket gets the first shirt out sooner and uses more water per item. The arithmetic of that trade comes later.

The second is **order**. Swapping drying and folding is absurd, and nobody tries it. In software, the wrong swap runs without complaint and delivers a different result.

The third is **mixing**. If two dryers work side by side, two families' clothes come back shuffled, unless someone labelled the baskets. Copying a stage calls for a way to rebuild the order, or for proof that the order doesn't matter.

# preveja
## Two hunches that the arithmetic refutes
We found no experiment, in the searches for this lesson, that measures how people go wrong when predicting a flow of stages. What follows are two frequent hunches and the answer you can check.

**Hunch 1: "it's three stages taking 10 seconds in all, so a thousand items take ten thousand seconds".** That holds if one person carries each item from beginning to end. With the stages working at the same time, the time per item, after the first, is that of the slowest stage. The next section proves it: with 2, 5 and 3 seconds, a thousand items take 5,005 seconds.

**Hunch 2: "if one stage fails, the sequence fails".** Try to predict what appears here before you read the output. The requested file doesn't exist.

```shell rodar
cat missing.txt 2> errors.txt | wc -l | xargs echo "lines:"
echo "status of the whole: $?"
echo "set aside: $(wc -l < errors.txt | xargs) warning"
```

The number 0 in the status means success. The reading failed, the counting worked, and the whole inherited the status of the **last** stage. The system standard defines it that way: without a special option, the result of the sequence is that of the last command [@posix2024, section 2.9.2].

It is the same disaster as the volunteer who kept the lines in a drawer, with nobody to blame. The final zero is honest: it received nothing and counted nothing. The lie is in calling the whole a success.

## Why the hunch about order misleads
The word "independent" invites a third mistake: if the filters are independent, order doesn't matter. Independence here means that one filter doesn't **know** the other. It doesn't mean that the transformations commute.

Two stages can swap places when they give the same result in both orders. That depends on each pair. Removing empty lines and turning everything into lower case can swap, because changing a letter neither creates nor deletes an empty line. Numbering and removing empty lines can't, as the lesson showed. The part on how it works inside gives a rule for deciding without testing every case.

# rodar
## How long it takes, with proof
Let $t_1,\dots,t_k$ be the time each stage spends on one item, always the same. Each stage handles one item at a time, in order of arrival, in a place of its own, and there is plenty of room between stages. Item $n$ starts at stage $j$ once two things have happened: it has left the previous stage, and item $n-1$ has freed stage $j$. Let $F(n,j)$ be the moment it finishes there:

$$ F(n,j)=\max\{F(n,j-1),\,F(n-1,j)\}+t_j $$

with $F(n,0)=0$ and $F(0,j)=0$.

::: teorema The total time of a sequence of stages
With $n$ items ready from the start, the last stage finishes at $\sum_j t_j+(n-1)\max_j t_j$, whatever the order of the stages.
:::

::: demonstracao
We show by induction that $F(n,j)=S_j+(n-1)M_j$, where $S_j=t_1+\dots+t_j$ and $M_j$ is the largest time among the first $j$ stages.

For $n=1$, nobody is in front, and $F(1,j)=S_j$. For $j=1$, the items go through one after another, and $F(n,1)=n\,t_1=S_1+(n-1)M_1$.

In the general case, with $n,j\ge2$, the two terms of the maximum are $A=S_{j-1}+(n-1)M_{j-1}$ and $B=S_j+(n-2)M_j$.

If $t_j\le M_{j-1}$, then $M_j=M_{j-1}$, and $A-B=M_j-t_j\ge0$. The maximum is $A$, and $A+t_j=S_j+(n-1)M_j$.

If $t_j>M_{j-1}$, then $M_j=t_j$, and $B-A=t_j+(n-2)t_j-(n-1)M_{j-1}=(n-1)(t_j-M_{j-1})>0$. The maximum is $B$, and $B+t_j=S_j+(n-1)M_j$.
:::

The program redoes the calculation event by event and compares it with the formula.

```python rodar
def finish(times, items):
    free = [0] * len(times)
    for _ in range(items):
        ready = 0
        for s, t in enumerate(times):
            start = max(ready, free[s])
            ready = free[s] = start + t
    return ready


stages = [2, 5, 3]
for n in (1, 2, 10, 1000):
    formula = sum(stages) + (n - 1) * max(stages)
    one_by_one = n * sum(stages)
    print(n, "items:", finish(stages, n), formula, "| no overlap:", one_by_one)
for order in ([5, 2, 3], [2, 3, 5]):
    print("order", order, "with 10 items:", finish(order, 10))
```

```svg alt="Timeline of three items in three stages of 2, 5 and 3 seconds. Outputs happen at seconds 10, 15 and 20" legenda="Read each row as the diary of one stage. Stage B has no gap between items; A and C have slack. After the first output, the interval is always that of stage B."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><text x="12" y="24" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">the 5-second stage sets the pace</text><text x="12" y="64" font-size="15" fill="#a9b7c6" text-anchor="start">A: 2 s</text><text x="12" y="108" font-size="15" fill="#a9b7c6" text-anchor="start">B: 5 s</text><text x="12" y="152" font-size="15" fill="#a9b7c6" text-anchor="start">C: 3 s</text><rect x="76" y="44" width="28" height="30" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><text x="90.0" y="64" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="106" y="88" width="73" height="30" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><text x="142.5" y="108" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="181" y="132" width="43" height="30" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><text x="202.5" y="152" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="106" y="44" width="28" height="30" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="1.5"/><text x="120.0" y="64" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="181" y="88" width="73" height="30" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="1.5"/><text x="217.5" y="108" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="256" y="132" width="43" height="30" rx="3" fill="#322a46" stroke="#c084fc" stroke-width="1.5"/><text x="277.5" y="152" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="136" y="44" width="28" height="30" rx="3" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="150.0" y="64" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="256" y="88" width="73" height="30" rx="3" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="292.5" y="108" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="331" y="132" width="43" height="30" rx="3" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="352.5" y="152" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><path d="M225 40V176" stroke="#fb8b8b" stroke-width="1.5" stroke-dasharray="4 4"/><text x="225" y="194" font-size="15" fill="#fb8b8b" text-anchor="middle">10</text><path d="M300 40V176" stroke="#fb8b8b" stroke-width="1.5" stroke-dasharray="4 4"/><text x="300" y="194" font-size="15" fill="#fb8b8b" text-anchor="middle">15</text><path d="M375 40V176" stroke="#fb8b8b" stroke-width="1.5" stroke-dasharray="4 4"/><text x="375" y="194" font-size="15" fill="#fb8b8b" text-anchor="middle">20</text><text x="200" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">outputs come every 5 seconds</text></svg>
```

Three consequences follow from the formula, and all of them are worth money.

**Throughput is that of the slowest stage.** Divide $n$ by the total time and let $n$ grow: the quotient tends to $1/\max_j t_j$. The other stages vanish from the calculation. The lesson [aula:restricao] explores what to do about this across a whole organisation.

**The greatest gain from overlap is $\sum t_j/\max t_j$.** With 2, 5 and 3, it is 2. Cutting the work into three pieces doesn't give three times the speed. It would only do so if the pieces were equal. A stage of 5 split into 2.5 and 2.5 raises the gain to $10/3$.

**Order doesn't change the time, in this model.** It changes where the pile appears. With the slow stage first, almost nothing waits in the middle. With it last, everything already done sits in front of it. When what is waiting takes up memory or goes stale, that difference decides the design.

## When the letters arrive a few at a time
The theorem assumed that all the items were ready at the start. In daily life they arrive at random, and what a person feels is the time of **one** letter, waiting included.

In 1956, Paul Burke proved a result that makes the calculation possible. If arrivals are random, in the Poisson model, and service has an exponential duration, the **departures** from the stage have, in equilibrium, the same distribution as the arrivals [@burke1956]. So the next stage receives a flow of the same kind. With plenty of room between them, each stage can be worked out on its own, and the average times add up. A stage that serves $\mu$ a minute and receives $\lambda$ takes on average $1/(\mu-\lambda)$ minutes per item, queue included, as the lesson [aula:little] shows.

```python rodar
stages = {"scan": 50, "read": 8, "review": 30}
print("arrive      scan     read   review    total (seconds)")
for arrive in (1, 4, 6, 7, 7.8):
    times = [60 / (serves - arrive) for serves in stages.values()]
    line = "".join(f"{t:9.1f}" for t in times)
    print(f"{arrive:6}{line}{sum(times):9.1f}")
```

A letter on its own took 10.7 seconds. With 7 a minute, within capacity, it takes more than a minute, and 94% of that time is spent at the reading stage. With 7.8, it is five minutes. The slowest stage rules throughput **and** delay, and it rules more and more as you near the limit.

Notice what doesn't work: speeding up the review from 30 to 60 a minute, with 7 arriving, takes 1.5 seconds off 64. And what does: taking the reading from 8 to 10 takes off 40.

The assumptions are strong. Machine times vary less than the model supposes, and letters arrive in boxes, not at random. The model is good for finding where the time lives, not for promising a deadline.

## The assumptions that the machine disobeys
The theorem assumes four things, and they are worth writing down, because every performance defect is one of them falling.

1. **Each stage has its own resource.** Three processes on a single processor don't overlap.
2. **Passing on costs nothing.** Between processes, each crossing copies data and may change who is on the processor.
3. **The time per item is constant.** A letter in bad handwriting takes longer.
4. **No stage needs to see everything before answering.** Sorting does.

The fourth deserves a name. A filter is **blocking** when it can emit nothing before the end of its input. The classic example is the `sort` command: the smallest line may be the last to arrive [@vasilakis2021, p. 4]. A stage like that cuts the stream in two. What comes after it starts only when it has finished reading everything, and the gain from overlap disappears between the two sides.

## A real sequence, on your own machine
Here are five stages that answer a question from the museum: which line appears most often in the letter?

```shell rodar
printf 'the road\nthe river\nthe house\nthe sea\nthe road\n' > letter.txt
sort letter.txt | uniq -c | sort -rn | head -n 1 | xargs
```

Read from left to right. `sort` brings equal lines together. `uniq -c` replaces each group with one line carrying the count. The second `sort` orders by count, largest first. `head` keeps the first. `xargs`, at the end, strips the leftover spaces. Nobody wrote a program to find the most repeated line.

This way of solving problems has a famous scene. In 1986, Jon Bentley's column in the ACM's magazine published a literate program by Donald Knuth together with a review by McIlroy [@bentley1986]. Greenberg, Kallas and Vasilakis cite McIlroy's part as a striking example of the power of the shell, and add another: more than a hundred lines of Java for a temperature analysis become four stages and 48 characters, with comparable performance [@greenberg2021, p. 105]. The people telling it defend the tool. The Java program was written as teaching material for another system, not as the smallest possible. Keep the direction of the example, not the ratio between the numbers.

To see what goes through each pipe, put a **meter** in the middle, without changing anything around it:

```shell rodar
printf 'Dear Ana\n   \nBack in May\n' > letter.txt
sed 's/^ *//; s/ *$//' letter.txt | tee went_in.txt \
  | grep -v '^$' | tee stayed.txt | cat -n | sed 's/^ *//' > out.txt
for f in went_in stayed out; do echo "$f: $(wc -l < $f.txt | xargs)"; done
cut -f1 out.txt | xargs echo "numbers:"
```

`tee` is the lesson's volunteer after the correction: it copies what goes past and hands it on. The pair **3 went in, 2 stayed** is the cheapest measurement a sequence can have. When the second number falls without explanation, you already know between which stages to look.

## Measure throughput, and distrust the measurement
The model tells you to take two measurements: each stage on its own, with its input ready in a file, and then the sequence. The script below is for reading; it doesn't run here, because the result changes on every computer.

```shell
time tr A-Z a-z < text.txt > t1.txt
time gzip -c < t1.txt > t2.gz
time gzip -dc < t2.gz > /dev/null
time (tr A-Z a-z < text.txt | gzip -c | gzip -dc > /dev/null)
```

We ran the test on the computer where the lesson was written, with ten cores and a file of 63 million bytes, five repetitions of each command. On their own, the stages took 1.92, 1.37 and 0.17 seconds, by the median. The model predicts something close to 1.92 for the sequence. It took **6.73**.

Minutes later, we repeated the same commands. The first stage on its own took 3.57 seconds, and the whole sequence, **2.44**. At the time of the repetition the system reported an average load of 49 tasks for ten cores: other programs were competing for the machine.

We publish the failure because it teaches more than a pretty number. The theorem's first assumption, one resource for each stage, was being violated. Clock measurements on a contested machine can neither confirm nor refute the model. To get something useful out of the script:

- measure with the machine quiet, and note the load next to the result;
- repeat at least five times and keep the smallest, the median and the largest;
- measure processor time as well, which the `time` command splits into `user` and `sys`;
- alternate the order of the measurements, so that a warm disk doesn't always favour the last one;
- only then compare with the slowest stage.

If, with the machine quiet, the sequence comes out well above the slowest stage, the cost lies in the crossing or in a blocking filter. If it comes out close to the sum, the stages aren't overlapping.

# linhas
## What the system does when you type the sign
The last line of the museum's sheet says that at every step a line of text goes in and a line of text comes out. The operating system's pipe promises **less** than that, and the difference explains many defects.

On reading the sequence, the shell creates one process for each stage and one pipe between each pair of neighbours. The pipe is a stretch of system memory with two ends. A read waits when it is empty. A write waits when it is full. On Linux the usual capacity has been 65,536 bytes since version 2.6.11, and the manual asks that no program rely on a particular value [@pipe7]. That waiting is ready-made back-pressure: nobody programmed it, and it stops the fast stage from filling the memory. The lesson [aula:pressao] explains why this works and when it fails.

The pipe carries a **sequence of bytes**, with no boundary between messages [@pipe7]. Two writes may arrive in a single read, and one write may arrive in two.

```python rodar
import os

read_end, write_end = os.pipe()
os.write(write_end, b"letter 1\nlet")
os.write(write_end, b"ter 2\n")
print("one read brought:", os.read(read_end, 100))
os.close(write_end)
print("after closing:", os.read(read_end, 100))
```

The word "letter" was split between two writes and came back whole by the luck of the moment. Whoever reads has to gather bytes until the end of the line turns up. That agreement, "the unit ends at the line break", lives in the programs, not in the pipe. It is exactly what Hohpe and Woolf change when they replace pipes with message channels: the unit becomes the responsibility of the medium.

The last output, empty, is the end signal. The reader receives it only when **all** the write ends have been closed [@pipe7]. A process that inherited one end and forgot to close it leaves the next stage waiting for ever, with everything stopped and no error on the screen.

## The message that travels the other way
If the stage in front already has what it needs, what happens to the one behind? The command `yes` writes the same word without stopping. `head -n 2` keeps two lines and leaves.

```shell rodar
echo "arrived: $(yes letter | head -n 2 | xargs)"
yes letter | head -n 2 > /dev/null
echo "status of each stage: ${PIPESTATUS[*]}"
```

The endless producer ended. When nobody is left to read, a new write triggers the signal `SIGPIPE`, which by default terminates the writer [@pipe7]. The 141 is 128 plus 13, the number of that signal.

Vasilakis and colleagues observe that this treatment is unusual among system errors, and that it exists because pipes are at the centre of Unix [@vasilakis2021, p. 9]. For architecture, it shows that a sequence has **two** flows: data going forward and withdrawal going back. In a pipeline with queues between services, the second doesn't come free. If the final stage gives up on a request, the earlier ones go on spending machine time on it, unless you design the cancellation.

## Why the speed of the machines doesn't change the result
Garlan and Shaw demand that the result not depend on the order of execution. Gilles Kahn gave that requirement a mathematical basis in 1974. We read his theory through Edward Lee and Thomas Parks, who present it with proofs [@leeparks1995, p. 4-7].

The model has three rules. Processes talk only through one-way channels, where items come out in the order they went in. Writing never waits. Reading from an empty channel **waits**, and a process may not ask whether there is anything there.

Write $X\sqsubseteq Y$ when the sequence $X$ is a beginning of $Y$. For example, $[a,b]\sqsubseteq[a,b,c]$.

::: definicao Monotonic filter
A filter that turns the input sequence $X$ into the output sequence $f(X)$ is monotonic when $X\sqsubseteq Y$ implies $f(X)\sqsubseteq f(Y)$. In words: receiving more input may add output, and never contradicts what has already gone out.
:::

Removing empty lines is monotonic. So is numbering. "Return the last line received" isn't, if the filter answers before the end: with $[a]$ it says $a$, and with $[a,b]$ it would have to take that back.

::: teorema A sequence of monotonic filters has a single result
Let $f_1,\dots,f_k$ be monotonic filters connected in a line, with pipes that preserve order. Suppose that every item produced is read at some point and that each filter emits everything the input received allows. Then the final output for input $X$ is $f_k(\cdots f_1(X)\cdots)$, whatever the speed of each stage and the size of the portions read.
:::

::: demonstracao
Look at one stage alone; the conclusion repeats from $f_1$ to $f_k$, because the complete output of one is the complete input of the next.

Stage $f$ receives its input in portions. After portion $m$, it has seen a beginning $X_m$, with $X_1\sqsubseteq X_2\sqsubseteq\dots$, and has already emitted $f(X_m)$. Since $f$ is monotonic, $f(X_m)\sqsubseteq f(X_{m+1})$. What has already gone out still holds, and the stage only needs to add what is missing. Another division into portions passes through other beginnings, but ends at the same $X$, because every item is read and the input is finite. When $X_m=X$, the accumulated output is $f(X)$. Nothing in the argument mentioned the clock.
:::

The proof is ours, for the straight-line case with finite input. Kahn deals with networks that have several channels, cycles and infinite sequences, where a stronger condition is needed, continuity [@leeparks1995, p. 5-6]. Parks's thesis starts from the same result, that the history of the channels doesn't depend on the order of execution, and recalls how to lose it: variables shared outside the channels [@parks1995, p. 3]. That is Garlan and Shaw's first prohibition, now with its reason.

## A set of filters is a filter
The theorem yields a property that changes the way you test. If $f$ and $g$ are monotonic, applying one after the other is monotonic too: from $X\sqsubseteq Y$ comes $f(X)\sqsubseteq f(Y)$, and from there $g(f(X))\sqsubseteq g(f(Y))$. The whole sequence fits into a single box, seen from outside as one more filter.

Gregory Abowd, Robert Allen and David Garlan proved a general version of this in a formal model of the style: for any set of connected filters there is a single filter with the same visible behaviour. They also showed conditions that are enough to replace infinite pipes with bounded ones [@abowd1995]. That is what lets you draw a sequence inside a box of another one without making an exception to the style.

For whoever tests, the consequence has three levels. A filter is tested with a list going in and a list coming out, without a network and without its neighbours. A pair of neighbours is tested through the **format**: everything the first can produce has to be accepted by the second. And the whole sequence is tested with a few cases, because the rest has already been covered. The most expensive inversion is to test only the whole sequence: each failure sends you looking through every stage.

The model has a limit worth repeating. "Visible behaviour" is what passes through the pipes. A filter that writes to a database, checks the time or calls another service behaves outside them, and the single box no longer describes it.

## Where the guarantee ends: merging by order of arrival
Put two machines to read letters and one stage to merge the results. The most natural way is to hand over whatever arrives first. That filter asks "is there anything here?" before reading, which the model forbids. The program goes through **all** the possible orders of arrival of two items from each side.

```python rodar
def choices(a, b):
    n = len(a) + len(b)
    for bits in range(2**n):
        if bin(bits).count("1") == len(a):
            yield [bits >> k & 1 for k in range(n)]


def as_they_come(a, b, order):
    a, b = list(a), list(b)
    return "".join((a if x else b).pop(0) for x in order)


def in_turns(a, b, order):
    queue_a, queue_b, output = [], [], ""
    a, b, turn = list(a), list(b), 0
    for x in order:
        (queue_a if x else queue_b).append((a if x else b).pop(0))
        while (queue_a, queue_b)[turn]:
            output += (queue_a, queue_b)[turn].pop(0)
            turn = 1 - turn
    return output


for name, merge in [("as they come", as_they_come), ("in turns", in_turns)]:
    seen = {merge("AB", "xy", o) for o in choices("AB", "xy")}
    print(name, len(seen), sorted(seen))
```

Merging by arrival has six results for the same input. Taking turns, which waits for each side, has one. Its price is visible: if one of the machines falls behind, the other waits.

Lee and Parks advise against banning nondeterminism, and in favour of using it only when the problem asks for it [@leeparks1995, p. 7]. A panel that shows alerts from several sources **should** show whatever arrived first. A transcription of letters shouldn't. A common middle way is to leave the merge free and carry the original number on each item, to sort at the end. It is what Zuri and Joaquim decided.

## Which filter can have copies
If the slow stage accepts $c$ copies, its effective time falls to about $t/c$, and throughput rises until it meets the next slowest stage. The question is when a copy preserves the result. Vasilakis and colleagues classified the commands of the POSIX standard and of GNU to answer it [@vasilakis2021, p. 4].

| Class | What it keeps between items | How to parallelise | Example |
|---|---|---|---|
| Stateless | Nothing | Split the input and join the outputs in order | `grep`, `tr` |
| Pure and divisible | A state that can be combined | Split, then merge with a rule of its own | `sort`, `wc` |
| Pure and indivisible | A state that depends on the whole past | Only across different files | `sha1sum` |
| With outside effects | Touches something beyond the stream | Don't, without some other control | `env`, `cp` |

The last class is the largest: 70.4% of the POSIX commands they analysed [@vasilakis2021, p. 4]. Many of those don't even read an input. The number doesn't say that seven in ten stages of **your** sequence are like that; it says that knowing how to use a command in a pipe isn't enough to know whether it accepts copies.

The stage that removes repeats shows the value of the middle class. Hohpe and Woolf warn that it doesn't accept copies without care, because it has to remember everything it has seen [@hohpewoolf2003, p. 74]. The care is to share out by key: if every letter with the same number always goes to the same copy, each copy remembers only its own share, and no repeat escapes. Partitioned logs divide work this way, with a limit: there are never more useful workers than partitions [@kleppmann2017, p. 448-449].

The second row holds a trap. Sorting two halves and joining them end to end looks as if it works.

```shell rodar
printf 'b 2\na 1\nd 4\nc 3\na 5\n' > all.txt
sed -n '1,3p' all.txt | sort > part1; sed -n '4,5p' all.txt | sort > part2
echo "one stage:   $(sort all.txt | xargs)"
echo "end to end:  $(cat part1 part2 | xargs)"
echo "interleaved: $(sort -m part1 part2 | xargs)"
```

The first two lines differ, and no program complained. In the PaSh evaluation, scattering copies across a whole program with a common tool gave a gain of 3.2 times and **92% of the output different** from the original [@vasilakis2021, p. 13]. Speed with a wrong result is a faster defect.

Handa and colleagues turned these rules into a model that takes into account the order in which each stage reads its inputs, with proof that the transformations preserve the result. Over 47 pipelines the average gain was 6.16 times, and 2.26 without one of the transformations [@handa2021, p. 2 and 22]. The reach is limited by the information someone wrote about each command: the proof starts from it.

There is more good news that has been measured. Among 65 audio, video and signal programs written in a language made for streams, only a quarter needed some filter with state that forced serial execution [@thies2010, p. 2]. They were programs chosen for a benchmark, in a favourable field. In business systems, where balances and stock depend on what came before, expect less.

## Two rules for the order of the stages
**The first decides whether the swap is allowed.** Write $\mathrm{map}\,f$ for the stage that applies $f$ to each item and $\mathrm{filter}\,p$ for the one that lets through the items for which $p$ is true.

::: teorema When transforming and filtering can swap places
For every sequence, filtering with $p$ after applying $f$ is the same as filtering with the question "is $p(f(x))$ true?" and then applying $f$. If $p(f(x))=p(x)$ for every $x$, the two original stages can swap places.
:::

::: demonstracao
Look at one item $x$ at a time, since neither stage keeps any memory. In the first case, $f(x)$ comes out if $p(f(x))$, and nothing otherwise. In the second, $x$ passes if $p(f(x))$, and then becomes $f(x)$. The output is the same for each item, and both orders keep the sequence. If $p(f(x))=p(x)$, the new question is the old one.
:::

The assumption "neither keeps any memory" is where the museum stumbles. Numbering keeps a count. The number an item receives depends on how many passed before it, and filtering changes exactly that. A practical rule: **a stage with a counter, a running total or a "previous" is tied to its place** until someone proves otherwise.

**The second decides which order is cheapest.** Suppose filters that only let through or hold back, all of them allowed to swap. Filter $i$ costs $c_i$ per item and lets through a fraction $s_i<1$, and passing one doesn't alter the fraction of another.

::: teorema The cheapest order for a series of filters [@hellerstein1993]
The average cost per item is lowest when the filters are in increasing order of $c_i/(1-s_i)$.
:::

::: demonstracao
Take two neighbours, $i$ before $j$, which a fraction $q$ of the items reaches. The pair costs $q(c_i+s_ic_j)$ in that order and $q(c_j+s_jc_i)$ in the other. What comes before doesn't change, and what comes after receives $q\,s_is_j$ in both cases. The first order is at least as good when $c_i+s_ic_j\le c_j+s_jc_i$, that is, $c_i(1-s_j)\le c_j(1-s_i)$, which is $c_i/(1-s_i)\le c_j/(1-s_j)$. An order that breaks the criterion has two neighbours the wrong way round; swapping them doesn't raise the cost. Repeat the swap and you reach the increasing order without ever making things worse.
:::

Joseph Hellerstein and Michael Stonebraker used the result inside a database and attribute it to a 1956 paper by W. E. Smith on sequencing jobs on machines [@hellerstein1993, lemma 1]. The proof above is ours, by the swapping argument. The program checks every order of three filters with invented numbers.

```python rodar
from itertools import permutations

filters = {"language": (1, 0.9), "date": (2, 0.5), "signature": (20, 0.1)}


def cost(order):
    arriving, total = 1.0, 0.0
    for name in order:
        price, passes = filters[name]
        total += arriving * price
        arriving *= passes
    return total


for order in sorted(permutations(filters), key=cost):
    print(f"{cost(order):6.2f}  {' > '.join(order)}")
score = {n: c / (1 - s) for n, (c, s) in filters.items()}
print({n: round(v, 1) for n, v in score.items()})
```

The hunch "cheapest first" loses here: language costs 1 and holds back almost nothing. The other hunch, "the one that holds back most first", loses badly: signature holds back 90% and costs 20. The criterion combines the two. It has a limit as well: if the fractions depend on one another, like language and country of origin, comparing pairs no longer guarantees the best order.

## How much variation steals
A clear letter takes little time, a hard one takes a lot. With variable times and little room between stages, a loss appears that the constant-time theorem didn't see. The stage behind finishes and has nowhere to put the item down: it is **blocked**. The one in front finishes and has nothing to pick up: it is **starved**.

Gordon Hunt analysed these cases in 1956, with service of exponential duration and infinite, zero or limited room between the stations [@hunt1956]. We read his abstract and worked out one small case.

::: teorema Two equal stages with limited room
Two stages take, on average, one unit of time per item, with exponential duration. The first is never starved, and $b$ items fit between them. If the first holds on to the finished item when there is no place, throughput is $\dfrac{b+2}{b+3}$ items per unit of time.
:::

::: demonstracao
Count the items that have finished their work at the first stage and haven't yet finished at the second. The number runs from 0 to $b+2$: one at the second stage, $b$ in the space between and one stuck at the first. It goes up by 1 when the first stage finishes, which happens at rate 1 while it isn't stuck. It goes down by 1 when the second finishes, at rate 1 while there are items. Up and down have the same rate, so in the long run the $b+3$ values are equally frequent. The second stage stops only at the value 0, which takes up $1/(b+3)$ of the time. The rest of the time it delivers at rate 1.
:::

```python rodar
import random


def pace(stages, places, items=6000):
    draw, slots = random.Random(7), places + 2
    left = [[0.0] * slots for _ in range(stages)]
    for n in range(items):
        ready = 0.0
        for s in range(stages):
            start = max(ready, left[s][(n - 1) % slots])
            ready = start + draw.expovariate(1)
            if s < stages - 1:
                place = left[s + 1][(n - places - 1) % slots]
                ready = max(ready, place)
            left[s][n % slots] = ready
    return items / ready


print("places  2 stages  formula  5 stages")
for places in (0, 1, 4, 16):
    print(
        f"{places:6}{pace(2, places):10.2f}"
        f"{(places + 2) / (places + 3):9.2f}{pace(5, places):10.2f}"
    )
```

```svg alt="Bars of throughput with 0, 1, 4 and 16 places. Two stages: 67, 75, 86 and 95 per cent. Five stages: 49, 61, 77 and 92 per cent" legenda="Compare the height with the dashed line, the capacity of each stage. The first places recover a lot. The longer line loses more. Result of the simulation above."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">throughput, as % of capacity</text><path d="M20 214H388" stroke="#a9b7c6" stroke-width="2"/><path d="M20 54H388" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="5 5"/><text x="388" y="48" font-size="15" fill="#94a3b8" text-anchor="end">100</text><rect x="30" y="106.8" width="32" height="107.2" fill="#6aaeff"/><text x="46" y="126.8" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">67</text><rect x="66" y="135.6" width="32" height="78.4" fill="#f472b6"/><text x="82" y="155.6" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">49</text><text x="64" y="234" font-size="15" fill="#e6edf3" text-anchor="middle">0</text><rect x="122" y="94.0" width="32" height="120.0" fill="#6aaeff"/><text x="138" y="114.0" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">75</text><rect x="158" y="116.39999999999999" width="32" height="97.60000000000001" fill="#f472b6"/><text x="174" y="136.39999999999998" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">61</text><text x="156" y="234" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="214" y="76.4" width="32" height="137.6" fill="#6aaeff"/><text x="230" y="96.4" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">86</text><rect x="250" y="90.8" width="32" height="123.2" fill="#f472b6"/><text x="266" y="110.8" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">77</text><text x="248" y="234" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><rect x="306" y="62.0" width="32" height="152.0" fill="#6aaeff"/><text x="322" y="82.0" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">95</text><rect x="342" y="66.79999999999998" width="32" height="147.20000000000002" fill="#f472b6"/><text x="358" y="86.79999999999998" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">92</text><text x="340" y="234" font-size="15" fill="#e6edf3" text-anchor="middle">16</text><text x="200" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">places between stages</text><rect x="70" y="268" width="14" height="14" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="1.5"/><text x="90" y="281" font-size="15" fill="#e6edf3" text-anchor="start">2 stages</text><rect x="220" y="268" width="14" height="14" rx="3" fill="#f472b6" stroke="#f472b6" stroke-width="1.5"/><text x="240" y="281" font-size="15" fill="#e6edf3" text-anchor="start">5 stages</text></svg>
```

With no room between them, two perfectly balanced stages lose a third of their capacity. Five lose half. None is broken, and none is slower than the others. **Balancing the average times doesn't remove the bottleneck; it starts moving from place to place at every moment.**

The first places are worth a lot, and the last ones little. From 0 to 1 place the pair gains 8 points; from 4 to 16 it gains 9, with twelve places. Where to put the places in a long line became a research field of its own. Weiss, Schwarz and Stolletz reviewed the work on this allocation, mostly motivated by car and food factories, and point to a lack of studies with realistic lines [@weiss2018].

Exponential duration is a large variation. With steadier times the loss shrinks, until it vanishes in the constant case. Use the table as a warning, not as a forecast for your own system.

## What a crossing costs
The theorem's second assumption was that passing on is free. Suppose each item needs work $c$ and each **crossing** costs $h$, carrying a batch of $B$ items at a time. The cost per item is $c+h/B$. In exchange, the first item of the batch waits for the other $B-1$ to arrive.

```python rodar
def per_second(batch, crossing=20, work=2):
    return 1_000_000 / (work + crossing / batch)


print("batch  items per second   wait to fill (ms)")
for batch in (1, 10, 100, 1000, 10_000):
    wait = (batch - 1) / 50_000 * 1000
    print(f"{batch:6}{per_second(batch):14,.0f}{wait:18.2f}")
```

The times are invented: 20 microseconds per crossing, 2 per item, with 50 thousand arriving per second. The shape of the curve is what repeats in real systems. A batch of 1 can't keep up with the arrivals. One of 100 solves almost everything. One of 10 thousand gains a further 10% and makes the first item wait a fifth of a second.

Peter Boncz, Marcin Zukowski and Niels Nes measured this curve in a database, where each operator pulls rows from the one before. Passing one row at a time spent almost all the effort on the crossing. Keeping whole columns between operators spent too much memory. In their test, vectors of about a thousand values were best, and any size between 128 and 8 thousand worked well, as long as the vectors fitted into the processor's fast memory [@boncz2005, p. 1 and 11]. The authors built the system they evaluate, and the machine dates from 2005. The mechanism, though, is the one in our calculation.

There is another way out: erase the pipe. Two stateless stages can be fused into one at installation time, as long as the code stays separate. The drawing has three filters, the execution has one process. Microsoft's guide recommends grouping in the same process the filters that scale together [@azurepipes]. **The number of filters is a decision for whoever reads the code. The number of processes is a decision for whoever pays for the machine.** Conway was already separating the two in 1963.

# quebre
## Four notes, and the one the system shows
At the museum, every step noted "all fine". In the terminal, only one note reaches whoever called: that of the last stage. For decades, shells offered their own ways round this. The 2024 edition of the POSIX standard describes the option `pipefail`: with it on, the whole returns the status of the rightmost stage that failed, or zero if all went well [@posix2024, section 2.9.2].

```shell rodar
set -o pipefail
cat missing.txt 2> error.txt | wc -l | xargs echo "lines:"
echo "with pipefail: $?"
yes letter | head -n 1
echo "pipefail with head: $?"
```

```svg alt="Three stages in sequence. The first failed with status 1 and the other two ended with 0. Without the option the whole returns 0. With pipefail it returns 1" legenda="Follow the two lines leaving the boxes: one comes from the last stage, the other from the stage that failed. The option changes the report, not the content already produced."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><rect x="14" y="20" width="108" height="58" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="68" y="44" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">read</text><text x="68" y="66" font-size="15" fill="#fb8b8b" text-anchor="middle">failed: 1</text><path d="M124 49h14" stroke="#a9bdd3" stroke-width="2.5"/><path d="M142 49l-8 -5v10z" fill="#a9bdd3"/><rect x="144" y="20" width="108" height="58" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="198" y="44" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">count</text><text x="198" y="66" font-size="15" fill="#34d399" text-anchor="middle">fine: 0</text><path d="M254 49h14" stroke="#a9bdd3" stroke-width="2.5"/><path d="M272 49l-8 -5v10z" fill="#a9bdd3"/><rect x="274" y="20" width="108" height="58" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="328" y="44" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">show</text><text x="328" y="66" font-size="15" fill="#34d399" text-anchor="middle">fine: 0</text><path d="M328 80V112H262" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M254 112l10 -6v12z" fill="#34d399"/><text x="34" y="118" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">without the option: 0</text><path d="M34 80V96" stroke="none"/><path d="M68 80V96H20V152" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M20 160l-6 -10h12z" fill="#fb8b8b"/><text x="14" y="182" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">with pipefail: 1</text><text x="14" y="214" font-size="15" fill="#e6edf3" text-anchor="start">in both cases, the final file says</text><text x="14" y="236" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">“lines: 0”</text></svg>
```

The option catches the error that was escaping. And it creates another: in the second sequence nothing went wrong. `head` read what it wanted and left, `yes` received the notice of withdrawal, and the whole now counts as failure 141. Turning on `pipefail` in every old script without looking trades silence for false alarms.

The design answer is to ask each stage two things, not one: **did you finish well?** and **how many items went in and came out?** The first catches the crash. The second catches the filter that drank the stream and said all was fine, a case in which no exit status helps.

## The warning that became data
Pipes created a problem that took years to solve. McIlroy says that at first every program wrote its error messages to standard output. In a file, that was a nuisance. Handed to another process that wasn't expecting it, it became intolerable. The group lived with the defect until the sixth edition, unwilling to spoil the model of one input and one output. After that, Ritchie created a third path, standard error [@mcilroy1987, p. 9 of the PDF].

Even that wasn't the end. With several stages running together, an unsigned warning doesn't say where it came from, and programs had to learn to identify themselves.

The story describes a modern pipeline. A stage that returns "not found" in the name field, or an error page in place of the file, does the same as those programs. Keep **three** separate outputs in each filter: what goes forward, what was rejected and why, and the messages for whoever operates it. What was rejected is the subject of the lesson [aula:dlq].

## The shared format is the contract nobody signed
Text was a fertile choice. Any program reads text. Garlan and Shaw point to the cost: the format becomes the lowest common denominator, and each filter spends work on interpreting the data and putting it back together [@garlanshaw1994, p. 8]. The larger cost is another: each stage interprets it **in its own way**.

```shell rodar
printf 'Ana,Recife,12\n"Souza, Rita",Belem,30\n' > people.csv
echo "cutting at the comma:"
cut -d, -f2 people.csv
echo "with a CSV reader:"
python3 -c 'import csv; [print(r[1]) for r in csv.reader(open("people.csv"))]'
```

The stage that cuts at the comma got Ana's city right and gave Rita, as her city, a piece of her own name with a quotation mark on the end. Everything finished well, two lines went in, two came out. Counting at each stage doesn't catch this error. You need a rule about the **content**: is the city on the list of cities?

There is a measurement of how much this weighs. Harald Foidl and colleagues started from 600 reports in 11 GitHub projects and analysed by hand 100 data-related problems in pipelines. The most common cause was the data type, at 33%. Symbols and characters accounted for 17%. The stage where most problems appeared was cleaning, at 35% [@foidl2024, p. 3 and 23 of the manuscript]. The authors note that the wrong type sometimes only wipes out information, with no error at all.

Read the numbers with the care the design calls for. These are open projects, most of them libraries, and problems that someone noticed and reported. The silent ones, by definition, stayed out.

Yiwen Dong and colleagues looked elsewhere, at more than a million public Bash scripts, with automatic analysis. The most common problems involved quoting, resource management, command options, permissions and error handling, and larger scripts tended to have more of them [@dong2023]. We read only the abstract. It speaks of a tool's warnings, not of failures in production.

The style's remedy has had a name since 1994: the typed pipe. Agree in writing the fields, the types, what to do with invalid data and who warns whom before a change. The lesson [aula:contrato] shows how to test this.

## An oscilloscope that almost fitted the style
The best documented case of pipe-and-filter outside Unix is an instrument. Tektronix wanted a reusable architecture for oscilloscopes, which measure electrical signals and show them on a screen. The work brought together several divisions and the company's research laboratory, over three years. Garlan and Shaw recount the four attempts [@garlanshaw1994, p. 22-26].

**First attempt, objects.** The data types became clear, and nobody could say where each function ought to live.

**Second, layers.** The separation seemed logical, but whoever uses the instrument reaches into every layer: they choose the attenuation of the signal at the bottom and the scale of the screen at the top.

**Third, filters.** The signal becomes a waveform, the waveform becomes a trace, the trace goes to the screen. The drawing matched the way the designers of these circuits think. What was missing was where the person comes in, since a sequence only has people at its ends.

**Fourth, filters with knobs.** Each filter gained a second interface, for settings only. The data went on running in a line, and the parameters come in from the side.

And then performance failed. A waveform takes up a lot of memory, and copying it at each stage was impracticable. The filters had very different speeds, and it made no sense for one to wait for another. The team created pipes of several "colours": some passed the data without copying it, others let a slow filter **ignore** whatever arrived while it was busy [@garlanshaw1994, p. 25].

The authors conclude that the pure style almost always needs adapting to the field. It is worth noting what was paid. A pipe that passes data without copying goes back to sharing memory. A pipe that skips items makes the result depend on speed, and there goes the single-result theorem. On a screen that redraws itself, losing a frame doesn't matter. In a museum's letters, it does.

::: debate Does the case prove that the style works?
It shows that an experienced company needed four attempts, and that the final version is a mixture. The account says it became the basis for the next generation of instruments [@garlanshaw1994, p. 22-23]. The people telling it are the authors of the catalogue of styles. There is no comparison group and no cost figure published there. The value of the case lies in the reasons for each refusal, not in a proof of superiority.
:::

## Fifty stages in place of five
There is a case in which the fear about performance was measured. A compiler is the classic sequence: text, symbols, tree, code. A few large stages look faster, because each pass goes over the whole program again.

Andrew Keep and Kent Dybvig replaced the back part of a commercial Scheme compiler. The original had ten passes; the last five became about fifty, each with a single task. Between them travel intermediate languages with a declared grammar, and the tool checks whether what one stage produces is valid for the next [@keep2013, p. 1-2]. It is a typed pipe taken seriously.

The new compiler came out, on average, well under twice the time of the old one. The code it generates became 15% to 27% faster, because of a better and slower algorithm in one of the stages and of revised optimisations [@keep2013, p. 1]. The text we read is the preprint published by one of the authors.

Three cautions. Those who measure are those who built it. The gain in the generated code comes from the optimisations, not from the division into stages; the division, they say, helped with the writing and will help with maintenance, and that is testimony, not measurement. And the fifty stages run **in a single process**, with the data in memory. The case supports small filters. It says nothing in favour of fifty services.

## Good parts that don't fit together
Garlan himself lived through the bad side of the promise of reuse. With Robert Allen and John Ockerbloom, he assembled a design environment out of ready-made parts: an object database, an interface toolkit, a messaging system. The difficulties didn't come from language or format. They came from **assumptions** each part made about the rest: who runs the main loop, what shape the data has, what infrastructure exists around it. Three of the parts each brought an event loop of its own, incompatible with the others. One of them had to be taken apart by reverse engineering [@garlan1995, p. 4-5 of the PDF].

Compare that with the pipe. A Unix filter makes very few assumptions: there is an input, there is an output, the end is a signal. That is why parts by authors who never spoke to one another fit together. When you add to your filter "only runs inside this engine" or "needs this configuration service", each addition is a new assumption, and reuse falls to match. The comparison is the lesson's; the paper doesn't use Unix as a contrast.

## When the line breaks in the middle
A system pipe keeps nothing once the processes die. If stage 3 goes down at letter 700, the sequence starts again from letter 1. For small texts that is a virtue: nothing to clean up, nothing to resume. For days of work, it won't do.

Lucas Machado Alf, in a master's dissertation at PUCRS in Brazil, built a C++ library that gives recovery to sequences of distributed stages, with periodic snapshots of the state. His tests show both sides of the frequency. With a stage holding 100 MB, taking a snapshot every 15 seconds cost 8.17% of throughput, with no failure at all. In another test, with provoked failures, a snapshot every 60 seconds didn't help: the crash came before the snapshot was finished, and everything started from zero again [@alf2025, p. 81 and 83-84]. These are the author's own experiments, with small programs and simulated crashes.

The rule to draw is a design one: **the interval between snapshots has to be shorter than the time between failures, with room for the snapshot to finish**. And, on returning from the snapshot, the items after it go through again. Every filter with an outside effect, such as writing, charging or sending, has to recognise the repetition. That is the subject of the lessons [aula:idem] and [aula:exatofluxo]. Microsoft's guide has the pocket-sized case: applying the watermark twice to the same image [@azurepipes].

## Where the style doesn't fit
**When there is a way back.** Leonardo Gibrowski Faé, also at PUCRS, created a language in Rust for writing straight-line sequences and running them on several cores, on several machines or on a graphics card. Two of the seven test programs had a cycle: they repeated the whole sequence many times. His conclusion names those cases as the main limitation of the work [@fae2025, p. 78 and 93]. The style serves what moves forward.

**When the person is in the middle.** Editing, conversation and search with an immediate answer call for a round trip. The oscilloscope needed a second interface for that reason.

**When two stages must count together.** Microsoft's own guide advises against the pattern when a single transaction across filters is needed [@azurepipes].

**When everyone needs the same picture.** Garlan and Shaw recall that compilers always had a symbol table outside the stream, read and written by several phases. The straight-line drawing was an incomplete portrait [@garlanshaw1994, p. 26]. If three of your stages look up the same register, and it changes during the day, your line has a side table too. Draw it, and say what time the register each stage reads dates from.

## The temptation of one process per box
Matt Welsh, David Culler and Eric Brewer took the idea to internet servers in 2001. Each request crosses stages linked by visible queues, and each stage has its own control over how many tasks it handles at a time [@welsh2001]. The gain they stress is being able to see **which** stage is saturated. In an ordinary server, all you know is that the threads have run out [@welsh2001, p. 3 of the PDF].

The visibility is real, and it can be had without separating processes: a counter and a stopwatch at each boundary already show the slow stage. Before turning each box into a service, compare what you gain with what the crossing costs. With the numbers of the previous section, a network crossing of 500 microseconds for a piece of work of 2 calls for batches of hundreds of items if it isn't to dominate the calculation.

## When to split into processes, and when to join
Bringing the calculations and the cases together, the decision fits into five questions. The table is the lesson's.

| Question | If yes, split | If no, join |
|---|---|---|
| Do the stages need different machines? | The expensive one serves only those who need it | Sharing the same machine costs less |
| If one stage goes down, should the others carry on? | With a durable place between them | Going down together is clearer to understand |
| Do different teams change each stage? | The contract becomes the boundary between them | One team changes both at once |
| Will another system use one stage alone? | It is already a product | Avoid guessing at reuse |
| Is the work per item much larger than the crossing? | The cost disappears | The crossing dominates the calculation |

One "yes" doesn't oblige you to split everything. It points to **one** boundary. The common mistake is to answer the first question and open four.

## The style applied to people
The lesson puts people into stages, and the metaphor deserves suspicion. Dividing work so that each person knows only their own part speeds up training for newcomers. It also creates people who don't know what their work is for, ties someone to the most repetitive task and leaves the slow stage exposed, with a first name and a surname.

The calculations in this lesson hold for machines, and three of them change when the stage is a person. Their time varies more, and varies with tiredness. A growing pile in front of a machine is a piece of data; in front of a person, it is pressure. And a person who knows two stages can go where the pile is, which no filter does.

What has been measured is about the pipe between people. In nine hospitals, a script for shift handover, together with training and observation, came with 23% fewer medical errors over 10,740 admissions, and the length of the spoken handover hardly changed [@starmer2014]. A dissertation at the University of São Paulo tested the same script on a paediatric ward in Brazil and recorded more relevant information passed on [@soares2022]. We read both through their abstracts. They are before-and-after comparisons, with no randomised group, and the training came along with the script. Even so, the direction agrees with the lesson: looking after the **format of the handover** is worth more than hurrying whoever hands over. The lesson [aula:interacao] returns to that study.

The rest of this section is the lesson's own argument. The practical consequence is short: measure the stage, not the person in it; teach every person at least two stages; and make clear to all of them what happens to the letter at the end.

## When holding the queue makes someone look idle
The previous section said that a pile in front of a person is pressure. It remains to look at whoever is behind the pile. The scene is invented, in a dubbing studio.

An episode goes through four stages: translation, adaptation of the line to the movement of the mouth, recording and mixing. Benício adapts 620 lines a day. Noêmia, who directs the recording, manages 400. Both are good at what they do.

Benício gets £0.50 for each line above 400. That is £110 a day. Noêmia gets questions about the delay.

For a machine, this lesson has already shown the remedy: a limit between the stages, which makes the earlier one wait. See what it does over ten days, with room for 800 lines between the two of them.

```python rodar
def ten_days(limit):
    pile = recorded = not_done = 0
    for day in range(10):
        fits = limit - pile + 400
        came_in = min(620, fits)
        not_done += 620 - came_in
        pile += came_in - 400
        recorded += 400
    return pile, recorded, not_done


for name, limit in [("no limit", 10**9), ("limit of 800", 800)]:
    pile, recorded, not_done = ten_days(limit)
    print(f"{name:<14} recorded {recorded}  pile {pile}  not adapted {not_done}")
```

The recorded lines are the same. The pile falls from 2,200 to 800. And a new number appears: 1,400 lines that Benício could have adapted and did not. **The limit did not create that slack. It took it out of the pile and put it on top of a person.**

### Why the pile was comfortable
The pile hid the difference between the two of them, and that suited nearly everyone. Benício had the bonus. The executive producer, Rosane, saw "adaptation 55% above target" on the dashboard and showed it to the client. Only Noêmia lost, and her complaint sounded like an excuse.

The comfort ended when the client changed a character's name. Of the lines in the pile, 900 had to be redone. Benício redid them, unpaid, and was furious with good reason: he had done exactly what he was paid to do.

### The factory that tried this with people
Kenneth Doerr and colleagues examined a manual production line with two ways of passing the work along. In the one that **pushes**, each person works at their own pace and passes it on. In the one that **pulls**, they pass it only when the next stage needs it. The study crossed this with goals: none, individual or for the group. Pulling with a group goal produced about 25% more than pushing with no goal [@doerr1996].

Before copying it, read what came along. The goals were mixed with money and with feedback on results, and the number compares two whole packages. Nobody can say that the limit alone is worth 25%. We read the abstract. What it lets us say is that the way of passing work and the way of paying were designed **together**. At the studio, someone was about to change the first and forget the second.

### Three arrangements, none of them free
**Set the limit and keep the bonus.** Benício loses £110 a day through a decision he did not take, and he will find a way round the limit.

**Keep everything and press Noêmia.** She can record faster. The audience's ear notices before the dashboard does.

**Set the limit and pay all four of them per finished episode.** It is the package closest to the one in the study. Benício stops depending on himself alone, and that weighs on someone who is fast. In the first week he said: "now I earn according to how much of a hurry other people are in".

They took the third, with two guarantees: for the first three months nobody would receive less than their own previous average, and Benício's free time would not be filled in a rush. Half of it went into the recording studio, adjusting lines that the actress could not fit in. Recording rose to 450 a day. The other half stayed empty on purpose, and that was the hardest part to explain to Rosane.

Three months of guarantee cost money, and her dashboard lost its prettiest number.

::: exercicio Explain the person standing still
A kitchen that makes packed lunches put a limit of 60 dishes between assembly and packing. Now Dário, in assembly, stops for twenty minutes a shift. The owner walks past and asks: "am I paying him to watch?". Write the reply, in up to five sentences, with Dário listening.
:::
::: solucao
One version: "Dário stops because the limit is working: packing closes 60 dishes at a time, and anything more he assembled would go cold on the counter. The stop shows that packing is the point that holds the shift back. The same number of dishes goes out as before, and yesterday we threw none away. I have agreed with him that part of that time goes into learning the sealing machine, and the rest stays free for when a large order arrives. If you want more dishes per shift, the conversation is about a second sealing machine."

**Marking, from 0 to 5.** Attributes the stop to the design, and not to the person (1). Points to the limiting stage without accusing whoever is in it (1). Shows the result of the whole (1). Says what is done with the time, without inventing work (1). Points to the decision that belongs to the owner (1).
:::

**One step up.** Before proposing a limit between teams, a principal asks how each one is paid and assessed, because the limit will show up there. A director asks herself Rosane's question. If she praises only full dashboards, nobody will ever show her any slack, and the piles will come back under another name.

# agora
## Exercises with solutions

::: exercicio Warm-up: the museum's sum with a queue
The stages handle 50, 8 and 30 pages a minute. 240 pages arrive all at once, and there is plenty of room between stages. How long until the last one comes out? How many pages are waiting to be read at the moment scanning finishes?
:::

::: solucao
In seconds per page: 1.2, 7.5 and 2. The sum is 10.7, and the largest is 7.5. The total time is $10.7+239\times7.5=1{,}803.2$ seconds, a little over 30 minutes.

Scanning finishes at $240\times1.2=288$ seconds. Reading started at 1.2 seconds, and by then it has finished $\lfloor286.8/7.5\rfloor=38$ pages, with one more in progress. $240-39=201$ pages are waiting. Scanning was over in 5 minutes, and its desk looks free for another 25. Anyone who looks only at that desk concludes that the museum is ahead of schedule.
:::

::: exercicio Splitting the right stage
The 7.5-second reading can be split into two stages of 3.75, or gain a second, identical machine. The two options cost the same. Which yields more? What changes for a letter on its own, and for the order of the letters?
:::

::: solucao
Both double the reading capacity to 16 a minute. It remains the slowest stage, at 3.75 seconds per page. Throughput is the same.

For a letter on its own, nothing improves: $3.75+3.75$ is the same 7.5 as before, and the second machine doesn't help someone who is alone.

Order is the difference. In two stages, the pages come out in the sequence in which they went in. With two machines side by side, a hard page is overtaken by the next one. You have to carry the original number and put them back in order, which means storing the early ones. There is also the breakdown: if one of the machines fails, the other carries on at half the pace; if one of the two stages fails, everything stops. The choice depends on whether the museum fears disorder or stoppage more.
:::

::: exercicio Proof: the growing cost of a blocking stage
A filter reads everything before emitting, taking $a$ seconds per item to read and $e$ per item to emit. Before it there is a stage of $t$ seconds per item, and after it another of $u$. All have plenty of room. Show that the total time for $n$ items, with $n$ large, is close to $n\,[\max(t,a)+\max(e,u)]$, and compare it with the same sequence without blocking.
:::

::: solucao
Until the last item has been read, only the first two parts work. By the total time theorem, that takes $t+a+(n-1)\max(t,a)$. Emission can't begin before then. From there on there are two stages, with $e+u+(n-1)\max(e,u)$. Adding up and ignoring what doesn't grow with $n$ gives $n\,[\max(t,a)+\max(e,u)]$.

Without blocking, the middle stage would spend $a+e$ per item, and the total would be close to $n\max(t,a+e,u)$. Since $\max(t,a)+\max(e,u)$ is at least as large as each of the three, blocking never helps. With $t=a=e=u=1$ it is $2n$ in both cases. With $t=u=4$ and $a=e=1$, it is $8n$ against $4n$: blocking doubles the time without the blocking stage being the slowest.
:::

::: exercicio Monotonic or not
For each filter, say whether it is monotonic and whether it accepts copies: (a) add everything up and write the total at the end; (b) write the running total at each item; (c) remove repeated lines, keeping the first; (d) write the lines that appear exactly once, as soon as they arrive.
:::

::: solucao
**(a)** If the output exists only at the end, with an end marker in the input, it is monotonic: before the marker nothing comes out, and after it nothing changes. It accepts copies, because partial sums can be added.

**(b)** It is monotonic: each new item adds a number, and the earlier ones stay. It doesn't accept copies by joining the outputs, because each number depends on the whole past. It can be done in two passes, adding the total of the earlier parts to each part.

**(c)** It is monotonic. The first occurrence has already gone out, and the later ones are ignored. It accepts copies with a merging rule: remove repeats again across the parts, in order.

**(d)** It isn't. With $[a]$ it would write $a$, and with $[a,a]$ it shouldn't have written it. It is correct only if it waits for the end. A filter like this on an endless stream needs a deadline, and accepts being wrong after it.
:::

::: exercicio Promising a delay
The stages serve 50, 8 and 30 pages a minute, and arrivals are random. The management wants an average delay of up to 30 seconds per page. What is the largest arrival rate that fits the promise? And if reading goes up to 12 a minute?
:::

::: solucao
Use the sum $60/(50-\lambda)+60/(8-\lambda)+60/(30-\lambda)\le30$. With $\lambda=5.6$ it gives $1.4+25.0+2.5=28.8$; with $5.8$, $1.4+27.3+2.5=31.1$. The limit lies near **5.7 a minute**, 71% of the reading capacity. With reading at 12, the same calculation gives about 9.6. Capacity rose by 50%, and what can be promised rose by almost 70%.

That is the average. Whoever holds you to a deadline wants to know how many pages overrun it, and that needs the distribution, the subject of the lesson [aula:cauda].
:::

::: exercicio Finding the defect on the scoreboard
A sequence with four stages records, in one day: receive takes 10,000 and hands on 10,000; validate takes 10,000 and hands on 9,200; enrich takes 9,200 and hands on 9,350; write takes 9,350. All finished successfully. What questions do you ask, and in what order?
:::

::: solucao
First, **enrich** handed on more than it received. A stage that joins each item to a register should hand on at most one for one. The extra 150 suggest repeated keys in the register. That is probably a duplicated effect, and it has already been written: it is the urgent question.

Next, the 800 rejections by **validate**. Did they go somewhere, with the reason? Is 8% normal for this day of the week? Without a history, the number doesn't say whether there was a problem.

Last, what the scoreboard doesn't see: items that passed with the wrong content. The sum of a value field at the input and at the output, with rejections taken off, is the second measurement to ask for. Counting checks presence; adding up checks content, in part.
:::

::: exercicio Qualifying level: the public archive and the two proposals
A fictional public archive is going to transcribe 2 million pages. There are four stages: scan, correct the image, read the handwriting with a model and publish. Invented numbers, per page: 1, 0.5, 6 and 0.2 seconds.

Proposal A is a single program, with the four stages linked in memory, on 12 identical machines, each with a piece of the collection. Proposal B is one service per stage, with queues between them, and 10 machines for reading and 2 for the rest. The team has three people. The management wants to be able to change the reading model twice a year. There is only one scanner, and scanned material can't be lost, because some pages fall apart at a touch.

Choose, justify it with calculations and say what fact would change your mind.
:::

::: solucao
**Time.** The scanner is common to both proposals: 2 million pages at 1 second are 23.1 days without stopping. It is the ceiling. In proposal A, each machine spends 6.7 seconds per page on the other stages if it does one at a time; with 12, that is 0.56 seconds per page overall. In B, reading with 10 machines gives 0.6, and the other two machines get through 0.7 seconds of work per page in 0.35. Both keep up with the scanner, with about 40% to spare. **Performance doesn't decide.**

**Loss.** The irreversible point lies between the scanner and the rest. The original image has to be written to a durable place, with a checked copy, **before** the page goes back into its box. That holds for A and for B, and neither proposal said so. It is the most important part of the answer.

**Changing the model.** Changing the model means reading again images that have already been scanned. With the originals kept, any design allows it. Reading everything again costs $2\times10^6\times6/10=1.2$ million seconds on 10 machines, 13.9 days. The contract that matters is the format of the corrected image and that of the transcription, with the version of the model written on every page.

**A defensible answer.** Two programs, not one and not four. The first scans, writes and checks. The second corrects, reads and publishes, with the three stages linked in memory and several copies, each picking up pages that still have no transcription from that version. There is a single durable boundary, at the place where a loss would be final. Three people can run that.

**When B wins.** If reading needs machines with graphics cards, which cost far more, mixing other stages into them is waste. Or if another institution starts to use the reading alone.

**How to mark it.** Calculations of the ceiling and of the two proposals: 3 points. Finding the boundary that can't lose anything: 3. Dealing with the second reading and the version: 2. Saying what would change the choice: 2. Anyone who chooses B with these precautions, and with an account of how three people would run it, also gets full marks.
:::

## A sheet for Monday
Choose a sequence that already exists in your work. Fill in one row per stage.

| Question | Example from the museum, the "drop empty" stage |
|---|---|
| What is the unit that goes in? | One line of text, ended by a line break |
| What comes out, and can it be less? | The same line; yes, the empty ones stay behind |
| Does it keep anything between items? | No |
| Does it need to see everything before answering? | No |
| Time per item, and the worst case seen | Measure on an ordinary day and on a full one |
| How many went in and came out yesterday? | 3 and 2 |
| If it runs twice, what happens? | Nothing changes |
| Who needs to know if the format changes? | The numbering stage and the review |

Three blank answers already tell you where to begin. If the question about running twice alarms someone, begin with that one.

## A decision record, filled in
The model below uses the museum's case. Copy the form, and change the content.

- **Decision.** Three filters in one program, linked in memory: clean, drop empty, number. Scanning and reading stay on machines of their own, with a folder between them.
- **Format.** One line of text per item, in UTF-8, with the number of the original line and the code of the letter. Whoever changes the format tells the review a week ahead.
- **Where nothing may be lost.** In the folder of images. It has a copy and holds twice the largest pile ever seen.
- **What to measure.** Went in, came out and rejected, per stage and per day. An alarm when the unexplained difference rises above zero.
- **Repetition.** Running again over the same letter replaces the whole file. It doesn't add lines.
- **Turned down.** One service per stage, because there are 200 letters a week. A single stage, because new volunteers couldn't change it.
- **When to review.** If reading moves to a machine rented by the hour, or if another institution asks for the cleaning stage.

## A small research plan
**Question.** In an organisation's data sequences, what fraction of the defects would be noticed by counting input and output at each stage, and what fraction would require checking content?

**Method.** Gather a year's incidents. Two people classify each one, separately, into four groups: visible crash, missing or surplus items, wrong content with the right count, delay. Measure the agreement between them before discussing the cases on which they differ.

**Data.** The incident log and the run history. With 60 to 100 cases you can already compare with the groups of Foidl and colleagues.

**Threats to validity.** A silent defect that nobody noticed isn't in the log, and its share is what matters most. One way out is to draw ten days without incidents at random and check everything by hand. A single organisation doesn't represent the others.

**What would change practice.** If counting catches most of them, install counters before buying a quality tool. If it doesn't, the investment goes into rules about content.

# lembrar
## What is under debate
**Text or typed data?** The Unix tradition bets on a format that any program can read. Garlan and Shaw were already listing the typed pipe as a variant in 1994. The data of Foidl and colleagues, in which a third of the problems come from the type, strengthen the second side. The opposite argument has weight too: each new type reduces the number of parts that fit together. A reasonable position is to use text for exploration and types where the result feeds a decision. That position is the lesson's, not a study's.

**Line or graph?** Ritchie acknowledged that the Unix sign is unashamedly linear, and that a good notation was missing for comparing the outputs of two programs [@ritchie1984]. Diomidis Spinellis and Marios Fragkoulis proposed a shell in which the stages form a graph without cycles, with tools adapted for several inputs and outputs. The abstract reports more expressiveness and, in general, more throughput [@spinellis2017]. Common use is still linear. Whether that is because of the notation, of habit or because the line solves most cases, we don't know.

**Who should parallelise?** PaSh starts from annotations written by people who know each command, and transforms the script before it runs. The average gain on 44 scripts was 6.7 times, with five of them showing no gain or running slightly slower [@vasilakis2021, p. 10]. A later piece of work decides during execution, when the files and the variables are already known, and behaved like Bash in 406 of 408 applicable tests of the standard [@kallas2022, p. 770]. Averages like these hide the distribution: the program that gained most reached 61 times. The test machines had dozens of cores, and almost everyone has fewer.

## Open problems
**Checking a sequence before it runs.** Greenberg, Kallas and Vasilakis explain why this is hard: the shell combines commands written in any language, with unknown behaviour, and protection against errors is weak. They propose an agenda, with formal semantics, transformation during execution and supporting tools [@greenberg2021, p. 105-109]. *How to investigate:* take a hundred real sequences, note by hand the format expected at each pipe and measure how many errors a format checker would find without running anything. *Threat:* whoever takes the notes knows the error.

**Redoing only what changed.** The same authors point out that a small change in the input forces everything to be redone [@greenberg2021, p. 106]. Stateless filters would let you reuse almost all the work; blocking filters, almost none. *How to investigate:* classify the stages of a real system and estimate, from the history of changes, how much work would be saved.

**Knowing what separation costs.** We found no controlled experiment, in the searches for this lesson, that compares the same system as filters in one process, in several processes and in several services, with the cost of operation measured alongside. That doesn't prove there isn't one. Faé takes a step, by running the same sequence on cores, on machines and on a graphics card with little change to the code [@fae2025, p. 92]; operation was outside his scope.

## What would change this lesson's conclusion
The lesson defends small stages, with an agreed format, counted on the way in and on the way out, and fused into few processes until there is a reason to separate them. Three findings would weigh against it. A study showing that teams understand a single program better than the same logic in stages. A measurement that counters at each stage don't shorten the search for defects. Or a fall in the cost of running services that made separation almost free.

There is a way to go on. The same question, where to put the boundary, returns in [aula:micro] with the price of the network, and in [aula:serverless] with stages that exist only while they work. The lesson [aula:spacebased] does the opposite: instead of the data travelling to the stage, the stages go to where the data already is, in memory.
