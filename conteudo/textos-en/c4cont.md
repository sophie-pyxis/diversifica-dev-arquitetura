# ideia
## The definition fits in two questions, and both are about running
The author of C4 defines a container as an application or a data store. He adds that it is something that needs to be running for the system to work, and sums the idea up as a boundary around code that is executing or data that is stored [@c4container]. The two questions of the first pass, "does it run on its own?" and "does it store data?", come from there.

::: definicao Container, as read in this lesson
A part of the system is a container when it meets at least one condition.

1. **It has a running life of its own.** There is a moment when it can be started, stopped or replaced without some other part of the team's system being forced to stop with it.
2. **It keeps data that outlives whoever uses it.** If every application is switched off and on again, the content is still there.

The official text gives the idea and a list of examples. The form of a test, with "moment" and "outlives", belongs to this lesson.
:::

The official list is wider than the word suggests. It includes a server application, a page running in the browser, a mobile app, a desktop program, a batch job, a serverless function, a database schema, a file store, a folder on disk and even a shell script [@c4container]. What holds that list together is not size, technology or place. It is the boundary.

Hence the name. The author explains that "process", "application", "server" and "deployable unit" already carry assumptions, and that he chose a word that said nothing about the physical way of executing. He admits the bad luck himself: the word later became famous with another meaning [@c4container].

## The other container is almost the opposite of this one
The National Institute of Standards and Technology of the United States, NIST, has a security guide for containers in the Docker sense. There, a container is a way of packaging and running an application isolated from the others, on the same operating system kernel [@nist190, p. 3]. It is a way of running.

The guide recommends two things that help to pull the meanings apart. First: a running container is not repaired, it is destroyed and replaced with another. Second: data should live **outside** it, in a database or a volume of its own, so that the next version can find it [@nist190, p. 4].

Compare that with C4. There, the database is a container **because** it stores. In the NIST guide, storing is what a container should not do.

| Question | Container in C4 | Container in Docker |
|---|---|---|
| What is it? | A part of the drawing: an application or stored data | A way of packaging and running a program |
| May it hold data for the long term? | Yes. It is one of the two reasons to exist | The guidance says no [@nist190, p. 4] |
| How many appear? | One per application, even with ten copies live | One per running copy |
| Is a page in the browser one? | Yes | No |
| Who needs the number? | Whoever wants to understand the system | Whoever operates the machines |

The coincidence exists, and the author mentions it: sometimes the two match one to one [@c4container]. The coincidence is what misleads. The team sees three boxes and three containers on the server and decides they are the same thing. Then, on the first busy day, the server goes to nine. The drawing is still right with three.

```svg alt="Portal, Application and Database are three containers in C4. In Docker, the Portal has none, the Application has three copies and the managed Database has none" legenda="Both totals are three, by accident, and they do not count the same things. Compare row by row. On a busier day, the right would go to nine and the left would stay at three."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="82" y="28" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">in the C4 drawing</text><text x="286" y="28" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">running in Docker</text><rect x="18" y="46" width="128" height="54" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="82" y="79" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Portal</text><path d="M154 73H180" stroke="#64748b" stroke-width="2" stroke-dasharray="4 4"/><text x="286" y="70" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">none</text><text x="286" y="90" font-size="15" text-anchor="middle" fill="#a9b7c6">runs in the browser</text><rect x="18" y="122" width="128" height="54" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="82" y="155" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Application</text><path d="M154 149H180" stroke="#64748b" stroke-width="2" stroke-dasharray="4 4"/><rect x="190" y="128" width="52" height="42" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><path d="M203 134v30M216 134v30M229 134v30" stroke="#facc15" stroke-width="2"/><rect x="252" y="128" width="52" height="42" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><path d="M265 134v30M278 134v30M291 134v30" stroke="#facc15" stroke-width="2"/><rect x="314" y="128" width="52" height="42" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><path d="M327 134v30M340 134v30M353 134v30" stroke="#facc15" stroke-width="2"/><path d="M18 207v36a64.0 9 0 0 0 128 0v-36" fill="#173a30" stroke="#34d399" stroke-width="2"/><ellipse cx="82.0" cy="207" rx="64.0" ry="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="82" y="236" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Database</text><path d="M154 225H180" stroke="#64748b" stroke-width="2" stroke-dasharray="4 4"/><text x="286" y="222" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">none</text><text x="286" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">managed service</text><text x="82" y="290" font-size="20" text-anchor="middle" fill="#6aaeff" font-weight="700">3</text><text x="286" y="290" font-size="20" text-anchor="middle" fill="#facc15" font-weight="700">3</text></svg>
```

Kubernetes adds a third count. The smallest unit it deploys is called a Pod: a group of one or more containers that share network and storage and are always placed together on the same machine [@k8spods]. A Pod with the application and a helper that collects logs has two containers in the Docker sense. In C4, depending on the question, it is usually one.

## The three-in-the-morning question is older than C4
Sônia asks "which of these can I restart?". Philippe Kruchten wrote almost the same thing in 1995, when he proposed several views for one architecture. In the process view, a **process** is a group of tasks that forms an executable unit, and processes mark the level at which the architecture can be controlled: started, recovered, reconfigured and shut down [@kruchten1995, p. 4-5].

Read the four verbs again. They are on-call verbs. The running half of the container is a direct relative of that view, and the author of C4 names Kruchten's work as an inspiration [@c4faq]. The history of the model belongs to [aula:c4].

Two differences matter here. Kruchten separates processes, machines and code into distinct drawings, because distinct audiences ask distinct things. The container diagram brings together, on one sheet, what executes, the technology and the responsibilities. And it puts stored data at the same level as the application, which the process view does not do by itself. The gain is that a person reads one sheet. The price is that the sheet has to stay silent about a great deal: the author warns that it says little about copies, load balancers, failover and other deployment matters, which vary from one environment to the next [@c4contdiag].

## In theory, it is a view of parts and connections at work
In 1994, David Garlan and Mary Shaw proposed looking at any architecture as a graph. The nodes are components that compute or store. The lines are **connectors**, the interactions between them: a call, a notice to many, a database query, a stream of data [@garlan1994, p. 5-6]. The container diagram belongs to that family. It shows the system at work, and not the code arranged in folders.

There is a lesson hidden there. In their graph, the line has a type, as much as the node does. In the practice of teams, the box gets a name, a colour and a technology, and the line gets a stroke. Half of the information that separates a good system from a bad one lives in the less cared-for half of the drawing.

The same origin explains why the word "component" confuses people. For Garlan and Shaw, the database and the server are components. For C4, a component is what sits **inside** a container. If you read an academic paper after this lesson, translate: the paper's component is usually the container in your drawing.

## Four neighbouring words that swap places
Half of the arguments in front of the board are about words. Agree four of them before you draw.

**Component.** In C4, it is a group of related functions behind an interface. It is not deployed alone, and every component of a container runs in the same process space [@c4comp]. The billing module of this lesson is a candidate. When it is worth drawing is the subject of [aula:c4comp].

**Library.** It is code that travels inside whoever uses it. The author says that library files, modules and packages are typically not containers, because they organise the code inside applications [@c4container].

**Service.** It is the most dangerous of the four, because everyone thinks they know. Researchers who studied the architecture at Meta found 18,500 active services on one day in December 2022. When they removed entities that used the service identifier in their own way, 7,400 were left [@huye2023, p. 423]. It is the same company on the same day, and the number drops by more than half when the definition changes. The authors also criticise earlier studies for not saying what they counted as a service.

**Node.** It is the place where a copy runs: a machine, a cloud, a database server. It belongs in the deployment diagram [@c4deploy], which is the subject of [aula:c4din].

::: debate Do you have to use the C4 words?
The author himself says no. Teams may change the terms, as long as everyone understands the change [@c4faqabs]. Spotify did so. It kept the way of drawing and replaced the levels with the model it already used, in which a "component" is any piece of software: a service, a website, a data pipeline **or a library** [@spotify2022].

Notice the effect. In the drawing the company presents as the equivalent of the container one, a library may get a box. The drawing now answers "what pieces is the system made of, and who owns each one?", and no longer answers by itself "what has to be up?". For a catalogue with thousands of pieces, that makes sense. For the four people on call at the hire company, it would get in the way. You are free to change the word. What misleads is changing the question without saying so.
:::

## Where the definition does not decide for you
Every definition has an edge. These turn up in the first week of use.

The server application also delivers the JavaScript that runs in the browser. Is that one piece or two? The author answers by behaviour. If almost everything is a finished page, it is one container. If a good amount of code runs in the browser, it is two, even when both come out of the same package, because they are two places of execution talking over the network [@c4container]. How much is "a good amount" is left to whoever draws.

Is the database the server, the schema or the table? The official list speaks of a schema or database [@c4container]. And the author uses this very case to defend care with words: the sentence "microservices should not share a database" changes meaning depending on whether "database" is the server or the schema [@c4faqabs]. We come back to this in "Line by line".

The file store belongs to a cloud provider. Is it my piece or an outside system? The official answer is to treat it as a container. You do not operate the service, but you answer for the stores you created in it [@c4container]. The criterion is responsibility, and not the address of the machine.

In all three cases, the right decision is the one that lets the reader do the right sum. Keep that sentence, because it settles more doubts than any list.

# imagine
## What the food truck shows and what it hides
The comparison gets the criterion right. What the griddle, the fridge and the card machine share is the plug, and not importance. The sauce may be the reason the queue exists. It still has no plug.

It is right about the fridge as well. The fridge cooks nothing. It is on the list because it stores, and what it stores survives a change of griddle. That is the second reason to earn a box.

The comparison misleads in three places.

**The generator drops out of the story.** Griddle and fridge depend on the same power. If the generator stops, everything stops, and the list of appliances gives no warning. In the system, the generator is the machine, the network or the cloud account that several boxes share. The container diagram does not show it. The deployment one does.

**The second griddle drops out too.** A food truck with two identical griddles survives the loss of one. The list would say "griddle", once. The number of copies is operating information, and whoever reads the drawing needs to know it is not there.

**A recipe changes without switching off the griddle.** Changing the code of a module nearly always means publishing the whole application again. On this point the kitchen is more flexible than the system, and this is where the wish to split off billing is born.

# preveja
## Three shortcuts lead to five boxes
Whoever answers "5" in the prediction is not being careless. They are using a shortcut that works elsewhere. The names below belong to this lesson.

**The name shortcut.** If the team says "billing" every day, it feels like a thing. On the board, a thing becomes a box. The shortcut confuses how often something is said with whether it exists while running.

**The folder shortcut.** The billing code sits in a folder of its own, or even a repository of its own. The organisation of the code is visible to whoever programs. The organisation at run time is not. People draw the one they can see.

**The machine shortcut.** This is the opposite mistake. "It is all on the same server, so it is one thing." An application and a database on the same machine are still two boxes, because you can restart one without the other, and the data survives.

| Shortcut | What the person is counting | What was left unasked |
|---|---|---|
| Name | Subjects | "Does this start and stop on its own?" |
| Folder | Divisions of the code | "Does this go live separately?" |
| Machine | Places | "Does what lives here outlive the rest?" |

## Ambiguous boxes turn up even in drawings by people who know
Jalves Nicacio, also linked at the time to the Federal Institute of Alagoas in Brazil, and Fabio Petrillo looked at 20 architecture drawings published on the technical blogs of companies such as Amazon, LinkedIn, Netflix and Spotify. In **every one** they found at least one of two problems: boxes with different borders or colours and no explanation, or arrows with no clear meaning [@nicacio2021, p. 2]. In one of them, the same shape stood for a whole service and for a piece of that service's internal state [@nicacio2021, p. 3].

The authors call this analysis informal and leave a systematic review for later. The sample is small, and they chose it. Even so, it knocks down a common excuse: that ambiguity is a beginner's problem.

## The sheet made for ten minutes usually lasts longer
There is a common defence of the careless drawing: "it is only a sketch". Sebastian Baltes and Stephan Diehl asked 394 people who work with software about the last sketch they had made. Most were informal, and almost 60% were born on paper or a whiteboard. Even so, most were used for more than a week and were kept [@baltes2014, p. 1, 7].

The sketch becomes a document without anyone deciding it should. A photo of the board goes into a folder, and months later a new colleague opens it without having been in the conversation. Three habits cost seconds on the day of the sketch: a title with the name of the system, a date, and the type in each box. They are the three things that someone who was not there cannot guess.

Taking part in the survey was voluntary, and it was advertised on social networks and on a technology news site. It describes those who answered, and not the whole profession.

## Does having a drawing help? It depends on the question
Keeping the sheet takes work. It is worth asking whether it changes anything.

Simon Schneider and colleagues ran an experiment with 24 master's students in Hamburg. Each person analysed two similar microservice applications: one with only the code and a description, the other with a dataflow diagram as well, linked to lines of the code. The mean score rose from 4.79 to 6.75, out of a possible 9 [@schneider2024, p. 3-5]. The largest gain came in the questions that demanded prior knowledge of the technology, such as "which services does this one talk to?". In the question where the name of the service gave the answer away, the drawing hardly helped [@schneider2024, p. 8-9].

That is the kind of question a container diagram answers. There are four cautions.

1. The drawing in the study is a dataflow diagram with security notes, and not C4. The bridge between the two is an inference of this lesson.
2. They are students with little experience of reading Java. Someone who knows the system may gain less.
3. The drawing was correct and linked to the code. An outdated drawing may have the opposite effect, and that was not tested.
4. The same people went through both conditions, and the statistical test used assumes independent groups. A test for repeated measures would suit the plan of the study better.

On the other side is the experiment that Werner Heijstek describes in his doctoral thesis, with text and diagram side by side and 47 participants. The lesson [aula:c4] tells the whole study. One result matters here: in questions about what connects to what, the diagram was no better than the text, and those who relied more on the text got more right [@heijstek2012, p. 133]. The author also saw a group that trusted the drawing too much and filled the gaps on its own account [@heijstek2012, p. 122].

The two results fit together. In the first, the drawing replaced **searching the code**. In the second, it replaced a **good text**. The sheet is worth a lot when the alternative is opening forty files, and little when a well-written paragraph already exists. The practical conclusion of this lesson: make the sheet, and write the responsibility in each box. The text inside the drawing is not decoration.

# rodar
## The conversation between Igor and Sônia is a classification you can prove
What the team did on the board has an exact form. It is worth seeing, because it shows where the answer is unique and where someone has to choose.

Call $P$ the set of parts of the system that execute something: portal, application, billing, library. Say that two parts **go together**, and write $x \sim y$, when, in every normal operation, starting or stopping one starts or stops the other, because the two live in the same process.

::: teorema The boxes that execute do not depend on who draws
If "go together" is decided by the process in which each part lives, and each part lives in one kind of process only, then the relation divides $P$ into groups with nothing left over and nothing repeated. The number of boxes that execute is the number of groups.
:::
::: demonstracao
Let $f(x)$ be the kind of process in which the part $x$ lives. By definition, $x \sim y$ exactly when $f(x) = f(y)$. Every part has the same process as itself, so $x \sim x$. If $f(x) = f(y)$, then $f(y) = f(x)$. If $f(x) = f(y)$ and $f(y) = f(z)$, then $f(x) = f(z)$. The relation is reflexive, symmetric and transitive. A relation like that divides the set into separate groups that cover everything, one for each value of $f$. $\blacksquare$
:::

At the hire company, $f$ is "browser" for the portal and "application" for the other three parts that execute. That makes two groups, and so two boxes. The database comes in through the other question. Total: three.

The mathematics is short. Its value lies in the hypothesis: **each part lives in one kind of process only**. The date library may be used by the application and also by a nightly job. Then it lives in two processes, and the hypothesis fails. The way out is not to count libraries as parts, but as content of whoever uses them. That is what C4 does when it says that libraries organise the code inside [@c4container].

The theorem also shows what nobody needs to argue about in a meeting. Given the list of processes, the number of boxes that execute is settled. What can be argued about is whether the list is right, and that is checked on the server.

## What it costs to believe that a box is an on-call rota
Management multiplied three boxes by 2 thousand. The first pass showed that the boxes were wrong. The multiplication deserves a visit too, because **on-call is not paid by the box**.

Google's reliability book does the sum by people. The house rule is that nobody spends more than 25% of their time on call, with two people at once, the primary and the secondary. With week-long shifts, a team in a single place needs at least eight people [@sreoncall]. The sum is this:

$$ \text{people} = \frac{\text{people on call at the same time}}{\text{largest share of time}} = \frac{2}{0.25} = 8 $$

The hire company has four people. With one person at a time, each is on call one week in every four, the same 25%, but with no backup. With two at a time, each spends half of the weeks on call. Neither sum uses the number of boxes.

So the number of boxes does not matter? It matters by another route. One rota can serve several boxes, as long as whoever is on it understands them all. Each new container brings one more release, one more thing to watch, one more pair of connections that can fail and one more subject to learn. The cost shows up in the work inside the rota. It becomes a second rota only when the same person can no longer cope, or when another team takes over.

::: exemplo What to answer management
"There are three pieces to watch: portal, application and database. One rota covers all three. If we split off billing, there will be four pieces on the same rota, and we will also look after the connection between them. A second rota would make sense only with more people." The number of boxes is in the sentence, and the sum of people comes beside it.
:::

The 25% and the two people are the rule of a very large company, as told by that company. Use the form of the sum and change the numbers for your own. What the law says about standby time is a matter for HR and for a lawyer.

## Splitting improves one thing and worsens another, and you can say which
Igor wants to split off billing so that a mistake there does not bring down bookings. The drawing with one more box looks safer. Is it?

Suppose the booking part works without a defect for a fraction $r$ of the time and the billing part for a fraction $b$, with independent failures. Suppose a serious defect in either brings down the process it lives in. The network between two processes works for a fraction $n$.

::: teorema When the new box protects bookings
1. **Together**, bookings work for $r \cdot b$ of the time.
2. **Apart, and bookings do not need billing at that moment**: they work for $r$, which is greater than or equal to $r \cdot b$.
3. **Apart, but every booking calls billing and waits**: they work for $r \cdot b \cdot n$, which is less than or equal to $r \cdot b$.
:::
::: demonstracao
In case 1, the process is up only if both parts are free of defects, and independent failures multiply. In case 2, the billing defect stays in the other process, and only $r$ counts. In case 3, bookings need themselves, the network and billing, and the three factors multiply. Since $b$ and $n$ lie between 0 and 1, $r \cdot b \cdot n \le r \cdot b \le r$. $\blacksquare$
:::

With $r = b = 0.995$ and $n = 0.999$:

| Drawing | Bookings work for | Down in 30 days |
|---|---|---|
| Together | 99.00% | 7.2 hours |
| Apart, no waiting | 99.50% | 3.6 hours |
| Apart, with waiting | 98.90% | 7.9 hours |

The numbers are invented; the order of the three rows is not. **What protects bookings is not waiting for billing.** The new box alone does not do that, and may make things worse. The decision that matters is in the arrow, and arrows are the subject of [aula:assincc4].

The model leaves things out. A defect does not always bring down the process. Failures are not always independent: the two parts share the same database, and its fall stops everything in all three drawings. And the split version usually breaks more at the start, while the team learns to operate two releases.

## The full sheet of the hire company, in words
Before you open a tool, write the list. The drawing is a view of it. If the list is wrong, the figure will only make the mistake prettier.

| Box | Type and technology | What it does, in one sentence | Who looks after it |
|---|---|---|---|
| Portal | container: JavaScript in the browser | Shows tools and takes bookings | The hire company's team |
| Counter | container: tablet app | Records collection and return in the shop | The hire company's team |
| Hire Application | container: Python | Decides price, availability and billing | The hire company's team |
| Reminders | container: scheduled job in Python | Sends a notice the day before a return | The hire company's team |
| Hire Database | container: PostgreSQL | Stores contracts and customers | The hire company's team |
| Photos | container: file store | Stores photos of the state of the tools | The hire company's team |
| Payments | external system | Authorises and refunds cards | Contracted company |

The case has grown a little, to hold what a real hire company would have. Four details deserve attention.

**The responsibility sentence saves a box.** Whoever reads "decides price, availability and billing" finds billing without needing a box for it. Igor did not want billing to vanish. It does not vanish.

**Reminders became a box, and billing did not.** Reminders uses the same language and perhaps the same repository. But it runs at another time, in another process, and it can fail in silence with nobody in the shop noticing. It has a plug of its own.

**Payments stays outside.** The team neither operates nor publishes that piece. It appears because a box inside talks to it, which the diagram allows: people and systems connected directly to the containers come in as support [@c4contdiag].

**The "who looks after it" column is not required by C4.** It stays in the list, and need not go into the drawing. It is the first one that whoever is on call looks for.

# linhas
## Twelve difficult cases, with the decision and the reason
The list of the first pass has five lines, and each is settled in seconds. Those of a real system are not always so kind. In the table, "guide" means the answer is in the C4 documentation. "Lesson" means the decision is ours, and you may disagree if you have a reason.

| The piece | Does it become a container? | Reason | Where it comes from |
|---|---|---|---|
| Page running in the browser, with a lot of code | Yes, apart from the server | They are two places of execution talking over the network | Guide [@c4container] |
| Site that returns finished pages | One only, with the server | The browser only displays | Guide [@c4container] |
| Serverless function | Yes | It is executed on its own | Guide [@c4container] |
| Ten small functions on the same subject | Ten, or a named group | Ten boxes may hide the design | Lesson |
| Same program, started as a site and as a nightly job | Two | They start, stop and fail separately | Lesson |
| Scheduled script | Yes | A shell script is on the official list | Guide [@c4container] |
| File store in the cloud | Yes | You answer for what you created there | Guide [@c4container] |
| Fast memory (cache) on its own server | Yes | It runs alone, and the system changes when it falls | Lesson |
| Fast memory inside the application | No | It vanishes when the application restarts | Lesson |
| Load balancer, firewall, name server | No | They are infrastructure nodes of the deployment drawing | Guide [@c4deploy] |
| Queue or topic | Yes, each one | It stores messages until someone collects them | Guide [@c4filas] |
| Payment service of another company | No: external system | Another organisation publishes it and answers for it | Lesson, from [@c4sistema] |

The cases marked "lesson" follow the same rule: **choose the form that makes the person on call count correctly**. The site and the nightly job are the best example. It is the same code, in the same repository, published at the same instant. With one box, nobody asks "and what if the job did not run last night?". With two, the question comes up by itself.

The row about queues opens another conversation: what the arrow in and the arrow out of them promise. It continues in [aula:assincc4].

## Is the database the server or the schema?
This doubt deserves a space of its own, because the answer changes what the drawing says about independence.

Rodrigo Laigner and colleagues studied how microservice systems look after data. They brought together papers, nine open-source applications and answers from more than 120 professionals. They describe three arrangements: private tables in a shared schema, one schema per service on the same server, and one server per service. The last was the favourite, with 43% of answers [@laigner2021, p. 3349-3351]. The other two, then, are still alive.

See what the diagram shows in each arrangement.

| Arrangement | In the container diagram | What does not appear |
|---|---|---|
| Private tables, same schema | One data box, with two arrows arriving | Who may touch which table |
| One schema each, same server | Two data boxes | Both fall together if the server falls |
| One server each | Two data boxes | Almost nothing |

The second and third arrangements produce **the same drawing**, with opposite behaviour in the small hours. That is not a flaw in C4. The author treats each schema as the thing that exists in the architecture and leaves the server for the deployment drawing, because in the test environment the two may share a machine and in production they may not [@c4container; @c4deploy]. It is a choice, and it has a price. If you have time for one sheet only, write in the footer: "the two schemas share a server".

The first arrangement is the most treacherous, and the drawing helps. Two applications with arrows to the same data box are a portrait of coupling. A table change made by one may break the other, with no arrow between the two. The ways out of that situation are in [aula:bancocomum].

## Six boxes, 203 answers to "who falls together?"
The case of the shared server is an example of something more general, and it can be counted. The sheet says which boxes there are. It does not say which ones live on the same machine.

Each way of sharing out the boxes among machines is a division of the set into groups. The number of possible divisions is called the Bell number. It is worked out from the earlier ones: fix one box, choose how many of the others do **not** live with it and divide those up.

$$ B_{n+1} = \sum_{k=0}^{n} \binom{n}{k} B_k, \qquad B_0 = 1 $$

| Your boxes in the drawing | Ways to divide them among machines |
|---|---|
| 3 | 5 |
| 4 | 15 |
| 5 | 52 |
| 6 | 203 |
| 7 | 877 |

The hire company has six boxes of its own. The same container diagram fits 203 arrangements, and each gives its own answer to the question "if one machine stops, what stops with it?". In practice, many are absurd: nobody puts the shop's tablet inside the server. Dozens remain.

The number is not a flaw in the sheet. It is the exact measure of what the sheet chose to keep quiet, and the reason the deployment drawing exists separately. Use it when someone says "but we already have the diagram" in a conversation about disaster recovery.

## What goes inside the box and on top of the arrow
The box asks for four things: name, type, technology and a short description. The arrow asks for a verb that agrees with its direction and, between containers, the protocol. These are recommendations of the notation guide, which also advises against the word "uses" on its own and asks for a key on every drawing [@c4notacao]. C4 imposes neither shape nor colour.

Each item answers a question that somebody would ask.

| Item | The question it saves |
|---|---|
| Type, in square brackets | "Is this a program, a database or a piece of one?" |
| Technology | "Who on the team can work on this?" |
| Description | "What stops working if this stops?" |
| Verb | "What does one ask of the other?" |
| Protocol | "Which port and which credential are part of this conversation?" |

**Direction needs an agreement.** The author accepts two conventions: the arrow as dependency ("reads from") or as flow of data ("sends to"). He asks only that the text match the arrowhead [@c4faqdiag]. The two give opposite arrows in a common case. The application reads from the database: by dependency, the arrow goes from the application to the database; by flow of data, it goes from the database to the application.

This has already happened in public. Nicacio and Petrillo took a drawing by Netflix, wrote the file that describes that system and generated the figure again with a program. The arrows came out **reversed** compared with the original [@nicacio2021, p. 4]. Both drawings were consistent with their own agreement. Nobody had said which one it was.

This lesson uses one rule only: the arrow leaves whoever **starts** the conversation. It has an advantage for on-call work. By following the arrows backwards, you find out who feels the fall of a piece.

**Each arrow is also a permission.** If Reminders has an arrow "reads returns" to the database, there is a credential that allows it. The list of arrows, read this way, becomes a list of what each piece needs to be able to do. Reminders reads; it does not write. The Portal has no arrow to the database, so it should not have its password. When the real permission is larger than the arrow, there is access to spare. When the arrow exists and the permission is nowhere to be found, somebody is using another piece's credential. Cutting access down to the size of the arrow is the subject of [aula:menorpriv].

## A sheet that a program can read
If the list is written down, a program can review it. The example below keeps the hire company in Python and does two things: it looks for incomplete labels, and it answers who may feel a piece stopping.

```python rodar
boxes = {
    "Portal": "JavaScript",
    "Counter": "Kotlin",
    "Application": "Python",
    "Reminders": "",
    "Database": "PostgreSQL",
    "Photos": "file store",
}
outside = {"Payments"}
arrows = [
    ("Portal", "sends booking", "HTTPS", "Application"),
    ("Counter", "records return", "HTTPS", "Application"),
    ("Application", "writes hire", "SQL", "Database"),
    ("Application", "stores photo", "HTTPS", "Photos"),
    ("Application", "uses", "HTTPS", "Payments"),
    ("Reminders", "reads returns", "", "Database"),
]
for name, technology in boxes.items():
    if not technology:
        print("technology missing in", name)
for source, verb, protocol, target in arrows:
    if verb in ("", "uses", "accesses"):
        print("vague verb:", source, "->", target)
    if not protocol:
        print("no protocol:", source, "->", target)


def feel_it(stopped):
    found, fresh = set(), {stopped}
    while fresh:
        fresh = {s for s, _, _, t in arrows if t in fresh}
        fresh -= found
        found |= fresh
    return sorted(found)


for piece in ("Database", "Photos", "Portal"):
    print("if it stops:", piece, "->", feel_it(piece) or "nobody")
```

The first part found three faults that nobody needs to hunt by eye: Reminders without a technology, one "uses" and one arrow without a protocol. The second answered that a stop in the database may reach four pieces, and that a stop in the photos may reach three. In Structurizr or another diagram-as-code tool, the idea is the same, in another notation.

```svg alt="The Database has stopped. Following the arrows backwards leads to Application, Reminders, Portal and Counter, in yellow. Photos stays out" legenda="Start at the Database, in red, and walk against the arrows. Yellow is who may feel the stop. Photos does not turn yellow: it starts no conversation with anyone."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><path d="M66 86L105.7 134.3" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M112 142L101.0 138.1L110.3 130.5z" fill="#facc15"/><path d="M200 86L173.0 133.3" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M168 142L167.8 130.3L178.2 136.3z" fill="#facc15"/><path d="M166 196L200.3 245.8" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M206 254L195.4 249.2L205.3 242.4z" fill="#facc15"/><path d="M334 86L265.9 246.8" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M262 256L260.4 244.5L271.4 249.1z" fill="#facc15"/><path d="M114 196L83.4 243.6" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M78 252L78.4 240.3L88.5 246.8z" fill="#a9bdd3"/><rect x="14" y="36" width="104" height="50" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="66.0" y="67" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Portal</text><rect x="148" y="36" width="104" height="50" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="200.0" y="67" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Counter</text><rect x="282" y="36" width="104" height="50" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="334.0" y="67" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Reminders</text><rect x="78" y="144" width="124" height="50" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="140.0" y="175" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Application</text><path d="M14 265v36a56.0 9 0 0 0 112 0v-36" fill="#173a30" stroke="#34d399" stroke-width="2"/><ellipse cx="70.0" cy="265" rx="56.0" ry="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="70" y="295" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Photos</text><path d="M170 265v36a58.0 9 0 0 0 116 0v-36" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><ellipse cx="228.0" cy="265" rx="58.0" ry="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="228" y="295" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Database</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="3s" repeatCount="indefinite" path="M206 254L166 196L66 86"/></circle><text x="392" y="206" font-size="15" text-anchor="end" fill="#facc15">the stop</text><text x="392" y="226" font-size="15" text-anchor="end" fill="#facc15">travels</text><text x="392" y="246" font-size="15" text-anchor="end" fill="#facc15">backwards</text></svg>
```

Why does the result say "may feel", and not "will stop"? Because there is a limit that can be proved.

::: teorema The drawing gives a ceiling for the damage
Suppose every conversation between pieces is drawn, with the arrow leaving whoever starts it, and that a piece can be affected by the stop of another only if it starts a conversation with it, directly or indirectly. Then every piece affected by the stop of $x$ is among those that reach $x$ by following the arrows.
:::
::: demonstracao
Take a piece $y$ affected by the stop of $x$. By hypothesis, there is a sequence $y = p_0, p_1, \dots, p_k = x$ in which each $p_i$ starts a conversation with $p_{i+1}$. Since every conversation is drawn, there is an arrow from each $p_i$ to $p_{i+1}$. So $y$ reaches $x$ by the arrows. $\blacksquare$
:::

The converse does not hold. The Portal reaches Photos, but a well-made application shows the tool without the photo and carries on. **The diagram says whom to investigate. It does not say who fell.** To know who really stops, you need the behaviour of each arrow: who waits, for how long, and what they do when the answer does not come.

The two hypotheses also fail in real life. A forgotten arrow brings down the ceiling. And there are paths that are not conversations: two pieces on the same machine, a certificate that expires for all of them, a shared table. That is why the deployment drawing exists, and why the next part deals with the drawing that has aged.

## A box can be too large or too small
The test of the two questions says whether something **can** be a box. It does not say whether that division helps. The study of Meta shows both extremes in the same company.

A platform that hosts machine learning models generated one service identifier per model. On an ordinary day, about 60% of the services observed came from it. Another piece, a training scheduler, appeared as one service only, with more than 270 thousand running copies [@huye2023, p. 423]. In the first case, one idea became thousands of names. In the second, one name hid a world.

The rule we draw from this, and it belongs to the lesson: **draw one box per role, and not per identifier**. A thousand functions generated from the same mould, with the same owner and the same way of failing, are one box with the note "one per customer". A single program that does four jobs, with four owners and four ways of failing, is a box whose description does not fit in one sentence. The first case is solved in the drawing. The second is a warning about the system.

## Is a language model a box?
Systems that call language models have brought new doubts to the same sheet. The test still works.

A supplier's model, reached over the network, is an external system: another organisation publishes and changes it. A model that your team hosts is a container. The collection of texts used in searches stores data, and is another one. The text of the instruction you send to the model lives inside the application and gets no box.

And the "agent"? Andreas Rausch and Stefan Wittek described three systems of that kind, made with industry, in an adaptation of C4. Agents appear at the component level. The container level holds the programs, the database and the model's server, with the protocol on each line [@rausch2026, p. 2-4]. The lesson they report matters to any system: by writing only the protocol on the line, they lost the information about **what** passed along it [@rausch2026, p. 5]. "HTTPS" says by which road. "Sends the contract to be summarised" says what. In a system that sends customers' text outside the company, the second sentence is the one the privacy team looks for.

## When there are forty boxes
With seven boxes, one sheet will do. With forty, the same sheet becomes a tangle that nobody opens. The author of C4 warns that a larger canvas does not solve it, because the effort of reading grows with it, and proposes splitting into several drawings at the same level, each with one focus [@c4faq].

His example is a system with eight services. Instead of one figure with all eight, eight figures: each puts one service in the middle and shows who talks to it and whom it talks to. The loss is stated too: the view of the whole disappears [@c4faq].

In practice, three cuts work. The advice on when to use each belongs to this lesson.

| Cut | Shows | Good for |
|---|---|---|
| One piece and its neighbours | One box in the centre and the arrows in and out of it | On-call work and whoever is about to change that piece |
| One journey | The boxes that a booking crosses | A conversation with product, and the study of delay |
| One named group | A pair of application and database as a closed frame | An overview with ten frames |

What makes this workable is the list. If each figure is drawn by hand, forty figures are forty things to correct. If they all come out of the same file, renaming a box renames it in all of them. The program in "A sheet that a program can read" already has what is needed: "neighbours of X" is a filter over the list of arrows.

Beware of one tempting cut: removing the "less important" arrows from the figure without saying so. The ceiling we proved depends on every conversation being drawn. If the figure is partial, write it in the title: "containers for booking; conversations with Reminders are not shown".

## The app in people's pockets has many versions
The Counter and the Portal sit on the same kind of row in the table, and behave in opposite ways on the day of a change. The Portal arrives new at every visit. The installed app changes when the person updates it, and some people go months without updating.

The drawing shows one box. In execution, there is today's version, last month's and the one on a tablet forgotten in a drawer at the second shop, all talking to the same application. The box is not wrong. A note is missing from the description: "old versions remain in use". That sentence changes the decision of whoever is thinking of deleting a field from the response. How to change with two versions live is the subject of [aula:expandir].

The same holds, on a smaller scale, for any piece with several copies replaced bit by bit. During the change, two versions of the Hire Application serve together for a few minutes. **A box is a role that something fulfils, and not a copy.**

## The edge of the system is a decision about people
The dashed rectangle around the boxes says "this is ours". The guide defines a software system by the team: something that one team builds, owns, answers for and can see inside. Often the edge of the system is the edge of the team [@c4sistema].

One consequence surprises people who work with microservices. While a single team looks after everything, each service appears as a group of containers inside the same edge, usually the application and its database. When each service gets a team, the guide starts to treat it as a system of its own, with its own drawing [@c4micro]. The lesson [aula:lentes] follows that change. For this one, keep the rule: do not look for the "microservice" box in the container diagram. It does not exist. There is a pair of boxes, and the pair may get a named frame.

The edge also decides which details you have the right to show. Inside it, you know the technology. Outside, you often only suppose. Drawing the inside of another team's system is publishing a guess dressed as a fact.

### The box that failed the test had three people in it
The rule of the two questions sometimes takes off the wall a box in which someone works. This scene is a composite and fictional.

At Rádio Maré Alta, a radio station, a drawing with four boxes has been on the wall for two years: Schedule, Archive, Adverts and Database. Micaela applies the test. Schedule starts and stops. Archive and Database keep what must not vanish. **Adverts** is a module inside the same program as Schedule: it does not start alone or fall alone. It becomes a component and leaves the sheet.

Nivaldo looks after Adverts, with two other people. He looks at the new version and asks, quietly:

"And us, where are we?"

Micaela gives the answer any careful person would: "this changes nothing in your work". Nivaldo does not argue. The following week he turns up with a technical proposal: split Adverts into a service of its own, "to isolate failures".

### Three explanations, and only one is technical
**The failure exists.** In one year, two defects in Adverts took the station off the air. Splitting would have isolated both. The proposal deserves a sum.

**The box was a badge.** Visitors to the station read the wall. Without a box, three people vanish from the only figure everybody knows. Adam Grant, Justin Berg and Daniel Cable studied something close by, job titles. In a health service, those who created a title that expressed their own value reported less exhaustion five weeks later, and the two comparison groups did not [@grant2014]. A title is not a box in a diagram. The study only helps us to take one idea seriously: the name under which work appears affects the person who does it.

**The box was worth money.** Micaela finds this one out only by asking. Last year, the people department set the "system lead" pay band from the drawing on the wall. Without a box, Nivaldo may lose the band at the next review.

Before she knew this, Micaela had thought of attachment. It is the wrong reading and the one closest to hand. Graham Brown and colleagues saw why it is dangerous. Where there is trust, people defend their territory less. When someone defends it all the same, colleagues judge that person more harshly [@brown2013]. In a team that gets on well, then, Nivaldo has more reason not to tell the truth and to wrap it in "isolate failures". We read the abstracts of both studies.

### What splitting would cost
Nivaldo and Micaela do the sum together. Splitting takes 120 hours, and keeping one more release takes 6 hours a month: 192 hours in the first year. Last year's two defects took 14 hours of repair, added together, and 50 minutes of silence on air. An automatic test before release would have caught both, for some 20 hours of work. The numbers are invented, and the conclusion holds only for them: today, splitting is expensive for what it solves.

Micaela could **give the box back**. She would buy peace, and on the next night on call someone would try to restart Adverts alone. She could **remove it and move on**, with the rule on her side, and lose the trust of those who know that code. She chooses to **separate the two questions the wall was answering at once**. The container sheet says what runs. Beside it, the same size, a table says who looks after what, and Adverts is there, with three names and what stops if the module fails.

That leaves the money, which is not hers. Micaela writes to the people department, copying Nivaldo: "the drawing changed for a technical reason; his responsibility has not changed; I ask that the pay band not use this drawing as evidence". The answer takes a month. During that month Nivaldo does not know, and Micaela cannot promise him anything either.

::: exercicio Give the news before the wall does
You are about to remove the box "Reports" from the sheet, looked after by Selma for six years, because it is a library inside another program. Write the message to her, in up to five sentences, before publishing.
:::
::: solucao
One version: "Selma, in the next version of the container sheet, Reports will no longer be a box, because it runs inside Billing and does not start or stop alone. Your work and your responsibility stay the same, and will appear in the 'who looks after what' table on the same page. Does any decision use the box today, such as access, on-call duty, job level or budget? If so, I will settle it with whoever decides before publishing on Friday. And if I got the criterion wrong, show me where."

**Marking, from 0 to 5.** Tells her before publishing and gives the technical reason in one sentence (1). Says where her work will appear (1). Asks what else depends on the box (2). Does not promise a level or a job that is not yours to give (1). "This changes nothing" loses a mark: you do not know that yet.
:::

**One step up.** Before changing a drawing that many people see, a principal asks what else has been hung on it. The director of the station has a bigger problem than Nivaldo. As long as the pay band depends on appearing as a box, every module will have a good technical reason to become a service. She approved that rule because it was objective and quick to apply. In two years, the system would have taken the shape of the payroll.

## The modular monolith shows what the test is for
The first pass said that the modules of a modular monolith are components. Ruoyu Su and Xiaozhou Li summarised 64 pieces of industry writing about that style and found descriptions that do not agree with each other. One list of characteristics says the application works as **one** process. In the same list, modules may be deployed autonomously, and each may run on a dedicated virtual machine [@su2024mod, p. 2].

The statements cannot all hold at once for the same system. The container test separates the cases in seconds. Do all the modules start and stop together? One box, whatever name the team gives it. Does one module run on another machine, with its own process? It is another box, even if the slides say "monolith". What a module gains from good boundaries inside, without leaving the process, is in [aula:modular].

That is the service a narrow definition provides: it neither praises nor condemns the style. It stops two people from saying the same word and paying different bills.

# quebre
## Five boxes that became one: the Istio case
At the hire company, three boxes never really existed. At Istio, five did exist, were operated by many people and stopped being worth it.

Istio is an open-source program that looks after traffic between services. The part in command, the control plane, was born with five microservices: traffic configuration, identity, validation, injection and a fifth, which applied policies and collected measurements. The account published in *IEEE Software* was written by Nabor Mendonça, of the University of Fortaleza in Brazil, with three people from Google linked to the project [@mendonca2021, p. 18-19, 21].

The feedback from users was hard. The promised gains were publishing and scaling each part separately, and isolating security. In most installations, a single team installed and operated the five pieces, always together. Almost all of the machine cost came from one function, so scaling the others separately was worth little. And the pieces had powers so alike that breaking into one was equivalent to breaking into any other [@mendonca2021, p. 19].

Less than three years after the launch, four of the five became a single program, istiod. The fifth was removed, and its work moved to another part of the system [@mendonca2021, p. 18-19].

```svg alt="Above, five separate boxes: Pilot, Citadel, Galley, Injector and Mixer. Below, one istiod box with four dashed parts inside" legenda="A solid border is something you start and stop; dashed is an inner division. The names stayed and the number of things to operate fell. Drawn for this lesson from the account by Mendonça and colleagues."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="20" y="26" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">before: five things to run</text><rect x="12" y="42" width="70" height="48" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="47" y="71" font-size="15" text-anchor="middle" fill="#e6edf3">Pilot</text><rect x="88" y="42" width="70" height="48" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="123" y="71" font-size="15" text-anchor="middle" fill="#e6edf3">Citadel</text><rect x="164" y="42" width="70" height="48" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="199" y="71" font-size="15" text-anchor="middle" fill="#e6edf3">Galley</text><rect x="240" y="42" width="70" height="48" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="275" y="71" font-size="15" text-anchor="middle" fill="#e6edf3">Injector</text><rect x="316" y="42" width="70" height="48" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="351" y="71" font-size="15" text-anchor="middle" fill="#e6edf3">Mixer</text><path d="M200 102v26" stroke="#a9b7c6" stroke-width="3"/><path d="M200 138l-8 -12h16z" fill="#a9b7c6"/><text x="20" y="168" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">after: one</text><rect x="12" y="182" width="376" height="92" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="26" y="204" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">istiod</text><rect x="24" y="216" width="82" height="44" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="65" y="243" font-size="15" text-anchor="middle" fill="#e6edf3">Pilot</text><rect x="114" y="216" width="82" height="44" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="155" y="243" font-size="15" text-anchor="middle" fill="#e6edf3">Citadel</text><rect x="204" y="216" width="82" height="44" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="245" y="243" font-size="15" text-anchor="middle" fill="#e6edf3">Galley</text><rect x="294" y="216" width="82" height="44" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="335" y="243" font-size="15" text-anchor="middle" fill="#e6edf3">Injector</text><text x="200" y="300" font-size="15" text-anchor="middle" fill="#a9b7c6">dashed: a part inside</text><text x="200" y="321" font-size="15" text-anchor="middle" fill="#a9b7c6">the work of Mixer moved to the proxies</text></svg>
```

The most useful detail for this lesson comes near the end of the account. Inside, the logical separation continued, and each capability kept its own interface [@mendonca2021, p. 19]. In C4: five containers became one, and the names went to the component drawing. **Nothing important lost its name. What changed is what has to be switched on.**

The team also says why it went wrong. It confused its own experience of operating with that of the people who would install the program [@mendonca2021, p. 20]. It is Sônia's question put to the wrong person. "Which of these can I restart?" depends on who "I" is.

::: limite What this case does not prove
It is an account by those who made the decision, published after it worked in the view of those who write. It gives no before-and-after measurement. And the program is installed by customers, a situation in which the authors themselves say that many pieces hurt more. A bank that operates its own system, with ten teams, may arrive at the opposite.
:::

## Three others that went back, and how much to believe
Ruoyu Su, Xiaozhou Li and Davide Taibi searched papers and industry writing for organisations that left microservices and returned to a single application. They selected 32 texts and found four cases: Istio, the video monitoring at Prime Video, Segment and InVision [@su2024voltar].

The reasons repeat: cost, complexity, difficulty of scaling, performance and team organisation. At Prime Video, the company claimed a cut of more than 90% in the infrastructure cost of that service [@su2024voltar]. The number travels widely, nearly always without three warnings. It is claimed by the company itself. It holds for an internal tool, and not for the whole of Prime Video. And part of the spending came from the way images passed between the pieces, which another design with several boxes might also have corrected. The last warning is a reading of this lesson.

Four cases in 32 texts also say something about the other side. They do not tell us how many organisations split and were satisfied. Those who go back write about it. Those who are doing well usually do not.

## What a line between two boxes costs
In the drawing, splitting is ruling a line. In the machine, a call that was internal starts to cross the network, with data packed on the way out and on the way back. You can see the price in a study that passed through the halfway house.

Diogo Faustino and colleagues, in Lisbon, took a literature system from a monolith to a modular monolith and from there to microservices. They measured the mean response time of four functions, executed 50 times in sequence, with two amounts of data [@faustino2022, p. 7]. One of them, the source listing:

| Version | Application boxes | 100 fragments | 720 fragments |
|---|---|---|---|
| Monolith | 1 | 17 ms | 61 ms |
| Modular monolith | 1 | 22 ms | 629 ms |
| Microservices | several | 438 ms | 4,317 ms |

```svg alt="Three bars: monolith 17 milliseconds, modular monolith 22, microservices 438" legenda="Length is mean time. The first two versions have one application box; the third has several. With 720 fragments the picture changes: 61, 629 and 4,317. Data from Faustino and colleagues, one academic system."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="20" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">source listing, 100 fragments</text><text x="20" y="64" font-size="15" text-anchor="start" fill="#e6edf3">monolith</text><rect x="20" y="72" width="10.9" height="22" rx="3" fill="#34d399"/><text x="38.8675799086758" y="89" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">17 ms</text><text x="20" y="126" font-size="15" text-anchor="start" fill="#e6edf3">modular monolith</text><rect x="20" y="134" width="14.1" height="22" rx="3" fill="#6aaeff"/><text x="42.06392694063927" y="151" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">22 ms</text><text x="20" y="188" font-size="15" text-anchor="start" fill="#e6edf3">microservices</text><rect x="20" y="196" width="280.0" height="22" rx="3" fill="#fb8b8b"/><text x="308.0" y="213" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">438 ms</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">mean response time</text></svg>
```

The quick reading would be "the network costs twenty times more". The table does not allow it. With more data, **the modular monolith was already ten times slower**, with no network at all, because the modules started to exchange copies of data instead of linked objects. The boundary cost something before the line did. The line then cost more. And in the function that did not depend on the number of fragments, the difference was much smaller: from 29 to 155 ms, in the smaller scenario [@faustino2022, p. 7].

Grzegorz Blinowski and colleagues reached a compatible result by another road. They built the same application in four versions. On a single machine, the single version served more requests than the split one. The difference was small in the function that computed a lot. In the light function, the single version served more than twice as many in .NET and 1.37 times as many in Java, because passing the request along cost almost as much as the work [@blinowski2022, p. 20364-20365]. In the cloud tests, with the entry point on another machine, that difference was no longer noticeable [@blinowski2022, p. 20368]. This suggests a rule of thumb, which belongs to this lesson: **the smaller the work done on the other side, the dearer the line**. Both measurements are of test applications or an academic system, and neither predicts your number.

## Storing inside the wrong box
The confusion between the two meanings of container has a version that loses data. A person hears that "the database is a container", which is true in C4. They then start the database in a Docker container, with no external volume. It works for weeks. One day somebody replaces the container with a new version, which is the recommended procedure for that kind of piece [@nist190, p. 4], and the data leaves with the old one.

The drawing can give a warning without growing. In the database box, write the technology and where the data lives: "managed PostgreSQL", "PostgreSQL with its own volume". It takes a few words. The rest belongs to the deployment drawing.

## The drawing ages, and each source of truth is half blind
The official guide says that the container diagram changes slowly, except in systems with many microservices or functions [@c4faqdiag]. In a company such as Meta, services are born and retired every day [@huye2023, p. 423]. At the hire company, one new piece a year is already news. The pace varies, and the problem is the same: nobody tells the drawing.

The alternative is to take the drawing from something that does not lie. There are three sources, and each has a blind spot.

| Where to take it from | What it sees | What it does not see |
|---|---|---|
| The file that describes the deployment | The declared pieces and what they depend on to start | Conversations nobody declared, and pieces created by hand |
| Traffic and logs from the running system | Who really talked to whom | Who did not talk during the observation |
| Source code | The calls that may happen | Addresses that exist only in configuration |

The third column is, in good part, an inference of this lesson. Some pieces have a source. Tomas Cerny and colleagues reviewed the reconstruction techniques and concluded that the tools for microservices lean more on execution, while the analysis of code was still poorly developed in 2022 [@cerny2022]. The C4 guide suggests logs and traces of execution as a source for drawing containers [@c4faqdiag].

In Brazil, Alcides Mignoso e Silva, in a master's dissertation at the Federal University of São Carlos, built a real-time dependency map for Kubernetes without touching the applications: the tool watches the network and counts connections. He reports the limits of his own measurement. He used a single window of five minutes and warns that smaller or larger windows could change the graph [@silva2025, p. 91]. Apply that to Reminders at the hire company. The job runs once a night. A map made at ten in the morning, with a five-minute window, swears that it does not exist.

::: exemplo An agreement that fits a small team
The drawing lives in a text file, next to the code. Every change that creates, removes or rewires a box brings the change in the file, in the same review. Once a quarter, somebody compares the file with what is live and with a whole week of traffic. A difference becomes a question, and not an automatic correction: sometimes the one that is wrong is the system.
:::

## The program that draws for you
Marco De Luca and colleagues tested a process in which a language model reads a repository and writes the architecture documentation, with a section on containers. Twenty-two people assessed the text generated for repositories they had worked on. The overall assessment was good. The most cited defect, with 32 mentions, was the drawing: incomplete, confusing or wrong. The deployment view came second [@deluca2026, p. 1, 9].

That agrees with everything we have seen. The repository shows folders, and the model falls for the folder shortcut. What runs separately, what shares a server and who looks after each piece usually live outside the code. Use the automatic draft as a list of candidates, and pass each name through the two questions.

## When this is not the right sheet
The author of C4 says what it was designed for: systems made to measure, in any language and in any place. He acknowledges two cases in which the model serves less well. One is software embedded in equipment. The other is a solution born of a ready-made product with a lot of configuration, and he names SAP and Salesforce. Even there, the first two drawings may help [@c4faq].

Add three everyday situations, which are a reading of this lesson.

- **One program and one database, and nothing else.** Two boxes and an arrow fit in one sentence of the project's introduction file. Draw when the third piece appears.
- **The question is "in what order?".** Whoever is investigating a booking that vanished needs the sequence of steps. The right drawing is the dynamic one, in [aula:c4din].
- **The question is "who decides this?".** No box answers it. The conversation is about owners and roles, and a technical drawing on the table usually delays it.

A comparison made in Brazil helps us not to treat C4 as the only answer. Leonardo Barreto, at the Federal University of Amazonas, compared C4 with the 4+1 model in an agile setting. The abstract of the dissertation reports no significant difference in the correctness of the documentation produced [@barreto2024]. The name of the method decides less than the care of whoever uses it.

## What the sheet keeps quiet about, and who pays for the silence
A clean drawing can give too much comfort. Three silences hurt people who were not in the room.

**People's data.** The hire company's database stores names, identity documents and addresses. The box says only "stores contracts and customers". Brazil's General Data Protection Law, the LGPD, requires those who process personal data to keep a record of the operations they carry out [@lgpd, art. 37]. The list of boxes that store is a good start for that record, because it makes you look at the photo store and at the job that reads telephone numbers as well. It is not the record. Purpose, legal basis, retention period and other information that the person in charge will ask for are missing.

**The work of whoever operates.** "One more box" sounds cheap to someone who draws and does not answer the phone. Invite whoever is on call to the conversation in which the box is born. In the first pass, it was Sônia's question that settled the board.

**The map in the wrong hands.** Technologies, protocols and the path to the database help those who defend and those who attack. Exact version, address and credential do not belong in this drawing. Decide who may see the sheet with the same care you give the code.

# agora
## Fifty minutes for the first sheet
A script for a team that has never made its own. The times are a suggestion of this lesson.

1. **Ten minutes, in silence.** Each person writes the names of the system's pieces on slips of paper, without talking. The differences between the lists are the material of the meeting.
2. **Fifteen minutes, two questions.** Pass each slip through "does it start and stop on its own?" and "does it store what cannot vanish?". Whoever is on call answers first. Anything that gets two "no"s goes to a corner called "inside some box".
3. **Ten minutes, one sentence per box.** Write what it does. If the sentence needs "and also" twice, make a note. It is a subject for another day.
4. **Ten minutes, arrows aloud.** "The Portal sends a booking to the Application over HTTPS." An arrow that nobody can read leaves the board.
5. **Five minutes, the stop test.** Choose a box and follow the arrows backwards. Ask whoever operates it: "is that what happened last time?".

The fifth step is the only one that checks the sheet against reality. Do not cut it.

## Exercises
::: exercicio 1. Count the boxes
A community library has: a site with finished pages, written in PHP; the same code executed at night to work out late returns; a spreadsheet on a shared disk, with the donations; a MySQL database; and a code library that generates barcodes. How many containers?
:::
::: solucao
Four. The site is one: the browser only displays finished pages. The nightly execution is another, because it starts, ends and fails separately, even though it is the same code. The database is the third. The spreadsheet is the fourth: a file on a shared disk is a place that stores data, and losing the donations would be serious. The barcode library travels inside the site.

The spreadsheet is the one most often forgotten, because nobody calls it a system.
:::

::: exercicio 2. Three drawings for two arrangements
Two services, Bookings and Deliveries, share a PostgreSQL server. In arrangement A, both use the same schema. In arrangement B, each has its own. Draw the two container diagrams in words. Which on-call question does neither of them answer?
:::
::: solucao
A: three boxes, Bookings, Deliveries and "Shop Database", with two arrows arriving at the database. B: four boxes, each service with its own database, and one arrow in each pair.

Neither answers "if the database server falls, who stops?". In A, the drawing suggests the right answer by accident. In B, it suggests that the two are independent, and they are not. The answer lives in the deployment drawing or in one line of footer.
:::

::: exercicio 3. Does the new box help?
Bookings work without a defect for 99.8% of the time and billing for 99.0%. The network between processes, for 99.95%. Failures are independent. Work out the fraction for which bookings work (a) with everything together, (b) in separate boxes without waiting and (c) in separate boxes, with bookings calling billing and waiting. Which is the decision that matters?
:::
::: solucao
(a) 0.998 × 0.990 = 0.98802, or 98.80%. (b) 0.998, or 99.80%. (c) 0.998 × 0.990 × 0.9995 = 0.98753, or 98.75%.

Splitting without waiting cuts the downtime by a factor of six: from 1.20% to 0.20%. Splitting with waiting makes it slightly worse. The decision that matters is whether bookings need the answer from billing in order to continue. The number of boxes is a consequence.
:::

::: exercicio 4. Prove it or knock it down
"If I conclude from the diagram that piece $y$ does not reach piece $x$, then the stop of $x$ does not affect $y$." Under what conditions is the sentence true? Give a realistic counterexample.
:::
::: solucao
It is the contrapositive of the ceiling theorem, and holds under the same two hypotheses: every conversation is drawn, and the effect travels only along conversations that were started.

A counterexample with a complete drawing: Counter and Reminders do not reach each other. But the Application, which serves the Counter, runs on the same machine as Reminders. Reminders gets stuck in a loop, stops sending notices and takes all the memory. The Counter stops. The effect travelled through the machine, which is not a conversation. The second hypothesis failed.

A counterexample with the first hypothesis: the nightly job reads a file that the application writes, and nobody drew the file.
:::

::: exercicio 5. Repair it without seeing the code
You are given a diagram with these boxes: "API", "Rules", "Utilities", "Kubernetes", "PostgreSQL" and "Customers (table)". The arrows say "uses". What do you ask before touching it, and what do you expect to be left?
:::
::: solucao
Questions: does "Rules" start on its own or live inside the "API"? Is "Utilities" a library? Is "PostgreSQL" the server or the schema that holds the table? What does the "API" ask of the database?

The most likely outcome is two boxes: the application, with a name that says what it does, and the database. "Kubernetes" is where the application runs and goes to deployment. "Customers" is a table inside the database. The drawing mixed four levels: component, library, infrastructure and table. Repairing mixed levels is the subject of [aula:diagramaruim].

What is not allowed is deleting before asking. "Rules" may really be a separate service, with a bad name.
:::

::: exercicio 6. Read the study with care
A colleague states: "an experiment proved that a container diagram raises correct answers by 41%". They mean the study by Schneider and colleagues. Point out three problems in the sentence and write a version you could defend.
:::
::: solucao
First, the drawing tested was a dataflow diagram with security notes, linked to the code. Second, the 41% is the relative difference between means: 4.79 and 6.75, out of 9 points. Third, "proved" is too much for 24 students, two systems and one kind of task.

A version you could defend: "in an experiment with 24 master's students, those who had a correct diagram linked to the code gave better answers to questions about two systems they did not know. It is reasonable to expect something similar from a well-kept container diagram, but that was not tested there".
:::

::: exercicio 7. The ten-in-the-morning map
A tool that watches the network drew the hire company without Reminders and with a conversation nobody recognises: from the Application to an outside address. Someone proposes deleting Reminders from the official drawing. What do you do with each difference?
:::
::: solucao
Reminders: check the time of the job. If the observation lasted five minutes in the morning, the absence says nothing. Widen it to a whole day. If it still does not appear, the news is different: the job stopped running, and nobody noticed.

The unknown address: treat it as a security question before treating it as a drawing. It may be a library that sends statistics, a forgotten service or something worse. Draw it or block it only after you know what it is.

In both cases, the difference between the map and the sheet produced a better question than either of them alone.
:::

## A qualifying case: the clinic with two truths
::: exercicio 8. A case with more than one defensible answer
Vila Nova Clinic is fictional. The system has one application with four modules (appointments, records, invoicing and reports), one database and one store of image exams. Two teams of five people publish the same application once a week.

The facts: reports uses a heavy program, which has already brought down appointments three times this half-year. Appointments and records exchange data at every click. Invoicing talks to eight insurers and changes every month. The contract with the city's health network requires a list of where patient data is held. Management wants "four microservices by December", because a supplier drew it that way. The current diagram, made by that supplier, already shows four containers.

Deliver: (a) today's diagram, as a list; (b) a proposal with at most one new box; (c) what your proposal does not solve; (d) one fact that would make you change your mind.
:::
::: solucao
**(a)** Today there are three containers, and not four: the application, the database and the exam store. The supplier's drawing shows a wish, without saying it is one. The first correction is the title: "proposal" or "today".

**(b)** The strongest proposal splits off **reports**. It is the module with a proven defect that brings down the others, it needs a different kind of machine, and it can take the request and answer later. If appointments do not wait for the report, the gain is that of case 2 of the theorem.

Splitting off **invoicing** can also be defended, on the pace of change. But publishing the whole application more often may solve the pace without a new box, and no fact says that invoicing brings anyone down.

Splitting **appointments and records** is the worst option with these data. They talk at every click, and every click would become a crossing of the network.

**(c)** The proposal leaves the two teams in the same release. It leaves the database as a single point. And if reports goes on reading the records tables, there is a new arrow to the same database and a coupling that the drawing shows and nobody has solved.

**(d)** Acceptable examples: finding out that the heavy program can have its memory limited inside the application, which would remove the reason for the split; or the arrival of a third team dedicated to insurers.

**Marking criteria.** Up to 2 points for telling today from proposal. Up to 3 for tying the new box to a fact of the case, and not to a style. Up to 2 for saying who waits for whom. Up to 2 for listing the two places with patient data, **the database and the exam store**, and noticing that a separate reports service receives it too. Up to 1 for the fact that would change the decision. Someone who defends the four services can earn a high mark if they show who operates each one and what they do about the conversation at every click.
:::

## A research project that fits in one semester
**Question.** Do people with the same system in their hands draw the same boxes after learning the test of the two questions?

**Method.** Choose three open-source systems with a deployment file. Recruit 30 people with development experience. Half receive the official definition. The other half receive the definition and the test of the two questions, with one example. Each person lists the containers of the three systems, in random order.

**Measure.** The agreement between people in each group, piece by piece, with an index that discounts chance, and the distance to a list made beforehand by two specialists. Record the time as well.

**Threats.** The specialists may have learned the test from the researchers, which favours one group. Three systems are few for generalising. Those who take part know they are being assessed and think more than they would in routine work.

**What would already help.** Even with no difference between the groups, the study would show **on which pieces** people disagree. Queues, scheduled jobs and schemas are our bets.

# lembrar
## What is firm, what is custom and what is a bet
| Statement | Status |
|---|---|
| A container is an application or stored data; libraries and modules typically are not | Definition by the author of the model [@c4container] |
| One box per process, regardless of who draws | Proved here, if each part lives in one kind of process only |
| The new box protects only those who do not wait for it | Proved here, with independent failures |
| The drawing gives a ceiling for who feels a stop | Proved here, if nothing is missing from the drawing |
| A correct diagram helps those who do not know the system | One experiment with students and another kind of diagram [@schneider2024] |
| The arrow leaves whoever starts the conversation | Custom. The guide also accepts flow of data [@c4faqdiag] |
| Queue, scheduled job and cache as boxes of their own | The queue is in the guide [@c4filas]. The other two are a useful convention |
| A container diagram improves the team's work | A bet. We did not find, in this search, a study with a comparison group |

## The debate: draw by hand or extract from what runs?
On one side, those who defend the drawing written by people. It states the **intention**: the box that does not exist yet, the arrow that should not exist. A map extracted from the network shows two applications talking to the same database and does not know that this was a mistake.

On the other, those who defend the extracted drawing. It states the **fact**, and nobody has to remember to update it. Spotify generates its drawings from the metadata in its catalogue and describes the result with care: they stay up to date with the **intended** design, as expressed in the metadata [@spotify2022]. Even the automatic drawing, there, starts from something a person declared.

The position of this lesson is that the two answer different questions, and that the value lies in comparing them. A sheet that is never set against what runs becomes a memory. A map that is never set against the intention becomes an inventory. What would change this position: a study showing that teams with only the extracted map decide as well as teams with both.

## Open problems
::: aberto How far do people agree about the boxes?
The definition looks clear, and Nicacio and Petrillo found ambiguity in all twenty drawings they looked at [@nicacio2021]. The sample was informal, and the drawings were not C4. What is missing is a measure of agreement between trained people. The project in the previous part is a start.
:::

::: aberto Does the extracted drawing find degradation?
Cerny and colleagues concluded that the tools show the calls between services well, but do not support the investigation of how the architecture worsens over time [@cerny2022]. One path: keep the list of boxes and arrows every week, for two years, and see whether certain signs, such as two services in the same schema, appear before incidents. The main threat is that teams with more incidents also keep better records.
:::

::: aberto Can a language model tell a box from a folder?
De Luca and colleagues show that drawings are the weakest part of the generated documentation [@deluca2026]. They do not separate, in the result we read, how much of the error is confusing a module with a container. It could be tested with repositories whose deployment file is hidden from the model and used later as the answer key.
:::

## Take this to work on Monday
- Choose the sheet your team already has and ask of each box: "can I restart this alone?" and "does this store something that cannot vanish?".
- Look for the file, the spreadsheet or the scheduled job that nobody drew. There nearly always is one.
- Replace one "uses" with a verb. If the verb does not come, ask whether the arrow exists.
- Write in the title whether the sheet shows **today** or a **proposal**.
- Before asking for a new box, complete the sentence: "with it, this part stops waiting for that one". Without that sentence, the gain is in organisation, and an inner division may deliver it for less.
