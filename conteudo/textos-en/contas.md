# ideia
## The order of calculations is an agreement, and people have argued over it
You saw that `6 + 8 / 2` gives 10 because division comes before addition. Who decided that?

People did. The order is not in the numbers. It is a convention for writing fewer brackets and still having everyone read the same calculation. Part of it is old: multiplication before addition was already there when algebra began to be written with signs. Another part is recent. In 1892 an arithmetic book advised against mixing × and ÷ in the same expression. In 1907 another one told readers to do all the multiplications first. Around 1928 a historian of mathematics was still noting that there was no agreement on which of the two signs came first [@naddor2020, p. 5 and 6].

Notice what this changes for you. Getting the order wrong means not knowing a convention, like not knowing which side of the road cars drive on in another country. You learn it. And a convention only works when both sides know about it. That will matter in a school kitchen, further down.

::: definicao Precedence and associativity
**Precedence** says which sign is dealt with first when the signs are different. **Associativity** says which way you go when the signs have the same precedence. In Python, signs with the same precedence are read from left to right. The power `**` is the exception: it goes from right to left [@pyexpr, section 6.17].
:::

## The four floors you will use
| Floor | Signs | Among equals |
|---|---|---|
| 1 | `( )` | from the inside out |
| 2 | `**` (power) | from right to left |
| 3 | `*` `/` `//` `%` | from left to right |
| 4 | `+` `-` | from left to right |

Floor 3 catches many people. `*` does not come before `/`. The four signs are equally strong, and the one furthest to the left wins.

```python rodar
print(12 / 2 * 3)
print(100 - 20 - 5)
print(2**3**2)
```

On the first line, 12 divided by 2 is 6, and 6 times 3 is 18. The second gives 75, not 85. On the third, the power on the right goes first: 3 squared is 9, and 2 to the power of 9 is 512.

## One division, three questions
`/`, `//` and `%` are not three divisions. They are three questions about the same division.

- `40 / 12`: how much is it, with decimals? 3.33...
- `40 // 12`: how many whole times does it fit? 3.
- `40 % 12`: what is left outside? 4.

Choosing the sign means choosing the question. A program that answers the wrong question with a correct calculation has one of the hardest faults to see, because nothing fails.

# imagine
## The egg box answers only one question well
The co-operative's table gets the main point right: what is left over exists, takes up room and needs someone to look after it. It misleads in two ways.

- **A full box is not a box you need.** With 40 eggs, three boxes are full, but to store them all you need four. `//` answers the first question. For the second, add 1 when there is something left over.
- **There is no such thing as a negative egg.** In temperatures, balances and hours in the past, numbers go below zero, and the idea of "fitting" becomes odd. Python has a rule for that, and other languages have a different one. It appears in the line by line part.

# preveja
## Reading from left to right is a very strong habit
If you predicted 7 for `6 + 8 / 2`, you did what almost all of us do with a text: you started on the left.

Researchers followed 837 American students of roughly 11 to 14 years old in a maths game. They got the order wrong more than three times as often when the calculation on the left could **not** go first, as in 8 + 4 × 4 × 8, as when it could, as in 3 × 7 + 7 + 3 [@bye2024]. What best predicted each person's errors was not how much algebra they knew, nor maths anxiety. It was how quickly and accurately they recognised that two expressions written in different ways were worth the same.

That is good news. Seeing the structure of a calculation is a matter of training the eye, and eyes can be trained.

```svg alt="53 figures of children. 20 in green multiplied first. 33 added first: 28 in yellow changed their minds and 5 in pink did not" legenda="Each figure is one child facing 5 + 6 × 10. The yellow ones changed their minds after seeing another solution beside their own."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="30" text-anchor="middle" font-family="monospace" font-size="21" font-weight="700" fill="#e6edf3">5 + 6 × 10</text><text x="16" y="60" font-size="16" fill="#34d399">20 multiplied first: 65</text><circle cx="24.0" cy="76" r="5.5" fill="#34d399"/><path d="M16.0 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="45.5" cy="76" r="5.5" fill="#34d399"/><path d="M37.5 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="67.0" cy="76" r="5.5" fill="#34d399"/><path d="M59.0 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="88.5" cy="76" r="5.5" fill="#34d399"/><path d="M80.5 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="110.0" cy="76" r="5.5" fill="#34d399"/><path d="M102.0 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="131.5" cy="76" r="5.5" fill="#34d399"/><path d="M123.5 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="153.0" cy="76" r="5.5" fill="#34d399"/><path d="M145.0 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="174.5" cy="76" r="5.5" fill="#34d399"/><path d="M166.5 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="196.0" cy="76" r="5.5" fill="#34d399"/><path d="M188.0 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="217.5" cy="76" r="5.5" fill="#34d399"/><path d="M209.5 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="239.0" cy="76" r="5.5" fill="#34d399"/><path d="M231.0 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="260.5" cy="76" r="5.5" fill="#34d399"/><path d="M252.5 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="282.0" cy="76" r="5.5" fill="#34d399"/><path d="M274.0 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="303.5" cy="76" r="5.5" fill="#34d399"/><path d="M295.5 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="325.0" cy="76" r="5.5" fill="#34d399"/><path d="M317.0 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="346.5" cy="76" r="5.5" fill="#34d399"/><path d="M338.5 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="368.0" cy="76" r="5.5" fill="#34d399"/><path d="M360.0 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="24.0" cy="106" r="5.5" fill="#34d399"/><path d="M16.0 126c0-17 16-17 16 0z" fill="#34d399"/><circle cx="45.5" cy="106" r="5.5" fill="#34d399"/><path d="M37.5 126c0-17 16-17 16 0z" fill="#34d399"/><circle cx="67.0" cy="106" r="5.5" fill="#34d399"/><path d="M59.0 126c0-17 16-17 16 0z" fill="#34d399"/><path d="M14 146H386" stroke="#33445a" stroke-width="2"/><text x="16" y="170" font-size="16" fill="#facc15">28 added first, then changed</text><circle cx="24.0" cy="186" r="5.5" fill="#facc15"/><path d="M16.0 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="45.5" cy="186" r="5.5" fill="#facc15"/><path d="M37.5 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="67.0" cy="186" r="5.5" fill="#facc15"/><path d="M59.0 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="88.5" cy="186" r="5.5" fill="#facc15"/><path d="M80.5 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="110.0" cy="186" r="5.5" fill="#facc15"/><path d="M102.0 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="131.5" cy="186" r="5.5" fill="#facc15"/><path d="M123.5 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="153.0" cy="186" r="5.5" fill="#facc15"/><path d="M145.0 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="174.5" cy="186" r="5.5" fill="#facc15"/><path d="M166.5 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="196.0" cy="186" r="5.5" fill="#facc15"/><path d="M188.0 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="217.5" cy="186" r="5.5" fill="#facc15"/><path d="M209.5 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="239.0" cy="186" r="5.5" fill="#facc15"/><path d="M231.0 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="260.5" cy="186" r="5.5" fill="#facc15"/><path d="M252.5 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="282.0" cy="186" r="5.5" fill="#facc15"/><path d="M274.0 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="303.5" cy="186" r="5.5" fill="#facc15"/><path d="M295.5 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="325.0" cy="186" r="5.5" fill="#facc15"/><path d="M317.0 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="346.5" cy="186" r="5.5" fill="#facc15"/><path d="M338.5 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="368.0" cy="186" r="5.5" fill="#facc15"/><path d="M360.0 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="24.0" cy="216" r="5.5" fill="#facc15"/><path d="M16.0 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="45.5" cy="216" r="5.5" fill="#facc15"/><path d="M37.5 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="67.0" cy="216" r="5.5" fill="#facc15"/><path d="M59.0 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="88.5" cy="216" r="5.5" fill="#facc15"/><path d="M80.5 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="110.0" cy="216" r="5.5" fill="#facc15"/><path d="M102.0 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="131.5" cy="216" r="5.5" fill="#facc15"/><path d="M123.5 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="153.0" cy="216" r="5.5" fill="#facc15"/><path d="M145.0 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="174.5" cy="216" r="5.5" fill="#facc15"/><path d="M166.5 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="196.0" cy="216" r="5.5" fill="#facc15"/><path d="M188.0 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="217.5" cy="216" r="5.5" fill="#facc15"/><path d="M209.5 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="239.0" cy="216" r="5.5" fill="#facc15"/><path d="M231.0 236c0-17 16-17 16 0z" fill="#facc15"/><text x="16" y="270" font-size="16" fill="#f472b6">5 added and did not change</text><circle cx="262.0" cy="258" r="5.5" fill="#f472b6"/><path d="M254.0 278c0-17 16-17 16 0z" fill="#f472b6"/><circle cx="283.5" cy="258" r="5.5" fill="#f472b6"/><path d="M275.5 278c0-17 16-17 16 0z" fill="#f472b6"/><circle cx="305.0" cy="258" r="5.5" fill="#f472b6"/><path d="M297.0 278c0-17 16-17 16 0z" fill="#f472b6"/><circle cx="326.5" cy="258" r="5.5" fill="#f472b6"/><path d="M318.5 278c0-17 16-17 16 0z" fill="#f472b6"/><circle cx="348.0" cy="258" r="5.5" fill="#f472b6"/><path d="M340.0 278c0-17 16-17 16 0z" fill="#f472b6"/><rect class="move" x="256" y="250" width="110" height="36" rx="8" fill="none" stroke="#f472b6" stroke-width="2"><animate attributeName="stroke-dasharray" values="6 4;14 4;6 4" dur="2.6s" repeatCount="indefinite"/></rect></svg>
```

The figure comes from another study, carried out in Israel and Canada with 53 sixth-year pupils and reported in Joshua Naddor's dissertation. Faced with 5 + 6 × 10, 33 of them added first. When they saw the other solution, 28 changed their minds. One child who added first quoted the right rule, "multiply before adding". And explained why the adding came first: you have to know *what* to multiply with [@naddor2020, p. 10 to 12]. Knowing the sentence by heart was not enough. What helped was comparing two routes side by side.

Adults vary as well. In Naddor's own survey, 70 people worked out 13 expressions. Only 13 of them followed the common convention in every one [@naddor2020, p. 27 and 28]. The sample came from acquaintances and social media, and he warns that it does not represent the population.

## Spacing fools the eye and does not fool Python
Compare the two lines before you look at the output:

```python rodar
print(6 + 8 / 2)
print(6 + 8 / 2)
```

The screen shows the same number twice. To Python, the space around the signs means nothing.

To us, it does. In three experiments, David Landy and Robert Goldstone showed that people tend to work out first whatever is packed more tightly, even though spacing is no part of the rule [@landy2010]. Another study looked at answers from more than 50,000 Dutch children on a practice website. Sums with the addition packed tightly, such as 2+7 × 5, produced more errors of order. What surprised the authors was the rest: the effect **grew** with school year, instead of fading away [@braithwaite2016].

```svg alt="Two identical expressions with different spacing. The eye groups 6 and 8 in the first and 8 and 2 in the second. Python groups 8 and 2 in both and shows 10.0" legenda="The mark above is what the eye joins. The one below is what Python joins. In the first row they disagree; in the second, they agree."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#17202c"/><path d="M14 142H386" stroke="#33445a" stroke-width="2"/><g><path d="M22 42q20-20 40 0q-20 20-40 0z" fill="#f3ead2"/><circle class="move" cx="42" cy="42" r="8" fill="#17202c"><animate attributeName="cx" values="38;46;38" dur="2.6s" repeatCount="indefinite"/></circle><rect x="24" y="92" width="36" height="26" rx="3" fill="#0a0e12" stroke="#c084fc" stroke-width="2.5"/><path d="M18 124h48" stroke="#c084fc" stroke-width="4"/><path d="M22 176q20-20 40 0q-20 20-40 0z" fill="#f3ead2"/><circle class="move" cx="42" cy="176" r="8" fill="#17202c"><animate attributeName="cx" values="38;46;38" dur="2.6s" repeatCount="indefinite"/></circle><rect x="24" y="226" width="36" height="26" rx="3" fill="#0a0e12" stroke="#c084fc" stroke-width="2.5"/><path d="M18 258h48" stroke="#c084fc" stroke-width="4"/></g><g font-family="monospace" font-size="32" font-weight="700" fill="#e6edf3"><text x="96" y="86">6+8</text><text x="196" y="86">/</text><text x="256" y="86">2</text><text x="96" y="220">6</text><text x="146" y="220">+</text><text x="204" y="220">8/2</text></g><g fill="none" stroke-width="4"><path d="M96 54V46H154V54" stroke="#facc15"/><path d="M136 98V106H274V98" stroke="#c084fc"/><path d="M204 188V180H262V188" stroke="#facc15"/><path d="M204 232V240H262V232" stroke="#c084fc"/></g><g font-family="monospace" font-size="22" font-weight="700" fill="#34d399"><text x="318" y="86">10.0</text><text x="318" y="220">10.0</text></g><g font-size="15"><text x="300" y="44" fill="#fb8b8b">disagree</text><text x="300" y="178" fill="#34d399">agree</text></g></svg>
```

Use this in your favour. Write the spaces the way the calculation is read: `6 + 8/2`. And when you want the addition first, use brackets, which work for both readers, you and the machine.

# rodar
## Every calculation becomes a tree before it is worked out
Before calculating, Python turns the line into a drawing with branches, called an **expression tree**. The sign that acts last is at the top. Those dealt with first are at the bottom. Then it works its way from the bottom up.

```svg alt="Two trees. In 2 + 3 * 5, multiplication is at the bottom and the result is 17. In (2 + 3) * 5, addition is at the bottom and the result is 25, which is five sacks of 5 kilos" legenda="Read from the bottom up. The sign at the top is dealt with last. The five sacks on the right show which tree matches the shelf."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><path d="M200 14V316" stroke="#33445a" stroke-width="2"/><g font-family="monospace" font-size="19" font-weight="700" text-anchor="middle"><text x="100" y="32" fill="#fb8b8b">2 + 3 * 5</text><text x="300" y="32" fill="#34d399">(2 + 3) * 5</text></g><g fill="none" stroke="#a9b7c6" stroke-width="3"><path d="M100 96L48 148M100 96L136 148M136 166L104 216M136 166L170 216"/><path d="M300 96L352 148M300 96L264 148M264 166L230 216M264 166L298 216"/></g><g stroke-width="3"><circle cx="100" cy="82" r="24" fill="#12304f" stroke="#6aaeff"/><circle cx="300" cy="82" r="24" fill="#322a46" stroke="#c084fc"/><circle cx="136" cy="162" r="22" fill="#322a46" stroke="#c084fc"/><circle cx="264" cy="162" r="22" fill="#12304f" stroke="#6aaeff"/></g><g fill="#17202c" stroke="#facc15" stroke-width="2.5"><rect x="30" y="146" width="36" height="34" rx="6"/><rect x="86" y="214" width="36" height="34" rx="6"/><rect x="152" y="214" width="36" height="34" rx="6"/><rect x="334" y="146" width="36" height="34" rx="6"/><rect x="212" y="214" width="36" height="34" rx="6"/><rect x="280" y="214" width="36" height="34" rx="6"/></g><g font-family="monospace" font-size="22" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="100" y="90">+</text><text x="300" y="91">*</text><text x="136" y="171">*</text><text x="264" y="170">+</text><text x="48" y="170">2</text><text x="104" y="238">3</text><text x="170" y="238">5</text><text x="352" y="170">5</text><text x="230" y="238">2</text><text x="298" y="238">3</text></g><g font-size="20" font-weight="700" text-anchor="middle"><text x="60" y="78" fill="#fb8b8b">17</text><text x="342" y="78" fill="#34d399">25</text></g><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="100" y="286">adds sacks to kilos</text></g><path d="M212 276q-4 26 2 34h26q6-8 2-34l-6-4h-18z" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><path d="M218 272h18" stroke="#c9a86a" stroke-width="4"/><text x="227" y="301" text-anchor="middle" font-size="15" font-weight="700" fill="#14181d">5</text><path d="M248 276q-4 26 2 34h26q6-8 2-34l-6-4h-18z" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><path d="M254 272h18" stroke="#c9a86a" stroke-width="4"/><text x="263" y="301" text-anchor="middle" font-size="15" font-weight="700" fill="#14181d">5</text><path d="M284 276q-4 26 2 34h26q6-8 2-34l-6-4h-18z" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><path d="M290 272h18" stroke="#c9a86a" stroke-width="4"/><text x="299" y="301" text-anchor="middle" font-size="15" font-weight="700" fill="#14181d">5</text><path d="M320 276q-4 26 2 34h26q6-8 2-34l-6-4h-18z" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><path d="M326 272h18" stroke="#c9a86a" stroke-width="4"/><text x="335" y="301" text-anchor="middle" font-size="15" font-weight="700" fill="#14181d">5</text><path d="M356 276q-4 26 2 34h26q6-8 2-34l-6-4h-18z" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><path d="M362 272h18" stroke="#c9a86a" stroke-width="4"/><text x="371" y="301" text-anchor="middle" font-size="15" font-weight="700" fill="#14181d">5</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M170 216L136 166L100 96"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M298 216L264 166L300 96"/></circle></svg>
```

The two trees have the same numbers and the same signs. Only the shape changes, and the result changes with it. That is what brackets are for: choosing the tree. Once it exists, they disappear.

When a long calculation confuses you, draw the tree on paper. Start with the sign that is dealt with last and ask: what is on its left, and what is on its right?

## A minus in front is a sign too
This result bothers a lot of people:

```python rodar
print(-(3**2))
print((-3) ** 2)
```

The power comes before the minus sign. The first line works out 3 squared, 9, and only then changes the sign. The second squares -3 itself. The documentation records the rule and also its exception: a minus on the **right** of the power is dealt with first, which is why `2 ** -1` gives 0.5 [@pyexpr, section 6.17].

You do not need to memorise this. You need to be suspicious. A minus and a power on the same line call for brackets.

## The remainder is a clock
`%` does more than find what is left over. It goes round. It is 22:00, and you want to know what time it will be 8 hours from now. The sum gives 30, and a clock has no 30:

```python rodar
print((22 + 8) % 24)
print((22 + 8) // 24)
```

The first line gives the hour, 6. The second says how many times midnight has passed, 1. It is tomorrow.

```svg alt="A 24-hour dial. The hand leaves 22, passes midnight and stops at 6. Beside it, remainder 6 and one lap" legenda="The yellow arc is the 8 hours added. It crosses zero once: that is the `//`. Where it stops is the `%`."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#17202c"/><circle cx="140" cy="148" r="112" fill="#0f1419" stroke="#6aaeff" stroke-width="5"/><path d="M140.0 50.0L140.0 40.0" stroke="#a9b7c6" stroke-width="4"/><path d="M165.4 53.3L168.0 43.7" stroke="#a9b7c6" stroke-width="2"/><path d="M189.0 63.1L194.0 54.5" stroke="#a9b7c6" stroke-width="2"/><path d="M209.3 78.7L216.4 71.6" stroke="#a9b7c6" stroke-width="2"/><path d="M224.9 99.0L233.5 94.0" stroke="#a9b7c6" stroke-width="2"/><path d="M234.7 122.6L244.3 120.0" stroke="#a9b7c6" stroke-width="2"/><path d="M238.0 148.0L248.0 148.0" stroke="#a9b7c6" stroke-width="4"/><path d="M234.7 173.4L244.3 176.0" stroke="#a9b7c6" stroke-width="2"/><path d="M224.9 197.0L233.5 202.0" stroke="#a9b7c6" stroke-width="2"/><path d="M209.3 217.3L216.4 224.4" stroke="#a9b7c6" stroke-width="2"/><path d="M189.0 232.9L194.0 241.5" stroke="#a9b7c6" stroke-width="2"/><path d="M165.4 242.7L168.0 252.3" stroke="#a9b7c6" stroke-width="2"/><path d="M140.0 246.0L140.0 256.0" stroke="#a9b7c6" stroke-width="4"/><path d="M114.6 242.7L112.0 252.3" stroke="#a9b7c6" stroke-width="2"/><path d="M91.0 232.9L86.0 241.5" stroke="#a9b7c6" stroke-width="2"/><path d="M70.7 217.3L63.6 224.4" stroke="#a9b7c6" stroke-width="2"/><path d="M55.1 197.0L46.5 202.0" stroke="#a9b7c6" stroke-width="2"/><path d="M45.3 173.4L35.7 176.0" stroke="#a9b7c6" stroke-width="2"/><path d="M42.0 148.0L32.0 148.0" stroke="#a9b7c6" stroke-width="4"/><path d="M45.3 122.6L35.7 120.0" stroke="#a9b7c6" stroke-width="2"/><path d="M55.1 99.0L46.5 94.0" stroke="#a9b7c6" stroke-width="2"/><path d="M70.7 78.7L63.6 71.6" stroke="#a9b7c6" stroke-width="2"/><path d="M91.0 63.1L86.0 54.5" stroke="#a9b7c6" stroke-width="2"/><path d="M114.6 53.3L112.0 43.7" stroke="#a9b7c6" stroke-width="2"/><g font-size="16" fill="#e6edf3" font-weight="700"><text x="140.0" y="74.0" text-anchor="middle">0</text><text x="196.6" y="97.4" text-anchor="middle">3</text><text x="220.0" y="154.0" text-anchor="middle">6</text><text x="196.6" y="210.6" text-anchor="middle">9</text><text x="140.0" y="234.0" text-anchor="middle">12</text><text x="83.4" y="210.6" text-anchor="middle">15</text><text x="60.0" y="154.0" text-anchor="middle">18</text><text x="83.4" y="97.4" text-anchor="middle">21</text></g><path d="M110.0 96.0A60 60 0 0 1 200.0 148.0" fill="none" stroke="#facc15" stroke-width="7" stroke-linecap="round"/><g class="move"><path d="M140 148V96" stroke="#f472b6" stroke-width="6" stroke-linecap="round" transform="rotate(90 140 148)"/><animateTransform attributeName="transform" type="rotate" values="-120 140 148;0 140 148;0 140 148" keyTimes="0;0.7;1" dur="4s" repeatCount="indefinite"/></g><circle cx="140" cy="148" r="8" fill="#f472b6"/><path d="M286 34a22 22 0 1 0 20 32a18 18 0 1 1-20-32z" fill="#facc15"/><g><circle cx="346" cy="54" r="14" fill="#facc15"/><path d="M346 30v6M346 72v6M322 54h6M364 54h6" stroke="#facc15" stroke-width="3"/></g><g><text x="270" y="122" font-size="16" fill="#e6edf3">22 + 8 = 30</text><text x="270" y="164" font-size="18" font-weight="700" fill="#f472b6" font-family="monospace">% 24 = 6</text><text x="270" y="184" font-size="15" fill="#a9b7c6">the hour</text><text x="270" y="224" font-size="18" font-weight="700" fill="#facc15" font-family="monospace">// 24 = 1</text><text x="270" y="244" font-size="15" fill="#a9b7c6">it is tomorrow</text></g></svg>
```

Everything that repeats in a cycle fits this idea: days of the week (`% 7`), months (`% 12`), the rota for washing up in a house of four (`% 4`). Notice that the brackets matter. Without them, `22 + 8 % 24` works out the remainder first and shows 30.

## The remainder also keeps an eye on typing
Many everyday numbers end in a check digit. It does not identify anything. It is there so that the computer notices when somebody types the wrong thing. Let us invent one, much simplified, to see the idea. A club card has three digits, and the fourth is the remainder of their sum by 10:

```python rodar
print((4 + 7 + 2) % 10)
print((4 + 1 + 2) % 10)
print((7 + 4 + 2) % 10)
```

Card 472 gets check digit 3 and becomes 4723. If someone types 1 instead of 7, the second line gives 7, which does not match the 3, and the program speaks up. But the third line shows a hole. Swapping two neighbours, a common slip for anyone typing fast, does not change the sum. The check digit is still 3.

You can improve it by giving the positions different weights. Here the middle one counts 3 times:

```python rodar
print((4 + 7 * 3 + 2) % 10)
print((7 + 4 * 3 + 2) % 10)
```

Now the swap shows: 7 against 1. Something still gets through. If the two swapped neighbours differ by 5, like 2 and 7, the check digit comes out the same. Try to prove it with a pencil: the swap changes the sum by twice the difference, and twice 5 is 10, which vanishes in the remainder.

What this game teaches holds for any check. It catches some mistakes, not all of them. Knowing **which ones it lets through** is part of using it honestly.

# linhas
## Quotient and remainder always exist, and there is only one pair
Why can we trust `//` and `%`? Because the pair is the only possible one. It is worth proving, and the proof fits into a few lines.

::: teorema Division with remainder
Let $a$ be any whole number and $b$ a whole number greater than zero. There is exactly one pair of whole numbers $q$ and $r$ with $a = q \times b + r$ and $0 \le r < b$.
:::

::: demonstracao
*It exists.* Look at the multiples of $b$: ..., $-2b$, $-b$, $0$, $b$, $2b$, ... They are spread along the line, one every $b$ steps. Take the largest one that does not go past $a$ and call it $q \times b$. Let $r = a - q \times b$. Since $q \times b$ does not go past $a$, $r$ is zero or more. Since the next multiple does go past, $r$ is smaller than $b$.

*There is only one.* Suppose there are two pairs, $q, r$ and $q', r'$. Then $(q - q') \times b = r' - r$. The right-hand side is the difference of two numbers between $0$ and $b - 1$, so it lies between $-(b-1)$ and $b-1$. The left-hand side is a multiple of $b$. The only multiple of $b$ in that range is zero. So $q = q'$ and $r = r'$. $\blacksquare$
:::

The theorem also hands you a free test. In any program of yours, `q * b + r` has to give back the number you started with. That is what you did in the 130-minute challenge. Python guarantees this equality for whole numbers [@pyexpr, section 6.7].

## With negative numbers, Python goes down
What is -7 divided by 2, in whole parts? The exact answer is -3.5. It has two whole neighbours: -3 and -4. The theorem chooses for us. If the remainder cannot be negative, the quotient has to be -4, with 1 left over.

```python rodar
print(-7 // 2, -7 % 2)
print(int(-7 / 2))
```

The second line cuts the decimals and gives -3, the route many languages took. With cutting, the remainder would be -1.

```svg alt="A thermometer on its side from -5 to 0 with the point -3.5. Python's arrow goes left to -4. The cutting arrow goes right to -3" legenda="The yellow dot is the exact answer. Python goes down to the whole number below. Cutting the decimals moves towards zero."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><rect x="30" y="112" width="340" height="16" rx="8" fill="#e6edf3"/><circle cx="34" cy="120" r="20" fill="#6aaeff"/><rect x="34" y="115" width="104" height="10" fill="#6aaeff"/><g stroke="#e6edf3" stroke-width="3"><path d="M78 128V142M134 128V142M190 128V142M246 128V142M302 128V142M358 128V142"/></g><g font-size="18" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="78" y="166">-5</text><text x="134" y="166">-4</text><text x="190" y="166">-3</text><text x="246" y="166">-2</text><text x="302" y="166">-1</text><text x="358" y="166">0</text></g><circle cx="162" cy="120" r="9" fill="#facc15"/><text x="162" y="98" text-anchor="middle" font-size="17" font-weight="700" fill="#facc15">-3.5</text><g fill="none" stroke-width="4"><path d="M160 74Q146 52 134 76" stroke="#34d399"/><path d="M164 176Q178 212 190 180" stroke="#fb8b8b"/></g><path d="M127 70l6 14 9-11z" fill="#34d399"/><path d="M183 184l9-13 5 15z" fill="#fb8b8b"/><g font-size="17" font-weight="700"><text x="16" y="42" fill="#34d399">Python, //: down to -4</text><text x="208" y="214" fill="#fb8b8b">cutting: goes to -3</text></g><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.2s" repeatCount="indefinite" path="M160 74Q146 52 134 76"/></circle><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.2s" repeatCount="indefinite" path="M164 176Q178 212 190 180"/></circle></svg>
```

Who is right? Raymond Boute compared the definitions used in programming languages. He points out that, for positive numbers, they all agree. The argument only exists when a minus sign turns up. There he favours those that round down, like Python's, and a third one, in which the remainder is never negative even when the divisor is [@boute1992].

Python gives its own reason with a clock: if it is 10 o'clock now, what time was it 200 hours ago? `-190 % 12` answers 2, which is a real hour [@pyfaq]. A negative remainder would point nowhere on the dial.

The practical lesson: if one of your programs is translated into another language, test it with a negative number. The answer can change without a single letter looking different.

## Dividing too early throws away what you were about to use
`//` discards what is left over. If there is more calculation ahead, what was thrown away does not come back. A recipe for 4 people takes 3 cups of flour. How many for 10 people?

```python rodar
print(3 // 4 * 10)
print(3 * 10 // 4)
print(3 * 10 / 4)
```

The first line tells you to bake the cake without flour. 3 divided by 4, in whole parts, is zero, and zero times 10 is still zero. The second multiplies first and gives 7. The third tells the whole truth: 7.5.

**Multiply first, divide last, and only then decide whether to cut.**

## A long calculation is better in pieces with names
Brackets settle the order. They do not tell the story. Compare two ways of working out what each person pays for a boat trip, in whole pounds:

```python rodar
print((600 + 14 * 20 + 40) // 14)

boat = 600
lunch = 14 * 20
ice = 40
total = boat + lunch + ice
print(total)
print(total // 14, total % 14)
```

Both arrive at 65. In the first, to check it, you have to do it all again. In the second, each line has a question that someone else can answer: does the boat cost 600? Is lunch 20 per person? And the last line shows something the first one hid: there are 10 pounds with no owner. If everyone pays 65, the bill is 10 short.

A rule that helps: if you have to count brackets with your finger, the line is asking for a name.

# quebre
## On Monday, the calculator was right
Ravi is a computing intern in a school office. Idália has cooked there for 22 years. The people, the school and the numbers in this story are invented. Ravi wrote a program for the kitchen stock, and on Monday he went to show it.

There were 2 sacks of rice on the shelf and 3 more arrived. Each sack holds 5 kilos.

```python rodar
rice_kg = 2 + 3 * 5
print(rice_kg)
```

Idália picked up her pocket calculator and pressed 2, plus, 3, times, 5, equals. It said 25.

"Your calculator is wrong," said Ravi. "Multiplication comes first. It's a rule."

She pointed at the shelf. "There are five sacks. Five times five."

The rule he quoted exists. But he had written a calculation that was not the one on the shelf. Many basic calculators carry out each operation the moment you press the next key: they add 2 and 3, and only then multiply. By chance, that was what the shelf called for. Ravi went red, put in the brackets, and word got round: Idália's calculator had beaten the computer.

## On Thursday, nobody argued
On Thursday there was an open tub with 5 kilos, and 4 sacks of 5 arrived. For Friday's lunch, with 450 plates, the kitchen uses 30 kilos.

Idália pressed 5, plus, 4, times, 5. It said 45. Ravi's program showed 25. He saw the difference. He remembered Monday, and his burning face, and said: "It must be the program again". Nobody ordered more rice.

```svg alt="A chart of two days. Monday, shelf 25: program 17, wrong, and calculator 25, right. Thursday, shelf 25: program 25, right, and calculator 45, wrong" legenda="Compare each device with the shelf, not with the other device. Each is right on one day and wrong on the other."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#17202c"/><g font-size="16" fill="#a9b7c6" text-anchor="middle"><text x="74" y="28">shelf</text><text x="206" y="28">program</text><text x="330" y="28">calculator</text></g><g font-size="17" font-weight="700" fill="#e6edf3"><text x="16" y="58">Monday</text><text x="16" y="186">Thursday</text></g><path d="M12 160H388" stroke="#33445a" stroke-width="2"/><path d="M14 122H134M14 252H134" stroke="#8a5a35" stroke-width="8"/><rect x="18" y="82" width="20" height="36" rx="5" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><rect x="41" y="82" width="20" height="36" rx="5" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><rect x="64" y="82" width="20" height="36" rx="5" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><rect x="87" y="82" width="20" height="36" rx="5" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><rect x="110" y="82" width="20" height="36" rx="5" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><rect x="18" y="220" width="22" height="28" rx="3" fill="#6aaeff"/><rect x="16" y="214" width="26" height="7" fill="#e6edf3"/><rect x="48" y="212" width="19" height="36" rx="5" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><rect x="70" y="212" width="19" height="36" rx="5" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><rect x="92" y="212" width="19" height="36" rx="5" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><rect x="114" y="212" width="19" height="36" rx="5" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><g font-size="17" font-weight="700" fill="#facc15" text-anchor="middle"><text x="74" y="146">25 kg</text><text x="74" y="280">25 kg</text></g><rect x="172" y="64" width="66" height="46" rx="4" fill="#0a0e12" stroke="#fb8b8b" stroke-width="3"/><text x="205" y="95" text-anchor="middle" font-family="monospace" font-size="20" font-weight="700" fill="#e6edf3">17</text><path d="M166 118h78" stroke="#fb8b8b" stroke-width="7" stroke-linecap="round"/><rect x="302" y="46" width="58" height="70" rx="7" fill="#5b6b80" stroke="#34d399" stroke-width="3"/><rect x="309" y="53" width="44" height="22" rx="3" fill="#c9f2d8"/><text x="350" y="70" text-anchor="end" font-family="monospace" font-size="17" font-weight="700" fill="#14181d">25</text><path d="M311 86h40M311 96h40M311 106h40" stroke="#e6edf3" stroke-width="5" stroke-dasharray="7 4"/><rect x="172" y="194" width="66" height="46" rx="4" fill="#0a0e12" stroke="#34d399" stroke-width="3"/><text x="205" y="225" text-anchor="middle" font-family="monospace" font-size="20" font-weight="700" fill="#e6edf3">25</text><path d="M166 248h78" stroke="#34d399" stroke-width="7" stroke-linecap="round"/><rect x="302" y="178" width="58" height="70" rx="7" fill="#5b6b80" stroke="#fb8b8b" stroke-width="3"/><rect x="309" y="185" width="44" height="22" rx="3" fill="#c9f2d8"/><text x="350" y="202" text-anchor="end" font-family="monospace" font-size="17" font-weight="700" fill="#14181d">45</text><path d="M311 218h40M311 228h40M311 238h40" stroke="#e6edf3" stroke-width="5" stroke-dasharray="7 4"/><g font-size="16" font-weight="700" text-anchor="middle"><text x="205" y="146" fill="#fb8b8b">✗ wrong</text><text x="331" y="142" fill="#34d399">✓ right</text><text x="205" y="280" fill="#34d399">✓ right</text><text x="331" y="276" fill="#fb8b8b">✗ wrong</text></g><rect class="move" x="143" y="38" width="126" height="116" rx="10" fill="none" stroke="#facc15" stroke-width="2.5"><animateTransform attributeName="transform" type="translate" values="0 0;125 0;125 128;0 128;0 0" dur="8s" repeatCount="indefinite"/></rect></svg>
```

On Friday the rice ran out at plate 375. The other 75 had pasta. It was no tragedy. But two classes complained, and the head's office wanted to know who had done the sum.

Look at the two days together. Each tool was right once and wrong once, and neither of them was broken. The program follows the agreement of mathematics. The calculator follows the order of the fingers. **What was missing on both days was the same sentence: what is being added to what?**

And look at what happened between the people. On Monday Ravi used a rule to end the conversation. On Thursday he used Monday's mistake to avoid starting another one. Both times he stopped looking at the shelf. Shame had turned into a method for deciding who was right.

## Sacks cannot be added to kilos
The habit the two of them agreed on afterwards does not depend on who is right. Before pressing any key, say the calculation with its units:

- Monday: "2 **sacks** plus 3 **sacks**, times 5 kilos per sack". Written with care: `(2 + 3) * 5`.
- Thursday: "5 **kilos** in the tub, plus 4 sacks times 5 kilos per sack". Written: `5 + 4 * 5`.

Now go back to Monday's wrong line, `2 + 3 * 5`. By the rule, it adds 2 to 15. The 2 are sacks. The 15 are kilos. **You can only add things that have the same unit.** This check finds the mistake without calculating anything, and Idália can do it better than any intern.

It had a cost. Checking out loud takes about three minutes a day, at the time when the kitchen has least to spare, and Idália warned that on stew days it was not going to happen. They agreed that on those days the sum would be done the evening before.

When she took the case to the head's office, she said "we got Thursday's sum wrong". Ravi could have kept quiet, because his number was right. He said that he had seen the difference and had not spoken. It was the hardest part of his week, and the one that changed the following weeks most.

## The same stumble, counted in submissions
The mistake with the average that you saw in the first pass is in a catalogue from the University of São Paulo, made from students' programs. The formula written without its necessary brackets is among the mistakes that keep coming back. One person made it in the first submission and only fixed it in the twelfth [@bosse2021, p. 37 and 38].

Twelve submissions for one pair of brackets. Not for lack of ability: the screen did not say where the problem was. Anyone who works out the average of 6 and 8 in their head before running knows that 10 will not do, and already has a place to start.

## Dividing by zero tells you, and that is a kindness
```python rodar falha
plates = 0
rice_kg = 25
print(rice_kg / plates)
```

The message is called `ZeroDivisionError`. It appears with `/`, `//` and `%`. After so many silent mistakes in this lesson, notice the difference: this one stops the program and names the line. It almost always means that a piece of data is missing, not that the calculation is wrong.

# agora
## With an AI assistant
Ask an assistant to "work out 2 plus 3 times 5" and it will probably answer 17, following the convention. It has not seen the shelf. Give it the things, not the bare numbers:

"I have 2 sacks of rice and 3 more arrived. Each sack holds 5 kg. Write the total in kilos in Python. Put the unit in the names of the variables and explain, in one sentence, what each addition is adding."

Check the sentence before the code. If it says that it added sacks to kilos, you have found the mistake without reading a line of Python. One task worth doing yourself for now: putting in the brackets. That is where the decision is.

## Exercises
::: exercicio Predict four calculations
Write down the result of each line before you run it: `20 - 4 * 3`, `(20 - 4) * 3`, `20 / 4 * 5`, `17 % 5 + 1`.
:::
::: solucao
```python rodar
print(20 - 4 * 3)
print((20 - 4) * 3)
print(20 / 4 * 5)
print(17 % 5 + 1)
```

The third misleads most: it divides first, because the division is on the left, and gives 25.0, with the point from `/`. In the last one, the remainder comes before the addition: 2 plus 1.
:::

::: exercicio Units only
Without calculating, say which of these is wrong and why. (a) `3 * 12 + 4`, for 3 boxes of 12 eggs and 4 loose eggs. (b) `3 + 4 * 12`, for 3 boxes and 4 more boxes of 12 eggs.
:::
::: solucao
It is (b). By the rule, it adds 3 boxes to 48 eggs, and boxes cannot be added to eggs. The right one is `(3 + 4) * 12`, which gives 84 eggs. In (a), both parts are eggs: 36 and 4, a total of 40.
:::

::: exercicio Hours, minutes and seconds
A film lasts 5000 seconds. Write a program that shows hours, minutes and seconds, and a line that checks the result.
:::
::: solucao
```python rodar
total = 5000
hours = total // 3600
rest = total % 3600
minutes = rest // 60
seconds = rest % 60
print(hours, minutes, seconds)
print(hours * 3600 + minutes * 60 + seconds)
```

One hour, 23 minutes and 20 seconds. The name `rest` holds what still has to be shared out. The last line is the division theorem used as a test.
:::

::: exercicio The day that landed on a Monday
Today is Wednesday. What day of the week will it be 100 days from now? Number the days from 0 (Sunday) to 6 (Saturday) and use a single calculation.
:::
::: solucao
Wednesday is 3. The calculation is `(3 + 100) % 7`, which gives 5: Friday. Without the brackets, `3 + 100 % 7` also gives 5, and here the coincidence is dangerous. Test it with Saturday, which is 6: with brackets it gives 1, Monday. Without them it gives 8, and there is no day 8.

```python rodar
print((3 + 100) % 7, 3 + 100 % 7)
print((6 + 100) % 7, 6 + 100 % 7)
```
:::

::: exercicio Disagree without ending the conversation
Your program says 25, and the spreadsheet of Célia, who has placed the orders for ten years, says 45. The order goes out in an hour. Write the message to her, in four sentences at most.
:::
::: solucao
One version: "Célia, our figures differ: mine says 25 kg, and your spreadsheet says 45. I added the 5 kg in the tub to 4 sacks of 5 kg. Could you tell me what went into yours? The order goes at 11, and with 25 we will be short of rice on Friday."

**Marking, from 0 to 5.** Shows the two numbers side by side (1). Says which units went into the calculation (1). Asks about her calculation without saying it is wrong (1). Gives the deadline and what happens if nobody decides (2). "Multiplication comes first" on its own scores zero: it is true, and it does not help Célia find anything.
:::

::: exercicio How many boxes for all of them
Prove that, for whole numbers $a \ge 0$ and $b > 0$, the calculation `(a + b - 1) // b` gives the number of boxes of size $b$ needed to store $a$ eggs.
:::
::: solucao
Write $a = q \times b + r$, with $0 \le r < b$.

If $r = 0$, $q$ boxes are needed. The calculation becomes $(q \times b + b - 1)$ divided by $b$. Since $b - 1$ is smaller than $b$, the whole part is $q$. Correct.

If $r \ge 1$, $q + 1$ boxes are needed. The calculation becomes $q \times b + b + (r - 1) = (q + 1) \times b + (r - 1)$. Since $r - 1$ lies between $0$ and $b - 2$, the whole part is $q + 1$. Correct.

Test with 40 and 12: `(40 + 11) // 12` is 51 divided by 12, in whole parts, 4. With 36, it gives 3.
:::

## A small study you can do
The question: does saying the units out loud help people write the right calculation? Gather colleagues who agree to take part. Prepare eight situations like the one with the rice. Half of the people, drawn by lot, first write the sentence with units and then the calculation. The other half write the calculation and then revise it, so that they spend a similar amount of time. Count the correct calculations. With few people, the result is good for improving your class or your team, not for claiming something about everybody. Write that sentence at the top of the report before you start.

# lembrar
## What is firm and what is not
**Firm.** The precedence table is the one in the Python documentation, and the division theorem is proved above.

**Well supported, with a limit.** The habit of reading from left to right and the effect of spacing appear in different studies, in more than one country. Almost all of them are with children and teenagers doing school maths. We did not find, in this search, a study of this kind with adults learning Python. The one by Landy and Goldstone we read only in the abstract.

**Against intuition.** Extra brackets help the reader, say many teachers and many programmers. A Swedish experiment with 169 students aged 12 and 13, reported by Naddor, taught the rule with and without extra brackets and found no significant difference between the groups [@naddor2020, p. 16 to 18]. That is about *learning the rule*. For *showing your intention* to whoever reads your code, we still recommend them, and that is our opinion.

## One step up
This lesson builds your **autonomy** and the way you deal with **people**. You gain a way of checking that does not depend on who speaks loudest.

Someone one step up would have looked at Thursday, not at Monday. Monday's mistake was found within a minute. Thursday's got through because one person saw two different numbers and felt safer keeping quiet. And whoever runs the school would notice that they had asked "who did the sum?", when the question that prevents the next Friday is "who saw the difference, and what would have made them speak sooner?".

## Next week
- **Monday, 10 minutes.** Take three calculations from one of your programs and say each one with its units.
- **Wednesday, 5 minutes.** Press 2 + 3 × 5 on your phone's calculator and on a pocket one, if you can find one. Note what each does.
- **Friday, 10 minutes.** The first time two numbers do not match, write the message from exercise 5, even if you think the mistake is yours.

From memory: why is `2 + 3 * 5` wrong for five sacks, without having to calculate it?
