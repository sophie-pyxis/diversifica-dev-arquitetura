# ideia
## Um arquivo com nove comentários e uma limpeza
A Travessia do Canal é uma empresa fictícia de balsas. Duas embarcações levam carros e caminhões de uma margem à outra, oito vezes por dia. Um programa pequeno diz em que lugar cada veículo fica, para a balsa não pender para um lado.

Caíque, júnior há três meses, abriu o arquivo desse programa em uma segunda-feira. Encontrou isto:

```python
# Hélio, 12/02: primeira versão
# Hélio, 03/05: mudei o limite, ver conversa com a Odete
LIMITE = 6  # era 4, Hélio mudou em maio; rever no verão
# LIMITE = 4
LUGARES = [3, 2, 4, 1, 5]  # lugares

# Não volte para ordem de chegada. Tentamos em 2023
# e o caminhão ficou na ponta.
# importante
fila = sorted(veiculos, reverse=True)  # ordena
# fim
```

São nove comentários para três linhas de código, contando o aviso de 2023 como um só. Ele tinha acabado de aprender uma regra boa: história vai para o Git, comentário fala do presente. Apagou os nove de uma vez. O código continuou fazendo exatamente a mesma coisa, os testes passaram, e Samira aprovou a limpeza com um "que alívio".

Oito daqueles comentários podiam mesmo sair dali. Um deles era a única proteção que o programa tinha.

## Comentário bom responde a uma pergunta de quem lê hoje
::: definicao Comentário do presente
**Comentário do presente** é a frase que continua verdadeira enquanto o código ao lado dela não mudar, e que conta algo que o código não consegue contar sozinho: um motivo, uma unidade, um limite que veio de fora, um caminho que parece bom e não é.
:::

A definição tem duas metades. A primeira tira a história: "era 4" é verdade para sempre e não ajuda a entender o 6. A segunda tira a repetição: `# ordena`, ao lado de `sorted`, é verdade, é do presente e não diz nada.

Repare agora na frase sobre 2023. Ela tem data, fala do passado e parece história. O que ela conta, porém, é um perigo **de hoje**: se alguém voltar para a ordem de chegada, o caminhão vai para a ponta outra vez. O tempo do verbo engana. A pergunta que não engana é outra: *se eu apagar isto, alguém pode errar amanhã?*

## Cada informação tem um lugar em que alguém a procuraria
A linha do `LIMITE` misturava quatro assuntos. Separados, nenhum deles se perde.

```svg alt="Um comentário longo no alto se divide em quatro caixas: comentário, commit, tarefa e teste, cada uma com a parte que lhe cabe" legenda="Em cima, tudo misturado. Siga as setas: cada pedaço vai para o lugar em que alguém o procuraria. Autora e data nem precisam ser escritas."
<svg viewBox="0 0 400 352" font-family="system-ui"><rect width="400" height="352" fill="#0f1419"/><rect x="8" y="12" width="384" height="86" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="20" y="36" font-size="15" text-anchor="start" fill="#b9c5d2">uma linha só, no código:</text><text x="20" y="60" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700"># era 4, Hélio mudou em maio; rever</text><text x="20" y="82" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700"># no verão; a moto não conta peso</text><path d="M200 98V120M104 120H296" stroke="#b9c5d2" stroke-width="2.5" fill="none"/><path d="M104 119L104 131" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M104 140L98 129L110 129z" fill="#b9c5d2"/><path d="M296 119L296 131" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M296 140L290 129L302 129z" fill="#b9c5d2"/><rect x="8" y="140" width="188" height="94" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(18 150) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 8l-4 4l4 4" /><path d="M17 8l4 4l-4 4" /><path d="M14 4l-4 16" /></g><text x="50" y="168" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Comentário</text><text x="20" y="196" font-size="15" text-anchor="start" fill="#e6edf3">a moto não conta peso</text><text x="20" y="218" font-size="15" text-anchor="start" fill="#b9c5d2">vale hoje</text><rect x="204" y="140" width="188" height="94" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(214 150) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M5 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M15 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M7 8l0 8" /><path d="M9 18h6a2 2 0 0 0 2 -2v-5" /><path d="M14 14l3 -3l3 3" /></g><text x="246" y="168" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">Commit</text><text x="216" y="196" font-size="15" text-anchor="start" fill="#e6edf3">de 4 para 6, e por quê</text><text x="216" y="218" font-size="15" text-anchor="start" fill="#b9c5d2">quem e quando: o Git</text><rect x="8" y="246" width="188" height="94" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(18 256) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="50" y="274" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Tarefa</text><text x="20" y="302" font-size="15" text-anchor="start" fill="#e6edf3">rever no verão</text><text x="20" y="324" font-size="15" text-anchor="start" fill="#b9c5d2">com dono e data</text><rect x="204" y="246" width="188" height="94" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(214 256) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="246" y="274" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Teste</text><text x="216" y="302" font-size="15" text-anchor="start" fill="#e6edf3">moto não muda a conta</text><text x="216" y="324" font-size="15" text-anchor="start" fill="#b9c5d2">reclama se mudarem</text><rect class="move" x="8" y="140" width="188" height="94" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.125;0.25;1" values="0;1;0;0"/></rect><rect class="move" x="204" y="140" width="188" height="94" rx="9" fill="none" stroke="#c084fc" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.25;0.375;0.5;1" values="0;0;1;0;0"/></rect><rect class="move" x="8" y="246" width="188" height="94" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.5;0.625;0.75;1" values="0;0;1;0;0"/></rect><rect class="move" x="204" y="246" width="188" height="94" rx="9" fill="none" stroke="#6aaeff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.75;0.875;1" values="0;0;1;0"/></rect><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0s" repeatCount="indefinite" path="M200 98L200 120L104 120L104 132"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-1s" repeatCount="indefinite" path="M200 98L200 120L296 120L296 132"/></circle></svg>
```

A mensagem de commit é o lugar da história porque o Git já guarda, sem ninguém pedir, a autora, a data e as linhas exatas. Como escrever essa mensagem está em [aula:mensagem]. Escolher que comentário vale a pena escrever é assunto de [aula:comentario]. Aqui o trabalho é outro: o comentário **já existe**, foi escrito por alguém, e você precisa decidir o destino dele.

Em uma frase: comentário no código diz por que é assim hoje; o resto tem outra casa.

# imagine
## O que os bilhetes na porta escondem
A porta do consultório acerta em mostrar o cansaço: quatro bilhetes, uma informação útil. Ela esconde duas coisas.

Na porta, quem lê os bilhetes percebe a contradição na hora: "sala 3" e "sala 2" estão um ao lado do outro. No código, o bilhete velho está ao lado do **valor novo**, e quem lê costuma acreditar no que está em português.

E na porta ninguém escreveu "não entre na sala 4, o piso está solto". Se escreveu, esse bilhete não é história. Você não joga fora sem olhar o piso.

# preveja
## O comentário não quebra quando fica errado
Antes de ler: se o código muda e o comentário não, quem avisa?

Ninguém. O Python ignora tudo o que vem depois do `#`. Nenhum teste falha. Lin Tan e colegas, que estudaram o assunto em 2007, apontaram essa diferença: o programa passa por testes antes de ser usado, e o comentário não tem como ser testado para saber se ainda vale [@tan2007, p. 2].

```svg alt="Duas linhas do tempo. O código passa de 10 para 15 e depois 20. O comentário passa de 10 para 15 e para. A partir de junho aparecem marcas de discordância" legenda="Leia da esquerda para a direita. Traço cheio: os dois combinam. Traço cortado com xis: discordam. Nenhum aviso apareceu na tela em junho."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="12" y="26" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">o que o código faz</text><text x="12" y="266" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">o que o comentário diz</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" begin="-0s" repeatCount="indefinite" path="M64 70L352 70"/></circle><path d="M84 70H352" stroke="#6aaeff" stroke-width="3"/><path d="M84 190H352" stroke="#facc15" stroke-width="3"/><circle cx="64" cy="70" r="20" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><text x="64" y="76" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">10</text><circle cx="64" cy="190" r="20" fill="#332c12" stroke="#facc15" stroke-width="3"/><text x="64" y="196" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">10</text><text x="64" y="238" font-size="15" text-anchor="middle" fill="#b9c5d2">criado</text><path d="M64 96V164" stroke="#34d399" stroke-width="3"/><circle cx="164" cy="70" r="20" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><text x="164" y="76" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">15</text><circle cx="164" cy="190" r="20" fill="#332c12" stroke="#facc15" stroke-width="3"/><text x="164" y="196" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">15</text><text x="164" y="238" font-size="15" text-anchor="middle" fill="#b9c5d2">março</text><path d="M164 96V164" stroke="#34d399" stroke-width="3"/><circle cx="264" cy="70" r="20" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><text x="264" y="76" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">20</text><circle cx="264" cy="190" r="20" fill="#332c12" stroke="#facc15" stroke-width="3"/><text x="264" y="196" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">15</text><text x="264" y="238" font-size="15" text-anchor="middle" fill="#b9c5d2">junho</text><path d="M264 96V164" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="5 5"/><path d="M255 121l18 18M273 121l-18 18" stroke="#fb8b8b" stroke-width="4"/><circle cx="352" cy="70" r="20" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><text x="352" y="76" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">20</text><circle cx="352" cy="190" r="20" fill="#332c12" stroke="#facc15" stroke-width="3"/><text x="352" y="196" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">15</text><text x="352" y="238" font-size="15" text-anchor="middle" fill="#b9c5d2">hoje</text><path d="M352 96V164" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="5 5"/><path d="M343 121l18 18M361 121l-18 18" stroke="#fb8b8b" stroke-width="4"/><text x="12" y="296" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">desde junho, os dois discordam em silêncio</text></svg>
```

O guia de estilo do Python é duro sobre isso: um comentário que contradiz o código é pior do que nenhum [@pep8]. Pior porque o silêncio faz você ir olhar, e a frase errada faz você parar de olhar.

## Quando os dois discordam, você não sabe quem errou
Aqui a intuição de quem começa costuma ser "o código roda, então o código está certo". O grupo de Tan construiu um programa que lia comentários de certos assuntos, transformava-os em regras e comparava com o código. Em quatro sistemas grandes e muito usados, achou 60 discordâncias [@tan2007, p. 1].

```svg alt="Sessenta quadradinhos: 33 vermelhos, em que o código estava errado, e 27 amarelos, em que o comentário estava errado" legenda="Cada quadradinho é uma discordância achada por Tan e colegas. Com quase metade de cada lado, ver a discordância não diz quem corrigir."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="12" y="28" font-size="15" text-anchor="start" fill="#b9c5d2">60 discordâncias em quatro sistemas grandes</text><rect x="16" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="41" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="66" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="91" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="116" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="141" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="166" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="191" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="216" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="241" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="266" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="291" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="316" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="341" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="366" y="44" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="16" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="41" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="66" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="91" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="116" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="141" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="166" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="191" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="216" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="241" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="266" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="291" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="316" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="341" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="366" y="72" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="16" y="100" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="41" y="100" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="66" y="100" width="18" height="20" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="91" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="116" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="141" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="166" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="191" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="216" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="241" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="266" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="291" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="316" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="341" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="366" y="100" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="16" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="41" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="66" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="91" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="116" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="141" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="166" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="191" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="216" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="241" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="266" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="291" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="316" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="341" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="366" y="128" width="18" height="20" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect class="move" x="16" y="44" width="18" height="20" rx="4" fill="none" stroke="#fff" stroke-width="3"><animate attributeName="x" values="16;366" dur="5s" repeatCount="indefinite"/></rect><g transform="translate(14 172) scale(1.25)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 8l-4 4l4 4" /><path d="M17 8l4 4l-4 4" /><path d="M14 4l-4 16" /></g><text x="56" y="184" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">33: o código estava errado</text><text x="56" y="206" font-size="15" text-anchor="start" fill="#b9c5d2">o comentário contava a regra verdadeira</text><g transform="translate(14 226) scale(1.25)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="56" y="238" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">27: o comentário estava errado</text><text x="56" y="260" font-size="15" text-anchor="start" fill="#b9c5d2">o código tinha mudado, e a frase ficou</text></svg>
```

Em 33 delas, quem tinha razão era o comentário: ele contava a regra, e o código a desobedecia. Em 27, o código estava certo e a frase tinha ficado velha [@tan2007, p. 1]. Os autores já tinham confirmação de 19 dos 60 casos quando publicaram, e o programa só olhava dois tipos de assunto [@tan2007, p. 3]. A proporção não vale para o seu projeto. A lição vale: **achou uma discordância, não conserte ainda. Pergunte.**

Foi o que faltou no exemplo dos 15 minutos da primeira passada. Uma pessoa nova confiou na frase. Outra poderia ter confiado no número. As duas estariam adivinhando.

# rodar
## Um programa que separa os comentários do arquivo
A primeira passada usou `partition("#")` e avisou que um `#` entre aspas enganaria o método. O módulo `tokenize`, que já vem com o Python, corta o programa em peças e entrega os comentários como peças próprias [@pytokenize]. Com ele, dá para listar os comentários sem errar, e propor um destino para cada um.

```python rodar
import io
import re
import tokenize

codigo = """cor = "#ffcc00"
LIMITE = 6  # era 4, mudou em maio
# LIMITE = 4
# Não volte para ordem de chegada: caminhão na ponta.
total = 0  # TODO: ver com a Odete
"""


def destino(texto):
    if re.search(r"^[Nn]ão |cuidado|nunca", texto):
        return "OLHE: pode ser um aviso"
    if re.search(r"^\w+ = ", texto):
        return "código desligado"
    if re.search(r"era|mudou", texto):
        return "história: commit"
    if texto.startswith("TODO"):
        return "tarefa"
    return "leia"


def listar(fonte):
    pecas = tokenize.generate_tokens(io.StringIO(fonte).readline)
    for p in pecas:
        if p.type == tokenize.COMMENT:
            texto = p.string.lstrip("# ")
            print(p.start[0], destino(texto), "|", texto)


listar(codigo)
```

A cor `"#ffcc00"` da linha 1 não aparece na lista: para o `tokenize`, ela é um texto entre aspas.

O programa propõe, e não apaga. A ordem dos `if` importa: o aviso é procurado **antes** da história, porque confundir um aviso com história custa caro, e o contrário custa uma leitura a mais. E ele erra com facilidade. Troque "Não volte" por "Evite voltar" e veja o aviso cair em "leia". Nenhuma lista de palavras entende um motivo.

## Nove dias depois da limpeza
Na quarta da semana seguinte, chegou um pedido justo. Motoristas reclamavam que quem chegava primeiro nem sempre embarcava primeiro. "Dá para respeitar a ordem de chegada?", perguntou o atendimento.

Caíque leu o código limpo. Uma linha ordenava os veículos do mais pesado para o mais leve, sem explicação. Pareceu gosto de alguém. Ele trocou por ordem de chegada. O teste que existia usava três carros do mesmo peso, e passou.

```python rodar
LUGARES = [3, 2, 4, 1, 5]
LIMITE = 6


def desequilibrio(fila):
    lado = 0
    for peso, lugar in zip(fila, LUGARES):
        lado = lado + peso * (lugar - 3)
    return abs(lado)


chegada = [1, 3, 2, 5, 12]
pesados = sorted(chegada, reverse=True)
for nome, fila in [("chegada", chegada), ("pesados", pesados)]:
    d = desequilibrio(fila)
    print(nome, fila, d, "ok" if d <= LIMITE else "NÃO SAI")
```

O lugar 3 é o meio da balsa. Quanto mais longe do meio, mais o peso conta. É um modelo inventado para a aula. Em uma embarcação de verdade, a estabilidade é calculada por profissional habilitado.

```svg alt="Duas balsas com os mesmos cinco veículos. Na primeira o caminhão de 12 toneladas está na ponta direita; na segunda, no meio" legenda="Os veículos são os mesmos. Em cima, o caminhão de 12 t chegou por último e ficou na ponta. Embaixo, ele foi para o meio. Pesos e limite inventados para a aula."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Por ordem de chegada</text><path d="M14 96H386L356 134H44z" fill="#3f2529" stroke="#fb8b8b" stroke-width="3"/><rect x="50" y="60" width="52" height="34" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="76" y="82.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">5 t</text><rect x="112" y="66" width="52" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="138" y="85.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">3 t</text><rect x="174" y="74" width="52" height="20" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="200" y="90.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">1 t</text><rect x="236" y="70" width="52" height="24" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="262" y="87.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">2 t</text><rect x="298" y="48" width="52" height="46" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="324" y="76.0" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">12 t</text><text x="200" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">desequilíbrio 13: a ponta afunda</text><text x="14" y="172" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Do mais pesado ao mais leve</text><path d="M14 242H386L356 280H44z" fill="#12302a" stroke="#34d399" stroke-width="3"/><rect x="50" y="216" width="52" height="24" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="76" y="233.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">2 t</text><rect x="112" y="206" width="52" height="34" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="138" y="228.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">5 t</text><rect x="174" y="194" width="52" height="46" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="200" y="222.0" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">12 t</text><rect x="236" y="212" width="52" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="262" y="231.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">3 t</text><rect x="298" y="220" width="52" height="20" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="324" y="236.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">1 t</text><text x="200" y="266" font-size="15" text-anchor="middle" fill="#e6edf3">desequilíbrio 4: dentro do limite de 6</text><g class="move"><path d="M0 150q25 -9 50 0t50 0t50 0t50 0t50 0t50 0t50 0t50 0" fill="none" stroke="#6aaeff" stroke-width="3"/><animateTransform attributeName="transform" type="translate" values="0 0;-12 0;0 0" dur="4s" repeatCount="indefinite"/></g><path d="M0 296q25 -9 50 0t50 0t50 0t50 0t50 0t50 0t50 0t50 0" fill="none" stroke="#6aaeff" stroke-width="3"/></svg>
```

Odete comanda a balsa das 6h40. Viu o caminhão ser mandado para a ponta, olhou a linha da água e não saiu. Tirou os cinco veículos, embarcou de novo no olho e partiu 35 minutos depois. Um dos carros levava pão para a feira do outro lado. Chegou com a feira aberta.

No rádio, ela disse uma frase só: "Isso já aconteceu".

# linhas
## A história não tinha sumido, e ninguém sabia que precisava dela
Quando Odete ligou, Caíque abriu o histórico. `git log -S"texto"` acha os commits em que um texto entrou ou saiu do arquivo. Aqui está uma versão pequena da mesma situação, com o Git de verdade:

```shell rodar
git init -q balsa
cd balsa
printf '%s\n' '# Não volte para ordem de chegada.' 'ordem = "peso"' > fila.py
git add fila.py
git commit -q -m "Ordena por peso: caminhão ficou na ponta"
printf '%s\n' 'ordem = "peso"' > fila.py
git commit -q -a -m "Limpa comentários"
printf '%s\n' 'ordem = "chegada"' > fila.py
git commit -q -a -m "Respeita a ordem de chegada"
git log --format=%s -S"Não volte" -- fila.py
```

Dois commits: um que pôs o aviso, outro que o tirou. A mensagem do primeiro traz o motivo inteiro. O Git cumpriu o papel dele.

E mesmo assim falhou para Caíque. **O histórico responde a quem pergunta. O comentário fala com quem não sabia que havia uma pergunta.** Ninguém consulta o passado de uma linha que parece normal. Há ainda um detalhe técnico: `git blame` mostra quem mexeu por último em cada linha que existe, e a documentação avisa que ele não conta nada sobre linhas apagadas [@gitblame]. O aviso apagado não aparece ali.

Essa é a divisão que resolve a dúvida entre comentário e commit:

| A pessoa que lê… | Então a informação mora… | Exemplo |
|---|---|---|
| precisa dela para não errar, mesmo sem procurar | no comentário, e de preferência em um teste | "por peso: o caminhão não pode ficar na ponta" |
| vai procurar quando estranhar algo | na mensagem de commit | "limite de 4 para 6 depois do teste com a balsa nova" |
| precisa fazer algo depois | em uma tarefa, com dono | "rever o limite antes do verão" |
| lê e já vê no código | em lugar nenhum | "ordena" |

## Achar o porquê de uma linha estranha
Quando uma linha não faz sentido e não há comentário, o caminho tem quatro paradas. Pare na primeira que responder.

1. **`git blame arquivo`** mostra, ao lado de cada linha, o último commit que mexeu nela. Se a mensagem for "ajusta formatação", essa pessoa só passou por ali: vá ao commit anterior.
2. **`git log -S"pedaço da linha"`** traz os commits em que aquele texto entrou ou saiu, inclusive os que o apagaram.
3. **O pedido de revisão** desse commit costuma guardar a conversa que a mensagem resumiu.
4. **Uma pessoa.** Chegue com o que achou: "a linha é de maio de 2023, a mensagem diz só 'ajuste'. Você lembra o que aconteceu?".

Cada parada custa menos de cinco minutos. Quando a resposta aparecer, deixe-a onde a próxima pessoa vai tropeçar nela, para que ninguém precise fazer o caminho outra vez.

## Quatro perguntas, nesta ordem
```svg alt="Quatro perguntas em sequência. Evita um erro de hoje: fica. Conta o que mudou: vai ao commit. Pede algo para depois: vira tarefa. Não sei o que quer dizer: pergunte. Se nenhuma, apague" legenda="Comece no alto e pare no primeiro sim. A pergunta do erro vem primeiro porque foi a que Caíque pulou."
<svg viewBox="0 0 400 424" font-family="system-ui"><rect width="400" height="424" fill="#0f1419"/><rect x="8" y="12" width="208" height="62" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(16 30) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="48" y="39" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Evita um erro</text><text x="48" y="60" font-size="15" text-anchor="start" fill="#e6edf3">de hoje?</text><path d="M216 43L249 43" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M258 43L247 37L247 49z" fill="#34d399"/><text x="236" y="34" font-size="15" text-anchor="middle" fill="#34d399">sim</text><rect x="258" y="12" width="134" height="62" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="325" y="39" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Fica</text><text x="325" y="60" font-size="15" text-anchor="middle" fill="#b9c5d2">reescreva e teste</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.2s" begin="-0.0s" repeatCount="indefinite" path="M216 43L250 43"/></circle><path d="M112 74L112 91" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M112 100L106 89L118 89z" fill="#b9c5d2"/><text x="122" y="92" font-size="15" text-anchor="start" fill="#b9c5d2">não</text><rect x="8" y="100" width="208" height="62" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(16 118) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><text x="48" y="127" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Conta o que mudou,</text><text x="48" y="148" font-size="15" text-anchor="start" fill="#e6edf3">quem ou quando?</text><path d="M216 131L249 131" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M258 131L247 125L247 137z" fill="#6aaeff"/><text x="236" y="122" font-size="15" text-anchor="middle" fill="#6aaeff">sim</text><rect x="258" y="100" width="134" height="62" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="325" y="127" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Vai ao commit</text><text x="325" y="148" font-size="15" text-anchor="middle" fill="#b9c5d2">se já não está lá</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.2s" begin="-0.5s" repeatCount="indefinite" path="M216 131L250 131"/></circle><path d="M112 162L112 179" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M112 188L106 177L118 177z" fill="#b9c5d2"/><text x="122" y="180" font-size="15" text-anchor="start" fill="#b9c5d2">não</text><rect x="8" y="188" width="208" height="62" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(16 206) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="48" y="215" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Pede algo para</text><text x="48" y="236" font-size="15" text-anchor="start" fill="#e6edf3">depois?</text><path d="M216 219L249 219" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M258 219L247 213L247 225z" fill="#facc15"/><text x="236" y="210" font-size="15" text-anchor="middle" fill="#facc15">sim</text><rect x="258" y="188" width="134" height="62" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="325" y="215" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Vira tarefa</text><text x="325" y="236" font-size="15" text-anchor="middle" fill="#b9c5d2">com dono</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.2s" begin="-1.0s" repeatCount="indefinite" path="M216 219L250 219"/></circle><path d="M112 250L112 267" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M112 276L106 265L118 265z" fill="#b9c5d2"/><text x="122" y="268" font-size="15" text-anchor="start" fill="#b9c5d2">não</text><rect x="8" y="276" width="208" height="62" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(16 294) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /></g><text x="48" y="303" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Não sei o que</text><text x="48" y="324" font-size="15" text-anchor="start" fill="#e6edf3">quer dizer?</text><path d="M216 307L249 307" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M258 307L247 301L247 313z" fill="#c084fc"/><text x="236" y="298" font-size="15" text-anchor="middle" fill="#c084fc">sim</text><rect x="258" y="276" width="134" height="62" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="325" y="303" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">Pergunte</text><text x="325" y="324" font-size="15" text-anchor="middle" fill="#b9c5d2">antes de apagar</text><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="2.2s" begin="-1.5s" repeatCount="indefinite" path="M216 307L250 307"/></circle><path d="M112 338L112 355" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M112 364L106 353L118 353z" fill="#b9c5d2"/><text x="122" y="356" font-size="15" text-anchor="start" fill="#b9c5d2">não</text><rect x="8" y="364" width="384" height="48" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(16 376) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="50" y="394" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Repete o código: apague</text></svg>
```

A ordem é prática da autora, e não resultado de pesquisa. Ela põe na frente a pergunta de maior custo. Caíque tinha começado pela segunda, "fala do passado?", e ela responde sim para o aviso de 2023.

**Por que funciona.** Cada pergunta tem um destino, então nada fica na dúvida entre apagar e deixar. **O que custa.** Uns dois minutos por comentário, e às vezes uma conversa. **Quando não usar.** Em arquivo gerado por programa, em aviso de licença e em arquivo que vai ser aposentado na semana que vem.

## Palavras que envelhecem primeiro
Alguns comentários já nascem com data de validade, e uma palavra os denuncia. Estes são comuns, com um jeito de reescrever:

| Está escrito | O que há de errado | Fica assim |
|---|---|---|
| "**novo** cálculo da taxa" | novo em relação a quê? | "taxa por eixo, como manda a tabela do porto" |
| "**por enquanto**, só a balsa 1" | não diz até quando | tarefa com dono; no código, "a balsa 2 não tem leitor de placa" |
| "**agora** aceita moto" | conta uma mudança | apague: a linha de baixo já aceita moto |
| "corrige o problema da **semana passada**" | ninguém saberá qual | "placa pode vir com espaço no meio" |
| "ver com a **Odete**" | Odete muda de função, a dúvida fica | a pergunta vai para ela hoje; a resposta vem para cá |

Repare no quarto. Ele virou um dos comentários mais úteis do arquivo, porque a mudança tinha um **fato** escondido dentro: a placa pode vir com espaço. Antes de mandar uma frase para o commit, procure o fato. Muitas vezes a história vai embora e o fato fica.

## Do bilhete ao teste
O aviso de Hélio dependia de alguém ler. Depois da manhã de Odete, o time escreveu a proteção de um jeito que não depende:

```python rodar
LUGARES = [3, 2, 4, 1, 5]
LIMITE = 6


# Do mais pesado ao mais leve: o caminhão precisa ficar no meio.
def ordenar(veiculos):
    return sorted(veiculos, reverse=True)


def desequilibrio(fila):
    pares = zip(fila, LUGARES)
    return abs(sum([p * (lugar - 3) for p, lugar in pares]))


def teste_caminhao_que_chega_por_ultimo_nao_fica_na_ponta():
    fila = ordenar([1, 3, 2, 5, 12])
    assert LUGARES[fila.index(12)] == 3
    assert desequilibrio(fila) <= LIMITE


teste_caminhao_que_chega_por_ultimo_nao_fica_na_ponta()
print("a balsa sai")
```

Compare com o comentário antigo. "Não volte para ordem de chegada. Tentamos em 2023" proibia sem explicar, e a data convidava a apagar. O novo diz **o que precisa ser verdade**: o caminhão no meio. Se alguém achar outra ordem que cumpra isso, o teste deixa. Dar esse nome comprido ao teste tem motivo, em [aula:nomearteste].

Sobrou o pedido dos motoristas, que continuava justo. A solução não estava no código: quem chega primeiro passou a **escolher a próxima viagem** primeiro, e o lugar na balsa continuou sendo decidido pelo peso.

# quebre
## O código desligado quase nunca volta
`# LIMITE = 4` é outro tipo de sobra: código transformado em comentário, para o caso de precisar. Pham e Yang seguiram a vida desses trechos em seis projetos abertos escritos em Java.

- Mexer em código desligado aparece em 4% a 19,3% dos commits, conforme o projeto [@pham2020, p. 5].
- De 2% a 16% dos trechos foram religados ao menos uma vez [@pham2020, p. 7]. A maioria ficou como comentário ou acabou apagada.
- O motivo mais comum para desligar era marcar para apagar depois [@pham2020, p. 9].

Leia os dois últimos juntos. A pessoa já tinha decidido que aquilo ia embora, e deixou a decisão pela metade. Quem chega depois encontra o trecho sem saber disso, e tem medo de tocar.

O estudo também conta o outro lado. Alguns trechos esperavam uma peça que ainda não estava pronta, e testes foram desligados enquanto um defeito era consertado [@pham2020, p. 8 e 9]. Para esses casos existe forma melhor: um ramo, para o que não está pronto ([aula:branch]), e uma marca de teste pulado **com motivo**, para o teste que espera.

## Mudar o código e deixar a frase para trás
Três estudos ajudam a medir o tamanho do problema, e eles não dizem a mesma coisa.

**O que tranquiliza.** Em três sistemas, 97% das mudanças em comentário aconteceram na mesma revisão que mudou o código [@fluri2007, resumo]. Quem atualiza a frase costuma fazer isso na hora. O número não diz quantas vezes o código mudou e a frase **não**.

**O que preocupa.** Radmanesh e colegas olharam o outro lado. Mudanças que deixaram o comentário em desacordo apareceram cerca de 1,5 vez mais antes de um commit que trouxe defeito, na semana seguinte. Em duas semanas, a diferença caiu para 1,14 [@radmanesh2024, p. 14].

**O que falta saber.** O segundo estudo mostra que as duas coisas andam juntas. Pode ser que a frase velha engane. Pode ser também que pressa cause as duas. E quem julgou se a frase estava velha foi um modelo de linguagem, que erra. O trabalho ainda não passou por revisão de outros cientistas.

O maior estudo que encontramos, com a história de 1.500 sistemas, mostra que alguns tipos de mudança levam mais gente a atualizar o comentário do que outros [@wen2019, resumo]. Dele lemos só o resumo.

O gesto que sai daí custa um minuto: **mudou uma linha, leia três linhas para cima e três para baixo.** A lista de linhas alteradas nunca mostra a frase que ficou falsa, porque ela não foi alterada.

## Comentar mais não é entender mais
Cento e quatro estudantes leram trechos de código com comentários de tipos diferentes. A versão mudou a sensação de clareza. Não mudou, de modo que se pudesse medir, o quanto eles entenderam [@borstler2016, resumo].

São trechos curtos e estudantes, e lemos só o resumo. Ainda assim o resultado serve de freio para os dois lados: um arquivo cheio de frases parece cuidado, e um arquivo limpo também parece. Nenhuma das duas aparências protegeu a balsa.

## Hélio, que ainda trabalha ali
Hélio escreveu o programa em 2023 e hoje cuida de outro sistema, duas mesas adiante. Soube da limpeza pelo rádio, junto com o atraso.

"Você apagou o que eu escrevi e não me perguntou", disse ele a Caíque. Estava certo. Caíque pensou em responder que dois comentários começavam com o nome dele e nenhum dizia o motivo. Também estava certo.

Samira, que tinha aprovado, viu o que os dois não estavam dizendo. Hélio não queria os bilhetes de volta. Queria que o ano ruim dele servisse para alguma coisa: em 2023, foi ele quem ouviu Odete no rádio. Caíque não queria brigar por espaço em branco. Queria que alguém tivesse contado.

Havia três saídas na mesa:

- **Pôr tudo de volta.** Acalma Hélio, e o aviso volta a se esconder entre oito sobras.
- **Proibir apagar comentário de outra pessoa.** Ninguém mais perde um aviso, e ninguém mais limpa nada.
- **Quem limpa pergunta sobre o que não entende.** Custa cinco minutos de duas pessoas por limpeza. Se quem escreveu saiu da empresa, a pergunta vai para quem usa.

Ficaram com a terceira. O que resolveu a manhã, porém, foi uma frase de Caíque: "Me conta o que aconteceu em 2023? Quero escrever de um jeito que não dê para apagar sem querer". O teste da seção anterior saiu dessa conversa. O nome dele, comprido, é de Hélio.

E o que Caíque ganhou não foi só um teste. Até aquela semana, ele limpava código. Dali em diante, passou a **perguntar o que uma linha protege** antes de mexer. Com três meses de casa, é o tipo de cuidado que faz um time entregar a alguém um arquivo que importa.

## O que muda quando a máquina escreve
Assistentes de IA gostam de comentar a própria mudança: `# agora usa ordem por peso`, `# corrigido conforme pedido`, `# removida a validação antiga`. São frases dirigidas a você, na conversa de hoje. Amanhã, no arquivo, "agora" não quer dizer nada.

Três pedidos que a autora usa, com o que conferir em cada um:

- "Comente só o que o código não mostra. Nada sobre o que mudou: isso eu ponho no commit." **Confira** na diferença se sobrou "agora", "antes", "novo" ou "corrigido".
- "Que frases deste projeto a minha mudança torna falsas? Liste arquivo e linha, sem corrigir." **Confira** abrindo cada uma. Ela acha frases distantes que você não acharia, e também acusa frases certas.
- "Classifique estes comentários em motivo, história, tarefa e repetição. Marque os que podem ser aviso." **Não peça** que ela apague. O motivo de 2023 estava na memória de Hélio, e ela só vê o arquivo.

Uma tentação própria deste degrau: pedir à máquina que escreva o motivo de um código que você não entendeu. Ela escreve um motivo plausível, em tom seguro, e ele fica no arquivo como verdade. Se você não sabe o porquê, a frase honesta é uma pergunta, e ela vai para uma pessoa.

# agora
::: exercicio 1. Nove comentários, nove destinos
Volte ao arquivo que Caíque encontrou. Dê um destino a cada comentário: fica, commit, tarefa, teste ou lixo. A linha do `LIMITE` tem mais de um assunto. Para o que fica, escreva a versão nova.
:::

::: solucao
| Comentário | Destino |
|---|---|
| `Hélio, 12/02: primeira versão` | lixo: o Git já sabe |
| `Hélio, 03/05: mudei o limite…` | commit; se a mensagem antiga não tem o motivo, pergunte a Hélio e registre em um documento |
| `era 4, Hélio mudou em maio` | commit |
| `rever no verão` | tarefa, com dono e data |
| `# LIMITE = 4` | lixo: é código desligado |
| `# lugares` | reescreva: "ordem em que os lugares são preenchidos; 3 é o meio" |
| `Não volte…` e `e o caminhão…` | fica, reescrito, e vira teste |
| `# importante` | lixo: não diz o quê nem por quê |
| `# ordena` e `# fim` | lixo: repetem o código |

**De 0 a 5:** 2 por manter e reescrever o aviso; 1 por separar a linha do `LIMITE`; 1 por dar motivo ou unidade a `LUGARES`; 1 por não mandar o motivo do limite ao lixo sem antes procurar por ele. Quem apagou o aviso fica com no máximo 2.
:::

::: exercicio 2. Quem está errado?
Você encontra `# reembolso em até 7 dias` acima de `PRAZO = 10`. Escreva a mensagem que manda, e para quem. Não conserte nada ainda.
:::

::: solucao
Uma resposta possível, para quem cuida da regra de reembolso: "Em `reembolso.py`, o comentário diz 7 dias e o código usa 10. O código está assim desde março, segundo o Git. Qual é o prazo combinado com as pessoas hoje? Se for 7, temos clientes esperando mais do que devem, e eu trato como defeito. Se for 10, corrijo a frase e ponho um teste."

**De 0 a 5:** 1 por citar os dois valores e o lugar; 1 por trazer a data pelo Git; 1 por perguntar a quem conhece a regra, e não a quem escreveu a linha; 1 por dizer o que faria em cada resposta; 1 por mostrar quem é afetado. Zero se escolheu um lado sem perguntar.
:::

::: exercicio 3. A conversa que Caíque não teve
Você quer limpar um arquivo de Rosângela, que está no time há seis anos. Há doze comentários antigos, e três você não entende. Escreva a mensagem em até cinco linhas.
:::

::: solucao
"Rosângela, vou mexer em `rota.py` esta semana e queria tirar comentários que contam história, porque o Git já guarda. Nove são desse tipo. Três eu não entendi: linhas 14, 40 e 52. Algum deles evita um erro que ainda pode acontecer? Se sim, me conta o caso, e eu transformo em teste com o motivo ao lado."

**De 0 a 5:** 1 por dizer o que vai fazer e por quê; 1 por mostrar que leu antes de pedir; 1 por apontar as linhas; 1 pela pergunta sobre erro; 1 por oferecer algo em troca. Tire um ponto se a mensagem chama o código dela de bagunçado.
:::

## O cartão da limpeza
Para pôr no pedido de revisão de quem apaga comentários. O de Caíque, refeito:

| Campo | Preenchido |
|---|---|
| Quantos havia e quantos ficaram | 9 e 2 |
| Avisos encontrados | 1: caminhão na ponta, agora com teste |
| O que não entendi e a quem perguntei | o motivo de 2023, a Hélio |
| História que o Git não tinha | por que o limite subiu; fui atrás e pus na mensagem deste commit |
| Tarefa criada | rever o limite antes do verão, com Odete |

| Campo | Preencha |
|---|---|
| Quantos havia e quantos ficaram | |
| Avisos encontrados | |
| O que não entendi e a quem perguntei | |
| História que o Git não tinha | |
| Tarefa criada | |

Mantenha a limpeza em um commit separado da mudança de comportamento. Se der errado, dá para voltar uma sem a outra. Isso é assunto de [aula:prpequeno].

## A sua semana, em minutos
- **A cada mudança, 1 minuto:** três linhas para cima, três para baixo.
- **Um arquivo por semana, 15 minutos:** passe as quatro perguntas nos comentários do arquivo em que você já está mexendo. Não saia limpando arquivo alheio.
- **Uma vez no mês, 10 minutos:** pergunte a alguém antigo "que linha deste sistema você teria medo de ver mudar?". Procure o teste que a protege.

# lembrar
## O que está firme e o que ainda se discute
**Firme.** O Python não lê comentários, e o Git guarda o que foi apagado. Comentário e código discordam em sistemas sérios, e o erro pode estar em qualquer um dos dois.

**Provável.** Deixar a frase para trás anda junto com defeito, sobretudo nos primeiros dias. A causa não está provada.

**Discutido.** Quanto um comentário ajuda a entender. O experimento que citamos não achou diferença medida, e usou trechos curtos. O motivo de 2023 não cabe em trecho curto.

**Pendências escritas em comentário.** Em 2.863 comentários do tipo "a fazer", 46,7% foram julgados de baixa qualidade [@wang2024todo, p. 1]. Em uma tese da UFMG, só 0,36% dos comentários de dívida citavam uma pendência do quadro [@xavier2022, p. 66]. O registro da dívida tem aula própria, [aula:dividaregistro].

**Até onde lemos.** Das onze obras desta aula, três foram lidas só no resumo: Wen, Fluri e Borstler. Os números delas são os que o resumo traz.

## Um degrau acima
**Quem é pleno** não espera a limpeza: ao terminar uma funcionalidade, procura as frases que ela tornou falsas no projeto inteiro, inclusive em telas e documentos. O caminho está em [aula:docviva].

**Quem dirige** olharia para outra parte da história. Em 2023, a empresa pagou por uma lição e guardou o recibo em um comentário. A única pessoa que sabia o motivo mudou de sistema, e ninguém pediu que ela o deixasse em um lugar que grita. Quando alguém troca de time, a pergunta que vale uma hora de agenda é: "o que você sabe que o código não protege?". A resposta vira teste, e não despedida.

Em uma frase: antes de apagar uma frase velha, descubra o que ela estava segurando.
