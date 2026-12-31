# ideia
## Acesso é uma soma, e quase toda surpresa vem de uma parcela
A primeira passada juntou quatro caminhos até uma venda. A documentação organiza os caminhos em quatro tipos de **concessão**: explícita, por participação em grupo, herdada e implícita [@sfpordentro, p. 3-4]. Escreva isso como conta, e as regras da aula viram consequências.

::: definicao Acesso efetivo
Para um registro $r$ e uma pessoa $p$, seja $M(p, r)$ o conjunto dos motivos que abrem $r$ para $p$. A pessoa lê o campo $c$ de $r$ quando três coisas valem juntas: ela pode ler o objeto; $M(p, r)$ não está vazio; ela pode ler o campo $c$.
:::

Dentro do registro, a palavra é **ou**: um motivo serve. Entre as camadas, a palavra é **e**: as três precisam abrir. Quase todo erro de acesso troca uma pela outra. "Dei a partilha e ela não vê" esqueceu o *e*. "Tirei a partilha e ela ainda vê" esqueceu o *ou*.

O quarto tipo é o que menos aparece em revisões. Quem pode ver uma oportunidade consegue ver a conta a que ela pertence, e quem acessa a conta pode acessar as oportunidades, casos e contatos dela [@sfpordentro, p. 4]. Ninguém configurou isso: vem de fábrica. Na editora, abrir uma venda para um colega abre também a ficha da escola.

## O que decide o começo
Antes de qualquer partilha existe o **padrão da organização**, que diz o que todo mundo pode por ser usuário. As partilhas só importam quando esse padrão é privado ou de leitura. Com leitura e escrita para todos, a plataforma nem mantém a tabela de partilhas do objeto [@sfpordentro, p. 3-4]. Uma revisão que lê a tabela de partilhas de um objeto aberto encontra zero linhas e pode concluir o contrário do que é verdade.

Repare na assimetria. O padrão se escolhe por **objeto**, para todo mundo. A exceção se cria por pessoa. Por isso se começa fechado: abrir depois é acrescentar uma parcela; fechar depois é achar todas.

## Vizinhos que parecem iguais
| Pergunta | Onde mora a resposta |
|---|---|
| Quem é você? | autenticação; não é desta aula |
| O que o seu cargo pode? | papéis e atributos, em [aula:rbac] |
| O que você precisa, e como provar? | [aula:menorpriv], com a revisão que aprova tudo e o corte seguro |
| Quem vê **este registro**, e por quê? | esta aula |
| Quem **viu** este registro? | registro de acessos, outro dado |
| Uma empresa vê a outra? | separação entre inquilinas, em [aula:sforg] |

A palavra **papel** engana aqui. Em boa parte da literatura, papel é um conjunto de permissões. Na Salesforce, o papel é uma posição em uma árvore, e serve para decidir registros. As permissões de objeto e campo vêm de perfis e conjuntos de permissão. Quem chega de outro produto e procura "o papel que dá acesso à margem" não vai achar.

# imagine
## O que o museu ensina, e o que ele esconde
Sala, gaveta e tarja acertam a conta de três camadas. Escondem quatro coisas.

- **A gaveta pode ter várias chaves.** Recolher uma não fecha a gaveta. No museu você contaria as cópias. Aqui, elas têm formas diferentes: um grupo, um chefe, uma regra, uma escola em comum.
- **A chave muda de dono quando a carta muda.** Se a carta passa a outra pesquisadora, chaves emprestadas pela anterior deixam de servir. Isso acontece sem que ninguém peça, e você vai prever o efeito daqui a pouco.
- **A tarja cobre a linha, e não o que se deduz.** Um endereço tapado, com o bairro e o nome do vizinho à mostra, não está escondido.
- **Quem cuida das chaves também tem chaves.** Nenhum visitante pergunta por elas. Essa é a cena da parte prática.

# preveja
## "Trocar a dona muda uma linha"
A venda V1 é da Rita, da equipe Sul. Ela partilhou com Igor à mão. Uma regra abre as vendas da equipe Sul para o Marketing. Rita sai de férias, e a venda passa para Eva, da equipe Norte. Uma pessoa trocada por outra. Preveja quantas pessoas perdem V1.

```sql rodar
CREATE TABLE papel (pessoa VARCHAR, papel VARCHAR);
INSERT INTO papel VALUES ('Rita', 'Sul'), ('Eva', 'Norte'),
  ('Carla', 'Chefia Sul'), ('Dora', 'Direção');
CREATE TABLE acima (chefia VARCHAR, abaixo VARCHAR);
INSERT INTO acima VALUES ('Chefia Sul', 'Sul'),
  ('Direção', 'Sul'), ('Direção', 'Norte'),
  ('Direção', 'Chefia Sul');
CREATE TABLE regra (papel_dona VARCHAR, abre_para VARCHAR);
INSERT INTO regra VALUES ('Sul', 'Marketing');
CREATE TABLE manual (venda VARCHAR, dona VARCHAR,
  pessoa VARCHAR);
INSERT INTO manual VALUES ('V1', 'Rita', 'Igor');

WITH cena(momento, dona) AS (
  VALUES ('1 antes', 'Rita'), ('2 depois', 'Eva')
), quem AS (
  SELECT momento, dona AS nome, 'dona' AS motivo FROM cena
  UNION ALL
  SELECT momento, c.pessoa, 'hierarquia' FROM cena
  JOIN papel AS p ON p.pessoa = dona
  JOIN acima AS a ON a.abaixo = p.papel
  JOIN papel AS c ON c.papel = a.chefia
  UNION ALL
  SELECT momento, r.abre_para, 'regra' FROM cena
  JOIN papel AS p ON p.pessoa = dona
  JOIN regra AS r ON r.papel_dona = p.papel
  UNION ALL
  SELECT momento, m.pessoa, 'manual' FROM cena
  JOIN manual AS m ON m.dona = cena.dona
)
SELECT momento, string_agg(nome || ' (' || motivo || ')', ', '
         ORDER BY nome) AS quem_ve
FROM quem GROUP BY momento ORDER BY momento;
```

Eram cinco acessos e sobraram dois, e só um deles é o mesmo. Rita perdeu porque deixou de ser dona. Carla, porque chefia o Sul. O Marketing, porque a regra fala de vendas **do Sul**. Igor, porque partilha manual some quando a dona muda. O guia conta um caso igual, com outros nomes, e desenha todos os campos que uma troca aparentemente pequena afeta [@sfpordentro, p. 13].

A consequência é de gente. Uma troca de carteira na segunda-feira gera, na terça, ligações de quem "perdeu o acesso sem motivo". O motivo existe e ninguém avisou. Antes de trocar em massa, rode o antes e o depois, como aqui, e mande a lista para quem vai perder.

## "Quem tem o cargo mais alto vê mais"
Vê o que está **abaixo** na árvore de papéis, e isso não é a mesma coisa que ter um cargo alto. Jonathan Moffett e Emil Lupu trataram desse risco em 1999: decisões tomadas pela posição em uma hierarquia podem contrariar os princípios de controle da própria organização. O resumo conclui que a hierarquia serve menos para decidir acessos e mais para **limitar as mudanças** permitidas [@moffett1999].

Um exemplo da aula: a diretora de vendas não precisa ver o parecer do jurídico sobre a equipe dela. Se o parecer está em um registro cuja dona é subordinada, ela vê. Em objetos criados pela empresa, dá para desligar a herança pela hierarquia [@sfapex, p. 227]. Alguém precisa lembrar de perguntar.

## "O campo está oculto, então a margem é segredo"
O campo `margem` está fechado para Rita. A comissão dela está aberta, porque é o pagamento dela: 5% do que sobra em cada venda.

```sql rodar
CREATE TABLE venda (id VARCHAR, valor INTEGER,
  margem INTEGER, comissao DECIMAL(10, 2));
INSERT INTO venda VALUES
  ('V1', 20000, 12, 120.00), ('V2', 8000, 30, 120.00);

SELECT id, valor, comissao,
       round(100 * comissao / (0.05 * valor)) AS margem_deduzida
FROM venda ORDER BY id;
```

Uma divisão devolve a margem. Nada foi burlado, e nenhum registro acusa: Rita leu dois campos que são seus. A permissão de campo protege um **nome de coluna**. Segredo de negócio é uma informação, e ela escapa por somas, fórmulas, filtros e relatórios. Quando fechar um campo, pergunte de que outros campos ele pode ser calculado, e por quem. Aqui, a conversa honesta talvez seja outra: se a comissão depende da margem, a vendedora tem direito de conferir a conta.

# rodar
## Tirar um acesso é cortar todos os caminhos
A lista de motivos da primeira passada parece detalhe de relatório. Ela é o que permite consertar.

::: teorema Um motivo só já abre, e é preciso cortar todos para fechar
Suponha que $p$ pode ler o objeto. Se $M(p, r)$ tem os motivos $m_1, \dots, m_k$, então retirar um subconjunto $S$ de motivos tira o acesso de $p$ a $r$ se, e somente se, $S$ contém todos os $m_i$.
:::

::: demonstracao
Depois da retirada, sobra $M(p, r) \setminus S$. Pela definição, $p$ vê $r$ quando esse conjunto não está vazio. Ele está vazio exatamente quando todo $m_i$ está em $S$.
:::

A prova é de uma linha, e a prática erra todo dia, porque quem retira olha um caminho só. O programa mostra três pessoas depois de alguém tirar o "ver tudo" da editora inteira.

```python rodar
caminhos = [
    ("Nara", "V2", "ver tudo"),
    ("Nara", "V2", "grupo Fecho do mês"),
    ("Rita", "V2", "regra Escolas em comum"),
    ("Igor", "V1", "manual"),
    ("Dora", "V2", "hierarquia"),
    ("Dora", "V2", "ver tudo"),
]


def ve(pessoa, venda, cortados):
    return [m for p, v, m in caminhos if (p, v) == (pessoa, venda) and m not in cortados]


for pessoa in ("Nara", "Rita", "Dora"):
    sobra = ve(pessoa, "V2", {"ver tudo"})
    print(f"{pessoa}: sem o ver tudo, ainda vê por", sobra)

print("Para Nara perder V2, cortar:", ve("Nara", "V2", set()))
```

Nara continua vendo V2, por um grupo criado para o fecho do mês. Dora também, pela hierarquia, e **deve** continuar. O mesmo corte foi inútil em um caso e correto no outro. Só o motivo separa os dois.

```svg alt="Nara e Dora chegam a V2 por dois caminhos cada. O caminho ver tudo está cortado nas duas; restam o grupo do mês para Nara e a hierarquia para Dora" legenda="O X marca o que foi retirado. O caminho amarelo é um resto a cortar; o verde é um acesso que deve ficar. O corte foi o mesmo, e o próximo passo é diferente."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="10" y="62" width="74" height="44" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="47" y="89" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Nara</text><rect x="316" y="62" width="74" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="353" y="89" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">V2</text><rect x="130" y="40" width="140" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="200" y="65" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="400">ver tudo</text><path d="M86 76L128 60M272 60L314 76" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M296 56l14 24M310 56l-14 24" stroke="#fb8b8b" stroke-width="3.5" stroke-linecap="round"/><rect x="130" y="92" width="140" height="38" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="117" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">grupo do mês</text><path d="M86 94L128 110" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M128 110L121.1 102.7L118.0 110.9z" fill="#facc15"/><path d="M272 110L314 94" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M314 94L304.0 93.1L307.1 101.3z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M86 94L128 110H272L314 94"/></circle><rect x="10" y="192" width="74" height="44" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="47" y="219" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Dora</text><rect x="316" y="192" width="74" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="353" y="219" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">V2</text><rect x="130" y="170" width="140" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="200" y="195" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="400">ver tudo</text><path d="M86 206L128 190M272 190L314 206" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M296 186l14 24M310 186l-14 24" stroke="#fb8b8b" stroke-width="3.5" stroke-linecap="round"/><rect x="130" y="222" width="140" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="247" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">hierarquia</text><path d="M86 224L128 240" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M128 240L121.1 232.7L118.0 240.9z" fill="#34d399"/><path d="M272 240L314 224" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M314 224L304.0 223.1L307.1 231.3z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M86 224L128 240H272L314 224"/></circle><text x="200" y="20" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">cortou um caminho, sobrou outro</text><text x="200" y="152" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Nara: não devia mais ver</text><text x="200" y="284" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">Dora: deve continuar vendo</text></svg>
```

Guardar o motivo resolve ainda um problema que o padrão americano de papéis tinha. Ninghui Li, Ji-Won Byun e Elisa Bertino mostraram um caso. Uma gerente de projeto herda, por decisão permanente, o papel de quem testa. Para um lançamento, alguém cria uma ligação temporária entre desenvolvimento e teste. Quando a temporária é apagada pela operação do padrão, a permanente **some junto**, porque o modelo guarda só a relação resultante, e não de onde cada parte veio [@li2007, p. 9]. A Salesforce grava o motivo em cada linha de partilha, no campo `rowCause` [@sfapex, p. 228-229]. Se você constrói o seu próprio controle de acesso, copie essa ideia antes de qualquer outra.

## Uma linha por pessoa ou uma linha por grupo
A plataforma não refaz a conta inteira a cada tela. Ela calcula quando a **configuração** muda e guarda o resultado [@sfpordentro, p. 3]. O que ela guarda decide quanto custa mudar.

Imagine que cada registro tem uma dona, com $h$ pessoas acima na hierarquia. Guardar uma linha para cada pessoa que vê dá $n(1 + h)$ linhas para $n$ registros. A alternativa: cada registro aponta para o **grupo** da dona, e outra tabela diz quem participa de cada grupo. São $n$ linhas mais as participações. O programa compara os dois com 7 mil pessoas e cinco níveis acima de cada uma.

```python rodar
def contas(registros, pessoas, acima):
    por_pessoa = registros * (1 + acima)
    por_grupo = registros + pessoas * (1 + acima)
    return por_pessoa, por_grupo


print("registros    linha por pessoa   linha por grupo")
for registros in (100_000, 1_000_000, 10_000_000):
    a, b = contas(registros, 7_000, 5)
    print(f"{registros:10,} {a:17,} {b:17,}".replace(",", "."))

carteira, acima = 2_000, 5
print("mudar uma pessoa de equipe:")
print("  linha por pessoa:", carteira * acima * 2)
print("  linha por grupo: ", (1 + acima) * 2)
```

Com 10 milhões de registros, são 60 milhões de linhas contra 10 milhões. A diferença maior está na última conta. Mudar de equipe uma pessoa com 2 mil registros mexe em 20 mil linhas no primeiro desenho e em 12 no segundo. É por isso que o guia descreve tabelas separadas para partilhas e para grupos, e recomenda partilhar com grupos, e não com pessoas [@sfpordentro, p. 4-6]. O modelo da aula é mais simples do que o real: papéis de portal e partilhas de registros filhos podem obrigar a reescrever linhas mesmo assim [@sfpordentro, p. 15-17].

```svg alt="À esquerda, três vendas ligadas diretamente a quatro pessoas por 12 traços. À direita, as três vendas ligam-se a um grupo, e o grupo a quatro pessoas, com sete traços" legenda="Cada traço é uma linha guardada. Troque uma pessoa e conte o que muda: três traços à esquerda, um à direita."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="98" y="24" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">linha por pessoa</text><text x="302" y="24" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">linha por grupo</text><path d="M200 12V236" stroke="#475569" stroke-width="1.5"/><rect x="10" y="48" width="62" height="36" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="41" y="71" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">venda</text><rect x="210" y="48" width="62" height="36" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="241" y="71" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">venda</text><path d="M73 66L150 62" stroke="#fb8b8b" stroke-width="1.8"/><path d="M73 66L150 104" stroke="#fb8b8b" stroke-width="1.8"/><path d="M73 66L150 146" stroke="#fb8b8b" stroke-width="1.8"/><path d="M73 66L150 188" stroke="#fb8b8b" stroke-width="1.8"/><path d="M273 66L302 128" stroke="#34d399" stroke-width="2.5"/><rect x="10" y="110" width="62" height="36" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="41" y="133" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">venda</text><rect x="210" y="110" width="62" height="36" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="241" y="133" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">venda</text><path d="M73 128L150 62" stroke="#fb8b8b" stroke-width="1.8"/><path d="M73 128L150 104" stroke="#fb8b8b" stroke-width="1.8"/><path d="M73 128L150 146" stroke="#fb8b8b" stroke-width="1.8"/><path d="M73 128L150 188" stroke="#fb8b8b" stroke-width="1.8"/><path d="M273 128L302 128" stroke="#34d399" stroke-width="2.5"/><rect x="10" y="172" width="62" height="36" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="41" y="195" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">venda</text><rect x="210" y="172" width="62" height="36" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="241" y="195" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">venda</text><path d="M73 190L150 62" stroke="#fb8b8b" stroke-width="1.8"/><path d="M73 190L150 104" stroke="#fb8b8b" stroke-width="1.8"/><path d="M73 190L150 146" stroke="#fb8b8b" stroke-width="1.8"/><path d="M73 190L150 188" stroke="#fb8b8b" stroke-width="1.8"/><path d="M273 190L302 128" stroke="#34d399" stroke-width="2.5"/><circle cx="162" cy="62" r="12" fill="#322a46" stroke="#c084fc" stroke-width="2"/><circle cx="376" cy="62" r="12" fill="#322a46" stroke="#c084fc" stroke-width="2"/><path d="M338 128L363 62" stroke="#34d399" stroke-width="2.5"/><circle cx="162" cy="104" r="12" fill="#322a46" stroke="#c084fc" stroke-width="2"/><circle cx="376" cy="104" r="12" fill="#322a46" stroke="#c084fc" stroke-width="2"/><path d="M338 128L363 104" stroke="#34d399" stroke-width="2.5"/><circle cx="162" cy="146" r="12" fill="#322a46" stroke="#c084fc" stroke-width="2"/><circle cx="376" cy="146" r="12" fill="#322a46" stroke="#c084fc" stroke-width="2"/><path d="M338 128L363 146" stroke="#34d399" stroke-width="2.5"/><circle cx="162" cy="188" r="12" fill="#322a46" stroke="#c084fc" stroke-width="2"/><circle cx="376" cy="188" r="12" fill="#322a46" stroke="#c084fc" stroke-width="2"/><path d="M338 128L363 188" stroke="#34d399" stroke-width="2.5"/><circle cx="320" cy="128" r="19" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="320" y="133" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">G</text><text x="98" y="262" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">12 linhas</text><text x="302" y="262" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">3 + 4 = 7 linhas</text></svg>
```

::: limite Dois textos oficiais, duas frases que parecem brigar
O documento sobre registros diz que as heranças ficam em tabelas de grupo, calculadas **antes** [@sfpordentro, p. 4]. O guia do Apex diz que o acesso por hierarquia não é mantido nas linhas de partilha e é derivado **na hora** [@sfapex, p. 227]. A leitura da aula é que os dois descrevem o mesmo desenho de lados diferentes: a participação no grupo é preparada antes, e a junção entre partilha e grupo acontece na consulta. O que importa para a sua auditoria não muda: a tabela de partilhas, sozinha, não mostra a chefia.
:::

# linhas
## Linha 4: a hierarquia é uma escolha, e ela tem idade
A junção da linha 4 usa uma tabela pronta, com Dora acima de Rita. Alguém montou a árvore em um dia, para a empresa daquele dia. Duas perguntas envelhecem bem: que papel existe por causa de uma pessoa que já saiu? Que papel foi posto no alto para resolver um pedido, e não porque dirige aquela equipe?

Trocar uma pessoa de ramo não é uma edição de cadastro. O guia lista o que acontece quando uma vendedora muda de equipe: grupos refeitos, partilhas de registros filhos ajustadas, regras que citam o papel antigo ou o novo recalculadas [@sfpordentro, p. 15-17]. Em organizações grandes, isso demora. Marque a mudança para um horário calmo e avise quem depende.

## Linha 6: regra, manual e programa
| Partilha | Quem cria | Some quando a dona muda? |
|---|---|---|
| por regra | administração | é recalculada: some se a nova dona não está no grupo da regra |
| manual | a dona, quem está acima dela, ou quem pode alterar tudo | sim |
| por programa | código, com motivo próprio | não |

Fontes: [@sfapex, p. 227-228; @sfpordentro, p. 13]. A terceira linha explica um achado comum: um acesso que sobrevive a toda troca de equipe. Um programa o criou anos atrás, e o motivo tem o nome que alguém escolheu. Procure os motivos que ninguém reconhece.

A segunda coluna responde a outra pergunta, mais incômoda: quem **pode vir a ver**?

## Quem vê hoje, e quem poderia ver amanhã
Uma auditoria tira uma fotografia. Só que Rita pode partilhar V1 agora mesmo, sem pedir. Michael Harrison, Walter Ruzzo e Jeffrey Ullman deram forma a essa dúvida em 1976, com o nome de **segurança** do sistema de proteção: em uma dada situação, uma pessoa pode vir a adquirir um certo direito? O resumo do artigo traz as duas metades do resultado. Em casos restritos, existe algoritmo. No caso geral, com hipóteses surpreendentemente fracas, não existe [@hru1976].

A editora está em um caso restrito e pequeno, e dá para responder de cabeça.

::: exemplo Quem poderia ver V1 sem que a administração faça nada
Partilha manual pode ser feita pela dona e por quem está acima dela. O alvo pode ser qualquer usuário. Mas ver exige também ler o objeto. Então, o conjunto de quem *poderia* ver é o de quem lê vendas: Rita, Eva, Carla, Dora e Nara. Igor fica fora até alguém dar a ele a leitura do objeto, e isso só a administração faz.
:::

Daí sai uma divisão útil do trabalho. A permissão de **objeto** é o muro que as pessoas não movem sozinhas. A partilha de **registro** é o portão que elas abrem no dia a dia. Se um dado não pode vazar nem por engano bem-intencionado, ele não deve depender só de partilhas: precisa de um objeto próprio, com leitura para poucas pessoas.

## Linha 8: a permissão que desliga a conta
Quem tem **ver tudo** em um objeto alcança todos os registros dele, sem olhar partilhas [@sfpordentro, p. 2]. Na fórmula, é um motivo que vale para todo $r$. E há sistemas que o **exigem**. Para receber eventos de mudança de um objeto, o usuário que assina o canal precisa ver todos os registros daquele objeto [@sfcdcguia, p. 69]. A integração de [aula:sfcdc] é, por definição, uma leitora total. Nenhuma revisão de partilhas a alcança. O que você pode fechar são os campos e o destino.

## Linha 12: o código e a camada que ele esquece
Até a versão 66.0 da API, uma classe Apex rodava por padrão no modo do sistema, que ignora permissão de objeto e de campo. A partir da 67.0, o padrão é o modo do usuário [@sfapex, p. 222]. Também a partir da 67.0, classe sem declaração de partilha passa a rodar com partilha [@sfapex, p. 92].

O detalhe está em *compilada em qual versão*. Uma organização com dez anos tem classes de muitas versões lado a lado, e cada uma segue a regra da sua. Atualizar a versão de uma classe muda quem vê o quê, sem mudar uma linha do código. O guia recomenda declarar o modo por escrito [@sfapex, p. 91]. Faça disso um item da revisão de código, com teste que roda **como** uma pessoa sem acesso.

# quebre
## A regra que tira, e por que ela não salva o desenho
Tudo o que vimos até aqui soma. Existe uma peça que subtrai: a **regra de restrição**. Ela filtra o que a pessoa já alcançou por padrão, regra ou partilha [@sfrestricao, p. 2-3].

```python rodar
REGISTROS = {"C1": "Sul", "C2": "Sul", "C3": "Norte"}


def ve(partilhas, restricao, ver_tudo=False):
    if ver_tudo:
        return sorted(REGISTROS)
    return sorted(r for r in partilhas if restricao is None or REGISTROS[r] == restricao)


print("sem restrição:      ", ve({"C1", "C3"}, None))
print("restrita ao Sul:    ", ve({"C1", "C3"}, "Sul"))
print("mais uma partilha:  ", ve({"C1", "C2", "C3"}, "Sul"))
print("com ver tudo também:", ve({"C1", "C3"}, "Sul", True))
```

A terceira linha mostra que a soma continua acontecendo por dentro: uma partilha nova só aparece se passar pelo filtro. A quarta mostra o limite. Quem tem ver tudo ignora a restrição [@sfrestricao, p. 10].

Antes de desenhar com ela, leia o que o guia da versão 68.0, Winter '27, diz em letras menores:

- existe para objetos criados pela empresa, contratos, cotações, tarefas, eventos e poucos outros [@sfrestricao, p. 2]. **Oportunidade não está na lista**. A editora não resolveria o caso das vendas assim, a menos que elas morem em um objeto próprio;
- são até duas regras ativas por objeto na edição Enterprise e até cinco na Unlimited [@sfrestricao, p. 10];
- só uma deve valer para cada pessoa. Se duas valerem, só uma é observada, e a plataforma não avisa que há conflito [@sfrestricao, p. 3];
- ela não vale para código em modo do sistema [@sfrestricao, p. 10];
- e a consulta oficial que responde "esta pessoa acessa este registro?", `UserRecordAccess`, **não** considera restrições [@sfrestricao, p. 10].

O último ponto quebra a auditoria do outro lado. Com partilhas, olhar uma tabela só mostrava acesso de menos. Com restrições, a ferramenta feita para responder pode mostrar acesso demais. A conta confiável é a que você testa: entre como a pessoa, em um ambiente de teste, e abra o registro.

## O antigo acesso em um documento novo
A ordem das mudanças também importa. A equipe do Google que descreveu o Zanzibar, o sistema de autorização usado por muitos produtos da empresa, chama de **novo inimigo** o erro que nasce de ignorar essa ordem. Alice tira Bob de uma pasta e pede a Charlie que ponha documentos novos lá. Se a verificação usa uma lista antiga, Bob vê o que foi criado **depois** que ele saiu [@pang2019, p. 35].

Na editora, o mesmo desenho aparece sem nenhum defeito de máquina. Na segunda, a administração tira Igor do grupo. O recálculo está na fila. Na segunda à tarde, Rita grava as condições novas de uma escola. Se o recálculo não terminou, Igor pode ver o que foi escrito quando ele já tinha saído. Não achamos na documentação lida um prazo garantido para o recálculo. O remédio cabe em uma frase do roteiro de desligamento: **confirme que o acesso fechou antes de escrever o que ele não pode ver**.

## A pressa abre portas que ninguém volta para fechar
Um estudo de 2017 sobre como administradores resolvem casos de "acesso negado" encontrou configuração insegura em 38,1% das soluções, segundo a citação de um trabalho posterior [@shen2023, p. 1]. Esse trabalho, de 2023, foi além: pôs 20 pessoas para resolver cinco casos reais. Sem ajuda, 44% dos consertos ficaram inseguros. Com uma ferramenta que mostra as saídas possíveis e o que cada uma abre, 2% [@shen2023, p. 1].

São servidores e arquivos, e não CRM, e a ferramenta é das próprias autoras e autores. A razão dada vale para qualquer sistema: quem foi barrado **reclama**. Quem recebeu acesso demais, não [@shen2023, p. 1]. O sinal que chega ao suporte é sempre o da porta fechada. Foi assim que Nara ganhou o "ver tudo" em março.

::: debate Um papel para tudo, ou a relação de cada registro?
Uma tradição organiza acesso por papéis: menos coisas para administrar, revisão possível. Em hospitais, ela esbarra no caso concreto. Uma tese da USP, de 2004, propôs decidir com o papel **e** o contexto do momento, para saber se a pessoa tem o direito e a necessidade de abrir aquele prontuário. O resumo relata uso rotineiro no InCor por cerca de 2 mil usuários [@motta2004]. O Zanzibar escolheu o outro extremo: guardar relações entre pessoas, grupos e objetos, e calcular a partir delas [@pang2019, p. 34]. A Salesforce mistura: papéis em árvore, relações por registro, atributos nas regras. A mistura dá força e cobra explicação. Se ninguém da equipe consegue dizer em uma frase por que Rita vê V2, o modelo já passou do ponto, seja qual for a tradição.
:::

# agora
## A lista em que o seu nome vem primeiro
Você é Bento. Você e uma colega administram a Salesforce da Página Viva. Amanhã, às 9h, Dora, que dirige as vendas, recebe a primeira revisão mensal. Ela pediu "a lista de quem vê demais". A consulta devolveu isto:

| Quem | O que tem | Desde | Quem pediu | Até quando |
|---|---|---|---|---|
| Bento | ver e alterar tudo, em todos os objetos | a instalação | Bento | |
| Dora | ver tudo, em vendas e contratos de autoria | há dois anos | Dora | |
| Nara | ver tudo, em vendas | março | Dora | |

São 23h. A lista tem mais 11 linhas, todas de gente que não estará na sala. Você sabe três coisas que a tabela não diz.

Dora já vê todas as vendas pela hierarquia. O "ver tudo" dela só faz diferença nos contratos de autoria, que têm os adiantamentos pagos a cada escritora. Ela pediu depois de uma ligação difícil, "para não depender de ninguém".

Nara usa o dela uma vez por mês. Sem ele, o fechamento passa de duas horas para dois dias, até alguém montar o relatório certo. São 16 horas de trabalho **seu**.

E você nunca foi perguntado sobre a primeira linha. Administrar exige muito acesso, todo mundo sabe. Dá para tirar essa linha com um filtro, "excluir administradores", e ninguém vai estranhar.

**Decida antes de ler.** A lista vai com três linhas, com duas ou com uma? Escreva a frase que abriria a reunião.

### O que está em jogo para cada um
**Nara** é quem tem menos poder na sala e o uso mais fácil de defender. Se só a linha dela cair, a revisão terá ensinado que controle é coisa para quem não pode reclamar.

**Dora** assinou o contrato que promete às escolas que só quem atende vê as condições. Ela também sente que perder o acesso é perder posição. Ninguém na sala vai dizer isso, então é bom que alguém pense nisso antes.

**Lia**, do jurídico, responderá à primeira escola que perguntar. Para ela, uma lista sem os administradores é pior do que nenhuma, porque parece completa.

**Você** tem medo da pergunta seguinte: "se nem o Bento precisa, por que não tiramos dele?". E da consequência: cada tarefa sua ficar mais lenta.

### O que Bento fez
Mandou a lista inteira às 23h40, com o próprio nome no alto e uma frase: *"A primeira linha sou eu. Tenho uma proposta para ela, e queria começar por aí."*

Na reunião, propôs duas contas para quem administra. A de todo dia lê só o que o trabalho pede. A outra, com tudo, é usada para tarefas com data e motivo, e **Lia**, que não é da equipe dele, lê o registro de uso uma vez por mês. Custo: uns dez minutos por dia para ele e meia hora por mês para ela.

Dora ficou em silêncio e depois perguntou: "E se uma autora me ligar brava às oito da noite?". A resposta não foi "mande um chamado". Foi um acesso de emergência aos contratos: ela mesma liga, vale quatro horas, e Lia recebe um aviso. Dora contou nos dedos. Tinha precisado três vezes em dois anos. Aceitou, e pediu que o aviso dissesse "consulta da direção", e não "alerta".

O de Nara ficou por mais **dois meses**, com data na tabela, porque o relatório novo não existe. Bento não gostou de propor a exceção. Fingir que as 16 horas já estavam feitas seria pior.

### Quem pagou, e a outra resposta
Bento trabalha mais devagar. Dora perdeu a chave que a fazia sentir que não dependia de ninguém. Nara ganhou prazo e perdeu a possibilidade de responder na hora a uma pergunta que ninguém previu. As escolas ficam dois meses com um acesso a mais do que o contrato permite, e Lia escreveu isso em um registro de risco, com o nome de quem aceitou: Dora.

Havia uma segunda resposta defensável: cortar os três naquela manhã. Ela cumpre o contrato de imediato. O fechamento do mês atrasa, e a equipe aprende a pedir "ver tudo" escondido, para outra pessoa, na próxima urgência. Se a escola já tivesse reclamado, seria a certa, e o atraso do fechamento seria o preço de cumprir a promessa.

A resposta fraca é a do filtro. Uma lista sem Bento está errada mesmo que ele seja a pessoa mais honesta da editora. O que se protege é a **confiança na lista**.

### O que a pesquisa ajuda a ver
Uma equipe canadense entrevistou 12 profissionais de segurança sobre revisão de acessos. Um deles contou que manda ao gestor relatórios enormes e cifrados, e que o gestor chuta, ou responde que a pessoa precisa de tudo [@jaferian2014, p. 303]. Dora não é negligente por pedir uma lista curta. Bento é que precisa traduzir: "ver tudo em contratos" vira "abre o adiantamento de cada autora".

No mesmo estudo, 340 pessoas usaram três telas para revisar acessos. A que mostrava o contexto, com cargo atual e anterior e quem aprovou, foi mais rápida em cinco de sete tarefas. A **exatidão** melhorou em uma tarefa e piorou em outra [@jaferian2014, p. 301]. Quem participou foi recrutado pela internet e fazia o papel de gestor. Tela boa apressa. Ela não garante a decisão certa.

Lujo Bauer e colegas ouviram 13 pessoas que cuidam de acesso em cinco organizações e acharam uma separação que a cena repete: quem **decide** a política raramente é quem a **executa** [@bauer2009, p. 1]. O estudo não incluiu empresas com fins lucrativos [@bauer2009, p. 3]. Já o incômodo de Dora tem literatura própria: Graham Brown, Thomas Lawrence e Sandra Robinson descrevem como as pessoas tratam espaços, papéis e relações no trabalho como **território**, e como isso afeta conflito e compromisso [@brown2005]. Lemos o resumo. Aplicar a ideia a uma permissão de sistema é leitura da aula.

**Um degrau acima.** Uma diretora que lesse a cena de fora repararia na ordem dos pedidos. A primeira exceção da editora foi da própria Dora, há dois anos, sem prazo. Depois dela, qualquer "não" de Bento soaria como descortesia, e em março ele nem tentou. Ninguém na direção mandou relaxar o controle. Ela mostrou como se faz. A alavanca mais barata que uma diretora tem aqui não é uma política nova: é pôr data no próprio acesso, na frente dos outros, na primeira reunião.

::: exercicio A frase das 23h40
Escreva a mensagem que acompanha a lista, em até seis frases, para Dora, Nara e Lia. Duas delas estão na lista, e a terceira responde por ela às escolas.
:::

::: solucao
*Segue a lista completa, com 14 linhas. A primeira sou eu, e trago uma proposta para ela. Dora, a sua também está aqui: você já vê todas as vendas pelo cargo, então o que está em discussão são os contratos de autoria. Nara, o seu acesso tem um uso claro; o que falta é um relatório, e o atraso dele é meu. Ninguém fez nada errado: faltava prazo, e eu nunca pedi. Amanhã preciso de três decisões, uma por linha, e trago o custo de cada uma.*

Um ponto por item, até cinco: a lista é dita completa e inclui quem escreve; cada pessoa sabe antes da reunião o que será discutido dela; o texto separa **ter** acesso de ter feito algo errado; o autor assume a parte dele; termina pedindo decisões, e não opinião. Perde dois pontos quem avisa Dora em particular e deixa Nara descobrir na sala.
:::

## Exercícios
::: exercicio 1. Qual camada?
Diga a camada e o conserto: (a) Igor recebeu a partilha e não acha a venda na busca; (b) Eva abre a venda e não vê a margem; (c) Rita vê a ficha de uma escola que nunca foi partilhada com ela; (d) depois de uma troca de equipe, o Marketing perdeu 300 vendas.
:::

::: solucao
(a) Objeto: falta ler vendas. Antes de dar, pergunte se um estagiário deve ler vendas. (b) Campo, e talvez esteja certo. (c) Registro, por acesso implícito: ela vê uma venda daquela escola [@sfpordentro, p. 4]. Não há o que consertar, a menos que a ficha guarde algo que a venda não justifica; nesse caso, tire o dado da ficha. (d) Registro, por regra: a regra fala do grupo da dona. Decida se a regra deve citar o novo grupo ou se o Marketing não devia mais ver.
:::

::: exercicio 2. O menor corte
Uma pessoa vê um registro por: grupo G1, grupo G2 e hierarquia. G1 dá acesso a 4 mil registros e é usado por 30 pessoas; G2 dá acesso a 10 e é usado por ela. Ela mudou de função e não deve mais ver esse registro. O que fazer, em que ordem?
:::

::: solucao
Pelo teorema, os três caminhos precisam cair. Tirar a **pessoa** de G1 e de G2, e não os registros dos grupos, para não afetar as outras 29. A hierarquia cai quando o papel dela muda. Comece pelo papel, que reflete a mudança de função e pode já desfazer regras. Depois, os grupos. Por fim, confira entrando como ela: um quarto caminho, que a lista não trouxe, só aparece assim.
:::

::: exercicio 3. Prove que somar nunca fecha
Mostre que, sem regras de restrição, acrescentar uma partilha, uma regra ou um conjunto de permissão nunca tira o acesso de ninguém a um registro. Diga onde a prova falha quando existe restrição e quando a mudança é trocar a dona.
:::

::: solucao
Acrescentar um motivo troca $M(p, r)$ por $M(p, r) \cup \{m\}$, que contém o anterior; se não estava vazio, continua não vazio. Um conjunto de permissão só acrescenta leituras de objeto e campo. As três condições da definição, uma vez verdadeiras, continuam verdadeiras. Com restrição, a condição do registro passa a ser "algum motivo **e** o filtro aceita", e criar a regra pode tornar falso o que era verdadeiro. Trocar a dona não é acrescentar: retira motivos e põe outros. Consequência para o trabalho: mudanças que só somam podem ir ao ar sem medo de parar alguém; as outras pedem o antes e depois. A pergunta "abriu demais?" continua valendo para todas.
:::

::: exercicio 4. O teste que acusa
Escreva três testes automáticos para a Página Viva que falhem quando alguém abre acesso demais, e diga o que cada um não vê.
:::

::: solucao
(1) Como Igor, consultar vendas: espera-se zero. Não vê o que ele alcança por um relatório de outra pessoa. (2) Como Rita, ler o campo margem: espera-se recusa ou ausência. Não vê a dedução pela comissão. (3) Contar quem tem "ver tudo" e comparar com uma lista curta de nomes com data: espera-se diferença vazia. Não vê o código em modo do sistema. Testes de **negação** precisam ser escritos de propósito, porque nenhuma pessoa usuária reclama quando a porta está aberta.
:::

::: exercicio 5. Quanto custa a reorganização
A editora vai juntar Sul e Norte. São 40 vendedoras com 500 vendas cada. No desenho de uma linha por pessoa, com três chefias acima, quantas linhas de herança são refeitas? E no desenho por grupo?
:::

::: solucao
Por pessoa: $40 \times 500 \times 3 = 60.000$ linhas apagadas e outras tantas criadas, 120 mil. Por grupo: cada vendedora sai de $1 + 3$ participações e entra em outras tantas, $40 \times 4 \times 2 = 320$. A conta não inclui as regras que citam os papéis antigos, que são recalculadas, nem as partilhas de registros filhos. Ela serve para comparar desenhos, e não para prever horas.
:::

## Questão de qualificação
::: exercicio 6. Duas lojas concorrentes no mesmo CRM
Uma distribuidora fictícia de sementes atende cooperativas que competem entre si. Cada consultora cuida de umas 20. A direção quer que as consultoras **aprendam umas com as outras** e propõe leitura aberta de todas as visitas técnicas. O contrato com duas das maiores cooperativas proíbe que concorrentes conheçam o plano de plantio delas. As consultoras cobrem férias umas das outras. O texto da visita é livre, e às vezes traz nome e telefone de trabalhadores rurais. A administração é uma pessoa, meio período.

Recomende um modelo de acesso em uma página. Diga o que fica pior.
:::

::: solucao
Duas saídas são defensáveis.

**Privado por padrão, com aprendizado por outro caminho.** Visitas privadas, regra por região, cobertura de férias por grupo com data. A troca de experiência vai para um objeto separado, "lição de campo", escrito sem cooperativa e sem pessoa. Piora: alguém precisa escrever duas vezes, e isso costuma morrer sem um tempo reservado.

**Aberto, com o plano de plantio em objeto próprio.** As visitas ficam abertas; o que o contrato protege sai do texto e vai para um objeto que só a consultora e a chefia leem. Piora: o texto livre continua podendo trazer o segredo, e ninguém revisa milhares de visitas.

Critério, de 0 a 10. **Dois** por notar que texto livre fura qualquer permissão de campo. **Dois** por tratar férias com data de fim. **Dois** por separar o objetivo, aprender, do meio, abrir tudo. **Um** por caber em uma pessoa a meio período. **Um** pelo telefone dos trabalhadores: a finalidade e a base legal são conversa com quem cuida de proteção de dados, e [aula:lgpd] prepara essa conversa. **Um** por dizer como testar. **Um** por dizer o que piora sem disfarce. Perde dois quem propõe regra de restrição sem conferir se o objeto a aceita.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Incluir quem faz a revisão na lista muda o que os gestores decidem sobre as outras linhas?

**Método.** Monte uma revisão fictícia com 20 acessos, quatro deles indevidos. Sorteie 80 gestoras e gestores voluntários em dois grupos. Um recebe a lista em que a primeira linha é de quem a enviou, com uma proposta de corte. O outro recebe a mesma lista sem essa linha. Registre o plano de análise antes.

**Medida.** Quantos dos quatro acessos indevidos são retirados, quantos legítimos caem junto, e o tempo.

**Ameaças.** Decidir em um exercício não custa nada, e na empresa custa uma conversa. Quem se oferece pode se interessar pelo assunto. O efeito pode vir de haver uma linha a mais: um terceiro grupo, com uma linha qualquer no alto, separa as duas explicações.

# lembrar
## O que está firme e o que tem data
| Afirmação | Que apoio tem |
|---|---|
| tirar acesso exige cortar todos os motivos | prova, a partir da definição |
| somar partilhas nunca fecha | prova, sem regras de restrição |
| guardar por grupo barateia a mudança de equipe | conta em um modelo simples; o guia descreve o mesmo desenho |
| trocar a dona apaga partilhas manuais | documentação de Winter '27 |
| 67.0 muda o padrão do Apex | documentação da versão 68.0 |
| 44% e 2% de consertos inseguros | experimento com 20 pessoas, em servidores, por quem fez a ferramenta |
| chefia tende a certificar sem entender | entrevistas; ilustra, não mede |

Até onde lemos: das 14 obras desta aula, cinco foram lidas só no resumo. São a de 1976 sobre proteção, a de 1999 sobre hierarquias, a de 2005 sobre território, a de 2011 sobre negações indevidas e a tese da USP. Quando aparecem, o texto diz só o que o resumo diz.

## O debate: esconder por padrão tem um custo que ninguém fatura
::: debate Fechar mais, ou confiar mais?
O conselho desta aula é começar fechado. Ele tem um preço difícil de ver. Lujo Bauer, Scott Garriss e Michael Reiter trataram a regra que **nega** um acesso legítimo como erro de configuração, com tempo perdido de quem espera, e usaram o histórico de acessos para prever o que corrigir, sempre com o consentimento de quem administra. No sistema que estudaram, 43% das esperas teriam sido evitadas [@bauer2011]. Uma equipe de vendas em que ninguém vê o trabalho das outras repete visitas e erra duas vezes no mesmo cliente. O padrão privado se justifica quando existe um dano a evitar que você consegue nomear: um contrato, uma lei, uma pessoa exposta. Sem dano com nome, o aberto com registro de leitura pode ser a melhor resposta, e pede menos administração.
:::

## Perguntas em aberto
::: aberto Dá para explicar um acesso em uma frase?
As plataformas respondem "sim" ou "não" melhor do que "por quê". Um trabalho de 2023 mostrou ganho grande ao apresentar as direções possíveis de conserto e o efeito de cada uma [@shen2023, p. 1]. Falta saber se a mesma ideia ajuda gestores, que não são administradores, a decidir melhor, e não só mais depressa.
:::

::: aberto Quanto segredo passa por campos permitidos?
A dedução da margem pela comissão é um caso inventado. Medir isso em uma empresa pede listar os campos fechados e procurar, entre os abertos, combinações que os aproximem. É trabalho para fazer com autorização por escrito, sobre dados de teste.
:::

## O que faria esta aula mudar de conselho
Regra de restrição disponível para oportunidades; uma consulta oficial que some todos os caminhos e as restrições; prazo publicado para o recálculo; ou uma nova mudança no padrão do Apex. Os textos oficiais foram lidos em 30/12/2026, nas edições de Winter '27. Confira a cada edição.

## Cinco perguntas para a segunda-feira
1. O nome de quem faz a revisão está na lista?
2. Quais acessos amplos não têm data, e quem pediu cada um?
3. Que motivo de partilha ninguém da equipe reconhece?
4. O que uma pessoa perde quando a dona de um registro muda, e quem avisa?
5. Que campo fechado pode ser calculado a partir de dois abertos?
