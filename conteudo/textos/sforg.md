# ideia
## Dividir é uma escolha que se faz em cada andar
A primeira passada mostrou duas empresas na mesma tabela. O nome técnico disso é **multitenancy**, e quem aluga o espaço é o *tenant*, a **inquilina**. O nome é usado para coisas diferentes. Um grupo de pesquisa leu os artigos da área até 2012, juntou 43 definições e achou a maioria mal formulada ou presa a um andar só do sistema: uns falavam de máquina, outros de banco, outros de programa [@kabbedijk2015, p. 14]. A definição que propuseram serve em qualquer andar.

::: definicao Sistema com muitas inquilinas
Um sistema tem essa propriedade quando várias clientes dividem recursos dele sem perceber, para baixar o custo, e cada uma ainda consegue configurá-lo como se fosse só seu. (Paráfrase da definição de Kabbedijk e colegas [@kabbedijk2015, p. 17].)
:::

São três exigências juntas: **dividir**, **não perceber** e **configurar**. Tire a terceira e sobra um site com muitos usuários, em que todos veem as mesmas telas. Tire a primeira e sobra uma instalação por cliente. A norma americana que define nuvem põe a primeira na lista de características essenciais, com o nome de recursos agrupados [@nist800145, p. 2].

A pergunta útil passa a ser: *o que*, exatamente, está dividido? Dean Jacobs e Stefan Aulbach compararam três respostas para o banco de dados, em 2007 [@jacobs2007, p. 3-5].

| O que se divide | O que cada cliente tem só seu | O que fica melhor | O que piora |
|---|---|---|---|
| a máquina | um banco inteiro | separação forte; levar uma cliente embora é mover arquivos | pouca gente por servidor |
| o processo do banco | as suas tabelas | milhares por servidor | mudar estrutura vira comando no banco |
| a tabela | as suas linhas | quase sem teto de clientes | separação, estatística e mudança de endereço ficam por conta do programa |

A Salesforce está na última linha. Uma tese da Universidade Federal do Ceará sobre bancos de muitas inquilinas a usa como exemplo desse modelo, e lembra o preço: quanto mais se divide, mais uma cliente interfere na outra [@moreira2014, p. 20-21].

Repare em quem escreveu a tabela. Jacobs e Aulbach **não** recomendavam a terceira linha. Achavam que ela ia longe demais e apostavam na segunda [@jacobs2007, p. 5]. A empresa que eles próprios chamam de pioneira já tinha escolhido o contrário. Vamos voltar a essa discordância, porque ela não era teimosia de nenhum dos lados.

## A gaveta genérica é mais velha que a plataforma
Guardar o nome do campo como dado não nasceu com o CRM. Prontuários de pesquisa médica têm o mesmo problema: milhares de medidas possíveis, e cada paciente com poucas. A saída da área foi uma tabela de três colunas, *entidade, atributo, valor*. Um guia de 2007 resume a troca em uma frase que vale para esta aula: a parte dos dados fica modesta, e a parte dos **metadados** fica complexa [@dinu2007]. A dificuldade não some. Muda de tabela.

O comércio eletrônico chegou ao mesmo lugar por outro caminho. Em 2001, uma equipe da IBM contou o que viveu ao montar um mercado de peças eletrônicas de mais de mil fabricantes. Cada tipo de peça tinha os seus atributos, e tipos novos chegavam sempre. Guardar uma linha por valor deixou a estrutura livre. Em troca, escrever consulta virou um tormento, e eles criaram uma camada que mostrava às pessoas uma tabela comum [@agrawal2001].

É a mesma camada que você viu na linha 3 do código. Só que há dois desenhos parecidos, e convém não misturar:

| | Uma linha por valor | Uma linha por registro, com gavetas |
|---|---|---|
| Nome comum | tabela pivô, ou entidade-atributo-valor | tabela universal |
| Ler um registro de 20 campos | juntar 20 linhas | ler 1 linha |
| Campo vazio | não ocupa nada | ocupa pouco |
| Número de campos | sem teto | o número de gavetas |
| Na miniatura | não aparece | `mt_data` |

A plataforma descrita pela Salesforce usa os dois. Os registros ficam em gavetas. Os **índices** ficam em tabelas pivô, à parte [@weissman2008; @sfvolume, p. 9]. Daqui a pouco você vai ver por quê.

## O que está publicado e o que é miniatura
A descrição pública vem da própria empresa, em três épocas: a palestra do arquiteto-chefe em 2008 [@weissman2008], o artigo de 2009 em um congresso de bancos de dados [@weissman2009] e o texto do site para arquitetos, que lemos em 30/12/2026. Esse último fica fora da lista de obras, porque o site recusou a nossa conferência automática do endereço; quando usarmos algo que só ele conta, o texto diz. A história é a mesma nas três. Nenhuma é avaliação independente, e nenhuma traz medida que alguém de fora possa repetir.

| Afirmação | De onde vem |
|---|---|
| cada linha das tabelas comuns leva a identificação da organização | texto oficial |
| tabelas e índices são repartidos fisicamente por organização | texto oficial; a palestra diz repartição por *hash* |
| criar objeto ou campo grava metadado e não cria tabela | texto oficial |
| nomes `mt_objects`, `mt_fields`, `mt_data` | texto oficial, que chama a figura de simplificada |
| três gavetas, tipos em português, `org_mel` | invenção desta aula |
| quanto tempo uma consulta leva | ninguém publica; pergunte medindo |

Uma ressalva de alcance. O guia oficial de grandes volumes, na edição Winter '27, conta que a plataforma mantém tabelas separadas para campos **padrão** e campos **personalizados**, e que uma consulta com os dois tipos costuma exigir uma junção [@sfvolume, p. 7]. A nossa miniatura só tem o segundo tipo.

O que é de outra aula fica lá: quanto cada transação pode gastar, em [aula:sflimites]; quem vê o quê dentro de uma organização, em [aula:sfacesso]; como levar metadado do teste à produção, em [aula:sfambientes]. E a mesma ideia de dicionário em outro produto, com tabelas de verdade por baixo, está em [aula:protheusdic].

# imagine
## O que a arara ensina e o que ela esconde
A arara do teatro acerta em três coisas. A peça leva a etiqueta do grupo. O número do gancho só faz sentido com a lista na mão. E acrescentar um acessório é escrever em uma lista.

Ela esconde outras quatro.

- **Ninguém passa a mão na arara inteira.** No teatro, quem procura um chapéu olha todos os ganchos. Com milhões de peças, é preciso um caderno à parte que diga onde está cada uma. Esse caderno é o índice, e ele também precisa da etiqueta.
- **Os ganchos acabam.** A descrição oficial fala em um número de gavetas por linha, de `Value0` a `ValueN`. Um objeto não recebe campos para sempre. O teto do seu contrato está na documentação de limites: confira antes de prometer.
- **O outro grupo pode ocupar o corredor.** A peça dele está separada da sua, e mesmo assim você espera. Separar dados e separar desempenho são dois trabalhos.
- **Alguém decide o que se escreve na lista.** No teatro, cada grupo tem a sua. Quando dois grupos se juntam, a lista vira uma só, e a pergunta "o que é *chapéu*?" ganha dono. Essa é a cena da parte prática.

# preveja
## "Se o valor está certo, a comparação também está"
A gaveta guarda texto, e a primeira passada avisou para converter antes de ordenar. Filtrar tem o mesmo risco, e ele é pior: na ordenação, a linha errada aparece fora de lugar; no filtro, ela entra ou some em silêncio. Preveja o que cada consulta devolve quando Iara pede os apiários com **mais de 10 caixas**.

```sql rodar
CREATE TABLE mt_data (orgid VARCHAR, objid VARCHAR,
  guid INTEGER, name VARCHAR, value1 VARCHAR);
INSERT INTO mt_data VALUES
  ('org_mel', 'o1', 1, 'Norte', '40'),
  ('org_mel', 'o1', 2, 'Sul', '9'),
  ('org_mel', 'o1', 3, 'Serra', '100'),
  ('org_pedal', 'o2', 4, 'Bike 7', 'azul');
CREATE TABLE mt_indexes (orgid VARCHAR, objid VARCHAR,
  fieldnum INTEGER, guid INTEGER, numvalue DOUBLE);
INSERT INTO mt_indexes
  SELECT orgid, objid, 1, guid, CAST(value1 AS DOUBLE)
  FROM mt_data WHERE orgid = 'org_mel';

SELECT name, value1 AS caixas
FROM mt_data
WHERE orgid = 'org_mel' AND value1 > '10'
ORDER BY name;

SELECT d.name, d.value1 AS caixas
FROM mt_indexes AS i
JOIN mt_data AS d ON d.orgid = i.orgid AND d.guid = i.guid
WHERE i.orgid = 'org_mel' AND i.objid = 'o1'
  AND i.fieldnum = 1 AND i.numvalue > 10
ORDER BY d.name;
```

A primeira traz o Sul, que tem 9 caixas. Como texto, `9` vem depois de `10`. A segunda usa outra tabela, em que o mesmo valor foi copiado **já como número**. É assim que a plataforma se descreve: um índice comum sobre as gavetas não serviria, porque a mesma coluna guarda florada, aro e data. Então ela copia o valor, na hora da gravação, para uma tabela de índices que guarda também o tipo do dado [@sfvolume, p. 9].

Duas consequências práticas saem daí. Indexar um campo é gravar mais uma linha a cada mudança. E, por padrão, valor vazio fica fora do índice: o guia da edição Winter '27 diz que é preciso pedir ao suporte um índice que inclua os vazios [@sfvolume, p. 9]. Quem filtra por "campo em branco" em um objeto grande costuma descobrir isso tarde.

## "Identificador é identificador"
Cada registro da Salesforce tem um código de 15 caracteres em que `aBc` e `AbC` são **diferentes**. As interfaces de programa devolvem 18: os três últimos guardam quais letras eram maiúsculas, para sobreviver em sistemas que não distinguem uma da outra [@sfobjetos, p. 7]. O que acontece se alguém exporta com 15 e junta em uma ferramenta que ignora a diferença?

```sql rodar
CREATE TABLE conta (id VARCHAR, nome VARCHAR);
INSERT INTO conta VALUES
  ('001xx0000000aBc', 'Escola Jatobá'),
  ('001xx0000000AbC', 'Mercado Sol');
CREATE TABLE visita (conta_id VARCHAR, dia VARCHAR);
INSERT INTO visita VALUES ('001xx0000000aBc', '12/03');

SELECT v.dia, c.nome
FROM visita AS v JOIN conta AS c ON c.id = v.conta_id
ORDER BY c.nome;

SELECT v.dia, c.nome
FROM visita AS v
JOIN conta AS c ON lower(c.id) = lower(v.conta_id)
ORDER BY c.nome;
```

A visita da escola apareceu também no mercado. Uma linha virou duas, sem erro. O manual cita o Microsoft Access como exemplo de programa que confunde os dois códigos. Na prática, o defeito chega com cara de "cliente duplicado". O conserto é pedir 18 caracteres na origem. Os códigos do exemplo são inventados.

## "Criar um campo não custa nada"
Para a máquina, custa uma linha. Para as pessoas, custa uma explicação que alguém vai ter de dar por anos: o que o campo quer dizer, quem preenche, quem pode mudar. A plataforma tirou o preço que freava os pedidos, que era esperar a equipe do banco. Quando o freio técnico some, sobra o combinado. Se ele não existir, o objeto Conta chega a 400 campos, e três deles se chamam "Ativo".

# rodar
## O teste do vizinho que muda
Como **provar** que uma consulta não mostra dado alheio? Olhar o resultado ajuda pouco: o vazamento pode estar em uma linha que hoje não existe. Há uma pergunta melhor, emprestada da área de segurança: *se o vizinho mudar tudo o que é dele, a minha resposta muda?*

::: definicao Não interferência, nesta aula
Seja $T$ o conteúdo das tabelas comuns e $T_o$ a parte com a etiqueta da organização $o$. Uma consulta $q$, feita em nome de $o$, **não sofre interferência** quando, para quaisquer $T$ e $T'$ com $T_o = T'_o$, vale $q(T) = q(T')$.
:::

::: teorema Passar pela porta garante
Se $q$ só lê as tabelas através do filtro $\sigma_o$, que devolve as linhas com a etiqueta $o$, então $q$ não sofre interferência.
:::

::: demonstracao
Por hipótese, existe uma função $g$ com $q(T) = g(\sigma_o(T))$ para todo $T$. Se $T_o = T'_o$, então $\sigma_o(T) = \sigma_o(T')$. Logo $q(T) = g(\sigma_o(T)) = g(\sigma_o(T')) = q(T')$.
:::

A prova é curta, e o valor dela está na hipótese: **toda** leitura passa pelo filtro, a dos dados e a dos metadados. É isso que a visão `dados_da_org`, da primeira passada, tentava garantir. A definição também vira teste. Mantenha os meus dados, sorteie os do vizinho duas vezes e compare as respostas.

```python rodar
import random

CAMPOS = [("A", "o1", 0, "florada"), ("B", "o1", 0, "aro")]


def certa(dados, eu):
    return sorted(
        (nome, v)
        for org, obj, campo, nome in CAMPOS
        for o, ob, v in dados
        if o == org == eu and ob == obj
    )


def sem_dono_no_dado(dados, eu):
    return sorted(
        (nome, v)
        for org, obj, campo, nome in CAMPOS
        for o, ob, v in dados
        if org == eu and ob == obj
    )


def sem_dono_no_metadado(dados, eu):
    return sorted(
        (nome, v) for org, obj, campo, nome in CAMPOS for o, ob, v in dados if o == eu and ob == obj
    )


def base(sorte, org, n):
    return [(org, "o1", sorte.randint(1, 9)) for _ in range(n)]


def vaza(consulta, rodadas=200):
    sorte = random.Random(7)
    for _ in range(rodadas):
        meu = base(sorte, "A", 3)
        x = consulta(meu + base(sorte, "B", 2), "A")
        y = consulta(meu + base(sorte, "B", 4), "A")
        if x != y:
            return "vaza"
    return "nada mudou"


for f in (certa, sem_dono_no_dado, sem_dono_no_metadado):
    print(f"{f.__name__:22} {vaza(f)}")
print(sem_dono_no_metadado([("A", "o1", 5)], "A"))
```

A segunda função esqueceu a organização no **dado**, e o teste a pegou. A terceira esqueceu a organização no **metadado**, e passou. A última linha mostra que ela está errada: um valor só, `5`, saiu com dois nomes, a florada da cooperativa e o aro da locadora.

Por que o teste não viu? Porque ele variou os dados do vizinho e deixou a lista de campos parada. A definição fala de todas as tabelas comuns, e o teste cobriu uma. Há um segundo motivo, mais traiçoeiro: o defeito só aparece porque os dois objetos do exemplo têm o mesmo código, `o1`. Com códigos diferentes, a consulta errada acerta. Um exercício no fim pede o teste que falta.

```svg alt="Dois mundos com os mesmos dados meus, 40, 9 e 100, e dados do vizinho diferentes; nos dois a resposta é 40 e 100" legenda="O bloco amarelo é o mesmo dos dois lados. O azul muda por inteiro. Se as respostas verdes fossem diferentes, haveria vazamento."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="100" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">mundo 1</text><rect x="10" y="36" width="180" height="58" rx="8" fill="#3d3410" stroke="#facc15" stroke-width="2"/><text x="100" y="60" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">meus dados</text><text x="100" y="82" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">40, 9, 100</text><rect x="10" y="104" width="180" height="58" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 4"/><text x="100" y="128" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">dados do vizinho</text><text x="100" y="150" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">26, 29</text><path d="M100 164V188" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M94 186h12l-6 9z" fill="#94a3b8"/><rect x="10" y="198" width="180" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="100" y="223" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">resposta: 40, 100</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M100 164V190"/></circle><text x="300" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">mundo 2</text><rect x="210" y="36" width="180" height="58" rx="8" fill="#3d3410" stroke="#facc15" stroke-width="2"/><text x="300" y="60" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">meus dados</text><text x="300" y="82" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">40, 9, 100</text><rect x="210" y="104" width="180" height="58" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 4"/><text x="300" y="128" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">dados do vizinho</text><text x="300" y="150" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">7, 1, 8, 3</text><path d="M300 164V188" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M294 186h12l-6 9z" fill="#94a3b8"/><rect x="210" y="198" width="180" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="300" y="223" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">resposta: 40, 100</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M300 164V190"/></circle><text x="200" y="264" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">iguais: o vizinho não interfere</text></svg>
```

::: limite O que esse teste não prova
Ele procura diferença na **resposta**. Não vê diferença no tempo, na mensagem de erro nem no que foi parar em um registro de depuração. E sorteio encontra defeito, sem nunca garantir que não há.
:::

## A chave única que fala demais
A mensagem de erro merece um caso só dela. A plataforma aceita campo que não se repete, como um CNPJ. A gaveta é de todos, então a garantia também mora em uma tabela à parte, com uma chave de verdade do banco [@weissman2008]. Alguém monta a miniatura e esquece a organização na chave:

```sql rodar falha
CREATE TABLE mt_unique (orgid VARCHAR, objid VARCHAR,
  fieldnum INTEGER, chave VARCHAR,
  PRIMARY KEY (fieldnum, chave));
INSERT INTO mt_unique VALUES ('org_pedal', 'o2', 0, 'ipe');
INSERT INTO mt_unique VALUES ('org_mel', 'o1', 0, 'ipe');
```

A cooperativa tentou gravar o código `ipe`, que para ela é novo, e recebeu uma recusa. A mensagem conta que **outra empresa** já usa aquele código. Ninguém leu dado alheio, e mesmo assim a informação passou. Quem testa uma lista de CNPJs descobre quais são clientes da vizinha.

```sql rodar
CREATE TABLE mt_unique (orgid VARCHAR, objid VARCHAR,
  fieldnum INTEGER, chave VARCHAR,
  PRIMARY KEY (orgid, objid, fieldnum, chave));
INSERT INTO mt_unique VALUES ('org_pedal', 'o2', 0, 'ipe');
INSERT INTO mt_unique VALUES ('org_mel', 'o1', 0, 'ipe');
SELECT orgid, chave FROM mt_unique ORDER BY orgid;
```

Isso não é raridade de miniatura. O manual do PostgreSQL 19 avisa, sobre a segurança por linha dele: chave única, chave primária e chave estrangeira **não** obedecem ao filtro, de propósito, e podem abrir um "canal encoberto" [@pgrls]. O mesmo capítulo traz outra surpresa: quem é dono da tabela normalmente não passa pelo filtro, a menos que se mande forçar. Confira com que usuário a sua aplicação entra no banco. Se você construir o seu próprio sistema de muitas inquilinas, essas duas frases valem uma tarde de teste.

# linhas
## Linha 1: quando escrever na lista não resolve
Criar um campo vazio é acrescentar uma linha. E mudar o tipo de um campo que já tem dado? A palestra de 2008 já citava a troca de gaveta nesse caso [@weissman2008]. O texto do site para arquitetos dá o passo a passo, com uma lista de opções que vira texto: a plataforma reserva uma **gaveta nova**, copia os valores e só então faz o metadado apontar para ela. Durante a cópia, as pessoas continuam lendo.

Você conhece esse desenho de [aula:expandir]: criar ao lado, copiar, virar a chave. A diferença é o tamanho da virada. Em um banco comum, ela mexe em programas. Aqui, é a troca de um número em `fieldnum`. O texto não conta o que ocorre com quem **grava** durante a cópia. Há duas saídas conhecidas, gravar nas duas gavetas ou repassar as mudanças no fim, e não sabemos qual é usada.

A troca protege a plataforma, e não os seus números. Uma integração que esperava um código da lista e passou a receber texto livre vai quebrar do mesmo jeito. Metadado muda em minutos; quem lê o campo, não.

## Linha 4: uma tabela só, e as suas linhas em todo lugar
A linha 4 lê `mt_data`, que é de todas. Jacobs e Aulbach apontaram o problema: com os dados misturados, as linhas de uma cliente se espalham por muitas páginas do disco [@jacobs2007, p. 4]. Dá para calcular quantas.

Um banco lê **páginas**, blocos com dezenas de linhas. Suponha $P$ páginas e uma cliente com $n$ registros, cada um caindo em uma página ao acaso.

::: teorema Páginas visitadas quando as linhas estão espalhadas
Se cada um dos $n$ registros cai em uma de $P$ páginas, com igual chance e sem depender dos outros, o número esperado de páginas diferentes é $P\left(1 - \left(1 - \frac{1}{P}\right)^n\right)$.
:::

::: demonstracao
Fixe uma página. Um registro não cai nela com probabilidade $1 - \frac{1}{P}$. Os $n$ registros são independentes, então nenhum cai nela com probabilidade $\left(1 - \frac{1}{P}\right)^n$. A página é visitada no caso contrário. Seja $X_i$ igual a 1 se a página $i$ é visitada e 0 se não é. O total visitado é $X_1 + \dots + X_P$, e a média de uma soma é a soma das médias, mesmo quando as parcelas dependem umas das outras. São $P$ parcelas iguais.
:::

Com as linhas **juntas**, seriam $n$ dividido pelo que cabe em uma página, arredondado para cima. O programa compara os dois casos com 1 milhão de registros em 10 mil páginas, e confere a fórmula com sorteio.

```python rodar
import random


def espalhada(n, paginas):
    return paginas * (1 - (1 - 1 / paginas) ** n)


def sorteio(n, paginas, vezes=30):
    sorte = random.Random(3)
    soma = 0
    for _ in range(vezes):
        lidas = {sorte.randrange(paginas) for _ in range(n)}
        soma += len(lidas)
    return soma / vezes


PAGINAS, POR_PAGINA = 10_000, 100
print("registros  juntos  espalhados  no sorteio")
for n in (50, 500, 5_000):
    juntos = -(-n // POR_PAGINA)
    print(f"{n:9} {juntos:7} {espalhada(n, PAGINAS):11.0f} {sorteio(n, PAGINAS):11.0f}")
```

A cliente com 500 registros lê 488 páginas em vez de 5. É quase cem vezes mais trabalho para a mesma resposta, e ela não fez nada de errado: só é pequena em uma tabela grande.

```svg alt="Duas grades de 48 páginas; na de cima, 11 páginas têm um ponto cada; na de baixo, os 11 pontos cabem em 2 páginas" legenda="Cada quadrado é uma página do disco, e cada ponto, um registro da cliente. Conte os quadrados amarelos: é o que o banco precisa ler. Exemplo desenhado, com páginas de 6 registros."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">espalhadas: 11 páginas</text><rect x="8.0" y="34" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="40.3" y="34" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="54.3" cy="45" r="3" fill="#facc15"/><rect x="72.6" y="34" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="104.9" y="34" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="118.9" cy="45" r="3" fill="#facc15"/><rect x="137.2" y="34" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="169.5" y="34" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="201.8" y="34" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="234.1" y="34" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="266.4" y="34" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="298.7" y="34" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="331.0" y="34" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="345.0" cy="45" r="3" fill="#facc15"/><rect x="363.3" y="34" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="8.0" y="60" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="40.3" y="60" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="72.6" y="60" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="104.9" y="60" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="118.9" cy="71" r="3" fill="#facc15"/><rect x="137.2" y="60" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="151.2" cy="71" r="3" fill="#facc15"/><rect x="169.5" y="60" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="201.8" y="60" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="234.1" y="60" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="266.4" y="60" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="298.7" y="60" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="331.0" y="60" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="345.0" cy="71" r="3" fill="#facc15"/><rect x="363.3" y="60" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="8.0" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="40.3" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="72.6" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="104.9" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="137.2" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="169.5" y="86" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="183.5" cy="97" r="3" fill="#facc15"/><rect x="201.8" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="234.1" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="266.4" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="298.7" y="86" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="312.7" cy="97" r="3" fill="#facc15"/><rect x="331.0" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="363.3" y="86" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="8.0" y="112" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="40.3" y="112" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="72.6" y="112" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="104.9" y="112" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="118.9" cy="123" r="3" fill="#facc15"/><rect x="137.2" y="112" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="169.5" y="112" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="183.5" cy="123" r="3" fill="#facc15"/><rect x="201.8" y="112" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="234.1" y="112" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="266.4" y="112" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="280.4" cy="123" r="3" fill="#facc15"/><rect x="298.7" y="112" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="331.0" y="112" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="363.3" y="112" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><text x="200" y="170" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">juntas: 2 páginas</text><rect x="8.0" y="180" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="14.0" cy="187" r="3" fill="#facc15"/><circle cx="22.0" cy="187" r="3" fill="#facc15"/><circle cx="30.0" cy="187" r="3" fill="#facc15"/><circle cx="14.0" cy="195" r="3" fill="#facc15"/><circle cx="22.0" cy="195" r="3" fill="#facc15"/><circle cx="30.0" cy="195" r="3" fill="#facc15"/><rect x="40.3" y="180" width="28" height="22" rx="3" fill="#3d3410" stroke="#facc15" stroke-width="2"/><circle cx="46.3" cy="187" r="3" fill="#facc15"/><circle cx="54.3" cy="187" r="3" fill="#facc15"/><circle cx="62.3" cy="187" r="3" fill="#facc15"/><circle cx="46.3" cy="195" r="3" fill="#facc15"/><circle cx="54.3" cy="195" r="3" fill="#facc15"/><rect x="72.6" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="104.9" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="137.2" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="169.5" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="201.8" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="234.1" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="266.4" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="298.7" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="331.0" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="363.3" y="180" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="8.0" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="40.3" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="72.6" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="104.9" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="137.2" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="169.5" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="201.8" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="234.1" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="266.4" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="298.7" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="331.0" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="363.3" y="206" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="8.0" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="40.3" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="72.6" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="104.9" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="137.2" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="169.5" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="201.8" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="234.1" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="266.4" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="298.7" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="331.0" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="363.3" y="232" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="8.0" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="40.3" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="72.6" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="104.9" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="137.2" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="169.5" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="201.8" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="234.1" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="266.4" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="298.7" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="331.0" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><rect x="363.3" y="258" width="28" height="22" rx="3" fill="#17202c" stroke="#475569" stroke-width="1"/><text x="200" y="302" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">11 registros da mesma cliente</text></svg>
```

A resposta da plataforma está na palestra de 2008 e no texto atual: tudo é repartido por organização, e uma consulta olha só a parte que lhe cabe [@weissman2008; @sfvolume, p. 2]. A coluna `orgid` deixa de ser um filtro a mais e vira o **endereço**. A hipótese do sorteio é a pior possível: na vida real, uma carga grande grava muitas linhas vizinhas. O sentido da comparação não muda.

## Linha 5: a média de todas não descreve nenhuma
Para escolher entre usar um índice e ler tudo, um banco consulta estatísticas: quantas linhas têm `aberto`? [aula:indice] mostra essa decisão. Jacobs e Aulbach chamaram o que vem a seguir de maior problema da tabela dividida: as estatísticas somam clientes que não se parecem [@jacobs2007, p. 5].

```sql rodar
CREATE TABLE casos AS
SELECT CASE WHEN i < 900000 THEN 'grande'
            ELSE 'pequena' END AS orgid,
       CASE WHEN i < 900000 AND i % 100 = 0 THEN 'aberto'
            WHEN i >= 900000 AND i % 10 < 6 THEN 'aberto'
            ELSE 'fechado' END AS situacao
FROM range(1000000) AS t(i);

SELECT 'todas juntas' AS quem,
       round(100 * avg((situacao = 'aberto')::INT), 1) AS pct
FROM casos
UNION ALL
SELECT orgid, round(100 * avg((situacao = 'aberto')::INT), 1)
FROM casos GROUP BY orgid
ORDER BY quem;
```

Na soma, 6,9% dos casos estão abertos. Na cliente grande, 1%. Na pequena, 60%. O guia Winter '27 publica quando um índice personalizado é considerado: se o filtro encontra menos de 10% do primeiro milhão de registros, mais 5% do que passar disso [@sfvolume, p. 10]. Aplique a regra por cliente:

- **grande**: 900 mil registros, teto de 90 mil. O filtro acha 9 mil. O índice serve.
- **pequena**: 100 mil registros, teto de 10 mil. O filtro acha 60 mil. Melhor ler tudo.
- **pela média**, 6,9% ficaria abaixo de 10% nas duas, e a pequena ganharia o plano errado.

Por isso a plataforma guarda estatísticas próprias, por organização, por objeto e até por usuário, e faz uma consulta prévia antes de montar a definitiva [@weissman2008]. O detalhe que pega equipes de surpresa está na página ao lado: essa contagem roda **à noite** [@sfvolume, p. 6]. Depois de uma carga grande, as consultas do mesmo dia usam o retrato de ontem. A conta para um objeto maior, com 5 milhões de registros: 100 mil do primeiro milhão mais 5% de 4 milhões, ou 300 mil no total, o mesmo número do exemplo do guia.

## Linha 6: o que você controla, e o que vira pedido
O guia é direto em uma coisa que frustra quem vem de banco de dados: a cliente não escreve o SQL que roda por baixo, e as técnicas de ajuste habituais podem não ter o efeito esperado [@sfvolume, p. 3].

| Em um banco seu | Na plataforma, edição Winter '27 |
|---|---|
| criar índice | código externo (`External ID`) cria um; outros, por pedido ao suporte ou por arquivo de metadados |
| índice de duas colunas | recurso especial, com as mesmas restrições |
| tabela resumida para relatório | "tabela magra", criada pelo suporte; mudou o relatório, novo pedido |
| reescrever o SQL lento | não: ele é gerado pelo sistema |

Fonte: [@sfvolume, p. 3, 7-11]. Ponha esses pedidos no cronograma. Um relatório que depende do suporte não fica pronto na sexta-feira porque alguém trabalhou no fim de semana.

# quebre
## Cinco moldes medidos no mesmo dia
Dois anos depois do texto de 2007, o grupo de Munique, agora com um dos autores na SAP, mediu cinco jeitos de guardar campos por cliente. A bancada imitava um CRM, e o tamanho das clientes seguia números publicados pela própria Salesforce [@aulbach2009, p. 882].

| Molde | O que mediram |
|---|---|
| tabelas próprias por cliente | foi a referência; com 195 clientes, uma mudança em 5 tabelas virou 975 comandos |
| extensões em tabela à parte | leitura larga mais lenta, por causa da junção; relatório estreito mais rápido |
| colunas esparsas em tabela comum | igual ou melhor que a referência na maioria dos casos; teto perto de 400 clientes |
| campos extras em XML | leitura pior, na proporção do número de campos |
| tabela pivô no HBase | de uma a duas ordens de grandeza pior que as colunas esparsas |

Fontes: [@aulbach2009, p. 885-887]. O caso que mais ensina é o de encurtar um campo de texto. Nas tabelas próprias, levou cerca de 9 minutos com queda moderada. Na tabela comum, foram 2 minutos em que o sistema quase parou [@aulbach2009, p. 885-886]. O texto prefere a queda longa e rasa à curta e funda. Quem atende o telefone provavelmente concorda.

A conclusão deles foi que o banco ideal para esse uso ainda não existia, e que as empresas que guardavam a estrutura por conta própria acabavam **reescrevendo um banco por fora**: índice, estatística, otimizador [@aulbach2009, p. 882, 887]. Leia de novo a lista do que a Salesforce diz ter construído. É a mesma.

::: limite O que esse estudo permite dizer
As versões são de 2008 e 2009, o HBase era novo e rodou em uma máquina só, e os autores avisam que nada ali foi ajustado para esse uso. Um deles trabalhava na SAP, concorrente da Salesforce. Eles não mediram a Salesforce. O valor hoje está nas **razões** das diferenças, e não nos milissegundos.
:::

## Dois estudos sérios, duas conclusões contrárias
A equipe da IBM, em 2001, viu a tabela de uma linha por valor **ganhar** da tabela larga. O grupo de Munique, em 2009, viu a versão pivô **perder** feio. Quem errou?

::: debate Por que a mesma ideia ganhou e perdeu
Em 2001, as tabelas de teste chegavam a mil colunas, com 5% ou 10% dos valores preenchidos, e as consultas pediam poucas colunas. A tabela larga carregava a linha inteira para usar duas [@agrawal2001]. Em 2009, a bancada abria **a ficha completa** de um cliente, 1, 50 ou mil por vez, como faz uma tela de CRM. A pivô precisava remontar a linha a partir de pedaços, e parte da junção ainda rodava fora do banco [@aulbach2009, p. 882, 887]. Os dois resultados cabem na mesma frase: guardar por valor ajuda quem lê **poucos campos de muitos registros** e atrapalha quem lê **todos os campos de poucos**. O arranjo que a Salesforce descreve, linha inteira nas gavetas e pivô só para procurar, fica com a metade boa de cada um. Essa síntese é da aula.
:::

## O vizinho não leu os seus dados, e mesmo assim atrasou você
Separação de dados e separação de desempenho falham de modos diferentes. Uma equipe da Microsoft que estudou bancos alugados argumenta que **prioridade** não resolve: ela só diz quem passa na frente, e o que sobra para você continua dependendo de quem mais está ali. **Limite máximo** também não: ele segura o vizinho sem prometer nada a você. O que protege é uma reserva mínima, com medição que mostre se foi cumprida [@das2013, p. 37].

A Salesforce descreve limites máximos de processamento, memória e número de operações [@weissman2008]. Pela régua do parágrafo acima, isso protege a **plataforma** contra você, e protege você de forma indireta. O texto público não fala de reserva mínima por organização. Não quer dizer que ela não exista. Quer dizer que a pergunta cabe no contrato: *o que vocês garantem quando o vizinho exagera, e como eu fico sabendo?*

## "É isolado" é uma frase com prazo
Toda a separação descrita aqui é aplicada pelo programa da plataforma. O mapeamento de 2015 já registrava a preocupação e pedia, como pesquisa futura, testes que mostrassem o isolamento funcionando [@kabbedijk2015, p. 20]. Do lado de quem compra, sobram quatro pedidos razoáveis: relatório de auditoria independente e o período que cobre; o que está fora do escopo dele; em quanto tempo avisam se um dado seu aparecer para outra cliente; e o que acontece com cópias de segurança quando você sai. Quem avalia se a resposta serve é a área de segurança com o jurídico.

Há ainda um caminho que não precisa de falha nenhuma da plataforma: o relatório exportado para a máquina de alguém, ou o usuário de integração que enxerga tudo. A parede entre organizações não protege de quem já está dentro.

# agora
## Uma organização ou duas: três perguntas antes do preço
A primeira passada juntou a cooperativa e a fábrica em uma organização. Aqui está o raciocínio que sustenta, ou derruba, essa escolha.

Jeanne Ross, Peter Weill e David Robertson propõem duas perguntas sobre qualquer grupo de empresas: uma área **depende dos dados** da outra para completar o próprio trabalho? E o grupo ganha alguma coisa se as áreas **trabalharem do mesmo jeito**? As respostas são independentes, e por isso formam quatro casos [@ross2006, p. 29-30]. Flor de Cacto e Chapada dividem 300 clientes, então a primeira resposta é sim. Vender mel de safra e vender sabonete todo mês são ofícios diferentes, então a segunda é não. O livro chama essa combinação de **coordenação**: dado comum, processo próprio.

Isso muda o trabalho das seis semanas. Não é preciso unir dois conjuntos de campos inteiros. É preciso unir **a cliente**, e deixar cada equipe com o seu jeito de vender. O livro é de consultoria acadêmica, com casos de grandes empresas, e os quadrantes são uma lente, não uma medida. Uma pesquisa com 111 fábricas aponta na mesma direção: sistemas integrados ajudam mais onde a dependência entre as unidades é alta e a diferença entre elas é baixa [@gattiker2005]. Lemos o resumo, e o assunto era ERP.

A terceira pergunta é da aula: **qual a chance de você ter de separar de novo?** Escreva em dinheiro. Seja $U$ o custo de unir, $S$ o de separar um dia, $q$ a chance de isso acontecer em $T$ meses, $I$ o custo da integração e $m$ o gasto mensal a mais com duas organizações. Uma organização só compensa quando

$$ U + qS < I + mT $$

Com os números inventados da primeira passada, $I$ é 45 mil e $m$ é 13,6 menos 12, ou 1,6 mil. Em 24 meses, o lado direito dá $45 + 1{,}6 \times 24 = 83{,}4$ mil. Suponha 25% de chance de a fábrica ser vendida e 120 mil para separar: $qS$ é 30 mil. Sobram 53,4 mil para as seis semanas, ou 8,9 mil por semana. Se a consultoria cobra 12 mil, a conta virou, e a decisão da primeira passada precisa de outro argumento. O argumento existe, e é o cadastro único. Só que agora ele tem preço.

Em um guia do site para arquitetos, lido em 30/12/2026, a própria Salesforce reconhece que grupos ficam com várias organizações por compras, regiões, separação de funções ou história, e recomenda reduzir o número de instâncias do produto de dados que as une. É conselho de quem vende o produto. O critério é bom; confira o preço.

## Quem fica com o nome "Ativo"
Terceira semana da união. Na sala, cinco pessoas. **Iara** vende o mel. **Otto** administra há seis anos a organização da Chapada e criou quase tudo o que há nela. **Zuleica** dirige as vendas das duas. **Renata** é da consultoria. **Noa** cuida da arquitetura.

Renata projeta uma linha da planilha: `Ativo__c`, existe nas duas, tipo igual, "unir".

"É o mesmo campo", ela diz. "Dá para fechar hoje."

Otto pergunta o que ele quer dizer na cooperativa. Iara responde sem pensar: comprou no último ano. "A safra é anual." Otto balança a cabeça: na fábrica, é quem comprou nos últimos 90 dias. "Quem passa disso está usando o sabonete de outro."

Zuleica quer decidir: "Noventa dias para todo mundo. O conselho me pediu um número só."

Noa pede dez minutos e roda as duas regras em oito clientes. As colunas são os dias desde a última compra de cada produto.

```sql rodar
CREATE TABLE cliente (nome VARCHAR, mel INTEGER, sabao INTEGER);
INSERT INTO cliente VALUES
  ('Empório Lua', 210, 40), ('Mercado Sol', 330, NULL),
  ('Pousada Ipê', 95, 95), ('Feira Livre', 400, 20),
  ('Casa Verde', NULL, 88), ('Bistrô Mar', 300, 120),
  ('Padaria Rosa', 15, 370), ('Loja Trevo', NULL, 180);

SELECT nome, mel, sabao,
       coalesce(mel <= 365, false) AS ativo_mel,
       coalesce(sabao <= 90, false) AS ativo_sabao
FROM cliente ORDER BY nome;

SELECT count(*) FILTER (WHERE mel <= 365) AS regra_mel,
       count(*) FILTER (WHERE sabao <= 90) AS regra_sabao,
       count(*) FILTER (WHERE least(mel, sabao) <= 90)
         AS noventa_dias_em_tudo
FROM cliente;
```

São 5 ativas por uma regra, 3 pela outra, e 4 se valerem os 90 dias para qualquer produto. As duas regras concordam em **duas** clientes: o Empório, ativo nas duas, e a Loja Trevo, em nenhuma. Nas outras seis, a mesma palavra dá respostas opostas.

```svg alt="Dois conjuntos que se cruzam: quatro clientes só pela regra do mel, duas só pela do sabonete, uma nas duas e uma fora" legenda="Quem está no meio ou fora recebe a mesma resposta das duas regras. As outras seis mudam de situação conforme a regra escolhida."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><ellipse cx="142" cy="130" rx="130" ry="92" fill="#facc15" fill-opacity="0.13" stroke="#facc15" stroke-width="2.5"/><ellipse cx="266" cy="130" rx="122" ry="92" fill="#6aaeff" fill-opacity="0.13" stroke="#6aaeff" stroke-width="2.5"/><text x="112" y="26" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">mel: 12 meses</text><text x="290" y="26" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">sabonete: 90 dias</text><text x="78" y="94" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Mercado Sol</text><text x="78" y="120" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Pousada Ipê</text><text x="78" y="146" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Bistrô Mar</text><text x="78" y="172" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Padaria Rosa</text><text x="328" y="120" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Casa Verde</text><text x="328" y="146" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Feira Livre</text><text x="207" y="126" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">Empório</text><text x="207" y="146" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">Lua</text><text x="200" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">fora das duas: Loja Trevo</text></svg>
```

Aí alguém lembra o que a palavra dispara. Na Chapada, cliente inativa recebe 15% de desconto para voltar. Com os 90 dias valendo para todo mundo, o Mercado Sol, a Pousada Ipê e o Bistrô Mar, que compram mel uma vez por ano e estão em dia, ganhariam desconto por um atraso que não existe.

**O que cada um defende.** Zuleica precisa de um número que o conselho entenda, e a pressa dela é real. Renata tem contrato de seis semanas, e cada campo discutido por uma hora ameaça a data que ela assinou. Iara e Otto protegem uma definição que funciona. E Otto protege outra coisa, que ninguém disse: até ontem, ele criava um campo em dez minutos. A partir de agora, vai pedir.

**O que decidiram.** Ninguém ficou com o nome. `Ativo__c` deixou de existir, e entraram dois campos com nome comprido: `Comprou_mel_12_meses__c`, da Iara, e `Comprou_sabonete_90_dias__c`, do Otto. O conselho recebeu outra medida, "clientes que compraram das duas no último ano", que era a razão da compra da fábrica. Campo de cada produto, a equipe dona cria sozinha. Campo da cliente comum precisa das duas assinaturas, com resposta em dois dias úteis.

**O que isso custou.** Todos os relatórios que usavam `Ativo__c` pararam e foram refeitos: quatro dias. Zuleica voltou ao conselho sem o número que tinha prometido. Renata perdeu a folga. E Otto ganhou uma regra justa e continua com menos liberdade do que tinha. Dizer isso a ele é melhor do que elogiar a "nova governança".

Havia outra resposta defensável: manter `Ativo__c` com a regra do mel e avisar a fábrica. Sai em um dia e serve ao conselho. Em troca, a campanha de sabonete chega tarde: a cliente que sumiu em março só aparece como inativa no ano seguinte. Com o caixa apertado e uma equipe só, pode ser a melhor.

### O que um caso parecido mostrou
Paul van Fenema e dois colegas acompanharam uma fabricante de equipamentos que trocou sistemas locais por um código único em Singapura, Malásia e outros lugares. Fizeram 16 entrevistas com 12 pessoas [@vanfenema2007, p. 588]. Antes, cada unidade mudava o que queria. Depois, todo pedido passou a ir a um comitê, porque uma mudança em um lugar mexia nos outros [@vanfenema2007, p. 591]. Um relatório que saía em meio dia passou a levar, às vezes, uma semana [@vanfenema2007, p. 593]. Otto reconheceria a cena.

O estudo achou também o que o medo não deixa ver: com um sistema só, pessoas da mesma função em países diferentes passaram a se ajudar sem pedir licença ao chefe [@vanfenema2007, p. 593]. É um caso, de um ERP, e quem mais falou foi gente de TI e usuárias escolhidas para o projeto. Quem perdeu espaço pode ter ficado fora da amostra.

**Um degrau acima.** Quem dirige as duas empresas leria a cena por outro ângulo. O conselho pediu "um número só", e a consultoria foi contratada por "uma organização só". As duas metas se cumprem sem que ninguém combine o que é uma cliente ativa. Foi a direção que transformou um acordo de negócio em item de planilha, com prazo de um dia. O remédio também é dela: pôr no contrato da união a lista das palavras a acordar, com nome de quem decide cada uma, **antes** da lista de campos a mover. [aula:glossario3] mostra como escrever essa lista, e [aula:mestreerp] continua a conversa quando o segundo sistema é o ERP.

::: exercicio A mensagem para Otto
Você é Noa. Escreva a Otto até seis frases depois da reunião. Ele precisa saber o que perdeu, o que continua dele e como discordar.
:::

::: solucao
*Otto, você perdeu uma coisa hoje, e quero escrever isso com clareza: campo da cliente comum agora precisa da Iara. Os campos do sabonete continuam seus, sem pedir a ninguém. O seu prazo de 90 dias ficou, com nome próprio, porque a campanha depende dele. Se um pedido seu passar de dois dias úteis sem resposta, ele vale como aprovado, e o atraso é meu. Em 30 dias eu conto quantos pedidos esperaram e trago o número para você antes de levar à Zuleica. O que ficou errado que eu não vi?*

Um ponto para cada item: diz a perda sem enfeite; diz o que continua dele; dá um prazo que obriga quem escreve; traz uma medida com data; termina com pergunta que ele pode responder com um "não". Zero para mensagem que agradece a "parceria" e não cita a perda.
:::

## Exercícios
::: exercicio 1. A lista de cada um
A Pedal cria `Freio__c` na gaveta 3. A cooperativa já usa a gaveta 3 para `Altitude__c`. Há conflito? E se a própria Pedal tentar pôr `Marca__c` do **mesmo objeto** na gaveta 3?
:::

::: solucao
No primeiro caso, não. A gaveta é da linha, e a linha é de uma organização; cada lista explica a sua. No segundo, sim: dois campos do mesmo objeto na mesma gaveta fariam um apagar o outro. A palestra oficial mostra uma gaveta servindo a campos de objetos diferentes [@weissman2008], e o texto para arquitetos completa: dois campos do mesmo objeto nunca dividem uma. Em banco, seria uma chave única em `(orgid, objid, fieldnum)` de `mt_fields`.
:::

::: exercicio 2. O índice vai ser usado?
Um objeto tem 3 milhões de registros. Um campo personalizado e indexado, `Prioridade__c`, vale "alta" em 180 mil. Pela regra da edição Winter '27, o índice é considerado? E se os 180 mil estiverem em um objeto de 1,5 milhão?
:::

::: solucao
Teto com 3 milhões: 10% do primeiro milhão, 100 mil, mais 5% de 2 milhões, 100 mil. São 200 mil, e 180 mil fica abaixo: pode ser usado. Com 1,5 milhão: 100 mil mais 25 mil, ou 125 mil. Já 180 mil passa do teto, e só esse índice é descartado. O mesmo número de linhas muda de resposta porque a regra é de **proporção**.
:::

::: exercicio 3. O teste que faltou
O programa do teste do vizinho deixou passar a consulta que esqueceu a organização no metadado. Escreva o teste que a pega. Depois mostre que ele falha se os códigos de objeto nunca se repetem.
:::

::: solucao
É preciso variar também a **lista de campos** do vizinho, e fazer o objeto dele ter o mesmo código do meu.

```python rodar
import random


def sem_dono_no_metadado(campos, dados, eu):
    return sorted(
        (nome, v) for org, obj, nome in campos for o, ob, v in dados if o == eu and ob == obj
    )


def certa(campos, dados, eu):
    return sorted(
        (nome, v) for org, obj, nome in campos for o, ob, v in dados if o == org == eu and ob == obj
    )


def vaza(consulta, objeto_do_outro):
    sorte = random.Random(7)
    for _ in range(200):
        dados = [("A", "o1", sorte.randint(1, 9))]
        meus = [("A", "o1", "florada")]
        x = consulta(meus, dados, "A")
        y = consulta(meus + [("B", objeto_do_outro, "aro")], dados, "A")
        if x != y:
            return "vaza"
    return "nada mudou"


for objeto in ("o2", "o1"):
    print(
        "objeto do outro:",
        objeto,
        "| certa:",
        vaza(certa, objeto),
        "| com defeito:",
        vaza(sem_dono_no_metadado, objeto),
    )
```

Com `o2`, a consulta defeituosa passa. Com `o1`, cai. A lição serve para qualquer teste de separação: gere **colisões de propósito**. Em um sistema com códigos únicos no mundo inteiro, o defeito fica dormindo até uma cópia de ambiente ou uma importação repetir um código.
:::

::: exercicio 4. Prove o caso de baixo
Mostre que o número esperado de páginas com linhas espalhadas nunca passa de $n$ nem de $P$, e que fica perto de $n$ quando $n$ é muito menor que $P$.
:::

::: solucao
Cada registro visita uma página, então o número de páginas diferentes nunca passa de $n$; e só existem $P$. Como isso vale em todo sorteio, vale para a média. Para o segundo ponto, seja $x = \frac{1}{P}$. A desigualdade $(1-x)^n \le 1 - nx + \frac{n(n-1)}{2}x^2$, que segue da expansão truncada para $0 \le x \le 1$, dá um esperado de pelo menos $n - \frac{n(n-1)}{2P}$. Com $n = 50$ e $P = 10.000$, a perda é de no máximo $\frac{50 \times 49}{20.000} \approx 0{,}12$ página. É por isso que o programa mostrou 50.
:::

::: exercicio 5. Refaça a conta com outra chance
Na fórmula da união, mantenha $I$, $m$, $T$ e $S$. A partir de que chance $q$ de separação a união deixa de valer, se as seis semanas custam 48 mil?
:::

::: solucao
A igualdade é $48 + 120q = 83{,}4$, então $q = 35{,}4 / 120 = 0{,}295$. Acima de 29,5%, duas organizações saem mais barato em 24 meses. Leve esse número a quem sabe se a fábrica está à venda. A pergunta "a chance é maior ou menor que 30%?" recebe resposta; "qual é a chance?" não.
:::

## Questão de qualificação
::: exercicio 6. O fornecedor que promete separação total
Uma empresa fictícia de clínicas, com 40 unidades, compara dois sistemas de agenda. O **fornecedor A** usa tabela comum com filtro por cliente, custa 9 mil por mês e publica novidades toda semana. O **fornecedor B** dá um banco por cliente, custa 21 mil e atualiza duas vezes por ano, com data combinada. A diretora médica exige "separação total". O financeiro quer A. O jurídico pergunta como sair do contrato. As clínicas criam em média 6 campos por mês. Um relatório de auditoria de A cobre os últimos 12 meses e exclui os ambientes de teste.

Recomende, em uma página, com o que faria você mudar de ideia.
:::

::: solucao
Duas respostas são defensáveis.

**A com condições.** Seis campos por mês pedem estrutura barata de mudar. A diferença é de 144 mil por ano. As condições: ambientes de teste sem dado real, porque a auditoria os exclui; prazo de aviso escrito; saída testada com exportação completa antes de assinar.

**B.** Dado de saúde tem dano alto e irreversível se aparecer para outra clínica, e com banco próprio um filtro esquecido não alcança a vizinha. O preço é atualizar pouco: seis meses de espera por uma correção também são risco.

Critério, de 0 a 10. **Dois pontos** por traduzir "separação total" em perguntas: dados, desempenho, cópias, pessoas do fornecedor com acesso. **Dois** por notar a exclusão dos ambientes de teste. **Dois** por reconhecer que B não elimina o fornecedor como caminho de acesso. **Um** pela conta dos 144 mil. **Um** pela saída. **Dois** por dizer que evidência trocaria a escolha: por exemplo, auditoria que inclua testes, ou uma cláusula de atualização trimestral em B. Perde dois pontos quem trata A como inseguro por definição ou B como seguro por definição. Quem decide se o tratamento do dado de saúde é lícito é o jurídico, e não a arquitetura.
:::

## Um projeto de pesquisa que cabe em dois meses
**Pergunta.** Quando duas organizações se juntam, que parte dos campos de mesmo nome tem o mesmo significado?

**Método.** Peça a uma empresa que passou por união a lista de campos das duas origens, sem registro nenhum de cliente. Sorteie 60 pares de nome igual ou parecido. Duas pessoas de cada área escrevem, em separado, a definição de cada campo. Outras duas, que não sabem a origem, dizem se as definições levariam à mesma decisão em cinco casos fictícios.

**Medida.** Proporção de pares equivalentes, com intervalo, e concordância entre quem julga.

**Ameaças.** Quem aceita participar pode ter feito uma união melhor que a média. Memória muda a definição depois da união. Uma empresa só não representa as outras. Metadado também revela estratégia: combine o que pode ser publicado antes de receber a lista.

# lembrar
## O que está firme e o que é palavra de quem vende
| Afirmação | Que tipo de apoio tem |
|---|---|
| ler só pelo filtro impede que o vizinho mude a resposta | prova, com a hipótese escrita |
| linhas espalhadas multiplicam as páginas lidas | prova e sorteio, sob independência |
| estatística somada engana clientes diferentes | exemplo que você rodou; argumento publicado em 2007 |
| moldes genéricos custam mais em leitura larga | medida em 2009, com programas daquela época |
| a plataforma reparte tudo por organização | descrição do fornecedor, repetida em três textos |
| os limites para usar índice | documentação de Winter '27, com data para reler |
| quando unir organizações | julgamento, com uma conta que torna o palpite discutível |

Das 18 obras da lista desta aula, cinco foram lidas só no resumo: o artigo de 2009 da Salesforce, o de 2008 do grupo de Munique, o guia de 2007 sobre bancos clínicos, a pesquisa das 111 fábricas e a dissertação da USP. Quando elas aparecem, o texto diz só o que o resumo diz.

## O debate que não acabou
::: debate A estrutura deve ser do banco ou do programa?
O grupo de Munique queria que os **bancos** aprendessem a lidar com muitas clientes e com campos por cliente, para que cada empresa parasse de reescrever índice e otimizador por fora [@aulbach2009, p. 887]. O mesmo grupo já tinha proposto um meio-termo em 2008: pôr os campos mais usados em tabelas comuns e o resto em pedaços genéricos [@aulbach2008]. A Salesforce descreve o caminho oposto, com a estrutura inteira nas mãos do programa. Cada lado protege uma coisa. No banco, muita gente se beneficia de uma solução só. No programa, a empresa controla **quando** a mudança acontece, e foi isso que o encurtamento de campo mostrou faltar nos bancos medidos.
:::

No Brasil, uma dissertação da USP atacou um pedaço que os estudos de banco ignoram: a **tela** por cliente. A autoria criou um mecanismo de temas em hierarquia porque as soluções do mercado não tinham arquitetura publicada nem código para reaproveitar [@manduca2014]. O recado vale para esta aula inteira: boa parte do que se sabe sobre plataformas fechadas é o que elas escolheram contar.

## Perguntas em aberto
::: aberto Como uma cliente verifica a separação sem ver o vizinho?
O mapeamento de 2015 pedia testes de isolamento [@kabbedijk2015, p. 20]. O teste do vizinho que muda exige controlar **duas** clientes. Uma empresa pode contratar duas organizações de teste e procurar interferência em respostas, erros e tempo. O dado seria fraco, porque duas entre milhares não representam o sistema, e o contrato pode proibir certos ensaios: leia antes e peça autorização por escrito.
:::

::: aberto Quando o metadado fica grande demais para alguém entender?
Criar campo custa quase nada à máquina. Falta medir o custo humano: tempo para achar o campo certo, escolhas erradas, relatórios refeitos. Um experimento possível dá a mesma tarefa em cópias de uma organização com 50, 200 e 400 campos. O risco é medir familiaridade com a ferramenta em vez de tamanho.
:::

## O que faria esta aula mudar de conselho
Uma nova edição que mude os limites de índice ou a noite das estatísticas; a publicação de reserva mínima por organização; ou uma avaliação independente da plataforma com método aberto. Releia as fontes oficiais a cada edição. As desta aula foram lidas em 30/12/2026, na versão 68.0, Winter '27.

## Cinco perguntas para a segunda-feira
1. Qual campo existe duas vezes com o mesmo nome e sentidos diferentes, e o que ele dispara?
2. Que consulta nossa filtra por campo vazio em objeto grande?
3. Que exportação ainda usa códigos de 15 caracteres?
4. O teste de separação dos nossos próprios sistemas cria códigos repetidos de propósito?
5. Quem perdeu autonomia na última união, e alguém disse isso à pessoa?
