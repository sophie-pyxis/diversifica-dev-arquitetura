# ideia
## A ordem das contas é um acordo, e já foi motivo de briga
Você viu que `6 + 8 / 2` dá 10 porque a divisão vem antes da soma. Quem decidiu isso?

Gente. A ordem não está nos números. É um combinado para escrever menos parênteses e, mesmo assim, todo mundo ler a mesma conta. Parte dele é antiga: a multiplicação antes da soma já aparecia quando a álgebra começou a ser escrita com sinais. Outra parte é recente. Em 1892, um livro de aritmética aconselhava a não misturar × e ÷ na mesma expressão. Em 1907, outro mandava fazer todas as multiplicações primeiro. Perto de 1928, um historiador da matemática ainda anotava que não havia acordo sobre qual dos dois sinais vinha antes [@naddor2020, p. 5 e 6].

Repare no que isso muda para você. Errar a ordem é não conhecer um combinado, como não saber de que lado da rua os carros andam em outro país. Aprende-se. E um combinado só funciona quando os dois lados sabem dele. Isso vai importar na cozinha de uma escola, mais abaixo.

::: definicao Precedência e associatividade
**Precedência** diz qual sinal é atendido primeiro quando há sinais diferentes. **Associatividade** diz para que lado se anda quando os sinais têm a mesma precedência. No Python, sinais de mesma precedência são lidos da esquerda para a direita. A potência `**` é a exceção: vai da direita para a esquerda [@pyexpr, seção 6.17].
:::

## Os quatro andares que você vai usar
| Andar | Sinais | Entre iguais |
|---|---|---|
| 1 | `( )` | de dentro para fora |
| 2 | `**` (potência) | da direita para a esquerda |
| 3 | `*` `/` `//` `%` | da esquerda para a direita |
| 4 | `+` `-` | da esquerda para a direita |

O andar 3 pega muita gente. `*` não vem antes de `/`. Os quatro sinais têm a mesma força, e ganha o que estiver mais à esquerda.

```python rodar
print(12 / 2 * 3)
print(100 - 20 - 5)
print(2**3**2)
```

Na primeira linha, 12 dividido por 2 dá 6, e 6 vezes 3 dá 18. Na segunda, sai 75, e não 85. Na terceira, a potência da direita vai primeiro: 3 ao quadrado é 9, e 2 elevado a 9 é 512.

## Uma divisão, três perguntas
`/`, `//` e `%` não são três divisões. São três perguntas sobre a mesma divisão.

- `40 / 12`: quanto dá, com decimais? 3.33...
- `40 // 12`: quantas vezes cabe inteiro? 3.
- `40 % 12`: o que fica de fora? 4.

Escolher o sinal é escolher a pergunta. Um programa que responde a pergunta errada com a conta certa é um dos defeitos mais difíceis de ver, porque nada falha.

# imagine
## A caixa de ovos responde bem a uma pergunta só
A mesa da cooperativa acerta no principal: a sobra existe, ocupa lugar e alguém precisa cuidar dela. Ela engana em duas coisas.

- **Caixa cheia não é caixa necessária.** Com 40 ovos, três caixas ficam cheias, mas para guardar todos você precisa de quatro. `//` responde a primeira pergunta. Para a segunda, some 1 quando houver sobra.
- **Não existe ovo negativo.** Em temperaturas, saldos e horas para trás, os números passam para baixo de zero, e a ideia de "caber" fica estranha. O Python tem uma regra para isso, e outras linguagens têm outra. Ela aparece na parte da linha a linha.

# preveja
## Ler da esquerda para a direita é um hábito muito forte
Se você previu 7 para `6 + 8 / 2`, fez o que quase todos nós fazemos com um texto: começou pela esquerda.

Pesquisadores acompanharam 837 estudantes americanos de 11 a 14 anos, mais ou menos, em um jogo de matemática. Eles erraram a ordem mais de três vezes mais quando a conta da esquerda **não** podia ser a primeira, como em 8 + 4 × 4 × 8, do que quando podia, como em 3 × 7 + 7 + 3 [@bye2024]. O que melhor previa os erros de cada pessoa não era quanto ela sabia de álgebra nem a ansiedade com matemática. Era a rapidez e a precisão em reconhecer que duas expressões escritas de jeitos diferentes valiam o mesmo.

Isso é boa notícia. Enxergar a estrutura de uma conta é treino de olho, e treino de olho se faz.

```svg alt="53 figuras de crianças. 20 em verde multiplicaram primeiro. 33 somaram primeiro: 28 em amarelo mudaram de ideia e 5 em rosa não mudaram" legenda="Cada figura é uma criança diante de 5 + 6 × 10. As amarelas mudaram de ideia depois de ver outra solução ao lado da sua."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="30" text-anchor="middle" font-family="monospace" font-size="21" font-weight="700" fill="#e6edf3">5 + 6 × 10</text><text x="16" y="60" font-size="16" fill="#34d399">20 multiplicaram primeiro: 65</text><circle cx="24.0" cy="76" r="5.5" fill="#34d399"/><path d="M16.0 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="45.5" cy="76" r="5.5" fill="#34d399"/><path d="M37.5 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="67.0" cy="76" r="5.5" fill="#34d399"/><path d="M59.0 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="88.5" cy="76" r="5.5" fill="#34d399"/><path d="M80.5 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="110.0" cy="76" r="5.5" fill="#34d399"/><path d="M102.0 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="131.5" cy="76" r="5.5" fill="#34d399"/><path d="M123.5 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="153.0" cy="76" r="5.5" fill="#34d399"/><path d="M145.0 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="174.5" cy="76" r="5.5" fill="#34d399"/><path d="M166.5 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="196.0" cy="76" r="5.5" fill="#34d399"/><path d="M188.0 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="217.5" cy="76" r="5.5" fill="#34d399"/><path d="M209.5 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="239.0" cy="76" r="5.5" fill="#34d399"/><path d="M231.0 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="260.5" cy="76" r="5.5" fill="#34d399"/><path d="M252.5 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="282.0" cy="76" r="5.5" fill="#34d399"/><path d="M274.0 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="303.5" cy="76" r="5.5" fill="#34d399"/><path d="M295.5 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="325.0" cy="76" r="5.5" fill="#34d399"/><path d="M317.0 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="346.5" cy="76" r="5.5" fill="#34d399"/><path d="M338.5 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="368.0" cy="76" r="5.5" fill="#34d399"/><path d="M360.0 96c0-17 16-17 16 0z" fill="#34d399"/><circle cx="24.0" cy="106" r="5.5" fill="#34d399"/><path d="M16.0 126c0-17 16-17 16 0z" fill="#34d399"/><circle cx="45.5" cy="106" r="5.5" fill="#34d399"/><path d="M37.5 126c0-17 16-17 16 0z" fill="#34d399"/><circle cx="67.0" cy="106" r="5.5" fill="#34d399"/><path d="M59.0 126c0-17 16-17 16 0z" fill="#34d399"/><path d="M14 146H386" stroke="#33445a" stroke-width="2"/><text x="16" y="170" font-size="16" fill="#facc15">28 somaram primeiro e depois mudaram</text><circle cx="24.0" cy="186" r="5.5" fill="#facc15"/><path d="M16.0 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="45.5" cy="186" r="5.5" fill="#facc15"/><path d="M37.5 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="67.0" cy="186" r="5.5" fill="#facc15"/><path d="M59.0 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="88.5" cy="186" r="5.5" fill="#facc15"/><path d="M80.5 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="110.0" cy="186" r="5.5" fill="#facc15"/><path d="M102.0 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="131.5" cy="186" r="5.5" fill="#facc15"/><path d="M123.5 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="153.0" cy="186" r="5.5" fill="#facc15"/><path d="M145.0 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="174.5" cy="186" r="5.5" fill="#facc15"/><path d="M166.5 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="196.0" cy="186" r="5.5" fill="#facc15"/><path d="M188.0 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="217.5" cy="186" r="5.5" fill="#facc15"/><path d="M209.5 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="239.0" cy="186" r="5.5" fill="#facc15"/><path d="M231.0 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="260.5" cy="186" r="5.5" fill="#facc15"/><path d="M252.5 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="282.0" cy="186" r="5.5" fill="#facc15"/><path d="M274.0 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="303.5" cy="186" r="5.5" fill="#facc15"/><path d="M295.5 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="325.0" cy="186" r="5.5" fill="#facc15"/><path d="M317.0 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="346.5" cy="186" r="5.5" fill="#facc15"/><path d="M338.5 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="368.0" cy="186" r="5.5" fill="#facc15"/><path d="M360.0 206c0-17 16-17 16 0z" fill="#facc15"/><circle cx="24.0" cy="216" r="5.5" fill="#facc15"/><path d="M16.0 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="45.5" cy="216" r="5.5" fill="#facc15"/><path d="M37.5 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="67.0" cy="216" r="5.5" fill="#facc15"/><path d="M59.0 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="88.5" cy="216" r="5.5" fill="#facc15"/><path d="M80.5 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="110.0" cy="216" r="5.5" fill="#facc15"/><path d="M102.0 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="131.5" cy="216" r="5.5" fill="#facc15"/><path d="M123.5 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="153.0" cy="216" r="5.5" fill="#facc15"/><path d="M145.0 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="174.5" cy="216" r="5.5" fill="#facc15"/><path d="M166.5 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="196.0" cy="216" r="5.5" fill="#facc15"/><path d="M188.0 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="217.5" cy="216" r="5.5" fill="#facc15"/><path d="M209.5 236c0-17 16-17 16 0z" fill="#facc15"/><circle cx="239.0" cy="216" r="5.5" fill="#facc15"/><path d="M231.0 236c0-17 16-17 16 0z" fill="#facc15"/><text x="16" y="270" font-size="16" fill="#f472b6">5 somaram e não mudaram</text><circle cx="262.0" cy="258" r="5.5" fill="#f472b6"/><path d="M254.0 278c0-17 16-17 16 0z" fill="#f472b6"/><circle cx="283.5" cy="258" r="5.5" fill="#f472b6"/><path d="M275.5 278c0-17 16-17 16 0z" fill="#f472b6"/><circle cx="305.0" cy="258" r="5.5" fill="#f472b6"/><path d="M297.0 278c0-17 16-17 16 0z" fill="#f472b6"/><circle cx="326.5" cy="258" r="5.5" fill="#f472b6"/><path d="M318.5 278c0-17 16-17 16 0z" fill="#f472b6"/><circle cx="348.0" cy="258" r="5.5" fill="#f472b6"/><path d="M340.0 278c0-17 16-17 16 0z" fill="#f472b6"/><rect class="move" x="256" y="250" width="110" height="36" rx="8" fill="none" stroke="#f472b6" stroke-width="2"><animate attributeName="stroke-dasharray" values="6 4;14 4;6 4" dur="2.6s" repeatCount="indefinite"/></rect></svg>
```

A figura vem de outro estudo, feito em Israel e no Canadá com 53 crianças do sexto ano e contado na dissertação de Joshua Naddor. Diante de 5 + 6 × 10, 33 somaram primeiro. Quando viram a outra solução, 28 mudaram de ideia. Uma criança que somou primeiro citou a regra certa, "multiplicar antes de somar". E explicou por que tinha somado: precisava saber *com que* multiplicar [@naddor2020, p. 10 a 12]. Saber a frase de cor não bastou. O que ajudou foi comparar dois caminhos lado a lado.

Adultos também variam. Na pesquisa do próprio Naddor, 70 pessoas resolveram 13 expressões. Só 13 seguiram o acordo comum em todas [@naddor2020, p. 27 e 28]. A amostra veio de conhecidos e redes sociais, e ele avisa que ela não representa a população.

## O espaço engana o olho e não engana o Python
Compare as duas linhas antes de olhar a saída:

```python rodar
print(6 + 8 / 2)
print(6 + 8 / 2)
```

A tela mostra o mesmo número duas vezes. Para o Python, o espaço em volta dos sinais não quer dizer nada.

Para nós, quer. Em três experimentos, David Landy e Robert Goldstone mostraram que as pessoas tendem a resolver primeiro o que está mais apertado, embora o espaço não faça parte da regra [@landy2010]. Outro estudo olhou respostas de mais de 50 mil crianças holandesas em um site de exercícios. As contas com a soma apertada, como 2+7 × 5, produziam mais erros de ordem. O que surpreendeu os autores foi o resto: o efeito **aumentava** com a série escolar, em vez de sumir [@braithwaite2016].

```svg alt="Duas expressões iguais com espaços diferentes. O olho agrupa 6 e 8 na primeira e 8 e 2 na segunda. O Python agrupa 8 e 2 nas duas e mostra 10.0" legenda="O traço de cima é o que o olho junta. O de baixo é o que o Python junta. Na primeira linha eles discordam; na segunda, concordam."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#17202c"/><path d="M14 142H386" stroke="#33445a" stroke-width="2"/><g><path d="M22 42q20-20 40 0q-20 20-40 0z" fill="#f3ead2"/><circle class="move" cx="42" cy="42" r="8" fill="#17202c"><animate attributeName="cx" values="38;46;38" dur="2.6s" repeatCount="indefinite"/></circle><rect x="24" y="92" width="36" height="26" rx="3" fill="#0a0e12" stroke="#c084fc" stroke-width="2.5"/><path d="M18 124h48" stroke="#c084fc" stroke-width="4"/><path d="M22 176q20-20 40 0q-20 20-40 0z" fill="#f3ead2"/><circle class="move" cx="42" cy="176" r="8" fill="#17202c"><animate attributeName="cx" values="38;46;38" dur="2.6s" repeatCount="indefinite"/></circle><rect x="24" y="226" width="36" height="26" rx="3" fill="#0a0e12" stroke="#c084fc" stroke-width="2.5"/><path d="M18 258h48" stroke="#c084fc" stroke-width="4"/></g><g font-family="monospace" font-size="32" font-weight="700" fill="#e6edf3"><text x="96" y="86">6+8</text><text x="196" y="86">/</text><text x="256" y="86">2</text><text x="96" y="220">6</text><text x="146" y="220">+</text><text x="204" y="220">8/2</text></g><g fill="none" stroke-width="4"><path d="M96 54V46H154V54" stroke="#facc15"/><path d="M136 98V106H274V98" stroke="#c084fc"/><path d="M204 188V180H262V188" stroke="#facc15"/><path d="M204 232V240H262V232" stroke="#c084fc"/></g><g font-family="monospace" font-size="22" font-weight="700" fill="#34d399"><text x="318" y="86">10.0</text><text x="318" y="220">10.0</text></g><g font-size="15"><text x="300" y="44" fill="#fb8b8b">discordam</text><text x="300" y="178" fill="#34d399">concordam</text></g></svg>
```

Use isso a seu favor. Escreva os espaços do jeito que a conta é lida: `6 + 8/2`. E, quando quiser a soma primeiro, use os parênteses, que valem para os dois leitores, você e a máquina.

# rodar
## Toda conta vira uma árvore antes de ser feita
Antes de calcular, o Python transforma a linha em um desenho com galhos, chamado **árvore da expressão**. O sinal que manda por último fica no alto. Os que são atendidos primeiro ficam embaixo. Depois ele resolve de baixo para cima.

```svg alt="Duas árvores. Em 2 + 3 * 5, a multiplicação fica embaixo e o resultado é 17. Em (2 + 3) * 5, a soma fica embaixo e o resultado é 25, que são cinco sacos de 5 quilos" legenda="Leia de baixo para cima. O sinal do alto é o último a ser atendido. Os cinco sacos do lado direito mostram qual árvore combina com a prateleira."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><path d="M200 14V316" stroke="#33445a" stroke-width="2"/><g font-family="monospace" font-size="19" font-weight="700" text-anchor="middle"><text x="100" y="32" fill="#fb8b8b">2 + 3 * 5</text><text x="300" y="32" fill="#34d399">(2 + 3) * 5</text></g><g fill="none" stroke="#a9b7c6" stroke-width="3"><path d="M100 96L48 148M100 96L136 148M136 166L104 216M136 166L170 216"/><path d="M300 96L352 148M300 96L264 148M264 166L230 216M264 166L298 216"/></g><g stroke-width="3"><circle cx="100" cy="82" r="24" fill="#12304f" stroke="#6aaeff"/><circle cx="300" cy="82" r="24" fill="#322a46" stroke="#c084fc"/><circle cx="136" cy="162" r="22" fill="#322a46" stroke="#c084fc"/><circle cx="264" cy="162" r="22" fill="#12304f" stroke="#6aaeff"/></g><g fill="#17202c" stroke="#facc15" stroke-width="2.5"><rect x="30" y="146" width="36" height="34" rx="6"/><rect x="86" y="214" width="36" height="34" rx="6"/><rect x="152" y="214" width="36" height="34" rx="6"/><rect x="334" y="146" width="36" height="34" rx="6"/><rect x="212" y="214" width="36" height="34" rx="6"/><rect x="280" y="214" width="36" height="34" rx="6"/></g><g font-family="monospace" font-size="22" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="100" y="90">+</text><text x="300" y="91">*</text><text x="136" y="171">*</text><text x="264" y="170">+</text><text x="48" y="170">2</text><text x="104" y="238">3</text><text x="170" y="238">5</text><text x="352" y="170">5</text><text x="230" y="238">2</text><text x="298" y="238">3</text></g><g font-size="20" font-weight="700" text-anchor="middle"><text x="60" y="78" fill="#fb8b8b">17</text><text x="342" y="78" fill="#34d399">25</text></g><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="100" y="286">soma sacos com quilos</text></g><path d="M212 276q-4 26 2 34h26q6-8 2-34l-6-4h-18z" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><path d="M218 272h18" stroke="#c9a86a" stroke-width="4"/><text x="227" y="301" text-anchor="middle" font-size="15" font-weight="700" fill="#14181d">5</text><path d="M248 276q-4 26 2 34h26q6-8 2-34l-6-4h-18z" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><path d="M254 272h18" stroke="#c9a86a" stroke-width="4"/><text x="263" y="301" text-anchor="middle" font-size="15" font-weight="700" fill="#14181d">5</text><path d="M284 276q-4 26 2 34h26q6-8 2-34l-6-4h-18z" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><path d="M290 272h18" stroke="#c9a86a" stroke-width="4"/><text x="299" y="301" text-anchor="middle" font-size="15" font-weight="700" fill="#14181d">5</text><path d="M320 276q-4 26 2 34h26q6-8 2-34l-6-4h-18z" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><path d="M326 272h18" stroke="#c9a86a" stroke-width="4"/><text x="335" y="301" text-anchor="middle" font-size="15" font-weight="700" fill="#14181d">5</text><path d="M356 276q-4 26 2 34h26q6-8 2-34l-6-4h-18z" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><path d="M362 272h18" stroke="#c9a86a" stroke-width="4"/><text x="371" y="301" text-anchor="middle" font-size="15" font-weight="700" fill="#14181d">5</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M170 216L136 166L100 96"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M298 216L264 166L300 96"/></circle></svg>
```

As duas árvores têm os mesmos números e os mesmos sinais. Só o formato muda, e com ele o resultado. Os parênteses servem para isso: escolher a árvore. Depois que ela existe, eles somem.

Quando uma conta comprida confundir você, desenhe a árvore no papel. Comece pelo sinal que é atendido por último e pergunte: o que há à esquerda dele, e o que há à direita?

## O menos na frente é um sinal também
Este resultado incomoda muita gente:

```python rodar
print(-(3**2))
print((-3) ** 2)
```

A potência vem antes do sinal de menos. A primeira linha calcula 3 ao quadrado, 9, e só depois troca o sinal. A segunda eleva o próprio -3. A documentação registra a regra e também a exceção: o menos que está à **direita** da potência é atendido antes, e por isso `2 ** -1` dá 0.5 [@pyexpr, seção 6.17].

Você não precisa decorar. Precisa desconfiar. Menos e potência na mesma linha pedem parênteses.

## O resto é um relógio
`%` faz mais do que achar sobras. Ele dá voltas. São 22 horas, e você quer saber que horas serão daqui a 8. A soma dá 30, e o relógio não tem 30:

```python rodar
print((22 + 8) % 24)
print((22 + 8) // 24)
```

A primeira linha diz a hora, 6. A segunda diz quantas vezes a meia-noite passou, 1. É amanhã.

```svg alt="Mostrador de 24 horas. O ponteiro sai de 22, passa pela meia-noite e para em 6. Ao lado, resto 6 e uma volta" legenda="O arco amarelo são as 8 horas somadas. Ele cruza o zero uma vez: esse é o `//`. Onde ele para é o `%`."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#17202c"/><circle cx="140" cy="148" r="112" fill="#0f1419" stroke="#6aaeff" stroke-width="5"/><path d="M140.0 50.0L140.0 40.0" stroke="#a9b7c6" stroke-width="4"/><path d="M165.4 53.3L168.0 43.7" stroke="#a9b7c6" stroke-width="2"/><path d="M189.0 63.1L194.0 54.5" stroke="#a9b7c6" stroke-width="2"/><path d="M209.3 78.7L216.4 71.6" stroke="#a9b7c6" stroke-width="2"/><path d="M224.9 99.0L233.5 94.0" stroke="#a9b7c6" stroke-width="2"/><path d="M234.7 122.6L244.3 120.0" stroke="#a9b7c6" stroke-width="2"/><path d="M238.0 148.0L248.0 148.0" stroke="#a9b7c6" stroke-width="4"/><path d="M234.7 173.4L244.3 176.0" stroke="#a9b7c6" stroke-width="2"/><path d="M224.9 197.0L233.5 202.0" stroke="#a9b7c6" stroke-width="2"/><path d="M209.3 217.3L216.4 224.4" stroke="#a9b7c6" stroke-width="2"/><path d="M189.0 232.9L194.0 241.5" stroke="#a9b7c6" stroke-width="2"/><path d="M165.4 242.7L168.0 252.3" stroke="#a9b7c6" stroke-width="2"/><path d="M140.0 246.0L140.0 256.0" stroke="#a9b7c6" stroke-width="4"/><path d="M114.6 242.7L112.0 252.3" stroke="#a9b7c6" stroke-width="2"/><path d="M91.0 232.9L86.0 241.5" stroke="#a9b7c6" stroke-width="2"/><path d="M70.7 217.3L63.6 224.4" stroke="#a9b7c6" stroke-width="2"/><path d="M55.1 197.0L46.5 202.0" stroke="#a9b7c6" stroke-width="2"/><path d="M45.3 173.4L35.7 176.0" stroke="#a9b7c6" stroke-width="2"/><path d="M42.0 148.0L32.0 148.0" stroke="#a9b7c6" stroke-width="4"/><path d="M45.3 122.6L35.7 120.0" stroke="#a9b7c6" stroke-width="2"/><path d="M55.1 99.0L46.5 94.0" stroke="#a9b7c6" stroke-width="2"/><path d="M70.7 78.7L63.6 71.6" stroke="#a9b7c6" stroke-width="2"/><path d="M91.0 63.1L86.0 54.5" stroke="#a9b7c6" stroke-width="2"/><path d="M114.6 53.3L112.0 43.7" stroke="#a9b7c6" stroke-width="2"/><g font-size="16" fill="#e6edf3" font-weight="700"><text x="140.0" y="74.0" text-anchor="middle">0</text><text x="196.6" y="97.4" text-anchor="middle">3</text><text x="220.0" y="154.0" text-anchor="middle">6</text><text x="196.6" y="210.6" text-anchor="middle">9</text><text x="140.0" y="234.0" text-anchor="middle">12</text><text x="83.4" y="210.6" text-anchor="middle">15</text><text x="60.0" y="154.0" text-anchor="middle">18</text><text x="83.4" y="97.4" text-anchor="middle">21</text></g><path d="M110.0 96.0A60 60 0 0 1 200.0 148.0" fill="none" stroke="#facc15" stroke-width="7" stroke-linecap="round"/><g class="move"><path d="M140 148V96" stroke="#f472b6" stroke-width="6" stroke-linecap="round" transform="rotate(90 140 148)"/><animateTransform attributeName="transform" type="rotate" values="-120 140 148;0 140 148;0 140 148" keyTimes="0;0.7;1" dur="4s" repeatCount="indefinite"/></g><circle cx="140" cy="148" r="8" fill="#f472b6"/><path d="M286 34a22 22 0 1 0 20 32a18 18 0 1 1-20-32z" fill="#facc15"/><g><circle cx="346" cy="54" r="14" fill="#facc15"/><path d="M346 30v6M346 72v6M322 54h6M364 54h6" stroke="#facc15" stroke-width="3"/></g><g><text x="270" y="122" font-size="16" fill="#e6edf3">22 + 8 = 30</text><text x="270" y="164" font-size="18" font-weight="700" fill="#f472b6" font-family="monospace">% 24 = 6</text><text x="270" y="184" font-size="15" fill="#a9b7c6">a hora</text><text x="270" y="224" font-size="18" font-weight="700" fill="#facc15" font-family="monospace">// 24 = 1</text><text x="270" y="244" font-size="15" fill="#a9b7c6">é amanhã</text></g></svg>
```

Tudo o que se repete em ciclo cabe nessa ideia: dias da semana (`% 7`), meses (`% 12`), escala de quem lava a louça em uma casa de quatro pessoas (`% 4`). Repare que os parênteses fazem falta. Sem eles, `22 + 8 % 24` calcula o resto primeiro e mostra 30.

## O resto também vigia quem digita
Muitos números do dia a dia terminam com um algarismo de controle. Ele não identifica nada. Serve para o computador perceber que alguém digitou errado. Vamos inventar um, bem simplificado, para ver a ideia. A carteirinha de um clube tem três algarismos, e o quarto é o resto da soma por 10:

```python rodar
print((4 + 7 + 2) % 10)
print((4 + 1 + 2) % 10)
print((7 + 4 + 2) % 10)
```

A carteirinha 472 ganha o controle 3 e vira 4723. Se alguém trocar o 7 por 1, a segunda linha dá 7, que não bate com o 3, e o programa avisa. Mas a terceira linha mostra um furo. Trocar dois vizinhos de lugar, um engano comum de quem digita depressa, não muda a soma. O controle continua 3.

Dá para melhorar dando pesos diferentes às posições. Aqui o do meio vale 3 vezes:

```python rodar
print((4 + 7 * 3 + 2) % 10)
print((7 + 4 * 3 + 2) % 10)
```

Agora a troca aparece: 7 contra 1. Ainda passa alguma coisa. Se os dois vizinhos trocados tiverem diferença de 5, como 2 e 7, o controle sai igual. Tente provar com lápis: a troca muda a soma em 2 vezes a diferença, e 2 vezes 5 é 10, que some no resto.

O que essa brincadeira ensina vale para qualquer conferência. Ela pega alguns erros, e não todos. Saber **quais ela deixa passar** faz parte de usá-la com honestidade.

# linhas
## Quociente e resto existem sempre, e são únicos
Por que podemos confiar em `//` e `%`? Porque a dupla é a única possível. Vale provar, e a prova cabe em poucas linhas.

::: teorema Divisão com resto
Seja $a$ um inteiro qualquer e $b$ um inteiro maior que zero. Existe um único par de inteiros $q$ e $r$ com $a = q \times b + r$ e $0 \le r < b$.
:::

::: demonstracao
*Existe.* Olhe os múltiplos de $b$: ..., $-2b$, $-b$, $0$, $b$, $2b$, ... Eles estão espalhados na reta, um a cada $b$ passos. Pegue o maior que não passa de $a$ e chame de $q \times b$. Seja $r = a - q \times b$. Como $q \times b$ não passa de $a$, $r$ é zero ou mais. Como o múltiplo seguinte já passa, $r$ é menor que $b$.

*É único.* Suponha dois pares, $q, r$ e $q', r'$. Então $(q - q') \times b = r' - r$. O lado direito é a diferença de dois números entre $0$ e $b - 1$, então está entre $-(b-1)$ e $b-1$. O lado esquerdo é múltiplo de $b$. O único múltiplo de $b$ nessa faixa é zero. Logo $q = q'$ e $r = r'$. $\blacksquare$
:::

O teorema também entrega um teste de graça. Em qualquer programa seu, `q * b + r` tem de devolver o número do começo. Foi o que você fez no desafio dos 130 minutos. O Python garante essa igualdade para inteiros [@pyexpr, seção 6.7].

## Com números negativos, o Python anda para baixo
Quanto é -7 dividido por 2, em partes inteiras? A conta exata é -3,5. Há dois inteiros vizinhos: -3 e -4. O teorema escolhe por nós. Se o resto não pode ser negativo, o quociente tem de ser -4, e sobra 1.

```python rodar
print(-7 // 2, -7 % 2)
print(int(-7 / 2))
```

A segunda linha corta os decimais e dá -3, o caminho que muitas linguagens escolheram. Com o corte, o resto seria -1.

```svg alt="Termômetro deitado de -5 a 0 com o ponto -3,5. A seta do Python vai para a esquerda até -4. A seta do corte vai para a direita até -3" legenda="O ponto amarelo é a conta exata. O Python desce para o inteiro de baixo. Quem corta os decimais anda em direção ao zero."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><rect x="30" y="112" width="340" height="16" rx="8" fill="#e6edf3"/><circle cx="34" cy="120" r="20" fill="#6aaeff"/><rect x="34" y="115" width="104" height="10" fill="#6aaeff"/><g stroke="#e6edf3" stroke-width="3"><path d="M78 128V142M134 128V142M190 128V142M246 128V142M302 128V142M358 128V142"/></g><g font-size="18" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="78" y="166">-5</text><text x="134" y="166">-4</text><text x="190" y="166">-3</text><text x="246" y="166">-2</text><text x="302" y="166">-1</text><text x="358" y="166">0</text></g><circle cx="162" cy="120" r="9" fill="#facc15"/><text x="162" y="98" text-anchor="middle" font-size="17" font-weight="700" fill="#facc15">-3,5</text><g fill="none" stroke-width="4"><path d="M160 74Q146 52 134 76" stroke="#34d399"/><path d="M164 176Q178 212 190 180" stroke="#fb8b8b"/></g><path d="M127 70l6 14 9-11z" fill="#34d399"/><path d="M183 184l9-13 5 15z" fill="#fb8b8b"/><g font-size="17" font-weight="700"><text x="16" y="42" fill="#34d399">Python, //: desce para -4</text><text x="208" y="214" fill="#fb8b8b">cortar: vai para -3</text></g><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.2s" repeatCount="indefinite" path="M160 74Q146 52 134 76"/></circle><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.2s" repeatCount="indefinite" path="M164 176Q178 212 190 180"/></circle></svg>
```

Quem tem razão? Raymond Boute comparou as definições usadas em linguagens de programação. Ele lembra que, para números positivos, todas concordam. A discussão só existe quando aparece um sinal de menos. Aí ele defende as que arredondam para baixo, como a do Python, e uma terceira, em que o resto nunca é negativo nem quando o divisor é [@boute1992].

O Python dá o próprio motivo com um relógio: se agora são 10 horas, que horas eram 200 horas atrás? `-190 % 12` responde 2, que é uma hora de verdade [@pyfaq]. Um resto negativo não apontaria para lugar nenhum do mostrador.

A lição prática: se um programa seu for traduzido para outra linguagem, teste com um número negativo. A conta pode mudar sem que uma letra pareça diferente.

## Dividir cedo demais joga fora o que você ia usar
`//` descarta a sobra. Se ainda há conta pela frente, o que foi jogado fora não volta. Uma receita para 4 pessoas leva 3 xícaras de farinha. Quantas para 10 pessoas?

```python rodar
print(3 // 4 * 10)
print(3 * 10 // 4)
print(3 * 10 / 4)
```

A primeira linha manda fazer o bolo sem farinha. 3 dividido por 4, em partes inteiras, é zero, e zero vezes 10 continua zero. A segunda multiplica antes e dá 7. A terceira diz a verdade inteira: 7,5.

**Multiplique primeiro, divida por último, e só então decida se corta.**

## Uma conta comprida fica melhor em pedaços com nome
Parênteses resolvem a ordem. Eles não contam a história. Compare duas formas de calcular quanto cada pessoa paga em um passeio de barco, em reais inteiros:

```python rodar
print((600 + 14 * 20 + 40) // 14)

barco = 600
almoco = 14 * 20
gelo = 40
total = barco + almoco + gelo
print(total)
print(total // 14, total % 14)
```

As duas chegam a 65. Na primeira, para conferir, você precisa refazer tudo. Na segunda, cada linha tem uma pergunta que outra pessoa consegue responder: o barco custa 600? O almoço é 20 por pessoa? E a última linha mostra uma coisa que a primeira escondeu: sobram 10 reais sem dono. Se todos pagarem 65, faltam 10 para fechar a conta.

Uma regra que ajuda: se você precisa contar parênteses com o dedo, a linha está pedindo um nome.

# quebre
## Na segunda, a calculadora tinha razão
Ravi é estagiário de informática na secretaria de uma escola. Idália cozinha lá há 22 anos. As pessoas, a escola e os números desta história são inventados. Ravi fez um programa para o estoque da cozinha, e na segunda-feira foi mostrar.

Havia 2 sacos de arroz na prateleira e chegaram mais 3. Cada saco tem 5 quilos.

```python rodar
arroz_kg = 2 + 3 * 5
print(arroz_kg)
```

Idália pegou a calculadora de bolso e apertou 2, mais, 3, vezes, 5, igual. Deu 25.

"A sua calculadora está errada", disse Ravi. "A multiplicação vem primeiro. É regra."

Ela apontou para a prateleira. "São cinco sacos. Cinco vezes cinco."

A regra que ele citou existe. Só que ele escreveu uma conta que não era a da prateleira. Muitas calculadoras simples fazem cada operação na hora em que você aperta a tecla seguinte: somam 2 e 3, e só depois multiplicam. Por acaso, era o que a prateleira pedia. Ravi ficou vermelho, pôs os parênteses, e a notícia correu: a calculadora da Idália ganhou do computador.

## Na quinta, ninguém discutiu
Na quinta, havia um pote aberto com 5 quilos e chegaram 4 sacos de 5. Para o almoço de sexta, com 450 pratos, a cozinha usa 30 quilos.

Idália apertou 5, mais, 4, vezes, 5. Deu 45. O programa de Ravi mostrou 25. Ele viu a diferença. Lembrou da segunda-feira, do rosto quente, e disse: "Deve ser o programa de novo". Ninguém pediu mais arroz.

```svg alt="Quadro de dois dias. Segunda, prateleira 25: programa 17, errado, e calculadora 25, certa. Quinta, prateleira 25: programa 25, certo, e calculadora 45, errada" legenda="Compare cada aparelho com a prateleira, e não um com o outro. Cada um acerta em um dia e erra no outro."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#17202c"/><g font-size="16" fill="#a9b7c6" text-anchor="middle"><text x="74" y="28">prateleira</text><text x="206" y="28">programa</text><text x="330" y="28">calculadora</text></g><g font-size="17" font-weight="700" fill="#e6edf3"><text x="16" y="58">Segunda</text><text x="16" y="186">Quinta</text></g><path d="M12 160H388" stroke="#33445a" stroke-width="2"/><path d="M14 122H134M14 252H134" stroke="#8a5a35" stroke-width="8"/><rect x="18" y="82" width="20" height="36" rx="5" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><rect x="41" y="82" width="20" height="36" rx="5" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><rect x="64" y="82" width="20" height="36" rx="5" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><rect x="87" y="82" width="20" height="36" rx="5" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><rect x="110" y="82" width="20" height="36" rx="5" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><rect x="18" y="220" width="22" height="28" rx="3" fill="#6aaeff"/><rect x="16" y="214" width="26" height="7" fill="#e6edf3"/><rect x="48" y="212" width="19" height="36" rx="5" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><rect x="70" y="212" width="19" height="36" rx="5" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><rect x="92" y="212" width="19" height="36" rx="5" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><rect x="114" y="212" width="19" height="36" rx="5" fill="#f3ead2" stroke="#c9a86a" stroke-width="2"/><g font-size="17" font-weight="700" fill="#facc15" text-anchor="middle"><text x="74" y="146">25 kg</text><text x="74" y="280">25 kg</text></g><rect x="172" y="64" width="66" height="46" rx="4" fill="#0a0e12" stroke="#fb8b8b" stroke-width="3"/><text x="205" y="95" text-anchor="middle" font-family="monospace" font-size="20" font-weight="700" fill="#e6edf3">17</text><path d="M166 118h78" stroke="#fb8b8b" stroke-width="7" stroke-linecap="round"/><rect x="302" y="46" width="58" height="70" rx="7" fill="#5b6b80" stroke="#34d399" stroke-width="3"/><rect x="309" y="53" width="44" height="22" rx="3" fill="#c9f2d8"/><text x="350" y="70" text-anchor="end" font-family="monospace" font-size="17" font-weight="700" fill="#14181d">25</text><path d="M311 86h40M311 96h40M311 106h40" stroke="#e6edf3" stroke-width="5" stroke-dasharray="7 4"/><rect x="172" y="194" width="66" height="46" rx="4" fill="#0a0e12" stroke="#34d399" stroke-width="3"/><text x="205" y="225" text-anchor="middle" font-family="monospace" font-size="20" font-weight="700" fill="#e6edf3">25</text><path d="M166 248h78" stroke="#34d399" stroke-width="7" stroke-linecap="round"/><rect x="302" y="178" width="58" height="70" rx="7" fill="#5b6b80" stroke="#fb8b8b" stroke-width="3"/><rect x="309" y="185" width="44" height="22" rx="3" fill="#c9f2d8"/><text x="350" y="202" text-anchor="end" font-family="monospace" font-size="17" font-weight="700" fill="#14181d">45</text><path d="M311 218h40M311 228h40M311 238h40" stroke="#e6edf3" stroke-width="5" stroke-dasharray="7 4"/><g font-size="16" font-weight="700" text-anchor="middle"><text x="205" y="146" fill="#fb8b8b">✗ errou</text><text x="331" y="142" fill="#34d399">✓ acertou</text><text x="205" y="280" fill="#34d399">✓ acertou</text><text x="331" y="276" fill="#fb8b8b">✗ errou</text></g><rect class="move" x="143" y="38" width="126" height="116" rx="10" fill="none" stroke="#facc15" stroke-width="2.5"><animateTransform attributeName="transform" type="translate" values="0 0;125 0;125 128;0 128;0 0" dur="8s" repeatCount="indefinite"/></rect></svg>
```

Na sexta, o arroz acabou no prato 375. Os outros 75 comeram macarrão. Não foi uma tragédia. Mas duas turmas reclamaram, e a direção quis saber quem tinha feito a conta.

Olhe para os dois dias juntos. Cada ferramenta acertou uma vez e errou uma vez, e nenhuma das duas estava quebrada. O programa segue o acordo da matemática. A calculadora segue a ordem dos dedos. **O que faltou nos dois dias foi a mesma frase: o que está sendo somado com o quê?**

E olhe para o que aconteceu entre as pessoas. Na segunda, Ravi usou uma regra para encerrar a conversa. Na quinta, usou o erro de segunda para não começar outra. Nos dois casos ele deixou de olhar para a prateleira. A vergonha tinha virado um método de decidir quem estava certo.

## Sacos não se somam com quilos
O gesto que os dois combinaram depois não depende de quem tem razão. Antes de apertar qualquer tecla, dizer a conta com as unidades:

- Segunda: "2 **sacos** mais 3 **sacos**, vezes 5 quilos por saco". Escrita com cuidado: `(2 + 3) * 5`.
- Quinta: "5 **quilos** do pote, mais 4 sacos vezes 5 quilos por saco". Escrita: `5 + 4 * 5`.

Agora volte à linha errada de segunda, `2 + 3 * 5`. Pela regra, ela soma 2 com 15. O 2 são sacos. O 15 são quilos. **Só se somam coisas da mesma unidade.** Essa verificação acha o erro sem calcular nada, e Idália sabe fazê-la melhor do que qualquer estagiário.

Isso teve custo. A conferência em voz alta leva uns três minutos por dia, na hora em que a cozinha tem menos tempo, e Idália avisou que nos dias de feijoada não ia dar. Combinaram que nesses dias a conta seria feita na véspera.

Quando ela levou o caso à direção, disse "nós erramos a conta de quinta". Ravi podia ter ficado calado, porque o número dele estava certo. Disse que tinha visto a diferença e não falou. Foi a parte mais difícil da semana dele, e a que mais mudou as seguintes.

## O mesmo tropeço, contado em envios
O erro da média que você viu na primeira passada está em um catálogo da Universidade de São Paulo, feito com programas de estudantes. A fórmula escrita sem os parênteses necessários aparece entre os erros que se repetem. Uma das pessoas cometeu esse erro no primeiro envio e só o consertou no décimo segundo [@bosse2021, p. 37 e 38].

Doze envios para um par de parênteses. Não por falta de capacidade: a tela não dizia onde estava o problema. Quem calcula a média de 6 e 8 na cabeça antes de rodar sabe que 10 não serve, e já tem por onde começar.

## Dividir por zero avisa, e isso é uma gentileza
```python rodar falha
pratos = 0
arroz_kg = 25
print(arroz_kg / pratos)
```

A mensagem se chama `ZeroDivisionError`. Ela aparece com `/`, `//` e `%`. Depois de tantos erros calados nesta aula, note a diferença: este para o programa e diz a linha. Quase sempre quer dizer que faltou um dado, e não que a conta está errada.

# agora
## Com um assistente de IA
Peça a um assistente "calcule 2 mais 3 vezes 5" e ele provavelmente responderá 17, seguindo o acordo. Ele não viu a prateleira. Dê a ele as coisas, e não os números soltos:

"Tenho 2 sacos de arroz e chegaram mais 3. Cada saco tem 5 kg. Escreva em Python o total em quilos. Dê nomes às variáveis com a unidade e explique, em uma frase, o que cada soma está somando."

Confira a frase antes do código. Se ela disser que somou sacos com quilos, você achou o erro sem ler uma linha de Python. Uma tarefa que vale fazer você, por enquanto: colocar os parênteses. É ali que está a decisão.

## Exercícios
::: exercicio Prever quatro contas
Escreva o resultado de cada linha antes de rodar: `20 - 4 * 3`, `(20 - 4) * 3`, `20 / 4 * 5`, `17 % 5 + 1`.
:::
::: solucao
```python rodar
print(20 - 4 * 3)
print((20 - 4) * 3)
print(20 / 4 * 5)
print(17 % 5 + 1)
```

A terceira é a que mais engana: divide primeiro, porque a divisão está à esquerda, e sai 25.0, com o ponto do `/`. Na última, o resto vem antes da soma: 2 mais 1.
:::

::: exercicio Só com unidades
Sem calcular, diga qual destas contas está errada e por quê. (a) `3 * 12 + 4`, para 3 caixas de 12 ovos e 4 ovos soltos. (b) `3 + 4 * 12`, para 3 caixas e mais 4 caixas de 12 ovos.
:::
::: solucao
A (b). Pela regra, ela soma 3 caixas com 48 ovos, e caixas não se somam com ovos. O certo é `(3 + 4) * 12`, que dá 84 ovos. Na (a), as duas parcelas são ovos: 36 e 4, total 40.
:::

::: exercicio Horas, minutos e segundos
Um filme tem 5000 segundos. Escreva um programa que mostre horas, minutos e segundos, e uma linha que confira o resultado.
:::
::: solucao
```python rodar
total = 5000
horas = total // 3600
resto = total % 3600
minutos = resto // 60
segundos = resto % 60
print(horas, minutos, segundos)
print(horas * 3600 + minutos * 60 + segundos)
```

Uma hora, 23 minutos e 20 segundos. O nome `resto` guarda o que ainda falta repartir. A última linha é o teorema da divisão usado como teste.
:::

::: exercicio O dia que caiu na segunda
Hoje é quarta-feira. Que dia da semana será daqui a 100 dias? Numere os dias de 0 (domingo) a 6 (sábado) e use uma conta só.
:::
::: solucao
Quarta é 3. A conta é `(3 + 100) % 7`, que dá 5: sexta-feira. Sem os parênteses, `3 + 100 % 7` também dá 5, e aqui a coincidência é perigosa. Teste com sábado, que é 6: com parênteses dá 1, segunda-feira. Sem eles dá 8, e não há dia 8.

```python rodar
print((3 + 100) % 7, 3 + 100 % 7)
print((6 + 100) % 7, 6 + 100 % 7)
```
:::

::: exercicio Discordar sem encerrar a conversa
O seu programa diz 25, e a planilha de Célia, que faz o pedido há dez anos, diz 45. O pedido sai em uma hora. Escreva a mensagem para ela, em até quatro frases.
:::
::: solucao
Uma versão: "Célia, deu diferença: o meu dá 25 kg, e a sua planilha dá 45. Eu somei 5 kg do pote com 4 sacos de 5 kg. Você me diz o que entrou na sua conta? O pedido sai às 11h, e com 25 vai faltar arroz na sexta."

**Correção, de 0 a 5.** Mostra os dois números lado a lado (1). Diz com que unidades fez a conta (1). Pergunta pela conta dela sem dizer que está errada (1). Diz o prazo e o que acontece se ninguém decidir (2). "A multiplicação vem primeiro" sozinha ganha zero: é verdade, e não ajuda Célia a achar nada.
:::

::: exercicio Quantas caixas para todos
Prove que, para inteiros $a \ge 0$ e $b > 0$, a conta `(a + b - 1) // b` dá o número de caixas de tamanho $b$ necessárias para guardar $a$ ovos.
:::
::: solucao
Escreva $a = q \times b + r$, com $0 \le r < b$.

Se $r = 0$, são necessárias $q$ caixas. A conta fica $(q \times b + b - 1)$ dividido por $b$. Como $b - 1$ é menor que $b$, a parte inteira é $q$. Certo.

Se $r \ge 1$, são necessárias $q + 1$ caixas. A conta fica $q \times b + b + (r - 1) = (q + 1) \times b + (r - 1)$. Como $r - 1$ está entre $0$ e $b - 2$, a parte inteira é $q + 1$. Certo.

Teste com 40 e 12: `(40 + 11) // 12` é 51 dividido por 12, em partes inteiras, 4. Com 36, dá 3.
:::

## Um estudo pequeno que você pode fazer
Pergunta: dizer as unidades em voz alta ajuda a escrever a conta certa? Junte colegas que aceitem participar. Prepare oito situações como a do arroz. Metade das pessoas, por sorteio, escreve primeiro a frase com unidades e depois a conta. A outra metade escreve a conta e depois revisa, para gastar um tempo parecido. Conte as contas certas. Com poucas pessoas, o resultado serve para melhorar a sua aula ou a sua equipe, e não para afirmar algo sobre todo mundo. Escreva essa frase no alto do relatório antes de começar.

# lembrar
## O que está firme e o que não está
**Firme.** A tabela de precedência é a da documentação do Python, e o teorema da divisão está provado acima.

**Bem apoiado, com limite.** O hábito de ler da esquerda para a direita e o efeito do espaço aparecem em estudos diferentes, em mais de um país. Quase todos são com crianças e adolescentes fazendo contas de matemática. Não encontramos, nesta busca, um estudo assim com adultos aprendendo Python. O de Landy e Goldstone, lemos só no resumo.

**Contra a intuição.** Pôr parênteses a mais ajuda quem lê, dizem muitos professores e muitos programadores. Um experimento sueco com 169 estudantes de 12 e 13 anos, contado por Naddor, ensinou a regra com e sem parênteses extras e não achou diferença significativa entre os grupos [@naddor2020, p. 16 a 18]. Isso é sobre *aprender a regra*. Para *mostrar a intenção* a quem vai ler o seu código, continuamos recomendando, e isso é opinião nossa.

## Um degrau acima
Esta aula faz crescer a sua **autonomia** e a sua relação com **gente**. Você passa a ter um jeito de conferir que não depende de quem fala mais alto.

Quem está um degrau acima teria olhado para a quinta-feira, e não para a segunda. O erro de segunda foi achado em um minuto. O de quinta passou porque uma pessoa viu dois números diferentes e achou mais seguro ficar quieta. E quem dirige a escola notaria que perguntou "quem fez a conta?", quando a pergunta que evita a próxima sexta é "quem viu a diferença, e o que faria falar mais cedo?".

## Na próxima semana
- **Segunda, 10 minutos.** Pegue três contas de um programa seu e diga cada uma com as unidades.
- **Quarta, 5 minutos.** Aperte 2 + 3 × 5 na calculadora do seu celular e em uma de bolso, se achar uma. Anote o que cada uma faz.
- **Sexta, 10 minutos.** Na primeira vez em que dois números não baterem, escreva a mensagem do exercício 5, mesmo que ache que o errado é você.

De memória: por que `2 + 3 * 5` está errado para cinco sacos, sem precisar calcular?
