# ideia
## Quatro palavras que a ata trata como uma só
A primeira passada usou dois termos, apetite e tolerância. Quem lê os documentos oficiais encontra mais dois. O Conselho de Estabilidade Financeira, conhecido pela sigla FSB, reúne autoridades financeiras de vários países. Em 2013 ele publicou princípios para bancos e abriu o texto com uma confissão: os termos variam entre países e até dentro da mesma instituição. Por isso fixou um vocabulário [@fsb2013, p. 2-3].

| Palavra | Pergunta que ela responde | Nas cópias de segurança do Alameda |
|---|---|---|
| Capacidade | Quanto aguentamos antes de quebrar uma obrigação? | Depois de certo número de horas sem dados, o banco não consegue refazer os extratos |
| Apetite | Quanto queremos aceitar para chegar aonde vamos? | Quase nada em guarda de dados |
| Limite | Que número cada área não pode passar? | 24 horas por sistema |
| Perfil | Quanto estamos correndo hoje? | 6, 20, 30 e 70 horas |

As quatro têm naturezas diferentes. A capacidade é um **fato** sobre a organização, embora difícil de medir. O apetite é uma **escolha**. O limite é uma **tradução** da escolha para um lugar. O perfil é uma **medida**. A maior parte das discussões sobre apetite mistura escolha com fato: alguém defende o que o banco *quer* usando o que o banco *aguenta*, ou o contrário.

O FSB põe o apetite dentro da capacidade [@fsb2013, p. 3]. A distância entre os dois é a folga. Uma organização sem folga descobre o seu verdadeiro teto no dia do acidente.

```svg alt="Quatro caixas empilhadas: capacidade, um fato; apetite, uma escolha; limite, uma tradução; perfil, uma medida" legenda="Leia de cima para baixo. Só a segunda caixa se decide por vontade. A última se compara com a terceira toda quarta-feira."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="14" y="14" width="244" height="54" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="136" y="36" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">capacidade</text><text x="136" y="57" font-size="15" text-anchor="middle" fill="#b9c5d2">96 h: extratos não se refazem</text><text x="272" y="46" font-size="15" text-anchor="start" fill="#e6edf3">um fato</text><path d="M136 68V76" stroke="#94a3b8" stroke-width="2.5"/><rect x="14" y="78" width="244" height="54" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="136" y="100" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">apetite da casa</text><text x="136" y="121" font-size="15" text-anchor="middle" fill="#b9c5d2">perder quase nada</text><text x="272" y="110" font-size="15" text-anchor="start" fill="#e6edf3">uma escolha</text><path d="M136 132V140" stroke="#94a3b8" stroke-width="2.5"/><rect x="14" y="142" width="244" height="54" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="136" y="164" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">limite por sistema</text><text x="136" y="185" font-size="15" text-anchor="middle" fill="#b9c5d2">24 h</text><text x="272" y="174" font-size="15" text-anchor="start" fill="#e6edf3">uma tradução</text><path d="M136 196V204" stroke="#94a3b8" stroke-width="2.5"/><rect x="14" y="206" width="244" height="54" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="136" y="228" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">perfil de hoje</text><text x="136" y="249" font-size="15" text-anchor="middle" fill="#b9c5d2">cartões 6 h, cobrança 70 h</text><text x="272" y="238" font-size="15" text-anchor="start" fill="#e6edf3">uma medida</text><text x="200" y="286" font-size="15" text-anchor="middle" fill="#a9b7c6">Os números são inventados.</text></svg>
```

Repare no que falta na lista. O FSB escreve em nota que apetite, tolerância e limite são usados com sentidos um pouco diferentes por autores diferentes, e que preferiu ficar com dois, apetite e limite [@fsb2013, p. 3]. A palavra **tolerância**, a mais repetida em reuniões, foi deixada de fora por ser ambígua demais.

::: definicao Os termos, nesta aula
**Apetite** é a escolha, feita por quem responde pela organização, de quanto e que tipo de risco aceitar para alcançar um objetivo. **Tolerância** é essa escolha escrita como um número e uma regra de medida, para um caso. **Capacidade** é o ponto em que uma obrigação deixa de ser cumprida, queira a organização ou não. **Perfil** é o risco que existe hoje.
:::

## A palavra tolerância muda de sentido entre guias
Um exemplo do NIST, o instituto de padrões dos Estados Unidos, deixa o par bem claro. Apetite: o correio eletrônico estará disponível durante a grande maioria do dia. Tolerância: o correio não ficará parado por mais de cinco minutos no horário principal [@nist8286, p. 7]. A segunda frase é mais estreita, e dá para saber se foi cumprida.

O mesmo documento guarda três sentidos na mesma página. No geral, tolerância é a disposição de carregar o risco que sobrou depois da resposta. Para órgãos federais, é a variação aceitável de desempenho em torno de um objetivo. E um guia anterior do próprio instituto usava uma palavra só para as duas ideias [@nist8286, p. 7].

Existe um quarto uso, com efeito oposto. Marshall, Ojiako e Chipulu, três pesquisadores de gestão, registram que o instituto britânico de gestores de risco tratou tolerância como **o que a organização pode perder** [@marshall2019, p. 14]. Isso é quase a capacidade do FSB. Nessa leitura, a tolerância fica *acima* do apetite. Na leitura do NIST, ela é um recorte *dentro* dele.

E existe um quinto, nascido nas regras sobre serviços que não podem parar. O supervisor bancário britânico exige, em texto publicado em março de 2021, que cada serviço importante tenha uma **tolerância a impacto**: o máximo de interrupção suportável, medido em tempo. Ela fica no ponto a partir do qual a firma, ou o sistema financeiro, correria perigo. E vem com uma instrução que inverte o hábito: suponha que a interrupção **vai** acontecer e não leve em conta a causa nem a probabilidade [@pra2022, itens 3.1 a 3.5]. O Comitê de Basileia, no mesmo mês, chamou de tolerância à interrupção o tanto que o banco **está disposto a aceitar** em cenários graves e plausíveis [@bcbs2021, p. 3]. Um texto fala do que se suporta, e o outro, do que se aceita.

Para as cópias do Alameda, as duas perguntas dão números diferentes. "Com que frequência aceitamos passar de 24 horas?" é apetite, e depende da chance. "Se a folha sumir hoje, em quantas horas alguém fica sem salário?" é impacto, e a chance não entra na conta. Uma exceção mexe na primeira resposta e nunca na segunda. Por isso o pedido precisa trazer as duas. A leitura é da aula.

O engano prático é grave. Se a diretora entende "tolerância de 24 horas" como o ponto em que o banco quebra, ela acha que 23 horas é viver no fio. Se a equipe entende como meta de rotina, acha que 23 horas é normal. As duas leem o mesmo painel e vão dormir com temores diferentes.

No setor público brasileiro a definição é curta. A instrução conjunta de 2016 do então Ministério do Planejamento e da Controladoria-Geral da União chama de apetite o nível de risco que a organização está disposta a aceitar [@incgu2016, p. 1]. Nada diz ali sobre medida, prazo ou exceção.

Nem os guias ficam parados. O governo britânico publicou uma nota própria sobre apetite em 2020, trocou o texto em 2021 e a retirou da página oficial em 29 de julho de 2026, com outros três documentos, por estarem desatualizados [@orangepagina2026]. Muita política interna no mundo ainda copia as palavras daquela nota. A saída é escrever a definição ao lado do número, e não confiar que a palavra a carregue.

## Uma empresa pode ter apetite?
A palavra é uma metáfora, e uma metáfora empurra o pensamento. Marshall e colegas apontam um erro de categoria: apetite se tem por uma recompensa, e risco não é a recompensa. É o que se paga, ou se corre, para chegar a ela. Quando alguém lê "nosso apetite deve subir", pode acabar procurando risco, como se ele valesse por si [@marshall2019, p. 4-5].

Teste no caso da aula. Ninguém no Banco Alameda tem fome de perder dados. O que existe é vontade de não gastar com cópia a cada hora, de não parar o sistema à noite, de lançar um produto antes. O risco é a sombra dessas vontades. Uma declaração de apetite honesta nomeia as duas metades: **aceitamos perder até 24 horas de registros para não pagar cópia contínua em sistemas que podem ser refeitos**. Tire a segunda metade e ninguém saberá quando a escolha deixou de valer a pena.

Michael Power, professor de contabilidade em Londres, foi mais duro. No resumo de um ensaio de 2009, ele liga uma noção empobrecida de apetite ao fracasso intelectual por trás da crise financeira. Propõe vê-la como consequência de um processo vivo da organização, que envolve valores tanto quanto medidas [@power2009]. Terje Aven, pesquisador norueguês de análise de risco, reconhece que há quem prefira dispensar o termo. Defende que, bem interpretado, ele tem papel na gestão, e que algumas perspectivas de risco o sustentam e outras não [@aven2013]. Dos dois textos lemos só o resumo.

A psicologia da decisão traz um dado incômodo para os três. James March e Zur Shapira reviram estudos com executivos e encontraram pessoas pouco sensíveis às estimativas de probabilidade, muito atentas às metas de desempenho e convencidas de que correr risco e apostar são coisas distintas [@march1987]. Também aqui a leitura foi do resumo. Se for assim, a frase "apetite moderado" chega a uma cabeça que está olhando para a meta do trimestre.

::: debate Termostato ou conversa
**Termostato.** O apetite é um ponto fixado em cima. Sensores medem o perfil, e o sistema corrige. Serve bem quando a medida é boa e o risco é conhecido: idade de uma cópia, valor emprestado a um só cliente.

**Conversa.** O apetite é o resultado provisório de uma negociação sobre o que vale proteger. Serve quando a medida é fraca: reputação, conduta, dano a pessoas.

A posição desta aula é que a escolha se faz risco por risco. O erro caro é usar o termostato onde não há termômetro, e usar a conversa onde o número está na tela há 70 horas.
:::

## O que é uma exceção, e o que só se parece com uma
O dia a dia chama de exceção coisas que pedem respostas diferentes.

| Situação | O que aconteceu | Quem precisa agir |
|---|---|---|
| Violação | O limite foi passado e ninguém decidiu | Quem opera, hoje |
| Exceção | O limite foi passado por decisão, com medida, dono e fim | O dono, até a data |
| Margem prevista | A própria regra já permite um tanto de falha | Ninguém, enquanto couber. É o caso do orçamento de erro, em [aula:slo] |
| Desvio técnico registrado | O projeto foge do padrão da casa, com motivo e prazo | A equipe. Assunto de [aula:dividaregistro] |
| Aceitação permanente | A casa decide viver com o risco | Quem tem alçada, e a regra muda no papel. Ver [aula:alcada] |
| Experimento autorizado | Regras suspensas para aprender, com grupo e duração | Quem autorizou |
| Obrigação legal descumprida | Uma lei foi contrariada | Não há exceção interna que resolva |

A última linha é a mais importante. Uma organização só pode abrir exceção para regra que é dela.

::: definicao Exceção, nesta aula
Uma autorização **para um caso**, dada **por quem pode dar**, que permite ficar fora de um limite **por um tempo**, **sob condições** que reduzem o dano, e que **perde a validade sozinha**. Se faltar o caso, é mudança de regra. Se faltar a autoridade, é violação. Se faltar o tempo, é mudança de regra escondida. Se faltarem as condições, é resignação.
:::

## A data final muda quem precisa se mexer
Por que a data importa tanto, se uma exceção eterna também pode ser cancelada a qualquer momento? A resposta mais clara veio do direito. Jacob Gersen estudou leis temporárias, as que trazem no próprio texto o dia em que perdem a validade. Entre a lei temporária e a permanente, diz ele, a única diferença formal é a **regra padrão**: o que acontece se ninguém fizer nada. A permanente continua. A temporária acaba [@gersen2007, p. 247 e 261].

Parece pouco. Só que agir custa: reunir gente, convencer, votar. Com esse custo, o lado que precisa se mexer costuma perder. Uma exceção com data obriga *quem a quer* a voltar e pedir. Uma exceção sem data obriga *quem a teme* a achar o assunto, juntar provas e enfrentar o que já virou costume.

Gersen vai buscar a ideia em Alexander Hamilton, que defendeu, nos debates sobre a Constituição americana, o limite de dois anos para o dinheiro do exército. O prazo forçaria os legisladores a deliberar de novo e daria a quem discorda uma ocasião para falar [@gersen2007, p. 251]. São os dois serviços que a data de 30 de abril presta à folha de pagamento.

O próprio Gersen avisa que a tese de Hamilton é plausível e não está provada. O prazo também pode relaxar o exame na entrada, porque "é só por um tempo", e o exame na renovação, porque "já aprovamos antes" [@gersen2007, p. 252].

O Brasil tem um exemplo escrito na Constituição. Em 1996, uma emenda permitiu criar uma contribuição **provisória** sobre movimentação financeira, a CPMF, cobrada por no máximo dois anos. Em 1999, outra a prorrogou por 36 meses. Em 2002, o prazo foi a 31 de dezembro de 2004. Em 2003, a 31 de dezembro de 2007 [@adct, arts. 74, 75, 84 e 90]. A palavra provisória nunca saiu do nome. Esta aula não julga o tributo. O que interessa é a forma: o prazo não impediu que dois anos virassem cerca de dez, e **obrigou o país a votar a cada vez**. O texto em vigor não traz prorrogação depois dessa data.

A lei brasileira também tem a exceção bem desenhada. A Lei Complementar 182, de 2021, deixa um regulador suspender normas suas para um grupo de empresas testar algo novo, com autorização temporária. O órgão precisa definir antes como escolhe quem entra, a duração e o alcance da suspensão e quais normas ficam suspensas [@lc182, arts. 2º e 11]. São caso, tempo e condição, na ordem da nossa definição. E ele só pode afastar norma **da própria competência**.

# imagine
## O que a viagem de barco acerta e o que ela esconde
A cena acerta em três pontos. O apetite vem antes da tabela de ventos: a família decidiu *que gosta de mar*, e só depois discutiu números. O limite foi combinado em terra, com calma, e não no cais com o parente esperando. E a exceção tem um corpo: uma pessoa, um colete, um rádio, uma hora.

Ela engana em quatro.

**O mar avisa, e muitos riscos não.** O vento se sente no rosto. A cobrança do Banco Alameda ficou 70 horas sem cópia, e nada na tela dos clientes mudou. Onde o risco não dói, o limite só existe se alguém o medir.

**Quem decide está no barco.** O tio aceita um risco sobre o próprio corpo. Na folha de pagamento, Rute assina, e quem pode ficar sem salário é outra pessoa. Quando quem aceita e quem sofre são gente diferente, a assinatura vale menos como consentimento, e a proteção precisa valer mais.

**Há um tio só.** Uma família abre uma exceção por ano. Um banco abre quatro por mês, e elas se encontram: o mesmo fornecedor atrasado segura três ao mesmo tempo. O perigo das exceções está na soma, e ninguém vê a soma do cais.

**O relógio é público.** Às 16h, a família inteira olha para o mar. Em uma empresa, a hora da volta fica em um campo de um sistema. Se ninguém for avisado, a data passa em silêncio, e o silêncio tem a mesma cara do sucesso.

Uma imagem melhor para a renovação é a do **remédio com receita**. O remédio pode ser bom, e ainda assim a receita vence. Quem precisa continuar volta ao consultório, conta como passou e é examinado de novo. O vencimento é o que garante a consulta.

# preveja
## Cada semana sem desastre parece uma prova
Volte à folha de pagamento. Ela passa 30 horas sem cópia e nada acontece. Na semana seguinte, nada acontece de novo. Em abril, alguém dirá com sinceridade: "está assim há semanas e nunca deu problema". O que essa frase vale?

Robin Dillon, Catherine Tinsley e Edward Rogers montaram um teste para uma versão dela. Escreveram o caso de uma missão espacial conduzida por um gestor chamado Chris, inspirado em dois projetos da Nasa. Chris pula uma revisão por falta de tempo e deixa de investigar um problema pouco provável. O texto era igual até o fim, que tinha três versões: tudo dá certo; o defeito aparece e só não destrói a missão por sorte; o defeito destrói a missão. Leram o caso 24 gestores da Nasa, 95 estudantes de MBA e um grupo de graduação, e deram notas de 1 a 7 [@dillon2006, p. 11-14].

| Fim da história | Nota média para a decisão de Chris |
|---|---|
| Deu certo | 4,7 |
| Escapou por sorte | 4,4 |
| Fracassou | 3,8 |

As decisões eram as mesmas. Quem escapou por sorte recebeu nota parecida com a de quem acertou, sem diferença estatística, e melhor que a de quem fracassou [@dillon2006, p. 16-17]. O padrão se repetiu entre gestores experientes e estudantes [@dillon2006, p. 15]. É um texto de conferência, com um caso só e notas em papel, e não uma decisão com consequência. Dois anos depois, as duas primeiras autoras publicaram experimentos em que saber de um quase acidente levava as pessoas à escolha *mais* arriscada, porque o risco parecia menor [@dillon2008]. Desse segundo lemos o resumo.

Agora a conta. Se em $n$ períodos independentes não houve falha, qual é a maior chance por período que ainda combina com o que se viu? Com 95% de confiança, ela é $1 - 0{,}05^{1/n}$.

| Períodos sem falha | Chance de falha por período ainda compatível |
|---|---|
| 3 | até 63% |
| 6 | até 39% |
| 12 | até 22% |
| 52 | até 5,6% |

Doze noites tranquilas combinam com um risco de uma falha a cada cinco noites. A experiência só fala alto quando é longa. A dedução dessa fórmula está em [aula:risco]. Aqui importa o uso: **"nunca deu problema" é um argumento de renovação que quase nunca tem o tamanho que parece ter**.

## Ninguém vigia o que nasceu para durar pouco
Peça a alguém para prever quanto dura uma solução provisória. A resposta costuma ser o prazo escrito nela. Programadores deixam um rastro que permite conferir: comentários no código em que admitem um remendo, do tipo "arrumar depois". Eles são uma exceção com confissão e sem data.

Jiakun Liu e colegas seguiram esses comentários em sete projetos abertos de aprendizado de máquina. Cerca de 67% tinham sido removidos. Entre os removidos, metade saiu em prazos que iam de 9 a 95 dias, conforme o projeto. Um estudo anterior, citado por eles, havia achado 74% de remoção e medianas de 18 a 173 dias em outros programas [@liu2021, p. 36].

Leia os números dos dois lados. O provisório *pode* acabar rápido, e em muitos casos acaba. E cerca de um em cada três, ou um em cada quatro, continuava lá quando os pesquisadores olharam. A mediana dos removidos esconde os que ficaram: um relatório que diz "nossas exceções duram 40 dias em média" pode estar contando só as que terminaram.

::: limite O que esse dado não prova
Um comentário no código não é uma exceção de risco. Remover o texto também não garante que o defeito foi corrigido. Usamos o estudo por falta de coisa melhor: não encontramos, nesta busca, uma pesquisa aberta que seguisse exceções de risco de empresas do pedido ao encerramento. O problema volta em "Para lembrar".
:::

Há um jeito de prever melhor, e ele dispensa psicologia. Em vez de perguntar "quanto tempo *esta* vai durar?", olhe as dez exceções anteriores da mesma casa e conte quantas acabaram na primeira data. Se foram três, a chance honesta desta aqui começa em 30%, por mais convincente que seja o plano. O nome técnico é classe de referência, e o tema tem aula própria, em [aula:previsao].

## Quem se desvia costuma ter boas razões
A terceira previsão errada é sobre as pessoas. Imagina-se que o limite é furado por gente descuidada. John Banja, que pesquisa ética em saúde na Universidade Emory, reuniu as justificativas que aparecem quando equipes de hospital abandonam uma regra: a regra é boba e atrasa; a pessoa não sabia dela ou não entendeu para que serve; o próprio trabalho atrapalha o cumprimento; estou quebrando a regra pelo bem do paciente; a regra não vale para mim, podem confiar; e quem viu tem medo de falar [@banja2010].

O nome do fenômeno é **normalização do desvio**. Ele vem da socióloga Diane Vaughan, que estudou a Nasa. O desvio repetido deixa de ser visto como desvio. Quem chega depois aprende o desvio como se fosse a regra.

Compare com a reunião de quarta-feira. Ninguém ali quis perder dados. Alguém sugeriu 72 horas para resolver um problema de todos. O texto de Banja é uma síntese com exemplos, e não um estudo que conte frequências. Serve como lista do que escutar: quando uma dessas frases aparecer em um pedido de renovação, a conversa saiu do risco e foi para o costume.

# rodar
## A chance de renovar decide mais que o prazo
A Rute recebeu 51 dias. O arquivo recebeu 90, e depois 90, e depois 90. O prazo escrito em cada papel diz pouco sobre a vida da exceção. O que decide é a facilidade de renovar.

Chame de $T$ o prazo e de $r$ a chance de renovação a cada vencimento, igual em todas as vezes. A exceção vive o primeiro período com certeza, o segundo com chance $r$, o terceiro com chance $r^2$. A vida média é a soma:

$$ T(1 + r + r^2 + \cdots) = \frac{T}{1-r} $$

Com $r = 80\%$ e prazo de 90 dias, a média é de 450 dias. **O papel diz três meses, e a vida diz quinze.** Se a regra permite no máximo uma renovação, a soma para no segundo termo: $T(1+r)$, ou 162 dias. O programa compara as duas casas. Nele entram quatro exceções novas por mês, e os números são inventados.

```python rodar
def vida(prazo, renova, maximo):
    chance, meses, fila = 1.0, 0.0, []
    for n in range(maximo):
        meses += chance * prazo
        fila.append(chance)
        chance *= renova
    return meses, fila


def longa(prazo, renova, maximo, corte):
    n = 0
    while n < maximo and (n + 1) * prazo <= corte:
        n += 1
    return 0.0 if n >= maximo else renova**n


print("renova  teto  dura (dias)  passa de 180  abertas")
for renova in (0.0, 0.5, 0.8, 0.9):
    for teto in (2, 200):
        dias, _ = vida(90, renova, teto)
        p = longa(90, renova, teto, 180)
        nome = "2" if teto == 2 else "sem"
        abertas = 4 * dias / 30
        print(f"{renova:6.0%}  {nome:>4}  {dias:11.0f}  {p:12.0%}  {abertas:7.0f}")
```

Leia a última coluna. Ela usa a lei de Little, explicada em [aula:littleproc]: o que está aberto é o que entra por mês vezes o tempo que fica. Com 80% de renovação e sem teto, a casa convive com 60 exceções ao mesmo tempo. Com teto de uma renovação, são 22. **A entrada é a mesma, quatro por mês.** A equipe que reclama de "exceções demais" costuma tentar aprovar menos. O número mostra outra alavanca, a saída.

O modelo supõe que $r$ não muda. Na vida, ele tende a subir: quem já renovou duas vezes tem mais costume e menos vergonha. Ou desce, quando a correção está quase pronta. Meça antes de acreditar. A conta pede dois números que quase toda casa tem e poucas olham: quantas venceram neste ano, e quantas dessas foram renovadas.

## Dez riscos pequenos fazem um grande
Cada exceção foi aprovada olhando para si mesma. Suponha que cada uma tenha 2% de chance de causar um dano sério em um mês. Parece pouco. Com dez abertas, e se uma não influencia a outra, a chance de pelo menos um dano no mês é $1 - 0{,}98^{10} \approx 18\%$. Em três meses, $1 - 0{,}98^{30} \approx 45\%$.

Ninguém aprovou 45%. Aprovaram dez vezes 2%.

A conta também anda ao contrário. Se a diretoria aceita no máximo 5% ao mês, somando tudo, quantas exceções de 2% cabem? É preciso que $0{,}98^n \ge 0{,}95$, e isso dá $n \le 2{,}5$. Cabem **duas**. O apetite, dito em voz alta como "5% ao mês", virou um número de vagas.

A independência é a suposição que mais engana. Imagine que as dez dependam do mesmo fornecedor atrasado. Se ele quebrar, as dez falham juntas. A chance de *algum* dano cai, talvez para perto de 2%. O tamanho do dano, em troca, é dez vezes maior. Para cada lista de exceções, faça uma pergunta que a aprovação caso a caso nunca faz: **o que derrubaria várias delas no mesmo dia?** O tema dos riscos que caem juntos continua em [aula:registrorisco].

## Tempo fora não mede tudo: conte também a distância
Qual exceção pesa mais, a da folha, com 51 dias, ou a da cobrança, com sete? Pela data, a da folha. Falta a segunda medida: *quanto* cada uma fica além do limite.

A folha chega a 30 horas e o limite é 24. São 6 horas de excesso, no pior momento do dia. Em 51 dias, $6 \times 51 = 306$ horas-dia.

A cobrança está parada em 70 e piora a cada hora. O excesso começa em 46 e, em sete dias, chega a 214. A média é 130. Em sete dias, $130 \times 7 = 910$ horas-dia.

```svg alt="Gráfico de área: a cobrança forma uma torre estreita de 46 a 214 horas em 7 dias, e a folha, uma faixa baixa de 6 horas por 51 dias" legenda="Compare as áreas, e não as larguras. A exceção mais curta no calendário é três vezes maior."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M50 230H384M50 230V34" stroke="#94a3b8" stroke-width="2"/><rect x="50.0" y="224.9" width="326.4" height="5.1" fill="#c084fc"/><path d="M50.0 230.0V190.9L94.8 48.1V230.0z" fill="#fb8b8b" fill-opacity=".85"/><text x="108" y="70" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">cobrança: 7 dias</text><text x="108" y="92" font-size="15" text-anchor="start" fill="#e6edf3">910 horas-dia</text><text x="376" y="190" font-size="16" text-anchor="end" fill="#c084fc" font-weight="700">folha: 51 dias</text><text x="376" y="212" font-size="15" text-anchor="end" fill="#e6edf3">306 horas-dia</text><text x="54" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">horas além do limite de 24</text><text x="42" y="54.099999999999994" font-size="15" text-anchor="end" fill="#a9b7c6">214</text><text x="42" y="195.9" font-size="15" text-anchor="end" fill="#a9b7c6">46</text><text x="94.80000000000001" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><text x="376.40000000000003" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">51</text><text x="210" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">dias de exceção</text></svg>
```

**A exceção curta pesa três vezes a longa.** Por isso a opção "sete dias" do comitê era honesta só para quem viu as 238 horas. Uma exceção bem escrita tem dois limites: até quando, e até quanto. Se a idade da cópia da folha passar de 36 horas, por exemplo, a autorização cai naquele dia, com abril ainda longe.

A unidade horas-dia é desta aula. Ela trata uma hora a mais como igualmente ruim em qualquer ponto, o que é falso quando existe um precipício: no dia em que a cópia fica mais velha que o último dado que se consegue refazer à mão, o dano salta. Se a sua casa sabe onde está esse ponto, ele vale mais que a área.

## Onde pintar a faixa amarela
O Alameda avisa às 12 horas e para às 24. De onde saiu o 12? Na maioria das casas, da metade. Há um jeito melhor.

O aviso serve para dar tempo. Então comece pelo tempo que a correção leva e ande para trás. Se a medida piora a uma velocidade $v$ e consertar leva um tempo $t$, o aviso precisa tocar em

$$ A = L - v\,t - m $$

com $L$ o limite e $m$ uma folga para o balanço normal da medida. A cópia de seguros está em 20 horas. Suponha que a demora cresça 2 horas por semana e que o conserto leve três semanas. Sem folga, o aviso deveria tocar em $24 - 6 = 18$ horas. Com 2 horas de folga, em 16. Seguros já passou dos dois. O "ainda cabe no limite" da reunião estava certo como estado e errado como sossego: **duas semanas até o limite, três para consertar**.

A fórmula é a mesma do ponto de reposição de um estoque: pede-se arroz antes de acabar, conforme o consumo e a demora da entrega. Ela mostra dois erros. Amarelo perto demais do vermelho avisa quando já não adianta. Amarelo largo demais acende todo dia, e ninguém mais olha.

## A medida provisória também falha, e em silêncio
A exceção da Rute se apoia em uma cópia feita à mão nas noites de pagamento. Quem garante que ela funciona? Uma cópia que falha não avisa. A data de revisão, 7 de abril, existe para isso, e dá para calcular o que ela compra.

Suponha que a medida provisória tenha 5% de chance de parar em cada semana, sem ninguém notar, e que só seja conferida de $\tau$ em $\tau$ semanas. Com $\lambda$ no lugar dessa taxa, a parte do tempo sem proteção é

$$ 1 - \frac{1 - e^{-\lambda \tau}}{\lambda \tau} \approx \frac{\lambda \tau}{2} $$

| Conferência | Tempo desprotegido, em média |
|---|---|
| Toda semana | 2,5% |
| A cada duas semanas | 4,8% |
| Uma vez, depois de sete semanas | 15,6% |

A aproximação diz tudo: em média, a falha é descoberta no meio do intervalo. **Uma única revisão perto do fim protege pouco.** Prefira conferências curtas da medida provisória e uma revisão da exceção. São duas perguntas: "a cópia de ontem abriu?" e "ainda precisamos disto?".

## A reunião, agora com cinco colunas
Com o que foi visto, a folha de quarta-feira ganha três perguntas novas e continua cabendo em uma tela.

| Sistema | Hoje | Velocidade | Dias até o limite | Exceção |
|---|---|---|---|---|
| Cartões | 6 h | parada | sem previsão | não |
| Seguros | 20 h | +2 h por semana | 14 | não, e o conserto leva 21 |
| Folha | 30 h | parada | passou | Rute, até 30/4, teto de 36 h |
| Cobrança | 70 h | +24 h por dia | passou | não |

Na versão antiga, seguros era um aviso. Nesta, é o segundo item da pauta. A regra continua igual. Mudou o que se pergunta ao número.

# linhas
## A regra brasileira espera exceções e pede rastro
Bancos e outras instituições alcançadas pela Resolução 4.557 do Conselho Monetário Nacional têm de escrever o apetite em um documento próprio, a Declaração de Apetite por Riscos, conhecida pela sigla inglesa RAS. A redação foi conferida no site do Banco Central em 28 de dezembro de 2026. Quatro dispositivos conversam direto com a folha de quarta-feira.

| Dispositivo | O que pede | O que muda na prática |
|---|---|---|
| Art. 5º, § 1º | Considerar tipos e níveis de risco, a capacidade de gerir, os objetivos e as condições de competição e de regulação | Apetite sem a capacidade de **gerir** é desejo. Quem não mede a idade da cópia não pode dizer que aceita 24 horas |
| Art. 7º, II | Processos para rastrear e relatar a tempo as exceções a políticas, limites e níveis de apetite | A exceção da Rute precisa aparecer em algum relato |
| Art. 7º, § 1º, I | Que as políticas prevejam as autorizações necessárias e a ação da diretoria e, quando couber, do conselho | A regra da exceção se escreve **antes** do primeiro pedido |
| Art. 48, I e VI | Ao conselho de administração cabe fixar e revisar os níveis de apetite e, quando necessário, autorizar exceções | O topo escolhe o apetite e responde também pelos furos |

A norma trata a exceção como parte normal da vida de um banco [@cmn4557, arts. 5º, 7º e 48]. Ela não a proíbe nem finge que não existe. Nos trechos que lemos, também não exige data final para cada exceção. Ela pede rastreamento, relato a tempo e ação apropriada. **O prazo, o teto e a contagem de renovações são desenho da casa.** É aí que a aula trabalha.

O FSB acrescenta dois cuidados que servem a qualquer organização. Um limite não deve nascer só da comparação com concorrentes, nem repetir por comodidade o mínimo do regulador [@fsb2013, p. 7]. E o conselho não deve *carimbar* o que recebeu: quem aprova a declaração tende a entendê-la melhor do que quem a recebe para ciência [@fsb2013, p. 8].

::: limite Isto não é parecer
A resolução tem regras por porte e tipo de instituição, e foi alterada várias vezes. Antes de aplicar, leia o texto vigente com o jurídico e a área de riscos da sua casa.
:::

## A aviação escreveu a exceção que a informática ainda procura
Um avião comercial voa com peças quebradas. Não todas, nem de qualquer jeito. Existe a **lista de equipamentos mínimos**, a MEL, que diz item por item o que pode estar parado, por quanto tempo e sob quais condições. É um sistema de exceções maduro, e a agência brasileira, a ANAC, o descreve em uma [instrução pública](https://www.anac.gov.br/assuntos/legislacao/legislacao-1/boletim-de-pessoal/2021/35/anexo-ii-is-no-91-012-revisao-a).

Lemos a Revisão A, em vigor desde 1º de outubro de 2021. Um modelo de documento da própria agência já cita uma Revisão C, de agosto de 2025, que não conseguimos abrir. Leia o que segue como lição de desenho, e não como a regra de hoje. Uma peça foi conferida em página atualizada em 18 de dezembro de 2026: a extensão continua a exigir aprovação prévia e individual, item por item [@anac91012].

Cada item recebe uma categoria com prazo de conserto. Na B são três dias corridos; na C, dez; na D, 120. Na A, o prazo vem escrito no próprio item [@anac91012, p. 14]. O gestor com pressa não escolhe o prazo: ele depende **do que quebrou**, e foi decidido antes, por quem projetou.

Em torno disso há seis regras que valem ouro fora do hangar.

1. **Renova-se uma vez, e por no máximo o mesmo prazo.** Só as categorias B e C admitem extensão. A e D não admitem [@anac91012, p. 35].
2. **Depois do vencimento, não há extensão.** Quem deixou passar a data conserta ou fica no chão. O pedido deve chegar, de preferência, três dias úteis antes [@anac91012, p. 35].
3. **Quem renova prova que tentou.** Se faltou peça, mostra o pedido de compra feito logo após a falha e a resposta do fornecedor. Se falhou o estoque, mostra também o que corrigiu no controle do estoque [@anac91012, p. 35-36].
4. **Defeito que volta não ganha prazo novo.** Se o item falha de novo em até 24 horas ou dois voos, o relógio conta desde a primeira falha [@anac91012, p. 34].
5. **A lista não soma por você.** Com vários itens parados, é preciso avaliar a relação entre eles e a carga sobre a tripulação, porque a lista não considerou isso [@anac91012, p. 33].
6. **Quem corre o risco pode recusar.** O piloto em comando decide se aceita voar, mesmo com tudo permitido pela lista [@anac91012, p. 33].

Ponha a cobrança do Alameda diante dessas regras. A regra 4 é a que mais dói: a equipe refaz a cópia, ela falha no dia seguinte e alguém abre um pedido *novo*, com sete dias *novos*. O painel mostra duas exceções curtas. A aviação mostraria uma só, vencida.

A regra 6 é a que mais falta. Em uma empresa, qual é o papel que pode dizer "com estes itens abertos, hoje não vai", sem pedir licença a quem fez a promessa ao cliente?

::: limite Onde a comparação para
A aviação tem peças padronizadas, fabricante que conhece cada falha, décadas de dados e fiscal. Uma equipe de tecnologia inventa sistemas únicos. Copiar os 120 dias seria tolice. Dá para copiar a **forma**: categorias escritas antes, uma renovação, prova de esforço, relógio que não zera, soma avaliada, direito de recusa.
:::

## Dificultar o pedido é o pior preço
Muitas casas combatem exceções com aborrecimento: formulário de doze telas, três comitês. A intenção é boa. Se pedir custa, só pede quem precisa. Um modelo pequeno mostra o que se ganha e o que se perde.

Chame de $b$ o benefício real de ficar fora do limite, para a casa, e de $h$ o dano esperado, também para a casa. A exceção vale a pena quando $b > h$. Só que quem pede enxerga um pouco mais de benefício do que existe, por causa da sua meta e do seu cliente. Chame esse extra de $k$. E chame de $c$ o esforço de pedir. Suponha que todo pedido seja aprovado. A pessoa pede quando $b + k - c > h$, ou seja, quando $b$ passa de

$$ b^* = h - k + c $$

Sem esforço nenhum, $c = 0$, e ela pede demais: entram os casos com $b$ entre $h-k$ e $h$. Com $c = k$, o corte fica exato: só pede quem deveria. Parece perfeito. Falta uma coisa: **o esforço também é custo**. As horas gastas no formulário não protegem ninguém. O ganho da casa, com $f$ a densidade e $F$ a distribuição de $b$, até um máximo $B$, é

$$ W(c) = \int_{b^*}^{B} (b - h - c)\, f(b)\, db $$

::: teorema Quando vale a pena dificultar
Aumentar um pouco o esforço melhora o resultado se, e somente se, $k \cdot \dfrac{f(b^*)}{1 - F(b^*)} > 1$.
:::

::: demonstracao
Derive $W$ em relação a $c$. O limite inferior $b^*$ cresce na mesma medida que $c$, então a derivada tem dois pedaços. O primeiro vem do limite: $-(b^* - h - c) f(b^*)$. Como $b^* - h - c = -k$, ele vale $k f(b^*)$. É o ganho de afastar os pedidos ruins da margem. O segundo vem de dentro da integral: $-\int_{b^*}^{B} f(b)\,db = -(1 - F(b^*))$. É o esforço extra de **todos** os que continuam pedindo. A soma é positiva exatamente quando $k f(b^*) > 1 - F(b^*)$. Divida por $1 - F(b^*)$, que é positivo enquanto alguém pede.
:::

Ponha números inventados, em milhares de reais. O benefício pode ser qualquer valor de 0 a 100, com a mesma chance. O dano é 60, e a pressa de quem pede vale 20.

```svg alt="Barras do ganho médio: saber tudo 8; conferir 7,2; pedir sem esforço 6; meio formulário 2,5; formulário exato 0; proibir 0" legenda="A barra de cima é o ideal inalcançável. O formulário que seleciona com perfeição empata com a proibição, porque gasta tudo o que ganha."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="140" y="39" font-size="15" text-anchor="end" fill="#e6edf3">saber tudo</text><rect x="150" y="22" width="200" height="24" rx="4" fill="#94a3b8"/><text x="358" y="40" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">8</text><text x="140" y="77" font-size="15" text-anchor="end" fill="#e6edf3">conferir</text><rect x="150" y="60" width="180" height="24" rx="4" fill="#34d399"/><text x="338.0" y="78" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">7,2</text><text x="140" y="115" font-size="15" text-anchor="end" fill="#e6edf3">sem esforço</text><rect x="150" y="98" width="150" height="24" rx="4" fill="#6aaeff"/><text x="308" y="116" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">6</text><text x="140" y="153" font-size="15" text-anchor="end" fill="#e6edf3">meio formulário</text><rect x="150" y="136" width="62" height="24" rx="4" fill="#facc15"/><text x="220.5" y="154" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">2,5</text><text x="140" y="191" font-size="15" text-anchor="end" fill="#e6edf3">formulário exato</text><rect x="150" y="174" width="3" height="24" rx="4" fill="#fb8b8b"/><text x="161" y="192" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">0</text><text x="140" y="229" font-size="15" text-anchor="end" fill="#e6edf3">proibir</text><rect x="150" y="212" width="3" height="24" rx="4" fill="#fb8b8b"/><text x="161" y="230" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">0</text><text x="200" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">ganho médio por caso, em milhares de reais</text></svg>
```

O formulário que filtra **perfeitamente**, $c = 20$, entrega resultado zero: tudo o que ele ganha em seleção, queima em trabalho. É igual a proibir toda exceção. O formulário pela metade, $c = 10$, rende 2,5. Deixar pedir sem esforço rende 6. E ter alguém que **confere** cada pedido, a um custo de 2 por pedido, rende 7,2, se todos souberem que o pedido ruim será negado.

Com essa distribuição, a curva $W$ é convexa: a segunda derivada é $f(b^*) > 0$. O melhor ponto está sempre em uma das pontas, liberar ou proibir, e nunca no meio-termo burocrático. Proibir ganha quando a pressa $k$ passa de 40, que é a distância entre o dano e o maior benefício possível. Se os benefícios tiverem cauda longa, com poucos casos enormes no meio de muitos pequenos, o meio-termo pode voltar a ser o melhor.

A lição para a segunda-feira cabe em uma frase. **Cobre de quem pede algo que reduza o dano ou que informe a decisão, e nada que só canse.** A cópia manual da Rute reduz o dano. O pedido de compra da aviação informa. A décima segunda tela não faz nem uma coisa nem outra. O modelo e os números são da aula.

## Por que às vezes o limite seco ganha
Se cada exceção pode ser boa, por que não dar liberdade e confiar no julgamento? Porque quem julga na hora está sob a tentação da hora. Os economistas têm um nome para isso, **compromisso contra flexibilidade**, e um resultado conhecido.

Manuel Amador, Iván Werning e George-Marios Angeletos estudaram alguém que sabe duas coisas sobre o próprio futuro: vai receber informação que hoje não tem, e vai ser tentado a gastar demais. O que vale combinar antes? Amarrar tudo joga fora a informação. Soltar tudo entrega a decisão à tentação. Eles mostram que a melhor combinação sempre trata os casos extremos em bloco: acima de certo ponto, todos recebem a mesma resposta, porque ali o pedido já não informa, só pressiona. E dão a condição exata em que **um limite simples, com liberdade total abaixo dele, é o melhor que se pode fazer** [@amador2006, p. 3-4, versão dos autores].

Marina Halac e Pierre Yared puseram a pergunta seguinte: e se ninguém consegue *impedir* a violação, e só pune depois? Sob uma condição sobre a distribuição dos choques, a melhor regra continua sendo um limite, com a maior punição possível para quem passar. Duas coisas mudam. O limite fica **mais folgado** do que seria com fiscalização perfeita. E, em choques muito grandes, violar e pagar faz parte do plano. Os autores comparam isso a uma regra com cláusula de escape que se usa em circunstância definida e custa caro depois [@halac2022, p. 2093-2096].

Os dois trabalhos falam de poupança e de contas públicas. A ponte para um banco é nossa, e carrega três conselhos.

- **Limite que se cumpre vale mais que limite bonito.** Se a sua casa não consegue fazer valer 12 horas, 24 cumpridas protegem mais.
- **A exceção tem de custar algo a quem a usa**, senão o limite é decoração. Pelo teorema acima, que o custo seja útil.
- **Punição máxima não se transporta.** No modelo, quem viola conhece o próprio motivo e responde por ele. Em uma equipe, punir a violação ensina a escondê-la. Este é o assunto de [aula:mamensageiro].

## Um limite da casa precisa ser dividido, e a divisão surpreende
A diretoria do Alameda diz: "aceitamos no máximo 5% de chance de perder dados de algum sistema neste ano". O banco tem 40 sistemas. Qual é o limite de cada um?

Muita gente responde 5%. Se cada sistema tiver 5%, com independência, a chance de *algum* falhar é $1 - 0{,}95^{40} \approx 87\%$. O apetite da casa foi estourado por 40 áreas obedientes.

::: teorema Repartir um limite
Para que a chance de ao menos uma falha entre $n$ sistemas independentes e iguais não passe de $P$, cada um precisa de $p \le 1 - (1-P)^{1/n}$.
:::

::: demonstracao
Nenhum falha com chance $(1-p)^n$. A exigência é $1 - (1-p)^n \le P$, isto é, $(1-p)^n \ge 1 - P$. As duas partes são positivas; tire a raiz de ordem $n$, que preserva a ordem, e isole $p$.
:::

Com $P = 5\%$ e $n = 40$, dá $p \le 0{,}13\%$, **quase quarenta vezes** menor que o número da diretoria. E a repartição igual raramente é a melhor. Proteger a folha custa uma quantia, e proteger a lista de ramais custa outra. Divida o total de modo que o próximo real gasto reduza o mesmo tanto de risco em todo lugar.

O FSB define limite justamente assim: a repartição do apetite total entre áreas, riscos e concentrações [@fsb2013, p. 3]. E avisa que os limites de cada área precisam considerar a interação entre riscos [@fsb2013, p. 6]. Uma lista de limites que ninguém somou não é a tradução do apetite. É uma coleção de números.

## Quando o limite é que está errado
Proteger o limite de um caso com pressa não é o mesmo que tratá-lo como sagrado. Limites nascem de palpite, envelhecem e às vezes estão errados desde o primeiro dia. O problema do Alameda era a **hora** e o **motivo** da proposta, e não a existência dela. Cinco perguntas separam uma revisão honesta de uma fuga.

1. A proposta nasceu quando *ninguém* estava fora do limite, ou veio junto com um vencimento?
2. Existe dado novo sobre o dano? Um teste de recuperação que mostrou que 30 horas se refazem em uma tarde é dado. "Está difícil cumprir" é dado sobre o custo, e também conta, mas responde a outra pergunta.
3. Quem propõe ganha com o limite novo? Pode propor. Outra pessoa decide.
4. O que muda para os sistemas que hoje cumprem? Foi a pergunta da Noa, e ela derrubou a ideia das 72 horas.
5. O limite pode *apertar* pelo mesmo caminho? Se as revisões só afrouxam, não são revisões.

A quinta é um teste que se faz com o arquivo. Liste as últimas dez mudanças de limite da casa. Se as dez foram para cima, a conclusão não depende de nenhuma delas.

## Cada campo da exceção impede uma frase
| Campo | A frase que ele impede |
|---|---|
| Regra e limite afetados | "Pensei que era outra coisa que estava liberada" |
| Caso, com nome e fronteira | "Já que a folha pode, a contabilidade também" |
| Motivo e custo de cumprir a regra hoje | "Sempre foi assim" |
| Quem pode ser atingido, e se foi avisado | "Ninguém reclamou" |
| Condição provisória, com quem a executa | "Achei que alguém fazia a cópia à mão" |
| Teto: o quanto, além do até quando | "Mas a data ainda não chegou" |
| Data final e o que acontece nela sozinho | "Ficou em branco, então vale" |
| O que falta para acabar, com data de cada passo | "Estamos vendo" |
| Contagem desde o **primeiro** pedido | "É um pedido novo" |
| Quem pediu, quem aprovou, quem responde | "Todo mundo sabia" |

A penúltima linha é a menos usada e a mais barata. Guarde a data do primeiro dia fora do limite, e não a do último papel.

O campo "o que acontece sozinho na data" merece decisão. Há três desenhos. No primeiro, a autorização acaba e o painel fica vermelho. No segundo, o sistema é bloqueado. No terceiro, o assunto sobe de nível. O segundo parece firme e pode ser cruel: bloquear a folha em 30 de abril pune quem espera o salário. Escolha pelo estrago que o próprio bloqueio causa.

# quebre
## Challenger: seis dispensas seguidas
O acidente do ônibus espacial Challenger, em 28 de janeiro de 1986, aparece em outras aulas por causa da reunião da véspera, em [aula:quemdecide]. Aqui interessa um mecanismo menos famoso, que rodou durante os seis meses anteriores. É a história de uma exceção.

Em meados de 1985, um voo voltou com sinais de que um anel de vedação principal tinha falhado em um dos bocais dos foguetes. O gestor do projeto dos foguetes, no centro Marshall, da Nasa, impôs uma **restrição de lançamento**. O nome é forte, e a definição interna também: enquanto o problema não fosse resolvido, ou não houvesse razão suficiente para crer que ele não ocorreria, ele contava como impedimento para voar [@rogers1986c6, p. 137].

Depois, o mesmo gestor **dispensou** a restrição em cada voo seguinte. Quem pôs o limite era quem o retirava [@rogers1986c6, p. 137-138]. Os níveis de comando acima dele não sabiam da restrição, nem do motivo, nem das seis dispensas consecutivas [@rogers1986c5, p. 84]. A norma interna exigia que soubessem [@rogers1986c6, p. 139].

O último voo traz um detalhe a mais. A empresa que fazia os foguetes havia pedido o encerramento do problema, e o sistema de registro o marcou como fechado, por engano. Assim, a dispensa daquele voo não deixou sequer uma assinatura [@rogers1986c6, p. 144]. A comissão concluiu que os responsáveis aceitaram um risco crescente porque, da última vez, tinham escapado [@rogers1986c6, p. 148]. Também escreveu que nada no sistema *obrigava* as dispensas a passar por todos os níveis [@rogers1986c5, p. 104].

Passe a régua desta aula. Havia limite, dono e registro. Faltaram quatro coisas: outra pessoa para autorizar, uma contagem que somasse as dispensas, uma condição que reduzisse o dano e uma data para o conserto. Um pedido por voo parecia rigor. Era uma renovação automática com seis assinaturas.

## Silicon Valley Bank: a régua mudou, e o risco ficou
Na reunião do Alameda, alguém propôs subir o limite para 72 horas. O Silicon Valley Bank, da Califórnia, fez uma versão refinada disso. O banco quebrou em março de 2023, e o Federal Reserve, que o supervisionava, publicou em abril um exame duro do banco **e de si mesmo**.

O banco media quanto o seu valor de longo prazo cairia se os juros subissem. Esse limite interno foi furado, com idas e vindas, desde 2017 [@fed2023, p. 3]. Em abril de 2022, em vez de reduzir o risco, a administração mudou uma suposição do modelo: passou a considerar que os depósitos ficariam por mais tempo no banco. A medida melhorou. Nada havia saído do balanço, escreve o relatório, e a suposição tinha pouco apoio [@fed2023, p. 63].

O alívio foi curto. Os juros continuaram a subir, e o limite foi furado outra vez [@fed2023, p. 63]. O relatório aponta ainda dois buracos que são assunto direto desta aula. A declaração de apetite aprovada pelo conselho trazia só a medida de lucro no curto prazo, e a medida furada **não fazia parte dela**. E a política não dizia o que relatar quando uma violação se arrastasse [@fed2023, p. 62].

A diferença entre as duas manobras merece atenção. Subir o limite deixa rastro: todos veem que 24 virou 72. Mudar a suposição mantém o 24 na parede e troca o relógio. Por isso, a regra da exceção precisa cobrir também **o jeito de medir**: mudança de método em medida que está fora do limite conta como pedido de exceção, e o painel mostra por um tempo os dois números, o antigo e o novo.

## JPMorgan: a exceção temporária que esperava uma régua nova
Em janeiro de 2012, uma carteira de derivativos do banco JPMorgan fez a perda possível em um dia passar do limite do banco inteiro. A investigação do Senado americano guardou os papéis, e eles mostram uma exceção que, no formato, parece exemplar.

Tinha número: de 125 para 140 milhões de dólares. Tinha data: 31 de janeiro. Tinha autoridade: foi aprovada no topo, por escrito. E tinha uma explicação: um modelo novo, prestes a ser aprovado, reduziria a medida [@psi2013, p. 365]. O modelo foi aprovado em 30 de janeiro e aplicado aos números do dia 27. A perda possível daquela área caiu de 132 para 66 milhões, com a mesma carteira [@psi2013, p. 25, 368].

Entre 1º de janeiro e 30 de abril, os limites e avisos daquela área foram ultrapassados mais de 330 vezes. Um deles foi excedido em mais de 1.000% em abril [@psi2013, p. 337]. O banco explicou que os limites serviam de alerta para iniciar uma conversa, e não de barreira [@psi2013, p. 344]. As perdas do ano somaram 6,2 bilhões de dólares [@psi2013, p. 8].

O que faltou à exceção perfeita? Uma **condição provisória que alguém conferisse**. O pedido até prometia: dizia que já se agia para reduzir a medida, e que isso continuaria. Nos dias seguintes, os operadores **compraram mais**. No próprio dia 27, a área já estava acima do limite temporário dela, de 105 milhões, e se aproximava do limite do banco [@psi2013, p. 365-367]. Quem esperava pelo termômetro novo não olhou para o remédio. Quem aprovou contou que costumava decidir esse tipo de pedido em segundos, confiando na equipe [@psi2013, p. 365]. Um campo do formulário teria mudado a conversa: *o que fica menor até o dia 31, e quem confere na quarta-feira?*

## Contratos de emergência: o prazo existia, e a exceção continuou
Os três casos anteriores são estrangeiros e grandes. O Brasil tem um que está em toda prefeitura, e que virou lei, abuso, lei nova e decisão do Supremo.

A regra geral é que o poder público compra por licitação. Há uma exceção para emergência: contratar direto, sem disputa. A lei antiga, de 1993, tinha o que esta aula pede. Havia motivo definido, prazo máximo de 180 dias e proibição de prorrogar. E mesmo assim a exceção se eternizou.

Como? O Supremo explica no resumo da decisão de 2024. A lei proibia **prorrogar o contrato**, e nada dizia sobre **contratar de novo a mesma empresa**. O resultado foi uma fila de contratos de emergência seguidos, todos novos, todos dentro do prazo [@adi6890]. É o pedido reaberto da cobrança, em escala nacional. A lei vigiava o papel, e o que precisava de vigia era o caso.

A lei de 2021 fez a correção. O prazo subiu para um ano, **contado da data da emergência**, e a recontratação da empresa com base na mesma dispensa ficou proibida [@lei14133, art. 75, VIII]. O Supremo manteve a proibição e ajustou o alcance: ela vale para a mesma emergência quando o total passa de um ano, e não impede a empresa de disputar a licitação que vier depois [@adi6890].

A lei traz mais duas ideias boas. Quem usa a exceção para manter um serviço precisa tomar as providências da licitação que a substituirá. E deve ser apurada a responsabilidade de quem **deu causa** à emergência [@lei14133, art. 75, § 6º]. A jurisprudência do Tribunal de Contas da União tem um nome para esse último caso, "emergência fabricada", que Arquimedes Rodrigues adotou em dissertação na Universidade Federal da Paraíba ao estudar compras emergenciais de medicamentos do Ministério da Saúde entre 2015 e 2020 [@rodrigues2020, p. 8]. É o prazo que todos viram chegar e ninguém tratou.

Fica um roteiro de três reparos para qualquer regra de exceção: conte desde o fato, e não desde o papel; proíba o recomeço, e não só a prorrogação; e pergunte de onde veio a urgência.

## Quarenta e dois avisos em um ano: quando renovar custa uma assinatura
Falta um caso em que a data final existe, está em lei e funciona exatamente como foi escrita. A lei americana de emergências nacionais diz que uma emergência declarada pelo presidente **acaba sozinha** no aniversário, a menos que ele publique um aviso de continuação nos 90 dias anteriores. Diz também que, a cada seis meses, as duas casas do Congresso devem se reunir para considerar se votam o seu fim [@usc1622, alíneas *b* e *d*]. É a cláusula de vencimento que esta aula recomenda, com revisão no meio.

Procuramos os avisos no diário oficial americano. Entre 28 de dezembro de 2025 e 28 de dezembro de 2026, foram publicados 42. O mais antigo do conjunto continua por mais um ano uma emergência declarada em 14 de novembro de 1979 [@fr2026]. A exceção mais velha dessa lista faz 47 anos, em parcelas de um. A contagem é nossa, feita pelo título dos avisos, e não julga se cada emergência é justificada.

Por que a data não segurou? Volte a Gersen: o prazo muda *quem precisa se mexer*. Só que mexer, aqui, é publicar uma página. A regra padrão favorece o fim, e o custo de vencê-la é quase zero. **O que protege é a data multiplicada pelo esforço útil de renovar.** Com esforço zero, o produto é zero. É o mesmo resultado do modelo em "Linha a linha", visto pelo avesso: lá, esforço que só cansa destrói valor; aqui, a falta de qualquer prova transforma a renovação em calendário.

A pesquisa sobre leis com prazo é menos animadora do que o discurso sobre elas. Tanner Jones e Ryan Quandt resumem o que havia antes do trabalho deles: os estudos ainda não tinham achado ganho de eficiência, e os órgãos sujeitos a prazo pareciam renovados pela mesma inércia que o prazo devia vencer. O estudo deles, sobre estados americanos, estima um efeito enorme, de 59,8% no produto por pessoa [@jones2025]. Desconfie. Um prazo em lei que aumentasse o produto em mais da metade seria a maior descoberta da economia. Com um segundo método, os próprios autores só veem resultado robusto em um estado, o Tennessee, e de 3 mil dólares por pessoa. Lemos o resumo. A lição para a sua casa é modesta: **ter data é necessário para revisar, e não garante que alguém revise**.

::: limite O que três desastres não provam
Challenger, Silicon Valley Bank e JPMorgan foram escolhidos porque deram errado. Quase todo banco e quase toda obra têm exceções renovadas que não terminaram em notícia, e delas ninguém fez relatório. Os casos mostram **como** a falha acontece. Não dizem com que frequência. Também foram contados por quem já sabia o final, e aí cada sinal parece óbvio. E o relatório do Senado é um documento de acusação política tanto quanto de apuração: o banco contestou parte das leituras.
:::

## Afinal, ter apetite escrito melhora o resultado?
Há três tipos de evidência, e eles não dizem a mesma coisa.

**Correlação em bancos americanos.** Andrew Ellul e Vijay Yerramilli montaram um índice da força e da independência da gestão de riscos. Bancos com índice mais alto antes da crise tiveram menor risco de perdas extremas e melhor resultado durante ela. De 1995 a 2010, o índice do ano anterior também acompanha menor risco e maior retorno [@ellul2013]. O índice mede a força da função, e não a existência de uma declaração. Walter Gontarek e Yacine Belghitar olharam para o apetite em si e relatam associação entre práticas de apetite no conselho, desempenho e risco extremo [@gontarek2018]. Lemos os dois só no resumo.

**Inspeção.** O Banco Central Europeu comparou, de 2024 a 2026, a estrutura de apetite de 47 bancos em 14 países. No papel, vai bem: todos atualizam a estrutura todo ano, e todos têm limites e processo de subida. No uso, menos. Cerca de metade não cobre todos os riscos que ela mesma considera relevantes. Entre as fraquezas comuns estão mudanças de limite frequentes, fora do plano, sem motivo ou aprovação adequados. Em quase metade dos casos, as áreas de controle não usam a estrutura, ou a usam em parte, para contestar decisões [@ecb2026].

**Estudo de dentro, no Brasil.** Carlos Vilela, na Universidade Católica de Brasília, ouviu a área de risco de um grande banco brasileiro para montar uma estrutura de apetite. Enviou 182 questionários, teve 50 respostas válidas e discutiu o resultado com cinco especialistas da casa [@vilela2018, p. 41 e 44]. Os elementos da literatura foram considerados relevantes. É a opinião de quem trabalha com risco, em um banco, sobre o que importa. O estudo não mede se a estrutura mudou alguma decisão. Marcus Georg, na Universidade de Brasília, foi por outro lado: tentou **medir** o apetite cibernético de um tribunal superior, a partir dos pesos que os gestores davam a critérios e dos controles já implantados [@georg2023]. A ideia é boa: o apetite que vale é o que as escolhas revelam, e ele pode discordar do que a declaração diz.

A leitura honesta tem três partes. Existe associação entre gestão de risco forte e resultado melhor. A direção é incerta: bancos bem administrados podem ter bons lucros **e** boas declarações, sem que uma coisa cause a outra. E o elo fraco, onde alguém foi olhar, está no uso, e não no texto.

## Três acusações contra o apetite, e o que fazer com cada uma
Marshall e colegas organizam a crítica com um esquema do economista Albert Hirschman, feito para examinar reformas sociais [@marshall2019, p. 9 e 19-21].

**Futilidade: não muda nada.** O risco conhecido é sempre só uma parte do total. A declaração mede o que cabe na régua e fica cega ao resto. *Defesa:* escreva na própria declaração o que ela não cobre, com um nome ao lado de cada item.

**Perversidade: piora o que queria resolver.** Um limite visto como irreal ou incompetente pode empurrar o risco para onde ninguém mede. Se a régua do Alameda é a idade da cópia, alguém pode gerar um arquivo vazio a cada seis horas. *Defesa:* teste a coisa, e não o sinal. Cópia só conta se foi restaurada, como em [aula:backuprestaura].

**Risco para o resto: estraga outra coisa boa.** Uma ferramenta ruim desmoraliza as boas. Se o comitê gasta a manhã em cores e médias, não sobra tempo para cenários. *Defesa:* conte as decisões que mudaram por causa da declaração no último ano. Se foram zero, ela é despesa.

Os autores não querem abolir o termo: concluem que ele tem valor e precisa amadurecer. O artigo é teórico, sem dados próprios. Ele traz ainda uma hipótese sobre traços de personalidade de quem busca risco, que esta aula deixa de fora: explicar limite furado pelo caráter de alguém costuma encerrar a investigação cedo demais.

## Quem assina e quem sofre
Na folha de pagamento, há três grupos. Rute responde. A diretora aprova. E centenas de pessoas, que não estão na reunião, podem ficar sem salário se tudo der errado. A exceção foi *aceita*, mas por quem?

O apetite de uma organização é, quase sempre, a disposição de alguns de pôr outros em risco. Isso não torna a exceção errada. Muda a pergunta. Além de "cabe no nosso apetite?", é preciso perguntar: **quem pode ser atingido saberia que isso está acontecendo, e acharia razoável?** Quando a resposta for "não saberia", o formulário ganha um campo: como vamos avisar, ou por que não vamos.

Há também um uso da palavra exceção que faz mal. Uma pessoa que usa cadeira de rodas e precisa de uma entrada diferente não está *fora do limite*. A regra da entrada é que foi escrita sem pensar nela. Pedir que renove a "exceção" a cada noventa dias é uma humilhação administrada. O sinal é este: **se o motivo não vai acabar, a exceção é o lugar errado.** Mude a regra, para ela e para quem vier.

## Quando a exceção é a resposta certa
Depois de tantos casos ruins, falta dizer o contrário. Uma casa com zero exceções raramente é uma casa segura. Ou os limites são tão folgados que não limitam, ou as pessoas aprenderam a não contar.

A exceção bem usada é um **sensor**. Três pedidos para a mesma regra em seis meses dizem que o trabalho mudou, e a regra não. A primeira passada traz isso na última pergunta. Dê um passo a mais: leve à revisão da regra a lista completa dos pedidos, *inclusive os negados e os que as pessoas desistiram de fazer*. A segunda metade só aparece se alguém perguntar.

# agora
## Um pedido que dá para aprovar ou negar em cinco minutos
Este é o pedido da folha do Alameda, preenchido. Os dados são inventados. Copie os campos, não os números.

| Campo | Texto |
|---|---|
| Regra afetada | Cópia de segurança com até 24 horas |
| Caso | Sistema da folha de pagamento. Nenhum outro |
| Primeiro dia fora | 8 de março de 2027 |
| Por que não cumprimos hoje | O fornecedor só entrega a cópia diária em 30 de abril. Trocar de fornecedor leva seis meses |
| Se der errado | Até 30 horas de lançamentos para refazer à mão. 1.900 pessoas podem receber com atraso |
| Quem foi avisado | Sindicato e atendimento de pessoal, em 10 de março |
| O que reduz o dano | Cópia manual em toda noite de pagamento, feita por duas pessoas e restaurada na manhã seguinte |
| Teto | Se a cópia passar de 36 horas, a autorização cai no mesmo dia |
| Fim | 30 de abril de 2027. Sem ação, o item volta a "agir hoje" e vai ao comitê |
| Passos até lá | Contrato assinado em 20 de março; teste em 7 de abril; troca em 24 de abril |
| Renovação | No máximo uma, de até 51 dias, pedida antes do fim e com prova dos passos feitos |
| Pediu, aprovou, responde | Equipe da folha; diretora de operações; Rute |

Quem aprova lê três linhas primeiro: o que reduz o dano, o teto e os passos. Se uma delas estiver vazia, devolva no mesmo dia. Devolver rápido é gentileza.

## Exercícios, do reconhecimento à prova

::: exercicio 1. Que nome tem isto?
Diga se é violação, exceção, margem prevista, mudança de regra, aceitação permanente ou descumprimento de obrigação legal. (a) "A senha compartilhada fica até a auditoria passar." (b) "O site pode ficar fora 40 minutos por mês, e já ficou 25." (c) "De agora em diante, projeto pequeno dispensa revisão." (d) "O laboratório pode usar o freezer antigo até 12 de junho, com medição de hora em hora, sob a responsabilidade de Ivo." (e) "Guardamos dados de ex-clientes além do prazo legal, com aval da diretoria." (f) "O portão quebrou ontem, e ninguém viu."
:::

::: solucao
(a) Violação com desculpa. Não tem dono nem data, e o evento citado é a auditoria, e não o conserto.

(b) Margem prevista. Restam 15 minutos.

(c) Mudança de regra. Pode ser boa, mas vai a quem aprova regras, e "pequeno" precisa de medida.

(d) Exceção. Falta o teto: a que temperatura a autorização cai?

(e) Obrigação legal descumprida. O aval da diretoria não resolve. Chame o jurídico.

(f) Violação. A primeira ação é consertar, e a segunda é descobrir por que ninguém viu.
:::

::: exercicio 2. A fila que não esvazia
Uma casa aprova seis exceções por mês, de 30 dias. Em 70% dos vencimentos, há renovação. Quantas ficam abertas, em média? E se só for permitida uma renovação? E se a casa preferir cortar as aprovações pela metade, sem mexer nas renovações?
:::

::: solucao
Vida média: $30/(1-0{,}7) = 100$ dias. Abertas: $6 \times 100/30 = 20$.

Com uma renovação: $30 \times 1{,}7 = 51$ dias, e $6 \times 51/30 \approx 10$.

Cortando a entrada pela metade: $3 \times 100/30 = 10$.

As duas medidas chegam ao mesmo estoque. A diferença está em quem paga. Cortar entradas nega casos novos, inclusive bons. Limitar renovações atinge os velhos, que já tiveram a sua chance. Há um efeito que a conta não mostra: se o teto de renovações empurrar as pessoas a abrir "pedidos novos" para o mesmo caso, a entrada sobe, e o ganho some. Por isso a contagem começa no primeiro pedido.
:::

::: exercicio 3. Vagas para o risco
A diretoria aceita 3% de chance de dano sério por mês, na soma. Cada exceção traz 1% ao mês, e hoje há seis. (a) Qual é a chance no mês? E em três meses? (b) Quantas cabem? (c) Quatro das seis dependem do mesmo servidor antigo. O que muda?
:::

::: solucao
(a) $1 - 0{,}99^6 \approx 5{,}9\%$ no mês e $1 - 0{,}99^{18} \approx 16{,}5\%$ em três.

(b) $0{,}99^n \ge 0{,}97$ dá $n \le 3{,}03$. Cabem três.

(c) Se o servidor for a causa principal das quatro, elas se comportam quase como uma. A chance de algum dano cai para perto de $1 - 0{,}99^3 \approx 3\%$, e parece que coube. Só que um único evento agora derruba quatro sistemas. A chance foi respeitada e o tamanho não. O limite da diretoria estava incompleto: precisava dizer também quantos podem cair no mesmo dia. A ação mais barata é trocar o servidor, que fecha quatro exceções de uma vez.
:::

::: exercicio 4. Quando acender o amarelo
O disco de um sistema enche 1,5 ponto percentual por dia. O limite da casa é 90%. Comprar e instalar espaço leva 12 dias. A medida oscila 3 pontos. Onde fica o aviso? O gerente acha o número baixo demais e propõe 80%. O que você responde?
:::

::: solucao
$A = 90 - 1{,}5 \times 12 - 3 = 69\%$.

Com 80%, há menos de sete dias até o limite, e a compra leva 12. O aviso tocaria tarde em cinco dias. Há duas formas honestas de chegar aos 80%: encurtar a compra para quatro dias, com espaço pré-contratado ($90 - 6 - 3 = 81$), ou reduzir o crescimento. Mudar só o aviso dá sossego e não dá tempo.
:::

::: exercicio 5. Burocracia sob outra distribuição
No modelo de "Linha a linha", suponha que o benefício siga uma distribuição exponencial de média $m$, com $h \ge k$. (a) Mostre que $W(c)$ tem o sinal de $m - k$. (b) Conclua qual é o esforço ideal. (c) Agora suponha cauda longa, do tipo Pareto: $1 - F(b) = (b_0/b)^{\alpha}$, com $\alpha > 1$. Mostre que o melhor corte é $b^* = \alpha k$, quando esse valor cai acima de $h - k$. (d) Traduza para uma diretora.
:::

::: solucao
(a) Com densidade $f(b) = \frac{1}{m} e^{-b/m}$, vale $\int_{b^*}^{\infty} (b - h - c) f(b)\,db = e^{-b^*/m}\,(b^* + m - h - c)$. Como $b^* = h - k + c$, sobra $W(c) = e^{-b^*/m}\,(m - k)$. A exponencial é positiva, então o sinal é o de $m - k$.

(b) Se $m > k$, $W$ é positivo e diminui quando $c$ cresce: o ideal é $c = 0$. Se $m < k$, $W$ é negativo e sobe em direção a zero: o ideal é proibir. O dano $h$ não decide *se* vale a pena dificultar, embora mude o tamanho do resultado.

(c) Para a Pareto, $\dfrac{f(b)}{1-F(b)} = \dfrac{\alpha}{b}$. A condição do teorema vira $k\alpha/b^* > 1$, isto é, $b^* < \alpha k$. Enquanto o corte está abaixo de $\alpha k$, dificultar ajuda; acima, atrapalha. O máximo está em $b^* = \alpha k$. Com $h = 60$, $k = 20$ e $\alpha = 2{,}5$, o corte é 50, e o esforço ideal é $c = 10$. Aqui o meio-termo ganha das pontas.

(d) "Se quase todo pedido vale mais ou menos a mesma coisa, formulário comprido só gasta gente: libere ou proíba. Se a maioria vale pouco e uns poucos valem muito, um filtro moderado compensa. Em qualquer caso, um filtro que informa a decisão é melhor que um que cansa." Critério de correção: a resposta precisa dizer que o resultado depende da **forma** da distribuição, e não de uma preferência sobre burocracia.
:::

## Um caso de qualificação: os ônibus do Vale Sereno
A Vale Sereno é uma empresa fictícia de ônibus, e os números são inventados. São 120 veículos. A regra da casa pede revisão dos freios a cada 10 mil quilômetros, com limite de 11 mil. A oficina está em obras desde outubro. Hoje, 1º de julho, 14 ônibus rodam com exceção até 12.500 quilômetros. A exceção foi aprovada em outubro, renovada em janeiro e vence hoje. O diretor de operações pede a terceira rodada e propõe, de quebra, subir o limite da casa para 13 mil.

Os documentos sobre a mesa:

1. O diretor: "nove meses, nenhum acidente por freio".
2. O fabricante: em linha plana, aceita 15 mil. Não fala de serra.
3. A oficina: nas últimas inspeções, 4 dos 14 ônibus com exceção tinham pastilha abaixo da marca de troca. Entre os outros 106, eram 3.
4. O sistema: 5 dos 14 aparecem com "primeiro pedido em abril". A chefe da oficina diz que são os mesmos de outubro, reabertos.
5. Os motoristas: não foram avisados. Souberam por um bilhete na oficina.
6. O planejamento: parar os 14 hoje corta por três semanas uma linha que leva 6 mil pessoas por dia, inclusive ao hospital.
7. Uma oficina de fora pode revisar cinco por semana, a um custo alto.

**Questão.** Escreva a decisão, em até duas páginas, para a diretoria. Diga o que faz hoje, o que faz em 30 dias, o que não sabe e o que mudaria a sua posição.

::: solucao
Há mais de uma resposta defensável. Todas precisam passar por estes pontos.

**Os números, lidos com cuidado.** São 4 em 14, ou 29%, contra 3 em 106, ou 2,8%. A diferença é grande demais para ser acaso: o teste exato de Fisher dá $p \approx 0{,}003$. Ela não prova que a quilometragem extra seja a causa, porque os 14 podem ser os mais velhos ou os da serra. Para decidir hoje, tanto faz: *nesses* veículos o freio está pior.

**Nove meses sem acidente.** Pela conta de "Preveja", isso combina com até 28% de chance por mês. O argumento do diretor é verdadeiro e quase vazio.

**O fabricante.** Vale para linha plana. Se alguma das linhas for de serra, o documento não a cobre. Pergunte antes de usá-lo.

**O relógio zerado.** Os cinco pedidos de abril são de outubro. É a terceira rodada para todos.

**Resposta A, retirada em ordem.** Param hoje os 4 com pastilha abaixo da marca. Não há exceção para defeito já constatado. Os outros 10 são inspecionados em 48 horas e vão à oficina de fora, cinco por semana. Até lá, rodam só em linha plana, com inspeção visual diária e motorista avisado, com direito de recusar. Fim em 15 de julho, sem renovação.

**Resposta B, parar os 14.** Defensável se a inspeção em 48 horas não for possível ou se todas as linhas tiverem serra. Exige um plano para o hospital: ônibus alugado, linha encurtada, aviso à cidade. Quem escolhe B sem falar das 6 mil pessoas trocou um risco visível por um que não quis ver.

**O limite de 13 mil.** Recusar *hoje*, nas duas respostas. A proposta nasceu de um caso e chegou na data do vencimento. Pode voltar em 90 dias com dados de desgaste por tipo de linha. É possível que a resposta certa seja 15 mil no plano e 8 mil na serra.

**Critérios de correção, em 10 pontos.** Separar os 4 dos 10 (2). Notar o relógio zerado (1). Ler "nove meses" com a conta (1). Pôr o limite do documento do fabricante (1). Tratar passageiros e motoristas como quem corre o risco (2). Recusar a mudança da regra por esta via, com caminho para reabrir (1). Data, teto e responsável (1). Dizer o que não sabe e o que mudaria a decisão (1). Perde 3 pontos quem renovar os 14 como estão, com qualquer justificativa. E lembre: em um caso real, há norma de trânsito e de trabalho a cumprir, e uma pessoa habilitada precisa assinar.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em uma organização, o que prevê que uma exceção seja renovada: o risco dela, a área que pede ou o número de renovações anteriores?

**Dado.** O registro de exceções de dois ou três anos, sem nome de pessoas: data do primeiro pedido, vencimentos, renovações, motivo, área, condição provisória e fim. Espere de 80 a 300 casos em uma casa grande.

**Método.** Análise de sobrevivência, que aproveita também as que ainda estão abertas. Curva de permanência por grupo e um modelo de risco proporcional com as três explicações. Depois, dez conversas com quem pediu, para saber o que o registro não conta.

**Ameaças à validade.** Pedidos reabertos como novos encurtam a vida medida: una os que tratam do mesmo caso antes de começar. Exceções nunca registradas não aparecem, e devem ser as piores. Uma casa só não representa as outras. E a renovação pode ter sido certa: o estudo mede duração, não erro.

**Cuidado.** Combine antes que nenhum resultado será usado para avaliar pessoas. Sem isso, o registro melhora e a verdade piora.

# lembrar
## O que ainda se discute
**Vale a pena ter a palavra apetite?** Aven defende o conceito bem interpretado [@aven2013]. Power vê uma versão pobre dele no centro de um fracasso [@power2009]. Marshall e colegas ficam no meio: útil como provocação, perigoso como medida [@marshall2019, p. 19-22]. Os três concordam em algo que a prática esquece: o número sozinho não é o apetite.

**Limite é barreira ou alarme?** O JPMorgan disse ao Senado que os seus eram alarmes [@psi2013, p. 344]. A aviação trata os dela como barreira. As duas coisas existem, e a falha está em não dizer qual é qual. Escreva ao lado de cada número: *ao passar daqui, para* ou *ao passar daqui, conversamos em até tantas horas*.

**Prazo curto ou prazo longo?** O prazo curto obriga a olhar. Também enche a agenda de renovações e ensina a carimbar. Hamilton apostava no primeiro efeito, e Gersen avisa que o segundo é possível [@gersen2007, p. 251-252]. As emergências americanas dão razão a Gersen. Não encontramos um estudo que meça isso com exceções de risco em empresas.

## Perguntas sem resposta firme
**O que faz uma declaração de apetite mudar decisões?** O Banco Central Europeu observou, em 2026, que em quase metade dos bancos da amostra as áreas de controle não a usam, ou a usam em parte, para contestar decisões [@ecb2026]. O relatório não explica por quê. Um estudo possível: escolher decisões de crédito ou de produto recusadas, em bancos com e sem esse uso, e seguir pelas atas o que foi citado. *Dado:* atas, com sigilo. *Ameaça:* a ata registra a razão apresentável, e não sempre a que pesou.

**Quanto vive uma exceção?** Os números que achamos vêm de comentários em código [@liu2021]. O projeto da seção anterior serve de início. O que mudaria a nossa conclusão: descobrir que a maioria das renovações acontece por falta de peça ou de contrato, e não por costume. Nesse caso, a alavanca seria compras, e não regra de renovação.

**Como somar exceções de naturezas diferentes?** Um dado sem cópia, uma porta sem alarme e um contrato vencido não têm unidade comum. A lista da aviação avisa que não soma por você [@anac91012, p. 33]. Usar dinheiro como unidade permite somar e apaga quem se machuca. Trabalhar sem unidade obriga a julgar. Esta aula não tem solução, e desconfia de quem oferece uma nota única.

## Para a segunda-feira
Reserve quarenta minutos e a lista de exceções. Se não houver lista, o primeiro passo é esse.

1. Marque as que não têm data. Elas são violações com nome bonito. Devolva hoje.
2. Escreva ao lado de cada uma a data do **primeiro** pedido. Some os dias. Prepare-se para um susto.
3. Pergunte, uma por uma: o que ficou menor desde a aprovação? Se a resposta for "nada", falta a condição provisória.
4. Procure o que derrubaria três no mesmo dia. Conserte isso antes de qualquer outra coisa.
5. Ache a regra com mais pedidos. Leve-a à revisão, com os pedidos anexados.
6. Escolha uma exceção que a sua casa **deveria** ter dado e negou. Pergunte por quê.

## Quando não usar
Não abra exceção para obrigação legal, para defeito já constatado que pode ferir alguém, nem para algo que não vai acabar. No primeiro caso, chame o jurídico. No segundo, pare. No terceiro, mude a regra.

E não escreva declaração de apetite para um risco que ninguém mede. Comece pela medida. Uma equipe de cinco pessoas também não precisa de comitê: a folha da quarta-feira, com dono e data, já faz o serviço inteiro.
