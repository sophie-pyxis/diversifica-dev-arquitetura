# ideia
## Três lugares, e o commit só olha para o do meio
Um arquivo que o Git acompanha vive em três lugares ao mesmo tempo. Na **pasta**, onde você edita. Na **área de preparo**, onde fica a versão escolhida para a próxima foto. E no **histórico**, onde estão as fotos já tiradas. Quase toda confusão do começo vem de imaginar que são dois.

```svg alt="Três caixas de cima para baixo: pasta, preparo e histórico. git add leva da pasta ao preparo, git commit leva do preparo ao histórico. À direita, git diff compara a pasta com o preparo, e git diff --staged compara o preparo com o histórico" legenda="Desça para registrar. As chaves à direita mostram o que cada pergunta compara: a roxa olha antes do git add, e a rosa, depois."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><rect x="16" y="20" width="232" height="62" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(32 37) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2" /></g><text x="72" y="47" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">Pasta</text><text x="72" y="68" font-size="15" text-anchor="start" fill="#e6edf3">o que você edita</text><path d="M60 82L60 115" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M60 124L54 113L66 113z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M60 82L60 120"/></circle><text x="76" y="109" font-family="monospace" font-size="15" text-anchor="start" fill="#6aaeff">git add</text><rect x="16" y="124" width="232" height="62" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(32 141) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><text x="72" y="151" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">Preparo</text><text x="72" y="172" font-size="15" text-anchor="start" fill="#e6edf3">o que vai na próxima</text><path d="M60 186L60 219" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M60 228L54 217L66 217z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-1s" repeatCount="indefinite" path="M60 186L60 224"/></circle><text x="76" y="213" font-family="monospace" font-size="15" text-anchor="start" fill="#facc15">git commit</text><rect x="16" y="228" width="232" height="62" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(32 245) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><text x="72" y="255" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">Histórico</text><text x="72" y="276" font-size="15" text-anchor="start" fill="#e6edf3">o que já foi registrado</text><path d="M252 34H270V146H252" fill="none" stroke="#c084fc" stroke-width="3"/><text x="278" y="86" font-family="monospace" font-size="14" text-anchor="start" fill="#c084fc">git diff</text><text x="278" y="106" font-size="15" text-anchor="start" fill="#b9c5d2">editado e não</text><text x="278" y="124" font-size="15" text-anchor="start" fill="#b9c5d2">escolhido</text><path d="M252 160H270V250H252" fill="none" stroke="#f472b6" stroke-width="3"/><text x="278" y="188" font-family="monospace" font-size="14" text-anchor="start" fill="#f472b6">git diff</text><text x="278" y="206" font-family="monospace" font-size="14" text-anchor="start" fill="#f472b6">--staged</text><text x="278" y="226" font-size="15" text-anchor="start" fill="#b9c5d2">escolhido e não</text><text x="278" y="244" font-size="15" text-anchor="start" fill="#b9c5d2">registrado</text></svg>
```

O `git add` copia do primeiro lugar para o segundo. O `git commit` transforma o segundo em uma foto e a guarda no terceiro. Ele não olha para a pasta. Se você mudou um arquivo e não o escolheu, a foto sai sem a mudança, e o Git não considera isso um erro.

::: definicao Commit
O registro do estado do projeto que estava na área de preparo, com uma mensagem, uma autoria, uma data e o endereço do commit anterior. A palavra vale para a ação de registrar e para o próprio registro [@gitglossary].
:::

Na documentação em inglês, a área de preparo aparece com dois nomes: *staging area* e *index*. É a mesma coisa.

## A foto traz o projeto inteiro, e não só o que mudou
A primeira passada diz que você escolhe o que entra na foto. Vale completar: o que você escolhe são as **mudanças**. A foto que sai mostra o projeto todo, com os arquivos que não mudaram do jeito que estavam. O glossário do Git é claro sobre isso: ele guarda estados, e não mudanças [@gitglossary].

```svg alt="Três fotos lado a lado. A primeira tem canteiro e tarefas, novos. A segunda tem os dois, e só canteiro mudou. A terceira tem os três, e só mapa é novo" legenda="Cada foto traz o projeto inteiro. As caixas amarelas são o que você escolheu mudar; as cinzas vieram da foto anterior. A seta aponta para a foto de antes."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><rect x="14" y="50" width="116" height="176" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="72" y="34" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">foto 1</text><g transform="translate(60 58) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><rect x="22" y="94" width="100" height="32" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="72" y="115" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">canteiro</text><rect class="move" x="22" y="94" width="100" height="32" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.167;0.333;1" values="0;1;0;0"/></rect><rect x="22" y="136" width="100" height="32" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="72" y="157" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">tarefas</text><rect class="move" x="22" y="136" width="100" height="32" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.167;0.333;1" values="0;1;0;0"/></rect><path d="M142 140L139 140" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M130 140L141 146L141 134z" fill="#b9c5d2"/><rect x="142" y="50" width="116" height="176" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="200" y="34" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">foto 2</text><g transform="translate(188 58) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><rect x="150" y="94" width="100" height="32" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="200" y="115" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">canteiro</text><rect class="move" x="150" y="94" width="100" height="32" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.333;0.5;0.667;1" values="0;0;1;0;0"/></rect><rect x="150" y="136" width="100" height="32" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="200" y="157" font-size="15" text-anchor="middle" fill="#b9c5d2">tarefas</text><path d="M270 140L267 140" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M258 140L269 146L269 134z" fill="#b9c5d2"/><rect x="270" y="50" width="116" height="176" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="328" y="34" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">foto 3</text><g transform="translate(316 58) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><rect x="278" y="94" width="100" height="32" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="328" y="115" font-size="15" text-anchor="middle" fill="#b9c5d2">canteiro</text><rect x="278" y="136" width="100" height="32" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="328" y="157" font-size="15" text-anchor="middle" fill="#b9c5d2">tarefas</text><rect x="278" y="178" width="100" height="32" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="328" y="199" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">mapa</text><rect class="move" x="278" y="178" width="100" height="32" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.667;0.833;1" values="0;0;1;0"/></rect><rect x="20" y="246" width="18" height="14" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="46" y="258" font-size="15" text-anchor="start" fill="#facc15">mudou ou nasceu nesta foto</text><rect x="20" y="272" width="18" height="14" rx="3" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="46" y="284" font-size="15" text-anchor="start" fill="#b9c5d2">igual à foto de antes, e continua nela</text></svg>
```

Confira. O segundo commit mexe em um arquivo só, e a foto tem os dois:

```shell rodar
git init -q horta
cd horta
echo "alface" > canteiro.txt
echo "regar cedo" > tarefas.txt
git add canteiro.txt tarefas.txt
git commit -q -m "Começa a horta"
echo "couve" >> canteiro.txt
git add canteiro.txt
git commit -q -m "Planta couve"
echo "O que mudou:"
git show --format= --name-only HEAD
echo "O que há na foto:"
git ls-tree --name-only HEAD
```

`HEAD` é o nome do commit em que você está, em geral o último. O Git calcula "o que mudou" comparando duas fotos, na hora em que você pergunta. Guardar a foto inteira parece desperdício, e não é: um arquivo igual ao de antes não é copiado outra vez. A parte mais funda desta aula mostra por quê.

## Antes da primeira foto, diga quem está com a câmera
No seu computador, o primeiro `git commit` pode parar e pedir que você se apresente. Todo commit leva um nome e um e-mail. São duas linhas, uma vez por máquina:

```shell
git config --global user.name "Nilza"
git config --global user.email "nilza@example.com"
```

Este bloco é para leitura, e não roda aqui. Use um e-mail que possa ser visto. Em um projeto público, ele fica no histórico para sempre.

# imagine
## O álbum acerta na legenda e engana em três coisas
O álbum da horta acerta no que mais importa: alguém escolhe, registra e explica. Onde ele engana:

- De um álbum de papel, dá para tirar uma foto do meio e ninguém nota. No Git, cada foto guarda uma marca da anterior, e uma troca aparece em todas as que vêm depois.
- Uma câmera registra o que está na frente dela agora. O commit registra o que você **pôs no preparo**, que pode ser a versão de dez minutos atrás.
- Um álbum fica em uma estante só. Uma cópia do repositório leva o álbum inteiro.

A segunda diferença é a que mais derruba gente. A próxima parte trata dela.

# preveja
## Editar depois do add: a foto sai com a versão velha
Faça a previsão antes de ler a saída. A pessoa escolhe o arquivo, lembra de mais uma coisa, edita e registra. O que há na foto?

```shell rodar
git init -q horta
cd horta
echo "alface" > canteiro.txt
git add canteiro.txt
echo "couve" >> canteiro.txt
git commit -q -m "Registra o canteiro"
echo "Na foto:"
git show HEAD:canteiro.txt
echo "Na pasta:"
cat canteiro.txt
git status --short
```

A couve ficou de fora. O `git add` copiou o arquivo como ele estava **naquele momento**. O ` M` da última linha avisa que a pasta tem algo que a foto não tem.

Este tropeço foi observado em gente que já usava Git. Santiago Perez De Rosso e Daniel Jackson, do MIT, pediram a 11 pessoas que criassem um arquivo, mandassem o Git acompanhá-lo, editassem de novo e registrassem tudo. Nove conseguiram. Uma esqueceu de escolher a segunda edição, e outra registrou antes da hora [@perezderosso2016, p. 305]. São poucas pessoas, todas ligadas à mesma universidade, e o número não serve para calcular frequência. Serve para você não tomar esse erro como prova de que não leva jeito.

Os autores vão além: dizem que a dificuldade nasce do desenho da ferramenta. Um arquivo "acompanhado" soa como "tudo o que eu mudar nele vai junto", e não é isso que acontece [@perezderosso2016, p. 298].

## Três previsões e a regra que faltou
| Previsão | O que acontece | Regra |
|---|---|---|
| salvar o arquivo já registra | nada entra no histórico | salvar é da pasta, registrar é do Git |
| `git add` uma vez vale para sempre | vale para a versão daquele momento | editou de novo, escolha de novo |
| uma pasta vazia entra na foto | ela nem aparece no `git status` | o Git acompanha arquivos, e não pastas |

A terceira surpreende quem quer mostrar ao time uma organização de pastas ainda vazia. O costume é pôr um arquivo qualquer dentro de cada uma.

# rodar
## Na sexta, Nilza registrou "tudo"
Nilza e Caio são estagiários na mesma cooperativa, que é fictícia, e dividem um computador. Os dois mexem no programa que soma as fichas de peso. Na sexta, às 17h50, Nilza tem duas coisas prontas: consertou uma soma que pulava a última ficha e juntou à lista as palavras que Osvaldo usa na balança. Ela quer ir embora com tudo guardado. Digita `git add .`, que escolhe tudo o que há na pasta, e registra com a mensagem `tudo`.

Na pasta havia também um rascunho de Caio.

```shell rodar
git init -q cooperativa
cd cooperativa
echo "soma sem a última ficha" > soma.txt
echo "misto" > palavras.txt
git add .
git commit -q -m "Começa o programa das fichas"
echo "soma com todas as fichas" > soma.txt
echo "sujo" >> palavras.txt
echo "ideia do Caio, pela metade" > rascunho.txt
git add .
git commit -q -m "tudo"
git show --format="%an: %s" --name-only HEAD
```

`%an` é o nome de quem registrou. Neste exemplo o nome é Ana, porque esta página roda sempre com a mesma identidade. No computador da cooperativa, era Nilza. A ideia pela metade de Caio está no histórico com o nome dela.

## Na segunda, cada um queria um pedaço
**Fábio**, que fecha o pagamento, precisa da soma certa hoje. A lista de palavras não interessa a ele.

**Tainá** quer entregar a soma e segurar a lista, porque Marlene ainda não conferiu as palavras. As duas coisas estão no mesmo registro. Não dá para levar uma sem a outra.

**Caio** abre o histórico e vê a ideia dele com o nome de outra pessoa, e em um estado que ele não mostraria a ninguém. Fica chateado por dois motivos opostos: não queria que vissem, e não queria perder o crédito.

Tainá e Nilza levam uma hora e quarenta minutos para separar o que teria levado cinco minutos para nascer separado. Os números são inventados, a proporção não surpreende quem já fez isso.

```svg alt="Em cima, um commit de sexta com três assuntos misturados: conta, lista e rascunho de Caio. Embaixo, três faixas separadas: a correção da soma, as palavras de Osvaldo e o rascunho, tracejado, que volta para Caio" legenda="O que muda não é o trabalho, é o corte. Embaixo, cada faixa pode ir, esperar ou voltar sem arrastar as outras."
<svg viewBox="0 0 400 368" font-family="system-ui"><rect width="400" height="368" fill="#0f1419"/><text x="20" y="26" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Sexta: um commit chamado tudo</text><rect x="20" y="36" width="360" height="52" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(34 50) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="62" y="67" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">conta</text><g transform="translate(150 50) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="178" y="67" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">lista</text><g transform="translate(266 50) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="294" y="67" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">Caio</text><text x="20" y="116" font-size="15" text-anchor="start" fill="#b9c5d2">Fábio só quer a conta.</text><path d="M200 88L200 131" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 140L194 129L206 129z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M200 88L200 136"/></circle><text x="20" y="160" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Segunda: um assunto por registro</text><rect x="20" y="172" width="360" height="50" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(32 185) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="66" y="193" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Corrige a soma das fichas</text><text x="66" y="212" font-size="15" text-anchor="start" fill="#e6edf3">pronta, vai para Fábio hoje</text><rect class="move" x="20" y="172" width="360" height="50" rx="9" fill="none" stroke="#6aaeff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.167;0.333;1" values="0;1;0;0"/></rect><rect x="20" y="234" width="360" height="50" rx="9" fill="#3a1f31" stroke="#f472b6" stroke-width="2"/><g transform="translate(32 247) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="66" y="255" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">Junta as palavras de Osvaldo</text><text x="66" y="274" font-size="15" text-anchor="start" fill="#e6edf3">pronta, espera a conferência</text><rect class="move" x="20" y="234" width="360" height="50" rx="9" fill="none" stroke="#f472b6" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.333;0.5;0.667;1" values="0;0;1;0;0"/></rect><rect x="20" y="296" width="360" height="50" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(32 309) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="66" y="317" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">Rascunho de Caio</text><text x="66" y="336" font-size="15" text-anchor="start" fill="#e6edf3">sai do histórico, volta para ele</text><rect class="move" x="20" y="296" width="360" height="50" rx="9" fill="none" stroke="#c084fc" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.667;0.833;1" values="0;0;1;0"/></rect></svg>
```

O conserto é voltar ao ponto antes do `tudo`, sem perder o trabalho da pasta, e escolher de novo. O comando que faz isso, `git reset`, é assunto de [aula:desfazer]. Aqui interessa o depois:

```shell rodar
git init -q cooperativa
cd cooperativa
echo "soma sem a última ficha" > soma.txt
echo "misto" > palavras.txt
git add soma.txt palavras.txt
git commit -q -m "Começa o programa das fichas"
echo "soma com todas as fichas" > soma.txt
echo "sujo" >> palavras.txt
echo "ideia do Caio, pela metade" > rascunho.txt
git add soma.txt
git commit -q -m "Corrige a soma que pulava a última ficha"
git add palavras.txt
git commit -q -m "Junta as palavras usadas na balança"
git log --oneline --stat
git status --short
```

A soma vai para Fábio. A lista espera Marlene. O rascunho aparece com `??` e continua sendo de Caio.

## A conversa sobre o rascunho
Faltava falar com ele. Nilza tinha duas saídas honestas. Podia apagar o rascunho do histórico e contar a Caio. Ou podia perguntar se ele queria o crédito e registrar a ideia com o nome dele, com `--author`. A primeira protege quem não queria mostrar. A segunda protege quem não quer ser esquecido. Só Caio sabe qual das duas dói menos.

Ela perguntou: "Seu rascunho entrou no meu commit de sexta. Fui eu que pus tudo sem olhar. Quer que ele saia, ou que fique com o seu nome?". Ele pediu que saísse, e que ela lembrasse da ideia quando fosse a hora de mostrar. O preço da resposta é real: por algumas semanas, ninguém além dos dois sabe de quem foi a ideia. Por isso ela escreveu a data e o nome dele no caderno das duplas.

## Registre um assunto assim que ele se prova
O hábito que evita a segunda-feira é uma **prática da autora** do curso: gravar cada assunto quando ele fica pronto e conferido, e não tudo no fim do dia. A pergunta que revela a mistura é curta. Tente dizer o commit em uma frase. Se a frase pede um "e", provavelmente são dois.

```svg alt="Linha do tempo com quatro marcas: tentar, provou, tentar, provou. Nas marcas de provou está escrito registre" legenda="O ponto anda no tempo. As marcas verdes são os commits: logo depois da prova, um para cada assunto."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><path d="M30 70H370" stroke="#64748b" stroke-width="3"/><text x="200" y="28" font-size="15" text-anchor="middle" fill="#b9c5d2">Quando registrar</text><circle cx="60" cy="70" r="16" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><g transform="translate(50 60) scale(0.833)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="60" y="110" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">tentar</text><text x="60" y="130" font-size="15" text-anchor="middle" fill="#e6edf3">nada</text><text x="60" y="148" font-size="15" text-anchor="middle" fill="#e6edf3">pronto</text><circle cx="153" cy="70" r="16" fill="#12302a" stroke="#34d399" stroke-width="3"/><g transform="translate(143 60) scale(0.833)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="153" y="110" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">provou</text><text x="153" y="130" font-size="15" text-anchor="middle" fill="#e6edf3">registre</text><text x="153" y="148" font-size="15" text-anchor="middle" fill="#e6edf3">o assunto 1</text><circle cx="246" cy="70" r="16" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><g transform="translate(236 60) scale(0.833)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="246" y="110" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">tentar</text><text x="246" y="130" font-size="15" text-anchor="middle" fill="#e6edf3">outro</text><text x="246" y="148" font-size="15" text-anchor="middle" fill="#e6edf3">assunto</text><circle cx="339" cy="70" r="16" fill="#12302a" stroke="#34d399" stroke-width="3"/><g transform="translate(329 60) scale(0.833)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="339" y="110" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">provou</text><text x="339" y="130" font-size="15" text-anchor="middle" fill="#e6edf3">registre</text><text x="339" y="148" font-size="15" text-anchor="middle" fill="#e6edf3">o assunto 2</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="6s" begin="-0s" repeatCount="indefinite" path="M30 70L370 70"/></circle><text x="20" y="186" font-size="15" text-anchor="start" fill="#b9c5d2">Registre cada assunto quando ele se prova,</text><text x="20" y="206" font-size="15" text-anchor="start" fill="#b9c5d2">e não todos no fim do dia.</text></svg>
```

O estudo mais conhecido sobre isso é de Kim Herzig e Andreas Zeller. Em cinco projetos abertos, eles classificaram à mão mais de 7.000 mudanças. Entre as que citavam uma tarefa, de 6% a 12% misturavam assuntos. Quando havia mistura, em 73% dos casos eram dois [@herzig2013, seção VI]. A mistura é minoria, e quase sempre pequena: um "e", e não uma lista.

O mesmo artigo traz a frase que atrapalha o entusiasmo: para os autores, a mudança misturada não causa problema a quem está desenvolvendo. Ela engana quem depois analisa o histórico, por exemplo para contar defeitos por arquivo [@herzig2013, seção I]. A segunda-feira de Tainá é um contraexemplo inventado, e não uma medida. O que o estudo prova é menor do que se costuma citar: que a mistura existe e que ela suja a contagem.

**Quando não separar:** se um assunto não funciona sem o outro, eles são um só. Uma tela nova, a regra que ela usa e o teste dessa regra podem ir juntos. Cortar por arquivo, um commit para cada um, é o erro contrário.

# linhas
## O status curto dá duas respostas por linha
As duas letras do `git status --short` são duas colunas. A primeira compara o preparo com a última foto. A segunda compara a pasta com o preparo [@gitstatus].

```svg alt="As letras M M diante do nome fichas.txt; a primeira aponta para o preparo e a segunda para a pasta. Abaixo, cinco combinações com o seu significado" legenda="Leia as duas letras como duas respostas. O ponto no meio da linha marca uma coluna vazia, que na tela é um espaço."
<svg viewBox="0 0 400 350" font-family="system-ui"><rect width="400" height="350" fill="#0f1419"/><text x="60" y="48" font-family="monospace" font-size="40" text-anchor="start" fill="#34d399">M</text><text x="100" y="48" font-family="monospace" font-size="40" text-anchor="start" fill="#facc15">M</text><text x="150" y="48" font-family="monospace" font-size="20" text-anchor="start" fill="#e6edf3">fichas.txt</text><path d="M72 58L72 77" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M72 86L66 75L78 75z" fill="#34d399"/><path d="M112 58L112 74L250 74L250 77" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M250 86L244 75L256 75z" fill="#facc15"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M72 58L72 82"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0s" repeatCount="indefinite" path="M112 58L112 74L250 74L250 82"/></circle><text x="20" y="106" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Coluna 1</text><text x="20" y="126" font-size="15" text-anchor="start" fill="#e6edf3">o que está no preparo</text><text x="210" y="106" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Coluna 2</text><text x="210" y="126" font-size="15" text-anchor="start" fill="#e6edf3">o que está só na pasta</text><rect x="20" y="146" width="360" height="32" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="34" y="168" font-family="monospace" font-size="18" text-anchor="start" fill="#34d399">?</text><text x="48" y="168" font-family="monospace" font-size="18" text-anchor="start" fill="#facc15">?</text><text x="80" y="167" font-size="15" text-anchor="start" fill="#e6edf3">o Git ainda não acompanha</text><rect x="20" y="186" width="360" height="32" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="34" y="208" font-family="monospace" font-size="18" text-anchor="start" fill="#34d399">A</text><text x="48" y="208" font-family="monospace" font-size="18" text-anchor="start" fill="#facc15">·</text><text x="80" y="207" font-size="15" text-anchor="start" fill="#e6edf3">novo, escolhido para a foto</text><rect x="20" y="226" width="360" height="32" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="34" y="248" font-family="monospace" font-size="18" text-anchor="start" fill="#34d399">·</text><text x="48" y="248" font-family="monospace" font-size="18" text-anchor="start" fill="#facc15">M</text><text x="80" y="247" font-size="15" text-anchor="start" fill="#e6edf3">mudou, e não foi escolhido</text><rect x="20" y="266" width="360" height="32" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="34" y="288" font-family="monospace" font-size="18" text-anchor="start" fill="#34d399">M</text><text x="48" y="288" font-family="monospace" font-size="18" text-anchor="start" fill="#facc15">·</text><text x="80" y="287" font-size="15" text-anchor="start" fill="#e6edf3">mudou, e foi escolhido</text><rect x="20" y="306" width="360" height="32" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="34" y="328" font-family="monospace" font-size="18" text-anchor="start" fill="#34d399">M</text><text x="48" y="328" font-family="monospace" font-size="18" text-anchor="start" fill="#facc15">M</text><text x="80" y="327" font-size="15" text-anchor="start" fill="#e6edf3">escolhido, e mudou de novo depois</text></svg>
```

```shell rodar
git init -q horta
cd horta
echo "alface" > canteiro.txt
echo "regar cedo" > tarefas.txt
git add .
git commit -q -m "Começa a horta"
echo "couve" >> canteiro.txt
git add canteiro.txt
echo "salsa" >> canteiro.txt
echo "adubar em maio" >> tarefas.txt
echo "norte" > mapa.txt
git status --short
```

`MM` é o caso da couve e da salsa: uma mudança escolhida e outra, posterior, que não foi. Se você registrar agora, a couve entra e a salsa fica.

## Dois diffs, duas perguntas
O `git diff` sem nada mostra o que você mudou e **ainda não escolheu**. Depois do `git add`, ele fica vazio, e muita gente acha que o trabalho sumiu. Para ver o que vai na foto, use `git diff --staged`.

```shell rodar
git init -q horta
cd horta
echo "alface" > canteiro.txt
git add canteiro.txt
git commit -q -m "Começa a horta"
echo "couve" >> canteiro.txt
git add canteiro.txt
echo "Sem escolher:"
git diff
echo "Escolhido:"
git diff --staged
```

Este é o melhor minuto do seu dia de trabalho: ler o `git diff --staged` antes de cada commit, linha a linha, como se fosse de outra pessoa. É ali que aparecem o `print` esquecido, o nome de alguém, a linha que você não lembra de ter escrito. Se não souber explicar uma linha, ela ainda não está pronta.

Quando dois assuntos caem no **mesmo arquivo**, `git add -p` mostra um trecho por vez e pergunta se ele entra. Responda `y` para sim e `n` para não. Vale treinar em um repositório de brinquedo antes de precisar.

## Por dentro, um commit é um texto pequeno
Daqui em diante a aula sobe. Você pode voltar mais tarde sem perder o que vem no fim.

O Git deixa ler o commit por dentro:

```shell rodar
git init -q horta
cd horta
echo "alface" > canteiro.txt
git add canteiro.txt
git commit -q -m "Começa a horta"
echo "couve" >> canteiro.txt
git add canteiro.txt
git commit -q -m "Planta couve"
git cat-file -p HEAD
```

São poucas linhas. `tree` aponta para a lista dos arquivos da foto. `parent` aponta para o commit anterior. `author` é quem escreveu a mudança, e `committer`, quem a registrou. O número grande é a data, contada em segundos desde o começo de 1970. No fim, a mensagem. Os códigos compridos são os nomes das coisas guardadas, e o livro oficial do Git descreve o conjunto como um depósito em que se entrega um conteúdo e se recebe uma chave para buscá-lo [@progit, seção 10.2].

## O nome de cada coisa sai do que ela contém
De onde vem a chave? De uma conta feita sobre o próprio conteúdo. Essa conta se chama **função de resumo**, *hash* em inglês: ela transforma qualquer texto em um código de tamanho fixo, e uma letra trocada muda o código inteiro. O Git costuma usar uma chamada SHA-1, sobre um pequeno cabeçalho mais o conteúdo [@progit, seção 10.2]. Dá para refazer em Python:

```python rodar
import hashlib


def nome(tipo, conteudo):
    dados = conteudo.encode("utf-8")
    cabecalho = f"{tipo} {len(dados)}\0".encode()
    return hashlib.sha1(cabecalho + dados).hexdigest()


print(nome("blob", "alface\n"))
print(nome("blob", "alfaca\n"))
```

```shell rodar
echo "alface" | git hash-object --stdin
```

O primeiro código do Python e o do Git são iguais. `blob` é como o Git chama o conteúdo de um arquivo, sem o nome dele.

Isso resolve a dúvida do desperdício. Dois arquivos iguais têm o mesmo nome no depósito, então são guardados uma vez só. A foto número cem de um arquivo que nunca mudou aponta para o mesmo lugar que a foto número um.

## Mexer no passado muda todos os nomes dali em diante
Cada commit contém o nome do anterior, e o nome de um commit sai do seu conteúdo. Junte as duas coisas:

```python rodar
import hashlib


def corrente(mensagens):
    anterior, nomes = "", []
    for texto in mensagens:
        dados = (anterior + "|" + texto).encode("utf-8")
        anterior = hashlib.sha1(dados).hexdigest()[:7]
        nomes.append(anterior)
    return nomes


print(corrente(["planta alface", "planta couve", "rega"]))
print(corrente(["planta alface", "planta COUVE", "rega"]))
```

O primeiro nome é igual nas duas listas. O segundo mudou, porque o texto mudou. O terceiro mudou **sem que ninguém tocasse nele**, porque ele carrega o nome do segundo.

```svg alt="Três commits ligados em fila. O primeiro teve uma letra trocada. O nome antigo de cada um está riscado e um nome novo aparece embaixo" legenda="Acompanhe o ponto descer: o nome do primeiro entra na conta do segundo, e o do segundo, na do terceiro."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="20" y="18" width="250" height="64" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(32 38) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="66" y="45" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Commit 1</text><text x="66" y="66" font-size="15" text-anchor="start" fill="#b9c5d2">alguém troca uma letra</text><g transform="translate(288 24) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16.555 3.843l3.602 3.602a2.877 2.877 0 0 1 0 4.069l-2.643 2.643a2.877 2.877 0 0 1 -4.069 0l-.301 -.301l-6.558 6.558a2 2 0 0 1 -1.239 .578l-.175 .008h-1.172a1 1 0 0 1 -.993 -.883l-.007 -.117v-1.172a2 2 0 0 1 .467 -1.284l.119 -.13l.414 -.414h2v-2h2v-2l2.144 -2.144l-.301 -.301a2.877 2.877 0 0 1 0 -4.069l2.643 -2.643a2.877 2.877 0 0 1 4.069 0" /><path d="M15 9h.01" /></g><text x="318" y="42" font-family="monospace" font-size="14" text-anchor="start" fill="#b9c5d2">9ad1</text><text x="318" y="68" font-family="monospace" font-size="14" text-anchor="start" fill="#facc15">41c7</text><path d="M316 37H352" stroke="#fb8b8b" stroke-width="2"/><path d="M100 82L100 101" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M100 110L94 99L106 99z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-0.0s" repeatCount="indefinite" path="M100 82L100 106"/></circle><text x="112" y="101" font-size="15" text-anchor="start" fill="#b9c5d2">o nome entra na conta</text><rect x="20" y="110" width="250" height="64" rx="9" fill="#3a1f31" stroke="#f472b6" stroke-width="2"/><g transform="translate(32 130) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="66" y="137" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">Commit 2</text><text x="66" y="158" font-size="15" text-anchor="start" fill="#b9c5d2">guarda o nome do 1</text><g transform="translate(288 116) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16.555 3.843l3.602 3.602a2.877 2.877 0 0 1 0 4.069l-2.643 2.643a2.877 2.877 0 0 1 -4.069 0l-.301 -.301l-6.558 6.558a2 2 0 0 1 -1.239 .578l-.175 .008h-1.172a1 1 0 0 1 -.993 -.883l-.007 -.117v-1.172a2 2 0 0 1 .467 -1.284l.119 -.13l.414 -.414h2v-2h2v-2l2.144 -2.144l-.301 -.301a2.877 2.877 0 0 1 0 -4.069l2.643 -2.643a2.877 2.877 0 0 1 4.069 0" /><path d="M15 9h.01" /></g><text x="318" y="134" font-family="monospace" font-size="14" text-anchor="start" fill="#b9c5d2">5e08</text><text x="318" y="160" font-family="monospace" font-size="14" text-anchor="start" fill="#f472b6">b3f2</text><path d="M316 129H352" stroke="#fb8b8b" stroke-width="2"/><path d="M100 174L100 193" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M100 202L94 191L106 191z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-0.7s" repeatCount="indefinite" path="M100 174L100 198"/></circle><text x="112" y="193" font-size="15" text-anchor="start" fill="#b9c5d2">o nome entra na conta</text><rect x="20" y="202" width="250" height="64" rx="9" fill="#3a1f31" stroke="#f472b6" stroke-width="2"/><g transform="translate(32 222) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="66" y="229" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">Commit 3</text><text x="66" y="250" font-size="15" text-anchor="start" fill="#b9c5d2">guarda o nome do 2</text><g transform="translate(288 208) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16.555 3.843l3.602 3.602a2.877 2.877 0 0 1 0 4.069l-2.643 2.643a2.877 2.877 0 0 1 -4.069 0l-.301 -.301l-6.558 6.558a2 2 0 0 1 -1.239 .578l-.175 .008h-1.172a1 1 0 0 1 -.993 -.883l-.007 -.117v-1.172a2 2 0 0 1 .467 -1.284l.119 -.13l.414 -.414h2v-2h2v-2l2.144 -2.144l-.301 -.301a2.877 2.877 0 0 1 0 -4.069l2.643 -2.643a2.877 2.877 0 0 1 4.069 0" /><path d="M15 9h.01" /></g><text x="318" y="226" font-family="monospace" font-size="14" text-anchor="start" fill="#b9c5d2">c770</text><text x="318" y="252" font-family="monospace" font-size="14" text-anchor="start" fill="#f472b6">08da</text><path d="M316 221H352" stroke="#fb8b8b" stroke-width="2"/><text x="20" y="294" font-size="15" text-anchor="start" fill="#e6edf3">Mudou o primeiro, mudaram os nomes de todos.</text><text x="20" y="314" font-size="15" text-anchor="start" fill="#e6edf3">Os códigos do desenho são inventados.</text></svg>
```

O programa simplifica o conteúdo do commit, e o princípio é o mesmo. A consequência prática: não existe "editar um commit antigo". Existe fazer outro, com outro nome, e refazer todos os que vêm depois. Sozinha, no seu computador, isso não incomoda ninguém. Quando outras pessoas já têm os nomes antigos, vira um problema, que [aula:desfazer] explica.

A garantia tem limite. Os nomes mostram que algo mudou, e não quem mudou nem se o nome da autora é verdadeiro. Como você viu, a autoria é um campo de texto que qualquer um preenche.

# quebre
## O ponto do git add escolhe também o que você esqueceu
`git add .` é cômodo e cego. Ele leva o rascunho do colega, o arquivo de teste, a planilha com nomes de pessoas e, no pior dia, o arquivo com a senha. O que entrou no histórico continua lá depois de apagado da pasta:

```shell rodar
git init -q oficina
cd oficina
echo "gasto do mês" > contas.txt
echo "cofre: 0000" > segredo.txt
git add .
git commit -q -m "Guarda as contas"
rm segredo.txt
git commit -q -a -m "Apaga o segredo"
ls
echo "No commit anterior:"
git show HEAD~1:segredo.txt
```

A pasta está limpa, e a senha inventada continua a um comando de distância. `HEAD~1` é o commit antes do último. Se um dia acontecer com uma senha de verdade, o primeiro gesto é avisar e **trocar a senha**; limpar o histórico vem depois. A ordem e o motivo estão em [aula:segredovazado].

Um arquivo chamado `.gitignore`, na raiz do projeto, lista o que o Git deve deixar de lado. Ele ajuda com o que ainda não é acompanhado. Para o que já entrou em uma foto, não faz efeito.

## Commit não é cópia de segurança
O álbum está na pasta escondida `.git`, dentro do seu projeto. Quem apaga a pasta do projeto apaga o álbum junto. Um computador que quebra leva os dois. Até você enviar os commits para outro lugar, assunto que começa quando você trabalhar com o time, existe uma cópia só.

O mal-entendido tem raiz histórica. A dissertação de Alberto Kummer Neto, na Universidade Federal de Santa Maria, lembra que esses sistemas nasceram como um modo de guardar cópias do código e depois ganharam a navegação pelo histórico [@kummer2017, p. 21]. As duas ideias ficaram presas no mesmo comando.

## Guardar sempre e contar bem puxam para lados opostos
Perez De Rosso e Jackson dão nome ao incômodo. O commit serve a dois propósitos: salvar o trabalho e reunir mudanças que têm a ver umas com as outras. O primeiro pede registrar cedo e muitas vezes. O segundo pede esperar até o assunto ficar inteiro [@perezderosso2016, p. 297]. Os dois não cabem no mesmo gesto.

Pessoas experientes resolvem de jeitos diferentes. Umas registram rascunhos à vontade e arrumam antes de mostrar. Outras só registram o que está pronto e aceitam o risco. Para quem está no estágio, a sugestão da aula é um meio-termo: assuntos pequenos, de meia hora a duas horas. Assim, "cedo" e "inteiro" quase coincidem.

## Quando a máquina registra por você
Um assistente que escreve código também sabe rodar `git add` e `git commit`. Em uma sessão, ele conserta cinco coisas e, se deixar, entrega um pacote só. Enquanto você está aprendendo, a divisão pode ser esta:

- **Peça à máquina:** "Olhe o `git diff` e diga quantos assuntos há aqui. Liste os arquivos de cada um."
- **Confira você:** a lista dela tem todos os arquivos? Há algum que você não reconhece? Dois assuntos que ela separou dependem um do outro?
- **Faça você:** o `git add` com os nomes escritos, um a um, e a leitura do `git diff --staged`.
- **Não entregue ainda:** a decisão do que é um assunto. É ela que ensina a ver as partes de um trabalho.

O commit sai com o seu nome. Quem perguntar por aquela linha daqui a três meses vai perguntar a você, e "foi a ferramenta" não responde. A aula [aula:iacodigo] continua essa conversa.

# agora
## Exercícios
::: exercicio Leia as letras
O `git status --short` mostra as quatro linhas abaixo. Diga o que entra se você rodar `git commit` agora, e o que fica de fora.

```
A  agenda.txt
 M contas.txt
MM lista.txt
?? foto.png
```
:::
::: solucao
Entram `agenda.txt`, que é novo e foi escolhido, e a primeira parte das mudanças de `lista.txt`. Ficam de fora `contas.txt`, que mudou sem ser escolhido, a segunda parte de `lista.txt` e `foto.png`, que o Git nem acompanha.
:::

::: exercicio Um "e" a mais
Diga quantos commits você faria para cada caso, e por quê.
1. Corrigir o preço de um produto e renomear o arquivo de preços.
2. Criar a função que calcula o troco e o teste dessa função.
3. Trocar "Sabado" por "Sábado" em oito arquivos.
:::
::: solucao
1. Dois. O preço pode precisar voltar atrás sem desfazer o nome. Há mais um motivo: se você renomeia e muda muito o arquivo no mesmo commit, o Git pode tratar o caso como um arquivo apagado e outro criado, e fica difícil seguir a história dele [@perezderosso2016, p. 295].
2. Um. O teste prova a função. Separados, um dos dois commits fica sem sentido.
3. Um. São oito arquivos e um assunto só. Cortar por arquivo não ajudaria ninguém.
:::

::: exercicio Preveja a foto
Sem rodar, diga o que o último comando mostra. Depois rode e confira.

```shell
git init -q coral
cd coral
echo "samba" > lista.txt
git add lista.txt
echo "choro" > lista.txt
git commit -q -m "Primeira lista"
git show HEAD:lista.txt
```
:::
::: solucao
```shell rodar
git init -q coral
cd coral
echo "samba" > lista.txt
git add lista.txt
echo "choro" > lista.txt
git commit -q -m "Primeira lista"
git show HEAD:lista.txt
```
Mostra `samba`. O `>` trocou o conteúdo na pasta, e a versão escolhida continuou no preparo. A palavra `choro` existe só na pasta.
:::

::: exercicio Separe dois assuntos
Crie um repositório com dois arquivos já registrados. Mude os dois e crie um terceiro. Faça dois commits de assuntos diferentes e deixe o terceiro arquivo de fora. Prove com um comando que ele ficou de fora.
:::
::: solucao
O caminho é o do segundo programa de "Veja rodar". A prova pode ser `git status --short`, que mostra o terceiro com `??`, ou `git ls-tree --name-only HEAD`, em que o nome dele não aparece. A segunda é mais forte: ela olha a foto, e não a pasta.
:::

::: exercicio A conversa de segunda-feira (resposta falada, dois minutos)
Você registrou, com o seu nome, um arquivo de um colega que estava na pasta. Outras pessoas já viram e elogiaram. Ele ainda não sabe. O que você diz, a quem e em que ordem?
:::
::: solucao
Um ponto para cada item, de 0 a 5:
1. Fala com o colega **antes** de corrigir em público.
2. Diz o fato sem enfeite: "seu arquivo entrou no meu commit".
3. Pergunta o que ele prefere, com pelo menos duas saídas.
4. Conta a quem elogiou de quem é o trabalho, pelo mesmo canal do elogio, se ele concordar.
5. Diz o que mudou no seu jeito de fazer: ler o `git diff --staged` e escolher pelos nomes.

Quem corrige primeiro em público e avisa o colega depois resolve o crédito e tira dele a escolha. Quem só pede desculpa em particular deixa o elogio no lugar errado.
:::

## A sua semana com commits, em minutos
| Dia | O que fazer | Minutos |
|---|---|---|
| Segunda | Crie um repositório para os exercícios do curso e faça o primeiro commit | 10 |
| Terça | Antes de cada commit, leia `git diff --staged` em voz baixa | 5 |
| Quarta | Provoque um `MM` de propósito e explique as duas letras | 10 |
| Quinta | Separe em dois um trabalho que você faria em um | 10 |
| Sexta | Leia o `git log --oneline` da semana e marque os commits com "e" | 5 |

# lembrar
## O que está firme e o que está em debate
**Firme:** o que o commit guarda, o que as letras querem dizer e como o nome sai do conteúdo. Está na documentação, e você refez a conta.

**Medido, com limite:** misturar assuntos acontece em uma parte pequena das mudanças, em cinco projetos de uma linguagem só. Tropeçar no preparo acontece até com quem usa Git. São 11 pessoas.

**Prática da autora:** um assunto por registro, assim que ele se prova.

::: debate A área de preparo ajuda ou atrapalha?
Perez De Rosso e Jackson construíram uma versão do Git sem ela. As 11 pessoas do teste acharam essa versão mais tranquila de aprender. Algumas disseram que sentiriam falta do preparo [@perezderosso2016, p. 303]. As duas reações fazem sentido: a sala de espera pesa para quem tem um assunto na pasta e vale ouro para quem tem três.
:::

::: debate Por onde começar a ensinar?
Gerit Wagner e Laureen Thurner defendem começar por ramos, que são linhas de trabalho paralelas, e só depois ensinar o commit. O argumento é que o mapa geral dá sentido aos comandos [@wagner2025, p. 5 e 6]. É a experiência de quem ensina, sem grupo de comparação. Este curso faz o contrário: você registra o próprio trabalho agora e encontra os ramos quando houver outra pessoa mexendo no mesmo projeto, em [aula:branch]. O preço da nossa escolha é usar a palavra `HEAD` por um tempo sem ver o mapa todo.
:::

## O que cresce em você com este assunto
Cresce a **entrega**. Quem registra por assunto consegue dizer, em qualquer dia, o que está pronto e o que não está. Cresce também o cuidado com **gente**: um commit tem dono, e olhar o que se registra é um jeito de respeitar o trabalho que divide a pasta com o seu.

## Um degrau acima
**No degrau júnior**, o histórico deixa de ser só seu. Alguém vai ler os seus commits para aprovar a sua mudança, e o corte em assuntos vira gentileza com quem lê.

**Quem dirige** vê a sexta-feira de outro jeito. Duas pessoas dividiam um computador e uma pasta, e a cobrança era "deixe tudo guardado antes de sair". Um pedido assim produz um commit chamado `tudo`. Uma segunda máquina, ou uma pasta para cada estagiário, teria custado menos que as manhãs de segunda.
