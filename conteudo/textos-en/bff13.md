# ideia
## The problem is not where to keep the token, but who can read it
The discussion usually starts in the wrong place: `localStorage`, memory or cookie? Before choosing the drawer, it is worth asking who lives in the house. In the browser, all the code on a page runs with the same powers. Yours, the charting library's and whatever somebody managed to inject are, to the browser, the same page.

::: definicao Portable credential
A credential is **portable** when code on the page can obtain its value and that value works somewhere else, without the page. An ordinary access token is of the **bearer** kind: whoever presents it is served, as with a banknote.
:::

The BFF does not hide the token better inside the page. It makes sure that no portable credential ever reaches it. What arrives is an `HttpOnly` cookie, which the browser sends and JavaScript does not read.

RFC 10017, the IETF's best practice for browser applications, gives the BFF three responsibilities: to be the OAuth client with a secret of its own, to keep the tokens in a session tied to a cookie, and to forward requests to the API with the right token [@rfc10017, section 6.1]. The first is often forgotten, and the part on failures shows why it weighs as much as the others.

## The same acronym was born for another reason
The name arose for a reason that was not security. Sam Newman described the pattern in 2015 from what he had seen at SoundCloud and REA: a single API tried to serve very different screens and became a bottleneck between teams. The way out was one server per experience, maintained by whoever builds the screen [@newman2015].

The RFC uses the same acronym with the emphasis elsewhere, and warns that the BFF should not be confused with a gateway: it is a component of the frontend application and is its OAuth client [@rfc10017, section 6.1].

| | Newman's BFF | RFC 10017's BFF |
|---|---|---|
| The pain it relieves | One API for screens that diverge | A token exposed to JavaScript |
| How many | One per experience | One per browser application |
| Test that it works | The screen's team releases on its own | No token appears in the browser |
| Can fail while being the other | Gathers data and still hands the token to the page | Protects the token and serves ten screens |

The two ideas fit in the same server, and neither guarantees the other. When somebody says "we already have a BFF", ask which column they mean. The lesson [aula:bff] looks after the first, and [aula:gateway] separates out what is common policy. Here it is the second that matters.

## How the advice changed
For years, the recommendation for pages was the implicit flow, in which the token came back in the address itself. There was a technical reason: browsers had no widespread way for a page to talk to an authorisation server on another domain. That reason has gone, and today the implicit flow must not be used [@rfc10017, section 7.2].

The next step was to have the page run the authorisation code flow with PKCE. That solved the interception of the code. It did not solve malicious code inside the page, which is another problem. RFC 10017 sets out the three current designs from most secure to least: BFF, a server that obtains the token and hands it to the page, and a page that does everything [@rfc10017, section 6].

The lesson [aula:oauth] explains the roles in the protocol, and [aula:sessao] compares session and token. This part assumes that you already know both.

# imagine
## Reception keeps the key, and still obeys whoever wears the wristband
The hotel picture gets the main point right: the pantry key never crosses the counter, and the wristband is good only at reception.

It can give a false feeling. Suppose somebody does not steal your wristband but persuades you, in the lobby, to order twenty coffees. Reception will deliver all twenty. The wristband is genuine and so is the person. The counter protects the key, and does not decide whether the order makes sense.

One reception rule is also missing from the story. If a guest says "take the key to the address on this piece of paper", the receptionist has to refuse. It sounds absurd in a hotel. In servers it is a common defect, and you are about to see it run.

# preveja
## "A five-minute token solves it"
The reasoning sounds good: if the token expires soon, the theft is worth little. Before the sum, make a guess. A malicious script runs in a page that will stay open for another 20 minutes. The access token lasts 60, 10 or 5 minutes. The refresh token, 8 hours, as in the RFC's own example. For how long can the attacker act in each design?

```python rodar
def minutes_of_abuse(design, page_open, access_life, refresh_life):
    if design == "BFF":
        return page_open
    if design == "server hands over":
        return page_open + access_life
    return max(page_open + access_life, refresh_life)


print("access lasts   BFF   server hands over   browser only")
for life in (60, 10, 5):
    row = [minutes_of_abuse(d, 20, life, 480) for d in ("BFF", "server hands over", "browser only")]
    print(f"{life:>8} min {row[0]:>5} {row[1]:>19} {row[2]:>14}")
```

Shortening the token helps in the middle column, from 80 down to 25 minutes. In the last one, it changes nothing: whoever takes the refresh token makes new access tokens. And nothing falls below 20 minutes, because during that time the script acts from inside.

The numbers come from a simple worst-case model, and they assume that the authorisation server notices nothing. What matters is the shape: a short life reduces **one** of the terms.

## "Whoever steals once steals the token of that moment"
The theft need not be a single event. The RFC describes the persistent version: the script schedules a copy of the token every few seconds and always has the newest. Against that, short lives and refresh token rotation achieve little. The attacker waits for the page to close and uses the last refresh token, which the legitimate application will never present again, so nobody notices the reuse [@rfc10017, section 5.1.2].

## "If the token is well hidden, that is the end of it"
This is the guess that most misleads experienced people. Suppose a perfect hiding place inside the browser. The malicious script has no need to find the token: it opens an invisible frame and asks for **another one**, using the session the person already has with the authorisation server. To that server, the request is identical to the legitimate one [@rfc10017, section 5.1.3].

Sun and Beznosov measured something similar in 2012, on 96 sites that accepted signing in with a Facebook account. With an XSS defect on any page of the site, they could obtain a token on 91% of them. The test worked even on sites that handled the token only on the server, because authorisation was granted silently to anyone who had authorised before [@sun2012, p. 2, 6]. The sites have changed since, and the percentage belongs to that time. The mechanism is still described in the 2026 standard.

# rodar
## Four attacks, three designs
Put together what has been said and the effect of each design can be deduced from two questions: what can the page read? Does the OAuth client have a secret?

```python rodar
designs = {
    "BFF": {"reads_access": False, "reads_refresh": False, "client": "secret"},
    "server hands over": {"reads_access": True, "reads_refresh": False, "client": "secret"},
    "browser only": {"reads_access": True, "reads_refresh": True, "client": "public"},
}


def what_it_gains(d):
    gains = ["act while the page is open"]
    if d["reads_access"]:
        gains.append("use the access elsewhere until it expires")
    if d["reads_refresh"]:
        gains.append("renew the stolen access")
    if d["client"] == "public":
        gains.append("ask for new tokens in silence")
    return gains


for name, design in designs.items():
    print(name)
    for gain in what_it_gains(design):
        print("   ", gain)
```

```svg alt="Table of four attacks by three designs. With the BFF, only the first attack works, acting while the page is open. With the server that hands the token over, the first two. With the browser-only design, all four" legenda="Each row is something a malicious script attempts. The first is the same in all three columns, and the difference between the designs lies in the other three."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="210" y="24" font-size="15" text-anchor="middle" fill="#34d399">BFF</text><text x="284" y="24" font-size="15" text-anchor="middle" fill="#facc15">server</text><text x="284" y="42" font-size="15" text-anchor="middle" fill="#facc15">hands over</text><text x="358" y="24" font-size="15" text-anchor="middle" fill="#fb8b8b">browser</text><text x="358" y="42" font-size="15" text-anchor="middle" fill="#fb8b8b">only</text><text x="12" y="77" font-size="15" text-anchor="start" fill="#e6edf3">act while the</text><text x="12" y="95" font-size="15" text-anchor="start" fill="#e6edf3">page is open</text><rect x="182" y="62" width="58" height="42" rx="7" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="211" y="88" font-size="15" text-anchor="middle" fill="#fb8b8b">yes</text><rect x="256" y="62" width="58" height="42" rx="7" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="285" y="88" font-size="15" text-anchor="middle" fill="#fb8b8b">yes</text><rect x="330" y="62" width="58" height="42" rx="7" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="359" y="88" font-size="15" text-anchor="middle" fill="#fb8b8b">yes</text><text x="12" y="133" font-size="15" text-anchor="start" fill="#e6edf3">use the token</text><text x="12" y="151" font-size="15" text-anchor="start" fill="#e6edf3">elsewhere</text><rect x="182" y="118" width="58" height="42" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="211" y="144" font-size="15" text-anchor="middle" fill="#34d399">no</text><rect x="256" y="118" width="58" height="42" rx="7" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="285" y="144" font-size="15" text-anchor="middle" fill="#fb8b8b">yes</text><rect x="330" y="118" width="58" height="42" rx="7" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="359" y="144" font-size="15" text-anchor="middle" fill="#fb8b8b">yes</text><text x="12" y="189" font-size="15" text-anchor="start" fill="#e6edf3">renew the</text><text x="12" y="207" font-size="15" text-anchor="start" fill="#e6edf3">stolen token</text><rect x="182" y="174" width="58" height="42" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="211" y="200" font-size="15" text-anchor="middle" fill="#34d399">no</text><rect x="256" y="174" width="58" height="42" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="285" y="200" font-size="15" text-anchor="middle" fill="#34d399">no</text><rect x="330" y="174" width="58" height="42" rx="7" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="359" y="200" font-size="15" text-anchor="middle" fill="#fb8b8b">yes</text><text x="12" y="245" font-size="15" text-anchor="start" fill="#e6edf3">ask for tokens</text><text x="12" y="263" font-size="15" text-anchor="start" fill="#e6edf3">in silence</text><rect x="182" y="230" width="58" height="42" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="211" y="256" font-size="15" text-anchor="middle" fill="#34d399">no</text><rect x="256" y="230" width="58" height="42" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="285" y="256" font-size="15" text-anchor="middle" fill="#34d399">no</text><rect x="330" y="230" width="58" height="42" rx="7" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="359" y="256" font-size="15" text-anchor="middle" fill="#fb8b8b">yes</text></svg>
```

The first row is the same in all three. No sign-in architecture stops malicious code from acting while the page is open, and the RFC says so bluntly: the only defence is to keep it from running [@rfc10017, section 6.1.4.1].

The last row is the one the client secret solves. Even if the script obtains an authorisation code, it lacks the credential to exchange it for tokens, and that credential is on the server. That is why the standard **requires** the BFF to be a client with a secret [@rfc10017, section 6.1.3.1]. A server that keeps tokens and presents itself as a public client loses this protection.

## What can be proved about the BFF
The guarantee can be written as a result, and the gain lies in seeing the assumptions.

::: teorema What does not cross cannot be taken
Suppose that: (1) the browser honours `HttpOnly` and the same-origin policy; (2) the BFF sends the token only to the API, and no response from it contains a token or the value of the cookie; (3) the API accepts only tokens, and the BFF only the cookie; (4) the authorisation server hands tokens only to whoever presents the client secret; (5) the person does not type their password into the attacked page; (6) the script cannot read any authorisation code. Then a script in the page cannot send out any value that gives access to the API or to the BFF after the page closes. And no design that keeps the page working stops that script from acting while the page is open.
:::

::: demonstracao
First part. What the script can send out is a function of what it reads: the page's content, the origin's storage and the responses to the requests it makes. By assumption 2, no response carries a token or a cookie, and the BFF does not send the token anywhere else. By 1, the cookie does not appear in any reading. By 6, it does not read authorisation codes, and by 4 it gets no tokens directly from the server that issues them. By 5, the password does not pass through there. Hence no value within its reach is accepted by the API or by the BFF, which by assumption 3 accept only a token and a cookie.

Second part. If the legitimate page can carry out an operation, it does so with requests that the browser completes with the cookie. The script runs in the same origin, with the same powers, and can make the same requests. A server that refused them would also refuse the legitimate ones, because they are identical.
:::

Two caveats. The theorem speaks of **access**, and not of data: whatever the page has already shown can be copied out. And the second part has a useful exception, the operations that ask for something the script does not have, such as confirming on a phone. The requests then stop being identical. Confirming each payment, and not only the sign-in, uses that exception.

Each assumption is a place where the guarantee leaks away. Assumption 2 fails with a debugging route that returns the whole session. Assumption 3 fails when the API accepts the cookie too. Assumption 5 fails with a false "your session has expired" drawn by the script itself, which is why sign-in should stay at the authorisation server's address, with a method that resists fake pages.

Assumption 6 looks redundant, since the code alone is worth nothing without the client secret. It is not redundant, because someone holds that secret and serves anybody: the BFF itself. The attacker starts a sign-in on their own computer and keeps the authorisation address that the BFF generated. The script opens that address in the victim's browser, in an invisible frame. If it manages to read the code that comes back, it sends the code to the attacker, who hands it to the BFF in **their own** session. The secret is right, so is PKCE, and the attacker's session now holds the victim's token. This reasoning is ours, and the standard does not spell it out. The practical consequence is to look after the return address: it should not open inside a frame, and it should always redirect to an address without the code, even when there is an error.

The rest of this lesson walks through these places.

## How often malicious code gets in
The protection is worth as much as the risk is real. Four measurements help to size it.

**Almost every site runs third-party code.** In 2012, 88.45% of the 10,000 most visited sites loaded at least one library from another domain, and some trusted as many as 295 different servers [@nikiforakis2012, p. 2-3]. Each of these can, if broken into, run code in the page.

**Browser storage is treated as trustworthy.** Steffens and colleagues examined the 5,000 most visited domains. More than 8% used a value kept in the browser in a way that allowed code to run. Among sites that use stored data, it was 21% [@steffens2019, p. 1]. An attack that gets in once can therefore come back at every visit.

**Third parties read that storage.** Ahmad, Casarin and Calzavara, at the University of Venice, followed 3,207 data flows connected to it, across 651 domains. A third involved another origin, and 71% belonged to known trackers [@ahmad2022, p. 4-5]. They did not measure tokens. What follows is that a token kept there would have company.

**The most quoted barrier is often badly built.** Content Security Policy tells the browser which scripts may run. In a survey by Google, 94.68% of the policies that tried to limit scripts could be bypassed, usually through lists of allowed domains [@weichselbaum2016, p. 1]. The work dates from 2016 and proposed the alternative that RFC 10017 recommends today, with a single-use code on each authorised script [@rfc10017, section 5].

These are four populations and four different dates. Together they support a modest sentence: counting on the absence of malicious code is a bad bet.

## Thursday, 5 pm: "this is not going out"
The four measurements above convince those who were already worried. In a real project, the conversation tends to arrive late, with a deadline in the middle. The scene is composite and fictional, and the numbers are made up.

A chain of veterinary clinics is going to launch a page on Monday for families to follow appointments. Thirty clinics have already trained their receptions. On Thursday, at 5 pm, Iara, from security, opens the browser and finds the refresh token in `localStorage`, valid for 30 days. She writes in the project channel: "this is not going out".

Caio, who leads the interface, replies in front of everyone: "you only turn up to say no".

### What happened in March
Both are right, and the proof is in the same channel, months earlier. In March, someone on Caio's team asked: "where do we keep the token?". The reply came 19 days later. It was the address of a long standard, without a word about their case. The team had already followed a tutorial.

Iara serves 14 teams on her own. In the last incident, the report named her, and not whoever released the system. She learned to write little and to leave no doubt.

Lorena, the product manager, promised the date to the clinics. She reads the two messages and understands one thing: the launch is dead, and nobody has told her the size of the risk.

### The blame isn't where people usually put it
Hala Assal and Sonia Chiasson surveyed 123 people who develop software in Canada and the United States. Most didn't treat security as someone else's problem. The most cited obstacle was the lack of a formal plan or process [@assal2019, p. 8 and 10]. Seven people said that, with the deadline close, they shipped knowing about the flaw, to deal with it later [@assal2019, p. 10]. These are answers from people who agreed to talk about themselves, and they may flatter.

Hernan Palombo and colleagues came close by another route. Two researchers worked inside a software company, for a year and a half in total. They saw flaws introduced or overlooked **on purpose**, because of the difficulty of reconciling each stakeholder's responsibilities, and conclude that not everything can be put down to a lack of knowledge [@palombo2020]. We read the abstract, and it is a single company. Both works point to the same question: who should have answered in March?

### Between "not going out" and "going out like this"
| Path | Gains | Loses |
|---|---|---|
| Wait for the BFF, three weeks | the right design | Lorena's word with 30 clinics |
| Launch as it is | the date | a 30-day token within reach of any script on the page |
| Launch only the calendar on Monday, with no refresh token and one-hour access held in memory; the BFF in three weeks | the date, with less harm if something goes wrong | people sign in again every hour or when they reload; prescriptions and payments wait |

The third isn't secure. It is **less** insecure, and the difference has to be said aloud: a malicious script can still act while the page is open and take an access that is valid for up to an hour. Iara writes that in three lines. She doesn't sign for the risk, and neither does Caio. The one who signs is Tadeu, the area's director, because he is the one who can tell the clinics to wait. The sheet has an end date. If the BFF isn't live by then, the page comes down.

Tadeu asks whether they couldn't "leave it as it was, it's three weeks". Iara answers with the table, and not with the standard. He chooses the third row.

The cost spreads. Receptions hear complaints from people who have to sign in again. Caio rebuilds the sign-in twice in a month. And Iara spends the three weeks building the BFF **with** the team, as a template another team can copy, while four reviews for other projects wait. She tells all four on the first day.

::: exercicio Rewrite "this is not going out"
You have found a serious flaw two working days before launch. Write the message to the project channel, in up to six sentences.
:::
::: solucao
One version: "The page keeps a 30-day refresh token where any script can read it. If a malicious script gets in, it acts in the person's name for a month, even with the page closed. I don't recommend launching like this. We can keep Monday with the calendar only, without that token, and with a sign-in every hour; the full design takes three weeks. The risk that remains needs acceptance from whoever answers for the area, by noon tomorrow. I saw that you asked about this in March and the reply didn't help; I can sit down with Caio today at 6 pm."

**Marking, from 0 to 5.** Describes the harm as a consequence, and not as an acronym (1). Recommends clearly (1). Offers a path that fits the deadline and says what is lost on it (1). Separates whoever warns from whoever accepts the risk (1). Acknowledges your own share in the delay, if there is one (1). If there are already signs of a break-in, the message is a different one: start the incident plan, and not the project channel.
:::

**One step up.** A principal counts how many of the 14 teams have the same defect, finds five, and swaps five refusals for one ready-made template. A director reads the dates: 19 days for a reply, and one person for 14 teams. She had given Iara the power to stop a launch, and given nobody the duty to answer in March. She reaped what she had designed: security that is only seen on a Thursday.

# linhas
## The cookie, attribute by attribute
The lesson's program puts three marks on the cookie. The standard asks for more, and each item closes a specific door [@rfc10017, section 6.1.3.2].

| Item | Strength in the standard | Door it closes |
|---|---|---|
| `Secure` | Mandatory | The cookie travelling without encryption |
| `HttpOnly` | Mandatory | The script reading the value |
| `SameSite=Strict` | Recommended | Another **site** triggering requests with it |
| Path `/` | Recommended | Required by the prefix below |
| No `Domain` | Recommended | The cookie being valid on subdomains |
| `__Host-Http-` prefix | Recommended | A subdomain or a script creating a cookie with the same name |

The last item is the least known. The browser accepts a cookie whose name begins with `__Host-` only if it comes over a secure connection, with path `/` and without `Domain`. The rule lives in the **name** because the server does not get the attributes back: it sees name and value, and nothing else. A name that can exist in only one way carries its own proof.

Few people use it. In June 2022, among 58,068 origins that created cookies, 113 used the `__Host-` prefix [@squarcina2023, p. 5547].

## Site and origin are different boundaries
Almost every CSRF mistake in this design comes from swapping one word for the other.

- **Origin** is the trio of scheme, full name and port. `https://student.school.test` and `https://blog.school.test` are different origins.
- **Site** is the registrable domain. The two addresses belong to the **same site**.

`SameSite` protects against another site. It does not protect against the neighbour.

```svg alt="A dashed outline holds two origins of the site school.test, the BFF's and that of a blog that was broken into. The arrow from the blog to the BFF carries the cookie. The arrow from prizes.test, outside the outline, is cut by a cross" legenda="The yellow outline is the site. SameSite blocks whoever is outside it, on the right, and lets the neighbour inside go through."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="12" y="34" width="262" height="250" rx="14" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="9 6"/><text x="143" y="24" font-size="15" text-anchor="middle" fill="#facc15">one site: school.test</text><rect x="34" y="54" width="218" height="58" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="143.0" y="79.0" font-size="15" text-anchor="middle" fill="#e6edf3">student.school.test</text><text x="143.0" y="98.0" font-size="15" text-anchor="middle" fill="#e6edf3">BFF</text><rect x="34" y="212" width="218" height="58" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="143.0" y="237.0" font-size="15" text-anchor="middle" fill="#e6edf3">blog.school.test</text><text x="143.0" y="256.0" font-size="15" text-anchor="middle" fill="#e6edf3">broken into</text><rect x="302" y="122" width="88" height="76" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="346.0" y="156.0" font-size="15" text-anchor="middle" fill="#e6edf3">prizes.</text><text x="346.0" y="175.0" font-size="15" text-anchor="middle" fill="#e6edf3">test</text><path d="M143 212L143.0 123.0" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#fb8b8b" transform="translate(143.0 123.0) rotate(-90.0)"/><text x="152" y="158" font-size="15" text-anchor="start" fill="#fb8b8b">the cookie</text><text x="152" y="178" font-size="15" text-anchor="start" fill="#fb8b8b">goes along</text><path d="M302 150L267.9 110.8" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#c084fc" transform="translate(267.9 110.8) rotate(-131.0)"/><path d="M272 122l16 -16M288 122l-16 -16" stroke="#34d399" stroke-width="4"/><text x="336" y="222" font-size="15" text-anchor="middle" fill="#34d399">cookie</text><text x="336" y="241" font-size="15" text-anchor="middle" fill="#34d399">blocked</text></svg>
```

The program imitates three decisions: the browser's when attaching the cookie, that of the CORS preflight, and the BFF's when demanding a header of its own. The function that works out the site takes the last two parts of the name, which is enough for the examples and would be wrong for domains such as `.co.uk`, which browsers handle with a public list.

```python rodar
def site(host):
    return ".".join(host.split(".")[-2:])


def arrives_with_cookie(origin, bff, samesite):
    if samesite == "strict":
        return site(origin) == site(bff)
    return True


def browser_sends(origin, bff, own_header, allowed=()):
    preflight = origin != bff and own_header
    return not preflight or origin in allowed


def attack_works(origin, needs_header, bff="student.school.test"):
    sent = browser_sends(origin, bff, own_header=needs_header)
    return sent and arrives_with_cookie(origin, bff, "strict")


for origin in ["prizes.test", "blog.school.test"]:
    for needs in [False, True]:
        print(
            f"{origin:<17} needs header: {needs!s:<6} attack works: {attack_works(origin, needs)}"
        )
```

The school's blog, if broken into, can pay in your name when the only defence is `SameSite`. The header of its own solves this because it forces the browser to ask the BFF first whether that origin may, and the BFF does not authorise it.

The idea of the header is old. Barth, Jackson and Mitchell already described it in 2008 as effective, with one cost: every operation that changes something has to be sent by script, and not by an ordinary form [@barth2008, p. 2]. For a modern page, that cost has gone, because it already works that way. The RFC makes a CSRF defence mandatory and warns that relying on CORS alone fails: a `POST` with no body and no header of its own goes through without the preflight [@rfc10017, section 6.1.3.3.2].

::: debate Does SameSite solve CSRF?
Khodayari and Pellegrino studied the 500,000 most visited sites during the change of browser defaults. They conclude that much of the effectiveness depends on developers understanding the rule, and they found bypasses on popular sites. The new default also affected about 19% of the features that relied on cross-site requests, most of them for advertising [@khodayari2022]. We read the abstract of this work.

Squarcina and colleagues go further. With an attacker on a subdomain, they show that even CSRF tokens, regarded as the strong defence, fail in well-known frameworks: 9 of the 13 analysed had some session integrity flaw [@squarcina2023, p. 5540].

The RFC stands in between: `SameSite=Strict` is adequate **if** no other application shares the site with the BFF [@rfc10017, section 6.1.3.3.1]. All three agree once the question is put well. The attribute is good against strangers and was not made against neighbours.
:::

## The cookie's value must be impossible to guess
In the lesson, the session is called `s-1`, to fit on the screen. If it really were like that, trying `s-2` would be enough. How many characters are needed? If there are $S$ open sessions and the code has $b$ random bits, the average number of attempts before hitting one of them is close to $2^b/(2S)$.

```python rodar
import secrets


def wait_time(bits, sessions, per_second):
    seconds = 2**bits / sessions / 2 / per_second
    if seconds < 60:
        return f"{seconds:.0f} seconds"
    return f"{seconds / (365 * 24 * 3600):.0e} years"


for bits in (32, 64, 128):
    print(
        f"code of {bits:>3} bits: on average, {wait_time(bits, 100_000, 10_000)} to hit a session"
    )
print("a 128-bit code takes", len(secrets.token_urlsafe(16)), "characters")
```

The generator matters as much as the size. In Python, use `secrets`, which was made for this, and not `random`, whose sequence can be reconstructed by someone watching its output.

## The identifier changes at sign-in
There is an attack that does not steal the session: it **offers** one. The attacker opens a session, plants its identifier in the victim's browser and waits. When the victim signs in, the server ties their account to a session that somebody else knows.

The defence fits on one line: at sign-in, create a new identifier and delete the old one. The same goes for the CSRF secret. In the study by Squarcina and colleagues, 7 of the 12 frameworks that kept that secret in the session were vulnerable, and in 6 the cause was not changing it at sign-in. The proposed correction was checked by computer in a formal model [@squarcina2023, p. 5549, 5552].

Notice the protection a BFF offers here. It creates the session at the end of the authorisation flow. If it **always** creates it at that moment, and never reuses the one that came with the request, fixation has nothing to stand on.

## Session on the server or inside the cookie
The lesson's `sessions` dictionary is a session on the server. There is another option: putting the tokens inside the cookie itself, encrypted with a key that only the BFF has.

| | Session on the server | Session in an encrypted cookie |
|---|---|---|
| Cancel now | Delete the row | Revoke the tokens at the issuer |
| Several copies of the BFF | Must share the table | Must share the key |
| Size | A short code | Limited by the size of a cookie |
| If the BFF's disk leaks | Tokens exposed, if not encrypted | Only the key |

The standard notes that, in a BFF, the cookie session loses its greatest defect, because control comes from revoking the tokens. And it considers the server session advisable only at small scale, because of the work of replicating it [@rfc10017, section 6.1.2.3]. Many teams disagree in practice and use fast shared storage. The constraint that decides is another one: how quickly do you need to cut a session off? If an access token lasts an hour and the API does not consult the issuer, revoking the refresh token does not cut the access already issued. Deleting the session on the server does, because the token disappears from the only party that was using it.

# quebre
## The bridge that hands the key to any address
The BFF receives a request, attaches the token and forwards it. Who chooses the destination? A tempting version builds the address from the path that came from the page, so as not to write one route per operation.

```python rodar
from urllib.parse import urljoin, urlsplit

API = "https://api.school.test/v1/"
ROUTES = {"balance": API + "balance", "marks": API + "marks"}


def open_bridge(path):
    target = urljoin(API, path)
    return urlsplit(target).netloc


def bridge_with_list(name):
    return urlsplit(ROUTES[name]).netloc if name in ROUTES else "refused"


for request in ["balance", "//collect.test/x", "https://collect.test/x"]:
    print(
        f"{request:<23} open, sends the token to: {open_bridge(request):<16} with a list: {bridge_with_list(request)}"
    )
```

The second line is the surprising one. A path that begins with two slashes is, by the rules of addresses, **another server**. The standard library function did what it should. The BFF has now sent the person's token to the attacker's collection point, and in doing so it gave the script back what it could not read. This is assumption 2 of the theorem falling.

```svg alt="The page asks the BFF for the path with two slashes and collect.test. Two arrows with a token leave the BFF: the green one, correct, goes to the API, and the red one goes to the attacker's collector" legenda="The request comes in like any other. The BFF attaches the token and sends it where the request said, the red arrow."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="12" y="96" width="92" height="58" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="58.0" y="130.5" font-size="15" text-anchor="middle" fill="#e6edf3">page</text><rect x="158" y="96" width="84" height="58" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200.0" y="130.5" font-size="15" text-anchor="middle" fill="#e6edf3">BFF</text><rect x="296" y="30" width="92" height="54" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="342.0" y="62.5" font-size="15" text-anchor="middle" fill="#e6edf3">API</text><rect x="296" y="170" width="92" height="54" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="342.0" y="202.5" font-size="15" text-anchor="middle" fill="#e6edf3">collector</text><path d="M104 125L147.0 125.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#6aaeff" transform="translate(147.0 125.0) rotate(0.0)"/><text x="74" y="180" font-size="15" text-anchor="middle" fill="#e6edf3">//collect.test/x</text><path d="M242 112L287.4 70.1" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#34d399" transform="translate(287.4 70.1) rotate(-42.7)"/><path d="M242 140L287.5 183.8" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#fb8b8b" transform="translate(287.5 183.8) rotate(43.9)"/><text x="236" y="60" font-size="15" text-anchor="middle" fill="#34d399">token</text><text x="236" y="204" font-size="15" text-anchor="middle" fill="#fb8b8b">token</text><text x="200" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">the request chooses the destination</text></svg>
```

The RFC treats this as an obligation: the BFF must validate the destination against an explicit list before forwarding, and limiting the methods allowed on each route as well reduces the risk further [@rfc10017, section 6.1.3.6]. The repair in the program turns the construction round. The page sends a **name**, and the address comes from a table of yours. It is the principle of the lesson [aula:bordafina]: the edge translates into a set that you defined, and refuses the rest.

## Three tabs bring down their own session
Some authorisation servers change the refresh token at each use. If a spent token reappears, they assume theft and cancel the active refresh token. It is good detection [@rfc9700, section 4.14.2]. With it, the BFF can attack itself.

The access token has expired. The page makes three requests at the same time. Each notices the expiry and tries to refresh with the same token.

```python rodar
import asyncio


class Issuer:
    def __init__(self):
        self.current, self.revoked = 1, False

    async def refresh(self, token):
        await asyncio.sleep(0)
        if self.revoked or token != self.current:
            self.revoked = True
            return None
        self.current += 1
        return self.current


async def request(issuer, session, lock=None):
    if lock is None:
        read = session["token"]
        await asyncio.sleep(0)
        session["token"] = await issuer.refresh(read)
        return
    async with lock:
        if session["expired"]:
            session["token"] = await issuer.refresh(session["token"])
            session["expired"] = False


async def three_tabs(with_lock):
    issuer, session = Issuer(), {"token": 1, "expired": True}
    lock = asyncio.Lock() if with_lock else None
    await asyncio.gather(*(request(issuer, session, lock) for _ in range(3)))
    return "session cut off" if issuer.revoked else "session alive"


print("three requests at once, no lock:  ", asyncio.run(three_tabs(False)))
print("three requests at once, with lock:", asyncio.run(three_tabs(True)))
```

The first refreshes. The second presents a token already spent, and the issuer cuts everything off. The person is sent to the sign-in screen for no reason, now and then, and only when the page is busy. It is the kind of defect nobody reproduces at their own desk.

The lock makes the second request wait and, on entering, find that there is nothing left to refresh. The second check, **inside** the lock, is the part people forget. With several copies of the BFF, a lock in memory is not enough: it has to live where the session lives, and the lesson [aula:lockdist] discusses the precautions. It is also worth asking whether rotation is needed. The standard's requirement is for public clients, and the refresh token of a client with a secret is already tied to it [@rfc9700, section 2.2.2].

## Two cookies with the same name
A subdomain can create a cookie with `Domain=school.test`, and the browser starts sending two cookies called `session`. The server sees only the names and values. Which one counts?

```python rodar
from http.cookies import SimpleCookie
from starlette.requests import cookie_parser

received = "session=from-the-attacker; session=from-the-person"
first = dict(p.split("=") for p in reversed(received.split("; ")))

print("standard library:", SimpleCookie(received)["session"].value)
print("Starlette:       ", cookie_parser(received)["session"])
print("keeps the first: ", first["session"])
```

Both libraries keep the last. A reader that keeps the first chooses the attacker's. Since the order depends on the cookies' path and creation date, an attacker tries to adjust it until they win. The `__Host-` prefix tackles the cause, because it stops the second cookie from existing under that name.

Not even the prefix is magic. Squarcina and colleagues found browsers and libraries in which a cookie **with no name**, whose value was `__Host-sid=evil`, reached the server looking like the protected cookie. Browsers corrected it, and the standard was updated [@squarcina2023, p. 5540, 5544]. The lesson reaches beyond cookies: two readers of the same message that do not agree open a flaw, the subject of the neighbouring lesson.

## What the BFF makes worse
One more server in the path brings problems that the page alone did not have.

- **A target that concentrates everything.** Everyone's tokens are in the same place. A flaw in the BFF is worth more than a flaw in one page.
- **A single address as seen by the API.** A limit on requests per address, at the API, starts adding everybody up and may block the whole school [@rfc10017, section 6.1.3.5]. Agree another key for the limit, such as the person.
- **Someone who sees all the traffic.** If the BFF belongs to another company, it sees every request and every response, which is a privacy question [@rfc10017, section 6.1.3.4].
- **One more crossing.** The arithmetic is in [aula:chamardireto]. When the API belongs to the same team, the standard allows it to be hosted alongside the BFF and the request answered there, with no network [@rfc10017, section 6.1.2.5].

The last item leads to the question that would avoid half of these projects: **do you need OAuth between your page and your API?** If both are yours and share the domain, a session cookie may be enough. The RFC itself regrets that straightforward applications become complicated through using OAuth in place of a session [@rfc10017, section 7.1].

::: limite What we did not find
In this search we did not find a study that compares, in real systems, incidents of token theft before and after adopting a BFF. The standard's recommendation rests on threat analysis and on the consensus of specialists. The analysis is sound, with assumptions you can check one by one, and it is still different from a measurement.
:::

# agora
## Exercises, from a warm-up to a qualifying exam

::: exercicio 1. Which door was left open?
Say what a malicious script or a neighbour can achieve in each case: (a) a cookie with `HttpOnly`, without `Secure`; (b) a complete cookie, and a `/debug/session` route that returns the session as JSON; (c) a `SameSite=Strict` cookie, with no header of its own, and the company blog on a subdomain; (d) a BFF that accepts `?target=` in the address.
:::
::: solucao
(a) The script does not read the cookie, but it can travel over an unencrypted connection, where the network reads it. (b) Assumption 2 of the theorem has fallen: the script asks for the route and takes the tokens. (c) The blog, once broken into, triggers requests with the cookie, because it belongs to the same site. (d) The script asks the BFF to send the token to another server.
:::

::: exercicio 2. The payment in a GET
A team demands the header on every `POST`, and left `GET /pay?amount=50` from an old system. The cookie is `SameSite=Lax`. What happens when the person clicks a link received in a message?
:::
::: solucao
The browser opens the address, and that is a top-level navigation with `GET`. With `Lax`, the cookie goes along, and the payment is made. The header was not demanded because the method was not `POST`. There are two repairs, and both are necessary: `GET` never changes anything, and the cookie becomes `Strict`. The first is the one that removes the cause.
:::

::: exercicio 3. Revocation and time
The access token lasts 15 minutes and the API checks it without consulting the issuer. A student reports that her computer was stolen with the session open. How long does it take to cut off access with (a) the token in the page, (b) a session on the BFF's server, (c) a session in an encrypted cookie?
:::
::: solucao
(a) Up to 15 minutes after revoking the refresh token, because the token already issued is still accepted. (b) At once: with the session deleted, the BFF has nothing left to attach. (c) The BFF receives the cookie and still finds a valid token in it. If it consults nothing, it takes up to 15 minutes. Cutting sooner requires a list of cancelled sessions in the BFF, which brings back part of the state that the cookie avoided.
:::

::: exercicio 4. A cookie tied to the device
A malicious program installed on the computer reads the browser's cookie file. Does the BFF help? And a key kept in hardware?
:::
::: solucao
The BFF does not help: `HttpOnly` limits JavaScript, and not another program on the machine. The cookie it read works on another computer, because it is a bearer credential too. The standard recognises this theft as growing [@rfc10017, section 8.6].

A key that never leaves the hardware changes that. This is the Device Bound Session Credentials proposal, under development at the W3C: the browser proves from time to time that it still has the key, and the copied cookie soon loses its validity. The document states the limit: the malicious program can still act **on that** device while it is there [@dbsc, section 2.1]. It is the second part of the theorem, one floor below.
:::

::: exercicio 5. Qualifying level
DPoP ties the token to a key that the browser does not let anyone export. A colleague proposes: "with DPoP in the page, we can do without the BFF". (a) Which of the four rows in the figure does DPoP change? (b) Build the attack that remains. (c) Which assumption of the theorem does DPoP not supply? (d) In what situation is the proposal acceptable?
:::
::: solucao
(a) The rows for using and for renewing away from the page. A token taken without the key is useless [@rfc10017, section 6.3.4.2.2].

(b) The script generates a key pair **of its own**, silently starts a new authorisation flow and presents its own key when exchanging the code. It receives tokens tied to the attacker's key and takes them away. The legitimate key was never touched. The RFC describes this path [@rfc10017, section 5.1.3]. There is also on-the-spot use, in which the script asks the page to sign proofs; the DPoP standard warns that, with hostile code in the client, the guarantee no longer holds [@rfc9449, section 11.4].

(c) Assumption 4. The page is a public client, so any code in its origin can complete a flow.

(d) When no server is possible, the data is low risk and you want to reduce the damage of a token leaked by other routes, such as a log entry. The RFC does not recommend the browser-only client for business applications or for those with personal data [@rfc10017, section 6.3.4.3].
:::

## A small, feasible research plan
**Question.** Among open projects that call themselves a BFF, how many meet the standard's requirements?

**Method.** Search for public projects with "BFF" in the description and classify each: Newman's, the RFC's, or both. In those that handle sign-in, check eight items: a client with a secret, tokens absent from responses, `Secure`, `HttpOnly`, `SameSite`, the prefix, a CSRF defence and a list of destinations. Run everything on your own machine, with test accounts.

**Data.** A table of project by item, with the line of code that supports each answer.

**Threats.** Demonstration projects exaggerate the flaws. Items may be met by a component in front, outside the code. Two people classify, and you report their agreement.

**Ethical care.** Do not test other people's live systems. If you find a flaw in a project in use, tell its maintainers before publishing.

# lembrar
## What is under debate
**Separate inside the browser or outside it?** The BFF takes the privilege to another machine. Another line of research tries to separate privileges within the page itself. In his doctoral thesis at Berkeley, Akhawe placed most of the code in components without privilege and left a small core with access to what matters. In the cases studied, the code holding full powers shrank by a factor of 6 to 10,000 [@akhawe2014, p. 32]. Yip's thesis, at MIT, followed information between the server and the browser so that untrusted code could not carry it out [@yiptese]. Both ideas are compatible with the BFF: it looks after the credential, and internal separation limits what hostile code does with the page open, precisely the row the BFF does not reach.

**Detect or prevent.** Nunan, in a master's dissertation at the Federal University of Amazonas, trained classifiers to recognise pages with XSS from the address and the document [@nunan2012]. Detection is useful for raising an alert. As the only barrier it is weak, because an attacker can test variations until one gets through. This assessment is the lesson's.

**What the formal proof covers.** Fett, Küsters and Schmitz modelled OAuth 2.0 in a detailed model of the web, found four attacks, proposed corrections and then proved the security properties [@fett2016]. It is one of the strongest results in the field. The proof is of the protocol, with good practice followed. Malicious code inside an honest page lies outside what the protocol can guarantee, and that is where the BFF works.

::: aberto Does a session tied to the device change the recommendation?
If cookies and tokens stop being bearer credentials, part of the BFF's advantage shrinks. The W3C document is still a working draft, and it says itself that citing it as anything finished is inappropriate [@dbsc]. **Open question:** with sessions tied to the device, which attacks still separate the BFF from the page that does everything? **Possible method:** repeat the standard's table of four attacks with the new assumption and look for counterexamples in a formal model of the web. **Threat:** the model may assume hardware and a browser better than the real ones.
:::

## What to take to your next security review
- Open the browser's tools and look for the token in responses, storage and addresses. It should be in none of them.
- Does the BFF have a secret of its own with the authorisation server?
- Which other systems live on the same site?
- Does the destination of each forwarded request come from a table of yours?
- Do two simultaneous requests with expired access refresh only once?
- Do we need OAuth here, or a session?
