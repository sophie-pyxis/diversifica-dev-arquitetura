# ideia
## Uma ameaça é uma frase sobre o que pode acontecer, e não um defeito encontrado
Na folha do posto Boa Vista, "pedido alterado" não acusa ninguém e não aponta uma linha de código. A frase descreve algo que **pode** acontecer com aquele desenho. O defeito, se existir, vem depois, e pode ser consertado sem que a ameaça deixe de existir.

O texto que apresentou o STRIDE, em abril de 1999, já fazia a separação. Loren Kohnfelder e Praerit Garg definem três palavras. **Ameaça** é uma ocorrência possível, maliciosa ou não, que faz mal a algo do sistema. **Vulnerabilidade** é a característica infeliz que permite que ela aconteça. **Ataque** é a ação de alguém que se aproveita da vulnerabilidade [@kohnfelder1999]. Uma equipe que confunde as três discute senha quando deveria discutir o desenho.

Repare em "maliciosa ou não". Autores posteriores estreitaram o termo. No estudo que mediu o método, Riccardo Scandariato, Kim Wuyts e Wouter Joosen descrevem ameaças como ações que um **agente malicioso** poderia fazer [@scandariato2013, p. 2 do manuscrito]. A escolha muda a folha. Pela definição de 1999, a farmacêutica que troca duas receitas por engano entra na lista. Pela outra, ela fica fora e precisa de outra reunião. A lei brasileira de dados pessoais fica mais perto da primeira: fala de situações "acidentais ou ilícitas" [@lgpd2018, art. 46]. Esta aula usa a definição ampla.

::: definicao Modelo de ameaças
Um modelo de ameaças reúne quatro coisas, para uma versão datada de um desenho: o **desenho** com as zonas e as setas; a lista de **ameaças**, cada uma presa a uma parte do desenho; as **suposições** que fizeram a equipe incluir ou descartar cada ameaça; e a **resposta** dada a cada uma, com pessoa responsável e forma de conferir.
:::

A definição é da aula. Ela segue as quatro perguntas do Manifesto de Modelagem de Ameaças, escrito por um grupo de praticantes: em que estamos trabalhando, o que pode dar errado, o que vamos fazer a respeito, e fizemos um trabalho bom o bastante [@manifesto2020]. A terceira parte, as suposições, quase nunca aparece nas folhas. Adiante você verá por que ela decide a validade do resto.

## A mesma expressão serve para coisas diferentes
Adam Shostack, que cuidou do método na Microsoft, abre o relato de uma década de uso avisando que a expressão tem muitos sentidos. "Ameaça" ora quer dizer quem ataca, ora o que pode dar errado. "Modelo de ameaças" ora é a lista de exigências ("contra o que nos protegemos?"), ora é a análise de um desenho. E o ponto de partida pode ser o que se quer proteger, quem atacaria ou o próprio software [@shostack2008, p. 1-2].

| Começa por | Pergunta de abertura | Onde ajuda | O que tende a esquecer |
|---|---|---|---|
| Software | Que setas e peças existem? | equipe que constrói | por que alguém se importaria |
| Bem a proteger | O que seria grave perder? | pouco tempo, dado sensível | caminhos indiretos até o bem |
| Quem atacaria | Quem ganharia com isso? | fraude, crime organizado | acidente e quem não estava na lista |
| Dado | Por onde este dado passa? | dado pessoal, exportação | parar o serviço sem tocar no dado |

A última linha é a proposta de um rascunho do NIST, de 2016, que centra o modelo em um tipo de dado e lembra o motivo de fundo: a verba e o tempo para segurança são sempre limitados, e é preciso decidir onde eles rendem mais [@nist800154, p. 1]. As duas colunas da direita são leitura desta aula.

O STRIDE pertence à primeira linha. Ele percorre o software. Isso explica a força e a cegueira dele: não deixa seta sem pergunta, e não pergunta quem se machuca.

## De onde vieram as seis letras
A história é contada de dois jeitos, e vale registrar os dois. Shostack escreve, em 2008, que o método foi documentado em 1999 em um texto interno chamado "Threats to our software", e dá três nomes de autores [@shostack2008, p. 3]. O documento que circula hoje, guardado no site do próprio Shostack, chama-se "The threats to our products", tem data de 1º de abril de 1999 e traz outros dois nomes, um deles em comum com a primeira lista [@kohnfelder1999]. Podem ser dois textos ou uma lembrança imprecisa. Não achamos como decidir.

O que mudou depois importa mais. As seis letras nasceram como **categorias para lembrar**. A tabela que diz quais letras perguntar a cada tipo de peça veio mais tarde, de uma análise de falhas conhecidas da empresa que nunca foi publicada. Shostack é explícito: não afirma que ela valha para todo mundo, porque foi ajustada aos problemas para os quais a Microsoft publicava correções [@shostack2008, p. 4-5]. Quem aplica a tabela a um posto de saúde usa um filtro calibrado para sistemas operacionais e programas de escritório dos anos 2000.

Isso não a torna inútil. Torna a pergunta "o que falta nesta lista para nós?" parte do método.

## Perguntar por desvio é uma ideia da engenharia
O STRIDE tem um parente mais velho. Em fábricas químicas, o estudo de perigos e operabilidade, conhecido pela sigla HAZOP, percorre a instalação perguntando pelo efeito de **qualquer desvio** em relação às condições do projeto. Uma revisão de 2010 o descreve como usado no mundo inteiro, para achar tanto perigos quanto problemas de operação [@dunjo2010].

A semelhança é de forma, e a comparação é desta aula: um desenho, uma lista fixa de perguntas, uma reunião com quem projeta e quem opera. A diferença também instrui. O desvio químico não tem intenção. Uma válvula não escolhe falhar no pior dia. As seis letras servem para os dois casos, e a conta de probabilidade só serve bem para o primeiro, como a parte "Linha a linha" mostra.

Vale pegar emprestado um hábito daquele mundo: perguntar pela operação, e não só pelo perigo. "O que acontece com o balcão quando o controle estiver ligado?" é uma pergunta de operabilidade.

## Cada letra é uma promessa quebrada
As letras parecem nomes de ataque. É mais útil lê-las como o avesso de seis promessas que o sistema faz.

| Letra | Promessa que se perde | Família de controle |
|---|---|---|
| S, fingir | quem fala é quem diz ser | autenticação |
| T, alterar | o que chegou é o que saiu | verificação de integridade |
| R, negar | dá para mostrar depois quem fez | registro protegido |
| I, expor | só lê quem deve | permissão de leitura, cifra, dado a menos |
| D, parar | funciona quando precisam | limite, reserva, cópia |
| E, ganhar poder | cada um faz só o que lhe cabe | autorização conferida a cada pedido |

T, I e D são as três propriedades clássicas da segurança vistas pelo avesso, e têm aula própria em [aula:cia]. S, R e E tratam de outra coisa: **quem** age e **que prova** fica. Por isso a letra R parecia sem graça para a informática do posto e era a mais concreta para Dalva.

```svg alt="Seis letras em duas colunas: S, R e E tratam de quem age e da prova; T, I e D tratam do dado e do serviço; uma seta sai de E para a coluna da direita" legenda="À esquerda, promessas sobre pessoas e provas. À direita, promessas sobre o dado e o serviço. A linha tracejada lembra que ganhar poder costuma ser meio, e não fim."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="105" y="26" font-size="15" text-anchor="middle" fill="#facc15">quem age, e que prova</text><text x="305" y="26" font-size="15" text-anchor="middle" fill="#6aaeff">o dado e o serviço</text><rect x="14" y="44" width="182" height="46" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="36" y="75" font-size="22" text-anchor="middle" fill="#facc15" font-weight="700">S</text><text x="54" y="73" font-size="15" text-anchor="start" fill="#e6edf3">ser quem diz</text><rect x="14" y="102" width="182" height="46" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="36" y="133" font-size="22" text-anchor="middle" fill="#facc15" font-weight="700">R</text><text x="54" y="131" font-size="15" text-anchor="start" fill="#e6edf3">poder mostrar</text><rect x="14" y="160" width="182" height="46" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="36" y="191" font-size="22" text-anchor="middle" fill="#facc15" font-weight="700">E</text><text x="54" y="189" font-size="15" text-anchor="start" fill="#e6edf3">só o que cabe</text><rect x="214" y="44" width="172" height="46" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2"/><text x="236" y="75" font-size="22" text-anchor="middle" fill="#6aaeff" font-weight="700">T</text><text x="254" y="73" font-size="15" text-anchor="start" fill="#e6edf3">não mudar</text><rect x="214" y="102" width="172" height="46" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2"/><text x="236" y="133" font-size="22" text-anchor="middle" fill="#6aaeff" font-weight="700">I</text><text x="254" y="131" font-size="15" text-anchor="start" fill="#e6edf3">só quem deve lê</text><rect x="214" y="160" width="172" height="46" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2"/><text x="236" y="191" font-size="22" text-anchor="middle" fill="#6aaeff" font-weight="700">D</text><text x="254" y="189" font-size="15" text-anchor="start" fill="#e6edf3">funcionar</text><path d="M105 214V228H300" stroke="#c084fc" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/><path d="M300 216l-6 10h12z" fill="#c084fc"/><path d="M300 228V222" stroke="#c084fc" stroke-width="2.5"/><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="3s" repeatCount="indefinite" path="M105 214V228H300V218"/></circle><text x="200" y="252" font-size="15" text-anchor="middle" fill="#c084fc">E costuma ser o caminho para as da direita</text></svg>
```

As letras não são independentes. O texto de 1999 já dizia que ganhar poder pode permitir alterar dados, e que fingir ser outro pode esconder o autor de uma ação [@kohnfelder1999]. A tese de Fabricio Braz, na Universidade de Brasília, tira disso uma consequência. Ele adaptou o STRIDE para a fase de requisitos, quando ainda não há desenho, e tirou o E da lista por dois motivos: a informação necessária não existe tão cedo, e ganhar poder é um **meio** de chegar a outros ataques, não um tipo de dano em si [@braz2009, p. 71]. Quem conta ameaças por letra, portanto, pode contar a mesma história duas vezes.

## O que o STRIDE não vê, por construção
Três perguntas ficam fora das seis letras, e as três importam no posto.

**A fraude dentro da regra.** Uma pessoa com o cartão de outra retira um remédio que não é seu. O acesso foi autorizado. Nenhuma promessa técnica se quebrou.

**O dano à privacidade sem invasão.** A empresa que envia os avisos aprende quem retira remédio toda semana. Ela tem permissão para receber os dados. O método LINDDUN foi criado para esse tipo de pergunta. As sete categorias dele são ligar dados de uma pessoa, identificar, não poder negar, detectar, expor, manter a pessoa sem saber nem intervir, e descumprir regra [@liao2026, p. 3]. Veja a terceira: para a privacidade, **não poder negar** é a ameaça. Para o STRIDE, a ameaça é poder negar. O registro que protege Dalva é o mesmo que permite reconstruir a vida de alguém. As duas listas se contradizem ali de propósito, e a equipe precisa escolher quanto registrar.

**O perigo para uma pessoa conhecida.** O aviso na tela pode ser lido por quem divide a casa, ou controla o celular, de quem pediu. Quem lê não é um invasor. É alguém com a senha.

Nenhuma dessas perguntas é defeito do STRIDE. Defeito é apresentar a folha das seis letras como se fosse a lista do que pode dar errado.

## Uma teoria rival começa pela perda
O STRIDE sobe das peças para o dano. Há quem defenda o caminho contrário. O método STPA-Sec, vindo da teoria de sistemas, pergunta primeiro que perdas são inaceitáveis e depois **que ordens** podem levar o sistema até lá: uma ordem dada na hora errada, uma ordem que faltou, uma que durou demais. O foco sai do intruso e vai para o controle.

Rishikesh Sahay e colegas aplicaram os dois, e um terceiro, ao mesmo navio conectado. O STPA-Sec foi bom em achar perigos na estrutura de comando. Deixou de fora, porém, ameaças conhecidas dentro de cada componente, e seus fatores de causa olhavam integridade e disponibilidade, sem confidencialidade [@sahay2022, p. 21, 24]. O STRIDE deu estrutura para listar ameaças, e ganharia com o mapa de comandos do outro. É um caso só, avaliado por quem aplicou.

Para o posto, a pergunta rival seria: "que ordem errada deixa uma pessoa sem remédio?". Ela acha a baixa que reserva para a pessoa errada, sem invasor nenhum. Uma equipe com tempo faz as duas. Uma equipe sem tempo faz o passo 2 do roteiro desta aula, que é a versão de cinco minutos da ideia.

## Vizinhos com que se confunde
- **Teste de invasão.** Procura falhas em um sistema que já existe. A modelagem trabalha no desenho. Organizações holandesas usam uma para alimentar o outro [@verreydt2024, p. 475-476].
- **Gestão de riscos.** Pesa a ameaça contra as outras preocupações da organização. A lista com dono e prazo está em [aula:registrorisco]; quem pode aceitar, em [aula:alcada].
- **Premortem.** Imagina que o projeto fracassou e pergunta por quê. É mais aberto e menos sistemático. Veja [aula:premortem].
- **Menor privilégio e defesa em camadas.** São respostas, e não perguntas. Estão em [aula:menorpriv] e [aula:umpedido].

O que fica aqui: **como percorrer um fluxo com as seis letras, quanto se pode confiar no resultado, e o que fazer com cada linha que sair.**

# imagine
## A casa acerta na ronda e engana na porta
**Onde acerta.** A ronda funciona porque a lista é a mesma em toda porta. Ela tira a decisão da memória de quem está com pressa. E ela revela a janela que ninguém citou, que é o ganho real do método.

**Onde engana.** A casa tem um número pequeno de aberturas, e você conhece todas. Um sistema tem setas que ninguém desenhou: a planilha que o fornecedor baixa às sextas, a conta de teste que ficou ligada. A lista só pergunta sobre o que está no desenho. A primeira pergunta da reunião, portanto, vem antes das seis letras: **este desenho mostra o que roda hoje?**

**O que esconde.** Na casa, quem faz a ronda é quem dorme lá. No posto, quem faz a lista não é quem sofre se ela falhar. A pessoa que retira o remédio não estava na sala. A analogia também sugere que trancar tudo é o certo. Uma casa trancada por fora protege da rua e prende quem está dentro. Todo controle cobra algo de alguém, e a segunda metade desta aula trata dessa conta.

# preveja
## "Com a lista na mão, a gente acha quase tudo"
Você contou duas letras vazias em uma seta, e a folha pareceu completa. Antes de continuar, faça um palpite: uma equipe treinada, com o método, a documentação e dez dias de prazo, acha que parte das ameaças que existem?

Scandariato, Wuyts e Joosen mediram. Em dois anos seguidos de um curso de mestrado na Bélgica, 41 estudantes em 10 equipes aplicaram o STRIDE a um sistema de publicação de jornais. Dois especialistas prepararam antes a lista do que era aplicável e conferiram cada resposta [@scandariato2013, p. 9, 14 do manuscrito]. O resultado tem dois lados:

- Das ameaças que as equipes escreveram, **81%** estavam certas [@scandariato2013, p. 20 do manuscrito].
- Das ameaças que existiam, elas acharam **36%** [@scandariato2013, p. 21 do manuscrito].

Quem lê a folha pronta vê o primeiro número. O segundo é invisível, porque uma ameaça esquecida não deixa linha em branco. Os autores notam que os participantes acharam o método pouco difícil e não perceberam o quanto deixavam passar. Eles pedem que o treinamento insista nesse ponto, para evitar excesso de confiança [@scandariato2013, p. 20 do manuscrito].

::: limite O que esse estudo não autoriza
Eram estudantes, em equipes, com um sistema só. O sistema não tinha controle nenhum, por regra do exercício. A lista completa era a do catálogo do método, e não "tudo o que existe no mundo". E a média esconde muito: refazendo a conta com a tabela publicada, a equipe do meio achou cerca de 26%, uma achou 13% e outra, 96%. Na aula, o número serve para derrubar a certeza, e não para prever o seu caso.
:::

## "Então a segunda medição deve ter confirmado"
Em parte. Katja Tuma e Riccardo Scandariato repetiram a pergunta com 110 estudantes e uma versão mais nova do método. O texto está na tese de Tuma, na Universidade de Gotemburgo. As equipes que percorreram **peça por peça** acharam, em média, 62% das ameaças. As que percorreram **interação por interação** acharam 49%, e essa diferença dificilmente é acaso [@tuma2021, p. 70]. A própria autora avisa que os números não se comparam direto com os 36%, porque as versões do método e as formas de contar são diferentes [@tuma2021, p. 74].

Depois, Winnie Mbaka e Tuma repetiram o experimento com 45 estudantes. Mediram a proporção de respostas certas e a quantidade por hora, sem medir o que ficou esquecido. As respostas certas caíram para 40% e 43% do total escrito [@mbaka2022, p. 6].

| Estudo | Pessoas | Certas, entre as escritas | Achadas, entre as que existiam |
|---|---|---|---|
| Scandariato e outros | 41 estudantes | 81% | 36% |
| Tuma e Scandariato, por peça | 110 no total | 62% | 62% |
| Tuma e Scandariato, por interação | 110 no total | 58% | 49% |
| Mbaka e Tuma, por peça | 45 no total | 40% | não mediu |
| Mbaka e Tuma, por interação | 45 no total | 43% | não mediu |

Leia a coluna das certas de cima para baixo: 81, 62, 40. A qualidade da folha variou mais entre estudos do que entre variantes do método. Mbaka e Tuma atribuem parte da queda a equipes menores, de duas pessoas, e a grupos que encheram a folha de linhas sem descrição [@mbaka2022, p. 6-7]. A escolha entre "por peça" e "por interação", que rende discussões longas, parece pesar menos do que quem está na mesa e se cada linha é uma frase completa. A última conclusão é da aula.

```svg alt="Barras por estudo: Scandariato 81 e 36 por cento; Tuma por peça 62 e 62; Tuma por interação 58 e 49; Mbaka por peça 40, sem medida das achadas" legenda="Barra azul: o que você vê na folha pronta. Barra amarela: o que só aparece quando alguém tem a lista completa. A barra vazia é uma pergunta que o estudo não fez."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#6aaeff">certas, entre as escritas</text><text x="14" y="48" font-size="15" text-anchor="start" fill="#facc15">achadas, entre as que existiam</text><text x="134" y="92" font-size="15" text-anchor="end" fill="#e6edf3">Scandariato</text><rect x="144" y="66" width="162" height="17" rx="3" fill="#6aaeff"/><text x="312" y="80" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">81%</text><rect x="144" y="87" width="72" height="17" rx="3" fill="#facc15"/><text x="222" y="101" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">36%</text><text x="134" y="146" font-size="15" text-anchor="end" fill="#e6edf3">Tuma, peça</text><rect x="144" y="120" width="124" height="17" rx="3" fill="#6aaeff"/><text x="274" y="134" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">62%</text><rect x="144" y="141" width="124" height="17" rx="3" fill="#facc15"/><text x="274" y="155" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">62%</text><text x="134" y="200" font-size="15" text-anchor="end" fill="#e6edf3">Tuma, interação</text><rect x="144" y="174" width="116" height="17" rx="3" fill="#6aaeff"/><text x="266" y="188" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">58%</text><rect x="144" y="195" width="98" height="17" rx="3" fill="#facc15"/><text x="248" y="209" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">49%</text><text x="134" y="254" font-size="15" text-anchor="end" fill="#e6edf3">Mbaka, peça</text><rect x="144" y="228" width="80" height="17" rx="3" fill="#6aaeff"/><text x="230" y="242" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">40%</text><rect x="144" y="249" width="80" height="17" rx="3" fill="none" stroke="#facc15" stroke-width="1.5" stroke-dasharray="6 5"/><text x="232" y="263" font-size="15" text-anchor="start" fill="#facc15">não mediu</text></svg>
```

## "Especialista não erra isso"
Há menos dado, e ele é animador com reserva. No estudo industrial de Tuma e colegas com a Volvo, duas equipes de especialistas analisaram o mesmo caso. Nenhuma escreveu ameaça errada. Mas 15 das 27 linhas da equipe que usou o STRIDE comum foram marcadas como **sem informação suficiente**: a frase dizia que o telefone podia ser invadido, sem dizer como nem para quê [@tuma2019, p. 5-6]. São duas equipes e sete pessoas.

Ninguém mediu ali o que as duas deixaram de fora juntas. O que se sabe é que cada uma perdeu coisas que a outra viu: só seis ameaças apareceram nas duas folhas [@tuma2019, p. 8].

## "O perigo é o que saiu da boca de todos"
Nilo começou pela senha. É o caminho comum: a primeira ameaça lembrada é a que se conhece. A letra R mostra o custo disso. Ela foi a única em que, no estudo belga, as respostas erradas empataram com as certas. O motivo foi frase vaga, sem cenário [@scandariato2013, p. 20-21 do manuscrito]. E a letra D foi a mais esquecida: quase três ameaças perdidas para cada uma achada [@scandariato2013, p. 21 do manuscrito].

Na reunião do posto, R entrou na conversa pela farmácia, e D, por quem insistiu com a operação. A lista abriu a pergunta. As pessoas certas é que tinham a resposta. Um método sem Dalva na sala teria escrito "R: ok, temos registro".

## "Se usarmos um assistente de IA, isso se resolve"
Em 2026, Mbaka e Tuma deram a 68 profissionais uma tarefa menor: dizer se ameaças já escritas eram reais ou inventadas. Um grupo tinha o desenho do sistema, outro os conselhos de um modelo de linguagem, outro os dois, outro nada. A conclusão delas é que o material a mais **não melhorou** o julgamento [@mbaka2026]. Os participantes, mesmo assim, acharam o material útil. Sentir ajuda e receber ajuda foram coisas diferentes.

Isso não diz nada sobre **achar** ameaças novas, como as autoras avisam. A última parte volta ao assunto com um teste curioso: o que acontece quando se compara a lista da máquina com a lista de outro sistema.

# rodar
## Primeiro, o desenho inteiro
A reunião da primeira passada trabalhou com três setas. Para levar o fluxo até o fim, a equipe voltou na quinta-feira e desenhou o resto. O posto Boa Vista continua fictício, e tudo o que segue também.

O aplicativo na mão da **pessoa** envia o pedido para a **API**, que responde. A API põe o pedido em uma **fila**. Um programa chamado **baixa** lê a fila, reserva o remédio no **estoque**, escreve no **registro** quem pediu e manda a mensagem por uma empresa de fora, o **aviso**.

São sete peças e sete setas. Quantas perguntas isso dá? Depende da regra, e a diferença explica muita reunião que não termina. A tabela clássica do STRIDE não pergunta as seis letras a tudo. A quem está fora do sistema, ela pergunta S e R. A um programa, as seis. A um lugar que guarda dados e a uma seta, T, I e D [@scandariato2013, p. 5-6 do manuscrito].

```python rodar
PEDE = {
    "externo": "SR",
    "programa": "STRIDE",
    "guarda": "TID",
    "seta": "TID",
}
PECAS = {
    "pessoa": "externo",
    "aviso": "externo",
    "API": "programa",
    "baixa": "programa",
    "fila": "guarda",
    "estoque": "guarda",
    "registro": "guarda",
}
ZONA = {
    "pessoa": "internet",
    "API": "borda",
    "aviso": "empresa",
}
SETAS = [
    ("pessoa", "API"),
    ("API", "pessoa"),
    ("API", "fila"),
    ("fila", "baixa"),
    ("baixa", "estoque"),
    ("baixa", "registro"),
    ("baixa", "aviso"),
]

por_peca = sum(len(PEDE[tipo]) for tipo in PECAS.values())
por_seta = len(SETAS) * len(PEDE["seta"])
print("perguntas nas peças:", por_peca)
print("perguntas nas setas:", por_seta)
print("tabela clássica, tudo:", por_peca + por_seta)

cruzam = [(a, b) for a, b in SETAS if ZONA.get(a, "dentro") != ZONA.get(b, "dentro")]
print("setas que cruzam limite:", len(cruzam))
for a, b in cruzam:
    print("  ", a, "->", b)
print("regra da reunião:", len(cruzam) * 6)
```

Quarenta e seis perguntas contra vinte e quatro. A regra da reunião, que é da aula, faz as seis perguntas em cada seta que cruza um limite. Ela troca cobertura por foco: não olha dentro do programa da baixa nem para o estoque. Em compensação, a equipe consegue acabar.

O número cresce depressa. Dimitri Van Landuyt e Wouter Joosen contaram, em um sistema de documentos usado em aula, perto de 1.980 ameaças candidatas por peça e 1.380 por interação. Olhando os limites de confiança, os números caíam para 960 e 600 [@vanlanduyt2021]. Os limites cortam mais da metade do trabalho. Eles também são a parte do desenho que mais depende de opinião.

## Escreva a frase inteira, ou ela não serve
"T na seta 1" não é ameaça. É o endereço de uma. A equipe adotou uma forma com cinco partes, e a regra de que nenhuma linha entra sem as cinco:

**Quem** faz ou deixa acontecer, **o quê**, **em que parte do desenho**, **com que dano a quem**, e **supondo o quê**.

A exigência tem apoio na pesquisa. As linhas reprovadas nos estudos eram, em boa parte, vagas demais para alguém avaliar [@scandariato2013, p. 21 do manuscrito; @tuma2019, p. 6]. Saíram sete ameaças do fluxo. Elas estão escritas pelo efeito, do ponto de vista de quem defende.

| Nº | Letra e lugar | A frase |
|---|---|---|
| 1 | T, pessoa para API | Um pedido chega com receita diferente da que a pessoa confirmou, e ela sai sem o remédio certo. Supõe que a API confia no que o aparelho diz. |
| 2 | R, registro | Alguém nega ter pedido, e Dalva não tem o que mostrar. Supõe que só a fila sabe quem pediu, e ela se esvazia. |
| 3 | D, API para fila | Pedidos demais, de muitos aparelhos, param o estoque, e o balcão para junto. Supõe que balcão e aplicativo usam o mesmo caminho. |
| 4 | I, aviso | A mensagem mostra dado de saúde na tela bloqueada, e quem está perto lê. Supõe que o texto cita o remédio. |
| 5 | S, aviso | Uma mensagem falsa em nome do posto pede dados, e a pessoa responde. Supõe que ela não sabe o que o posto nunca pede. |
| 6 | I, empresa do aviso | A empresa junta meses de mensagens e sabe quem se trata. Supõe que recebe nome e motivo. |
| 7 | E, conta de suporte | Quem atende o suporte vê todos os pedidos, sem precisar. Supõe uma conta única para a equipe. |

As ameaças 5, 6 e 7 não estavam na primeira folha. A quinta e a sexta apareceram porque o desenho ganhou a empresa do aviso. A sétima não veio de seta nenhuma: veio de Tom, que perguntou "e nós?". É o tipo de ameaça que a regra das setas não vê.

```svg alt="Fluxo com sete peças: pessoa, API, fila, baixa, estoque, registro e aviso; duas linhas tracejadas marcam limites; números de 1 a 6 marcam onde está cada ameaça" legenda="Setas verdes cruzam um limite e recebem as seis letras. Setas cinzas ficam dentro da mesma zona. Os círculos são os números da tabela."
<svg viewBox="0 0 400 344" font-family="system-ui"><rect width="400" height="344" fill="#0f1419"/><path d="M14 104H258" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M14 196H258V120H386" stroke="#facc15" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/><text x="386" y="142" font-size="15" text-anchor="end" fill="#facc15">limite</text><text x="188" y="96" font-size="15" text-anchor="end" fill="#facc15">limite</text><path d="M56 78L56.0 121.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M56 130L61.5 121.0L50.5 121.0z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M56 78L56 130"/></circle><path d="M78 130L78.0 87.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M78 78L72.5 87.0L83.5 87.0z" fill="#34d399"/><path d="M66 170L66.0 213.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M66 222L71.5 213.0L60.5 213.0z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M66 170L66 222"/></circle><path d="M112 242L145.0 242.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M154 242L145.0 236.5L145.0 247.5z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M112 242L154 242"/></circle><path d="M246 234L280.5 211.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M288 206L277.5 206.4L283.6 215.6z" fill="#a9b7c6"/><path d="M246 250L280.5 273.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M288 278L283.6 268.4L277.5 277.6z" fill="#a9b7c6"/><path d="M200 222V58H279" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M288 58l-9-6v12z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M200 222V58H288"/></circle><rect x="20" y="38" width="92" height="40" rx="9" fill="#3d2738" stroke="#fb8b8b" stroke-width="2"/><text x="66" y="63" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Pessoa</text><rect x="20" y="130" width="92" height="40" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="66" y="155" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">API</text><rect x="20" y="222" width="92" height="40" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2"/><text x="66" y="247" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Fila</text><rect x="154" y="222" width="92" height="40" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="200" y="247" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Baixa</text><rect x="288" y="176" width="92" height="40" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2"/><text x="334" y="201" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Estoque</text><rect x="288" y="264" width="92" height="40" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2"/><text x="334" y="289" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Registro</text><rect x="288" y="38" width="92" height="40" rx="9" fill="#3d2738" stroke="#fb8b8b" stroke-width="2"/><text x="334" y="63" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Aviso</text><circle cx="30" cy="112" r="11" fill="#fb8b8b"/><text x="30" y="117.5" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">1</text><circle cx="30" cy="206" r="11" fill="#fb8b8b"/><text x="30" y="211.5" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">3</text><circle cx="376" cy="264" r="11" fill="#fb8b8b"/><text x="376" y="269.5" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">2</text><circle cx="306" cy="30" r="11" fill="#fb8b8b"/><text x="306" y="35.5" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">4</text><circle cx="334" cy="30" r="11" fill="#fb8b8b"/><text x="334" y="35.5" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">5</text><circle cx="362" cy="30" r="11" fill="#fb8b8b"/><text x="362" y="35.5" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">6</text><text x="200" y="328" font-size="15" text-anchor="middle" fill="#a9b7c6">7: a conta de suporte não aparece em seta</text></svg>
```

## Quatro respostas possíveis, e a ordem entre elas
Shostack lista quatro saídas em ordem de preferência: **redesenhar**, para que a ameaça deixe de fazer sentido; usar um **controle conhecido**; criar um **controle próprio**, com cautela; ou **aceitar**, conforme a política da casa [@shostack2008, p. 5]. A ordem tem uma razão prática. O que saiu do desenho não quebra, não vence e não precisa de plantão.

A equipe acrescentou uma quinta, que a gestão de riscos conhece bem: **passar adiante** para quem pode cuidar melhor. Passar adiante muda quem trabalha, e raramente muda quem sofre.

- **Ameaça 4, redesenhar.** O aviso passa a dizer "há uma novidade no aplicativo do posto". O nome do remédio só aparece depois de entrar. Custa um toque a mais. Não há controle para vigiar, porque o dado não está mais lá.
- **Ameaça 6, redesenhar.** A empresa recebe um número de aparelho e o texto genérico, sem nome. O que ela não recebe, ela não junta. Resta que ela sabe que aquele aparelho usa o posto.
- **Ameaça 1, controle conhecido.** O servidor ignora a receita que vem do aparelho e busca as receitas de quem entrou. Teste: enviar, em ambiente de teste, um pedido com receita de outra pessoa e conferir a recusa e a linha no registro.
- **Ameaça 3, redesenhar e controlar.** O balcão ganha caminho próprio até o estoque. O aplicativo ganha um limite **somado**, e não por aparelho. Teste: encher a fila em ambiente de teste e retirar um remédio no balcão ao mesmo tempo.
- **Ameaça 2, controle conhecido.** Registro com hora, conta e número da receita, que a equipe do aplicativo escreve e não apaga. Teste: Dalva procura um pedido da semana anterior, sozinha, em menos de dois minutos.
- **Ameaça 7, controle conhecido.** Contas pessoais e leitura liberada por chamado. O método está em [aula:menorpriv].
- **Ameaça 5, aceitar em parte.** O posto não controla mensagens de terceiros. Ele pode prometer nunca enviar endereço de site nem pedir dados, e repetir isso no balcão. Nilo assina o que sobra, com data.

Repare no teste da ameaça 2. Ele não verifica se o registro **existe**. Verifica se a pessoa que precisa da prova consegue usá-la.

## O controle novo entra no desenho e recebe as seis perguntas
Iara ia fechar a folha. Dalva perguntou: "e quem lê esse registro?". O registro que resolve a letra R guarda, por meses, quem pediu qual receita. Ele é um lugar novo com dado de saúde, e abre uma letra I que não existia.

A equipe refez a ronda só na peça nova. Saíram duas mudanças. O registro guarda o **número** da receita, e não o nome do remédio. E o prazo de guarda passou a ter data. A lei manda aplicar as medidas de segurança desde a concepção do produto até a execução [@lgpd2018, art. 46, § 2º]; o que a lei pede para os registros em si está em [aula:lgpd].

::: exemplo A regra da segunda volta
Toda resposta que acrescenta peça, seta, conta ou cópia volta ao desenho. As seis letras são feitas de novo, só ali. Se a segunda volta criar outra peça, faça a terceira. Na prática da aula, ela acaba rápido, porque as respostas do tipo "redesenhar" tiram peças em vez de pôr.
:::

O caminho inverso também existe. Um rascunho do NIST pede que cada controle entre na conta com os efeitos ruins: custo, perda de função, de uso e de desempenho [@nist800154, p. 16]. O caminho separado do balcão, por exemplo, é mais um lugar para manter em dia.

## A folha que sai da sala
Esta é a parte que Nilo leva à diretoria. Ela cabe em uma página.

| Nº | Resposta | Quem | Como se confere | O que sobra |
|---|---|---|---|---|
| 1 | servidor busca a receita | Iara | pedido trocado é recusado, no teste | conta emprestada |
| 2 | registro com número | Iara | Dalva acha um pedido antigo em 2 min | registro lido por quem não deve |
| 3 | caminho do balcão e limite somado | Tom | balcão atende com a fila cheia | aplicativo fora por horas |
| 4 | aviso sem conteúdo | Iara | ler dez avisos reais | alguém abre o celular da pessoa |
| 5 | promessa pública, no balcão e no aplicativo | Nilo | cartaz no lugar; dúvidas anotadas | golpe com quem não leu |
| 6 | empresa recebe só o aparelho | Nilo | ler o contrato e um envio real | a empresa sabe que há vínculo |
| 7 | contas pessoais | Tom | lista de acessos relida todo mês | quem tem chamado aberto |

A última coluna é a mais importante, e quase nunca aparece. Sem ela, a diretoria lê sete ameaças "resolvidas". Com ela, lê sete coisas que ainda podem acontecer, e pode dizer se aceita.

Falta a linha que não veio das letras: a pessoa que mora com quem controla o celular dela. A equipe não tinha resposta. Escreveu a pergunta na folha, com o nome da assistente social do posto ao lado. Uma pergunta com dono vale mais do que um "fora de escopo".

## O que faz a folha voltar à mesa
A equipe colou a folha ao lado do desenho e combinou cinco gatilhos. Nenhum depende de alguém lembrar de segurança; cada um pega carona em algo que já acontece.

1. **Seta nova.** O pedido de mudança que cria integração, exportação ou acesso de fornecedor traz a linha "quais letras?".
2. **Suposição derrubada.** Se a frase "só a API escreve na fila" deixar de valer, as ameaças que ela excluía voltam todas.
3. **Dado mais sensível.** Entrou nome de remédio, idade ou endereço: refaça a letra I no caminho inteiro.
4. **Incidente ou quase incidente.** A primeira pergunta é se a folha previa aquilo. Se previa, o controle falhou. Se não previa, a pergunta falhou.
5. **Aceite vencido.** A data chegou, ou o número combinado foi passado.

Reabrir não é refazer. A equipe do posto gasta de dez a quinze minutos por gatilho, pela estimativa dela, porque só olha a parte tocada. A revisão completa fica para uma vez por ano, ou para quando ninguém mais reconhecer o desenho.

## A mesma ronda em um fluxo que move dinheiro
Mude o desenho e veja as letras trocarem de peso. No Banco Alameda, fictício, uma cliente pede pelo aplicativo o aumento do próprio limite de transferência. O pedido vai para um serviço de limites, que consulta um motor de risco e grava o valor novo. Uma pessoa do atendimento também pode mudar o limite, por outra tela.

- **S pesa mais.** Quem tomou o telefone de alguém pede o aumento antes de transferir. A resposta que tira a pressa do golpe é redesenhar o **tempo**: o aumento vale a partir do dia seguinte, e a cliente recebe aviso em outro canal. Sobra quem precisa do dinheiro hoje, e para essa pessoa existe a agência.
- **E mora na tela do atendimento.** Uma pessoa que pede e aprova sozinha tem poder demais. A resposta conhecida é a separação de funções: quem pede não aprova. Ela é mais antiga que o computador, e a origem está em [aula:cia].
- **R muda de dono.** O registro protege a cliente que nega o aumento, o atendente acusado e o banco. Os três precisam da mesma linha, que nenhum deles pode mudar.
- **D quase não importa.** Se o pedido de aumento parar por uma hora, ninguém perde dinheiro. No posto, a mesma letra parava o balcão.

A tabela de letras e controles é igual nos dois casos. A ordem não é, e nenhuma lista genérica a daria. Foi preciso perguntar quem se machuca, em quanto tempo e se dá para desfazer.

## Quanto tempo reservar
No estudo belga, achar uma ameaça correta custou, em média, 33 minutos de trabalho de pessoa. Contando a escrita, a produção caiu à metade, para 0,9 por hora [@scandariato2013, p. 19 do manuscrito]. **Escrever custou tanto quanto achar.** Os estudos seguintes acharam ritmos mais altos, entre 2,5 e 4,35 por hora, com outras formas de contar [@mbaka2022, p. 8].

A reunião de uma hora com quatro pessoas é um gasto de quatro horas. Pelo ritmo belga, ela renderia por volta de sete ameaças achadas e poucas escritas. É uma conta grosseira, de um contexto para outro. Ela serve para um aviso: se a reunião de uma hora produzir quarenta linhas, desconfie das linhas.

E mais tempo não garante mais resultado. Naquele estudo, não apareceu relação entre as horas gastas e o número de ameaças certas [@scandariato2013, p. 18-19 do manuscrito]. As organizações ouvidas na Holanda tampouco têm regra de parada: a sessão costuma acabar quando ninguém traz mais nada ou quando todas as peças foram vistas [@verreydt2024, p. 478]. A próxima parte mostra uma regra melhor do que o silêncio.

## O mesmo método, um brinquedo
O método viaja bem para outros desenhos. Na Universidade de São Paulo, Luciano Gonçalves de Carvalho aplicou o STRIDE a brinquedos conectados, formados pelo boneco, pelo celular e pelo aplicativo que manda dados para fora. O trabalho tirou da análise 22 requisitos gerais de segurança [@carvalho2017]. O caso ensina a olhar a pessoa: quem usa o brinquedo é uma criança, quem aceita os termos é um adulto, e quem recebe os dados é uma empresa. Três zonas, três interesses, e a parte com menos poder é a que fala com o boneco.

# linhas
## O limite de confiança é uma decisão
As linhas 1 e 2 da folha dizem onde o limite passa, e o resto depende delas. Shostack o define como o lugar em que os dois lados operam com **níveis de privilégio diferentes** [@shostack2008, p. 3]. A definição não menciona rede. Um limite pode passar dentro de um servidor, entre duas contas. E a rede interna do posto pode ter três.

A terceira seta, da fila para a baixa, ficou para a "segunda volta" porque as pontas vivem na mesma zona. Teste a afirmação com três perguntas: as duas pontas obedecem às mesmas pessoas? Um defeito em uma dá poder sobre a outra? Quem opera uma pode mudar a outra? Se alguma resposta for "não sei", desenhe o limite. Um desenho em que tudo o que é interno é confiável tem uma zona só por falta de pergunta. [aula:zerotrust] parte dessa crítica.

## O que o desenho não consegue dizer
O desenho usado pelo STRIDE tem quatro formas: quem está de fora, programa, lugar de guarda e seta. Laurens Sion e colegas elogiam a economia e apontam quatro ausências [@sion2020, p. 2-3]:

1. **Os controles que já existem.** A cifra da conexão não aparece. Alguém precisa lembrar.
2. **O tipo do dado.** "Pedido" é um rótulo. O desenho não diz que ali há dado de saúde, nem que é o mesmo dado do aviso.
3. **As camadas de baixo.** A seta supõe um sistema operacional, uma nuvem, uma biblioteca.
4. **Onde cada peça roda.** Duas peças na mesma máquina caem juntas.

Tudo o que falta no desenho vai para a cabeça das pessoas e vira suposição. Van Landuyt e Joosen estudaram justamente essas frases. Quando a função era clara, a maioria servia para **excluir** ameaças: 59%. Outras 22% mudavam a prioridade, e 19% justificavam incluir. O papel só estava documentado em cerca de 30% dos casos [@vanlanduyt2021]. Traduzindo para a folha do posto: "a conexão é cifrada" apaga uma ameaça com quatro palavras. Se a cifra sair um dia, ninguém lembrará de desenterrar a ameaça.

Daí uma regra de escrita: **suposição que exclui ameaça entra na folha com a mesma dignidade da ameaça**, com quem garante e como se confere.

Há um contraponto. Um experimento com 24 estudantes de mestrado mostrou que ter o desenho ao lado do código melhorou em 41% o acerto em tarefas de análise de segurança [@schneider2024, p. 1]. Já Mbaka e Tuma não viram ganho do desenho quando a tarefa era julgar ameaças prontas [@mbaka2026]. Os dois resultados combinam: o desenho ajuda a **entender um sistema que não se conhece**, e ajuda pouco quem já tem a frase na mão.

## Duas equipes separadas valem mais que uma reunião longa
Se uma equipe acha 36% do que existe, quanto acham duas? A conta tentadora é $1 - (1 - 0{,}36)^2 = 59\%$. Ela supõe que as equipes erram em lugares sem relação. Equipes formadas no mesmo curso esquecem as mesmas coisas. O programa refaz a média com a tabela publicada e mede o efeito da semelhança.

```python rodar
ACHOU = [18, 13, 15, 22, 15, 38, 13, 16, 53, 8]
PERDEU = [44, 47, 45, 38, 45, 22, 48, 44, 2, 52]
fracoes = sorted(a / (a + p) for a, p in zip(ACHOU, PERDEU))
media = sum(fracoes) / 10
print("de cada equipe:", [f"{f:.0%}" for f in fracoes])
print(f"média {media:.0%}, do meio {sum(fracoes[4:6]) / 2:.0%}")


def juntas(chance, liga, equipes):
    s = 1 / liga - 1
    escapa = 1
    for i in range(equipes):
        escapa *= ((1 - chance) * s + i) / (s + i)
    return 1 - escapa


print("equipes juntas:      1    2    3    4")
for liga in (0.001, 0.2, 0.4):
    linha = [juntas(media, liga, n) for n in (1, 2, 3, 4)]
    print(f"ligação {liga:5.3f}   ", *(f"{x:4.0%}" for x in linha))
```

"Ligação" vai de zero, esquecimentos sem relação, a perto de um, todas esquecem as mesmas ameaças. A segunda equipe acrescenta 23 pontos no melhor caso e 14 com ligação de 0,4. A quarta acrescenta de 5 a 9. As dez frações do começo são contas da aula sobre dados do estudo [@scandariato2013, p. 18 do manuscrito]; o valor da ligação é inventado, porque nenhum estudo que lemos o mediu.

A fórmula por trás é curta. Suponha que cada ameaça tenha uma facilidade própria $p$, sorteada de uma distribuição com média $m$, e que as equipes sejam independentes dada a ameaça. A chance de duas equipes a perderem é

$$ \mathbb{E}[(1-p)^2] = (1-m)^2 + \operatorname{Var}(p). $$

A variância é o preço da semelhança. Ela é sempre somada, e nunca subtraída: **ameaças difíceis para uma equipe são difíceis para a outra**. Por isso a segunda equipe vale mais quando é **diferente**. Chame a farmácia, o suporte, alguém de outro posto. O ganho vem da variedade, mais que do número.

## Escreva calado, depois fale
Se duas folhas valem mais que uma, por que não juntar todo mundo em uma conversa maior? A psicologia respondeu antes da computação. Michael Diehl e Wolfgang Stroebe compararam grupos que falam com grupos **nominais**, em que o mesmo número de pessoas trabalha em separado e as listas são somadas. Os nominais produzem mais ideias. Os quatro experimentos deles procuraram o motivo. Preguiça e medo de avaliação explicaram pouco. O que mais pesou foi o **bloqueio**: enquanto uma pessoa fala, as outras esperam, e a ideia delas se perde [@diehl1987].

O estudo tratou de ideias em geral, com participantes de laboratório, e não de ameaças. A transferência é desta aula, e custa pouco testá-la. Dê cinco minutos de escrita em silêncio antes da ronda. Quem fala menos na reunião entra na lista com o mesmo peso. Foi em um silêncio assim que Dalva lembrou do homem que negou o pedido.

A conversa continua necessária, para outra tarefa: decidir se a ameaça faz sentido e o que fazer com ela. **Achar rende em separado; julgar rende em conjunto.** A segunda metade da frase é experiência de quem facilita, e não resultado do experimento.

## Duas folhas dizem quanto falta, e dizem de menos
O silêncio não prova que a lista acabou. Duas listas feitas em separado oferecem um indício melhor. A técnica vem da contagem de animais. Marque os que pegar hoje, solte, pegue de novo amanhã e veja quantos já têm marca. Poucos repetidos querem dizer que há muitos lá fora.

Se a primeira equipe achou $n_1$ ameaças, a segunda $n_2$ e as duas têm $r$ em comum, a estimativa do total, na versão de Chapman, é

$$ \hat N = \frac{(n_1+1)(n_2+1)}{r+1} - 1. $$

A ideia já foi usada com listas de perigos. Em uma clínica inglesa, Henry Potts e colegas fizeram no mesmo dia duas oficinas com métodos diferentes. Uma achou 61 riscos, a outra 72. Contando semelhança parcial como meia, cada uma achou por volta de um terço do que a outra trouxe, e a estimativa passou de 190 riscos [@potts2014]. Os autores aplicam a fórmula com ressalvas. Faça a conta com a coincidência média, 22,75: $62 \times 73 / 23{,}75 - 1 \approx 190$.

::: teorema A estimativa por duas listas tende a errar para menos
Sejam $N$ ameaças, em que a de número $i$ é achada com chance $p_i$ por cada uma de duas equipes, de modo independente dada a ameaça. Trocando as contagens pelos seus valores esperados, a estimativa $n_1 n_2 / r$ é menor ou igual a $N$, com igualdade só quando todas as ameaças são igualmente fáceis.
:::

::: demonstracao
Os valores esperados são $n_1 = n_2 = \sum p_i$ e $r = \sum p_i^2$. A desigualdade de Cauchy e Schwarz, aplicada às sequências $(p_1, \dots, p_N)$ e $(1, \dots, 1)$, dá

$$ \Bigl(\sum_{i=1}^{N} p_i\Bigr)^2 \le N \sum_{i=1}^{N} p_i^2. $$

Divida os dois lados por $\sum p_i^2$, que é positivo se alguma ameaça pode ser achada. O lado esquerdo vira $n_1 n_2 / r$, e o direito, $N$. A igualdade em Cauchy e Schwarz exige sequências proporcionais, ou seja, todos os $p_i$ iguais.
:::

O teorema dá uma leitura prudente para a segunda-feira. O número é um **piso**, e não um total. Uma ameaça em que ninguém pensaria tem $p_i = 0$ e não deixa rastro na conta. Se o piso já é o dobro da sua lista, continue. Se o piso é igual à lista, você sabe que as duas equipes pensam parecido, o que pode ser boa ou má notícia. Com menos de cinco ameaças em comum, a conta oscila demais para significar algo. Esse corte é recomendação da aula.

```svg alt="Dois círculos que se cruzam dentro de um retângulo: cinco ameaças só da equipe de código, quatro das duas, quatro só do balcão, e quatro ou mais que ninguém viu" legenda="Os números são do exercício 4. Quanto menor o pedaço em comum, maior o que falta. O retângulo é um piso: pode ser maior, e a conta não diz quanto."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="14" y="40" width="372" height="190" rx="12" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">o que existe: pelo menos 17</text><circle cx="150" cy="128" r="72" fill="#6aaeff" fill-opacity="0.25" stroke="#6aaeff" stroke-width="2.5"/><circle cx="236" cy="128" r="68" fill="#facc15" fill-opacity="0.22" stroke="#facc15" stroke-width="2.5"/><text x="118" y="124" font-size="26" text-anchor="middle" fill="#6aaeff" font-weight="700">5</text><text x="195" y="124" font-size="26" text-anchor="middle" fill="#e6edf3" font-weight="700">4</text><text x="266" y="124" font-size="26" text-anchor="middle" fill="#facc15" font-weight="700">4</text><text x="116" y="150" font-size="15" text-anchor="middle" fill="#6aaeff">código</text><text x="195" y="150" font-size="15" text-anchor="middle" fill="#e6edf3">ambas</text><text x="268" y="150" font-size="15" text-anchor="middle" fill="#facc15">balcão</text><text x="346" y="110" font-size="26" text-anchor="middle" fill="#fb8b8b" font-weight="700">4</text><text x="345" y="134" font-size="15" text-anchor="middle" fill="#fb8b8b">ou mais</text><text x="345" y="154" font-size="15" text-anchor="middle" fill="#fb8b8b">ninguém</text><text x="345" y="174" font-size="15" text-anchor="middle" fill="#fb8b8b">viu</text><text x="200" y="256" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">10 × 9 ÷ 5 − 1 = 17</text></svg>
```

## A chance de um ataque depende do que você defende
A folha do posto dá nota de "chance" de 1 a 5. Para a enxurrada que nasce de um feriado, faz sentido: há histórico. Para quem age de propósito, a chance tem outra natureza. O guia do NIST manda estimá-la por intenção, capacidade e alvo de quem ataca, e reserva o histórico para os eventos sem adversário [@nist80030, p. 10].

Louis Anthony Cox vai mais longe. Tentar atribuir probabilidade às ações de um adversário inteligente pode dar resposta ambígua ou errada, porque ele **observa e se adapta**. A alternativa que ele defende tem dois níveis: quem defende imagina a melhor resposta do outro a cada defesa possível, e só então escolhe [@cox2008tvc].

Um exemplo pequeno, com números inventados. Há dois caminhos para o mesmo golpe. O primeiro daria prejuízo de 90 mil, o segundo, de 60. No ano passado, 7 em cada 10 tentativas foram pelo primeiro. Você tem uma unidade de proteção para dividir, e cada fração investida em um caminho corta na mesma proporção o prejuízo dele.

- **Pelo histórico.** As perdas esperadas são $0{,}7 \times 90 = 63$ e $0{,}3 \times 60 = 18$. Tudo no primeiro. Quem ataca vê e muda de caminho. Prejuízo: **60**.
- **Pela resposta do outro.** Ponha $x$ no primeiro e $1 - x$ no segundo. Sobram $90(1-x)$ e $60x$. Quem ataca escolhe o maior dos dois. O máximo é o menor possível quando eles se igualam: $90(1-x) = 60x$, e $x = 0{,}6$. Prejuízo: **36**.

A nota de chance do ano passado mandava pôr tudo no lugar errado. A conta supõe um adversário bem informado, que é o pior caso. A maioria não é. Entre os dois extremos há uma regra modesta: **depois de fechar um caminho, pergunte qual é o próximo mais barato**. Se ele custa quase o mesmo a quem ataca, o ganho foi pequeno.

## Risco que se podia esperar
A folha tem um lado jurídico, que muda o peso da linha adiada. A lei brasileira considera irregular o tratamento de dados que não oferece a segurança que a pessoa pode esperar, e manda considerar, entre outras circunstâncias, o modo como ele é feito, **os riscos que razoavelmente se esperam** e as técnicas disponíveis na época [@lgpd2018, art. 44].

"Razoavelmente esperar" é a pergunta de uma modelagem de ameaças feita depois, por outra pessoa, com o incidente já conhecido. Quem fez a folha antes tem duas coisas a mostrar: o que esperava e por que escolheu o que escolheu. Quem não fez depende da memória.

O outro lado assusta equipes: a folha também prova que a ameaça era conhecida. É verdade, e não é motivo para deixar de escrever. A lei pergunta pelo que se podia esperar, e não pelo que se anotou. Uma ameaça óbvia que ninguém registrou continua sendo esperável. Esta é uma leitura da aula, e não um parecer. Decisão sobre responsabilidade pede advogada ou advogado.

## A folha diz quem decidiu
A linha 5 da folha adia uma seta com motivo e data. Adiar é decidir. A orientação do NIST para desenvolvimento seguro pede que a resposta a cada risco fique registrada, com a justificativa de toda exceção aprovada, e que as exceções sejam relidas de tempos em tempos [@nist800218, p. 11]. No Brasil, quando a autoridade pede o relatório de impacto, ele deve trazer a análise de quem controla os dados sobre medidas, salvaguardas e mecanismos de redução de risco [@lgpd2018, art. 38]. A folha de ameaças não é esse relatório. Ela responde a boa parte dele, e já está datada.

# quebre
## Ninguém provou que modelar ameaças deixa o sistema mais seguro
Comece pela falha maior. Em 2026, Anh-Duy Tran e colegas da Universidade de Leuven publicaram uma revisão de 109 fontes, acadêmicas e de mercado, sobre a eficácia da modelagem de ameaças. Procuravam estudos que comparassem a segurança de um mesmo caso com e sem o método. **Não acharam nenhum** [@tran2026, p. 6 da versão das autorias]. Os autores repetem duas vezes que ausência de prova não é prova de ineficácia. Leuven é também um dos grupos que mais desenvolvem o método, o que dá peso à confissão.

O que existe, então? Relatos de benefício, 27 tipos deles, e de dificuldade, 30 tipos. Entre as dificuldades mais citadas estão ferramentas que não ajudam, encaixe ruim no processo de desenvolvimento e curva de aprendizado [@tran2026, p. 6-7 da versão das autorias]. E existem medidas do **meio do caminho**: quantas ameaças se acham, em quanto tempo, quantas estão certas. Quem vende o método cita o meio do caminho como se fosse o fim.

O estudo que chega mais perto do fim aconteceu em Nova York. Rock Stevens e colegas ensinaram outro método, que parte do que é central para a missão de cada pessoa, a 25 funcionários da defesa digital da cidade. Eles propuseram 147 medidas, e 64% delas eram novas para o órgão. Em 120 dias, as medidas adotadas barraram 541 tentativas de invasão e protegeram cinco contas com muito poder [@stevens2018, p. 621].

Leia com cuidado. As 541 tentativas foram vistas por 1.331 sensores recém-instalados em máquinas antes não vigiadas [@stevens2018, p. 632]. Não havia grupo de comparação: qualquer método que resultasse em sensores ali mostraria tentativas. O achado mais sólido é outro, e é incômodo. Várias medidas eram conhecidas, como exigir um segundo fator na entrada. O órgão cumpria as normas aplicáveis, e elas **não estavam em uso** [@stevens2018, p. 633]. A conversa fez o que a conformidade não tinha feito.

::: debate Vale a pena sem prova?
**A favor.** O custo é conhecido e pequeno perto do projeto. O mecanismo é plausível: mudar um desenho custa menos que mudar um sistema. E as equipes relatam aprender. **Contra.** As mesmas quatro horas poderiam pagar uma atualização atrasada, e ninguém comparou. **Posição desta aula.** Faça, em escala pequena, e trate como aposta: anote o que a sessão mudou no desenho. Se em três sessões nada mudou, o método ou a escolha do fluxo está errado.
:::

## A lista que ninguém reabre
Nilo contou frases como controles. O erro dele tem um irmão, mais comum: a folha correta que ninguém retoma. Nas sete organizações holandesas ouvidas por Stef Verreydt e colegas, em dez entrevistas com treze pessoas, todos concordam que o modelo deve ser revisto de tempos em tempos. Na prática, ele **costuma ser feito uma vez** [@verreydt2024, p. 474, 477]. O acompanhamento fica com a equipe, disputa espaço com as prioridades do produto e depende de vontade [@verreydt2024, p. 478, 480].

A reação natural é tornar obrigatório. As pessoas entrevistadas temem o efeito: a sessão vira caixinha a marcar, e as equipes deixam de escrever o que as incomoda [@verreydt2024, p. 476]. É uma amostra pequena e de quem gosta do método. O receio, porém, é coerente com o que Nova York mostrou sobre conformidade.

Uma saída que Shostack usou: tratar ameaça como **defeito** e resposta como **função**, na mesma fila de trabalho da equipe [@shostack2008, p. 7]. A fila já tem dono, prioridade e dia de olhar. A folha separada não tem.

## A suposição que envelheceu: a Biblioteca Britânica
Em outubro de 2023, um grupo criminoso copiou cerca de 600 gigabytes de arquivos da Biblioteca Britânica, cifrou sistemas e destruiu servidores [@britishlibrary2024, p. 7-8]. A biblioteca publicou um relatório próprio, e um trecho dele interessa a esta aula.

Em 2020, a instituição passou a exigir segundo fator para os serviços na nuvem. O acesso ao domínio interno ficou **fora do escopo**, por praticidade, custo e efeito sobre programas em andamento, à espera de uma renovação da infraestrutura. A falta foi identificada e anotada como risco. O relatório admite que as consequências talvez tenham sido subestimadas [@britishlibrary2024, p. 6].

O primeiro acesso não autorizado foi percebido justamente em um servidor desse domínio, instalado em fevereiro de 2020 para acesso remoto. A biblioteca considera provável que a falta do segundo fator tenha contribuído, e diz que o ponto exato de entrada não pode ser afirmado [@britishlibrary2024, p. 6].

Ninguém ali esqueceu a letra S. A ameaça foi vista, escrita e aceita, com um motivo que fazia sentido. O que mudou foi o mundo em volta: a pandemia aumentou o acesso remoto e o número de parceiros externos com conta [@britishlibrary2024, p. 6]. **O aceite tinha motivo e não tinha gatilho.** Compare com a frase que Nilo assina: "volto a esta lista na próxima reunião". Uma data é bom. Melhor é dizer o que faria voltar antes: "ou quando mais de cinco pessoas de fora tiverem conta".

As consequências para os leitores e para os dados estão em [aula:cia].

## A nota de prioridade treme mais do que parece
A equipe ordenou quatro ameaças por impacto vezes chance: 15, 12, 9 e 8. Suponha que cada uma das oito notas possa estar errada em um ponto, para cima ou para baixo. São 6.561 combinações. Em quantas as duas primeiras continuam as mesmas?

```python rodar
from itertools import product

NOTAS = {
    "alterado": (4, 2),
    "sem prova": (3, 4),
    "enxurrada": (3, 3),
    "aviso": (5, 3),
}


def mede():
    igual = empate = muda = 0
    for erro in product((-1, 0, 1), repeat=8):
        total = {}
        for i, (nome, par) in enumerate(NOTAS.items()):
            a, b = (min(5, max(1, n + e)) for n, e in zip(par, erro[2 * i : 2 * i + 2]))
            total[nome] = a * b
        ordem = sorted(total, key=total.get, reverse=True)
        if total[ordem[1]] == total[ordem[2]]:
            empate += 1
        elif set(ordem[:2]) == {"aviso", "sem prova"}:
            igual += 1
        else:
            muda += 1
    return igual, empate, muda


igual, empate, muda = mede()
soma = igual + empate + muda
print("combinações:", soma)
print(f"mesmas duas na frente: {igual / soma:.1%}")
print(f"empate no corte:       {empate / soma:.1%}")
print(f"outra dupla na frente: {muda / soma:.1%}")
```

Menos da metade. Em um quinto delas há empate bem na linha de corte, e em quase quatro de cada dez a verba iria para outra dupla. O modelo trata todas as combinações como igualmente prováveis, o que é exagero. Ele mostra quanto a decisão depende de um ponto que ninguém defenderia com firmeza.

E as pessoas erram mais de um ponto? Julia Wunder e colegas pediram a 196 usuários do CVSS, uma nota de gravidade muito usada para falhas já conhecidas, que avaliassem as mesmas falhas. As respostas divergiram em critérios centrais. Nove meses depois, 59 dessas pessoas avaliaram de novo, e **68% mudaram a gravidade** que elas mesmas tinham dado [@wunder2024, p. 1-2]. Se a mesma pessoa, com uma régua oficial, muda de ideia sobre uma falha concreta, a nota de uma ameaça imaginada merece menos fé ainda.

O próprio STRIDE teve uma régua associada, chamada DREAD. Shostack conta que ela soma números sem definir as escalas, e faz a avaliação parecer um cálculo quando não é [@shostack2008, p. 6-7]. Por que a multiplicação de notas troca a ordem dos riscos está provado em [aula:matrizrisco].

O que fazer no lugar? Três perguntas, na ordem, antes de qualquer nota:

1. **O dano é irreversível para alguém?** Dado de saúde exposto não volta. Vai para a frente, com qualquer chance.
2. **Dá para tirar do desenho por pouco?** O aviso sem conteúdo custava uma frase. Faça hoje, sem discutir posição na fila.
3. **O que sobra precisa de ordem?** Só aqui as notas entram, e empate se resolve com uma conta ou com quem conhece o posto.

Na folha da primeira passada, as duas escolhidas sobrevivem a esse filtro. A diferença é que agora existe um motivo que não treme.

## Áreas que analisam perigo há mais tempo já viram isto
A aviação e a saúde usam métodos parecidos há décadas, e a saúde mediu o que eles deixam passar. Nada Atef Shebl e colegas puseram duas equipes de um hospital inglês para analisar o uso de dois medicamentos. As equipes **não incluíram doses esquecidas**, que eram a falha mais relatada no banco de incidentes do próprio hospital [@shebl2012]. Os autores também consideram matematicamente inválida a multiplicação das notas de gravidade, chance e detecção.

A lição se transfere direto: antes de fechar a folha, abra o livro de ocorrências. Dalva lembrava de um caso da semana anterior. Quantos o posto teve em um ano? Uma folha de ameaças que não explica nenhum incidente passado está olhando para outro sistema.

Potts e colegas chegam a conselho semelhante. O método deu às pessoas uma conversa valiosa, e não serve sozinho como descrição completa [@potts2014].

## O método bem-comportado que os especialistas não seguem
Shostack defende passos que qualquer pessoa competente repita. Ronald Thompson e colegas observaram 12 especialistas em segurança de aparelhos médicos, área em que reguladores exigem a modelagem. Eles **não** percorriam uma lista em sequência. Trocavam de estratégia, seguiam um caso de uso de ponta a ponta, partiam às vezes da solução [@thompson2024, p. 4909-4910]. Um deles reclamou de caminhos que gostaria de seguir e que o processo não deixava.

Quem tem razão? A lista protege quem não sabe onde olhar. A liberdade rende para quem já viu cem sistemas. O estudo não mediu qual acha mais. Uma combinação razoável, que é proposta da aula: a ronda completa das setas primeiro, e depois vinte minutos sem método, com a pergunta "que história ruim esta folha ainda não conta?".

## Quem assina o risco dos outros
Nilo assina que aceita um pedido alterado por um mês. A pessoa que sairia com o remédio errado não foi consultada. A palavra "aceito" esconde a diferença entre correr um risco e **impor** um. Três cuidados:

- **Diga na assinatura quem sofre.** "Aceito que alguém fique sem o remédio certo" é mais difícil de assinar do que "aceito o risco 1". É para ser.
- **O risco à saúde ou à segurança de uma pessoa não se troca por prazo em uma reunião de tecnologia.** Leve a quem responde por isso.
- **Não use a folha contra quem escreveu.** Se a ameaça registrada vira prova de culpa quando algo acontece, a próxima folha virá limpa.

Há também o efeito sobre quem é visto como ameaça. A conta de suporte com acesso demais é um defeito do desenho, e não uma acusação a quem atende. Escreva o papel, e nunca o nome.

## "Precisamos do ok da segurança até amanhã, às 10h"
Uma folha de ameaças supõe que alguém foi chamado a tempo. Com frequência, não foi. A mensagem do título chega a Wilma em uma quarta-feira, às 16h. A cena é composta e fictícia, com números inventados.

A empresa vende ingressos. Benício lidera o produto que vai abrir, na sexta ao meio-dia, a venda de um festival: 60 mil lugares. Falta um campo no formulário de lançamento, "segurança". Wilma é metade da equipe de segurança, que tem duas pessoas para nove times. Ela não sabia que o produto existia.

A primeira reação dela é a esperada: "vocês sempre nos chamam no último dia". Benício abre a caixa de mensagens e mostra. Em **agosto**, ele mandou o desenho pelo formulário da segurança. Recebeu uma resposta automática: "seu pedido está na fila; prazo estimado, 15 semanas".

### A véspera foi fabricada pela fila
Faça a conta que ninguém tinha feito. Cada time manda cerca de quatro pedidos por trimestre: são 36. Wilma e o colega conseguem revisar dois por semana, 26 no trimestre, a seis horas cada. A fila cresce dez pedidos a cada três meses. Depois de nove meses, tem trinta, e quem entra espera **quinze semanas**. Um time que aprendeu isso não manda mais nada. Aparece na véspera, porque na véspera alguém responde.

Do lado de Benício, a segurança é um buraco onde se jogam documentos. Do lado de Wilma, os times escondem o que fazem. Cada um tem provas.

A pesquisa conhece os dois lados. Lena Reinfelder e colegas entrevistaram sete responsáveis por segurança em grandes empresas alemãs. Sem uma estrutura que trouxesse as pessoas para dentro do processo, eles acabavam, sem querer, com uma imagem negativa delas. Da desconfiança saíam controles que ninguém podia discutir, e daí mais contorno [@reinfelder2019]. São sete entrevistas, e lemos o resumo.

### Das 16h da quarta às 10h da quinta
Wilma cancela a noite. Em três horas com a equipe, percorre quatro das nove setas do desenho. Saem duas ameaças que importam. A tela de **transferir o ingresso** troca o nome do titular sem confirmar com quem comprou: alguém com a senha de outra pessoa fica com o lugar dela, e o festival só descobre no portão. E a consulta de lugares não tem limite: uma enxurrada para a venda.

A segunda se resolve na mesma noite. A primeira pede uma semana.

Ela pode **negar o ok**. A venda atrasa, a produtora do festival cobra multa, e os nove times aprendem a preencher o campo sozinhos. Pode **dar o ok**, com um e-mail dizendo que não houve tempo. O e-mail protege Wilma, e não quem ficar no portão.

Ela propõe uma terceira coisa: abrir a venda na sexta **sem** a transferência, que volta em três semanas, com confirmação por quem comprou. E escreve no campo: "vi quatro setas de nove. Não vi pagamento, reembolso, nem as duas do parceiro. Volto a elas até o dia 20. Com a transferência ligada, meu parecer é contrário".

Benício aceita, e paga caro. Quem comprou para dar de presente não consegue trocar o nome. O atendimento recebe 400 contatos a mais no fim de semana, e a produtora reclama por escrito. Wilma assina um papel que mostra cinco setas não vistas, com o nome dela. Se algo acontecer em uma delas, a folha vai ser lida em voz alta.

### Na outra segunda-feira
A boa vontade daquela noite não muda nada sozinha. Andreas Poller e colegas acompanharam um grupo de desenvolvimento durante e depois de uma consultoria de segurança, com testes e treinamento. As pessoas entenderam melhor o assunto e corrigiram as falhas. O jeito de criar funções novas **continuou igual**. O grupo reconhecia a necessidade de mudar e defendia a estrutura que impedia a mudança [@poller2017]. É um grupo só, e lemos o resumo. Ele desanima quem espera que o treino, sozinho, resolva.

Então Wilma e Benício mexem na estrutura. Todo desenho novo ganha **vinte minutos** de conversa na semana em que nasce. São 12 horas por trimestre para os 36. A revisão de seis horas fica para os que movem dinheiro ou dado de gente, uns dez: mais 60. O total, 72 horas, cabe nas 156 que a dupla tem. O que se perde é dito aos nove times: 26 desenhos por trimestre terão só a conversa, e algum defeito vai passar por ela.

::: exercicio Responda à mensagem
São 16h05. Você é Wilma, ainda não sabe da mensagem de agosto e acabou de ler o título desta seção. Escreva a resposta, em até seis frases.
:::
::: solucao
Uma versão: "Consigo três horas hoje, das 17h às 20h, com quem conhece o desenho. Não vou conseguir ver tudo, e vou escrever o que vi e o que não vi. Me diga agora: o que neste produto mexe com dinheiro, com nome ou com acesso de alguém? Começo por aí. Se aparecer algo grave, prefiro propor abrir sem aquela parte a pedir que vocês parem. E depois quero entender por que isto chegou hoje: o erro pode ser do nosso lado."

**Correção, de 0 a 5.** Oferece algo concreto, com hora (1). Diz antes que o parecer será parcial (1). Pergunta pelo que mais machuca (1). Mostra que existe saída entre o sim e o não (1). Abre a possibilidade de a causa ser da própria segurança (1). Perde dois pontos quem começa pela bronca, mesmo merecida.
:::

**Um degrau acima.** Quem é principal lê a fila como parte do desenho: um controle com quinze semanas de espera é um controle que os times aprenderam a evitar. A diretora de tecnologia encontra o próprio nome na história. Ela cobrava de Benício a data e de Wilma "nenhum incidente", e ninguém respondia pela conversa entre os dois. Em março, recusou a terceira vaga da segurança com a frase "vocês estão dando conta". O painel mostrava 26 revisões entregues. A linha dos pedidos sem resposta não existia.

# agora
## Exercícios
Do primeiro ao último, a dificuldade sobe. Tente antes de abrir a solução.

::: exercicio 1. Complete a frase
A folha de outra equipe diz: "Seta 2: T, dados podem ser alterados. Alto." Reescreva a linha com as cinco partes: quem, o quê, onde, com que dano a quem, e supondo o quê. Use o fluxo do posto.
:::

::: solucao
Uma resposta: "Um programa interno com permissão de escrita na fila troca a quantidade de um pedido entre a API e a baixa; o estoque reserva menos do que a pessoa precisa, e ela descobre no balcão; supondo que qualquer programa da rede interna pode escrever na fila."

A palavra "alto" sumiu, e nada se perdeu. A suposição trouxe a pergunta útil: **quem pode escrever na fila hoje?** Se a resposta for "só a API, e isso foi conferido na terça", a ameaça sai da lista com motivo e data.
:::

::: exercicio 2. A peça que a regra não vê
A farmácia pede um painel, um programa interno que lê o registro e mostra os pedidos do dia. São uma peça e duas setas a mais: do registro para o painel, e do painel para a tela de Dalva, que é interna. (a) Quantas perguntas a tabela clássica acrescenta? Conte a tela como parte do painel, sem peça própria. (b) Quantas a regra da reunião acrescenta? (c) O que a segunda regra deixou de perguntar?
:::

::: solucao
(a) O painel é programa: seis. Cada seta pede três: seis. São **12**, e o total passa de 46 para 58. (b) Nenhuma seta nova cruza limite: **zero**. (c) Que o painel mostra dado de saúde em uma tela virada para a fila de atendimento. A ameaça é I, vive inteira na zona interna e se resolve girando o monitor.

A regra das setas serve para começar. A peça que **reúne** ou **mostra** dado sensível merece a ronda completa, em qualquer zona.
:::

::: exercicio 3. Escolha a resposta
Para cada ameaça, escolha entre redesenhar, controle conhecido, controle próprio, passar adiante e aceitar. Diga o que sobra. (a) A lista de espera do posto sai toda noite por correio eletrônico, com nome e receita, para três pessoas. (b) Alguém faz mil pedidos com a própria conta. (c) A empresa do aviso fica fora do ar por um dia.
:::

::: solucao
(a) **Redesenhar.** Mande "a lista está pronta" e deixe a consulta no sistema, com entrada pessoal. Sobra quem tem a senha. Cifrar o arquivo é controle conhecido e deixa três cópias por noite, para sempre, em três caixas.

(b) **Controle conhecido.** Limite por conta e resposta clara para quem passou dele. Sobra o ataque com muitas contas, que é a ameaça 3.

(c) **Aceitar, com um plano.** O aviso é conveniência, e o balcão continua. Escreva o que se faz: cartaz e telefone para quem espera remédio urgente. Se o posto passar a depender do aviso para algo grave, o aceite cai. Esse é o gatilho.
:::

::: exercicio 4. Duas folhas
A equipe de desenvolvimento achou 9 ameaças. A do balcão achou 8. Quatro estavam nas duas. (a) Quantas ameaças diferentes há? (b) Qual é a estimativa de Chapman? (c) O que muda se as coincidências forem 7? (d) Por que nenhum dos dois números diz quantas ameaças existem?
:::

::: solucao
(a) $9 + 8 - 4 = 13$. (b) $10 \times 9 / 5 - 1 = 17$. Faltariam pelo menos quatro. (c) Há 10 diferentes, e a estimativa é $10 \times 9 / 8 - 1 = 10{,}25$. A conta diz que quase nada falta. Pode ser verdade, ou as duas equipes podem ter lido o mesmo texto na véspera.

(d) Pelo teorema de "Linha a linha", facilidades diferentes empurram a estimativa para baixo, e o que ninguém é capaz de ver não entra na conta. O item (c) é o caso perigoso: o número tranquiliza justamente quando as equipes são parecidas.
:::

::: exercicio 5. O ganho de cada equipe diminui
Cada ameaça tem facilidade $p$, sorteada, e as equipes são independentes dada a ameaça. Mostre que a fração nova trazida pela equipe $k+1$ nunca é maior que a trazida pela equipe $k$. Quando as duas são iguais?
:::

::: solucao
A equipe $k+1$ traz uma ameaça nova quando as $k$ primeiras a perderam e ela achou. A fração é $g_{k+1} = \mathbb{E}[p(1-p)^k]$. A da equipe $k$ é $g_k = \mathbb{E}[p(1-p)^{k-1}]$. A diferença é

$$ g_k - g_{k+1} = \mathbb{E}\bigl[p(1-p)^{k-1}\bigl(1-(1-p)\bigr)\bigr] = \mathbb{E}[p^2(1-p)^{k-1}] \ge 0. $$

O termo é zero só quando toda ameaça tem $p = 0$ ou, para $k \ge 2$, também $p = 1$. São os mundos em que a segunda equipe não traz nada: cada ameaça é vista por todas ou por nenhuma.

Na prática, pare de chamar equipes quando o ganho esperado custar mais do que investigar uma ameaça que você já tem.
:::

::: exercicio 6. Quando o maior primeiro está certo
Volte aos dois caminhos, com prejuízos $a > b$, e a uma verba $B$ entre 0 e 1. Quem ataca vê a defesa e escolhe o pior caminho. (a) Ache a divisão que minimiza o prejuízo. (b) Para $a = 90$ e $b = 60$, a partir de que verba vale a pena proteger o segundo?
:::

::: solucao
(a) Com $x$ no primeiro e $B - x$ no segundo, sobram $a(1-x)$ e $b(1-B+x)$. O primeiro cai com $x$, e o segundo sobe. Igualando, $x = \dfrac{a - b + bB}{a+b}$. Isso só vale se $x \le B$, ou seja, se $B \ge 1 - b/a$. Abaixo disso, ponha tudo no primeiro.

(b) $1 - 60/90 = 1/3$. Com verba de 0,2, tudo no primeiro: o prejuízo é $90 \times 0{,}8 = 72$. Com verba 1, a fórmula dá $x = 0{,}6$ e prejuízo 36, como antes.

A regra "comece pelo maior" está certa **enquanto o maior continua o maior depois de protegido**. O erro é não perguntar quando isso deixa de valer.
:::

## Um roteiro de sessenta minutos
Os tempos são sugestão da aula. Serve para um fluxo com até seis setas.

1. **O desenho roda hoje? (10 min)** Quem opera corrige na parede. Marque os limites e pergunte por planilhas, contas de teste e acesso de fornecedor.
2. **O que doeria mais, e em quem? (5 min)** Uma frase por pessoa. Escreva antes de qualquer letra.
3. **A ronda (20 min).** Seis letras em cada seta que cruza limite, em voz alta. Resposta "temos controle" pede o nome de quem confere.
4. **Sem método (10 min).** Que história ruim ainda falta? Abra o livro de ocorrências.
5. **Respostas (10 min).** O que dá para tirar do desenho? O que sobra vira controle, com pessoa e teste.
6. **O que fica (5 min).** Leia em voz alta o que se aceita, quem sofre, a data e o gatilho.

Em um fluxo que move dinheiro ou dado de saúde, faça os passos 3 e 4 com dois grupos separados e compare as folhas.

## Um caso de qualificação: a van que aparece no mapa
A cooperativa Caminho Certo, fictícia, leva 900 crianças à escola em 40 vans. O aplicativo novo mostra a posição da van e avisa "embarcou" e "desceu". A equipe tem **120 horas** até o começo das aulas. Duas listas foram feitas em separado: a de quem desenvolve trouxe 8 ameaças, a de motoristas e famílias trouxe 7, e 2 coincidiram. Seis estão na mesa:

| | Ameaça | Nota da equipe | Correção | Horas |
|---|---|---|---|---|
| A | O endereço do mapa funciona para qualquer pessoa que o tenha, sem prazo | 12 | entrada pessoal | 40 |
| B | Responsável que perdeu o direito de contato continua vendo a van | 4 | cortar o acesso em até uma hora | 24 |
| C | A posição mostrada é falsa ou velha | 12 | conferir com segunda fonte | 30 |
| D | Tudo cai na hora da saída | 16 | segundo fornecedor | 50 |
| E | Planilha semanal vai à prefeitura com nome e endereço das crianças | 6 | mandar só totais por linha | 4 |
| F | Ninguém sabe quem consultou uma criança | 6 | registro de consultas | 20 |

- O fornecedor diz que o endereço do mapa "é secreto, logo é seguro".
- Três famílias contaram à secretaria que têm decisão judicial de afastamento. A informação não chegou à equipe técnica.
- Um teste mostrou que uma conta removida continuou vendo o mapa por dois dias.
- O contrato da prefeitura pede "número de crianças por linha".
- A posição errou duas vezes no piloto, por falha do aparelho.
- A diretoria já anunciou o lançamento para o primeiro dia de aula.
- Uma lista de telefones por van, com plantão, custaria 6 horas.

**Pedido.** Estime o que falta na lista. Escolha o que fazer em 120 horas. Diga o que fica, quem sofre e o que faria a decisão voltar. Escreva a frase para a diretoria.

::: solucao
**O que falta.** Há $8 + 7 - 2 = 13$ ameaças diferentes. Chapman dá $9 \times 8 / 3 - 1 = 23$. Com duas coincidências, o número oscila muito. Ele serve para dizer que a lista não acabou e que as duas equipes veem coisas diferentes. Reserve horas para uma segunda volta.

**O que a nota esconde.** B tem nota 4 porque alguém deu chance 1. Três famílias já estão nessa situação. A chance não é rara: é conhecida. O dano pode ser físico e irreversível, e quem age tem conta e motivo. B não é invasão: é permissão que devia ter acabado. O teste dos dois dias mostra que a correção óbvia não funciona ainda.

**Uma proposta.** E, 4 horas: o contrato já pede o que é mais seguro. B, 24. A, 40: sem A, cortar a conta não adianta, porque o endereço continua aberto. O plano por telefone para D, 6. F, 20: sem registro, ninguém descobre se B falhou. Soma: **94**. Sobram 26 horas para testar B com contas reais de teste e para a segunda volta.

**O que fica.** C fica com um rótulo na tela: "posição aproximada, atualizada às…". Quem sofre é a família que espera na calçada. Gatilho: um erro de mais de dez minutos em qualquer semana. D fica com o plano manual. Gatilho: uma queda na hora da saída.

**Outra resposta defensável.** Lançar só os avisos de embarque e descida, sem mapa, e ganhar um mês. Resolve A e C, e reduz B. A frase para a diretoria é mais difícil, e o risco para as crianças é menor. Quem escolher esta saída deve dizer que o aviso "desceu" também informa um lugar e uma hora.

**A frase.** "No primeiro dia, o aplicativo abre para quem tem direito de ver, e fecha em uma hora para quem perdeu esse direito. O mapa é aproximado. Se cair, há um telefone por van. Precisamos hoje que a secretaria nos passe as três decisões judiciais, por um canal que só duas pessoas leem."

**Critérios de correção (10 pontos).** Sobe B apesar da nota, com o motivo (2). Percebe que A é condição de B (1). Usa o teste dos dois dias (1). Resolve E pelo contrato, tirando o dado (1). Fecha dentro de 120 horas, com folga para teste (1). Estima a lista e diz o limite da conta (1). Escreve o que fica, quem sofre e o gatilho (2). Trata as decisões judiciais como dado sensível (1). Perde 2 quem aceitar "é secreto, logo é seguro".
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Uma sessão de uma hora com STRIDE deixa o desenho com menos falhas do que uma hora de revisão comum?

É a comparação que Tran e colegas procuraram e não acharam [@tran2026, p. 6 da versão das autorias].

**Método.** Trinta equipes de três pessoas recebem o mesmo desenho com doze falhas plantadas e um livro de ocorrências. Um sorteio decide quem usa as seis letras e quem revisa livremente. As duas têm uma hora e entregam um **desenho corrigido**. Avaliadores que não sabem o grupo contam as falhas que sobraram.

**Dado.** Falhas restantes por equipe, falhas novas criadas pela correção e uma nota de confiança dada pela própria equipe.

**Ameaças à validade.** Quem planta a falha escolhe o que o método acha: peça a um terceiro grupo que a plante, sem dizer qual será o método. Estudantes diferem de profissionais. E uma hora mede a sessão, e não o hábito.

**O que mudaria a conclusão.** Grupos iguais em falhas e diferentes em confiança. O método estaria produzindo segurança sentida.

# lembrar
## O que está firme, o que é razoável e o que falta
**Firme.** Duas listas independentes tendem a estimar de menos o que falta. A segunda equipe vale mais quanto mais diferente for. Um adversário que se adapta torna enganosa a chance tirada do passado. São deduções, com as hipóteses escritas.

**Razoável, com estudos.** Equipes com treino curto deixam passar entre um terço e dois terços das ameaças do catálogo. A forma da frase separa a linha útil da inútil. O ritmo fica entre duas e quatro ameaças certas por hora, sem contar a escrita no estudo mais antigo. A comparação entre "por peça" e "por interação" deu um resultado em um experimento e não se resolveu em outro. Quase tudo isso foi medido com estudantes.

**Ausente.** Não há estudo que mostre, por comparação direta, que modelar ameaças deixa o sistema mais seguro [@tran2026]. Quem disser o contrário deve mostrar o grupo de controle.

## O debate que continua
**Lista ou conversa?** O Manifesto prefere pessoas e colaboração a processos e ferramentas, e valoriza a jornada de entender mais que a fotografia [@manifesto2020]. As organizações holandesas concordam: para elas, percorrer o processo vale mais que o documento [@verreydt2024, p. 478]. Os experimentos medem o documento. Os dois lados podem ter razão ao mesmo tempo, e isso deixa uma pergunta sem resposta: se o valor está na conversa, como saber que ela funcionou? A coluna "o que mudou no desenho" é a tentativa desta aula.

**Risco no fim ou no começo?** O STRIDE acha primeiro e prioriza depois. A variante de Tuma e colegas pergunta antes o que é valioso, e só procura ali. Com especialistas da Volvo, a equipe dessa variante achou o dobro de ameaças de alta prioridade, 8 contra 4, e nenhuma linha vaga. A outra achou mais ameaças menores e terminou antes [@tuma2019, p. 6, 9]. São duas equipes: é uma pista. Quem tem uma hora faz bem em começar pelo passo 2 do roteiro.

**A máquina na sala.** Samrudh Vandakudari e Pranav Aggarwal fizeram um teste que serve para qualquer lista, de gente ou de programa: **ela diria isso sobre qualquer sistema?** Compararam nove modelos de linguagem com uma lista fixa de vinte ameaças genéricas, escrita sem olhar sistema nenhum. Mesmo com um avaliador rigoroso, a lista fixa cobria entre 51% e 65% do que os especialistas tinham escrito. Os modelos acrescentavam algo próprio, em quantidade menor do que a cobertura fazia crer [@vandakudari2026, p. 2]. O texto é de dezembro de 2026, sem revisão por pares.

Há também o caminho contrário, em que a máquina é parte do sistema analisado. Um grupo de Hamburgo aplicou três métodos adaptados a um produto com modelo de linguagem, em uma empresa pequena. Os três cobriram bem a manipulação do que entra no modelo, e pouco ou nada da cadeia de fornecedores e do lado humano [@diazferreyra2026, p. 57:9]. É um caso só. A lacuna lembra a do posto: as listas enxergam melhor o componente do que quem depende dele.

Voltando à máquina que escreve a lista: outro estudo de dezembro de 2026 viu modelos acharem ameaças válidas que a lista humana não tinha, com um terço delas genéricas [@isedu2026, p. 1]. As duas leituras se encaixam. Use a máquina como a **segunda equipe**, depois que a sua escreveu a dela, e corte tudo o que serviria para qualquer empresa.

## Três perguntas abertas e como investigar cada uma
**A sessão muda o produto?** O projeto da seção anterior começa por aí. *Mudaria a conclusão:* desenhos corrigidos iguais nos dois grupos.

**Que mistura de pessoas acha mais?** A teoria diz que variedade vale mais que número, e nenhum estudo que lemos mediu a semelhança entre equipes. *Método:* mesma tarefa para pares iguais (duas pessoas que desenvolvem) e pares mistos (uma desenvolve, uma atende). *Dado:* coincidência entre listas. *Ameaça:* quem atende conhece o caso, e não o método. *Mudaria a conclusão:* pares mistos com a mesma sobreposição dos pares iguais.

**Quanto vive uma suposição?** *Método:* pegar folhas de dois anos atrás e conferir, uma a uma, as suposições que excluíram ameaças. *Dado:* fração que deixou de ser verdade, e quanto tempo levou. *Ameaça:* só organizações cuidadosas guardam folhas. *Mudaria a conclusão:* suposições que duram mais que o sistema. A Biblioteca Britânica sugere o oposto, em um caso só.

## Leve isto para a segunda-feira
1. Escolha **um** fluxo com dado de saúde, dinheiro ou criança. Desenhe o que roda hoje, com quem opera.
2. Faça a ronda em uma hora. Uma frase completa por linha, com o dano e a suposição.
3. Peça a mesma lista a alguém que atende o público, sem mostrar a sua. Conte as coincidências.
4. Antes de discutir nota, tire do desenho o que der para tirar.
5. Ao lado de cada aceite, escreva quem sofre e o que faria você voltar antes da data.
6. Abra o livro de ocorrências. A folha explica o último incidente?

## Quando não vale a pena
Se o sistema tem falha conhecida sem correção, corrija primeiro: não falta imaginação, falta braço. Se o fluxo é uma página pública sem dado e sem entrada, dez minutos são suficientes. Se ninguém com poder de mudar o desenho está na sala, a sessão produz frustração. E se o produto põe vidas em jogo, esta aula é o começo: há normas próprias, e profissionais habilitados que respondem por elas.

O nome que se dá ao que foi perdido em cada ameaça, e o que acontece quando proteger uma coisa estraga outra, é a aula seguinte: [aula:cia].
