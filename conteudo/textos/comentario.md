# ideia
## O comentário guarda o que a linha não consegue dizer
Um programa mostra o que o computador deve fazer. Ele não mostra o que quase foi feito, o que alguém tentou e desistiu, nem a regra da casa que obrigou aquele número a ser 6h40. Essas coisas moram na cabeça de quem escreveu. O comentário é o jeito de tirá-las de lá.

Em uma frase: se a informação já está na linha, não a repita; se ela só existe na sua memória, escreva.

::: definicao Comentário
No Python, comentário é o trecho que começa em uma cerquilha `#` fora de um texto entre aspas e vai até o fim daquela linha. As regras da linguagem ignoram o que está ali [@pylex, seção 2.1.3].
:::

A definição tem uma consequência que esta aula vai seguir até o fim. **Se o Python ignora o comentário, ele também não confere o comentário.** Um horário errado no código aparece na tela, e alguém reclama. Um horário errado no comentário não aparece em lugar nenhum. Fica ali, com cara de verdade, até o dia em que uma pessoa acredita.

## Quatro coisas que valem um comentário
| O que é | Pergunta que ele responde | Exemplo |
|---|---|---|
| Motivo | por que assim, e não de outro jeito? | `# O portão fecha às 7h.` |
| Limite | até onde isto vale? | `# Vale só enquanto a cantina estiver em obra.` |
| Cuidado | o que quebra se alguém mexer? | `# Outro programa lê esta linha. Avise a portaria.` |
| Pendência | o que falta, e quem resolve? | `# Falta o preço de janeiro. Perguntar a Ivo até 10/12.` |

O que a linha **faz** ficou fora da tabela. Quem lê consegue descobrir isso sozinho. E, se não consegue, o melhor conserto costuma ser na própria linha, com um nome mais claro. A aula [aula:nomes] cuida disso.

# imagine
## O lápis na partitura acerta no tom e esconde a data
A comparação com a partitura acerta em duas coisas: o recado não vira som, e quem escreve pensa em quem vai ensaiar amanhã.

Ela esconde a parte perigosa. Na partitura, as notas não mudam. O recado "respirar aqui" continua certo daqui a vinte anos. No programa, a linha muda, e o lápis fica. É como se alguém trocasse as notas durante a noite e deixasse os recados antigos por cima.

Uma imagem melhor para esse lado é a da placa "tinta fresca". Ela é útil hoje. Na semana que vem, a parede secou, e a placa ainda manda as pessoas darem a volta.

# preveja
## Quem lê o comentário primeiro acredita nele
Faça um teste com o código abaixo. Antes de olhar a segunda linha com calma, responda: a que horas abre a raia?

```python
# A raia 4 abre às 17h.
print("Raia 4: 18h às 20h")
```

Se você hesitou, viu o problema inteiro em duas linhas. O comentário está em português comum e chega antes. O código exige mais atenção. É natural confiar no que se entende primeiro.

Repare também no que você **não** sabe: qual das duas linhas está certa. O código é o que a tela mostra. O comentário talvez seja o que alguém queria. Pode ser que a pessoa tenha mudado o horário e esquecido o recado. Pode ser que tenha errado o horário e o recado seja a única pista. O programa roda bem nos dois casos.

## A nossa opinião sobre comentários é melhor do que o efeito medido
Sebastian Nielebock e colegas pediram a 277 pessoas, 50 iniciantes e 227 profissionais, que fizessem pequenas tarefas em programas curtos. Havia três versões do mesmo código: sem comentários, com comentários ao lado das linhas e com comentários de documentação, que descrevem uma parte inteira. O efeito em acertar e em demorar foi quase nenhum [@nielebock2018, p. 19].

A parte curiosa vem depois. Perguntadas, as pessoas disseram que comentários ajudam. Entre os profissionais, 132 acharam que eles diminuem o tempo de forma moderada ou grande, e 37 que não [@nielebock2018, p. 22].

::: limite O que esse estudo não autoriza a dizer
Os programas tinham menos de trinta linhas e faziam contas conhecidas. Em um programa assim há pouco a explicar. Os próprios autores dizem que comentários continuam úteis e que não se deve esperar demais deles [@nielebock2018, p. 27]. O estudo não testou o caso desta aula: um motivo que **não está** no código e que ninguém consegue deduzir.
:::

Fique com duas ideias. Encher de comentários um programa curto e claro não o torna mais fácil de entender. E a sensação de que ajudou não prova que ajudou.

# rodar
## Quinta-feira, 14h: Davi encontra duas verdades
*A piscina, as pessoas e os horários desta história são inventados.*

Davi tem 19 anos e estagia na administração da Piscina do Morro, que é pública e tem seis raias. Um programa pequeno imprime a folha de horários do portão. Soraia, que o escreveu, orienta Davi e está de folga até segunda. A tarefa dele é imprimir a folha de sexta.

Ele abre o arquivo e lê:

```python rodar
print("PISCINA DO MORRO, SEXTA")
print("Raias 1 a 3: 7h às 20h")
# A raia 4 abre às 17h.
print("Raia 4: 18h às 20h")
print("Raias 5 e 6: 7h às 16h")
```

O comentário diz 17h. A tela diz 18h. Davi pensa assim: "o comentário foi escrito por uma pessoa, com calma; o número deve ter sido digitado com pressa". Parece razoável. Ele troca o 18 por 17, imprime e prega a folha no portão. Fica satisfeito: achou um erro sozinho.

## Sexta-feira, 17h: 22 pessoas de touca
A turma de hidroginástica da raia 4 chega às 17h, porque a folha dizia 17h. São 22 pessoas. O piso está ensaboado, e Juarez, da limpeza, está no meio dele com uma escova.

Juarez explica que a limpeza daquele lado termina às 17h45, desde outubro. Antes era de manhã. As pessoas esperam em pé, de touca, por uma hora. Uma senhora vai embora, porque o neto sai da escola às 18h. Juarez termina correndo e fica sem o intervalo dele.

```svg alt="Quatro momentos: em setembro o recado de 17h é verdade; em outubro a linha muda para 18h e o recado fica; na sexta Davi acredita no recado e 22 pessoas encontram o piso ensaboado; na segunda o recado novo conta o motivo" legenda="Desça pelo tempo. O recado nasceu certo e ficou falso sem que ninguém o tocasse."
<svg viewBox="0 0 400 370" font-family="system-ui"><rect width="400" height="370" fill="#0f1419"/><rect x="14" y="12" width="372" height="70" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><g transform="translate(26 34) scale(1.17)" fill="none" stroke="#b9c5d2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><text x="68" y="32" font-size="15" text-anchor="start" fill="#b9c5d2" font-weight="700">Setembro</text><text x="68" y="53" font-size="15" text-anchor="start" fill="#e6edf3">o recado diz 17h, e é verdade</text><text x="68" y="73" font-size="15" text-anchor="start" fill="#b9c5d2">a limpeza é de manhã</text><rect class="move" x="14" y="12" width="372" height="70" rx="9" fill="none" stroke="#b9c5d2" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.125;0.25;1" values="0;1;0;0"/></rect><path d="M200 82L200 93" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 102L194 91L206 91z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.0s" repeatCount="indefinite" path="M200 82L200 102"/></circle><rect x="14" y="104" width="372" height="70" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(26 126) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="68" y="124" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Outubro</text><text x="68" y="145" font-size="15" text-anchor="start" fill="#e6edf3">a linha muda para 18h</text><text x="68" y="165" font-size="15" text-anchor="start" fill="#b9c5d2">o recado fica com 17h</text><rect class="move" x="14" y="104" width="372" height="70" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.25;0.375;0.5;1" values="0;0;1;0;0"/></rect><path d="M200 174L200 185" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 194L194 183L206 183z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.4s" repeatCount="indefinite" path="M200 174L200 194"/></circle><rect x="14" y="196" width="372" height="70" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(26 218) scale(1.17)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="68" y="216" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Sexta, 17h</text><text x="68" y="237" font-size="15" text-anchor="start" fill="#e6edf3">Davi acreditou no recado</text><text x="68" y="257" font-size="15" text-anchor="start" fill="#b9c5d2">22 pessoas e um piso ensaboado</text><rect class="move" x="14" y="196" width="372" height="70" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.5;0.625;0.75;1" values="0;0;1;0;0"/></rect><path d="M200 266L200 277" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 286L194 275L206 275z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.8s" repeatCount="indefinite" path="M200 266L200 286"/></circle><rect x="14" y="288" width="372" height="70" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(26 310) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="68" y="308" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Segunda</text><text x="68" y="329" font-size="15" text-anchor="start" fill="#e6edf3">o recado novo conta o motivo</text><text x="68" y="349" font-size="15" text-anchor="start" fill="#b9c5d2">piso lavado até as 17h45</text><rect class="move" x="14" y="288" width="372" height="70" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" keyTimes="0;0.75;0.875;1" values="0;0;1;0"/></rect></svg>
```

## O que cada um viu
Davi manda mensagem para Soraia, mesmo na folga: "O seu comentário estava certo, e deu tudo errado". Ela responde às 19h: "O comentário era de setembro. Em outubro eu mudei a linha e não mudei o recado. A culpa também é minha".

Vale olhar a cena de três lugares.

- **Davi** viu duas informações que se contradiziam e escolheu uma. Ele não escolheu mal. Ele escolheu **sozinho**, sem dizer a ninguém que havia uma escolha.
- **Soraia** fez a parte difícil, que era mudar o horário, e esqueceu a fácil. Ela não releu a linha de cima porque sabia de cor o que estava escrito. Só não sabia mais que era falso.
- **Juarez** sabia a resposta desde outubro. Ninguém lhe perguntou, porque ninguém imagina que a limpeza tenha a ver com o programa.

## O recado que faltava
Na segunda-feira, os três se reúnem na portaria por dez minutos. Juarez conta a regra, e Davi escreve:

```python rodar
print("PISCINA DO MORRO, SEXTA")
print("Raias 1 a 3: 7h às 20h")
# A limpeza do piso termina às 17h45. Antes disso, escorrega.
# Se o horário da limpeza mudar, mude aqui (Juarez avisa).
print("Raia 4: 18h às 20h")
print("Raias 5 e 6: 7h às 16h")
```

A tela é a mesma de quinta. O que mudou foi a próxima pessoa. Quem quiser adiantar a raia para 17h agora sabe **o que vai encontrar no chão**, e com quem falar.

Compare os dois recados. O antigo repetia o horário, e por isso envelheceu junto com ele. O novo não diz a que horas a raia abre. Diz por que não abre antes. Se amanhã alguém trocar 18h por 18h30, o recado continua verdadeiro.

**Em uma frase:** comentário que repete o número envelhece com o número; comentário que conta o motivo dura mais.

# linhas
## O que o Python faz com o recado
Antes de executar, o Python corta o texto em peças e monta com elas uma estrutura, que diz o que será feito e em que ordem. O nome dela é **árvore sintática**. O comentário é visto na hora do corte e não entra na árvore.

```svg alt="Um trecho com recado e ordem se divide. A ordem vai para a árvore e roda. O recado vai para as pessoas, e ninguém confere se é verdade" legenda="O lado azul é do Python. O lado amarelo é de quem lê, e termina na caixa tracejada: a conferência só existe se alguém a fizer."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><rect x="14" y="14" width="372" height="58" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text font-family="monospace" xml:space="preserve" x="26" y="38" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700"># a limpeza acaba 17h45</text><text font-family="monospace" xml:space="preserve" x="26" y="60" font-size="15" text-anchor="start" fill="#b9c5d2">print("Raia 4: 18h às 20h")</text><path d="M110 72L110 113" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M110 122L104 111L116 111z" fill="#6aaeff"/><path d="M290 72L290 113" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M290 122L284 111L296 111z" fill="#b9c5d2"/><text x="122" y="102" font-size="15" text-anchor="start" fill="#6aaeff">a ordem</text><text x="280" y="102" font-size="15" text-anchor="end" fill="#b9c5d2">o recado</text><rect x="14" y="126" width="178" height="82" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(26 154) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M3 19a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M17 19a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M6.5 17.5l5.5 -4.5l5.5 4.5" /><path d="M12 7l0 6" /></g><text x="66" y="156" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Árvore</text><text x="66" y="178" font-size="15" text-anchor="start" fill="#b9c5d2">o que será</text><text x="66" y="198" font-size="15" text-anchor="start" fill="#b9c5d2">feito</text><rect x="208" y="126" width="178" height="82" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(220 154) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="260" y="156" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Pessoas</text><text x="260" y="178" font-size="15" text-anchor="start" fill="#b9c5d2">quem mexer</text><text x="260" y="198" font-size="15" text-anchor="start" fill="#b9c5d2">amanhã</text><path d="M103 208L103 231" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M103 240L97 229L109 229z" fill="#34d399"/><rect x="14" y="244" width="178" height="44" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(26 254) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7l5 5l-5 5" /><path d="M12 19l7 0" /></g><text x="60" y="272" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">roda</text><path d="M297 208L297 231" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M297 240L291 229L303 229z" fill="#fb8b8b"/><rect x="208" y="244" width="178" height="44" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(220 254) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="254" y="272" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">ninguém confere</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M110 72L110 122"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M290 72L290 122"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="1.8s" begin="-0s" repeatCount="indefinite" path="M103 208L103 240"/></circle></svg>
```

Dá para conferir. O programa abaixo monta a árvore de duas versões da mesma linha, uma com dois comentários e outra sem nenhum, e pergunta se são iguais. Leia só a resposta: `True` quer dizer "sim, são iguais".

```python rodar
import ast

com = """# A limpeza acaba às 17h45
print("Raia 4: 18h às 20h")  # antes, escorrega
"""
sem = """print("Raia 4: 18h às 20h")
"""
print(ast.dump(ast.parse(com)) == ast.dump(ast.parse(sem)))
```

Se a árvore é a mesma, o que o programa faz é o mesmo. Daí sai uma garantia boa: **você pode acrescentar um comentário em um programa que está funcionando sem medo de quebrá-lo**. É uma das primeiras contribuições que se pode fazer em um código que ainda não se entende por inteiro, desde que o que se escreve seja verdade.

## A exceção que cabe em uma linha
Quase toda regra tem um canto estranho, e esta também tem. Se um comentário na primeira ou na segunda linha tiver a forma `coding:` seguida de um nome, o Python o lê. Ele usa o nome para saber com que tabela de letras o arquivo foi gravado [@pylex, seção 2.1.4].

O arquivo abaixo foi gravado do jeito comum, em UTF-8, e o comentário diz que é outra tabela:

```shell rodar
printf '# coding: latin-1\nprint("Sábado")\n' > aviso.py
python3 aviso.py
```

O comentário mentiu sobre a tabela, e o acento saiu estragado. A aula [aula:print] explica de onde vêm esses dois sinais no lugar do `á`. Você quase nunca vai escrever essa linha. Se a encontrar em um arquivo antigo, agora sabe que ela é a única que não pode ser apagada sem pensar.

## Três enganos com a cerquilha
**O parêntese que ficou dentro do recado.** Tudo depois do `#` some, inclusive o que fazia falta:

```python rodar falha
print("Raia 4: 18h às 20h"  # fecha antes)
```

A pessoa vê um `)` no fim da linha. O Python não vê, porque ele está dentro do comentário. O conserto é fechar o parêntese **antes** da cerquilha.

**O recado de várias linhas.** O comentário acaba no fim da linha. A linha de baixo precisa da própria cerquilha. Quase todo editor põe e tira a cerquilha de várias linhas de uma vez; procure o comando no menu do seu.

**As três aspas.** Em textos da internet você verá recados entre `"""` e `"""`. Isso não é comentário: é um texto, que o Python lê e guarda por um instante, sem mostrar. Funciona, e tem outro uso no curso, mais adiante. Para um recado, use `#`.

## Onde pôr, e em que língua
O guia de estilo do Python, chamado PEP 8, dá conselhos que quase todo time segue. O recado fica logo acima da linha que explica, com a mesma margem dela. O comentário no fim da linha se usa com parcimônia. As frases são completas. E a regra mais forte de todas: comentário que contradiz o código é pior do que comentário nenhum, e atualizar os comentários é prioridade quando o código muda [@pep8, seção sobre comentários].

O mesmo guia pede comentários em inglês, a menos que se tenha quase certeza de que só vai ler quem fala a sua língua. Ele foi escrito para o código da própria linguagem, lido no mundo todo. Na Piscina do Morro, quem lê é Soraia, Davi e quem vier depois. Português é a escolha certa ali. No trabalho, pergunte qual é a combinação da casa e siga.

## Preciso mesmo deste comentário?
```svg alt="Quatro perguntas em sequência: a linha já diz isso, um nome melhor resolveria, isto é história do que mudou, estou pedindo desculpas. Cada sim leva a uma saída. Quatro nãos levam a escrever o motivo e quem avisar" legenda="Responda de cima para baixo. O comentário só nasce depois de quatro respostas não."
<svg viewBox="0 0 400 410" font-family="system-ui"><rect width="400" height="410" fill="#0f1419"/><rect x="14" y="14" width="212" height="60" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="24" y="39" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">A linha já diz</text><text x="24" y="61" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">isso?</text><path d="M226 44L253 44" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M262 44L251 38L251 50z" fill="#6aaeff"/><text x="232" y="34" font-size="15" text-anchor="start" fill="#6aaeff">sim</text><rect x="266" y="14" width="122" height="60" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="276" y="39" font-size="15" text-anchor="start" fill="#e6edf3">não</text><text x="276" y="61" font-size="15" text-anchor="start" fill="#e6edf3">escreva</text><path d="M120 74L120 87" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M120 96L114 85L126 85z" fill="#b9c5d2"/><text x="132" y="91" font-size="15" text-anchor="start" fill="#b9c5d2">não</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.0s" repeatCount="indefinite" path="M120 74L120 96"/></circle><rect x="14" y="98" width="212" height="60" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="24" y="123" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Um nome melhor</text><text x="24" y="145" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">resolveria?</text><path d="M226 128L253 128" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M262 128L251 122L251 134z" fill="#c084fc"/><text x="232" y="118" font-size="15" text-anchor="start" fill="#c084fc">sim</text><rect x="266" y="98" width="122" height="60" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="276" y="123" font-size="15" text-anchor="start" fill="#e6edf3">troque</text><text x="276" y="145" font-size="15" text-anchor="start" fill="#e6edf3">o nome</text><path d="M120 158L120 171" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M120 180L114 169L126 169z" fill="#b9c5d2"/><text x="132" y="175" font-size="15" text-anchor="start" fill="#b9c5d2">não</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.4s" repeatCount="indefinite" path="M120 158L120 180"/></circle><rect x="14" y="182" width="212" height="60" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="24" y="207" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Isto é história</text><text x="24" y="229" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">do que mudou?</text><path d="M226 212L253 212" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M262 212L251 206L251 218z" fill="#facc15"/><text x="232" y="202" font-size="15" text-anchor="start" fill="#facc15">sim</text><rect x="266" y="182" width="122" height="60" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="276" y="207" font-size="15" text-anchor="start" fill="#e6edf3">vai para</text><text x="276" y="229" font-size="15" text-anchor="start" fill="#e6edf3">a entrega</text><path d="M120 242L120 255" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M120 264L114 253L126 253z" fill="#b9c5d2"/><text x="132" y="259" font-size="15" text-anchor="start" fill="#b9c5d2">não</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.8s" repeatCount="indefinite" path="M120 242L120 264"/></circle><rect x="14" y="266" width="212" height="60" rx="9" fill="#3a1f31" stroke="#f472b6" stroke-width="2"/><text x="24" y="291" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Estou pedindo</text><text x="24" y="313" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">desculpas?</text><path d="M226 296L253 296" fill="none" stroke="#f472b6" stroke-width="2.5"/><path d="M262 296L251 290L251 302z" fill="#f472b6"/><text x="232" y="286" font-size="15" text-anchor="start" fill="#f472b6">sim</text><rect x="266" y="266" width="122" height="60" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="276" y="291" font-size="15" text-anchor="start" fill="#e6edf3">conserte</text><text x="276" y="313" font-size="15" text-anchor="start" fill="#e6edf3">a linha</text><path d="M120 326L120 339" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M120 348L114 337L126 337z" fill="#b9c5d2"/><text x="132" y="343" font-size="15" text-anchor="start" fill="#b9c5d2">não</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-1.2000000000000002s" repeatCount="indefinite" path="M120 326L120 348"/></circle><rect x="14" y="350" width="372" height="46" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(24 361) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16 18a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2m0 -12a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2m-7 12a6 6 0 0 1 6 -6a6 6 0 0 1 -6 -6a6 6 0 0 1 -6 6a6 6 0 0 1 6 6" /></g><text x="58" y="379" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Escreva o motivo e quem avisar</text></svg>
```

A primeira pergunta do desenho corta a maioria dos comentários ruins. A última evita que o recado vire uma desculpa. "Esta parte é confusa, desculpe" gasta uma linha e deixa a confusão no lugar.

# quebre
## Código e comentário se separam, e isso foi medido
O caso da piscina é comum. Fengcai Wen e colegas examinaram a história completa de 1.500 sistemas para ver quando uma mudança no código vem acompanhada de mudança no comentário, e descrevem em que tipos de mudança os dois tendem a se desencontrar [@wen2019].

Uma revisão de Pooja Rani e colegas partiu de 2.353 artigos sobre qualidade de comentários e ficou com 47. Encontrou 21 qualidades diferentes que um comentário deveria ter. A que a pesquisa mais estuda é justamente a **coerência** com o código [@rani2022, p. 1 e 2]. Quase todos os estudos são sobre Java, então o que se sabe de Python é menos.

## Recado desatualizado anda junto com defeito
Shiva Radmanesh e colegas olharam oito projetos abertos e perguntaram: quando uma mudança deixa o comentário para trás, a chance de defeito logo depois é maior? A resposta foi sim, com um tamanho que depende da janela [@radmanesh2024, p. 14].

| Prazo depois da mudança | Razão de chances |
|---|---|
| uma semana | 1,52 |
| duas semanas | 1,14 |

**Razão de chances** é uma medida que engana na leitura rápida, então vale abrir. Na tabela geral de duas semanas do artigo, entre as mudanças ligadas a comentário desatualizado, 7.021 foram seguidas de defeito e 6.654 não foram. Entre as normais, 102.076 foram e 110.542 não. Divida em cada grupo:

$$ \frac{7021}{6654} \approx 1{,}055 \qquad \frac{102076}{110542} \approx 0{,}923 \qquad \frac{1{,}055}{0{,}923} \approx 1{,}14 $$

Agora a mesma coisa em porcentagem: 51,3% contra 48,0%. São pouco mais de três pontos de diferença. É real, e é bem menos do que "14% mais defeitos" faz parecer.

::: debate O comentário velho causa o defeito?
O estudo mostra que as duas coisas andam juntas, e não que uma produz a outra. Pode ser que o recado falso engane alguém, como enganou Davi. Pode ser também que a pressa faça as duas coisas ao mesmo tempo: esquecer o comentário e errar a linha. Os autores usaram um modelo de linguagem para decidir quais comentários estavam desatualizados, e avisam que ele também erra [@radmanesh2024, p. 17]. Para a sua rotina, a conclusão é a mesma nos dois casos: comentário que não bate com o código é sinal de parar e olhar.
:::

## Código desligado também é um recado, e quase sempre mudo
A primeira passada ensinou a desligar uma linha com `#`. Tri Minh Triet Pham e Jinqiu Yang estudaram isso em seis projetos. Em alguns períodos, até 20% das mudanças mexiam em código desligado, sobretudo no começo do projeto. A maior parte do que se desliga acaba removida, e só uns 10% foram religados ao menos uma vez [@pham2020, p. 1 e 2].

Isso combina com o conselho da primeira passada. Desligar por uma tarde, para testar, faz parte do trabalho. Se a linha vai dormir desligada, ela precisa de um recado com três coisas: **por que** saiu, **o que** a traria de volta e **quem** decide. Sem isso, ninguém liga e ninguém apaga, porque todo mundo imagina que outra pessoa sabe.

## "Falta fazer" sem nome não é pendência
Muita gente marca o que falta com a palavra `TODO`, "a fazer" em inglês. Haoye Wang e colegas leram 2.863 desses recados em cem projetos conhecidos e classificaram 46,7% como de baixa qualidade: ambíguos, incompletos ou sem utilidade [@wang2024].

| Recado | Problema | Versão que alguém consegue resolver |
|---|---|---|
| `# TODO arrumar` | arrumar o quê? | `# Falta o feriado de 20/11. Perguntar à portaria.` |
| `# TODO ver com Ivo` | ver o quê, até quando? | `# Ivo confirma o preço de janeiro até 10/12.` |
| `# provisório` | provisório até quando? | `# Vale até a cantina reabrir, prevista para março.` |

## Pedir à inteligência artificial que comente
É tentador colar o programa em um assistente e pedir: "comente este código". Sungmin Kang e colegas conferiram à mão 540 comentários feitos assim, por três modelos. No melhor deles, cerca de um em cada cinco afirmava algo errado sobre o que o programa faz [@kang2024, p. 1].

```svg alt="Cinquenta quadros, cada um valendo dois em cada cem comentários. Nove estão marcados em vermelho, com um x: 18% com afirmação errada" legenda="Conte os quadros marcados com x. Por fora, os errados se pareciam com os outros. Dados de Kang, Milliken e Yoo, com GPT-4."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#b9c5d2">Comentários escritos pelo melhor dos três modelos</text><rect x="22" y="44" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M28 54h14M28 62h9" stroke="#34d399" stroke-width="2.5"/><rect x="59" y="44" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M65 54h14M65 62h9" stroke="#34d399" stroke-width="2.5"/><rect x="96" y="44" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M102 54h14M102 62h9" stroke="#34d399" stroke-width="2.5"/><rect x="133" y="44" width="26" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M140 52l12 12M152 52l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect class="move" x="130" y="41" width="32" height="34" rx="6" fill="none" stroke="#facc15" stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;0" /></rect><rect x="170" y="44" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M176 54h14M176 62h9" stroke="#34d399" stroke-width="2.5"/><rect x="207" y="44" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M213 54h14M213 62h9" stroke="#34d399" stroke-width="2.5"/><rect x="244" y="44" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M250 54h14M250 62h9" stroke="#34d399" stroke-width="2.5"/><rect x="281" y="44" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M287 54h14M287 62h9" stroke="#34d399" stroke-width="2.5"/><rect x="318" y="44" width="26" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M325 52l12 12M337 52l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect class="move" x="315" y="41" width="32" height="34" rx="6" fill="none" stroke="#facc15" stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;0" /></rect><rect x="355" y="44" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M361 54h14M361 62h9" stroke="#34d399" stroke-width="2.5"/><rect x="22" y="82" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M28 92h14M28 100h9" stroke="#34d399" stroke-width="2.5"/><rect x="59" y="82" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M65 92h14M65 100h9" stroke="#34d399" stroke-width="2.5"/><rect x="96" y="82" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M102 92h14M102 100h9" stroke="#34d399" stroke-width="2.5"/><rect x="133" y="82" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M139 92h14M139 100h9" stroke="#34d399" stroke-width="2.5"/><rect x="170" y="82" width="26" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M177 90l12 12M189 90l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect class="move" x="167" y="79" width="32" height="34" rx="6" fill="none" stroke="#facc15" stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;0" /></rect><rect x="207" y="82" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M213 92h14M213 100h9" stroke="#34d399" stroke-width="2.5"/><rect x="244" y="82" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M250 92h14M250 100h9" stroke="#34d399" stroke-width="2.5"/><rect x="281" y="82" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M287 92h14M287 100h9" stroke="#34d399" stroke-width="2.5"/><rect x="318" y="82" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M324 92h14M324 100h9" stroke="#34d399" stroke-width="2.5"/><rect x="355" y="82" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M361 92h14M361 100h9" stroke="#34d399" stroke-width="2.5"/><rect x="22" y="120" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M28 130h14M28 138h9" stroke="#34d399" stroke-width="2.5"/><rect x="59" y="120" width="26" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M66 128l12 12M78 128l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect class="move" x="56" y="117" width="32" height="34" rx="6" fill="none" stroke="#facc15" stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;0" /></rect><rect x="96" y="120" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M102 130h14M102 138h9" stroke="#34d399" stroke-width="2.5"/><rect x="133" y="120" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M139 130h14M139 138h9" stroke="#34d399" stroke-width="2.5"/><rect x="170" y="120" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M176 130h14M176 138h9" stroke="#34d399" stroke-width="2.5"/><rect x="207" y="120" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M213 130h14M213 138h9" stroke="#34d399" stroke-width="2.5"/><rect x="244" y="120" width="26" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M251 128l12 12M263 128l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect class="move" x="241" y="117" width="32" height="34" rx="6" fill="none" stroke="#facc15" stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;0" /></rect><rect x="281" y="120" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M287 130h14M287 138h9" stroke="#34d399" stroke-width="2.5"/><rect x="318" y="120" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M324 130h14M324 138h9" stroke="#34d399" stroke-width="2.5"/><rect x="355" y="120" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M361 130h14M361 138h9" stroke="#34d399" stroke-width="2.5"/><rect x="22" y="158" width="26" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M29 166l12 12M41 166l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect class="move" x="19" y="155" width="32" height="34" rx="6" fill="none" stroke="#facc15" stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;0" /></rect><rect x="59" y="158" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M65 168h14M65 176h9" stroke="#34d399" stroke-width="2.5"/><rect x="96" y="158" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M102 168h14M102 176h9" stroke="#34d399" stroke-width="2.5"/><rect x="133" y="158" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M139 168h14M139 176h9" stroke="#34d399" stroke-width="2.5"/><rect x="170" y="158" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M176 168h14M176 176h9" stroke="#34d399" stroke-width="2.5"/><rect x="207" y="158" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M213 168h14M213 176h9" stroke="#34d399" stroke-width="2.5"/><rect x="244" y="158" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M250 168h14M250 176h9" stroke="#34d399" stroke-width="2.5"/><rect x="281" y="158" width="26" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M288 166l12 12M300 166l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect class="move" x="278" y="155" width="32" height="34" rx="6" fill="none" stroke="#facc15" stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;0" /></rect><rect x="318" y="158" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M324 168h14M324 176h9" stroke="#34d399" stroke-width="2.5"/><rect x="355" y="158" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M361 168h14M361 176h9" stroke="#34d399" stroke-width="2.5"/><rect x="22" y="196" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M28 206h14M28 214h9" stroke="#34d399" stroke-width="2.5"/><rect x="59" y="196" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M65 206h14M65 214h9" stroke="#34d399" stroke-width="2.5"/><rect x="96" y="196" width="26" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M103 204l12 12M115 204l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect class="move" x="93" y="193" width="32" height="34" rx="6" fill="none" stroke="#facc15" stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;0" /></rect><rect x="133" y="196" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M139 206h14M139 214h9" stroke="#34d399" stroke-width="2.5"/><rect x="170" y="196" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M176 206h14M176 214h9" stroke="#34d399" stroke-width="2.5"/><rect x="207" y="196" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M213 206h14M213 214h9" stroke="#34d399" stroke-width="2.5"/><rect x="244" y="196" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M250 206h14M250 214h9" stroke="#34d399" stroke-width="2.5"/><rect x="281" y="196" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M287 206h14M287 214h9" stroke="#34d399" stroke-width="2.5"/><rect x="318" y="196" width="26" height="28" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M324 206h14M324 214h9" stroke="#34d399" stroke-width="2.5"/><rect x="355" y="196" width="26" height="28" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M362 204l12 12M374 204l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect class="move" x="352" y="193" width="32" height="34" rx="6" fill="none" stroke="#facc15" stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;0" /></rect><g transform="translate(14 242) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="48" y="260" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">18% diziam algo errado</text><text x="48" y="282" font-size="15" text-anchor="start" fill="#e6edf3">cada quadro vale 2 em cada 100</text></svg>
```

Os autores testaram também nove técnicas que tentam descobrir sozinhas se um comentário combina com o código. Nenhuma ligação confiável com o acerto apareceu [@kang2024, p. 1]. Ou seja: nem a máquina que escreve garante, nem a máquina que confere. O modelo mais novo pode errar menos. Meça antes de confiar.

Há um limite que nenhuma versão nova resolve. O motivo da raia 4 está no chão molhado e na cabeça de Juarez. **Não está no código.** Um assistente que recebe só o código pode descrever a linha, e você já sabe que essa é a parte que não precisa de comentário. Se ele escrever um motivo, inventou.

O que vale pedir, e como conferir:

1. **"Liste os comentários que parecem contradizer a linha de baixo. Não mude nada."** Você lê cada um da lista. A busca é dela, e a decisão é sua.
2. **"Que perguntas eu deveria fazer a quem escreveu isto?"** As perguntas costumam ser melhores do que as respostas.
3. **"Este recado meu está claro para quem nunca viu a piscina?"** Você escreveu o motivo, e ela ajuda na frase.

Não peça que ela comente o programa inteiro enquanto você está aprendendo. Explicar uma linha com as suas palavras é o exercício. Se a máquina o faz, você fica com um arquivo cheio de recados e sem a explicação.

## O que Davi podia ter feito na quinta, às 14h
Havia mais de um caminho, e cada um custava alguma coisa.

| Caminho | O que ganha | O que custa |
|---|---|---|
| Deixar o 18h, que já estava no ar, e perguntar na segunda | ninguém é surpreendido na sexta | se o comentário fosse o certo, uma hora de raia ficaria parada |
| Mandar uma mensagem a Soraia na folga | a resposta vem de quem escreveu | incomoda quem está descansando, por uma dúvida que outra pessoa podia tirar |
| Descer até a piscina e olhar a raia 4 às 17h, ou perguntar a quem trabalha lá | a resposta vem do chão, e não do papel | vinte minutos, e a vergonha de dizer que não sabe o horário |

O terceiro é o que costuma faltar. Quando o código e o comentário discordam, **nenhum dos dois é prova**. A prova está fora do programa.

Se nada disso fosse possível, restava a saída mais curta: não mudar, e escrever a dúvida. "Imprimi com 18h, como estava. O comentário diz 17h. Qual vale?" São onze palavras. Elas entregam o trabalho e mostram a escolha, em vez de escondê-la.

::: exercicio Escreva a pergunta de Davi
É quinta, 14h. Soraia está de folga, e Juarez está na piscina. Escreva a mensagem que Davi manda a Juarez, que não programa, em até três frases.
:::
::: solucao
Uma versão: "Oi, Juarez, é o Davi, da administração. Vou imprimir os horários de sexta e achei duas informações sobre a raia 4: uma diz que ela abre às 17h, e a outra, às 18h. Você sabe qual vale e por quê?"

**Correção, de 0 a 5.** Diz para que serve a resposta (1). Mostra as duas informações, sem escolher (1). Não fala em código nem em comentário (1). Pergunta também o motivo (1). Cabe em três frases (1). Quem escreveu "a raia 4 abre às 17h, certo?" perde dois pontos: a pergunta já empurra a resposta, e muita gente diz "certo" para ser gentil.
:::

# agora
## Exercícios
Tente responder antes de abrir a solução.

::: exercicio Quantas linhas aparecem?
```python
# print("Raia 1")
print("Raia 2")  # print("Raia 3")
print("# Raia 4")
```

::: solucao
Duas. A primeira linha inteira é comentário. Na segunda, o que vem depois do `#` some. Na terceira, a cerquilha está dentro das aspas e é texto.

```python rodar
# print("Raia 1")
print("Raia 2")  # print("Raia 3")
print("# Raia 4")
```
:::
:::

::: exercicio Fica, muda ou sai?
Decida o destino de cada recado e diga o motivo.

1. `# mostra o endereço` acima de `print("Rua das Flores, 40")`
2. `# O número mudou em maio. O 38 é da casa vizinha.` acima da mesma linha
3. `# não mexer!!!` acima da mesma linha

::: solucao
O primeiro **sai**: repete a linha. O segundo **fica**: explica um número que alguém poderia "corrigir" para 38. O terceiro **muda**: avisa que há um perigo e não diz qual. Quem escreveu precisa completar: não mexer por quê, e quem pode mexer?
:::
:::

::: exercicio Qual envelhece primeiro?
Dois recados para a linha `print("Oficina: 12 vagas")`. O primeiro diz `# São 12 vagas.` O segundo diz `# Cada mesa tem 4 lugares, e há 3 mesas.` Na semana que vem chega mais uma mesa, e alguém troca 12 por 16. O que acontece com cada recado?

::: solucao
Os dois ficam errados se ninguém os reler. O primeiro só contradiz a linha. O segundo faz mais: mostra **de onde vinha** o 12, e quem trocar o número percebe que precisa trocar o 3 por 4. Um motivo também envelhece. Ele ajuda mais na hora de mudar, porque diz o que verificar.
:::
:::

::: exercicio Ache o parêntese
Por que esta linha falha, se há um `(` e um `)`?

`print("Sala 2"  # subir a escada)`

::: solucao
O `)` está depois da cerquilha, dentro do comentário. Para o Python, a linha acaba em `"Sala 2"` com o parêntese aberto. O certo é `print("Sala 2")  # subir a escada`.
:::
:::

::: exercicio A conta do defeito
Em um conjunto imaginário, 60 de 100 mudanças com comentário velho deram defeito, e 50 de 100 mudanças normais também. Calcule a diferença em pontos e a razão de chances. Qual dos dois números você levaria para uma conversa?

::: solucao
A diferença é de 10 pontos: 60% contra 50%. As chances são $60/40 = 1{,}5$ e $50/50 = 1$, e a razão é 1,5. Alguém que ouve "1,5 vez" pode imaginar 75%, que é 50% vezes 1,5, e estaria errado. Leve as duas porcentagens: elas não precisam de explicação. A razão de chances serve para comparar estudos, e quem a usa precisa dizer o que ela é.
:::
:::

## O recado em branco, para copiar
Escolha um motivo por recado, e apague as linhas que não usar.

```python
# Motivo: ______ (a regra, a pessoa ou o fato que obriga)
# Vale enquanto: ______
# Se mudar, avise: ______
```

Preenchido, no caso da piscina:

```python
# Motivo: o piso da raia 4 é lavado até as 17h45.
# Vale enquanto: a limpeza for à tarde.
# Se mudar, avise: Juarez, na portaria.
```

## A sua semana, em minutos
| Dia | O que fazer | Minutos |
|---|---|---|
| Segunda | ler um programa seu do mês passado e marcar cada comentário: fica, muda ou sai | 15 |
| Terça | escrever um motivo que hoje só existe na sua cabeça | 5 |
| Quarta | perguntar a uma pessoa de fora da informática o porquê de um número do programa | 10 |
| Quinta | trocar de arquivo com um colega e procurar um recado que contradiga a linha | 15 |
| Sexta | contar a quem orienta você o que achou, sem consertar sozinho o que era dúvida | 10 |

São 55 minutos. O de quarta é o mais estranho e o que mais ensina.

## Uma pesquisa que cabe em um semestre
**Pergunta.** Um comentário com o motivo evita mais mudanças erradas do que um comentário que repete a linha?

**Método.** Sessenta pessoas, com consentimento, em três grupos por sorteio. Todas recebem o mesmo programa de horários e um pedido razoável que esbarra em uma regra escondida, como adiantar a raia. Um grupo vê o motivo, outro vê o recado que repete, e o terceiro não vê comentário.

**Dado.** Quantas pessoas fazem a mudança, quantas perguntam antes, e quanto tempo levam.

**Ameaça.** Em um teste, todo mundo desconfia de armadilha. Misture o pedido com outros quatro que não escondem nada.

# lembrar
## O que está firme e o que não está
**Firme.** O Python ignora o comentário, com a exceção da linha `coding:` [@pylex]. Logo, nada no programa avisa quando ele fica falso. Código e comentário se desencontram em projetos de verdade [@wen2019].

**Medido, com limite.** Em tarefas pequenas, comentários quase não mudaram o acerto nem o tempo [@nielebock2018]. Comentário desatualizado aparece junto com um pouco mais de defeitos, sem prova de que os cause [@radmanesh2024].

**Conselho de quem tem experiência.** Escrever o porquê, e não o quê. O guia do Python e muitos times recomendam. Não encontramos nesta busca um experimento que compare diretamente os dois tipos com iniciantes. É a pesquisa sugerida acima.

**Até onde lemos.** Das 10 obras desta aula, três foram lidas só no resumo: Wen, Wang e Luz Junior. Delas, a aula só afirma o que o resumo diz.

::: aberto Dá para o computador conferir o motivo?
Uma dissertação defendida em Londrina, em 2013, propôs escrever as regras do negócio em marcações dentro do código, que uma ferramenta transforma em documentos para quem não programa [@luz2013]. A ideia aproxima Juarez do programa. Ela não resolve o envelhecimento: a marcação também pode ficar para trás. **Como investigar:** pôr a regra em uma forma que o programa teste, e comparar com o recado comum. **Dado:** quantas regras vencidas são descobertas, e em quantos dias. **Ameaça:** regra testável dá mais trabalho para escrever, e as pessoas podem escrever menos regras.
:::

## Um degrau acima
**No degrau júnior**, você vai mudar linhas que outras pessoas comentaram. O gesto novo é reler o recado de cima **toda vez** que mexer na linha de baixo, e dizer na entrega que fez isso. A história do que mudou, com data e nome, vai para outro lugar, e a aula [aula:comentarioatual] mostra qual.

**Quem dirige** a piscina recebeu, na segunda, a notícia de que um estagiário errou um horário. A leitura curta é "faltou atenção". A leitura longa é que a regra mais importante da raia 4 não estava escrita em lugar nenhum que a administração lesse, e que a pessoa que a conhecia não foi avisada de que havia um programa. Dar bronca em Davi custa um minuto. Pôr Juarez na conversa toda vez que o horário muda custa dez, e resolve.
