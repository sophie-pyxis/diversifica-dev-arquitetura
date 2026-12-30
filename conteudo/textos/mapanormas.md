# ideia
## Um texto obriga você por uma de quatro portas
*Leituras feitas em 29 de dezembro de 2026, para estudo. Nada aqui é orientação jurídica. Confirme alcance, redação e prazo com quem responde por isso na sua organização.*

A primeira passada separou regra de referência. A separação funciona, e esconde uma pergunta: **como** um texto que ninguém votou vira obrigação? O NIST CSF nasceu nos Estados Unidos e a ISO é uma organização privada. Mesmo assim, há empresas brasileiras que não têm escolha sobre eles. Existem quatro portas.

| Porta | Como a obrigação chega | Exemplo lido para esta aula |
|---|---|---|
| **Lei** | O texto nomeia quem alcança | A LGPD manda os agentes de tratamento adotarem medidas de segurança aptas a proteger dados pessoais [@lgpd2018, art. 46] |
| **Regra de quem tem poder delegado** | Uma lei autoriza um órgão a regular um grupo | O Conselho Monetário e o Banco Central, para as instituições autorizadas [@cmn4893, art. 1º] |
| **Empréstimo** | Uma regra manda usar um padrão que está fora dela | O Banco Central exige certificação "em norma reconhecida internacionalmente" dos provedores que ligam instituições à sua rede [@bcb498, art. 3º, XI] |
| **Contrato** | Você assinou | O cliente pede ISO 27001, e a cláusula aceita |

A terceira porta é a que engana. A norma internacional continua voluntária para o mundo, e obrigatória para quem está naquela lista. O Código de Defesa do Consumidor tem uma porta parecida, e larga: proíbe colocar no mercado produto ou serviço em desacordo com normas de órgãos oficiais ou, na falta delas, da ABNT ou de entidade credenciada [@cdc1990, art. 39, VIII]. Quando e como isso vale para um serviço digital é pergunta para o jurídico. Para o mapa, a consequência é uma só: não escreva "voluntária" ao lado de um documento sem dizer **para quem**.

::: definicao Mapa de normas, nesta aula
Uma tabela em que cada linha liga uma exigência a um controle, com cinco campos além dos nomes: por que **porta** a exigência chega; quem ela **alcança**; que **tipo de relação** existe entre a exigência e o controle; onde está a **prova**; e em que **data** a redação foi lida.
:::

A definição é da aula. O campo novo é o tipo de relação. Quase todo mapa diz "o controle 7 atende ao artigo 3º" e para aí. Atende inteiro ou um pedaço? O resto da aula gira em torno dessa diferença.

## Cada documento é feito de uma peça diferente
Pôr os documentos lado a lado parece natural. Eles não são da mesma matéria.

| Documento | De que é feito | O que ele não faz |
|---|---|---|
| ISO/IEC 27001:2022 | Requisitos para um **sistema de gestão**: estabelecer, implementar, manter e melhorar [@iec27001] | A página pública não lista controles. O texto é pago e não foi lido aqui |
| NIST CSF 2.0 | **Resultados** desejados, em seis funções | Não prescreve os resultados nem como chegar a eles [@csf2, p. 1] |
| CMN 4.893 e BCB 85 | **Mínimos**: política, plano, controles, testes, contratos, guarda de documentos | Não alcançam quem está fora do artigo 1º |
| LGPD | Um **dever aberto**: medidas "aptas" | Não diz quais medidas |

O CSF tem 6 funções, 22 categorias e 106 subcategorias, contadas no núcleo publicado em 2024 [@csf2, p. 15-23]. O documento avisa que elas não são uma lista de tarefas e que a ordem não indica importância [@csf2, p. 3]. Avisa também que ele pode ser adotado por vontade própria **ou por mandato de governo** [@csf2, p. 2]. É a terceira porta de novo, dita pelo próprio autor.

Sobre a ISO, a página pública informa uma coisa que derruba um hábito. Quem declara conformidade não pode excluir nenhum requisito das cláusulas 4 a 10 [@iec27001]. "Seguimos a 27001, menos a parte de gestão" não é uma versão leve da norma. É outra coisa, e precisa de outro nome.

::: limite Como lemos a ISO nesta aula
O site da ISO recusou a leitura automática. Usamos a página da IEC, que publica a norma junto com ela. Dali saem o título, a edição, o objeto e a frase sobre as cláusulas. Nenhum controle da norma é descrito aqui, porque não tivemos o texto. Quem precisa dela deve comprá-la ou consultá-la em uma biblioteca que a assine.
:::

## Ligar normas é um trabalho de terminologia antes de ser de segurança
Por que é tão difícil comparar dois documentos que falam do mesmo assunto? O guia do NIST sobre mapas busca a resposta em uma disciplina inesperada: a **ciência da terminologia**, que estuda como as áreas nomeiam seus conceitos. Dela vem a ideia de que um conceito nunca existe sozinho. Ele se define pela posição em um sistema, em relação aos vizinhos [@nist8477, p. 5].

"Controle de acesso" ajuda a ver. Em um texto, ele inclui a porta do prédio. Em outro, a porta está em "segurança física", e "acesso" é só o de sistemas. A palavra é a mesma, e a fronteira mudou de lugar. Quem compara pelo nome acha uma igualdade que não existe e deixa de ver outra, porque o par verdadeiro tem um nome diferente.

O mesmo guia recomenda escrever, antes do primeiro par, para que o mapa serve: quem vai usar, com que objetivo, que tipo de conceito entra, em que direção se lê e o quanto ele pretende ser completo [@nist8477, p. 6-7]. Leva dez minutos e muda o resultado. "Achar onde ler mais" e "provar ao supervisor" pedem mapas diferentes dos mesmos documentos. O segundo não se constrói com o primeiro.

## Por que o regulador manda planejar em vez de mandar fazer
A CMN 4.893 pede uma política, um plano, um diretor responsável, um relatório anual. É muita gestão para uma regra de segurança. Por que não dizer "use tal tecnologia" e pronto?

Cary Coglianese e David Lazer deram nome a esse estilo: **regulação baseada em gestão**. O regulador obriga a organização a planejar em direção a um objetivo público e deixa para ela o modo de chegar. Eles estudaram casos de segurança de alimentos, segurança industrial e proteção ambiental, e concluíram que o arranjo pode funcionar bem quando os regulados são muito **diferentes entre si** e quando o resultado é **difícil de medir** [@coglianese2003]. Lemos o resumo.

As duas condições descrevem segurança da informação. Um banco com milhões de clientes e uma corretora de 40 pessoas não cabem na mesma lista de tecnologias. E ninguém mede "ataques que não aconteceram". A própria resolução pede que a política seja compatível com o porte, o perfil de risco e a complexidade [@cmn4893, art. 2º, § 1º].

O preço está no mesmo resumo: esse estilo exige um entrelaçamento bem maior entre público e privado e convive com a ambiguidade sobre o que é "boa gestão". Quem monta um mapa de normas está trabalhando dentro dessa ambiguidade. Ela não é defeito do texto. É o jeito como o texto foi feito para funcionar.

Repare que o estilo não é puro. Em dezembro de 2025, a mesma resolução ganhou itens bem concretos: isolar o ambiente Pix, testar intrusão ao menos uma vez por ano, impedir que prestadores acessem as chaves privadas [@cmn4893, art. 3º-A e 22-A]. Quando um dano específico aparece, o regulador sai da gestão e entra na tecnologia.

## "Até 55 por hora" e "devagar" custam a pessoas diferentes
A LGPD diz "medidas aptas". A resolução diz "ao menos uma vez por ano". São dois jeitos de escrever lei, e a teoria do direito os separa há muito tempo. Louis Kaplow deu a versão econômica, com um exemplo de estrada: uma lei pode proibir passar de 55 milhas por hora ou pode proibir velocidade excessiva. A primeira forma ele chama de **regra**; a segunda, de **padrão**. A diferença, para ele, é uma só: o conteúdo foi decidido **antes** ou **depois** de a pessoa agir [@kaplow1992, p. 559-560].

Daí sai uma conta de quem paga. A regra custa mais para ser escrita. O padrão custa mais para quem precisa interpretá-lo antes de agir e para quem julga depois. E, quando a pessoa consegue descobrir barato o que a regra diz sobre o seu caso, o comportamento tende a acompanhar melhor o texto [@kaplow1992, p. 557].

Aplique ao mapa. Uma linha de regra ("teste anual") se responde com um relatório e uma data. Uma linha de padrão ("aptas") só se responde com um **raciocínio** guardado: o que sabíamos, que opções havia, por que escolhemos esta, para estes dados. Quem preenche as duas com o mesmo "sim" deixa a segunda sem defesa, porque o conteúdo dela será decidido depois, por outra pessoa, com o incidente na mesa.

Repare também em quem herdou o custo. Enquanto a ANPD não fixa padrões mínimos, cada organização paga, sozinha, pela interpretação. As grandes têm equipe para isso. As pequenas compram um mapa pronto.

## O Brasil tem três andares, e um deles está em obra
| Andar | Texto | Situação em 29 de dezembro de 2026 |
|---|---|---|
| Todos que tratam dados pessoais | LGPD, arts. 46 a 50 | Em vigor. A ANPD **pode** fixar padrões técnicos mínimos [@lgpd2018, art. 46, § 1º] |
| | Padrões mínimos da ANPD | Em elaboração interna, sem consulta pública realizada [@anpdagenda2026] |
| | Comunicação de incidentes | Resolução CD/ANPD 15, de 2024 [@anpd15] |
| Setor financeiro | CMN 4.893; BCB 85; BCB 498 | Em vigor; mudadas em 2025 e 2026 |
| Governo federal | Política Nacional de Segurança da Informação | Decreto 12.572, de 2025, no lugar do de 2018 [@decreto12572, art. 12] |
| | Instruções do Gabinete de Segurança Institucional | Em vigor, algumas anteriores ao decreto novo |
| | Programa de Privacidade e Segurança, PPSI | Portaria 9.511, de 2025; guia de 2026 [@portaria9511; @ppsi2026] |
| Qualquer setor | Marco Legal da Cibersegurança | **Projeto**: PL 4.752, de 2025, com a relatoria em comissão do Senado [@pl4752] |

A última linha está na tabela para ser evitada. Projeto não obriga ninguém. Ele pode ficar no radar, em outra folha. Outros setores têm reguladores próprios, como energia, telecomunicações, seguros e mercado de capitais. Não os lemos para esta aula, e a ausência deles aqui não quer dizer que não existam regras.

A linha dos padrões mínimos é a mais importante para quem diz "a LGPD exige criptografia". Ela não diz isso. Diz "aptas", e o órgão que poderia detalhar ainda não detalhou. O que apta quer dizer em um caso depende da natureza dos dados, das características do tratamento e do estado da tecnologia, que são os critérios que a lei dá ao regulador. O que a empresa escolhe hoje será julgado com esses olhos.

```svg alt="Quatro caixas à esquerda, lei, regra delegada, empréstimo e contrato, com setas que chegam à mesma organização à direita" legenda="Leia cada linha da esquerda para a direita. Antes de escrever voluntária no mapa, veja se o texto não entrou por uma das outras portas."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="200" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Quatro portas para a mesma obrigação</text><rect x="14" y="44" width="238" height="48" rx="9" fill="#43242a" stroke="#fb8b8b" stroke-width="2" /><text x="26" y="64" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">Lei</text><text x="26" y="83" font-size="15" fill="#e6edf3" text-anchor="start">LGPD</text><path d="M252 68H290" stroke="#fb8b8b" stroke-width="2.5" /><path d="M298 68l-10 -6v12z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.6s" begin="-0.0s" repeatCount="indefinite" path="M252 68H290"/></circle><rect x="14" y="102" width="238" height="48" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2" /><text x="26" y="122" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Regra delegada</text><text x="26" y="141" font-size="15" fill="#e6edf3" text-anchor="start">CMN 4.893, BCB 85, BCB 498</text><path d="M252 126H290" stroke="#facc15" stroke-width="2.5" /><path d="M298 126l-10 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-0.6s" repeatCount="indefinite" path="M252 126H290"/></circle><rect x="14" y="160" width="238" height="48" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2" stroke-dasharray="7 5"/><text x="26" y="180" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">Empréstimo</text><text x="26" y="199" font-size="15" fill="#e6edf3" text-anchor="start">a regra manda usar um padrão</text><path d="M252 184H290" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M298 184l-10 -6v12z" fill="#c084fc"/><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="2.6s" begin="-1.2s" repeatCount="indefinite" path="M252 184H290"/></circle><rect x="14" y="218" width="238" height="48" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2" /><text x="26" y="238" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">Contrato</text><text x="26" y="257" font-size="15" fill="#e6edf3" text-anchor="start">o cliente pediu, você assinou</text><path d="M252 242H290" stroke="#6aaeff" stroke-width="2.5" /><path d="M298 242l-10 -6v12z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.6s" begin="-1.7999999999999998s" repeatCount="indefinite" path="M252 242H290"/></circle><rect x="300" y="44" width="86" height="222" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="343" y="148" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">Você</text><text x="343" y="170" font-size="15" fill="#e6edf3" text-anchor="middle">com prova</text><text x="200" y="300" font-size="15" fill="#a9b7c6" text-anchor="middle">A porta tracejada é a que mais engana:</text><text x="200" y="320" font-size="15" fill="#a9b7c6" text-anchor="middle">a referência segue voluntária para os outros</text></svg>
```

Como esse conjunto entra na governança de tecnologia, com objetivos e responsáveis, é assunto de [aula:cobit]. Quem decide quanto risco aceitar está em [aula:apetite], e o que acontece quando a governança só existe no papel, em [aula:governancareal]. Inteligência artificial tem um mapa próprio, em [aula:riscoia].

# imagine
## O que a cozinha ensina e o que ela esconde
**Onde acerta.** A fiscal, o livro e o selo respondem a perguntas diferentes. A fiscal pode fechar. O livro ensina. O selo convence quem passa. Pôr os três na mesma prateleira faz alguém responder à fiscal com o livro.

**Onde engana.** Na história, a fiscal traz uma lista curta e pública. Na segurança, parte da lista diz "medidas aptas", e quem decide se eram aptas olha depois do acidente. E o livro pode virar lei: há regra que manda seguir "norma reconhecida", sem escrever qual.

**O que esconde.** A cozinha tem uma fiscal. Um banco que usa dados de pessoas tem pelo menos duas autoridades, com relógios próprios. Um órgão federal que contrata uma empresa privada junta três andares de regra. O trabalho difícil do mapa está no lugar em que dois textos falam da mesma geladeira com temperaturas diferentes.

# preveja
## A mesma palavra em seis exigências pede coisas diferentes
Preveja: o banco já exige segundo fator de quem entra de fora da rede. Quantos dos textos sobre segundo fator ele atendeu?

A intuição responde "todos, é o mesmo controle". Leia o que cada um pede.

| Texto | O que pede sobre segundo fator |
|---|---|
| CMN 4.893, art. 3º, § 9º, III | Para acesso à rede corporativa **a partir de ambientes externos** [@cmn4893, art. 3º] |
| CMN 4.893, art. 3º-A, I, "a" | Para acesso **administrativo** aos ambientes **Pix e STR** [@cmn4893, art. 3º-A] |
| PPSI, medida 6.4 | Para acesso remoto à rede [@ppsi2026, p. 37] |
| PPSI, medida 6.5 | Para **todas** as contas administrativas, em **todos** os ativos [@ppsi2026, p. 37] |
| NIST CSF 2.0, PR.AA-03 | Pessoas, serviços e equipamentos são **autenticados** [@csf2, p. 19]. A palavra "fator" não aparece |
| LGPD, art. 46 | Medidas aptas. Não fala em fator [@lgpd2018, art. 46] |

STR é o sistema por onde os bancos movimentam suas reservas. O PPSI vale para órgãos federais, e entra na conta porque o Banco Alameda, fictício, quer vender um serviço a um deles.

Escreva cada exigência como um conjunto de pares: **quem** entra e **por que porta**. O controle do banco também é um conjunto. A consulta conta quantos pares de cada exigência ele cobre.

```sql rodar
create table exige(texto text, quem text, porta text);
insert into exige values
  ('CMN 4.893, 3º § 9º', 'todos',  'de fora'),
  ('CMN 4.893, 3º-A',    'admin',  'Pix e STR'),
  ('PPSI, medida 6.4',   'todos',  'de fora'),
  ('PPSI, medida 6.5',   'admin',  'de fora'),
  ('PPSI, medida 6.5',   'admin',  'de dentro'),
  ('PPSI, medida 6.5',   'admin',  'Pix e STR');
create table controle(quem text, porta text);
insert into controle values
  ('todos', 'de fora'), ('admin', 'de fora');
select texto, count(*) as partes,
  count(c.quem) as cobertas,
  case when count(*) = count(c.quem) then 'inteira'
       when count(c.quem) > 0 then 'em parte'
       else 'nada' end as resposta
from exige e left join controle c using (quem, porta)
group by texto order by texto;
```

Duas respostas inteiras, uma em parte e um **nada**. O "nada" é o artigo 3º-A, que protege o ambiente mais sensível do banco. Quem trabalha dentro do prédio e administra o Pix entra com uma senha só. O controle existe, tem nome igual ao da norma e deixou de fora o caso que ela mais queria.

A quebra em pares é uma simplificação da aula, feita à mão. Outra pessoa poderia separar serviços de pessoas ou contas de emergência das comuns, e a contagem mudaria. Isso não enfraquece o método. Mostra onde a discussão deve acontecer: nos pares, com nomes, e não na palavra "MFA".

## Dizer "está relacionado" ajuda menos do que parece
Todo mapa pronto que circula na internet faz ligações. O que elas afirmam?

O NIST olhou para os mapas existentes e fez uma crítica dura. Muitos não caracterizam a relação: dizem que dois conceitos estão ligados e não dizem se são equivalentes, se um ajuda o outro, se um é pré-requisito ou se só se tocam. Quem usa precisa adivinhar. Esses mapas poupam **um pouco** de tempo ao apontar para onde ler, e a pessoa ainda tem de ler os dois documentos [@nist8477, p. 2].

Repare em quem está falando. O NIST publica as referências que ligam o CSF a outros padrões, e classifica as do CSF 1.1 e 2.0 como o tipo mais simples: um cruzamento, que só diz que existe relação [@nist8477, p. 10]. Usar esse arquivo como prova de que "cumprir a ISO cumpre o CSF" é pedir a ele o que o autor diz que ele não dá.

A previsão que vale guardar: quanto mais verde e completo for um mapa comprado pronto, mais perguntas você deve fazer sobre o que o verde quer dizer.

## O certificado mais citado pode ser o do vizinho
Quem tem ISO 27001? Mona Mirtsch, Jan Kinne e Knut Blind examinaram os sites de empresas alemãs, em uma base de mais de 900 mil. Acharam 2.664 que mencionavam a norma. Uma parte delas não era certificada: apontava para **parceiros** certificados, como o centro de dados. Entre as certificadas, quase metade era do setor de tecnologia da informação e comunicação, e as maiores e mais inovadoras tinham mais chance de ter o certificado [@mirtsch2021]. Lemos o resumo.

A lição para o mapa é a coluna do dono. "ISO 27001: sim (nuvem)" é uma frase sobre a nuvem. Ela pode sustentar o controle físico do prédio, que a nuvem faz. Não sustenta a revisão de acessos, que é sua. Como responder a um cliente sobre controle herdado está em [aula:respostaseguranca].

## Certificar deveria dar lucro, e o estudo não achou
Carol Hsu, Tawei Wang e Ang Lu esperavam que empresas certificadas na ISO 27001 fossem melhor nos negócios. Compararam empresas dos Estados Unidos e de países europeus e **não acharam** ganho em retorno sobre ativos nem na bolsa. A explicação que propõem: boa gestão de segurança é vista como obrigação, e não como vantagem [@hsu2016]. Lemos o resumo. Outros estudos medem outra coisa, a reação da bolsa ao anúncio, e discordam entre si; estão em [aula:duedil].

Dois cuidados. Não achar efeito não prova que ele não existe, e lucro não é segurança. O estudo não olha incidentes. Uma revisão da pesquisa sobre a norma, feita por Giovanna Culot e colegas, organiza o que se estudou em cinco focos, entre eles os resultados possíveis e a relação com outros padrões, e propõe uma agenda de pesquisa [@culot2021]. Lemos também só o resumo. Se alguém disser em uma reunião que a certificação "comprovadamente reduz incidentes", peça o estudo. Não o encontramos nesta busca.

# rodar
## Três setas certas podem levar a uma conclusão errada
Bento tem dois mapas prontos. O primeiro liga a ISO 27001 ao CSF. O segundo liga o CSF à CMN 4.893. Ele propõe juntar os dois: "se A liga com B, e B liga com C, então nosso certificado cobre a resolução". Quando isso é verdade?

O NIST descreve um estilo de mapa que permite responder. Cada exigência é tratada como um conjunto de coisas pedidas, e a relação entre duas delas é uma de cinco: **igual**, **dentro de** (subconjunto), **contém** (superconjunto), **cruza** (há parte comum, e cada uma tem algo que a outra não tem) e **nada em comum** [@nist8477, p. 15-16].

::: teorema O que se conserva quando se juntam dois mapas
Sejam $A$, $B$ e $C$ conjuntos não vazios.
1. Se $A$ está dentro de $B$ e $B$ está dentro de $C$, então $A$ está dentro de $C$.
2. Se $A$ está dentro de $B$ e $B$ não tem nada em comum com $C$, então $A$ não tem nada em comum com $C$.
3. Se $A$ cruza $B$ e $B$ cruza $C$, **qualquer** das cinco relações entre $A$ e $C$ é possível.
:::

::: demonstracao
**1.** Tome um elemento de $A$. Ele está em $B$, porque $A$ está dentro de $B$, e portanto em $C$. Além disso, $B$ tem algo fora de $A$, que também está em $C$; logo $C$ é maior que $A$.

**2.** Se houvesse um elemento comum a $A$ e $C$, ele estaria em $B$, por estar em $A$. Seria então comum a $B$ e $C$, o que a hipótese proíbe.

**3.** Bastam cinco exemplos. Tome sempre $B = \{1, 2\}$. Com $A = \{1, 3\}$ e $C = \{1, 3\}$, os dois cruzam $B$ e são iguais. Com $A = \{1, 3\}$ e $C = \{1, 3, 4\}$, $A$ está dentro de $C$; trocando os papéis, $A$ contém $C$. Com $A = \{1, 3\}$ e $C = \{1, 4\}$, eles se cruzam. Com $A = \{1, 3\}$ e $C = \{2, 4\}$, não têm nada em comum. Em todos os casos, $A$ e $C$ cruzam $B$: têm um elemento nele, um fora dele, e deixam de ter outro que é dele.
:::

A terceira parte é a que derruba a proposta de Bento. Entre documentos escritos por gente diferente, "cruza" é a relação mais comum. Duas setas de "cruza" em sequência não informam **nada** sobre as pontas. O programa confere isso por força bruta, com todos os conjuntos de até quatro elementos.

```python rodar
from itertools import combinations


def nome(a, b):
    if a == b:
        return "igual"
    if a < b:
        return "dentro"
    if a > b:
        return "contém"
    return "cruza" if a & b else "nada"


def compor():
    base = range(4)
    partes = [frozenset(c) for n in range(1, 5) for c in combinations(base, n)]
    tabela = {}
    for a in partes:
        for b in partes:
            for c in partes:
                par = nome(a, b), nome(b, c)
                tabela.setdefault(par, set()).add(nome(a, c))
    return tabela


t = compor()
for par in (
    ("dentro", "dentro"),
    ("contém", "contém"),
    ("igual", "cruza"),
    ("dentro", "cruza"),
    ("cruza", "cruza"),
):
    print(f"{par[0]} + {par[1]}:", ", ".join(sorted(t[par])))
certas = sum(len(v) == 1 for v in t.values())
print("combinações com uma só resposta:", certas, "de", len(t))
```

Das 25 combinações possíveis, só 13 dão uma resposta única, e nove dessas envolvem "igual". O NIST deixa um aviso parecido, em palavras, para outro estilo de mapa: não suponha que o modo como A apoia B é o mesmo modo como B apoia C [@nist8477, p. 12].

A regra prática: um mapa intermediário serve para **achar** candidatos. Cada par que você for usar como resposta precisa ser lido direto, texto com texto.

```svg alt="Dois quadros com três círculos cada. Nos dois, B toca A e C. No primeiro, A e C também se sobrepõem; no segundo, ficam separados" legenda="Compare os quadros. O mapa que passa por B não distingue um do outro, e só a leitura direta de A com C resolve."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">A cruza B, e B cruza C</text><rect x="12" y="44" width="184" height="208" rx="10" fill="#17202c" stroke="#2a3139" stroke-width="2"/><circle cx="104" cy="100" r="40" fill="#facc15" fill-opacity=".18" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><circle cx="82" cy="150" r="42" fill="#6aaeff" fill-opacity=".2" stroke="#6aaeff" stroke-width="2.5"/><circle cx="126" cy="150" r="42" fill="#34d399" fill-opacity=".2" stroke="#34d399" stroke-width="2.5"/><text x="104" y="90" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><text x="62" y="162" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">A</text><text x="146" y="162" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">C</text><text x="104" y="218" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Caso 1</text><text x="104" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">A e C se cruzam</text><rect x="204" y="44" width="184" height="208" rx="10" fill="#17202c" stroke="#2a3139" stroke-width="2"/><circle cx="296" cy="120" r="40" fill="#facc15" fill-opacity=".18" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><circle cx="246" cy="146" r="36" fill="#6aaeff" fill-opacity=".2" stroke="#6aaeff" stroke-width="2.5"/><circle cx="346" cy="146" r="36" fill="#34d399" fill-opacity=".2" stroke="#34d399" stroke-width="2.5"/><text x="296" y="112" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><text x="238" y="156" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">A</text><text x="354" y="156" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">C</text><text x="296" y="218" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Caso 2</text><text x="296" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">nada em comum</text><text x="200" y="280" font-size="15" fill="#facc15" text-anchor="middle">As duas setas do mapa são iguais nos dois casos</text></svg>
```

::: limite Exigência não é bem um conjunto
O modelo trata cada texto como uma lista de coisas separáveis. Textos legais têm exceções, princípios e palavras como "tempestiva", que não se partem assim. O próprio NIST trata de conceitos em prosa e diz que eles pedem interpretação humana, na criação do mapa e no uso [@nist8477, p. 3]. O teorema vale para o que você conseguiu partir. O resto continua sendo leitura.
:::

## "Cumpra o mais rígido" funciona até aparecer um teto
Outro atalho comum: quando dois textos discordam, siga o mais severo e pronto. Ele está certo com uma condição, e vale saber qual.

O órgão de contas do Congresso americano comparou o que quatro agências federais exigiam dos estados com que trocavam dados. Achou parâmetros diferentes em 49% a 79% das exigências, conforme a agência [@gao2020, p. 12]. Dois exemplos da tabela dele [@gao2020, p. 14]:

| Agência | Tentativas de senha antes de bloquear | Guarda da trilha de auditoria |
|---|---|---|
| CMS (saúde) | 3 | 10 anos |
| FBI (justiça) | No máximo 5 | 1 ano |
| IRS (impostos) | No máximo 3 | 7 anos |
| SSA (previdência) | De 3 a 5 | 3 anos, de preferência 7 |

Trate cada exigência como uma faixa de valores aceitos. Cumprir todas é achar um valor que esteja em todas as faixas.

::: teorema Quando existe um valor que atende a todos
Cada exigência $i$ aceita os valores de $a_i$ a $b_i$. Existe um valor aceito por todas se e somente se o maior dos pisos não passa do menor dos tetos: $\max_i a_i \le \min_i b_i$. Se todas só têm piso, seguir o maior piso sempre funciona.
:::

::: demonstracao
Se $x$ é aceito por todas, então $x \ge a_i$ para todo $i$, logo $x \ge \max_i a_i$. Do mesmo modo, $x \le \min_i b_i$. Juntando, $\max_i a_i \le \min_i b_i$. No outro sentido, se a desigualdade vale, tome $x = \max_i a_i$. Ele é maior ou igual a todo piso e não passa de nenhum teto. Se não há tetos, cada $b_i$ é infinito, e a condição vale sempre.
:::

```python rodar
INF = float("inf")


def juntar(faixas):
    piso = max(f[0] for f in faixas)
    teto = min(f[1] for f in faixas)
    return (piso, teto) if piso <= teto else None


tentativas = {
    "CMS": (3, 3),
    "FBI": (0, 5),
    "IRS": (0, 3),
    "SSA": (3, 5),
}
trilha = {
    "CMS": (10, INF),
    "FBI": (1, INF),
    "IRS": (7, INF),
    "SSA": (3, INF),
}
print("tentativas:", juntar(tentativas.values()))
print("anos de trilha:", juntar(trilha.values()))
trilha["regra que manda apagar"] = (0, 5)
print("com um teto de 5 anos:", juntar(trilha.values()))
```

As quatro exigências de senha, que o relatório conta como divergentes, têm um valor comum: três tentativas. Com a trilha, dez anos atendem às quatro. "O mais rígido" venceu porque as exigências só tinham piso.

A última linha acrescenta uma regra fictícia, que manda apagar depois de cinco anos. A resposta passa a ser **nenhum**. Esse caso não é exótico. Regra de segurança e de fiscalização costuma dizer "guarde pelo menos". Regra de proteção de dados costuma dizer "não guarde além do necessário". A primeira tem piso; a segunda, teto. Quando elas se encontram no mesmo dado, seguir a mais rígida deixa de ter sentido, porque cada uma é rígida para um lado.

As saídas são de desenho, e não de mapa: separar o dado pessoal do registro, trocar o nome por um código, guardar em lugares com prazos diferentes. As bases legais que permitem guardar estão em [aula:lgpd]. O mapa faz a sua parte quando mostra o conflito **antes** de alguém configurar dez anos em tudo.

## Seis textos pedem quinze mapas ou um tradutor no meio
O grupo Alameda acompanha seis documentos. Ligar cada um a cada outro dá $\frac{6 \cdot 5}{2} = 15$ mapas. Com dez documentos, seriam 45. O número cresce quase com o quadrado, e cada norma que muda obriga a refazer todos os mapas em que ela aparece.

A saída comum é pôr um documento no meio e ligar todos a ele: seis textos, seis mapas. O CSF costuma ocupar esse lugar, porque descreve resultados em linguagem geral. O NIST descreve a ambição maior, a de um sistema único de conceitos ligando muitas fontes [@nist8477, p. 1].

O teorema anterior diz o preço. Passando pelo meio, duas ligações do tipo "cruza" não permitem concluir nada sobre as pontas. O documento central serve para **navegar** e para falar com a diretoria em seis palavras. Não serve para afirmar que o artigo 22-A foi atendido porque a linha correspondente da ISO foi.

Há uma alternativa melhor para esse fim: pôr no meio os **seus controles**, e não um padrão. Cada texto é comparado direto com o que você faz. São os mesmos seis mapas, cada relação é lida uma vez, e nenhuma resposta depende de duas setas. É a matriz que a primeira passada escolheu. Agora ela tem uma razão a mais.

## Quatro casas, quatro mapas
O alcance vem primeiro. Todas as casas são fictícias. O raciocínio é da aula, com os textos lidos em 29 de dezembro de 2026.

| Casa | Entra pela porta da lei ou da regra | Entra por empréstimo ou contrato |
|---|---|---|
| Banco Alameda, banco comercial | LGPD; CMN 4.893 | O que os contratos pedirem |
| Alameda Pagamentos, instituição de pagamento | LGPD; BCB 85 | O que os contratos pedirem |
| Ponte, empresa que liga instituições à rede do Banco Central | LGPD; BCB 498 | Certificação em norma reconhecida, exigida pela própria BCB 498 |
| Instituto Aroeira, autarquia federal com unidade de tecnologia no sistema do governo | LGPD; Decreto 12.572; instruções do GSI; PPSI | CIS Controls, porque o PPSI foi construído sobre ele |

Duas linhas merecem uma pausa. A Ponte não é banco e **não escolhe** se quer certificação. Para ela, a frase "ISO é voluntária" é falsa na prática, mesmo que a norma continue voluntária.

E o Instituto Aroeira deve adotar o framework do PPSI [@portaria9511, art. 14], cujo segmento de segurança se apoia no CIS Controls [@ppsi2026, p. 13 e 21]. O instituto cumpre o CIS sem nunca ter decidido usá-lo. É o caminho completo de uma referência estrangeira até a mesa de um servidor em Brasília.

Uma casa que não está na tabela ensina a ler exceções. A CMN 4.893 exclui também as administradoras de consórcio e as manda para a regulamentação do Banco Central [@cmn4893, art. 1º]. A lista do artigo 1º da BCB 85, na redação que lemos, não as cita [@bcb85, art. 1º]. Quem supõe que "saiu de uma, entrou na outra" erra. A resposta está em outro texto, que não procuramos para esta aula, e a linha do mapa deve dizer exatamente isso: **não localizado, perguntar**.

# linhas
## Os 14 incisos parecem só proteção, e a regra é maior que eles
A primeira passada citou os quatorze controles mínimos do artigo 3º da CMN 4.893. Ponha cada um na função do CSF em que ele cai com mais naturalidade. A lista é da norma [@cmn4893, art. 3º, § 2º], e a classificação é leitura da aula. Vários caberiam em duas funções; escolhemos uma para poder contar.

| Função | Incisos do art. 3º, § 2º | Quantos |
|---|---|---|
| Governar | Nenhum | 0 |
| Identificar | VIII vulnerabilidades; XIV inteligência sobre ameaças | 2 |
| Proteger | I autenticação; II criptografia; IV vazamento; V software malicioso; VI rastreabilidade; VII cópias de segurança; IX acesso; X configuração segura; XI rede; XII certificados digitais; XIII integração por interfaces | 11 |
| Detectar | III intrusão | 1 |
| Responder | Nenhum | 0 |
| Recuperar | Nenhum | 0 |

```svg alt="Barras horizontais por função do CSF: identificar 2, proteger 11, detectar 1; governar, responder e recuperar com zero" legenda="O comprimento é a quantidade de incisos, na classificação desta aula. As três funções vazias estão nos artigos 2º, 6º, 7º a 10, 19 e 20."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="200" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Os 14 controles do art. 3º, § 2º</text><text x="112" y="65" font-size="15" fill="#e6edf3" text-anchor="end">Governar</text><rect x="122" y="46" width="26" height="26" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><text x="160" y="65" font-size="15" fill="#a9b7c6" text-anchor="start">fora desta lista</text><text x="112" y="100" font-size="15" fill="#e6edf3" text-anchor="end">Identificar</text><rect x="122" y="81" width="42" height="26" rx="4" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2"/><text x="180" y="100" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><text x="112" y="135" font-size="15" fill="#e6edf3" text-anchor="end">Proteger</text><rect x="122" y="116" width="231" height="26" rx="4" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><text x="369" y="135" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">11</text><text x="112" y="170" font-size="15" fill="#e6edf3" text-anchor="end">Detectar</text><rect x="122" y="151" width="21" height="26" rx="4" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><text x="159" y="170" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1</text><text x="112" y="205" font-size="15" fill="#e6edf3" text-anchor="end">Responder</text><rect x="122" y="186" width="26" height="26" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><text x="160" y="205" font-size="15" fill="#a9b7c6" text-anchor="start">fora desta lista</text><text x="112" y="240" font-size="15" fill="#e6edf3" text-anchor="end">Recuperar</text><rect x="122" y="221" width="26" height="26" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><text x="160" y="240" font-size="15" fill="#a9b7c6" text-anchor="start">fora desta lista</text><text x="200" y="284" font-size="15" fill="#facc15" text-anchor="middle">As vazias aparecem em outros artigos</text></svg>
```

Quem parar aqui conclui que a resolução esqueceu metade do assunto. Leia os outros artigos.

| Função | Onde está de verdade |
|---|---|
| Governar | Política aprovada pelo conselho (arts. 2º e 9º), diretor responsável (art. 7º), relatório anual até 31 de março (art. 8º), revisão anual (art. 10), contratação de nuvem (arts. 11 a 17) |
| Detectar | Trilhas de auditoria e eventos atípicos (art. 3º, §§ 7º e 11) |
| Responder | Plano de ação e de resposta (art. 6º); comunicação ao Banco Central (art. 20, III) |
| Recuperar | Testes de continuidade (art. 3º, V, "a"); prazo de retomada (art. 20, II) |

Dois ensinamentos. Uma função vazia no mapa pode ser um buraco na **norma**, no **controle** ou na **leitura**, e só voltando ao texto se descobre qual. E uma lista numerada atrai os olhos. O inciso XIV, sobre inteligência, tem número; o prazo de retomada está solto em um artigo que quase ninguém cita.

## O artigo 1º também muda, e muda quem está dentro
A primeira passada ensinou a começar pelo alcance e a anotar a data. A BCB 85 mostra por que as duas coisas andam juntas. O texto compilado guarda as três versões do mesmo artigo [@bcb85, art. 1º].

| Redação | Quem passa a estar dentro |
|---|---|
| Abril de 2021 | Instituições de pagamento |
| Janeiro de 2024, com efeito em 1º de março | As mesmas, mais corretoras e distribuidoras de títulos e corretoras de câmbio |
| Março de 2026 | As mesmas, mais prestadoras de serviços de ativos virtuais |

Uma corretora de câmbio cumpria a 4.893 em fevereiro de 2024. Em março, passou a cumprir a 85, sem ter mudado nada no que faz. Uma empresa de ativos virtuais autorizada entrou no mapa em 2026, quando a categoria foi acrescentada ao artigo.

As mudanças vieram aos pares: o que saiu de uma norma, em regra, entrou na outra. "Em regra" é a parte perigosa, como o caso do consórcio mostrou. E o fio é mais comprido do que parece. A 4.893 revogou uma resolução de 2018 sobre o mesmo tema [@cmn4893, art. 27], e a 85 revogou artigos de uma circular do mesmo ano [@bcb85, art. 26]. Se o seu controle ainda cita "a 4.658", ele foi escrito para uma norma que não existe desde 2021, mesmo que o conteúdo continue bom.

Ao ler um texto compilado, desça até a **última** redação de cada artigo. As anteriores aparecem antes, inteiras, e um leitor com pressa para na primeira.

## O dever aberto da LGPD, lido devagar
Quatro artigos seguidos formam o núcleo de segurança da lei. Cada um acrescenta uma coisa que o mapa costuma perder.

**Artigo 46.** Os agentes de tratamento devem adotar medidas "técnicas **e administrativas**". Treinar pessoas e definir quem aprova acessos está dentro. O parágrafo 2º diz que elas valem desde a **concepção** do produto até a execução. Uma linha de mapa que só olha o sistema em produção cobre metade do tempo.

**Artigo 47.** O dever alcança qualquer pessoa que intervenha no tratamento e continua **depois do término**. O sistema que você desligou em 2024, com a cópia guardada em um disco, ainda está no mapa.

**Artigo 48.** Trata do incidente, e o § 3º traz um incentivo: ao julgar a gravidade, conta se havia medidas que tornassem os dados **ininteligíveis** para quem os acessou. A lei não manda cifrar. Ela diz que cifrar pesa a seu favor no pior dia. São frases diferentes, e o mapa deve guardar a segunda.

**Artigo 49.** Os **sistemas** devem ser estruturados para atender aos requisitos de segurança, às boas práticas e aos princípios da lei. É o artigo da arquiteta: ele fala do desenho, e não só do comportamento [@lgpd2018, art. 46 a 49].

Na hora da sanção, a lei manda considerar a adoção demonstrada de mecanismos internos capazes de minimizar o dano e a existência de política de boas práticas e governança [@lgpd2018, art. 52, § 1º]. É aqui que a ISO e o CSF voltam pela porta dos fundos. Eles não provam cumprimento. Podem ajudar a **demonstrar** cuidado, se houver registro do que foi feito.

## O mapa inteiro de um controle, com o tipo de relação
O preenchimento é fictício. O controle do Banco Alameda é: "ensaio de restauração a cada seis meses, com os sistemas de pagamento e de contas, em máquinas vazias". Cada linha usa uma das cinco relações, vista do lado da exigência: o que ela pede está **dentro** do que o controle faz?

| Exigência | O que pede | Relação com o controle | O que falta | Redação lida em |
|---|---|---|---|---|
| CSF 2.0, PR.DS-11 [@csf2, p. 20] | Cópias criadas, protegidas, mantidas e **testadas** | Cruza | Criar e proteger as cópias; o controle só testa | 29 dez 2026 |
| CSF 2.0, RC.RP-03 [@csf2, p. 23] | Integridade das cópias verificada **antes** de usá-las para voltar | Cruza | Verificar em uma volta de verdade, e não só no ensaio | 29 dez 2026 |
| CMN 4.893, art. 3º, § 2º, VII | **Gestão** de cópias de segurança | Cruza | Política, prazo de guarda, responsável | 29 dez 2026 |
| CMN 4.893, art. 3º, V, "a" | Cenários de incidentes nos testes de continuidade | Cruza | O ensaio supõe pane, e não ataque | 29 dez 2026 |
| LGPD, art. 46 | Medidas aptas contra perda e destruição | Ajuda | Não há como dizer "atende" sem olhar o caso | 29 dez 2026 |
| ISO/IEC 27001 | Texto não lido | Não avaliada | Comprar a norma | Não se aplica |

Nenhuma linha diz "atende". É o mapa mais útil que o banco já teve. A coluna do que falta virou lista de tarefas, e a última linha admite uma ignorância em vez de pintá-la de verde.

A palavra "ajuda", na linha da LGPD, não é uma das cinco relações. Ela vem de outro estilo do NIST, o de apoio, em que um conceito contribui para alcançar outro, inteiro ou em parte [@nist8477, p. 11]. Um dever aberto não tem partes para comparar. Forçá-lo em um conjunto seria inventar precisão.

## Três datas em cada linha, e não uma
A primeira passada pediu a data da redação. Um mapa que serve para defender uma decisão antiga precisa de três.

| Data | Pergunta que responde | Exemplo |
|---|---|---|
| Quando a regra passou a valer | Eu já devia cumprir naquele dia? | A proposta das mudanças de 2025 na 4.893 previa adaptação até 1º de março de 2026 [@votocmn88, p. 5] |
| Quando eu a li | O que eu sabia? | 29 de dezembro de 2026 |
| Quando o controle começou | Desde quando eu cumpro? | Ensaio semestral desde junho |

Com as três, a pergunta "vocês estavam em dia em 10 de fevereiro?" tem resposta. Com uma, vira discussão de memória. Quem já viu [aula:adrvivo] reconhece a ideia: a decisão guarda o contexto do dia em que foi tomada.

Lemos o prazo de adaptação no voto que acompanhou a mudança, e não na resolução alteradora. O voto explica a intenção; a norma manda. Antes de usar uma data dessas, confira o artigo final da própria resolução.

## Por que a regra mudou, contado por quem a mudou
O voto que propôs a mudança de 2025 está publicado e diz o motivo sem rodeio. Em setembro, uma resolução tinha apertado as exigências sobre os provedores que ligam instituições à rede do sistema financeiro. Sobrou uma **assimetria**: quem se ligava por um provedor ficou sujeito a mais exigência do que quem se ligava por conta própria à mesma rede [@votocmn88, p. 3]. A mudança levou os requisitos para todos.

O mesmo documento registra que não foi feita análise de impacto regulatório, com base na dispensa que a lei prevê para atos que preservam a higidez do mercado [@votocmn88, p. 5]. Isso é informação para o mapa. Quem procurar uma estimativa oficial de custo não vai achar, e quem precisa justificar orçamento terá de fazer a própria conta.

Ler o voto antes da norma é um hábito barato. Ele diz que problema o regulador queria resolver, e essa é a melhor pista para interpretar um inciso ambíguo.

## A porta decide o tamanho do problema quando algo falha
Duas linhas do mapa podem estar vermelhas e ter consequências muito diferentes. O que cada porta traz, nos textos lidos:

| Porta | O que pode acontecer |
|---|---|
| LGPD | Da advertência à multa de até 2% do faturamento no Brasil, limitada a 50 milhões de reais por infração; publicação da infração; bloqueio de dados; suspensão da atividade de tratamento [@lgpd2018, art. 52] |
| CMN 4.893 e BCB 85 | O Banco Central pode vetar ou restringir a contratação de nuvem e dar prazo para adequar [@cmn4893, art. 26; @bcb85, art. 25]. Há outros poderes de supervisão, em leis que não lemos aqui |
| Contrato | O que as partes escreveram: multa, rescisão, indenização. Ver [aula:clausulas] |
| Referência usada por escolha | Nada, por si. O efeito vem de ter **dito** a alguém que a seguia |

A última linha surpreende. Uma referência voluntária cria risco quando aparece em proposta, em site ou em resposta a cliente. A frase "seguimos o NIST CSF" é uma afirmação sobre a empresa e pode ser cobrada como qualquer outra. Os casos estão em [aula:respostaseguranca].

A coluna de consequência não serve para escolher o que descumprir. Serve para ordenar o trabalho, e para impedir que uma linha barulhenta de contrato passe na frente de uma silenciosa de lei. Como dar probabilidade e tamanho a cada uma é assunto de [aula:risco].

## Como usar um certificado dentro do mapa
A primeira passada disse que o certificado entra como prova de alguns controles. O modo de fazer isso cabe em quatro perguntas, feitas na ordem.

1. **De quem é?** Seu, de uma empresa do grupo ou de um fornecedor. Muda a coluna do dono.
2. **De qual escopo?** Copie a frase do escopo, palavra por palavra, para a célula. "Desenvolvimento e operação do sistema de contas, em São Paulo" não cobre a central de atendimento.
3. **Que controles foram aplicados?** A organização deve ter um documento que os lista. Peça ao time interno que indique **qual deles** sustenta cada linha.
4. **O que ele mostrou?** O certificado diz que um sistema de gestão foi avaliado. O relatório da avaliação, quando existe, diz o que foi olhado. A linha "teste de intrusão anual" precisa do relatório do teste, e não do certificado.

Escreva o resultado como relação: "o certificado **cruza** com o artigo 3º; cobre a política e a revisão de acessos do sistema de contas; não cobre Pix, teste de intrusão nem o atendimento". Uma frase dessas vale mais que a moldura na parede. A leitura do certificado pelo lado de quem compra está em [aula:duedil].

## Dois relógios para o mesmo incidente
Um ataque copia dados de clientes do Banco Alameda. Que relógios começam a correr? Dois, e eles não se parecem.

| | ANPD | Banco Central |
|---|---|---|
| Quem comunica | O **controlador** | A instituição |
| O que dispara | Incidente que possa trazer risco ou dano relevante às pessoas | Incidente relevante que configure **situação de crise** |
| Quem define o gatilho | O regulamento: afetar direitos de modo significativo **e** envolver ao menos um critério, como dado sensível, financeiro ou de crianças [@anpd15, art. 5º] | A própria instituição, que deve estabelecer e documentar os critérios [@cmn4893, art. 20, parágrafo único] |
| Prazo | Três dias úteis a partir de saber que dados pessoais foram afetados [@anpd15, art. 6º] | "Tempestiva" [@cmn4893, art. 20, III] |
| A quem mais | Às pessoas afetadas, também em três dias úteis [@anpd15, art. 9º] | |
| O que guardar | Registro de **todo** incidente, mesmo o não comunicado, por cinco anos no mínimo [@anpd15, art. 10] | Os critérios de crise e outros documentos, por cinco anos [@cmn4893, art. 23] |

Um exemplo com datas. O banco confirma na terça, 12 de janeiro de 2027, que dados pessoais foram afetados. O terceiro dia útil é sexta, 15. Se a organização fosse um agente de pequeno porte, a contagem dobraria, e o prazo iria a quarta, 20 [@anpd15, art. 6º e 9º]. As informações que faltarem podem ser completadas depois, com justificativa, em até vinte dias úteis.

A diferença mais importante está na terceira linha. No primeiro relógio, o gatilho está escrito por outra pessoa. No segundo, **você** o escreve, antes. Um banco que nunca definiu o que é crise descobre isso com o incidente aberto, e qualquer definição feita naquele dia vai parecer feita sob medida.

Um aviso sobre a fonte. O Banco Central tem outros regulamentos com regras de comunicação, como os do Pix. Não os lemos aqui. A tabela compara dois textos, e não tudo o que um banco deve comunicar.

## Dois perfis do CSF transformam o mapa em plano
O CSF traz uma ferramenta que combina com a matriz: o **perfil**. O perfil atual descreve que resultados a organização alcança hoje e em que medida. O perfil alvo diz quais ela escolheu alcançar. A diferença entre os dois é o plano de ação [@csf2, p. 6-7]. O documento sugere ainda usar o perfil alvo para dizer a fornecedores o que se espera deles.

Veja três linhas do Banco Alameda, com preenchimento fictício.

| Resultado | Hoje | Alvo para dezembro | O que puxa o alvo |
|---|---|---|---|
| ID.AM-02, inventário de programas e serviços | Só o que está no centro de dados próprio | Inclui nuvem e serviços contratados | Decisão interna |
| PR.AA-03, autenticação | Segundo fator de fora da rede | Segundo fator também na administração do Pix e do STR | CMN 4.893, art. 3º-A |
| RC.RP-05, volta verificada | Sem verificação | Ensaio semestral com conferência | Decisão interna |

A última coluna é acréscimo da aula, e muda a conversa sobre dinheiro. Quando falta verba, a linha puxada pela norma não está na mesa de corte do mesmo jeito que as outras duas. E as outras duas não são luxo: sem o inventário, ninguém garante que o segundo fator chegou a todos os lugares.

O perfil é bom para conversar e ruim para provar. "Alcançado em parte" é uma opinião até que a célula aponte para a relação e para a prova.

## Um mapa pequeno e verdadeiro em cinco dias
Mapas completos demoram meses e envelhecem no caminho. Este roteiro produz um que já serve para decidir. Pressupõe três pessoas em tempo parcial: segurança, jurídico e quem conhece os sistemas.

| Dia | O que se faz | O que fica pronto |
|---|---|---|
| 1 | Listar as casas e o tipo de autorização de cada uma; ler **só** o artigo de alcance de cada texto | A tabela de portas: quem é alcançado, por quê, em que data foi lido |
| 2 | Escolher os dez controles que mais importam, começando pelos que protegem dinheiro e dados de pessoas | Uma linha por controle, com dono |
| 3 | Para cada controle, ler as exigências direto na norma e quebrá-las em partes | A coluna da relação e a do que falta |
| 4 | Ligar a prova que existe, com data; deixar vazio o que não tem | O mapa com buracos visíveis |
| 5 | Mostrar à direção três coisas: o pior buraco, a linha mais incerta e o que não foi lido | Uma decisão, com nome e prazo |

O dia 1 é o que as equipes pulam, e é o que evita o erro de Carla na primeira passada. O dia 3 é o que cansa. Dez controles e seis textos dão 60 células, e a maioria fica vazia por não haver relação. Isso também é resultado: escreva "nada em comum" em vez de deixar em branco, para que ninguém releia o mesmo par daqui a três meses.

Depois, o mapa vive de dois hábitos. Alguém recebe os avisos de mudança dos reguladores e marca as linhas atingidas. E, a cada trimestre, uma pessoa sorteia cinco linhas e refaz a leitura do zero, sem ver a anterior. As divergências mostram onde o texto é ambíguo ou onde a primeira leitura foi apressada.

## Pergunte ao jurídico de um jeito que tenha resposta
Metade das linhas incertas depende de alguém que não é da tecnologia. A pergunta mal feita volta como "depende", e com razão.

::: exemplo A mesma dúvida, duas perguntas
**Antes:** "Precisamos cumprir a LGPD nos logs?"

**Depois:** "Os registros de acesso do sistema de contas guardam nome, horário e endereço de rede de funcionários e clientes. A segurança quer guardar por cinco anos para investigar fraude. O contrato com a processadora pede três. Há limite máximo para guardar **com nome**? Se houver, guardar com código no lugar do nome, e a tabela de ligação por dois anos, resolve? Preciso da resposta até o dia 20, porque a configuração muda no dia 25. O que li: artigos 6º, 15 e 16 da lei. O que não li: normas do setor."
:::

A segunda pergunta entrega o fato, as duas pressões, uma proposta e a data. Diz também o que foi lido, o que impede que a pessoa gaste uma hora repetindo a lei. E ela pode ser respondida com sim, não ou "sim, se".

Guarde a resposta no mapa, com nome e data, ao lado da linha. Ela é a prova do raciocínio que um dever aberto exige. Seis meses depois, ninguém vai se lembrar da conversa do corredor.

## "A LGPD não deixa", e a conversa acabou
Às vezes a norma entra na sala para impedir a pergunta. A cena é composta e fictícia, com números inventados. A lei foi lida em 30 de dezembro de 2026, e nada aqui é orientação jurídica.

Uma administradora cuida de 64 prédios. Na terça, 9 de março de 2027, alguém leva a bicicleta de Dirce da garagem. Na quinta, ela pede duas horas de imagem da câmera. Evandro, responsável por conformidade, responde em uma linha: "Infelizmente, a LGPD não permite".

Dirce insiste, e o caso vai para a fila do jurídico, com prazo de dez dias úteis. A resposta chegará em 25 de março. O gravador apaga tudo depois de 15 dias. **As imagens somem no dia 24.** Ninguém decidiu negar. O calendário negou, com um dia de folga.

### O que a frase juntou
Leia a frase com as perguntas deste mapa: qual artigo, que relação, para quem?

| O que Evandro disse | O que a lei diz |
|---|---|
| "Não permite" | Lista condições em que o tratamento pode ser feito. Entre elas, o exercício regular de direitos em processo e o interesse legítimo do controlador **ou de terceiro**, salvo quando prevalecem os direitos da pessoa filmada [@lgpd2018, art. 7º, VI e IX] |
| "As imagens" | Só o necessário para a finalidade: a garagem, naquelas duas horas, e não o elevador da semana inteira [@lgpd2018, art. 6º, III] |
| (não disse) | Se Dirce aparece, ela pode pedir acesso ao que é **dela**; a declaração completa tem prazo de até 15 dias [@lgpd2018, art. 18, II e 19, II] |
| (não disse) | Outras pessoas também aparecem, e a lei as protege |

A última linha dá razão a uma parte do medo de Evandro. Entregar o arquivo inteiro a quem pede pode ser errado. O que a lei não tem é a palavra que ele usou. Entre "entregar tudo" e "não" cabem quatro gestos: **guardar já** o trecho, para que a decisão continue possível; mostrar com os outros rostos cobertos; entregar à polícia ou por ordem da Justiça; ou recusar com o motivo e o artigo. O primeiro não divulga nada a ninguém. Qual dos outros cabe é pergunta para o jurídico.

### Evandro aprendeu a dizer não
Há dois anos, um porteiro mandou o vídeo de uma moradora para um grupo de mensagens. Foi Evandro quem escreveu o pedido de desculpas, atendeu a família e ouviu do dono da empresa: "isso nunca mais". Ele não ouviu mais nada. De lá para cá, cada "sim" tem o nome dele, e cada "não" tem o nome da lei.

Os números contam o resto. Dos 31 pedidos de imagem do último ano, 27 receberam a mesma frase. É 87%. Em nenhum deles alguém guardou o trecho. Nenhuma queixa de privacidade foi registrada, e a direção elogiou.

Dirce ouve outra coisa: que o prédio protege quem levou a bicicleta. Márcia, a síndica, foi quem prometeu "vamos ver as câmeras", e agora evita o elevador.

### Profissionais também aumentam a lei
Isso tem precedente estudado. Nos Estados Unidos, uma mudança nos tribunais permitiu que alguns empregados demitidos processassem o empregador. Lauren Edelman e colegas compararam o risco real, pelas decisões publicadas em seis estados, com o que as revistas de recursos humanos e de direito escreviam sobre ele. A ameaça descrita pelos profissionais era **muito maior** que a dos casos [@edelman1992]. A conclusão do estudo: quem interpreta a lei para a empresa molda o que a empresa acredita que a lei manda.

Lemos o resumo. É outro país, outro ramo e outra década, e ninguém ali mediu a proteção de dados. O estudo tampouco diz que o exagero é de má-fé. Um risco grande dá trabalho e importância a quem cuida dele, e errar para o lado do cuidado raramente é cobrado. O contrário também existe, e este curso o mostrou: gente que diz "a lei permite" sem ter aberto o artigo.

### Reabrir sem ganhar a discussão
Dirce volta com Márcia e uma pergunta melhor: "não estou pedindo que você me entregue. Estou pedindo que guarde. A lei proíbe guardar por mais duas semanas?". Evandro abre o texto na frente das duas. Demora. "Proibir, não. Preciso de um motivo escrito, e tenho um." O trecho é separado na segunda, dia 15.

A saída cobra dos três. Dirce não vê o vídeo naquele dia, nem saberá se ele mostra alguma coisa. O jurídico conclui que a entrega será feita à polícia. Evandro assume uma tarefa que não tinha: 31 trechos por ano para guardar, com acesso restrito, prazo e descarte. E perde o abrigo da frase.

::: exercicio Troque a frase por uma resposta
Escreva a resposta que Evandro poderia ter mandado a Dirce na quinta-feira, em até seis frases. Ele ainda não falou com o jurídico.
:::
::: solucao
Uma versão: "Sinto muito pela bicicleta. Já separei as imagens da garagem das 20h às 22h de terça, para que não sejam apagadas enquanto decidimos. Elas mostram outras pessoas, e por isso não posso enviá-las hoje. A lei prevê hipóteses de uso para defender direitos, e o jurídico vai dizer qual cabe aqui até o dia 25. Se você registrar a ocorrência, a polícia pode pedir o trecho direto a nós. Se a resposta for não, você a receberá por escrito, com o motivo e o artigo."

**Correção, de 0 a 5.** Preserva antes de decidir (2). Diz o que impede hoje, sem atribuir à lei uma proibição que ela não traz (1). Lembra as outras pessoas filmadas (1). Dá data, caminho e forma da resposta (1). Perde um ponto quem promete entregar.
:::

**Um degrau acima.** Quem é principal acrescenta ao mapa uma coluna que quase nenhum tem: **o que esta regra não proíbe**. Uma diretora revê o próprio elogio. "Nenhuma queixa de privacidade" foi obtido com 27 pessoas mandadas embora, e ela só media um dos lados. Enquanto o "sim" tiver dono e o "não" for de graça, toda norma da casa vai parecer mais severa do que é.

## O setor público acumula camadas, e algumas apontam para o vazio
Órgãos federais seguem a política nacional, as instruções do Gabinete de Segurança Institucional e, quando têm unidade no sistema de tecnologia do governo, o PPSI. O guia do PPSI faz algo raro e valioso: em cada medida, mostra as **normas de referência** que a sustentam.

Procure as medidas sobre segundo fator, no acesso remoto e no administrativo. O guia responde: normas de referência **não identificadas** [@ppsi2026, p. 37]. O mesmo vale para manter uma cópia fora do alcance da rede [@ppsi2026, p. 48]. São duas das proteções mais recomendadas do mundo, e quem fez o guia não achou norma federal que as pedisse pelo nome.

Isso não as torna opcionais para esses órgãos, porque a portaria manda adotar o framework. Torna a cadeia mais curta: se alguém perguntar "que norma exige?", a resposta é a portaria e o guia, e não uma instrução antiga. Admitir "não identificada" em um documento oficial é um exemplo a copiar no seu mapa.

O outro lado da moeda está na próxima parte: a referência que existia e ficou para trás.

# quebre
## A instrução ainda aponta para um decreto que já não existe
A Instrução Normativa 1 do Gabinete de Segurança Institucional, de 2020, diz a cada órgão federal como organizar a segurança da informação. O artigo 4º manda observar o Decreto 9.637, de 2018, "que institui a Política Nacional". O artigo 5º volta a ele [@in1gsi]. Era a política em vigor.

Em 4 de agosto de 2025, o Decreto 12.572 instituiu uma nova política e **revogou** o 9.637 [@decreto12572, art. 12]. Na cópia consolidada que o próprio Gabinete publica, lida em 29 de dezembro de 2026, a instrução continua citando o decreto antigo.

O que isso significa para quem cumpre? A pergunta é jurídica, e não vamos respondê-la. Há jeitos conhecidos de tratar uma remissão a texto substituído, e a política nova pede de cada órgão muita coisa parecida: comitê, gestor, política própria, avaliação de conformidade [@decreto12572, art. 10]. Pode haver também uma versão mais nova da instrução que não encontramos.

Para o mapa, o caso ensina uma verificação que quase ninguém faz. Cada linha aponta para um texto, e esse texto aponta para outros. A validade do primeiro não garante a dos demais. Uma vez por ano, siga as setas até o fim e anote as que terminam em texto revogado.

## O resumo automático trocou "não houve consulta" por "houve"
Este erro aconteceu durante a preparação da aula. Perguntamos a um buscador com resumo automático sobre os padrões mínimos de segurança da ANPD. Ele respondeu que uma consulta pública tinha sido realizada de outubro a dezembro de 2025.

A página oficial da agenda regulatória, aberta logo depois, diz outra coisa sobre esse item: em andamento, consulta **não realizada até o momento**, em elaboração interna [@anpdagenda2026]. A explicação provável é que o resumo misturou duas linhas da mesma tabela. O texto do erro era fluente, tinha datas e citava a página certa.

Repare no que teria acontecido. O mapa ganharia a linha "padrão mínimo: em fase final, minuta disponível". Alguém pediria a minuta. Um projeto seria planejado em volta dela. A regra que tiramos daí cabe em uma frase: **o resumo diz onde ler, e a linha do mapa só se escreve com a página oficial aberta**. Vale para buscador, para colega e para esta aula.

## O programa que liga normas acerta na posição, e não na relação
Ferramentas de linguagem ajudam a montar mapas? John Bianchi e colegas treinaram modelos para ligar controles de segurança em nuvem a medidas técnicas e a controles de outro padrão. Usaram 3.499 pares de cinco padrões europeus. O melhor resultado entre padrões chegou a 0,870 em uma medida de ordenação que vai até 1 [@bianchi2026, p. 1].

É um bom número, e vale entender o que ele mede: se os candidatos certos aparecem **no alto da lista**. Ele não diz se o par é igual, contido ou cruzado. E o gabarito também tem dono: em um dos testes, 179 pares foram ligados por especialistas [@bianchi2026, p. 6]. A máquina aprende o julgamento de quem fez o mapa.

O uso honesto é o do teorema. O programa poupa a leitura de 2.000 pares inúteis e entrega 20 candidatos. A pessoa lê os 20 e escreve a relação. Tratar a lista como mapa pronto é aceitar "cruza" como se fosse "igual", com velocidade.

## Dois leitores cuidadosos fazem mapas diferentes
Quanto do mapa é do texto e quanto é de quem o leu? Existe um modo de medir. Duas pessoas classificam os mesmos pares sem conversar, e compara-se o acordo com o que o acaso produziria.

O exemplo tem 40 pares inventados, e três respostas possíveis: "dentro", "cruza" e "nada". As linhas são de Bento, e as colunas, de Regina.

```python rodar
pares = [
    [14, 5, 1],
    [3, 9, 2],
    [0, 2, 4],
]
total = sum(map(sum, pares))
iguais = sum(pares[i][i] for i in range(3)) / total
leitor1 = [sum(linha) for linha in pares]
leitor2 = [sum(coluna) for coluna in zip(*pares)]
sorte = sum(a * b for a, b in zip(leitor1, leitor2)) / total**2
print(f"concordam em {iguais:.0%} dos pares")
print(f"por sorte, seria {sorte:.0%}")
print(f"acordo além da sorte: {(iguais - sorte) / (1 - sorte):.2f}")
```

Concordar em 68% dos pares parece razoável. Descontada a sorte, o acordo fica em 0,48, em uma escala em que 1 é acordo perfeito e 0 é o do acaso. Quase um terço do mapa muda conforme a pessoa que o escreve.

Leitores treinados chegam mais alto. Na pesquisa de Rock Stevens e colegas, que leu três padrões de segurança linha por linha, a concordância entre os pesquisadores ficou perto de 0,8, em outra medida do mesmo tipo, depois de um processo combinado de antemão [@stevens2020, p. 3]. A tarefa era achar problemas, e não ligar normas. Ainda assim, o caminho é o mesmo: definir as respostas possíveis, treinar com alguns casos, comparar, conversar sobre as diferenças e só então dividir o trabalho.

O número baixo não é vergonha. As divergências são a lista das exigências que precisam de uma decisão explícita, com o motivo escrito. O que não se deve fazer é escondê-las atrás de um mapa assinado por uma pessoa só.

## O inventário existe, e a nuvem não está nele
A primeira passada terminou com uma pergunta: quem tem a lista dos nossos sistemas? O Tribunal de Contas da União fez essa pergunta a 377 organizações federais. Que tinham inventário, em alguma medida, 332 disseram que sim. Aí veio a pergunta seguinte, sobre o que havia dentro [@tcu1768, p. 7-8].

| O inventário inclui | Das 332 |
|---|---|
| Servidores e equipamentos de rede | 307 |
| Computadores e celulares das pessoas | 225 |
| O que está em nuvem ou ligado de longe | **141** |
| Revisão a cada seis meses, no mínimo | 148 |

Em um mapa de normas, as 332 marcariam "Identificar: atendido". Mais da metade delas não enxerga a nuvem. As respostas são declaração dos gestores, sem anexo conferido naquela rodada [@tcu1768, p. 6], então o quadro real pode ser pior.

O defeito tem o mesmo formato do segundo fator que só cobre o acesso de fora. "Atendido" responde se existe. A relação entre conjuntos responde **quanto**.

## Mais regra protege mais? A resposta depende do que se mede
Vale perguntar se todo esse edifício faz diferença para alguém. A evidência é magra, e há um estudo bom sobre uma peça dele: a obrigação de **avisar as pessoas** quando seus dados vazam.

Sasha Romanosky, Rahul Telang e Alessandro Acquisti aproveitaram que os estados americanos adotaram essas leis em anos diferentes. Com dados de 2002 a 2009, estimaram que as leis reduziram o roubo de identidade causado por vazamentos em 6,1%, em média [@romanosky2011]. Lemos o resumo. O efeito existe e é pequeno. Para uma regra que não manda proteger nada, só avisar, talvez seja mais do que se esperava. Transportar o número para o Brasil de hoje seria erro: outra lei, outra década, outro tipo de fraude.

Do outro lado da balança está o custo de regras demais. O órgão de contas do Congresso americano contou, em junho de 2026, 117 regulamentos federais com exigência de cibersegurança para empresas privadas, de 37 agências. Desses, 48 mandam comunicar incidentes. Só no setor financeiro, uma empresa pode estar sujeita a até 15 [@gao2026, p. 4-5]. Participantes ouvidos disseram que o tempo de cumprir exigências repetidas sai do tempo de responder ao incidente [@gao2026, p. 4]. É opinião de quem é regulado, com interesse na resposta. O relatório chama a duplicação de **potencial**, porque não examinou caso a caso.

As duas evidências convivem. Uma regra específica, que muda o que as pessoas afetadas conseguem fazer, pode ajudar. Quarenta e oito versões dela, com relógios diferentes, gastam o fôlego de quem deveria estar apagando o incêndio.

## Quem é punido não é uma amostra de quem erra
A ANPD publica os processos sancionadores concluídos ou em recurso. Contamos a lista de 2023 e 2024, lida em 29 de dezembro de 2026: nove processos. **Oito são de órgãos públicos** e um é de uma empresa privada [@anpdsancoes2026]. A lista de 2026 traz mais dois, ainda em andamento: uma plataforma digital e uma prefeitura.

Isso prova que órgãos públicos protegem pior? Não. A lista mostra casos que chegaram ao fim, e não quantos existem. Órgãos públicos podem ser mais denunciados, comunicar mais ou se defender de outro modo. O número é pequeno demais para qualquer taxa.

Ela prova outra coisa, útil para quem trabalha no governo e ouviu que "a LGPD não pega aqui". As multas de fato não se aplicam a órgãos públicos; advertência, publicação da infração, bloqueio e suspensão, sim [@lgpd2018, art. 52, § 3º]. O mapa de um órgão público não pode tratar a lei como conselho.

## Quem fica de fora quando o mapa só serve aos grandes
Antonio João Gonçalves de Azambuja, em mestrado na Universidade Católica de Brasília, propôs um modelo de maturidade para órgãos federais a partir de três modelos estrangeiros, entre eles o do NIST. Convidou 32 organizações e 18 participaram [@azambuja2017, p. 53]. Nos nove domínios avaliados, o nível mais frequente foi **zero** [@azambuja2017, p. 101]. O pior quadro estava na governança, e ele aponta o pequeno envolvimento da alta direção [@azambuja2017, p. 98]. O estudo é de 2017, com amostra pequena e autodeclarada, e muita coisa mudou desde então.

O que não muda é a pergunta que ele deixa. Um modelo feito para quem tem equipe de segurança, aplicado a quem não tem, produz uma fileira de zeros. A fileira é verdadeira e inútil: não diz por onde começar.

As regras lidas aqui têm portas de proporção, e o mapa deve usá-las. A CMN pede compatibilidade com porte e risco. A ANPD dobra o prazo para agentes de pequeno porte. O guia do PPSI marca cada medida com um grupo de implementação, para começar pelo básico. Uma cooperativa de crédito pequena que copia o mapa de um banco grande herda 200 linhas e nenhuma ordem.

E há um custo humano que não aparece em coluna nenhuma. Mapa de norma costuma cair no colo de uma pessoa, a mesma que cuida dos incidentes. Quando a diretoria pede "tudo verde até sexta", ela aprende a pintar. Se você dirige, peça o contrário: "me mostre as três linhas que mais preocupam".

# agora
## Exercícios, do alcance ao caso de banca

::: exercicio 1. Por qual porta?
Diga por qual das quatro portas cada texto alcança a organização, ou se não alcança. Todas são fictícias. (a) Uma padaria guarda telefones de clientes em um aplicativo; LGPD. (b) A mesma padaria; CMN 4.893. (c) Uma empresa de software assinou um contrato que exige "alinhamento ao NIST CSF"; CSF. (d) Um provedor que liga instituições à rede do Banco Central; ISO/IEC 27001. (e) Uma autarquia federal com unidade no sistema de tecnologia do governo; CIS Controls.
:::

::: solucao
(a) Lei. Ela trata dados pessoais. O tamanho muda prazos e simplificações, e não o alcance.

(b) Não alcança. O artigo 1º fala de instituições autorizadas pelo Banco Central.

(c) Contrato. E o contrato tem um problema: "alinhamento" a um documento que não prescreve nada quase não pode ser verificado. Peça que a cláusula diga quais resultados, com que prova e em que data.

(d) Empréstimo. A regra pede certificação em norma reconhecida internacionalmente. Ela não escreve "27001". Confirmar que essa norma serve é uma linha do mapa com dono.

(e) Empréstimo, em dois passos: a portaria manda adotar o framework, e o framework se apoia no CIS.
:::

::: exercicio 2. Classifique a relação
Exigência $E$: "revisar todas as permissões de acesso, em especial as de terceiros, periodicamente". Controles: (a) a revisão trimestral de todas as contas, com terceiros em primeiro lugar; (b) a revisão anual das contas de funcionários; (c) a troca de senha a cada 90 dias. Escreva a relação de cada controle com $E$ e o que falta. Considere "periodicamente" satisfeito por um intervalo fixo e escrito.
:::

::: solucao
(a) $E$ está **dentro** do controle, ou é igual a ele. Falta guardar a prova e o critério de "periodicamente", que é seu e precisa ser defensável.

(b) O controle está **dentro** de $E$: tudo o que ele faz é pedido, e falta parte. Faltam os terceiros, que o texto destaca. É o pior pedaço para faltar.

(c) **Nada em comum.** Trocar a senha não revê permissão nenhuma. Os dois falam de acesso, e a semelhança da palavra é o que faz esse par aparecer em mapas automáticos.
:::

::: exercicio 3. Prove ou dê um contraexemplo
Sejam $A$, $B$ e $C$ não vazios. (a) Se $A$ contém $B$ e $B$ contém $C$, então $A$ contém $C$. (b) Se $A$ contém $B$ e $B$ cruza $C$, então $A$ cruza $C$. (c) O controle cobre a exigência 1 inteira, e a exigência 2 está dentro da exigência 1. Então ele cobre a 2 inteira.
:::

::: solucao
(a) Verdadeira. É a parte 1 do teorema lida de trás para a frente: $C$ está dentro de $B$, $B$ está dentro de $A$, logo $C$ está dentro de $A$.

(b) Falsa. Tome $B = \{1,2\}$, $C = \{2,3\}$ e $A = \{1,2,3\}$. $B$ cruza $C$, e $A$ **contém** $C$. O que sobra de verdade é mais fraco: $A$ e $C$ têm algo em comum, porque $B$ e $C$ têm e $A$ contém $B$.

(c) Verdadeira. Se tudo o que a 1 pede está no controle, e tudo o que a 2 pede está na 1, tudo o que a 2 pede está no controle. É o único atalho seguro de um mapa intermediário, e exige que as duas relações sejam de inclusão, na direção certa.
:::

::: exercicio 4. Faixas que não se encontram
Uma empresa fictícia tem quatro exigências sobre a guarda de registros de acesso com nome de pessoa: contrato A, no mínimo 1 ano; contrato B, no mínimo 3 anos; política interna, no máximo 5 anos; parecer do encarregado de dados, no máximo 2 anos para o registro **com nome**. (a) Existe um prazo que atende a todas? (b) Proponha um desenho que atenda.
:::

::: solucao
(a) O maior piso é 3, e o menor teto é 2. Como $3 > 2$, não existe.

(b) O teto de 2 anos vale para o registro com nome. Guarde dois registros: um com nome, por 2 anos; outro com um código no lugar do nome, por 3 a 5 anos, e destrua a tabela que liga código e nome ao fim dos 2 anos. Antes, leia o contrato B: se ele exigir identificar a pessoa no terceiro ano, o código não resolve, e a saída é renegociar o contrato ou rever o parecer. O desenho pode acabar com o conflito ou só mudá-lo de lugar. Se o código ainda permitir reidentificar alguém, o dado continua pessoal.
:::

## Caso de qualificação: a cooperativa que comprou um mapa
A Cooperativa Serra Azul é fictícia, e os números são inventados. É uma cooperativa de crédito com 60 pessoas, autorizada pelo Banco Central. Ela quer oferecer Pix por aproximação e vender, a uma secretaria **estadual**, um sistema de pagamento de bolsas. Situação em março:

1. Uma consultoria entregou um mapa com 212 linhas. Todas dizem "atende" ou "não atende". Nenhuma tem data de leitura.
2. O mapa foi montado ligando a ISO 27001 ao CSF, e o CSF à CMN 4.893.
3. A linha "Resolução CMN 4.893, art. 22-A" diz "atende: certificado ISO do centro de dados".
4. A linha "PPSI" diz "obrigatório", por causa da secretaria.
5. O teste de intrusão mais recente tem 14 meses e foi feito pela própria equipe.
6. O mapa não tem linha para os critérios de situação de crise.
7. Regra interna: guardar todos os registros de acesso por dez anos, "para garantir".
8. A pessoa que cuida da segurança faz também o suporte. Tem um dia por semana para isso.
9. O conselho pergunta: "com 87% de 'atende', estamos bem?".

::: exercicio 5. O que você responde ao conselho?
Em até uma página: o que há de errado em cada item, o que fazer nos próximos 30 dias com o tempo que existe, o que dizer sobre os 87% e que linha você levaria primeiro ao jurídico. Diga o que faria você mudar de ideia.
:::

::: solucao Solução comentada
**A resposta em uma frase.** "Não sabemos, e o mapa não consegue dizer; em 30 dias saberemos sobre os dez pontos que mais importam."

**Os 87%.** A média soma linhas de pesos diferentes e uma relação que o mapa não define. Um "não atende" no ambiente Pix pesa mais que cinquenta "atende" em política de mesa limpa. E a porcentagem depende de como as linhas foram cortadas: dividir uma exigência atendida em três faz a nota subir.

**Item 2.** Duas ligações de tipo desconhecido em sequência. Pelo teorema, não sustentam conclusão nenhuma. As linhas da CMN precisam ser lidas direto.

**Itens 3 e 5, juntos.** O artigo pede teste ao menos anual, com independência e imparcialidade, por pessoa ou empresa especializada contratada para isso. O certificado é de outra empresa e fala de outra coisa. O teste existente está vencido e foi interno; a norma admite teste interno como complemento. É o buraco mais claro do mapa e tem solução conhecida: contratar um.

**Item 4.** Provavelmente errado. O PPSI alcança órgãos federais do sistema de tecnologia do governo. A secretaria é estadual. Ela pode ter regra própria ou pode pedir o PPSI em contrato. A linha passa a dizer "não alcança pela portaria; perguntar à secretaria". É esta a que vai primeiro ao jurídico, porque muda o custo da proposta.

**Item 6.** A norma manda a própria instituição estabelecer e documentar os critérios. É barato, cabe em uma reunião e vale muito no primeiro incidente.

**Item 7.** Dez anos com nome de pessoas é um piso sem teto. Alguém precisa dizer para que finalidade. Reduzir ou separar o nome, conforme a leitura jurídica.

**Item 8.** É o limite real do plano. Um dia por semana dá quatro dias em um mês. As 212 linhas não cabem; dez cabem. O conselho decide se aceita esse ritmo, e a decisão fica escrita como risco aceito, no formato de [aula:registrorisco].

**Os 30 dias.** Semana 1: alcance de cada texto e critérios de crise. Semana 2: as dez linhas ligadas a Pix, chaves e acesso administrativo, lidas na norma. Semana 3: contratar o teste e confirmar a situação da secretaria. Semana 4: levar ao conselho o pior buraco, a linha mais incerta e a lista do que não foi lido.

**Outra resposta defensável.** Suspender o Pix por aproximação até as dez linhas estarem lidas. É mais segura e custa receita. Faz sentido se a leitura da semana 2 mostrar o ambiente Pix misturado com o resto.

**Resposta fraca.** Pedir à consultoria que "atualize o mapa" sem mudar as colunas. Ou jogar o mapa fora e começar outro de 212 linhas.

**O que mudaria a posição.** Um mapa original da consultoria com os tipos de relação e as datas, que só não foram entregues: aí vale recuperá-lo. Uma carta do supervisor pedindo um tema específico: ele passa para a semana 1.

**Critérios de correção (10 pontos).** Recusa os 87% com motivo (1,5). Aponta a composição de mapas (1,5). Lê o artigo 22-A e separa certificado, teste interno e teste independente (2). Corrige o alcance do PPSI (1,5). Inclui os critérios de crise (1). Vê o teto da guarda de dados (1). Faz caber no tempo da pessoa (1). Diz o que mudaria a posição (0,5).
:::

## Um projeto de pesquisa que cabe em seis meses
**Pergunta.** Pedir o tipo de relação, em vez de "atende ou não atende", aumenta a concordância entre quem monta mapas de normas?

**Método.** Recrute 40 profissionais de segurança e de direito. Todos leem os mesmos 30 pares de exigência e controle, tirados de textos públicos. Metade, por sorteio, responde "atende, não atende". A outra metade usa as cinco relações e escreve o que falta.

**Medidas.** Acordo além da sorte em cada grupo; tempo por par; e, em dez pares com gabarito combinado por três especialistas, a proporção de erros a favor de "atende".

**Análise.** Os grupos usam escalas diferentes, e cinco respostas tendem a baixar o acordo. Por isso, compare também depois de reduzir as cinco a duas, com a regra definida antes: só "igual" e "dentro" contam como atendido.

**Ameaças à validade.** O gabarito tem a opinião de três pessoas. Pares escolhidos por serem claros favorecem todos. Quem participa se interessa pelo assunto.

**Cuidados.** Nenhum texto pago é reproduzido. Os participantes não usam mapas dos seus empregadores.

# lembrar
## O que está em disputa
**Unificar ou deixar cada regulador falar?** A pressão por um texto único é forte, e os números americanos mostram por quê: 48 regulamentos com dever de comunicar incidentes [@gao2026, p. 5]. O argumento contrário também é sério. Quando comparou as quatro agências, o órgão de contas reconheceu que parte das diferenças pode se justificar pela missão de cada uma [@gao2020, p. 13]. Dado de imposto e dado de saúde não pedem os mesmos anos de guarda. O problema apontado não era a diferença: era a falta de alguém que a coordenasse e explicasse.

No Brasil, o projeto em tramitação propõe um marco legal e uma autoridade nacional [@pl4752]. Se virar lei, pode reduzir camadas ou acrescentar uma. O mapa não muda até lá.

**Dever aberto ou lista mínima?** Se a ANPD fixar padrões técnicos mínimos, as pequenas organizações ganham clareza. O risco é conhecido: o mínimo vira o máximo, e a lista envelhece antes da próxima revisão. A teoria de Kaplow não escolhe um lado. Ela diz que a regra compensa quando a mesma situação se repete muito, com características comuns. O exemplo dele é o descarte dos produtos químicos de uma lavanderia; para uma substância rara, o padrão sai melhor [@kaplow1992, p. 563]. Segundo fator no acesso remoto parece um caso assim. "Medidas proporcionais para um sistema novo de saúde" não parece.

**O mapa é ferramenta ou escudo?** Um mapa bem feito mostra buracos. Isso o torna útil por dentro e perigoso por fora: ele documenta que a organização **sabia**. Algumas reagem deixando de escrever. A leitura da aula é outra: saber e tratar, com data e decisão, é uma história melhor que não ter olhado. Quanto dessa história deve ficar protegida por sigilo profissional é conversa para ter com o jurídico antes, e não depois.

## Problemas em aberto e como atacar cada um
| Pergunta | Como investigar | Ameaça principal |
|---|---|---|
| Dois especialistas montam o mesmo mapa? | Pares sorteados, leitura independente, acordo além da sorte | Quem aceita participar já é cuidadoso |
| Certificação reduz incidentes no Brasil? | Comparar organizações parecidas, com e sem certificado, por comunicações de incidente | Quem tem certificado pode comunicar mais |
| Quantas normas federais citam textos revogados? | Coletar as remissões de um conjunto de instruções e conferir a situação de cada uma | Versões consolidadas desatualizadas na fonte |
| A lista de sanções da ANPD representa as infrações? | Cruzar com comunicações recebidas e denúncias, por setor | Dados não publicados |
| Programas de linguagem favorecem "atende"? | As mesmas exigências e controles, com partes retiradas de propósito | Exemplos artificiais são mais claros que os reais |

A revisão de Culot e colegas trata a pesquisa sobre a ISO 27001 como um campo com muitas questões abertas e propõe uma agenda [@culot2021]. As perguntas acima foram formuladas pela aula, a partir dos limites das obras lidas. Não procuramos respostas para todas.

## O que mudaria esta aula
- Uma resolução da ANPD com padrões mínimos transformaria parte do dever aberto em regra, e a seção sobre o artigo 46 teria de ser reescrita.
- A aprovação do PL 4.752 criaria um andar novo no mapa.
- Uma versão atualizada da instrução do Gabinete de Segurança Institucional acabaria com a remissão ao decreto revogado.
- Todas as leituras são de 29 de dezembro de 2026. A Resolução CMN 4.893 já mudou duas vezes, e a BCB 85, três. A próxima mudança não vai avisar esta página.

## Perguntas para a segunda-feira
1. Que tipo de autorização cada empresa nossa tem, e quem leu o artigo de alcance?
2. Que linha do mapa diz "atende" sem dizer **quanto**?
3. Que resposta nossa depende de duas setas em sequência?
4. Onde temos um piso e um teto para o mesmo dado?
5. Quais são os nossos critérios escritos de situação de crise?
6. Que texto nosso aponta para uma norma que já foi revogada?
7. O que não lemos, e está escrito em algum lugar que não lemos?

**Quando fazer menos.** Uma empresa pequena, fora de setor regulado, com poucos dados de pessoas: uma folha com a LGPD, dez controles, a prova de cada um e a data. Mapa de seis normas só depois que a segunda norma aparecer de verdade, por lei, por regra ou por contrato. E, em qualquer tamanho, a linha mais honesta continua sendo a que diz "ainda não lemos".
