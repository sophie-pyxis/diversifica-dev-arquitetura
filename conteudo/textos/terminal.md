# ideia
## Quando você aperta Enter, quatro coisas trabalham
A primeira passada disse que o terminal está sempre dentro de uma pasta. Falta dizer quem é que está lá dentro. A palavra "terminal" costuma juntar peças diferentes, e separá-las ajuda a saber com quem reclamar quando algo dá errado.

- **Você** digita uma linha de texto.
- O **terminal** é a janela. Ele recebe as teclas e desenha letras. Não entende nada do que está escrito.
- O **shell** é o programa que lê a linha, descobre qual comando você quer e prepara as palavras que ele vai receber.
- O **comando** é outro programa, como `cat` ou `find`. Ele faz o trabalho e termina.

```svg alt="Quatro caixas de cima para baixo: você, terminal, shell e comando, ligadas por setas; uma seta tracejada volta do comando ao terminal com o texto da resposta" legenda="Desça pelas setas para ver a linha virar trabalho. A seta verde é a volta: o comando escreve, e quem desenha as letras é o terminal."
<svg viewBox="0 0 400 362" font-family="system-ui"><rect width="400" height="362" fill="#0f1419"/><rect x="20" y="16" width="312" height="58" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(32 33) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="68" y="41" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Você</text><text x="68" y="61" font-size="15" text-anchor="start" fill="#e6edf3">digita a linha e aperta Enter</text><path d="M80 74L80 95" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M80 104L74 93L86 93z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2s" begin="-0.0s" repeatCount="indefinite" path="M80 74L80 100"/></circle><text x="94" y="94" font-size="15" text-anchor="start" fill="#b9c5d2">teclas</text><rect x="20" y="104" width="312" height="58" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(32 121) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7l5 5l-5 5" /><path d="M12 19l7 0" /></g><text x="68" y="129" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Terminal</text><text x="68" y="149" font-size="15" text-anchor="start" fill="#e6edf3">a janela: recebe e desenha letras</text><path d="M80 162L80 183" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M80 192L74 181L86 181z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-0.5s" repeatCount="indefinite" path="M80 162L80 188"/></circle><text x="94" y="182" font-size="15" text-anchor="start" fill="#b9c5d2">a linha inteira</text><rect x="20" y="192" width="312" height="58" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(32 209) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="68" y="217" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">Shell</text><text x="68" y="237" font-size="15" text-anchor="start" fill="#e6edf3">lê a linha e decide o que chamar</text><path d="M80 250L80 271" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M80 280L74 269L86 269z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="2s" begin="-1.0s" repeatCount="indefinite" path="M80 250L80 276"/></circle><text x="94" y="270" font-size="15" text-anchor="start" fill="#b9c5d2">nome e palavras já prontas</text><rect x="20" y="280" width="312" height="58" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(32 297) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 6a1 1 0 0 1 1 -1h12a1 1 0 0 1 1 1v12a1 1 0 0 1 -1 1h-12a1 1 0 0 1 -1 -1l0 -12" /><path d="M9 9h6v6h-6l0 -6" /><path d="M3 10h2" /><path d="M3 14h2" /><path d="M10 3v2" /><path d="M14 3v2" /><path d="M21 10h-2" /><path d="M21 14h-2" /><path d="M14 21v-2" /><path d="M10 21v-2" /></g><text x="68" y="305" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Comando</text><text x="68" y="325" font-size="15" text-anchor="start" fill="#e6edf3">um programa que faz o trabalho</text><path d="M332 309L362 309L362 133L341 133" fill="none" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M332 133L343 139L343 127z" fill="#34d399"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3.2s" begin="-0s" repeatCount="indefinite" path="M332 309L362 309L362 133L338 133"/></circle><text transform="rotate(90 376 214)" x="376" y="214" font-size="15" text-anchor="middle" fill="#34d399">o texto da resposta</text></svg>
```

O artigo que apresentou o Unix é de 1974. Na versão revista pelos autores, o shell aparece assim: um programa que lê o que a pessoa digita e entende cada linha como um pedido para executar outros programas. Terminado o comando, o shell mostra um sinal para dizer que está pronto de novo [@ritchie1974, seção VI]. Esse sinal se chama **prompt**. No seu computador ele pode ser `$`, `%` ou `>`, muitas vezes com o nome da pasta antes. Quando um livro mostra `$ ls`, o `$` é o prompt. Você digita só o `ls`.

::: definicao Shell
O programa que lê uma linha de texto, troca certos sinais por outros textos, procura o comando pelo nome e o executa com as palavras que sobraram. Bash e zsh são dois shells comuns no Linux e no macOS. No Windows, o PowerShell faz esse papel com regras próprias.
:::

Se a letra está pequena, a questão é do terminal. Se aparece `command not found`, quem fala é o shell: ele procurou um programa com aquele nome e não achou. Se aparece `cat: samba.txt: No such file or directory`, o `cat` foi encontrado, rodou e não encontrou o arquivo. O nome antes dos dois-pontos diz quem está reclamando.

## Um caminho é uma instrução de percurso
Você já montou caminhos em Python, na aula [aula:caminho]. No terminal a ideia é a mesma, e agora dá para dizer a regra inteira. A norma que descreve sistemas desse tipo se chama **POSIX**. Ela diz que um caminho que começa com `/` parte da **raiz**, a pasta que contém todas as outras. É o **caminho absoluto**. Um caminho que não começa com `/` parte da pasta atual do programa. É o **caminho relativo** [@posixcaminho, seção 4.16].

Dois nomes existem em toda pasta. Um ponto, `.`, é a própria pasta. Dois pontos, `..`, são a pasta de cima. Na raiz, que não tem nada acima, `..` pode apontar para ela mesma [@posixcaminho, seção 4.16]. Há também o til, `~`, que o shell troca pela sua pasta pessoal.

```svg alt="Árvore com a raiz, a pasta fichas e, dentro dela, as pastas maio e treino; o arquivo teste-1.csv fica em treino. Um ponto verde sai da raiz e um rosa sai de maio, e os dois chegam ao arquivo" legenda="Os dois pontos chegam ao mesmo arquivo. O verde sai sempre da raiz. O rosa sai de onde você está, sobe uma pasta e desce por outra."
<svg viewBox="0 0 400 420" font-family="system-ui"><rect width="400" height="420" fill="#0f1419"/><rect x="20" y="20" width="70" height="40" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><g transform="translate(28 29) scale(0.917)" fill="none" stroke="#b9c5d2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2" /></g><text x="56" y="46" font-family="monospace" font-size="15" text-anchor="start" fill="#e6edf3">/</text><rect x="20" y="96" width="128" height="40" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><g transform="translate(28 105) scale(0.917)" fill="none" stroke="#b9c5d2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2" /></g><text x="56" y="122" font-family="monospace" font-size="15" text-anchor="start" fill="#e6edf3">fichas</text><rect x="20" y="172" width="120" height="40" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(28 181) scale(0.917)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2" /></g><text x="56" y="198" font-family="monospace" font-size="15" text-anchor="start" fill="#e6edf3">maio</text><rect x="236" y="172" width="130" height="40" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><g transform="translate(244 181) scale(0.917)" fill="none" stroke="#b9c5d2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2" /></g><text x="272" y="198" font-family="monospace" font-size="15" text-anchor="start" fill="#e6edf3">treino</text><rect x="222" y="262" width="164" height="40" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(230 271) scale(0.917)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="258" y="288" font-family="monospace" font-size="15" text-anchor="start" fill="#e6edf3">teste-1.csv</text><path d="M55 60V96M80 136V172M148 116H301V172M301 212V262" fill="none" stroke="#64748b" stroke-width="2"/><text x="20" y="234" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">você está aqui</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="4s" begin="-0s" repeatCount="indefinite" path="M55 60L55 116L301 116L301 262"/></circle><circle class="pulso" r="5" fill="#f472b6"><animateMotion dur="4s" begin="-2s" repeatCount="indefinite" path="M80 172L80 124L293 124L293 262"/></circle><text x="20" y="330" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Absoluto: parte da raiz</text><text x="20" y="352" font-family="monospace" font-size="14" text-anchor="start" fill="#34d399">/fichas/treino/teste-1.csv</text><text x="20" y="384" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">Relativo: parte de onde você está</text><text x="20" y="406" font-family="monospace" font-size="14" text-anchor="start" fill="#f472b6">../treino/teste-1.csv</text></svg>
```

Repare no que muda entre os dois. O caminho absoluto dá certo de qualquer lugar **desta** máquina, e costuma falhar em outra, onde as pastas têm outros nomes. O relativo dá certo em qualquer máquina, desde que você esteja no lugar certo. Por isso um projeto que várias pessoas usam escreve caminhos relativos, e uma instrução para uma máquina só pode usar o absoluto.

## A pasta atual é mais velha que os caminhos
Parece natural que pasta e caminho tenham nascido juntos. Dennis Ritchie, um dos autores do Unix, conta que não foi assim. Na primeira versão, feita para uma máquina chamada PDP-7, já existia a pasta atual, e **não existia caminho**. Todo nome valia só para a pasta em que a pessoa estava. Trabalhar com uma pasta dentro da outra dava tanto trabalho que, na prática, ninguém usava. Os caminhos completos vieram na versão seguinte, para a PDP-11 [@ritchie1984].

O relato é de quem participou, escrito anos depois. Ainda assim, ele ensina algo útil: "onde estou?" é a pergunta mais antiga desse jeito de usar o computador. O caminho veio para que você não precise se mudar de pasta a cada pedido.

# imagine
## A biblioteca acerta na sala e engana na pessoa que atende
A imagem das salas acerta no principal: o mesmo pedido, feito em duas salas, traz livros diferentes. Ela engana em três pontos.

- Na biblioteca, quem atende conhece você e estranha um pedido esquisito. O shell não estranha nada. "Jogue fora os livros desta sala" é cumprido na sala errada com a mesma rapidez.
- Uma pessoa vê a sala em que está. No terminal, a sala não aparece, a não ser que o prompt mostre ou você pergunte.
- Um livro jogado fora pode ser resgatado do lixo. O comando `rm`, que apaga arquivos, não usa lixeira.

Use a imagem para lembrar da pergunta "onde estou?". Não a use para calcular o risco.

# preveja
## Achar pelo caminho é um hábito humano, e ele costuma dar certo
Se você previu que o `ls` mostraria tudo, talvez tenha pensado nas pastas como as vê na janela do computador, com o olho passeando de uma para outra. Esse passeio foi estudado. Ofer Bergman e colegas pediram a 296 pessoas que abrissem arquivos delas mesmas, usados havia pouco. Foram 1.131 arquivos. Elas acharam 94%, em cerca de 15 segundos cada um. Os arquivos moravam perto da superfície: em média, menos de três pastas de profundidade [@bergman2010, p. 2].

O estudo usou janelas, e não terminal, e arquivos recentes. Ele não diz quanto tempo você levaria com `cd`. Diz que lembrar **onde** se guardou é um caminho forte da memória, e que as pessoas preferem organizações rasas, com poucas pastas dentro de pastas. No terminal vale a mesma prudência: três níveis com nomes claros ajudam mais que sete.

Quando a memória do lugar falha, entra a busca. Os mesmos autores lembram, de um trabalho anterior, que a busca costuma ser o último recurso, usada quando a pessoa já esqueceu onde guardou [@bergman2010, p. 5]. `cd` e `ls` servem ao passeio. `find` e `grep` servem a quem se perdeu. Não há vergonha em nenhum dos dois.

## Quatro previsões que quase todo mundo erra uma vez
| Previsão | O que acontece | Regra que faltou |
|---|---|---|
| `cd` sozinho não faz nada | leva à sua pasta pessoal | sem destino, o destino é a sua casa |
| `ls *.txt` procura também nas pastas de dentro | só olha a pasta atual | o `*` não desce |
| `>` acrescenta ao arquivo | troca o conteúdo inteiro | quem acrescenta é `>>` |
| sem mensagem, algo deu errado | quase sempre deu certo | muitos comandos só falam quando há problema |

A última linha assusta quem vem de programas com janelas, que dizem "salvo com sucesso". No terminal, o silêncio é a resposta normal. Ele também é a resposta de um comando que fez, com sucesso, a coisa errada. A próxima parte conta um caso desses.

# rodar
## Nilza apagou a manhã de Caio sem ver uma única mensagem
Nilza é a estagiária que você conheceu em [aula:chegarestagio]. Caio é o outro estagiário da cooperativa, que é fictícia. As fichas de peso da semana são digitadas em arquivos, um por dia, na pasta `maio`. Ao lado há uma pasta `treino`, cheia de testes velhos. Tainá, que orienta os dois, pede a Nilza: "apague os testes, por favor".

Nilza entra em `treino`. Lembra que precisa ver um nome em `maio`, vai até lá, confere, e o telefone toca. Quando volta à tela, a cabeça dela está em `treino`. O terminal está em `maio`. Ela digita `rm *.csv`, que quer dizer "apague todo nome que termina em `.csv`".

```shell rodar
mkdir -p fichas/maio fichas/treino
cd fichas/treino
echo "teste" > teste-1.csv
echo "teste" > teste-2.csv
cd ../maio
echo "7 fichas" > dia-04.csv
echo "9 fichas" > dia-05.csv
echo "6 fichas" > dia-06.csv
rm *.csv
ls ../treino
echo "Restam em maio:"
ls
```

O `rm` não disse nada. O último `ls` também não, porque não há o que mostrar. Os três arquivos de maio sumiram, e os testes continuam lá. O único sinal do erro é uma lista que não bate com o que ela esperava.

```svg alt="Linha do tempo das 14h05 às 14h45 com seis momentos: pasta errada, comando rm, ls que não bate, conversa com Tainá e Caio, cópia da noite e terceiro dia digitado de novo" legenda="Do erro à conversa passam quatro minutos. Da conversa ao fim, trinta e cinco. O caso é inventado."
<svg viewBox="0 0 400 374" font-family="system-ui"><rect width="400" height="374" fill="#0f1419"/><path d="M96 30V340" stroke="#64748b" stroke-width="3"/><text x="80" y="36" font-size="15" text-anchor="end" fill="#b9c5d2">14h05</text><circle cx="96" cy="30" r="7" fill="#6aaeff"/><g transform="translate(114 16) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2" /></g><text x="152" y="28" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Pasta errada</text><text x="152" y="48" font-size="15" text-anchor="start" fill="#e6edf3">Nilza pensa que está em treino</text><text x="80" y="98" font-size="15" text-anchor="end" fill="#b9c5d2">14h06</text><circle cx="96" cy="92" r="7" fill="#fb8b8b"/><g transform="translate(114 78) scale(1.17)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="152" y="90" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">rm *.csv</text><text x="152" y="110" font-size="15" text-anchor="start" fill="#e6edf3">três arquivos somem, sem aviso</text><text x="80" y="160" font-size="15" text-anchor="end" fill="#b9c5d2">14h08</text><circle cx="96" cy="154" r="7" fill="#facc15"/><g transform="translate(114 140) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /></g><text x="152" y="152" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">A lista não bate</text><text x="152" y="172" font-size="15" text-anchor="start" fill="#e6edf3">treino ainda está cheia</text><text x="80" y="222" font-size="15" text-anchor="end" fill="#b9c5d2">14h10</text><circle cx="96" cy="216" r="7" fill="#f472b6"/><g transform="translate(114 202) scale(1.17)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="152" y="214" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">Ela conta a Tainá</text><text x="152" y="234" font-size="15" text-anchor="start" fill="#e6edf3">e, em seguida, a Caio</text><text x="80" y="284" font-size="15" text-anchor="end" fill="#b9c5d2">14h20</text><circle cx="96" cy="278" r="7" fill="#34d399"/><g transform="translate(114 264) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6a8 3 0 1 0 16 0a8 3 0 1 0 -16 0" /><path d="M4 6v6a8 3 0 0 0 16 0v-6" /><path d="M4 12v6a8 3 0 0 0 16 0v-6" /></g><text x="152" y="276" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">A cópia da noite</text><text x="152" y="296" font-size="15" text-anchor="start" fill="#e6edf3">devolve dois dos três dias</text><text x="80" y="346" font-size="15" text-anchor="end" fill="#b9c5d2">14h45</text><circle cx="96" cy="340" r="7" fill="#c084fc"/><g transform="translate(114 326) scale(1.17)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="152" y="338" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">O terceiro dia</text><text x="152" y="358" font-size="15" text-anchor="start" fill="#e6edf3">seis fichas digitadas outra vez</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="7s" begin="-0s" repeatCount="indefinite" path="M96 30L96 340"/></circle></svg>
```

## Quatro minutos entre perceber e contar
Nilza fica olhando a tela. Pensa em procurar na internet. Pensa em digitar tudo de novo na hora do almoço de amanhã, sem dizer nada. São 14h08.

O que ela faz às 14h10 tem três frases: "Tainá, apaguei os três arquivos de maio. Eu achei que estava na pasta de treino. Não mexi em mais nada desde então." A terceira frase é a mais útil. Quem vai consertar precisa saber que o lugar está como ficou.

Tainá busca a cópia da noite anterior. Ela traz os dias 4 e 5. O dia 6 tinha sido digitado naquela manhã, por Caio, e não estava em cópia nenhuma. São seis fichas, uns quatro minutos cada uma. A conta é de 24 minutos, e quem ia pagar era ele.

::: exemplo A mesma tarde por três pessoas
**Caio** ouve e responde seco: "Era a minha manhã". Ele tem razão. Não foi falta de coleguismo, foi trabalho jogado fora.

**Tainá** lembra que pediu para apagar arquivos a alguém que nunca tinha apagado nada, sem ficar ao lado e sem dizer que `maio` só ia para a cópia à noite. Parte do erro é dela, e ela diz isso aos dois.

**Nilza** quer digitar as seis fichas sozinha, como castigo. Caio prefere ditar enquanto ela digita: vai mais depressa, e ele confere. Ela aceita. Às 14h45 o arquivo existe de novo, com o nome dos dois na linha de quem conferiu.
:::

Havia outra saída razoável: Nilza digitar tudo sozinha e Caio voltar ao trabalho dele. Poupava o tempo de Caio e custava uma conferência. Ditar gastou mais tempo dele e devolveu um arquivo em que os dois confiam. Não existe resposta única. Existe uma resposta ruim, que é o silêncio. Como avisar de um erro seu antes que alguém descubra é o assunto da cena de [aula:projeto3].

## Olhar, listar e só então agir
O gesto que Nilza levou daquela tarde cabe em três linhas. O segredo é usar no `ls` **o mesmo padrão** que você vai usar no comando perigoso.

```shell rodar
mkdir -p fichas/treino
cd fichas/treino
echo "teste" > teste-1.csv
echo "teste" > teste-2.csv
echo "anotar o peso da caixa" > lembrete.txt
pwd
ls *.csv
rm *.csv
ls
```

O `pwd` responde onde. O `ls *.csv` responde quais. Só depois vem o `rm`, com o padrão que você acabou de ver funcionar. No terminal, a seta para cima traz de volta a linha anterior: dá para trocar `ls` por `rm` sem redigitar o resto, e assim não entra um erro novo.

```svg alt="Escada de três degraus: onde estou, com pwd; quais são, com ls e o padrão; e agora sim, com rm e o mesmo padrão" legenda="Os degraus se acendem na ordem. Só o terceiro muda alguma coisa no disco."
<svg viewBox="0 0 400 352" font-family="system-ui"><rect width="400" height="352" fill="#0f1419"/><rect x="20" y="20" width="278" height="74" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(32 32) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /></g><text x="72" y="48" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">Onde estou?</text><text x="72" y="70" font-size="15" text-anchor="start" fill="#e6edf3">leia o caminho inteiro</text><text x="72" y="87" font-family="monospace" font-size="14" text-anchor="start" fill="#6aaeff">pwd</text><rect class="move" x="20" y="20" width="278" height="74" rx="9" fill="none" stroke="#6aaeff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.167;0.333;1" values="0;1;0;0"/></rect><path d="M46 94L46 155L51 155" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M60 155L49 149L49 161z" fill="#b9c5d2"/><rect x="60" y="118" width="278" height="74" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(72 130) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="112" y="146" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">Quais são?</text><text x="112" y="168" font-size="15" text-anchor="start" fill="#e6edf3">o mesmo padrão, sem perigo</text><text x="112" y="185" font-family="monospace" font-size="14" text-anchor="start" fill="#facc15">ls *.csv</text><rect class="move" x="60" y="118" width="278" height="74" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.333;0.5;0.667;1" values="0;0;1;0;0"/></rect><path d="M86 192L86 253L91 253" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M100 253L89 247L89 259z" fill="#b9c5d2"/><rect x="100" y="216" width="278" height="74" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(112 228) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="152" y="244" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">Agora sim</text><text x="152" y="266" font-size="15" text-anchor="start" fill="#e6edf3">só depois de ler a lista</text><text x="152" y="283" font-family="monospace" font-size="14" text-anchor="start" fill="#34d399">rm *.csv</text><rect class="move" x="100" y="216" width="278" height="74" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.667;0.833;1" values="0;0;1;0"/></rect><text x="20" y="318" font-size="15" text-anchor="start" fill="#b9c5d2">Se a lista surpreender você, pare no segundo</text><text x="20" y="338" font-size="15" text-anchor="start" fill="#b9c5d2">degrau. Nada mudou ainda.</text></svg>
```

Esta é uma **prática da autora** do curso, e não o resultado de um estudo: primeiro uma ordem que só mostra o que seria feito, depois a ordem que faz. Não encontramos nesta busca um experimento que tenha medido o ganho desse hábito no terminal. O argumento a favor é a conta: listar custa dois segundos, e a tarde de Nilza custou 40 minutos a três pessoas. Quando não usar: em tarefa pequena, repetida e que se refaz sem perda. Conferir tudo, sempre, ensina a conferir sem olhar.

# linhas
## O shell troca o asterisco antes de o comando começar
Aqui a aula sobe um pouco. A linha 10 da primeira passada tem `"*.txt"` entre aspas, e isso não é enfeite.

Quando o shell encontra um `*` sem aspas, ele mesmo procura os nomes que combinam na pasta e os escreve no lugar do asterisco. Esse passo se chama **expansão de nomes**. Só depois o comando é chamado. O `rm` do caso de Nilza nunca viu um asterisco: recebeu três nomes, como se ela os tivesse digitado.

```svg alt="Três etapas: a linha rm asterisco ponto csv, a caixa do shell com três nomes de arquivo que se acendem, e o comando rm recebendo os três nomes por extenso" legenda="Leia de cima para baixo. A troca acontece no meio, antes de o comando começar."
<svg viewBox="0 0 400 388" font-family="system-ui"><rect width="400" height="388" fill="#0f1419"/><text x="20" y="28" font-size="15" text-anchor="start" fill="#b9c5d2">O que você digitou</text><rect x="20" y="38" width="360" height="42" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(30 47) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="66" y="65" font-family="monospace" font-size="17" text-anchor="start" fill="#e6edf3">rm *.csv</text><path d="M200 80L200 107" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 116L194 105L206 105z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M200 80L200 112"/></circle><rect x="20" y="116" width="360" height="96" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(30 126) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="66" y="144" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">O shell troca o asterisco</text><text x="36" y="172" font-size="15" text-anchor="start" fill="#e6edf3">pelos nomes que existem aqui:</text><text x="36" y="198" font-family="monospace" font-size="14" text-anchor="start" fill="#facc15">dia-04.csv</text><rect class="move" x="30" y="182" width="106" height="24" rx="5" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="4.5s" repeatCount="indefinite" keyTimes="0;0.167;0.333;1" values="0;1;0;0"/></rect><text x="150" y="198" font-family="monospace" font-size="14" text-anchor="start" fill="#facc15">dia-05.csv</text><rect class="move" x="144" y="182" width="106" height="24" rx="5" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="4.5s" repeatCount="indefinite" keyTimes="0;0.333;0.5;0.667;1" values="0;0;1;0;0"/></rect><text x="264" y="198" font-family="monospace" font-size="14" text-anchor="start" fill="#facc15">dia-06.csv</text><rect class="move" x="258" y="182" width="106" height="24" rx="5" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="4.5s" repeatCount="indefinite" keyTimes="0;0.667;0.833;1" values="0;0;1;0"/></rect><path d="M200 212L200 239" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 248L194 237L206 237z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-1s" repeatCount="indefinite" path="M200 212L200 244"/></circle><text x="20" y="270" font-size="15" text-anchor="start" fill="#b9c5d2">O que o rm recebeu</text><rect x="20" y="280" width="360" height="66" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(30 300) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7l5 5l-5 5" /><path d="M12 19l7 0" /></g><text x="66" y="308" font-family="monospace" font-size="14" text-anchor="start" fill="#e6edf3">rm dia-04.csv dia-05.csv</text><text x="66" y="332" font-family="monospace" font-size="14" text-anchor="start" fill="#e6edf3">dia-06.csv</text><text x="20" y="372" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">O rm nunca soube que havia um asterisco.</text></svg>
```

Dá para ver a troca pondo `echo` na frente. O `echo` só mostra as palavras que recebeu.

```shell rodar
echo x > dia-04.csv
echo x > dia-05.csv
echo rm *.csv
echo rm "*.csv"
echo rm *.xls
```

Na primeira linha da saída, a troca aconteceu. Na segunda, as aspas a impediram. Na terceira, não havia nenhum `.xls`, e o padrão ficou como estava: a norma manda deixar o texto sem mudança quando nada combina [@posixshell, seção 2.14.3]. O zsh, que vem no macOS, costuma parar com um aviso nesse caso.

Agora as aspas do `find` fazem sentido. O `find` tem o próprio jeito de comparar nomes e quer receber o `*` inteiro. Sem aspas, o shell trocaria o asterisco pelos nomes da pasta atual, e o `find` procuraria a coisa errada nas pastas de dentro.

## Espaço separa palavras; aspas as mantêm juntas
O shell corta a linha nos espaços. Um arquivo com espaço no nome vira duas palavras, e dois arquivos que não existem.

```shell rodar
echo "peso 148" > "ficha 12.txt"
cat ficha 12.txt
echo "Com aspas:"
cat "ficha 12.txt"
```

As duas queixas do `cat` mostram o corte: ele procurou `ficha` e procurou `12.txt`. Com `cat`, o engano só incomoda. Com `rm`, um espaço fora do lugar pode apagar outro arquivo que se chame mesmo `ficha`. Duas defesas: aspas em volta de nomes com espaço, e nomes sem espaço nos arquivos que você cria.

A ordem dos passos está escrita na norma: primeiro o til e os valores guardados com `$`, depois o corte em palavras, depois a troca do `*`, e por último a retirada das aspas [@posixshell, seção 2.6]. Você não precisa decorar. Precisa lembrar que **o comando recebe o resultado**, e não o que você digitou.

## O cd precisou morar dentro do shell
Quase todo comando é um programa separado. O `cd` é uma exceção, e a história de como isso foi descoberto vale a leitura.

Ritchie conta que o Unix passou a executar cada comando em um **processo** novo, isto é, em uma cópia separada do programa em execução. Tudo funcionou, menos mudar de pasta. O comando mudava a pasta do processo dele, terminava, e o shell continuava onde estava. Foi preciso ler muito código até entender. A saída foi o próprio shell cuidar da mudança [@ritchie1984].

Você pode repetir o defeito daquela época. Os parênteses pedem ao shell que faça o trabalho em uma cópia:

```shell rodar
mkdir maio
(cd maio; echo "dentro dos parênteses:"; pwd)
echo "depois deles:"
pwd
```

A cópia mudou de pasta e acabou. O original não saiu do lugar. A regra geral é: **cada programa tem a sua pasta atual**. Por isso duas janelas de terminal podem estar em pastas diferentes, e um programa Python aberto pelo terminal começa na pasta em que você estava, e não na pasta onde o arquivo `.py` mora. Essa é a causa de muito "não achei o arquivo" em [aula:lerarquivo].

## Por dentro de um caminho: um passo por nome
Você pode pular esta parte na primeira leitura. Ela mostra o que o sistema faz com `../treino/teste-1.csv`.

A norma descreve um percurso, e não uma busca. O sistema escolhe o ponto de partida: a raiz, se o caminho começa com `/`, ou a pasta atual, se não começa. Depois toma um nome por vez. Cada nome é procurado **somente** na pasta em que o percurso está. Se um deles faltar, tudo falha [@posixcaminho, seção 4.16]. Em Python, com pastas de mentira feitas de dicionários, fica assim:

```python rodar
raiz = {"fichas": {"maio": {}, "treino": {"teste-1.csv": "teste"}}}


def percorrer(caminho, atual):
    trilha = [] if caminho.startswith("/") else list(atual)
    for nome in caminho.split("/"):
        if nome in ("", "."):
            continue
        if nome == "..":
            trilha = trilha[:-1]
            continue
        trilha.append(nome)
        lugar = raiz
        for passo in trilha:
            if passo not in lugar:
                return "não existe: /" + "/".join(trilha)
            lugar = lugar[passo]
    return "/" + "/".join(trilha)


aqui = ["fichas", "maio"]
print(percorrer("../treino/teste-1.csv", aqui))
print(percorrer("/fichas/treino", aqui))
print(percorrer("treino/teste-1.csv", aqui))
print(percorrer("../../../..", aqui))
```

A terceira linha é o erro mais comum do primeiro mês. O arquivo existe, e o percurso parou no primeiro nome, porque `maio` não tem `treino` dentro. O sistema não olha em volta para ajudar: ele informa que aquele percurso não termina. Quem olha em volta é o `find`. A quarta linha mostra que subir além da raiz não leva a lugar nenhum.

O programa é uma simplificação. Ele ignora permissões e **atalhos**, que são nomes que apontam para outra pasta. Com um atalho no meio, `..` pode levar a um lugar que surpreende: a pasta de cima do destino, e não a pasta de onde você veio.

Dá para medir o trabalho. Um caminho com $n$ nomes pede $n$ consultas, qualquer que seja o número de arquivos fora dele. Uma busca com `find` visita todas as pastas abaixo da partida. Suponha 3 nomes no caminho e 5.000 pastas na máquina: são 3 consultas contra 5.000. Saber o lugar é barato para a máquina também.

## O cano liga a saída de um à entrada do outro
A barra `|` se chama **cano**, *pipe* em inglês. O shell inicia os dois programas e liga a saída do primeiro à entrada do segundo [@ritchie1974, seção 6.2]. Ninguém grava arquivo no meio do caminho.

O cano chegou ao Unix em 1972, por sugestão insistente de Douglas McIlroy, que queria encaixar programas uns nos outros [@ritchie1984]. A ideia muda o jeito de trabalhar: em vez de um programa que faz tudo, vários pequenos, cada um com um serviço.

```shell rodar
printf 'papel\nvidro\npapel\nlata\npapel\nvidro\n' > lote.txt
sort lote.txt | uniq -c | sort -r | sed 's/^ *//'
```

Leia da esquerda para a direita. O `sort` põe os iguais juntos. O `uniq -c` conta os repetidos que estão lado a lado. O segundo `sort` põe a maior contagem no alto. O `sed` tira espaços do começo. Você fez essa contagem com um dicionário em [aula:contar]. Aqui saiu em uma linha, e a pergunta "qual é melhor?" tem resposta: a linha serve para olhar uma vez; o programa serve para o que outra pessoa vai usar, testar e mudar.

## Um programa tem duas saídas, e o sinal de maior desvia uma
Existe a **saída padrão**, por onde vai a resposta, e a **saída de erro**, por onde vão as queixas. As duas costumam terminar na mesma tela, e por isso parecem uma só. O sinal `>` desvia apenas a primeira. Para a segunda, escreve-se `2>`.

```svg alt="O programa find com dois canos: o verde leva a resposta a um arquivo e o vermelho, tracejado, leva as queixas à tela" legenda="O sinal de maior desvia só o cano verde. Por isso a reclamação ainda aparece quando a resposta vai para um arquivo."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><rect x="20" y="84" width="132" height="76" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(32 96) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7l5 5l-5 5" /><path d="M12 19l7 0" /></g><text x="64" y="114" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">find</text><text x="32" y="146" font-size="15" text-anchor="start" fill="#b9c5d2">procura</text><path d="M152 104L196 104L196 52L241 52" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M250 52L239 46L239 58z" fill="#34d399"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.4s" begin="-0s" repeatCount="indefinite" path="M152 104L196 104L196 52L246 52"/></circle><path d="M152 140L196 140L196 200L241 200" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M250 200L239 194L239 206z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.4s" begin="-1s" repeatCount="indefinite" path="M152 140L196 140L196 200L246 200"/></circle><rect x="250" y="22" width="134" height="62" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(260 40) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="292" y="48" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Arquivo</text><text x="292" y="68" font-size="15" text-anchor="start" fill="#b9c5d2">lista.txt</text><rect x="250" y="170" width="134" height="62" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(260 188) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="292" y="196" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Tela</text><text x="292" y="216" font-size="15" text-anchor="start" fill="#b9c5d2">você lê</text><text x="20" y="42" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Saída 1: resposta</text><text x="20" y="62" font-family="monospace" font-size="15" text-anchor="start" fill="#34d399">> lista.txt</text><text x="20" y="204" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Saída 2: queixas</text><text x="20" y="224" font-family="monospace" font-size="15" text-anchor="start" fill="#fb8b8b">segue para a tela</text></svg>
```

```shell rodar
echo "peso 148" > ficha.txt
cat ficha.txt sumida.txt > junto.txt
echo "No arquivo:"
cat junto.txt
cat ficha.txt sumida.txt 2> queixas.txt
echo "As queixas:"
cat queixas.txt
```

Na segunda linha, a reclamação escapou para a tela, e é bom que escape. A versão revista do artigo do Unix dá esse motivo: assim as mensagens de diagnóstico não acabam escondidas dentro do arquivo de saída [@ritchie1974, seção 6.1].

Cada comando também devolve um número ao terminar. Zero quer dizer "deu certo". Qualquer outro, "algo falhou". O `&&` usa esse número: a segunda parte só acontece se a primeira deu certo. `cd treino && rm teste-1.csv` é mais seguro que as duas ordens soltas, porque, se a pasta `treino` não existir, o `rm` não roda.

# quebre
## O sinal de maior apaga antes de o comando rodar
Uma armadilha pega até gente experiente. A pessoa quer pôr a lista em ordem e guardar no mesmo arquivo:

```shell rodar
printf 'vidro\nlata\npapel\n' > palavras.txt
sort palavras.txt > palavras.txt
echo "Depois do sort:"
cat palavras.txt
echo "Fim do arquivo."
```

Não sobrou nada. O shell prepara o desvio **antes** de chamar o `sort`. Preparar quer dizer abrir o arquivo de destino e esvaziá-lo. Quando o `sort` foi ler, não havia mais nada. O conserto é gravar em outro nome e só depois trocar.

O shell tem uma trava para esse sinal. Com `set -C`, o `>` se recusa a escrever por cima de um arquivo comum que já existe [@posixshell, seção 2.7.2]:

```shell rodar falha
set -C
echo "misto" > palavras.txt
echo "sujo" > palavras.txt
```

A trava vale só para `>` e só naquela janela. Ela não protege do `rm`, do `mv` nem do `cp`. É cinto de segurança, e não freio.

## O rm só pergunta em dois casos
Muita gente espera um "tem certeza?". Pela norma, o `rm` pergunta quando você pede com `-i`, ou quando você não tem permissão de escrita naquele arquivo e está diante de um terminal. A opção `-f` desliga as duas perguntas [@posixrm]. Fora disso, ele apaga e fica quieto.

O `rm -r` apaga uma pasta com tudo o que há dentro. Junte os dois e você tem `rm -rf`, a linha que mais aparece em receitas da internet e a que menos perdoa. Enquanto você está aprendendo, adote uma regra curta: **não rode `rm -rf` que veio de outra pessoa sem dizer em voz alta o que cada palavra faz**.

Para quem tem medo de apagar, existe um degrau intermediário: mover. `mkdir lixo` e `mv *.csv lixo/` tiram os arquivos da frente, e dá para voltar. Na semana seguinte você apaga a pasta `lixo` com calma.

## O sim número quarenta
Se perguntar evita acidente, por que não perguntar sempre? Porque a resposta vira hábito. Um caso inventado, a partir de uma prática da autora: em um clube de fotografia, o computador pede confirmação para cada arquivo movido, copiado ou apagado. Rui responde "sim" umas quarenta vezes por tarde. Um dos sins apaga o álbum de um casamento.

Pedir **duas** confirmações não resolveria: a segunda seria igual à primeira. O clube tirou a pergunta das ações que se desfazem e deixou uma só, na que não tem volta, com a lista dos arquivos escrita na tela. Rui passou a demorar mais nessa. Alguns dias o trabalho atrasa, e o clube aceitou.

A diferença está no que a pergunta mostra. "Tem certeza?" pede fé. "Vou apagar estes 212 arquivos da pasta casamento" pede leitura. É por isso que o `ls` com o mesmo padrão funciona melhor que o `-i` em uma pasta com cem arquivos.

## O nome de um arquivo pode enganar o cano
O cano leva texto, e muitos comandos supõem uma linha para cada arquivo. O nome de um arquivo pode ter espaço, pode começar com hífen e pode até ter uma quebra de linha no meio. Aí a suposição quebra.

```shell rodar
echo "148" > "ficha 1.txt"
echo "Pelo cano:"
find . -name "*.txt" | xargs cat
echo "Sem o cano:"
find . -name "*.txt" -exec cat {} +
```

O `xargs` pega as linhas que chegam e as transforma em palavras para o próximo comando. Ele cortou `ficha 1.txt` no espaço, e o `cat` procurou dois arquivos que não existem. Com `-exec`, é o próprio `find` que chama o `cat` e entrega cada nome inteiro. Troque `cat` por `rm` e a diferença deixa de ser um detalhe.

A lição serve para além do terminal: quando dois programas combinam de separar as coisas com um sinal, alguém um dia põe esse sinal dentro de uma das coisas. Você vai reencontrar isso com vírgulas em [aula:csv].

## Pedir o comando à máquina, e ler antes de rodar
Um assistente de inteligência artificial escreve linhas de terminal em segundos. Vale usar, com um cuidado que tem número. Westenfelder e colegas montaram 600 pares de pedido e comando conferidos à mão e testaram vários modelos. O melhor resultado foi de 74% de acertos [@westenfelder2025, p. 8]. Um em cada quatro, mais ou menos, saiu errado. Os modelos são de 2024, e os de hoje podem ir melhor. O estudo não mediu gente usando, só as respostas.

Um exemplo daquele trabalho assusta. O pedido era apagar pastas vazias. O modelo devolveu o comando certo e, colado no fim, um `rm -f` que ninguém pediu, contra um arquivo do próprio sistema. Os autores recomendam que nenhum comando gerado seja usado sem uma pessoa conferir, e que se teste primeiro em um ambiente separado [@westenfelder2025, p. 9].

Enquanto você aprende, combine assim com a máquina:

1. **Peça a explicação junto.** "Escreva o comando e diga o que faz cada palavra. Diga também o que ele muda no disco."
2. **Peça a versão que só mostra.** Em vez de `find` com `-delete`, primeiro o mesmo `find` sem ele.
3. **Rode em uma pasta de brinquedo**, com três arquivos inventados.
4. **Não entregue a ela a pergunta "onde estou?".** A máquina não vê a sua pasta, a não ser que você conte. Foi esse o erro de Nilza, e nenhuma resposta bonita o teria evitado.

E há o que não vale delegar ainda: ler a mensagem de erro. Leia primeiro, escreva em uma frase o que acha que ela diz, e só então pergunte. São esses minutos que ensinam.

# agora
## Exercícios
::: exercicio Quem está reclamando?
Diga, para cada mensagem, se quem fala é o shell ou o comando, e qual é o primeiro gesto.
1. `grpe: command not found`
2. `cat: aviso.txt: No such file or directory`
3. Nenhuma mensagem, e a lista saiu vazia.
:::
::: solucao
1. O shell. Não existe programa com esse nome. O gesto é reler a palavra: era `grep`.
2. O `cat`. Ele rodou e não achou o arquivo na pasta atual. O gesto é `pwd` e depois `ls`.
3. Ninguém reclamou, e isso é informação. Ou o padrão não combina com nada, ou você está em outra pasta. O gesto é `pwd`.
:::

::: exercicio O caminho mais curto
Você está em `coral/partituras`. Quer ver o arquivo `junho.txt`, que está em `coral/avisos`. Escreva o comando com caminho relativo, sem sair da pasta. Depois diga por que ele falha se você estiver em `coral`.
:::
::: solucao
`cat ../avisos/junho.txt`. Os dois pontos sobem para `coral`, e o resto desce para `avisos`. A partir de `coral`, os dois pontos subiriam um nível a mais, para a pasta que contém `coral`, e lá não há `avisos`.
:::

::: exercicio Achar sem saber o nome
Crie três pastas com um arquivo de texto cada. Escreva a palavra `vidro` em dois deles. Com uma linha, mostre em ordem os nomes dos arquivos que têm a palavra. Com outra, conte quantos são.
:::
::: solucao
```shell rodar
mkdir -p a b c
echo "vidro 12" > a/seg.txt
echo "papel 30" > b/ter.txt
echo "vidro 7" > c/qua.txt
grep -rl "vidro" . | sort
grep -rl "vidro" . | grep -c ""
```
O `grep -c ""` conta linhas, porque toda linha combina com o texto vazio. O comando mais usado para isso é `wc -l`, que em alguns sistemas põe espaços antes do número.
:::

::: exercicio Consertar sem apagar o que é dos outros
Em uma pasta há `relatorio 1.txt`, `relatorio.txt` e `1.txt`. Alguém quer apagar o primeiro e digita `rm relatorio 1.txt`. O que acontece? Escreva a linha certa e a linha que confere antes.
:::
::: solucao
O shell corta no espaço. O `rm` recebe `relatorio` e `1.txt`. O primeiro não existe com esse nome exato, e o `rm` reclama. O segundo existe e é apagado. A pessoa perdeu um arquivo e ainda tem o que queria apagar.

Conferir: `ls "relatorio 1.txt"`. Apagar: `rm "relatorio 1.txt"`.
:::

::: exercicio A mensagem das 14h10 (resposta falada ou escrita)
Você rodou `mv *.txt antigos/` na pasta errada e moveu 40 arquivos de uma colega. Nada foi apagado. Ela está em reunião até as 16h, e às 15h alguém vai precisar de um dos arquivos. Escreva a mensagem que você manda agora e diga se conserta antes de ela responder.
:::
::: solucao
Dê um ponto para cada item, de 0 a 5:
1. Diz o que aconteceu, com o comando e a hora.
2. Diz o que **não** aconteceu: nada foi apagado, e os 40 estão em `antigos`.
3. Diz quem pode ser afetado, e quando: a pessoa das 15h.
4. Diz o que você vai fazer e o que espera dela.
5. Não se explica por três parágrafos e não culpa o terminal.

Sobre consertar antes: há duas respostas defensáveis. Devolver já, porque a volta é clara e alguém precisa às 15h. Ou devolver só o arquivo das 15h e esperar por ela, porque `antigos` já podia ter arquivos com o mesmo jeito de nome, e você não sabe separar os dela. A segunda é a melhor se `ls antigos` mostrar mais de 40 arquivos. Quem conserta sem olhar isso perde o ponto 4.
:::

## A sua semana com o terminal, em minutos
| Dia | O que fazer | Minutos |
|---|---|---|
| Segunda | Abra o terminal, rode `pwd` e `ls`, e desenhe em papel três níveis das suas pastas | 10 |
| Terça | Refaça a primeira passada de memória, com outros nomes | 15 |
| Quarta | Crie uma pasta de brinquedo e treine olhar, listar e apagar | 10 |
| Quinta | Ache com `grep -rl` uma palavra em arquivos seus | 10 |
| Sexta | Explique a uma pessoa a diferença entre terminal e shell | 5 |

# lembrar
## O que está firme e o que balança
**Firme:** as regras de caminho, do asterisco, do `>` e das perguntas do `rm`, porque estão escritas em norma. A história do `cd` e do cano é relato de quem estava lá.

**Razoável:** que as pessoas acham os próprios arquivos pelo lugar. O estudo é grande, e feito com janelas.

**Prática, sem estudo achado:** listar com o mesmo padrão antes de apagar. Procuramos também uma tese ou dissertação brasileira sobre quem aprende o terminal e não encontramos nesta busca.

**Em discussão:** se quem começa precisa do terminal. Janelas mostram onde você está e perguntam antes de apagar. O terminal pede memória no começo e devolve três coisas: a ordem pode ser repetida, pode ser mandada a outra pessoa por escrito e pode ser encaixada em outra. Um levantamento com três conjuntos antigos de registros, de 263 pessoas ao todo, mostrou que cuidar de arquivos era a atividade mais comum, com `ls` e `cd` entre os comandos mais usados [@gharehyazie2016, p. 1 e 4]. O mesmo estudo avisa que linha comprida não é sinal de quem sabe mais. Os poucos comandos desta aula são os que você mais vai digitar.

## O que cresce em você com este assunto
Cresce a **autonomia**, de um jeito que dá para ver. No começo, "não achei o arquivo" é um pedido de socorro. Depois de algumas semanas, você chega com: "estou em `fichas/maio`, o `find` não acha, e ontem ele estava aqui". A segunda frase se responde em um minuto.

Cresce também a **gente** em volta. Uma linha de terminal pode ser copiada em uma mensagem. Quem ajuda você vê exatamente o que foi feito, e quem vier depois usa a mesma linha.

## Um degrau acima
**No degrau júnior**, ninguém fica ao lado quando você apaga. O que se espera é que o comando perigoso já venha com a lista junto, e que a volta esteja pensada antes.

**Quem dirige** olha a tarde das 14h05 e vê outra coisa. O trabalho da manhã não estava em cópia nenhuma até a noite, e uma pessoa de poucas semanas de casa tinha permissão para apagá-lo. Cobrar atenção de Nilza sai de graça e não muda nada. Uma cópia por hora e uma pasta que o estágio só lê custam dinheiro e uma decisão. Foi quem dirige que deixou as duas para depois.
