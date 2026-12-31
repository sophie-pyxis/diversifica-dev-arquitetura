# ideia
## A mensagem é uma pista, e não uma sentença
Você já sabe achar três coisas em uma mensagem de erro: o tipo, a linha e a causa. Esta parte longa trata do que vem depois. O que fazer quando a mensagem aponta um lugar e o defeito está em outro? E o que fazer com a vontade de fechar a janela vermelha?

Em uma frase: a mensagem diz com exatidão **onde o Python parou** e **por que ele não conseguiu continuar**. O que você queria escrever, ele não sabe. Essa parte é sua.

::: definicao Erro e mensagem de erro
O **erro** é a diferença entre o que o programa faz e o que você queria. A **mensagem de erro** é o relato que o Python escreve quando não consegue ler ou executar uma linha. Há erro sem mensagem: o programa roda até o fim e mostra a coisa errada.
:::

Guarde a segunda metade da definição. Ela vai aparecer na história desta aula, em um telão, na frente de duas torcidas.

## O Python tem dois momentos para reclamar
Quando você manda rodar um arquivo, acontecem duas coisas, nesta ordem.

1. O Python lê o arquivo **inteiro** e confere se as frases estão bem formadas. Se achar uma malformada, ele para aqui, e nenhuma linha roda. A família desses erros se chama `SyntaxError`. Sintaxe é a regra de montar frases.
2. Com o arquivo aprovado, ele executa as linhas, uma por uma. Um problema neste momento se chama **exceção** [@pytutorial, seção 8.2]. As linhas de cima já aconteceram. As de baixo não vão acontecer.

```svg alt="O arquivo passa por uma conferência. Se estiver mal escrito, sai SyntaxError e nada roda. Se estiver bem escrito, o Python roda linha a linha, e pode parar em uma exceção ou chegar ao fim" legenda="Desça pelo meio. Cada desvio é um lugar onde o programa pode parar. Chegar ao fim ainda pede uma conferência da tela."
<svg viewBox="0 0 400 432" font-family="system-ui"><rect width="400" height="432" fill="#0f1419"/><rect x="60" y="14" width="280" height="46" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(72 25) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="108" y="43" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">O seu arquivo</text><path d="M200 60L200 79" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 88L194 77L206 77z" fill="#b9c5d2"/><rect x="60" y="92" width="280" height="62" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(72 110) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /></g><text x="108" y="118" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Confere tudo</text><text x="108" y="140" font-size="15" text-anchor="start" fill="#b9c5d2">antes de rodar</text><path d="M200 154L200 243" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M200 252L194 241L206 241z" fill="#34d399"/><text x="212" y="186" font-size="15" text-anchor="start" fill="#34d399">está bem escrito</text><path d="M90 154L90 187" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M90 196L84 185L96 185z" fill="#fb8b8b"/><rect x="14" y="200" width="160" height="44" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(22 210) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="52" y="227" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">SyntaxError</text><rect x="60" y="256" width="280" height="62" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(72 274) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7l5 5l-5 5" /><path d="M12 19l7 0" /></g><text x="108" y="282" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Roda linha a linha</text><text x="108" y="304" font-size="15" text-anchor="start" fill="#b9c5d2">de cima para baixo</text><path d="M120 318L120 343" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M120 352L114 341L126 341z" fill="#facc15"/><path d="M290 318L290 343" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M290 352L284 341L296 341z" fill="#34d399"/><rect x="14" y="356" width="196" height="62" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(22 374) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="52" y="382" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Exceção</text><text x="52" y="404" font-size="15" text-anchor="start" fill="#b9c5d2">o de cima já saiu</text><rect x="226" y="356" width="160" height="62" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(234 374) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="264" y="382" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Chegou ao fim</text><text x="264" y="404" font-size="15" text-anchor="start" fill="#b9c5d2">confira a tela</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="1.8s" begin="-0s" repeatCount="indefinite" path="M200 60L200 88"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.4s" begin="-0s" repeatCount="indefinite" path="M200 154L200 252"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="1.8s" begin="-0s" repeatCount="indefinite" path="M290 318L290 352"/></circle></svg>
```

Há um sinal rápido para saber em qual dos dois você está. Se a mensagem começa com a palavra `Traceback`, o programa chegou a rodar. *Traceback* quer dizer, mais ou menos, "o caminho de volta": é a lista de onde o Python estava quando parou.

**Em uma frase:** sem `Traceback`, conserte a escrita; com `Traceback`, pergunte também o que já aconteceu antes da parada.

## A dificuldade é velha e tem nome na pesquisa
Em 2019, Brett Becker e colegas reuniram mais de trezentas obras sobre mensagens de erro, de mais de cinquenta anos. A conclusão geral é que elas trazem dificuldade de verdade, sobretudo para quem começa [@becker2019]. Se você lê uma mensagem e não entende, isso não diz nada sobre a sua capacidade. Diz que você encontrou um texto técnico, em inglês, escrito por quem já conhecia o assunto.

# imagine
## O bilhete acerta no lugar e esconde quem o escreveu
O bilhete da costureira acerta em duas coisas: ele não é bronca, e diz onde procurar. Ele engana em outras duas.

- A costureira **viu** a calça e sabe como uma calça deve ser. O Python só conhece as regras da linguagem. Ele não sabe que o jogo começa às 9h, nem que faltou um time na lista.
- O bilhete fala do defeito. A mensagem fala do ponto em que a leitura **emperrou**. Muitas vezes é o mesmo lugar. Às vezes não é.

Uma comparação melhor para esse segundo caso é a de quem lê em voz alta uma receita em que falta uma página. A pessoa para no começo da página seguinte e diz "aqui não faz sentido". Ela aponta a frase certa para o tropeço dela. A página que falta vem antes.

# preveja
## Muita gente nem lê, e há um motivo
Tobias Kohn deu aula de Python por anos em escolas da Suíça. No começo, muitos estudantes diziam que não liam as mensagens de erro porque elas estavam em inglês, e a língua deles era o alemão. Ele acrescenta que o problema não é só o idioma. Mesmo traduzida, uma expressão como "erro de sintaxe" não quer dizer nada para quem nunca a ouviu [@kohn2017, p. 15].

A solução dele foi mudar as mensagens. A sua, por enquanto, é outra: aprender umas dez palavras. Elas estão em uma tabela mais abaixo, e se repetem sem parar.

## Quem lê costuma ler demais no destaque
Guillaume Marceau, Kathi Fisler e Shriram Krishnamurthi estudaram estudantes que usavam um ambiente feito para iniciantes. Nele, o trecho com problema aparecia pintado. Nas entrevistas, alguns contaram que, no começo, entendiam a pintura como uma ordem: "mexa aqui". O significado verdadeiro era mais sutil [@marceau2011, p. 3].

Eles também fizeram um teste curto com o vocabulário das mensagens, em três universidades, com 163 respostas. Só quatro palavras foram reconhecidas por mais da metade dos estudantes, e todos já usavam aquele ambiente havia pelo menos uns dois meses [@marceau2011, p. 5]. O conselho vale para a setinha `^` do Python: ela mostra **onde a leitura parou**. Pode ser o lugar do conserto. Pode não ser.

## Profissionais também leem devagar
Titus Barik e colegas puseram 56 estudantes de disciplinas de engenharia de software, de graduação e de pós, diante de um programa em Java com defeitos comuns. Um aparelho registrava para onde os olhos iam. Entre 13% e 25% das paradas do olhar caíam nas mensagens de erro, que são bem curtas perto do código [@barik2017, p. 1]. Ler a mensagem foi tão custoso quanto ler o programa. Em uma das tarefas, uma pessoa só chegou ao conserto certo [@barik2017, p. 6].

Então, da próxima vez que você precisar ler três vezes a mesma linha, não conclua que é lenta ou lento. É o que gente com anos de estudo faz.

# rodar
## Domingo, 8h20: Rui muda uma palavra no placar
*A liga, os times e as pessoas desta história são inventados.*

Rui, do exemplo da primeira passada, tem 23 anos e estagia na Liga do Barranco, que organiza futebol de bairro com oito times. Celeste é a secretária da liga e quem orienta Rui. Anselmo cuida do telão.

O programa do telão tem quatro linhas. Domingo passado ele funcionou. Hoje a rodada começa às 9h, e não às 10h, então Rui abre o arquivo e muda a segunda linha. Na pressa, apaga um parêntese. Quando roda, a tela mostra isto:

```python rodar falha
print("Rodada 5")
print("Início às 9h"
print("Quadra 1: Aliança x Vila")
print("Quadra 2: Serrano x União")
```

A mensagem está perfeita: tipo, causa e lugar. Rui vê vermelho, sente o estômago apertar e fecha a janela. Ele não leu.

## 8h25: o conserto no lugar errado
Ele lembra de ter visto a palavra "line" e um parêntese. Falta um parêntese, então ele põe um. Só que no fim da linha 3, que é a que está olhando.

```python rodar falha
print("Rodada 5")
print("Início às 9h"
print("Quadra 1: Aliança x Vila"))
print("Quadra 2: Serrano x União")
```

A mensagem mudou. Agora ela pergunta: "talvez você tenha esquecido uma vírgula?". Leia o código como o Python lê. O parêntese aberto na linha 2 continua aberto. Dentro dele há um texto e, logo depois, outro `print`. Dois itens vizinhos dentro de parênteses costumam ter uma vírgula no meio. O palpite é razoável para quem só conhece as regras, e péssimo para quem conhece o jogo.

## 8h35: o erro some, e o problema fica
Rui obedece e põe a vírgula. A mensagem desaparece. Ele respira aliviado, e manda para o telão.

```python rodar
print("Rodada 5")
print("Início às 9h", print("Quadra 1: Aliança x Vila"))
print("Quadra 2: Serrano x União")
```

Compare com o que ele queria. A Quadra 1 passou na frente do horário, e o horário ganhou uma palavra estranha, `None`. É a palavra do Python para "nenhum valor", e a aula [aula:print] mostra de onde ela sai quando um `print` fica dentro de outro.

O programa não deu erro nenhum. Ele está errado do mesmo jeito.

```svg alt="Linha do tempo do domingo: 8h20 falta um parêntese, 8h25 parêntese no lugar errado, 8h35 a mensagem some e a tela está errada, 9h05 o telão mostra None, 9h15 Celeste pergunta e o conserto leva três minutos" legenda="Desça pelas horas. O erro ficou mais caro a cada parada, e a mensagem que resolveria tudo estava na primeira."
<svg viewBox="0 0 400 374" font-family="system-ui"><rect width="400" height="374" fill="#0f1419"/><path d="M76 40V330" stroke="#b9c5d2" stroke-width="3"/><text x="60" y="55" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">8h20</text><circle cx="76" cy="49" r="7" fill="#fb8b8b"/><rect x="94" y="22" width="294" height="56" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(104 38) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="138" y="45" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Falta um parêntese</text><text x="138" y="67" font-size="15" text-anchor="start" fill="#b9c5d2">fecha a janela sem ler</text><rect class="move" x="94" y="22" width="294" height="56" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.1;0.2;1" values="0;1;0;0"/></rect><text x="60" y="125" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">8h25</text><circle cx="76" cy="119" r="7" fill="#fb8b8b"/><rect x="94" y="92" width="294" height="56" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(104 108) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="138" y="115" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Parêntese no lugar errado</text><text x="138" y="137" font-size="15" text-anchor="start" fill="#b9c5d2">a mensagem muda</text><rect class="move" x="94" y="92" width="294" height="56" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.2;0.3;0.4;1" values="0;0;1;0;0"/></rect><text x="60" y="195" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">8h35</text><circle cx="76" cy="189" r="7" fill="#facc15"/><rect x="94" y="162" width="294" height="56" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(104 178) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="138" y="185" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Vírgula: a mensagem some</text><text x="138" y="207" font-size="15" text-anchor="start" fill="#b9c5d2">a tela está errada</text><rect class="move" x="94" y="162" width="294" height="56" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.4;0.5;0.6;1" values="0;0;1;0;0"/></rect><text x="60" y="265" font-size="16" text-anchor="end" fill="#f472b6" font-weight="700">9h05</text><circle cx="76" cy="259" r="7" fill="#f472b6"/><rect x="94" y="232" width="294" height="56" rx="9" fill="#3a1f31" stroke="#f472b6" stroke-width="2"/><g transform="translate(104 248) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="138" y="255" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">O telão mostra None</text><text x="138" y="277" font-size="15" text-anchor="start" fill="#b9c5d2">o time vai tomar café</text><rect class="move" x="94" y="232" width="294" height="56" rx="9" fill="none" stroke="#f472b6" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.6;0.7;0.8;1" values="0;0;1;0;0"/></rect><text x="60" y="335" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">9h15</text><circle cx="76" cy="329" r="7" fill="#34d399"/><rect x="94" y="302" width="294" height="56" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(104 318) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /></g><text x="138" y="325" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Celeste pergunta</text><text x="138" y="347" font-size="15" text-anchor="start" fill="#b9c5d2">conserto em 3 minutos</text><rect class="move" x="94" y="302" width="294" height="56" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.8;0.9;1" values="0;0;1;0"/></rect></svg>
```

## 9h05: "Quem é None?"
O treinador do Aliança lê o telão, entende que o horário foi cancelado e leva o time para tomar café. A partida da Quadra 1 começa vinte minutos atrasada. Alguém da arquibancada pergunta se None é o juiz novo, e o pessoal ri.

Anselmo pergunta o que houve. Rui responde: "O computador deu erro". Celeste chega logo depois, sem pressa na voz, e faz uma pergunta só:

**"O que dizia a primeira mensagem?"**

Rui não sabe. Ele fechou. E percebe, enquanto procura a resposta, que o que disse a Anselmo não é verdade. O computador avisou às 8h20. Quem não ouviu foi ele.

"Eu mexi três vezes sem ler", ele diz. "A primeira mensagem sumiu, e não guardei."

Celeste pega a folha impressa do domingo anterior, que tem o programa que funcionava. Os dois comparam linha por linha, desfazem a vírgula e o parêntese fora do lugar, e põem o parêntese que faltava na linha 2. Demora três minutos. O erro valia três minutos às 8h20 também.

## O que mudou no jeito de Rui
Na segunda-feira, ele escreveu em um papel o que faria diferente. O papel está colado ao lado do monitor:

1. **Copiar a mensagem antes de tocar no código.** Inteira, com o texto exato.
2. **Dizer em voz alta: tipo, linha, causa.** Em português, com as minhas palavras.
3. **Mudar uma coisa só, e rodar.**
4. **Quando a mensagem sumir, conferir a tela** contra o que eu queria ver.

O passo 4 nasceu do telão. Sumir a mensagem quer dizer que o Python conseguiu ler e executar. Se era isso que você queria mostrar, só você pode dizer.

Repare no que cresceu nele. Rui não ficou sabendo mais Python naquele domingo. Ficou mais **autônomo**: da próxima vez, ele resolve sozinho os erros de três minutos e chega a Celeste com o texto na mão quando for um de trinta.

# linhas
## Uma mensagem inteira, de baixo para cima
A primeira passada mostrou uma cópia resumida. Aqui está uma de verdade, com o tipo que aparece no segundo momento.

```python rodar falha
print("Rodada 5")
prnt("Quadra 1")
print("Quadra 2")
```

```svg alt="Uma mensagem de erro com quatro marcas: 1 na última linha, com o tipo e a causa; 2 no número da linha; 3 no trecho sublinhado; 4 no que já tinha aparecido" legenda="Os números dão a ordem da leitura, que não é a ordem da tela: comece embaixo e suba."
<svg viewBox="0 0 400 340" font-family="system-ui"><rect width="400" height="340" fill="#0f1419"/><rect x="12" y="14" width="376" height="176" rx="9" fill="#17202c" stroke="#33445a" stroke-width="2"/><text font-family="monospace" xml:space="preserve" x="24" y="40" font-size="15" text-anchor="start" fill="#b9c5d2">Rodada 5</text><text font-family="monospace" xml:space="preserve" x="24" y="66" font-size="15" text-anchor="start" fill="#b9c5d2">Traceback ...</text><text font-family="monospace" xml:space="preserve" x="24" y="92" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">  File ..., line 2</text><text font-family="monospace" xml:space="preserve" x="24" y="118" font-size="15" text-anchor="start" fill="#6aaeff">    prnt("Quadra 1")</text><text font-family="monospace" xml:space="preserve" x="24" y="134" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">    ^^^^</text><text font-family="monospace" xml:space="preserve" x="24" y="170" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">NameError: name 'prnt' ...</text><circle cx="368" cy="164" r="13" fill="#fb8b8b"/><text x="368" y="170" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">1</text><circle cx="28" cy="218" r="12" fill="#fb8b8b"/><text x="28" y="224" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">1</text><text x="50" y="224" font-size="15" text-anchor="start" fill="#e6edf3">o tipo e a causa</text><rect class="move" x="12" y="202" width="376" height="31" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.125;0.25;1" values="0;1;0;0"/></rect><circle cx="368" cy="86" r="13" fill="#34d399"/><text x="368" y="92" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">2</text><circle cx="28" cy="250" r="12" fill="#34d399"/><text x="28" y="256" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">2</text><text x="50" y="256" font-size="15" text-anchor="start" fill="#e6edf3">o número da linha</text><rect class="move" x="12" y="234" width="376" height="31" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.25;0.375;0.5;1" values="0;0;1;0;0"/></rect><circle cx="368" cy="118" r="13" fill="#6aaeff"/><text x="368" y="124" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">3</text><circle cx="28" cy="282" r="12" fill="#6aaeff"/><text x="28" y="288" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">3</text><text x="50" y="288" font-size="15" text-anchor="start" fill="#e6edf3">o trecho que falhou</text><rect class="move" x="12" y="266" width="376" height="31" rx="9" fill="none" stroke="#6aaeff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.5;0.625;0.75;1" values="0;0;1;0;0"/></rect><circle cx="368" cy="34" r="13" fill="#b9c5d2"/><text x="368" y="40" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">4</text><circle cx="28" cy="314" r="12" fill="#b9c5d2"/><text x="28" y="320" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">4</text><text x="50" y="320" font-size="15" text-anchor="start" fill="#e6edf3">o que já tinha aparecido</text><rect class="move" x="12" y="298" width="376" height="31" rx="9" fill="none" stroke="#b9c5d2" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.75;0.875;1" values="0;0;1;0"/></rect></svg>
```

Leia nesta ordem:

1. **A última linha.** Antes dos dois-pontos, o tipo. Depois, a causa. Se houver uma pergunta no fim, é um palpite.
2. **O número da linha.** Está depois da palavra `line`. O nome do arquivo vem antes, e serve para conferir se você está olhando o arquivo certo.
3. **O trecho e os sinais embaixo dele.** Desde a versão 3.11, o Python guarda em que coluna cada pedaço começa e termina, para sublinhar a parte da linha que falhou, e não a linha toda [@pep657].
4. **O que apareceu na tela antes.** `Rodada 5` saiu. `Quadra 2`, não.

O tutorial oficial resume a primeira regra: a última linha diz o que aconteceu, e a parte de cima mostra em que contexto [@pytutorial, seção 8.2].

## Dez mensagens que cobrem quase todo o seu primeiro mês
Cada linha foi executada no Python 3.13. Você ainda não viu alguns desses assuntos. Use a tabela como quem usa um dicionário de viagem.

| A mensagem diz | Em português | Olhe primeiro |
|---|---|---|
| `'(' was never closed` | um parêntese abriu e não fechou | o fim da linha indicada |
| `unmatched ')'` | há um parêntese fechando sem ter aberto | parênteses a mais no fim |
| `unterminated string literal` | um texto abriu aspas e não fechou | a aspa do fim |
| `invalid character '“'` | há um sinal que não é de programação | aspas curvas, coladas de um editor de texto |
| `invalid syntax` | a frase não segue as regras | o que está logo antes da setinha |
| `Missing parentheses in call to 'print'` | faltam os parênteses do `print` | um exemplo antigo, do Python 2 |
| `unexpected indent` | há espaços a mais no começo da linha | a margem esquerda |
| `name 'x' is not defined` | o nome não existe | uma letra trocada, uma maiúscula, aspas que faltaram |
| `can only concatenate str (not "int") to str` | você tentou juntar texto com número usando `+` | o tipo de cada lado |
| `division by zero` | houve uma divisão por zero | o número de baixo da conta |

A lista completa dos tipos está na documentação [@pyexcecoes]. Ninguém a decora. Quem trabalha com isso há anos também procura.

## Achar um parêntese que falta é contar
Como o Python sabe em que linha o parêntese ficou aberto? Ele anota. A cada `(`, guarda onde foi. A cada `)`, risca a última anotação. Se o arquivo termina e sobra uma anotação, ali está o parêntese sem par.

O programa abaixo faz uma versão pequena disso. Ele usa recursos que você ainda não viu. Leia só a saída: o número da linha em que sobrou um parêntese aberto.

```python rodar
def procurar(linhas):
    abertos = []
    for numero, linha in enumerate(linhas, 1):
        for sinal in linha:
            if sinal == "(":
                abertos.append(numero)
            elif sinal == ")" and abertos:
                abertos.pop()
    return abertos


programa = [
    'print("Rodada 5")',
    'print("Início às 9h"',
    'print("Quadra 1")',
]
print(procurar(programa))
```

Você pode fazer a mesma conta com um lápis: um risco para cada `(`, um corte no risco para cada `)`. O programa de verdade é mais cuidadoso. Ele pula os parênteses que estão dentro de aspas, e este não pula. Um dos exercícios mostra onde ele se engana.

## O Python não tem como saber o que você queria
Esta parte sobe um pouco. Ela explica por que nenhuma mensagem, por melhor que seja, substitui a sua leitura.

Olhe a linha `print((2 + 3 * 4)`. Falta um parêntese. Onde ele entra?

::: teorema O texto errado não determina o conserto
Existem textos com um erro de escrita para os quais há mais de um conserto de um sinal só, e os consertos fazem coisas diferentes.
:::
::: demonstracao
Um exemplo prova que existem. Em `print((2 + 3 * 4)`, acrescente um `)` logo depois do 3: fica `print((2 + 3) * 4)`. A soma é feita primeiro, e o resultado é $5 \times 4 = 20$. Agora acrescente o `)` no fim: fica `print((2 + 3 * 4))`. A multiplicação é feita primeiro, e o resultado é $2 + 12 = 14$.

Os dois programas estão bem escritos e diferem do texto errado por um sinal. Quem só tem o texto errado na mão não tem nenhuma informação que separe um do outro. Logo, nenhum programa que olhe só o texto pode acertar sempre. $\blacksquare$
:::

```svg alt="A conta com um parêntese faltando se divide em dois consertos: fechar depois do 3 dá 20, fechar no fim dá 14" legenda="Siga cada lado até o resultado. Os dois consertos usam um sinal só, e só você sabe qual conta queria."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><rect x="70" y="14" width="260" height="46" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(80 25) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text font-family="monospace" xml:space="preserve" x="214" y="44" font-size="19" text-anchor="middle" fill="#e6edf3" font-weight="700">(2 + 3 * 4</text><path d="M100 60L100 103" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M100 112L94 101L106 101z" fill="#6aaeff"/><path d="M300 60L300 103" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M300 112L294 101L306 101z" fill="#c084fc"/><text x="112" y="92" font-size="15" text-anchor="start" fill="#6aaeff">depois do 3</text><text x="290" y="92" font-size="15" text-anchor="end" fill="#c084fc">no fim</text><rect x="14" y="116" width="176" height="46" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text font-family="monospace" xml:space="preserve" x="102" y="146" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">(2 + 3) * 4</text><rect x="210" y="116" width="176" height="46" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text font-family="monospace" xml:space="preserve" x="298" y="146" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">(2 + 3 * 4)</text><path d="M102 162L102 181" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M102 190L96 179L108 179z" fill="#6aaeff"/><path d="M298 162L298 181" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M298 190L292 179L304 179z" fill="#c084fc"/><text x="102" y="226" font-size="32" text-anchor="middle" fill="#6aaeff" font-weight="700">20</text><text x="298" y="226" font-size="32" text-anchor="middle" fill="#c084fc" font-weight="700">14</text><text x="200" y="262" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">o texto errado é o mesmo</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M100 60L100 112"/></circle><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M300 60L300 112"/></circle><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="1.6s" begin="-0s" repeatCount="indefinite" path="M102 162L102 190"/></circle><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="1.6s" begin="-0s" repeatCount="indefinite" path="M298 162L298 190"/></circle></svg>
```

Marceau e colegas chegaram a um conselho parecido observando gente: a mensagem de um ambiente para iniciantes **não deveria propor o conserto**, porque quem começa trata o computador como um oráculo e segue a sugestão mesmo quando ela leva ao lugar errado [@marceau2011, p. 9]. Os próprios estudantes entrevistados pediam o contrário. O Python atual escolheu um meio-termo: dá o palpite em forma de pergunta. A pergunta é para você responder.

# quebre
## Quatro jeitos de uma mensagem certa levar ao lugar errado
**O lugar da parada não é o lugar do conserto.** O tutorial oficial avisa isso logo no primeiro exemplo: a setinha marca onde o erro foi percebido, e nem sempre é ali que se conserta [@pytutorial, seção 8.1]. Se a linha indicada parece boa, olhe a de cima.

**O palpite resolve outro problema.** Foi o caso da vírgula de Rui. Aqui está um mais curto. Ele quis escrever o nome da quadra e esqueceu as aspas:

```python rodar falha
print(Quadra 2)
```

A sugestão é uma vírgula. O conserto são as aspas. Se você puser a vírgula, o erro muda para "nome não definido", e você terá andado para o lado.

**A dica certa, entendida de outro jeito.** Kohn conta o caso de uma pessoa que recebeu, no ambiente dele, o aviso de que faltavam parênteses depois do nome da função. Ela pôs os parênteses em volta do nome [@kohn2017, p. 108]. A dica estava certa, e a leitura também era possível. Quando uma dica não funciona, releia a dica antes de culpar o código.

**O erro que espera a vez.** Um nome com letra trocada só é percebido quando a linha é executada. Se ela está em uma parte que quase nunca roda, o defeito fica ali, quieto [@kohn2017, p. 71]. Rodar uma vez sem erro prova que **aquele caminho** funcionou.

## Explicar melhor a mensagem ajuda? Depende de como se mede
Se as mensagens são difíceis, a saída natural é reescrevê-las. Muita gente tentou, e os resultados não combinam.

| Estudo | Quem | O que compararam | O que encontraram |
|---|---|---|---|
| Zhou e colegas, China [@zhou2021] | 68 estudantes do 7º ano, em duas turmas | mensagem comum e mensagem melhorada, em Python | sem diferença: 45,5% e 47,3% dos erros melhoraram na tentativa seguinte |
| Charles e Gwilliam, Reino Unido [@charles2023] | estudantes do primeiro ano de física; 46 e 21 respostas em dois questionários | sentimentos antes e depois de uma ferramenta que traduz a mensagem para inglês comum | menos frustração e ansiedade, segundo as próprias pessoas |
| Araujo e colegas, Brasil [@araujo2024] | um curso introdutório de Python | uso de mensagens melhoradas, testes e chat | as pessoas gostaram, e 54% das mensagens não ajudaram a resolver o problema |

```svg alt="Duas barras quase iguais: 45,5% com a mensagem comum e 47,3% com a mensagem melhorada" legenda="Compare o tamanho das barras. São 35 e 33 estudantes do estudo de Zhou, Wang e Qian, e a diferença cabe no acaso."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#b9c5d2">Erros consertados na tentativa seguinte</text><g transform="translate(14 48) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7l5 5l-5 5" /><path d="M12 19l7 0" /></g><text x="46" y="66" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Mensagem comum</text><rect x="14" y="80" width="330" height="26" rx="5" fill="#1c2530"/><rect class="move" x="14" y="80" width="150" height="26" rx="5" fill="#6aaeff"><animate attributeName="width" dur="6s" repeatCount="indefinite" keyTimes="0;.02;.35;1" values="150;0;150;150"/></rect><text x="174.15" y="99" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">45,5%</text><g transform="translate(14 132) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="46" y="150" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Mensagem melhorada</text><rect x="14" y="164" width="330" height="26" rx="5" fill="#1c2530"/><rect class="move" x="14" y="164" width="156" height="26" rx="5" fill="#facc15"><animate attributeName="width" dur="6s" repeatCount="indefinite" keyTimes="0;.02;.35;1" values="156;0;156;156"/></rect><text x="180.08999999999997" y="183" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">47,3%</text><text x="14" y="226" font-size="15" text-anchor="start" fill="#b9c5d2">0</text><text x="344" y="226" font-size="15" text-anchor="end" fill="#b9c5d2">100%</text><text x="14" y="256" font-size="15" text-anchor="start" fill="#34d399">quase iguais: ler ainda é com você</text></svg>
```

Os três podem estar certos. Zhou mede **conserto**. Charles e Gwilliam medem **sentimento**, sem um grupo de comparação, e avisam que a turma também foi aprendendo com o passar do curso. Araujo mostra as duas coisas separadas dentro do mesmo curso. Uma mensagem gentil pode fazer você continuar tentando, o que vale muito, e ainda assim não dizer onde mexer.

Há mais um motivo possível, e ele tem a ver com ler. Na Universidade Federal do Amazonas, um grupo foi conferir se as mensagens estendidas de um corretor automático eram **vistas**. Encontrou diferenças no tempo de leitura entre os grupos [@oliveira2020]. A explicação melhor do mundo não ajuda se a janela foi fechada.

## Perguntar à inteligência artificial: a resposta agrada mais do que resolve
Hoje é comum copiar a mensagem e colar em um assistente. Eddie Antonio Santos e Brett Becker mediram isso com 106 estudantes de uma disciplina introdutória, que consertaram seis programas em C. Em cada um, a pessoa recebia por sorteio a mensagem original, uma explicação escrita por gente ou uma escrita pelo GPT-4 [@santos2024].

A explicação da máquina foi mais rápida que a mensagem original em **uma** das seis tarefas. A escrita por gente foi a melhor. As pessoas preferiam ler o GPT-4 a ler a mensagem original, e ele trazia sempre o conserto certo. Mesmo assim, não consertaram mais depressa [@santos2024, p. 6].

::: limite O que esse estudo não diz
Era uma turma, de uma universidade europeia, com defeitos preparados para o estudo. Quem escreveu as explicações humanas também preparou os defeitos, o que lhe dava vantagem. E o modelo era o de 2024. O resultado não prova que assistentes atrapalham. Ele mostra que "gostei da explicação" e "resolvi" são medidas diferentes.
:::

Para quem está aprendendo a ler mensagens, use esta ordem:

1. **Leia e escreva a sua hipótese** antes de colar. Uma linha: "acho que falta um parêntese na linha 2".
2. **Peça a tradução, e não o conserto.** "Explique esta mensagem em português, palavra por palavra. Não corrija o código."
3. **Compare** com a sua hipótese. Se forem iguais, conserte você. Se forem diferentes, descubra qual combina com a linha indicada.
4. **Não entregue à máquina** a leitura das dez mensagens da tabela. São as que você precisa reconhecer de relance, inclusive quando estiver sem internet, às 8h20 de um domingo.

E cuidado com o que vai junto. A mensagem costuma trazer o caminho do arquivo, com nome de pessoa ou de cliente. Apague antes de colar.

## "Deu erro" também é uma mensagem ruim
Volte a 9h05. Anselmo perguntou o que houve, e ouviu "o computador deu erro". Faça com essa frase o que você faz com a do Python: procure tipo, lugar e causa. Não há nenhum.

A frase protegeu Rui por dois minutos. O preço foi de Anselmo, que ficou sem saber se desligava o telão, e do treinador, que não teve a quem perguntar. Rui tinha pelo menos duas saídas honestas às 8h35:

| Saída | O que ganha | O que custa |
|---|---|---|
| Voltar à folha de domingo e pôr só o horário novo à mão, em um cartaz | a informação certa no ar às 8h40 | o telão fica com o horário velho, e todos veem que algo falhou |
| Chamar Celeste com a mensagem copiada | conserto em três minutos | Celeste para de conferir as súmulas, e ele mostra que não conseguiu |

Nenhuma é de graça. A que ele escolheu, consertar calado até a mensagem sumir, parecia a mais barata, porque a conta foi mandada para outras pessoas.

Celeste também tem uma parte. O programa nunca tinha sido visto por ninguém além de Rui antes de ir ao telão. Na segunda-feira, ela propôs que os dois olhassem juntos a tela às 8h40, todo domingo, por dois minutos.

```svg alt="Um recado em cinco partes: o texto exato da mensagem, o lugar, o que eu entendi, o que já tentei e a pressa" legenda="Copie as cinco linhas da esquerda e troque o exemplo. Quem recebe consegue responder sem fazer nenhuma pergunta."
<svg viewBox="0 0 400 342" font-family="system-ui"><rect width="400" height="342" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#b9c5d2">O que Rui podia ter mandado às 8h21</text><rect x="14" y="42" width="372" height="50" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(24 55) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="58" y="63" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">O texto exato</text><text x="58" y="83" font-size="15" text-anchor="start" fill="#e6edf3">'(' was never closed</text><rect class="move" x="14" y="42" width="372" height="50" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.1;0.2;1" values="0;1;0;0"/></rect><rect x="14" y="100" width="372" height="50" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(24 113) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 12a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M7 12a5 5 0 1 0 10 0a5 5 0 1 0 -10 0" /><path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0" /></g><text x="58" y="121" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">O lugar</text><text x="58" y="141" font-size="15" text-anchor="start" fill="#e6edf3">placar.py, linha 2</text><rect class="move" x="14" y="100" width="372" height="50" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.2;0.3;0.4;1" values="0;0;1;0;0"/></rect><rect x="14" y="158" width="372" height="50" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(24 171) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="58" y="179" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">O que eu entendi</text><text x="58" y="199" font-size="15" text-anchor="start" fill="#e6edf3">um parêntese abriu e não fechou</text><rect class="move" x="14" y="158" width="372" height="50" rx="9" fill="none" stroke="#6aaeff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.4;0.5;0.6;1" values="0;0;1;0;0"/></rect><rect x="14" y="216" width="372" height="50" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(24 229) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /></g><text x="58" y="237" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">O que já tentei</text><text x="58" y="257" font-size="15" text-anchor="start" fill="#e6edf3">nada ainda; acho que apaguei um</text><rect class="move" x="14" y="216" width="372" height="50" rx="9" fill="none" stroke="#c084fc" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.6;0.7;0.8;1" values="0;0;1;0;0"/></rect><rect x="14" y="274" width="372" height="50" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(24 287) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="58" y="295" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">A pressa</text><text x="58" y="315" font-size="15" text-anchor="start" fill="#e6edf3">o telão liga às 8h40</text><rect class="move" x="14" y="274" width="372" height="50" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.8;0.9;1" values="0;0;1;0"/></rect></svg>
```

## Procurar a mensagem na internet sem se perder
Mais cedo ou mais tarde você vai pesquisar uma mensagem. O truque está em separar o que é **do mundo todo** do que é **só seu**.

Olhe `NameError: name 'prnt' is not defined`. As palavras `NameError`, `name` e `is not defined` são iguais em qualquer computador. `prnt` é seu, e ninguém mais no planeta tem a sua letra trocada. Pesquise a parte comum, com a palavra `Python` na frente, e deixe de fora o seu nome, o caminho do arquivo e o número da linha.

Na página que você abrir, confira três coisas antes de copiar qualquer linha:

- **A versão.** Se o exemplo tem `print` sem parênteses, é do Python 2, e o resto pode estar velho também.
- **A causa.** A pessoa que perguntou tinha o mesmo problema ou só a mesma mensagem? Um nome não definido pode vir de letra trocada, de aspas esquecidas ou de uma linha fora de ordem.
- **O motivo do conserto.** Uma resposta que diz só "ponha isto" deixa você no lugar de Rui diante da vírgula. Procure a que diz por quê.

Comece pela documentação oficial. Ela é mais seca, e responde pela linguagem que você está usando.

## A conversa que Celeste teve, e a que quase teve
Celeste podia ter consertado o programa em um minuto, em silêncio. O jogo teria começado antes. Rui teria aprendido que Celeste conserta.

Ela escolheu fazer perguntas, e a ordem delas serve para qualquer erro. Se você ajuda uma colega, use a mesma:

1. "O que você queria ver na tela?"
2. "O que apareceu? Leia para mim, em voz alta."
3. "Que linha ela diz? O que há nessa linha?"
4. "O que você já mudou desde que funcionava?"
5. "O que você acha que é?"

A segunda pergunta resolve uma boa parte dos casos sozinha. Ler em voz alta obriga a passar por todas as palavras, inclusive pelas que o susto pulou.

O preço da escolha dela foi real: cinco perguntas gastam mais minutos do que um conserto, e havia um time esperando. Com fogo na cozinha, primeiro se apaga o fogo. Celeste mandou Anselmo escrever o horário certo em um cartaz, e só então sentou com Rui. As perguntas couberam **depois** de a urgência sair da frente.

O que Celeste faz é abrir espaço para a leitura. O que ela não faz é ler no lugar dele. E a parte que só Rui pode fazer é chegar com o texto guardado.

# agora
## Exercícios
Tente responder antes de abrir a solução.

::: exercicio Antes ou durante?
Uma mensagem começa com `Traceback` e termina com `NameError`. Outra não tem `Traceback` e termina com `SyntaxError`. Em qual das duas alguma linha do programa pode ter aparecido na tela?

::: solucao
Na primeira. `Traceback` acompanha os erros da execução, e as linhas de cima já rodaram. No `SyntaxError`, o arquivo foi recusado na leitura, e nada rodou.
:::
:::

::: exercicio Traduza e conserte
O que a mensagem deste programa diz, em português? Qual é o conserto?

```python
print("Final do campeonato"))
```

::: solucao
```python rodar falha
print("Final do campeonato"))
```

Há um `)` que fecha sem que nada tenha sido aberto para ele. O conserto é apagar o último. A setinha aponta exatamente o sinal que sobra.
:::
:::

::: exercicio O palpite serve?
A mensagem sugere uma vírgula. Aceite ou recuse o palpite, e diga por quê.

```python
print(Boa sorte)
```

::: solucao
Recuse. A pessoa queria mostrar uma frase, e frase precisa de aspas: `print("Boa sorte")`. Com a vírgula, o Python procuraria dois nomes, `Boa` e `sorte`, e pararia no primeiro. Para decidir, pergunte: "o que eu queria ver na tela?".
:::
:::

::: exercicio A mensagem sumiu. Terminou?
Rui muda uma linha, roda, e não aparece erro nenhum. Cite duas coisas que ele ainda precisa conferir.

::: solucao
Se a tela mostra o que ele queria, na ordem que ele queria. E se as linhas que ele **não** mexeu continuam certas. No domingo da história, a primeira conferência teria mostrado o `None` antes de ir para o telão.
:::
:::

::: exercicio Onde o nosso contador se engana
O programa `procurar` conta parênteses. Escreva uma linha de Python **correta** em que ele acusaria um parêntese sem par.

::: solucao
Uma com um parêntese sozinho dentro das aspas, como `print("Perdemos :(")`. Dentro das aspas, `(` é texto. O contador não sabe disso.

```python rodar
linha = 'print("Perdemos :(")'
print(linha.count("("), linha.count(")"))
```

São dois que abrem e um que fecha, e o programa funciona. Por isso o Python separa os textos primeiro e só depois confere os pares.
:::
:::

::: exercicio Escreva o pedido de ajuda
O programa de uma biblioteca mostra a mensagem abaixo. Você já conferiu o parêntese da linha 4, e ele está lá. Escreva a mensagem para quem orienta você, em até cinco linhas.

`File "aviso.py", line 4` e, embaixo, `SyntaxError: unterminated string literal (detected at line 4)`
:::
::: solucao
Uma versão: "Oi, Lúcia. O `aviso.py` para antes de começar, com `SyntaxError: unterminated string literal`, na linha 4. Entendo que um texto abriu aspas e não fechou. Conferi o parêntese, está certo. A linha tem um apóstrofo, em `d'água`, e desconfio dele. É isso? Posso esperar até as 15h; o aviso sai amanhã."

**Correção, de 0 a 5.** Traz o texto exato da mensagem (1). Diz a linha (1). Diz em português o que entendeu (1). Conta o que já tentou e qual é a hipótese (1). Diz a pressa que tem (1). "Deu um erro de sintaxe, pode ver?" vale zero: Lúcia teria de pedir tudo de novo.
:::

## A sua semana, em minutos
| Dia | O que fazer | Minutos |
|---|---|---|
| Segunda | copiar a tabela das dez mensagens à mão, com as suas palavras | 15 |
| Terça | estragar de propósito um programa que funciona, um sinal por vez, e anotar a mensagem de cada estrago | 20 |
| Quarta | no primeiro erro do dia, escrever a hipótese antes de mexer | 5 |
| Quinta | trocar com um colega: cada um estraga um programa do outro | 20 |
| Sexta | reler as anotações e marcar qual mensagem você já reconhece de relance | 10 |

São 70 minutos. O de terça é o mais útil. Quando você mesmo causa o erro, sabe a resposta, e pode prestar atenção só na mensagem.

## Uma pesquisa que cabe em um semestre
**Pergunta.** Escrever a hipótese antes de mexer diminui o número de tentativas até o conserto?

**Método.** Quarenta pessoas em início de curso, com consentimento, divididas por sorteio. As duas metades recebem os mesmos oito programas com um defeito cada. Uma metade escreve uma frase antes de cada mudança. A outra trabalha como quiser.

**Dado.** Tentativas e minutos até o conserto, e quantos programas terminam mostrando a tela certa. Esse último número evita contar o caso de Rui como sucesso.

**Ameaça.** Escrever toma tempo, então os minutos podem piorar e as tentativas melhorar. Diga antes de começar qual das duas medidas decide.

# lembrar
## O que está firme e o que não está
**Firme.** O Python confere a escrita do arquivo inteiro antes de executar, e o lugar apontado nem sempre é o do conserto [@pytutorial]. Mensagens de erro são difíceis para iniciantes, em muitas linguagens e décadas [@becker2019]. Um texto errado pode ter mais de um conserto, e isso está provado acima.

**Em disputa.** Se vale a pena reescrever as mensagens. Há estudo sem efeito no conserto, estudo com efeito no sentimento e um em que a explicação humana ganhou da máquina.

**Sem resposta nesta busca.** Não encontramos um estudo com pessoas que falam português que comparasse mensagens do Python em inglês e traduzidas, medindo o conserto semanas depois.

**Até onde lemos.** Das 12 obras desta aula, três foram lidas só no resumo: Becker, Araujo e Oliveira. Delas, a aula só afirma o que o resumo diz.

::: aberto A mensagem deve sugerir o conserto?
Marceau e colegas dizem que não, e os estudantes que eles ouviram dizem que sim [@marceau2011, p. 9]. **Como investigar:** duas versões do mesmo ambiente, com e sem palpite, usadas por turmas sorteadas. **Dado:** o tempo até o conserto e, um mês depois, o desempenho **sem** palpite. **Ameaça:** quem vê o palpite conserta mais rápido hoje e pode aprender menos. **O que mudaria a conclusão:** se o grupo do palpite empatasse com o outro um mês depois, o medo do oráculo perderia força.
:::

## Um degrau acima
**No degrau júnior**, a mensagem quase nunca é tão curta. Ela atravessa vários arquivos, e parte deles foi escrita por outras pessoas. O gesto é o mesmo: última linha primeiro, depois subir até a primeira linha que é **sua**. Quem chega lá com o hábito de copiar o texto exato já poupa uma tarde por mês a alguém. Mais adiante, você vai escrever as mensagens que outra pessoa lê, e a aula [aula:excecao] trata do que o programa faz depois de um erro.

**Quem dirige** ouve "o computador deu erro" e deveria se perguntar o que aconteceu da última vez que alguém disse "fui eu, e mexi sem ler". Se a resposta foi uma bronca, a próxima mensagem também vai chegar sem linha e sem causa. Na Liga do Barranco, os dois minutos de tela às 8h40 custam quase nada. O que custa é a secretária da liga ouvir "eu errei" e continuar a frase com "então vamos ver a mensagem".
