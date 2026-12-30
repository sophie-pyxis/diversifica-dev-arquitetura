# ideia
## A frase que traz a norma para dentro do desenho tem cinco peças
*Normas lidas em 30 de dezembro de 2026, para estudo. Nada aqui é orientação jurídica. Alcance, redação e prazo se confirmam com quem responde por isso na sua organização.*

A primeira passada ligou artigo, requisito, escolha e evidência. Em uma entrevista, você tem mais ou menos um minuto para fazer essa ligação em voz alta, e a maioria das respostas perde uma das peças no caminho. A perda quase sempre acontece no mesmo lugar: a pessoa diz a norma e o desenho, e esconde que houve uma **leitura** entre os dois.

::: definicao Exigência dita em voz alta, nesta aula
Uma exigência está dita quando a frase traz cinco peças:

1. **Fonte**: qual texto, qual trecho, lido em que data.
2. **Alcance**: por que ele vale para esta casa e para esta parte do sistema.
3. **Leitura**: o que entendemos que ele pede, e quem responde por esse entendimento.
4. **Escolha**: a decisão de desenho que atende à leitura, com o preço dela.
5. **Prova**: o que mostramos a quem perguntar, e o que essa prova **não** mostra.
:::

A definição é da aula. Compare duas falas sobre o caso da Cooperativa Araçá, fictícia.

"Seguimos a 4.893, então isolamos o Pix." Tem fonte e escolha. Faltam o alcance, a leitura e a prova. Quem ouve não sabe se a pessoa abriu o texto.

"A Resolução CMN 4.893, no artigo 3º-A, pede o ambiente Pix isolado dos demais sistemas. Vale para nós porque somos instituição autorizada e trocamos mensagens com a rede do Banco Central. Lemos isso como uma conta de nuvem só para o Pix, com administração própria; o jurídico assinou essa leitura. Custa uma conta a mais para operar. Um exame diário lê a configuração e guarda o resultado. Ele não enxerga senha compartilhada; para isso há a revisão de acessos." Leia com o relógio na mão. Cabe em um minuto, com folga para respirar.

O ganho não está em parecer jurista. Cada peça dá à outra pessoa um lugar para discordar **com precisão**. Ela pode contestar a leitura sem contestar a norma, ou o preço sem contestar a leitura. A frase vaga só permite concordar ou desconfiar.

## O texto é público, e a norma é o que se faz com ele
Por que insistir em separar o texto da leitura? A teoria do direito tem uma resposta antiga, e ela incomoda quem gosta de especificação.

Hans Kelsen escreveu que aplicar o direito combina conhecimento e vontade: o estudo do texto revela mais de uma possibilidade, e o órgão que aplica **escolhe** entre elas. José Maria Arruda de Andrade, da Faculdade de Direito da USP, recupera essa passagem para criticar um hábito dos manuais. Eles definem interpretar como descobrir um sentido que já estava lá e, ao mesmo tempo, admitem que os métodos podem levar a mais de um resultado [@andrade2008, p. 460-461]. As duas coisas não convivem bem.

Outro nome útil é **textura aberta**. A expressão nasceu na filosofia da linguagem, com Friedrich Waismann, e Herbert Hart a levou para o direito. Há situações em que a palavra da regra se aplica sem dúvida e outras em que ninguém previu o caso, e as regras de interpretação não eliminam a incerteza, porque elas mesmas usam palavras gerais que pedem interpretação [@andrade2008, p. 465].

Veja o que isso faz com "instância dedicada e apartada". Uma máquina virtual dedicada, em um servidor compartilhado com outras empresas, é apartada? E um agrupamento de contêineres próprio, na mesma conta do portal? O texto não responde. Alguém vai responder, e a pergunta de arquitetura é: **quem, com que argumento e em que papel**.

Daí a regra de uso. A coluna do texto só recebe o que o texto diz, resumido com fidelidade. A coluna da leitura recebe o resto, com nome e data. Se um dia a leitura cair, você sabe exatamente quais caixas do desenho caem junto.

## Tratar lei como requisito é uma área de pesquisa, e quase sempre falta alguém na sala
A ideia de escrever lei em forma que uma máquina execute é antiga. Em 1986, Marek Sergot, Robert Kowalski e colegas publicaram a lei de nacionalidade britânica como um programa em lógica [@sergot1986]. Lemos a ficha e o resumo de uma frase. O que importa aqui é a data: quarenta anos depois, traduzir norma em sistema continua difícil.

Oleksandr Kosenkov e colegas mapearam a pesquisa de 2017 a 2023 sobre requisitos e conformidade. De 6.914 trabalhos encontrados, ficaram 280. A dificuldade mais citada é a que você já viu: a regulação é **abstrata** demais para virar requisito direto, em 37,6% dos estudos que tratam de dificuldades. Provar a conformidade aparece em 21,6%. E só **13,6%** dos 280 trabalhos envolveram, juntos, gente de software e gente do direito [@kosenkov2024b, p. 1, 15-17].

O último número é um retrato da pesquisa, e não das empresas. Mesmo assim, ele explica por que os métodos publicados costumam parar onde a dúvida jurídica começa. Quem leva o jurídico para a frente do quadro está fazendo algo que nem a literatura faz com frequência.

## Quatro verbos pedem quatro coisas diferentes do desenho
"A norma exige" trata tudo como obrigação. Travis Breaux e Annie Antón leram a regra de privacidade da saúde dos Estados Unidos, frase por frase, para transformá-la em requisitos. Separaram o que é **permitido**, o que é **obrigatório** e as exceções que fazem uma regra ceder a outra [@breaux2008, p. 5-7]. A separação funciona em outros textos. Aqui, em quatro trechos da mesma resolução brasileira, na leitura desta aula:

| O texto diz | Tipo | Efeito no desenho |
|---|---|---|
| Manter o ambiente Pix isolado, física e logicamente, dos demais sistemas [@cmn4893, art. 3º-A, I, "b"] | Dever de fazer | Uma parte nova existe por causa dele |
| Vedado o acesso de prestadores às chaves privadas usadas para assinar mensagens [@cmn4893, art. 3º-A, I, "f"] | Dever de não fazer | Um caminho **não pode** existir, nem para emergência |
| Sistema cooperativo de crédito pode adotar uma política de segurança única [@cmn4893, art. 2º, § 2º] | Permissão, com ata | Uma opção a mais, que alguém precisa formalizar |
| O Banco Central pode vetar ou restringir a contratação de nuvem [@cmn4893, art. 26] | Poder de outra pessoa | Um risco que o desenho carrega: e se vetarem? |

A segunda linha é a que mais surpreende na prova. Uma obrigação se demonstra mostrando algo. Uma proibição se demonstra mostrando que algo **não acontece**, e isso pede outra técnica: testar o caminho proibido e guardar a recusa. A quarta linha quase nunca aparece em entrevista. Dizer "o regulador pode restringir este contrato, e o nosso plano para esse dia é tal" muda a conversa de altura.

## O artigo aponta para um manual, e o manual tem outros números
Quem lê o artigo 3º-A e para ali perde metade. O parágrafo único manda observar também os requisitos técnicos do Catálogo de Serviços, do Manual de Redes e do **Manual de Segurança** do Sistema Financeiro Nacional [@cmn4893, art. 3º-A, parágrafo único, III]. O Regulamento do Pix faz mais: declara que esses documentos o **compõem** [@pixreg, art. 2º, V a VII].

O volume do manual dedicado ao Pix está na versão 6.01, de 9 de novembro de 2026. Compare o que cada andar diz.

| Assunto | Resolução CMN 4.893 | Manual de Segurança, volume II |
|---|---|---|
| Separação | Ambiente Pix apartado dos demais sistemas | Homologação e produção sem compartilhar servidores, máquinas virtuais, contêineres nem redes [@manualseg2026, p. 10] |
| Teste de intrusão | Pelo menos uma vez por ano, por gente independente [@cmn4893, art. 22-A] | Por semestre, junto com simulação de incidente [@manualseg2026, p. 11] |
| Segundo fator | Para acesso administrativo ao Pix e ao STR | Para credenciais privilegiadas, com revisão trimestral de **todos** os acessos [@manualseg2026, p. 10] |
| Registros | Trilha fim a fim, com prazo definido pela instituição [@cmn4893, art. 3º, § 7º] | 10 anos para as mensagens trocadas com o canal do Pix; 2 anos para as consultas ao diretório de chaves [@manualseg2026, p. 41-42] |
| Prazo para se adaptar | 1º de março de 2026 [@cmn5274, art. 2º] | 7 de fevereiro de 2027 para uns itens e 8 de março de 2027 para outros [@manualseg2026, p. 11] |

STR é o sistema em que os bancos movimentam suas reservas. Homologação é o ambiente de testes.

A cooperativa que decidiu tudo pela resolução faria um teste por ano, guardaria registros pelo prazo que achasse razoável e deixaria homologação e produção na mesma rede. Nada disso contraria o artigo, lido sozinho. E o primeiro prazo do manual vence **39 dias** depois desta leitura.

```svg alt="Quatro degraus: resolução do Conselho Monetário, Regulamento do Pix, Manual de Segurança versão 6.01 e o exame da cooperativa, com os números que mudam em cada um" legenda="Desça a escada. O texto fica mais concreto e muda com mais frequência a cada degrau. Quem para no primeiro degrau leva os números errados."
<svg viewBox="0 0 400 336" font-family="system-ui"><rect width="400" height="336" fill="#0f1419"/><rect x="10" y="12" width="286" height="60" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2" /><text x="24" y="37" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">Resolução do CMN</text><text x="24" y="59" font-size="15" fill="#e6edf3" text-anchor="start">isole o Pix; teste por ano</text><path d="M24 72V100H28" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M37 100l-9 -6v12z" fill="#c084fc"/><rect x="38" y="88" width="286" height="60" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2" /><text x="52" y="113" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Regulamento do Pix</text><text x="52" y="135" font-size="15" fill="#e6edf3" text-anchor="start">os manuais fazem parte dele</text><path d="M52 148V176H56" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M65 176l-9 -6v12z" fill="#6aaeff"/><rect x="66" y="164" width="286" height="60" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2" /><text x="80" y="189" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">Manual de Segurança 6.01</text><text x="80" y="211" font-size="15" fill="#e6edf3" text-anchor="start">teste por semestre; 10 anos</text><path d="M80 224V252H84" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M93 252l-9 -6v12z" fill="#facc15"/><rect x="94" y="240" width="286" height="60" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="108" y="265" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Exame da cooperativa</text><text x="108" y="287" font-size="15" fill="#e6edf3" text-anchor="start">lê a configuração, todo dia</text><text x="200" y="328" font-size="15" fill="#a9b7c6" text-anchor="middle">Cada degrau é mais concreto e muda mais vezes</text></svg>
```

O andar de baixo também envelhece mais depressa. O volume do Pix teve três versões publicadas entre junho de 2025 e novembro de 2026 [@manualseg2026, p. 4-5]. Por isso a peça "fonte" da frase inclui a **data da leitura**, e a peça "prova" precisa de um dono que releia o manual.

## O que fica com as vizinhas
Ler uma norma com calma é assunto de [aula:norma], e ligar requisito, controle e responsável, de [aula:controleevidencia]. O conteúdo da resolução está em [aula:cmn4893] e [aula:cmn5274], e o que a regra de Pix e STR exige ou deixa livre, em [aula:pixstr]. Comparar várias normas entre si, com teoremas e um caso, está em [aula:mapanormas]. Mascarar e tokenizar, em [aula:protecao]. O direito à revisão de uma decisão automática, em [aula:fraudelinha]. O que dizer a quem espera por um pedido regulado, em [aula:statusopen]. Quando a exigência chega depois do desenho pronto, o caso é de [aula:regranova].

Aqui fica o encontro: uma pessoa, um quadro, um minuto e uma exigência que muda a primeira caixa.

# imagine
## O que a rampa ensina e o que ela esconde
**Onde acerta.** A rampa que entra na primeira planta muda a posição da porta, a altura do piso e o desenho da calçada. Ela molda o prédio. A que chega depois se encaixa no que sobrou. O isolamento do Pix faz o mesmo: muda conta, rede e acesso, que são as fundações do resto.

**Onde engana.** Uma rampa se vê. Quem passa na rua sabe se ela existe. Uma conta de nuvem separada não se vê, e uma chave guardada em lugar errado menos ainda. A norma precisa de um olho artificial, e esse olho também pode falhar.

**O que esconde.** Três coisas:

- **Alguém mediu a rampa.** Existe inclinação máxima, e ela está em outro documento. O artigo diz "acessível"; o número mora no anexo.
- **Uma rampa correta pode não servir.** Ela cumpre a medida e termina em uma porta que abre para fora. A letra foi atendida, e a pessoa continua do lado de fora.
- **Quem usa cadeira de rodas foi perguntada?** O texto protege alguém. Se essa pessoa não aparece no desenho, a equipe trabalha para agradar ao fiscal, e isso muda as escolhas.

As três voltam nas próximas partes.

# preveja
## "Eu perceberia se faltasse alguma coisa"
Faça a previsão sobre você. Alguém entrega o trecho de uma norma e uma lista de requisitos de um sistema. Você consegue dizer quais requisitos já cumprem a norma e quais ainda não?

Aaron Massey e colegas fizeram essa pergunta a estudantes de pós-graduação em engenharia de software, com um sistema de prontuário e a regulamentação de saúde dos Estados Unidos, e compararam as respostas com as de especialistas no assunto. A conclusão é dura: a pessoa média do grupo estava mal preparada para escrever, com alguma confiança, software que cumpra a lei, e os especialistas do domínio são uma necessidade absoluta [@massey2011]. Lemos o resumo, que não traz o tamanho do grupo.

São estudantes, e uma lei difícil. Mesmo assim, o resultado corrige o palpite mais comum em entrevista, o de que ler com atenção resolve. A atenção ajuda você a **achar a pergunta**. A resposta continua precisando de outra pessoa. Em voz alta: "esta é a minha leitura de engenharia, e eu levaria estas duas palavras ao jurídico". Isso soa mais sênior do que uma certeza.

## Todo mundo confunde a letra com a intenção, inclusive juristas
Um restaurante proíbe cães para não incomodar a clientela. Entra uma pessoa cega com o cão-guia, quieto. A regra foi quebrada?

Noel Struchiner, Ivar Hannikainen e Guilherme de Almeida, ligados à PUC-Rio e à FGV do Rio, levaram perguntas assim a centenas de pessoas. A do cão-guia dividiu o grupo ao meio: 48% disseram que sim [@struchiner2020, p. 317]. Em outro estudo do mesmo artigo, com 200 pessoas e quatro regras, eles separaram os casos em que a **letra** e a **intenção** apontam para lados diferentes.

| O caso | Chance estimada de dizerem "quebrou a regra" |
|---|---|
| Fere a letra e a intenção | 93% |
| Fere só a letra | 62% |
| Fere só a intenção | 22% |
| Não fere nenhuma das duas | 4% |

Os números são de uma amostra de voluntários recrutados por redes sociais, e o padrão se manteve entre quem tinha formação jurídica [@struchiner2020, p. 318-319]. A letra pesa mais, e a intenção também conta. Em outro experimento, quem respondia de modo espontâneo dava mais peso à intenção; quem era levado a separar as duas perguntas aderia mais à letra [@struchiner2020, p. 324].

Leve a tabela para a Araçá. O risco mora nas duas linhas do meio.

- **Fere só a letra.** Um agrupamento de máquinas dedicado, com rede e administração próprias, dentro da mesma conta do portal. Talvez proteja tão bem quanto uma conta nova. Quem fiscaliza pela letra vai perguntar onde está a "instância apartada".
- **Fere só a intenção.** Duas contas separadas, e a **mesma pessoa** administra as duas com a mesma senha. A equipe acha que cumpriu, e quem roubar uma senha leva as duas. Só 22% das pessoas do estudo viam quebra em casos desse tipo. É o que ninguém aponta na reunião.

A pergunta que protege dos dois lados cabe em uma linha: **"que acidente este artigo quer evitar, e o nosso desenho evita?"**

## "Isso é com o jurídico"
Kathrin Bednar, Sarah Spiekermann e Marc Langheinrich entrevistaram seis engenheiros seniores de grandes empresas e centros de pesquisa sobre privacidade. Cinco achavam que o tema é jurídico e que a técnica só entra depois de a lei estar resolvida. Só dois se sentiam responsáveis por pôr proteção no sistema, e os dois se contradisseram ao longo da conversa. Trabalhar com advogados foi descrito como difícil e cansativo [@bednar2019]. É um grupo muito pequeno. O valor está no mecanismo: cada lado espera que o outro termine primeiro.

No Brasil, Edna Dias Canedo e colegas, da Universidade de Brasília, ouviram 68 profissionais antes de a LGPD entrar em vigor. Cerca de 31% concordavam que entendiam a lei o bastante para o próprio trabalho, e só 38% diziam que a organização tinha informado a equipe sobre ela [@canedo2020]. O dado é de 2020, e o quadro pode ter mudado.

O segundo número interessa mais do que o primeiro. Antes de perguntar se a engenharia entende a norma, vale perguntar se alguém **contou** a ela. A parte "Quebre de propósito" traz o caso de um banco em que ninguém contou.

## "Corrigir no fim custa cem vezes mais"
Essa frase aparece em quase toda defesa de "conformidade desde o início". Cuidado com ela. Tim Menzies e colegas procuraram o efeito em 171 projetos e não acharam sinal de que resolver um problema tarde custasse, de modo consistente, muito mais [@menzies2016, p. 1]. O estudo é sobre defeitos, em projetos pequenos e médios de um processo disciplinado, como [aula:decisao] discute. Ele não mede exigência legal.

Então por que trazer a norma cedo? Por um motivo mais estreito e mais defensável. Algumas exigências caem sobre partes que **muitas outras usam**: a conta, a rede, a identidade, o formato do registro. Mudar uma delas arrasta o que se apoiou nela. Outras caem na borda: o texto de uma tela, o prazo de um relatório. Essas podem esperar.

Na entrevista, a distinção vale mais do que a frase feita. "Esta exigência mexe na fundação, então entra agora. Aquela mexe em uma tela, então entra na semana quatro." Quem diz que **tudo** precisa entrar no primeiro dia não priorizou nada.

## "A revisão antes do lançamento pega"
Evelyn Kempe e Aaron Massey entrevistaram 15 profissionais de 13 organizações sobre como tratam exigências regulatórias. O lançamento era o foco final das revisões, e os autores alertam que revisar antes de lançar não cobre a vida inteira do sistema. Um achado contraria o senso comum: a maioria sugeriu que ter um processo definido **liberta**, em vez de pesar [@kempe2021]. Lemos o resumo.

Faz sentido. Peso é descobrir na véspera. Quem sabe quais são as quatro perguntas e a quem fazê-las gasta uma hora na segunda semana, e não três dias na última.

# rodar
## O mesmo minuto, dito de três maneiras
Marlene pergunta: "Como a regulação aparece no seu desenho?". Três candidatas, no mesmo caso da Araçá, com o mesmo conhecimento técnico.

**A primeira cita.** "A gente segue a 4.893, a 5.274, a LGPD, o regulamento do Pix e as boas práticas de mercado. O compliance valida no final." São cinco nomes e nenhuma consequência. Marlene não tem o que perguntar, a não ser: "o que mudaria neste quadro se a 4.893 não existisse?". A resposta honesta seria "nada", e ela encerra o assunto.

**A segunda recita.** "O artigo 3º-A, inciso I, alínea b, incluído em 18 de dezembro de 2025, determina isolamento físico e lógico, mantendo instância dedicada e apartada dos demais ambientes." A memória é admirável. Só que ela repetiu o texto e parou antes do desenho. Marlene pergunta: "um agrupamento de contêineres dedicado atende?". A candidata repete a alínea.

**A terceira traduz.** "Três exigências mexem nesta primeira caixa. O Pix fica isolado, e lemos isso como conta própria; o jurídico assinou. O registro segue a operação de ponta a ponta, então o identificador nasce aqui e atravessa as três caixas. E homologação não divide rede com produção, com prazo em fevereiro. Eu mostro a primeira com um exame diário de configuração. A terceira ainda está aberta."

A terceira usou menos artigos e mais desenho. Repare no que ela fez com o que falta: disse. Uma exigência aberta, com data, dá mais confiança do que uma lista inteira de "sim".

::: exemplo O que Marlene anotou
**Primeira:** conhece os nomes. Sem ligação com o desenho.

**Segunda:** leu o texto. Não separou texto de leitura.

**Terceira:** três exigências, três caixas afetadas, uma leitura com dono, uma prova com limite, uma pendência com data. Perguntar: quem administra a conta nova?
:::

A pergunta final de Marlene é a do propósito. A conversa subiu um andar porque a resposta deixou espaço para isso.

## Outro minuto: "e se a nuvem ficar fora do país?"
Marlene muda uma palavra do caso. A região de nuvem escolhida fica no exterior, porque lá existe um serviço que a Araçá quer. Ícaro tem um minuto.

Ele escreve cinco linhas antes de falar. A resolução trata do assunto em dois artigos, e a tabela mostra o que cada pedaço faz com o quadro [@cmn4893, art. 15 e 16].

| O que o texto pede para serviço relevante no exterior | O que muda no desenho ou no plano |
|---|---|
| Convênio de troca de informações entre o Banco Central e o supervisor do país | A lista de países vem **antes** da lista de serviços |
| Sem convênio, pedir autorização ao menos 60 dias antes de contratar | Uma data no cronograma, no caminho crítico |
| Definir antes os países e as regiões onde os dados podem estar | Replicação automática para outra região precisa ser travada |
| Garantir que a lei de lá não impeça o acesso da instituição e do Banco Central aos dados | Parecer jurídico; quem guarda a chave de cifra vira assunto de desenho |
| Prever alternativa se o contrato acabar | Plano de saída ensaiado, como em [aula:saida] |
| Comunicar a contratação em até dez dias | Um responsável e um lembrete |

A fala: "Dá para usar uma região fora, e quem decide primeiro é o país, e não o preço. Se há convênio, comunicamos em até dez dias da contratação. Se não há, são sessenta dias de antecedência, e isso muda a data de entrega. No desenho, eu travo a réplica nas regiões declaradas e guardo a chave aqui. O preço é perder a cópia automática para uma terceira região. A prova é uma regra que impede criar recurso fora da lista, e a tentativa recusada fica guardada."

Repare em duas coisas. Ícaro não disse "não pode". Muita gente responde que dado de banco não sai do Brasil, e o texto trata de **condições**. E a linha mais cara para o projeto era um prazo, e não uma caixa. Quem só procura a norma no desenho perde a que mora no calendário.

A tabela resume, com palavras da aula, um texto maior. Se o serviço é relevante, quem define é a própria instituição, com critérios que o artigo 12 enumera. Também isso vai na coluna da leitura.

## Uma exigência é uma tesoura
O que uma norma faz com um desenho, visto como conta? Ela **corta**. Antes dela, há muitos desenhos possíveis. Depois, sobram os que cabem.

O programa lista todos os desenhos que se formam com cinco escolhas de duas opções cada. São $2^5 = 32$. Cada opção tem um custo mensal em milhares, inventado. As quatro exigências entram uma por vez.

```python rodar
from itertools import product

partes = {
    "conta": {"dividida": 0, "própria": 3},
    "administrador": {"o mesmo": 0, "separado": 1},
    "trilha": {"em parte": 0, "completa": 2},
    "testes": {"junto": 0, "à parte": 1},
    "chave": {"com fornecedor": 0, "em casa": 1},
}
regras = [
    ("Pix isolado", "conta", "própria"),
    ("trilha fim a fim", "trilha", "completa"),
    ("chave sem fornecedor", "chave", "em casa"),
    ("testes separados", "testes", "à parte"),
]


def desenhos():
    for combo in product(*partes.values()):
        d = dict(zip(partes, combo))
        yield d, sum(partes[p][d[p]] for p in partes)


vivos = list(desenhos())
print("desenhos possíveis:", len(vivos))
for nome, parte, valor in regras:
    vivos = [v for v in vivos if v[0][parte] == valor]
    print(f"depois de '{nome}': {len(vivos)}")
for d, custo in vivos:
    print(custo, "mil por mês, administrador:", d["administrador"])
```

De 32 desenhos, sobram 2. Eles diferem em uma escolha que nenhuma das quatro exigências tocou: quem administra a conta nova. O mais barato mantém o mesmo administrador, e é justamente o que cumpre a letra e perde a intenção.

A conta ensina a falar de custo com honestidade. "A regulação custa 7 mil por mês" é uma frase errada. A comparação certa é entre o desenho mais barato **com** as exigências e o mais barato **sem** elas, e parte da diferença a cooperativa talvez gastasse de qualquer jeito, porque um registro completo também encurta investigação de defeito.

```svg alt="Funil de caixas: 32 desenhos possíveis viram 16, 8, 4 e 2 conforme entram quatro exigências; os dois que sobram diferem em quem administra a conta" legenda="Cada linha é uma exigência. Os quadrados cheios são os desenhos que ainda cabem. No fim restam dois, e a escolha entre eles é sua, e não da norma."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Desenhos que ainda cabem</text><text x="12" y="58" font-size="15" fill="#a9b7c6" text-anchor="start">sem nenhuma exigência</text><text x="388" y="58" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">32</text><rect x="12.0" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="23.8" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="35.6" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="47.4" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="59.2" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="71.0" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="82.8" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="94.6" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="106.4" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="118.2" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="130.0" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="141.8" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="153.6" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="165.4" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="177.2" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="189.0" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="200.8" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="212.6" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="224.4" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="236.2" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="248.0" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="259.8" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="271.6" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="283.4" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="295.2" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="307.0" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="318.8" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="330.6" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="342.4" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="354.2" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="366.0" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="377.8" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="12" y="110" font-size="15" fill="#facc15" text-anchor="start">Pix isolado</text><text x="388" y="110" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">16</text><rect x="12.0" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="23.8" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="35.6" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="47.4" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="59.2" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="71.0" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="82.8" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="94.6" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="106.4" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="118.2" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="130.0" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="141.8" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="153.6" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="165.4" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="177.2" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="189.0" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="200.8" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="212.6" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="224.4" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="236.2" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="248.0" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="259.8" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="271.6" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="283.4" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="295.2" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="307.0" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="318.8" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="330.6" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="342.4" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="354.2" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="366.0" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="377.8" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><text x="12" y="162" font-size="15" fill="#facc15" text-anchor="start">trilha fim a fim</text><text x="388" y="162" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">8</text><rect x="12.0" y="170" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="23.8" y="170" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="35.6" y="170" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="47.4" y="170" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="59.2" y="170" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="71.0" y="170" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="82.8" y="170" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="94.6" y="170" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="106.4" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="118.2" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="130.0" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="141.8" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="153.6" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="165.4" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="177.2" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="189.0" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="200.8" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="212.6" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="224.4" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="236.2" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="248.0" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="259.8" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="271.6" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="283.4" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="295.2" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="307.0" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="318.8" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="330.6" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="342.4" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="354.2" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="366.0" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="377.8" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><text x="12" y="214" font-size="15" fill="#facc15" text-anchor="start">chave sem fornecedor</text><text x="388" y="214" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">4</text><rect x="12.0" y="222" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="23.8" y="222" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="35.6" y="222" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="47.4" y="222" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="59.2" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="71.0" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="82.8" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="94.6" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="106.4" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="118.2" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="130.0" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="141.8" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="153.6" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="165.4" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="177.2" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="189.0" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="200.8" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="212.6" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="224.4" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="236.2" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="248.0" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="259.8" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="271.6" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="283.4" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="295.2" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="307.0" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="318.8" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="330.6" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="342.4" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="354.2" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="366.0" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="377.8" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><text x="12" y="266" font-size="15" fill="#facc15" text-anchor="start">testes separados</text><text x="388" y="266" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">2</text><rect x="12.0" y="274" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="23.8" y="274" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="35.6" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="47.4" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="59.2" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="71.0" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="82.8" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="94.6" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="106.4" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="118.2" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="130.0" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="141.8" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="153.6" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="165.4" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="177.2" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="189.0" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="200.8" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="212.6" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="224.4" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="236.2" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="248.0" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="259.8" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="271.6" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="283.4" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="295.2" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="307.0" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="318.8" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="330.6" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="342.4" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="354.2" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="366.0" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="377.8" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><text x="200" y="318" font-size="15" fill="#a9b7c6" text-anchor="middle">Entre os 2 finais, quem escolhe é você</text></svg>
```

::: teorema A ordem das exigências não muda quem sobra, e muda quanto se perde no caminho
Seja $D$ um conjunto finito de desenhos e $R_1, \dots, R_n$ exigências, em que $R_i \subseteq D$ é o conjunto dos desenhos que atendem à exigência $i$. Então:
1. o conjunto dos que sobram, $R_1 \cap \dots \cap R_n$, não depende da ordem;
2. acrescentar uma exigência nunca devolve um desenho eliminado;
3. se a equipe escolhe um desenho atendendo só às primeiras $k$ exigências, ele só sobrevive às demais se já estava em $R_{k+1} \cap \dots \cap R_n$.
:::

::: demonstracao
**1.** A interseção de conjuntos é comutativa e associativa: pertencer a ela é pertencer a todos os $R_i$, e "todos" não tem ordem.

**2.** $R_1 \cap \dots \cap R_{n+1} \subseteq R_1 \cap \dots \cap R_n$, porque quem está em todos os $n+1$ está nos $n$ primeiros.

**3.** O desenho escolhido está em $R_1 \cap \dots \cap R_k$. Ele está na interseção completa se e somente se está também em cada um dos outros $R_i$.
:::

O item 3 é a rampa, escrita em símbolos. O item 2 diz como usar o pouco tempo da entrevista: comece pela exigência que **corta mais** e que toca a parte de que as outras dependem. Se ela derruba o seu desenho preferido, você soube no minuto cinco.

::: limite O que a tesoura não mostra
O modelo supõe que cada exigência responde "sim" ou "não" a cada desenho. "Medidas aptas" não responde assim. Supõe também que as exigências só cortam, e normas têm **exceções**, que devolvem opções quando aparece um fato novo. A seção "Linha a linha" trata disso. E supõe que você listou todos os desenhos, o que ninguém faz.
:::

## Seguir com a sua leitura ou parar para perguntar?
Ícaro acha que "instância dedicada" quer dizer conta própria. Ele pode seguir ou pode perguntar ao jurídico, o que custa meia página e uns dias. Quando vale a pena?

Chame de $p$ a chance de a leitura estar errada. Se ele segue e errou, paga o conserto tardio, $T$. Se pergunta, paga a pergunta e a espera, $q$, e, se estava errado, o conserto cedo, $C$. Perguntar compensa quando

$$ q + pC < pT \quad\Longleftrightarrow\quad p\,(T - C) > q . $$

```python rodar
def custo(p, agora, depois, pergunta, espera):
    """p: chance de a leitura estar errada"""
    seguir = p * depois
    perguntar = pergunta + espera + p * agora
    return seguir, perguntar


print("erro  depois  seguir  perguntar")
for p in (0.05, 0.2, 0.4):
    for depois in (20, 200):
        s, q = custo(p, agora=10, depois=depois, pergunta=2, espera=4)
        melhor = "pergunte" if q < s else "siga"
        print(f"{p:>4.0%} {depois:>7} {s:>7.0f} {q:>8.1f}  {melhor}")
```

Os valores são inventados, em milhares. Leia as linhas aos pares. Quando o conserto tardio custa 20, seguir ganha até com 40% de chance de erro. Quando custa 200, perguntar ganha já com 5%. **A sua confiança pesa menos do que o tamanho do estrago.** Quase todo mundo discute a primeira ("tenho certeza de que é isso") e esquece a segunda.

Há uma terceira saída, que a conta sugere: baixar o $T$. Se a conta do Pix for criada por código, com nome e rede em um arquivo só, refazer custa pouco, e a pergunta pode andar em paralelo. A técnica está em [aula:reversivel]. Na fala: "sigo com esta leitura porque voltar atrás custa dois dias; a outra, que custaria dois meses, eu pergunto antes".

O $T$ da fórmula só tem dinheiro. O estrago de verdade pode incluir um cliente sem acesso, uma sanção ou um vazamento. Para esses, ponha um teto, e não uma média: há erros que ninguém deve apostar.

## Do minuto ao trabalho da semana
A frase foi boa, e Ícaro foi contratado. O que acontece com ela na segunda-feira? Se ficar na memória da entrevista, some. A folha da parte "Agora você" guarda a exigência. O que falta é o caminho dela até quem constrói.

Um arranjo que cabe em uma equipe pequena, proposto por esta aula:

1. **Entrada.** Uma pessoa, com nome, acompanha as publicações do Banco Central e da autoridade de dados, e as versões dos manuais. Vinte minutos por semana.
2. **Triagem.** Ela responde a duas perguntas: vale para nós? mexe em alguma caixa? Se as duas forem "não", registra o motivo e encerra.
3. **Leitura a dois.** Engenharia e jurídico, uma hora, com o texto e o desenho abertos. Sai uma folha por exigência.
4. **Item de trabalho.** A folha vira tarefa da equipe dona da caixa, com o **acidente que evita** escrito na primeira linha. Quem programa precisa saber por que aquilo existe, porque vai tomar vinte pequenas decisões que ninguém previu.
5. **Prova.** O exame nasce junto da mudança, na mesma entrega, com a falha plantada.
6. **Volta.** Quando a norma muda, a folha aponta a caixa. Quando a caixa muda, aponta a norma.

O passo 4 parece detalhe. Na parte seguinte há um banco em que ele não aconteceu. E o passo 6 funciona nos dois sentidos: um dia alguém vai propor juntar as duas contas para economizar, e a folha é o que impede que a economia desfaça a proteção sem querer.

## Quanto tempo um buraco fica aberto antes de alguém ver
O exame da Araçá roda todo dia. A planilha antiga era anual. Quanto vale a diferença?

::: teorema A exposição média
Um buraco aparece em um instante qualquer, uniforme, dentro de um intervalo de duração $I$ entre dois exames. Cada exame que olha para ele o acha com probabilidade $a > 0$, de modo independente. O tempo médio até a descoberta é
$$ \frac{I}{2} + I\,\frac{1-a}{a} . $$
:::

::: demonstracao
O tempo até o próximo exame é uniforme em $[0, I]$, com média $I/2$. Se ele falha, espera-se mais $I$, e assim por diante. O número de falhas antes do primeiro acerto é geométrico, com média $\sum_{k\ge 0} k(1-a)^k a = (1-a)/a$. A média da soma é a soma das médias.
:::

```python rodar
import random


def media_aberta(intervalo, acha, vezes=40000):
    s, soma = random.Random(4), 0
    for _ in range(vezes):
        espera = s.uniform(0, intervalo)
        while s.random() > acha:
            espera += intervalo
        soma += espera
    return soma / vezes


def conta(intervalo, acha):
    return intervalo / 2 + intervalo * (1 - acha) / acha


print("intervalo  acha  conta  sorteio")
for dias, acha in ((365, 1), (30, 1), (1, 1), (30, 0.5), (1, 0.5), (1, 0.1)):
    print(f"{dias:>6} d {acha:>6.0%} {conta(dias, acha):>6.1f} {media_aberta(dias, acha):>7.0f}")
```

A coluna "sorteio" confere a fórmula com 40 mil simulações, arredondadas. Um exame anual perfeito deixa o buraco aberto por meio ano, em média. Um diário que acerta metade das vezes, por um dia e meio. Frequência ganha de perfeição, e com folga.

Até aparecer o caso que a fórmula exclui.

::: teorema Repetir não aumenta o que se olha
Se o exame só olha uma fração $c$ dos lugares em que o buraco pode estar, e o buraco cai em qualquer lugar com igual chance, então, depois de quantos exames forem, a chance de tê-lo achado nunca passa de $c$.
:::

::: demonstracao
Com probabilidade $1-c$, o buraco está fora do que é olhado, e nenhum exame o acha. Com probabilidade $c$, está dentro, e depois de $n$ exames foi achado com probabilidade $1-(1-a)^n \le 1$. O total é $c\,(1-(1-a)^n) \le c$.
:::

Um exame diário que olha 1% do problema continua cego para 99% dele, para sempre, com 365 relatórios verdes por ano. Guarde esse número. Ele volta em um caso real.

# linhas
## Uma alínea de 31 palavras esconde seis perguntas de desenho
O requisito A do caso vem de uma alínea curta. Leia-a como se lê uma assinatura de função: cada palavra é um parâmetro que alguém precisa preencher. A coluna da direita é leitura desta aula.

| O que está escrito [@cmn4893, art. 3º-A, I, "b"] | A pergunta que abre | Quem sabe responder |
|---|---|---|
| "no caso de comunicação eletrônica de dados na Rede do Sistema Financeiro" (é a condição do inciso) | A Araçá troca mensagens com essa rede? Direto, por provedor ou pela cooperativa central? | Quem cuida da ligação com o Banco Central |
| Isolamento **físico** | O que é físico em nuvem: máquina, rede, zona, conta? | Jurídico, com a engenharia na mesa |
| e **lógico** | Quem consegue entrar dos dois lados? | Segurança |
| do **ambiente Pix** | A antifraude está dentro? E o extrato? E a cópia para o relatório? | Arquitetura |
| dos **demais sistemas** da instituição | O sistema que paga a conta de luz do prédio também conta como demais? Conta. | Ninguém discute, e muita gente esquece |
| **instância dedicada** e apartada, em nuvem | Conta, assinatura, agrupamento, máquina? | Jurídico assina, arquitetura propõe |

A primeira linha merece um minuto. O inciso trata de quem se comunica pela rede. Uma cooperativa singular pode participar do Pix por meio de outra instituição, e a resposta muda quem executa cada controle. A resolução considera relevante o serviço de comunicação com essa rede **qualquer que seja a forma de conexão** [@cmn4893, art. 22-B, § 1º], o que sugere que contratar um provedor não tira o assunto da mesa. Sugere, e não resolve: é a primeira pergunta para o jurídico da Araçá.

A quarta linha é a que mais muda o quadro. A alínea protege um "ambiente" e não diz onde ele termina. Se a antifraude lê e decide dentro do pagamento, há um bom argumento para que more junto. Se o relatório de vendas lê uma cópia no dia seguinte, há um bom argumento para que more fora e receba os dados por uma porta estreita. **A fronteira do ambiente é uma decisão de arquitetura com consequência jurídica.** Desenhe-a com uma linha e escreva por que cada caixa está de um lado ou do outro.

```svg alt="Uma linha tracejada cerca o ambiente Pix com pagamento, antifraude e chaves; portal e relatório ficam fora e recebem dados por uma porta única" legenda="A linha amarela é a fronteira. Pergunte a cada caixa de dentro por que ela precisa estar ali, e a cada seta que cruza a linha quem a autorizou."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="12" y="38" width="212" height="250" rx="12" fill="#1a1d14" stroke="#facc15" stroke-width="3" stroke-dasharray="9 6"/><text x="118" y="26" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">ambiente Pix</text><rect x="28" y="54" width="128" height="60" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2" /><text x="92" y="90" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">pagamento</text><rect x="28" y="130" width="128" height="60" rx="9" fill="#43242a" stroke="#fb8b8b" stroke-width="2" /><text x="92" y="166" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">antifraude</text><rect x="28" y="206" width="128" height="60" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2" /><text x="92" y="242" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">chaves</text><rect x="184" y="120" width="78" height="72" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2" /><text x="223" y="151" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">porta</text><text x="223" y="172" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">única</text><text x="330" y="26" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">fora</text><rect x="296" y="62" width="94" height="56" rx="9" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><text x="343" y="96" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">portal</text><rect x="296" y="192" width="94" height="56" rx="9" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><text x="343" y="226" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">relatório</text><path d="M262 140C282 134 278 96 288 92" fill="none" stroke="#a9bdd3" stroke-width="2.5"/><path d="M294 90l-11 -2 5 11z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M262 140C282 134 278 96 288 92"/></circle><path d="M262 172C282 178 278 214 288 218" fill="none" stroke="#a9bdd3" stroke-width="2.5"/><path d="M294 220l-6 -9 -5 10z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M262 172C282 178 278 214 288 218"/></circle></svg>
```

## A trilha "de ponta a ponta" são três exigências, e a terceira é a esquecida
O requisito B vem do § 7º, que tem três incisos [@cmn4893, art. 3º, § 7º]:

1. trilhas do processamento **fim a fim**, com registros que ajudem a achar falhas e comportamentos atípicos;
2. prazo de guarda **definido** conforme o tipo de processamento;
3. guarda **segura** dessas trilhas.

"Ligar a trilha em Dados" atende um pedaço do primeiro. Para seguir uma operação pelas três caixas, o mesmo identificador precisa atravessá-las. Três registros completos, cada um com o seu número, são três histórias que ninguém consegue juntar às duas da manhã.

O segundo inciso parece livre. No Pix, o manual já preencheu parte dele: 10 anos para as mensagens trocadas com o canal, com a assinatura e os dados do certificado; 2 anos para as consultas ao diretório de chaves; horário sempre em UTC, o horário de referência mundial [@manualseg2026, p. 41-42]. O manual acrescenta que o Banco Central pode pedir os dados decifrados. Uma cópia cifrada cuja chave se perdeu não é uma trilha.

O terceiro é onde o desenho falha em silêncio. Se quem administra o sistema também pode apagar o registro, a trilha prova o que essa pessoa quiser. Em uma entrevista, "quem pode apagar isto?" é uma pergunta de dez segundos que mostra experiência. E a guarda longa bate em outro direito: registro com dado pessoal não pode crescer sem motivo, como [aula:lgpd] mostra com contas.

## Uma exceção pode devolver o que a regra tirou
A tesoura da parte anterior só cortava. O direito não funciona só assim. A regra geral vale **até** aparecer uma exceção, e a exceção pode ter outra dentro.

Breaux e Antón mediram o tamanho disso. Nas 55 páginas da regra de privacidade que estudaram, duas pessoas extraíram 300 regras de acesso, com 1.894 condições. As exceções explícitas eram 58. Quando traduzidas em "esta regra cede àquela", viraram mais de **12.205** prioridades entre pares de regras. A extração tomou cerca de 55 horas, metade delas só para as prioridades [@breaux2008, p. 12].

Denis Merigoux, Nicolas Chataing e Jonathan Protzenko fizeram dessa estrutura o centro de uma linguagem de programação para leis, a Catala. Cada definição tem um caso geral e exceções aninhadas. Se duas exceções valem ao mesmo tempo e ninguém disse qual vence, o programa **para com erro**, em vez de escolher em silêncio [@merigoux2021, p. 10, 12]. O programa abaixo imita essa ideia em poucas linhas, com o alcance da resolução.

```python rodar
def decidir(fatos, regras):
    """regras: (nome, condição, resposta, exceções)"""
    valem = []
    for nome, condicao, resposta, excecoes in regras:
        if condicao(fatos):
            dentro = decidir(fatos, excecoes)
            valem.append(dentro or (resposta, nome))
    if len(valem) > 1:
        raise ValueError(f"conflito: {[v[1] for v in valem]}")
    return valem[0] if valem else None


fora = {"instituição de pagamento", "consórcio", "corretora de câmbio"}
regras = [
    (
        "art. 1º",
        lambda f: f["autorizada"],
        "CMN 4.893",
        [
            ("parágrafo único", lambda f: f["tipo"] in fora, "outra regra do Banco Central", []),
        ],
    ),
]
for tipo in ("cooperativa de crédito", "consórcio"):
    fatos = {"autorizada": True, "tipo": tipo}
    print(tipo, "->", *decidir(fatos, regras))

regras.append(("contrato", lambda f: f["autorizada"], "regra do contrato", []))
try:
    decidir({"autorizada": True, "tipo": "banco"}, regras)
except ValueError as erro:
    print(erro)
```

A cooperativa cai na regra geral. A administradora de consórcio também é autorizada pelo Banco Central, e o parágrafo único a manda para outra regulamentação [@cmn4893, art. 1º, parágrafo único]. Um fato novo **retirou** uma conclusão. Na lógica das provas de matemática isso não acontece: o que está demonstrado continua demonstrado. No direito acontece todo dia, e por isso "a 4.893 vale para instituição financeira" é uma frase incompleta.

A última linha mostra o caso útil. Um contrato também diz alguma coisa sobre o mesmo assunto, e ninguém escreveu qual prevalece. O programa recusa. Uma equipe, na mesma situação, costuma escolher a que já estava implementada e seguir. Prefira a recusa: escreva "conflito: resolução e contrato, sem ordem definida" e leve a pergunta.

## Traduzir com quem conhece a lei, na mesma mesa
O mesmo artigo sobre a Catala conta como a tradução costuma ser feita. Em órgãos franceses, o jurídico escreve uma especificação em texto, e a equipe de sistemas programa a partir dela, muitas vezes sem voltar à lei. As entrevistas mostraram que a divisão é uma ficção: a especificação sai ambígua, e os dois lados passam horas ao telefone [@merigoux2021, p. 23].

A proposta dos autores é pôr as duas pessoas diante do mesmo arquivo, com o parágrafo da lei ao lado do trecho que o executa. Ao fazer isso com os benefícios familiares da França, acharam um erro em um simulador usado como fonte aberta: um teto de renda era aplicado a famílias com um filho nos territórios ultramarinos, onde a lei o dispensa [@merigoux2021, p. 26].

Dois cuidados impedem o entusiasmo. A leitura do código foi testada com 18 estudantes de direito. Os autores plantaram um erro, trocando "menor ou igual" por "maior ou igual". Dos 7 que declararam que o código fazia exatamente o que a lei dizia, 2 perceberam [@merigoux2021, p. 23-25]. Eles acharam o resultado animador, depois de duas horas de contato. Vale ler do outro lado: **cinco de sete não viram a regra invertida**. Pôr o jurídico para "validar" uma tela de configuração em uma reunião de meia hora tem esse risco.

O segundo cuidado é o alcance. A linguagem foi feita para leis que já são cálculos, como imposto e benefício. "Medida apta" e "instância apartada" não são. Quanto de uma norma pode virar teste automático é assunto de [aula:normacodigo].

## Um método acha o que a leitura corrida pula
Vale a pena ter um método, ou ler com cuidado resolve? Priscila Engiel comparou as duas coisas em sua tese na PUC-Rio. Cinco pessoas com experiência em requisitos receberam sete páginas de lei e uma lista de requisitos prontos. Duas trabalharam do seu jeito, e três seguiram um processo de anotar o texto antes de comparar.

As duas sem método foram direto: liam um trecho da lei e o comparavam com a lista. Acharam 4 e 7 dos 10 requisitos funcionais que faltavam, e **nenhum** dos 4 não funcionais. As três com método acharam de 7 a 10 dos primeiros e 3 ou 4 dos outros, com alguns minutos a mais [@engiel2018, p. 102-103]. Cinco pessoas não provam uma diferença, e o gabarito era da própria autora. O detalhe do zero é o que interessa.

Requisito não funcional é o "como": com que segurança, por quanto tempo, com que rastro. É a maior parte do que uma regra bancária pede. Quem compara trecho a trecho procura **funções** na lei e passa por cima dos adjetivos. Um antídoto de dois minutos: antes de olhar o seu desenho, sublinhe no texto só os adjetivos e os advérbios. "Dedicada", "apartada", "segura", "tempestiva", "fim a fim", "no mínimo". Cada um vira uma pergunta.

## A norma tem um calendário, e o calendário também se programa
"Vale para nós?" tem uma irmã: "**vale quando?**". Na mesma folha da Araçá há três datas.

```sql rodar
create table exige(item text, fonte text, desde date);
insert into exige values
 ('isolar o ambiente Pix', 'CMN 4.893', '2026-03-01'),
 ('teste de intrusão por ano', 'CMN 4.893', '2026-03-01'),
 ('homologação separada', 'Manual 1.1 a', '2027-02-07'),
 ('teste por semestre', 'Manual 1.1 e', '2027-02-07'),
 ('chaves em cofre físico', 'Manual 1.1 c', '2027-03-08'),
 ('vigia 24 horas', 'Manual 1.1 d', '2027-03-08');
select dia, count(*) filter (desde <= dia) as valendo,
  count(*) filter (desde > dia) as por_vir,
  min(desde) filter (desde > dia) as proxima
from exige, (values (date '2026-12-30'),
  (date '2027-02-10'), (date '2027-03-10')) d(dia)
group by dia order by dia;
```

No dia desta leitura, duas das seis linhas já venceram o prazo de adaptação e quatro ainda vão vencer. A consulta serve para planejar e para responder com precisão. "Não temos homologação separada" muda de sentido conforme o dia: em dezembro é um plano, em 8 de fevereiro é uma falha.

A data pode ainda esconder ambiguidade. Raphaël Monat, Aymeric Fromherz e Denis Merigoux mostram que somar meses ou anos dá respostas diferentes conforme a ferramenta. Dois anos depois de 29 de fevereiro de 2004 é 28 de fevereiro de 2006 em uma biblioteca comum de Java e 1º de março em um utilitário comum de Linux [@monat2024, p. 2]. Quem calcula "cinco anos a partir da data do teste", prazo da resolução para guardar o resultado do teste de intrusão [@cmn4893, art. 23, X], esbarra nisso uma vez a cada quatro anos. A saída cabe em uma linha: some, e apague **depois** da maior das duas datas.

## Uma prova tem quatro medidas
"Mostre-me", pediu Marlene. O que torna uma prova boa? Das partes anteriores saem quatro perguntas. O quadro é da aula.

| Medida | Pergunta | Na Araçá |
|---|---|---|
| Objeto | Ela olha o sistema ou olha alguém falando do sistema? | Configuração lida, e não planilha |
| Cobertura | Que fração do que a exigência pede ela vê? | Contas e trilha; não vê senhas nem pessoas |
| Alcance no tempo | De quando é, e com que frequência se refaz? | Todo dia; resultado guardado com data |
| Capacidade de achar | Se eu criar a falha de propósito, ela aparece? | Ainda não testado |

A quarta linha é a que quase ninguém responde. Um exame que nunca reprovou pode ser sinal de casa em ordem ou de exame quebrado, e os dois relatórios são iguais. O jeito de saber é plantar uma falha em ambiente seguro, por exemplo um recurso do portal criado de propósito na conta do Pix de homologação, e conferir se o alarme toca. Um trabalho de medição sobre lojas virtuais, contado adiante, fez isso com selos de segurança.

Há ainda uma medida que depende de onde você está. Sâmmara Ferrão, em dissertação na Universidade de Brasília, transformou a LGPD em 129 requisitos de privacidade e tentou verificar, pela documentação e pelas telas públicas, quantos três grandes bancos cumpriam na jornada do Open Banking. Em um deles, **40%** dos requisitos não puderam ser avaliados com o que se via de fora [@ferrao2022, p. 82]. Quem fiscaliza de longe tem o mesmo limite. Uma prova boa é também uma prova que outra pessoa **consegue** ver.

Proibições pedem uma prova diferente. Para "nenhum prestador acessa a chave privada", a configuração diz quem tem permissão, e o teste **tenta** usar a chave com a identidade do prestador e guarda a recusa. As duas juntas valem mais do que qualquer uma.

## Prova é um argumento, e argumento tem um elo fraco
O exame diz: "a conta do Pix só tem recursos do Pix". Daí até "cumprimos o artigo 3º-A" há um caminho de frases, e cada uma pode ser atacada.

1. O exame leu a configuração **verdadeira**. (E se ele leu a de homologação?)
2. A lista do que é "recurso do Pix" está **certa**. (Quem a mantém?)
3. Conta separada **significa** ambiente isolado. (É a leitura; quem a assinou?)
4. O ambiente isolado é o que o artigo **pede** desta casa. (É o alcance.)

Escrever a cadeia inteira, com afirmação, argumento e evidência, é prática da segurança de sistemas críticos e tem nome: **caso de garantia** [@rushby2015]. Para uma entrevista, use a versão curta: diga em voz alta o elo de que você tem menos certeza. Na Araçá, é o segundo. Um recurso do portal criado na conta errada **e** posto por engano na lista do Pix passa pelo exame todos os dias.

O hábito muda o investimento. A equipe que acha a prova fraca costuma pedir um exame mais frequente. A cadeia mostra que o problema estava na lista, e frequência não conserta lista.

## Dúvida séria tem para quem perguntar
O jurídico não é o fim da linha. A Lei de Introdução às Normas do Direito Brasileiro diz que as autoridades públicas devem agir para aumentar a segurança na aplicação das normas, inclusive por regulamentos, súmulas e **respostas a consultas**, e que esses instrumentos vinculam o próprio órgão até serem revistos [@lindb, art. 30]. Diz também que uma interpretação nova, que imponha dever novo sobre texto indeterminado, deve prever transição quando ela for indispensável [@lindb, art. 23].

O que isso garante a uma cooperativa em um caso concreto é pergunta jurídica, e a aula não a responde. Para a entrevista, serve de lembrete: existe um caminho entre "decidimos sozinhos" e "ficamos parados". Ler o voto que justificou a norma vem antes dele, e custa uma hora. O voto da mudança de 2025 lista o isolamento de Pix e STR entre os requisitos que fortalecem a proteção da infraestrutura crítica do sistema financeiro [@votocmn88, p. 4]. É a intenção, escrita por quem propôs. Ela ajuda a escolher entre duas leituras possíveis da letra.

# quebre
## O banco que tinha a exigência e não contou à engenharia
Um banco digital britânico cresceu de 43 mil clientes em 2017 para 3,6 milhões em 2023. O regulador achou fracos os controles contra crime financeiro e, em 17 de setembro de 2021, impôs uma exigência curta: **não abrir conta nova para cliente de risco alto** até melhorar. O que segue está na decisão publicada em 2024 [@fcastarling2024, p. 2, 6, 8-14].

Do dia da exigência até a decisão, o banco abriu 54.359 contas para 49.183 clientes de risco alto ou maior. A multa, que cobre também o problema da próxima seção, foi de 28,9 milhões de libras.

Por que uma frase tão clara falhou? Uma consultoria independente, contratada depois, listou as causas. Leia-as com as cinco peças da aula na mão.

| O que a decisão relata [@fcastarling2024, p. 9-13] | A peça que faltou |
|---|---|
| As equipes de engenharia, que mudariam os sistemas, **não foram informadas de que a exigência existia** | Escolha: ninguém ligou texto e desenho |
| Membros da direção tinham entendimentos diferentes sobre quem respondia por ela | Leitura sem dono |
| A auditoria interna só soube no fim de 2022 | Prova sem quem a pedisse |
| Não havia programa formal para verificar se a exigência era cumprida | Prova que não existia |
| Relatórios tratavam, às vezes, de como reduzir ou retirar a exigência | A energia foi para o lugar errado |

Repare que o texto não era ambíguo no essencial, e tinha 20 itens definindo o que contava como risco maior. Clareza não atravessa um organograma sozinha. A verificação diária automática ficou pronta em 31 de maio de 2023, vinte meses depois. O primeiro mês sem nenhuma conta irregular foi comunicado em abril de 2024.

Se Marlene perguntar "como a sua equipe fica sabendo de uma norma nova?", esta é a história por trás da pergunta. A resposta boa tem nomes: quem lê, quem traduz, em que reunião isso vira item de trabalho e quem confere depois.

O que não se sabe: a decisão é a versão do regulador, aceita pelo banco. Ela não diz o que as equipes de engenharia teriam feito se soubessem.

## Saber não é o mesmo que conseguir manter
"Aqui não aconteceria, somos grandes." Kosenkov e colegas entrevistaram nove pessoas de três empresas europeias com mais de 10 mil empregados cada, duas delas financeiras, sobre como analisam o impacto de uma lei nova, a de acessibilidade. As três têm grupos com jurídico, arquitetura e especialistas. E relatam oito dificuldades [@kosenkov2024, p. 5, 10-12].

Três delas cabem na entrevista. A leitura feita pelo grupo central é **refeita** por cada time que implementa, e ninguém confere se deu igual. Pouco do que se aprendeu com a lei anterior foi escrito. E a conformidade conquistada se perde: uma pessoa conta que a empresa era boa em acessibilidade quinze ou vinte anos atrás, e que as coisas escorregam quando não há estrutura para o trabalho contínuo.

A terceira é o motivo do exame diário. Cumprir no dia do lançamento e deixar de cumprir em silêncio são fases normais da vida de um sistema. O desenho que você defende precisa mostrar a segunda.

## O alarme que nunca tocava parecia uma casa em ordem
O mesmo banco comparava os clientes com a lista oficial de pessoas sob sanção financeira. O sistema existia desde 2017, rodava a cada 14 dias e não reclamava. Em janeiro de 2023, uma revisão interna percebeu que ele não tinha emitido **nenhum** alerta para pessoas físicas em sete meses.

Uma configuração errada, de 20 de julho de 2017, fazia o sistema comparar os clientes só com quem tinha cidadania ou residência britânica. Eram **39 das 3.088** pessoas da lista [@fcastarling2024, p. 16-18]. Pouco mais de 1%, por cinco anos e meio.

```svg alt="Um painel com 100 quadrados em que 1 está aceso: o sistema olhava 39 das 3.088 pessoas da lista, por cinco anos e meio" legenda="Cada quadrado vale cerca de 31 pessoas da lista. O sistema rodava, terminava e dizia nada encontrado sobre o único quadrado aceso."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">A lista tinha 3.088 pessoas</text><rect x="30.0" y="44" width="13" height="24" rx="3" fill="#facc15" stroke="#facc15" stroke-width="1.5"/><rect x="47.2" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="64.4" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="81.6" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="98.8" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="116.0" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="133.2" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="150.4" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="167.6" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="184.8" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="202.0" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="219.2" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="236.4" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="253.6" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="270.8" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="288.0" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="305.2" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="322.4" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="339.6" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="356.8" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="30.0" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="47.2" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="64.4" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="81.6" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="98.8" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="116.0" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="133.2" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="150.4" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="167.6" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="184.8" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="202.0" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="219.2" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="236.4" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="253.6" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="270.8" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="288.0" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="305.2" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="322.4" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="339.6" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="356.8" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="30.0" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="47.2" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="64.4" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="81.6" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="98.8" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="116.0" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="133.2" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="150.4" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="167.6" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="184.8" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="202.0" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="219.2" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="236.4" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="253.6" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="270.8" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="288.0" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="305.2" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="322.4" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="339.6" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="356.8" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="30.0" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="47.2" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="64.4" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="81.6" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="98.8" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="116.0" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="133.2" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="150.4" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="167.6" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="184.8" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="202.0" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="219.2" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="236.4" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="253.6" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="270.8" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="288.0" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="305.2" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="322.4" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="339.6" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="356.8" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="30.0" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="47.2" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="64.4" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="81.6" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="98.8" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="116.0" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="133.2" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="150.4" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="167.6" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="184.8" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="202.0" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="219.2" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="236.4" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="253.6" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="270.8" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="288.0" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="305.2" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="322.4" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="339.6" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="356.8" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="30" y="218" width="13" height="16" rx="3" fill="#facc15"/><text x="52" y="231" font-size="15" fill="#facc15" text-anchor="start">39 comparadas com os clientes</text><rect x="30" y="242" width="13" height="16" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><text x="52" y="255" font-size="15" fill="#a9b7c6" text-anchor="start">3.049 nunca olhadas</text><text x="200" y="284" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">5 anos e meio com essa configuração</text></svg>
```

Aplique o segundo teorema da parte anterior: com cobertura de 1,3%, rodar todo dia em vez de a cada 14 não teria mudado quase nada. O relatório dizia "nenhum encontrado" e omitia "entre 39". E houve aviso. Em março de 2021, o regulador já tinha escrito ao banco que, na prática, a comparação só cobria pessoas ligadas ao Reino Unido, ao contrário do que dizia a política interna [@fcastarling2024, p. 15]. A falha foi reencontrada quase dois anos depois. Um achado sem dono e sem data vira um papel a mais.

A decisão registra que não havia método para testar o sistema nem registro de teste algum, e que ninguém acompanhava o volume de alertas.

Depois da correção, a revisão de 3,5 milhões de clientes gerou cerca de 48 mil alertas para análise [@fcastarling2024, p. 17]. Alerta não é culpa, e a maior parte pode ser coincidência de nome; a decisão fala em ao menos uma pessoa sancionada com conta.

Duas defesas baratas saem daqui:

- **Diga o denominador.** "Zero alertas entre 3.088 nomes comparados" é uma frase que alguém consegue estranhar quando o número cai para 39.
- **Plante um caso.** Um cliente fictício com o nome de alguém da lista, em ambiente seguro, precisa disparar o alarme toda semana. Silêncio vira falha.

## Selos de segurança emitidos com o buraco aberto
Talvez um exame feito por fora resolvesse. Sazzadur Rahaman, Gang Wang e Danfeng Yao testaram a ideia no mundo dos cartões. Construíram uma loja virtual de mentira em que podiam ligar e desligar 35 falhas ligadas à norma do setor. Depois contrataram seis serviços que examinam lojas e emitem certificado.

Os seis certificaram servidores que ainda tinham falhas graves. Os relatórios de cinco deles não seguiam as próprias diretrizes de exame [@rahaman2019, p. 1-2]. E, em uma varredura leve de 1.203 lojas reais, 86% tinham ao menos uma violação que deveria impedir a conformidade.

Eles fizeram com os examinadores o que o quadro das quatro medidas pede: criar a falha e ver se ela aparece. É a pergunta a fazer sobre o selo de um fornecedor. "Certificado, sim. **Que falhas esse exame já provou que encontra?**" O artigo é de 2019, e os serviços podem ter melhorado.

## Duas contas, um administrador
Volte aos dois desenhos que sobraram do programa. O mais barato tem conta própria e o mesmo administrador nas duas. O exame diário da Araçá passa, verde, porque ele compara contas. A letra foi atendida.

Agora roube a senha dessa pessoa. O atacante entra no portal, que recebe visitas da internet inteira, e dali na conta do Pix. O isolamento existia no diagrama de rede e sumia no diagrama de pessoas.

O conserto não é acrescentar "administrador separado" à lista e fechar. É escrever, ao lado de cada exigência, **o acidente que ela evita**, e percorrer o desenho com ele: "alguém tomou o portal; mostre o caminho até o Pix". Se houver caminho, há trabalho. O ambiente pode estar isolado para um auditor e aberto para um invasor. A técnica de percorrer o ataque está em [aula:ameaca], e a de não confiar pela posição na rede, em [aula:zerotrust].

## A inteligência artificial que leu a norma por você
É tentador colar a resolução em um assistente e pedir a lista de requisitos. O que se mediu até aqui?

Varun Magesh e colegas, das universidades Stanford e Yale, testaram ferramentas jurídicas pagas, que buscam em bases de leis antes de responder. Elas inventaram ou atribuíram errado entre **17% e 33%** das vezes, menos do que um modelo geral e muito mais do que a propaganda prometia [@magesh2024, p. 1]. O direito testado é o dos Estados Unidos, e as versões são de 2024.

Aniket Kesari e colegas foram direto ao nosso assunto: dar a um modelo o trecho de uma lei de privacidade e 30 descrições de uso de aplicativos, e perguntar quais precisavam mudar. O acerto foi de 53% com pergunta seca e de 67% quando se pedia o raciocínio antes. Das 12 mudanças propostas pelo modelo, 8 respeitavam a lei, e só 2 também eram coerentes com o resto do sistema [@kesari2025, p. 5-6]. É um estudo pequeno, com um modelo de 2024.

Os modelos mudam depressa, e esses números envelhecem. A regra de uso resiste: a ferramenta serve para **achar trechos candidatos**. Cada um deles se abre na fonte oficial, com data, antes de entrar na coluna do texto. Em uma entrevista, citar um artigo que não existe custa mais do que dizer "não lembro o número".

## "Dono" quer dizer duas coisas
Michael Dorner e colegas levaram um desenho de arquitetura para quem audita impostos. Reuniram 2.518 componentes de uma empresa grande, 16.533 dependências, o time dono de cada componente e o país do time. O objetivo era mostrar quando uma filial usa software de outra, o que pode ser tributado. Quatro especialistas, dois auditores e dois consultores, avaliaram [@dorner2026, p. 1, 5].

Todos acharam que o desenho dava um ponto de partida objetivo para a conversa. E quase tudo o que veio depois foi mal-entendido de palavra. Para a engenharia, "dono" é o time que mantém. Para o direito, é quem responde pelo bem. O grupo rejeitou também a contagem: mais setas não quer dizer mais valor [@dorner2026, p. 12-14].

São quatro pessoas, um país e um assunto fiscal. A lição que levo para o quadro da entrevista é modesta. "Responsável", "ambiente", "crítico" e "relevante" têm um sentido na sua equipe e outro na resolução. Serviço **relevante**, por exemplo, é uma categoria da CMN 4.893 com efeitos próprios, como comunicar a contratação ao Banco Central em até dez dias [@cmn4893, art. 15]. Dizer "o Pix é relevante" para um auditor, sem querer, é fazer uma afirmação jurídica.

## A pessoa que o artigo protege não estava na reunião
Abel, o cooperado do começo da aula, teve o Pix bloqueado e ninguém soube dizer o motivo. Em quase todo desenho que passa por uma banca, ele aparece como uma seta que entra. As normas o veem de outro modo: isolamento, trilha e revisão existem porque alguém como ele perde dinheiro ou fica sem acesso.

Isso cria um conflito que a folha precisa mostrar. A mesma trilha que permite explicar o bloqueio a Abel guarda o que ele comprou, quando e onde. A mesma separação que protege o dinheiro dele pode deixar o atendimento sem ver o que houve. A atendente responde "o sistema bloqueou", porque a conta do Pix não conversa com a dela.

O desenho pode resolver. O ambiente isolado publica para fora uma informação pequena: a operação, a situação, o tipo de motivo e o horário. A atendente lê isso, e não a trilha. Quem investiga lê a trilha, com registro de quem leu. Na fala, são quinze segundos: "o Pix fica isolado, e a explicação para o cooperado sai por uma porta própria, porque segurança que não se explica vira reclamação no Banco Central".

Pergunte por essa pessoa em toda exigência. **Quem fica melhor se cumprirmos isto? E quem fica pior, se cumprirmos mal?** A segunda pergunta costuma achar o defeito antes da auditoria.

## Quando a norma vira escudo
Há um uso ruim da regulação que nenhum exame pega: encerrar a conversa. "O Banco Central não deixa" é uma frase forte, e muitas vezes ninguém a conferiu. Ela serve para recusar uma mudança cara, manter um fornecedor ou evitar uma tecnologia que assusta.

Quem perde é quem não tem como verificar: a pessoa recém-chegada, a área pequena, a cliente que pede uma exceção. A proteção é a mesma frase de cinco peças. "Qual trecho? Lido quando? Quem assinou essa leitura?" Feita com cortesia, a pergunta serve à norma, porque separa o que ela manda do que alguém preferia que mandasse.

O escudo tem uma versão simpática, que é cumprir para o fiscal ver. O papel fica perfeito, o risco fica onde estava, e quem paga é a pessoa que o artigo queria proteger. Um programa público que seguiu rodando apesar de um parecer contrário, com dano a milhares de pessoas, está contado em [aula:limitesdiscordar].

## O custo cai diferente sobre quem é pequeno
Centro de operações 24 horas, cofre físico de chaves, teste de intrusão por semestre: a lista do manual é a mesma para o maior banco do país e para um participante pequeno do Pix. O manual aceita solução ou serviço **equivalente** em dois desses itens [@manualseg2026, p. 10], e a resolução deixa um sistema cooperativo ter política única [@cmn4893, art. 2º, § 2º]. São portas para dividir custo.

Uma candidata que diz "a Araçá sozinha não sustenta uma vigia 24 horas; eu proporia contratar em conjunto com a central, e estas são as cláusulas" mostrou que lê a norma pensando em gente e dinheiro. A aula não mediu quanto isso custa, e não encontrou nesta busca um número público para cooperativas brasileiras. O voto que aprovou a mudança também não traz análise de impacto, como [aula:mapanormas] registra.

# agora
## A folha da Araçá, preenchida
Uma folha por exigência, e não por norma. Esta é a do requisito A. O caso e os valores são inventados; as normas são as que lemos.

| Campo | O que a Araçá escreveu |
|---|---|
| Fonte | CMN 4.893, art. 3º-A, I, "b". Lida em 30/12/2026 no portal do Banco Central |
| Anexos seguidos | Manual de Segurança, volume II, versão 6.01, seção 1.1 |
| Alcance | Somos instituição autorizada. Forma de ligação com a rede: **a confirmar com a central** |
| Acidente que evita | Alguém toma o portal e chega ao Pix |
| Leitura | Conta de nuvem própria, rede própria, administração própria |
| Quem assina a leitura | Dra. Paula, jurídico. Vale até a próxima mudança do texto |
| Escolha e preço | Conta nova, 3 mil por mês; duas pessoas a mais na escala de acesso |
| O que recusamos | Mesma conta com regras de acesso: difícil sustentar que é apartada |
| Prova | Exame diário das duas contas e das duas listas de administradores |
| O que a prova não vê | Senha compartilhada, acesso físico, combinação entre pessoas |
| Falha plantada | Todo mês, em homologação: um recurso do portal na conta do Pix |
| Pendência | Homologação separada da produção, até 07/02/2027 |

Três campos fazem a diferença: "acidente que evita", "o que a prova não vê" e "a confirmar". São os que uma planilha de conformidade costuma não ter.

## Monte o seu minuto
Escolha **uma** exigência que mexa na primeira caixa do seu desenho e complete:

1. "O texto [tal], lido em [data], pede [resumo com as suas palavras]."
2. "Vale para nós porque [motivo]. O que ainda confirmo é [dúvida]."
3. "Lemos isso como [leitura]. Quem responde por ela é [papel]."
4. "Por isso esta caixa [muda assim], e o preço é [custo]."
5. "Eu mostro com [prova], que não enxerga [limite]."

Grave, ouça e corte. O que sai primeiro é a sigla. Se não lembrar o número do artigo, diga o assunto e o efeito, como a primeira passada ensinou. Como dividir esse minuto com o custo está em [aula:custo60], e onde ele cai no roteiro, em [aula:metodosd].

## Sete perguntas que vêm depois do minuto
Quem conduz raramente para na primeira resposta. Estas são perguntas prováveis, na experiência de prática desta aula, com uma direção para cada uma.

**"Como você sabe que essa regra vale para nós?"** Volte ao artigo 1º e às exclusões dele, antes do artigo que você citou. Alcance errado derruba tudo o que vem depois.

**"E se o regulador discordar da sua leitura?"** Diga o que muda: "a conta vira outra coisa, e o contrato entre as caixas continua igual, porque elas só conversam por mensagem". Uma boa fronteira torna a leitura barata de trocar.

**"Isso não é exagero para o nosso tamanho?"** Separe o que o texto fixa do que ele gradua pelo porte. A política deve ser compatível com porte, risco e complexidade [@cmn4893, art. 2º, § 1º]. O isolamento do Pix não traz essa ressalva na alínea.

**"Quem está errado aqui, a área de negócio ou o jurídico?"** É um convite para tomar partido. Responda com a decisão pendente: que leitura falta, quem a dá e até quando o projeto anda sem ela.

**"Como eu provo isso daqui a dois anos?"** Resultado do exame guardado com data, versão da regra testada e versão do manual seguido. O documento com o teste de intrusão e o plano de correção fica disponível por cinco anos [@cmn4893, art. 23, X].

**"O fornecedor diz que já é certificado."** Pergunte o que o certificado cobre, de quando é e que falha ele já provou que encontra. A instituição continua responsável pela segurança e pelo cumprimento da norma no serviço contratado [@cmn4893, art. 14].

**"Você já fez isso de verdade?"** Se não fez, diga. "Nunca implantei um ambiente Pix. Já separei dois sistemas que dividiam credenciais, e a parte difícil foi descobrir quem usava cada uma." A ponte honesta entre o que você viveu e o caso é assunto de [aula:transferir].

## Exercícios
::: exercicio 1. Ache a peça que falta
Diga qual das cinco peças falta em cada fala. (a) "O jurídico confirmou que o artigo pede conta separada, então criamos a conta, por 3 mil ao mês." (b) "O Manual, versão 6.01, pede separar homologação de produção. Vale para todo participante do Pix. Vamos criar outra rede, e um teste diário tenta atravessar de uma para a outra."
:::
::: solucao
(a) Faltam a **fonte** com data, o **alcance** e a **prova**. A leitura até tem dono, mas a frase a apresenta como se fosse o texto: a palavra "conta" não está lá.

(b) Falta a **leitura** com quem responde por ela, e falta o preço da escolha. A fala também omite que o manual proíbe compartilhar servidores, máquinas virtuais e contêineres. Outra rede sozinha não atende. A prova está boa e tem um limite não dito: ela testa a rede, e não as credenciais.
:::

::: exercicio 2. Letra ou intenção?
Classifique cada desenho: fere a letra, a intenção, as duas ou nenhuma. (a) A chave privada fica com a Araçá, e o prestador tem um botão que pede ao sistema para assinar qualquer mensagem. (b) O teste de intrusão anual é feito por uma empresa contratada, em um ambiente sem as falhas conhecidas. (c) A trilha é completa e fica no mesmo servidor do Pix.
:::
::: solucao
As respostas são leituras de engenharia, para levar ao jurídico.

(a) A letra veda o acesso à **chave**, e o prestador não a acessa. A intenção parece ferida: ele consegue assinar o que quiser. É o caso típico dos 22%, que quase ninguém aponta.

(b) A letra, atendida na forma: anual e independente. A intenção, ferida: o teste foi preparado para não achar.

(c) O inciso III pede guarda segura. Se quem toma o servidor apaga a trilha, é difícil sustentar que ela é segura. Fere a intenção e, para muita gente, também a letra.
:::

::: exercicio 3. Quantos desenhos sobram?
Um desenho tem quatro escolhas, com 3, 2, 2 e 4 opções. Uma exigência elimina 2 das 3 primeiras opções. Outra elimina 1 das 4 últimas. Uma terceira diz: "se a primeira escolha for A, a segunda precisa ser X". Só A sobreviveu à primeira exigência. Quantos desenhos sobram? Por qual exigência você começaria?
:::
::: solucao
Total: $3 \cdot 2 \cdot 2 \cdot 4 = 48$. A primeira deixa $1 \cdot 2 \cdot 2 \cdot 4 = 16$. A segunda, $1 \cdot 2 \cdot 2 \cdot 3 = 12$. A terceira fixa a segunda escolha em X: $1 \cdot 1 \cdot 2 \cdot 3 = 6$.

Comece pela primeira. Ela corta dois terços e **ativa** a terceira, que só morde quando a escolha é A. Quem começa pela terceira acha que ela quase não corta: das 48, ela tira 8.
:::

::: exercicio 4. O exame barato e o caro
O exame X roda todo dia, olha 60% dos recursos e acha 90% dos buracos que olha. O exame Y roda a cada 30 dias, olha tudo e acha 95%. Para um buraco que os dois enxergam, compare a exposição média. Para um buraco sorteado em qualquer lugar, qual é a chance de X nunca achá-lo? O que você faria?
:::
::: solucao
X: $0{,}5 + 1 \cdot 0{,}1/0{,}9 \approx 0{,}6$ dia. Y: $15 + 30 \cdot 0{,}05/0{,}95 \approx 16{,}6$ dias.

X nunca acha o que está nos 40% que não olha. A média de X sobre todos os buracos é infinita, e é por isso que o painel de X engana. Use os dois: X limita o tempo onde alcança, e Y limita o que X esquece. Depois, a cada mês, compare: todo buraco que Y achou e X não achou diz onde ampliar X.
:::

::: exercicio 5. Prove o limite de perguntar
Na fórmula $p(T-C) > q$, suponha que o jurídico também possa errar: a resposta dele está certa com probabilidade $r$, e, se está errada, a equipe paga $T$ do mesmo jeito que pagaria seguindo a leitura errada. Suponha ainda que uma resposta errada só ocorra quando a leitura original estava errada e foi confirmada. Quando compensa perguntar? O que acontece se $r$ é pequeno?
:::
::: solucao
Seguir custa $pT$. Perguntar custa $q$ mais, quando a leitura estava errada (chance $p$), $C$ se a resposta acerta e $T$ se erra: $q + p\,[rC + (1-r)T]$.

Perguntar compensa se $q + p\,[rC + (1-r)T] < pT$. Passando para um lado, $q < p\,[rT - rC] = p\,r\,(T-C)$.

O ganho encolhe na proporção de $r$. Com $r$ perto de zero, perguntar só gasta tempo. A consequência prática é cuidar de $r$: uma pergunta vaga ("podemos usar nuvem?") tem $r$ baixo, porque a outra pessoa responde sobre um desenho que ela imaginou. Leve o desenho, as duas leituras possíveis e o que muda em cada uma. [aula:mapanormas] traz um modelo de pergunta que tem resposta.
:::

## Um caso de qualificação
::: exercicio 6. Quinta-feira, na Cooperativa Araçá
Você entrou há duas semanas. Marlene, agora sua diretora, pede uma recomendação de uma página para sexta. Os fatos, todos fictícios:

- O Pix e o portal dividem uma conta. O jurídico escreveu em março: "a separação por regras de acesso atende ao artigo". Quem assinou saiu da cooperativa.
- O fornecedor do sistema de pagamento tem a chave privada, "para emergências". O contrato vai até dezembro de 2027 e cobra 400 mil de multa por saída.
- O exame diário de configuração nunca reprovou nada. Ele foi feito por esse fornecedor.
- A trilha está completa em dois dos três sistemas, com identificadores diferentes.
- Separar as contas leva dois meses. Trazer a chave para casa leva três, e a pessoa que sabe fazer isso é a mesma.
- A central das cooperativas oferece um ambiente pronto, já separado, com início em junho de 2027.
- Hoje é 30 de dezembro de 2026.

O que você recomenda? O que faz primeiro? O que precisa saber?
:::
::: solucao
Há mais de uma resposta defensável. Uma boa passa por estes pontos.

**A chave vem primeiro.** Dos fatos da lista, é o que contraria a letra com mais clareza: o texto **veda** o acesso de prestadores às chaves usadas para assinar [@cmn4893, art. 3º-A, I, "f"]. E é o que mais dói se der errado, porque quem tem a chave assina em nome da cooperativa. O prazo de adaptação da resolução venceu em 1º de março de 2026 [@cmn5274, art. 2º]. Isso não é uma pendência com data futura. É uma falha aberta, que o jurídico e a diretoria precisam conhecer **na sexta**, e não no fim do projeto.

**Há algo para fazer antes dos três meses.** Emitir uma chave nova guardada em casa e desativar a antiga pode ser mais rápido do que mudar a guarda inteira. Pode não ser. É a primeira pergunta técnica.

**A leitura de março precisa de dono.** Ela pode estar certa. Quem assinou saiu, e o argumento não veio junto. Peça releitura com o desenho na mão, as duas interpretações e o acidente a evitar. Enquanto isso, separar os administradores custa pouco e já reduz o risco.

**O exame não prova nada ainda.** Nunca reprovou, e quem o fez é parte interessada. Com as contas divididas, um exame de isolamento deveria reprovar **hoje**. Plante uma falha e veja.

**O ambiente da central é uma opção real, com três perguntas.** Quem guarda a chave lá? A central conta como prestadora para esse artigo? O que acontece se junho virar outubro? Aceitar a oferta não autoriza esperar seis meses com a chave fora de casa.

**A multa não decide.** Ela entra na conta. Leia também a cláusula: um contrato que obriga a manter algo vedado pela regulação talvez abra outra conversa, e quem sabe isso é o jurídico.

**A trilha espera, com data.** Um identificador comum entra junto da separação das contas, porque os mesmos sistemas serão mexidos.

**Quem mais precisa saber.** As pessoas que operam o Pix, para não descobrirem a troca de chave por uma queda.

**Critérios de correção.** Tratar a chave como falha aberta, e não como melhoria (3 pontos). Separar o que o texto diz do que é leitura (2). Desconfiar do exame e propor a falha plantada (2). Resolver a disputa pela mesma pessoa, com ordem e motivo (1). Avaliar a oferta da central sem usá-la como desculpa (1). Dizer o que leva ao jurídico e à diretoria até sexta (1). Perde pontos quem entrega um plano bonito e deixa a chave para a página dois.
:::

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** Duas pessoas da mesma equipe, lendo o mesmo trecho de norma, chegam às mesmas exigências de desenho?

**Método.** Escolha um artigo de uma página que valha para um sistema seu. Quatro pessoas, separadas, escrevem o que ele obriga a mudar, em até uma hora. Duas trabalham livremente. Duas sublinham antes verbos e adjetivos. Depois, junte as listas e peça a alguém do jurídico que marque quais itens sustentaria.

**Dado.** Por pessoa: itens achados, itens que o jurídico manteve e itens que só ela viu.

**O que o resultado permite.** Mostrar onde o texto se abre e qual pergunta levar ao jurídico. Com quatro pessoas, não prova que um jeito é melhor.

**Ameaças à validade.** Quem já conhece a norma puxa a média. O jurídico também é um leitor, e não um gabarito: se der, peça a duas pessoas. E quem sabe que está sendo comparado lê com mais cuidado do que em uma terça-feira comum.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Em que se apoia |
|---|---|
| A ordem das exigências não muda os desenhos que sobram | Prova desta aula, para exigências de sim ou não |
| Repetir um exame não aumenta o que ele cobre | Prova desta aula, e um caso documentado |
| O ambiente Pix precisa de isolamento físico e lógico | Norma, lida em 30 de dezembro de 2026 |
| "Conta própria" atende a esse isolamento | Leitura da aula, a confirmar com o jurídico |
| Pessoas dão peso à letra e também à intenção | Experimentos com voluntários, parte deles com formação jurídica |
| Engenharia sozinha lê mal a lei | Estudo com estudantes, lido no resumo |
| Anotar o texto antes ajuda a achar o que falta | Cinco pessoas: um indício |
| Cinco peças melhoram a resposta na entrevista | Experiência de prática; não encontramos estudo que teste isso |

A última linha merece ser dita. Esta aula ensina um formato que faz sentido e que ninguém mediu, até onde procuramos.

## O debate de agora: quem interpreta?
**Só o jurídico.** Massey e colegas dão o melhor argumento: engenheiros em formação erraram, e especialistas são indispensáveis [@massey2011]. A posição protege contra a leitura conveniente. O custo é a fila, e o jurídico respondendo sobre um desenho que nunca viu.

**Os dois, no mesmo arquivo.** É a proposta do grupo da Catala [@merigoux2021]. Funciona onde a lei já é quase um cálculo. Pede tempo de duas pessoas caras, e o teste do sinal invertido mostra que olhar junto não garante enxergar.

**Cada time, com princípios claros.** É o que grandes empresas acabam fazendo, com o preço que Kosenkov e colegas ouviram: leituras diferentes da mesma lei, sem ninguém para notar [@kosenkov2024, p. 11].

**A leitura da aula.** Separe por estrago. Exigência que mexe na fundação ou pode machucar alguém: os dois juntos, com assinatura. Exigência de borda: o time decide, escreve a leitura e o jurídico revisa por amostra. Mudaria de ideia com um estudo que comparasse os três arranjos na mesma norma, com o resultado julgado por quem fiscaliza.

## Problemas em aberto
::: aberto Medir a conformidade de um jeito que outra pessoa refaça
Duas das três empresas ouvidas por Kosenkov e colegas descreveram como difícil medir se cumprem a lei de acessibilidade [@kosenkov2024, p. 11-12]. **Como investigar:** dar o mesmo sistema e a mesma exigência a várias equipes de auditoria e medir a concordância. **Dado:** relatórios independentes. **Ameaça:** auditorias que trocam experiência concordam por hábito, e não por acerto.
:::

::: aberto Pôr engenharia e direito no mesmo estudo
Só 13,6% dos trabalhos mapeados envolveram os dois lados, e os autores pedem mais pesquisa sobre os papéis de cada um [@kosenkov2024b, p. 1, 22]. **Como investigar:** acompanhar a chegada de uma norma em algumas organizações, da publicação ao sistema no ar. **Dado:** atas, dúvidas enviadas, versões da leitura. **Ameaça:** quem aceita ser observado costuma ser quem já faz melhor.
:::

::: aberto Datas e durações sem ambiguidade
Monat e colegas acharam contas de data ambíguas em um programa que já seguia a lei de perto [@monat2024, p. 1]. **Como investigar aqui:** listar os prazos de uma resolução brasileira e calcular cada um com três bibliotecas. **Dado:** os casos em que divergem. **Ameaça:** outra lei pode já dizer como contar, e quem só lê a resolução não vê.
:::

## Perguntas para a segunda-feira
1. Das exigências que valem para o meu sistema, qual mexe na caixa de que todas as outras dependem?
2. Quem assinou a leitura dela, e essa pessoa ainda está aqui?
3. A equipe que escreve o código sabe que a exigência existe?
4. O nosso exame já reprovou alguma vez? Se não, quando foi que plantamos uma falha?
5. Que fração do problema ele olha, em número?
6. Qual manual ou anexo o artigo cita, e em que versão estamos?

## Quando este formato não ajuda
Se o sistema do caso não tem regra própria, não invente uma. Diga quais leis gerais tocam o assunto, como proteção de dados e direito do consumidor, e gaste o minuto em outra coisa. Se quem conduz quer discutir desempenho, uma frase sobre a exigência que muda o desenho já cumpre o papel. E, se o problema real for uma suspeita de crime ou um incidente em andamento, a folha espera: o caminho é o de [aula:respostaseguranca].

## O que faria esta aula mudar de conselho
Uma nova redação do artigo 3º-A ou do manual muda as tabelas. Uma orientação do Banco Central sobre o que conta como instância apartada muda a coluna da leitura. Um estudo com profissionais em atividade, no lugar de estudantes, pode mudar o peso dado ao jurídico. E, se alguém mostrar que quem avalia entrevistas ignora a parte da prova, o conselho de gastar dez segundos com ela cai para quem só quer passar. Para quem vai construir o sistema depois, ele continua.
