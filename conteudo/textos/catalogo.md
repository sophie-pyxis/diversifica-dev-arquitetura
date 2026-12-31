# ideia
## O catálogo é um banco de dados cujo assunto são outros dados
Todo banco relacional já tem um catálogo interno: uma lista de tabelas, colunas e tipos que ele consulta antes de rodar sua pergunta. O catálogo desta aula é maior. Ele atravessa bancos, arquivos, programas e painéis de uma organização e guarda o que nenhum deles sabe sozinho: quem responde pelo dado, o que o nome significa, quem pode ler, de onde veio e quem depende dele.

::: definicao Catálogo de dados
Um catálogo é um conjunto de pares (propriedade, valor) presos a um **ativo** identificado. O ativo pode ser uma tabela, uma coluna, um arquivo, um modelo ou um painel. A propriedade pode ter sido **declarada** por uma pessoa, **colhida** de um sistema ou **inferida** por um programa.
:::

A parte dos pares segue a formulação de Subramaniam e outros, que tratam o catálogo como um banco de itens de metadado, gravados e buscados por uma chave [@subramaniam2023, p. 3]. A separação entre declarado, colhido e inferido é desta aula. Ela importa porque cada tipo envelhece de um jeito. O colhido pode ser lido de novo amanhã. O declarado depende de alguém lembrar. O inferido traz uma dúvida que precisa aparecer na tela.

O sistema Goods, do Google, mostra os três tipos convivendo. Ele guarda seis grupos de metadado: básico (tamanho, formato, permissões), de conteúdo (esquema, possíveis chaves), procedência, descrição do usuário, equipe e projeto, e histórico de mudança [@goods2016, p. 4]. Tamanho é colhido. Descrição é declarada. Já o esquema muitas vezes é inferido, porque o arquivo não diz em que formato foi escrito, e o programa pode devolver vários candidatos com uma nota para cada um [@goods2016, p. 5].

## A linhagem é um grafo, e o desenho depende do que é um ponto
A aula guardou a linhagem em um dicionário. A forma geral é um grafo dirigido.

::: definicao Grafo de linhagem
Seja $V$ um conjunto de ativos e $E \subseteq V \times V$ um conjunto de arestas. A aresta $(a, b)$ diz que o conteúdo de $a$ foi usado para produzir $b$. As **origens** de $b$ são os pontos sem aresta de entrada a partir dos quais existe um caminho até $b$. O **impacto** de $a$ é o conjunto de pontos alcançáveis a partir de $a$.
:::

Nada nessa definição diz o que é um ponto. Se o ponto é uma tabela, o grafo é pequeno e serve para avisar equipes. Se é uma coluna, ele diz se a mudança no telefone atinge a soma das multas. Se é uma linha, ele diz quais três empréstimos formaram aquele total.

| Ponto do grafo | Pergunta que responde | O que custa |
|---|---|---|
| Tabela | quem eu aviso antes de mudar o cadastro? | ler o registro de execuções |
| Coluna | este campo pessoal chega a algum painel? | entender o código de cada transformação |
| Linha | quais registros formaram este número? | anotar os dados enquanto são processados |

Cui e Widom chamam a primeira visão de linhagem grossa, ou de esquema, e a última de linhagem fina, ou de instância [@cui2001, p. 2]. A distinção tem mais de vinte anos e ainda organiza o mercado: quase todo produto promete as duas primeiras, e quase nenhum mantém a terceira ligada o tempo todo. O motivo aparece na parte das linhas de código.

```svg alt="Três faixas empilhadas. Na de cima, a caixa pessoas ligada à caixa multas. Na do meio, a coluna bairro ligada a bairro e a coluna telefone sem ligação. Na de baixo, duas linhas de empréstimo ligadas ao total 27" legenda="A mesma transformação vista em três granularidades. De cima para baixo, a resposta fica mais precisa e a captura fica mais cara."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="14" y="26" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Tabela</text><text x="14" y="122" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Coluna</text><text x="14" y="236" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Linha</text><rect x="20" y="40" width="130" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="85" y="62" text-anchor="middle" font-size="15" fill="#e6edf3">pessoas</text><rect x="250" y="40" width="130" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="315" y="62" text-anchor="middle" font-size="15" fill="#e6edf3">multas</text><path d="M152 57L246 57M237.9 53.1L246 57L237.9 60.9" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><rect x="20" y="134" width="130" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="85" y="156" text-anchor="middle" font-size="15" fill="#e6edf3">bairro</text><rect x="250" y="134" width="130" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="315" y="156" text-anchor="middle" font-size="15" fill="#e6edf3">bairro</text><path d="M152 151L246 151M237.9 147.1L246 151L237.9 154.9" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><rect x="20" y="176" width="130" height="34" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="85" y="198" text-anchor="middle" font-size="15" fill="#e6edf3">telefone</text><text x="166" y="198" font-size="15" fill="#fb8b8b" text-anchor="start">não chega</text><rect x="20" y="248" width="130" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="85" y="270" text-anchor="middle" font-size="15" fill="#e6edf3">e1 = 12</text><rect x="20" y="288" width="130" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="85" y="310" text-anchor="middle" font-size="15" fill="#e6edf3">e2 = 15</text><rect x="250" y="268" width="130" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="315" y="290" text-anchor="middle" font-size="15" fill="#e6edf3">total = 27</text><path d="M152 265L246 281M238.7 275.8L246 281L237.4 283.5" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M152 305L246 289M237.4 286.5L246 289L238.7 294.2" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M152 57H240"/></circle></svg>
```

## Quatro coisas que parecem linhagem
Os termos se misturam nas reuniões, e a confusão tem preço: compra-se uma ferramenta que responde a outra pergunta.

| Nome | O que registra | O que não diz |
|---|---|---|
| Linhagem | de quais dados este dado foi feito | se o valor está certo |
| Procedência | a história: entidades, atividades e responsáveis | vai além da derivação, mas não julga a qualidade |
| Trilha de auditoria | quem fez qual ação, e quando | como um valor virou outro |
| Dependência de execução | qual tarefa espera qual | se a tarefa leu mesmo a saída da anterior |

A última linha engana mais. Em um orquestrador, a tarefa B pode esperar a A por motivo de horário, sem ler nada dela. O contrário também ocorre: a B lê uma tabela que a A escreve, e ninguém declarou a espera. O grafo de tarefas não é o grafo dos dados, assunto que [aula:dag] retoma. A procedência com pessoas, fontes e datas é o tema da aula seguinte, [aula:fatofonte].

Na literatura de bancos de dados, "linhagem" e "procedência" aparecem muitas vezes como sinônimos. Cheney, Chiticariu e Tan abrem a revisão deles usando os dois nomes para a mesma informação [@cheney2009, p. 380]. O modelo OpenLineage usa um sentido operacional: observações de execuções de trabalhos, costuradas em um grafo pelos conjuntos de dados em comum [@olobjeto].

## Os autores discordam sobre quem deve preencher o catálogo
::: debate Coletar depois, publicar antes ou combinar o vocabulário
**Coletar depois.** Halevy e colegas rejeitam pedir que as equipes mudem de hábito. O Goods varre sistemas de arquivos e registros de execução e monta o catálogo sem interromper ninguém [@goods2016, p. 1]. O preço é a incerteza, que eles assumem como desafio de projeto [@goods2016, p. 3].

**Oferecer um serviço comum.** Hellerstein e colegas dizem que o metadado tradicional é estreito demais. Propõem guardar o contexto inteiro em três partes: aplicação (como interpretar os bytes), comportamento (como o dado foi criado e usado) e mudança (as versões) [@ground2017, p. 2]. Nesse desenho, a linhagem é uma fatia do comportamento, e o contexto nunca é apagado: atualizar seria apagar história [@ground2017, p. 3].

**Combinar um vocabulário pequeno.** Subramaniam e colegas atacam outro ponto. Para eles, um esquema livre deixa gravar sem esforço e torna a busca difícil; uma ontologia grande faz o oposto [@subramaniam2023, p. 2]. A proposta é dividir tudo em quem, o quê, quando, onde, por quê, como e relações.
:::

Cada um tem razão em uma condição. O primeiro escreve de um lugar com mais de 26 bilhões de conjuntos de dados e 1,6 bilhão de caminhos criados por dia [@goods2016, p. 3]. Nenhuma campanha de preenchimento alcança isso. O terceiro fala de pessoas de áreas diferentes procurando a mesma informação, e aí nenhuma varredura descobre o "por quê". Uma leitura prática, que é da aula: **colha tudo o que uma máquina pode saber e gaste a atenção das pessoas em quatro campos que ela não sabe: dono, significado, finalidade e aviso de uso.**

Entre organizações, o problema muda de novo, porque catálogos precisam conversar. O DCAT, recomendação do W3C na versão 3 de agosto de 2024, define um vocabulário comum para conjuntos de dados, distribuições, serviços e séries [@dcat3, seções 1 e 4]. Uma dissertação da UFMG registra que o governo federal brasileiro planejava adotar uma adaptação chamada DCAT-BR, ainda não implantada em novembro de 2024 [@oliveira2024, p. 120].

## A regra bancária cobra o efeito, e não a palavra
É comum ouvir que "o BCBS 239 exige linhagem". Procuramos no texto em inglês do documento, de janeiro de 2013: a palavra *lineage* não aparece nenhuma vez, nem *provenance*, nem *traceability*. O que ele pede é o que a linhagem ajuda a provar. O parágrafo 33 pede taxonomias e arquitetura integradas, com informação sobre as características dos dados. O 36 pede que o dado de risco seja conciliado com as fontes. O 37 trata um dicionário de conceitos como condição prévia [@bcbs2392013, pars. 33, 36 e 37].

A palavra entra dez anos depois, no relatório de acompanhamento. De 31 bancos de importância global avaliados com dados de junho de 2022, dois cumpriam todos os princípios, e o texto aponta que vários ainda não tinham taxonomia comum nem linhagem completa [@bcbs2023, pp. 1 e 5]. Em uma entrevista, a frase precisa é: "o princípio pede conciliação, dicionário e dono; a linhagem é a evidência que uso para mostrar os três".

# imagine
## O mapa de linhas acerta o caminho e esconde a viagem
A comparação com a estação acerta em dois pontos. O mapa não carrega passageiros, e o catálogo não carrega dados. E o mesmo desenho serve para os dois sentidos: para trás se procura a causa, para a frente se conta o estrago.

Ela engana em três.

**A linha de trem existe antes do trem.** Na linhagem é o contrário. A aresta costuma ser descoberta depois que um programa leu e escreveu. Um caminho que ninguém percorreu neste mês pode não estar no mapa, e continua existindo no código que roda uma vez por ano.

**O passageiro sai igual a como entrou.** O dado não. No caminho ele é somado, filtrado e trocado por um código. Por isso "passou por aqui" ainda não quer dizer "o defeito nasceu aqui", e a linhagem de coluna separa quem virou o valor de quem só decidiu quais linhas entrariam.

**O mapa da parede é atemporal.** Ele mostra que duas estações se ligam, não se o trem das 8h alcançou o das 9h. Uma tabela corrigida na terça não conserta o painel que a leu na segunda. A parte "Quebre de propósito" transforma essa diferença em código.

# preveja
## Quem avalia o próprio mapa costuma dar nota alta demais
A pergunta da aula tem resposta exata porque o dicionário está completo. Na vida real, a primeira previsão a fazer é sobre o próprio mapa: quanto dele falta? Há um indício público de que essa previsão sai otimista. No acompanhamento do Comitê de Basileia, os bancos se viam mais avançados na adoção dos princípios do que os supervisores os viam. Alguns se declaravam em conformidade plena enquanto tocavam programas de vários anos para corrigir problemas de qualidade [@bcbs2023, p. 6].

O relatório não mede linhagem isolada nem explica a causa da diferença. Ele anota que a maioria desses bancos lia os princípios de modo mais estreito que os problemas que enfrentava. A lição para sua previsão é de método: antes de confiar em "são duas origens", pergunte como se saberia que há uma terceira.

## As pessoas não procuram o metadado onde você o guardou
Outro erro de previsão é achar que um campo preenchido será encontrado. Subramaniam e colegas reuniram 155 perguntas que trabalhadores de dados fazem [@subramaniam2023, p. 3]. Depois levaram 27 delas a um questionário com 160 participantes, que diziam em que parte do catálogo procurariam cada informação [@subramaniam2023, pp. 7 e 10]. Compararam três divisões: a deles, a derivada do catálogo do Google Cloud e a derivada do DataHub.

Quando duas pessoas escolhem lugares diferentes para a mesma informação, a busca falha sem dar erro. A medida usada foi a entropia das respostas, dividida pelo máximo possível: 0 quer dizer que todos escolheram o mesmo lugar, e 1, que as escolhas se espalharam por igual. A média foi 0,60 na divisão por perguntas, 0,73 na do DataHub e 0,79 na do Google [@subramaniam2023, p. 10]. A resposta "não sei onde ficaria" apareceu em 20%, 30% e 33% dos casos, nessa ordem [@subramaniam2023, p. 10].

Leia o resultado pelos dois lados. A divisão nova melhora, e 0,60 ainda é muita discordância. Os autores do estudo são também os autores da proposta vencedora, e os outros dois esquemas foram deduzidos do que os produtos mostravam na época. O número compara vocabulários, e não os produtos inteiros.

## Procurar dado é mais do que digitar um nome
Koesten e colegas entrevistaram 20 pessoas de profissões variadas e analisaram buscas em um grande portal de dados. Descrevem a procura como um processo que inclui a tarefa, a busca, a avaliação do candidato e o uso [@koesten2017]. Na revisão de Chapman e colegas, a busca de conjuntos de dados aparece apoiada quase toda em palavras-chave sobre metadado publicado, com uma distância entre o que existe, o que a pessoa precisa e o que ela consegue achar e confiar [@chapman2019, p. 2 da versão aberta].

Para a previsão da aula, isso muda a ordem do trabalho. A função `origens` só começa depois que alguém achou a tabela certa. Se há três tabelas chamadas "multas", a linhagem perfeita da tabela errada é uma resposta errada, e muito convincente.

# rodar
## A pergunta "de onde veio" é um fecho transitivo
A função da aula anda de tabela em tabela até não haver mais ninguém. Em matemática, ela calcula o **fecho transitivo** do grafo: a menor relação que contém as arestas e, sempre que contém $(a,b)$ e $(b,c)$, contém também $(a,c)$. Se $R^{+}$ é o fecho de $E$, então

$$ \mathrm{impacto}(a) = \{\, b \mid (a, b) \in R^{+} \,\} \qquad \mathrm{origens}(b) = \{\, a \mid (a, b) \in R^{+} \ \text{e nenhuma aresta entra em } a \,\} $$

Uma junção comum anda um número fixo de passos. É por isso que a consulta de um passo da parte "Quebre de propósito" falha: ela calcula $E$, e a pergunta era sobre $R^{+}$. SQL resolve com recursão, a forma que [aula:cte] apresenta.

::: experimento O impacto em SQL, com um ciclo no meio
A tabela de arestas é a da aula, com uma aresta a mais: a de multas realimenta a de pessoas. Isso acontece quando um indicador calculado volta para o cadastro. Preveja: a consulta termina?
```sql rodar
CREATE TABLE aresta (de VARCHAR, para VARCHAR);
INSERT INTO aresta VALUES
  ('bronze_cadastro', 'silver_pessoas'),
  ('bronze_emprestimos', 'silver_emprestimos'),
  ('silver_pessoas', 'gold_multas'),
  ('silver_emprestimos', 'gold_multas'),
  ('gold_multas', 'painel_multas'),
  ('gold_multas', 'silver_pessoas');

WITH RECURSIVE frente(tabela) AS (
  SELECT 'bronze_cadastro'
  UNION
  SELECT a.para FROM frente AS f JOIN aresta AS a ON a.de = f.tabela
)
SELECT tabela FROM frente
WHERE tabela <> 'bronze_cadastro' ORDER BY tabela;
```
:::

Ela termina, e o motivo é uma palavra. `UNION` descarta linhas repetidas, e só linhas novas alimentam a rodada seguinte. Como o número de tabelas é finito, chega uma rodada sem novidade. Com `UNION ALL`, o par multas e pessoas geraria linhas para sempre. O mesmo defeito mora na função recursiva da aula: ela supõe um grafo sem ciclos e, com a aresta extra, chamaria a si mesma até o Python desistir com `RecursionError`.

Guardar a distância pede cuidado. Se a linha passa a ser (tabela, passos), a mesma tabela com 2 e com 5 passos são linhas diferentes, e o `UNION` deixa de proteger. O conserto é marcar os visitados, como no próximo programa.

## Sem memória, o trabalho cresce com os caminhos, e não com as tabelas
A função da aula também refaz trabalho. Quando dois caminhos chegam à mesma tabela, ela percorre tudo o que está atrás dela duas vezes. Em um mapa pequeno, ninguém nota. O experimento usa um mapa inventado em camadas: cada tabela é feita das duas da camada anterior, um formato comum em modelos com muitas junções.

::: experimento Trinta e sete tabelas, meio milhão de visitas
Conte as visitas de cada versão. As duas respondem certo; só uma responde a tempo.
```python rodar
def rede(camadas):
    vem_de = {"painel": ["t1a", "t1b"]}
    for i in range(1, camadas):
        for lado in "ab":
            vem_de[f"t{i}{lado}"] = [f"t{i + 1}a", f"t{i + 1}b"]
    return vem_de


def sem_memoria(vem_de, nome):
    return 1 + sum(sem_memoria(vem_de, p) for p in vem_de.get(nome, []))


def com_memoria(vem_de, inicio):
    vistos, pilha = {inicio}, [inicio]
    while pilha:
        for pai in vem_de.get(pilha.pop(), []):
            if pai not in vistos:
                vistos.add(pai)
                pilha.append(pai)
    return len(vistos)


print("camadas  tabelas  sem memória  com memória")
for n in (2, 5, 10, 18):
    mapa = rede(n)
    print(
        f"{n:7}  {2 * n + 1:7}  {sem_memoria(mapa, 'painel'):11}  {com_memoria(mapa, 'painel'):11}"
    )
```
:::

São duas escolhas por camada, então o número de caminhos dobra a cada uma. Contando também as visitas intermediárias, a versão sem memória faz $2^{n+1}-1$ chamadas para $n$ camadas, e a outra visita as $2n+1$ tabelas uma vez. Uma fila de visitados transforma um custo exponencial em um custo proporcional ao tamanho do mapa.

```svg alt="Rede de quatro camadas com duas tabelas em cada uma, todas ligadas à camada seguinte. À direita, dois contadores: tabelas 9 e visitas sem memória 31" legenda="Cada camada tem só duas tabelas e dobra o número de caminhos até o painel. Compare os dois contadores: o da memória cresce somando, o outro cresce dobrando."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M40 70L72 70" stroke="#6aaeff" stroke-width="2"/><path d="M40 70L72 150" stroke="#6aaeff" stroke-width="2"/><path d="M40 150L72 70" stroke="#6aaeff" stroke-width="2"/><path d="M40 150L72 150" stroke="#6aaeff" stroke-width="2"/><path d="M104 70L136 70" stroke="#6aaeff" stroke-width="2"/><path d="M104 70L136 150" stroke="#6aaeff" stroke-width="2"/><path d="M104 150L136 70" stroke="#6aaeff" stroke-width="2"/><path d="M104 150L136 150" stroke="#6aaeff" stroke-width="2"/><path d="M168 70L200 70" stroke="#6aaeff" stroke-width="2"/><path d="M168 70L200 150" stroke="#6aaeff" stroke-width="2"/><path d="M168 150L200 70" stroke="#6aaeff" stroke-width="2"/><path d="M168 150L200 150" stroke="#6aaeff" stroke-width="2"/><path d="M232 70L270 110" stroke="#6aaeff" stroke-width="2"/><path d="M232 150L270 110" stroke="#6aaeff" stroke-width="2"/><circle cx="24" cy="70" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="24" cy="150" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="88" cy="70" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="88" cy="150" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="152" cy="70" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="152" cy="150" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="216" cy="70" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="216" cy="150" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><rect x="266" y="92" width="36" height="36" rx="5" fill="#3b3413" stroke="#facc15" stroke-width="3"/><text x="284" y="150" font-size="15" fill="#facc15" text-anchor="middle">painel</text><text x="120" y="34" font-size="15" fill="#a9b7c6" text-anchor="middle">4 camadas</text><text x="352" y="70" font-size="30" fill="#34d399" text-anchor="middle" font-weight="700">9</text><text x="352" y="92" font-size="15" fill="#34d399" text-anchor="middle">tabelas</text><text x="352" y="184" font-size="30" fill="#fb8b8b" text-anchor="middle" font-weight="700">31</text><text x="352" y="206" font-size="15" fill="#fb8b8b" text-anchor="middle">visitas</text><text x="24" y="216" font-size="15" fill="#a9b7c6" text-anchor="start">origens à esquerda</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M270 110L216 70L152 150L88 70L24 150"/></circle></svg>
```

## Percorrer na hora ou guardar pronto
Há uma alternativa a percorrer: guardar o fecho inteiro em uma tabela e consultá-lo com um filtro. O preço aparece em uma conta. Em uma corrente de $n$ tabelas, cada uma é alcançada por todas as anteriores, e o fecho tem

$$ \sum_{i=1}^{n} (i-1) = \frac{n(n-1)}{2} $$

pares, contra $n-1$ arestas. Mil tabelas em fila dão 999 arestas e 499.500 pares. Uma aresta nova no meio pode criar centenas de milhares de pares.

O Goods enfrentou essa escolha com registros de execução enormes. A equipe trocou completude por eficiência: processou uma amostra dos acessos e guardou só as relações a poucos passos de distância, em vez do fecho verdadeiro [@goods2016, p. 5]. Para consultas de caminho mais complexas, exportava o catálogo todo dia para um sistema de grafos [@goods2016, pp. 10-11]. A consequência merece um aviso na tela: **uma lista de impacto vinda de um fecho parcial é um piso, e não o total.**

Repita em casa: troque `rede` por um mapa com três tabelas por camada e preveja a contagem antes de rodar. A soma geométrica de razão 3 dá $(3^{n+1}-1)/2$.

# linhas
## Por que a busca com memória acerta
A versão com memória é curta. Falta mostrar que ela devolve todas as tabelas de trás, e só elas.

::: lema A busca visita exatamente o que é alcançável
Em um grafo finito, com ou sem ciclos, `com_memoria` termina e o conjunto `vistos` é igual ao conjunto de pontos alcançáveis a partir do início. Cada ponto entra na pilha no máximo uma vez.
:::
::: demonstracao
**Termina.** Um ponto só entra na pilha quando não está em `vistos`, e entra nos dois no mesmo instante. Como nada sai de `vistos`, cada ponto entra na pilha no máximo uma vez. Cada volta do laço tira um ponto, então há no máximo $|V|$ voltas.

**Só alcançáveis.** O início é alcançável de si mesmo. Se `vistos` só tem alcançáveis e um ponto novo $p$ entra, é porque há uma aresta entre $p$ e um ponto retirado da pilha, que é alcançável. Logo $p$ também é.

**Todos os alcançáveis.** Suponha um alcançável fora de `vistos` no fim. No caminho do início até ele, tome o primeiro ponto $p$ de fora. O ponto $q$ que vem antes dele está em `vistos`, logo entrou na pilha e saiu dela. Ao sair, o laço olhou todos os vizinhos de $q$, inclusive $p$, e o teria acrescentado. Contradição.
:::

Cada aresta é olhada uma vez, quando seu ponto sai da pilha. O custo total é proporcional a $|V| + |E|$. A linha 9 da previsão da aula traz a ressalva que nenhuma prova cobre: o teorema fala do grafo **registrado**. Se falta uma aresta, a busca acerta a resposta da pergunta errada.

## Da coluna à coluna: quem virou o valor e quem escolheu as linhas
Na linhagem de coluna, a mesma palavra "depende" guarda duas relações. Considere o total de multas atrasadas por bairro. A coluna `multa` virou o total. A coluna `situacao` não aparece no resultado, mas mudar o que conta como atrasado muda o número.

O padrão OpenLineage separa as duas. **Direta**: o valor de saída foi derivado da coluna de entrada, por cópia, transformação ou agregação. **Indireta**: a coluna influenciou o resultado sem ser derivada nele, por junção, filtro, agrupamento, ordenação, janela ou condição [@olcoluna]. LineageX faz a mesma divisão com outros nomes: colunas que contribuem e colunas que são referidas [@lineagex2025, p. 3].

::: experimento Extrair a linhagem de coluna a partir do texto do SQL
O DuckDB sabe devolver a árvore de uma consulta em JSON. O programa anda nessa árvore e recolhe as referências a colunas. É um extrator mínimo, feito para ver o mecanismo: não trata subconsultas, CTE nem uniões.
```python rodar
import json
import duckdb


def refs(no, achadas):
    if isinstance(no, dict):
        if no.get("class") == "COLUMN_REF":
            achadas.add(".".join(no["column_names"]))
        if no.get("class") == "STAR":
            achadas.add("*")
        for filho in no.values():
            refs(filho, achadas)
    elif isinstance(no, list):
        for filho in no:
            refs(filho, achadas)
    return sorted(achadas)


def linhagem(sql):
    con = duckdb.connect()
    texto = con.execute("SELECT json_serialize_sql(?)", [sql]).fetchone()[0]
    no = json.loads(texto)["statements"][0]["node"]
    for coluna in no["select_list"]:
        nome = coluna["alias"] or refs(coluna, set())[0]
        print(f"{nome:8} direta:", refs(coluna, set()))
    outras = [no["from_table"], no["where_clause"], no["group_expressions"]]
    print("todas    indireta:", refs(outras, set()))


linhagem("""
    SELECT p.bairro, sum(e.multa) AS total
    FROM emprestimos e JOIN pessoas p ON e.pessoa_id = p.id
    WHERE e.situacao = 'atrasado'
    GROUP BY p.bairro""")
print()
linhagem("SELECT * FROM emprestimos e WHERE e.multa > 0")
```
:::

A primeira consulta sai certa: `total` vem de `multa`, e quatro colunas influenciam tudo de modo indireto. A segunda mostra o buraco clássico. O asterisco não diz quais colunas existem, e o texto sozinho não tem como saber. É preciso o esquema da tabela **naquele momento**, ou seja, um catálogo. LineageX nasceu desse problema: resolve o asterisco processando antes a consulta que criou a tabela citada e usa o plano do banco quando há conexão [@lineagex2025, pp. 2-4].

O nome `p.bairro` aparece como direta e como indireta, e está certo. O bairro é copiado para a saída e também decide os grupos.

::: teorema A tabela exagera, e não esquece
Seja $G_c$ o grafo de colunas, com arestas diretas e indiretas, e $G_t$ o grafo de tabelas que tem a aresta $(T, U)$ quando alguma coluna de $T$ se liga a alguma coluna de $U$. Se há caminho de uma coluna de $T$ até uma coluna de $U$ em $G_c$, há caminho de $T$ a $U$ em $G_t$. A volta é falsa.
:::
::: demonstracao
**Ida.** Tome o caminho $c_0, c_1, \dots, c_k$ e chame de $t(c_i)$ a tabela de $c_i$. Cada aresta $(c_i, c_{i+1})$ cria, por definição, a aresta $(t(c_i), t(c_{i+1}))$. A sequência das tabelas é um caminho em $G_t$.

**Volta.** Em pessoas há `telefone` e `bairro`. A tabela multas copia só `bairro`, e o painel lê multas. No grafo de tabelas, pessoas alcança o painel. No de colunas, `telefone` não alcança nada.
:::

A consequência é de uso. Para **avisar pessoas**, a linhagem de tabela é segura: no pior caso, alguém recebe uma mensagem à toa. Para **provar que um dado pessoal não chegou a um painel**, ela é inútil, porque acusa quase todos. E a proteção da ida depende de incluir as arestas indiretas. Uma ferramenta que só guarda as diretas pode dizer que mexer em `situacao` não afeta nada.

## Da linha à linha: uma conta que serve para várias perguntas
Na granularidade fina, a pergunta é quais linhas de entrada sustentam uma linha de saída. A resposta depende do que se sabe da transformação. Cui e Widom definem três classes [@cui2001, p. 4]:

- **distribuidora**: cada linha de entrada produz as suas saídas sozinha, como um filtro. A linhagem é a linha que produziu;
- **agregadora**: a entrada se divide em grupos, um por saída, como uma soma por bairro. A linhagem é o grupo;
- **caixa-preta**: nada se sabe. A linhagem é a entrada inteira.

Em estudos que eles chamam de informais, cerca de 95% das transformações de armazéns reais eram das duas primeiras classes ou composições delas [@cui2001, p. 4]. O número não vem com amostra nem método. Tome-o como impressão de especialistas, de uma época sem modelos de linguagem nem bibliotecas de aprendizado dentro do pipeline.

### Somar os jeitos, multiplicar as necessidades
Saber quais linhas participaram ainda é pouco. O total de um bairro pode existir por dois empréstimos independentes, ou por um empréstimo que precisa de um cadastro. Green, Karvounarakis e Tannen acharam uma álgebra que guarda essa diferença. Cada linha de entrada recebe uma etiqueta. Quando a consulta **junta** duas linhas, multiplique as etiquetas: as duas são necessárias. Quando **reúne** alternativas, some: qualquer uma serve [@green2007, p. 3].

::: definicao Semianel comutativo
É um conjunto $K$ com duas operações, $+$ e $\cdot$, e dois elementos, $0$ e $1$. As duas são associativas e comutativas, $0$ é neutro da soma, $1$ é neutro do produto, o produto se distribui sobre a soma e $0 \cdot a = 0$. Falta subtrair: é o que o separa de um anel.
:::

::: experimento Uma consulta, quatro perguntas
Há três empréstimos (`e1` a `e3`) e dois cadastros (`c1`, `c2`). A consulta junta os dois e projeta o bairro. O código dela não muda. Muda o significado de somar e multiplicar. A confiança de cada linha é um número inventado de 0 a 1.
```python rodar
def consulta(emprestimos, pessoas, mais, vezes):
    saida = {}
    for (pessoa, livro), x in emprestimos.items():
        for (codigo, bairro), y in pessoas.items():
            if pessoa == codigo:
                marca = vezes(x, y)
                if bairro in saida:
                    marca = mais(saida[bairro], marca)
                saida[bairro] = marca
    return dict(sorted(saida.items()))


emprestimos = {("p1", "Iracema"): "e1", ("p1", "Dom"): "e2", ("p2", "Dom"): "e3"}
pessoas = {("p1", "Centro"): "c1", ("p2", "Vila"): "c2"}


def marcar(tabela, valores):
    return {linha: valores[n] for linha, n in tabela.items()}


def rodar(titulo, valores, mais, vezes):
    e, p = marcar(emprestimos, valores), marcar(pessoas, valores)
    print(f"{titulo:10}", consulta(e, p, mais, vezes))


ids = ["e1", "e2", "e3", "c1", "c2"]
rodar("como", {i: i for i in ids}, lambda a, b: f"{a} + {b}", lambda a, b: f"{a}·{b}")
rodar("contagem", {i: 1 for i in ids}, lambda a, b: a + b, lambda a, b: a * b)
confianca = dict(zip(ids, [0.9, 0.4, 0.8, 0.7, 1.0]))
rodar("confiança", confianca, max, min)
sem_e1 = {i: int(i != "e1") for i in ids}
rodar("sem e1", sem_e1, lambda a, b: a + b, lambda a, b: a * b)
```
:::

Leia o Centro. A expressão `e1·c1 + e2·c1` diz: existe porque o cadastro `c1` se juntou ao empréstimo `e1`, ou porque se juntou ao `e2`. Com 1 em tudo, ela conta 2 linhas. Com mínimo no produto e máximo na soma, dá a confiança do melhor caminho, 0,7, limitada pelo cadastro. Com `e1` valendo 0, responde o que sobra se aquele empréstimo for apagado: o Centro continua, por causa do `e2`.

```svg alt="Duas rotas até a linha Centro: uma multiplica e1 por c1 e a outra multiplica e2 por c1, e um sinal de mais reúne as duas" legenda="Leia de baixo para cima. O sinal de vezes pede as duas linhas; o de mais aceita qualquer uma das rotas. O cadastro c1 está nas duas, então sem ele o Centro some."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="130" y="14" width="140" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="36" text-anchor="middle" font-size="15" fill="#e6edf3">Centro</text><circle cx="200" cy="88" r="17" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="95" font-size="22" fill="#facc15" text-anchor="middle" font-weight="700">+</text><text x="226" y="93" font-size="15" fill="#facc15" text-anchor="start">ou</text><path d="M200 70L200 52M196.1 60.1L200 52L203.9 60.1" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><circle cx="100" cy="150" r="17" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="100" y="157" font-size="22" fill="#c084fc" text-anchor="middle" font-weight="700">×</text><path d="M117 144L185 100M176.1 101.1L185 100L180.3 107.7" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><circle cx="300" cy="150" r="17" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="300" y="157" font-size="22" fill="#c084fc" text-anchor="middle" font-weight="700">×</text><path d="M283 144L215 100M219.7 107.7L215 100L223.9 101.1" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><text x="200" y="156" font-size="15" fill="#c084fc" text-anchor="middle">as duas juntas</text><rect x="20" y="210" width="96" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="68" y="232" text-anchor="middle" font-size="15" fill="#e6edf3">e1</text><rect x="152" y="210" width="96" height="34" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="232" text-anchor="middle" font-size="15" fill="#e6edf3">c1</text><rect x="284" y="210" width="96" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="332" y="232" text-anchor="middle" font-size="15" fill="#e6edf3">e2</text><path d="M70 208L92 168M84.7 173.2L92 168L91.5 177.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M180 208L114 166M118.7 173.7L114 166L122.9 167.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M220 208L286 166M277.1 167.0L286 166L281.3 173.7" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M330 208L308 168M308.5 177.0L308 168L315.3 173.2" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><text x="68" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">empréstimo</text><text x="200" y="262" font-size="15" fill="#fb8b8b" text-anchor="middle">cadastro</text><text x="332" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">empréstimo</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M200 208L286 166L300 150L210 95L200 52"/></circle></svg>
```

Por que uma expressão só responde a tudo? Porque trocar as etiquetas antes ou depois da consulta dá no mesmo.

::: teorema A troca de etiquetas comuta com a consulta [@green2007, p. 4]
Seja $h: K \to K'$ uma função entre semianéis comutativos com $h(0)=0$, $h(1)=1$, $h(a+b)=h(a)+h(b)$ e $h(a \cdot b)=h(a)\cdot h(b)$. Para toda consulta $q$ feita de seleção, projeção, junção e união, $q(h(R)) = h(q(R))$.
:::
::: demonstracao
Por indução no número de operações de $q$. Sem operação alguma, os dois lados são $h(R)$. Suponha válido para as partes menores, com etiquetas $R_1(t)$ e $R_2(t)$ para a linha $t$.

**União.** A etiqueta de $t$ é $R_1(t) + R_2(t)$, e $h(R_1(t) + R_2(t)) = h(R_1(t)) + h(R_2(t))$, que é a etiqueta calculada depois da troca.

**Projeção.** A etiqueta é a soma das etiquetas das linhas que viram $t$. A soma é finita, então repete-se o argumento da união. Se nenhuma linha vira $t$, a etiqueta é $0$ e $h(0)=0$. Uma linha cuja etiqueta vira $0$ depois da troca soma zero e não altera nada.

**Junção.** A etiqueta é $R_1(t_1) \cdot R_2(t_2)$, e $h$ preserva o produto.

**Seleção.** A etiqueta é multiplicada por $1$, se a linha passa, ou por $0$. Como $h(1)=1$ e $h(0)=0$, o resultado é o mesmo.
:::

Na prática: guarde a expressão uma vez e responda depois a perguntas que ninguém tinha feito. É a versão por linha do conselho da aula, de guardar o caminho e não só a resposta.

### Onde a álgebra para
Três limites são conhecidos.

**A forma da consulta importa.** Duas consultas equivalentes podem dar expressões diferentes. Cheney e colegas mostram um caso em que uma junção redundante muda a expressão de $t$ para $t^2 + t \cdot t'$ [@cheney2009, p. 387]. O que resiste à reescrita é o conjunto das testemunhas mínimas: os menores grupos de linhas que bastam para produzir a saída [@cheney2009, p. 385].

**Agregar quebra o modelo.** Etiquetar só linhas funciona até a soma da coluna `multa`. O valor depende de quais linhas existem, e Amsterdamer, Deutch e Tannen provam que a construção original não se estende às agregações mantendo a troca de etiquetas e o comportamento usual em conjuntos e multiconjuntos [@amsterdamer2011, p. 2]. A saída deles é etiquetar também os valores dentro da linha. O tema segue vivo: um trabalho de 2026 propõe tratar o `HAVING` dentro de semianéis com uma operação de diferença, sem os operadores extras [@sen2026, p. 1].

**Custa caro guardar.** É o próximo assunto.

## Capturar: ler o código, observar a execução ou garimpar registros
| Caminho | Vê | Não vê |
|---|---|---|
| Ler o código | tudo o que está escrito, inclusive o que roda uma vez por ano | nome de tabela montado na hora, código em outra linguagem |
| Observar a execução | o que leu e escreveu de fato, com hora | o que não rodou no período |
| Garimpar registros | o passado, sem instrumentar nada | o que o registro não guardou |

O OpenLineage reconhece os dois primeiros no próprio formato: há eventos de execução, emitidos quando o trabalho roda, e eventos de projeto, emitidos por um compilador ou por uma esteira e sem execução associada [@olobjeto]. Os dois se completam. Comparar um com o outro é também um teste: o que está no código e nunca rodou, e o que rodou e não está em código conhecido.

Na granularidade fina, o custo domina a decisão. As medidas abaixo vêm de estudos diferentes, com cargas e máquinas diferentes. Servem para ordem de grandeza, e não para um pódio.

| Sistema | Onde captura | Custo relatado |
|---|---|---|
| Titian (2015) | dentro do Spark | raramente acima de 30% do tempo [@titian2015, p. 216] |
| RAMP refeito no mesmo estudo | fora do motor | 2,3 vezes o tempo do Spark, em média [@titian2015, p. 218] |
| Newt no mesmo estudo | banco externo | até 86 vezes [@titian2015, p. 218] |
| Smoke (2018) | dentro dos operadores, em memória | consultas de linhagem em menos de 150 ms em visualizações [@smoke2018, p. 1] |

O padrão que atravessa a tabela: **capturar dentro do motor é barato e prende você a ele; capturar fora é portátil e caro.** Schabasser chegou ao mesmo dilema por outro caminho. Construiu na TU Wien um coletor externo, reutilizável entre motores, e concluiu que ele sofre quando a linhagem cresce. Em uma contagem de palavras, a linhagem aumentou dez vezes, e o volume dela pode passar o do dado original [@schabasser2024, pp. 83-84]. Ele termina recomendando soluções embutidas e filtros que limitem a captura à parte suspeita [@schabasser2024, pp. 63 e 84].

Há um meio-termo no nível da aplicação. Veloso, na UFMG, ligou ouvintes de eventos à camada que grava no banco de um sistema de laboratório, e gravou entidades, atividades e agentes como nós de um grafo [@veloso2024, pp. 32-35 e 65]. A dissertação descreve a captura como não intrusiva pela arquitetura; nas partes que lemos, não há medida de tempo que permita comparar com a tabela acima.

# quebre
## Uma aresta perdida estraga mais do que uma aresta
O erro da aula é olhar um passo só. O erro seguinte, mais difícil de ver, é andar todos os passos em um mapa incompleto. Suponha que a ferramenta registre cada aresta com probabilidade $p$, de modo independente. Se a origem está a $d$ passos por um único caminho, ela só é encontrada quando as $d$ arestas foram registradas:

$$ \Pr[\text{achar a origem}] = p^{\,d} $$

::: experimento Noventa por cento por aresta vira um terço na origem
Compare a fórmula com 20 mil sorteios. A semente é fixa, então a saída se repete.
```python rodar
import random


def acha_origem(passos, captura, sorteio):
    return all(sorteio.random() < captura for _ in range(passos))


def simular(passos, captura, vezes=20_000):
    sorteio = random.Random(8)
    achou = sum(acha_origem(passos, captura, sorteio) for _ in range(vezes))
    return achou / vezes


print("passos  captura  fórmula  simulado")
for captura in (0.99, 0.95, 0.90):
    for passos in (1, 5, 10):
        formula = captura**passos
        print(f"{passos:6}  {captura:7.2f}  {formula:7.3f}  {simular(passos, captura):8.3f}")
```
:::

Uma captura de 90% parece boa em um relatório. A dez passos, ela acha a origem em cerca de um terço das vezes. Isso muda o que se deve pedir a um fornecedor: a porcentagem de arestas não diz a porcentagem de caminhos. A independência é uma suposição da aula. Em geral as falhas se concentram em um sistema que ninguém instrumentou, e aí certas origens somem sempre, enquanto outras aparecem sempre.

## Os buracos conhecidos de uma ferramenta de verdade
A documentação da linhagem do Unity Catalog, atualizada em 23 de dezembro de 2026, lista os próprios limites. Ela é um bom roteiro de perguntas para qualquer produto [@databrickslin]:

- a linhagem **não sobrevive à troca de nome** de catálogo, esquema, tabela, visão ou coluna;
- RDDs e visões temporárias globais não são capturados;
- funções definidas pela pessoa aparecem no nível de tabela, e o que está dentro do corpo delas não aparece;
- mudanças feitas por `UPDATE`, `DELETE` ou `MERGE` em tabela temporária não entram;
- as tabelas de sistema guardam, por padrão, uma janela móvel de 395 dias. A tela do catálogo guarda mais: tudo o que foi capturado desde 1º de setembro de 2024.

O primeiro item merece um desenho à parte, porque é um erro de modelagem. O grafo usa o **nome** como identidade. Quando `gold_multas` vira `gold_penalidades`, nasce um ponto sem passado. A cura é a que [aula:rel] ensina para qualquer entidade: um identificador que não muda, com o nome como atributo que tem datas. Enquanto a ferramenta não faz isso, trocar um nome é uma mudança que se anuncia e se registra.

O último item cria um conflito com quem audita por consulta. Um trabalho anual roda uma vez a cada 365 dias; se atrasar pouco mais de um mês, a execução anterior já saiu das tabelas de sistema. Quem consulta por programa vê menos do que quem olha a tela, e pode concluir que o trabalho não existe.

## Um caminho no mapa não prova que o dado passou
O grafo da aula não tem datas. Suponha que alguém corrigiu o cadastro na terça, dia 2, e quer saber quais painéis já mostram a correção.

::: experimento O mesmo mapa, com e sem calendário
Cada execução leu uma tabela e escreveu outra em um dia. O programa compara o alcance ignorando os dias com o alcance que respeita a ordem deles.
```python rodar
execucoes = [  # (dia, lida, escrita)
    (1, "silver_pessoas", "gold_multas"),
    (2, "bronze_cadastro", "silver_pessoas"),
    (3, "gold_multas", "painel_multas"),
    (4, "silver_pessoas", "gold_multas"),
]


def frente_sem_tempo(inicio):
    alcance = {inicio}
    for _ in execucoes:
        for _, lida, escrita in execucoes:
            if lida in alcance:
                alcance.add(escrita)
    return sorted(alcance - {inicio})


def frente_no_tempo(inicio, ate):
    chegou = {inicio: 0}
    for dia, lida, escrita in sorted(execucoes):
        if dia <= ate and lida in chegou:
            chegou.setdefault(escrita, dia)
    chegou.pop(inicio)
    return chegou


print("sem tempo:", frente_sem_tempo("bronze_cadastro"))
print("até dia 3:", frente_no_tempo("bronze_cadastro", 3))
print("até dia 4:", frente_no_tempo("bronze_cadastro", 4))
```
:::

Sem o tempo, tudo parece atingido. Com ele, no dia 3 só `silver_pessoas` tem a correção: a tabela de multas foi escrita no dia 1, antes dela, e o painel leu essa versão velha. No dia 4 a correção chega às multas, e o painel ainda não rodou de novo.

A teoria de redes temporais tem nome para isso. Em uma rede com datas, a ligação deixa de ser transitiva: se $A \to B$ só ocorre depois de $B \to C$, nada passa de $A$ a $C$ [@holme2012, p. 2 da versão aberta]. O caminho que vale é o que **respeita o tempo**, com datas em ordem.

```svg alt="Linha do tempo de quatro dias com quatro faixas: cadastro, pessoas, multas e painel. A correção sai do cadastro no dia 2 para pessoas e chega a multas no dia 4. No dia 3 o painel lê multas, ainda na versão antiga" legenda="A correção é a seta verde. Siga da esquerda para a direita: no dia 3 o painel leu multas antes de a correção chegar lá, e ficou com o valor antigo."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M140 42V244" stroke="#2b3444" stroke-width="2"/><text x="140" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">dia 1</text><path d="M210 42V244" stroke="#2b3444" stroke-width="2"/><text x="210" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">dia 2</text><path d="M280 42V244" stroke="#2b3444" stroke-width="2"/><text x="280" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">dia 3</text><path d="M350 42V244" stroke="#2b3444" stroke-width="2"/><text x="350" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">dia 4</text><text x="10" y="75" font-size="15" fill="#e6edf3" text-anchor="start">cadastro</text><path d="M108 70H384" stroke="#334155" stroke-width="2"/><text x="10" y="125" font-size="15" fill="#e6edf3" text-anchor="start">pessoas</text><path d="M108 120H384" stroke="#334155" stroke-width="2"/><text x="10" y="175" font-size="15" fill="#e6edf3" text-anchor="start">multas</text><path d="M108 170H384" stroke="#334155" stroke-width="2"/><text x="10" y="225" font-size="15" fill="#e6edf3" text-anchor="start">painel</text><path d="M108 220H384" stroke="#334155" stroke-width="2"/><path d="M140 120L140 164M143.9 155.9L140 164L136.1 155.9" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M280 170L280 214M283.9 205.9L280 214L276.1 205.9" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M210 70L210 114M213.9 105.9L210 114L206.1 105.9" fill="none" stroke="#34d399" stroke-width="2.5" /><path d="M350 120L350 164M353.9 155.9L350 164L346.1 155.9" fill="none" stroke="#34d399" stroke-width="2.5" /><path d="M210 120H350" stroke="#34d399" stroke-width="5"/><circle cx="280" cy="220" r="7" fill="#fb8b8b"/><circle cx="350" cy="170" r="7" fill="#34d399"/><circle cx="210" cy="120" r="7" fill="#34d399"/><text x="272" y="264" font-size="15" fill="#fb8b8b" text-anchor="middle">leu a versão antiga</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M210 70V120H350V170"/></circle></svg>
```

Daí saem duas linhagens, e a equipe precisa das duas. A **de projeto** responde ao impacto futuro: se eu mudar isto, o que pode ser atingido? A **de execução**, com versão e hora, responde ao passado: este número, publicado na quarta, foi feito de qual versão? O Goods já guardava a primeira e a última vez em que cada dependência foi vista [@goods2016, p. 5]. Formatos de tabela com versões, tema de [aula:viagem], permitem anotar a versão exata que foi lida.

## Participar não é ser culpado
Achar as linhas de origem também não encerra a investigação.

::: experimento Seis linhas na linhagem, uma responsável
A média das multas subiu para 207,50. A linhagem devolve as seis linhas. O programa mede quanto a média mudaria sem cada uma.
```python rodar
multas = {"m1": 12, "m2": 15, "m3": 11, "m4": 14, "m5": 1180, "m6": 13}


def media(valores):
    return sum(valores) / len(valores)


total = media(multas.values())
print("média no painel:", round(total, 2))
print("linhagem da média:", sorted(multas))
print("quanto a média muda sem cada linha:")
for nome in multas:
    resto = [v for n, v in multas.items() if n != nome]
    print(f"  {nome}: {media(resto) - total:+8.2f}")
```
:::

As seis são origem com o mesmo direito, e uma delas puxa quase 200 reais. A linhagem **limita o lugar da busca**; a influência **ordena a busca**. Tirar uma linha por vez é a medida mais direta, e falha quando duas linhas erradas se escondem uma à outra. Schabasser relata a mesma tensão pelo lado do volume: a linhagem fina de um trabalho grande pode ser maior do que o próprio dado [@schabasser2024, p. 62].

## O ponto pintado de vermelho tinha nome e ramal
A rede de bibliotecas, as pessoas e os números desta cena são fictícios.

Segunda-feira, 8h52. O painel de multas amanheceu 74% mais alto: R\$ 14.640, contra R\$ 8.400 na sexta. Tainan, da equipe de dados, andou para trás no grafo e em nove minutos escreveu no canal geral, com 140 pessoas: "Achamos a origem. O erro vem do Cadastro". Embaixo, a imagem do catálogo, com um ponto em vermelho e o que o catálogo mostra ao lado de cada ponto: *dona: Iolanda, ramal 212*.

Até as onze, três diretorias tinham ligado para o 212.

Às quatro da tarde, a causa apareceu. Na sexta, a própria equipe de Tainan tinha mudado a limpeza que transforma `cadastro` em `pessoas`. Um campo vazio, que queria dizer "isenção em análise", passou a virar "não isenta". Eram 312 pessoas, a R\$ 20 cada: os R\$ 6.240 de diferença. O cadastro não tinha mudado uma linha. **O defeito estava na seta, e o vermelho estava no ponto.**

Tainan corrigiu a regra e avisou no canal da equipe dele, com nove pessoas. Na terça, Iolanda escreveu: "Tirem minhas tabelas do mapa. Quem precisar saber o que depende de mim me liga".

### O que o mapa perde quando um ponto se esconde
Ela podia pedir. As tabelas são da área dela, e quem não tem permissão vê um ponto fechado e para ali. Gilmar, dos empréstimos, só entendeu o tamanho do pedido quando simulou.

```python rodar
alimenta = {
    "cadastro": ["pessoas"],
    "emprestimos": ["multas", "ativas"],
    "pessoas": ["multas", "ativas"],
    "ativas": ["cartas", "edital"],
    "multas": ["painel_multas", "cobranca"],
    "edital": ["painel_prefeitura"],
}
da_iolanda = {"cadastro", "pessoas", "ativas"}


def impacto(inicio, fechadas=frozenset()):
    vistos, pilha = set(), [inicio]
    while pilha:
        for t in alimenta.get(pilha.pop(), []):
            if t not in vistos and t not in fechadas:
                vistos.add(t)
                pilha.append(t)
    return vistos


todas = impacto("emprestimos")
restam = impacto("emprestimos", da_iolanda)
print("mapa aberto: ", len(todas), sorted(todas))
print("mapa fechado:", len(restam), sorted(restam))
print("sumiram:     ", sorted(todas - restam))
```

A lista de quem Gilmar precisa avisar antes de mudar um código cai de sete para três. Some a tabela `ativas`, que é de Iolanda. Somem também três coisas que não são dela e que só se alcançam por ela: as cartas às leitoras, o edital da prefeitura e o painel que a prefeitura abre. O pedido de uma área encurtou a visão de outra.

### Quatro razões, nenhuma absurda
**Iolanda** tem uma equipe de duas pessoas. Aceitou pôr o nome no campo *dona* porque lhe disseram que ajudaria quem tivesse dúvida. Ganhou três ligações de diretoria por um erro alheio, e a correção foi lida por nove pessoas.

**Tainan** no mês anterior tinha sido cobrado por demorar dois dias em um caso parecido. Nove minutos pareciam a resposta certa a essa cobrança. Ele não escreveu "culpa". Escreveu "origem", palavra correta no grafo, e a diretoria leu outra.

**Gilmar** troca códigos a cada trimestre e já deixou a prefeitura sem painel uma vez.

**Samira**, a diretora, tinha respondido à mensagem de segunda com um "excelente, rápido!".

### Origem no grafo, culpa na cabeça
Por que "a origem é o cadastro" virou "a culpa é do cadastro"? Parte da resposta está em como distribuímos responsabilidade em uma corrente. Vanessa Cheung e colegas descreveram a pessoas no Reino Unido crimes em que alguém manda e outra pessoa executa. Em quatro estudos, com 90, 256, 136 e 384 participantes, o maior peso foi para quem executou, o elo mais perto do dano [@cheung2026, p. 12, 17, 24, 34 e 42 do manuscrito]. A intenção pesou mais que a proximidade. Em 2008, David Lagnado e Shelley Channon já tinham visto as notas de causa e de culpa subirem para ações intencionais e para acontecimentos mais tardios da sequência [@lagnado2008]. Desse último lemos o resumo.

São histórias de crime e de acidente, julgadas por gente de fora, e não painéis. A ponte é desta aula, e ela aponta um risco dos dois lados. O grafo destaca o **começo** da corrente. A intuição destaca a **última pessoa** que mexeu. Nenhum dos dois examinou a transformação do meio, que foi onde o erro nasceu.

Christopher Hood discutiu o que acontece quando a transparência encontra o medo da culpa. O resultado pode ser o contrário do pretendido [@hood2007], também lido no resumo. O pedido de Iolanda é isso em escala de quatro mesas. O mapa que expõe sem cuidado ensina as pessoas a sair do mapa.

### Três respostas ao pedido
- **Fechar as tabelas.** Respeita Iolanda e custa a Gilmar quatro avisos que ele nem saberá que faltaram.
- **Manter aberto e pedir paciência.** Não custa nada nesta semana. No trimestre que vem, o campo *dona* terá "equipe-cadastro", uma caixa que ninguém lê, e nenhuma linha dirá o que o campo vazio queria dizer.
- **Manter aberto e mudar o que se publica.** O alerta sai na hora e diz o que se sabe: "o painel de multas está errado, não usem; o caminho passa por quatro tabelas; próxima notícia às 11h". Nome de tabela só aparece com a causa confirmada em casos reais, e a dona é ouvida antes. A seta também ganha dono: quem mantém a transformação. E a correção sai no mesmo canal, para as mesmas pessoas, com quem errou assinando.

Escolheram a terceira. Tainan escreveu às 140: "Na segunda eu disse que o erro vinha do Cadastro. Não vinha. Fui eu que mudei a regra, na sexta. O Cadastro estava certo". Iolanda deixou as tabelas visíveis e trocou o nome dela pelo de um plantão da área, com telefone que alguém atende.

O preço apareceu em maio. Em um erro de verdade do Cadastro, a conversa com a dona atrasou a causa em quarenta minutos, e o painel ficou parado até lá. Samira perdeu a frase "em nove minutos sabemos de quem é". E, meses depois, uma das diretorias ainda chamava o ramal 212 quando um número parecia estranho. A correção alcançou as mesmas pessoas. Não apagou a primeira imagem.

::: exercicio Reescreva o alerta das 8h52
Você andou para trás no grafo. O painel de matrículas está 30% abaixo do normal, e o caminho passa por três tabelas: `inscricoes`, da Secretaria; `turmas`, que a sua equipe transforma; e `painel`. Você ainda não sabe a causa. Escreva a mensagem ao canal geral, em até cinco frases, e a mensagem particular à Secretaria, em até três.
:::
::: solucao
**Canal geral:** "O painel de matrículas está cerca de 30% abaixo do normal desde hoje cedo. Não usem o número até novo aviso; o de ontem, às 18h, está na página inicial. O caminho do dado tem três etapas, e estamos conferindo todas, a começar pela que é nossa. Ainda não sabemos a causa. Próxima notícia às 10h30, mesmo que nada tenha mudado."

**À Secretaria:** "O painel caiu 30%, e `inscricoes` está no caminho. Isso não quer dizer que o erro seja de vocês. Mudou alguma coisa desde ontem, e podem conferir comigo três inscrições que sumiram?"

**Correção, de 0 a 5.** Diz o que está errado e o que usar no lugar (1). Não aponta tabela nem área como causa antes da prova (1). Inclui a própria transformação entre as suspeitas (1). Marca a próxima notícia (1). Procura a dona com uma pergunta que se confere em casos, e não com uma acusação (1). Perde um ponto quem escreve "problema na origem".
:::

**Um degrau acima.** Uma principal repara que o catálogo pede dona para cada tabela e para nenhuma seta, e por isso todo erro de transformação cai sobre quem guarda o dado. Ela muda o formulário antes do próximo incidente. Quem dirige relê o próprio "excelente, rápido!". Samira premiou a velocidade de apontar, e não a de acertar, e cobrou os dois dias do mês anterior sem perguntar o que os tinha gastado. As três ligações para o ramal 212 também saíram da mesa da diretoria.

## Uma lista impecável de campos obrigatórios e o vocabulário solto
O catálogo público brasileiro oferece um caso documentado. Oliveira examinou o Portal Brasileiro de Dados Abertos em outubro de 2024 e contou 66 metadados em uso, 46 deles obrigatórios. Todos os campos obrigatórios da cartilha oficial estavam lá [@oliveira2024, p. 123]. Ainda assim, o filtro por formato de arquivo mostrava formatos inexistentes, prováveis erros de digitação, porque o campo aceitava qualquer texto [@oliveira2024, pp. 120-121]. E, entre os campos desejáveis que ela não encontrou, está a metodologia: justamente como o dado foi feito [@oliveira2024, p. 123].

O caso separa duas medidas que se confundem: campo **preenchido** e campo **útil**. Uma lista fechada de valores vale mais do que um campo obrigatório de texto livre. Fora do Brasil, Neumaier, Umbrich e Polleres automatizaram esse tipo de medida em mais de 260 portais, com 1,1 milhão de conjuntos, traduzindo o metadado de três programas diferentes para o vocabulário DCAT [@neumaier2016]. Em Brasília, Reis Júnior levou a procedência para perto da publicação: uma arquitetura que coleta, com o modelo PROV, o caminho de dados abertos da universidade e a publica junto deles [@reis2020].

## O modelo de linguagem lê o código, e a nota depende da régua
Ler código escrito em várias linguagens é o ponto fraco dos analisadores. É tentador entregar a tarefa a um modelo de linguagem. Três estudos recentes parecem se contradizer.

::: debate Mais de 97% ou menos de 60%?
**Li e colegas (2025)** relatam mais de 97% de acerto em linhagem de operador com um modelo de 405 bilhões de parâmetros e instruções elaboradas [@li2025, p. 12]. Os casos eram sintéticos, gerados por modelos a partir de roteiros, em parte do banco de testes TPC-H [@li2025, p. 9]. No mesmo teste, o analisador tradicional fez 98,62% em Python e 97,23% em SQL [@li2025, p. 12].

**Yin e colegas (2025)** usaram 50 programas de produção da Microsoft, em SQL, Python e C#, com 1.700 linhagens anotadas por especialistas. A nota deles zera quando o conjunto de colunas de origem não é exatamente o certo [@yin2025, pp. 3 e 5].

**Chen e colegas (2026)**, do mesmo grupo e com a mesma régua, dão 0,58 ao GPT-4o e 0,67 ao melhor modelo da tabela, na média por pipeline separado para teste [@chen2026, p. 3].
:::

Não há contradição. Mudaram o material (sintético ou de produção), a tarefa (uma consulta ou um programa inteiro em várias linguagens) e a régua (acerto por caso ou nota composta com zero por erro). O 0,58 não quer dizer 58% de linhagens certas. A pergunta útil para sua decisão é outra: **com meu código, quantas vezes o modelo inventa uma origem, e quem percebe?** O resultado de 2026 traz ainda uma medida de utilidade. Um agente que escreve SQL acertou 27,4% das perguntas que dependem de linhagem sem recebê-la, 75,0% com a linhagem extraída pelo modelo pequeno e 100% com a dos especialistas [@chen2026, p. 4]. Linhagem parcial ajudou muito, e o erro dela apareceu inteiro no resultado.

## O próprio catálogo falha
O catálogo é um sistema em produção, com dados que envelhecem. A equipe do Goods conta que, por duas vezes, precisou desligar por vários dias os coletores e os módulos de análise, porque o catálogo inchou com entradas de dados temporários já apagados [@goods2016, p. 8]. Apagar também tem custo: um arquivo temporário pode ser o único elo entre dois conjuntos importantes. Se a procedência dele se perde, não há de onde recalcular [@goods2016, p. 11].

E o mapa revela segredos. Saber que `folha_pagamento` alimenta `painel_demissoes` já conta algo. No Unity Catalog, quem não tem permissão vê um ponto mascarado e não consegue expandir o grafo a partir dele [@databrickslin]. A consequência é prática: a análise de impacto feita por uma pessoa mostra o que **ela** pode ver. Antes de uma mudança grande, peça a consulta a quem enxerga tudo.

# agora
## Exercícios, do primeiro passo à prova de qualificação
::: exercicio Ler o mapa
Uma organização registra: `a` alimenta `c`; `b` alimenta `c` e `d`; `c` alimenta `e`; `d` alimenta `e`. Quais são as origens de `e`? Qual é o impacto de `b`? Que tabela pode ser apagada sem afetar `d`?
:::
::: solucao
Origens de `e`: `a` e `b`, os únicos pontos sem aresta de entrada que chegam até ela. Impacto de `b`: `c`, `d` e `e`. Para `d`, só `b` importa, então `a`, `c` e `e` podem sair sem afetá-la. Atenção: `e` depende de `c`, e a pergunta era sobre `d`.
:::

::: exercicio Quanto a captura precisa acertar
Um relatório regulatório fica a 10 passos das origens, por um caminho único. Você quer achar cada origem com probabilidade de ao menos 95%. Que taxa de captura por aresta é necessária, supondo independência? E se um projeto encurtar o caminho para 4 passos?
:::
::: solucao
É preciso $p^{10} \ge 0{,}95$, logo $p \ge 0{,}95^{1/10} \approx 0{,}9949$. Com 4 passos, $p \ge 0{,}95^{1/4} \approx 0{,}9873$. Os erros permitidos passam de 5 para quase 13 em cada mil arestas. Encurtar o caminho rende como melhorar a ferramenta, e ainda reduz os lugares onde o dado pode estragar.
:::

::: exercicio Avisar ou provar
O telefone das pessoas entra em `silver_pessoas`. A linhagem de tabela diz que essa tabela alcança 40 painéis. A encarregada de dados pergunta em quais painéis há telefone. O que você responde com o que tem, e o que precisa buscar?
:::
::: solucao
Com a linhagem de tabela, dá para afirmar só o lado negativo: painéis **fora** da lista não recebem telefone por caminhos registrados. Sobre os 40, ela não decide. É preciso a linhagem de coluna, com arestas diretas, para achar cópias e transformações, e com as indiretas, para achar usos em filtros e junções. Há dois cuidados: a busca só vale para o que foi capturado, e um telefone copiado para um campo de texto livre muda de nome. Uma varredura do conteúdo dos painéis confere o resultado por outro caminho.
:::

::: exercicio Estimar o que ninguém viu
O registro de execuções mostra 180 arestas. Um analisador de código encontra 150. Elas têm 135 em comum. Quantas arestas existem ao todo? O que faz a estimativa errar?
:::
::: solucao
Se as duas capturas são independentes, a fração das arestas do código que o registro também viu estima a taxa do registro: $135/150 = 0{,}90$. Como ele viu 180, o total fica perto de $180/0{,}90 = 200$. A união tem 195, então faltariam cerca de 5.
```python rodar
registro = {f"a{i}" for i in range(1, 181)}
codigo = {f"a{i}" for i in range(1, 136)} | {f"a{i}" for i in range(181, 196)}

comuns = len(registro & codigo)
vistas = len(registro | codigo)
estimativa = len(registro) * len(codigo) / comuns
print("registro:", len(registro), "| código:", len(codigo), "| comuns:", comuns)
print("vistas por alguém:", vistas)
print("total estimado:", round(estimativa))
print("captura do registro:", round(comuns / len(codigo), 2))
```
A independência costuma falhar, e para o mesmo lado. O que é difícil para uma ferramenta costuma ser difícil para a outra, e uma planilha exportada à mão escapa das duas. As capturas ficam parecidas demais, e a conta **subestima** o total. Leia 200 como um piso.
:::

::: exercicio Duas contagens, uma dentro da outra
Uma fundação de museus vai desligar um servidor com 340 tabelas. Seguindo o código dos relatórios, a linhagem chega a 72. O registro de leituras de cinco semanas mostra 41, e todas estão entre as 72. (a) Quais tabelas você leva? (b) Que erro cada método comete? (c) Sete das 72 só existem no servidor antigo e não vêm de nenhuma fonte. O que elas são? Os números são inventados.
:::
::: solucao
**(a)** As 72, com a diferença tratada à parte. As 31 que o código cita e ninguém leu são perguntas, e não lixo.

**(b)** O código conta relatório que ninguém abre mais. O registro perde o que não rodou em cinco semanas, como a prestação de contas anual. Os erros apontam para lados opostos, e por isso o encaixe de uma lista na outra dá confiança: se aparecesse uma leitura **fora** das 72, haveria um consumidor que o código não mostra, e a lista maior cairia. Aqui, os dois métodos podem falhar juntos em um caso: a consulta feita à mão, uma vez por ano.

**(c)** Provavelmente são resultado, e não origem: tabelas calculadas ali mesmo, cuja receita mora em um programa do servidor. Copiar o conteúdo leva um número parado no tempo. É preciso levar a receita e refazê-las no destino. Confirme com quem mantinha o programa antes de chamá-las de resultado.

O que falta escrever ao lado da lista são os pontos cegos: o que o rastreio não abre, e que período as leituras não cobrem. Uma tabela esquecida pode entrar depois. Um ponto cego que ninguém escreveu vira surpresa.
:::

::: exercicio Duas consultas iguais, duas histórias
Considere $Q(x,y) \leftarrow R(x,y)$ e $Q'(x,y) \leftarrow R(x,y), R(x,z)$. Em $R$ há $(1,2)$, com etiqueta $t$, e $(1,3)$, com etiqueta $u$. Calcule a expressão de $(1,2)$ nas duas. Mostre que elas respondem igual à pergunta "a linha existe?" e diferente a "quantas vezes?".
:::
::: solucao
Em $Q$, a expressão é $t$. Em $Q'$, $z$ pode ser 2 ou 3, e a expressão é $t \cdot t + t \cdot u$. O exemplo é o de Cheney e colegas [@cheney2009, pp. 385 e 387].

**Existe?** Troque por verdadeiro ou falso, com "ou" na soma e "e" no produto: $(t \wedge t) \vee (t \wedge u) = t \vee (t \wedge u) = t$, pela absorção. São iguais para qualquer valor de $u$.

**Quantas vezes?** Com $t = u = 1$ em números naturais, a primeira dá 1 e a segunda dá 2. As consultas são equivalentes em conjuntos e não em multiconjuntos. Por isso a linhagem precisa dizer para qual das duas perguntas foi feita.
:::

::: exercicio Prova de qualificação: impacto sem recalcular tudo
O catálogo guarda o fecho $R^{+}$ de um grafo $E$. Chega a aresta nova $(a, b)$. (a) Dê uma fórmula para o novo fecho que não percorra o grafo. (b) Prove-a. (c) Explique por que a remoção de uma aresta não tem fórmula igualmente curta, e o que a expressão com somas e produtos oferece.
:::
::: solucao
**(a)** Seja $P$ o conjunto de $a$ com todos os que alcançam $a$, e $S$ o conjunto de $b$ com todos os que $b$ alcança. O novo fecho é $R^{+} \cup (P \times S)$.

**(b)** Todo par de $P \times S$ é ligado: vá até $a$, use a aresta nova, siga de $b$. Então ele pertence ao novo fecho. Para a outra inclusão, tome um par $(x, y)$ do novo fecho e um caminho entre eles. Se o caminho não usa $(a,b)$, o par já estava em $R^{+}$. Se usa, considere o trecho antes do **primeiro** uso: ele vai de $x$ até $a$ só com arestas antigas, logo $x \in P$. O trecho depois do **último** uso vai de $b$ até $y$ só com arestas antigas, logo $y \in S$. O argumento vale também quando há ciclos.

**(c)** Ao remover $(a,b)$, um par de $P \times S$ pode continuar ligado por outro caminho, e o fecho não guarda quantos caminhos havia. É preciso procurar de novo ou ter guardado mais. Com uma expressão por par, em um grafo sem ciclos, a remoção é trocar a etiqueta da aresta por 0 e ver se o resultado é 0: a troca comuta com a consulta. O preço é o tamanho da expressão, que cresce com o número de caminhos.
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Que fração da linhagem real de uma equipe o catálogo dela enxerga, e onde estão os buracos?

1. Escolha de 5 a 10 números publicados que alguém usa para decidir. Sorteie; não escolha os mais arrumados.
2. Para cada um, reconstrua a linhagem com a pessoa que mantém o processo, até as origens. Esta é a referência, e ela também erra: peça a uma segunda pessoa que refaça duas delas.
3. Compare com o catálogo, aresta por aresta. Conte acertos, faltas e sobras, separados por granularidade.
4. Classifique cada falta: nome trocado, arquivo manual, linguagem não lida, fora da janela, sem permissão.
5. Relate a fração de arestas **e** a de caminhos completos até a origem. A segunda é a que a decisão usa.

**Ameaças à validade.** São poucos casos, de uma equipe só. Quem reconstrói pode copiar o catálogo sem querer, então faça a etapa 2 antes de abri-lo. E a linhagem muda durante o estudo: fixe uma data.

# lembrar
## O que está resolvido e o que ainda se discute
**Até onde lemos.** Das 31 obras desta aula, cinco foram lidas só no resumo: a de Koesten e colegas, a de Neumaier e colegas, a de Reis Júnior, a de Lagnado e Channon e a de Hood. As outras foram lidas por inteiro ou nas partes que cada referência indica.

Percorrer o grafo está resolvido. Para consultas de seleção, projeção, junção e união, a teoria por linha está madura. O que continua em disputa fica nas bordas: agregação, código que não é SQL, custo e, principalmente, pessoas.

Um critério ajuda a separar promessa de capacidade. Pergunte sempre por quatro coisas: a **granularidade** (tabela, coluna ou linha), o **tipo de aresta** (direta, indireta), o **tempo** (projeto ou execução, com qual retenção) e a **cobertura** (medida como, contra qual referência). Quem responde às quatro sabe o que comprou.

::: aberto Linhagem por linha em consultas com agregação e condição
**Estado.** O trabalho de Sen e colegas, de 2026, define a procedência de consultas com `HAVING` em semianéis com diferença e a implementa no ProvSQL, com desempenho que os autores chamam de viável em um conjunto real [@sen2026, p. 1].
**Como investigar.** Meça tempo e tamanho das expressões nas consultas que sua organização roda de fato, e não só nas de um banco de testes.
**Ameaça.** Um conjunto pequeno esconde o crescimento das expressões.
**O que mudaria a conclusão.** Um custo próximo ao da consulta sem linhagem, em cargas grandes, faria a linhagem fina passar de exceção a padrão.
:::

::: aberto Extração em código de várias linguagens
**Estado.** Chen e colegas apontam como próximos passos avaliar com famílias de pipelines separadas e usar sinais do grafo e da execução, e não só o texto da resposta [@chen2026, p. 4].
**Como investigar.** Junte o que o modelo lê com o que a execução registra. Onde os dois discordam, chame uma pessoa. Meça quantas discordâncias eram erro do modelo e quantas eram código que não roda mais.
**Ameaça.** Programas parecidos no treino e no teste inflam a nota.
**O que mudaria a conclusão.** Um modelo que diga "não sei" na hora certa vale mais do que alguns pontos de média.
:::

::: aberto O que torna um conjunto de dados importante
**Estado.** O Goods usa o número de dependentes como sinal de importância e avisa que ele favorece demais dados consumidos de modo indireto por muitos processos, mesmo inúteis para a maioria das pessoas. Os autores tratam os fatores de importância como problema de pesquisa [@goods2016, p. 9].
**Como investigar.** Compare a ordem dada pelo grafo com a escolha de pessoas em tarefas reais, em mais de uma organização.
**Ameaça.** O uso passado reforça a si mesmo: o que aparece primeiro é mais usado.
**O que mudaria a conclusão.** Um sinal independente do uso, como certificação pela dona, que preveja melhor a escolha.
:::

::: limite O que não encontramos
Nesta busca, não encontramos um estudo independente que meça, em várias empresas, a fração da linhagem real que os produtos comerciais capturam. As porcentagens deste texto vêm de protótipos de pesquisa ou de testes dos próprios autores. A ausência na busca não prova que o estudo não exista.
:::

## Para a segunda-feira
1. Escolha um número que alguém usa para decidir. Ande para trás até a origem, com o catálogo e com uma pessoa. Anote onde os dois discordam.
2. No mesmo caminho, escreva quem é a dona de cada tabela **e quem mantém cada seta**. As setas costumam estar vazias.
3. Ligue para uma das donas. Ela sabe que o nome dela está ali?
4. Leia a última mensagem de erro que a sua equipe publicou. Ela apontava uma área antes de haver prova? A correção foi lida pelas mesmas pessoas?

## A frase para levar
Na aula, para trás é a causa e para a frente é o impacto. Agora cabe uma terceira parte: **e o mapa tem a sua própria margem de erro, que cresce a cada passo.** Quem apresenta uma linhagem deve dizer até onde ela enxerga. É o mesmo cuidado que a próxima aula pede para cada afirmação isolada, com fonte e data.
