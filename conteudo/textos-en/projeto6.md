# ideia
## The screen is a function of the data, and this can be proved
The first pass said that the screen is born from the state. Taken seriously, the sentence is mathematics: there is a function that receives the state and returns what you see. Same state, same screen. Nothing else enters the sum.

::: definicao Derived screen
Let $s$ be the state (phase, class and filter) and $f$ the function that draws. The screen is derived when, at every moment, what you see is exactly $f(s)$. Everything that can be calculated from $s$ stays out of $s$.
:::

The second sentence of the definition is the one most often disobeyed. Storing "how many have 3 absences or more" looks harmless. The program below does it both ways.

```js rodar
let group = [{ name: "Iara", absences: 0 },
  { name: "Davi", absences: 4 }, { name: "Bia", absences: 3 }];
const flagged = (g) => g.filter((p) => p.absences >= 3).length;

let stored = flagged(group);   // copy made once
const mark = (name) => {
  group = group.map((p) =>
    p.name === name ? { ...p, absences: p.absences + 1 } : p);
};

for (let day = 1; day <= 3; day++) mark("Iara");
console.log("stored count:    ", stored);
console.log("calculated count:", flagged(group));
```

The stored one stayed at 2, and the screen would say that Iara is doing well. Nobody wrote a wrong line. A line was missing, in a place nobody remembered.

::: teorema A derived screen does not disagree with the data
If every change in the program alters only $s$ and then redraws with $f$, then, after any sequence of changes, the screen is $f(s)$.
:::

::: demonstracao
By induction on the number of changes. At the start, the screen was drawn with $f$ from the initial state. Suppose that after $k$ changes the screen is $f(s_k)$. The next change produces $s_{k+1}$ and calls $f$, which replaces the screen with $f(s_{k+1})$. No piece of the old screen is left, because the drawing replaces everything.
:::

The last sentence of the proof is the assumption that breaks in practice. Replacing everything also erases what the screen had and the state did not: **where the focus was**, the scroll position, the half-written text in a field. These are pieces of state that live in the browser. People who use a mouse hardly notice the loss. People who use a keyboard go back to the top of the page at every click.

## Three different questions that look like one
"Which filter is better, the checkbox or the round tag?" This question uses up hours of meetings because it joins three.

::: definicao Floor, measure and taste
**Floor:** is anyone locked out? The answer is yes or no, and one case is enough to answer yes. **Measure:** do people finish the task faster, or with fewer mistakes? The answer is a number, with uncertainty. **Taste:** which one suits the school's identity better? The answer is a choice, and somebody has to make it.
:::

The order matters. The floor comes first, and whatever does not pass it leaves the table. Among the options that pass, you measure what is worth the trouble of measuring. In what remains, taste decides, and **it is legitimate that it does**. The most common mistake in a technical team is to treat other people's taste as a whim and its own as engineering.

## Five people, and one of them is not in the room
Escola Lume is fictional, and so are the people.

| Who | What they do | What they are protecting this week |
|---|---|---|
| **Renan** | builds the dashboard; works alongside you, the reader of this lesson | delivering something that will not have to be redone |
| **Ítalo** | looks after the visual design; spent three weeks on the new identity | his work not turning into a grey form |
| **Dalva** | school secretary; marks about two hundred absences a morning, almost entirely with the keyboard | finishing before nine |
| **Celeste** | head of the school; presents the dashboard to the board on Thursday | the board trusting the school |
| **Samuel** | Davi's father; uses a screen reader on his phone | knowing about his son's absences without asking someone else to read them |

Samuel was not invited to any meeting. Nobody excluded him on purpose. His name came up because Dalva remarked, over coffee: "Davi's father rings every week. He says the site doesn't talk to him."

On Tuesday, Ítalo replaced the checkbox with a clickable tag, made with a `<span>`. Renan said that it did not work with the keyboard. The answer came in front of Celeste:

"Nobody here uses a screen reader. And the presentation is on Thursday."

Both sentences are true. The first is true **because** of who was in the room. Hold on to the scene: it is the subject of this lesson as much as the code is. Your question is not "who is right?". It is: what does Renan say, to whom, with what evidence, and what does he accept losing?

# imagine
## The office board gets the question right and hides the audience
The image of the board on the door is right about the main thing: the same information has to arrive by different paths. It misleads in three places.

- **The board is seen by whoever walks past.** A dashboard on the web is seen by whoever has the address, at home, on the bus, on a projector. A child's name beside the word "attention" changes its meaning in each of those places.
- **The board is the same for everyone.** The page is assembled on each person's device, with the text size, contrast, zoom and voice that they chose. The designer proposes. The person using it finishes the design.
- **The board is too high, and everybody can see that.** A barrier on the screen does not show itself to people who never bump into it. That is why it lasts.

# preveja
## Two clicks and one refusal
Dalva marks an absence for Bia and, half a second later, for Davi. The screen raises both at once, as "confirming". The service accepts Davi's and refuses Bia's, who had a doctor's note. Compare three ways of undoing. How many absences does each one show at the end?

```js rodar
const base = { Davi: 4, Bia: 3 };

// 1. keep the earlier screen and go back to it
let screen = { ...base };
const beforeBia = { ...screen };
screen.Bia += 1;
screen.Davi += 1;
screen = beforeBia;                      // Bia was refused
console.log("back to the snapshot:", screen);

// 2. take 1 away from the current value
screen = { ...base };
screen.Bia += 1;
screen.Davi += 1;
screen.Bia -= 1;                         // Bia was refused
console.log("take 1 away:         ", screen);

// 3. keep the pending ones and calculate
let pending = ["Bia", "Davi"];
const show = (b, p) => p.reduce(
  (t, name) => ({ ...t, [name]: t[name] + 1 }), b);
pending = pending.filter((n) => n !== "Bia");
console.log("base + pending:      ", show(base, pending));
```

Going back to the snapshot erased Davi's absence, which nobody refused. The snapshot came from a world in which the second click did not yet exist. The other two reach the same place, and the next part shows why the third is the safest.

## What those who know predict about those who don't
Renan wrote to Celeste: "The span isn't focusable, has no role or state, so it fails on keyboard and on name, role, value." To him, the sentence is plain. Celeste answered: "Does this delay Thursday?"

Predicting what another person understands is hard, and **knowing more makes the prediction worse**. Jonathan Tullis and Brennen Feder gave participants general knowledge questions and asked them to estimate how many novices would get each one right. As they studied the answers, the estimates got worse: too high, and less able to separate the hard from the accessible [@tullis2022]. These are quiz questions, not project meetings. The warning holds all the same: your feeling that "everybody knows this" is worth less with every month you spend studying.

And does explaining the term solve it? Only in part. In an experiment with 650 people, Hillary Shulman and colleagues compared science texts with and without jargon. The jargon got in the way of reading **even when the definition came with it**, and those who read it declared themselves less interested and less able to understand the topic [@shulman2020]. "Accessible (that is, operable by assistive technology)" is still jargon, now with a bracket.

# rodar
## What the optimistic screen promises, in one line
The third version of the prediction keeps two things apart: the **base**, which the service has confirmed, and the **pending** operations, which it has not answered yet. The screen is the base with the pending ones applied on top.

::: definicao Optimistic screen
Let $B$ be the last confirmed base and $P$ the list of operations sent and not yet answered. The screen shows $V = B + \sum_{o \in P} o$. When the service accepts an operation, it leaves $P$ and enters $B$, in the same step. When it refuses, the operation leaves $P$.
:::

::: teorema The order of the answers does not matter
If each operation adds a value to one person, then, after all the answers have arrived, in any order, the screen is the initial base plus the accepted operations. Accepting an operation never changes what you see.
:::

::: demonstracao
Accepting takes $o$ out of the sum and adds it to $B$, so $V$ does not change. Refusing takes $o$ out of the sum, so $V$ loses exactly $o$. Each operation is answered once. At the end, $P$ is empty, and between the first $V$ and the last only the refused ones have gone. As the sum does not depend on the order, neither does the result.
:::

The program checks every possible order for three operations, with one refusal.

```js rodar
const base = { Davi: 4, Bia: 3 };
const sent = [
  { id: "a", name: "Bia", accepted: false },
  { id: "b", name: "Davi", accepted: true },
  { id: "c", name: "Bia", accepted: true },
];
const orders = (l) => l.length < 2 ? [l] : l.flatMap((x, i) =>
  orders([...l.slice(0, i), ...l.slice(i + 1)])
    .map((r) => [x, ...r]));
const add = (t, o) => ({ ...t, [o.name]: t[o.name] + 1 });

const finals = new Set();
for (const order of orders(sent)) {
  let b = base;
  let p = [...sent];
  for (const answer of order) {
    p = p.filter((o) => o.id !== answer.id);
    if (answer.accepted) b = add(b, answer);
  }
  finals.add(JSON.stringify(p.reduce(add, b)));
}
console.log(orders(sent).length, "orders, result:", ...finals);
```

```svg alt="The base, with Davi 4 and Bia 3, added to the pending operations, Bia plus 1 and Davi plus 1, gives what you see: Davi 5 and Bia 4" legenda="The dashed box is what the service has not answered yet. Moving an operation from right to left does not change the sum."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><rect x="14" y="14" width="164" height="86" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="96" y="38" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">base</text><text x="96" y="62" font-size="15" text-anchor="middle" fill="#e6edf3">Davi 4</text><text x="96" y="84" font-size="15" text-anchor="middle" fill="#e6edf3">Bia 3</text><text x="200" y="64" font-size="26" text-anchor="middle" fill="#e6edf3" font-weight="700">+</text><rect x="222" y="14" width="164" height="86" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="304" y="38" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">pending</text><text x="304" y="62" font-size="15" text-anchor="middle" fill="#e6edf3">Bia +1</text><text x="304" y="84" font-size="15" text-anchor="middle" fill="#e6edf3">Davi +1</text><path d="M96 102V122H304V102M200 122V138" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M193 134l7 10 7-10z" fill="#a9b7c6"/><rect x="100" y="148" width="200" height="60" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="172" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">what you see</text><text x="200" y="196" font-size="15" text-anchor="middle" fill="#e6edf3">Davi 5, Bia 4</text><text x="14" y="238" font-size="16" text-anchor="start" fill="#34d399">accepted: moves to base, nothing changes</text><text x="14" y="262" font-size="16" text-anchor="start" fill="#fb8b8b">refused: leaves, and only it vanishes</text></svg>
```

The theorem has an assumption hidden in "in the same step". Suppose the page fetches the class again while an absence is waiting for an answer, and that the new class already includes that absence. If the operation stays in $P$, the screen counts it twice. The way out is to give each operation a number and ask the service to return the numbers it has already applied. React solves the screen's share with the `useOptimistic` function: when the base changes, it runs your function again on the new base, and, when the action ends in an error, it shows the confirmed value [@reactotimista]. The number of the operation is still your business. The lessons [aula:otimista] and [aula:revertertela] deal with the two halves.

And there are operations that do **not** add up. "Change the phone number to X" and "change the phone number to Y" depend on the order. There the optimistic screen needs another rule, such as accepting only the latest version. Choosing the absence as an operation that adds was a design decision. If the service received "absences = 5", two clicks on two computers in the office would erase each other.

## When the old answer arrives last
Dalva opens class A, changes her mind and opens class B. Both requests go out. The one for A takes longer and arrives last. Without care, the screen shows class A under the title of B.

```js rodar
const wait = (ms, v) => new Promise((ok) =>
  setTimeout(() => ok(v), ms));
let careless = "";
let careful = "";
let request = 0;

async function open(group, ms) {
  const mine = ++request;
  const data = await wait(ms, `pupils in class ${group}`);
  careless = data;
  if (mine === request) careful = data;
}

await Promise.all([open("A", 60), open("B", 10)]);
console.log("title: class B");
console.log("without checking the number:", careless);
console.log("checking the number:        ", careful);
```

Each request keeps the number it was born with and writes to the screen only if it is still the newest. The defect is rare on your machine, where everything answers quickly. It lives on the slow internet of people far away. Dalva would mark an absence for a child in another class, and the blame would fall on her.

## Telling without interrupting
The sentence with `role="status"` is the only channel through which people who cannot see the screen know that something changed far from the focus. The rule in the guidelines is that a status message can be perceived **without receiving focus**, so that the person learns of the change without having their work interrupted [@wcagstatus].

This is no detail. In André Freire's thesis, defended at the University of York, 64 people who face barriers when reading print used 16 websites, and 3,012 problems were recorded. Among the more complex ones, for screen reader users, was not being told that an error message had appeared somewhere else on the page [@freire2012, p. I and II].

Three rules of use, for the dashboard:

- **One sentence per event.** If Dalva marks twenty absences in a minute, twenty announcements turn into noise. Combine them: "20 absences marked, 1 refused: Bia".
- **The refusal says what to do.** "Bia: absence refused, there is a doctor's note" is better than "error 409".
- **The region exists before the message.** It is born empty, with the page, as in the first pass.

# linhas
## A person's name will not do as a key
The solution in the first pass looks for the button by `data-name` and adds the absence to whoever has that name. Enrol a second Bia and see.

```js rodar
const group = [
  { id: 7, name: "Bia", room: "3A", absences: 3 },
  { id: 9, name: "Bia", room: "3B", absences: 0 },
];
const add = (g, field, value) => g.map((p) =>
  p[field] === value ? { ...p, absences: p.absences + 1 } : p);
const view = (g) =>
  g.map((p) => `${p.name} (${p.room}): ${p.absences}`).join(" | ");

console.log("by name:", view(add(group, "name", "Bia")));
console.log("by id:  ", view(add(group, "id", 9)));
```

By name, both get an absence. And the focus would always go back to the first one. A key has to be **injective**: different people, different keys. A name is text for people to read. In the real dashboard, each person carries an `id` from the service, and the `aria-label` gains whatever tells the two apart by ear: "Mark absence for: Bia, 3B". The visible text of the button stays whole inside the spoken name, because people who command the page by voice say what they read [@wcagrotulo].

## Where the focus goes when the row disappears
Put the filter together with the optimistic screen. Dalva filters by "3 absences or more" and marks an absence for Iara, who had 2. Iara appears in the list. The service refuses, the value goes back to 2, and the row disappears **with the focus inside it**. You can check this in the browser: after a focused element is removed, `document.activeElement` becomes the `body`. And the next Tab? We tested it in a browser of the Chrome family, on 30 December 2026. When only the row disappears, it moves on to the row below. When the whole list is redrawn, as our `f` does, it starts again from the top of the page, and Dalva loses her place. Other browsers may behave differently: test in the one the school uses.

The short solution returned the focus to the button with the same name. It is still necessary to decide what to do if that button no longer exists:

```js rodar
function nextFocus(before, after, current) {
  if (after.includes(current)) return current;
  const i = before.indexOf(current);
  const below = before.slice(i + 1).find((x) => after.includes(x));
  const above = before.slice(0, i).reverse()
    .find((x) => after.includes(x));
  return below ?? above ?? "filter";
}

const before = ["Davi", "Iara", "Bia"];
console.log(nextFocus(before, ["Davi", "Iara", "Bia"], "Iara"));
console.log(nextFocus(before, ["Davi", "Bia"], "Iara"));
console.log(nextFocus(before, ["Davi"], "Iara"));
console.log(nextFocus(before, [], "Iara"));
```

The same person, the one below, the one above and, if the list is empty, the filter. The function is pure and is tested without a browser. The rule is a choice: another team could always send the focus to the title of the list. What must not happen is that nobody chose.

## The button that is on: when one repair creates another defect
The repair in the first pass uses `aria-pressed` and a tick. An earlier version of this lesson put the tick inside the text of the button, and it was wrong. The W3C patterns guide says that the name of a toggle button **must not change** when the state changes: either the name stays the same and `aria-pressed` tells the state, or the name changes and `aria-pressed` is not used [@apgbotao]. With both, the person hears "tick, only with absences, pressed", the same news twice. In texts such as "switch on" and "switch off", they would hear the opposite of the truth. The tick now lives in an element with `aria-hidden`: it appears to the eye and does not enter the name.

I mention the mistake because it is typical. People who know a little ARIA add an attribute to be on the safe side. Rule number one in the guide to its use goes the opposite way: if there is already an HTML element with the role and behaviour you need, use it [@usarariaw3c]. WebAIM's survey of a million home pages, in February 2026, found on average 59.1 detectable errors on pages with ARIA and 42 on those without it. WebAIM itself warns that this does not prove that ARIA causes the errors: the pages that have it are also more complex [@webaim2026].

## Colour is arithmetic
Colour can never be the only signal of a piece of information or of a state [@wcagcor]. And, when it carries text, there is a measurement.

"It's readable" is taste until somebody measures it. The contrast between two colours is defined by a formula, with the luminance $L$ of each, from 0 to 1 [@wcag22]:
$$ C = \frac{L_1 + 0.05}{L_2 + 0.05}, \qquad L_1 \ge L_2. $$

Ordinary text calls for at least 4.5. Large text and the outlines of controls, at least 3 [@wcag22, criteria 1.4.3 and 1.4.11].

```js rodar
const light = (hex) => [1, 3, 5]
  .map((i) => parseInt(hex.slice(i, i + 2), 16) / 255)
  .map((c) => c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4)
  .reduce((s, c, i) => s + c * [0.2126, 0.7152, 0.0722][i], 0);
const contrast = (a, b) => {
  const [x, y] = [light(a), light(b)].sort((p, q) => q - p);
  return (x + 0.05) / (y + 0.05);
};
const cases = [
  ["dark text on the tag when on", "#111111", "#1d4ed8"],
  ["white text on the tag when on", "#ffffff", "#1d4ed8"],
  ["orange warning on white", "#f59e0b", "#ffffff"],
  ["dark red warning on white", "#b91c1c", "#ffffff"],
];
for (const [name, a, b] of cases) {
  const c = contrast(a, b);
  console.log(c.toFixed(1).padStart(4), c >= 4.5 ? "pass" : "fail", name);
}
```

Ítalo's tag, with dark text, failed when it was switched on. With white text it passes, and the colour of the identity is still there. This was the first piece of the conversation to move, because the sum was not about him.

## Saying the same thing to someone who is not technical
Let us go back to the message that Celeste did not understand. Three people, three versions of the same fact:

| For whom | What the person decides | What to say |
|---|---|---|
| Celeste, who presents on Thursday | the date and the risk | "The new filter only works with a mouse. Dalva can't use it the way she works today, and neither can Davi's father. Changing it takes half a day. Thursday stands, without the animation." |
| Ítalo, who designed it | the look | "It has to be a button on the inside. On the outside, it is still your tag. I'd like to go over the tick and the focus outline with you, because the design doesn't have them today." |
| Dalva, who uses it | whether to trust it | "Tab to the filter, Space to switch it on. Could you try now and tell me where it gets stuck?" |

The pattern, to be reused: **who is affected, what they cannot do, what it costs to solve and what happens to the date**. No acronyms. The acronym goes in the task, where Renan will need it.

Research with developers shows that not even specialists gain from jargon. David Swallow, Helen Petrie and Christopher Power rewrote the accessibility guidelines as concrete questions, such as "can this be done with only the keyboard?". In a test with 32 people who develop websites, those who used the questions found on average 17.8 problems in 35 minutes. Those who used the original guidelines found 13.2 [@swallow2016, section 5]. It is one page only, and the material was the authors' own.

And is showing worth more than telling? A small study compared two ways of bringing test results to developers. Watching people use the system gave a rich understanding and created empathy. The written report helped them to understand specific problems and to tackle them with method [@hoegh2006]. Do both, in that order. Renan asked Celeste for five minutes: "Mark an absence for Davi without touching the mouse." She tried, stopped at the filter and asked: "Is it like this for Dalva every day?"

## Defending those who are not in the room, without speaking in their place
There is a trap here. After the keyboard, Celeste wanted to go further: "Let's all use our phones with our eyes shut, to feel what Samuel feels." The intention is good. The evidence is poor.

Michelle Nario-Redmond and colleagues measured the effect of this kind of simulation in two experiments, with 60 and 50 students. Warmth increased. So did embarrassment and the feeling of helplessness, and attitudes about spending time with disabled people did not improve. In the second experiment, participants felt more pity and were no more willing to interview disabled students for an accessibility project [@nario2017]. Five minutes with your eyes shut teach what it is like to **begin**, and not what life is like for people who have used a screen reader for years and listen to the page at a speed you cannot follow.

Cynthia Bennett and Daniela Rosner make the deeper criticism: empathy exercises can distance people from the very process that claimed to include them, because the designer comes to feel authorised to speak for them [@bennett2019]. Even research in the field stumbles over this. In a survey of papers on accessibility, 8% of those that had a study with participants put somebody else to answer in place of the person concerned [@mack2021, section 4.3].

The keyboard test with Celeste is not a simulation. Dalva uses a keyboard and was beside her, and the question was about the page, not about how somebody feels.

::: definicao Defence of the absent
Defending people who are not in the room is doing three things: saying that they exist, with the fact that is known; preventing the decision from becoming hard to undo before they are heard; and bringing them, or somebody like them, to speak for themselves. Deciding what they want is no part of it.
:::

In practice, Renan did it like this. He asked Dalva for Samuel's contact details and asked by message whether he would agree to a half-hour conversation, **paid**, at a time of his choosing. He sent the address beforehand. During the conversation, he asked him to try to find out Davi's absences, and kept quiet.

In twelve minutes Samuel found what the team had not seen in three weeks. The repaired filter worked. The problem was another one: the list said "Davi: 4 absences (attention)", and he wanted to know **which days**, to check them against the doctor's note he had sent. No guideline asked for that. It was the information that was missing for every parent.

The W3C recommends involving users early and combining this with checking the standards, because one finds what the other does not [@w3cusuarios]. It also calls for caution: one person's opinion does not stand for everyone with the same disability [@w3cprojetos]. Samuel does not represent people who use screen magnification, or people who use a keyboard for some other reason, or people who read slowly.

## The decision, with the price written down
| Option | Gains | Costs |
|---|---|---|
| keep the `<span>` tag until after Thursday | the presentation Ítalo rehearsed | Dalva has no filter; "after" seldom arrives |
| go back to the ordinary checkbox | works today, with no effort | three weeks of visual identity ignored; Ítalo stops making proposals |
| **a button with the look of the tag** | works for everyone we know of; the identity stays | half a day of Renan's time and the animation, which drops out of Thursday |
| redo everything with a ready-made kit | much is solved at once | two weeks, and a look that is not the school's |

The choice has real losses. Ítalo lost the animation he liked most, in front of a board that assesses him. Renan asked Celeste to say so to him, and she did: "The filter they will see tomorrow is yours, and the animation comes back in January, with a pause." The record said: "Ítalo's tag, keyboard version. Problem found by Dalva. Detail by day requested by a father." Samuel's name did not go in, because he preferred it that way.

```svg alt="Four parts of the filter: Ítalo's colour and shape were kept; focus and keyboard came in with the button; on or off has a tick and aria-pressed; the animation was postponed" legenda="The first row is what Ítalo gained and the last is what he lost. The ones in the middle are the floor."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#a9b7c6">the same filter, inside and outside</text><rect x="14" y="42" width="372" height="38" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="28" y="67" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">colour and shape</text><text x="372" y="67" font-size="15" text-anchor="end" fill="#e6edf3">Ítalo's, kept</text><rect x="14" y="88" width="372" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="28" y="113" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">focus and keyboard</text><text x="372" y="113" font-size="15" text-anchor="end" fill="#e6edf3">the button's, added</text><rect x="14" y="134" width="372" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="28" y="159" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">on or off</text><text x="372" y="159" font-size="15" text-anchor="end" fill="#e6edf3">tick and aria-pressed</text><rect x="14" y="180" width="372" height="38" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="28" y="205" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">animation</text><text x="372" y="205" font-size="15" text-anchor="end" fill="#e6edf3">postponed, with pause</text></svg>
```

## One step up
A **principal** sees that Renan won this one and that he will have to win the next, with another person, in the same discussion. She takes the floor off the meeting table: a ready and good-looking button in the house library, made **with** Ítalo, and an automatic check that refuses a clickable element without keyboard support. People who argue about the floor every week end up tired of defending it.

A **director** asks herself who chose the audience. The sentence "nobody here uses a screen reader" describes the hiring and the guest list, and not the parents. Her decisions are about budget and about doors: a small, fixed sum to listen to the people who use the service, an accessibility clause in supplier contracts and a definition of done that not even she can waive on the eve of a presentation.

# quebre
## "Users prefer it": the sentence that closes meetings without evidence
Ítalo had a real argument. He showed both versions to eight people at the school, and six preferred the tag. Renan timed the same eight marking ten absences with each version (invented numbers). Seven were faster with the version that accepts the keyboard. Who won?

First, how much of this could be chance. If there were no difference at all, each person would lean one way or the other like a coin.

```js rodar
const choose = (n, k) =>
  k === 0 ? 1 : choose(n - 1, k - 1) * n / k;
const atLeast = (k, n) => {
  let s = 0;
  for (let i = k; i <= n; i++) s += choose(n, i);
  return s / 2 ** n;
};
const twoSided = (k, n) => 2 * atLeast(k, n);

for (const [name, k, n] of [
  ["6 out of 8 prefer the tag", 6, 8],
  ["7 out of 8 faster with the keyboard", 7, 8],
  ["30 out of 40, the same proportion as 6 in 8", 30, 40],
]) console.log(twoSided(k, n).toFixed(3), name);
```

With a fair coin, a result as uneven as 6 to 2, either way, comes up 29% of the time. A 7 to 1, 7%. Neither of them closes the discussion. The proportion of 6 in 8 becomes strong evidence only with more people: 30 out of 40 would happen by chance 0.2% of the time.

Second, the two results do not contradict each other. **Preferring and performing are different things.** Erik Frøkjær, Morten Hertzum and Kasper Hornbæk measured 87 people in 20 information-seeking tasks. The link between time spent and quality of the answer was negligible. They recall an older survey, with 113 cases from 57 studies: preference tracked efficiency quite well, and even so in 25% of the cases people did not prefer the system with which they were more efficient [@frokjaer2000, p. 345 and 346]. A later meta-analysis, of 73 studies, found low correlations between effectiveness, efficiency and satisfaction [@hornbaek2007, p. 617]. Preference is a clue about performance. It does not replace it.

And isn't the beautiful more usable? Marc Hassenzahl and Andrew Monk revisited the idea and concluded that it had been overstated. When the person knows little about the product, beauty and perceived usability go together because both run through a general impression that "this is good" [@hassenzahl2010]. The score given for ease of use after looking at the screen measures, in good part, whether the person liked the screen.

Third, and more important: **the question about the floor is not a statistical one.** "Can it be used without a mouse?" is answered with one person and one keyboard. It does not matter whether seven out of eight prefer the tag.

::: teorema One case is enough against the floor, and no number of cases guarantees it
"Everyone can finish the task" is false if there is one person who cannot. One person locked out brings it down. A thousand people who succeed do not prove it, because the next one may be the person who cannot.
:::

::: demonstracao
The negation of "for every person, they can" is "there is a person who cannot". One example proves existence. A finite list of successes, on the other hand, is compatible with the statement and with its negation, if there is anyone outside the list.
:::

The theorem protects both sides. Dalva stuck at the filter closes the discussion about the floor, and nobody can answer "it's only one person". Samuel satisfied does not close it: Renan cannot write "accessible" because one father succeeded.

```svg alt="Three boxes, from the widest to the narrowest: floor, where one case decides; measure, does it perform better; taste, does it suit the house" legenda="Start at the top. An option that does not pass the floor never reaches the other two questions."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><rect x="14.0" y="12" width="372" height="64" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="36" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">1. floor: is anyone locked out?</text><text x="200" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">one case decides</text><path d="M200 78V86" stroke="#a9b7c6" stroke-width="2"/><path d="M193 83l7 9 7-9z" fill="#a9b7c6"/><rect x="50.0" y="94" width="300" height="64" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="118" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">2. measure</text><text x="200" y="142" font-size="15" text-anchor="middle" fill="#e6edf3">does it perform better?</text><path d="M200 160V168" stroke="#a9b7c6" stroke-width="2"/><path d="M193 165l7 9 7-9z" fill="#a9b7c6"/><rect x="84.0" y="176" width="232" height="64" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="200" y="200" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">3. taste</text><text x="200" y="224" font-size="15" text-anchor="middle" fill="#e6edf3">does it suit the house?</text></svg>
```

## How many people should you invite?
If a problem gets in the way of a fraction $p$ of people, the chance of it showing up with $n$ people is $1-(1-p)^n$. With $p = 0.3$, five people reveal it 83% of the time. This is where the advice about "five people" comes from.

The sum depends on a $p$ that nobody knows beforehand, and that changes from problem to problem. Laura Faulkner tested 60 people and drew groups from among them. Some groups of five found 99% of the problems. Others, only 55%. With ten people, the worst group found 80%. With twenty, 95% [@faulkner2003].

And there is the $p$ that is almost zero **in your sample** and 1 for the people who matter. If 1 parent in 100 uses a screen reader and the dashboard locks them out, eight people chosen at random fail to reveal the defect 92% of the time, because $0.99^8 \approx 0.92$. Inviting at random is the most polite way of not finding out. You have to invite on purpose.

```svg alt="Three curves: a problem affecting 30% of people almost always shows up with ten; one of 10% shows up 88% of the time with twenty; one of 1%, 18%" legenda="The dotted line at the bottom is the example in the text, 1 person in 100. Drawing more people at random hardly helps: invite on purpose."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#a9b7c6">chance of showing up, if it affects:</text><path d="M50 40V210H380" stroke="#33465a" stroke-width="2" fill="none"/><path d="M50 210 L66 160 L82 126 L98 102 L114 85 L130 73 L146 64 L162 59 L178 55 L194 52 L210 50 L226 48 L242 47 L258 47 L274 46 L290 46 L306 46 L322 45 L338 45 L354 45 L370 45" stroke="#34d399" stroke-width="4" fill="none"/><path d="M50 210 L66 194 L82 179 L98 165 L114 153 L130 142 L146 133 L162 124 L178 116 L194 109 L210 103 L226 97 L242 92 L258 87 L274 83 L290 79 L306 76 L322 73 L338 70 L354 67 L370 65" stroke="#facc15" stroke-width="4" fill="none" stroke-dasharray="9 5"/><path d="M50 210 L66 208 L82 207 L98 205 L114 203 L130 202 L146 200 L162 199 L178 197 L194 196 L210 194 L226 193 L242 191 L258 190 L274 188 L290 187 L306 185 L322 184 L338 183 L354 181 L370 180" stroke="#fb8b8b" stroke-width="4" fill="none" stroke-dasharray="3 5"/><text x="140" y="92" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">30%</text><text x="262" y="122" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">10%</text><text x="262" y="168" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">1%</text><text x="130" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">5</text><text x="210" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">10</text><text x="370" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">20</text><text x="200" y="256" font-size="16" text-anchor="middle" fill="#a9b7c6">people chosen at random</text></svg>
```

## What the automatic checker does not see
Renan ran a checker, which gave zero errors, and wanted to show this to the board. It is worth knowing what the zero says.

Christopher Power and colleagues observed 32 blind people on 16 websites and recorded 1,383 problems. Only 50.4% of them were covered by any criterion in the guidelines of the time. And there were sites that applied the recommended technique without it solving the problem [@power2012]. Freire's thesis, with the same number of websites and a larger group, found no significant relationship between most measures of conformance and the problems people met [@freire2012, p. II]. These are studies from 2012, with versions 1.0 and 2.0 of the guidelines. Today's are different, and the argument still holds: conformance is **part** of the evidence.

```svg alt="A strip divided in half: 50.4% of the problems were covered by a criterion in the guidelines and 49.6% were not" legenda="Data from Power and colleagues, 2012, with version 2.0 of the guidelines. Meeting every rule leaves the right half untouched."
<svg viewBox="0 0 400 168" font-family="system-ui"><rect width="400" height="168" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#a9b7c6">1,383 problems met by 32 people</text><rect x="14" y="44" width="187" height="60" fill="#34d399" fill-opacity=".3" stroke="#34d399" stroke-width="3"/><rect x="201" y="44" width="185" height="60" fill="#fb8b8b" fill-opacity=".15" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><text x="107.744" y="81" font-size="20" text-anchor="middle" fill="#34d399" font-weight="700">50.4%</text><text x="293.744" y="81" font-size="20" text-anchor="middle" fill="#fb8b8b" font-weight="700">49.6%</text><text x="14" y="130" font-size="15" text-anchor="start" fill="#34d399">covered by a criterion</text><text x="386" y="152" font-size="15" text-anchor="end" fill="#fb8b8b">outside every criterion</text></svg>
```

The opposite also misleads. If half of the problems escape the rules, the other half is in them. WebAIM's survey found failures that a machine can detect on 95.9% of the home pages it examined; the most common is text with low contrast, on 83.9% [@webaim2026]. Always run the checker. But do not present it as Samuel's voice.

## Who really decides, according to someone who listened to the meetings
Teams that say they design "from the user" do not always argue that way. Erin Friess followed the meetings of a novice group that knew the method well and claimed to practise it. When it came to defending a decision, the arguments often did not refer to the data collected. They appealed to the judgement of the designers [@friess2010]. It is a case study, with a single group.

This does not mean that arguing well is manipulation. The line between them can be stated in a sentence: use only the strategy that you could tell the other person about, afterwards, without losing their trust.

In companies with a lot of traffic, some settle it by experiment. Ron Kohavi and colleagues argue for listening to customers, and not to the opinion of the highest paid person in the room. They also list what an experiment does not do: it says which version won, and not **why**; and novelty distorts the first days, in both directions [@kohavi2009, sections 1 and 3]. A school with 300 families does not have enough people to measure small differences. Pretending that it has is another form of taste, with decimal places.

## The screen in the entrance hall: when the request comes from the top
On Wednesday, Celeste asked for one more thing: "Put the list of those flagged for attention on the screen in the entrance hall. Red, with names. Families will get moving."

Her interest is a good one. Too many absences make a child lose the year, and the board is asking. Renan has two objections, and they are of different kinds.

**The technical one:** the number 3 does not mean what the screen would say. Bia has three absences, all with a doctor's note. "Attention" beside her name tells the whole school that something is wrong at home, when what happened was a week of illness.

**The one about people:** those on the list have not been heard, are nine years old and cannot disagree. Brazilian law requires children's personal data to be handled in their best interests, and the use of any data to be limited to the minimum necessary for its purpose [@lgpd, arts. 6 and 14]. If the reason for the absence appears, health data comes in, with stronger protection. This is not legal advice: the school has to consult whoever is responsible for privacy before publishing.

And would it work? Julie Marsh, Caitlin Farrell and Melanie Bertrand listened to teachers and heads in six schools that showed data to pupils in order to motivate them. Often the arrangement could demotivate: data displayed in public, comparison between classmates, a focus on position and little guidance on how to improve. Pressure for results, coming from above, pushed in that direction [@marsh2014]. The study is about marks, in the United States, and reports practices, without measuring their effect. It serves as a warning, not as proof.

Renan answered in writing, in five sentences: "Celeste, what you want is for families to help early, and the dashboard helps with that. On the hall screen I can't separate absences with a doctor's note, and the list shows children to anyone passing on the pavement. I propose a message to the family alone, on the same day, with the dates, and on the screen the school's number: 'attendance this week: 94%'. It will be ready on Monday. If you prefer the screen with names, I need the person responsible for privacy to say yes first."

Notice the last sentence. It neither threatens nor pretends that the decision is Renan's. It puts the decision in the right place and says what he needs in order to go ahead. Celeste settled for the school's number. She did not like it: she lost the image she had imagined for the board. The following week, she asked Renan to look over another poster.

## What these arguments do not reach
- **The law helps to open the door, not to finish the conversation.** The Brazilian Inclusion Law makes accessibility compulsory on the websites of companies with a head office or representation in the country and of government bodies, following international best practice [@lbi, art. 63]. People who hear only "it's the law" do the minimum so as not to be charged.
- **Saying that it matters is not doing it.** In 2018, 404 practitioners from every region of Brazil answered a survey. Most had never made an accessible website, and 33.2% were not concerned about considering it in future projects [@antonelli2018]. The sample chose itself.
- **The reason is usually lack of means, not of character.** In 15 interviews and 365 questionnaires from 26 countries, what came up was lack of resources, knowledge, time, budget and support from the company [@bi2022, section 3.1]. Ítalo is no enemy of accessibility. Nobody had put it in the request he was given.
- **Needs can clash.** One more announcement helps one person and tires another. No theorem solves this: listen to both and offer the choice.

# agora
## Exercises
::: exercicio 1. What stays in the state?
Say what goes into the state and what is calculated: (a) the class; (b) "Showing 2 of 3"; (c) the filter being on; (d) the list of absences sent and not yet answered; (e) the total absences of the class; (f) which button has the focus.
:::

::: solucao
(a), (c) and (d) go in. (b) and (e) are calculated. Case (f) is the interesting one: the focus is state, but it lives in the browser. Either you read it before redrawing and give it back afterwards, or you avoid replacing the element. Copying the focus into your own state creates two truths, because the person moves the focus with Tab without telling your program.
:::

::: exercicio 2. When the theorem fails
The service now answers "absences now = 5" instead of "accepted". (a) Which assumption of the theorem about orders falls? (b) Give a sequence with two operations in which the final screen is wrong. (c) Repair it.
:::

::: solucao
(a) The operations stop being sums: each answer **replaces** the value. (b) Bia has 3. Two marks go out. The service answers 4 and then 5, and the answers arrive swapped: the screen stays at 4. (c) The answer carries a version number, and the screen ignores any that is older than the last one applied. It also works to go back to answering "operation `c` accepted", which is a sum.
:::

::: exercicio 3. The coin in the meeting
Ten people compared two screens, and eight preferred the first. (a) If there were no preference, with what chance would something so uneven come up, either way? (b) The person who could not use the first screen is among the ten. What does the sum say about her?
:::

::: solucao
(a) $2 \cdot (45 + 10 + 1)/1024 \approx 0.109$, or 11%. It is not enough to claim a general preference. (b) Nothing. The sum deals with average preference, and a person locked out is a matter of the floor. The mistake to avoid is answering "8 to 2".
:::

::: exercicio 4. Translate without jargon
Write for a head who is not technical, in up to 45 words: "The contrast of the disabled state is 2.1:1 and the modal has no focus trap, so we break 1.4.3 and the focus order in the enrolment flow."
:::

::: solucao
One version: "In enrolment, two points hold families back. One button is so pale that many people will not read it on a phone. And, with the confirmation window open, keyboard users get lost behind it. The repair takes a day. I recommend postponing the opening to Tuesday."

Notice a technical detail: the guidelines exempt **disabled** controls from the contrast rule [@wcag22, criterion 1.4.3]. The original sentence is wrong to cite the rule. The reading problem may be real all the same, and the honest translation speaks of the effect, not of the breach.

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| who is affected | "the user" | a vague group | people and situation |
| effect | acronym or rule | "it looks bad" | what the person cannot do |
| cost and time | not stated | "it's quick" | a number |
| decision requested | none | implied | one, with a date |
| vocabulary | three or more technical terms | one or two | none |

From 8 to 10, it is ready to send.
:::

::: exercicio 5. Written answer: "nobody here uses one"
You are in Renan's place, on Tuesday. Ítalo has said, in front of Celeste: "Nobody here uses a screen reader. And the presentation is on Thursday." Write what you send to both of them, after the meeting, in up to 110 words.
:::

::: solucao
One version: "Ítalo, the tag is clearer than the checkbox, and I want it there on Thursday. One thing is missing: today it only switches on with the mouse. Dalva marks absences with the keyboard, and Davi's father reads the site with his phone's voice. I'll make it a button inside, with your look outside. It takes half a day, and the animation waits until January. I need you for two decisions, the focus outline and the sign that it is on: at 2 pm? Celeste, the date does not change. If it isn't ready by noon on Wednesday, we go with the plain checkbox."

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| recognises the work | no | generic praise | something exact that got better |
| brings in the absent person | "accessibility" | "screen reader users" | somebody concrete, without exposing more than needed |
| price | hidden | mentioned | says what is lost and who loses it |
| the other person's role | receives an order | is informed | decides a real part |
| plan B | none | vague | with a time and what happens |

Zero in the first or fourth row calls for a rewrite: the message may win the filter and lose Ítalo. Marks are also lost by correcting his sentence in front of Celeste with "there are people like that in the world, you know?".
:::

::: exercicio 6. Spoken answer: inviting without using
You ring a father who uses a screen reader, to ask for help with the dashboard. Record the invitation, in up to 60 seconds.
:::

::: solucao
One version: "Hello, Samuel, this is Renan, I make the absences dashboard for the school. Dalva told me that the site doesn't work well for you. I'd like to invite you to show me where it gets stuck. It's half an hour, by phone or here, at whatever time suits you, and the school pays for that time. It isn't a test of you: the site is what is being tested. What you say becomes a repair, and I'll tell you afterwards what changed and what couldn't be changed. You can say no, and Davi's absences will still reach you by phone. May I send you the address beforehand?"

*Criteria.* Says why him, without making him a representative. Pays, and says so. Makes clear what is being tested. Promises to report back, including what will not be done. Guarantees that refusing costs his son nothing. Marks are lost by talking of "helping people like you" and by asking him to teach for free how everything works.
:::

::: exercicio 7. Qualifying exam: the queue at the health centre
Fictional case. A health centre is replacing paper with a calling screen in the waiting room and a page for following your turn on the phone. **Leda**, at reception, wants full names on the screen, because ticket numbers confuse older people. **Otoniel**, from visual design, proposes colours only: green, yellow and red. **Vânia**, who coordinates, has to open in ten days. A test with 12 people who were in the room gave:

| Measure | Full name | Number with colour |
|---|---|---|
| noticed their own turn within 1 minute | 11 of 12 | 8 of 12 |
| said they preferred it | 5 | 7 |
| asked for help | 1 | 4 |

One of the four who asked for help said that they cannot tell the colours apart. Nobody in the test used a screen reader, and a person being treated there wrote in a suggestion box: "I don't want my name on the wall". What do you recommend, with what evidence, and what do you say to each person?
:::

::: solucao
**Separate the three questions.** *Floor:* colour alone has already fallen, with one person. Full names on the wall also fall, on another floor: they reveal who is being treated, and health data has stronger protection in law. The suggestion box, with one note, weighs more than the preference of five. *Measure:* 11 against 8 in 12 is a difference that may be chance. Did the same people see both? In what order? The table does not say. *Taste:* 7 to 5 decides nothing.

**A defensible recommendation.** A short, large ticket with number and words ("room 2, now"), colour only as reinforcement, sound along with the image, and Leda calling by **first name, aloud**, when the person does not respond within a minute. On the phone page, a status region announces the turn. Open in ten days with this, keep the paper for one more month and invite, on purpose and with payment, a person who uses a screen reader and another who is not at home with phones.

**Another, also defensible.** Let each person choose at reception between a number and a nickname. It respects more people and costs Leda time when the queue is longest. She has to agree, because she is the one who pays.

**What to say.** To Leda: "You are right that numbers confuse people, and the test showed it: 4 in 12. I want to solve the confusion without putting names on the wall." To Otoniel: "The colours stay. What about people who can't tell them apart: will you help me with the word and the shape?" To Vânia: "The date stands. I need a month with paper alongside, and an answer from whoever looks after privacy by Friday."

**Marks are lost** by deciding on 11 against 8 without remarking on the size; by ignoring the note because it is only one; by treating Leda as behind the times; by promising "accessible" without having heard anyone who uses a screen reader; and by not saying what happens to the person who has no phone.
:::

## A small study that fits in two months
**Question.** Does watching five minutes of video of a person getting stuck on a screen change the priority a team gives to the repair, compared with reading a description of the same problem? **Method.** Choose eight real problems. Each participant receives four on video and four in text, drawn at random, and orders the eight by urgency. **Data.** The position of each problem in the list and the written reason. **Size.** With 24 participants, each problem appears twelve times in each form: a large difference in position can be seen, a small one cannot. **Threats.** Good video beats poor text; ask another person to check whether the two say the same thing. Stated priority is not a completed repair, so come back after a month and count what changed. **Ethics.** Whoever appears in the video decides who may see it and for how long, and is paid for the work.

# lembrar
## What is still under discussion
::: debate Persuade through business or through rights?
One side says: speak of reach, of cost and of customers, because that is what the board listens to. The other answers that this teaches the organisation to ask "how many are there?", and that the answer for a small group will always be "not worth it". Both are right over different periods. The business argument opens the door on Thursday. The rights argument is what keeps it open when the sums do not add up. Renan used the first with Celeste and asked for the second to be written into the definition of done.
:::

::: debate Should designers decide with data?
Friess shows people who say they use data and argue without it [@friess2010]. The way out is not to forbid judgement: most decisions about a screen will never have a test of their own. This lesson's proposal is to declare the type. "This is floor", "this I measured, with eight people", "this is my taste, and I'll accept another". A team that says the third sentence aloud argues less.
:::

::: aberto What can an automatic check still learn to see?
The studies of 2012 measured old guidelines and pages that changed little after loading. Today screens redraw all the time, and the lost focus, the repeated count and the announcement that never comes appear only **during** use. In this search we did not find a recent measurement of how many problems people meet on such screens escape the tools. **How to investigate:** repeat the design of Power and colleagues with current applications and, for each problem, record whether any tool would point it out. **Threat:** people who agree to take part in studies tend to have more practice with the technology than most.
:::

::: aberto For how long does listening to one person change a team?
Hoegh and colleagues saw understanding and empathy soon after the observation [@hoegh2006]. Whether this lasts three months, and whether it survives the replacement of half the team, we do not know. **How to investigate:** follow for a year how many floor problems enter the main line, in teams that observe people every quarter and in teams that receive only the report. **What would change this lesson:** seeing that the effect fades in weeks, and that only the automatic check and the definition of done hold up the floor.
:::

## For Monday
- Take the mouse off the desk for ten minutes and do the main task of your screen.
- Remove from the state everything that can be calculated.
- Replace the name with an `id` everywhere that looks for a person.
- In the next discussion about the screen, ask: "is this floor, measure or taste?".
- Write down the name of somebody who uses what you make and has never been to a meeting. Ask whether that person would like to be heard, and pay for it.
- Thank in writing whoever designed what you had to change, saying what was kept.

## What to take to an interview
"How do you persuade someone who doesn't care about accessibility?" is often an invitation to make a speech. Tell a scene: who was left out, what you showed in five minutes, what the other person lost with the change and how you took care of that. If they press you with "and if your manager orders you to release it anyway?", say what you would do: record who is locked out, offer the plain version for the same date, agree the deadline for the repair in writing and take the risk to whoever answers for it. And say also what you would not do: call accessible something you know is not.
