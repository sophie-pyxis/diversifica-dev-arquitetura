# ideia
## Palavra, campo e coisa: o triângulo por trás das três ferramentas
A aula separou três perguntas sobre o mesmo campo. A separação é mais antiga do que qualquer banco de dados.

Em 1892, o lógico alemão Gottlob Frege percebeu que um nome tem pelo menos duas relações com o mundo. Uma é com a coisa que ele aponta, a **denotação**. Outra é com o modo de apresentá-la, o **sentido**. "Estrela da manhã" e "estrela da tarde" apontam para o mesmo planeta, e descobrir isso foi uma notícia, porque os sentidos são diferentes [@zalta2026, seção 3].

Empreste a ideia para a escola. Há um **sinal**, `alunos.freq_pct`, que tem uma forma. Há um **sentido**, a proporção de aulas assistidas. E há a **coisa apontada**: os valores guardados em uma tabela, em um servidor, sob os cuidados de alguém.

| Vértice | Pergunta | Quem responde | Quando está errado |
|---|---|---|---|
| Sinal | Que forma tem? | Dicionário | O programa recusa ou aceita o valor errado |
| Sentido | O que quer dizer? | Glossário | A decisão sai errada e ninguém recebe aviso |
| Coisa | Onde está, de quem é, quem usa? | Catálogo | A pessoa não encontra, ou encontra a cópia velha |

A passagem de Frege para um banco de dados é da aula, e tem limites. Ele falava de frases e verdade, e não de colunas. O que se aproveita é a advertência: saber para onde um nome aponta não diz o que ele significa, e o contrário também vale.

Daí sai uma consequência que a primeira passada só insinuou. Os três registros **falham de modos diferentes**, e o mais silencioso é o do sentido. Um tipo errado para o programa. Um endereço errado dá "não encontrado". Um significado errado produz um número com duas casas decimais.

::: definicao Os três registros, nesta aula
**Dicionário de dados**: conjunto de registros em que cada um descreve um *campo* pela forma, com tipo, faixa, obrigatoriedade e códigos permitidos.

**Glossário de negócio**: conjunto de registros em que cada um descreve um *conceito* usado por pessoas, com nome preferido, definição, contexto e responsável.

**Catálogo de dados**: conjunto de registros em que cada um descreve um *recurso*, como uma tabela ou um painel, com lugar, dono, origem e uso.

A **ligação** é um quarto registro, que afirma: "este campo guarda este conceito".
:::

A chave de cada registro é o que os separa de verdade. O dicionário se abre pelo nome do campo, o glossário pela palavra, o catálogo pelo recurso. Quem procura na chave errada recebe um vazio, e foi o que aconteceu com a professora nova.

## Por que o nome "dicionário" confunde
Quem ouve "dicionário de dados" pela primeira vez espera encontrar significados, como em um dicionário de língua. A confusão tem motivo, e vale desfazê-la.

O dicionário de língua parte de uma palavra e reúne **todos** os sentidos dela. Um vocabulário técnico faz outra coisa: define o termo só em relação ao sistema de conceitos a que ele pertence [@kamikawachi2009]. "Falta", no dicionário de língua, tem dezenas de usos, do futebol à saudade. No glossário da escola, tem um, ao lado de "presença" e "abono".

O dicionário de dados não faz nenhuma das duas. Ele parte de um **campo**, e não de uma palavra. O nome ficou por hábito, e o próprio guia de 1980 admite que o termo já não era apropriado, embora continuasse muito usado [@fips76, p. 5].

| | Parte de | Entrega |
|---|---|---|
| Dicionário de língua | Uma palavra | Todos os sentidos em uso |
| Glossário | Uma palavra, em um contexto | O sentido combinado ali |
| Dicionário de dados | Um campo | A forma e os códigos aceitos |

Na conversa do dia a dia, ninguém respeita essa tabela, e não precisa. Diante de um arquivo chamado "dicionário", olhe a primeira coluna. Se ela traz nomes de campos, é um dicionário de dados, chame-se como se chamar.

## O dicionário nasceu passivo, e quis mandar nos programas
Nos programas comerciais dos anos 1970, a descrição dos arquivos vinha embutida em cada programa [@fips76, p. 6]. Mudar o tamanho de um campo significava mudar a mesma linha em todos os que o liam. O dicionário de dados surgiu para guardar essas descrições em um só lugar.

Em 1980, o órgão de padrões do governo dos Estados Unidos publicou um guia para as repartições que quisessem um. O texto já chama o conteúdo de *metadado* e lista o que um registro deve ter: tipo do item, nome único, faixa de valores, **descrição do significado**, onde o dado é guardado e que relação tem com os outros [@fips76, p. 6]. Ou seja, o dicionário de 1980 prometia fazer sozinho o trabalho das três ferramentas.

O guia traz uma distinção que envelheceu muito bem. Um dicionário **passivo** é consultado por pessoas; a mesma descrição existe também dentro dos programas, e mudar uma não muda a outra. Um dicionário **ativo** é a **única** fonte da descrição, e os programas são montados a partir dele [@fips76, p. 6-7].

| | Passivo | Ativo |
|---|---|---|
| Quem lê | Pessoas | Pessoas e programas |
| Quando a tabela muda | O registro fica velho, em silêncio | O registro é a mudança |
| Custo de entrada | Baixo | Alto, porque tudo passa por ele |
| Exemplo de hoje | Planilha com a lista de campos | A própria definição da tabela no banco; um arquivo de modelo que gera a tabela |

Guarde o par. A forma de um campo pode ser ativa: o banco a impõe a cada gravação. O significado não pode ser imposto por máquina nenhuma, e por isso o glossário tende a ser passivo e a envelhecer. A seção "Veja acontecer" calcula quanto.

O próprio guia avisava do que uma ferramenta não faria. Padronizar dados, diz ele, é em grande parte trabalho intelectual. O sistema não distingue sozinho dois itens de mesmo nome e significados diferentes, e o exemplo é a palavra inglesa *rank*, que serve para patente militar e para posição em uma série [@fips76, p. 11].

## O problema do `freq_pct` tem mais de quarenta anos
Em 1985, uma proposta de padrão para esses sistemas resolveu dar **dois nomes** a cada item. O nome de acesso seria curto, para poupar digitação. Os autores reconhecem o defeito: um nome curto pode não transmitir o significado, o que atrapalha quem não é técnico. Por isso cada item ganharia também um nome descritivo. O exemplo deles é `SSN` e `Social-Security-Number` [@irds1985, p. 20-21].

É a quarta linha da nossa folha, escrita quarenta e um anos antes. A proposta previa ainda versões para cada item, fases do ciclo de vida e indicadores de padronização, que diziam se um elemento seguia um padrão do programa, da organização ou do país [@irds1985, p. 75-80].

Muita coisa dessas voltou a ser vendida como novidade. Outras se perderam. O comando `COMMENT` do PostgreSQL, um dos jeitos mais comuns de documentar uma coluna hoje, guarda uma única frase por objeto. Um comentário novo substitui o anterior, e a frase some quando o objeto é apagado [@pgcomment]. Não há versão nem autora.

## A norma que separa o conceito da representação
A família de normas ISO/IEC 11179 trata de registros de metadados. O modelo dela não pergunta "glossário ou dicionário?". Ela divide o próprio campo em peças que se registram à parte: elementos de dados, conceitos de elementos de dados, domínios conceituais e domínios de valores [@iso11179, introdução].

A leitura abaixo, aplicada à escola, é da aula:

| Peça | Na escola | Muda quando |
|---|---|---|
| Conceito do elemento | A frequência de uma aluna em uma disciplina | A escola muda de ideia sobre o que medir |
| Domínio conceitual | Proporções entre nada e tudo | Quase nunca |
| Domínio de valores | Número de 0 a 100, com duas casas | Troca de sistema |
| Elemento de dado | O conceito acima, escrito nesse domínio: `alunos.freq_pct` | Qualquer um dos dois muda |

A vantagem aparece na importação de Artur. A outra escola escreve 0,889. É o **mesmo conceito** com **outro domínio de valores**, e então multiplicar por 100 é correto. Se a outra escola contasse a falta abonada como falta, seria **outro conceito** no mesmo domínio, e nenhuma multiplicação salvaria a importação. O dicionário dos dois lados pareceria idêntico.

::: exemplo O teste das duas mudanças
Diante de dois campos parecidos, pergunte: "existe uma fórmula que transforma todo valor de um no valor certo do outro, sem saber mais nada sobre a pessoa?"

De 0,889 para 88,9 existe: mudou a forma. De "abonada conta como falta" para "abonada sai da conta" não existe, porque falta saber quantas foram abonadas: mudou o sentido.
:::

## Os vocabulários da web escolheram fronteiras parecidas
O consórcio que cuida dos padrões da web tem recomendações abertas para os três registros. Elas não foram pensadas como um conjunto, e mesmo assim se encaixam.

- **Forma.** O vocabulário para dados tabulares descreve colunas com nome, títulos, tipo e obrigatoriedade [@csvw, seção 5.6]. Tem um campo que faz a ponte: `propertyUrl` aponta da coluna para o endereço de uma propriedade definida em outro lugar.
- **Sentido.** O SKOS descreve conceitos. Cada conceito tem no máximo um nome preferido por idioma, quantos nomes alternativos quiser e ainda nomes ocultos, úteis para a busca encontrar erros comuns de digitação [@skos, seção 5]. Tem também notas de definição, de escopo, de exemplo e de histórico [@skos, seção 7].
- **Lugar.** O DCAT define o catálogo como uma coleção curada de metadados sobre recursos [@dcat3, seção 6].

Repare no cuidado do SKOS. Ele não diz "um conceito, um nome". Diz um nome *preferido*, e recolhe os outros. Um glossário que proíbe sinônimos perde a pessoa que digita "presença". O bom glossário a recebe e a leva para "Frequência".

## O que não cabe em nenhum dos três
- **Relações entre conceitos que uma máquina possa usar para deduzir** são assunto de [aula:ontologia].
- **Por onde o dado passou** é a linhagem, em [aula:catalogo], que trata também do catálogo por dentro.
- **A fórmula executável de uma medida** fica na camada semântica, em [aula:semantica].
- **Decidir qual definição vale** e como escrevê-la é [aula:glossario].
- **O que alguém promete a quem consome o dado**, com prazo e qualidade, aparece em [aula:papeldado] e [aula:metricadado].

# imagine
## Onde a biblioteca ajuda e onde ela mente
**Onde acerta.** Orelha, ficha técnica e terminal respondem a perguntas diferentes, foram escritos por pessoas diferentes e erram de modos diferentes. Uma orelha enganosa faz você levar o livro errado para casa. Uma ficha errada faz o livro não caber na estante. Um terminal desatualizado manda você a uma prateleira vazia.

**Onde engana.** O livro traz a orelha e a ficha **presas ao corpo**. Quem encontra o livro encontra as duas. Um campo de banco de dados chega nu: `freq_pct`, uma coluna de números. Nada nele aponta para a definição. Por isso a escola precisou da quarta linha, e a biblioteca não.

**O que esconde.** O livro impresso não muda depois de publicado, e a orelha continua verdadeira por cem anos. A frequência muda de regra no ano letivo seguinte, sem trocar de nome nem de coluna. Imagine que, durante a noite, alguém trocasse o miolo dos livros e deixasse as capas. É mais ou menos o que acontece com uma tabela viva.

A biblioteca também esconde quem escreveu. Uma orelha é feita por quem quer vender. Um glossário costuma ser feito por quem conhece demais o assunto, e esse excesso tem um custo, que a próxima parte mede.

# preveja
## Quem conhece o dado erra a previsão do que falta explicar
Você previu qual dos três registros responderia à professora. Quem mantém os registros faz uma previsão mais difícil: *o que alguém de fora vai precisar saber?*

Amy Heger e colegas acompanharam 14 profissionais de aprendizado de máquina de uma grande empresa de tecnologia. Cada um documentou um conjunto de dados com que havia trabalhado há pouco, respondendo a uma lista de perguntas já publicada, e depois foi entrevistado. Uma das conclusões: as pessoas tiveram dificuldade em pôr em primeiro lugar as necessidades de quem vai usar o dado e em fornecer a informação de que precisaria alguém sem familiaridade com ele [@heger2022, p. 1].

O mecanismo não é preguiça. Para Nair, "abonada" é tão claro que não parece precisar de explicação. A lacuna de um glossário é invisível justamente para a pessoa mais capaz de preenchê-la.

Um remédio barato, sugestão da aula: quem escreve a definição não pode ser quem a revisa. Dê o texto a uma pessoa recém-chegada e peça que ela resolva um caso, em vez de perguntar "ficou claro?". Quase todo mundo responde que sim.

::: limite O alcance desse estudo
São 14 pessoas de quatro equipes de uma única empresa, em 2020, documentando dados para aprendizado de máquina. O estudo descreve dificuldades. Não mede com que frequência elas acontecem.
:::

## A previsão de que "alguém atualiza" costuma falhar
Outra aposta comum é a de que a documentação, uma vez escrita, acompanha o sistema. Não encontramos nesta busca uma medida desse envelhecimento em glossários de empresas. Existe uma boa em um parente próximo, a documentação de programas abertos.

Wen Siang Tan, Markus Wagner e Christoph Treude procuraram, em milhares de projetos, trechos de documentação que citam um elemento do código que já não existe. Nos projetos mais populares, 28,9% tinham pelo menos um documento desatualizado no momento da análise. As referências mortas estavam assim, em média, havia 4,7 anos [@tan2023, p. 12]. Olhando a história inteira de 800 projetos, 82,3% tinham ficado desatualizados em algum momento [@tan2023, p. 13].

Os autores explicam a demora em uma frase que serve de lema: diferente do código, a documentação envelhece **em silêncio**, sem erro nem mensagem [@tan2023, p. 2]. E esses números são um piso. O método só enxerga nomes que sumiram. Uma frase que cita um campo existente e descreve a regra do ano passado passa por atual.

Emad Aghajani e colegas chegaram ao mesmo lugar por outro lado. Classificaram 878 registros de discussões sobre documentação. Entre os problemas de conteúdo, 39% eram de atualização [@aghajani2019, p. 6].

## O retrato de uma mesma organização tem três velocidades
Se forma, sentido e lugar envelhecem e se preenchem de modos diferentes, uma organização deveria estar em estágios diferentes em cada um. Há um dado brasileiro para conferir.

Na pesquisa que Igor Muniz da Silva fez com a segurança pública de 26 unidades da federação, quatro temas descrevem o conhecimento sobre os dados, em notas de 1 a 5:

| Tema | Média | O que se parece com |
|---|---|---|
| Modelagem de dados | 3,04 | Forma |
| Documentação dos ativos de dados | 2,92 | Forma e lugar |
| Gestão de metadados | 2,88 | Lugar |
| Glossário de termos de negócio | 2,38 | Sentido |

Os números são de [@silva2026, p. 41]; a terceira coluna é nossa. Os três primeiros temas quase empatam, e o do significado fica bem abaixo. É o que se espera se as pessoas começam pelo que o sistema já sabe. O trabalho é uma autoavaliação, sem prova exigida, e compara médias de poucas unidades. Vale como pista, e não como lei.

```svg alt="Quatro barras horizontais: modelagem de dados 3,04, documentação dos ativos 2,92, gestão de metadados 2,88 e glossário de negócio 2,38" legenda="Barra maior é maturidade maior, na opinião de quem respondeu. As três azuis estão próximas; a amarela, do significado, fica para trás. Média de 26 unidades da federação."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="12" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">nota média, de 1 a 5</text><text x="12" y="54" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">modelagem de dados</text><rect x="12" y="62" width="163" height="20" rx="5" fill="#6aaeff"/><text x="185.2" y="78" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">3,04</text><text x="12" y="104" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">documentação dos ativos</text><rect x="12" y="112" width="154" height="20" rx="5" fill="#6aaeff"/><text x="175.6" y="128" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">2,92</text><text x="12" y="154" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">gestão de metadados</text><rect x="12" y="162" width="150" height="20" rx="5" fill="#6aaeff"/><text x="172.39999999999998" y="178" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">2,88</text><text x="12" y="204" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">glossário de negócio</text><rect x="12" y="212" width="110" height="20" rx="5" fill="#facc15"/><text x="132.39999999999998" y="228" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">2,38</text><path d="M12 254H332" stroke="#64748b" stroke-width="2"/><path d="M12 249V259" stroke="#64748b" stroke-width="2"/><text x="16" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><path d="M92 249V259" stroke="#64748b" stroke-width="2"/><text x="92" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><path d="M172 249V259" stroke="#64748b" stroke-width="2"/><text x="172" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><path d="M252 249V259" stroke="#64748b" stroke-width="2"/><text x="252" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><path d="M332 249V259" stroke="#64748b" stroke-width="2"/><text x="332" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text></svg>
```

## Antes de abrir a ferramenta, tente classificar
Teste a sua previsão em cinco perguntas que chegam a qualquer equipe de dados. Cubra a segunda coluna.

| Pergunta | Registro |
|---|---|
| "O campo `sit_mat` traz 1, 2, 3 e 9. O que é 9?" | Dicionário, na lista de códigos |
| "Aluna transferida em maio conta na evasão?" | Glossário |
| "Existe algum lugar com a nota por disciplina?" | Catálogo |
| "Posso confiar nesta tabela para o censo escolar?" | Catálogo, no aviso de uso, e depois a pessoa responsável |
| "Este campo ainda é preenchido?" | Nenhum dos três, na maioria das escolas. É uma medida, que alguém precisa calcular |

A primeira engana muita gente. O código 9 parece assunto de significado. Mas o que se pergunta é o que um símbolo permitido representa *naquele campo*, e isso o dicionário deve listar. Se a resposta for "9 é aluna em situação especial", aí nasce uma segunda pergunta, "o que é situação especial?", e ela é do glossário.

# rodar
## O que o banco sabe sozinho, e o que ele não tem como saber
A decisão da aula recomendava não gastar a tarde de Nair copiando a forma dos campos. Dá para ver o motivo em poucas linhas. O banco de dados já tem um dicionário interno, e ele é ativo no sentido de 1980: foi ele que criou as tabelas.

::: experimento Tirar o dicionário de dentro do banco
O programa cria as duas tabelas da escola e uma terceira, `ligacao`, com a única informação que uma pessoa precisou digitar. A consulta junta as duas coisas.

```sql rodar
create table alunos(turma text, freq_pct decimal(5,2) not null);
create table notas(media_final decimal(4,2), dt_carga date);
create table ligacao(tabela text, coluna text, palavra text);
insert into ligacao values
('alunos', 'freq_pct', 'Frequência'),
('notas', 'media_final', 'Média final');

select c.table_name as tabela, c.column_name as coluna,
  c.data_type as forma, c.is_nullable as vazio,
  coalesce(l.palavra, '(sem palavra)') as palavra
from information_schema.columns c
left join ligacao l
  on l.tabela = c.table_name and l.coluna = c.column_name
where c.table_name in ('alunos', 'notas')
order by c.table_name, c.ordinal_position;
```
:::

As colunas `forma` e `vazio` saíram do banco, sem que ninguém as escrevesse. A coluna `palavra` veio da tabela digitada, e mostra os buracos: `turma` e `dt_carga` continuam sem sentido registrado. Essa consulta é um relatório de cobertura, e pode rodar toda noite.

Falta também algo que a máquina quase mostrou. O dicionário da aula dizia "de 0 a 100", e `DECIMAL(5,2)` aceita 889,00. A faixa só será conhecida pelo banco se alguém a transformar em regra, com uma restrição de verificação. Enquanto ela viver em uma frase, é uma promessa sem fiscal.

| Informação | A máquina colhe? | Por quê |
|---|---|---|
| Nome, tipo, se aceita vazio | Sim | Está na criação da tabela |
| Faixa e códigos permitidos | Só se virarem regra | Fora disso, só dá para observar os valores que apareceram |
| Quem lê o campo | Em grande parte | Pelos registros de consulta e pela linhagem |
| Quem responde por ele | Não | É um acordo entre pessoas |
| O que a palavra quer dizer | Não | O valor não carrega a intenção |

## Existe um teto para as definições corretas, e ele não depende de quantas você escreve
Suponha que a escola aceite o conselho e escreva significados. Nair tem uma tarde por semana. Quantas definições ela consegue manter verdadeiras?

O modelo é da aula. Cada definição escrita fica errada em algum momento, porque a regra muda. Chame de $\lambda$ a taxa mensal dessas mudanças por definição, e suponha que elas aconteçam ao acaso no tempo. Nair revisa $R$ definições por mês, em rodízio, e revisar conserta. São $n$ definições no glossário.

::: teorema O teto de definições corretas
Em regime, o número esperado de definições corretas é

$$ F(n) \;=\; \frac{R}{\lambda}\left(1 - e^{-\lambda n / R}\right) $$

Essa quantidade cresce com $n$ e nunca chega a $R/\lambda$.
:::
::: demonstracao
Com rodízio, cada definição é revista a cada $T = n/R$ meses. Uma definição revista há $a$ meses continua correta se nenhuma mudança ocorreu desde então, o que tem probabilidade $e^{-\lambda a}$. Em um dia qualquer, as idades $a$ estão espalhadas por igual entre 0 e $T$. A probabilidade média de estar correta é

$$ \frac{1}{T}\int_0^T e^{-\lambda a}\,da \;=\; \frac{1 - e^{-\lambda T}}{\lambda T} $$

Multiplique por $n$ e troque $T$ por $n/R$. A função $1 - e^{-\lambda n/R}$ cresce com $n$, fica abaixo de 1 e tende a 1.
:::

::: experimento Quanto rende escrever mais
Números inventados: 12 revisões por mês, e 2 em cada 100 definições mudam por mês.

```python rodar
from math import exp


def corretas(n, revisoes, troca):
    # n definições; revisoes e troca são por mês
    giro = n / revisoes
    fresca = (1 - exp(-troca * giro)) / (troca * giro)
    return n * fresca, fresca


print("definições  corretas  parte correta")
for n in (100, 300, 600, 1200, 3000):
    c, f = corretas(n, 12, 0.02)
    print(f"{n:10}  {c:8.0f}  {f:13.0%}")
print("teto:", round(12 / 0.02))
```
:::

```svg alt="Curva de definições corretas contra definições escritas: sobe depressa no começo e se achata abaixo de um teto de 600" legenda="A curva azul se aproxima da linha vermelha e nunca a cruza. As porcentagens amarelas são a chance de uma entrada aberta ao acaso estar certa: ela cai enquanto o glossário cresce."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><path d="M44 40V228H384" fill="none" stroke="#64748b" stroke-width="2"/><text x="48" y="30" font-size="15" text-anchor="start" fill="#a9b7c6">definições corretas</text><path d="M44 60H384" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="384" y="50.99999999999997" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">teto: 600</text><path d="M44.0 228.0L54.8 202.2L65.6 180.4L76.4 161.9L87.2 146.3L98.0 133.0L108.8 121.8L119.6 112.3L130.4 104.3L141.2 97.5L152.0 91.7L162.8 86.9L173.6 82.7L184.4 79.2L195.2 76.3L206.0 73.8L216.8 71.7L227.6 69.9L238.4 68.4L249.2 67.1L260.0 66.0L270.8 65.1L281.6 64.3L292.4 63.6L303.2 63.1L314.0 62.6L324.8 62.2L335.6 61.9L346.4 61.6L357.2 61.3L368.0 61.1L378.8 61.0" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="76" cy="162" r="7" fill="#facc15"/><text x="88.4" y="175.8971508317224" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">79% certas</text><text x="76.4" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">300</text><circle cx="174" cy="83" r="7" fill="#facc15"/><text x="183.6" y="106.73632758375092" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">43%</text><text x="173.6" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">1.200</text><circle cx="368" cy="61" r="7" fill="#facc15"/><text x="360.0" y="87.13197509584634" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">20%</text><text x="368.0" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">3.000</text><text x="214" y="270" font-size="15" text-anchor="middle" fill="#a9b7c6">definições escritas</text></svg>
```

Leia as duas colunas juntas. De 300 para 3.000 definições, o trabalho de escrita foi multiplicado por dez, e o número de corretas passou de 236 para 596. Mas a pessoa que abre uma entrada ao acaso acertava em 79% das vezes e passou a acertar em 20%. Como ela não sabe quais são as boas, deixa de confiar em todas.

O modelo diz quais são as três alavancas, e nenhuma é "escrever mais":

- **Aumentar $R$**: mais mãos, ou revisões mais baratas, disparadas por quem muda a regra em vez de por um calendário.
- **Diminuir $\lambda$**: definir conceitos estáveis e tirar do texto o que muda toda hora. "Alíquota vigente na data" envelhece menos do que "alíquota de 12%".
- **Diminuir $n$**: aposentar entradas. É a mais desprezada das três, e a única gratuita.

::: limite As hipóteses que mais pesam
Mudanças ao acaso e com a mesma taxa para todas: na prática, elas vêm em lotes, no começo do ano letivo ou depois de uma lei. Revisão que sempre conserta: quem revisa às vezes carimba. E o modelo trata todas as entradas como iguais, quando o uso delas é muito desigual. O próximo passo corrige essa parte.
:::

## Trinta definições podem valer mais do que trezentas
Alguns campos aparecem em toda reunião. A maioria não é aberta nunca. Se for possível contar o uso, dá para medir a cobertura de outro jeito: em vez da fração de *campos* definidos, a fração de *consultas* que encontram definição.

::: teorema A melhor ordem quando o custo é igual
Se definir qualquer campo custa o mesmo, e o campo $i$ é usado $u_i$ vezes, então, para todo $k$, definir os $k$ campos mais usados cobre o maior uso possível com $k$ definições.
:::
::: demonstracao
Tome qualquer escolha de $k$ campos que não seja a dos mais usados. Então ela contém um campo $a$ e deixa de fora um campo $b$ com $u_b > u_a$. Trocar $a$ por $b$ mantém o custo e aumenta o uso coberto. Repita. Cada troca aumenta o total, há um número finito de escolhas, e o processo só para quando não existe mais troca possível, isto é, na escolha dos mais usados.
:::

::: experimento O ganho depende de o uso ser concentrado
São 3.000 campos. No primeiro cenário, o uso cai depressa: o segundo campo mais usado tem metade do uso do primeiro, o terceiro tem um terço, e assim por diante. No segundo, a queda é suave. Os dois são inventados.

```python rodar
def curva(campos, expoente):
    usos = [1 / k**expoente for k in range(1, campos + 1)]
    total = sum(usos)
    acum, saida = 0, {}
    for k, u in enumerate(usos, 1):
        acum += u
        saida[k] = acum / total
    return saida


forte, fraca = curva(3000, 1.0), curva(3000, 0.5)
print("definidos  uso concentrado  uso espalhado  campos")
for k in (30, 100, 300, 1000):
    print(f"{k:9}  {forte[k]:15.0%}  {fraca[k]:13.0%}  {k / 30:5.0f}%")
```
:::

Com o uso concentrado, 1% dos campos responde por 47% do uso, e 10% por 73%. Um relatório que mostrasse "cobertura: 10%" estaria certo e daria a impressão errada. Com o uso espalhado, os mesmos 10% cobrem 31%, e a estratégia rende menos.

Meça antes de supor. Os registros de consulta do banco dizem qual dos dois cenários é o seu. E corrija a medida em um ponto: o uso conta visitas, e não consequências. Um campo aberto uma vez por ano, para decidir quem perde a bolsa, merece subir na fila mesmo com um uso minúsculo. O teorema aceita isso sem mudança: troque $u_i$ por uso vezes estrago.

## Quando escrever a definição sai mais barato do que responder no corredor
Falta uma conta, a que convence quem controla a agenda de Nair. Hoje, sem glossário, a informação já circula: alguém pergunta, e alguém responde.

Chame de $c$ o tempo gasto em cada pergunta de corredor, somando quem pergunta e quem responde. Chame de $w$ o tempo de escrever e revisar a definição, de $r$ o tempo mensal de mantê-la e de $s$ o tempo de consultá-la. Se chegam $m$ perguntas por mês, em $H$ meses a definição se paga quando

$$ m\,H\,(c - s) \;>\; w + r\,H $$

Com números inventados: uma pergunta interrompe duas pessoas por 10 minutos cada, então $c = 20$. Consultar leva $s = 2$. Escrever com um exemplo e um caso difícil leva $w = 180$ minutos, e manter, $r = 5$ por mês. Em um ano, a definição se paga com $m > (180 + 60)/(12 \times 18) \approx 1{,}1$ pergunta por mês.

O limiar é baixo, e mesmo assim o cálculo engana para menos. Ele conta só quem perguntou. Quem não perguntou e errou, como a professora nova, não aparece em $m$. As perguntas que chegam são a parte visível, e a decisão errada em silêncio costuma custar mais do que vinte minutos.

Ele também engana para mais em um caso. Se quem pergunta não encontra ou não confia no glossário, paga $s$ **e depois** $c$. Uma definição ruim soma os dois custos.

## A manhã da escola, refeita com os números
Junte as peças. A escola tem, digamos, 200 campos. Nair consegue rever 12 por mês. Se definir os 200, o teto não aperta: com $\lambda = 0{,}02$, são cerca de 170 corretas, 85%. Se a rede municipal inteira pedir que ela cuide de 3.000, chega-se aos 20%.

O tamanho do glossário, portanto, é uma decisão sobre **capacidade de manutenção**. A pergunta "quantos termos conseguimos escrever até junho?" tem resposta animadora e irrelevante. A que importa é "quantos conseguimos manter verdadeiros em junho do ano que vem?".

## Uma tarde por semana, com hora marcada
O roteiro abaixo cabe nas quatro horas de Nair. A ordem segue os resultados desta seção, e os tempos são sugestão da aula.

1. **20 minutos: ler a lista de mudanças.** Que regras, telas ou contas mudaram na semana? Cada uma pode ter envelhecido uma definição. É a forma mais barata de revisão, porque vai direto ao que mudou.
2. **20 minutos: ler as buscas sem resultado.** Palavras novas viram candidatas; palavras velhas viram nomes alternativos.
3. **100 minutos: três definições.** A mais usada ainda sem palavra, a que gerou mais perguntas e uma escolhida por estrago possível. Com uma pessoa que decide com o número, ao lado.
4. **40 minutos: confirmar ligações.** A máquina traz as candidatas, a equipe técnica diz o que o programa faz, Nair diz se é isso mesmo.
5. **30 minutos: aposentar.** Uma entrada sem consulta há meses, ou sobre um sistema desligado.
6. **30 minutos: mostrar.** Uma mensagem curta com o que mudou, para quem usa aqueles campos.

Três definições por semana parecem pouco. São 12 por mês, e em um trimestre cobrem os campos do conselho de classe, que era onde a decisão doía.

# linhas
## Um campo, três registros completos
A folha da aula tinha uma linha para cada lugar. Aqui estão os registros como poderiam existir de verdade, para o mesmo campo. Compare a chave de cada um, que aparece na primeira linha.

| Dicionário | |
|---|---|
| **Campo** | `alunos.freq_pct` |
| Tipo | decimal, 5 dígitos, 2 depois da vírgula |
| Faixa | 0 a 100 |
| Vazio | não aceita; aluna sem aula dada recebe 100 |
| Unidade | por cento, e não fração |
| Atualização | toda noite |

| Glossário | |
|---|---|
| **Palavra** | Frequência |
| Também chamada de | presença, assiduidade |
| Definição | aulas assistidas divididas por aulas dadas, sem contar as que têm falta abonada |
| Exemplo | 20 dadas, 2 abonadas, 16 assistidas: 16 ÷ 18 = 88,9% |
| Não confundir com | pontualidade |
| Quem responde | Nair |
| Vale desde | início do ano letivo |

| Catálogo | |
|---|---|
| **Recurso** | tabela `alunos`, sistema de notas |
| Origem | diário de classe |
| Dona | Nair |
| Usado em | 4 painéis, entre eles o do conselho de classe |
| Quem pode ver | professoras da turma e coordenação |
| Aviso | dados pessoais de menores de idade |

Uma linha do dicionário merece parada: "aluna sem aula dada recebe 100". Isso é forma ou sentido? O número é um valor técnico, escolhido para evitar a divisão por zero. Mas ele diz ao conselho que uma aluna recém-chegada tem presença perfeita. O dicionário registra o que o sistema faz. O glossário precisa dizer que, nesse caso, a frequência **não existe**. É comum que uma decisão de significado se esconda em uma regra de preenchimento, e ninguém a tenha tomado de propósito.

A última linha do catálogo também não é enfeite. A lista de quem pode ver e a natureza pessoal do dado dizem respeito ao recurso, e não à palavra nem ao tipo. Os inventários exigidos por lei estão em [aula:catalogos].

## Uma frase no dicionário, uma regra no banco
"De 0 a 100" pode morar em um texto ou em uma restrição que o banco cobra. A diferença aparece quando chega um valor absurdo.

```sql rodar falha
create table alunos(
  freq_pct decimal(6,3) check (freq_pct between 0 and 100)
);
insert into alunos values (889);
```

O 889 foi barrado na porta. A frase virou regra, e ninguém precisou lembrar dela. Agora repare no que a mesma regra deixa passar.

::: experimento A faixa certa não reconhece a escala errada
Duas alunas da escola têm frequência em por cento. As duas que vieram da outra escola estão em fração.

```sql rodar
create table alunos(
  nome text,
  freq_pct decimal(6,3) check (freq_pct between 0 and 100)
);
insert into alunos values
('Ivo', 88.9), ('Lia', 94.4), ('Rui', 0.889), ('Eva', 0.944);

select count(*) as linhas,
  count(*) filter (freq_pct <= 1) as ate_um,
  round(avg(freq_pct), 1) as media
from alunos;
```
:::

Os quatro valores estão entre 0 e 100, e o banco aceita todos. A média da turma cai para 46,3 e não quer dizer nada. A segunda coluna traz a pista: metade das linhas tem valor até 1, coisa rara em uma frequência verdadeira.

Existem, portanto, três níveis de proteção. A **restrição** barra o impossível. A **medida de plausibilidade** desconfia do improvável, e precisa de um limite escolhido por alguém. O **significado** diz se um valor possível e plausível é o certo, e nenhum programa responde isso sem uma definição ao lado. O dicionário alimenta o primeiro nível, e só começa a ajudar o segundo quando registra o que é habitual, além do que é permitido.

## O vazio também tem sentido, e quase sempre mais de um
"Nunca vazio" parece um detalhe de forma. É a linha em que mais significados se escondem. Uma frequência ausente pode querer dizer que a aluna acabou de chegar, que a professora não lançou, que a disciplina não controla presença ou que o dado se perdeu na carga.

O repositório biomédico da próxima seção levou isso a sério. A lista fechada para o sexo de uma amostra não termina em "macho" e "fêmea". Ela inclui valores para grupo misto, neutro, hermafrodita e intersexo, e ainda separa quatro ausências: não determinado, faltante, não se aplica e não coletado [@goncalves2019].

A separação tem uso prático. "Não se aplica" sai do denominador. "Não coletado" é um pedido de correção ao processo. "Faltante" pode esconder um viés, se faltar mais em um grupo do que em outro. Um dicionário que oferece um vazio só junta as quatro situações, e nenhuma análise posterior consegue separá-las.

## A ligação é uma afirmação, e pode ser falsa
Ligar um campo a uma palavra parece trabalho de arquivista. É mais forte do que isso: quem escreve "`alunos.freq_pct` guarda a Frequência" está afirmando que o programa que preenche o campo **obedece** à definição.

Há pelo menos quatro ligações diferentes, e um único tipo de seta esconde a diferença:

| Relação | Exemplo | Risco se for registrada como "é" |
|---|---|---|
| Guarda exatamente | `freq_pct` e Frequência | Nenhum |
| Guarda uma versão mais estreita | `freq_mat`, só nas aulas de matemática | Somar o que não é o total |
| Guarda algo parecido | `presenca_app`, quem abriu o aplicativo | Tomar indício por fato |
| Entra no cálculo | `aulas_dadas` | Achar que já é a medida |

O SKOS chegou à mesma necessidade entre vocabulários. Ele distingue a correspondência exata, a próxima, a mais ampla e a mais estreita [@skos, seção 10]. A tabela acima adapta a ideia para campos, e essa adaptação é da aula.

Quem mantém a ligação? Se ficar com a equipe técnica, faltará o significado. Se ficar com a dona da palavra, faltará saber o que o programa faz. A ligação é o único dos quatro registros que **precisa de duas assinaturas**, e talvez seja por isso que costuma faltar.

```svg alt="O campo e a palavra unidos por uma seta; embaixo, a equipe técnica e Nair assinam a mesma seta" legenda="A seta amarela é o registro que costuma faltar. Ela afirma duas coisas ao mesmo tempo, e cada assinatura garante uma delas."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><rect x="12" y="20" width="150" height="62" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="87.0" y="46" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">alunos.freq_pct</text><text x="87.0" y="68" font-size="15" text-anchor="middle" fill="#a9b7c6">o campo</text><rect x="238" y="20" width="150" height="62" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="313.0" y="46" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Frequência</text><text x="313.0" y="68" font-size="15" text-anchor="middle" fill="#a9b7c6">a palavra</text><path d="M162 51H226" stroke="#facc15" stroke-width="3.5"/><path d="M236 51l-13 -7v14z" fill="#facc15"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.6s" repeatCount="indefinite" path="M162 51H230"/></circle><text x="200" y="112" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">“este campo guarda esta palavra”</text><path d="M87 158V128H313V158" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><rect x="12" y="160" width="170" height="66" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="97.0" y="186" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Equipe técnica</text><text x="97.0" y="208" font-size="15" text-anchor="middle" fill="#a9b7c6">o que o código faz</text><rect x="218" y="160" width="170" height="66" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="303.0" y="186" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Nair</text><text x="303.0" y="208" font-size="15" text-anchor="middle" fill="#a9b7c6">o que a palavra diz</text><text x="200" y="254" font-size="15" text-anchor="middle" fill="#e6edf3">uma seta, duas assinaturas</text></svg>
```

## O que liga os registros não pode ser o nome
A folha da aula ligou o campo à palavra "Frequência". Suponha que a escola decida, em março, chamar a mesma coisa de "Presença". Se a ligação foi escrita com o texto, todas as setas se rompem no dia da troca. Se alguém corrigir por busca e substituição, vai trocar também "Frequência de reuniões".

O remédio é dar ao conceito um identificador que ninguém lê e que nunca muda, e deixar o nome ser só uma etiqueta. O SKOS trabalha assim: o conceito tem um endereço, o nome preferido é uma propriedade dele, e códigos podem ser acrescentados [@skos, seções 2 e 6]. A proposta de 1985 tinha uma ideia próxima, com um número de versão preso ao nome [@irds1985, p. 20].

| Situação | O que muda | O que fica |
|---|---|---|
| A palavra muda, o conceito não | O nome preferido; o antigo vira alternativo | Identificador, ligações |
| A regra muda | Definição e versão | Identificador, ou um novo, se a comparação com o passado se romper |
| O campo é renomeado | A ligação daquele campo | Conceito, com as demais ligações |
| O conceito se divide em dois | Nascem dois identificadores | O antigo, aposentado, apontando para os dois |

A segunda linha não tem resposta única. Trocar 90 por 120 dias mantém o conceito ou cria outro? O critério que a aula propõe é o do uso: se um gráfico que emenda os dois períodos engana quem lê, são dois. A conta para separar as duas partes desse salto está em [aula:glossario].

## Achar a porta certa: nomes preferidos, alternativos e escondidos
A professora nova procurou `alunos.freq_pct` no glossário e saiu sem nada. O conserto da aula foi a ligação. Dá para ver o tamanho da diferença com uma busca mínima.

::: experimento Quatro buscas, com e sem as ligações
O glossário tem duas palavras. A primeira busca olha só o nome; a segunda olha também os outros nomes e os campos ligados.

```python rodar
glossario = {
    "Frequência": {
        "tambem": ["presença", "assiduidade"],
        "campo": ["alunos.freq_pct"],
    },
    "Média final": {
        "tambem": ["nota final"],
        "campo": ["notas.media_final"],
    },
}


def procura(texto, usa):
    alvo = texto.lower()
    return [
        nome
        for nome, r in glossario.items()
        if alvo in [nome.lower()] + [n for u in usa for n in r[u]]
    ]


for t in ("frequência", "presença", "alunos.freq_pct", "falta"):
    print(t)
    print("  só o nome:   ", procura(t, []))
    print("  com ligações:", procura(t, ["tambem", "campo"]))
```
:::

Sem ligações, uma das quatro buscas encontra algo. Com elas, três. A última, "falta", continua vazia, e é a mais útil de todas: mostra uma palavra que as pessoas usam e que o glossário não conhece. **Guarde as buscas sem resultado.** São a lista de pedidos que ninguém precisou preencher.

Um cuidado ao recolher sinônimos: acrescentar "falta" como outro nome de "Frequência" faria a busca funcionar e ensinaria uma coisa errada. Falta é o contrário de presença, e tem regra própria para as abonadas. Nome alternativo é para o mesmo conceito. Para conceitos vizinhos, use "veja também".

## Uma página para quem tem pressa
Separar os registros é bom para quem mantém. Quem consulta quer uma resposta só. A página do campo junta os quatro, na ordem em que as pessoas perguntam, e não na ordem em que os sistemas guardam.

::: exemplo A página de `alunos.freq_pct`
**Frequência** (também: presença, assiduidade)

Aulas assistidas divididas por aulas dadas. A aula com falta abonada sai da conta. Exemplo: 20 dadas, 2 abonadas, 16 assistidas, 88,9%.

**Cuidado.** Aluna que ainda não teve aula aparece com 100. Não leia como presença perfeita.

**Dúvidas:** Nair. **Definição revista em:** 3 de fevereiro.

**Forma:** 0 a 100, duas casas. **Atualiza:** toda noite. **Origem:** diário de classe. **Aparece em:** 4 painéis.
:::

O sentido vem primeiro, porque é o que mais se pergunta e o que mais machuca quando falta. O aviso vem antes do nome da responsável, porque quase ninguém rola a tela. A data de revisão está à vista: é ela que diz a quem lê quanto confiar, e o teorema do teto mostrou por que essa informação importa. A forma ficou no fim. Quem precisa dela sabe procurar.

## Quanto uma máquina acerta ao ligar campos e palavras
Ligar 3.000 campos à mão dá trabalho, e há pesquisa sobre automatizar. Elita Lobo e colegas, em um laboratório da IBM, usaram um banco de exemplo com 26 tabelas e 688 colunas, de nomes propositalmente crípticos, e um glossário financeiro de 9.137 termos. O programa via só o nome da coluna e o das vizinhas, sem os valores [@lobo2023, p. 9].

| Método | Acertou de primeira | Certo entre os cinco primeiros |
|---|---|---|
| Comparar o nome com as descrições, por semelhança de texto | 45,8% | 74,1% |
| O melhor resultado em cada coluna, com modelo de linguagem | 57,6% | 81,6% |

Os valores saem da tabela 1 do artigo, e os dois melhores são de métodos diferentes [@lobo2023, p. 10]. Os autores os chamam de preliminares.

Para a escola, a leitura é prática. Uma máquina que mostra cinco candidatas e deixa Nair escolher transforma uma busca em uma pergunta de múltipla escolha. Uma máquina que grava sozinha a primeira sugestão erra em mais de 4 de cada 10.

Agora o detalhe que muda o uso. Das 688 colunas, 488 tinham um termo adequado. As outras 200 **não tinham palavra nenhuma** no glossário, e foram deixadas fora da avaliação [@lobo2023, p. 9]. São 29% das colunas. No teste, a pergunta era "qual destas?". Na vida, a primeira pergunta é "alguma destas?", e o estudo não mede como o programa se sai nela. Um sistema que sempre devolve cinco sugestões vai sugerir cinco palavras também para `dt_carga`.

::: exemplo Quanto custa aceitar a primeira sugestão
Suponha 1.000 colunas, com a proporção do estudo: 709 têm termo e 291 não têm. O melhor método acerta 57,6% das 709, ou seja, 408. Se ele nunca disser "nenhuma", as outras 592 ligações saem erradas. O glossário passaria a ter **mais ligações falsas do que verdadeiras**, todas com a mesma aparência.

A conta é da aula, e supõe que o desempenho se repita fora do banco de teste.
:::

## Onde o texto escrito por máquina ajuda, e onde ele inventa com elegância
Descrever campos é outra tarefa que se tenta automatizar, e aqui há estudos com avaliação humana.

Niklas Wretblad e colegas classificaram 798 colunas de bancos públicos pela dificuldade de descrevê-las. Em 47%, o nome dizia tudo. Em 23%, era preciso olhar os dados. Em 27% havia ambiguidade. Em 2%, ninguém descreveria sem conhecer o assunto ou ter um documento externo [@wretblad2024, p. 5]. Pessoas deram notas às descrições geradas. No melhor dos seis modelos, a média caiu de 3,83, nas colunas evidentes, para 1,93, nas que dependem do assunto [@wretblad2024, p. 6].

A proposta deles é dividir o trabalho: a máquina descreve o que consegue e **avisa quando não sabe**, e pessoas ficam com o resto [@wretblad2024, p. 6]. Há duas ressalvas. A referência considerada correta foi produzida com ajuda do mesmo modelo que ganhou, o que os autores declaram [@wretblad2024, p. 7]. E bancos públicos de teste têm nomes melhores do que muita empresa.

Em uso real, um grupo da Fidelity relatou que responsáveis pelos dados aceitaram, como estavam ou com pequena edição, 87% a 88% das descrições geradas [@singh2025, p. 1 e 9]. Convém ler a tabela com atenção. A amostra descrita tem 892 colunas e 31 tabelas, e os totais por categoria sugerem que os rótulos "coluna" e "tabela" foram trocados na publicação [@singh2025, p. 8-9]. O número também mede aceitação, e não verdade. Um texto fluente e plausível é justamente o que se aceita rápido.

Há um motivo melhor para automatizar: a escala. Um artigo de 2026 sobre o catálogo de uma empresa fala em 3,4 milhões de colunas em 98 mil tabelas. A um minuto por coluna, seriam uns 30 anos de trabalho de uma pessoa, e o catálogo mudaria antes [@glyph2026, p. 1]. Os autores então buscam a descrição no **código que produz a coluna**, em vez de adivinhá-la pelo nome.

Essa escolha é a mais instrutiva das três. O código sabe o que a conta *faz*. Pode dizer que a falta abonada sai do denominador. Não sabe dizer se *deveria* sair, nem quem decidiu. Uma descrição tirada do código documenta o comportamento, erros incluídos. Se houver um defeito, a definição gerada vai descrevê-lo com clareza, como se fosse a regra.

| Pedaço | Quem começa | Quem termina |
|---|---|---|
| Tipo, vazio, códigos vistos | Máquina | Máquina, com amostra conferida |
| O que a conta faz | Máquina, lendo o código | Pessoa técnica |
| O que a palavra quer dizer | Pessoa que decide com ela | A mesma pessoa, com revisão de fora |
| Qual palavra vai com qual campo | Máquina, com cinco candidatas e a opção "nenhuma" | As duas assinaturas |
| Quem responde | Pessoa | Pessoa |

## Mais metadado nem sempre dá uma resposta melhor
Um motivo novo para cuidar dos três registros é que programas de linguagem passaram a lê-los para responder perguntas. Duas pesquisas recentes ajudam a escolher o que lhes dar.

Daniel Su e colegas variaram, em separado, a estrutura mostrada ao modelo e a clareza dos nomes, em 397 perguntas sobre bancos de dados. Encontraram uma troca de mão única: nomes com sentido compensam uma estrutura pobre, e uma estrutura rica não recupera o desempenho quando os nomes são opacos [@su2026, p. 1]. Em termos da escola: conhecer tipos e chaves não salva quem não sabe o que é `freq_pct`.

Clemencia Siro e Laura Hollink estudaram outro domínio, a descrição de peças de museu a partir de fichas. Dar mais campos ao modelo aumentou o que ele cobria e aumentou também as afirmações **sem apoio** sobre campos que não lhe foram dados [@siro2026, p. 9]. O tipo do campo importou mais do que a quantidade.

A soma dos dois resultados cabe em uma regra: dê ao programa o significado dos campos que ele vai usar, e não a ficha completa de todos. E mostre o que falta como falta. "Sem definição registrada" é uma informação. Um espaço em branco é um convite para completar.

# quebre
## O dicionário estava certo, e a sonda se perdeu
Há quem conclua da história da professora que o problema se resolve documentando melhor. O caso mais caro de documentação correta mostra o que ainda falta.

Em 23 de setembro de 1999, a sonda Mars Climate Orbiter chegou baixa demais à atmosfera de Marte e se perdeu. A comissão de investigação da NASA apontou a causa raiz: um programa de solo escreveu os dados dos propulsores em unidades inglesas, libras-força vezes segundo, em vez de newtons vezes segundo [@mco1999, p. 6 e 16].

O ponto que interessa aqui está no documento de interface, o dicionário daquele arquivo. **Ele existia, definia o formato e as unidades, e estava certo.** A comissão registra que ele não foi seguido. Quem recebia os números supôs que eles obedeciam ao documento, e calculou a trajetória com um efeito 4,45 vezes menor do que o real [@mco1999, p. 6 e 16].

```svg alt="O documento de interface pede newtons vezes segundo, o arquivo traz libras vezes segundo, e o caminho real da sonda desce para o planeta em vez de passar por cima" legenda="O documento de cima estava certo. A linha amarela pontilhada marca a conferência que faltou. Os caminhos são uma ilustração, fora de escala."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><circle cx="390" cy="150" r="104" fill="#7c3a20"/><circle cx="352" cy="118" r="10" fill="#5f2b17"/><circle cx="366" cy="186" r="14" fill="#5f2b17"/><rect x="12" y="16" width="176" height="60" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="100" y="41" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">O documento</text><text x="100" y="63" font-size="15" text-anchor="middle" fill="#34d399">newtons × segundo</text><rect x="12" y="104" width="176" height="60" rx="10" fill="#3a1b22" stroke="#fb8b8b" stroke-width="2.5"/><text x="100" y="129" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">O arquivo</text><text x="100" y="151" font-size="15" text-anchor="middle" fill="#fb8b8b">libras × segundo</text><path d="M100 78V102" stroke="#facc15" stroke-width="3" stroke-dasharray="4 4"/><text x="112" y="95" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">ninguém comparou</text><path d="M20 222C200 226 266 190 278 40" fill="none" stroke="#34d399" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M20 230C150 236 240 226 300 182" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><path d="M293 180l14 -9l-3 16z" fill="#fb8b8b"/><text x="270" y="30" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">previsto</text><text x="196" y="252" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">caminho real</text></svg>
```

Traduza para a escola. O dicionário diz "de 0 a 100". Artur recebe 0,889. O banco aceita, porque 0,889 está entre 0 e 100. Nenhum erro aparece. A aluna passa a ter menos de 1% de frequência, com o dicionário impecável.

Um registro de forma descreve um acordo. Ele só protege quando alguma coisa **compara o dado com ele**, na entrada, toda vez. É a diferença entre passivo e ativo da primeira seção. A comissão recomendou exatamente isso para a missão seguinte: auditar os programas quanto à obediência à especificação em todos os dados transferidos [@mco1999, p. 16].

Um acidente tem muitas causas, e a comissão lista outras oito contribuições, de comunicação entre equipes a treinamento [@mco1999, p. 7]. O caso não prova que uma checagem de unidade teria salvado a missão. Prova que o documento, sozinho, não salvou.

## 452 nomes no dicionário, 18.198 inventados
O segundo caso mostra um dicionário que as pessoas contornam. Pesquisas biomédicas depositam a descrição de suas amostras em um repositório público dos Estados Unidos, o BioSample. Ele oferece um dicionário com 452 nomes de atributos. Quem envia também pode criar nomes livres.

Rafael Gonçalves e Mark Musen analisaram os registros, com mais de 82 milhões de pares de nome e valor. Encontraram 18.198 nomes criados por quem enviou, que apareciam em 35% dos registros. Alguns eram variações de um nome que já existia, como `Altitude (m)` no lugar de `altitude` [@goncalves2019]. A maioria das pessoas escolheu o formulário genérico, que não exige nada.

O estudo traz uma comparação preciosa para quem desenha campos: a proporção de valores que obedecem à especificação, por tipo.

| Tipo de campo | Valores que obedecem |
|---|---|
| Escolha em lista fechada | 92% |
| Número inteiro | 74% |
| Data | 74% |
| Termo de um vocabulário externo | 32% |
| Sim ou não | 27% |

O último é o mais surpreendente. Um campo de sim ou não sobre tabagismo tinha valores como "ex-smoker", "never", "Y" e "--" [@goncalves2019]. As pessoas não erraram por descuido. O campo perguntava "sim ou não" sobre algo que, para elas, tinha pelo menos três respostas. **O dicionário estava mal casado com o conceito**, e a realidade vazou pela única abertura disponível.

Fica um diagnóstico útil. Quando muitos valores desobedecem à forma, há duas hipóteses: falta controle, ou falta uma palavra. A segunda se investiga lendo os valores errados como se fossem um recado. "Ex-smoker" é o pedido de um termo que o glossário não tinha.

## O vocabulário que perdeu a função
O governo federal brasileiro manteve um vocabulário para classificar informações e serviços, com a intenção de que o cidadão encontrasse o que procurava. João Primo Righi avaliou duas versões dele em dissertação na Universidade Federal de Santa Catarina.

O vocabulário começou amplo e encolheu muito. A apresentação em forma de tesauro, com as relações entre termos, foi abandonada [@righi2015, resumo]. Em uma amostra da área de agropecuária, a versão mais nova cumpria totalmente 5 de 10 critérios, em parte 3, e não cumpria 2 [@righi2015, resumo]. Entre os problemas, as definições de subcategorias não eram consistentes nem de entendimento claro, e deixavam dúvida sobre o significado do termo [@righi2015, p. 129].

A conclusão do autor vai além da qualidade dos verbetes. Funções diferentes foram atribuídas ao vocabulário desde a criação, e antes de tudo seria preciso estabelecer, ou restabelecer, para que ele serve [@righi2015, p. 134]. As atas citadas na dissertação têm cenas conhecidas de qualquer comitê: reunião sem quórum e falta de pessoas para ampliar o trabalho [@righi2015, p. 91].

Ligue ao teorema do teto. Um grupo pequeno, com poucas revisões por mês, sustenta poucas definições corretas. Encolher pode ter sido a decisão sensata. O erro foi encolher sem dizer que pergunta o vocabulário passaria a responder.

## Fundir os três em um só campo
Muitas ferramentas oferecem uma caixa chamada "descrição". Ela recebe tudo: "Percentual de presença, decimal(5,2), vem do diário, falar com Nair". Parece econômico. Veja o que quebra.

::: experimento Um comentário apaga o outro
A primeira frase explica o significado. Dias depois, alguém documenta a forma no mesmo lugar.

```sql rodar
create table alunos(freq_pct decimal(5,2));
comment on column alunos.freq_pct is
  'Aulas assistidas / aulas dadas. Abonada sai da conta.';
comment on column alunos.freq_pct is 'percentual, 0 a 100';

select column_name as coluna, comment as comentario
from duckdb_columns()
where table_name = 'alunos';
```
:::

A regra das faltas abonadas sumiu, sem aviso e sem histórico. O banco fez o que promete, o mesmo que o PostgreSQL documenta para o comando dele: um comentário por objeto, e o novo substitui o antigo [@pgcomment].

A caixa única tem três defeitos, e o apagamento é o mais visível deles.

1. **Mistura quem pode mudar.** O tipo é da equipe técnica, o sentido é de Nair, e o telefone de contato muda com as férias. Uma permissão só não serve às três.
2. **Repete o sentido em cada campo.** Se a Frequência aparece em 14 tabelas, a regra é escrita 14 vezes. No ano que vem, 9 serão atualizadas.
3. **Impede a contagem.** "80% dos campos têm descrição" pode querer dizer que 80% repetem o próprio nome. "freq_pct: percentual de frequência" está preenchido, e a professora continua sem saber da falta abonada.

O defeito oposto também existe. Três ferramentas separadas, com três buscas e três senhas, fazem a pessoa desistir na primeira. A saída é **separar os registros e juntar a tela**: cada pedaço com o seu dono, e uma única página do campo que mostre os quatro.

## Comprar o dicionário já falhou uma vez, e já deu certo também
A esperança de resolver com uma ferramenta tem quarenta anos de história. O estudo do MIT que examinou grandes empresas em 1985 cita um autor da época segundo o qual muitos esforços de arrumar os dados por meio de um dicionário tinham falhado. Conclui que nenhuma abordagem isolada, técnica, organizacional ou de planejamento, era suficiente [@goodhue1986, p. 6].

O mesmo estudo descreve dois casos em que funcionou. Em um deles, uma subsidiária canadense montou um banco integrado cuja peça central era um dicionário **ativo**. O sistema o usava para calcular os dados derivados, e as pessoas o usavam para consultar definições. Em outro, um sistema de informações financeiras tinha as definições controladas por tabelas mestras em um dicionário, e isso ajudou a dar integridade aos dados [@goodhue1986, p. 13].

O que os dois têm em comum não é a marca do produto. Nos dois, o dicionário estava **no caminho do trabalho**: se a definição estivesse errada, o cálculo sairia errado, e alguém reclamaria no mesmo dia. Nos fracassos, ele estava ao lado. Os casos são poucos e foram contados pelas empresas, que se consideravam bem-sucedidas. A explicação pelo caminho do trabalho é nossa.

Dá para usar isso como teste antes de comprar qualquer coisa. Pergunte ao fornecedor, e depois a si mesma: "o que para de funcionar se este registro estiver errado?". Se a resposta for "nada", o registro vai envelhecer.

## Um padrão excelente não preenche os campos
Vale desconfiar também da esperança contrária, a de que uma norma internacional resolva. O Instituto Nacional do Câncer dos Estados Unidos montou um vocabulário comum de elementos de dados sobre a ISO/IEC 11179, para que centros de pesquisa trocassem informações. Prakash Nadkarni e Cynthia Brandt avaliaram o conteúdo com testes automáticos. Encontraram inconsistências, elementos com definição insuficiente e redundância, além de limites na própria estrutura, que não registrava relações entre termos como seria preciso. Reconhecem vários pontos positivos e recomendam que especialistas diversos da comunidade revisem o que já existe [@nadkarni2006].

A avaliação é de 2006, e o repositório mudou desde então. A lição atravessa os anos: a norma organiza as gavetas. O que se põe dentro delas continua sendo trabalho de pessoas que entendem do assunto.

## Quem escreve, e o que ganha com isso
Por que esse trabalho fica para depois? R. Stuart Geiger e colegas estudaram, com entrevistas e observação, quem documenta bibliotecas abertas de análise de dados. A maioria dos entrevistados não relata grande prazer em documentar, em comparação com programar. A motivação depende, entre outras coisas, do crédito que recebem [@geiger2018, p. 1]. Os autores tratam a documentação como infraestrutura: um trabalho que só é notado quando falta.

Nas empresas, o desequilíbrio é maior. Quem escreve a definição de "Frequência" já sabe o que ela é, e não ganha nada ao lê-la. Quem ganha é a professora nova, que ainda não foi contratada. Custo de um lado, benefício do outro, e nenhum dos dois lados conversa.

Três arranjos reduzem a distância, e são sugestões da aula:

- **Pôr a escrita no caminho de quem precisa.** Um campo novo só entra no painel com palavra e responsável. O custo cai em quem quer publicar, no momento em que quer.
- **Pagar com tempo, e à vista.** Uma tarde por semana na agenda de Nair, combinada com a chefia, vale mais do que um cargo de "guardiã" sem horas.
- **Mostrar o uso à autora.** "A definição de Frequência foi aberta 212 vezes este mês" é uma forma de crédito, e custa uma consulta.

Há um limite ético nesse último. Mostre quantas vezes, e não quem abriu. Uma lista de quem procurou "média final" vira, com facilidade, uma lista de quem não sabia.

A primeira ideia tem algum apoio de laboratório. Avinash Bhat e colegas examinaram fichas públicas de modelos de aprendizado de máquina e acharam uma grande distância entre a proposta da ficha e o que se preenche. Construíram então uma ferramenta que lembra a pessoa das seções, dentro do ambiente em que ela já programa, e que liga cada seção ao trecho de código correspondente. Quem a usou dedicou mais atenção às partes que costumam faltar, como contexto e questões éticas [@bhat2022, p. 1 e 12]. O estudo é pequeno, em situação controlada, com tarefas curtas [@bhat2022, p. 14]. Não diz se o efeito dura seis meses.

## Quem produz o dado também tem algo a registrar
Até aqui, o glossário foi escrito por quem decide e lido por quem consome. Falta alguém na sala: a pessoa que digita. Na escola, é a professora que marca a presença no diário, às 7h10, com a turma ainda chegando.

Milagros Miceli e colegas passaram dois anos e meio com pessoas que coletam e rotulam dados em duas empresas, uma em Buenos Aires e outra em Sófia. Foram 33 entrevistas e cinco oficinas. O que essas pessoas pediam da documentação era diferente do que os modelos prontos ofereciam: um registro que **fosse e voltasse**, levando a elas informação sobre a tarefa, a equipe e o pagamento, e levando de volta o que elas percebem no trabalho [@miceli2022, p. 1-2]. As autoras defendem trocar a pergunta: em vez de documentar o conjunto de dados, documentar como ele é produzido.

Na escola, isso revela coisas que Nair não sabe. A professora que chega atrasada marca presença para todo mundo e corrige depois, quando lembra. Quem chega às 7h25 leva falta em uma turma e presença na outra. Nenhuma dessas regras está escrita, e as duas mudam a Frequência. O dicionário diz que o valor é válido. O glossário diz o que ele deveria ser. Só quem digita sabe o que ele é.

A sugestão da aula é acrescentar ao registro uma linha, "como é preenchido na prática", escrita com quem preenche e sem nome de ninguém. Ela só será verdadeira se não servir para punir. Na primeira vez que uma confissão dessas virar advertência, a linha passará a dizer o que a norma manda, e o conselho de classe voltará a decidir no escuro.

::: limite Quando não montar os três
Uma equipe de quatro pessoas, com seis tabelas e nenhum painel para fora, provavelmente precisa de um arquivo de texto ao lado do código, com o significado de dez campos. A estrutura completa se justifica quando quem lê já não consegue perguntar a quem escreveu.
:::

# agora
## Exercícios do básico ao de qualificação
Todos os dados são inventados para a aula.

::: exercicio Em que registro?
Diga onde cada informação deve morar, e por quê.

(a) "O campo `sexo` aceita F, M e I."

(b) "I quer dizer ignorado, e não intersexo."

(c) "Esta tabela é uma cópia; a original está no sistema da secretaria."

(d) "Aluna é a pessoa com matrícula ativa, inclusive durante trancamento."

(e) "O campo fica vazio quando a professora não lançou a nota."
:::
::: solucao
(a) Dicionário: lista de valores permitidos.

(b) Dicionário, na descrição do código. E é um aviso de projeto: um código que pode ser lido como o nome de um grupo de pessoas vai machucar alguém e estragar a conta. Peça a troca do código, além de documentá-lo.

(c) Catálogo: origem do recurso.

(d) Glossário. O trecho "inclusive durante trancamento" é o caso difícil já resolvido.

(e) Os dois. O dicionário diz que o vazio é aceito e o que ele representa. O glossário de "Média final" precisa dizer se uma disciplina sem nota lançada entra na média. São perguntas diferentes, e a segunda costuma ser esquecida.
:::

::: exercicio Mudou a forma ou mudou o sentido?
A escola recebe dados de três outras. Em cada caso, existe fórmula que converta sem informação extra?

(a) Frequência de 0 a 1, com a mesma regra de abono.

(b) Frequência em conceitos: A para 90 ou mais, B de 75 a 89, C abaixo de 75.

(c) Frequência de 0 a 100, com a abonada contada como presença.
:::
::: solucao
(a) Existe: multiplicar por 100. Mudou a forma.

(b) Não existe para voltar ao número. De 88,9 para B dá para ir; de B não se volta. O conceito medido é o mesmo, e a representação perdeu informação. Registre como "guarda uma versão mais grosseira".

(c) Não existe. Se a aluna tem 20 aulas, 2 abonadas e assistiu a 16, a outra escola registra $18/20 = 90\%$, e a nossa, $16/18 = 88{,}9\%$. Só com os totais dá para refazer. Mudou o sentido, embora tipo e faixa sejam idênticos aos nossos. É o caso mais perigoso dos três, porque a importação funciona.
:::

::: exercicio Cobertura que diz a verdade
Uma equipe tem estes campos, com o número de consultas no último mês e a situação da definição:

| Campo | Consultas | Definido? |
|---|---|---|
| `vl_mensal` | 500 | não |
| `turma` | 300 | sim |
| `dt_carga` | 10 | sim |
| `cod_aux1` | 0 | sim |
| `cod_aux2` | 0 | sim |
| `freq_pct` | 190 | não |

Calcule a cobertura por campos e por uso. Que campo definir primeiro, e quanto cada medida ganha com ele?
:::
::: solucao
Por campos: 4 de 6, ou 66,7%. Por uso: o total é $500 + 300 + 10 + 190 = 1.000$ consultas, e as cobertas são $300 + 10 = 310$, ou 31%.

Definir `vl_mensal` leva a cobertura por campos a 83,3% e a por uso a 81%. A equipe parecia ter dois terços do trabalho feito e tinha menos de um terço.

Repare em como o número bonito nasceu. Alguém definiu `cod_aux1` e `cod_aux2`, que ninguém abre, talvez porque eram os mais simples. Uma meta de "campos documentados" paga exatamente esse comportamento.
:::

::: exercicio O tamanho que cabe
Uma dupla consegue rever 20 definições por mês. Pela experiência do último ano, 4 em cada 100 definições mudam por mês. A chefia quer que pelo menos 80% das entradas estejam corretas. Qual é o maior glossário que a dupla sustenta? Quantas corretas ele teria? E quantas revisões por mês seriam necessárias para 1.000 entradas com a mesma qualidade?
:::
::: solucao
A parte correta é $(1 - e^{-x})/x$, com $x = \lambda n / R$. Procure o $x$ em que ela vale 0,80.

Com $x = 0{,}46$: $(1 - e^{-0{,}46})/0{,}46 = 0{,}3687/0{,}46 \approx 0{,}80$. Então $n = xR/\lambda = 0{,}46 \times 20/0{,}04 \approx 232$ entradas, com o $x$ mais preciso de 0,464. Corretas: cerca de 186. O teto absoluto seria $R/\lambda = 500$.

Para 1.000 entradas: $R = \lambda n / x = 0{,}04 \times 1.000/0{,}464 \approx 86$ revisões por mês, mais de quatro vezes a capacidade atual.

A resposta para a chefia tem três opções com preço: manter 230 entradas; conseguir mais gente; ou baixar $\lambda$, trocando textos que citam valores por textos que citam a regra.
:::

::: exercicio Rever mais ou reescrever melhor
Um glossário tem 100 definições estáveis, que mudam a uma taxa de 1% ao mês, e 100 instáveis, a 20% ao mês, porque citam valores e nomes de sistemas. Há 10 revisões por mês. Hoje elas são divididas ao meio.

(a) Quantas definições corretas há em cada grupo?

(b) Dar 3 revisões às estáveis e 7 às instáveis melhora quanto?

(c) E se, em vez disso, as instáveis forem reescritas para citar a regra e não o valor, baixando a taxa para 5%?
:::
::: solucao
Use $F(n) = \frac{R}{\lambda}(1 - e^{-\lambda n/R})$ em cada grupo.

(a) Estáveis, com $R = 5$: $500 \times (1 - e^{-0{,}2}) \approx 90{,}6$. Instáveis, com $R = 5$: $25 \times (1 - e^{-4}) \approx 24{,}5$. Total: 115.

(b) Estáveis, com $R = 3$: $300 \times (1 - e^{-1/3}) \approx 85{,}0$. Instáveis, com $R = 7$: $35 \times (1 - e^{-2{,}857}) \approx 33{,}0$. Total: 118. Três a mais. Remanejar esforço quase não ajuda, porque o que um grupo ganha o outro perde.

(c) Instáveis, com $R = 5$ e taxa de 5%: $100 \times (1 - e^{-1}) \approx 63{,}2$. Somando as estáveis, 154. São 39 a mais, sem nenhuma revisão extra por mês.

A lição: antes de discutir quem revisa o quê, reescreva o que envelhece depressa. "Desconto de 12% no sistema Alfa" muda duas vezes por ano. "Desconto definido na tabela de preços vigente" pode durar uma década. O custo é a reescrita, uma vez, e o valor de hoje passa a morar no lugar onde é usado.
:::

::: exercicio Aceitar a máquina?
Um programa sugere a palavra de cada campo. Em um teste com 200 campos escolhidos ao acaso, 140 têm palavra adequada e 60 não têm. O programa sempre sugere uma. Acerta 98 das 140. Ele também dá uma nota de confiança. Entre as sugestões com nota alta, há 80, das quais 72 estão certas. Compare duas políticas: gravar todas, ou gravar só as de nota alta e mandar o resto para uma pessoa.
:::
::: solucao
Gravar todas: 200 ligações, 98 certas e 102 erradas. A precisão é de 49%. Pior do que cara ou coroa, e com aparência de trabalho concluído.

Gravar só as de nota alta: 80 ligações, 72 certas e 8 erradas, precisão de 90%. Restam 120 campos para a pessoa. Entre eles há $98 - 72 = 26$ sugestões certas que ela só precisa confirmar.

A segunda política ainda grava 8 erros. Vale marcar essas ligações como "sugerida, sem revisão", para que a tela da professora mostre a diferença. E vale perguntar que campos caíram nos 8: se for um que decide bolsa, ele não deveria passar sem uma pessoa, com nota alta ou não.

O que falta no teste: ele tem 200 campos. Com 80 sugestões aceitas e 72 certas, a precisão verdadeira pode estar, com 95% de confiança, entre cerca de 81% e 95%. Antes de aplicar a 3.000, repita com outra amostra.
:::

::: exercicio Nível de qualificação: três ferramentas ou nenhuma
Uma rede de 12 clínicas populares tem 900 campos em cinco sistemas. Você entra como responsável por dados e encontra estes fatos:

1. Há um catálogo comprado há dois anos, com 100% dos campos carregados automaticamente e 6% com descrição.
2. Há um glossário em planilha, com 140 termos, feito por uma consultoria. Um terço cita um sistema que já foi desligado.
3. Os médicos reclamam de que "consulta realizada" dá 8.200 em um painel e 7.450 em outro.
4. A diretora de atendimento diz que o glossário "já foi feito".
5. O fornecedor do catálogo oferece um módulo que "gera todas as descrições com inteligência artificial em um dia", por 60 mil reais.
6. Você tem uma pessoa em meio período e um orçamento de 60 mil reais.
7. Os registros de consulta mostram que 35 campos respondem por 70% dos acessos.

Escreva um plano para os próximos três meses. Diga o que recusa, o que aceita, com que evidência, e como vai saber que deu errado.
:::
::: solucao
**Diagnóstico.** Forma e lugar estão quase resolvidos: a carga automática fez a parte dela. Falta o sentido, falta a ligação, e falta manutenção. A frase "já foi feito" trata o glossário como obra, e ele é jardim.

**O que os números dizem.** Os 35 campos são menos de 4% dos 900. Pelo teorema da ordem, começar por eles é o melhor uso do tempo, se o custo por campo for parecido. Os 140 termos herdados têm cerca de 47 mortos. Apagá-los é trabalho de uma tarde e melhora a confiança.

**Primeiras duas semanas.** Resolver "consulta realizada", porque dói e tem dono interessado. A diferença é de 750. Não presuma qual está certo: peça as duas listas e as duas regras. O caminho está em [aula:conflitonumero], e a escrita da definição, em [aula:glossario].

**Do primeiro ao terceiro mês.** (1) Definir os conceitos por trás dos 35 campos, que provavelmente são bem menos de 35, com exemplo e caso difícil. (2) Registrar a ligação de cada campo, com duas assinaturas. (3) Aposentar os termos mortos. (4) Mostrar palavra e definição ao lado do número nos painéis mais abertos. (5) Combinar um ritmo de revisão que caiba em meio período e calcular o teto com ele.

**A oferta do fornecedor.** Recusar o pacote e propor um teste. O gerador trabalha com nome, tipo e talvez código: descreve a forma, que já existe, e adivinha o sentido. Nas colunas que dependem do assunto, a qualidade medida em pesquisa caiu pela metade [@wretblad2024, p. 6]. Saúde está cheia delas. O teste: 60 campos sorteados, 20 deles entre os 35 mais usados; duas pessoas da área avaliam sem saber a origem do texto; conta-se quantas descrições estão erradas, e não só quantas "estão boas". Aceitável, talvez, para rascunhos dos campos técnicos, marcados como rascunho.

**Uso do dinheiro.** Horas de médicas e recepcionistas para definir e revisar. É o recurso que falta. Guardar uma parte: gastar tudo no primeiro trimestre repete a consultoria.

**Dados de saúde.** Antes de abrir o catálogo para mais gente, verificar se as descrições e os exemplos trazem dado de paciente, e quem pode ver cada recurso. Chamar a pessoa encarregada da proteção de dados.

**Como saber que deu errado.** Se em três meses a pergunta "o que é consulta realizada?" continuar chegando por mensagem; se as buscas sem resultado não diminuírem; se nenhuma definição tiver mudado, sinal de que ninguém está lendo.

**Critérios de correção.** Excelente: separa os registros e nota que o problema é sentido e ligação; usa a concentração do uso; aposenta termos; responde à oferta com um teste que mede erro; trata dado sensível; define sinal de fracasso. Suficiente: prioriza campos e recusa a compra com um motivo. Insuficiente: propõe documentar os 900, compra outra ferramenta, ou promete "definição única" sem ouvir as duas áreas. Aceitar o módulo para rascunhos, com teste e marcação, também pode levar nota máxima.
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Mostrar a definição junto do número reduz o uso errado de um campo?

**Método.** Escolha um campo cuja leitura errada seja comum e verificável, como a frequência com abono. Prepare um caso com uma pergunta de resposta conhecida. Sorteie quem participa em três grupos: só o número; o número com um link para o glossário; o número com a definição de uma linha ao lado. Meça acerto, tempo e se a pessoa abriu o link.

**Dado.** Com 25 pessoas por grupo, só diferenças grandes aparecem. Decida antes qual diferença mudaria a sua tela, e calcule o tamanho da amostra a partir dela.

**Ameaças.** Quem participa sabe que está sendo observado e lê com mais atenção. Pessoas veteranas acertam pelos três caminhos: registre o tempo de casa e sorteie dentro de cada faixa. E o caso escolhido precisa ser real, porque um campo inventado não traz os hábitos que causam o erro.

**O que mudaria a conclusão da aula.** Se o link funcionar tão bem quanto a definição ao lado, a tela única perde boa parte do valor, e registros separados com um endereço estável seriam suficientes.

# lembrar
## O que está provado, o que foi medido e o que é escolha
| Afirmação | Que tipo de apoio tem |
|---|---|
| Há um teto de definições corretas para cada capacidade de revisão | Prova, dentro das hipóteses do modelo da aula |
| Começar pelo mais usado é a melhor ordem quando o custo é igual | Prova, nesta aula |
| Documentação envelhece sem avisar | Medido em projetos abertos [@tan2023], por um método que só vê parte do problema |
| Campos de lista fechada são preenchidos melhor do que os livres | Medido em um repositório biomédico [@goncalves2019] |
| Descrição por máquina piora onde o assunto importa | Medido com avaliadores, em bancos de teste [@wretblad2024] |
| Ligar campo a palavra por nome acerta de primeira pouco mais da metade | Medido em um banco de exemplo [@lobo2023] |
| Documento correto não impede dado errado | Um caso, bem investigado [@mco1999] |
| Forma avança antes do significado | Autoavaliação de 26 unidades [@silva2026]; pista |
| Quantas ferramentas comprar | Escolha, conforme quem precisa ler |

::: debate Um registro integrado ou três especializados?
**Integrar.** Nils Jahnke e Boris Otto analisaram 51 ofertas de catálogo e a literatura. Sustentam que o catálogo só entrega o seu maior valor quando está integrado às fontes e às outras ferramentas de gestão de dados, e que as empresas têm dificuldade com essa integração [@jahnke2023]. Sander Tomson, em dissertação na Universidade de Tecnologia de Tallinn, propôs para uma empresa financeira um glossário ligado aos modelos de dados, às regras de negócio e às estruturas de governança [@tomson2019].

**Separar.** O guia de 1980 já avisava que não há abordagem única para todas as organizações [@fips76, p. 5]. Registros com donos diferentes mudam em ritmos diferentes, e um sistema central vira fila.

**A leitura da aula.** Os dois lados falam de coisas distintas. Integrar o *acesso* quase sempre ajuda. Integrar a *edição* só ajuda quando a mesma pessoa pode responder por tudo. O que precisa ser comum é o identificador que liga os registros.
:::

## Problemas em aberto
::: aberto Dizer "nenhuma palavra serve"
O estudo da IBM deixou fora da avaliação as colunas sem termo adequado [@lobo2023, p. 9]. No uso real, elas são o começo do problema.

*Como investigar.* Monte uma amostra com colunas dos dois tipos e meça quanto o método acerta ao recusar. Compare o custo de uma ligação falsa com o de uma recusa indevida, na opinião de quem usa. *Ameaça:* "não há termo" depende do glossário; a mesma coluna muda de resposta quando ele cresce.
:::

::: aberto Medir a idade de um significado
Referências mortas dá para detectar por programa [@tan2023]. Uma definição que cita campos vivos e descreve uma regra antiga passa despercebida.

*Como investigar.* Compare o texto da definição com o código que calcula o campo, a cada mudança de código, e pergunte a uma pessoa se a frase ainda vale. Isso dá uma estimativa real de $\lambda$. *Ameaça:* nem toda mudança de código muda o sentido, e nem toda mudança de sentido passa pelo código.
:::

::: aberto Quanta definição dar a um programa que responde perguntas?
Um estudo mostra que descrições mais longas do que as pessoas achavam necessárias ajudaram modelos a escrever consultas [@wretblad2024, p. 1]. Outro mostra que mais campos trouxeram mais afirmações sem apoio [@siro2026, p. 9]. As tarefas são diferentes, e o ponto de equilíbrio não está estabelecido.

*Como investigar.* Fixe um conjunto de perguntas da sua organização e varie só a quantidade e o tipo de metadado. Meça acerto e invenção em separado. *Ameaça:* perguntas escritas por quem conhece os campos favorecem o programa.
:::

## Perguntas para a segunda-feira
1. Dos dez campos mais consultados, quantos têm uma palavra ligada?
2. Quem abre a definição hoje, e a partir de que tela?
3. Que parte do dicionário o banco confere sozinho, e que parte é só uma frase?
4. Quantas entradas foram corrigidas nos últimos três meses? Zero é má notícia.
5. O que as pessoas procuraram e não encontraram?
6. Que termos podem ser aposentados até sexta-feira?
7. Se a sua Nair sair de férias, quem assina uma mudança?

A primeira pergunta se responde em uma tarde, com uma consulta parecida com a desta aula. Comece por ela, e deixe a escolha da ferramenta para depois.
