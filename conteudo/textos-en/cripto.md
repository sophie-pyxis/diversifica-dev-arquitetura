# ideia
## Encryption swaps a large secret for a small one
The Ipê Archive has millions of pages that need to stay secret. After encrypting, it has a 32-byte key that needs to stay secret. The problem has shrunk a great deal and has not gone away. In 1979, Adi Shamir wrote the sentence that sums up the subject: to protect data we can encrypt it, and to protect the encryption key we need **another** method, because encrypting again changes the problem instead of solving it [@shamir1979, p. 612].

That is why this lesson says so little about algorithms. The mathematics of encryption is published, reviewed and ready in a library. What each organisation has to work out for itself is the rest: where the key lives, who uses it, when it changes, who recovers it and who has the power to destroy it.

::: definicao Envelope
A pair $(w, c)$ in which $c$ is the data encrypted with a **data key** drawn at random for it, and $w$ is that data key encrypted with a **wrapping key**, also called the master key. Whoever has the wrapping key opens $w$, obtains the data key and opens $c$. The pair can be kept in an ordinary place. The wrapping key cannot.
:::

The vocabulary changes from document to document, and it helps to have the table at hand:

| In this lesson | In standards and in the cloud | What it does |
|---|---|---|
| Data key | *data-encryption key*, DEK | Encrypts a file, a row or a message |
| Wrapping key, or master | *key-wrapping key*, *key-encrypting key*, KEK | Encrypts other keys [@barker2020, p. 41] |
| Key service | *key management service*, KMS | Keeps the masters, uses them on request and records it |
| Key vault | *hardware security module*, HSM | Equipment that uses the key without letting it out |

## The secret lives in the key, and not in the method
There is a temptation to hide the way of encrypting as well. Jerome Saltzer and Michael Schroeder already rejected it in 1975, among the eight protection principles they published. The mechanism should not depend on attackers being ignorant of it, but on the possession of keys, which are easier to protect. When method and key are separate, many people can review the method without putting the secret at risk [@saltzer1975].

The administrative consequence is large. If the method is public, anyone can audit the Archive's design, including whoever lost the tender. What must not circulate fits in a short list of values, and each one has an owner. An organisation that answers "we cannot tell you how we encrypt" is saying, without meaning to, that it does not know where its secret lives.

The same principle gives you a test for products. "Our own secret, military-grade algorithm" is a phrase with three faults. Prefer the name of a public standard and an explanation of how the key is kept.

## Encryption at rest protects against someone who takes the disk
"Data is encrypted at rest" is a sentence that appears in almost every security questionnaire. It is true, and it answers a narrow question. To find out what it protects against, ask where the data becomes readable again.

```svg alt="Table of four places to encrypt against three attacks: disk and database only stop someone who takes the disk; the application also stops someone who gets on the database server; only encryption at the reader's end also stops someone with the login" legenda="Read each row. The first two protect against the same attack. The third assumes that the key is not on the invaded server."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="160" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">takes</text><text x="160" y="43" font-size="15" text-anchor="middle" fill="#a9b7c6">the disk</text><text x="254" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">enters</text><text x="254" y="43" font-size="15" text-anchor="middle" fill="#a9b7c6">the server</text><text x="348" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">has</text><text x="348" y="43" font-size="15" text-anchor="middle" fill="#a9b7c6">the login</text><text x="12" y="86" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Disk</text><rect x="116" y="58" width="88" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="160" y="85" font-size="15" text-anchor="middle" fill="#34d399">stopped</text><rect x="210" y="58" width="88" height="44" rx="8" fill="#4a2529" stroke="#fb8b8b" stroke-width="2"/><text x="254" y="85" font-size="15" text-anchor="middle" fill="#fb8b8b">reads</text><rect x="304" y="58" width="88" height="44" rx="8" fill="#4a2529" stroke="#fb8b8b" stroke-width="2"/><text x="348" y="85" font-size="15" text-anchor="middle" fill="#fb8b8b">reads</text><text x="12" y="140" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Database</text><rect x="116" y="112" width="88" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="160" y="139" font-size="15" text-anchor="middle" fill="#34d399">stopped</text><rect x="210" y="112" width="88" height="44" rx="8" fill="#4a2529" stroke="#fb8b8b" stroke-width="2"/><text x="254" y="139" font-size="15" text-anchor="middle" fill="#fb8b8b">reads</text><rect x="304" y="112" width="88" height="44" rx="8" fill="#4a2529" stroke="#fb8b8b" stroke-width="2"/><text x="348" y="139" font-size="15" text-anchor="middle" fill="#fb8b8b">reads</text><text x="12" y="194" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Application</text><rect x="116" y="166" width="88" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="160" y="193" font-size="15" text-anchor="middle" fill="#34d399">stopped</text><rect x="210" y="166" width="88" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="254" y="193" font-size="15" text-anchor="middle" fill="#34d399">stopped</text><rect x="304" y="166" width="88" height="44" rx="8" fill="#4a2529" stroke="#fb8b8b" stroke-width="2"/><text x="348" y="193" font-size="15" text-anchor="middle" fill="#fb8b8b">reads</text><text x="12" y="248" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Reader only</text><rect x="116" y="220" width="88" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="160" y="247" font-size="15" text-anchor="middle" fill="#34d399">stopped</text><rect x="210" y="220" width="88" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="254" y="247" font-size="15" text-anchor="middle" fill="#34d399">stopped</text><rect x="304" y="220" width="88" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="348" y="247" font-size="15" text-anchor="middle" fill="#34d399">stopped</text><text x="200" y="296" font-size="15" text-anchor="middle" fill="#a9b7c6">where it is encrypted, and who still reads</text></svg>
```

When encryption is on the disk, the operating system opens everything at start-up. Someone who steals the disk switched off reads nothing. Someone who gets into the running server reads what the server reads. With encryption in the database something similar happens: the database decrypts for whoever queries it. Moving encryption up to the application changes the picture, as long as the key is **not** on the invaded server. And none of the first three rows stops someone who came in with an authorised person's password, because for that person the system decrypts on purpose.

The last row, in which only the reader has the key, protects against the provider itself and charges a high price. Word search stops working on the server, password recovery becomes data loss, and nobody can help the person who forgot.

Notice that the first three rows are all "encrypted at rest". A useful answer to the questionnaire says **in which layer**, **who can decrypt** and **against which attack**. An encrypted disk also has a second merit, which questionnaires forget: it makes disposal possible, and that is the subject of the next section.

## Two opposite losses pull the key in opposite directions
A key can go wrong in two ways. Someone who should not have it **gets it**, and the secret is over. Or nobody has it any more, and the data is over. The remedy for one is poison for the other. More copies protect against loss and raise the chance of theft. A single copy reduces theft and leaves everything hanging by a thread.

Shamir describes both extremes almost in those words: a key in one well-guarded place disappears with one accident; several copies in several places multiply the breaches [@shamir1979, p. 612]. His scheme, which this lesson proves further on, is a way out of the deadlock.

There is a third situation, in which losing the key is the **goal**. In 1996, Dan Boneh and Richard Lipton proposed using encryption to make a system *forget*. Their problem was erasing a file that was already on several backup tapes, without rewriting the tapes. The idea is to record everything encrypted and, when it is time to forget, destroy the key. The data stays on the tape and no longer says anything to anyone [@boneh1996].

Both readings of the same property live together in the Ipê Archive. For the theatre plan, losing the key is the worst disaster. For the record of a person who asked for deletion, it is the way to meet the request in the backups too. A key system has to know which is which **before** the hard day.

## What stays with the neighbouring lessons
Swapping the value for a token, masking or anonymising belongs to [aula:protecao], which comes next. Storing people's passwords calls for another family of functions, in [aula:senha]. The secret that ended up in the repository is in [aula:segredovazado], and one provider's services are in [aula:awsseg]. The decision about who may ask to open belongs to [aula:zerotrust]. What the Brazilian regulator requires of banks is in [aula:cmn5274].

One confusion of names deserves a warning. The **quorum** in this lesson is a minimum number of people to recover a key. The one in [aula:quorum] is a minimum number of copies of a piece of data that have to answer. The arithmetic is similar, and the problem is another.

# imagine
## The building gets the change right and hides three things
**Where it is right.** Two hundred lockers, two hundred keys, one safe. Changing the safe's secret is quick because the secret does not touch the lockers. That is the economy of the envelope: what changes often is small, and what is large does not change.

**Where it misleads: a metal key is not copied by accident.** A digital key is copied when it is read. It is in the program's memory, in the log someone turned on to investigate a fault, in the server's backup. When the caretaker takes key 12 to open locker 12, in the digital world key 12 now also exists in her hand, and it may stay there.

**What it hides: who keeps the safe's secret.** If it is only the caretaker, her holiday locks the building. If it is every porter, the secret is no longer a secret. The story stops at the door of the safe, and that is where the work begins.

**What it hides: the key nobody returned.** A resident left in May and took a copy of the key to locker 40. Changing the safe's secret in June feels like a clean-up. Locker 40 still opens with her copy. Only changing the **lock** on 40 solves it, and that means emptying the locker and putting everything back. That is the right name for re-encrypting: changing the lock.

# preveja
## Five predictions that tend to fail
**"If I change the key, what leaked stops being valid."** People who predict this are thinking of passwords. Changing the password closes the door because the door consults the current password. Ciphertext does not consult anyone. It was closed with one key and opens with it for ever, on any computer. The change protects only what is encrypted **afterwards**, or what is re-encrypted.

**"The risk is someone breaking the cipher."** David Lazar and colleagues read 269 cryptography flaws published between 2011 and 2014. Only 17% were in cryptographic libraries. The other 83% were in programs that misused a good library [@lazar2014, p. 1-2]. Thirty-two were data stored with no encryption at all, and twenty-six were keys written inside the program [@lazar2014, p. 2]. The intruder does not open the safe. They find the key under the mat.

**"A library that is simple to use solves it."** Yasemin Acar and colleagues gave cryptography tasks to 256 people who program in Python, with five different libraries. Those with a lean interface reduced bad choices. Even so, weak documentation, missing examples and missing features around it, **such as a secure way of keeping the key**, made people stumble in both function and security [@acar2017]. That last gap is exactly the subject of this lesson.

**"I deleted the file, so it is gone."** Joel Reardon, David Basin and Srdjan Capkun reviewed the subject and start from the opposite: in the digital world, data is **not** securely deleted by default, and each layer, from the program to the disk controller, deletes in a different way [@reardon2013]. Flash drives keep copies in areas that the computer itself cannot reach [@chandramouli2025, p. 9]. It is one of the reasons to encrypt from the first day.

**"The quantum computer will break everything."** It will hit one part much harder. The family that exchanges keys and signs, RSA and elliptic curves, falls entirely before a large enough machine. The family that encrypts files, such as AES, is far less vulnerable, and NIST does not expect to have to replace it [@moody2026, p. 3-5]. The Ipê files, encrypted with a symmetric key, are on the calm side. The path their keys travel along may not be.

## A prediction about people
Ask in a meeting: "if the master disappears tonight, who can recover it, and how long would it take?". The team usually predicts that "the service takes care of it". That is an answer about the **durability** of the service. It does not cover the person who schedules the wrong key for deletion, the account closed for non-payment or the employee who left on bad terms and still has permission.

The documentation of one of the large providers is clear about this. Deleting a key is irreversible. The minimum wait is 7 days and the default is 30. And the service **cannot tell** how many ciphertexts depend on that key [@awsdel2026]. You know, or nobody does.

# rodar
The programs in this section use the same library as the lesson. All keys are drawn at random on your machine, live in memory and disappear when the program ends; none appears on the screen. If one day you need to keep a test key in a file, the name of that file goes into `.gitignore` **before** the file exists. These are experiments for understanding, and not parts to take into production.

## A swapped envelope opens without complaint
Authenticated encryption detects changes. If someone alters one byte of the 1950 plan, opening fails. And if someone alters nothing, and only puts the **whole** envelope of the 1987 plan in place of the 1950 one?

```python rodar
import os
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def seal(key, clear, context):
    nonce = os.urandom(12)
    return nonce + AESGCM(key).encrypt(nonce, clear, context)


def unseal(key, package, context):
    return AESGCM(key).decrypt(package[:12], package[12:], context)


def envelope(master, name, text, tie):
    data_key = AESGCM.generate_key(256)
    context = name.encode() if tie else None
    return (
        seal(master, data_key, context),
        seal(data_key, text.encode(), context),
    )


def read(master, name, package, tie):
    context = name.encode() if tie else None
    data_key = unseal(master, package[0], context)
    return unseal(data_key, package[1], context).decode()


def rehearsal(tie):
    master = AESGCM.generate_key(256)
    shelf = {
        "plan-1950": envelope(master, "plan-1950", "theatre, 3 floors", tie),
        "plan-1987": envelope(master, "plan-1987", "theatre, 5 floors", tie),
    }
    shelf["plan-1950"] = shelf["plan-1987"]
    try:
        return read(master, "plan-1950", shelf["plan-1950"], tie)
    except InvalidTag:
        return "refused"


print("Without context, plan-1950 says:", rehearsal(False))
print("With context, plan-1950 says:", rehearsal(True))
```

In the first line, the Archive hands over the wrong plan with complete confidence: the encryption is intact, the master is the right one, and the content belongs to another document. Nothing was broken. The question "was this package altered?" got a correct answer, and the question "is this package **this** document's?" was never asked.

The second line asks it. The document's name goes in as **associated data**: it is not encrypted, it is not secret, and it takes part in the check. Opening under another name fails. Key services offer this under the name of *context*. What to put in it: the record's identifier, the version of the format and the name of the system. What not to put in it: personal data, because the context usually appears in the usage log.

The `Fernet` of the first pass has no such field. For most early uses it is still a good choice, because it leaves fewer things to get wrong. When swapping between records matters, it obliges you to check the link outside, for example by writing the identifier inside the encrypted content and comparing it after opening.

## How many times a key can be used
Each time the program above encrypts, it draws 12 random bytes, the **number used once**. If two encryptions with the same key draw the same number, GCM mode loses its guarantee: NIST treats avoiding that repetition as almost as important as the secrecy of the key [@dworkin2007, p. 18]. Does the draw never repeat?

::: teorema The birthday bound
Drawing $q$ numbers at random among $2^{96}$, the chance of any repetition is at most $\dfrac{q(q-1)}{2 \cdot 2^{96}}$.
:::

::: demonstracao
There are $q(q-1)/2$ pairs of draws. In each pair, with the first number fixed, the second matches it with chance $1/2^{96}$. The chance that **some** event on a list happens is at most the sum of the chances of each one. Adding over the pairs gives the bound. $\blacksquare$
:::

```python rodar
from fractions import Fraction
from math import log2

for exponent in (20, 32, 40, 48):
    q = 2**exponent
    limit = Fraction(q * (q - 1), 2 * 2**96)
    print(f"2^{exponent} messages: chance of a repeat up to 2^{log2(limit):.0f}")
```

With $2^{32}$ messages, a little over 4 billion, the chance is close to one in 8.6 billion. That is the ceiling the standard sets for random numbers: the same key encrypts no more than $2^{32}$ times, adding up every machine that uses it [@dworkin2007, p. 21]. With $2^{48}$, the bound reaches one half.

The envelope solves this without anyone having to count. Each file has its own data key, used once or a few times. The master encrypts only keys, and the total of wrapped keys grows slowly. One large provider's documentation says so frankly: wrapping keys are used so little that they almost never come near exhaustion, and the usual reason for changing them is a business rule, a contract or the law [@awsrot2026].

Keep the consequence, because it goes against what you hear. The yearly change of the master does **not** happen because the cipher wears out in a year. The real reasons are in the next section.

## Forgetting on purpose, and what gets in the way
A person asks for their record to be deleted. The record is in the database and in sixty backups. The Archive destroys the key.

```python rodar
from cryptography.fernet import Fernet, InvalidToken


def opens(keys, wrapped, ciphertext):
    for key in keys:
        try:
            data_key = Fernet(key).decrypt(wrapped)
            return Fernet(data_key).decrypt(ciphertext) is not None
        except InvalidToken:
            continue
    return False


def rehearsal():
    master, data_key = (
        Fernet.generate_key(),
        Fernet.generate_key(),
    )
    ciphertext = Fernet(data_key).encrypt(b"one person's record")
    wrapped = Fernet(master).encrypt(data_key)
    vault, vault_backup = [master], [master]
    before = opens(vault, wrapped, ciphertext)
    vault.clear()
    after = opens(vault, wrapped, ciphertext)
    with_backup = opens(vault_backup, wrapped, ciphertext)
    return before, after, with_backup


before, after, with_backup = rehearsal()
print("Before erasing the master, does it open?", before)
print("After erasing it in the vault, does it open?", after)
print("With the vault's backup, does it open?", with_backup)
```

The third line is the most important in the lesson. The vault was emptied, and the **backup of the vault** still opens everything. Erasing the key erases the data only if every copy of the key goes with it.

::: teorema Without the key, insiders become outsiders
Suppose that every copy of the data key and of the keys that wrap it has been destroyed, along with any copy of the content in the clear. Then everything the Archive can find out about the content could also be found out by an outsider who received the ciphertexts and never had the key.
:::

::: demonstracao
After the destruction, the Archive has the ciphertexts, the wrapped key and information that does not depend on the key, such as dates and sizes. That is the same collection the outsider receives. A method the Archive uses to extract something from the content is a procedure over that collection, and the outsider can carry out the same procedure, with the same result. So, if the Archive could still read, the encryption would not protect against anyone. $\blacksquare$
:::

The theorem shows both the strength and the limit of the technique. The strength: forgetting is as secure as the cipher, no more and no less. The limit: size and date stay visible, and the promise lasts as long as the cipher lasts. NIST accepts this method, under the name *cryptographic erase*, and lists conditions that read like the proof above turned inside out [@chandramouli2025, p. 11-14]:

- the sensitive data was never recorded in the clear on that medium;
- **every** copy of the target key can be destroyed;
- a key that was copied elsewhere or placed in escrow qualifies only if the organisation knows, with a high level of confidence, where those copies went;
- data that has to stay secret for decades may call for another technique, because the ciphertext is still there waiting for a future advance.

For the Archive, this becomes design. If ten thousand records share one data key, you can only forget all ten thousand. To forget **one** person, they need a data key of their own. That is necessary, and not yet sufficient, as the next section shows.

There is a second detail in the program. `vault.clear()` takes the key off the list and does not guarantee that the bytes disappear from the computer's memory. Python makes no such promise, and neither does the `del old` of the first pass. A key service or vault exists, in part, so that the promise is made by someone who can keep it.

## The wrapped key was copied too
Imagine that each person has their own data key, wrapped by the master, and that the wrapped keys sit in the database. A request arrives, and the Archive deletes that person's wrapped key. It looks settled. The sixty backups, though, hold the wrapped key and the record, and the master is still alive. Restoring a backup brings the person back.

There are three ways out:

1. **Keep the data keys out of the long-lived backups**, in a place with short retention. It has clarity on its side. The price is that losing that place loses everything.
2. **Change the master with every act of forgetting**: create another, rewrap everyone except one and destroy the old one. With 640 thousand people and 140 bytes per wrapped key, that is about 90 megabytes rewritten to forget someone. It can be done once a month, gathering requests.
3. **Organise the keys as a tree.** The root stays in the vault. Each key wraps the two below it, and the leaves are the people.

The third looks elaborate and is cheap. The program plants a tree for eight people, keeps an old copy of **all** the wrapped keys, forgets person 5 and tries to open each one using the new root with the current and the old wrapped keys mixed together.

```python rodar
from cryptography.fernet import Fernet, InvalidToken

LEAVES = 8


def plant():
    keys = {node: Fernet.generate_key() for node in range(1, 2 * LEAVES)}
    wraps = {node: Fernet(keys[node // 2]).encrypt(keys[node]) for node in range(2, 2 * LEAVES)}
    return keys, wraps


def descend(root, copies, person):
    path, node = [], LEAVES + person
    while node > 1:
        path.append(node)
        node //= 2
    opened = [root]
    for node in reversed(path):
        found = []
        for key in opened:
            for wraps in copies:
                try:
                    found.append(Fernet(key).decrypt(wraps[node]))
                except (InvalidToken, KeyError):
                    pass
        opened = found
    return len(opened) > 0


def forget(keys, wraps, person):
    done, node = 0, LEAVES + person
    del keys[node], wraps[node]
    while node > 1:
        node //= 2
        keys[node] = Fernet.generate_key()
        for child in (2 * node, 2 * node + 1):
            if child in keys:
                wraps[child] = Fernet(keys[node]).encrypt(keys[child])
                done += 1
    return done


def rehearsal():
    keys, wraps = plant()
    old_backup = dict(wraps)
    done = forget(keys, wraps, 5)
    copies = [wraps, old_backup]
    still = [p for p in range(LEAVES) if descend(keys[1], copies, p)]
    return done, still


done, still = rehearsal()
print("Wraps redone:", done)
print("People who still open:", still)
```

Five wrapped keys redone, and only person 5 is gone, in spite of the old copy.

::: teorema Forgetting a leaf
In a complete binary tree of height $h$, with $2^h$ people, forgetting one person takes $2h - 1$ new wrapped keys and the destruction of the old keys on the path, including the root. After that, someone with the new root, the new wrapped keys and all the old ones cannot get to that person's key.
:::

::: demonstracao
**Counting.** From the leaf's parent up to the root there are $h$ keys, and all are drawn again. The leaf's parent now has a single child to wrap, the leaf's sibling. Each of the other $h-1$ wraps two: the new child on the path and that child's sibling, which has not changed. Total: $1 + 2(h-1) = 2h - 1$.

**Reach.** The leaf's key appears only inside an old wrapped key, made with the parent's old key. That old key appears only inside one made with the grandparent's old key, and so on up to the old root, which was destroyed and was never wrapped. The keys that the new root reaches are the new ones on the path and those of the neighbouring branches. The new ones were drawn now and did not close any old wrapped key. Those of the neighbouring branches wrap only keys of their own branches, and the leaf is not in them. So no wrapped key that contains the leaf's key can be opened, for as long as the cipher resists. $\blacksquare$
:::

With a million people, the height is 20 and there are 39 wrapped keys per request, instead of a million. The idea of organising keys in order to forget is old: Giovanni Di Crescenzo and colleagues dealt with the subject in 1999 [@dicrescenzo1999], a work we located only by its record. The proof and the program are this lesson's.

The gain brings a proportionate risk. There is now a root that changes many times, and a failure in the middle of the change can leave a whole branch without a path. Write the new wrapped keys, prove that the other people open and only then destroy the old root. It is the order of the first pass, repeated with every request.

## Five shares, three open
The master of Ipê's masters has to survive holidays, resignation, fire and quarrels. Shamir's idea divides the key into five shares so that any three recover it.

```python rodar
import secrets
from itertools import combinations

P = 2**521 - 1


def split(secret, k, n):
    c = [secret] + [secrets.randbelow(P) for _ in range(k - 1)]
    return [(x, sum(a * pow(x, i, P) for i, a in enumerate(c)) % P) for x in range(1, n + 1)]


def join(shares):
    total = 0
    for x, y in shares:
        weight = 1
        for other, _ in shares:
            if other != x:
                weight = weight * other * pow(other - x, -1, P) % P
        total = (total + y * weight) % P
    return total


def rehearsal():
    key = secrets.randbits(256)
    shares = split(key, 3, 5)
    trios = [join(t) == key for t in combinations(shares, 3)]
    pairs = [join(d) == key for d in combinations(shares, 2)]
    return sum(trios), len(trios), sum(pairs), len(pairs)


a, b, c, d = rehearsal()
print(f"Trios that recover the key: {a} of {b}")
print(f"Pairs that recover the key: {c} of {d}")
```

All ten possible trios recover the key. All ten pairs fail. The program shows that they fail to recover, which is less than we want: does a pair not **help** a little, for example by ruling out half of the possible keys? In a tiny example you can look at every possibility. The next program uses numbers from 0 to 10, fixes two shares and tries every possible curve.

```python rodar
from collections import Counter

P = 11


def compatible(two_shares):
    (x1, y1), (x2, y2) = two_shares
    count = Counter()
    for a in range(P):
        for b in range(P):
            for c in range(P):
                if (a + b * x1 + c * x1 * x1) % P == y1 and (a + b * x2 + c * x2 * x2) % P == y2:
                    count[a] += 1
    return count


count = compatible([(1, 7), (2, 3)])
print("Secrets still possible:", len(count), "of", P)
print("Curves for each secret:", set(count.values()))
```

With two shares in hand, all eleven secrets are still possible, each with exactly one curve. The pair ruled nothing out, and did not change the odds. The next section proves that it is always so.

This code is for learning. A real implementation deals with things it ignores: checking whether a share was tampered with, leaving no trace in memory, drawing random numbers inside a trusted device. In production, use the recovery function your key vault already has.

## Wrapping for the computer that does not exist yet
When the data key has to travel to another organisation, it is usually wrapped with a public key. That is the part a large quantum computer would break. The installed library already includes ML-KEM, the mechanism NIST standardised in 2024 for this role. The program combines the new mechanism with a classical one, so that both have to fall for the wrapped key to open.

```python rodar
import secrets
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import (
    mlkem,
    x25519,
)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.keywrap import (
    aes_key_unwrap,
    aes_key_wrap,
)


def mix(new, classical, context):
    return HKDF(hashes.SHA256(), 32, None, context).derive(new + classical)


def rehearsal():
    data_key = secrets.token_bytes(32)
    home_n = mlkem.MLKEM768PrivateKey.generate()
    home_c = x25519.X25519PrivateKey.generate()
    ephemeral = x25519.X25519PrivateKey.generate()
    secret_n, capsule = home_n.public_key().encapsulate()
    secret_c = ephemeral.exchange(home_c.public_key())
    notice = ephemeral.public_key().public_bytes_raw()
    context = b"ipe-archive" + capsule + notice
    key = mix(secret_n, secret_c, context)
    wrapped = aes_key_wrap(key, data_key)
    back = mix(
        home_n.decapsulate(capsule),
        home_c.exchange(ephemeral.public_key()),
        context,
    )
    opened = aes_key_unwrap(back, wrapped) == data_key
    return len(wrapped), len(notice), len(capsule), opened


wrapped, notice, capsule, opened = rehearsal()
print("Wrapped key:", wrapped, "bytes")
print("Classical part:", notice, "bytes")
print("Post-quantum part:", capsule, "bytes")
print("Opened with both parts?", opened)
```

The wrapped key has 40 bytes in both worlds. What grew was the part that carries the secret: from 32 to 1,088 bytes, the size the standard sets for ML-KEM-768 [@nist2024, p. 39]. Thirty-four times larger, per message. For a file of plans, nobody notices. For a sensor that sends twenty bytes a minute, it changes the design.

Combining two mechanisms has a name, **hybrid**, and rules. NIST accepts the combination of an approved mechanism with another, provided both secrets pass through a function that mixes them, and it describes approved combiners [@moody2026, p. 11; @alagic2025, p. 26-27]. It also warns of the price: more code, more chance of mistakes, and a second migration when the classical part leaves [@moody2026, p. 10]. The context in the program, with the name of the system and the two messages, ties the secret to the conversation, for the same reason as in the first example.

# linhas
## Line 1: what comes inside Fernet
The import brings a ready-made recipe. `Fernet` encrypts with AES in CBC mode and a 128-bit key, and authenticates with HMAC and SHA-256. The starting number is drawn by an appropriate generator, and the 32-byte key is split between the two functions [@pyca2026].

Anyone who reads "128 bits" in 2026 asks whether it is too little, because of the quantum computer. NIST answers from the practical side: symmetric primitives with at least 128 bits of classical security meet category 1 of the post-quantum scale, and the transition does not require abandoning them [@moody2026, p. 18]. Choosing 256 bits for a collection that will last fifty years is a cheap margin. Replacing a 128-bit system in a hurry for this reason is spending attention in the wrong place.

## "Secure" has a definition, and it obliges you to draw at random
Saying that a cipher is secure sounds like an opinion. Theory turned the sentence into a game. Someone chooses two messages of the same size. The cipher closes **one** of them, picked in secret, and returns the result. Before and after, that person may ask for other messages of their choice to be encrypted with the same key. They win if they guess which of the two was closed.

::: definicao Indistinguishable under chosen message
A cipher withstands this game if no procedure of realistic cost is right with a chance noticeably greater than $1/2$. It is the least you expect of a modern cipher. Standards ask for more: it should also be impossible to forge a ciphertext that opening accepts.
:::

::: teorema Encrypting always the same loses the game
If the same key and the same message always produce the same ciphertext, there is a procedure that wins the game with chance 1.
:::

::: demonstracao
Choose messages $m_0 \ne m_1$. Ask beforehand for the encryption of $m_0$ and keep the result $c_0$. Hand over the pair and receive $c$. If $c = c_0$, answer "the first"; otherwise, answer "the second". Since the encryption is always the same, $c = c_0$ when $m_0$ was closed. And $c \ne c_0$ when it was $m_1$, because two different messages cannot have the same encryption, or there would be no way to open it. The answer is always right. $\blacksquare$
:::

The game looks like a parlour game until you encrypt a database column.

```python rodar
import os
from cryptography.hazmat.primitives.ciphers.aead import (
    AESGCM,
    AESSIV,
)


def rehearsal():
    districts = [b"Ipe", b"Lapa", b"Ipe", b"Ipe", b"Lapa"]
    fixed = AESSIV(AESSIV.generate_key(512))
    drawn = AESGCM(AESGCM.generate_key(256))
    a = {fixed.encrypt(x, None) for x in districts}
    b = {drawn.encrypt(os.urandom(12), x, None) for x in districts}
    return len(a), len(b)


without, with_draw = rehearsal()
print("Five records, two districts.")
print("Without a random draw:", without, "different ciphertexts")
print("With a random draw:", with_draw, "different ciphertexts")
```

Without a random draw, records from the same district get the same ciphertext. Someone who copies the database does not read "Ipê", and sees that three people live in the same place. By comparing with the population of each district, they put names to the ciphertexts. With a diagnosis column, the damage is worse.

Encryption without a random draw exists for a legitimate reason: it lets you look up an equal value without opening the column. It is a trade, and it has to be written as a trade: "we gain search by equality and reveal who is equal to whom". Accept it for a column of values that are almost all different, such as a protocol number. Refuse it for a column with few values. The choice between this technique and others is in [aula:protecao].

## Lines 4 and 5: why one key per file
The data key is born on line 4 and dies at the end of the function. Three gains come from that, and two have already appeared: the limit on uses stops being a worry, and forgetting becomes fine-grained. The third is the **radius of the damage**: a leaked key opens one file.

Line 5 uses the master to encrypt the key. There is an algorithm made only for this. *AES Key Wrap* was designed to wrap keys with an integrity check and without a random number [@schaad2002]; it produces the 40 bytes of the last program, 32 for the key and 8 for the check. `Fernet` plays the same role with 140 bytes, and the difference matters only when there are billions of wrapped keys.

In production, line 5 does not happen in your program. It sends the data key to the service, or asks the service to create one, and receives the wrapped key. The master never passes through the application's memory. That is the difference between the example and the design chosen by the Archive.

## Line 13: three different things are called rotation
The `rotate` method opens with whichever key fits and closes with the first on the list. It is one of three operations that people call by the same name.

```svg alt="Three changes compared: a new master version rewrites nothing, rewrapping rewrites the wrapped key, re-encrypting rewrites key and file" legenda="All three are called rotation. See what turns yellow in each. The sizes are those of this lesson's example, with a file of 1 million bytes."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><rect x="10" y="10" width="380" height="86" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="24" y="35" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">New master version</text><text x="376" y="35" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">0 bytes</text><text x="24" y="82" font-size="15" text-anchor="start" fill="#a9b7c6">almost nothing changes</text><rect x="176" y="44" width="66" height="22" rx="5" fill="#2a3139" stroke="#6b7a8c" stroke-width="1.5"/><text x="209" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">key</text><rect x="252" y="44" width="120" height="22" rx="5" fill="#2a3139" stroke="#6b7a8c" stroke-width="1.5"/><text x="312" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">file</text><rect x="10" y="106" width="380" height="86" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="24" y="131" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Rewrap</text><text x="376" y="131" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">140 bytes</text><text x="24" y="178" font-size="15" text-anchor="start" fill="#a9b7c6">ends use of the old master</text><rect x="176" y="140" width="66" height="22" rx="5" fill="#facc15" stroke="#facc15" stroke-width="1.5"/><text x="209" y="156" font-size="15" text-anchor="middle" fill="#0f1419">key</text><rect x="252" y="140" width="120" height="22" rx="5" fill="#2a3139" stroke="#6b7a8c" stroke-width="1.5"/><text x="312" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">file</text><rect x="10" y="202" width="380" height="86" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="24" y="227" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Re-encrypt</text><text x="376" y="227" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">1.3 million bytes</text><text x="24" y="274" font-size="15" text-anchor="start" fill="#a9b7c6">ends the old data key</text><rect x="176" y="236" width="66" height="22" rx="5" fill="#facc15" stroke="#facc15" stroke-width="1.5"/><text x="209" y="252" font-size="15" text-anchor="middle" fill="#0f1419">key</text><rect x="252" y="236" width="120" height="22" rx="5" fill="#facc15" stroke="#facc15" stroke-width="1.5"/><text x="312" y="252" font-size="15" text-anchor="middle" fill="#0f1419">file</text><text x="200" y="316" font-size="15" text-anchor="middle" fill="#facc15">yellow: what is rewritten, per file</text></svg>
```

| Operation | Afterwards, someone who kept the old master | Afterwards, someone who kept the data key | When to use it |
|---|---|---|---|
| New version of the master | Opens everything that already existed | Opens the file | To limit what each version reaches from now on |
| Rewrap | Opens only old wrapped keys they have copied | Opens the file | To retire a master, to change service |
| Re-encrypt | Opens only the old copies | Opens only the old copies | Exposed data key, retired algorithm |

The automatic rotation button in the services usually does the **first**. The documentation we read says that the service keeps every earlier version of the material and picks the right one when opening [@awsrot2026]. It is useful and does not cut anyone's access to the past. If an auditor asks "do you rotate?", the complete answer says which of the three.

::: teorema Rewrapping does not reach someone who has already opened it
Let $k$ be the data key of a file $c$. If someone kept $k$, then, after any number of rewraps that do not change $c$, that person still opens $c$.
:::

::: demonstracao
Opening $c$ depends on $k$ and on $c$, and on nothing else. Rewrapping swaps $w$ for another $w'$ that contains the same $k$. Neither $k$ nor $c$ has changed, so the result of opening is the same. $\blacksquare$
:::

The proof is one line long, and the confusion is expensive. Research has created a family of schemes for the middle of the road, **updatable encryption**: the client sends a small token, and the server converts the ciphertexts from the old key to the new one without being able to read them. The idea dates from 2013. Since then, several groups have proposed different definitions of what "secure" means there, and a paper from 2022 still found a relation between them that was believed to hold and did not [@levy2022, p. 1-2]. It is an active field. For the Ipê Archive, re-encrypting little by little, in the background, is still the sensible answer.

## Every read now depends on one more service
The Archive wrote in its decision that it now depends on the key service. You can put a number on that, with invented values. There are 200 reads a second, and each one asks the service to open a wrapped key.

**Availability.** If the application is up 99.9% of the time and the key service 99.95%, and the two fail independently, reading works $0.999 \times 0.9995$ of the time, or 99.85%. That is about 65 minutes down a month, against 43 for the application alone.

**Calls.** There are 200 a second, or 518 million in thirty days. Keeping the opened data key in memory for five minutes reduces that number a great deal when the same documents are read several times, and almost not at all when each read is of a different document.

**Exposure.** Keeping it has a price that the cost dashboard does not show. With reads of distinct documents at a rate $\lambda$ and a time $T$ in memory, the mean number of open keys is $\lambda T$. It is a known law of queues, the one in [aula:little]. With 40 distinct documents a second and five minutes, that is 12 thousand keys exposed to whoever invades the application at that instant. With thirty seconds, it is 1,200.

The time in memory is, then, a knob with three effects. Whoever adjusts it by the provider's bill is also deciding how many documents leak on a bad day. Put both people in the same conversation.

## How often, and why
NIST lists six reasons for limiting the life of a key. Almost all have the same shape: reducing what is lost **if** something goes wrong, be it a break of the cipher, a leak or an improper access [@barker2020, p. 34]. For the key that wraps others, the recommendation depends on volume: a day or a week if it wraps very many keys in a short time, and up to two years if it wraps few [@barker2020, p. 42].

The same document has a paragraph that is rarely cited and ought to be on the wall. Where the change involves human hands, changing more often may **increase** the risk of exposing the key. It may be more prudent to have few well-controlled changes than many done badly [@barker2020, p. 35]. And short periods are counter-productive when loss of access is the greatest concern and the change has a good chance of going wrong [@barker2020, p. 36].

The Archive chose one year, with a rehearsal. It is a defensible choice within the range. The rehearsal is worth more than the year: a change that has never been tested is a change that will happen for the first time on the worst day.

There is a limit that "keep the old masters" hides. The standard separates two periods: that of **closing** with the key and that of **opening** with it. The second may outlast the first, because there are old wrapped keys to open, and the general recommendation is that it should not do so by more than three years [@barker2020, p. 42]. A collection of fifty years does not fit in that. The practical conclusion is that the Archive has to **rewrap** from time to time, and not pile up fifty masters.

## The life of a key has more states than "on" and "off"
The figure in the first pass showed three states. The standard describes others, and each one answers a question that someone will ask at two in the morning [@barker2020, p. 81-82, 86-88]:

| State | Closes? | Opens? | Who passes through it |
|---|---|---|---|
| Before activation | No | No | A key that has been created and waits for its date |
| Active | Yes | Yes | This year's master |
| Deactivated | No | Yes | Last year's master, while there are wrapped keys made with it |
| Compromised | No | Only under strict control | The one that appeared in a log |
| Destroyed | No | No | The one nobody needs any more |

The state **compromised** is the one missing from many systems. An exposed key must not close anything else, and sometimes still has to open, so that the file can be re-encrypted. Those who have only "on" and "off" are left between stopping the service and pretending that nothing happened.

The standard also allows for information **about** the key to survive it: name, type, dates, transitions [@barker2020, p. 88]. Ten years from now, the question "when did we destroy the key to the deleted records?" needs an answer.

## The proof that two shares say nothing
Shamir's scheme uses an idea from geometry. Two points determine a line, three points determine a parabola, $k$ points determine a curve of degree $k-1$. The secret is the height at which the curve crosses the axis.

```svg alt="Chart with three shares on a blue line that crosses the axis at the secret; two dashed lines pass through share 2 and cross the axis elsewhere" legenda="With two shares, only the blue line fits, and it shows the secret on the axis. With a single share, there is one line for each possible secret."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><path d="M60 20V210H384" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M60 183L372 57" stroke="#7c8b9c" stroke-width="2" fill="none" stroke-dasharray="5 6"/><circle cx="60" cy="183" r="5" fill="none" stroke="#7c8b9c" stroke-width="2"/><path d="M60 39L372 201" stroke="#7c8b9c" stroke-width="2" fill="none" stroke-dasharray="5 6"/><circle cx="60" cy="39" r="5" fill="none" stroke="#7c8b9c" stroke-width="2"/><path d="M60 84L372 156" stroke="#6aaeff" stroke-width="3.5"/><circle cx="60" cy="84" r="8" fill="#facc15"/><text x="70" y="128" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">secret</text><circle cx="138" cy="102" r="8" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="138" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">share 1</text><circle cx="216" cy="120" r="8" fill="#34d399" stroke="#34d399" stroke-width="3"/><text x="216" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">share 2</text><circle cx="294" cy="138" r="8" fill="#34d399" stroke="#34d399" stroke-width="3"/><text x="294" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">share 3</text><text x="200" y="258" font-size="15" text-anchor="middle" fill="#6aaeff">blue: two shares fix a single line</text><text x="200" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">dashed: with share 2 alone, any line fits</text></svg>
```

The sums are done with integers modulo a prime $p$, larger than the secret and than the number of shares. In that world you can add, multiply and divide by any number other than zero, and all values look alike: that is what allows us to say "equally likely".

To divide $s$ among $n$ people with quorum $k$, draw $a_1, \dots, a_{k-1}$ uniformly and independently between $0$ and $p-1$. The curve is $q(x) = s + a_1 x + \dots + a_{k-1}x^{k-1}$, and person $i$ receives the point $(i, q(i))$, with $i$ from $1$ to $n$.

::: teorema Recovery quorum
(1) Any $k$ shares determine $s$. (2) Given any $k-1$ shares, each value of $s$ between $0$ and $p-1$ is compatible with **exactly one** choice of the coefficients. So knowing $k-1$ shares does not change the probability of any secret.
:::

::: demonstracao
**Fact used.** Given $k$ points with different abscissas $x_1, \dots, x_k$, there is a single polynomial of degree at most $k-1$ that passes through them. *Existence:* the polynomial $L(x) = \sum_{j} y_j \prod_{m \ne j} \dfrac{x - x_m}{x_j - x_m}$ equals $y_j$ at each $x_j$, because the product equals 1 at $x_j$ and 0 at the other points. The divisions are possible because the abscissas are different modulo $p$. *Uniqueness:* if two polynomials pass through the $k$ points, their difference has degree at most $k-1$ and vanishes at $k$ values. Modulo a prime, a non-zero polynomial of degree $d$ vanishes at no more than $d$ values. So the difference is zero.

**(1)** The $k$ shares have different abscissas. The polynomial that passes through them is unique, so it is $q$, and $s = q(0)$. Setting $x = 0$ in the formula, $s = \sum_j y_j \prod_{m \ne j} \dfrac{x_m}{x_m - x_j}$. That is the sum in the function `join`.

**(2)** Take $k-1$ shares and any candidate $s'$. Add the point $(0, s')$. That makes $k$ points with different abscissas, since the people are numbered from $1$ and $p > n$. By the fact, there is exactly one polynomial of degree at most $k-1$ that passes through all of them, and it corresponds to a single choice of $a_1, \dots, a_{k-1}$. The coefficients were drawn uniformly from $p^{k-1}$ possibilities, without looking at the secret. So the chance of observing those $k-1$ shares is the same, $1/p^{k-1}$, whatever the secret. An observation that is equally likely under every hypothesis favours none. By Bayes' rule, the probability of each secret after seeing the shares is the one it had before. $\blacksquare$
:::

The result is Shamir's, who states it and justifies it in a paragraph [@shamir1979, p. 613]; the detailed proof is this lesson's. Notice what it does **not** use: any assumption about the attacker's computing power. A quantum computer with two of the three shares still knows nothing. That is rare in cryptography, and beautiful.

Notice also what it assumes. The coefficients were drawn well. Whoever divides the key is honest and destroys the original. The shares handed back are true. A person who returns an invented number spoils the recovery, and the basic scheme does not say who it was.

## How to choose three of five
Suppose that, in one year, each guardian has a 5% chance of losing their share and a 2% chance of having it stolen, with no link between them.

```python rodar
from math import comb


def at_least(k, n, p):
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k, n + 1))


loses, stolen = 0.05, 0.02
for k, n in ((1, 1), (1, 3), (3, 3), (2, 3), (3, 5)):
    no_key = 1 - at_least(k, n, 1 - loses)
    exposed = at_least(k, n, stolen)
    print(f"{k} of {n}: lose {no_key:7.3%}  expose {exposed:7.3%}")
```

The line "1 of 3" is the key copied three times: almost impossible to lose, and the most exposed of all. The line "3 of 3" is the opposite. It is more fragile against loss than having a single key, because **any** failure is fatal. "2 of 3" and "3 of 5" improve on both axes at once.

Shamir suggests $n = 2k - 1$: half of the shares, rounded down, can disappear, and the same number can leak, without disaster [@shamir1979, p. 612]. "2 of 3" and "3 of 5" follow that sum. He also opens the paper with the reason for not using padlocks: eleven scientists who require six to be present would need 462 locks and 252 keys each.

The table depends on two words: *no link*. Three shares kept in three drawers of the same room burn together. Three shares given to three people in the same team are asked for by the same manager on the same afternoon. Choose guardians who do not share a building, a manager or an email provider. And look at the balance of power: if two of the three guardians report to the third, the quorum on paper is two, and the real quorum is one.

## A key vault made in Brazil
In Santa Catarina, a research group built a key vault for the Brazilian academic network. Túlio de Souza's dissertation, from 2008, describes the protocol, and two of its decisions teach more than a manufacturer's leaflet.

The first: the vault is never administered by one person. It is administered by a **group**, with the group's key divided by Shamir's scheme among cards, and a minimum set at creation [@souza2008, p. 60-61]. The quorum is not a procedure written next to the equipment. Without it, the equipment has nothing to decrypt with.

The second: a backup can be restored only in **another vault**, prepared beforehand, with a certificate imported under the group's authorisation. The key never comes out in the clear [@souza2008, p. 79-82]. Jeandré Sutil, at the same university, pursued the next question: if the same key exists in several vaults, how does the group know how many copies there are, and where? His proposal links each copy to the one before by a trail [@sutil2011]. It is the problem of the resident who left in May, solved at the source.

## What the Brazilian banking regulator writes about keys
The Archive is not a bank. The rule for banks serves as a comparison, because it puts into words what many policies leave vague. Resolution CMN 5.274, from Brazil's National Monetary Council, with compliance required by 1 March 2026, asks for at least the following in the management of digital certificates [@cmn5274]:

- monitoring the **use** of certificates and signatures, with a trail;
- controlling physical and logical access to the private keys for which the institution is responsible;
- having a procedure and a tool against the **improper sharing** of those keys;
- checking in time whether a certificate has been revoked.

For messages on the financial system's network there is a stricter requirement: service providers may not have access to the private keys that the institution uses to sign. It is a rule about **who**, and not about an algorithm. It obliges you to answer in writing a question that cloud contracts tend to go round: can the supplier use our key without us?

A vault operated by a third party in which only the institution authorises use may or may not satisfy the text. That is interpretation, and it belongs to the legal team and the regulator. What architecture delivers is the design with names on it: who asks, who authorises, who administers the equipment and what goes into each one's log. The neighbouring controls are in [aula:acessorede].

# quebre
## An association of cryptographers lost its own key
In November 2025, the international association for cryptologic research, the IACR, finished the election of its officers and could not count the votes. The system divided the opening key among three people, and the rules required all **three**. One of them lost their share beyond recovery, which the statement calls an honest human mistake. The result became mathematically inaccessible, the election was cancelled and a new vote was opened. The association announced that it would move to requiring **two of three** and would circulate a written procedure to the guardians [@sharwood2025].

We tried to read the statement on the association's site, which was down on every attempt. The account above comes from a news report that quotes it.

The case deserves a place on the wall because it removes the excuses. Was knowledge missing? This was the community that invented the quorum scheme. Was there no reason for three? There was: three of three stops two people from agreeing on the result between them. The design protected perfectly against fraud and left loss to luck. In the table of the previous section, it is the 14% line.

The first pass shows the same story with a `del old` too early. A good cipher does not tell carelessness from attack.

## Hospitals encrypted, and publicised breaches did not fall
Amalia Miller and Catherine Tucker studied hospitals in the United States to find out whether adopting encryption reduced publicised cases of data loss. They found no fall. They found an **increase** in cases linked to internal fraud and to loss of equipment [@miller2011].

We read the abstract, and not the whole paper. The authors point to two reasons: encryption needs careful management to work, and it does not hold back those on the inside. A third hypothesis is this lesson's: people who trust encryption carry more data on more devices.

The study dates from 2011, concerns one sector in one country and measures **publicised** cases, which also depend on the law that requires disclosure. It does not prove that encryption does harm. It knocks down a common idea in presentations, that "we encrypt everything" closes the subject of breaches.

## The disk was encrypted, and the key was switched on
In 2008, a group led by Alex Halderman showed a physical limit. The contents of a computer's memory do not vanish the instant the power goes. They last for seconds, and much longer if the chips are cooled. To open an encrypted disk, the key has to be in memory while the disk is in use. The group recovered keys from several disk encryption systems on computers with a locked screen or in suspension [@halderman2008, p. 1-2].

Today's computers use other memories, and we have not read a study that repeats the measurement on them. The design lesson does not depend on that: a key in use is an exposed key. The paper's most direct defensive recommendation is to switch off completely any device that leaves the office, with a password required **before** the disk opens [@halderman2008, p. 12, 14]. For the Ipê Archive, that becomes a line in the travel policy.

The same logic applies to servers. If the application keeps the data key in memory for an hour to save calls to the service, whoever invades the application has an hour of keys. Keeping it brings a gain, and the time limit is a decision about risk, and not about performance.

## The encrypted database tells things without opening anything
There are databases that let you query encrypted data without decrypting it on the server. The promise usually comes with an attack model: someone steals a "snapshot" of the database, and it contains only ciphertext. Paul Grubbs, Thomas Ristenpart and Vitaly Shmatikov showed that the model does not match a real database. The snapshot also carries what the system notes about past queries, and that brings down the guarantee proved on paper [@grubbs2017].

The sentence to take to the meeting: "the proof holds for the model; does the model hold for our database?". The pattern of access, the size of the answers and the order of the records are information too.

## The same package, two truths
Authenticated encryption promises that nobody alters the content without being noticed. Many people extend the promise on their own account: "and so a ciphertext has only one content". Ange Albertini and colleagues showed that it does not. With some common modes, GCM included, a malicious person who chooses the keys can make **one** ciphertext that opens as one document with one key and as another document with another [@albertini2022, p. 1-2].

This affects envelopes with more than one recipient. Two people receive the same package, each with the data key wrapped for them, and read different things. One large provider's tool was vulnerable and began to offer a commitment to the key [@albertini2022, p. 4]. At the Archive, the scenario would be a document sent to two parties in a legal case.

The repair is to add to the package a value that matches only one key. Look for *key commitment* in the documentation of what you use. If the keys are drawn by your own service and nobody outside chooses them, the risk is much smaller.

## Erasing the key does not settle it once the key has travelled
The forgetting theorem has one assumption in bold: every copy. These are the places where copies hide, in a list from this lesson that serves as a route:

- the vault's backup, made the week before;
- the service's replica in another region;
- the log of a program that printed the variable to investigate a fault;
- the memory of a server that has not yet been restarted;
- the export someone made for a test;
- the data **in the clear** that left earlier: a report, a search index, an analysis table.

The last item brings down more projects than its place on the list suggests. The record was encrypted, the key was destroyed, and the person's name is still on the dashboard of the month's appointments. Before promising deletion by destroying a key, follow the data, and not the key.

On the law: destroying the key is a technique recognised by a technical standard, and NIST accepts it with conditions. Whether it satisfies a deletion request made under the LGPD, Brazil's data protection law, is a legal question that depends on the case. Take the design and the conditions to whoever is responsible for data protection. What the law asks for is in [aula:titular].

## The change to post-quantum algorithms, from the official sources
A large enough quantum computer would break RSA and elliptic curves. It **does not exist today**, says NIST [@moody2026, p. 8]. Why act now?

**Because today's secret can be copied today.** Someone who records an encrypted conversation can keep it and open it fifteen years from now. The name is *harvest now, decrypt later*. Michele Mosca summed up the decision in three quantities: how long the data has to stay secret, how long the migration takes and how long until the machine exists [@mosca2018].

::: teorema Mosca's sum
Let $X$ be the number of years the data has to stay secret, $Y$ the time of the migration and $Z$ the time until a capable machine exists. If the change starts today and $X + Y > Z$, then some data protected with the old method during the migration will be readable before it stops mattering.
:::

::: demonstracao
Consider the data transmitted at the end of the migration, at instant $Y$, still with the old method. It has to stay secret until $Y + X$. The machine exists from $Z$ onwards. If $Z < X + Y$, there is an interval, from $\max(Y, Z)$ to $X + Y$, in which the machine exists, the data is recorded by someone and still matters. $\blacksquare$
:::

Nobody knows $Z$. What exists are estimates of the size of the machine. In 2019, the calculation was that factoring a 2,048-bit RSA key would take 20 million noisy qubits. In 2025, Craig Gidney, of Google, brought the figure down to less than 1 million, in less than a week of computation, with the same assumptions about the equipment [@gidney2025, p. 1]. Twenty times fewer in six years, with better ideas alone. The author is careful: he does not expect such a machine by 2030, sees no way to go down by another factor of ten without changing the assumptions, and prefers security not to depend on progress being slow [@gidney2025, p. 21].

**Who orders the change, and when.**

```svg alt="Timeline from 2026 to 2035 with the British milestones of 2028, 2031 and 2035 and NIST's of 2030 and 2035" legenda="Above, the British guidance. Below, NIST's calendar, published in October 2026. Both end in 2035 and ask for a start now."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><path d="M40 120H372" stroke="#a9b7c6" stroke-width="3"/><circle cx="40" cy="120" r="7" fill="#6aaeff"/><circle cx="110" cy="120" r="7" fill="#6aaeff"/><circle cx="180" cy="120" r="7" fill="#facc15"/><circle cx="215" cy="120" r="7" fill="#6aaeff"/><circle cx="355" cy="120" r="7" fill="#facc15"/><text x="40" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">2026</text><text x="110" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">2028</text><text x="355" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">2035</text><text x="174" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">2030</text><text x="227" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">31</text><text x="16" y="26" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">United Kingdom (guidance)</text><path d="M110 112V90" stroke="#6aaeff" stroke-width="2"/><text x="110" y="84" font-size="15" text-anchor="middle" fill="#e6edf3">plan ready</text><path d="M215 112V60" stroke="#6aaeff" stroke-width="2"/><text x="215" y="54" font-size="15" text-anchor="middle" fill="#e6edf3">first ones done</text><path d="M355 112V90" stroke="#6aaeff" stroke-width="2"/><text x="392" y="84" font-size="15" text-anchor="end" fill="#e6edf3">all migrated</text><text x="16" y="182" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">NIST (US standards)</text><circle cx="24" cy="203" r="5" fill="#facc15"/><text x="38" y="208" font-size="15" text-anchor="start" fill="#e6edf3">after 2030: RSA and curves deprecated</text><circle cx="24" cy="229" r="5" fill="#facc15"/><text x="38" y="234" font-size="15" text-anchor="start" fill="#e6edf3">after 2035: RSA and curves disallowed</text><circle cx="24" cy="255" r="5" fill="#facc15"/><text x="38" y="260" font-size="15" text-anchor="start" fill="#e6edf3">critical federal systems: 2030 and 2031</text></svg>
```

NIST published the final version of its calendar in October 2026. RSA, Diffie-Hellman and elliptic curves are deprecated after 2030 and disallowed in its standards after 2035. High-value or high-impact federal systems have a shorter deadline, by government order: 31 December 2030 for establishing keys and one year later for signatures [@moody2026, p. 13, 15-17]. The United Kingdom advises finishing the survey and the plan by 2028, the priority migrations by 2031 and everything by 2035, and notes that small firms, with common software, should receive much of the change through their suppliers' updates [@ncsc2025].

Those are other countries' rules and guidance. In Brazil, what we found was in the official certificate chain: the ITI, the body that runs it, reports that Normative Instruction 35/2026 brings post-quantum algorithms into ICP-Brasil [@iti2026, p. 5], and in April 2026 the steering committee announced a working group with government, academia and civil society [@icp2026, p. 2, 4]. We did not find, in this search, a Brazilian deadline for organisations in general. Resolution CMN 5.274 puts encryption and certificate management among the minimum controls for financial institutions, with rules for keeping private keys, and does not mention a post-quantum algorithm in the part we read [@cmn5274].

**What to change, in order.** Not everything is equally urgent:

| What you have | What happens with the quantum machine | Urgency |
|---|---|---|
| Key exchange over a network, with data that lasts | The conversation recorded today opens later | High |
| A data key wrapped with a public key and sent outside | The same | High |
| A signature in equipment that cannot be updated | Someone will be able to sign in your place | High, because of the equipment's lifetime |
| Ordinary signatures and authentication | They hold while the machine does not exist at the moment of use | Medium |
| A file encrypted with AES, wrapped with a symmetric key | A smaller margin, no fall | Low |

The order follows NIST's reasoning for each use [@moody2026, p. 8-9, 18]. The word "urgency" is ours.

For the Ipê Archive, the surprise is a pleasant one. The collection at rest, with a symmetric envelope, is on the last row. What calls for attention is the path: the connection to the key service, the transfer to the state archive, the copy sent outside.

**What has been measured.** A 2026 study examined 32,011 domains, almost all from a list of much-visited sites. Close to half, 49.3%, already exchanged keys in a hybrid way. None presented a post-quantum certificate [@dubey2026]. Our reading: the part that few browser and cloud suppliers can change on their own has moved, and the part that needs many people changing together has stopped. Research from the Federal University of Santa Catarina on a national certificate chain points to what weighs in that second half: storage, traffic, the capacity of key vaults, cards, interoperability and governance, besides the algorithm [@milanez2026].

**And if the new algorithm falls?** It happens. NIST chose a second option for key exchange, HQC, precisely because it rests on a different mathematical basis, so that a single discovery does not bring everything down [@alagicb2025, p. 4-5]. The preparation that works in any scenario is **agility**: knowing where each algorithm is and being able to change it without rewriting the system. The "version of the format" field in the envelope's context is a cheap piece of that.

## Who gains power when the key changes hands
Key management distributes power, and that is almost never discussed in the technical meeting.

Whoever administers the key service can stop the whole organisation with one deletion. Whoever depends on a provider to open each document also depends on its price, its contract and its country. The Archive's decision accepted that dependency and wrote down the price, which is honest. The subject continues in [aula:lockin].

Protecting data only with the person's own key transfers to them a risk that belonged to the organisation. "Only you have the key" sounds like respect, and it is. On the day they lose the device, it sounds like abandonment. A person with a single phone, already old, loses it for good more often than a person with three devices. Offer a recovery route with a quorum, explain what it allows and let the person choose.

And whoever holds a share of the key takes on a burden. The guardian is called in the middle of the night, comes under pressure, may be threatened. That is work. It needs a name on paper, a substitute, payment where appropriate and the right to say no to an order without the second vote.

## The share only Silvério has
"When it's needed, I'll recover it." Silvério said so in 2019, in 2022 and last Tuesday.

The scene is composite and fictional, with invented numbers. A water company keeps the contracts and plans of 31 towns encrypted. The master key has one recovery copy, and Silvério is the only person who knows where it is and how to use it. In eleven years he has answered 23 out-of-hours calls and come back from holiday twice. Regiane arrived four months ago to look after security. She proposes three guardians, with a quorum of two. He replies that her design is worse than the present one.

**He has a technical reason, and he is right.** The other two guardians are on Regiane's team. Two people who answer to the same manager make a quorum of one.

**He may have another, which he has not mentioned.** For six weeks there has been a rumour that his area will be handed to a contractor. If it is true, the copy is the one thing that makes him hard to let go. Regiane does not know whether that is what weighs on him. She knows that, in his place, she would think about it.

She has something to protect too. The auditors gave sixty days, and the report will carry her name. If Silvério has an accident tomorrow, 31 towns lose access to their own plans, and nobody will ask how many months ago she arrived.

### An order to hand it over fixes the paperwork
The shortest route is an order from the board: hand it over within 48 hours. Silvério would hand over what was asked for. What nobody knew to ask for would stay with him, and perhaps he would not notice either. Waiting until he feels ready is kind, and leaves the company, for as long as that takes, one illness away from the loss.

Regiane chooses a middle route, over four weeks. On the first day, a second copy goes into the director's safe, in a sealed and numbered envelope. Silvério reviews the list of guardians. In the fourth week there is a rehearsal in which he watches and touches nothing.

**The price fits this lesson's sums.** Take the chances from the section on choosing three out of five: 5% loss and 2% theft per copy, in a year, with no link between them. Over four weeks, a single copy has a 0.39% chance of vanishing. The chance of both vanishing in the same month is the square of that, close to 0.0016%. The chance of theft, however, rises from 0.15% to 0.30%. Regiane accepts doubling one small risk to almost wipe out the other, for a month, and writes that down. An envelope left there for years would be the "1 of 2" design, which nobody chose.

### The conversation before the envelope
"I've heard the same rumour as you. I don't know whether it's true, and I can't promise you your job. I've asked the director, and she will answer you by Friday. What I'm asking doesn't depend on the answer: that 31 towns shouldn't depend on you picking up the phone. And about the guardians, you're right. Who would you choose?"

He chooses someone from the legal office, in another building, and asks for the 23 calls to go on record. They do.

The rehearsal takes 3 hours and 10 minutes. The first attempt fails, because the card reader works only with an old cable, which was in Silvério's drawer. He had not hidden it. He had used that cable for so long that he had forgotten it was special. **A secret kept on purpose is rare beside the knowledge people do not realise only they have.** That last sentence is this lesson's experience, and not a measurement.

### What is known about keeping what you know
Alexander Serenko and Nick Bontis surveyed 691 people at 15 North American credit unions. Job insecurity went together with hiding knowledge. Having knowledge management systems and policies made no difference; a culture that values sharing did. And each person believed they hid **less** than their colleagues [@serenko2016]. We read the abstract. It is a questionnaire: it shows what goes together, and not what causes what.

There are two honest uses. A new policy on keys may not, on its own, change Silvério. And Regiane should ask herself what **she** has not yet told him.

::: exercicio Ask for the rehearsal without asking for a head
A colleague is the only one who knows how to recover a system. You need a rehearsal in which she touches nothing. Write the message, in up to six sentences.
:::
::: solucao
One version: "Palmira, payroll recovery today depends on you picking up the phone, and that's bad for the company and for your holidays. I'd like a rehearsal on the 14th, with two people following your script while you only watch. Whatever fails goes on the script's list, and not into your appraisal; I've agreed that with your manager. Who do you think should try it? And what in this process works only because you are the one doing it?"

**Marking, from 0 to 5.** It states the risk without calling the person a risk (1). It asks for something with a date and clear roles (1). It gives her a real choice (1). It asks about what is not written down (1). It promises only what the writer can deliver (1). If the protection in the appraisal was never agreed with the manager, that sentence scores zero and loses a further mark.
:::

**One step up.** A principal asks of every key "who is missing if I ring at 3 am?", and brings the whole list instead of dealing with one name at a time. A director looks at what she rewarded. She thanked Silvério in public for the two interrupted holidays, and never asked why they were interrupted. For eleven years, the company praised the dependence it now orders to be fixed. And the rumour filled six weeks only because she knew the answer and did not give it.

## When not to move encryption up, or not to have your own vault
- **The attack that worries you comes from someone with permission.** Encrypting again changes nothing for that person. Invest in access and logs.
- **The team cannot rehearse.** Your own key equipment with no copy, no on-call rota and no rehearsal swaps a risk of leakage for an almost certain risk of loss. It was the reason for the refusal in the first pass, and it is still a good one.
- **Searching the content is the reason the system exists.** Encrypting in the application blinds the search. Perhaps the answer is to keep less, and not to encrypt more.
- **The data is already public.** Encrypting an official gazette spends calls, money and attention. Integrity matters more than secrecy there, and a signature solves it better.

# agora
## A key sheet to fill in on Monday
Choose **one** key which, if it disappeared today, would stop something. Fill in the sheet with the person who looks after the system. The sheet never carries the value of the key.

| Question | The Ipê Archive's answer, for the collection's master |
|---|---|
| Which key is it, and what does it open? | The collection's master; it opens the data keys of 2.3 million documents |
| Where does it live, and who can **use** it? | Key service; only the identity of the reading application |
| Who can **delete** it? | Two people together; neither of them uses the application |
| If it disappears today, who recovers it, and in how long? | Three of five guardians; rehearsed in 4 hours in October |
| Which of the three rotations do we do, and when? | A new version every year; rewrap every three; re-encrypt only after an incident |
| When was the last rehearsal of opening an **old** document? | October, with a document from 2019 |
| Which copies of it exist? | Two, in two buildings, each in a vault |
| What proves that something was forgotten? | A record of the destruction, without the value, kept for ten years |
| Which algorithm protects the path to the service? | To be filled in after the survey |

The third row tends to surprise: in many installations, whoever uses the key can also delete it. Separate the two permissions before any other improvement.

## Script for a recovery ceremony
A key that has been divided and never brought together is a hope. Rehearse once a year, with a **test key** that protects a document of no value.

1. Call the guardians through a channel that does not depend on the system being tested. Note who answered and how long it took.
2. Bring together the minimum quorum, and not the whole group. The rehearsal has to prove that the minimum works.
3. Recover on a separate device and open the test document.
4. Replace one guardian on purpose: make new shares of the same secret and destroy the old ones.
5. Write on one page what failed. If nothing failed, be suspicious and change something next time.

Step 4 uses a property Shamir described in 1979: you can change all the shares without changing the secret, by drawing another curve with the same height on the axis. Shares from different editions do not combine, which makes useless the one that stayed with the person who left [@shamir1979, p. 613]. It works only if a quorum of the old ones is not in someone's hands.

## Exercises
::: exercicio 1. Which attack does it protect against?
For each measure, say which attack it stops and which gets through: (a) encrypted server disk; (b) a column of tax numbers encrypted by the application, with the key in a file on the same server; (c) an encrypted backup with the key kept in another building.
:::

::: solucao
(a) It stops whoever takes the disk or receives it on disposal. Whoever gets into the running server and whoever has permission get through. (b) It stops whoever obtains only a copy of the database. Whoever gets into the server gets through, because they find the key beside it; it is the key under the mat. (c) It stops whoever takes the backup. Whoever invades the original system gets through. And it creates a new question: on the day of the fire, is the other building open, and does someone know how to use the key?
:::

::: exercicio 2. Which rotation solves it?
Three situations: (a) a person with administrative access to the key service left the company on good terms; (b) a data key appeared in a log that five people read; (c) a contract requires "yearly change of the key". Choose between a new version of the master, rewrapping and re-encrypting.
:::

::: solucao
(a) Remove the access, first. If the master never left the service, the person did not take it, and a new version is good hygiene. If there was an export, rewrap and treat it as suspect. (b) Re-encrypt the files under that key, and investigate the copies and the accesses, because what was read was read. Changing the master does not help. (c) A new version usually meets the wording. Confirm with whoever wrote the contract which of the three they have in mind, and record the answer.
:::

::: exercicio 3. The master and the billions
A system encrypts directly with the master, without an envelope, 40 million messages a day, with random 96-bit numbers. In how many days does it reach the ceiling of $2^{32}$ uses? And if it starts using one data key for each batch of 10 thousand messages, wrapped by the master with the same method?
:::

::: solucao
$2^{32}$ is 4,294,967,296. Divided by 40 million, that gives 107.4 days. In less than four months, the key has to go out of use.

With an envelope, the master wraps $40{,}000{,}000 / 10{,}000 = 4{,}000$ keys a day. The ceiling arrives in about 1,073,742 days, or almost 2,940 years. Each data key encrypts 10 thousand messages, far below the limit. The envelope turned a deadline of months into one that no longer decides anything.
:::

::: exercicio 4. Prove the change of guardian
Two editions of the same secret $s$ use curves $q$ and $r$, drawn independently, with $q(0) = r(0) = s$ and quorum $k = 2$. Someone has share 1 of the old edition and share 2 of the new one. What can they find out?
:::

::: solucao
With $k = 2$, $q(x) = s + ax$ and $r(x) = s + bx$, with $a$ and $b$ uniform and independent between $0$ and $p-1$. The person knows $u = s + a$ and $v = s + 2b$. For each candidate $s'$, there is exactly one $a = u - s'$ and exactly one $b = (v - s')/2$, and dividing by 2 is possible because $p$ is odd. Each pair $(a,b)$ has the same chance, $1/p^2$. So the observation is equally likely for any secret, and they find out nothing.

If they try to interpolate the two shares as if they came from the same edition, they obtain $2u - v = s + 2a - 2b$, a number shifted by a uniform value they do not know. $\blacksquare$
:::

::: exercicio 5. The archive of 2050
In 2027 Ipê receives documents that have to stay secret until 2052 and sends them to the state archive over a connection with classical key exchange. Migrating the connection would take 3 years. For which values of $Z$ does Mosca's sum say to act now? Which cheap measure lowers the risk while the migration is unfinished?
:::

::: solucao
$X = 25$ and $Y = 3$, so the condition is $Z < 28$: there is a risk if a capable machine exists before 2055. Since nobody can guarantee the opposite, prudence says to start.

The cheap measure: encrypt the documents with a symmetric envelope **before** sending them, with a key agreed by another route, for example delivered by hand with a quorum. Whoever records the connection and opens it in the future finds another ciphertext, protected by a family that NIST considers far less vulnerable. Another measure is not to send what does not need to go.
:::

## A qualifying case: the clinic, the vault and the deadline
The **Aroeira Network** is fictional, and the numbers are invented. It has eleven clinics and 640 thousand patient records. You receive these facts:

- The contract with a partner hospital requires "encryption at rest, yearly rotation and deletion within 30 days when the person asks". The text defines none of the three terms.
- The database uses disk encryption. A single master protects everything. Two people can delete it, each one alone.
- The technology director says that "we rotate every year". The log shows new versions of the master and no rewrapping in six years.
- There are backups going back seven years, at another provider, encrypted with a key that "Danilo knows where it is". Danilo retires in May.
- The legal team says that patient records have a minimum retention period. The front desk receives four deletion requests a week.
- A supplier proposes a private vault with post-quantum protection at a price equal to two people hired. The team has three.

**Your task.** In two pages: (1) the first three actions, in order, with dates; (2) which key design would allow one person to be forgotten, and what would still remain; (3) the answer to the supplier; (4) what to ask the legal team, without answering for them.

::: solucao A commented answer
**First, loss.** The highest risk is not intrusion. It is the key to the backups, which depends on one person. Before May, and preferably within two weeks: locate it, prove that it opens an old backup, divide it into shares with a quorum and test it **without** Danilo in the room. The second action is to take from each person the power to delete the master alone and to turn on the deletion alert. It costs almost nothing.

**Third action:** answer the contract truthfully. The encryption is on the disk, and it protects against theft of the equipment, and not against people with access. The rotation done is the version one. Propose definitions in writing and a date for what is missing.

**Forgetting one person.** One data key per patient, with a precaution that brings down many answers: if the wrapped key goes into the backups and the master stays alive, deleting it from the database forgets nobody. Keep the wrapped keys out of the long-lived backups, or change the master in monthly batches, or use the tree. Once that is done, new records and the backups made after the change become unreadable. What stays out: the backups of the previous seven years, which do not have this separation; reports and tests sent to third parties; what the law requires to be kept. Migrating 640 thousand records needs a plan in the background, with a measure of progress.

**The supplier.** Refuse for now. The team does not have the people to run a private vault, and the collection at rest with a symmetric key is not the point most exposed to quantum risk. Ask them for the survey of where there is classical key exchange in the connections with the hospital, which is useful with or without the purchase.

**To the legal team:** what is the retention period for each type of record? How is a deletion request met during that period? Is making something unreadable by destroying a key accepted, and with what proof? The three answers change the design.

**Another defensible answer** puts the separation per patient first, because of the four weekly requests. It has to explain why it accepts the risk in May.
:::

::: limite How to mark it
Up to 10 points. **3** for dealing with the loss of the backup key before any purchase, with a test without the person who knows. **2** for distinguishing the three rotations and saying which one exists. **2** for a design with a key per person that deals with the copied wrapped keys **and** for the list of what it does not reach. **1** for separating who uses from who deletes. **1** for refusing or postponing the vault with an operational argument. **1** for asking the legal team without inventing the law. Points are lost by those who promise that changing the master meets the contract, who state without reservation that destroying the key complies with the LGPD, and who leave Danilo for later.
:::

## A research project that fits in a semester
**Question.** When organisations say that they can recover their own keys, how many really can, and in how long?

**Method.** Invite ten to fifteen small organisations. Each one declares, beforehand, who recovers and in how long. Then it does the rehearsal with a test key, with the same sheet and the clock running. Compare the declaration with the result. Interview the guardians about what was not written down.

**Data.** Time, success, number of people called, reason for each failure. No key value, no system name.

**Threats.** Those who agree to take part look after things better than average, and the result will be optimistic. An announced rehearsal is gentler than the real day. Fifteen cases allow you to describe failures, and not to estimate a rate for the country.

**What would change the conclusion.** If almost all of them recover within the declared time, this lesson's insistence on rehearsal will have been exaggerated for that group.

# lembrar
## What is firm, what has been measured and what is a bet
**Firm by proof.** Rewrapping does not reach someone who already has the data key. Fewer shares than the quorum say nothing about the secret, against any computer. With no copy of the key left, insiders know the same as outsiders.

**Firm for as long as the cipher lasts.** AES and ML-KEM withstand the known attacks. Their security is a much-tested belief, and not a theorem without assumptions. That is why NIST keeps a second option [@alagicb2025, p. 4-5].

**Measured, with limited range.** Most published flaws are in the use, and not in the library [@lazar2014]. In the hospitals studied, adopting encryption did not come with fewer publicised breaches [@miller2011]. Half of the sites visited in 2026 already exchange keys in a hybrid way [@dubey2026].

**A bet.** That a capable quantum machine will arrive before or after a certain year. Anyone who writes a date with no margin is selling something.

## The debate: change often or change well?
One tradition asks for short periods. Each change limits what a lost key reveals, and frequent change keeps the process alive. The documentation of the lesson's library goes that way and calls the change hygiene [@pyca2026].

Another tradition is wary. NIST itself warns that frequent manual change may expose more than it protects [@barker2020, p. 35], and a large provider acknowledges that its wrapping keys almost never wear out and that the change usually answers to an outside rule [@awsrot2026].

Both are right under different conditions. With automatic change, no hands and a rehearsal, shorten. With people copying values between screens, lengthen and improve the process first. The question that decides is: "was the last change proved with an old document?".

## Open problems
::: aberto Proving that a key was destroyed
**Question:** how does one organisation show another that no copy is left? A device can attest to what it did. Nobody attests to what a person copied beforehand. The standard rests on confidence in how the copies were managed [@chandramouli2025, p. 13]. **Method:** designs in which the key never exists whole outside the device, with a log that third parties verify. **Threat:** the proof covers the device, and not the printed report.
:::

::: aberto Changing the key of everything without reading anything
**Question:** can a huge collection be re-encrypted on a server you do not trust, at low cost and with a clear guarantee? The security definitions of updatable encryption are still changing [@levy2022, p. 1-2]. **Method:** comparing published schemes on a real collection, measuring time and what leaks about the age of the records. **Threat:** laboratory performance with files of the same size.
:::

::: aberto Post-quantum signatures at large scale
**Question:** how do you change the signatures of a national chain without stopping those who depend on it? In 2026, none of the domains measured had a post-quantum certificate [@dubey2026], and the Brazilian study on the subject points to vaults, cards and rules as part of the problem [@milanez2026]. **Threat:** what works with an up-to-date browser fails with ten-year-old equipment.
:::

::: aberto Interfaces that look after the key
**Question:** which library design leads someone without security training to keep the key properly? The experiment with 256 people pointed out the gap [@acar2017]. **Method:** repeat it with tasks that include keeping, changing and recovering, and not only encrypting. **Threat:** a short task in a laboratory does not show what happens the following month.
:::

## What would make this lesson change its mind
- A practical break of AES or ML-KEM. The advice not to touch the collection at rest in a hurry would fall on the same day.
- A recent study, with a comparison, showing that encryption at rest reduces breaches by insiders. We would rewrite the part about hospitals.
- A revision of the key management standard with other periods. We read revision 5, from 2020. The 2026 transition report itself already departs from a date that it projected [@moody2026, p. 15].
- A Brazilian deadline for post-quantum migration. We did not find one as of 29 December 2026.

## To take with you, in five questions
1. In which layer do we encrypt, and who still reads?
2. If the master disappears today, who recovers it, in how long, and when was that proved?
3. When we say "we rotate", which of the three things do we do?
4. Can whoever uses the key also delete it?
5. Which data of ours, recorded today by someone, would still matter in 2045?
