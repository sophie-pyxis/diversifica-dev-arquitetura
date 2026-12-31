# ideia
## A test is a question with the answer already written down
You already test without giving it that name. You run the program, look at the number on the screen and think: "that's right". The trouble is that this test lives in your head. Tomorrow, when somebody changes a line, it will not run again on its own.

Writing a test means taking that check out of your head and putting it in a file. It then has three parts that anyone can read.

::: definicao Test
A **test** is code that chooses an input, calls the function and compares the result with an **expected value**, written beforehand by someone who knows the rule. If the two are equal, the test **passes**. If they differ, it **fails**. People often call the first case **green** and the second **red**.
:::

Notice who does what. The computer makes the comparison, and never gets tired. The expected value comes from a person. The test is worth as much as that person knew about the rule when they wrote it.

## The three parts have names
The documentation for pytest, the testing tool this course uses most, splits a test into arrange, act and assert, with a cleanup at the end when it is needed [@pytestanatomia]. In plainer words: *prepare*, *do* and *check*.

```svg alt="Three boxes joined by arrows: arrange the data, act by calling the function and assert the result" legenda="Read from top to bottom. When a test is confusing, one of the three parts is usually too big or missing."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><rect x="8" y="8" width="384" height="82" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(20 34) scale(1.25)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><text x="64" y="34" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">Arrange</text><text x="64" y="57" font-size="15" text-anchor="start" fill="#e6edf3" font-family="ui-monospace,Menlo,monospace">weight, capacity = 23, 6</text><text x="64" y="79" font-size="15" text-anchor="start" fill="#b9c5d2">the data you chose</text><path d="M200 90L200 107" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 116L194 105L206 105z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.6s" begin="-0.0s" repeatCount="indefinite" path="M200 90L200 108"/></circle><rect x="8" y="116" width="384" height="82" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(20 142) scale(1.25)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 3l0 7l6 0l-8 11l0 -7l-6 0l8 -11" /></g><text x="64" y="142" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">Act</text><text x="64" y="165" font-size="15" text-anchor="start" fill="#e6edf3" font-family="ui-monospace,Menlo,monospace">got = machines(weight, capacity)</text><text x="64" y="187" font-size="15" text-anchor="start" fill="#b9c5d2">one call only</text><path d="M200 198L200 215" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 224L194 213L206 213z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.6s" begin="-0.5s" repeatCount="indefinite" path="M200 198L200 216"/></circle><rect x="8" y="224" width="384" height="82" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(20 250) scale(1.25)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 20l10 0" /><path d="M6 6l6 -1l6 1" /><path d="M12 3l0 17" /><path d="M9 12l-3 -6l-3 6a3 3 0 0 0 6 0" /><path d="M21 12l-3 -6l-3 6a3 3 0 0 0 6 0" /></g><text x="64" y="250" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">Assert</text><text x="64" y="273" font-size="15" text-anchor="start" fill="#e6edf3" font-family="ui-monospace,Menlo,monospace">assert got == 4</text><text x="64" y="295" font-size="15" text-anchor="start" fill="#b9c5d2">the 4 came from paper, before running</text></svg>
```

In a short test all three fit on one line: `assert machines(23, 6) == 4`. They are still there. The numbers are the preparation, the call is the action and `== 4` is the check. When a test becomes confusing, pull the three apart again.

**In a sentence:** a test is a question put to the code by someone who already knows the answer.

## A laundry, a division and five kilos of blankets
This lesson's story takes place at Varal Comum, an invented community laundry with eight 6-kilo machines. The people who work there are invented too.

**Moema** has been a junior for three weeks. She wrote the function that says how many machines to book for an order. **Anselmo** has been there longer and reviews her code. **Glória** runs the floor on Saturdays: she is the one who carries the basket to the machine.

On Friday afternoon Moema reused the bus fare sum you saw in this lesson: 23 divided by 6, without the fraction, is 3. She also wrote a test. At 4.40pm she sent the team a message: "done and tested".

On Saturday a shelter brought in 23 kilos of blankets.

```svg alt="Above, three machines holding 6 kilos each and a 5-kilo basket left outside. Below, four machines, the last with 5 kilos" legenda="Integer division throws the remainder away. On the bus that is right; at the laundry, the remainder is somebody's washing."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><rect x="8" y="10" width="384" height="148" rx="10" fill="#151d27" stroke="#fb8b8b" stroke-width="1.5"/><text x="22" y="36" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">The program's sum</text><text x="378" y="36" font-size="15" text-anchor="end" fill="#e6edf3" font-family="ui-monospace,Menlo,monospace">23 // 6 = 3</text><rect x="22" y="52" width="62" height="66" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><circle cx="53" cy="86" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path class="move" d="M37 94q8 -9 16 0t16 0" fill="none" stroke="#6aaeff" stroke-width="3"><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="2s" begin="-0.0s" repeatCount="indefinite"/></path><text x="53" y="83" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6 kg</text><rect x="94" y="52" width="62" height="66" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><circle cx="125" cy="86" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path class="move" d="M109 94q8 -9 16 0t16 0" fill="none" stroke="#6aaeff" stroke-width="3"><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="2s" begin="-0.4s" repeatCount="indefinite"/></path><text x="125" y="83" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6 kg</text><rect x="166" y="52" width="62" height="66" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><circle cx="197" cy="86" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path class="move" d="M181 94q8 -9 16 0t16 0" fill="none" stroke="#6aaeff" stroke-width="3"><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="2s" begin="-0.8s" repeatCount="indefinite"/></path><text x="197" y="83" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6 kg</text><path d="M296 72H376L368 118H304z" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="336" y="101" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">5 kg</text><text x="22" y="144" font-size="15" text-anchor="start" fill="#b9c5d2">18 kg washed, 5 kg with no machine</text><rect x="8" y="170" width="384" height="148" rx="10" fill="#151d27" stroke="#34d399" stroke-width="1.5"/><text x="22" y="196" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">The laundry's rule</text><text x="378" y="196" font-size="15" text-anchor="end" fill="#e6edf3" font-family="ui-monospace,Menlo,monospace">4 machines</text><rect x="22" y="212" width="62" height="66" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><circle cx="53" cy="246" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path class="move" d="M37 254q8 -9 16 0t16 0" fill="none" stroke="#6aaeff" stroke-width="3"><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="2s" begin="-0.0s" repeatCount="indefinite"/></path><text x="53" y="243" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6 kg</text><rect x="94" y="212" width="62" height="66" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><circle cx="125" cy="246" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path class="move" d="M109 254q8 -9 16 0t16 0" fill="none" stroke="#6aaeff" stroke-width="3"><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="2s" begin="-0.4s" repeatCount="indefinite"/></path><text x="125" y="243" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6 kg</text><rect x="166" y="212" width="62" height="66" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><circle cx="197" cy="246" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path class="move" d="M181 254q8 -9 16 0t16 0" fill="none" stroke="#6aaeff" stroke-width="3"><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="2s" begin="-0.8s" repeatCount="indefinite"/></path><text x="197" y="243" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6 kg</text><rect x="238" y="212" width="62" height="66" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><circle cx="269" cy="246" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path class="move" d="M253 254q8 -9 16 0t16 0" fill="none" stroke="#6aaeff" stroke-width="3"><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="2s" begin="-1.2000000000000002s" repeatCount="indefinite"/></path><text x="269" y="243" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">5 kg</text><text x="22" y="304" font-size="15" text-anchor="start" fill="#b9c5d2">the last one runs 1 kg below full</text></svg>
```

The sum is the same as on the bus. The rule is different. On the bus, the money left over stays on the card and nobody loses. At the laundry, what is left over is washing, and washing needs a machine. The right thing was to round up.

Hold on to one question for the next parts: if there was a test, why did it not warn anyone?

# imagine
## The smoke alarm is right about the button and hides the rest
The lesson's image gets the main point right: silence is only worth something once you have heard the alarm go off. It misleads in two ways.

The button on the alarm tests the siren, and not the sensor. A device can beep when you press it and still be blind to smoke. The same happens with a code test if you produce the failure any old way. Writing `assert False` makes a noise, and only proves that the siren works. A good rehearsal lights a little smoke: put into the function a fault like the ones that really happen.

And the alarm protects the whole house. A test looks after one room, the one for the input you chose. The other rooms are for [aula:casos].

# preveja
## People who program think they test more than they do
Before judging Moema, look at what happens to a great many people. Moritz Beller and colleagues followed 2,443 people who program. An add-on installed in the editor recorded, with permission, when they read, wrote and ran code and tests [@beller2019].

Only 43% of the projects showed any testing activity in the editor [@beller2019, p. 269]. People estimated that they spent half their time on tests. They spent about a quarter. Most working sessions ended without a single test being run [@beller2019].

The study has limits, and the authors state them. It only sees the editor: someone who runs tests elsewhere looks like someone who does not test. And 69% of the group had less than three years' experience [@beller2019, p. 269]. Even so, the gap between what people believe and what they do is wide.

"Tested" is a word the mouth says sincerely before the hand has done it. Moema did not lie on Friday. She had written the test and, in her mind, writing it and running it were the same thing.

## "No error" looks like "it worked"
The second wrong prediction is about silence. A true `assert` shows nothing. A test nobody called also shows nothing. On the screen the two are identical.

```python rodar
def machines(weight, capacity):
    return weight // capacity


def test_machines():
    assert machines(23, 6) == 4


print("end of file, no errors")
```

Read the program again, line by line. The function is wrong and the test is right. The file ends well because nobody called `test_machines()`. That is what Moema saw on Friday: the file ran to the end, with no error.

Later on you will use pytest, which finds and calls the tests for you. The mistake changes shape and does not go away: a file whose name breaks the pattern is also left unvisited. So one habit is worth having with any tool: **count how many tests ran**.

## What is still not known about teaching this
Teaching tests from the start sounds sensible. Lilian Scatalon studied the idea for her doctorate at the University of São Paulo. The abstract says that testing may lead learners to think more critically about their own programs. It also says that students can be reluctant, and that studies describe poorly what they varied, which makes the results hard to compare [@scatalon2019].

The reluctance has a reason. At first, a test feels like double the work to confirm what you have already seen on the screen. The gain comes later, the first time somebody changes the code and the test speaks up.

# rodar
## Moema's weekend, from the false green to the real one

```svg alt="Timeline from Friday to Monday: the done and tested message, the 23 kilos, the 5 left over, Anselmo's question, the red and the green" legenda="The fault was in place on Friday. The first red only came on Monday, because only then did anyone run the test."
<svg viewBox="0 0 400 440" font-family="system-ui"><rect width="400" height="440" fill="#0f1419"/><path d="M104 34V406" stroke="#64748b" stroke-width="2"/><text x="90" y="39" font-size="15" text-anchor="end" fill="#b9c5d2">Fri 4.40pm</text><circle cx="104" cy="34" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><g transform="translate(120 22) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="152" y="32" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">“Done and tested”</text><text x="152" y="52" font-size="15" text-anchor="start" fill="#b9c5d2">Moema's message</text><text x="90" y="101" font-size="15" text-anchor="end" fill="#b9c5d2">Sat 9am</text><circle cx="104" cy="96" r="7" fill="#facc15" stroke="#0f1419" stroke-width="2"/><g transform="translate(120 84) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><text x="152" y="94" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">23 kg arrive</text><text x="152" y="114" font-size="15" text-anchor="start" fill="#b9c5d2">three machines booked</text><text x="90" y="163" font-size="15" text-anchor="end" fill="#b9c5d2">Sat 9.50am</text><circle cx="104" cy="158" r="7" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><g transform="translate(120 146) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="152" y="156" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">5 kg left over</text><text x="152" y="176" font-size="15" text-anchor="start" fill="#b9c5d2">the other five are taken</text><text x="90" y="225" font-size="15" text-anchor="end" fill="#b9c5d2">Mon 8am</text><circle cx="104" cy="220" r="7" fill="#b9c5d2" stroke="#0f1419" stroke-width="2"/><g transform="translate(120 208) scale(1)" fill="none" stroke="#b9c5d2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="152" y="218" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">The 5 kg get washed</text><text x="152" y="238" font-size="15" text-anchor="start" fill="#b9c5d2">almost two days later</text><text x="90" y="287" font-size="15" text-anchor="end" fill="#b9c5d2">Mon 9.15am</text><circle cx="104" cy="282" r="7" fill="#c084fc" stroke="#0f1419" stroke-width="2"/><g transform="translate(120 270) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /></g><text x="152" y="280" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">“Did you see it fail?”</text><text x="152" y="300" font-size="15" text-anchor="start" fill="#b9c5d2">Anselmo's question</text><text x="90" y="349" font-size="15" text-anchor="end" fill="#b9c5d2">Mon 9.25am</text><circle cx="104" cy="344" r="7" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><g transform="translate(120 332) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="152" y="342" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Red</text><text x="152" y="362" font-size="15" text-anchor="start" fill="#b9c5d2">the test runs for the first time</text><text x="90" y="411" font-size="15" text-anchor="end" fill="#b9c5d2">Mon 9.40am</text><circle cx="104" cy="406" r="7" fill="#34d399" stroke="#0f1419" stroke-width="2"/><g transform="translate(120 394) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="152" y="404" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Green, with a cause</text><text x="152" y="424" font-size="15" text-anchor="start" fill="#b9c5d2">the sum rounds up</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="8.4s" begin="-0s" repeatCount="indefinite" path="M104 34L104 406"/></circle></svg>
```

At 9.50 on Saturday morning Glória had 5 kilos of blankets in her hands. Three machines were running the shelter's order. The other five were already booked. She wrote the shelter's name on a piece of paper, apologised and put the basket away. The blankets were washed on Monday, at 8am. Two families waited.

At 9.15 on Monday Anselmo read the code and wrote in the team channel, in front of everyone: "Moema, have you ever seen this test fail?".

She read it as an accusation. She typed "I saw it was passing" and deleted it before sending. The true answer was different: she had never seen anything at all. She opened the file and added the missing line.

```python rodar falha
def machines(weight, capacity):
    return weight // capacity


def test_machines():
    assert machines(23, 6) == 4


test_machines()
print("the test passed")
```

Red, three days after it was written. The test had been right since Friday. It had never been invited to speak.

## The fix fits on one line, and so does its proof
To round up using whole numbers only, add the capacity minus one before dividing.

```python rodar
def machines(weight, capacity):
    return (weight + capacity - 1) // capacity


def test_machines():
    assert machines(23, 6) == 4
    assert machines(24, 6) == 4
    assert machines(25, 6) == 5


test_machines()
print("23 kg need", machines(23, 6), "machines")
```

Why does adding 5 work? Think of packs of 6. If the weight already fills whole packs, adding 5 is not enough to complete another. If at least 1 kilo is left over, adding 5 completes one more. The working below says the same thing in letters.

::: teorema Rounding up with integer division
For integers $p \ge 0$ and $c \ge 1$, the number $\lfloor (p + c - 1)/c \rfloor$ is the smallest number of machines of capacity $c$ that holds the weight $p$.
:::

::: demonstracao
Write $p = qc + r$, with $0 \le r < c$. If $r = 0$, then $p + c - 1 = qc + (c - 1)$, and integer division gives $q$: the full packs. If $r \ge 1$, then $p + c - 1 = (q+1)c + (r - 1)$, with $0 \le r - 1 < c$, and the division gives $q + 1$: the full ones plus a machine for the remainder. In both cases, one machine fewer would leave washing out.
:::

The sign $\lfloor\ \rfloor$ means "keep the whole part", the same as `//` does with positive numbers.

## How much a green should change your mind
You can measure what a test tells you. Suppose that, in an invented team, 20 out of every 100 changes arrive with a fault. A test catches a share of them. Call that share $d$. You see a green. What is the chance that a fault is still there?

$$ P(\text{fault} \mid \text{green}) = \frac{0.2\,(1 - d)}{0.2\,(1 - d) + 0.8} $$

On top are the faulty changes that slipped through. Underneath, every change that came out green: those that slipped through and the 80 that were fine. The sum assumes that the test never fails good code.

```python rodar
def still_faulty(catches):
    escaped = 0.20 * (1 - catches)
    return escaped / (escaped + 0.80)


for catches in [0, 0.5, 0.9]:
    print(f"catches {catches:.0%}: after the green,", f"{still_faulty(catches):.1%} faulty")
```

The first line is Moema's test. It catches nothing, so its green leaves the same 20% as before. A test that catches half brings the doubt down to 11.1%. None of them reaches zero.

**In a sentence:** the value of a green is measured by the chance the test had of turning red.

# linhas
## assert is an if that knows how to stop the program
The Python reference describes `assert` as a shortcut. The line `assert x == 4` does the same as asking whether the comparison is false and, if so, raising an `AssertionError` [@pyassert]. You already know both pieces: `if` and `raise`.

That explains three things that confuse people at first:

- **Why it shows nothing when it passes.** A false `if` shows nothing either.
- **Why the second `assert` sometimes does not run.** The error stops the function at the first one that fails. Whatever comes after is left without an answer, good or bad.
- **Why it is no use for turning away customer data.** There is a way of running Python, with the `-O` option, in which every `assert` is ignored [@pyassert]. To refuse a negative weight, use `raise`, as in [aula:raise].

## Make the failure say what came back
The raw message shows the line, and not the value. Moema saw `assert machines(23, 6) == 4` and had to redo the sum to find out that 3 had come back. `assert` accepts a message after the comma.

```python rodar falha
def machines(weight, capacity):
    return weight // capacity


got = machines(23, 6)
assert got == 4, f"23 kg: got {got}, expected 4"
```

pytest does this for you: it rewrites the `assert` before running it, so that it can show the values on each side [@pytestassert]. Until then, a message written by hand saves a round trip. Watch the brackets: `assert (got == 4, "message")` makes a pair of values, and a pair with something in it counts as true. Current Python warns you when it sees this. Read the warning.

## Where the 4 comes from
This is the most important line in the test, and the only one the computer cannot write for you.

Researchers call the source of the right answer an **oracle**. A survey of the field reminds us that, when no automatic method will do, the final source is a person again, with what they know of the expectations and the subject [@barr2015]. At Varal Comum, the oracle is not Moema. It is Glória, who knows that a blanket does not get left out.

There are good places to take the expected value from:

1. the written rule, with the sum done on paper;
2. the people who use it: "Glória, how many machines for 23 kilos?";
3. an old case somebody has already checked.

And there is one bad place: the screen of the program itself. Mauricio Aniche and colleagues watched 13 people testing while thinking aloud. They often wrote a test knowing it would fail, looked at the value that came out and then adjusted the expectation [@aniche2021, p. 13]. That has a name, a characterisation test, and it is useful for **finding out** what unfamiliar code does. The danger is using the same gesture to **check** code you have only now written. Then the program is marking its own exam.

## Four combinations, and one of them sleeps
The code may be right or wrong. So may the expected value, because a person wrote it.

```svg alt="Table of four cases: code right or wrong against expected value right or wrong. When both are wrong in the same way, the test is green" legenda="The column is the code; the row is the value you wrote. The bottom right corner is the dangerous one: two equal mistakes give green."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><text x="246" y="24" font-size="15" text-anchor="middle" fill="#b9c5d2">the code</text><text x="160" y="48" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">right</text><text x="320" y="48" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">wrong</text><rect x="82" y="60" width="150" height="108" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(143 68) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="157" y="115" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">green</text><text x="157" y="137" font-size="15" text-anchor="middle" fill="#e6edf3">this is what</text><text x="157" y="157" font-size="15" text-anchor="middle" fill="#e6edf3">we want</text><rect x="240" y="60" width="150" height="108" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(301 68) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="315" y="115" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">red</text><text x="315" y="137" font-size="15" text-anchor="middle" fill="#e6edf3">the test found</text><text x="315" y="157" font-size="15" text-anchor="middle" fill="#e6edf3">the fault</text><rect x="82" y="178" width="150" height="108" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(143 186) scale(1.17)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="157" y="233" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">red</text><text x="157" y="255" font-size="15" text-anchor="middle" fill="#e6edf3">false alarm: fix</text><text x="157" y="275" font-size="15" text-anchor="middle" fill="#e6edf3">the expected value</text><rect x="240" y="178" width="150" height="108" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(301 186) scale(1.17)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="315" y="233" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">may be green</text><text x="315" y="255" font-size="15" text-anchor="middle" fill="#e6edf3">same mistake twice</text><text x="315" y="275" font-size="15" text-anchor="middle" fill="#e6edf3">passes in silence</text><text x="8" y="106" font-size="15" text-anchor="start" fill="#b9c5d2">expected</text><text x="8" y="126" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">right</text><text x="8" y="224" font-size="15" text-anchor="start" fill="#b9c5d2">expected</text><text x="8" y="244" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">wrong</text><rect class="move" x="240" y="178" width="150" height="108" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" keyTimes="0;0.25;0.5;1" values="0;1;0;0"/></rect></svg>
```

A red has two possible causes, and a beginner's first reaction is usually to fix the code. Before that, work out the expected value again by hand. It takes a minute and separates the two cases.

The bottom right corner is the one that costs you sleep. Had Moema written `== 3`, using the bus idea on both sides, the test would have run, turned green and stood guard over the fault. Against that corner, running it more often does not help. A second person helps, or a rule written by another hand.

## What grew in Moema was the sentence
The function changed by one line. The change that matters for her career is in the message she started to write.

| Friday | Monday |
|---|---|
| "Done and tested." | "Done. The 23 kg test failed with the old sum (it gave 3) and passes with the new one (it gives 4)." |

The first sentence asks for trust. The second hands over the evidence, and anyone can repeat it. The reader does not need to know whether Moema is careful. This is a step in **autonomy**: as an intern, somebody checks for you; here, you deliver the check along with the work. The lesson [aula:chegarjunior] tells that story in full.

**In a sentence:** before you write "tested", write what was failing and what now passes.

# quebre
## Four tests that do not know how to fail
The test nobody called is the most common. There are three others, and all of them have fooled experienced people.

```svg alt="Four cards with tests that pass without checking: never called, compared with itself, failure swallowed and missing assert" legenda="All four stay silent with the right function and with the wrong one too. A test that can only be silent tells you nothing."
<svg viewBox="0 0 400 366" font-family="system-ui"><rect width="400" height="366" fill="#0f1419"/><rect x="8" y="8" width="384" height="80" rx="10" fill="#151d27" stroke="#fb8b8b" stroke-width="1.5"/><g transform="translate(20 33.0) scale(1.25)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="64" y="34" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Nobody called it</text><text x="64" y="55" font-size="15" text-anchor="start" fill="#e6edf3" font-family="ui-monospace,Menlo,monospace">def test_machines(): ...</text><text x="64" y="75" font-size="15" text-anchor="start" fill="#b9c5d2">it is in the file and never runs</text><rect class="move" x="8" y="8" width="384" height="80" rx="10" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.125;0.25;1" values="0;1;0;0"/></rect><rect x="8" y="98" width="384" height="80" rx="10" fill="#151d27" stroke="#facc15" stroke-width="1.5"/><g transform="translate(20 123.0) scale(1.25)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="64" y="124" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Compared with itself</text><text x="64" y="145" font-size="15" text-anchor="start" fill="#e6edf3" font-family="ui-monospace,Menlo,monospace">assert f(23, 6) == f(23, 6)</text><text x="64" y="165" font-size="15" text-anchor="start" fill="#b9c5d2">holds for any function</text><rect class="move" x="8" y="98" width="384" height="80" rx="10" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.25;0.375;0.5;1" values="0;0;1;0;0"/></rect><rect x="8" y="188" width="384" height="80" rx="10" fill="#151d27" stroke="#c084fc" stroke-width="1.5"/><g transform="translate(20 213.0) scale(1.25)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 12a3 3 0 1 0 6 0a3 3 0 1 0 -6 0" /><path d="M4 6a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2l0 -12" /></g><text x="64" y="214" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">Swallows the failure</text><text x="64" y="235" font-size="15" text-anchor="start" fill="#e6edf3" font-family="ui-monospace,Menlo,monospace">except AssertionError: pass</text><text x="64" y="255" font-size="15" text-anchor="start" fill="#b9c5d2">the alarm rings on a cut wire</text><rect class="move" x="8" y="188" width="384" height="80" rx="10" fill="none" stroke="#c084fc" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.5;0.625;0.75;1" values="0;0;1;0;0"/></rect><rect x="8" y="278" width="384" height="80" rx="10" fill="#151d27" stroke="#f472b6" stroke-width="1.5"/><g transform="translate(20 303.0) scale(1.25)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="64" y="304" font-size="16" text-anchor="start" fill="#f472b6" font-weight="700">Forgot the assert</text><text x="64" y="325" font-size="15" text-anchor="start" fill="#e6edf3" font-family="ui-monospace,Menlo,monospace">f(23, 6) == 4</text><text x="64" y="345" font-size="15" text-anchor="start" fill="#b9c5d2">compares and bins the answer</text><rect class="move" x="8" y="278" width="384" height="80" rx="10" fill="none" stroke="#f472b6" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.75;0.875;1" values="0;0;1;0"/></rect></svg>
```

How do you find out whether a test is one of them? Do what you do with the alarm: a little smoke. Run the test against the right function and against a version **damaged on purpose**.

```python rodar
def right(p, c):
    return (p + c - 1) // c


def damaged(p, c):
    return p // c


def checks_the_rule(f):
    assert f(23, 6) == 4


def mirror(f):
    assert f(23, 6) == f(23, 6)


def swallows(f):
    try:
        assert f(23, 6) == 4
    except AssertionError:
        pass


def no_assert(f):
    f(23, 6) == 4


def outcome(test, f):
    try:
        test(f)
        return "green"
    except AssertionError:
        return "red"


for t in [checks_the_rule, mirror, swallows, no_assert]:
    print(f"{t.__name__:16} right: {outcome(t, right)}", f"| damaged: {outcome(t, damaged)}")
```

Only the first line changes colour. The other three are ornaments. No counting tool would notice: there are four tests, all green.

## Sabotage on purpose became a method
Damaging the code to see whether the tests complain has a name: **mutation testing**. Each damaged version is a **mutant**. If some test turns red, the mutant has died. If they all stay green, it has survived, and you have found a question nobody asked.

Google does this with programs, during code review. A study of almost 15 million mutants concluded that people exposed to them went on to write more tests. Looking at real and serious faults from the past, the authors saw that mutants tended to go hand in hand with them [@petrovic2021]. These are people from the company itself assessing the house tool, and that is worth remembering.

The same study says where the technique stops. It helps you to know whether the algorithm was written correctly. It does not help you to know whether it was the **right** algorithm [@petrovic2021, p. 9 of the file]. If Moema believed that the rule was to round down, every mutant would die, and the blankets would be left out all the same.

You do not need a tool to begin. Swap a sign, run it, see the red, **undo it**. Do it in a copy, or with your work already saved in Git. Forgotten sabotage becomes a real fault.

## Green is not proof, and sometimes it can be
In 1972, on receiving the biggest prize in computing, Edsger Dijkstra said that testing shows that faults are present and never that they are absent [@dijkstra1972]. Three years later John Goodenough and Susan Gerhart answered with a theorem: well-chosen tests **can** prove the absence of errors. The hard part is showing that they were well chosen [@goodenough1975].

Both are right, under different conditions. First, Dijkstra's.

::: teorema Every finite set of tests has an impostor
Let $f$ be the right function, with infinitely many possible inputs, and $T$ a finite set of tested inputs. There is a wrong function $g$ that passes every test in $T$.
:::

::: demonstracao
Since $T$ is finite and the inputs are infinite, there is an input $x_0$ outside $T$. Define $g(x) = f(x)$ for every $x \ne x_0$ and $g(x_0) = f(x_0) + 1$. On the inputs in $T$, $g$ and $f$ are equal, so $g$ passes. At $x_0$ it is wrong.
:::

Now Goodenough and Gerhart's side. If the possible inputs are few, you can test them all, and then green is proof. A function that takes two `bool` values has four inputs. Between infinity and four lives almost every program, and that is where you choose with care. The program below shows six guesses at the sum and which of them each case knocks out.

```python rodar
guesses = {
    "p // c": lambda p, c: p // c,
    "round(p / c)": lambda p, c: round(p / c),
    "p // c + 1": lambda p, c: p // c + 1,
    "always 4": lambda p, c: 4,
    "p - 19": lambda p, c: p - 19,
    "(p + c - 1) // c": lambda p, c: (p + c - 1) // c,
}
alive = list(guesses)
for p, c, expected in [(23, 6, 4), (24, 6, 4), (22, 6, 4), (19, 6, 4), (25, 6, 5)]:
    alive = [n for n in alive if guesses[n](p, c) == expected]
    print(f"{p} kg -> {expected}: left", alive)
```

The first test, alone, leaves five sums standing. Four of them are wrong. The following cases knock them out, until one is left. Notice that the 22-kilo case knocked out nobody who was still alive: it brought no news. Choosing cases that bring news is the subject of [aula:casos].

(The word `lambda` makes a short function with no name. It appears here only so that the list fits on the screen.)

## Anselmo's question could have been asked another way
Go back to the team channel, at 9.15 on Monday. Both of them are right about something.

Anselmo asks everyone that question, himself included. Years earlier he approved a test that never ran, and he knows how common the mistake is. What he did not see was the setting: in front of the team, on the day the shelter complained, the question sounds like "you didn't test".

Moema feels exposed, and she was. She also realises that Glória spent Saturday apologising for a sum that was not hers.

What should she do about Friday's message? There are two reasonable answers.

**Fix it and move on.** The code is right, nobody asked about the word "tested", and the team has other things to do. The price: Glória goes on thinking it was bad luck, and the next time she reads "tested" she will believe it in the same way.

**Say that the test had not run.** The price: three weeks in, and her first long message in the channel is a mistake. Somebody may remember it.

Moema chose the second, and wrote it in two parts. In the channel: "The test existed and was never called. When I ran it, it failed. I've fixed the sum, and the test list now shows how many ran." To Glória, in person: "The 5 kilos were a mistake in my sum. What did you have to tell the shelter?".

Glória told her, and asked for something nobody had thought of: could the screen show the spare room in the last machine? With that, she can offer the space to another order. That conversation was worth more than the fix. And Anselmo sent a separate message: "Next time I'll ask you in private."

The path she chose had a cost. At the weekly meeting somebody made a joke about "tested", and Moema did not find it funny. Her honesty did not spare her that.

## The assistant follows what the code does
Ask an AI assistant to "write a test for this function" and paste in the faulty version. There is a concrete risk: it reads `weight // capacity`, works out 3 and writes `== 3`.

One study measured this behaviour. Michael Konstantinou and colleagues gave language models correct test assertions and asked whether they were right. When the code alongside was also right, one of the newer models was correct 92.45% of the time, with the best set of instructions. When the code had a planted fault, the same correct assertion was accepted 65.39% of the time [@konstantinou2024, table 7]. The wrong code pulled the machine's opinion.

These are tests in Java, artificial faults and models that change quickly. The number will age. Its cause will last longer: anyone who sees only the code can answer only for the code. The laundry's rule was not in there.

```svg alt="Two columns. You write the rule and see the red; the assistant writes the function; you see the green and sabotage it to check" legenda="The machine gets one box. The other four are the ones that teach you, and the ones that let you sign the result."
<svg viewBox="0 0 400 413" font-family="system-ui"><rect width="400" height="413" fill="#0f1419"/><text x="100" y="26" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">you</text><text x="300" y="26" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">the assistant</text><path d="M200 12V404" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 5"/><rect x="8" y="42" width="184" height="60" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(16 60) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="48" y="67" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">The rule</text><text x="48" y="89" font-size="15" text-anchor="start" fill="#e6edf3">and the 4, on paper</text><rect class="move" x="8" y="42" width="184" height="60" rx="9" fill="none" stroke="#6aaeff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.1;0.2;1" values="0;1;0;0"/></rect><path d="M100 102L100 107" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M100 116L94 105L106 105z" fill="#b9c5d2"/><rect x="8" y="117" width="184" height="60" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(16 135) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="48" y="142" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">The red</text><text x="48" y="164" font-size="15" text-anchor="start" fill="#e6edf3">with your own eyes</text><rect class="move" x="8" y="117" width="184" height="60" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.2;0.3;0.4;1" values="0;0;1;0;0"/></rect><path d="M100 177L100 184L300 184L300 183" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M300 192L294 181L306 181z" fill="#b9c5d2"/><rect x="208" y="192" width="184" height="60" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(216 210) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 8l-4 4l4 4" /><path d="M17 8l4 4l-4 4" /><path d="M14 4l-4 16" /></g><text x="248" y="217" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">The function</text><text x="248" y="239" font-size="15" text-anchor="start" fill="#e6edf3">test left alone</text><rect class="move" x="208" y="192" width="184" height="60" rx="9" fill="none" stroke="#c084fc" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.4;0.5;0.6;1" values="0;0;1;0;0"/></rect><path d="M300 252L300 259L100 259L100 258" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M100 267L94 256L106 256z" fill="#b9c5d2"/><rect x="8" y="267" width="184" height="60" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(16 285) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="48" y="292" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">The green</text><text x="48" y="314" font-size="15" text-anchor="start" fill="#e6edf3">on your machine</text><rect class="move" x="8" y="267" width="184" height="60" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.6;0.7;0.8;1" values="0;0;1;0;0"/></rect><path d="M100 327L100 332" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M100 341L94 330L106 330z" fill="#b9c5d2"/><rect x="8" y="342" width="184" height="60" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(16 360) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /></g><text x="48" y="367" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">The sabotage</text><text x="48" y="389" font-size="15" text-anchor="start" fill="#e6edf3">does it fail again?</text><rect class="move" x="8" y="342" width="184" height="60" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.8;0.9;1" values="0;0;1;0"/></rect></svg>
```

While you are learning to test, one way of dividing the work protects the learning. This is the author's practice:

- **You write the rule and the expected value**, on paper, with an example.
- **You see the red** before asking for anything.
- **The assistant writes the function**, with the instruction not to touch the test.
- **You run it, sabotage it and undo it.** If the sabotage turns nothing red, the test goes back to the bench.

A good request: "This is the rule: all the washing needs a machine, and each one takes 6 kg. This is the test, which is failing with 'got 3, expected 4'. Propose the change to the function. Do not alter the test. If you think the test is wrong, say why and stop."

What not to hand over yet: the choice of the expected value. It is the part that teaches you the rule of the business, and the part you will need to defend alone when Glória asks. There is more on this in [aula:iacodigo].

**We did not find in this search** a study comparing beginners who write the expected value by hand with beginners who ask the machine for it. The advice above is experience, and not a finding.

# agora
## Exercises
::: exercicio 1. Green, red or mute?
Without running anything, say what each line does when `machines(23, 6)` returns 3: (a) `assert machines(23, 6) == 4`; (b) `machines(23, 6) == 4`; (c) `assert machines(23, 6)`; (d) `assert machines(23, 6) == machines(23, 6)`.
:::

::: solucao
(a) Red. (b) Mute: it compares, gets `False` and throws it away. (c) Green, for a bad reason: `assert` only wants to know whether the value counts as true, and 3 does. It would turn red only if 0 came back. (d) Green for any function that always returns the same thing.
:::

::: exercicio 2. Find the cause of the red
A test says `assert machines(30, 6) == 6`, and the function `(weight + capacity - 1) // capacity` returns 5. Who is wrong? What do you do first?
:::

::: solucao
First, the sum on paper: 30 kilos in 6-kilo machines make 5 full ones, with nothing left over. The expected value is wrong. This is the false alarm corner. Change the test to 5 and write in the message why it changed, because swapping an expected value without an explanation looks, from the outside, the same as hiding a fault.
:::

::: exercicio 3. Fix it without the adding trick
Write `machines` with `//` and `%`, without adding `capacity - 1`. Then say which case separates your version from `weight // capacity + 1`.
:::

::: solucao
```python rodar
def machines(weight, capacity):
    full = weight // capacity
    if weight % capacity > 0:
        return full + 1
    return full


assert machines(23, 6) == 4
assert machines(24, 6) == 4
assert machines(0, 6) == 0
print("three cases checked")
```
The case that separates them is any weight that fills whole machines, such as 24: `24 // 6 + 1` gives 5, and one machine would run empty. The 0 case separates them too.
:::

::: exercicio 4. Monday's message
You have found that one of your tests, announced as done last week, never ran. When you ran it, it passed: the code was right. Do you tell anyone? Write the message in up to 60 words.
:::

::: solucao
One version: "The test for the change calculation, which I announced on Thursday, was not being called. I've run it now and it passes: the code was right by my good luck, and not because I'd proved it. I've added the call and now check the number of tests at the end. If you copied my example file, you may have the same problem."

Give one point for each item, from 0 to 5: it says what did not happen, without padding; it says what state the code is in now; it neither praises nor punishes the writer; it says what changed in the process; it warns whoever may have inherited the mistake. Someone who chooses not to tell may have a reason, sparing the team the noise, and loses the last point, which is the most useful one.
:::

::: exercicio 5. What the second green is worth
Use the sum from the part "Watch it run". A team has 20% faulty changes and a test that catches 50%. (a) They run the same test twice and it is green both times. What is the chance of a fault? (b) They have two different tests, each catches 50%, and what one catches does not depend on what the other catches. Both are green. And now? (c) Which assumption in (b) is usually false?
:::

::: solucao
(a) Still 11.1%. Running the same test on the same code gives the same answer and brings no news. (b) The share that escapes both is $0.5 \times 0.5 = 0.25$ of the faults. The sum becomes $0.2 \times 0.25 / (0.2 \times 0.25 + 0.8) = 0.05/0.85 \approx 5.9\%$. (c) Independence. Two tests written by the same person, with the same idea of the rule, tend to let the same faults through. If they were identical, we would be back at (a). That is why one example brought by Glória is worth more than Moema's fifth example.
:::

::: exercicio 6. A set that proves
A machine starts only if the door is closed **and** there is credit. The function `starts(door_closed, credit_ok)` takes two `bool` values. How many tests prove that it is right for every input? Why does the impostor theorem not apply? What may still be wrong?
:::

::: solucao
Four tests, one for each combination. The theorem needs infinitely many inputs, and here there are four: no $x_0$ is left outside the set. Even so, three things can go wrong. The rule may be a different one (what if the soap has run out?). The expected value for some case may be wrong. And somebody may call the function with a value that is not a `bool`. The proof holds for the question that was asked.
:::

## Your week, in minutes
- **Monday, 10 minutes.** Choose a function of yours that already has a test. Damage one line, run it, see whether it turns red, undo it.
- **Tuesday, 5 minutes.** Count how many tests your file has and how many ran.
- **Wednesday, 15 minutes.** Ask someone who uses the program for an example with its answer. Turn it into a test.
- **Thursday, 10 minutes.** Rewrite a message of yours that said "tested", with what was failing and what now passes.
- **Friday, 5 minutes.** Note one red from the week and how long passed between the fault being born and showing up.

# lembrar
## How far we read
Of the eleven works in this lesson, three were read in the abstract only: the survey on oracles, Goodenough and Gerhart's theorem and Lilian Scatalon's thesis. The study on language models is an arXiv version, which may still change. The probability sums use numbers invented for the lesson. The link between these studies and a junior's first weeks is ours.

## One step up
A **mid-level** developer would read Moema's week and ask a question about routine: where can we see, without opening the code, how many tests ran? Their answer would be to put that number in the place where the team already looks. From then on, nobody has to remember to ask.

The person who **runs** Varal Comum would look at Friday. Someone had agreed that every task would close on Friday with the word "done". Ask for the word and you get the word. Had the request been "show me what was failing and what now passes", the mistake would have surfaced at 4.40pm, in time for Saturday. That request costs no money. It costs accepting that some Fridays end with "not yet".

## What is still open
::: aberto Where to get the right answer without a person
There is no general way out of the oracle problem [@barr2015]. Language models looked like one, and this lesson's study shows that they lean towards what the code already does [@konstantinou2024]. **How to investigate it:** give the model the rule written by the people who use the program, and not the code, and measure again. **Threat:** rules written by researchers are clearer than the ones from a busy Saturday.
:::

::: aberto Does seeing the red change what people learn?
Almost every piece of advice on testing says to see the failure first. We did not find in this search an experiment that isolates that gesture with beginners. **Question:** do people who are asked to sabotage their own code find more mute tests a month later? **Method:** two classes, the same task, a draw to decide who gets the instruction to sabotage. **Data:** mute tests left in the final file. **Threat:** those who get the instruction also get more practice time.
:::

## For Monday morning
- Write the expected value on paper before you run anything.
- See the red with your own eyes, once, with a plausible fault.
- Suspect both sides of a red: the code and the expected value.
- Swap "tested" for "it failed with this, it passes with that".
- Ask the people who use it what the remainder means. On the bus, it is change. At the laundry, it is a blanket.
