# ideia
## Funciona, pode e está bloqueado são três respostas diferentes
A primeira passada separou "funciona?" de "pode?". Falta uma terceira pergunta, que chega sozinha às reuniões e confunde as outras duas: **alguém impede?** Uma rota pode funcionar, não ser permitida e continuar aberta. Foi o caso da cópia de Biel durante meses. Outra pode ser permitida e falhar toda noite.

| Rota do caso | Funciona? | Pode, para este uso? | Algo impede hoje? |
|---|---|---|---|
| ODP por RFC | sim, há três anos | não | só até a suspensão acabar |
| Função da casa, lendo tudo | sim, em seis dias | não, para saída em massa | nada |
| OData só com mudanças | sim | falta a resposta por escrito | nada |
| Fluxo de replicação | sim, em quatro semanas | sim, com a licença certa | nada |

A segunda linha é a perigosa. **Nada impede, então parece permitido.** Quem escolhe rota olhando a última coluna descobre a regra no dia em que ela vira trava.

::: definicao Rota sustentável, nesta aula
Uma rota de extração é **sustentável** para um uso quando cinco coisas estão escritas: para que os dados saem; que regra permite, com versão e data; que mudanças ela captura, inclusive as exclusões; quem percebe se ela falhar em silêncio; e o que acontece com o trabalho no dia em que ela acabar.
:::

A definição é da aula. O último item costuma provocar silêncio nas reuniões, e é por ele que a cooperativa de Biel tinha 30 dias, e não um plano.

## Três jeitos de saber o que mudou, desde 1996
Copiar tudo toda noite é o começo natural. O passo seguinte, levar só o que mudou, tem uma dificuldade: alguém precisa saber o que mudou. Wilburt Labio e Hector Garcia-Molina, de Stanford, listaram três saídas em 1996. Alterar o programa da origem para que ele avise. Ler o registro de operações do sistema. Ou comparar a foto de hoje com a de ontem [@labio1996, p. 63].

Eles defenderam a terceira sem entusiasmo. As duas primeiras costumam ser preferíveis, mas mexer no programa antigo é arriscado, e ler o registro exige um acesso que quem administra o banco reluta em dar [@labio1996, p. 63]. Trinta anos depois, a cena se repete com outros nomes:

| Saída de 1996 | O que aparece hoje no SAP | Quem precisa concordar |
|---|---|---|
| a origem avisa | evento, ou extrator que anota as mudanças | o time do SAP |
| ler o registro | captura por gatilho ou pelo registro do banco | SAP, banco e contrato |
| comparar fotos | carga completa e comparação fora | quem paga pelo volume |

A última coluna é nossa. O problema nunca foi só técnico: **cada saída pede licença a uma pessoa diferente.**

O ODP, do caso, pertence à primeira família. Do lado do SAP, os fornecedores de dados escrevem cargas completas e mudanças em uma fila, a ODQ, sigla de *operational delta queue*, e o consumidor lê dali [@mscdc]. A regra nova não atinge a fila. Atinge *quem a lê de fora e por qual porta*.

## A porta também é um lugar de poder
Uma API parece um pedaço de engenharia. Para quem é dono da plataforma, ela é também o ponto em que se decide quem entra. Ahmad Ghazawneh e Ola Henfridsson chamam isso de **recurso de fronteira**, e veem dois impulsos no desenho dele: dar meios a quem constrói de fora e proteger o controle de quem está dentro [@ghazawneh2012].

Ben Eaton e colegas acompanharam 30 desses recursos no iPhone, por mais de 4.600 textos publicados entre 2007 e 2011. A conclusão contraria a imagem do dono que manda sozinho. As regras foram ajustadas em cadeia: a empresa fechava, alguém reclamava ou contornava, a imprensa contava, a empresa cedia em parte e fechava de outro jeito [@eaton2015].

A ponte para o SAP é nossa, e o paralelo tem limites: um aplicativo de telefone não é o sistema que emite as notas de uma empresa. Ele ajuda em duas coisas. Ensina a esperar que a regra **mude de novo**, para mais ou para menos. E lembra que clientes, concorrentes, grupos de usuários e autoridades fazem parte de como ela muda.

## O que fica nas aulas vizinhas
Escolher a interface para uma integração do dia a dia é assunto de [aula:sapinterface]. Seguir páginas e avisos com um teto de chamadas, de [aula:sapodata]. Onde moram o pedido e o lançamento, de [aula:sapdados]. Quanto custa um sistema de fora criar documentos, de [aula:licencaindireta]. Os tipos de dependência de fornecedor, de [aula:lockin]. Aqui a pergunta é uma só: **como tirar muitos dados, por muito tempo, sem perder a permissão nem as mudanças.**

# imagine
O arquivo público acerta no essencial: o balcão de cópias existe porque a quantidade muda o efeito sobre os outros. Dez pessoas lendo uma folha cada não atrapalham ninguém. Uma pessoa levando tudo, folha por folha, para a sala inteira.

A imagem engana em um ponto importante. No arquivo, o acervo é do público, e a regra protege a todos. No SAP, os dados são da cooperativa, e quem escreve a regra é o fornecedor do prédio, que também aluga copiadoras. Ele pode ter bons motivos de segurança e ganhar com o aluguel, as duas coisas ao mesmo tempo. Uma não desmente a outra.

E ela esconde o tempo. O acervo do arquivo está parado. O da cooperativa muda enquanto a copiadora trabalha. Levar as caixas é a parte visível do serviço; saber que folha foi *retirada* ontem é a parte que falha.

# preveja
## "Se o conector oferece, é porque pode"
Quem compra uma ferramenta de extração supõe que alguém já conferiu a permissão. É um palpite razoável, e ele falha nos dois sentidos.

A SAP disse a um grupo de usuários, em junho de 2026, que **não avalia** se produtos de outras empresas cumprem a política. A conferência fica com o cliente, junto ao fornecedor da ferramenta [@asug2026]. Do outro lado, um fabricante informa que seu conector de ODP aparece como "não permitido" na autoavaliação da SAP e que o de OData aparece como "permitido", isto é, continua funcionando depois da correção [@matillion2026].

Pare nessa segunda palavra. "Permitido", ali, quer dizer que a trava não o atinge. A política proíbe também a extração sistemática ou em grande escala fora dos caminhos indicados, seja qual for a porta [@sappolitica, seção 2.2.2]. O conector pode passar pela trava e o uso esbarrar na política. A ferramenta não tem como saber o seu uso.

Há ainda uma divergência aberta entre os próprios divulgadores. Um portal voltado a clientes da SAP escreve que extrair tabelas e visões por RFC, fora do ODP, segue utilizável e em conformidade [@sapinsider2026]. A apresentação da SAP diz que funções próprias são permitidas e que nenhum acesso, inclusive o delas, pode servir de atalho para saída em massa [@sapapresenta, p. 9]. As duas frases cabem juntas em um uso pequeno. No caso de 40 milhões de linhas por noite, só uma delas decide, e é a da SAP.

## "A regra mudou do nada"
Biel sente assim. A linha do tempo, montada com documentos públicos, conta outra história:

| Data | O que aconteceu | Quem conta |
|---|---|---|
| 2022 | a nota 3255746 diz que o uso por terceiros não tem suporte e que a interface é de uso interno | [@matillion2026] |
| fevereiro de 2024 | a nota passa a dizer que clientes e terceiros **não podem** usar | [@matillion2026] |
| julho de 2024 | a nota indica o SAP Datasphere para levar dados a terceiros | [@matillion2026] |
| 27 de abril de 2026 | sai a política de APIs | [@sapapresenta, p. 7] |
| 9 de junho de 2026 | sai a correção que bloqueia as chamadas | [@asug2026] |
| 31 de dezembro de 2026 | acaba a suspensão temporária | [@sapapresenta, p. 10] |

**Foram quatro anos entre o primeiro aviso e a trava.** Isso não faz da regra uma boa regra. Mostra em que gaveta o aviso caiu: em uma nota técnica, atrás de login, lida por quem cuida do servidor. Quem usava a cópia nunca soube. A lição de arquitetura é pequena e barata: toda dependência de fornecedor precisa de alguém que leia as notas *daquela* dependência duas vezes por ano, com o nome dessa pessoa escrito.

A tabela tem uma fragilidade, e convém dizê-la. As três primeiras linhas vêm de um fabricante de conectores, que tem interesse no assunto. As notas da SAP exigem login, e não as lemos.

## Duas datas para o mesmo fim
Procure "até quando vale a suspensão" e você encontra uma página de ajuda, de um fabricante de conectores, com o título "até o fim de 2026". No meio do texto dela está escrito que a opção vale até 31 de dezembro de **2027** [@theobald2026]. Uma das duas está errada, na mesma página.

Quem precisa de mais um ano acredita na segunda. Por isso o método vem antes da resposta:

1. **Vá à fonte mais próxima da decisão.** A apresentação da SAP diz 31 de dezembro de 2026. Uma associação de usuários que ouviu a SAP repete a data. O fabricante citado antes atribui a mesma data a um documento de perguntas da SAP.
2. **Pergunte se as fontes são independentes.** Três páginas que copiaram a mesma contam como uma. Aqui, todas remontam à SAP, e isso é suficiente para uma regra *da SAP*.
3. **Escolha pelo custo do engano.** Se você agir em 2026 e o prazo for 2027, perdeu folga. Se esperar por 2027 e o prazo for 2026, a cópia para na virada do ano.
4. **Confirme no documento que manda.** É a nota 3731818, com login. Peça a quem tem acesso uma captura da tela, com data.

Lemos tudo isso em 30 de dezembro de 2026, véspera do prazo. Buscamos notícia de prorrogação e não encontramos. Não encontrar não prova que não exista.

# rodar
## O que 40 milhões de linhas pesam
"Quanto dado sai?" é a primeira pergunta de quem cobra e de quem autoriza. A equipe respondia "a tabela de pedidos". Faça a conta em bytes, com uma suposição de 400 bytes por linha, que você troca pela sua medida:

| Jeito de copiar | Por mês | Chamadas por dia, com 500 linhas por página |
|---|---|---|
| tudo, toda noite | 480 GB | 80.000 |
| só as mudanças | 0,72 GB | 120 |
| carga inicial, uma vez | 16 GB no primeiro mês | 32.000 no total |

A coluna de bytes vira dinheiro. Na documentação do SAP Datasphere, levar dados a um destino que não é da SAP exige blocos de uma opção chamada *premium outbound integration*, um bloco para cada 20 GB. O exemplo oficial é de 300 GB na carga inicial e 60 GB de mudanças por mês: 18 blocos no primeiro mês e 3 em cada um dos seguintes [@sappremium]. Com os números da Aroeira, a cópia só de mudanças cabe em **1 bloco**. A cópia inteira toda noite pediria 24, todo mês.

A mesma página avisa que o fluxo não para quando o contratado acaba: ele continua, e continua consumindo [@sappremium]. Para a operação, é uma boa notícia. Para quem paga, pede um alerta em 80% do volume.

## Quanto vale esperar uma resposta
A primeira passada deixou a escolha aberta: começar o fluxo já ou esperar até 10 de dezembro pela resposta sobre o OData. Muita gente decide por temperamento. Dá para fazer melhor com uma conta pequena.

Suponha que cada semana de trabalho custe 5 mil. Começar já custa, no primeiro ano, 20 mil de trabalho e 132 mil de licença: 152 mil. Esperar custa 15 mil, se vier um sim até o dia 10. Se não vier, a equipe começa o fluxo no dia 10, ele fica pronto em 7 de janeiro, e a análise passa 7 dias sem dados novos.

Que chance de sim já justifica esperar?

```python rodar
def corte(perda_mes, atraso=7, fluxo=152, odata=15):
    perda = perda_mes * atraso / 30
    return perda / (fluxo - odata + perda)


print("perda por mês   chance mínima de um sim")
for perda in [25, 100, 400, 1200]:
    print(f"{perda:5} mil          {corte(perda):4.0%}")
```

Com a perda do caso, 25 mil por mês, **bastaria uma chance de 4%**. Esperar nove dias quase não custa, porque o plano B continua de pé e atrasa só uma semana. A pressa de começar no dia 1º é cara e parece prudente.

Agora desça a tabela. Quando um mês sem dados custa 1,2 milhão, a chance precisa passar de 67%. A decisão certa muda com um número que a equipe técnica raramente conhece. Quem sabe quanto custa um mês cego é a área de compras.

A conta tem três hipóteses que você deve atacar. A perda cresce por igual a cada dia, e uma compra grande no dia 3 de janeiro derruba isso. O fluxo pode ser contratado em 10 de dezembro com a mesma facilidade que no dia 1º. E ninguém será demitido se a cópia parar por uma semana. A terceira explica boa parte das escolhas reais: **quem responde pela parada não é quem paga a licença.** Se as duas contas caem em mesas diferentes, a equipe vai comprar segurança com o dinheiro da outra.

## A média ponderada escolheu a rota proibida
O mapa da primeira passada dá notas a cada rota. A tentação seguinte é somar. Acrescente prazo e preço, ponha pesos, e a planilha decide sem briga. O programa faz isso com notas de 0 a 3 dadas por esta aula, na ordem permissão, mudanças, volume, prazo e preço.

```python rodar
rotas = {
    "ODP por RFC": (0, 3, 3, 3, 3),
    "OData": (1, 2, 1, 2, 3),
    "sem cópia": (3, 3, 3, 0, 0),
    "replicação": (2, 3, 3, 2, 1),
    "função da casa": (0, 1, 2, 3, 3),
}


def media(notas, peso_permissao):
    pesos = (peso_permissao, 1, 1, 1, 1)
    soma = sum(n * p for n, p in zip(notas, pesos))
    return soma / sum(pesos)


for peso in (1, 2, 4):
    ordem = sorted(rotas, key=lambda r: -media(rotas[r], peso))
    notas = [f"{r} {media(rotas[r], peso):.1f}" for r in ordem[:3]]
    print(f"peso {peso}:", " | ".join(notas))

vivas = [r for r in rotas if rotas[r][0] > 0]
print("com veto:", max(vivas, key=lambda r: media(rotas[r], 1)))
```

Com pesos iguais, **vence a rota que não pode**. O ODP por RFC é ótimo em tudo o que não importa sem permissão. Dobrar o peso resolve por sorte, e com peso 4 a vencedora já é outra. Quem escolhe o peso escolhe a rota, e a planilha esconde essa escolha atrás de uma casa decimal.

O defeito está em tratar permissão como mérito. Nenhum preço baixo paga por um uso proibido. Permissão é uma **eliminatória**: primeiro saem as rotas com zero, e só depois se compara o resto. Repare que "perguntar", a nota 1 do OData, não elimina. Dúvida pede resposta, e não descarte. O método completo está em [aula:escolhererp].

## O que a rota custa além da licença
A proposta do fornecedor traz um número. A conta de três anos tem mais linhas, e são elas que mudam a comparação. Os valores são inventados, em mil:

| Item, em 3 anos | Fluxo de replicação | OData, feito em casa |
|---|---|---|
| licença | 396 | 0 |
| construir | 20 | 15 |
| operar: 2 h por semana contra 8 h | 31 | 125 |
| conferência semanal | 16 | 16 |
| refazer quando a origem muda, 2 vezes por ano | 12 | 60 |
| **total** | **475** | **216** |

A hora vale 100, e o ano tem 52 semanas. O OData continua mais barato, mas a vantagem cai de 396 para 259. E 185 dos seus 216 estão em horas de pessoas que já têm outro trabalho. Se a equipe de Biel tem duas pessoas e uma sair, a rota barata passa a depender de uma só.

Ponha essa tabela ao lado da proposta. Peça à equipe que discorde das horas, e não do total. É nas horas que mora a informação que o fornecedor não tem.

## Ler tudo também esconde
Há um consolo comum: "é caro, mas pelo menos lendo tudo não perdemos nada". Perde-se. O programa compara duas maneiras de contar a mesma semana, a fila de mudanças e a diferença entre a foto de segunda e a de quarta.

```python rodar
segunda = {"10": 5, "20": 2, "30": 4}
fila = [
    ("20", 3),
    ("20", 2),
    ("30", None),
    ("40", 7),
    ("40", None),
    ("10", 6),
]

quarta = dict(segunda)
for linha, potes in fila:
    if potes is None:
        quarta.pop(linha)
    else:
        quarta[linha] = potes

diferenca = {
    linha: (segunda.get(linha), quarta.get(linha))
    for linha in sorted(segunda.keys() | quarta.keys())
    if segunda.get(linha) != quarta.get(linha)
}
print("mudanças na fila:   ", len(fila))
print("diferença das fotos:", diferenca)
```

Seis mudanças viram duas. A linha 20 foi a 3 e voltou a 2: some. A linha 40 nasceu e morreu entre as fotos: nunca existiu. Labio e Garcia-Molina já notavam que não há uma lista única de mudanças que explique a diferença entre duas fotos [@labio1996, p. 64].

Para somar estoque, tanto faz. Para saber *quantos pedidos são cancelados no mesmo dia*, a cópia por fotos responde zero, com segurança. Pergunte a quem usa: você precisa do saldo ou do movimento?

A foto tem uma virtude que a fila não tem. Ela mostra as exclusões sem depender de ninguém anotá-las: o que sumiu, sumiu. Por isso as duas se completam. A fila leva o dia a dia, e uma foto rara, de uma parte da tabela, confere a fila.

## Mesmo com permissão, extrair de um ERP é o trabalho caro
Quem estuda processos a partir de dados de ERP enfrenta isto há duas décadas. Alessandro Berti e colegas, em Aachen, escrevem que tirar os dados é a primeira etapa desses projetos e a mais cara, porque um único processo se espalha por muitas tabelas ligadas. A ferramenta deles, de código aberto, foi mostrada em uma instância de ensino do SAP, e o teste em empresas ficou para depois [@berti2021, p. 1, 8 e 11].

Um grupo da própria SAP dá um exemplo do que se perde na escolha da tabela. Algumas guardam só o estado atual e o regravam. A hora em que um pedido foi rejeitado ou mudou de preço fica apenas no histórico de alterações [@hadian2026, p. 1]. Copiar a tabela de pedidos, inteira e com permissão, não traz essa resposta.

No Brasil, Ederson Schwaickardt fez o percurso com o Protheus, da TOTVS, em uma dissertação sobre compras na PUC Goiás. Achou atividades fora do modelo de referência e casos em desacordo com a regra [@schwaickardt2019]. O fornecedor muda, e a pergunta "em que tabela isso fica, e desde quando?" é a mesma.

A consequência para a escolha da rota: compare também **o que cada uma entrega pronto**. Uma visão publicada para extração já traz tabelas juntas e nomes que alguém mantém. A tabela crua traz tudo e deixa para você o significado.

# linhas
## Linha 1
**O que fecha é uma porta, e não o ODP.** Depois da correção, a chamada de fora por RFC recebe uma recusa por origem desconhecida [@theobald2026]. Os fluxos da própria SAP continuam a usar extratores do ODP como origem [@saplearnfluxo]. E a leitura do ODP por OData foi descrita pela SAP, em junho de 2026, como alternativa válida, sem plano *naquele momento* de restringi-la [@asug2026].

A SAP oferece uma ferramenta de autoavaliação, a nota 3439624, que procura quem usa a rota. A apresentação traz uma ressalva em letra pequena: o relatório não dá prova conclusiva de que o uso *não* existe [@sapapresenta, p. 10]. Um programa que roda uma vez por trimestre pode não aparecer. Junte três listas: a da ferramenta, a dos usuários técnicos com acesso e a dos relatórios que pararam de atualizar em um ensaio de bloqueio, em ambiente de teste.

**Como uma mudança entra na fila.** Quem só vê a cópia imagina que o SAP "manda o que mudou". Por trás de uma visão publicada para extração há duas máquinas diferentes, e o material de estudo da SAP descreve as duas [@saplearncds].

*Por carimbo de hora.* A visão tem um campo de alteração, e cada rodada pega o que passou do ponto da rodada anterior. Como há demora entre pegar a hora e gravar, existe uma folga de segurança, de 30 minutos se ninguém escolher outra. O exemplo oficial é direto: se você declara 10 segundos e a gravação demora 60, o registro se perde. A aula [aula:sapodata] mostra esse furo com um programa.

Nessa máquina, a exclusão precisa ser ligada à parte. O sistema passa a guardar todas as chaves que já entregou e as compara com as que ainda existem. É a comparação de fotos de 1996, só das chaves. A SAP limita o recurso a menos de 1 milhão de registros. **Com 40 milhões de linhas de pedido, ele está fora.**

*Por gatilho.* O banco anota a chave de cada linha criada, alterada ou apagada. Depois, um trabalho programado busca na visão a linha completa daquela chave e a põe na fila. No caso da exclusão, já não há linha para buscar, e segue um registro com a chave e uma marca.

Três consequências saem dessa segunda descrição. A última é inferência nossa:

1. O registro de exclusão vem magro por construção, e não por descuido. Daí a história do filtro.
2. Todas as chaves das tabelas de baixo precisam aparecer na visão. Alguém que "limpa" a visão tirando uma coluna técnica quebra a captura.
3. Como a linha é buscada *depois*, duas mudanças rápidas podem chegar como uma só. Se você precisa de cada passo, teste: mude a mesma linha três vezes em dez segundos e conte o que chega.

Pergunte ao time do SAP, para cada visão: **qual das duas máquinas é a dela?** A resposta decide se as exclusões chegam, quanto de atraso é normal e que coluna ninguém pode tirar.

## Linha 2
**A permissão tem um sinal favorável, e o sinal não é um contrato.** Para uma parte dos casos, a frase da SAP sobre ODP por OData resolve a dúvida da porta. Restam o volume e o uso. A política lista a sincronização de dados entre os usos documentados de uma API publicada [@sappolitica, seção 1.1] e proíbe a extração sistemática fora dos caminhos indicados [@sappolitica, seção 2.2.2]. Uma cópia diária de 60 mil linhas é sincronização ou é extração sistemática? O texto não dá número.

A melhor pergunta usa as palavras da política: "este uso é *Documented Use* do serviço tal? Se não, qual caminho indicado o cobre?".

## Linha 3
**"Sem cópia" quer dizer sem cópia sua.** No SAP Business Data Cloud, os produtos de dados são gravados em um armazenamento de objetos da própria SAP e, dali, compartilhados pelo Delta Sharing [@sapbdc]. Já existe uma cópia, fora do sistema transacional. O que some é a sua.

O protocolo, que é aberto, mostra o resto. Quem consulta recebe endereços temporários dos arquivos e os baixa, ou recebe uma credencial temporária para ler a pasta [@deltasharing]. **O dado viaja a cada consulta.**

```svg alt="Em cima, o SAP manda dados uma vez por dia para uma cópia da empresa. Embaixo, o SAP grava uma cópia em arquivos, e cada consulta da empresa lê dali sem guardar nada" legenda="Conte as cópias em cada metade. Embaixo ainda há uma, que é da SAP, e as setas amarelas se repetem a cada consulta."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="20" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">Com fluxo de replicação</text><rect x="16" y="40" width="104" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="68" y="71" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">SAP</text><rect x="276" y="40" width="108" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="330" y="62" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">cópia sua</text><text x="330" y="82" font-size="15" text-anchor="middle" fill="#e6edf3">fica com você</text><path d="M122 66H266" stroke="#a9b7c6" stroke-width="2.5"/><path d="M274 66l-10 -6v12z" fill="#a9b7c6"/><text x="198" y="56" font-size="15" text-anchor="middle" fill="#e6edf3">1 vez por dia</text><path d="M16 114H384" stroke="#33414f" stroke-width="2"/><text x="20" y="140" font-size="15" text-anchor="start" fill="#a9b7c6">Com compartilhamento</text><rect x="16" y="154" width="104" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="68" y="185" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">SAP</text><rect x="150" y="154" width="104" height="52" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="202" y="176" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">cópia da SAP</text><text x="202" y="196" font-size="15" text-anchor="middle" fill="#e6edf3">em arquivos</text><rect x="296" y="154" width="88" height="52" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="340" y="176" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">consulta</text><text x="340" y="196" font-size="15" text-anchor="middle" fill="#e6edf3">nada fica</text><path d="M122 180H141" stroke="#a9b7c6" stroke-width="2.5"/><path d="M149 180l-10 -6v12z" fill="#a9b7c6"/><path d="M256 166H285" stroke="#facc15" stroke-width="2.5"/><path d="M293 166l-9 -5v10z" fill="#facc15"/><path d="M256 180H285" stroke="#facc15" stroke-width="2.5"/><path d="M293 180l-9 -5v10z" fill="#facc15"/><path d="M256 194H285" stroke="#facc15" stroke-width="2.5"/><path d="M293 194l-9 -5v10z" fill="#facc15"/><text x="200" y="234" font-size="15" text-anchor="middle" fill="#facc15">O dado viaja a cada consulta.</text></svg>
```

Isso muda três contas. O tráfego: uma consulta que varre a tabela inteira, vinte vezes por dia, move mais bytes que uma cópia por noite. A história: sem cópia, você vê a versão que o dono guarda, e o relatório de março pode não se repetir em junho. E a dependência: se o acesso for suspenso, não sobra nada do seu lado, nem os dados de ontem. Em troca, ninguém precisa consertar uma cópia às 3h da manhã, e o dono continua mandando em quem lê. Para muita empresa, a troca vale.

## Linha 4
**O fluxo de replicação tem um jeito certo de ser operado.** Quatro pontos da documentação merecem ir para o plano:

- Por padrão, ele procura mudanças a cada 60 minutos, e o intervalo máximo é de 24 horas [@sapfluxo].
- Antes de parar o sistema de origem, o fluxo precisa ser pausado ou parado [@sapfluxo]. Alguém do time do SAP tem de avisar quem opera o fluxo, toda vez.
- Pausado, ele deixa de copiar, e a origem segue anotando as mudanças, que são levadas na volta [@saplearnfluxo]. Anotar ocupa espaço no SAP. Combine quanto tempo de pausa é aceitável.
- Se a origem não tem chave, é preciso indicar colunas que formem uma. Colunas erradas geram dados inconsistentes [@sapecc].

O último item parece detalhe. É a decisão que diz o que conta como "a mesma linha", e quem sabe a resposta é a área do pedido, e não a de dados.

**A carga inicial é o dia de maior risco para os outros.** São 40 milhões de linhas lidas de um sistema que está vendendo. O material da SAP informa que a carga pode ser dividida em partes simultâneas, até 16 tarefas em paralelo [@saplearnfluxo]. Mais paralelo termina antes e pesa mais. Quem decide o número não é a equipe de dados. É quem atende o telefone quando a loja fica lenta.

O plano da Aroeira cabe em quatro linhas: carga em um sábado à noite, fora de fechamento; começar com 2 tarefas e dobrar a cada meia hora, se o tempo de resposta da loja não subir; Otávio com autoridade para pausar sem pedir licença; e a primeira conferência no domingo, antes de alguém usar a cópia.

## Linha 5
**O que a política permite no código da casa.** O texto cita, como exemplo de uso autorizado, as interfaces próprias em ABAP em nuvem privada e em instalação própria [@sappolitica, seção 1.2]. Na mesma política, código próprio aparece na lista do que não pode servir para contornar controles [@sappolitica, seção 3]. A chave está no verbo. Escrever é permitido. *Contornar* não é.

O teste que usamos: descreva a função sem dizer como ela foi feita. "Entrega todas as linhas de pedido, toda noite, a um sistema de outro fornecedor." Se a frase, sozinha, já descreve extração em grande escala, o nome da função não muda nada.

## Linha 6
**Um prazo de fornecedor tem três dias, e não um.** O dia em que a trava vale. O dia em que o seu substituto precisa estar *conferido*, e não apenas ligado. E o último dia em que ainda dá para escolher outra coisa. Na Aroeira, com 4 semanas de obra e 2 de folga para conferência, o terceiro dia era 19 de novembro. A reunião foi em 1º de dezembro. Escreva os três no calendário assim que souber do primeiro.

## E se quem lê for um programa que decide sozinho?
A mesma seção que trata da extração em massa trata de outra coisa: o uso de APIs por sistemas de inteligência artificial que planejam e disparam chamadas por conta própria. Ele também só é aceito pelos caminhos indicados [@sappolitica, seção 2.2.2]. A justificativa apresentada é o tráfego: robôs que leem em rajadas e pressionam interfaces que não foram feitas para isso [@sapapresenta, p. 4].

Isso chega à cópia por um caminho inesperado. Alguém liga um assistente ao SAP "só para tirar dúvidas". Ele responde bem, ganha usuários e, para responder melhor, passa a ler a tabela de pedidos. Ninguém decidiu fazer uma extração, e há uma. A cópia que esta aula ajuda a construir é a alternativa: o assistente pergunta ao lago, que aguenta, e não ao sistema que emite as notas.

## Quatro expressões da política que você vai ter de interpretar
Uma regra curta deixa dúvidas, e isso não é defeito exclusivo da SAP. O perigo é cada equipe resolver a dúvida em silêncio, a seu favor.

| Expressão do texto | O que não está dito | O que perguntar |
|---|---|---|
| *systematic and/or large-scale* | a partir de quantas linhas, com que frequência | "60 mil linhas por dia, uma vez por dia, entra?" |
| *SAP-endorsed architectures* | onde está a lista e quando ela muda | "qual documento lista os caminhos, em que versão?" |
| *service-specific pathways* | se um serviço OData publicado já é um | "este serviço, para este volume, é um deles?" |
| *reasonable enforcement* | aviso prévio, prazo, a quem avisam | "antes de suspender, quem vocês procuram?" |

As expressões são das seções 2.2.2 e 3 [@sappolitica]. A última linha vale mais do que parece. A apresentação fala em priorizar o diálogo antes de restringir [@sapapresenta, p. 7 e 26]. Descubra *qual endereço* da sua empresa recebe esse contato. Em muitas, é o de alguém que já saiu.

# quebre
## Vazio não é igual a galpão, e também não é diferente
A primeira passada mostrou exclusões que sumiram no filtro. O mecanismo cabe em uma consulta. A fila traz quatro mudanças, e a exclusão da linha 20 só tem a chave.

```sql rodar
create table fila (linha text, operacao text, centro text, potes integer);
insert into fila values
  ('10', 'muda',  'galpao', 6),
  ('20', 'apaga', null,     null),
  ('30', 'muda',  'loja',   4),
  ('40', 'cria',  'galpao', 7);
select linha, operacao, centro = 'galpao' as passa
from fila order by linha;
```

O resultado da linha 20 não é falso: é **vazio**. Em SQL, comparar com um valor ausente não dá verdadeiro nem falso, e o filtro só deixa passar o verdadeiro. Trocar o filtro para "centro diferente de loja" não resolve, pelo mesmo motivo.

Olhe agora a linha 30. Ela existia no galpão e foi transferida para a loja. O filtro a recusa, com razão: ela não é mais do galpão. E a cópia fica com a versão antiga, *ainda no galpão*, para sempre. **Nenhuma exclusão aconteceu, e a cópia errou do mesmo jeito.** O material da SAP avisa sobre as exclusões [@saplearnfluxo]. O caso da transferência é inferência nossa, da lógica do filtro. Teste na sua ferramenta antes de confiar, ou de desconfiar.

O padrão OData, quando o serviço oferece mudanças com filtro, resolve os dois casos por escrito: o item que deixou de atender ao critério tem de vir como removido [@odata401, seção 11.3.1]. É uma boa pergunta para qualquer rota: *o que você me manda quando uma linha sai do meu recorte?*

O teste de aceite ganha então quatro linhas, e não três: uma criada, uma alterada, uma apagada e **uma que muda de grupo**.

## A contagem bate e três linhas estão erradas
A Aroeira passou a comparar contagens toda sexta. É muito melhor do que nada e tem um ponto cego: uma linha a mais e uma a menos se anulam.

O programa monta esse caso. Na origem, uma linha foi apagada, outra nasceu e uma terceira mudou de valor. As contagens são iguais. Em vez de comparar 4.000 linhas, ele soma uma digital de cada linha, compara as somas e, onde diferem, corta a faixa ao meio e pergunta de novo.

```python rodar
from hashlib import sha256


def digital(linhas):
    soma = 0
    for chave, valor in linhas.items():
        texto = f"{chave}|{valor}".encode()
        soma += int.from_bytes(sha256(texto).digest()[:8])
    return len(linhas), soma % 2**64


def faixa(linhas, a, b):
    return {k: v for k, v in linhas.items() if a <= k < b}


def procurar(origem, copia, a, b):
    global perguntas
    perguntas += 1
    if digital(faixa(origem, a, b)) == digital(faixa(copia, a, b)):
        return []
    if b - a == 1:
        return [a]
    meio = (a + b) // 2
    return [
        *procurar(origem, copia, a, meio),
        *procurar(origem, copia, meio, b),
    ]


def tabela():
    return {k: 1 + k % 9 for k in range(4000)}


copia = tabela()
origem = dict(copia)
del origem[1234]
origem[4000] = 3
origem[2500] += 1

perguntas = 0
print("linhas:", len(origem), len(copia))
print("diferentes:", procurar(origem, copia, 0, 4096))
print("perguntas:", perguntas)
```

Três diferenças achadas com 67 perguntas. Cada pergunta é uma consulta pequena, feita *dentro* de cada lado, e só a soma viaja. Isso importa duas vezes nesta aula: sobrecarrega menos o SAP, e **a conferência não vira outra extração em massa**.

Dois cuidados. A soma de digitais pode coincidir por acaso; com 64 bits, a chance é desprezível para erro honesto, e não serve contra fraude. E os dois lados precisam escrever a linha do mesmo jeito: um peso `4.0` de um lado e `4` do outro acusa diferença onde não há. A teoria dessa conferência, com o que cada desenho deixa passar, está em [aula:reconciliar].

```svg alt="Árvore: a faixa de 0 a 4095 difere e se divide em duas; uma parte está igual e as outras levam às linhas 1234, 2500 e 4000" legenda="Desça só pelas bordas tracejadas. A faixa verde está igual, e ninguém precisa olhar dentro dela. Os níveis do meio foram omitidos."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="20" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">Onde a soma difere, corte ao meio</text><rect x="120" y="42" width="160" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="200.0" y="65" font-size="15" text-anchor="middle" fill="#e6edf3">0 a 4.095</text><path d="M170 78L104 100M230 78L296 100" stroke="#4b5b6e" stroke-width="2.5"/><rect x="26" y="102" width="156" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="104.0" y="125" font-size="15" text-anchor="middle" fill="#e6edf3">0 a 2.047</text><rect x="218" y="102" width="156" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="296.0" y="125" font-size="15" text-anchor="middle" fill="#e6edf3">2.048 a 4.095</text><path d="M80 138L56 160M130 138L150 160M270 138L250 160M320 138L342 160" stroke="#4b5b6e" stroke-width="2.5"/><rect x="10" y="162" width="88" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="54.0" y="185" font-size="15" text-anchor="middle" fill="#e6edf3">igual</text><rect x="106" y="162" width="88" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="150.0" y="185" font-size="15" text-anchor="middle" fill="#e6edf3">1.234</text><rect x="206" y="162" width="88" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="250.0" y="185" font-size="15" text-anchor="middle" fill="#e6edf3">2.500</text><rect x="302" y="162" width="88" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="346.0" y="185" font-size="15" text-anchor="middle" fill="#e6edf3">4.000</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#facc15">67 perguntas pequenas</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#facc15">em vez de levar 4.000 linhas</text></svg>
```

## Sumiu da tabela: foi apagada ou foi arquivada?
Um pedido de cinco anos atrás pode sair da tabela por dois motivos. Alguém o apagou, ou a empresa moveu os antigos para outro lugar, para o sistema não crescer sem fim. A SAP avisa que, para a extração, o arquivamento pode aparecer como exclusão, e lembra que quase nunca se quer isso em uma base de análise [@saplearncds].

Se a cópia trata tudo como exclusão, na noite do arquivamento a análise perde cinco anos de história. Se ignora as exclusões, o pedido em dobro da terça fica para sempre. Na captura por carimbo, há uma opção para isso: ignorar exclusões de registros mais velhos que um número de dias [@saplearncds]. É uma troca. Um pedido antigo apagado *de verdade*, por ordem judicial ou a pedido de uma pessoa, também será ignorado.

Então a regra técnica pede uma regra de gente. Toda exclusão que precisa valer na cópia, qualquer que seja a idade do registro, é avisada por escrito a quem cuida dela. São poucas por ano. O motivo é do negócio, e a operação técnica não o carrega. Essa separação é prática da autora.

## A regra está em disputa, e cada lado conta uma parte
A política não é um fato da natureza. Há empresas e autoridades discutindo se ela é justa, e quem desenha uma cópia para cinco anos precisa saber disso.

A Celonis, que vende análise de processos e concorre com um produto da SAP, processa a SAP na Califórnia desde março de 2025. Alega que a empresa usa o seu sistema para dificultar que clientes compartilhem os próprios dados com terceiros [@cio2026]. A SAP nega. O juiz descartou parte das alegações e deixou outras seguirem. Em dezembro de 2026, o julgamento estava previsto para setembro de 2027, com o calendário ainda em revisão [@sapinsidercaso].

Na Alemanha, a autoridade de defesa da concorrência encerrou uma apuração preliminar em 30 de julho de 2026 sem abrir processo. Disse que há opções suficientes de extração hoje, que as permitidas antes continuam disponíveis e que seguirá observando o mercado [@cio2026]. A SAP leu a decisão como confirmação de que sua política não restringe a extração [@sapnota]. A Celonis respondeu que a decisão se apoia em uma premissa que a SAP não quis confirmar: que a extração para programas como o dela seguirá possível sob a política nova [@cio2026].

| Quem fala | O que afirma | O que ganha com isso |
|---|---|---|
| SAP | protege o sistema; não fecha portas | vende os caminhos indicados |
| Celonis | o dado é do cliente, e o acesso está sendo fechado | depende desse acesso para vender |
| fabricantes de conectores | há rotas permitidas além das da SAP | vendem essas rotas |
| autoridade alemã | hoje há opções suficientes | não vende; e só julgou concorrência |

**Ter interesse não é mentir.** Serve para saber que pergunta fazer a cada um. E a autoridade respondeu se havia sinal de abuso de mercado. Não respondeu se a *sua* rota é barata, estável ou permitida pelo seu contrato.

Para o desenho, a disputa pede uma coisa: não aposte cinco anos no resultado. Se as regras afrouxarem, ótimo. Se apertarem, a cópia precisa de saída.

## O que a lei garante, e o que ela não diz
A política ressalva que não reduz o que a lei exige sobre exportar, portar e trocar de fornecedor [@sappolitica, seção 4]. Na União Europeia, o Regulamento dos Dados obriga contratos de serviços de processamento de dados a prever a troca de provedor ou a volta para casa: transição de até 30 dias, aviso de no máximo dois meses e ao menos 30 dias para retirar os dados [@dataact25].

Repare no recorte. A definição fala de serviço em rede, com recursos compartilhados e elásticos [@dataact25]. Uma licença instalada na própria empresa, como a da Aroeira, não parece caber ali. E a regra trata de **ir embora**, e não de copiar dados toda noite enquanto se fica. As duas leituras são nossas. Quem decide é a pessoa habilitada, com o contrato na mão. Não procuramos aqui decisão brasileira sobre o tema, e a aula não afirma nada sobre ela.

O uso prático cabe em uma frase para a próxima negociação: peça o direito de exportar *durante* o contrato, com formato, frequência e volume, porque a lei cuida melhor da despedida.

## Outra profissão já viu a porta fechar
Pesquisadores de redes sociais viveram a versão dura desta aula. Por anos, estudaram discurso de ódio e desinformação com dados tirados das APIs de Facebook e Twitter. Depois do escândalo da Cambridge Analytica, as empresas restringiram o acesso. Axel Bruns examinou o episódio e levantou uma suspeita: a de que o escândalo serviu também para afastar o olhar crítico. As vias oferecidas no lugar, segundo ele, não substituem o que havia [@bruns2019].

É a leitura de um lado, em um caso de outra natureza: ali o dado era de milhões de pessoas, e não de uma empresa cliente. Duas coisas viajam para o seu projeto. O motivo legítimo e o interesse podem vir no mesmo pacote. E quem tinha uma única via de coleta parou, por melhor que fosse a sua pergunta.

## Sai muito dado, e sai dado de gente
Uma linha de pedido pode trazer quem comprou, onde mora e quanto deve. "Copiar a tabela" leva isso junto, para um lugar com outras regras de acesso e mais leitores. A rota mais permitida ainda precisa responder para que cada campo saiu.

Na prática da autora, **o campo entra pelo nome**. A lista diz o que vai, e não o que fica de fora. Quando alguém cria um campo novo no SAP, ele não aparece no lago até uma pessoa pedir, dizer para quê e classificá-lo. O preço é um pedido a mais por campo. O ganho é não descobrir, em uma auditoria, que comentários sobre a vida de clientes entraram por uma coluna de observações criada em março.

Há uma vantagem para quem negocia. "Levamos nove campos, para esta decisão" é uma pergunta que se responde. "Levamos a tabela" assusta quem autoriza, com razão. A lei e os papéis estão em [aula:lgpd].

## Assine até o dia 31
Dez de dezembro. A SAP já confirmou que o fluxo serve. Selma, que cuida da conta da cooperativa do lado do fornecedor, telefona com uma boa notícia: 20% de desconto se o contrato for de três anos e for assinado até o dia 31.

Heloísa, a diretora, respira. Quer encerrar o assunto. Evaristo, da consultoria que construiu a rota antiga, tem outra ideia: "não assinem nada. Eu faço uma função de vocês, com outro nome, e rodo em horários diferentes. Todo cliente meu faz". Biel olha para a mesa. Foi ele quem disse, por três anos, que estava tudo verde.

Rute pede dez minutos e anota o que ouviu, uma frase por linha:

- "Todo cliente meu faz."
- "Os dados são nossos, então não estamos tirando nada de ninguém."
- "A regra é só para vender o produto deles."
- "Se der problema, a gente desliga na hora."

Nenhuma é absurda, e a segunda e a terceira têm até um fundo de razão. Só que nenhuma responde se *pode*. Mikko Siponen e Anthony Vance estudaram por que pessoas descumprem regras de segurança da informação e encontraram peso importante nas justificativas que elas dão a si mesmas, em um campo que costumava explicar tudo por punição [@siponen2010]. O estudo fala de funcionários e políticas internas; aplicá-lo a um contrato entre empresas é extensão nossa. Ele sugere que ameaçar Evaristo com multa ajudaria pouco. Ajuda mais trocar a frase: "vamos escrever para a SAP exatamente isso, que rodaremos com outro nome em horários diferentes, e perguntar se pode?". Evaristo ri e guarda a ideia. Uma rota que você não descreveria ao fornecedor já está respondida.

E é justo ouvir o que Evaristo não disse. A manutenção da rota antiga é um contrato dele. Se a função acabar, acaba parte da receita, e em março alguém vai perguntar quem a construiu. Nair oferece a ele a conferência do fluxo novo, que precisa de quem conheça a tabela. O preço da oferta é real: ele cobra mais caro que a equipe de casa.

### O desconto cabe em uma conta
São 11 mil por mês sem compromisso. Com 20% de desconto, 8,8 mil, presos por três anos. Rute pede uma terceira forma a Selma: três anos com 10% de desconto e direito de sair depois de doze meses.

```python rodar
def tres_anos(mensal, chance_de_sair, pode_sair):
    ano = 12 * mensal
    if not pode_sair:
        return 3 * ano
    return ano + (1 - chance_de_sair) * 2 * ano


print("sair após 1 ano   preso    com saída   anual")
for chance in [0, 0.10, 0.17, 0.30, 0.50]:
    preso = tres_anos(8.8, chance, False)
    saida = tres_anos(9.9, chance, True)
    anual = tres_anos(11, chance, True)
    print(f"{chance:10.0%}       {preso:6.1f}     {saida:6.1f}    {anual:6.1f}")
```

Os valores são em mil, somando três anos. Presa, a cooperativa paga 316,8 aconteça o que acontecer. Com a porta de saída, paga mais se ficar e menos se sair. **As duas empatam quando a chance de sair depois de um ano é de 17%.** Contra o contrato anual, o preso só perde se essa chance passar de 30%.

```svg alt="Três linhas de custo conforme a chance de sair: a do contrato preso é plana em 316,8; a com saída cai de 356,4 a 237,6; a anual cai de 396 a 264" legenda="Ache a sua chance embaixo e suba até a linha mais baixa. Os pontos amarelos marcam onde cada contrato passa a ganhar do preso."
<svg viewBox="0 0 400 350" font-family="system-ui"><rect width="400" height="350" fill="#0f1419"/><text x="20" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">Custo em 3 anos, em mil</text><path d="M52 36V218.5H372" fill="none" stroke="#4b5b6e" stroke-width="2"/><text x="46" y="150.0" font-size="15" text-anchor="end" fill="#a9b7c6">300</text><text x="46" y="45.0" font-size="15" text-anchor="end" fill="#a9b7c6">400</text><path d="M52 44L362 183" stroke="#a9b7c6" stroke-width="3.5" stroke-dasharray="3 5"/><path d="M52 127L362 127" stroke="#fb8b8b" stroke-width="3.5"/><path d="M52 86L362 211" stroke="#34d399" stroke-width="3.5" stroke-dasharray="10 5"/><circle cx="156" cy="127" r="6" fill="#facc15"/><circle cx="238" cy="127" r="6" fill="#facc15"/><text x="151.54000000000002" y="151.35999999999999" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">17%</text><text x="244.0" y="113.35999999999999" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">30%</text><text x="52" y="238.5" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="207.0" y="238.5" font-size="15" text-anchor="middle" fill="#a9b7c6">25%</text><text x="362.0" y="238.5" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text><text x="210" y="260.5" font-size="15" text-anchor="middle" fill="#a9b7c6">chance de sair após 1 ano</text><rect x="52" y="275.5" width="20" height="8" rx="3" fill="#fb8b8b"/><text x="82" y="284.5" font-size="15" text-anchor="start" fill="#e6edf3">preso, 20% de desconto</text><rect x="52" y="299.5" width="20" height="8" rx="3" fill="#34d399"/><text x="82" y="308.5" font-size="15" text-anchor="start" fill="#e6edf3">com saída, 10% de desconto</text><rect x="52" y="323.5" width="20" height="8" rx="3" fill="#a9b7c6"/><text x="82" y="332.5" font-size="15" text-anchor="start" fill="#e6edf3">anual, sem desconto</text></svg>
```

Existe 17% de chance de querer sair? A resposta sobre o OData está pendente, e um sim tornaria o fluxo desnecessário. A cooperativa estuda outra plataforma. A regra ganhou ao menos três textos novos desde 2024. Nair acha que sim. Heloísa tem uma objeção séria: porta de saída também é convite para reabrir a discussão todo janeiro, e a equipe já está cansada. As duas têm razão, e a escolha dela, pela porta, veio com uma condição: só se reabre se um dos três fatos acontecer.

### Contar ou esconder o prazo?
"Não diga a ela que nossa cópia para no dia 31", pede Heloísa. "Ela vai apertar." É o conselho que quase todo mundo daria.

Francesca Gino e Don Moore testaram esse conselho com 320 estudantes que negociaram, em pares, a venda de um carro usado. Parte deles tinha um prazo final mais curto, e metade desses foi instruída a contá-lo. Quem contou teve menos impasses, 23% contra 37%, e ficou com fatia maior do ganho quando houve acordo, 54% contra 43% [@gino2008, p. 82 e 89]. A explicação: quando o relógio acaba para um, acaba para os dois, e o outro lado cede mais depressa se souber.

É um resultado de laboratório, com diferenças no limite da significância estatística (p de 0,08 e 0,09), entre estudantes e em uma conversa de minutos. E os autores fazem uma distinção que decide o nosso caso: revelar o **prazo final** ajuda; revelar o **custo de cada dia de espera** costuma enfraquecer quem conta [@gino2008, p. 91].

Rute segue a distinção. Diz a Selma: "nossa rota atual termina no dia 31; sem acordo até o dia 22, contratamos o mensal e conversamos em fevereiro". Não conta que um mês sem dados custa 25 mil. Também não mente: se Selma perguntar, ela responde que prefere não dizer.

Selma não é vilã. O desconto dela é verdadeiro e vence mesmo, porque a autorização é renovada a cada trimestre. A meta também vence no dia 31, e Rute sabe que o relógio corre dos dois lados. O que Selma *não* pode dar é a garantia de que a política não muda. Quando Rute pede, ela responde com franqueza: "isso não está na minha alçada". A resposta honesta vai para a ata, ao lado do preço.

### Quem não estava na sala
Dalva cuida das compras em uma cooperativa vizinha, bem menor. Há dois anos, Biel lhe manda uma parte da cópia toda manhã, de favor. O fluxo novo usa uma visão padronizada, e dois campos que Dalva lê não estão nela. Ninguém a avisou, porque ela não aparece em desenho nenhum.

É o preço típico da padronização: some primeiro o que atendia a quem não tem voz. Biel é quem lembra dela, e esse é o melhor momento dele na história. Ele tem três saídas. Incluir os dois campos no fluxo, com o ajuste cobrado do projeto. Dizer a Dalva que o favor acaba em 29 de dezembro, com quase três semanas para ela se arranjar. Ou não dizer nada e esperar a ligação. A equipe inclui um campo, que outros também usam, e recusa o segundo, com aviso por escrito. E o favor vira combinado: o que sai, para quem, com base em quê. Há dados de clientes ali, e eles não saem de favor.

**Um degrau acima.** Quem é principal guarda desta história três papéis: a pergunta à SAP, com a resposta; a conta do contrato, com a chance escrita; e a lista de quem usa a cópia. Quem dirige lê outra coisa. Durante três anos, Heloísa recebeu um painel verde e elogiou. Ela premiou a ausência de falha, e ninguém da equipe achou que valia a pena levar uma dúvida sobre *permissão* a uma reunião que só perguntava por *falha*. A pergunta que faltou custava uma linha na pauta de cada trimestre: "de quais regras de fora esta operação depende, e quem as leu?".

::: exercicio Responda a Evaristo
Escreva a mensagem que Nair manda a Evaristo no dia seguinte. Ela precisa recusar a função disfarçada, sem humilhar, e abrir ou fechar a porta para o trabalho novo. Até seis frases.
:::
::: solucao
Uma versão: "Evaristo, obrigada por procurar uma saída rápida. Não vamos fazer a função, porque ela entrega o mesmo volume por outro nome, e a política proíbe o contorno, e não só a rota antiga. Se você enxerga uma leitura diferente do texto, me mande a seção, e eu incluo na pergunta à SAP. Precisamos de alguém que conheça a tabela para conferir o fluxo novo em janeiro, por dez dias. Se tiver interesse, me passe o preço até sexta. A decisão sobre isso é da Rute, com três propostas."

**Correção, de 0 a 5.** Recusa clara, com o motivo no uso e não na pessoa (2). Deixa aberta a chance de ele estar certo, com pedido de prova (1). Diz a verdade sobre o trabalho novo, sem prometê-lo (1). Mostra quem decide (1). Perde ponto quem ameaça, e quem finge que a ideia "ficou para depois".
:::

# agora
## A ficha da rota, preenchida
Uma página por rota resolve a maior parte das reuniões. Esta é a da Aroeira, em 10 de dezembro.

| Campo | O que está escrito |
|---|---|
| Uso | compras decide quantos potes pedir; dado de ontem serve |
| Rota | fluxo de replicação, visão publicada de linhas de pedido |
| Regra | política v.4.2026a, seção 2.2.2; resposta da SAP de 7 de dezembro, guardada |
| Volume | 40 milhões na carga; 60 mil por dia; 1 bloco de saída por mês |
| Mudanças | cria, altera, apaga; **troca de centro: testada, precisa de corte na cópia** |
| Quem percebe a falha | conferência por faixas, toda sexta, com Biel; alerta se passar de 24 horas |
| Quem lê | análise, compras e Dalva, com um campo a menos |
| Quando relê a regra | 31 de março e 30 de setembro, com Otávio |
| Se acabar | carga por arquivo, uma vez por semana, ensaiada em fevereiro |

As duas últimas linhas são as que faltavam na rota antiga. Repare que a do meio registra um achado, e não um desejo: o teste da linha que muda de grupo falhou no filtro, e o corte foi levado para a cópia.

## Quatro assinaturas, e o que cada uma quer dizer
"Está aprovado" é uma frase vazia enquanto não se diz *por quem* e *para quê*. Uma rota de extração junta quatro aprovações, e nenhuma cobre a das outras.

| Quem assina | O que afirma | O que **não** afirma |
|---|---|---|
| contratos | o uso, com este volume e destino, está permitido, com a resposta do fornecedor anexada | que a rota funciona |
| time do SAP | o sistema aguenta a carga, e a captura foi testada | que o uso está permitido |
| dono do dado | estes campos podem sair, para esta decisão | que chegam certos |
| equipe de dados | a cópia é conferida, e alguém percebe quando falha | que o preço vale a pena |

A rota antiga tinha uma assinatura, a última, e todos agiam como se fossem quatro. Quando uma pessoa assina por outra "para adiantar", o risco não some. Ele muda de dono sem que o novo dono saiba.

O arranjo custa tempo. Na Aroeira, foram seis dias a mais. Para uma cópia pequena, de um campo só, sem dado pessoal, junte as quatro em uma conversa de quinze minutos, com as respostas escritas. O que não se dispensa são as quatro *perguntas*.

## Trocar de rota sem deixar buraco
A rota velha acaba, a nova começa. Entre as duas mora um tipo de perda que nenhuma delas acusa. Biel ia fazer assim: desligar a antiga na sexta, carregar tudo no sábado e ligar as mudanças no domingo. O que mudou no sábado, depois de a carga passar por aquela linha, fica de fora.

A ordem certa é a mesma que [aula:sapodata] prova para um caso menor. **Primeiro se liga a captura de mudanças; depois se faz a carga; por último se aplicam as mudanças guardadas.** Quem usa um produto só, com carga inicial e mudanças, espera que ele cuide disso, e testa. Quem usa dois, um para a carga e outro para as mudanças, precisa cuidar sozinho.

```svg alt="Em cima, rota antiga, carga e mudanças em sequência, com um intervalo em que ninguém anota. Embaixo, a captura de mudanças começa antes da carga e continua, e a rota antiga só para depois" legenda="O tempo vai da esquerda para a direita. Veja se a faixa verde já existe quando a azul começa."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><text x="20" y="26" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Com buraco</text><rect x="20" y="38" width="112" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="76" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">rota antiga</text><rect x="140" y="38" width="104" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="192" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">carga</text><rect x="270" y="38" width="112" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="326" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">mudanças</text><path d="M192 78V100M258 78V100" stroke="#fb8b8b" stroke-width="2"/><path d="M192 90H258" stroke="#fb8b8b" stroke-width="3"/><text x="225" y="118" font-size="15" text-anchor="middle" fill="#fb8b8b">ninguém anota</text><path d="M20 136H382" stroke="#33414f" stroke-width="2"/><text x="20" y="162" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Sem buraco</text><rect x="20" y="174" width="232" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="136" y="196" font-size="15" text-anchor="middle" fill="#e6edf3">rota antiga</text><rect x="90" y="214" width="292" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="236" y="236" font-size="15" text-anchor="middle" fill="#e6edf3">mudanças anotadas</text><rect x="130" y="254" width="104" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="182" y="276" font-size="15" text-anchor="middle" fill="#e6edf3">carga</text><rect x="242" y="254" width="140" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="312" y="276" font-size="15" text-anchor="middle" fill="#e6edf3">aplica e compara</text></svg>
```

Na semana em que as duas rotas convivem, três combinados evitam confusão:

1. **Só uma alimenta os painéis.** A outra grava em um lugar à parte. Duas fontes no mesmo destino dão linha em dobro.
2. **Compare as duas entre si e com a origem.** Se a nova difere da antiga, a errada pode ser a antiga. Na Aroeira, eram 212 linhas, e as erradas estavam na cópia de três anos.
3. **Marque a data de desligar.** Rota velha "por garantia" vira dependência outra vez. Desligar é uma tarefa, com nome.

O segundo item tem um lado humano. Descobrir que o número antigo estava errado põe em dúvida três anos de compras. Biel quis "ajustar a nova para bater com a velha". Nair respondeu com um pedido: publicar a diferença, com a causa, antes que alguém a encontrasse. A maneira de dar essa notícia está em [aula:conflitonumero].

## Ensaie a trava antes que ela venha
O bloqueio com data é um presente raro: dá para ensaiá-lo. Em ambiente de teste, instale a correção, ou retire a permissão do usuário técnico, e deixe por um dia inteiro. Depois pergunte:

- que cópias pararam, e quanto tempo alguém levou para perceber?
- que programa parou e *não* estava na lista?
- quem ligou reclamando, e de que área?

A terceira pergunta encontra as Dalvas. Nenhuma ferramenta conhece quem recebe um arquivo por e-mail toda manhã.

O ensaio produz a frase que muda a reunião com a diretoria: "ontem, em teste, a compra de potes ficou sem dado às 6h, e ninguém percebeu até as 15h".

## Quatro sinais para vigiar depois da festa
| Sinal | Pergunta que responde | Quando chamar alguém |
|---|---|---|
| idade da linha mais nova na cópia | ela está andando? | passou de 26 horas, com ciclo de 24 |
| exclusões por dia | elas continuam chegando? | **zero por três dias seguidos** |
| diferenças na conferência de sexta | ela está certa? | qualquer uma sem causa escrita |
| volume de saída no mês | o contrato aguenta? | 80% do bloco |

O segundo é o que costuma faltar. Um fluxo quebrado só para exclusões fica verde, rápido e barato. O silêncio é o único sintoma, e só aparece para quem conta. Os limites são do caso; tire os seus do histórico.

## Exercícios, do reconhecimento à banca
::: exercicio Três perguntas, três respostas
Uma equipe diz: "nossa extração por planilha está liberada, porque o acesso nunca foi bloqueado e roda há dois anos". Separe o que a frase prova, o que ela não prova e a pergunta que falta.
:::
::: solucao
Prova que funciona e que nada impede hoje. Não prova que o uso é permitido. Faltam: que regra permite este uso, com este volume, em que versão, e quem leu.

**Correção, de 0 a 3.** Separa funcionar de poder (1). Percebe que ausência de bloqueio é um terceiro fato (1). A pergunta traz uso, volume e versão (1).
:::

::: exercicio A conta que muda de mesa
Outra empresa tem a mesma escolha da Aroeira. Lá, um mês sem dados novos custa 300 mil, e o fluxo custa 152 mil no primeiro ano, começando agora ou daqui a nove dias. Esperar e receber um sim custa 15 mil. Esperar e não receber custa o fluxo mais 7 dias às cegas. Que chance mínima de sim justifica esperar? A equipe acha que a chance é de 30%. O que você recomenda?
:::
::: solucao
Sete dias às cegas custam $300 \times 7/30 = 70$ mil. A espera compensa quando $15p + (152 + 70)(1 - p) < 152$, ou seja, $p > 70/207 = 34\%$.

Com 30%, a conta manda começar já, por pouco. Uma diferença de 4 pontos em um palpite não decide nada. Vale mais mudar o problema: ligar para a SAP e pedir uma resposta parcial em três dias, ou adiantar a compra de janeiro para dezembro, o que derruba a perda dos sete dias. Com a perda pela metade, o corte cai para 20%, e esperar passa a compensar.

**Correção, de 0 a 5.** Conta certa (2). Reconhece que 30% é um palpite e que a margem é estreita (1). Propõe agir sobre a perda ou sobre a resposta (1). Diz com quem confere os 300 mil (1).
:::

::: exercicio O teste que o fornecedor não fez
Um fornecedor entrega um relatório de aceite: "10 linhas criadas, 10 alteradas e 10 apagadas, todas refletidas na cópia". O fluxo filtra por centro, e o centro não faz parte da chave. Que dois testes faltam, e que resultado você espera de cada um?
:::
::: solucao
Primeiro, apagar linhas **com o filtro ligado**: se as dez apagadas chegaram, ou o filtro estava desligado, ou a ferramenta trata a exclusão à parte. Peça a configuração usada. Segundo, transferir uma linha de um centro para outro: o esperado, em um filtro simples, é a versão antiga ficar na cópia.

Se os dois passarem, ótimo: a ferramenta faz mais do que a documentação promete, e isso precisa estar escrito, porque uma atualização pode desfazer.

**Correção, de 0 a 4.** Nota que o relatório não diz se o filtro estava ligado (1). Propõe a troca de grupo (1). Prevê os resultados com o motivo (1). Pede registro do que não está documentado (1).
:::

## Questão de qualificação
::: exercicio Cinco anos de cópia
Uma empresa com SAP em instalação própria vai levar dados a um lago de outro fornecedor por cinco anos. Há três propostas na mesa:

- **A.** Replicação por produto do fornecedor do ERP. 11 mil por mês. Resposta por escrito de que o uso é permitido.
- **B.** Conector de terceiro, por OData. 4 mil por mês. O fabricante diz que é "compatível com a política"; a SAP não se manifestou sobre o volume.
- **C.** Compartilhamento sem cópia própria. 18 mil por mês. Vale também para outras seis áreas, que ainda não decidiram.

Um diretor pergunta: "por que não B, se é a mais barata e ninguém proibiu?". Escreva a recomendação em até uma página, com o que faria você mudar de ideia.
:::
::: solucao
**O que o diretor tem de certo.** B custa 420 mil a menos que A em cinco anos. Ninguém proibiu. E há sinal público de que ler por OData é um caminho aceito, com a ressalva "neste momento".

**O que falta em B.** A frase do fabricante não vale pela SAP, que declarou não avaliar produtos de terceiros. O volume é a dúvida, e a política não dá número. Logo, a economia de 420 mil está comprada com um risco que ninguém mediu.

**Meça.** Se B for suspensa no meio, a empresa paga a mudança às pressas e fica um período sem dados. Digamos 60 mil de obra e dois meses a 25 mil: 110 mil. Mesmo com chance de 100%, isso é menos que a economia. **Por dinheiro, B ganha.** Quem recomenda A por medo precisa dizer que perda não está nessa conta: a suspensão de *todo* o acesso por API, por exemplo, que pararia também a loja. A política fala em suspender ou encerrar acesso [@sappolitica, seção 3]. Essa é a pergunta a fazer à SAP e ao jurídico.

**Recomendação defensável.** Perguntar por escrito sobre B, com volume, destino e o nome do conector, e com 30 dias de prazo. Enquanto isso, contratar B por mês, e não por ano, com acesso separado do da loja, para que uma suspensão não a alcance. Manter A desenhada e sem contrato. Deixar C para quando duas das seis áreas confirmarem: com três áreas dividindo por igual, cada uma paga 6 mil.

**O que mudaria a resposta.** Um não da SAP sobre B leva a A. Um sim com limite de volume abaixo do necessário, também. Se o acesso não puder ser separado do da loja, A já.

**Também é defensável A desde já**, se a empresa mostrar que a perda por parada da loja, vezes uma chance modesta, passa de 420 mil. Não é defensável B sem pergunta nenhuma, nem A "porque é mais seguro", sem número.

**Correção, de 0 a 10.** Reconhece o argumento do diretor e faz a conta de cinco anos (2). Separa a voz do fabricante da voz da SAP (2). Encontra a perda que falta na conta (2). Decisão reversível, com prazo (2). Gatilhos claros de mudança (2).
:::

## Um roteiro de pesquisa que cabe em um semestre
**Pergunta.** Quando um fornecedor de ERP muda a regra de extração, por qual caminho a notícia chega a quem usa a cópia, e quanto demora?

**Método.** Entrevistas em dez organizações, com três pessoas em cada: quem opera o sistema, quem cuida da cópia e quem usa o dado. Cada uma conta, em separado, quando soube da mudança de 2024 e da de 2026. As datas são conferidas em mensagens e atas, quando a organização permitir.

**Dado.** Datas, papéis e canais. Nenhum nome, nenhum valor de contrato.

**Ameaça à validade.** A memória encurta o tempo, e quem demorou tem motivo para arredondar. Por isso as atas. Organizações que aceitam falar sobre o assunto devem ser as que se saíram melhor. Diga isso no título do trabalho, e não em uma nota.

# lembrar
## O que está firme, com que data
**Escrito pela SAP e lido em 30 de dezembro de 2026.** A política v.4.2026a proíbe a extração sistemática ou em grande escala fora dos caminhos indicados. O ODP por RFC, para uso de clientes e parceiros, estava classificado como não permitido e era o único item da lista em meados de 2026. A suspensão da trava acabava em 31 de dezembro de 2026.

**Contado por terceiros.** O histórico da nota desde 2022 e o aval ao ODP por OData. O segundo vem de uma associação de usuários que relata uma palestra da SAP. As notas técnicas exigem login, e o documento de perguntas e respostas da SAP recusou a nossa leitura.

**Nosso.** Os valores, as contas, a definição de rota sustentável, o caso da linha que muda de grupo e todas as pessoas da história.

**Até onde lemos.** Das 29 obras desta aula, 4 foram lidas só no resumo. Não encontramos, nesta busca, estudo independente que comparasse rotas de extração do SAP em custo, atraso ou falhas. O que existe é documentação de quem vende uma delas.

**Se você lê isto em 2027**, a primeira tarefa é reabrir a política e a orientação sobre o ODP. A aula ensina a pergunta. A resposta tem validade.

## Onde especialistas discordam
::: debate Regra de proteção ou regra de mercado?
A SAP descreve a política como defesa do sistema diante de um tráfego automático que cresceu muito e de riscos novos de segurança [@sapapresenta, p. 4 a 7]. Concorrentes a descrevem como cerca em volta do dado do cliente. A autoridade alemã não viu, por ora, sinais de abuso, e seguiu observando. Um analista ouvido na mesma reportagem lembra que uma opção pode existir e ainda assim ser cara, limitada e difícil de usar [@cio2026].

As duas descrições podem ser verdadeiras ao mesmo tempo. Uma regra protege o sistema *e* favorece quem vende a alternativa. Para decidir uma rota, você não precisa resolver o debate. Precisa saber que ele continua e pôr a saída no contrato.
:::

::: debate Copiar ou compartilhar?
Quem defende o compartilhamento aponta o fim das cópias desencontradas e o controle em um lugar só. Quem defende a cópia aponta a independência, a história guardada e o custo previsível de consultar. A nossa leitura: compartilhe o que muitos leem pouco, copie o que poucos leem muito ou precisam repetir daqui a dois anos.
:::

## O que ainda não se sabe
::: aberto Quanto é "grande escala"?
O texto não diz, e é possível que nem deva: um número fixo convidaria a parar um pouco abaixo dele. Falta um estudo que ligue volume, horário e efeito no sistema de origem. Um jeito de começar é medir, em ambiente de teste, o tempo de resposta de uma transação comum enquanto uma extração cresce em degraus. O resultado não diria o que a SAP permite. Diria a partir de que ponto o argumento da proteção tem apoio nos números daquele sistema.
:::

::: aberto Provar que a cópia não perdeu nada
Quando só há consultas, sem registro de mudanças, já se sabe o que dá para garantir em alguns modelos [@andreakis2026b]. As filas de fornecedor ficam no meio: guardam mudanças, mas quem lê não vê como foram geradas. Que conferência mínima, barata e feita de fora, bastaria para confiar em uma fila que não se pode abrir? É uma pergunta de pesquisa e de contrato.
:::

## Para a segunda-feira
1. Liste as cópias que saem do SAP. Ao lado de cada uma, escreva a regra que a permite e quem a leu. Os espaços em branco são o seu trabalho.
2. Peça ao time do SAP o resultado da autoavaliação de ODP e a lista de usuários técnicos com acesso.
3. Pergunte a cada área se ela precisa do saldo ou do movimento.
4. Em uma cópia com filtro, mude uma linha de grupo e veja o que acontece amanhã.
5. Descubra quem lê a sua cópia, e quem lê de quem lê.
6. Ponha na agenda, com nome, duas releituras da regra por ano.
7. Escreva o que acontece se a rota acabar em 30 dias. Uma frase já é mais do que quase toda equipe tem.

**O que nos faria mudar de conselho.** Se a SAP publicar limites numéricos por caminho, a pergunta por escrito vira uma consulta à tabela. Se uma decisão judicial ou de autoridade garantir a extração por terceiros, as rotas fora da lista voltam à mesa. E se a empresa for sair do SAP em um ano, não construa rota nenhuma: peça a exportação completa e gaste o esforço em conferi-la.
