# ideia
## Um teste é uma pergunta com a resposta já escrita
Você já faz testes sem dar esse nome. Roda o programa, olha o número na tela e pensa: "está certo". O problema é que esse teste mora na sua cabeça. Amanhã, quando alguém mudar uma linha, ele não roda de novo sozinho.

Escrever um teste é tirar essa conferência da cabeça e colocá-la em um arquivo. Ela passa a ter três partes que qualquer pessoa pode ler.

::: definicao Teste
Um **teste** é um código que escolhe uma entrada, chama a função e compara o resultado com um **valor esperado**, escrito antes por alguém que conhece a regra. Se os dois são iguais, o teste **passa**. Se são diferentes, ele **falha**. É costume chamar o primeiro caso de **verde** e o segundo de **vermelho**.
:::

Repare em quem faz o quê. O computador faz a comparação, e nunca se cansa. O valor esperado vem de uma pessoa. O teste vale tanto quanto essa pessoa sabia da regra na hora de escrever.

## As três partes têm nome
A documentação do pytest, a ferramenta de testes mais usada neste curso, divide um teste em preparar, agir e conferir, com uma limpeza no fim quando é preciso [@pytestanatomia]. Em inglês, as três primeiras são *arrange*, *act* e *assert*.

```svg alt="Três caixas ligadas por setas: preparar os dados, agir chamando a função e conferir com o assert" legenda="Leia de cima para baixo. Quando um teste confunde, em geral uma das três partes está grande demais ou faltando."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><rect x="8" y="8" width="384" height="82" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(20 34) scale(1.25)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><text x="64" y="34" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">Preparar</text><text x="64" y="57" font-size="15" text-anchor="start" fill="#e6edf3" font-family="ui-monospace,Menlo,monospace">peso, capacidade = 23, 6</text><text x="64" y="79" font-size="15" text-anchor="start" fill="#b9c5d2">os dados que você escolheu</text><path d="M200 90L200 107" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 116L194 105L206 105z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.6s" begin="-0.0s" repeatCount="indefinite" path="M200 90L200 108"/></circle><rect x="8" y="116" width="384" height="82" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(20 142) scale(1.25)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 3l0 7l6 0l-8 11l0 -7l-6 0l8 -11" /></g><text x="64" y="142" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">Agir</text><text x="64" y="165" font-size="15" text-anchor="start" fill="#e6edf3" font-family="ui-monospace,Menlo,monospace">veio = maquinas(peso, capacidade)</text><text x="64" y="187" font-size="15" text-anchor="start" fill="#b9c5d2">uma chamada só</text><path d="M200 198L200 215" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 224L194 213L206 213z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.6s" begin="-0.5s" repeatCount="indefinite" path="M200 198L200 216"/></circle><rect x="8" y="224" width="384" height="82" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(20 250) scale(1.25)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 20l10 0" /><path d="M6 6l6 -1l6 1" /><path d="M12 3l0 17" /><path d="M9 12l-3 -6l-3 6a3 3 0 0 0 6 0" /><path d="M21 12l-3 -6l-3 6a3 3 0 0 0 6 0" /></g><text x="64" y="250" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">Conferir</text><text x="64" y="273" font-size="15" text-anchor="start" fill="#e6edf3" font-family="ui-monospace,Menlo,monospace">assert veio == 4</text><text x="64" y="295" font-size="15" text-anchor="start" fill="#b9c5d2">o 4 veio do papel, antes de rodar</text></svg>
```

Em um teste curto, as três cabem em uma linha: `assert maquinas(23, 6) == 4`. Elas continuam lá. Os números são o preparo, a chamada é a ação e o `== 4` é a conferência. Quando um teste ficar confuso, separe as três de novo.

**Em uma frase:** um teste é uma pergunta feita ao código por quem já sabe a resposta.

## Uma lavanderia, uma divisão e cinco quilos de cobertor
A história desta aula acontece na Varal Comum, uma lavanderia comunitária inventada, com oito máquinas de 6 quilos. Quem trabalha lá também é inventado.

**Moema** é júnior há três semanas. Ela escreveu a função que diz quantas máquinas reservar para um pedido. **Anselmo** tem mais tempo de casa e revisa o código dela. **Glória** cuida do salão aos sábados: é ela quem encosta o cesto na máquina.

Na sexta à tarde, Moema aproveitou a conta da passagem de ônibus que você viu nesta aula: 23 dividido por 6, sem a parte quebrada, dá 3. Escreveu também um teste. Às 16h40, mandou uma mensagem ao time: "pronto e testado".

No sábado, um abrigo levou 23 quilos de cobertores.

```svg alt="Em cima, três máquinas com 6 quilos cada e um cesto de 5 quilos do lado de fora. Embaixo, quatro máquinas, a última com 5 quilos" legenda="A divisão inteira joga a sobra fora. No ônibus isso está certo; na lavanderia, a sobra é roupa de alguém."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><rect x="8" y="10" width="384" height="148" rx="10" fill="#151d27" stroke="#fb8b8b" stroke-width="1.5"/><text x="22" y="36" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">A conta do programa</text><text x="378" y="36" font-size="15" text-anchor="end" fill="#e6edf3" font-family="ui-monospace,Menlo,monospace">23 // 6 = 3</text><rect x="22" y="52" width="62" height="66" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><circle cx="53" cy="86" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path class="move" d="M37 94q8 -9 16 0t16 0" fill="none" stroke="#6aaeff" stroke-width="3"><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="2s" begin="-0.0s" repeatCount="indefinite"/></path><text x="53" y="83" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6 kg</text><rect x="94" y="52" width="62" height="66" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><circle cx="125" cy="86" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path class="move" d="M109 94q8 -9 16 0t16 0" fill="none" stroke="#6aaeff" stroke-width="3"><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="2s" begin="-0.4s" repeatCount="indefinite"/></path><text x="125" y="83" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6 kg</text><rect x="166" y="52" width="62" height="66" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><circle cx="197" cy="86" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path class="move" d="M181 94q8 -9 16 0t16 0" fill="none" stroke="#6aaeff" stroke-width="3"><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="2s" begin="-0.8s" repeatCount="indefinite"/></path><text x="197" y="83" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6 kg</text><path d="M296 72H376L368 118H304z" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="336" y="101" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">5 kg</text><text x="22" y="144" font-size="15" text-anchor="start" fill="#b9c5d2">18 kg lavados, 5 kg sem máquina</text><rect x="8" y="170" width="384" height="148" rx="10" fill="#151d27" stroke="#34d399" stroke-width="1.5"/><text x="22" y="196" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">A regra da lavanderia</text><text x="378" y="196" font-size="15" text-anchor="end" fill="#e6edf3" font-family="ui-monospace,Menlo,monospace">4 máquinas</text><rect x="22" y="212" width="62" height="66" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><circle cx="53" cy="246" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path class="move" d="M37 254q8 -9 16 0t16 0" fill="none" stroke="#6aaeff" stroke-width="3"><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="2s" begin="-0.0s" repeatCount="indefinite"/></path><text x="53" y="243" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6 kg</text><rect x="94" y="212" width="62" height="66" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><circle cx="125" cy="246" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path class="move" d="M109 254q8 -9 16 0t16 0" fill="none" stroke="#6aaeff" stroke-width="3"><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="2s" begin="-0.4s" repeatCount="indefinite"/></path><text x="125" y="243" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6 kg</text><rect x="166" y="212" width="62" height="66" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><circle cx="197" cy="246" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path class="move" d="M181 254q8 -9 16 0t16 0" fill="none" stroke="#6aaeff" stroke-width="3"><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="2s" begin="-0.8s" repeatCount="indefinite"/></path><text x="197" y="243" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6 kg</text><rect x="238" y="212" width="62" height="66" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><circle cx="269" cy="246" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path class="move" d="M253 254q8 -9 16 0t16 0" fill="none" stroke="#6aaeff" stroke-width="3"><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="2s" begin="-1.2000000000000002s" repeatCount="indefinite"/></path><text x="269" y="243" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">5 kg</text><text x="22" y="304" font-size="15" text-anchor="start" fill="#b9c5d2">a última roda com folga de 1 kg</text></svg>
```

A conta é a mesma do ônibus. A regra é outra. No ônibus, a sobra de 5 reais fica no cartão, sem prejuízo. Na lavanderia, a sobra é roupa, e roupa precisa de máquina. O certo era arredondar para cima.

Guarde uma pergunta para as próximas partes: se havia um teste, por que ele não avisou?

# imagine
## O detector de fumaça acerta no botão e esconde o resto
A imagem da aula acerta no ponto principal: silêncio só vale depois que você ouviu o alarme tocar. Ela engana em duas coisas.

O botão do detector testa a sirene, e não o sensor. Um aparelho pode apitar quando você aperta e continuar surdo à fumaça. Com o teste de código acontece o mesmo se você fizer a falha de qualquer jeito. Escrever `assert False` faz barulho, e só prova que a sirene funciona. O bom ensaio é acender um pouco de fumaça: colocar na função um defeito parecido com os que acontecem.

E o detector protege a casa inteira. Um teste cuida de um cômodo, o da entrada que você escolheu. Os outros cômodos ficam para [aula:casos].

# preveja
## Quem programa acha que testa mais do que testa
Antes de julgar Moema, veja o que acontece com muita gente. Moritz Beller e colegas acompanharam 2.443 pessoas que programam. Um complemento instalado no editor registrava, com permissão, quando elas liam, escreviam e rodavam código e testes [@beller2019].

Só em 43% dos projetos apareceu alguma atividade de teste no editor [@beller2019, p. 269]. As pessoas estimavam gastar metade do tempo com testes. Gastavam cerca de um quarto. A maioria das sessões de trabalho terminava sem nenhum teste rodado [@beller2019].

O estudo tem limites que os autores contam. Ele só enxerga o editor: quem roda testes em outro lugar aparece como quem não testa. E 69% do grupo tinha menos de três anos de experiência [@beller2019, p. 269]. Ainda assim, a distância entre o que se acredita e o que se faz é grande.

"Testado" é uma palavra que a boca diz com sinceridade antes de a mão ter feito. Moema não mentiu na sexta. Ela tinha escrito o teste e, na cabeça dela, escrever e rodar eram a mesma coisa.

## "Não deu erro" parece "deu certo"
A segunda previsão errada é sobre o silêncio. O `assert` verdadeiro não mostra nada. O teste que ninguém chamou também não mostra nada. Na tela, os dois são idênticos.

```python rodar
def maquinas(peso, capacidade):
    return peso // capacidade


def test_maquinas():
    assert maquinas(23, 6) == 4


print("fim do arquivo, nenhum erro")
```

Leia o programa de novo, linha por linha. A função está errada e o teste está certo. O arquivo termina bem porque ninguém chamou `test_maquinas()`. Foi isso que Moema viu na sexta: o arquivo rodou até o fim, sem erro.

Mais adiante você vai usar o pytest, que procura e chama os testes por você. O engano muda de forma, e não some: um arquivo com o nome fora do padrão também fica sem ser visitado. Por isso vale um hábito que serve para qualquer ferramenta: **conte quantos testes rodaram**.

## O que ainda não se sabe sobre ensinar isto
Parece razoável ensinar teste desde cedo. Lilian Scatalon estudou essa ideia no doutorado, na USP. O resumo da tese diz que testar pode levar quem aprende a pensar de modo mais crítico sobre o próprio programa. Diz também que há resistência de estudantes e que os estudos descrevem mal o que mudaram, o que atrapalha comparar resultados [@scatalon2019].

A resistência tem motivo. No começo, o teste parece trabalho dobrado para confirmar o que você já viu na tela. O ganho aparece depois, na primeira vez em que alguém muda o código e o teste avisa.

# rodar
## O fim de semana de Moema, do verde falso ao verde de verdade

```svg alt="Linha do tempo de sexta a segunda: a mensagem pronto e testado, os 23 quilos, a sobra de 5, a pergunta de Anselmo, o vermelho e o verde" legenda="O defeito estava pronto na sexta. O primeiro vermelho só veio na segunda, porque só então alguém rodou o teste."
<svg viewBox="0 0 400 440" font-family="system-ui"><rect width="400" height="440" fill="#0f1419"/><path d="M104 34V406" stroke="#64748b" stroke-width="2"/><text x="90" y="39" font-size="15" text-anchor="end" fill="#b9c5d2">sex 16h40</text><circle cx="104" cy="34" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><g transform="translate(120 22) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="152" y="32" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">“Pronto e testado”</text><text x="152" y="52" font-size="15" text-anchor="start" fill="#b9c5d2">a mensagem de Moema</text><text x="90" y="101" font-size="15" text-anchor="end" fill="#b9c5d2">sáb 9h</text><circle cx="104" cy="96" r="7" fill="#facc15" stroke="#0f1419" stroke-width="2"/><g transform="translate(120 84) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><text x="152" y="94" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Chegam 23 kg</text><text x="152" y="114" font-size="15" text-anchor="start" fill="#b9c5d2">três máquinas reservadas</text><text x="90" y="163" font-size="15" text-anchor="end" fill="#b9c5d2">sáb 9h50</text><circle cx="104" cy="158" r="7" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><g transform="translate(120 146) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="152" y="156" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Sobram 5 kg</text><text x="152" y="176" font-size="15" text-anchor="start" fill="#b9c5d2">as outras cinco já têm dono</text><text x="90" y="225" font-size="15" text-anchor="end" fill="#b9c5d2">seg 8h</text><circle cx="104" cy="220" r="7" fill="#b9c5d2" stroke="#0f1419" stroke-width="2"/><g transform="translate(120 208) scale(1)" fill="none" stroke="#b9c5d2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="152" y="218" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Os 5 kg são lavados</text><text x="152" y="238" font-size="15" text-anchor="start" fill="#b9c5d2">quase dois dias depois</text><text x="90" y="287" font-size="15" text-anchor="end" fill="#b9c5d2">seg 9h15</text><circle cx="104" cy="282" r="7" fill="#c084fc" stroke="#0f1419" stroke-width="2"/><g transform="translate(120 270) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /></g><text x="152" y="280" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">“Viu ele falhar?”</text><text x="152" y="300" font-size="15" text-anchor="start" fill="#b9c5d2">a pergunta de Anselmo</text><text x="90" y="349" font-size="15" text-anchor="end" fill="#b9c5d2">seg 9h25</text><circle cx="104" cy="344" r="7" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><g transform="translate(120 332) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="152" y="342" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Vermelho</text><text x="152" y="362" font-size="15" text-anchor="start" fill="#b9c5d2">o teste roda pela primeira vez</text><text x="90" y="411" font-size="15" text-anchor="end" fill="#b9c5d2">seg 9h40</text><circle cx="104" cy="406" r="7" fill="#34d399" stroke="#0f1419" stroke-width="2"/><g transform="translate(120 394) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="152" y="404" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Verde, com causa</text><text x="152" y="424" font-size="15" text-anchor="start" fill="#b9c5d2">a conta arredonda para cima</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="8.4s" begin="-0s" repeatCount="indefinite" path="M104 34L104 406"/></circle></svg>
```

Às 9h50 de sábado, Glória tinha 5 quilos de cobertor na mão. Três máquinas rodavam o pedido do abrigo. As outras cinco já estavam reservadas. Ela anotou o nome do abrigo em um papel, pediu desculpas e guardou o cesto. Os cobertores foram lavados na segunda, às 8h. Duas famílias esperaram.

Às 9h15 de segunda, Anselmo leu o código e escreveu no canal do time, na frente de todos: "Moema, você viu esse teste falhar alguma vez?".

Ela leu aquilo como acusação. Escreveu "vi que estava passando" e apagou antes de mandar. A resposta verdadeira era outra: ela nunca tinha visto nada. Abriu o arquivo e acrescentou a linha que faltava.

```python rodar falha
def maquinas(peso, capacidade):
    return peso // capacidade


def test_maquinas():
    assert maquinas(23, 6) == 4


test_maquinas()
print("o teste passou")
```

Vermelho, três dias depois de escrito. O teste estava certo desde sexta. Só não tinha sido convidado a falar.

## O conserto cabe em uma linha, e a prova dele também
Para arredondar para cima só com números inteiros, some a capacidade menos um antes de dividir.

```python rodar
def maquinas(peso, capacidade):
    return (peso + capacidade - 1) // capacidade


def test_maquinas():
    assert maquinas(23, 6) == 4
    assert maquinas(24, 6) == 4
    assert maquinas(25, 6) == 5


test_maquinas()
print("23 kg pedem", maquinas(23, 6), "máquinas")
```

Por que somar 5 funciona? Pense em pacotes de 6. Se o peso já fecha pacotes inteiros, somar 5 não chega a completar outro. Se sobrou pelo menos 1 quilo, somar 5 completa mais um. A conta abaixo diz o mesmo com letras.

::: teorema Arredondar para cima com divisão inteira
Para inteiros $p \ge 0$ e $c \ge 1$, o número $\lfloor (p + c - 1)/c \rfloor$ é a menor quantidade de máquinas de capacidade $c$ que comporta o peso $p$.
:::

::: demonstracao
Escreva $p = qc + r$, com $0 \le r < c$. Se $r = 0$, então $p + c - 1 = qc + (c - 1)$, e a divisão inteira dá $q$: são os pacotes cheios. Se $r \ge 1$, então $p + c - 1 = (q+1)c + (r - 1)$, com $0 \le r - 1 < c$, e a divisão dá $q + 1$: os cheios e mais uma máquina para a sobra. Nos dois casos, uma máquina a menos deixaria roupa de fora.
:::

O sinal $\lfloor\ \rfloor$ quer dizer "fique com a parte inteira", o mesmo que `//` faz com números positivos.

## Quanto um verde deve mudar a sua opinião
Dá para medir o que um teste informa. Suponha que, em uma equipe inventada, 20 de cada 100 mudanças chegam com defeito. Um teste pega uma parte delas. Chame essa parte de $d$. Você vê um verde. Qual é a chance de ainda haver defeito?

$$ P(\text{defeito} \mid \text{verde}) = \frac{0{,}2\,(1 - d)}{0{,}2\,(1 - d) + 0{,}8} $$

Em cima ficam as mudanças defeituosas que escaparam. Embaixo, todas as que ficaram verdes: as que escaparam e as 80 que estavam boas. A conta supõe que o teste nunca reprova código bom.

```python rodar
def ainda_com_defeito(pega):
    escapou = 0.20 * (1 - pega)
    return escapou / (escapou + 0.80)


for pega in [0, 0.5, 0.9]:
    print(f"pega {pega:.0%}: depois do verde,", f"{ainda_com_defeito(pega):.1%} de defeito")
```

A primeira linha é o teste de Moema. Ele não pega nada, e por isso o verde dele deixa os mesmos 20% de antes. Um teste que pega metade baixa a dúvida para 11,1%. Nenhum deles chega a zero.

**Em uma frase:** o valor de um verde é medido pela chance que o teste tinha de ficar vermelho.

# linhas
## O assert é um if que sabe parar o programa
A referência do Python descreve o `assert` como um atalho. A linha `assert x == 4` faz o mesmo que perguntar se a comparação é falsa e, nesse caso, provocar um `AssertionError` [@pyassert]. Você já conhece as duas peças: o `if` e o `raise`.

Isso explica três coisas que confundem no começo:

- **Por que ele não mostra nada quando passa.** Um `if` falso também não mostra.
- **Por que o segundo `assert` às vezes não roda.** O erro interrompe a função no primeiro que falha. O que vem depois fica sem resposta, nem boa nem ruim.
- **Por que ele não serve para barrar dado de cliente.** Há um modo de rodar o Python, com a opção `-O`, em que todos os `assert` são ignorados [@pyassert]. Para recusar um peso negativo, use `raise`, como em [aula:raise].

## Faça a falha contar o que veio
A mensagem crua mostra a linha, e não o valor. Moema viu `assert maquinas(23, 6) == 4` e precisou refazer a conta para descobrir que tinha vindo 3. O `assert` aceita uma mensagem depois da vírgula.

```python rodar falha
def maquinas(peso, capacidade):
    return peso // capacidade


veio = maquinas(23, 6)
assert veio == 4, f"23 kg: veio {veio}, esperado 4"
```

O pytest faz isso por você: ele reescreve o `assert` antes de rodar, para poder mostrar os valores de cada lado [@pytestassert]. Até lá, a mensagem escrita à mão poupa uma ida e volta. Cuidado com os parênteses: `assert (veio == 4, "mensagem")` cria uma dupla de valores, e uma dupla com algo dentro conta como verdadeira. O Python atual avisa quando vê isso. Leia o aviso.

## De onde vem o 4
Esta é a linha mais importante do teste, e a única que o computador não pode escrever por você.

A pesquisa chama a fonte da resposta certa de **oráculo**. Um levantamento da área lembra que, quando nenhum método automático serve, a fonte final volta a ser uma pessoa, com o que ela sabe das expectativas e do assunto [@barr2015]. Na Varal Comum, o oráculo não é Moema. É Glória, que sabe que cobertor não fica de fora.

Há bons lugares de onde tirar o esperado:

1. da regra escrita, com a conta feita no papel;
2. de quem usa: "Glória, 23 quilos dão quantas máquinas?";
3. de um caso antigo já conferido por alguém.

E há um lugar ruim: a tela do próprio programa. Mauricio Aniche e colegas observaram 13 pessoas testando em voz alta. Era comum escreverem um teste sabendo que ele falharia, olharem o valor que saiu e então ajustarem o esperado [@aniche2021, p. 13]. Isso tem nome, teste de caracterização, e serve para **descobrir** o que um código desconhecido faz. O perigo é usar o mesmo gesto para **conferir** um código que você acabou de escrever. Aí o programa corrige a própria prova.

## Quatro combinações, e só uma dorme
O código pode estar certo ou errado. O esperado também, porque foi escrito por gente.

```svg alt="Tabela de quatro casos: código certo ou errado por valor esperado certo ou errado. Quando os dois erram igual, o teste fica verde" legenda="A coluna é o código; a linha é o valor que você escreveu. O canto de baixo, à direita, é o perigoso: dois erros iguais dão verde."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><text x="246" y="24" font-size="15" text-anchor="middle" fill="#b9c5d2">o código</text><text x="160" y="48" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">certo</text><text x="320" y="48" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">errado</text><rect x="82" y="60" width="150" height="108" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(143 68) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="157" y="115" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">verde</text><text x="157" y="137" font-size="15" text-anchor="middle" fill="#e6edf3">é o que</text><text x="157" y="157" font-size="15" text-anchor="middle" fill="#e6edf3">queremos</text><rect x="240" y="60" width="150" height="108" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(301 68) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="315" y="115" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">vermelho</text><text x="315" y="137" font-size="15" text-anchor="middle" fill="#e6edf3">o teste achou</text><text x="315" y="157" font-size="15" text-anchor="middle" fill="#e6edf3">o defeito</text><rect x="82" y="178" width="150" height="108" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(143 186) scale(1.17)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="157" y="233" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">vermelho</text><text x="157" y="255" font-size="15" text-anchor="middle" fill="#e6edf3">alarme falso:</text><text x="157" y="275" font-size="15" text-anchor="middle" fill="#e6edf3">mude o esperado</text><rect x="240" y="178" width="150" height="108" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(301 186) scale(1.17)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="315" y="233" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">verde ou não</text><text x="315" y="255" font-size="15" text-anchor="middle" fill="#e6edf3">iguais no erro,</text><text x="315" y="275" font-size="15" text-anchor="middle" fill="#e6edf3">passam calados</text><text x="8" y="106" font-size="15" text-anchor="start" fill="#b9c5d2">esperado</text><text x="8" y="126" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">certo</text><text x="8" y="224" font-size="15" text-anchor="start" fill="#b9c5d2">esperado</text><text x="8" y="244" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">errado</text><rect class="move" x="240" y="178" width="150" height="108" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" keyTimes="0;0.25;0.5;1" values="0;1;0;0"/></rect></svg>
```

O vermelho tem duas causas possíveis, e a primeira reação de quem está começando costuma ser consertar o código. Antes, refaça a conta do esperado à mão. Leva um minuto e separa os dois casos.

O canto de baixo, à direita, é o que tira o sono. Se Moema tivesse escrito `== 3`, usando a mesma ideia do ônibus nos dois lados, o teste rodaria, ficaria verde e estaria defendendo o defeito. Contra esse canto, rodar mais vezes não ajuda. Ajuda uma segunda pessoa, ou a regra escrita por outra mão.

## O que cresceu em Moema foi a frase
A função mudou em uma linha. A mudança que importa para a carreira dela está na mensagem que ela passou a escrever.

| Sexta | Segunda |
|---|---|
| "Pronto e testado." | "Pronto. O teste com 23 kg falhava com a conta antiga (vinha 3) e passa com a nova (vem 4)." |

A primeira frase pede confiança. A segunda entrega a prova, e qualquer pessoa pode repetir. Quem lê não precisa saber se Moema é cuidadosa. Esse é um passo de **autonomia**: no estágio, alguém confere por você; aqui, você entrega a conferência junto. A aula [aula:chegarjunior] conta essa troca por inteiro.

**Em uma frase:** antes de escrever "testado", escreva o que falhava e o que passa.

# quebre
## Quatro testes que não sabem falhar
O teste que ninguém chamou é o mais comum. Há outros três, e todos já enganaram gente experiente.

```svg alt="Quatro cartões com testes que passam sem conferir: não chamado, comparado com ele mesmo, com a falha engolida e sem assert" legenda="Os quatro ficam calados com a função certa e também com a errada. Um teste que só sabe calar não informa."
<svg viewBox="0 0 400 366" font-family="system-ui"><rect width="400" height="366" fill="#0f1419"/><rect x="8" y="8" width="384" height="80" rx="10" fill="#151d27" stroke="#fb8b8b" stroke-width="1.5"/><g transform="translate(20 33.0) scale(1.25)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="64" y="34" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Ninguém chamou</text><text x="64" y="55" font-size="15" text-anchor="start" fill="#e6edf3" font-family="ui-monospace,Menlo,monospace">def test_maquinas(): ...</text><text x="64" y="75" font-size="15" text-anchor="start" fill="#b9c5d2">existe no arquivo e nunca roda</text><rect class="move" x="8" y="8" width="384" height="80" rx="10" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.125;0.25;1" values="0;1;0;0"/></rect><rect x="8" y="98" width="384" height="80" rx="10" fill="#151d27" stroke="#facc15" stroke-width="1.5"/><g transform="translate(20 123.0) scale(1.25)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="64" y="124" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Compara com ela mesma</text><text x="64" y="145" font-size="15" text-anchor="start" fill="#e6edf3" font-family="ui-monospace,Menlo,monospace">assert f(23, 6) == f(23, 6)</text><text x="64" y="165" font-size="15" text-anchor="start" fill="#b9c5d2">vale para qualquer função</text><rect class="move" x="8" y="98" width="384" height="80" rx="10" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.25;0.375;0.5;1" values="0;0;1;0;0"/></rect><rect x="8" y="188" width="384" height="80" rx="10" fill="#151d27" stroke="#c084fc" stroke-width="1.5"/><g transform="translate(20 213.0) scale(1.25)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 12a3 3 0 1 0 6 0a3 3 0 1 0 -6 0" /><path d="M4 6a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2l0 -12" /></g><text x="64" y="214" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">Engole a falha</text><text x="64" y="235" font-size="15" text-anchor="start" fill="#e6edf3" font-family="ui-monospace,Menlo,monospace">except AssertionError: pass</text><text x="64" y="255" font-size="15" text-anchor="start" fill="#b9c5d2">o alarme toca com o fio cortado</text><rect class="move" x="8" y="188" width="384" height="80" rx="10" fill="none" stroke="#c084fc" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.5;0.625;0.75;1" values="0;0;1;0;0"/></rect><rect x="8" y="278" width="384" height="80" rx="10" fill="#151d27" stroke="#f472b6" stroke-width="1.5"/><g transform="translate(20 303.0) scale(1.25)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="64" y="304" font-size="16" text-anchor="start" fill="#f472b6" font-weight="700">Esqueceu o assert</text><text x="64" y="325" font-size="15" text-anchor="start" fill="#e6edf3" font-family="ui-monospace,Menlo,monospace">f(23, 6) == 4</text><text x="64" y="345" font-size="15" text-anchor="start" fill="#b9c5d2">compara e joga a resposta fora</text><rect class="move" x="8" y="278" width="384" height="80" rx="10" fill="none" stroke="#f472b6" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.75;0.875;1" values="0;0;1;0"/></rect></svg>
```

Como descobrir se um teste é um deles? Faça o que se faz com o detector: um pouco de fumaça. Rode o teste contra a função certa e contra uma versão **estragada de propósito**.

```python rodar
def certa(p, c):
    return (p + c - 1) // c


def estragada(p, c):
    return p // c


def confere_a_regra(f):
    assert f(23, 6) == 4


def espelho(f):
    assert f(23, 6) == f(23, 6)


def engole(f):
    try:
        assert f(23, 6) == 4
    except AssertionError:
        pass


def sem_assert(f):
    f(23, 6) == 4


def resultado(teste, f):
    try:
        teste(f)
        return "verde"
    except AssertionError:
        return "vermelho"


for t in [confere_a_regra, espelho, engole, sem_assert]:
    print(
        f"{t.__name__:16} certa: {resultado(t, certa)}", f"| estragada: {resultado(t, estragada)}"
    )
```

Só a primeira linha muda de cor. As outras três são enfeites. Nenhuma ferramenta de contagem perceberia: são quatro testes, todos verdes.

## Sabotar de propósito virou método
Estragar o código para ver se os testes reclamam tem nome: **teste de mutação**. Cada versão estragada é um **mutante**. Se algum teste fica vermelho, o mutante morreu. Se todos ficam verdes, ele sobreviveu, e você achou uma pergunta que ninguém fez.

O Google faz isso com programas, durante a revisão de código. Um estudo com quase 15 milhões de mutantes concluiu que as pessoas expostas a eles passaram a escrever mais testes. Olhando defeitos reais e graves do passado, os autores viram que os mutantes costumavam andar junto com eles [@petrovic2021]. É gente da própria empresa avaliando a ferramenta da casa, e convém lembrar disso.

O mesmo estudo diz onde a técnica para. Ela ajuda a saber se o algoritmo foi escrito direito. Não ajuda a saber se era o algoritmo **certo** [@petrovic2021, p. 9 do arquivo]. Se Moema acreditasse que a regra era arredondar para baixo, todos os mutantes morreriam, e os cobertores ficariam de fora do mesmo jeito.

Você não precisa de ferramenta para começar. Troque um sinal, rode, veja o vermelho, **desfaça**. Faça isso em uma cópia ou com o trabalho já salvo no Git. Sabotagem esquecida vira defeito de verdade.

## Verde não é prova, e às vezes pode ser
Em 1972, ao receber o maior prêmio da computação, Edsger Dijkstra disse que testar mostra que há defeitos e nunca que não há [@dijkstra1972]. Três anos depois, John Goodenough e Susan Gerhart responderam com um teorema: testes bem escolhidos **podem** provar a ausência de erros. A dificuldade é demonstrar que foram bem escolhidos [@goodenough1975].

Os dois têm razão, em condições diferentes. Primeiro, a de Dijkstra.

::: teorema Todo conjunto finito de testes tem um impostor
Seja $f$ a função certa, com infinitas entradas possíveis, e $T$ um conjunto finito de entradas testadas. Existe uma função errada $g$ que passa em todos os testes de $T$.
:::

::: demonstracao
Como $T$ é finito e as entradas são infinitas, há uma entrada $x_0$ fora de $T$. Defina $g(x) = f(x)$ para todo $x \ne x_0$ e $g(x_0) = f(x_0) + 1$. Nas entradas de $T$, $g$ e $f$ são iguais, então $g$ passa. Em $x_0$ ela erra.
:::

Agora, o lado de Goodenough e Gerhart. Se as entradas possíveis são poucas, você pode testar todas, e aí o verde é prova. Uma função que recebe dois `bool` tem quatro entradas. Entre o infinito e o quatro mora quase todo programa, e é ali que se escolhe com cuidado. O programa abaixo mostra seis palpites de conta e quais deles cada caso derruba.

```python rodar
palpites = {
    "p // c": lambda p, c: p // c,
    "round(p / c)": lambda p, c: round(p / c),
    "p // c + 1": lambda p, c: p // c + 1,
    "sempre 4": lambda p, c: 4,
    "p - 19": lambda p, c: p - 19,
    "(p + c - 1) // c": lambda p, c: (p + c - 1) // c,
}
vivos = list(palpites)
for p, c, esperado in [(23, 6, 4), (24, 6, 4), (22, 6, 4), (19, 6, 4), (25, 6, 5)]:
    vivos = [n for n in vivos if palpites[n](p, c) == esperado]
    print(f"{p} kg -> {esperado}: sobram", vivos)
```

O primeiro teste, sozinho, deixa cinco contas de pé. Quatro delas estão erradas. Os casos seguintes vão derrubando, até sobrar uma. Repare que o caso de 22 quilos não derrubou ninguém que ainda estivesse vivo: ele não trouxe notícia. Escolher casos que trazem notícia é o assunto de [aula:casos].

(A palavra `lambda` cria uma função curta sem nome. Ela aparece aqui só para a lista caber na tela.)

## A pergunta de Anselmo podia ter sido feita de outro jeito
Volte ao canal do time, às 9h15 de segunda. Os dois têm razão em alguma coisa.

Anselmo faz essa pergunta a todo mundo, inclusive a si. Ele já aprovou um teste que nunca rodava, anos antes, e sabe como o engano é comum. O que ele não viu foi o lugar: na frente do time, no dia em que o abrigo reclamou, a pergunta soa como "você não testou".

Moema sente que foi exposta, e foi. Ela também percebe que Glória passou o sábado pedindo desculpas por uma conta que não era dela.

O que fazer com a mensagem de sexta? Há duas respostas razoáveis.

**Consertar e seguir.** O código está certo, ninguém perguntou sobre a palavra "testado", e o time tem mais o que fazer. O preço: Glória continua achando que foi azar, e da próxima vez que ler "testado" vai acreditar do mesmo jeito.

**Dizer que o teste não tinha rodado.** O preço: três semanas de casa, e o primeiro texto longo dela no canal é um erro. Pode ser que alguém guarde.

Moema escolheu a segunda, e escreveu em duas partes. No canal: "O teste existia e nunca foi chamado. Quando rodei, falhou. Consertei a conta, e agora a lista de testes mostra quantos rodaram." Para Glória, em pessoa: "Os 5 quilos foram erro da minha conta. O que você precisou dizer ao abrigo?".

Glória contou, e pediu uma coisa que ninguém tinha pensado em fazer: que a tela mostrasse a folga da última máquina. Com ela, dá para oferecer o espaço a outro pedido. Essa conversa valeu mais que o conserto. E Anselmo mandou uma mensagem à parte: "Da próxima vez eu pergunto no privado."

O caminho escolhido teve custo. Na reunião da semana, alguém brincou com o "testado", e Moema não achou graça. A honestidade dela não evitou isso.

## O assistente segue o que o código faz
Peça a um assistente de IA "escreva um teste para esta função" e cole a versão com defeito. Há um risco concreto: ele lê `peso // capacidade`, calcula 3 e escreve `== 3`.

Um estudo mediu esse comportamento. Michael Konstantinou e colegas deram a modelos de linguagem afirmações de teste corretas e perguntaram se estavam certas. Quando o código que ia junto também estava certo, um dos modelos mais novos acertou 92,45% das vezes, na melhor das instruções. Quando o código tinha um defeito plantado, a mesma afirmação correta foi aceita em 65,39% [@konstantinou2024, tabela 7]. O código errado puxou a opinião da máquina.

São testes em Java, defeitos artificiais e modelos que mudam depressa. O número vai envelhecer. O motivo dele demora mais: quem só vê o código só pode responder pelo código. A regra da lavanderia não estava lá.

```svg alt="Duas colunas. Você escreve a regra e vê o vermelho; o assistente escreve a função; você vê o verde e sabota para conferir" legenda="A máquina fica com uma caixa. As outras quatro são as que ensinam, e as que permitem assinar o resultado."
<svg viewBox="0 0 400 413" font-family="system-ui"><rect width="400" height="413" fill="#0f1419"/><text x="100" y="26" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">você</text><text x="300" y="26" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">o assistente</text><path d="M200 12V404" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 5"/><rect x="8" y="42" width="184" height="60" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(16 60) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="48" y="67" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">A regra</text><text x="48" y="89" font-size="15" text-anchor="start" fill="#e6edf3">e o 4, no papel</text><rect class="move" x="8" y="42" width="184" height="60" rx="9" fill="none" stroke="#6aaeff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.1;0.2;1" values="0;1;0;0"/></rect><path d="M100 102L100 107" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M100 116L94 105L106 105z" fill="#b9c5d2"/><rect x="8" y="117" width="184" height="60" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(16 135) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="48" y="142" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">O vermelho</text><text x="48" y="164" font-size="15" text-anchor="start" fill="#e6edf3">com os seus olhos</text><rect class="move" x="8" y="117" width="184" height="60" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.2;0.3;0.4;1" values="0;0;1;0;0"/></rect><path d="M100 177L100 184L300 184L300 183" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M300 192L294 181L306 181z" fill="#b9c5d2"/><rect x="208" y="192" width="184" height="60" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(216 210) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 8l-4 4l4 4" /><path d="M17 8l4 4l-4 4" /><path d="M14 4l-4 16" /></g><text x="248" y="217" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">A função</text><text x="248" y="239" font-size="15" text-anchor="start" fill="#e6edf3">sem tocar no teste</text><rect class="move" x="208" y="192" width="184" height="60" rx="9" fill="none" stroke="#c084fc" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.4;0.5;0.6;1" values="0;0;1;0;0"/></rect><path d="M300 252L300 259L100 259L100 258" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M100 267L94 256L106 256z" fill="#b9c5d2"/><rect x="8" y="267" width="184" height="60" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(16 285) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="48" y="292" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">O verde</text><text x="48" y="314" font-size="15" text-anchor="start" fill="#e6edf3">na sua máquina</text><rect class="move" x="8" y="267" width="184" height="60" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.6;0.7;0.8;1" values="0;0;1;0;0"/></rect><path d="M100 327L100 332" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M100 341L94 330L106 330z" fill="#b9c5d2"/><rect x="8" y="342" width="184" height="60" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(16 360) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /></g><text x="48" y="367" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">A sabotagem</text><text x="48" y="389" font-size="15" text-anchor="start" fill="#e6edf3">falha de novo?</text><rect class="move" x="8" y="342" width="184" height="60" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.8;0.9;1" values="0;0;1;0"/></rect></svg>
```

Enquanto você está aprendendo a testar, há uma divisão que protege o aprendizado. É prática da autora:

- **Você escreve a regra e o esperado**, no papel, com um exemplo.
- **Você vê o vermelho** antes de pedir qualquer coisa.
- **O assistente escreve a função**, com a ordem de não tocar no teste.
- **Você roda, sabota e desfaz.** Se a sabotagem não deixa nada vermelho, o teste volta para a bancada.

Um bom pedido: "Esta é a regra: toda a roupa precisa de máquina, e cada uma leva 6 kg. Este é o teste, que está falhando com 'veio 3, esperado 4'. Proponha a mudança na função. Não altere o teste. Se achar que o teste está errado, diga por quê e pare."

O que não entregar ainda: a escolha do esperado. É a parte que ensina a regra do negócio, e a que você vai precisar defender sozinha quando Glória perguntar. Há mais sobre isso em [aula:iacodigo].

**Não encontramos nesta busca** um estudo que compare iniciantes que escrevem o esperado à mão com iniciantes que pedem à máquina. A recomendação acima é experiência, e não resultado.

# agora
## Exercícios
::: exercicio 1. Verde, vermelho ou mudo?
Sem rodar, diga o que cada linha faz quando `maquinas(23, 6)` devolve 3: (a) `assert maquinas(23, 6) == 4`; (b) `maquinas(23, 6) == 4`; (c) `assert maquinas(23, 6)`; (d) `assert maquinas(23, 6) == maquinas(23, 6)`.
:::

::: solucao
(a) Vermelho. (b) Mudo: compara, dá `False` e joga fora. (c) Verde, por um motivo ruim: o `assert` só quer saber se o valor conta como verdadeiro, e 3 conta. Ele ficaria vermelho apenas se viesse 0. (d) Verde para qualquer função que devolva sempre a mesma coisa.
:::

::: exercicio 2. Ache a causa do vermelho
Um teste diz `assert maquinas(30, 6) == 6`, e a função `(peso + capacidade - 1) // capacidade` devolve 5. Quem está errado? O que você faz primeiro?
:::

::: solucao
Primeiro, a conta no papel: 30 quilos em máquinas de 6 dão 5 cheias, sem sobra. O esperado está errado. É o canto do alarme falso. Mude o teste para 5 e escreva na mensagem por que mudou, porque trocar o esperado sem explicação é igual, visto de fora, a esconder um defeito.
:::

::: exercicio 3. Conserte sem o truque da soma
Escreva `maquinas` com `//` e `%`, sem somar `capacidade - 1`. Depois diga qual caso separa a sua versão de `peso // capacidade + 1`.
:::

::: solucao
```python rodar
def maquinas(peso, capacidade):
    cheias = peso // capacidade
    if peso % capacidade > 0:
        return cheias + 1
    return cheias


assert maquinas(23, 6) == 4
assert maquinas(24, 6) == 4
assert maquinas(0, 6) == 0
print("três casos conferidos")
```
O caso que separa é qualquer peso que feche máquinas inteiras, como 24: `24 // 6 + 1` dá 5, e uma máquina rodaria vazia. O caso do 0 também separa.
:::

::: exercicio 4. A mensagem de segunda-feira
Você descobriu que um teste seu, anunciado como pronto na semana passada, nunca rodou. Ao rodar, ele passou: o código estava certo. Você avisa? Escreva a mensagem em até 60 palavras.
:::

::: solucao
Uma versão: "O teste do cálculo de troco, que anunciei na quinta, não estava sendo chamado. Rodei agora e passa: o código estava certo, por sorte minha, e não por prova. Acrescentei a chamada e confiro o número de testes no fim. Quem copiou o meu arquivo de exemplo pode ter o mesmo problema."

Dê um ponto para cada item, de 0 a 5: diz o que não aconteceu, sem rodeio; diz o estado atual do código; não se elogia nem se castiga; diz o que mudou no processo; avisa quem pode ter herdado o engano. Quem escolhe não avisar pode ter uma razão, a de poupar o time de ruído, e perde o último ponto, que é o mais útil.
:::

::: exercicio 5. Quanto vale o segundo verde
Use a conta da parte "Veja rodar". Uma equipe tem 20% de mudanças com defeito e um teste que pega 50%. (a) Ela roda o mesmo teste duas vezes e fica verde nas duas. Qual a chance de defeito? (b) Ela tem dois testes diferentes, cada um pega 50%, e o que um pega não depende do que o outro pega. Os dois ficam verdes. E agora? (c) Que suposição de (b) costuma ser falsa?
:::

::: solucao
(a) Continua 11,1%. Rodar o mesmo teste no mesmo código dá a mesma resposta e não traz notícia. (b) Escapam dos dois $0{,}5 \times 0{,}5 = 0{,}25$ dos defeitos. A conta fica $0{,}2 \times 0{,}25 / (0{,}2 \times 0{,}25 + 0{,}8) = 0{,}05/0{,}85 \approx 5{,}9\%$. (c) A independência. Dois testes escritos pela mesma pessoa, com a mesma ideia da regra, tendem a deixar escapar os mesmos defeitos. Se fossem idênticos, voltaríamos ao caso (a). Por isso um exemplo trazido por Glória vale mais que o quinto exemplo de Moema.
:::

::: exercicio 6. Um conjunto que prova
Uma máquina só liga se a porta está fechada **e** há saldo. A função `liga(porta_fechada, saldo_ok)` recebe dois valores `bool`. Quantos testes provam que ela está certa para todas as entradas? Por que o teorema do impostor não se aplica? O que ainda pode estar errado?
:::

::: solucao
Quatro testes, um por combinação. O teorema exige infinitas entradas, e aqui são quatro: não sobra $x_0$ fora do conjunto. Mesmo assim, três coisas podem falhar. A regra pode ser outra (e se faltar sabão?). O esperado de algum caso pode estar errado. E alguém pode chamar a função com um valor que não é `bool`. A prova vale para a pergunta que foi feita.
:::

## A sua semana, em minutos
- **Segunda, 10 minutos.** Escolha uma função sua que já tenha teste. Estrague uma linha, rode, veja se fica vermelho, desfaça.
- **Terça, 5 minutos.** Conte quantos testes o seu arquivo tem e quantos rodaram.
- **Quarta, 15 minutos.** Peça a quem usa o programa um exemplo com a resposta. Transforme-o em teste.
- **Quinta, 10 minutos.** Reescreva uma mensagem sua que dizia "testado", com o que falhava e o que passa.
- **Sexta, 5 minutos.** Anote um vermelho da semana e quanto tempo levou entre o defeito nascer e ele aparecer.

# lembrar
## Até onde lemos
Das onze obras desta aula, três foram lidas só no resumo: o levantamento sobre oráculos, o teorema de Goodenough e Gerhart e a tese de Lilian Scatalon. O estudo sobre modelos de linguagem é uma versão de arXiv, que ainda pode mudar. As contas de probabilidade usam números inventados para a aula. A ligação entre esses estudos e a primeira semana de uma pessoa júnior é nossa.

## Um degrau acima
Quem é **pleno** leria a semana de Moema e faria uma pergunta de rotina: onde se vê, sem abrir o código, quantos testes rodaram? A resposta dela seria pôr esse número no lugar em que o time já olha. A partir daí, ninguém precisa lembrar de perguntar.

Quem **dirige** a Varal Comum olharia para a sexta-feira. Alguém combinou que toda tarefa fecharia na sexta com a palavra "pronto". Quem cobra a palavra recebe a palavra. Se a cobrança fosse "mostre o que falhava e o que passa", o engano teria aparecido às 16h40, a tempo do sábado. Esse pedido não custa dinheiro. Custa aceitar que algumas sextas terminem com "ainda não".

## O que ainda está em aberto
::: aberto De onde tirar a resposta certa sem uma pessoa
Não existe saída geral para o problema do oráculo [@barr2015]. Os modelos de linguagem pareciam uma, e o estudo desta aula mostra que eles pendem para o que o código já faz [@konstantinou2024]. **Como investigar:** dar ao modelo a regra escrita por quem usa, e não o código, e medir de novo. **Ameaça:** regras escritas por pesquisadores são mais claras do que as de um sábado cheio.
:::

::: aberto Ver o vermelho muda o que se aprende?
Quase toda recomendação de teste pede para ver a falha primeiro. Não encontramos nesta busca um experimento que isole esse gesto com iniciantes. **Pergunta:** quem é levado a sabotar o próprio código acha mais testes mudos um mês depois? **Método:** duas turmas, a mesma tarefa, sorteio de quem recebe a instrução de sabotar. **Dado:** testes mudos deixados no arquivo final. **Ameaça:** quem recebe a instrução também recebe mais tempo de prática.
:::

## Para a segunda-feira
- Escreva o esperado no papel antes de rodar.
- Veja o vermelho com os seus olhos, uma vez, com um defeito plausível.
- Desconfie de um vermelho dos dois lados: do código e do esperado.
- Troque "testado" por "falhava com isto, passa com aquilo".
- Pergunte a quem usa o que a sobra significa. No ônibus, é troco. Na lavanderia, é cobertor.
