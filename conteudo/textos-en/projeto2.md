# ideia
## The address book lives in two places, and they disagree for a while
While the program runs, there are two address books. One is in memory and changes with every command. The other is in the file and changes only when you write. Between one moment and the other, they say different things.

::: definicao Read, modify, write
**Read, modify, write** is to bring data from disk into memory, change the copy and write it back. The file holds what lasts. Memory holds what is in progress. Anyone reading the file halfway through sees the old version.
:::

Almost every system you will work with does this, from the banking app to the records at the health centre. And the most expensive faults live in the gap: the program stops before writing, it stops **while** writing, or two people write over each other. All three happen in this lesson.

## A list of phone numbers has more people in it than it seems
The address book looks like a project of your own. It is not.

```svg alt="A card with Iara's phone number connected to four boxes: the person the data is about, Marta who decides the use, Rui who looks after it, and Téo who uses it" legenda="One card, four relations. When somebody says that they own the data, ask which of the four they mean."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><rect x="14" y="84" width="124" height="112" rx="10" fill="#f3ead2" stroke="#8a6d3b" stroke-width="2.5"/><text x="76" y="118" fill="#1d2630" font-size="20" text-anchor="middle" font-weight="700">Iara</text><text x="76" y="146" fill="#15803d" font-size="19" text-anchor="middle" font-weight="700">5550-55</text><text x="76" y="176" fill="#5b4a22" font-size="16" text-anchor="middle" font-weight="400">one card</text><path d="M138 140L186 40" stroke="#facc15" stroke-width="2.5"/><rect x="186" y="12" width="202" height="56" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="36" fill="#facc15" font-size="18" text-anchor="start" font-weight="700">Person</text><text x="200" y="58" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="400">the data is about them</text><path d="M138 140L186 106" stroke="#6aaeff" stroke-width="2.5"/><rect x="186" y="78" width="202" height="56" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="102" fill="#6aaeff" font-size="18" text-anchor="start" font-weight="700">Marta</text><text x="200" y="124" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="400">decides the use</text><path d="M138 140L186 172" stroke="#34d399" stroke-width="2.5"/><rect x="186" y="144" width="202" height="56" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="168" fill="#34d399" font-size="18" text-anchor="start" font-weight="700">Rui</text><text x="200" y="190" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="400">looks after it</text><path d="M138 140L186 238" stroke="#f472b6" stroke-width="2.5"/><rect x="186" y="210" width="202" height="56" rx="10" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="200" y="234" fill="#f472b6" font-size="18" text-anchor="start" font-weight="700">Téo</text><text x="200" y="256" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="400">uses it</text></svg>
```

| Who | What they ask for | What they are protecting |
|---|---|---|
| Marta, coordinator, **who asked for it** | "I need to warn everybody on Friday if there is heavy rain." | people getting home safely |
| Rui, from the office, **who looks after the cards** | "Nobody touches it without talking to me." | ten years of correct cards; he is the one who hears about it when a number is wrong |
| Téo, class representative, **who will use it** | "Give me the list so that I can set up the group." | nobody being left out |
| Lúcia, computing teacher, **who reviews it** | "What if the power fails in the middle of writing?" | the program surviving a bad day |
| The people in the class, **whose numbers they are** | they are almost never asked | their own phone number, and the right to say who has it |

Look at the last row. It has no name. Many projects are like that: the people in the data appear as "the records".

## "Owner of the data" means four things
Rui says "these cards are mine". Marta says "they belong to the school". A student says "the phone number is mine". All three are right, because they use the same word for different things.

| Meaning | Who | The question that this person answers |
|---|---|---|
| whom the data is about | the person with the phone number | "may I use your number for this?" |
| who decides on its use | the school, represented by Marta | "what do we keep this for?" |
| who looks after it | Rui | "is this number right?" |
| who uses it | Téo | "what do you need, and until when?" |

Brazilian law gives a name to the first two. The **data subject**, *titular* in Portuguese, is the person to whom the data refers. The **controller** is whoever takes the decisions about how it is processed [@lgpd, art. 5, V and VI]. And every person is assured of the entitlement to their own personal data [@lgpd, art. 17]. The law does not apply when somebody handles data for private purposes with no economic interest [@lgpd, art. 4, I]. The contacts in your phone stay outside it. The school's do not.

Rui does not appear in that list under the name that he would use. The person who looks after the data rarely does. But he is the one who knows that Davi's number changed in March. **Recognising his work does not require saying that he is the owner.** It requires asking him. The roles in a whole company are in [aula:donos] and [aula:papeldado].

# imagine
## The box of cards gets the gesture right and hides three things
The box shows the main point well: find the card and correct it, instead of creating another. It hides the rest.

- A card is in one place only. If Rui took it out of the box, nobody else corrects it at the same time. A file can be copied by ten people, and each one changes their own copy.
- To take the box away, somebody would have to walk out with it under their arm. Copying the file makes no noise and leaves no empty space. **That is why asking matters more on a computer than on paper.**
- Rui remembers. The card says "Iara", and he knows that there are two Iaras in the class and that one of them prefers to be called Lia. The program only knows what has a field.

# preveja
## Searching for the exact name fails more often than you imagine
The program finds the person with `c["name"] == name`. Predict: which of these five ways of typing find somebody?

```python rodar
contacts = ["iara", "josé luiz"]
for typed in ["Iara", "iara ", "Jose Luiz", "José Luís", "Lia"]:
    clean = typed.strip().lower()
    print(typed, "|", typed in contacts, "|", clean in contacts)
```

The second column is the exact search. The third comes after cleaning. Cleaning solves capitals and spaces. It does not solve the accent, the `s` in place of the `z`, or the name by which the person is called.

This has been measured. Peter Christen, of the Australian National University, cites a study of three hospital databases: from 23% to 36% of the names did not match when equality was required [@christen2006, p. 3]. And he gives a warning that changes the conversation. A common word has one correct spelling. **A name often has several, and none of them is wrong** [@christen2006, p. 3, 5]. The program that "corrects" `Thaís` to `Tais` did not clean the data. It changed somebody's name.

So when the search finds nothing, the best message is not "does not exist". It is "I did not find it with this spelling".

## Do you think the data will come when you ask?
Now a prediction about people. Researchers publish papers with a promise: "the data are available on request". Of every 100 who promise, how many deliver?

Mirko Gabelica and colleagues asked. Among 1,792 papers whose authors said that they were willing to share, 1,669 requests had no reply or received a no. The data arrived in 123 cases, 6.8% [@gabelica2022]. Caroline Savage and Andrew Vickers had tried earlier, on a smaller scale. Ten requests brought one data set [@savage2009].

It is too soon to conclude that people lie. Read the reasons in the second study: a change of job, lack of time, the work of tidying the data, the wish to finish their own analysis. The only request that was met teaches something too. The person wanted to know what it was for. After a conversation about the plan and the fields needed, they sent everything, well organised, within a few hours [@savage2009].

Compare that with what Jillian Wallis and colleagues saw when they followed a research centre for ten years, with 43 interviews. About half the people had already received a direct request for data, and they said that they had met it. The person asking was almost always somebody known and trusted. The conditions most often mentioned were publishing first and receiving the credit [@wallis2013].

::: debate Do the studies contradict each other?
One found 7% delivery. The other found people who say that they deliver. The situations differ. In the first, strangers wrote to people who had published a general promise. In the second, colleagues asked colleagues, and the account comes from those who received the request, who tend to remember best what they did well.

The lesson's reading is modest: a written policy alone does not make data travel. What helps is trust, a clear purpose and little work for the person handing it over. All three depend on how you ask.
:::

# rodar
## The power fails in the middle of writing
Lúcia asked what happens if the power fails. You do not have to wait for a storm. You can imitate it: write only a piece of the text and see what is left.

```python rodar
import json
from pathlib import Path

path = Path("contacts.json")
contacts = [{"name": "Iara"}, {"name": "Davi"}, {"name": "Noa"}]
path.write_text(json.dumps(contacts), encoding="utf-8")

contacts.append({"name": "Caio"})
text = json.dumps(contacts)
path.write_text(text[:30], encoding="utf-8")
print(path.read_text(encoding="utf-8"))
```

The whole class became a card and a half. Writing erases the old one **before** finishing the new one. If something interrupts it, you have neither.

The repair is not to touch the good file until the new one is ready. Write to another file and, at the end, swap the name.

```python rodar
import json
from pathlib import Path

path = Path("contacts.json")
new = Path("contacts.new")
contacts = [{"name": "Iara"}, {"name": "Davi"}, {"name": "Noa"}]
path.write_text(json.dumps(contacts), encoding="utf-8")

contacts.append({"name": "Caio"})
text = json.dumps(contacts)
new.write_text(text[:30], encoding="utf-8")
print("stopped halfway:", len(json.loads(path.read_text())))

new.write_text(text, encoding="utf-8")
new.replace(path)
print("went to the end:", len(json.loads(path.read_text())))
```

```svg alt="In step one, the good file with 3 people stays untouched while the new one is written beside it. In step two, the new one takes the name and the book has 4 people" legenda="The good file leaves the scene only when the other is complete. If writing stops in step 1, the version with 3 people still holds."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="20" y="30" fill="#e6edf3" font-size="18" text-anchor="start" font-weight="700">1. Write beside it</text><rect x="16" y="44" width="172" height="66" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="102" y="72" fill="#34d399" font-size="17" font-weight="700" text-anchor="middle" font-family="monospace">contacts.json</text><text x="102" y="96" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="400">3 people</text><rect x="212" y="44" width="172" height="66" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="298" y="72" fill="#facc15" font-size="17" font-weight="700" text-anchor="middle" font-family="monospace">contacts.new</text><text x="298" y="96" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="400">in progress</text><path d="M298 112C298 150 210 142 202 178" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M195 174l6 11 8-9z" fill="#facc15"/><text x="20" y="166" fill="#e6edf3" font-size="18" text-anchor="start" font-weight="700">2. Swap the name</text><rect x="114" y="190" width="172" height="66" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="218" fill="#34d399" font-size="17" font-weight="700" text-anchor="middle" font-family="monospace">contacts.json</text><text x="200" y="242" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="400">4 people</text><text x="200" y="282" fill="#a9b7c6" font-size="16" text-anchor="middle" font-weight="400">stopped early? the 3 remain</text></svg>
```

With the name swap, whoever opens `contacts.json` finds the old class or the new one, and never a piece. The swap is **atomic**: it happens completely or not at all. The POSIX standard, followed by Linux and macOS, requires that, and Python's documentation records the requirement when it describes `os.replace` [@pyos]. Both files have to be on the same disk.

::: limite Atomic does not mean stored for ever
The swap protects you from a program that stops. A power cut is harsher, because the operating system may delay and reorder what it sends to the disk. Thanumalayan Pillai and colleagues examined eleven widely used programs, among them Git and SQLite. They found 60 points where a crash at the wrong moment could cause trouble [@pillai2014, p. 433]. The risks changed with the file system.

If experienced people stumble there, your address book can start with two defences: the name swap and a backup copy somewhere else. Anyone who needs a stronger guarantee uses a database ([aula:transacao]).
:::

## Two people write, and one disappears
Now the problem that needs no power cut. On Monday morning, Rui opens the address book to correct Iara's number. Téo opens the same book to add Caio. Each has a copy in memory.

```python rodar
import json
from pathlib import Path

path = Path("contacts.json")
start = [{"name": "Iara", "phone": "5550-21"}]
path.write_text(json.dumps(start), encoding="utf-8")

rui = json.loads(path.read_text())
teo = json.loads(path.read_text())
rui[0]["phone"] = "5550-55"
teo.append({"name": "Caio", "phone": "5550-90"})
path.write_text(json.dumps(rui), encoding="utf-8")
path.write_text(json.dumps(teo), encoding="utf-8")

for person in json.loads(path.read_text()):
    print(person["name"], person["phone"])
```

Caio went in. Rui's correction disappeared, with no error and no warning. This is called a **lost update**. Hal Berenson and colleagues described it precisely for databases: one reads, the other writes, and the first writes on top, based on what it had read [@berenson1995, p. 7].

Think of Tuesday's conversation. Rui says: "I corrected that yesterday". Marta looks at the book, and the number is the old one. Rui looks careless, or a liar. Téo does not even know that he erased something. **The program created a conflict between two people who did everything right.** Before looking for who was wrong, ask whether the system let somebody's work vanish.

# linhas
## A name identifies nobody
The project uses the name to find the card. It works until a second Iara joins. Then the program changes the first one's number, and nobody notices.

It gets worse if somebody stores the address book as a dictionary with the name as key. See what happens when reading JSON text with a repeated key:

```python rodar
import json

text = '{"Iara": "5550-21", "Iara": "5550-88"}'
print(json.loads(text))
```

The first Iara is gone. Python's module keeps the last value and gives no warning [@pyjson]. The JSON standard recommends that names be unique. It also says that, with repetition, the behaviour is unpredictable: some programs keep the last value, others give an error [@rfc8259, section 4].

::: definicao Identifier
An **identifier** is a value that points to a single record and does not change when the person changes. A phone number changes. A name changes. A number with no meaning, such as `17`, has no reason to change.
:::

The program chooses the number: the largest that already exists, plus one.

```python rodar
contacts = [
    {"id": 1, "name": "Iara", "phone": "5550-21"},
    {"id": 2, "name": "Iara", "phone": "5550-88"},
]
following = max([c["id"] for c in contacts], default=0) + 1
contacts.append({"id": following, "name": "Caio", "phone": "5550-90"})
for c in contacts:
    if c["name"] == "Iara":
        print(c["id"], c["name"], c["phone"])
```

A search by name now returns **a list of candidates**, and the person chooses by number. `default=0` answers for the empty book.

::: teorema No number repeats
If the address book starts with no repeated numbers and grows only by this rule, it stays free of repeats.
:::

::: demonstracao
Let $m$ be the largest number present, or 0 if the book is empty. The new one is $m + 1$, larger than all the others. So it is different from each of them. The old ones did not change and were already different from one another. Removing cards creates no repetition. $\blacksquare$
:::

The rule has a hole that the proof does not hide. If you remove card 3, which was the largest, the next one will also be 3. An old note saying "card 3" now points to another person. The repair is to keep the last number used in the file, and never go back.

## The name of the field chooses who fits in the book
Now the second axis of the lesson, in one line of code: `"name"`. Which name? Marta wants the one on the enrolment form, because it has to match the documents. Téo wants the one that the class uses. One student has been called Dani for years and asks: "do not put the other name on a list that everybody will see".

| Choice | What it gains | What it costs |
|---|---|---|
| one field, with the enrolment name | it matches the papers | it exposes Dani, and Téo does not recognise half the names |
| one field, with the name in use | the class recognises itself | Rui cannot check it against the enrolment |
| two fields: `name` to show and `enrolment_name` in the office only | each person sees what they need | more work, and somebody has to decide who sees the second |

The third is the best in this case, and its cost is not small. Rui now has to keep two names correct. Marta has to say in writing who may see the enrolment one. And the class list should not even have the second field. **Data that is not in the file cannot leak from it.**

The W3C, the group that looks after web standards, gives similar advice to people who design forms. Ask whether you really need to separate given name and family name. Accept spaces, hyphens and one-letter names. And, if you are going to speak to the person, ask how they would like to be called [@w3cnomes].

The dispute over the field has already become law. In Brazil, a decree of 2016 requires the records of the federal government to have a "social name" field, shown prominently. It is the name by which a *travesti* or transsexual person identifies and is recognised. The civil name accompanies the record and serves only for internal administrative use [@decreto8727, arts. 1 and 3]. The decree covers federal bodies. State and municipal schools follow the rules of their own network; ask yours.

Maria Lúcia Lima studied what happened in the state of Pará after the government authorised the social name in public schools in 2008. The thesis records opposition and difficulties in applying the rule, and listened to the life stories of eight people. It concludes that inclusion depends on many factors, and that inclusion policies are one of them [@lima2013]. A field does not settle respect. Its absence gets in the way every day.

## Line by line through a request for data
Asking well spares the other person from imagining the worst. Compare two messages from Téo to Rui.

- "Hi, I need the class spreadsheet. It's urgent!"
- "Hi, Rui. Marta asked for a group for rain warnings. I need the name and phone number of those who agree to join, and nothing else. She and I will see the list. I will delete it in December. If a number is wrong, I will tell you. Could it be by Thursday?"

| Part | What it prevents |
|---|---|
| what for | the data later serving something else |
| which fields | receiving addresses and marks for no reason |
| who will see it | surprise |
| until when | forgotten copies |
| what you give back | only one side gaining |
| when you need it, truthfully | invented urgency |

The first three rows are also principles in the law: a stated purpose, use compatible with it and the minimum necessary [@lgpd, art. 6, I to III]. Whoever asks like this has already done half the analysis that a company would do.

# quebre
## Thursday, 5 o'clock: "copy it, nobody will notice"
A storm is forecast for Friday. Marta wants the warning group today. Rui left at 4 and is back only on Monday. Téo found the office spreadsheet open in a shared folder: name, phone number, address, parents' names, notes. He says: "copy only the phone numbers. It is for their own good".

Téo is not a villain. He is truly worried. The folder was open. And the hurry is real.

- **Marta** wants nobody out in the street with the water rising.
- **Téo** wants to keep his promise.
- **Rui** is not there to answer. If the copy turns up with an old number, he is the one who will hear the complaint.
- **The families** gave the number for enrolment. They might agree to a group. Nobody asked.
- **You** want to help, and you know how to program the copy in ten lines.

| Choice | Gain | Cost |
|---|---|---|
| Copy now and explain later | the group exists today | the data served something else without anyone knowing; the person who looks after it finds out from others |
| Wait for Rui | everything in order with the office | the storm does not wait |
| Ask Marta to send the warning herself, through the school's list; and open the group on Monday, with those who want to join | the warning goes out on Friday, and the numbers do not change hands | Marta has more work today; the group starts small; Téo is frustrated |

The third is the best. It comes from a question: **do you need the data or the result?** Téo needed the warning to arrive. The list was one way, and there was another. Marta represents whoever decides on the use, and can use the school's list to send a warning about the school.

What is lost is real. If the group existed, people could reply "I am stuck at the bus stop". A one-way warning does not allow that. Say the loss out loud, so that somebody solves it before the next storm.

And the open folder? Tell Rui and Marta, without an audience: "the office folder is open to the class. I copied nothing. I thought it better that you knew today". **An open door is not permission.** And whoever reports without accusing is more likely to be heard. If it is a real leak, the school has duties under the law and should call the person who handles that.

## Why Rui holds on to the cards
It is tempting to call Rui possessive. Start with the simplest explanation: he answers for the mistakes and almost never gets the credit.

Marshall Van Alstyne, Erik Brynjolfsson and Stuart Madnick studied why so many companies failed when they tried to bring all their data together in one place. The reason was not technical. Whoever handed over the data lost autonomy or gained nothing from it, and stopped looking after it [@vanalstyne1995]. If you take the cards from Rui to "modernise", the new address book starts out right and ages quickly.

David Constant, Sara Kiesler and Lee Sproull found a curious distinction in three experiments. People felt that **expertise** was more their own than a program that they had made. Even so, they were more willing to share the expertise than the program [@constant1994]. These were imagined situations, on paper. The lesson's inference: Rui may refuse "give me the file" and gladly accept "show me how you know which numbers are old". The second question treats what he knows as valuable. And it is often what you need most.

There is a limit. Holding on to information in order to be indispensable does exist. If Rui always refuses, with no reason and no date, take the fact to whoever decides: "I asked on the 3rd and the 10th; I need this for that; what is the way?". No adjectives.

## When the system decides which name is real
In 2014, a community in the San Francisco area challenged Facebook, which required a "real name". Accounts were suspended when the name looked false. Those affected included drag performers, trans people, survivors of abuse and Native Americans. In one case, after the person proved who they were, the company reactivated the account with the name cut short: Lance Brown Eyes became Lance Brown [@haimson2016].

Oliver Haimson and Anna Lauren Hoffmann analysed the policy and show that the problem did not lie in rare cases. The rule itself assumed one kind of name: no common words, not too many parts, the same as on the document. The company apologised in public and kept the policy [@haimson2016].

Your project has the same choice in miniature. `parts = line.split()` assumes that a name has a single word. "Ana Clara" breaks the program, and the message says that **she** typed it wrong. Separate by `;`, as in the market till, and the name fits whole.

## Eight systems and the same data typed eight times
At a federal institute in Brazil, the offices of 22 campuses maintained eight systems that did not talk to each other. Juldair Delpupo listened to the people who work there. One of the main complaints was repeated work: typing the same data in several places [@delpupo2025]. The dissertation treats the missing connection as something created by companies that sell ready-made solutions, not as a law of nature.

Keep that scene for the day when you hear "you only have to export and import". Each new copy is one more card for Rui to correct. **Whoever creates a parallel address book also creates the work of keeping it the same**, and usually leaves that work to somebody else.

# agora
## Joining the copies without erasing anybody
In the lost update, the second person to write erased the first. There is a way out: keep the starting version as well and compare the three. The program below does that by card number. `base` is what both of them read.

```python rodar
base = {1: "5550-21", 2: "5550-34", 3: "5550-60"}
rui = {1: "5550-55", 2: "5550-34", 3: "5550-61"}
teo = {1: "5550-21", 2: "5550-34", 3: "5550-69", 4: "5550-90"}

joined = {}
conflicts = []
for card in sorted(set(base) | set(rui) | set(teo)):
    before = base.get(card)
    one = rui.get(card)
    other = teo.get(card)
    if one == other or other == before:
        value = one
    elif one == before:
        value = other
    else:
        conflicts.append((card, one, other))
        value = before
    if value is not None:
        joined[card] = value
print(joined)
print("ask about:", conflicts)
```

Rui's correction on card 1 stayed. Card 4, from Téo, went in. On card 3 both made changes, to different values, and **the program does not choose**. It keeps the old value and says so. The same happens if both create a card 5 for different people: numbering in separate copies causes conflicts too.

::: teorema What this rule guarantees
If only one side changed a card, that change goes in. If both changed it to different values, the card appears in `conflicts`.
:::

::: demonstracao
Suppose that only one side made a change. Then the other is equal to `before`. If the one who did not change it was Téo, the first condition holds, and Rui's value stays. If the one who did not change it was Rui, then the two differ and Téo differs from `before`. The first condition fails, the second holds, and Téo's value stays. Now suppose that both changed it to different values. Neither is equal to `before`, and they differ from each other. Both conditions fail, and the card goes to `conflicts`. A missing card counts as `None`, and the argument is the same. $\blacksquare$
:::

```svg alt="Table of three cards. On 1 only Rui changed and his value wins. On 3 both changed and the result is a question mark. On 4 only Téo has it and it goes in" legenda="Read each row from left to right. The question mark is not a failure of the program: it is the place where a person has to decide."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="40" y="30" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">card</text><text x="130" y="30" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">Rui</text><text x="230" y="30" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">Téo</text><text x="340" y="30" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">result</text><rect x="10" y="46" width="380" height="62" rx="8" fill="#17202c"/><text x="40" y="84" fill="#e6edf3" font-size="20" text-anchor="middle" font-weight="700">1</text><text x="130" y="72" fill="#facc15" font-size="18" text-anchor="middle" font-weight="700">…55</text><text x="130" y="96" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="400">changed</text><text x="230" y="72" fill="#a9b7c6" font-size="18" text-anchor="middle" font-weight="700">…21</text><text x="230" y="96" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="400">same</text><rect x="304" y="56" width="72" height="42" rx="8" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="340" y="84" fill="#34d399" font-size="19" text-anchor="middle" font-weight="700">…55</text><rect x="10" y="118" width="380" height="62" rx="8" fill="#17202c"/><text x="40" y="156" fill="#e6edf3" font-size="20" text-anchor="middle" font-weight="700">3</text><text x="130" y="144" fill="#facc15" font-size="18" text-anchor="middle" font-weight="700">…61</text><text x="130" y="168" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="400">changed</text><text x="230" y="144" fill="#facc15" font-size="18" text-anchor="middle" font-weight="700">…69</text><text x="230" y="168" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="400">changed</text><rect x="304" y="128" width="72" height="42" rx="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="340" y="156" fill="#fb8b8b" font-size="19" text-anchor="middle" font-weight="700">?</text><rect x="10" y="190" width="380" height="62" rx="8" fill="#17202c"/><text x="40" y="228" fill="#e6edf3" font-size="20" text-anchor="middle" font-weight="700">4</text><text x="130" y="228" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="400">none</text><text x="230" y="216" fill="#facc15" font-size="18" text-anchor="middle" font-weight="700">…90</text><text x="230" y="240" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="400">new</text><rect x="304" y="200" width="72" height="42" rx="8" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="340" y="228" fill="#34d399" font-size="19" text-anchor="middle" font-weight="700">…90</text></svg>
```

This method is called a **three-way merge**, and you will meet it again when two people change the same file in Git ([aula:conflito]).

Who resolves the conflict? The program could have a rule: "the last one wins" or "Rui always wins". Those are decisions about people dressed up as code. "The last one wins" rewards whoever takes longest. "Rui wins" recognises the person who looks after the cards, and ignores that Téo may have spoken to the person yesterday. For a phone number, the best source is the person. Ask them.

## The address book that survives a bad day
This version brings the pieces together: card numbers, names with spaces, a search that returns candidates and writing with a name swap after **every** change.

```python rodar
import json
from pathlib import Path

path = Path("contacts.json")
new = Path("contacts.new")
data = {"last": 0, "people": []}
if path.exists():
    data = json.loads(path.read_text(encoding="utf-8"))

commands = [
    "add;Iara;5550-21",
    "add;Ana Clara;5550-34",
    "add;Iara;5550-88",
    "find;iara",
    "change;3;5550-99",
    "remove;3",
    "add;Caio;5550-90",
    "change;7;5550-00",
]
for line in commands:
    action, *rest = [x.strip() for x in line.split(";")]
    people = data["people"]
    if action == "find":
        wanted = rest[0].lower()
        for p in people:
            if p["name"].lower() == wanted:
                print("found:", p["id"], p["name"], p["phone"])
        continue
    if action == "add":
        data["last"] += 1
        card = {"id": data["last"], "name": rest[0]}
        card["phone"] = rest[1]
        people.append(card)
    else:
        found = [p for p in people if str(p["id"]) == rest[0]]
        if not found:
            print("I did not find card", rest[0])
            continue
        if action == "change":
            found[0]["phone"] = rest[1]
        elif action == "remove":
            people.remove(found[0])
    text = json.dumps(data, ensure_ascii=False)
    new.write_text(text, encoding="utf-8")
    new.replace(path)

final = json.loads(path.read_text(encoding="utf-8"))
for p in final["people"]:
    print(p["id"], p["name"], p["phone"])
```

In `action, *rest = ...`, the asterisk keeps in a list everything that was left over. Caio got number 4, not the 3 that Iara left behind, because `last` never goes down.

Three limits, stated before somebody finds them. Two people at the same time still lose changes; the three-way merge is missing. An incomplete command still stops the program. And removing takes the card out of the file, but not out of the backup copies.

## The note that goes with the file
A file with no explanation becomes a mystery in six months. Leave a text of a few lines beside it:

::: exemplo README.txt for the address book
What it is for: emergency warnings for the class. Fields: number, name in use and phone number. Who decides on the use: Marta. Who corrects it: Rui. Who sees it: Marta, Rui and Téo. Where it came from: each person gave their own, in March. When to delete it: on the last day of classes. Found a mistake? Speak to Rui.
:::

It is a few lines, and it answers almost every future quarrel.

## Exercises
The written ones do not have a single answer. They are marked from 0 to 5.

::: exercicio 1. What is left?
The program writes straight to `contacts.json`, without the name swap, and stops after writing 30 characters. What will `json.loads` do the next time somebody opens the address book?

::: solucao
It will give an error, because the text ends in the middle of a card. The message speaks of a string that started and did not end.

```python rodar falha
import json

json.loads('[{"name": "Iara"}, {"name": "Da')
```

That is better than it looks: the error shows up at once. Worse would be a cut that left a valid, shorter text.
:::
:::

::: exercicio 2. Two orders
In the lost update example, swap the order of the two writes. Who loses now? Is there an order in which nobody loses?

::: solucao
If Téo writes first and Rui last, Caio disappears. No order saves both, because each copy was read **before** the other's change. What saves them is reading again after the other has written, or merging the three versions.
:::
:::

::: exercicio 3. A hidden conflict
Rui deleted card 2, because the person left the class. Téo did not touch it. What does the merge do? And what if Téo had changed the phone number on it?

::: solucao
In the first case, `other == before`, so Rui's value holds, which is `None`, and the card leaves. In the second, both made changes, and the card goes to `conflicts`.

```python rodar
before, one, other = "5550-34", None, "5550-35"
print(one == other or other == before, one == before)
```

Both conditions are false. That is a good result: "delete" against "correct" is a question for people. The program still keeps the old value until somebody answers, and that has to be in the note.
:::
:::

::: exercicio 4. In writing: the request
You want to make a list of the class's birthdays. Rui has everybody's date of birth. Write the request, in up to 90 words. First, decide whether you need to ask him at all.

::: solucao
You may not need to. The list is for wishing people a happy birthday. That calls for the day and month, not the year. And each person can give their own, or not. One answer: "Hi, everyone. If you want to be on the birthday list, send me the day and month by Friday, with the name you prefer. The list stays on the classroom wall until December. You do not need to explain if you would rather not."

If you are going to ask Rui: "Hi, Rui. I want to put together the birthday list. Instead of me receiving the dates, could you send my invitation to the class? Those who want to will reply to me."

**Marking, from 0 to 5.** Says what it is for (1). Asks only for day and month, or explains why more is needed (1). Gives the person in the data the chance to say no without explaining (2). Says who sees it and until when (1).
:::
:::

::: exercicio 5. Out loud: telling Rui
Imagine that you did copy the numbers on Thursday. The group already has 20 people. It is Monday, and Rui has recently arrived. Say out loud what you tell him, in up to 40 seconds. Say, too, what you lose.

::: solucao
"Rui, on Thursday I copied the phone numbers from the spreadsheet for the rain group, without talking to you. It was wrong, and I wanted you to hear it from me. Téo and I have the file. I will delete it today. I am going to tell Marta and ask the group who wants to stay. Is there anything else I should do?"

**Marking, from 0 to 5.** Tells him before he finds out (1). Says exactly what was copied and where it is (1). Does not hide behind the hurry or behind Téo (1). Brings the repair, with a time (1). States the loss (1): Rui may close the folder and check everything that you ask for, for a while. He has a reason.
:::
:::

::: exercicio 6. A choice with a cost: the field
Marta tells you to include the field "mother's name" in the address book, "because it has always been there". There are people brought up by a grandfather, by two fathers, by an aunt. Propose a field, write a message to Marta and say what is lost.

::: solucao
"Marta, what does the school use this field for? If it is to know whom to call in an emergency, `emergency_contact` works for everybody, and each person says who it is. If an official document requires the mother's name, we can keep that field in the office only."

What is lost is the link with the old cards. Somebody will have to convert them or ask again, and it will probably be Rui. If an outside report requires the old field, the school will keep both.

**Marking, from 0 to 5.** Asks about the purpose before proposing (1). The new field describes the function, not the shape of the family (1). Admits that there may be a legal requirement (1). Says who does the work of converting (1). Writes to Marta without accusing her of anything (1): "it has always been there" is usually habit, not intention.
:::
:::

::: exercicio 7. Long-distance test: three requests on the same day
On the same day, three requests arrive for the address book. (a) The nurse from the health centre wants the numbers to announce a vaccination day. (b) The neighbourhood English school offers scholarships and wants to send advertising. (c) A student's brother wants her new number, because "she changed it and didn't tell me". Answer each in up to three sentences. Say who decides and what remains uncertain.

::: solucao
**(a)** The purpose is good and is different from the original one. The decision is Marta's, with whoever handles these matters at the school. A way out without handing over the list: the school sends the announcement on behalf of the health centre. Uncertain: there may be a legal obligation that changes the answer.

**(b)** Do not hand it over. The school can put up a poster, and those who want to will contact the course. The scholarships do not change whose number it is.

**(c)** Do not hand it over, and do not even confirm that the number changed. "I do not give out anybody's number. I can tell her that you asked." She may have a reason that you do not know. If there is any sign of danger, take it to the coordination the same day.

**Marking, from 0 to 5.** Separates a good purpose from permission (1). In (a), offers the result without the list and says who decides (1). In (b), refuses without a sermon (1). In (c), protects the student without accusing the brother (1). Says what is not known (1).
:::
:::

## A research plan that fits in one term
**Question.** Does a request that offers "do the sending yourself" get further than a request for the list?

1. **Who.** Groups and associations at a university that keep contact lists, with approval from the ethics committee.
2. **How.** Random assignment between two texts with the same purpose. One asks for the list. The other asks the group to pass on an invitation itself.
3. **Measures.** How many agree, how many days they take, and how many people in the group answer the invitation.
4. **Threats.** Agreeing is not doing: check that the invitation went out. And one group may talk to another about the odd request that it received.

# lembrar
## Can personal data have an owner?
The sentence "the data is mine" sounds plain, and it divides specialists. Three answers compete.

**Treat it as property.** Nadezhda Purtova argues that pretending nobody owns it does not leave the data free. It ends up with whoever has more power to fence it off. For her, the right question is not **whether** there should be property, but **whose** [@purtova2015].

**Treat it as a right of the person.** Brazilian law speaks of entitlement and gives people rights that they can exercise at any time, such as seeing, correcting and, in certain cases, deleting their data [@lgpd, arts. 17 and 18]. A right of that kind does not work like the sale of a bicycle.

**Treat it as something collective.** A network of Indigenous Peoples and researchers proposed the CARE principles: collective benefit, authority to control, responsibility and ethics. They remind us that data can speak of a whole people, and that opening everything to everybody repeats a history in which others decided [@carroll2020].

The third answer appears even in your address book. The phone number belongs to one person. The **list** says who studies together, and that is information about the group. One person can authorise their own number. Nobody alone authorises the list.

## What is firm and what is open
**Firm.** The numbering that does not repeat and the three-way merge are proved, within the conditions written down. The lost update is a sequence of steps, not bad luck [@berenson1995]. The JSON standard does not guarantee what happens with repeated names [@rfc8259, section 4].

**Likely.** A written promise, alone, does not make data circulate [@gabelica2022; @savage2009]. The setting was science; in a school or a company it may be different.

**Open.** How much does each copy that others make cost the person who looks after the data? The study at the federal institute shows how tired people are of typing things again [@delpupo2025], but it does not measure hours. To investigate, count for a month the corrections made more than once for the same person. The threat: people who are overloaded also stop taking notes.

## One step up
A **principal** does not argue about whether Thursday's copy was pretty or ugly. They ask why the right way took four days and the wrong way took ten minutes, and create a right way that takes an hour. A **director** notices that Rui answers for the quality and decides nothing, and that Marta decides and never sees the mistakes. They bring the two things closer, and thank Rui by name.

Both readings return with theory and data in [aula:donosdados3]. The dispute over the meaning of words continues in [aula:glossario] and [aula:linguagem].

## To take with you on Monday
1. Write down whom the data is about, who decides, who looks after it and who uses it.
2. Ask whether you need the data or the result.
3. Ask with the purpose, the fields, who sees it and until when.
4. An open door is not permission. Tell the person who looks after it.
5. Give the cards numbers. A name does not identify.
6. Ask how the person wants to be called, and show that name.
7. Write to another file and swap at the end.
8. When two changes clash, show both to somebody who knows.
