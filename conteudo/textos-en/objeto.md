# ideia
## A function that changes one point at a time
The first pass defined object storage as pairs of key and content. That can be said with precision, and the precision explains almost every surprise in the subject.

::: definicao Object storage
The bucket is a function $B$ that takes each key in a finite set of texts to a content. The operations are:
- **write** $(k, v)$: the function now gives $v$ at $k$, and nothing changes at the other keys;
- **read** $k$: returns $B(k)$ or reports that $k$ is not in the set;
- **delete** $k$: takes $k$ out of the set, if it was there;
- **list** $p$: returns, in order, the keys that start with the text $p$.
:::

Notice what does **not** appear. There is no operation that alters part of a content: whoever wants to change one byte writes the whole object again. There is no operation that changes two keys together. And there is nothing called a folder.

The S3 guide promises both halves of that definition in so many words. Changes to one key are atomic: a reader gets the old value or the new one, never a mixture. And there is no atomic change across keys [@s3bemvindo]. Keep the second sentence. "Watch it run" shows what it costs, and [aula:tabelaaberta] is the story of how to get round it.

## Why would anyone throw folders away?
An ordinary file system keeps a tree. To find `photos/2026/choir.jpg`, it opens the root, looks for `photos`, opens it, looks for `2026`, opens it, looks for the file. Each step is a lookup. In return, renaming `photos` touches a single place.

Object storage turns the bargain round. The whole key is the address, and finding is one lookup. Renaming, on the other hand, touches every key.

| | Tree of folders | Map of keys |
|---|---|---|
| find something 10 levels down | 10 steps, or a cache | 1 step |
| rename a folder with $n$ files | 1 change | at least $n$ writes |
| create a thousand files in the same place, at once | they compete for the same folder | there is no folder to compete for |
| list what is "inside" | read the folder | walk along a stretch of the list |

The idea comes from research in the 1990s, and more than ten years later it was still seeking wide adoption in industry, according to the IBM team that helped to standardise it [@factor2006]. We read the abstract. What made it common was the cloud.

## The folder is coming back, by another door
People who analyse data miss the tree, and the suppliers have returned it as an option. In Azure, you switch on a **hierarchical namespace**, and renaming a directory becomes the update of one entry. The guide warns that, once on, it cannot be switched off [@azurehns]. Google offers buckets in which the folder exists and is renamed in one atomic operation [@gcshns]. Amazon has a special type of bucket, in a single zone, with an operation that renames an **object** [@s3renomear].

So the sentence "object storage has no folders" holds for the ordinary bucket, and not for every product on the shelf. Ask which of the two you have before repeating the sums in this lesson.

And a tree at cloud scale charges for itself. Researchers and engineers at Baidu measured five real namespaces in the company's service: the average path depth was above 10, and the maximum reached 95. Resolving the path alone could take 89% of the time of a metadata operation. In the design they had been using, many programs creating directories in the same place brought throughput down by 99.7% [@li2025, p. 928, 931 and 932]. They built a new system for it. The numbers come from the company that sells it.

## Neighbours the key gets confused with
- **Table partition.** `day=2/` in a key is a promise about the content, made by whoever writes. The storage knows nothing of it. See [aula:particao].
- **Storage class.** What it costs to keep and re-read each object is in [aula:classearmaz].
- **Address by content.** Some systems work out the key from the bytes. The same file always lands in the same place, and a changed file gets another one. A dissertation at the University of Brasília proposed that arrangement for the documents of a state audit court, to check integrity and avoid repeated copies [@ferreira2014, p. 11, 12 and 23]. In S3, you choose the key.

# imagine
## The cloakroom where you write the ticket
The scene is right about the main thing: the whole ticket is the address, and "blue" is not a room. It misleads in four ways.

**In a cloakroom, the attendant hands out the ticket. Here, you write it.** If two people write the same text, the second coat takes the place of the first, and nobody is told. "Line by line" shows how to ask to be told.

**There is a list of tickets, and it is in order.** That is why "all those that start with blue" gets a quick answer. The blue room does not exist. The blue stretch of the list does.

**The coat comes out whole or not at all.** You do not swap a button over the counter. You hand the whole coat back with the same ticket.

**The ticket travels.** Somebody copied it into an email, a report, a poster. The cloakroom does not know who holds copies. When you change the text on the ticket, those people are left with a piece of paper that leads nowhere. It is the part that hurts most, and it is the subject of "Break it on purpose".

# preveja
## The missing slash brings extra people
A school keeps coursework by class. The request is "list class 1". How many files come?

```python rodar
keys = [
    "class/1/ana.pdf",
    "class/1/bia.pdf",
    "class/10/caio.pdf",
    "class/11/duda.pdf",
    "class/2/eva.pdf",
    "Class/1/fabio.pdf",
]
for prefix in ("class/1", "class/1/"):
    found = [k for k in keys if k.startswith(prefix)]
    print(f"{prefix!r:11} {len(found)}", found)

dates = ["9-april", "10-april", "2026-04-09", "2026-04-10"]
print(sorted(dates))
names = ["zebra", "água", "Zoe", "abelha"]
print(sorted(names, key=lambda n: n.encode("utf-8")))
```

With the prefix `class/1`, four come: two from class 1, one from 10 and one from 11. The service does not know where a number ends. It compares letter by letter. The slash at the end is what says "it stops here".

The mistake turns up in listings, where it is comic, and in three other places, where it is not: the routine that deletes, the permission rule and the expiry rule. All of them use a prefix.

Notice `Class` too, with a capital letter. To S3 it is another key. Whoever expects `class/1/` to bring Fábio's work will think he did not hand it in.

## The order is that of the bytes
The second half of the program shows another forecast that fails. `10-april` comes before `9-april`, because the comparison starts at the first character, and 1 is smaller than 9. Written as `2026-04-09`, the date falls into order, because every field has a fixed size and the largest comes first.

With letters the surprise is different: `Zoe` comes before `abelha`, and `água` goes to the end. The order is that of the bytes in UTF-8. The standard that defines UTF-8 says this order matches that of the character numbers, and adds that it is almost never the order a culture would use [@rfc3629, section 1]. Do not sort people's names by key.

## Success does not mean it was found
Three polite answers that hide a mistake:

| What you ask | What the service answers | What you understand |
|---|---|---|
| list a prefix nobody uses | success, with an empty list | "no data today" |
| delete a key that does not exist | success | "deleted" |
| write over somebody else | success | "saved" |

The first is the most expensive. Someone renames `sales/` to `shop-sales/`. The nightly routine lists `sales/`, finds zero files and ends in green. The morning dashboard shows zero sales or, worse, repeats yesterday's number. Treat an empty list as suspect whenever the normal thing is for something to be there.

## People think in folders
If the folder does not exist, why not drop it from the conversation as well? Because it works for people. Bergman and colleagues followed the use of folders and tags by 75 people in an email service and 23 on an ordinary computer. In both cases, people preferred folders, to store and to find. In a controlled task, with tags, they found less and more slowly [@bergman2013]. We read the abstract, and these are personal files, not a company's collections.

The consolation is that there is no need to choose. The storage keeps keys, and the screen draws folders. The trouble starts when whoever uses the screen believes that renaming there is cheap.

# rodar
## How a folder that does not exist is listed quickly
The short part said the service works out the group on the spot. If there are ten thousand photos in `photos/2025/` and `photos/2026/`, did it read all of them to sum them up in two lines? It need not. The list is in order, and the keys of a group are neighbours. Once the group is found, it can jump past it.

::: experimento Ten thousand keys in three steps
`bisect_left` finds a position in a sorted list by cutting it in half, without walking along it.
```python rodar
from bisect import bisect_left


def build():
    older = [f"photos/2025/{i:04}.jpg" for i in range(4000)]
    newer = [f"photos/2026/{i:04}.jpg" for i in range(6000)]
    loose = ["minutes/may.txt", "photos/cover.jpg"]
    return sorted(older + newer + loose)


keys = build()


def right_after(text):
    return text[:-1] + chr(ord(text[-1]) + 1)


def listing(prefix, slash):
    objects, groups, steps = [], [], 0
    i = bisect_left(keys, prefix)
    while i < len(keys) and keys[i].startswith(prefix):
        steps += 1
        rest = keys[i][len(prefix) :]
        if slash and slash in rest:
            group = prefix + rest.split(slash)[0] + slash
            groups.append(group)
            i = bisect_left(keys, right_after(group))
        else:
            objects.append(keys[i])
            i += 1
    return objects, groups, steps


objects, groups, steps = listing("photos/", "/")
print(objects, groups, "in", steps, "steps")
print("no delimiter:", listing("photos/", "")[2], "steps")
```
:::

```svg alt="A strip with the keys in order; two full blocks, 2025 and 2026, are skipped by yellow arcs" legenda="The strokes are keys. The program touches the first of each block, notes the group and jumps past it. The dot follows the path."
<svg viewBox="0 0 400 210" font-family="system-ui"><rect width="400" height="210" fill="#0f1419"/><text x="12" y="24" fill="#a9b7c6" font-size="15" text-anchor="start">the list, in order</text><rect x="12" y="70" width="26" height="44" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="25.0" y="136" fill="#a9b7c6" font-size="15" text-anchor="middle">notes</text><rect x="41" y="70" width="140" height="44" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><path d="M57 74V110" stroke="#6aaeff" stroke-width="1.5" opacity=".6"/><path d="M72 74V110" stroke="#6aaeff" stroke-width="1.5" opacity=".6"/><path d="M88 74V110" stroke="#6aaeff" stroke-width="1.5" opacity=".6"/><path d="M103 74V110" stroke="#6aaeff" stroke-width="1.5" opacity=".6"/><path d="M119 74V110" stroke="#6aaeff" stroke-width="1.5" opacity=".6"/><path d="M134 74V110" stroke="#6aaeff" stroke-width="1.5" opacity=".6"/><path d="M150 74V110" stroke="#6aaeff" stroke-width="1.5" opacity=".6"/><path d="M165 74V110" stroke="#6aaeff" stroke-width="1.5" opacity=".6"/><text x="111.0" y="136" fill="#6aaeff" font-size="15" text-anchor="middle">photos/2025/</text><rect x="184" y="70" width="150" height="44" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><path d="M201 74V110" stroke="#34d399" stroke-width="1.5" opacity=".6"/><path d="M217 74V110" stroke="#34d399" stroke-width="1.5" opacity=".6"/><path d="M234 74V110" stroke="#34d399" stroke-width="1.5" opacity=".6"/><path d="M251 74V110" stroke="#34d399" stroke-width="1.5" opacity=".6"/><path d="M267 74V110" stroke="#34d399" stroke-width="1.5" opacity=".6"/><path d="M284 74V110" stroke="#34d399" stroke-width="1.5" opacity=".6"/><path d="M301 74V110" stroke="#34d399" stroke-width="1.5" opacity=".6"/><path d="M317 74V110" stroke="#34d399" stroke-width="1.5" opacity=".6"/><text x="259.0" y="136" fill="#34d399" font-size="15" text-anchor="middle">photos/2026/</text><rect x="337" y="70" width="50" height="44" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="362.0" y="136" fill="#facc15" font-size="15" text-anchor="middle">cover</text><path d="M47 66Q118.5 26 190 66" fill="none" stroke="#facc15" stroke-width="3"/><path d="M190 66Q274.5 26 359 66" fill="none" stroke="#facc15" stroke-width="3"/><text x="12" y="172" fill="#e6edf3" font-size="15" text-anchor="start">ten thousand keys, three steps</text><text x="12" y="196" fill="#facc15" font-size="15" text-anchor="start">each jump skips a whole group</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M47 66Q118.5 26 190 66Q274.5 26 359 66"/></circle></svg>
```

::: teorema The jump loses nothing
In a sorted list, the keys that share a beginning $p$ occupy one continuous stretch. So the program above returns every object and every group in the prefix, each one once, and takes one step per item in the answer.
:::
::: demonstracao
**The stretch is continuous.** Let $a < b < c$ in character order, with $a$ and $c$ starting with $p$. If $b$ did not start with $p$, either $b$ would be a proper piece of the beginning of $p$, and then $b < a$; or $b$ would differ from $p$ at some position, the first of them with a smaller letter, and then $b < a$, or a larger one, and then $b > c$. All three cases contradict $a < b < c$.

**The jump is safe.** A group $g$ ends in the slash. The keys that start with $g$ are one continuous stretch, and the program goes to the first key that is not smaller than "$g$ with its last letter replaced by the next one". Every key that starts with $g$ is smaller than that text, and no key above the stretch and below it exists, because it would have to start with $g$. So the jump lands exactly at the end of the stretch.

**One step per item.** Each turn of the loop adds one object or one group, and no group comes back, because the jump went past all of its keys.
:::

The program is a model made for this lesson. S3 does not publish how it does it, and the guide states the effect: the total number of keys in the bucket and the use of a prefix or delimiter do not affect listing performance much [@s3listar].

What does affect it is the size of the **answer**. Each page brings up to 1,000 keys [@s3listar]. A million keys are a thousand pages, and each page can only be requested after the previous one, because that one carries the token for going on. At 100 milliseconds a page, an invented figure, that is 100 seconds of looking at names. If you know how to split the prefix into ten, you can run ten queues at once.

## Renaming has a floor, and it is the number of objects
::: teorema The least it costs to change a prefix
Suppose each write or copy request creates at most one key, and each delete request removes at most $d$. Changing the prefix of $n$ objects costs at least
$$ n + \left\lceil \frac{n}{d} \right\rceil $$
requests, and that number is enough.
:::
::: demonstracao
At the end, $n$ new keys exist that did not exist before. Each request creates at most one, so there are at least $n$. The $n$ old ones have to go, and each deletion takes away at most $d$: at least $\lceil n/d \rceil$. One request does not do both things. Copying each object and then deleting in groups of $d$ uses exactly that total.
:::

S3 accepts deleting up to 1,000 objects in one request [@s3apagar]. The exercise in the short part deleted them one by one. Compare:

| Objects | Deleting one by one | Deleting in groups of 1,000 | A real folder |
|---|---|---|---|
| 3 | 6 | 4 | 1 |
| 1,000 | 2,000 | 1,001 | 1 |
| 1,000,000 | 2,000,000 | 1,001,000 | 1 |

Grouping cuts almost half and does not change the nature of the problem. The last column explains why the suppliers brought the folder back. The copy also has a limit per object: up to 5 GB in one atomic operation; above that, it has to be copied in parts [@s3copiar].

## What is paid for pretending there are folders
Analysis programs were born in file systems. They write to a temporary place and, at the end, rename to the final one. Over objects, each pretence becomes a request.

Vernik and colleagues counted them. A Spark program with **one** task, producing **one** object, made 48 requests with one of the connectors of the time and 117 with the other. The connector they proposed made 8, because it writes straight to the final name [@vernik2017, p. 5]. In write-heavy workloads, it was up to 18 times faster [@vernik2017, p. 1]. These are measurements by the connector's own authors, from 2017, and the others have changed since.

The design lesson outlives the numbers: **choose the final name before writing**. That is the idea open tables took to its limit.

# linhas
## Line 14: the key lives in one place, and the bytes in another
`put_object` looks like a single action. Inside, there are two systems. One keeps the bytes. The other keeps the list that says where the bytes of each key are.

The authors of S3's storage node describe that split. The object is cut into pieces, and the pieces are copied onto several nodes. Each node is itself a keeper of keys and values, in which the key is the number of the piece. What links the customer's request to the pieces is a separate metadata subsystem [@bornholt2021, p. 2]. Each node's disk is divided into stretches that can only be appended to, and a deleted piece leaves a hole that a clean-up collects later [@bornholt2021, p. 2 and 3].

```svg alt="On the left, a list links each key to the numbers of its pieces; on the right, three disks hold numbered, repeated pieces" legenda="Pieces 7 and 12 make up the first file, and each is on two disks. No disk knows the word photos. The copies are an example."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><text x="12" y="24" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">list of keys</text><rect x="12" y="36" width="204" height="122" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="22" y="64" fill="#e6edf3" font-size="15" text-anchor="start">…/choir.jpg</text><text x="206" y="64" fill="#facc15" font-size="15" text-anchor="end" font-weight="700">7, 12</text><text x="22" y="100" fill="#e6edf3" font-size="15" text-anchor="start">…/stage.jpg</text><text x="206" y="100" fill="#facc15" font-size="15" text-anchor="end" font-weight="700">3, 9</text><text x="22" y="136" fill="#e6edf3" font-size="15" text-anchor="start">cover.jpg</text><text x="206" y="136" fill="#facc15" font-size="15" text-anchor="end" font-weight="700">5</text><text x="388" y="24" fill="#34d399" font-size="16" text-anchor="end" font-weight="700">disks</text><rect x="262" y="36" width="126" height="34" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="268" y="41" width="34" height="24" rx="4" fill="#facc15"/><text x="285" y="58" fill="#10151c" font-size="15" text-anchor="middle">7</text><rect x="308" y="41" width="34" height="24" rx="4" fill="#33445a"/><text x="325" y="58" fill="#e6edf3" font-size="15" text-anchor="middle">3</text><rect x="348" y="41" width="34" height="24" rx="4" fill="#33445a"/><text x="365" y="58" fill="#e6edf3" font-size="15" text-anchor="middle">5</text><rect x="262" y="78" width="126" height="34" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="268" y="83" width="34" height="24" rx="4" fill="#facc15"/><text x="285" y="100" fill="#10151c" font-size="15" text-anchor="middle">12</text><rect x="308" y="83" width="34" height="24" rx="4" fill="#facc15"/><text x="325" y="100" fill="#10151c" font-size="15" text-anchor="middle">7</text><rect x="348" y="83" width="34" height="24" rx="4" fill="#33445a"/><text x="365" y="100" fill="#e6edf3" font-size="15" text-anchor="middle">9</text><rect x="262" y="120" width="126" height="34" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="268" y="125" width="34" height="24" rx="4" fill="#33445a"/><text x="285" y="142" fill="#e6edf3" font-size="15" text-anchor="middle">3</text><rect x="308" y="125" width="34" height="24" rx="4" fill="#facc15"/><text x="325" y="142" fill="#10151c" font-size="15" text-anchor="middle">12</text><rect x="348" y="125" width="34" height="24" rx="4" fill="#33445a"/><text x="365" y="142" fill="#e6edf3" font-size="15" text-anchor="middle">9</text><path d="M216 60H258M216 60L258 98" stroke="#facc15" stroke-width="2.5" fill="none"/><text x="12" y="186" fill="#6aaeff" font-size="15" text-anchor="start">the name exists only in the list</text><text x="12" y="210" fill="#34d399" font-size="15" text-anchor="start">the disks hold numbered pieces</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M216 60H284"/></circle><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M216 60L258 98H284"/></circle></svg>
```

This explains two things in the lesson. The name `photos/2026/choir.jpg` exists only in the list. The disks never see it, and so there would be no folder to rename in them. And it explains why renaming **could** be cheap: changing the name in the list does not require moving a single byte. The ordinary bucket does not offer that operation, and Amazon's special bucket does, for one object at a time [@s3renomear]. The price of copying belongs to the interface, and not to physics.

The same team tells how it comes to trust that code. For each part, they wrote a small model of the expected behaviour, about 1% of the size of the original, and they compare the two with random sequences of operations, including crashes in the middle. That stopped 16 defects before production [@bornholt2021, p. 2]. The reference model for one complicated component, the article says, is a map from keys to values. It is the definition at the start of this lesson.

## Strong reads have a date of birth
"After writing, whoever reads sees the new version" was not always true. The Stocator article, from 2017, spends whole sections defending itself from listings that did not show a newly created object, or that still showed a newly deleted one [@vernik2017, p. 4]. Bermbach and Tai measured that delay in S3 over two years and saw the behaviour change without notice, to the point of recommending constant measurement [@bermbach2014]. We read the abstract.

Today the guide promises strong reads for writing, deleting and listing, in every region [@s3bemvindo]. Much old advice, of the "wait a few seconds before listing" type, aged with that change. Some still stands: the bucket's **settings** may still take a while to apply, and the same guide warns of it.

## Two people, the same key
The guide also says what happens when two writes compete for one key: the one with the latest timestamp wins, and whoever wants something else builds their own lock [@s3bemvindo]. Or uses a **condition**.

::: experimento Three ways of writing the same booking
The program imitates, in memory, the answers the guide describes. The writes happen one after the other, without the real contest between machines.
```python rodar
from hashlib import md5

bucket = {}


def tag(key):
    if key in bucket:
        return md5(bucket[key].encode()).hexdigest()[:6]
    return None


def write(key, who, if_absent=False, if_tag=None):
    if if_absent and key in bucket:
        return 412
    if if_tag and tag(key) != if_tag:
        return 412
    bucket[key] = who
    return 200


r = "booking.txt"
print("no condition:", write(r, "Ana"), write(r, "Bia"), bucket[r])
bucket.clear()
print("if absent:   ", write(r, "Ana", if_absent=True), write(r, "Bia", if_absent=True), bucket[r])
seen = tag(r)
print("if unchanged:", write(r, "Caio", if_tag=seen), write(r, "Duda", if_tag=seen), bucket[r])
```
:::

With no condition, Ana wrote, received success and lost the booking without knowing it. With the condition "only if it does not exist yet", written `IfNoneMatch="*"` in `boto3`, Bia receives code 412 and learns that she came second. With "only if unchanged", or `IfMatch`, Caio writes only if the object is still the one he read, and Duda, who read the same version, is refused.

The guide describes both conditions and the result of a contest: the first write to finish wins, and the following ones receive 412 [@s3condicional]. It looks like little. It is the part that makes it possible to build almost everything else, and [aula:tabelaaberta] builds a table with it.

## In the middle of the change, readers see both worlds
Changing a prefix takes time. What exists if the program stops halfway?

::: experimento The interrupted change
```python rodar
def rename(keys, old, new, stop_at=None):
    store, requests = set(keys), 0
    for before in sorted(c for c in keys if c.startswith(old)):
        after = new + before[len(old) :]
        for action in ("copy", "delete"):
            if requests == stop_at:
                return store, requests
            if action == "copy":
                store.add(after)
            else:
                store.discard(before)
            requests += 1
    return store, requests


keys = {f"photos/{i}.jpg" for i in range(4)}
for stop in (None, 3, 4):
    store, requests = rename(keys, "photos/", "images/", stop)
    left = sum(c.startswith("photos/") for c in store)
    print(
        f"stopped at {str(stop):>4}: {left} in photos/, "
        f"{len(store) - left} in images/, total {len(store)}"
    )
store, _ = rename(keys, "photos/", "images/", 3)
left = {c for c in store if c.startswith("photos/")}
end, requests = rename(left, "photos/", "images/")
print("starting again:", sorted(end | (store - left)), requests)
```
:::

Stopped after the third request, there are 3 objects in one place and 2 in the other. There are four photos, and whoever adds up both sides counts five.

::: teorema Copying before deleting never loses anything
If each object is copied to its new key and only then the old one is deleted, then, wherever the program stops, every content is under at least one key. And starting again over the old keys that remain finishes the job.
:::
::: demonstracao
Look at one object. Before the copy, the old key exists. Between the copy and the deletion, both exist. After the deletion, the new one exists. At no moment are both missing. On starting again, those that still have the old key are copied once more, with the same content to the same new key, which changes nothing, and then deleted.
:::

The guarantee holds if nobody writes to the old key during the change. If somebody writes between the copy and the deletion, that person's write vanishes. In practice, a safe change has three phases: copy everything, switch those who read and those who write, and only some days later delete the old keys. The grand name for this is in [aula:strangler].

# quebre
## A prefix that is too short deletes the neighbour
The short part showed a deletion that deletes nothing. The opposite is worse. The program lists `class/1`, without the slash, and deletes everything that came: classes 10 and 11 go as well. No request fails, because every key existed.

There is an extreme version. The prefix comes from a variable, and the variable arrives empty. Every key starts with the empty text. The routine deletes the bucket. The lesson [aula:custodados] tells of a real clean-up that deleted the wrong directory on a supercomputer.

Four defences, from the cheapest to the safest:
1. **Refuse an empty prefix or one with no slash at the end.** Two lines of code, in a single place.
2. **Count first and stop if it goes beyond what was expected.** "I was going to delete 40, I found 4,000" is the best error message there is.
3. **Separate listing from deleting.** Write the list to a file, let somebody look at it, and delete what is in it, and not what a new listing brings.
4. **Switch versioning on.** Deleting now hides, and there is a way back. How to do it is taught in [aula:s3].

The automatic expiry rule deserves the same attention, because it runs with nobody watching. The guide warns that it takes no exceptions by prefix: you cannot say "everything in `photos/`, except `photos/covers/`" [@s3expirar]. And what it deletes from a bucket without versions does not come back.

## The folder that is an empty file
When you click "create folder" on the AWS screen, you write a zero-byte object whose key ends in a slash [@s3chaves]. It does not show on the screen. It shows to programs, and spoils three sums: the count of files comes out one too many, the routine expecting a CSV receives an empty one, and the test "is there anything in the folder?" answers yes. Filter out keys that end in a slash and have size zero.

There is the reverse case, which is more alarming. A "folder" without that marker vanishes from the screen when the last object leaves it. Somebody opens a ticket saying the folder was deleted. Nobody deleted it: it was only the common beginning of the keys there were.

## The name that stayed in the address
The archive, the town, the people and the numbers in this scene are fictional.

Barra do Meio is a fishing village. In the 1970s a scholar, Professor Prado, recorded work songs, stories and home remedies there. They make 240 thousand clips, digitised in 2015 and kept in a bucket, with keys like this:

```text
prado-collection/1974/reel-12/track-03.wav
```

In April, Zélia wrote to the archive on behalf of the village association. On track 3 of reel 12, the singer is Dona Ercília, her mother. "My mother's name is nowhere. His is on 240 thousand. We want it out."

Amaro looks after the bucket. He looked at the request and did the sum you already know: 240 thousand copies and 240 group deletions. An afternoon of machine time. He answered that it could be done, and almost started.

Lourdes, who helps researchers, got there first. A search in university repositories had found 1,130 works that cite the address of some track. Once the key changed, all 1,130 would point to nothing. "There are theses about Barra do Meio written by people from Barra do Meio", she said. One was by a niece of Zélia's.

```svg alt="The old address, with the collector's name, points to a neutral code, which points to a page with the singer's name" legenda="The address stops saying who is who. The page says it, and the page can be corrected without breaking anything. The dot follows an old citation."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><rect x="12" y="14" width="376" height="50" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="24" y="45" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">prado-collection/1974/reel-12/track-03.wav</text><path d="M200 64V88" stroke="#a9b7c6" stroke-width="3" stroke-dasharray="6 4"/><text x="214" y="82" fill="#a9b7c6" font-size="15" text-anchor="start">leads to the new</text><rect x="100" y="92" width="200" height="42" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="119" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">recording/0074-3121</text><path d="M200 134V158" stroke="#a9b7c6" stroke-width="3"/><rect x="12" y="160" width="376" height="76" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="24" y="186" fill="#e6edf3" font-size="15" text-anchor="start">sung by:</text><text x="24" y="210" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">Ercília, Zélia's mother</text><text x="24" y="229" fill="#a9b7c6" font-size="15" text-anchor="start">recorded by: Prado</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M200 64V160"/></circle></svg>
```

### What each one was protecting
Zélia was not talking about technology. She was talking about who owns a voice. She had already been told, in 2015, that the name would go in "in the next phase".

Lourdes was defending those who had cited, and a principle: a broken reference takes away the proof of other people's work. She was also defending ten years of her own service, and said so.

Amaro wanted to solve it. He realised later that he had answered "it can be done" to a question that was not his alone.

Otília directs the archive. The Prado family pays part of its upkeep. She did not say so at the first meeting. She said it at the second, when Zélia asked why the matter had stalled.

### An address is not a label
Tim Berners-Lee wrote, in 1998, about addresses on the Web, and the text seems made for this table. Whoever changes an address never knows who was left with the old one. And almost nothing should go into the name: he lists authorship, subject and status among the things to leave out, because all of them change [@bernerslee1998]. It is the opinion of the person who designed the system, and not a study.

The damage has been measured elsewhere. Klein and colleagues examined more than a million references to Web pages, taken from 3.5 million articles published between 1997 and 2012. One article in five had at least one reference that no longer led to what the author saw. Among articles that cite the Web, it was seven in ten [@klein2014]. These are articles in science, technology and medicine, and about ordinary pages.

There is research on Zélia's side too. Hannah Turner studied the history of cataloguing at a large museum in Washington and showed how the rules of description in the 19th century left out the knowledge of the peoples the objects came from [@turner2015]. We read the abstract. The omission was not one person's forgetfulness: it was in the form. Today there are labels created so that communities can add their own information to the record of a collection they do not control [@iccrom2025]. Notice the verb. They add to the **record**, and do not touch the address.

### Three ways out, and what each takes from someone
| Way out | What it solves | Who loses |
|---|---|---|
| Change `prado-collection` to `barra-do-meio` | the name goes today | 1,130 works; and, at the next disagreement, everything again |
| Leave the key and put the right names on the page | nobody breaks | Zélia: Prado's name stays in every copied address |
| Change one last time to a code with no meaning, and keep a redirect | no name in the address, and the old ones work | the team, which no longer understands anything by looking at a key; and somebody has to look after the redirect for ever |

Zélia listened to the third and asked the best question of the afternoon: "So you take his name out and don't put ours in either?".

There was no technical answer to that. A neutral code ends the fight over the address and, with it, the chance of putting things right in that place. The recognition would have to come from another. They agreed as follows. The key becomes a code, such as `recording/0074-3121`. The old address leads to the new one. The page for each track opens with the name of the person singing, written as the family wishes, and Prado's moves to "recorded by". The association alone decides what to show, including whether a track goes offline: some are prayers that should not be public.

It was also agreed who pays. The redirect went into the fixed budget, with Lourdes's name beside it, because it was the part that would die first.

The price came quickly. Amaro spent months unable to find anything by eye, and one afternoon he deleted the wrong test, because `0074-3121` and `0074-3112` look alike. The Prado family complained, and Otília had to tell them what she had avoided telling the village. And, of the 240 thousand clips, the association had managed to name 3,100 by the end of the first year. The rest still say "unidentified voice", which is more honest than before, and still hurts.

::: exercicio The folder with the department's name
Your company keeps contracts in `legal-south/2024/...`. The departments were reorganised, and "Legal South" no longer exists. The new director asks you to change the name "by Friday". Twelve systems read that prefix; you know which seven of them are. Answer in up to seven lines.
:::
::: solucao
One version: "The old name can be gone from the screen by Friday, and I recommend leaving the keys alone. Twelve systems read that prefix, and today I can only name seven. If I change it, the other five will list zero contracts, with no error at all. I propose: on Friday, the screen shows the new name. By the end of the month, I switch on the access log and find the five. New contracts already go into `contract/` with their number, and no department name, so that the next reorganisation costs nothing. If there is a legal reason for the old name to leave the key, tell me, because then the plan changes."

**Marking, from 0 to 5.** Meets what the person wants to see on the date asked (1). Explains that the failure would be silent (1). Has a way of finding the unknown readers (1). Takes out of the key what will change again (1). Asks what would make the plan change (1).
:::

**One step up.** A principal writes a one-line rule for the archive and for the company: into the key goes what does not change, and the rest goes into a catalogue. And keeps the list of who reads each prefix before needing it. Whoever leads looks at the second meeting. The matter did not stall for lack of technique. It stalled because dependence on a funder was kept out of the conversation, and Zélia had to guess. Said early, it was a constraint. Said late, it looked like a secret.

::: limite What this part does not guarantee
The three studies cited deal with neighbouring things: Web pages, personal files and museum catalogues. The link with keys in a bucket belongs to this lesson. We did not find, in this search, a measure of how many references to cloud objects break when a key changes. Rights over recordings, image and traditional knowledge call for someone who knows the law: the scene is not legal advice.
:::

# agora
## Exercises, from basic to qualification
::: exercicio What the listing returns
A bucket has `a.txt`, `b/1.txt`, `b/2.txt`, `b/c/3.txt`, `ball.txt`. What comes back from: (a) prefix `b`, with no delimiter; (b) prefix `b`, with delimiter `/`; (c) prefix `b/`, with delimiter `/`?
:::
::: solucao
(a) Four objects: the three in `b/` and `ball.txt`. (b) One object, `ball.txt`, and one group, `b/`. The three inside have a slash after the prefix and become a single group. (c) Two objects, `b/1.txt` and `b/2.txt`, and one group, `b/c/`.
:::

::: exercicio How many requests?
A bucket has 2.5 million objects under a prefix. How many listing pages are needed? How many requests to change the prefix, deleting in groups of 1,000? And, at 200 copies a second, how long does it take?
:::
::: solucao
2,500 pages. Copies: 2,500,000. Deletions: 2,500. Total writes: 2,502,500 requests. At 200 copies a second, 12,500 seconds, close to three and a half hours, for the copying alone. The rate is invented. For all that time two worlds exist.
:::

::: exercicio Deleting before copying
A colleague proposes saving space: read the object into memory, delete the old one and write the new one. Show at which point a crash loses data, and say what changes if the bucket has versioning.
:::
::: solucao
Between the deletion and the write, the content exists only in the program's memory. If it crashes there, it is over. The theorem in the lesson depends on there always being a key with the content, and here there is an interval with none. With versioning, the old version is still kept, and the loss becomes recovery work. The space saved vanishes too, because the old version takes up room.
:::

::: exercicio An expiry that does not go as planned
You want to delete the records in `logs/` that are over 30 days old and keep `logs/audit/` for ever. The expiry rule uses a prefix and takes no exceptions. Give two solutions and the cost of each.
:::
::: solucao
**Separate by name:** write the audit outside `logs/`, in `audit/`. The cost is changing whoever writes, and moving what already exists. **Mark the objects:** put a "disposable" tag on the ordinary records and make the rule apply to the tag. The cost is that every program that writes has to remember the tag, and forgetting fails to the safe side: it keeps too much.

The first is sturdier, because a name is not forgotten. What does not count: creating a separate rule for every other subfolder. On the day a new folder appears, nobody will remember.
:::

::: exercicio Continuous stretches and their opposite
The theorem shows that keys with the same **beginning** are neighbours. Show, with an example, that those with the same **ending** are not. What does that say about listing "every `.csv`"?
:::
::: solucao
`a.csv`, `b.txt`, `c.csv`: the first and the third end alike, and there is another in between. There is no stretch to jump. To find every `.csv`, the service or your program has to look at every key. If that question is common, put the format at the start of the key or keep a separate catalogue. It is the same conversation as in [aula:indice]: one order answers one question well.
:::

::: exercicio Qualification level: design the keys
A network of clinics is going to store 40 million scan images. Reads are by patient, during the appointment. A monthly report goes through everything that came in during the month. The law may require one person's images to be removed. Clinics join and leave the network. Patients change record number when two files are merged. Propose the key and what stays out of it.
:::
::: solucao
**The conflict.** Grouping by patient serves the appointment and the removal, and forces the report to go through everything. Grouping by month serves the report, and scatters the patient. No key does both.

**One defensible answer.** Key: `scan/<scan code>`, where the code is generated once and says nothing. A catalogue in a database keeps scan, patient, clinic, date and key. The appointment and the removal ask the catalogue by patient; the report asks by date. Merging two files changes one row in the catalogue and no image. The names of the clinic and the patient stay out of the key: the clinic changes, and keys turn up in logs and copied addresses, where personal data should not be.

**Another.** Key `patient/<internal code>/<scan>`, with a patient code that is not the one on the record. It works without the catalogue during the appointment, which helps if that goes down. It loses when files are merged, which now moves objects, and on the report, which needs a separate list.

**The price of the first.** The catalogue becomes a critical part. Without it, 40 million images are anonymous. It needs a backup and a regular check: keys with no row in the catalogue and rows with no key.

**Marking, from 0 to 10.** Shows that the two kinds of read are in conflict (2). Leaves out of the key what changes, with the reason (2). Deals with merged files (1). Deals with removal, including old versions and copies (2). Accepts the cost of the catalogue and protects it (2). Puts no personal data in the key (1).
:::

## A piece of research that fits into a month
**Question.** How much of the information contained in your keys has stopped being true?

**Method.** Draw 300 keys at random from a bucket more than two years old. For each piece between slashes, write down what it claims: department, system, project, date, status. Ask someone who knows whether it is still true.

**Data.** The share of false pieces, by type and by age.

**Threats.** Whoever answers may not know that the department changed its name. One bucket does not represent the others. And "false" has degrees: `final-v2` was born doubtful.

**What to do with the result.** If department and project age quickly and date does not, you have a measured argument for the rule on what goes into a key.

# lembrar
## What is proof, what was measured and what is choice
| Claim | What kind it is |
|---|---|
| Keys with the same beginning are neighbours, and a group can be jumped | proved in this lesson |
| Changing a prefix costs at least one write per object | proved, if each request creates at most one key |
| Copying before deleting never loses anything | proved, if nobody writes in between |
| Reads are strong and a change applies per key | the supplier's promise [@s3bemvindo] |
| Avoiding the rename took requests from 117 down to 8 | measured by those who made the tool, in 2017 [@vernik2017] |
| A tree at cloud scale charges for lookups and for contention | measured by those who run one [@li2025] |
| Leaving meaning out of the key | choice: it gains stability and loses legibility |

**How far we read.** Of the 22 works in this lesson, four were seen only in the abstract: Factor, Bergman, Bermbach and Turner. The documentation pages were read on 30 December 2026 and change without notice.

::: debate Give the folder back, or learn to live without it?
**Give it back.** Microsoft argues that analysis programs write to a temporary place and rename, and that without a real directory that change can take longer than the analysis itself [@azurehns]. Baidu built a system to have both things across billions of objects [@li2025].

**Live without it.** Vernik and colleagues answer from the other side: the problem is the habit of renaming, and not the missing folder. Write straight to the final name [@vernik2017]. Open tables follow that path.

**What decides.** If you control the programs that write, change the habit. If you have to run old programs that rename, the real folder buys time. In Azure, read first the sentence about not being able to switch it off.
:::

## Open questions
::: aberto What it costs to keep the tree
Li and colleagues show a point at which the tree works, with one index server per namespace [@li2025, p. 928]. **What is missing** is an independent comparison, with prices, between the tree and the flat list on the same workload. **Method:** the same sequence of operations in one supplier's two modes. **Threat:** licences that forbid publishing tests.
:::

::: aberto References that outlive the change
Klein and colleagues measured the loss for Web pages [@klein2014]. **Question:** and for cloud data cited in articles and reports? **Data:** addresses of public buckets in texts of various ages. **Measure:** answers, answers with other content, does not answer. **Threat:** only public buckets can be seen.
:::

## Where to take this
- In [aula:particao], how many objects to create and of what size.
- In [aula:tabelaaberta], how a list in a file replaces the change of names.
- In [aula:s3], versions, deletion with a way back and permission by prefix.
- In [aula:catalogo], where to put the meaning that left the key.

Two questions for Monday. **"Which routine of ours ends well when the list comes back empty?"** and "which word in our keys is no longer true?".
