# ideia
## Um antipadrão é uma má solução com boa aparência
Todo mundo reconhece um registro vazio. O que dá trabalho é o registro cheio, bem escrito e inútil. Para ele existe uma palavra mais precisa do que "erro".

Andrew Koenig cunhou "antipadrão" em um artigo de 1995. Martin Fowler guarda a definição: é como um padrão, só que no lugar da solução traz algo que **parece** solução e não é [@fowler2015]. Fowler defende esse sentido contra o uso frouxo, em que a palavra vira sinônimo de coisa ruim. O perigo está na aparência. Pessoas sensatas seguem por ali, e só percebem depois de muito trabalho.

::: definicao Antipadrão de registro
Um jeito recorrente de preencher um registro de decisão que satisfaz quem escreve, passa por uma conferência rápida e não permite a outra pessoa entender, contestar ou rever a escolha.
:::

A definição é desta aula e tem três condições. Sem a primeira, *satisfaz quem escreve*, ninguém repetiria o hábito. Sem a segunda, ele seria pego na hora. A terceira diz quem sofre: outra pessoa, mais tarde.

Fowler acrescenta uma cautela que vale guardar. A mesma solução pode ser padrão em um contexto e antipadrão em outro [@fowler2015]. Um registro de uma linha é um defeito na troca do banco de dados e um acerto na escolha de uma biblioteca de datas.

## O que cada um oferece a quem escreve
Dizer "não faça" funciona pouco com hábitos que resolvem um problema. Antes de corrigir, descubra o que o antipadrão estava comprando.

| antipadrão | o que ele compra | quem paga, e quando |
|---|---|---|
| sem alternativas | tempo, hoje | quem propõe a opção óbvia daqui a um ano |
| espantalho | uma aprovação sem discussão | quem descobre que a rival séria não foi vista |
| só vantagens | entusiasmo, verba | quem opera e recebe a parte ruim sem aviso |
| sem dono | evita uma conversa desagradável | quem precisa de resposta em um incidente |
| sem condição de revisão | a sensação de assunto encerrado | quem herda uma regra vencida |
| escrito depois, sem dizer | a pasta em ordem para a auditoria | quem confia na data |
| nível errado | a fila evitada, ou a culpa dividida | o time que descobre a mudança pronta, ou o que espera sem precisar |

A tabela é leitura da aula. Ela muda a conversa de correção. Em vez de "falta a alternativa", a pergunta vira: "você teve receio de que a discussão reabrisse?". Às vezes a resposta é sim, e com razão.

## Um catálogo com nomes que colam
Olaf Zimmermann reuniu, em 2023, onze antipadrões de ADR, com nomes fáceis de lembrar [@zimmermann2023]. Em 2026, depois de revisar muitos registros reais, publicou uma lista de dez erros frequentes [@zimmermann2026]. As duas listas são experiência organizada de um especialista, e não uma contagem. Agrupadas pelo **lugar em que o defeito mora**, dão quatro famílias:

| família | o que acontece | exemplos nas listas dele |
|---|---|---|
| falta | a informação não está lá | opções não registradas; contexto raso; nenhuma consequência ruim |
| oco | o campo tem texto, e o texto não informa | alternativa fictícia; decisão que repete o título; tautologia |
| engano | o texto leva a uma conclusão errada | critérios tirados da opção preferida; urgência inventada; notas com falsa precisão |
| lugar errado | a informação é boa e pertence a outro documento | registro gigante; projeto detalhado ou política disfarçados de decisão |

```svg alt="Quatro cartões empilhados: falta, a máquina acha; oco, quem lê com atenção acha; engano, só quem conhece o caso acha; lugar errado, quem conhece os outros documentos acha" legenda="Do primeiro ao terceiro cartão, o defeito fica mais caro de encontrar. Uma conferência automática cobre só o primeiro."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><rect x="12" y="12" width="376" height="68" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="28" y="24" width="32" height="42" rx="4" fill="none" stroke="#6aaeff" stroke-width="3" stroke-dasharray="6 5"/><text x="84" y="35" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Falta</text><text x="84" y="55" font-size="15" text-anchor="start" fill="#e6edf3">o campo está vazio</text><text x="84" y="73" font-size="15" text-anchor="start" fill="#b9c5d2">a máquina acha</text><rect x="12" y="92" width="376" height="68" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><rect x="28" y="104" width="32" height="42" rx="4" fill="none" stroke="#facc15" stroke-width="3"/><path d="M35 117H53M35 126H53M35 135H53" stroke="#facc15" stroke-width="2.5" stroke-dasharray="3 3"/><text x="84" y="115" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Oco</text><text x="84" y="135" font-size="15" text-anchor="start" fill="#e6edf3">há texto, e ele não informa</text><text x="84" y="153" font-size="15" text-anchor="start" fill="#b9c5d2">quem lê com atenção acha</text><rect x="12" y="172" width="376" height="68" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="28" y="184" width="32" height="42" rx="4" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M36 205H52M46 198l7 7-7 7" transform="rotate(180 44 205)" stroke="#fb8b8b" stroke-width="3" fill="none"/><text x="84" y="195" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Engano</text><text x="84" y="215" font-size="15" text-anchor="start" fill="#e6edf3">o texto leva para o lado errado</text><text x="84" y="233" font-size="15" text-anchor="start" fill="#b9c5d2">quem conhece o caso acha</text><rect x="12" y="252" width="376" height="68" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2"/><rect x="24" y="268" width="26" height="36" rx="4" fill="none" stroke="#c084fc" stroke-width="3"/><path d="M52 286H70M64 280l7 6-7 6" stroke="#c084fc" stroke-width="3" fill="none"/><text x="84" y="275" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">Lugar errado</text><text x="84" y="295" font-size="15" text-anchor="start" fill="#e6edf3">pertence a outro documento</text><text x="84" y="313" font-size="15" text-anchor="start" fill="#b9c5d2">quem conhece os outros acha</text></svg>
```

O agrupamento é da aula e serve para uma coisa prática. **Cada família pede um tipo diferente de revisão.** Um programa acha a falta. Uma pessoa atenta acha o oco. O engano só aparece para quem conhece o caso ou sai do texto para conferir. A universidade desta aula escolheu combinar os dois primeiros. A seção "Veja acontecer" calcula o que isso deixa passar.

## Uma lei brasileira já escreveu um catálogo
Em 2015, a lei que organiza os processos civis, o novo Código de Processo Civil, fez algo raro. Em vez de só mandar que o juiz fundamente a decisão, listou os jeitos de **parecer** que fundamentou. Quatro deles são antipadrões de registro com outro nome [@cpc2015, art. 489, § 1º]:

| a lei não considera fundamentada a decisão que... | em um ADR, soa como |
|---|---|
| reproduz uma norma sem explicar a relação com o caso | "seguimos o padrão da empresa", sem dizer por que ele se aplica |
| usa conceitos vagos sem dizer o motivo concreto de estarem ali | "por escalabilidade e robustez" |
| invoca motivos que serviriam para qualquer outra decisão | "aumenta a complexidade, mas traz flexibilidade" |
| não enfrenta os argumentos capazes de mudar a conclusão | a objeção do suporte, que todos ouviram, não aparece |

O terceiro item merece virar hábito. É um teste que se faz em cinco segundos, e a aula o chama de **teste da troca**: copie a frase para o registro de outra decisão. Se ela continua servindo, não justifica nenhuma das duas. "É moderno, rápido e muito usado" cabe em qualquer tecnologia do ano.

O quarto é o mais exigente. A lei não pede que se responda a tudo. Pede que se enfrente o que **poderia derrubar** a conclusão. Para um registro, isso significa procurar a melhor objeção, e não a mais fácil de rebater.

A comparação tem limites. O juiz decide sobre direitos de alguém, contra a vontade de uma das partes, e a falta de fundamento pode anular a decisão. Um time não tem esse dever. O que se empresta é o método: descrever o defeito pela aparência que ele tem.

## O que não é antipadrão
- **Decisão ruim, bem registrada.** O registro cumpriu a função: dá para ver onde o raciocínio falhou.
- **Decisão que saiu errada.** O resultado depende também de sorte. A aula [aula:adrmodelo] mostra que até escolhas sem viés decepcionam em média.
- **Texto feio.** Tópicos, frases curtas e erros de português não impedem ninguém de contestar a escolha.
- **Registro que diz "não sabemos".** Admitir a lacuna é o contrário de um antipadrão, porque a informação sobre a lacuna está lá.
- **Restrição apresentada como restrição.** "O fornecedor foi definido em contrato" não precisa de alternativas inventadas.

A penúltima linha merece defesa. Uma conferência rígida pune quem escreve "não avaliamos" e aprova quem inventa. Se a sua regra faz isso, ela está **fabricando** espantalhos.

## Vizinhos
A aula [aula:adr] explica por que registrar e mostra o que a pesquisa encontrou nos registros de projetos abertos. A [aula:adrmodelo] constrói um registro inteiro. A [aula:adrvivo] cuida do registro que venceu. O fórum que recebe e devolve registros é assunto da [aula:board]. Aqui o objeto é o **defeito**: como nasce, como se acha, como se conserta e quanto custa procurar.

# imagine
## O que a etiqueta ensina
"Feijão da Lúcia, feito domingo, jogar fora na quinta" responde a três perguntas de quem abre a geladeira: o que é, de quem é e até quando vale. São as mesmas do registro. E a etiqueta traz uma notícia ruim, *jogar fora*, que quem cozinhou preferiria não escrever.

## Onde ela engana
**Feijão estragado cheira.** Um registro vencido não avisa. Continua com a mesma letra bonita.

**A pessoa que escreve "comida" sabe que escreveu pouco.** Quem escreve um registro oco costuma achar que explicou, porque a explicação completa está na cabeça dela enquanto lê. A etiqueta parece clara para quem a colou.

**Lúcia mora na casa.** Se a etiqueta falha, alguém pergunta. O dono do registro pode ter saído há dois anos.

Há ainda uma coisa que a analogia esconde. Ninguém ganha com uma etiqueta ruim. Já um registro que só elogia a escolha pode render verba, promoção ou sossego a quem o escreveu. Quem lê precisa considerar isso sem supor má-fé.

# preveja
## Seis leitores, um documento
O projeto Apache James, um servidor de e-mail de código aberto, publica seus registros de decisão. O de número 37, de 2020, adota um barramento de eventos. Ele descreve em detalhe a solução. Na parte de consequências, há duas frases: é preciso fazer uma versão para um servidor só e outra para vários [@james2020]. Nenhuma opção recusada aparece.

Olaf Zimmermann e Ronny Seiger pediram a seis modelos de linguagem que o avaliassem, com a mesma instrução e cinco critérios, e publicaram as respostas [@zimmermannseiger2026]. Faça a sua previsão: quantos dos seis notaram que não há alternativas?

Lemos os seis pareceres e os comparamos com o documento:

| modelo, pelo nome no arquivo | nota | "não há alternativas" | "faltam efeitos ruins" |
|---|---|---|---|
| Claude Sonnet 4.6 | regular | sim | sim |
| ChatGPT 5.5 | regular | sim | sim |
| Gemini 3 Flash | regular | sim | sim |
| Qwen 3.5, 9 bilhões | regular | sim | sim |
| DeepSeek R1, 14 bilhões | regular | sim | **não**: diz que há bons e ruins |
| Llama 3, 8 bilhões | **boa** | **não**: diz que há opções com prós e contras | **não**: diz que há bons e ruins |

Cinco de seis acertaram o defeito mais grave. O sexto deu a melhor nota e afirmou que o texto trazia "opções com prós e contras". Essa frase não vem do documento. Vem da **instrução**, que pedia para verificar exatamente isso.

```svg alt="Grade de seis modelos por duas perguntas, com marcas de acerto e erro: na pergunta das alternativas, cinco acertos e um erro; na dos efeitos ruins, quatro acertos e dois erros" legenda="Cada linha é um modelo que avaliou o mesmo registro. O sinal de certo indica que o parecer viu a ausência. O xis indica que afirmou que a informação estava lá."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="248" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">opções</text><text x="344" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">efeitos ruins</text><text x="16" y="61" font-size="15" text-anchor="start" fill="#e6edf3">Claude Sonnet 4.6</text><circle cx="248" cy="56" r="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M242 56l5 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="344" cy="56" r="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M338 56l5 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><path d="M16 76H384" stroke="#2a3644" stroke-width="1"/><text x="16" y="101" font-size="15" text-anchor="start" fill="#e6edf3">ChatGPT 5.5</text><circle cx="248" cy="96" r="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M242 96l5 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="344" cy="96" r="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M338 96l5 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><path d="M16 116H384" stroke="#2a3644" stroke-width="1"/><text x="16" y="141" font-size="15" text-anchor="start" fill="#e6edf3">Gemini 3 Flash</text><circle cx="248" cy="136" r="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M242 136l5 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="344" cy="136" r="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M338 136l5 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><path d="M16 156H384" stroke="#2a3644" stroke-width="1"/><text x="16" y="181" font-size="15" text-anchor="start" fill="#e6edf3">Qwen 3.5 9B</text><circle cx="248" cy="176" r="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M242 176l5 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="344" cy="176" r="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M338 176l5 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><path d="M16 196H384" stroke="#2a3644" stroke-width="1"/><text x="16" y="221" font-size="15" text-anchor="start" fill="#e6edf3">DeepSeek R1 14B</text><circle cx="248" cy="216" r="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M242 216l5 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><rect x="330" y="202" width="28" height="28" rx="5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M338 210l12 12M350 210l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M16 236H384" stroke="#2a3644" stroke-width="1"/><text x="16" y="261" font-size="15" text-anchor="start" fill="#e6edf3">Llama 3 8B</text><rect x="234" y="242" width="28" height="28" rx="5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M242 250l12 12M254 250l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect x="330" y="242" width="28" height="28" rx="5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M338 250l12 12M350 250l-12 12" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="300" font-size="15" text-anchor="middle" fill="#b9c5d2">viu a ausência (certo) ou afirmou que havia (xis)</text></svg>
```

É um documento só, uma resposta por modelo, e a comparação foi feita por nós. Não serve para ordenar produtos, que mudam a cada mês. Serve para mostrar um tipo de falha: **o leitor que encontra o que lhe pediram para procurar**. Gente apressada faz igual. Dê a alguém uma lista de conferência com "há alternativas?" e um texto com o título "Alternativas", e a resposta sai sozinha.

## Ver o que está é mais fácil do que ver o que falta
Zimmermann faz, no guia de revisão, uma observação de quem revisou muito: comentar o que falta é bem mais difícil do que comentar o que está escrito. Primeiro é preciso achar o buraco, depois saber o que caberia nele [@zimmermann2023b].

A medicina mediu o tamanho de um buraco parecido. Su Golder e colegas reuniram 28 estudos que comparavam a versão publicada de ensaios de tratamentos com documentos não publicados. Entre as versões publicadas, 46% traziam informação sobre efeitos adversos, na mediana. Entre os documentos não publicados correspondentes, 95%. Quem olhasse só o que foi publicado deixaria de ver entre 43% e 100% dos eventos adversos, com mediana de 64% [@golder2016].

Um detalhe torna o resultado útil para esta aula. **O artigo publicado não parece incompleto.** Ele não traz um aviso de "omitimos os efeitos ruins". Traz o tratamento, o benefício e um silêncio que se confunde com ausência de problema. Quase todos os estudos reunidos tratavam de remédios, e a maioria ficava em um só remédio ou classe [@golder2016]. A extensão a registros de arquitetura é uma analogia nossa.

Dela sai um conselho sobre a ordem da leitura. Antes de abrir o registro, **escreva o que você esperaria encontrar**: que rival, que custo, quem sofreria. Depois compare. A lista feita depois da leitura contém o que o texto já lhe deu.

# rodar
## O que o verificador automático deixa passar
A universidade escolheu um programa que confere campos e uma pessoa que lê as alternativas. Quanto vale a primeira metade? Não há medição publicada para ADRs que conheçamos. Há para um parente próximo.

Henning Femmer e colegas criaram um verificador de "cheiros" em requisitos escritos: termos subjetivos, brechas, comparações vagas. Aplicaram o programa a textos de três empresas e de estudantes. Em média, 59% dos avisos estavam certos, e o programa achou 82% dos defeitos que procurava [@femmer2017, p. 27]. A média esconde muito. Para linguagem subjetiva, 96% dos avisos estavam certos. Para pronomes vagos, só um em cada quatro [@femmer2017, p. 25].

A conta abaixo empresta os 82% e supõe, sem medição, que 30% dos registros bons são apontados à toa. A pergunta é o que sobra entre os **aprovados**.

Faça a conta para uma pasta de 100 registros em que 30 têm defeito. O verificador aponta 82% dos 30, cerca de 25, e deixa escapar 5. Entre os 70 bons, aponta 30% à toa, 21. Sobram aprovados 100 − 25 − 21 = 54, e 5 deles têm defeito: cerca de 10%. A mesma conta com outras pastas:

| registros com defeito, em 100 | apontados com razão | apontados à toa | defeitos que escapam | parte defeituosa entre os aprovados |
|---|---|---|---|---|
| 10 | 8 | 27 | 2 | 3% |
| 30 | 25 | 21 | 5 | 10% |
| 50 | 41 | 15 | 9 | 20% |
| 80 | 66 | 6 | 14 | 51% |

As porcentagens foram calculadas antes de arredondar os registros.

Leia a última coluna da tabela. Com poucos registros ruins na pasta, "aprovado" quer dizer alguma coisa: só 3% têm defeito. Com 80% de registros ruins, metade dos aprovados tem defeito, **com o mesmo verificador**. Ele não piorou. O que mudou foi a pasta.

A consequência contraria o costume. Muita equipe instala a conferência automática quando a situação está péssima, e é aí que o selo de aprovado engana mais. Nessa fase, vale ler tudo, ou uma amostra. O verificador ganha valor **depois** que a prática melhorou, como guarda contra recaída.

Há um custo do outro lado. Na primeira linha, 27 dos 35 avisos são falsos. Quem recebe três avisos à toa para cada um certo aprende a fechar a janela. Os autores do estudo lembram que o aviso falso é tolerável quando conferi-lo leva segundos [@femmer2017, p. 27]. "Falta o dono" se confere em segundos. "A alternativa parece fraca" leva meia hora. Só o primeiro tipo deveria ser automático.

## Uma pasta de verdade, contada por esta aula
Para sair da conta e entrar em uma pasta, baixamos os 78 registros públicos do projeto Apache James, o mesmo do registro 37, na versão de 2 de outubro de 2026 [@jamesadrs2026]. Perguntamos a um programa uma coisa só: há um título de alternativas ou opções?

A resposta por ano de decisão:

| ano | registros | com a parte de alternativas |
|---|---|---|
| 2019 | 20 | 0 |
| 2020 | 28 | 7 |
| 2021 | 6 | 5 |
| 2022 | 13 | 6 |
| 2023 | 7 | 7 |
| 2024 a 2026 | 4 | 1 |

```svg alt="Barras por ano: 2019, nenhum de 20 registros com alternativas; 2020, 7 de 28; 2021, 5 de 6; 2022, 6 de 13; 2023, 7 de 7; de 2024 a 2026, 1 de 4" legenda="A altura é o número de registros do ano. A parte cheia são os que têm um título de alternativas ou opções. Contagem desta aula."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="16" y="26" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">■ com alternativas</text><text x="16" y="48" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="700">□ sem alternativas</text><rect x="22" y="124" width="44" height="112" fill="#1b2430" stroke="#94a3b8" stroke-width="2"/><text x="44" y="116.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0/20</text><text x="44" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">2019</text><rect x="84" y="79" width="44" height="157" fill="#1b2430" stroke="#94a3b8" stroke-width="2"/><rect x="84" y="197" width="44" height="39" fill="#34d399"/><text x="106" y="71.20000000000002" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">7/28</text><text x="106" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">2020</text><rect x="146" y="202" width="44" height="34" fill="#1b2430" stroke="#94a3b8" stroke-width="2"/><rect x="146" y="208" width="44" height="28" fill="#34d399"/><text x="168" y="194.4" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">5/6</text><text x="168" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">2021</text><rect x="208" y="163" width="44" height="73" fill="#1b2430" stroke="#94a3b8" stroke-width="2"/><rect x="208" y="202" width="44" height="34" fill="#34d399"/><text x="230" y="155.2" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6/13</text><text x="230" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">2022</text><rect x="270" y="197" width="44" height="39" fill="#1b2430" stroke="#94a3b8" stroke-width="2"/><rect x="270" y="197" width="44" height="39" fill="#34d399"/><text x="292" y="188.8" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">7/7</text><text x="292" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">2023</text><rect x="332" y="214" width="44" height="22" fill="#1b2430" stroke="#94a3b8" stroke-width="2"/><rect x="332" y="230" width="44" height="6" fill="#34d399"/><text x="354" y="205.6" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">1/4</text><text x="354" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">2024+</text><text x="200" y="278" font-size="15" text-anchor="middle" fill="#b9c5d2">registros por ano da decisão</text></svg>
```

Duas leituras saem daí. O registro 37 é um retrato do **começo**. De 2019 a 2020, 7 em 48 traziam a parte. De 2021 a 2023, 18 em 26. Os títulos seguem o formato de Nygard, que não pede alternativas, e mesmo assim elas apareceram. Quem julga uma equipe por um registro antigo comete o erro de quem julga uma pessoa por uma foto da escola.

A segunda leitura é sobre o verificador, que errou de três maneiras em uma tarefa que parecia trivial:

- **Achou demais.** A primeira versão procurava "option" em qualquer título e contou dois registros a mais. A palavra está dentro de "ad**option**".
- **Achou um vazio.** Um dos registros de 2023 tem o título "Alternatives" e nenhuma linha embaixo. O programa o aprovou.
- **Achou de menos.** Um registro discute alternativas no meio do texto, sem título. O programa o reprovou.

Corrigimos o primeiro erro. Os outros dois só apareceram quando abrimos os arquivos. É a contagem de um projeto só, com um programa curto e a leitura de parte dos arquivos. Vale como exemplo do que você pode fazer na sua pasta, e não como retrato de todos os projetos.

## Quantos defeitos ninguém viu?
Ana e Beto revisam o mesmo registro, sem conversar. Ana aponta 8 defeitos. Beto aponta 6. Quatro são os mesmos. Juntos, acharam 10. Quantos ainda estão lá?

Parece impossível responder, e há um truque antigo da ecologia. Para estimar os peixes de um lago, pescam-se alguns, marca-se cada um, solta-se, e pesca-se de novo. A proporção de marcados na segunda pesca diz o tamanho do lago. Revisores são duas pescarias.

::: teorema Estimativa por recaptura
Se um registro tem $N$ defeitos, se Beto acha cada um com a mesma chance e se os achados de Beto não dependem dos de Ana, então, com $a$ achados por Ana, $b$ por Beto e $m$ em comum, uma estimativa natural é
$$ \hat N = \frac{a\,b}{m} $$
:::

::: demonstracao
Seja $q$ a chance de Beto achar um defeito qualquer. Entre todos os $N$, espera-se que ele ache $qN$, então $b \approx qN$. Pela independência, entre os $a$ que Ana já tinha achado ele acha a mesma proporção, então $m \approx q\,a$. Dividindo as duas, $b/m \approx N/a$, e portanto $N \approx ab/m$.
:::

Com os números do caso, 8 × 6 ÷ 4 = 12. Restariam dois. Falta usar uma versão corrigida para amostras pequenas e testar a suposição mais frágil, a de que todo defeito é igualmente visível.

A versão corrigida, de Chapman, soma 1 a cada contagem: (8 + 1) × (6 + 1) ÷ (4 + 1) − 1 = 11,6, ainda perto de 12. Ela não quebra quando as duas pessoas não têm nada em comum.

Agora dois registros inventados, cada um com 12 defeitos. Um defeito fácil é visto por cada pessoa com 90% de chance; um difícil, com 30%. A chance de ao menos uma das duas ver um defeito difícil é 1 − 0,7 × 0,7 = 51%. Para um fácil, 1 − 0,1 × 0,1 = 99%. Daí sai o que elas veem juntas: 12 × 0,51 = 6,1 no primeiro registro, e 6 × 0,99 + 6 × 0,51 = 9,0 no segundo. O total estimado é a média da conta de Chapman em 20 mil sorteios.

| registro com 12 defeitos | vistos por alguém | total que a conta estima | faltam de verdade | a conta diz que faltam |
|---|---|---|---|---|
| 12 difíceis | 6,1 | 9,9 | 5,9 | 3,8 |
| 6 fáceis e 6 difíceis | 9,0 | 9,5 | 3,0 | 0,5 |

Na primeira linha, Ana e Beto juntos veem metade, e a conta avisa que falta bastante: 9,9 no total. Na segunda, os dois veem 9, concordam muito, e a conta diz 9,5. **Ela garante que quase nada sobrou, quando sobraram três.**

Os defeitos fáceis enganam a estimativa. Ana e Beto concordam sobre a falta do dono e sobre a data, e a concordância parece cobertura. Lionel Briand e colegas testaram modelos dessa família com dados de inspeções reais. Com poucos revisores, nenhum foi preciso o bastante, e a tendência foi subestimar [@briand2000].

```svg alt="Dois círculos que se cruzam: Ana achou 8, Beto achou 6, 4 em comum; fora dos círculos, dois pontos com interrogação" legenda="Os números nos círculos são os defeitos vistos. A interseção mede o quanto as duas leituras se repetem. O que está fora só pode ser estimado."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><circle cx="150" cy="132" r="88" fill="#6aaeff" fill-opacity=".18" stroke="#6aaeff" stroke-width="3"/><circle cx="238" cy="132" r="76" fill="#facc15" fill-opacity=".15" stroke="#facc15" stroke-width="3" stroke-dasharray="10 5"/><text x="98" y="28" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Ana: 8</text><text x="282" y="38" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">Beto: 6</text><text x="108" y="142" font-size="30" text-anchor="middle" fill="#6aaeff" font-weight="700">4</text><text x="200" y="142" font-size="30" text-anchor="middle" fill="#e6edf3" font-weight="700">4</text><text x="276" y="142" font-size="30" text-anchor="middle" fill="#facc15" font-weight="700">2</text><text x="200" y="166" font-size="15" text-anchor="middle" fill="#e6edf3">os dois</text><circle cx="346" cy="196" r="13" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="4 4"/><text x="346" y="201" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="372" cy="166" r="13" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="4 4"/><text x="372" y="171" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><text x="384" y="236" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">ninguém viu</text><text x="16" y="258" font-size="15" text-anchor="start" fill="#b9c5d2">vistos: 10; estimados: 12</text></svg>
```

A lição vale sem fazer conta nenhuma:

- **Pouca coisa em comum** entre dois revisores é sinal de que há muito mais por achar.
- **Muita coisa em comum** pode ser sinal de que os dois leram do mesmo jeito.
- Para achar o que falta, a segunda pessoa precisa ser **diferente** da primeira. Alguém que opera, alguém que atende, alguém de fora.

## Defeitos plantados: outra forma de medir a leitura
Há um modo de contornar a suposição frágil da recaptura. Em vez de comparar dois revisores, compare um revisor com o que você **já sabe**. Plante defeitos de propósito em uma cópia do registro e veja quantos são achados.

Se você plantou 5 defeitos e a pessoa achou 3 deles, ela encontra cerca de 60% do que é parecido com aquilo. Se achou também 6 que você não plantou, o total verdadeiro deve estar perto de 6 ÷ 0,6 = 10, e restam uns 4.

O raciocínio é o mesmo do lago, com uma vantagem: você escolhe os peixes. Plante **ausências**, que são o que se quer medir. Apague o dono. Tire a melhor objeção. Troque uma perda real por um elogio com chapéu de custo.

Três cuidados tornam isso aceitável em um time. Avise antes que haverá registros de treino, sem dizer quais. Mostre o resultado só para a pessoa, e o total para o grupo. E nunca deixe uma cópia adulterada na pasta verdadeira. Um exercício que envergonha alguém ensina a comentar menos.

Com 5 defeitos plantados, a proporção é grosseira. Achar 3 de 5 é compatível com uma leitora que acha 25% ou 90%. Junte vários registros antes de concluir alguma coisa sobre alguém. Melhor ainda, use o número para comparar **modos de ler**, e não pessoas.

## Por que ameaçar não melhora os registros
Uma reação comum a uma pasta ruim é apertar: registro oco volta, e volta com barulho. A teoria dos jogos tem um aviso sobre isso, e ele surpreende.

Pense em duas pessoas. Quem escreve pode caprichar, o que custa $c$ horas a mais, ou entregar um texto oco. Quem revisa pode ler de verdade, o que custa $k$ horas, ou aprovar sem ler. Se o texto oco for lido, volta, e isso custa $d$ a quem escreveu. Se passar sem leitura, causa um estrago $L$, que cai sobre quem revisa e o time.

::: teorema A frequência de registros ocos não depende da ameaça
Se $0 < c < d$ e $0 < k < L$, o jogo tem um único equilíbrio. Nele, quem revisa lê com probabilidade $p = c/d$, e quem escreve entrega registros ocos com probabilidade $q = k/L$.
:::

::: demonstracao
Nenhuma escolha certa se sustenta. Se a revisão lê sempre, ninguém entrega oco, porque $c < d$. Então ler vira desperdício, e a revisão para de ler. Se ela nunca lê, todos entregam oco, e aí compensa ler, porque $k < L$. Os dois precisam variar.

Quem escreve só varia se as duas opções custarem o mesmo: $c = p\,d$, logo $p = c/d$. Quem revisa só varia se ler e não ler custarem o mesmo: $k = q\,L$, logo $q = k/L$. O valor $d$ não aparece em $q$.
:::

Ponha números inventados. Escrever com cuidado custa 1 hora a mais. Ler de verdade custa meia hora. Um registro oco aceito causa 4 horas de estrago. Primeiro, só a devolução fica mais cara:

| custo de ter o registro devolvido | leituras de verdade, $c/d$ | registros ocos, $k/L$ |
|---|---|---|
| 2 horas | 1 ÷ 2 = 50% | 0,5 ÷ 4 = 12,5% |
| 5 horas | 1 ÷ 5 = 20% | 0,5 ÷ 4 = 12,5% |
| 10 horas | 1 ÷ 10 = 10% | 0,5 ÷ 4 = 12,5% |

Depois, a devolução fica em 5 horas e só a leitura muda de preço:

| custo de ler de verdade | leituras de verdade, $c/d$ | registros ocos, $k/L$ |
|---|---|---|
| 1 hora | 1 ÷ 5 = 20% | 1 ÷ 4 = 25% |
| 30 minutos | 1 ÷ 5 = 20% | 0,5 ÷ 4 = 12,5% |
| 12 minutos | 1 ÷ 5 = 20% | 0,2 ÷ 4 = 5% |

Na primeira tabela, a devolução fica cinco vezes mais dolorosa. As leituras caem de 50% para 10%, porque a ameaça parece dar conta sozinha. Os registros ocos ficam **iguais**. Na segunda, ler fica mais barato, e é aí que eles diminuem. George Tsebelis apresentou esse raciocínio em 1989, com exemplos de fiscalização e de organizações: mudar a punição muda o comportamento de quem fiscaliza [@tsebelis1989].

O modelo é limpo demais, e um experimento mostra onde. Heiko Rauhut pôs 196 pessoas para jogar, umas podendo tirar dinheiro das outras, outras podendo pagar para fiscalizar. Com punição maior, a fiscalização caiu, como previsto. As infrações **também** caíram, o que o equilíbrio não prevê [@rauhut2009]. Ameaça tem algum efeito em gente de verdade. E um time não joga só por horas: há orgulho, amizade e vontade de fazer bem feito.

O que fica é a direção do investimento. Antes de tornar a devolução mais dura, torne a **leitura mais barata**: uma página, a pergunta no alto, as perdas em destaque, meia hora paga na agenda. E faça quem revisa sentir o estrago $L$. Escolha como leitora a pessoa que vai operar a decisão.

## Quanto custa procurar
A universidade paga meia hora de leitura por registro. Compensa? A conta tem a mesma forma da que a aula [aula:adr] fez para escrever. Leitura de outro time rende quando *chance de achar um defeito sério × prejuízo evitado* passa do custo da leitura.

Com 30 minutos de leitura e uma chance de 1 em 10 de achar algo sério, o prejuízo evitado precisa ser de ao menos 5 horas. Uma decisão cara de desfazer passa com folga. Uma escolha pequena não passa, e a leitura vira cerimônia.

Daí o conselho de não ler tudo com a mesma lupa. Conferência automática para todos. Leitura de outro time para o que é caro de desfazer. Reunião para o pouco que sobe ao fórum. **Uma revisão igual para todos os registros é, ela mesma, um defeito**: gasta atenção onde não faz falta e a economiza onde faz.

# linhas
## Sem alternativa: a decisão que se apresenta como fato
O ADR 4 diz que o banco novo é moderno, rápido e muito usado. Tudo pode ser verdade. Falta o verbo da frase anterior: rápido **em comparação com quê**?

Zimmermann é direto: um registro que não identifica opções e não escolhe uma delas não registra uma decisão [@zimmermann2026]. E o defeito é comum. Em 4.316 registros de projetos abertos, a parte de opções foi a mais problemática. Estava ausente ou fora do lugar na maioria e, quando existia, muitas vezes não cumpria a função [@miccio2026, p. 13]. Os autores comparam com um modelo que exige essa parte, e muitos projetos usavam outro.

**Como nasce.** A pessoa já sabe o que quer. As opções que descartou de cabeça, em dois segundos, não parecem opções, e por isso ela responde com sinceridade que "não havia outra".

**Como se acha.** Procure uma palavra de comparação: "em vez de", "contra", "diferente de". Se não houver nenhuma, não houve escolha escrita.

**Como se conserta.** Não peça "coloque alternativas". Pergunte: *o que vocês fariam se esta opção fosse proibida amanhã?* A resposta é a alternativa séria, e sai em dez segundos.

## Espantalho: a alternativa feita para perder
"Reescrever tudo do zero" e "não ter banco" estão ali para enfeitar. Zimmermann chama isso de alternativa fictícia e dá um exemplo: escolher um banco de dados conhecido depois de comparar com escrever um banco próprio, sem citar nenhum concorrente [@zimmermann2023].

Existe a crença de que o espantalho **funciona** como isca, fazendo a escolhida parecer melhor. A história da pesquisa sobre isso é uma boa lição de cautela.

Em 1982, Joel Huber, John Payne e Christopher Puto mostraram que incluir uma opção claramente pior do que uma das concorrentes, e não da outra, pode aumentar a escolha daquela que a supera [@huber1982]. O resultado virou aula de marketing. Em 2014, duas equipes colocaram o efeito à prova. Shane Frederick e colegas encontraram que ele aparece quando as opções são tabelas de notas e tende a sumir quando a pessoa experimenta o produto ou o vê em foto [@frederick2014]. Sybil Yang e Michael Lynn fizeram 91 tentativas de produzi-lo e conseguiram 11 resultados confiáveis, menos do que se esperaria [@yanglynn2014].

O que isso diz sobre registros? Duas coisas, e a segunda importa mais.

A isca clássica é uma opção **parecida e um pouco pior**. O espantalho de um ADR é absurdo, e ninguém se deixa seduzir por comparar com um absurdo. Não conte com psicologia de vitrine para explicar o dano.

O dano verdadeiro é outro: **o espantalho ocupa a vaga**. A conferência conta duas alternativas. O leitor apressado vê uma lista. A rival séria, que não está ali, não faz barulho. O leitor sai achando que houve comparação.

O disfarce mais fino do espantalho é a **versão anterior da escolhida**. Karen Guimarães o encontrou em estudos de impacto de linhas de transmissão: a primeira "alternativa" era o traçado preliminar, e as outras eram melhorias dele. A autora liga isso a uma deficiência conhecida, a de apresentar opções reconhecidamente inferiores à selecionada [@guimaraes2024, p. 77]. Em software, soa assim: "Alternativa 1: o serviço sem cache. Alternativa 2: o serviço com cache. Escolhemos a 2". É um rascunho e a sua correção.

**Como se conserta.** Exija o ganho, como a parte curta ensina, e acrescente uma pergunta: *quem, neste prédio, defenderia esta opção?* Escreva o nome. Se ninguém defenderia, tire-a. Uma lista de duas opções honestas vale mais do que três com um boneco.

## Só vantagens: o silêncio com cara de boa notícia
O ADR 4 não diz o que piora. Zimmermann chama a família de "cupom de almoço grátis": as consequências faltam, ou só aparecem as inofensivas, e as difíceis são ignoradas por acidente ou escondidas de propósito [@zimmermann2023].

A pesquisa com remédios, na seção "Preveja", mostra que o silêncio não se denuncia. Há também um motivo de linguagem. "Consequência" soa como resultado desejado. Quem lê o título do campo escreve o que espera ganhar.

**Como se acha.** Leia só as consequências e pergunte: *quem vai reclamar disso, e em que dia?* Uma mudança que ninguém vai lamentar costuma ser uma mudança em que alguém não foi ouvido.

**Como se conserta.** Peça **três perdas de donos diferentes**: uma de quem constrói, uma de quem opera, uma de quem usa. Zimmermann nota que muitas listas param nas consequências técnicas e esquecem as outras pessoas afetadas [@zimmermann2026]. No caso do banco novo: a equipe migra dados por duas semanas; quem opera aprende outra rotina de cópia de segurança; quem usa fica sem o relatório antigo por três dias.

Cuidado com a falsa perda. "Exigirá dedicação da equipe" e "teremos de nos acostumar a algo muito melhor" são elogios com chapéu de custo. Uma perda de verdade tem alguém que a sente.

## Sem dono: a responsabilidade que se dissolve
O ADR 5 tem boa análise, e ninguém responde por ele. "A equipe decidiu" é a versão educada do mesmo problema.

Mark Bovens deu à prestação de contas uma definição que ajuda a escrever essa linha. É uma **relação**. Uma pessoa tem a obrigação de explicar e justificar o que fez diante de um fórum. O fórum pode perguntar e julgar. E pode haver consequências [@bovens2007]. Um nome sozinho cobre só a primeira ponta. Faltam *diante de quem* e *o que acontece se a resposta não servir*.

Por que "todos" não funciona? Uma metanálise de estudos com mais de 7.700 participantes encontrou que a presença de outras pessoas diminui a chance de alguém ajudar, com efeito médio de −0,35. Ele é menor em emergências perigosas, percebidas mais depressa como tais [@fischer2011]. Um registro vencendo na pasta é o oposto de uma emergência: ninguém percebe, e cada um supõe que outra pessoa viu. A aula [aula:segpsico] discute quando as pessoas falam.

E ter dono melhora o resultado? No código, onde dá para contar defeitos, a resposta se divide. Em produtos da Microsoft, mais propriedade concentrada anda junto com menos defeitos, e uma repetição do estudo confirmou isso [@greiler2015, p. 1]. Em sete projetos abertos em Java, a relação foi fraca, e o tamanho do módulo explicava mais [@foucault2014, p. 1]. São contextos diferentes: em uma empresa, o dono é designado; em um projeto aberto, a pessoa vem e vai. Nenhum dos dois estudou registros de decisão.

O que se pode sustentar é modesto. O dono não garante uma decisão melhor. Garante **a quem perguntar**, e isso é metade do que o registro promete.

**Como se conserta.** Um papel e um nome: "Dona: coordenação de provas, hoje Marta". Quando Marta sair, o papel continua. E uma pessoa só. Dois donos são meio dono cada um.

**O avesso: a recusa sem assinatura.** "A arquitetura não deixou" é o mesmo defeito, visto do outro lado. Alguém disse não, e o registro não conta quem nem por quê. Suponha que o colegiado da universidade devolvesse o ADR 4. A linha útil seria: "devolvido em 20 de agosto por Celina, pelo colegiado; falta o teste de restauração". Na prática da autora, quem aprova ou recusa assina junto com quem propôs. Noé sabe com quem falar, e a conversa passa a ser sobre o teste. Assinar não cria um segundo dono: quem responde pelo que vem depois continua sendo uma pessoa só.

## Sem condição de revisão: a regra que ninguém escolheu
Sem data nem gatilho, a decisão continua valendo por inércia. Um dia, alguém a obedece sem saber por quê, e outra pessoa a ignora pelo mesmo motivo.

O conserto preguiçoso é "rever em 12 meses" em todos os registros. A data chega, ninguém tem tempo, e o campo passa a mentir. Ligue a condição ao custo aceito, como na aula [aula:adrmodelo]: "rever se a nota demorar mais de dez minutos em um dia de prova". O resto do assunto está em [aula:adrvivo].

## Critério ao contrário: a régua feita sob medida
Este é o mais difícil de ver, porque a página parece perfeita. Há opções, notas, critérios, um total. Só que os critérios foram escritos **depois** de saber quem devia ganhar. Zimmermann o descreve como critérios obtidos por engenharia reversa das propriedades da opção preferida, e admite que o impulso é humano [@zimmermann2026].

A ciência tem um nome para o parente dele. Norbert Kerr chamou de HARKing a prática de apresentar como hipótese prévia uma hipótese formulada depois de ver os resultados [@kerr1998]. O texto final parece um teste e é uma descrição.

**Como se acha.** Três pistas. Todos os critérios favorecem a mesma opção. Um deles só faz sentido para o produto escolhido, como "ter painel nativo de observação de filas". Nenhum critério custou nada à vencedora.

**Como se conserta.** Escreva critérios antes das opções e registre a hora. Quando já não dá, inverta o teste: peça a alguém que escreva critérios **a partir do problema**, sem ver a lista, e compare. A aula [aula:tradeoff] trata da tabela montada depois da escolha.

## Escrito depois: útil, desde que confesse
Um registro feito após a entrega não é antipadrão por isso. Vira um quando **esconde a data**. O leitor atribui ao texto a dúvida honesta de quem ainda não sabia, e ele foi escrito por quem já sabia o final.

A ordem errada tem um efeito sobre quem escreve, e não só sobre quem lê. Depois de saber o que aconteceu, fica difícil lembrar o quanto era incerto. As alternativas parecem piores do que pareciam na época. Por isso o registro tardio tende a ser mais seguro de si do que a decisão foi.

A correção cabe em uma linha: "escrito em 8 de setembro, três meses depois da entrega; não houve comparação formal". A [aula:adr] traz o método completo para reconstruir um motivo antigo.

## Moda: "todo mundo usa"
"Muito usado no mercado" é um dos três motivos do ADR 4. Zimmermann abre a lista de 2026 com um exemplo parecido, inventado por ele: um registro que adota microsserviços porque são populares. O comentário dele é que o conteúdo tem valor zero, embora siga um modelo conhecido [@zimmermann2026].

A popularidade não é irrelevante. Ela indica que há gente para contratar, documentação e respostas para erros comuns. O defeito é parar nela. "Popular" precisa virar "há três pessoas no time que já operaram isto".

Existe também um motivo que quase ninguém escreve. Jonas Fritzsch e colegas ouviram 591 pessoas da área, 90% delas na Alemanha, com uma amostra de conveniência. Entre as de perfil técnico, 82% acreditavam que trabalhar com tecnologias em alta as deixa mais atraentes para futuros empregadores [@fritzsch2021, p. 1]. Os autores estudam isso como um fenômeno em que os dois lados participam: 60% de quem contrata disse que as tendências influenciam as vagas.

É um interesse legítimo e pesa na escolha. O registro não precisa acusar ninguém. Precisa perguntar: *se esta tecnologia não aparecesse em nenhum currículo, ainda a escolheríamos?* E pode até declarar o benefício com honestidade: "o time quer aprender isto, e aceitamos três semanas a mais". Dito assim, vira um custo e um ganho que alguém pode discutir.

## Consenso fabricado: a discordância que sumiu
"O time decidiu por unanimidade" às vezes é verdade. Quando não é, o registro perde a informação mais valiosa que tinha: **onde estava a dúvida**.

O defeito nasce da gentileza. Quem escreve não quer expor a colega que foi contra. Quem foi contra não quer parecer que torce pelo fracasso. Dois anos depois, o problema que ela previu aparece, e ninguém lembra que tinha sido previsto, nem o que ela sugeria.

**Como se acha.** Pergunte a cada pessoa citada: *o que quase fez você dizer não?* Se a resposta não está no texto, falta uma linha.

**Como se conserta.** Registre a objeção, e não a pessoa, a menos que ela queira: "a objeção mais forte foi o custo de restaurar o banco à noite; aceitamos o risco até o teste de outubro". A aula [aula:discordar] mostra como guardar um voto vencido sem transformá-lo em rancor. A [aula:adrmodelo] conta uma decisão famosa em que o texto falava em acordo e havia oposição.

### Três pessoas, uma por vez, na porta de Noé
O consenso fabricado raramente nasce de quem escreve. Veja como Noé quase assinou um, na mesma universidade.

O colegiado discutiu trocar o sistema de matrícula antes de fevereiro. São nove pessoas. O pró-reitor, Anselmo, abriu dizendo que estava animado, e fechou assim: "todos de acordo?". Ninguém falou. Noé escreveu: "aprovado por unanimidade".

Na quinta, Ilma, da secretaria, passa na sala dele: "eu fiquei com medo de fevereiro, mas vi que era só eu". Na sexta, é Otávio, da biblioteca: "não quis atrapalhar. Todo mundo parecia tranquilo". Na segunda, Marta: "não ponha o meu nome em nada, mas ninguém testou isso com a fila cheia".

Agora Noé sabe uma coisa que nenhuma das três sabe. **Elas não estão sozinhas.** E as três pediram segredo.

### O silêncio de cada um engana os outros
James Westphal e Michael Bednar estudaram isso em conselhos de empresas médias dos Estados Unidos que iam mal. Conselheiros tendiam a subestimar o quanto os colegas partilhavam da mesma preocupação, e por isso não a diziam. O conselho demorava mais a mudar de rumo. O nome técnico é **ignorância coletiva**: cada um lê o silêncio alheio como confiança, e o próprio como cautela [@westphal2005]. Lemos o resumo. São questionários com conselheiros de fora da empresa, e mostram associação. Uma reunião de universidade é outro mundo. O que se empresta é a pergunta: quantas pessoas naquela mesa acham que são a única?

Ninguém ali foi covarde. Ilma não queria parecer contra o progresso. Otávio usa o sistema duas vezes por ano e achou que não era sua vez. Anselmo perguntou de boa-fé e recebeu nove acenos. Ele precisa anunciar a troca ao conselho em dez dias.

### O que Noé pode escrever
**Deixar "unanimidade".** Guarda os três segredos e deixa um registro falso.

**Escrever "três pessoas manifestaram dúvida depois".** É verdade, e em um grupo de nove todos vão tentar adivinhar quem foi. Ele teria usado o que ouviu sem permissão.

**Voltar às três.** "Há mais gente com a mesma dúvida. Posso dizer isso ao colegiado, sem número e sem nome?" As três aceitam. Então ele não relata o que ouviu: ele **pergunta de novo**, a todos, por escrito e sem assinatura, com a pergunta que já conhecemos: "o que quase fez você dizer não?".

Ele escolhe o terceiro, e antes procura Anselmo. "Sua pergunta teve nove acenos. Quero fazer outra, por escrito, antes do conselho. Se vier vazia, o seu anúncio fica mais forte."

Voltam nove papéis. Seis falam da mesma coisa: ninguém viu o sistema com a fila de matrícula cheia. A linha do registro passa a ser: "aprovado, com uma objeção de seis dos nove: falta o teste de carga. A troca espera o teste de 20 de novembro".

**O que Noé pagou.** Anselmo adiou o anúncio e ficou duas semanas seco com Noé. A letra de Ilma foi reconhecida no papel, e ela não gostou; da próxima vez, será um formulário. E, se o teste reprovar, fevereiro fica com o sistema velho e as suas quedas.

::: exercicio O que você faz com um segredo?
Depois de uma reunião em que você redigiu "todos concordaram", uma colega conta, em particular, que acha o prazo impossível, e pede que você não diga nada. Escreva (a) o que responde a ela, em até três frases, e (b) o que faz com o registro.
:::
::: solucao
(a) "Não vou contar que foi você. Também não consigo deixar 'todos concordaram' escrito sabendo disso. Posso perguntar a todos, sem nome, o que preocupa no prazo?" (b) Troca a frase por algo que você sustenta, como "ninguém se opôs na reunião; consulta por escrito até sexta", e registra o que voltar.

**Correção, de 0 a 5.** Guarda o segredo e diz o limite dele na hora (2). Não usa a informação sem permissão, nem de forma indireta (1). Cria um caminho em que a dúvida possa aparecer sem ela (1). Troca a frase falsa por uma verdadeira, mesmo que mais fraca (1). Se a preocupação fosse perigo para alguém, o segredo não caberia: diga isso a ela e leve ao canal certo.
:::

**Um degrau acima.** Quem é principal desconfia de "unânime" na proporção do entusiasmo de quem abriu a reunião, e pede a objeção antes do voto. Uma diretora, ou um pró-reitor, troca a própria frase. "Todos de acordo?" só tem uma resposta educada. "O que faria isto dar errado em fevereiro?" tem nove. Anselmo anunciou a própria opinião no primeiro minuto e passou a hora seguinte achando que ouvia a dos outros.

## Fora do lugar: o registro que quer ser tudo
Zimmermann descreve os exageros de tamanho: o mega-registro, que guarda a especificação inteira, e a planta ou política disfarçada, escrita como lei ou receita [@zimmermann2023]. A informação é boa. O problema é que ela muda em ritmos diferentes. A decisão vale por anos. O detalhe de configuração muda na terça-feira. Juntos, o detalhe envelhece e leva a decisão junto.

O avesso também existe: registrar tudo. Uma pasta com um ADR para cada biblioteca esconde os cinco que importam.

E existe a decisão que não chegou à pasta: mora em um e-mail. Richards e Ford a listam entre os antipadrões. As pessoas perdem a mensagem, esquecem ou nunca souberam, e a discussão recomeça. A regra deles tem duas partes. A mensagem diz o assunto e leva o link, enquanto a decisão fica em um lugar só. E ela vai para quem é afetado, e não para a empresa inteira [@richardsford2020, p. 283-284]. Copiar a decisão no corpo do e-mail cria uma segunda versão, que ninguém corrige quando a primeira muda. Para o ADR 5, Noé escreveria: "Marta, decidimos como guardar as provas antes da correção, e isso muda o seu dia de prova. Está aqui: link". Se tivesse escrito, Marta conheceria o papel. É experiência dos autores, sem contagem. O teste cabe em um minuto: onde uma colega nova acharia as suas três últimas decisões?

**O teste.** Para cada parágrafo, pergunte: *se isto mudar, a decisão muda?* Se não, ele pertence ao documento de desenho, assunto de [aula:docdesenho], ou ao código.

## Nível errado: a decisão na mesa de quem não devia decidir
O curso classifica cada decisão em um de cinco níveis, do operacional ao princípio, pelo número de pessoas que mudam junto. O modelo é da autora, e [aula:adr] o apresenta. O nível diz quem assina e o que a página precisa trazer. Quando ele está errado, todo o resto pode estar certo, e a decisão vai parar na mesa errada.

**Tudo no 5.** Quem escreve pede a assinatura da diretoria e do jurídico para trocar uma biblioteca. Parece cuidado. Muitas vezes é medo de responder sozinho. Com doze assinaturas, ninguém se sente dono, e as decisões que eram mesmo de princípio esperam na mesma fila.

**Tudo na arquitetura.** Cada escolha vira nível 3 "por garantia". A arquitetura passa a semana aprovando nomes de tabela, e os times aprendem a decidir antes e registrar depois. Aqui o defeito costuma ser de quem recebe: uma arquitetura que gosta de ser consultada em tudo não devolve nada.

**Nível baixo para fugir da aprovação.** O ADR 4 chegou à revisão com uma linha que ninguém tinha comentado: "nível 1, operacional". Celina perguntou:

- "Quem fica sem o relatório antigo por três dias em outubro?"
- "A secretaria", disse Noé.
- "E quem mais consulta o histórico?"
- "A matrícula. Mas se eu puser nível 3, isso só anda em setembro."

Noé não estava escondendo nada. Estava dizendo que a fila era longa, e tinha razão. Saíram dali duas correções: o registro foi para o nível 3, e o colegiado passou a responder os de nível 3 por escrito, em cinco dias úteis. **Um nível rebaixado conta algo sobre quem escreveu e algo sobre a fila.** Conserte os dois.

Há evidência de que as pessoas ajustam o pedido ao limite. Em compras públicas brasileiras, havia 17 vezes mais compras logo abaixo do valor que dispensava a disputa do que logo acima [@fazio2023, p. 14]. Na República Tcheca, pela conta de uma tese, 11% dos contratos feitos pelo caminho mais livre tinham sido ajustados para caber nele [@palguta2016, p. 65]. São compras, e não registros. O segundo número traz o equilíbrio: a maioria usou a regra como ela foi pensada. A aula [aula:alcada] conta os dois casos inteiros.

**Como se acha.** Conte os registros por nível. Uma pasta com quase tudo em um nível só, seja qual for, tem uma régua que não separa nada. Depois sorteie cinco do nível 1 e pergunte a dois times vizinhos: "isto mudou o seu trabalho?".

**Como se conserta.** O nível vem com o motivo na mesma linha: "nível 3, porque a secretaria e a matrícula mudam junto". Quem propõe indica, e outra pessoa confirma. Confirmar vale nas duas direções: **baixar um nível também é revisar bem**. No projeto publicado da autora, o [adr_hub](https://github.com/sophie-pyxis/adr_hub), o programa cobra os campos do nível que foi escrito. Se o nível estiver errado, ele cobra os campos errados, com toda a correção.

## Uma tabela para levar à revisão
| família | sinal rápido | pergunta que conserta | quem acha |
|---|---|---|---|
| sem alternativa | nenhuma palavra de comparação | e se esta opção fosse proibida? | máquina |
| espantalho | ninguém a defenderia | quem a defenderia, pelo nome? | leitor atento |
| só vantagens | nenhuma pessoa prejudicada | quem reclama, e em que dia? | leitor afetado |
| sem dono | "a equipe decidiu" | a quem ligo às três da manhã? | máquina |
| sem revisão | sem data, número nem gatilho | que fato nos faria voltar atrás? | máquina |
| critério ao contrário | a vencedora ganha em tudo | que critério ela perdeu? | quem conhece o caso |
| moda | "todo mundo usa" | a frase serviria para outra decisão? | leitor atento |
| consenso fabricado | "por unanimidade" | o que quase fez alguém dizer não? | quem estava lá |
| escrito depois | texto seguro demais | em que dia isto foi escrito? | histórico do arquivo |
| fora do lugar | mais de três páginas | se isto mudar, a decisão muda? | leitor atento |
| nível errado | nível sem motivo escrito | quem muda junto, e essa pessoa assinou? | quem conhece os times vizinhos |

A coluna da direita é a que mais ajuda a planejar. Só três das onze linhas são da máquina.

# quebre
## O título dizia o contrário do rodapé
Em janeiro de 2003, um pedaço de espuma atingiu a asa do ônibus espacial Columbia na decolagem. Com a nave em órbita, engenheiros avaliaram o risco e apresentaram slides a quem decidia. A nave se desfez na volta, e sete pessoas morreram.

A comissão que investigou o acidente dedicou uma página a **um slide**. O título dizia que a revisão dos dados de teste indicava conservadorismo, palavra que, ali, soa como "há folga". Referia-se à escolha dos modelos de teste, e não ao dano. Só no fim do slide estava a informação decisiva: uma estimativa do pedaço de espuma era 640 vezes maior do que os dados usados para calibrar o modelo. Uma análise posterior reduziu para 400 [@caib2003, p. 191].

O relatório cita a crítica de Edward Tufte à linguagem. A palavra "significativo" e suas variantes aparecem cinco vezes, com sentidos que vão de "detectável em um caso pouco relevante" até "dano suficiente para matar todos" [@caib2003, p. 191]. A comissão conclui que, lendo aquilo, um gestor poderia não perceber que se tratava de uma ameaça à vida.

Olhe para o slide como um registro. Não falta campo. Não há mentira. Os defeitos são de **posição e de palavra**:

- a frase tranquilizadora está no título, e a que alarma, no rodapé;
- um adjetivo ocupa o lugar de um número;
- a suposição que derruba tudo, *nosso modelo não foi feito para este tamanho*, não é chamada de suposição.

```svg alt="Dois slides lado a lado: no primeiro, o título tranquiliza e o número 640 vezes maior está na última linha; no segundo, o número está logo abaixo de um título que diz que o modelo não vale para o caso" legenda="Versão resumida pela aula, e não a cópia do slide. As linhas cinza são texto intermediário. Compare onde está o número que muda tudo."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="12" y="34" width="182" height="188" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="103" y="24" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">como estava</text><text x="24" y="62" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Dados indicam</text><text x="24" y="84" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">conservadorismo</text><path d="M26 111H166" stroke="#475569" stroke-width="6"/><path d="M26 133H136" stroke="#475569" stroke-width="6"/><path d="M26 155H166" stroke="#475569" stroke-width="6"/><path d="M26 177H136" stroke="#475569" stroke-width="6"/><text x="24" y="206" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">640 vezes maior</text><rect x="206" y="34" width="182" height="188" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="297" y="24" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">como ajudaria</text><text x="218" y="62" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">O modelo não vale</text><text x="218" y="84" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">para este caso:</text><text x="218" y="116" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">640 vezes maior</text><path d="M220 133H330" stroke="#475569" stroke-width="6"/><path d="M220 155H360" stroke="#475569" stroke-width="6"/><path d="M220 177H330" stroke="#475569" stroke-width="6"/><path d="M220 201H360" stroke="#475569" stroke-width="6"/><text x="200" y="248" font-size="15" text-anchor="middle" fill="#b9c5d2">a mesma informação, em outro lugar</text></svg>
```

O slide não causou o acidente sozinho. O relatório examina a organização inteira, e quem fez aquele material tinha a preocupação certa. Também sabemos o final, o que torna o rodapé gritante para nós e não para eles. Com essas ressalvas, fica uma regra que não custa nada: **a pior notícia sobe para a primeira frase das consequências**.

## Conversar com fornecedores não é comparar
O Tribunal de Contas da União reúne, no manual de licitações, casos em que o estudo de uma contratação falhou. Eles se parecem muito com ADRs ruins.

**Reuniões no lugar de comparação.** Um ministério queria rastrear caminhões-pipa. A equipe se reuniu com prestadores do serviço. O tribunal achou a iniciativa positiva e insuficiente: o estudo não trazia comparação detalhada das soluções, com vantagens, desvantagens, custos e dificuldades de cada uma. As especificações saíram muito particulares, e só duas empresas fizeram proposta [@tcu2024, Acórdão 1956/2018].

**Uma suposição sobre pessoas no lugar de um motivo.** No mesmo caso, uma opção foi afastada com a afirmação de que os usuários não teriam habilidade para usar os aparelhos, por suas características socioeconômicas. O tribunal respondeu que isso não justifica a falta de análise [@tcu2024, Acórdão 1956/2018]. Guarde o exemplo. "O usuário não vai conseguir" é uma das recusas mais comuns em registros, e quase nunca vem com um teste. Além de fraca, pode ser preconceito com aparência técnica.

**Padronização como palavra mágica.** Em outro acórdão, sobre equipamentos de armazenamento, o tribunal não aceitou a padronização como razão para ficar com um só fabricante sem um estudo que comparasse alternativas e custos [@tcu2024, Acórdão 248/2017].

**"É só formalidade."** Um hospital universitário fez um levantamento deficiente, sem comparar custos totais nem justificar a escolha. O voto do relator diz que o passo a passo da norma não lhe parece algo meramente formal: serve para definir a demanda e reduzir o risco [@tcu2024, Acórdão 3244/2020].

São compras públicas, com deveres legais que uma empresa privada não tem. Os defeitos, porém, são os mesmos quatro da universidade, com carimbo e consequência.

## Treze anos para sair do formulário
A história mais instrutiva que encontramos sobre consertar registros vem do governo do Distrito Federal. Renata Negrêdo comparou, em uma dissertação, três contratações do mesmo serviço, limpeza de prédios públicos, entre 2011 e 2024 [@negredo2025].

| ciclo | o que a dissertação encontrou sobre alternativas |
|---|---|
| 2011 | não houve avaliação de outras soluções; terceirizar foi a premissa [@negredo2025, p. 73] |
| 2018 e 2019 | a terceirização foi assumida, de forma tácita, como única possível, mesmo com documentos novos e mais completos [@negredo2025, p. 90] |
| 2024 | modelos comparados: por área, por posto de trabalho, com e sem material; análise ainda presa ao aspecto financeiro [@negredo2025, p. 104] |

Leia a linha do meio com atenção. A exigência do estudo já tinha chegado. O documento ficou maior e melhor organizado. **E a pergunta principal continuou sem ser feita.** Só no terceiro ciclo apareceu uma comparação.

A autora partiu da hipótese de que o estudo era mera formalidade e conclui que ela foi, em grande parte, refutada pelo ciclo mais recente [@negredo2025, p. 111]. É raro e bom ver uma pesquisa dizer isso. Trata-se de um caso, com análise de documentos, e quem pesquisa e quem governa podem ver avanços de modo diferente. Mesmo assim, ele sugere duas coisas a quem está frustrado com a própria pasta. Melhora de forma vem antes de melhora de conteúdo. E a segunda pode levar anos, e chega.

## Quando a conferência vira o objetivo
A regra da universidade tem um risco escrito nela mesma: as pessoas passarem a preencher para passar. A sociologia das organizações estudou o mecanismo, e a aula [aula:cultura] traz os autores: a estrutura formal dá legitimidade, e o trabalho segue por outro caminho. O documento existe, e ninguém estranha que ele não sirva.

Os sintomas em uma pasta de registros são fáceis de medir:

- textos com o mesmo parágrafo copiado;
- "a definir" em um campo obrigatório de um registro aceito;
- registros aceitos no mesmo dia em que foram criados;
- nenhum devolvido em seis meses;
- todos os registros de um projeto criados na semana da auditoria.

Nenhum prova má-fé. Dois ou três juntos dizem que a regra está produzindo papel. A resposta que não funciona é acrescentar um campo. A que costuma funcionar é **exigir menos registros e ler todos**. A aula [aula:agil] conta o que houve quando listas de conferência em cirurgias passaram de voluntárias a obrigatórias.

## A revisão também tem os seus antipadrões
Zimmermann fez a lista do outro lado da mesa [@zimmermann2023b]. Reconheça os seus:

| antipadrão de quem revisa | como aparece | o que fazer |
|---|---|---|
| passar batido | "ok, aprovado", dois minutos depois | pedir uma pergunta por leitura |
| revisar o português | sete comentários, todos de vírgula | responder primeiro às opções e às perdas |
| puxar para o seu lado | toda sugestão leva à ferramenta do revisor | declarar o interesse |
| jogo de poder | "na minha experiência de vinte anos" | pedir o fato |
| repetir o mesmo comentário | a mesma frase em cada página | escrever uma vez, no alto |

A coluna da direita é da aula. O segundo merece uma nota: comentar vírgulas dá a sensação de ter ajudado e poupa o desconforto de dizer "acho que a escolha está errada". É o antipadrão favorito de quem é gentil.

Há um defeito de revisão que não está na lista: **o revisor sem tempo pago**. Se a meia hora por registro não aparece no planejamento de ninguém, ela sai do almoço, e o comentário será "ok".

## A palavra "antipadrão" como arma
Dar nome a um defeito ajuda a vê-lo e dá poder a quem aponta. Três usos fazem mal.

**Contra a pessoa.** "Isso é um espantalho" pode ser ouvido como "você tentou nos enganar". Quase sempre a pessoa não conhecia opção melhor. Fale do texto e faça a pergunta que conserta. A tabela da seção "Linha a linha" existe para isso.

**Contra quem escreve diferente.** Quem não tem o português como primeira língua, quem tem dificuldade com texto longo e quem vem de outra área produz registros com cara de rascunho. Julgue o que o texto **permite fazer**, e não o quanto soa profissional. Um registro impecável e oco passa em banca; um registro truncado e honesto resolve o incidente.

**Contra a decisão.** É tentador usar um defeito de forma para derrubar uma escolha de que não se gosta. "Falta a data de revisão, então não vale." Vale separar: *o registro precisa de conserto* e *eu discordo da escolha* são duas frases. Diga a que você quer dizer.

## Consertos que pioram
Correções apressadas criam defeitos novos, da família do engano, que são os mais caros de achar.

- **Inventar a alternativa que faltava.** Se ninguém a avaliou, escreva "não avaliada". Uma avaliação fabricada é pior do que o vazio.
- **Pôr um dono por sorteio.** Um nome que não sabe que é dono é um campo preenchido e uma pessoa surpreendida às três da manhã.
- **Copiar a perda do registro vizinho.** "Curva de aprendizado" serve para tudo e não informa nada.
- **Editar o registro aceito em silêncio.** Se já foi aceito, acrescente uma nota com data ou faça outro que o substitua.
- **Pedir a um modelo de linguagem que complete os campos.** Ele completa. Um motivo plausível escrito por quem não estava lá é o defeito mais convincente de todos.

::: limite O que a evidência permite dizer
Não encontramos, nesta busca, um estudo que ligue antipadrões de registro a prejuízo medido em sistemas. O que existe é: contagem de partes ausentes em projetos abertos; experiência organizada de especialistas; e analogias com requisitos, compras públicas, medicina e aviação espacial. As analogias dão mecanismos plausíveis. Elas não dão a frequência nem o custo no seu time. Para isso, conte na sua pasta: a seção "Agora você" mostra como.
:::

# agora
## Vinte minutos para ler um registro alheio
Use a ordem. Ela foi pensada para que o texto não decida por você o que procurar.

1. **Leia só o título e a pergunta. Feche.** Escreva três coisas que espera encontrar: a rival óbvia, o maior custo, quem sai perdendo. Dois minutos.
2. **Leia as opções antes da decisão.** Para cada recusada, diga em voz alta o que ela tinha de bom. Se não consegue, marque.
3. **Leia as consequências procurando pessoas.** Conte quantas pessoas ou áreas diferentes perdem algo. Zero é um aviso.
4. **Procure o número por trás de cada adjetivo.** Sublinhe "rápido", "significativo", "robusto", "simples". Cada um deve um número.
5. **Compare com as suas três linhas.** O que você esperava e não está lá é o seu melhor comentário.
6. **Olhe dono, data e condição por último.** São os mais fáceis, e quem começa por eles costuma parar neles.
7. **Escreva no máximo três comentários**, cada um com a pergunta que conserta. Comece por algo que funcionou.

O passo 1 é o que a maioria pula. Sem ele, você revisa o que a pessoa escreveu. Com ele, revisa o que ela decidiu.

## Como comentar sem fechar a porta
| em vez de | escreva |
|---|---|
| "isso é um espantalho" | "alguém do time defenderia esta opção? Se não, qual é a rival que vocês temeram?" |
| "faltam consequências" | "o que a equipe de suporte vai receber na primeira semana?" |
| "quem é o dono disso?" | "se isto falhar em março, para quem ligo? Pode ser um papel" |
| "critério tendencioso" | "em que critério a escolhida foi pior?" |
| "está muito longo" | "se eu só pudesse ler dez linhas, quais seriam?" |
| "não concordo" | "eu escolheria a B por causa de X. O que vocês viram que eu não vi?" |

A segunda coluna pede uma informação que a pessoa **tem**. A primeira pede que ela se defenda.

## O ADR 4, antes e depois
**Antes.** ADR 4: adotar o banco de dados novo. Dono: Noé. Motivo: é moderno, rápido e muito usado no mercado. Rever em janeiro de 2027.

**A conversa.** Celina, a professora, leu e perguntou o que fariam se o banco novo fosse proibido. Noé respondeu na hora: "ficaríamos no atual e faríamos um índice". Ninguém tinha pensado nisso como opção. Fizeram o teste do índice em uma tarde.

**Depois.**

**ADR 4: mover o histórico de notas para um banco gerenciado**

**Situação.** Nível 3, plataforma: a secretaria e a matrícula mudam junto. Proposto em 12 de agosto de 2026. Dono: equipe de sistemas acadêmicos, hoje Noé. Quem aprova é o colegiado de tecnologia, que faz ali o papel da arquitetura.

**Contexto.** A consulta do histórico completo de uma turma leva 40 segundos no horário de matrícula. São cerca de 300 consultas por dia nas duas semanas de pico. O banco atual fica em uma máquina que só Noé sabe restaurar.

**Opções.** *Manter o banco atual com um índice novo*: nenhuma migração; no teste de 6 de agosto, a consulta caiu para 6 segundos; continua dependendo de uma pessoa. *Banco gerenciado por um fornecedor*: cópias de segurança e atualizações feitas por ele; custa R\$ 1.100 por mês; exige duas semanas de migração. *Arquivo mensal para consulta*: custo quase zero; notas do mês corrente ficam de fora.

**Decisão.** Adotamos o banco gerenciado, porque o risco maior é a dependência de uma pessoa, e o índice não o resolve.

**Consequências.** Quem opera deixa de restaurar cópias à mão. A secretaria fica sem o relatório antigo por três dias em outubro; a chefia foi avisada em 10 de agosto e concordou. A equipe passa a depender do preço do fornecedor. Suportamos R\$ 1.100 por mês.

**Rever se** o custo passar de R\$ 1.800 por mês ou se uma cópia não puder ser restaurada no teste de cada semestre.

Repare no que o conserto revelou. O motivo original era velocidade, e um índice resolvia quase tudo em uma tarde. O motivo **verdadeiro** era outro, e ninguém o tinha escrito: só uma pessoa sabia restaurar o banco. Preencher a alternativa não enfeitou a decisão. Trocou a razão dela. Os números são inventados.

## O ADR 5, com um conserto de três linhas
Nem todo registro devolvido precisa ser refeito. O da fila de provas tinha boa análise. Faltava alguém para responder e um fato para vigiar.

**O que voltou da revisão:** "Gostei da comparação com a correção noturna. Se a fila atrasar em um dia de prova, para quem ligo? E que atraso seria demais?"

**O que foi acrescentado:**

- *Dona:* coordenação de provas, hoje Marta. A equipe de sistemas mantém a fila no ar e responde a ela.
- *Objeção mais forte:* estudantes acham que a prova se perdeu quando a nota não aparece. Por isso a tela mostra "recebida às 10h42, em correção".
- *Rever se* a nota demorar mais de dez minutos para mais de 5% das pessoas em um dia de prova. Marta recebe o número no fim de cada semana de exames.

A segunda linha ninguém tinha pedido. Ela apareceu quando Marta foi escolhida como dona e leu o registro **como dona**. É um efeito que vale procurar. Dar nome a quem responde muda o que essa pessoa enxerga no texto, e por isso é melhor escolher o dono antes de fechar as consequências, e não depois.

Repare também na divisão. A coordenação é dona da **decisão**. A equipe de sistemas é dona da **máquina**. Quando as duas coisas se misturam, a decisão acaba com quem sabe reiniciar o servidor, que é quem menos pode mudá-la.

## Um retrato da sua pasta em uma tarde
Antes de criar uma regra, meça. Você precisa de uma planilha e de outra pessoa.

1. Sorteie vinte registros aceitos. Sorteie de verdade: os que você lembra são os melhores.
2. As duas pessoas respondem, separadas, sim ou não a seis perguntas: há uma rival que alguém defenderia? Há uma perda com alguém que a sente? Há um dono que sabe que é dono? Há uma condição de revisão que se mede? Dá para saber quando foi escrito? Ele já foi devolvido ou contestado alguma vez?
3. Contem em quantas discordaram. Se passar de uma em cada cinco, a pergunta está vaga: reescrevam-na antes de seguir.
4. Escolham **um** defeito, o mais comum entre os registros caros de desfazer. Consertem esse por dois meses.
5. Repitam a medida com outros vinte.

Vinte registros dão uma ideia, e não uma estatística. Se 10 dos 20 falham, a proporção verdadeira pode estar entre cerca de 30% e 70%. É o bastante para escolher por onde começar.

## Exercícios
::: exercicio Básico: qual família?
Diga a família do defeito (falta, oco, engano, lugar errado) e quem o acharia. (a) "Escolhemos o balanceador porque ele balanceia a carga." (b) Um registro aceito em março descreve um teste feito em maio. (c) O registro tem doze páginas, com o esquema de todas as tabelas. (d) A situação diz "aceito", e não há nome nenhum. (e) "Critério 1: ter integração pronta com a nossa ferramenta", que só o fornecedor escolhido vende.
:::
::: solucao
(a) Oco: é uma tautologia, quase o exemplo que Zimmermann usa. Um leitor atento acha. (b) Engano: o texto foi alterado ou escrito depois, sem dizer. O histórico do arquivo mostra. (c) Lugar errado: o esquema muda sem a decisão mudar. (d) Falta: uma máquina acha. (e) Engano: critério tirado da opção preferida. Só quem conhece o mercado percebe, a não ser que alguém pergunte em que critério a escolhida perdeu.
:::

::: exercicio Básico: a perda falsa
Quais destas são perdas de verdade? (a) "A equipe terá de se dedicar." (b) "As pessoas que usam leitor de tela perdem o atalho atual até novembro." (c) "O custo inicial é compensado em seis meses." (d) "Quem está de plantão passa a receber alertas também no domingo."
:::
::: solucao
(b) e (d): há alguém que sente, e quando. (a) serve para qualquer projeto e não diz nada sobre este. (c) é um ganho com aparência de custo; a perda seria "R\$ 40 mil saem do orçamento do primeiro semestre, que é o de reformas".

A (b) pede mais do que registro. Uma perda que recai sobre pessoas com deficiência pode ser barreira de acesso, com regra própria. O certo é evitá-la ou oferecer um caminho equivalente no mesmo dia, e não listá-la e seguir.
:::

::: exercicio Intermediário: quanto falta?
Duas pessoas revisaram uma pasta. Joana achou 15 defeitos, Caio achou 12, e 9 eram os mesmos. (a) Estime o total pela fórmula simples. (b) Quantos ninguém viu? (c) Os 9 em comum são todos "falta dono" ou "falta data". O que isso faz com a sua resposta? (d) O que você faria com mais uma hora de revisão?
:::
::: solucao
(a) 15 × 12 ÷ 9 = 20. (b) Viram 15 + 12 − 9 = 18. Restariam 2. (c) A concordância está nos defeitos fáceis. Tire-os e refaça a conta com os difíceis: Joana 6, Caio 3, nenhum em comum. A fórmula simples não funciona com zero. A versão corrigida dá (7 × 4) ÷ 1 − 1 = 27 defeitos difíceis, dos quais viram 9. Com números tão pequenos, 27 não é uma medida. É um aviso de que a resposta "restam 2" não se sustenta.

(d) Não peça à mesma dupla que releia. Chame alguém com outra experiência, de operação ou de atendimento, e dê a essa pessoa só a pergunta das opções e a das perdas. A nota completa vai para quem separou os defeitos por facilidade antes de confiar na conta.
:::

::: exercicio Intermediário: apertar ou facilitar?
Em um time, escrever com cuidado custa 45 minutos a mais. Ler de verdade custa 40 minutos. Um registro devolvido custa 3 horas a quem escreveu. Um registro oco aceito custa, em média, 5 horas ao time. (a) Pelo modelo da seção "Veja acontecer", que parte dos registros sai oca e com que frequência se lê? (b) A chefia propõe expor os devolvidos em uma reunião, o que dobraria o custo da devolução. O que o modelo prevê? (c) Que mudança levaria os ocos a menos de 5%? (d) Dê um motivo para não confiar no modelo.
:::
::: solucao
(a) $q = k/L = 40/300 = 13\%$ de registros ocos; $p = c/d = 45/180 = 25\%$ de leituras de verdade. (b) A leitura cai para 45/360 = 12,5%, e os ocos continuam em 13%. (c) Precisa de $k/300 < 5\%$, isto é, ler em menos de 15 minutos. Uma página com a pergunta no alto e as perdas em destaque chega perto. Também serviria escolher um leitor para quem o estrago seja maior, quem vai operar.

(d) Vários servem. O experimento de Rauhut achou que a punição maior também reduz infrações, o que o modelo nega. Expor alguém em reunião tem um custo que a conta não vê: as pessoas passam a esconder a dúvida, e o defeito troca de família, de oco para enganoso. E o modelo supõe que quem escreve sabe que o texto está oco. Muitas vezes não sabe.
:::

::: exercicio Avançado: a regra que fabrica espantalhos
Uma empresa passou a exigir "no mínimo três alternativas" em todo ADR. Em seis meses, a média subiu de 0,8 para 3,1 alternativas. O número de decisões revertidas não mudou. A diretoria comemora a primeira medida, e um time pede para acabar com a regra pela segunda. Escreva a análise em meia página.
:::
::: solucao
**A primeira medida quase não informa.** A regra cobra o número, e o número subiu. É o que aconteceria se todos escrevessem espantalhos. Falta saber quantas têm um ganho escrito e um defensor.

**A segunda também informa pouco.** Seis meses é cedo para que uma decisão ruim seja revertida. Reverter pode aumentar por um bom motivo: mais atenção. E se o número de decisões for pequeno, a diferença some no acaso.

**O que olhar.** Uma amostra de trinta registros, quinze de antes e quinze de depois, lidos sem saber a data. Conte alternativas com ganho e defensor. Pergunte a quem escreveu se alguma opção mudou a escolha, ou foi acrescentada no fim.

**O que propor.** Trocar "três alternativas" por "a situação atual e a rival que vocês temeram". Aceitar "não avaliada" como resposta. Exigir só nas decisões caras de desfazer. Manter por mais seis meses, com a amostra repetida.

Duas posições são defensáveis: ajustar a regra ou suspendê-la enquanto se mede. Não é defensável concluir, com esses dados, que ela funciona ou que fracassou. Vale metade da nota perceber que as **duas** partes estão usando medidas ruins.
:::

::: exercicio Qualificação: a pasta da auditoria
**O caso, fictício.** Uma instituição de pagamentos terá uma auditoria em cinco semanas. A pasta tem 64 registros. Você recebeu:

1. O verificador automático aprova 61.
2. O histórico mostra que 38 foram criados nos últimos dez dias, com datas de decisão entre 2023 e 2025.
3. Em 29 dos 38, a frase de consequência é idêntica: "aumento da complexidade operacional".
4. Uma gerente diz: "pedimos a um assistente de escrita que completasse o que faltava. As decisões são reais".
5. Uma engenheira conta que, em dois deles, o motivo escrito "não foi esse, mas agora já está assim".
6. O auditor externo pediu "evidência do processo de decisão".

A diretora de tecnologia pergunta: "estamos prontos?". Escreva a resposta, com o plano de cinco semanas. Diga o que você **não** faria.
:::
::: solucao
**A resposta honesta é não**, e o problema mudou de natureza. Registros incompletos são uma fraqueza comum, que se declara. Registros com data de decisão antiga, criados agora, com motivos escritos por uma ferramenta e ao menos dois sabidamente falsos, podem ser lidos como tentativa de enganar o auditor. O verificador aprovou 61 porque confere campos.

**Primeiro dia.** Parar a produção. Preservar o histórico como está: apagar ou reescrever agora destruiria a prova do que ocorreu. Falar com as áreas jurídica e de conformidade antes de falar com o auditor. Não é uma decisão da engenharia.

**Semanas 1 e 2.** Separar os 64 em três grupos: feitos na época; feitos depois, com fonte; feitos depois, sem fonte. Nos 38, pôr no alto a data real de escrita e a origem do texto. Nos dois que a engenheira apontou, escrever o motivo verdadeiro em um registro novo, assinado por quem sabe, e marcar o antigo como incorreto.

**Semanas 3 e 4.** Escolher as dez decisões mais caras de desfazer ou mais ligadas a obrigações do regulador. Para essas, reunir evidência da época: mensagens, atas, testes. Onde não houver, escrever "não encontramos".

**Semana 5.** Apresentar ao auditor o quadro completo: o que há, o que falta, o que foi escrito depois, e o que muda daqui para a frente. Uma lacuna declarada com plano é mais defensável do que uma pasta perfeita que não resiste ao histórico.

**O que não fazer.** Mudar as datas. Trocar a frase repetida por 29 variações, o que apagaria o sinal e manteria o defeito. Culpar a gerente: a pressão da auditoria sem processo anterior produziu o que se esperaria. Pedir à engenheira que "não comente isso".

**Correção, de 0 a 10.** Dois pontos por reconhecer que o risco passou de incompleto para enganoso. Dois por preservar o histórico. Um por envolver jurídico e conformidade antes de agir. Dois por distinguir data da decisão e data da escrita. Um por priorizar em vez de consertar 64. Um por proteger quem falou. Um por uma mudança de processo que valha depois da auditoria. Quem propõe só melhorar os textos fica em três. Regras de guarda de documentos e de comunicação com o auditor dependem do regulador e do contrato: consulte a pessoa habilitada.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Escrever a expectativa antes de ler faz a pessoa achar mais omissões?

**Método.** Prepare quatro registros com oito defeitos plantados em cada um: quatro ausências e quatro erros visíveis. Sorteie 60 profissionais em dois grupos. Um grupo lê e comenta. O outro escreve, antes, três coisas que espera encontrar. Ambos têm o mesmo tempo total. Duas pessoas que não conhecem os grupos contam os acertos.

**Medida.** Ausências achadas por pessoa. Os erros visíveis servem de comparação: se o segundo grupo melhorar nos dois, o efeito é de atenção geral, e não da expectativa.

**Ameaças.** Defeito plantado é mais limpo do que o real. Quem planta conhece o truque e pode facilitar. Registros curtos podem não exigir a técnica. Publique o plano e os textos antes da coleta.

**O que mudaria a prática.** Sem diferença, o passo 1 do roteiro desta aula perde o apoio e deveria sair, porque custa dois minutos por leitura.

# lembrar
## Exigir campos ou confiar nas pessoas?
::: debate Modelo obrigatório, com conferência
**Mais estrutura.** Nicolás Miccio e colegas encontraram partes ausentes em massa e sugerem revisão sistemática, por exemplo quando a mudança de código é aprovada, e ferramentas que apontem seções em falta [@miccio2026, p. 14]. Zimmermann recomenda escolher um modelo e ficar com ele, porque a inconsistência atrasa a leitura [@zimmermann2026].

**Menos estrutura.** Michael Nygard pede uma ou duas páginas, como uma conversa com quem virá depois, em frases completas [@nygard2011]. Os campos ajudam a lembrar, e nenhum deles escreve a conversa.

**Em que condição cada lado tem razão.** O modelo ajuda quem escreve pouco e quem lê muito. A partir de certo ponto, cada campo a mais compra um texto oco. A família do defeito decide: contra a **falta**, a estrutura funciona; contra o **oco** e o **engano**, ela atrapalha, porque oferece mais lugares para preencher. Se a sua pasta tem buracos, exija campos. Se tem parágrafos vazios, corte campos e leia mais.
:::

## Uma máquina deve revisar?
::: debate Modelo de linguagem como leitor
**Sim, como primeira leitura.** Dos seis modelos que avaliaram o mesmo registro, quatro apontaram os dois defeitos principais [@zimmermannseiger2026]. Para um time sem ninguém de fora, já é um segundo par de olhos.

**Não, como selo.** Um dos seis deu a melhor nota e afirmou que havia o que não havia. Quem recebe um parecer desses, bem formatado, tende a parar de procurar.

**Em que condição cada lado tem razão.** A pergunta decide. "Há alternativas com prós e contras?" convida a máquina a concordar. "Copie a frase que apresenta cada alternativa recusada" obriga a mostrar a prova, e a ausência aparece como uma resposta vazia. Peça **citação**, e não opinião. Depois confira se a frase citada existe. E deixe o julgamento da família do engano para quem conhece o caso. Esta recomendação é da aula. Os pareceres publicados não testaram essa forma de perguntar.
:::

## Quando quem lê é uma máquina que obedece
Até aqui, o leitor podia desconfiar. Isso está mudando. Pham The Phong e Phan Duy Hung propuseram, em 2026, tirar os ADRs do papel de documentação e usá-los para **controlar** um agente que escreve código. O registro aceito vira uma lista de obrigações e proibições, e o que foi recusado vira um alerta: se o agente trouxer de volta uma opção rejeitada, um verificador aponta [@phong2026, p. 302 e 304].

O teste publicado é um piloto pequeno, com cinco tarefas de um só projeto. Um revisor automático recebeu os registros em texto corrido ou em forma estruturada, e devia achar violações. A forma estruturada foi um pouco melhor na média, 0,746 contra 0,675 em uma escala até 1, com variação grande entre tarefas e entre repetições [@phong2026, p. 301]. Os próprios autores avisam que não mediram se o resultado final melhora.

O que interessa aqui é o que acontece com cada família de defeito quando o leitor obedece:

- **Falta.** Sem alternativas recusadas, não há o que alertar. O agente pode propor de novo, com toda a naturalidade, o que o time descartou.
- **Oco.** "Priorizar a simplicidade" vira uma obrigação que ninguém sabe conferir, nem a máquina.
- **Engano.** Um motivo falso é seguido com a mesma disciplina de um verdadeiro. Uma pessoa estranharia.
- **Vencido.** Sem condição de revisão, uma proibição de 2023 continua proibindo.

Esta lista é inferência da aula, e o piloto não a testou. Ela muda o valor do conserto. Um registro ruim, lido por gente, atrasa. Transformado em regra automática, **manda**. Antes de ligar uma pasta a um agente, faça o retrato da seção "Agora você" nos registros que ele vai receber.

## Vale consertar registros antigos?
Quase nunca todos. Um registro defeituoso de uma decisão já substituída é arquivo morto. O critério é o uso: conserte quando alguém **tropeçar**. A pessoa que chegou à pasta com uma pergunta e saiu sem resposta é a melhor revisora que você terá, e naquele momento ela sabe exatamente o que faltou. Peça que ela acrescente uma nota datada com o que descobriu.

Isso inverte o mutirão. Em vez de reservar uma semana para arrumar oitenta registros que ninguém lê, arrume os oito que alguém leu.

Existe uma exceção: registros que orientam decisões de alto risco ou que alguém vai auditar. Esses merecem revisão planejada, antes do tropeço.

## Guardar bem também não cura
Um texto bom que ninguém acha tem o mesmo efeito de um texto ruim. Em uma pesquisa-ação em uma empresa brasileira de software, Wesley de Souza encontrou decisões espalhadas por vários canais e as reuniu em um portal que a empresa já tinha. Quem respondeu ao questionário relatou ganho de tempo e melhor troca entre times [@souza2025, p. 9]. É percepção de quem participou, com o pesquisador trabalhando na própria empresa, e sem medida de qualidade dos registros. A aula [aula:repositorio] cuida do lugar.

A ordem importa. Centralizar uma pasta oca distribui o vazio com mais eficiência. Conserte alguns registros que as pessoas procuram, e depois melhore a busca.

## O que ainda está em aberto
::: aberto Que defeito custa mais caro?
**Pergunta.** Entre falta, oco, engano e lugar errado, qual atrasa mais quem precisa do registro?

**Como investigar.** Dar a desenvolvedoras e desenvolvedores uma tarefa de mudança e quatro versões do mesmo registro, cada uma com um defeito. Medir tempo, erros e confiança. A hipótese da aula é que o engano custa mais, porque a pessoa age com segurança na direção errada, enquanto a falta a faz perguntar. **Ameaça.** Em laboratório ninguém pode ligar para o antigo dono. **Mudaria a conclusão** ver a falta custar tanto quanto o engano: nesse caso, a conferência automática valeria bem mais do que esta aula supõe.
:::

::: aberto Pessoas concordam sobre o que é um registro ruim?
**Pergunta.** Dois revisores experientes apontam os mesmos defeitos? Nos requisitos, o estudo de Femmer mostra uma parte do problema: em um dos casos, os profissionais consideraram relevantes 65% dos avisos discutidos com eles [@femmer2017, p. 30].

**Como investigar.** Reunir cem registros públicos e três revisores por registro, com critérios escritos. Relatar a concordância por família de defeito. **Ameaça.** Registros públicos vêm de projetos abertos, e o que é óbvio para a comunidade parece omissão para quem está de fora. **Mudaria a conclusão** encontrar concordância baixa até na família da falta: aí o próprio conceito de defeito dependeria demais de quem lê para sustentar uma regra.
:::

::: aberto A revisão melhora a decisão ou só o texto?
**Pergunta.** Quando um registro volta para conserto, com que frequência a **escolha** muda? No caso desta aula, mudou o motivo, e não a escolha.

**Como investigar.** Guardar a versão enviada e a aceita por um ano, em vários times, e classificar cada mudança: de forma, de motivo, de escolha. **Ameaça.** Times que guardam versões já são mais cuidadosos. **Mudaria a conclusão** encontrar quase só mudanças de forma. A meia hora por registro seria difícil de defender, e o esforço deveria ir para antes da escrita, na conversa sobre as opções.
:::

## O que levar daqui
Um antipadrão passa porque parece bom. Por isso, a pergunta útil diante de um registro não é "está completo?", e sim **"o que eu esperava encontrar aqui e não encontrei?"**.

Três hábitos cobrem a maior parte dos casos. Escreva a sua expectativa **antes** de ler. Procure **a pessoa que perde**, porque é ela que o texto costuma esquecer. E, ao comentar, faça a pergunta que conserta, em vez de dar nome ao defeito.

E quando o defeito estiver no seu próprio registro, a saída mais curta costuma ser a verdade em uma linha. "Não avaliamos." "Escrito três meses depois." "Ninguém é dono ainda." São frases desconfortáveis. **Cada uma delas transforma um engano em uma lacuna, e uma lacuna alguém pode preencher.**
