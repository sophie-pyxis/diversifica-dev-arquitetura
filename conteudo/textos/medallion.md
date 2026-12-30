# ideia
## Uma camada é uma promessa que se pode testar
A parte curta diz que cada camada faz uma promessa. Falta dizer o que conta como promessa. "Dado de qualidade" não conta, porque ninguém consegue mostrar uma tabela que a descumpra. "Nenhum `id` aparece duas vezes" conta: ou é verdade, ou alguém acha o `id` repetido.

::: definicao Camada e contrato de camada
O **contrato** de uma camada é um conjunto de cinco respostas: o que pode entrar; que condições toda linha e toda tabela satisfazem (o **invariante**); o que cada linha representa; quem pode ler; por quanto tempo o dado fica e quem o apaga. Uma tabela **pertence** à camada quando satisfaz o contrato, qualquer que seja o nome do esquema em que foi gravada.
:::

A segunda frase da definição é a que mais muda a prática. Uma tabela chamada `silver.vendas` que nunca foi testada contra o invariante tem o nome da camada e mais nada. O nome é uma etiqueta; o contrato é uma propriedade. Esta leitura é da aula: a documentação dos fornecedores descreve o conteúdo típico de cada camada, mas não a trata como condição a verificar.

Para as vendas da loja, o contrato cabe em uma tabela:

| Pergunta | Bronze | Silver | Gold |
|---|---|---|---|
| O que entra | qualquer coisa que a origem mandar | linhas da bronze | linhas da silver |
| Invariante | igual ao recebido, com hora e origem | `id` único, `valor` inteiro, loja padronizada | total bate com a silver |
| Uma linha é | uma entrega | uma venda | uma loja |
| Quem lê | quem mantém a carga | analistas e outras tabelas | o painel do financeiro |
| Prazo | definido por finalidade | o da venda | recalculada todo dia |

Repare na terceira linha. A bronze conta **entregas**, e a silver conta **vendas**. Quem soma a bronze não erra por falta de limpeza, e sim por somar outra coisa. É o assunto de [aula:grao], visto de outro ângulo: mudar de camada costuma mudar o que a linha representa.

## A palavra é nova, a divisão é antiga
Separar o dado que chega do dado integrado e do dado pronto é prática do armazém de dados desde muito antes do lakehouse. A arquitetura de referência de um armazém já tem uma área de preparo, um núcleo integrado e recortes por departamento [@schneider2024plataformas, p. 2 do PDF]. O que mudou com o data lake foi o destino do bruto. No armazém clássico, a área de preparo era passagem. No lago, o bruto fica.

Ficar com tudo sem tratar, porém, também não funcionou. Terrizzano e colegas, da IBM, argumentaram em 2015 que um lago só com dado cru não dá agilidade: o trabalho de preparar é adiado, às vezes para muito longe do momento em que o dado foi obtido, e quem o recebeu já não lembra do contexto [@terrizzano2015, p. 2 do PDF]. A resposta da literatura foi guardar também etapas intermediárias, para não repetir o mesmo preparo em cada uso [@giebler2020, p. 2 do PDF]. Essas etapas ganharam vários nomes:

- **Lagoas** (*ponds*), propostas por Inmon: cinco áreas separadas, com cada dado em uma só de cada vez. Quando o dado avança, o original se perde [@giebler2020, p. 4 do PDF].
- **Zonas**: o dado é copiado de uma área para a outra, ou visto por meio de uma consulta guardada, e o bruto permanece [@giebler2020, p. 4 do PDF].
- **Medallion**: três zonas com nomes de medalha, na documentação da Databricks e da Microsoft [@databricksmedallion; @fabricmedallion].

Uma revisão de 2023 sobre data lakes reconhece justamente essas duas famílias, lagoas e zonas [@hai2023, p. 4]. O medallion é, nessa classificação, um modelo de zonas com três delas.

## Os autores não concordam sobre quantas zonas, nem sobre o que cada uma permite
Em 2020, Giebler e colegas compararam cinco modelos de zonas com necessidades tiradas de quatro usos reais de uma grande indústria: finanças, qualidade, manufatura e atendimento. Eram sete necessidades de função, como dado limpo, dado integrado, dado governado e possibilidade de escrever resultados de volta. Cada uma era atendida por ao menos um modelo, e nenhum modelo atendia a todas. Nenhum dos cinco trazia uma avaliação própria [@giebler2020, p. 4-5 do PDF].

Os autores propuseram então o **modelo de referência de zonas**, com seis: chegada, bruta, harmonizada, destilada, exploratória e de entrega. Todas podem ser omitidas, menos a bruta [@giebler2020, p. 6 do PDF]. Compare com as três medalhas (a correspondência é nossa, não dos autores):

| Zona | Camada mais próxima | O que se perde ao juntar |
|---|---|---|
| Chegada | nenhuma, ou bronze | o amortecedor para rajadas |
| Bruta | bronze | nada |
| Harmonizada | silver | nada |
| Destilada | silver ou gold | a fronteira entre o que serve a todos e o que serve a alguns |
| Exploratória | nenhuma | um lugar com prazo curto e poucas regras para testar |
| Entrega | gold | nada |

```svg alt="Seis zonas de cima para baixo: chegada, bruta, harmonizada, destilada, exploratória e entrega. Barras ao lado mostram bronze nas duas primeiras, silver na harmonizada e em parte da destilada, gold no resto da destilada e na entrega. A exploratória não tem camada. Uma linha tracejada passa entre harmonizada e destilada" legenda="Comece pela linha tracejada. Acima dela, o dado ainda serve a qualquer uso; abaixo, já foi moldado para alguns. As três medalhas não marcam essa linha. A correspondência entre os dois modelos é desta aula."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="20" y="20" width="150" height="32" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="95.0" y="41.0" fill="#e6edf3" font-size="15" text-anchor="middle">Chegada</text><rect x="20" y="62" width="150" height="32" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="95.0" y="83.0" fill="#e6edf3" font-size="15" text-anchor="middle">Bruta</text><rect x="20" y="104" width="150" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="95.0" y="125.0" fill="#e6edf3" font-size="15" text-anchor="middle">Harmonizada</text><rect x="20" y="146" width="150" height="32" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="95.0" y="167.0" fill="#e6edf3" font-size="15" text-anchor="middle">Destilada</text><rect x="20" y="188" width="150" height="32" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="95.0" y="209.0" fill="#e6edf3" font-size="15" text-anchor="middle">Exploratória</text><rect x="20" y="230" width="150" height="32" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="95.0" y="251.0" fill="#e6edf3" font-size="15" text-anchor="middle">Entrega</text><rect x="188" y="20" width="12" height="74" rx="4" fill="#fb8b8b"/><text x="210" y="62.0" fill="#fb8b8b" font-size="16" text-anchor="start" font-weight="700">Bronze</text><rect x="188" y="104" width="12" height="46" rx="4" fill="#6aaeff"/><text x="210" y="132.0" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">Silver</text><rect x="188" y="150" width="12" height="28" rx="4" fill="#facc15"/><rect x="188" y="230" width="12" height="32" rx="4" fill="#facc15"/><text x="210" y="251.0" fill="#facc15" font-size="16" text-anchor="start" font-weight="700">Gold</text><text x="210" y="170" fill="#facc15" font-size="15" text-anchor="start">parte de cada</text><text x="210" y="209" fill="#c084fc" font-size="15" text-anchor="start">sem camada</text><path d="M12 141H388" stroke="#e6edf3" stroke-width="2" stroke-dasharray="6 5"/><text x="388" y="112" fill="#a9b7c6" font-size="15" text-anchor="end">serve a</text><text x="388" y="133" fill="#a9b7c6" font-size="15" text-anchor="end">qualquer uso</text><text x="388" y="235" fill="#a9b7c6" font-size="15" text-anchor="end">moldado para</text><text x="388" y="256" fill="#a9b7c6" font-size="15" text-anchor="end">alguns usos</text></svg>
```

A linha tracejada é a contribuição mais útil daquele trabalho para quem usa medallion. As zonas acima dela são **independentes de uso** e preservam a informação original; as de baixo são **dependentes de uso** e aceitam perder informação para servir melhor a um grupo [@giebler2020, p. 6 do PDF]. No protótipo dos autores, a média por minuto das medições de um sensor fica abaixo da linha: ela é útil, mas não serve mais a quem precisa de cada medição [@giebler2020, p. 10 do PDF].

Há outras discordâncias que mudam o projeto:

| Questão | Uma posição | Outra posição |
|---|---|---|
| Analista lê a bronze? | não, ela alimenta a silver [@databricksmedallion] | cientista de dados pode ler a zona bruta [@giebler2020, p. 7-8 do PDF] |
| A bronze é uma cópia? | sim, acrescentada aos poucos [@databricksmedallion] | nem sempre: um atalho para a origem evita copiar [@fabricmedallion] |
| A bronze é imutável? | sim: guarda-se como chegou, sem alterar [@fabricmedallion] | não: volume e lei obrigam a alterar e apagar [@giebler2020, p. 6-7 do PDF] |
| A silver tem modelo definido? | é comum começar a modelar ali [@databricksmedallion] | sim, um padrão único, como dimensional ou Data Vault [@giebler2020, p. 8 do PDF] |

O atalho merece atenção. Se a bronze aponta para o arquivo da origem em vez de copiá-lo, ela deixa de ser prova do que chegou: a origem muda, e a "bronze" muda junto. O atalho economiza espaço e abre mão da principal promessa da camada. Serve quando a origem já guarda a própria história.

## Cinco coisas com que a camada é confundida
**Com o ambiente.** Desenvolvimento, teste e produção separam versões do programa. Bronze, silver e gold separam estados do dado. Existe bronze em cada ambiente.

**Com o modelo de dados.** Dizer "gold" não diz se a tabela é estrela, tabela larga ou cubo. O estudo de caso de Schneider e colegas em uma indústria encontrou zonas funcionando bem com modelagem informal, feita caso a caso e desnormalizada de propósito [@schneider2024caso, p. 5 do PDF]. A dissertação de mestrado de Fischer usa Data Vault na silver e estrela na gold [@fischer2025, p. 85]. As duas usam camadas; o modelo é outra decisão, tratada em [aula:tresmod].

**Com o sigilo.** Bronze não quer dizer "secreto", nem gold "liberado". O modelo de referência põe uma parte protegida **dentro de cada zona**, e o dado pessoal anda de parte protegida em parte protegida até ser descaracterizado [@giebler2020, p. 6-7 do PDF].

**Com a importância.** Um dado pode ser gold para uma equipe e matéria-prima para outra. Em organizações com vários domínios, a gold de um vira entrada do vizinho.

**Com a linhagem.** Saber que uma tabela é silver não diz de quais linhas ela veio. Isso é registro à parte, assunto de [aula:catalogo].

## O que se sabe com evidência, e o que é recomendação
A própria Databricks escreve que seguir o medallion é boa prática recomendada, e não requisito [@databricksmedallion]. Nesta pesquisa não encontramos um estudo controlado que compare equipes com três camadas e equipes com outra organização. O que encontramos foi mais modesto:

- o modelo de zonas foi derivado de usos de uma única indústria e testado em um protótipo feito pelos próprios autores [@giebler2020, p. 9-10 do PDF];
- um estudo de caso, com duas entrevistas de 45 a 60 minutos na mesma empresa, relatou satisfação com as zonas após alguns meses de uso [@schneider2024caso, p. 2-5 do PDF];
- uma dissertação avaliou seu projeto com um arquiteto experiente, que achou **duas** zonas suficientes para a maior parte das análises daquele domínio [@fischer2025, p. 81].

A última linha é a mais instrutiva, porque discorda. A conclusão honesta é que camadas resolvem um problema bem descrito, o preparo repetido, e que o número três não tem prova a favor. As próximas partes trocam a recomendação por contas que você pode refazer com os seus números.

# imagine
## A cozinha acerta na ordem e engana no gasto
A analogia acerta em três pontos. O preparo acontece uma vez e serve a vários pratos. O legume estragado é separado em um lugar visível, e não some. E quem erra o molho volta uma etapa, não a cadeia inteira.

Ela engana em um ponto importante: **ingrediente acaba, dado não**. A cenoura cortada deixa de existir inteira. A venda limpa continua existindo suja na bronze. Por isso o restaurante não consegue refazer o prato de terça-feira, e você consegue refazer a gold de terça-feira, desde que tenha guardado duas coisas: o que chegou e a receita daquele dia. A despensa sozinha não refaz nada. O código que transforma também precisa de versão.

A mesma diferença tem um lado incômodo. Comida velha avisa: cheira mal, ocupa espaço, alguém joga fora. Dado velho não avisa. O nome e o endereço de quem comprou uma vez há oito anos continuam na prateleira de baixo, e ninguém passa por ali. A parte "Quebre de propósito" volta a isso.

O que a analogia esconde de vez é **quem decide**. Na cozinha, todo mundo reconhece um legume estragado. Em dados, "estragado" é escolha: a venda de 400 reais é um erro de digitação ou a melhor cliente do mês? A bancada não descobre a resposta. Ela aplica a que alguém escreveu.

# preveja
## "Tirou as repetidas" costuma significar menos do que se pensa
A previsão da parte curta dá certo porque as duas entregas da venda 1 são **idênticas** em `id`, `loja` e `valor`. `DISTINCT` compara a linha inteira. Se a origem reenviar a venda com o valor corrigido, as duas linhas passam a ser diferentes, e as duas ficam. Antes de rodar, preveja os dois totais:

```sql rodar
CREATE TABLE bronze (id TEXT, valor TEXT, recebido_em TEXT);
INSERT INTO bronze VALUES
  ('1', '30', '2026-03-02 08:00'),
  ('1', '35', '2026-03-02 09:10'),
  ('2', '45', '2026-03-02 08:00');
SELECT 'DISTINCT' AS regra, count(*) AS linhas,
       sum(CAST(valor AS INTEGER)) AS total
FROM (SELECT DISTINCT id, valor FROM bronze)
UNION ALL
SELECT 'última por id', count(*), sum(CAST(valor AS INTEGER))
FROM (SELECT * FROM bronze
      QUALIFY row_number() OVER
        (PARTITION BY id ORDER BY recebido_em DESC) = 1)
ORDER BY regra;
```

O `DISTINCT` contou três vendas e somou 110. A regra por chave contou duas e somou 80. As duas consultas "tiram repetição", e só a segunda garante o invariante que interessa, `id` único. A lição geral: escreva a promessa como condição sobre a **chave** e teste a condição, em vez de confiar no nome da operação. A regra também precisa dizer qual linha vence, e "a última recebida" é uma escolha: se as entregas chegam fora de ordem, a última recebida pode ser a mais antiga na origem. A aula [aula:incremental] trata disso.

## O que some sem aviso é a linha que não se deixa comparar
Outra previsão que falha: separar aceitas com uma condição, recusadas com a negação dela, e supor que as duas juntas dão o total.

```sql rodar
CREATE TABLE bronze (id INTEGER, valor INTEGER);
INSERT INTO bronze VALUES (1, 30), (2, -5), (3, NULL);
SELECT
  (SELECT count(*) FROM bronze) AS entrou,
  (SELECT count(*) FROM bronze WHERE valor > 0) AS aceitas,
  (SELECT count(*) FROM bronze
   WHERE NOT (valor > 0)) AS com_not,
  (SELECT count(*) FROM bronze
   WHERE (valor > 0) IS NOT TRUE) AS com_is_not_true;
```

Entraram três linhas. Uma foi aceita, uma foi recusada por `NOT (valor > 0)`, e a terceira não está em lugar nenhum. Comparar ausência com zero dá "desconhecido", e tanto `WHERE condição` quanto `WHERE NOT condição` só deixam passar o que é verdadeiro. É a lógica de [aula:null] agindo sobre uma tabela de rejeitados. `IS NOT TRUE` recolhe o falso e o desconhecido, e a conta fecha.

## O erro de dados é visto tarde, e quase sempre por outra pessoa
Sambasivan e colegas entrevistaram 53 profissionais de inteligência artificial na Índia, em países da África e nos Estados Unidos. Chamaram de **cascata de dados** a sequência de efeitos ruins que um problema no dado provoca mais adiante. Dos entrevistados, 92% relataram ao menos uma, e 45,3%, duas ou mais no mesmo projeto [@sambasivan2021, p. 2 do PDF]. A propriedade que importa aqui é a primeira que os autores listam: as cascatas são **opacas**, sem indicador claro que mostre a origem [@sambasivan2021, p. 5 do PDF].

O estudo tem limites que convém dizer. É relato de quem viveu o caso, não medição; a amostra foi escolhida em áreas de alto risco, como saúde e conservação; e trata de aprendizado de máquina, não de painéis. Ele sustenta que o problema é comum e tardio, não que camadas o resolvam. O que a camada pode oferecer, e isto é inferência da aula, é um ponto intermediário em que a pergunta "já estava errado aqui?" tem resposta.

# rodar
## A silver se paga a partir de quantos leitores?
Uma camada a mais custa: grava, ocupa espaço e atrasa. Ela economiza quando várias tabelas prontas repetiriam o mesmo preparo. Dá para achar o ponto de virada.

Sejam $k$ tabelas prontas alimentadas pela mesma origem. Em unidades de custo por execução: $R_b$ é ler a bronze, $C$ é limpar, $W$ é gravar a silver, $R_s$ é ler a silver. Sem a camada, cada tabela lê e limpa por conta própria. Com ela, lê-se e limpa-se uma vez.

$$ \text{sem} = k\,(R_b + C) \qquad \text{com} = R_b + C + W + k\,R_s $$

A silver compensa quando

$$ k > \frac{R_b + C + W}{R_b + C - R_s} $$

desde que o denominador seja positivo, isto é, que ler a silver custe menos do que ler a bronze e limpar. Se não custar, a camada nunca se paga por este critério.

Com números inventados: $R_b = 10$, $C = 6$, $W = 4$, $R_s = 3$. O limite é $20/13 \approx 1{,}54$, e a camada vale a partir de **duas** tabelas. Agora uma limpeza trivial sobre um dado que já chega bem formado: $R_b = 10$, $C = 1$, $W = 4$, $R_s = 9$. O limite sobe para $15/2 = 7{,}5$, e são precisas **oito**. A pergunta "duas ou três camadas?" tem resposta diferente para cada origem, e a mesma empresa pode ter as duas.

Gravar não é detalhe. Em um retrato da frota do Amazon Redshift, os comandos que criam tabela a partir de consulta eram 1,9% das consultas e 16,4% do tempo total de execução [@vanrenen2024, p. 3696]. O estudo é de um fornecedor sobre o próprio produto e não diz quais dessas tabelas eram camadas. Ele mostra onde procurar o custo: em quem grava, e não só em quem consulta.

A conta tem uma parcela que fica de fora por ser difícil de medir: o custo de $k$ equipes escreverem a mesma regra de $k$ jeitos. Suponha, como ilustração, que cada equipe reproduza a regra corretamente com probabilidade 0,9, sem combinar com as outras. Com oito equipes, a chance de todas concordarem é $0{,}9^8 \approx 0{,}43$. É mais provável haver divergência do que não haver. A silver vale também por isso, mesmo quando a conta de máquina não fecha.

## O atraso se soma, e o relógio pesa mais que o processamento
Quantos minutos separam a venda no caixa do número no painel? Muita gente soma o tempo de execução das etapas. Falta a **espera**.

Se uma etapa roda a cada $P$ minutos e o dado chega em um instante qualquer desse intervalo, ele espera em média $P/2$. Depois, a etapa leva $d$ para terminar. Com três etapas em relógios independentes:

$$ \text{atraso médio} = \sum_{i=1}^{3} \left( \frac{P_i}{2} + d_i \right) $$

Se a segunda etapa começa quando a primeira termina, e a terceira quando a segunda termina, só há uma espera:

$$ \text{atraso médio} = \frac{P_1}{2} + \sum_{i=1}^{3} d_i $$

```python rodar
from random import Random


def idade(periodos, duracoes, encadeada, voltas=40000):
    sorte = Random(7)
    soma = 0.0
    for _ in range(voltas):
        t = nasceu = sorte.uniform(0, 10_000)
        for i, (p, d) in enumerate(zip(periodos, duracoes)):
            if i == 0 or not encadeada:
                fase = sorte.uniform(0, p)
                t += (fase - t) % p
            t += d
        soma += t - nasceu
    return soma / voltas


periodos, duracoes = [60, 60, 60], [5, 10, 5]
print("minutos entre o fato e a gold, em média")
for nome, junto in (("três relógios", False), ("um relógio, em cadeia", True)):
    conta = sum(duracoes) + (30 if junto else 90)
    medido = idade(periodos, duracoes, junto)
    print(f"{nome}: conta {conta}, simulado {medido:.0f}")
```

O processamento soma 20 minutos nos dois casos. A espera soma 90 minutos em um e 30 no outro. Encadear cortou mais da metade do atraso sem comprar máquina. A simulação sorteia a posição de cada relógio a cada volta; na vida real as posições são fixas, e o atraso pode ser pior ou melhor que a média, conforme a sorte dos horários escolhidos. A aula [aula:agendadado] mostra como disparar uma etapa pelo fim da anterior.

```svg alt="Duas barras de tempo. A de cima alterna três esperas de 30 minutos com processamentos de 5, 10 e 5, no total de 110. A de baixo tem uma espera de 30 e os mesmos processamentos, no total de 50" legenda="Compare só os trechos vazados, que são espera. O processamento, cheio, é igual nas duas barras. A diferença inteira vem dos relógios."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="16" y="36" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">Três relógios</text><rect x="16.0" y="46" width="98.9" height="34" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="66.2" y="69" fill="#fb8b8b" font-size="15" text-anchor="middle">30</text><rect x="116.4" y="46" width="15.2" height="34" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="133.1" y="46" width="98.9" height="34" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="183.3" y="69" fill="#fb8b8b" font-size="15" text-anchor="middle">30</text><rect x="233.5" y="46" width="32.0" height="34" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="266.9" y="46" width="98.9" height="34" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="317.1" y="69" fill="#fb8b8b" font-size="15" text-anchor="middle">30</text><rect x="367.3" y="46" width="15.2" height="34" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="16" y="118" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">Um relógio, em cadeia</text><rect x="16.0" y="128" width="98.9" height="34" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="66.2" y="151" fill="#fb8b8b" font-size="15" text-anchor="middle">30</text><rect x="116.4" y="128" width="15.2" height="34" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="133.1" y="128" width="32.0" height="34" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="166.5" y="128" width="15.2" height="34" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="191.27272727272728" y="151" fill="#e6edf3" font-size="15" text-anchor="start">50 min</text><text x="384" y="98" fill="#e6edf3" font-size="15" text-anchor="end">110 min</text><rect x="16" y="196" width="18" height="18" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="42" y="210" fill="#a9b7c6" font-size="15" text-anchor="start">espera média pelo próximo horário (30)</text><rect x="16" y="222" width="18" height="18" fill="#34d399"/><text x="42" y="236" fill="#a9b7c6" font-size="15" text-anchor="start">processamento (5, 10, 5)</text></svg>
```

O caso industrial já citado fez a escolha oposta por dinheiro. As etapas eram de processamento contínuo, mas a equipe as ligava em intervalos, por exemplo uma vez por dia, porque o uso não tinha pressa [@schneider2024caso, p. 4 do PDF]. Atraso é uma compra: a pergunta é quem precisa dele menor e quanto isso vale.

## Duas golds prontas podem ter lido silvers diferentes
A gold de vendas terminou às 6h10. A gold de comissões, às 6h40. Entre as duas, a silver recebeu uma correção. As duas tabelas estão certas em relação ao que leram, e a comissão não bate com a venda. Nenhum teste dentro de cada tabela percebe.

A camada promete coisas sobre **uma** tabela. Coerência **entre** tabelas é outra promessa, e precisa ser escrita à parte. Há dois jeitos comuns de cumpri-la. O primeiro é fixar a versão: a rotina anota a versão da silver no começo e todas as golds daquela rodada leem essa versão, o que [aula:viagem] torna possível. O segundo é deixar o motor cuidar da ordem: em um conjunto de camadas declaradas juntas, o sistema atualiza cada uma sobre uma foto já confirmada das anteriores. A garantia, no texto do Enzyme, vale para dependências **dentro** do mesmo conjunto [@yadav2026, p. 3 do PDF]. Golds de equipes diferentes voltam a depender de combinação.

Em qualquer dos dois, grave na gold a versão da silver que a produziu. É uma coluna, e transforma "os números não batem" em uma comparação de dois inteiros. A aula [aula:lakehouse] mostra o que falta para a garantia cobrir várias tabelas de uma vez.

## Refazer é a prova de que a bronze serve para alguma coisa
A promessa mais cara da bronze é permitir outra leitura do passado. Teste-a. Abaixo, a regra 1 só entende números; semanas depois alguém descobre que uma loja escreve `R$ 45` e publica a regra 2.

```sql rodar
CREATE TABLE bronze AS
SELECT * FROM (VALUES (1, '30'), (2, 'R$ 45'), (3, '20'))
  AS t(id, valor);
CREATE TABLE silver_v1 AS
SELECT id, TRY_CAST(valor AS INTEGER) AS valor
FROM bronze WHERE TRY_CAST(valor AS INTEGER) IS NOT NULL;
CREATE TABLE silver_v2 AS
SELECT id, CAST(replace(valor, 'R$ ', '') AS INTEGER) AS valor
FROM bronze;
SELECT 'v1' AS regra, count(*) AS vendas, sum(valor) AS total
FROM silver_v1
UNION ALL
SELECT 'v2', count(*), sum(valor) FROM silver_v2
ORDER BY regra;
```

Com a bronze guardada em texto, a venda 2 volta: de 50 para 95. Se a carga tivesse convertido o valor na entrada e descartado o que não virasse número, a venda 2 não existiria em nenhuma camada. É por isso que a Databricks recomenda guardar a maior parte dos campos da bronze como texto ou em um tipo flexível [@databricksmedallion], e que a equipe do caso industrial gravava cada mensagem inteira em **uma** coluna de texto, para que nenhuma conversão arriscada acontecesse na chegada [@schneider2024caso, p. 4 do PDF].

Faça o teste na sua base: escolha uma tabela silver, apague uma cópia dela em ambiente de teste e refaça tudo a partir da bronze. Se o resultado não for igual, a bronze não é a fonte da silver, e é melhor descobrir isso antes de precisar. A aula [aula:backfill] cuida do procedimento.

# linhas
## O que a silver pode responder é decidido na linha que joga algo fora
Olhe o `SELECT` da silver como uma função: entra uma bronze, sai uma silver. Quando duas bronzes diferentes produzem a **mesma** silver, a diferença entre elas foi apagada. Nenhuma consulta feita só sobre a silver a recupera. Essa observação tem nome e teoria.

::: definicao Determinação [@nash2010]
Uma camada $f$ **determina** uma pergunta $q$ quando, para quaisquer duas bases $B_1$ e $B_2$, se $f(B_1) = f(B_2)$, então $q(B_1) = q(B_2)$.
:::

Em palavras: quem enxerga só o resultado de $f$ tem informação bastante para saber a resposta de $q$. Nash, Segoufin e Vianu estudam o caso em que $f$ é um conjunto de consultas guardadas, o que descreve muito bem uma camada [@nash2010, p. 1 do PDF].

::: teorema A pergunta cabe na camada se, e só se, a camada a determina
Existe uma função $r$ com $q(B) = r(f(B))$ para toda base $B$ se, e somente se, $f$ determina $q$.
:::
::: demonstracao
Se $r$ existe e $f(B_1) = f(B_2)$, então $q(B_1) = r(f(B_1)) = r(f(B_2)) = q(B_2)$. Logo $f$ determina $q$.

Na outra direção, suponha que $f$ determina $q$. Para cada valor $s$ que $f$ pode produzir, escolha uma base $B$ com $f(B) = s$ e defina $r(s) = q(B)$. A escolha não importa: qualquer outra base $B'$ com $f(B') = s$ dá $q(B') = q(B)$, pela hipótese. Então $r(f(B)) = q(B)$ para toda $B$.
:::

O programa mostra dois mundos com a mesma gold por loja. Quem só tem a gold não consegue dizer quanto se vendeu na segunda-feira, porque os dois mundos dão respostas diferentes a essa pergunta e a mesma tabela por loja:

```python rodar
def por_loja(vendas):
    total = {}
    for loja, dia, valor in vendas:
        total[loja] = total.get(loja, 0) + valor
    return dict(sorted(total.items()))


def por_dia(vendas):
    total = {}
    for loja, dia, valor in vendas:
        total[dia] = total.get(dia, 0) + valor
    return dict(sorted(total.items()))


mundo_a = [("centro", "seg", 30), ("norte", "ter", 45)]
mundo_b = [("centro", "ter", 30), ("norte", "seg", 45)]
print("gold por loja:", por_loja(mundo_a), por_loja(mundo_b))
print("mesma gold?  ", por_loja(mundo_a) == por_loja(mundo_b))
print("por dia:     ", por_dia(mundo_a), por_dia(mundo_b))
```

::: teorema O alcance só encolhe
Se a gold é calculada só da silver, toda pergunta determinada pela gold é determinada pela silver. Se a silver é calculada só da bronze, toda pergunta determinada pela silver é determinada pela bronze.
:::
::: demonstracao
Seja $g(f(B))$ a gold e suponha que $g \circ f$ determina $q$. Se $f(B_1) = f(B_2)$, então $g(f(B_1)) = g(f(B_2))$, e portanto $q(B_1) = q(B_2)$. Logo $f$ determina $q$. O segundo caso é igual, com a bronze no lugar da silver.
:::

```svg alt="Duas tabelas de vendas com os dias trocados apontam para a mesma tabela gold por loja, centro 30 e norte 45. Embaixo, a venda de segunda-feira é 30 em um caso e 45 no outro" legenda="Siga as duas setas até a mesma caixa. Se bases diferentes chegam ao mesmo lugar, o que as distinguia foi apagado no caminho."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="95" y="24" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">Mundo A</text><text x="305" y="24" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">Mundo B</text><rect x="20" y="34" width="150" height="66" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="95" y="61" fill="#e6edf3" font-size="15" text-anchor="middle">centro, seg, 30</text><text x="95" y="86" fill="#e6edf3" font-size="15" text-anchor="middle">norte, ter, 45</text><rect x="230" y="34" width="150" height="66" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="305" y="61" fill="#e6edf3" font-size="15" text-anchor="middle">centro, ter, 30</text><text x="305" y="86" fill="#e6edf3" font-size="15" text-anchor="middle">norte, seg, 45</text><rect x="115" y="146" width="170" height="66" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="173" fill="#e6edf3" font-size="15" text-anchor="middle">centro: 30</text><text x="200" y="198" fill="#e6edf3" font-size="15" text-anchor="middle">norte: 45</text><text x="200" y="136" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">Gold</text><path d="M95 102L150 144" stroke="#a9b7c6" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M95 102L150 144"/></circle><path d="M305 102L250 144" stroke="#a9b7c6" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M305 102L250 144"/></circle><text x="200" y="242" fill="#a9b7c6" font-size="15" text-anchor="middle">Quanto vendeu na segunda? A: 30. B: 45.</text><text x="200" y="264" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">A gold não sabe em que mundo está</text></svg>
```

Três consequências práticas saem daí:

1. **"Qualidade maior" e "informação maior" andam em sentidos opostos.** A gold é mais confiável e sabe menos. Quem pede um recorte novo quase sempre precisa voltar uma camada.
2. **Existe um teste para "posso apagar a bronze?".** Pergunte se alguma dúvida futura legítima depende de algo que a silver apagou. Se nenhuma depende, a bronze já cumpriu seu papel.
3. **O teste vale também ao contrário, para sigilo.** Se a gold publicada determina a renda de uma pessoa, publicar a gold é publicar a renda. Os autores citam esse uso, em que se deseja que a informação **não** baste [@nash2010, p. 1 do PDF].

Dá para automatizar a pergunta? Em geral, não. Para consultas formadas por uniões de junções com filtros de igualdade, decidir se um conjunto de consultas determina outra já é **indecidível**: nenhum programa acerta sempre. Para as junções sem união, o problema continuava em aberto quando o artigo foi publicado [@nash2010, p. 2 do PDF]. E há uma surpresa: mesmo quando a camada determina a resposta, a consulta que a calcula a partir da camada pode exigir uma linguagem mais rica do que a usada para escrever a camada e a pergunta [@nash2010, p. 3 do PDF]. "A informação está lá" e "dá para escrever com o SQL que eu queria" são coisas diferentes.

## `DISTINCT`, `TRY_CAST` e `WHERE`: o que cada linha apaga
Volte ao código da previsão com essa lente.

| Linha | O que apaga | Pergunta que deixa de ter resposta |
|---|---|---|
| `SELECT DISTINCT` | quantas vezes a linha chegou e quando | a origem está reenviando mais do que ontem? |
| `lower(trim(loja))` | a grafia original | qual sistema escreve com espaço? |
| `CAST(valor AS INTEGER)` | a forma do texto | havia centavos? |
| `WHERE TRY_CAST(...) IS NOT NULL` | a linha inteira | o que foi recusado, e por quê? |

As três primeiras perdas são aceitáveis quando a bronze continua lá. A quarta é diferente: a linha some **sem deixar motivo**. `TRY_CAST` responde com ausência em vez de parar, e o `WHERE` logo depois joga fora a única pista. A correção é dar um destino a cada linha em vez de filtrar:

```sql rodar
CREATE TABLE bronze
  (linha INTEGER, id TEXT, loja TEXT, valor TEXT);
INSERT INTO bronze VALUES
  (1, '1', ' centro ', '30'), (2, '1', ' centro ', '30'),
  (3, '2', 'Norte', '45'), (4, '3', 'norte', 'dez'),
  (5, '4', 'Centro', '20'), (6, NULL, 'Centro', '12'),
  (7, '3', 'Norte', '10');
CREATE TABLE lida AS
SELECT *, TRY_CAST(valor AS INTEGER) AS numero FROM bronze;
CREATE TABLE julgada AS
SELECT *, CASE
    WHEN TRY_CAST(id AS INTEGER) IS NULL THEN 'sem id'
    WHEN numero IS NULL THEN 'valor não é número'
    WHEN row_number() OVER (PARTITION BY id, numero IS NULL
      ORDER BY linha) > 1 THEN 'repetida'
    ELSE 'aceita' END AS destino
FROM lida;
SELECT destino, count(*) AS linhas,
       list(linha ORDER BY linha) AS quais
FROM julgada GROUP BY destino ORDER BY destino;
```

Sete linhas entraram e sete têm destino. A coluna `quais` permite abrir o caso. Repare em um detalhe que derruba versões apressadas desse código: a venda 3 chegou primeiro com o valor `dez` e depois com `10`. Se a numeração das repetidas contasse também as inválidas, a segunda entrega seria a "número 2" e iria para repetidas, e a venda sumiria. Por isso a partição separa as que têm número das que não têm.

::: teorema Conservação de linhas
Se cada linha da bronze recebe exatamente um destino, então a soma das contagens por destino é o número de linhas da bronze.
:::
::: demonstracao
Um `CASE` com `ELSE` devolve um valor, e um só, para cada linha. Os destinos dividem as linhas em grupos sem sobreposição e sem sobra. A contagem de uma divisão assim soma o total.
:::

O teorema parece pequeno, e o uso dele é grande: a igualdade vale por construção na tabela `julgada`, mas **não** vale por construção quando aceitas e recusadas são gravadas por dois comandos separados, que é o caso comum. Aí ela é um teste de verdade, capaz de falhar. O que fazer com as recusadas, se parar, avisar ou isolar, é o assunto de [aula:gate].

## Há respostas que não dependem da escolha, e dá para achá-las
Uma chave repetida com valores diferentes, como a venda 1 com 30 e com 35, deixa a bronze incoerente com a promessa de `id` único. A silver resolve escolhendo uma das linhas. A teoria de bancos de dados propõe outra saída: não escolher, e perguntar o que vale **em qualquer escolha**.

::: definicao Reparo e resposta consistente [@arenas2002, p. 2]
Um **reparo** é uma base que respeita as regras e difere da original por uma mudança mínima. Uma resposta é **consistente** quando aparece em todos os reparos.
:::

O número de reparos pode crescer exponencialmente [@arenas2002, p. 2]: com 40 vendas reenviadas uma vez cada, já são $2^{40}$ silvers, mais de um trilhão. Para a soma, não é preciso olhar todas.

::: teorema Faixa da soma com chave repetida
Se cada `id` tem um conjunto de valores candidatos e a silver fica com exatamente um valor por `id`, a menor soma possível é a soma dos menores candidatos, e a maior é a soma dos maiores.
:::
::: demonstracao
As escolhas de `id` diferentes são independentes. Em qualquer silver, o valor escolhido para cada `id` é pelo menos o menor candidato dele; somando, a soma total é pelo menos a soma dos menores. Escolher o menor em todos os `id` é uma silver permitida e atinge esse valor. Para o maior, troque "menor" por "maior".
:::

```python rodar
from itertools import product

versoes = {1: [30, 35], 2: [45], 4: [20, 200]}
silvers = [sum(v) for v in product(*versoes.values())]
print("silvers com um id por venda:", len(silvers))
print("totais possíveis:", sorted(silvers))
menor = sum(min(v) for v in versoes.values())
maior = sum(max(v) for v in versoes.values())
print(f"pela conta direta: de {menor} a {maior}")
for limite in (90, 100):
    certo = all(total > limite for total in silvers)
    print(f"'vendeu mais de {limite}' é certo?", certo)
```

A frase "vendeu mais de 90" é verdadeira em todas as silvers, e pode ser publicada sem esperar a decisão sobre as repetidas. "Vendeu mais de 100" depende da escolha. Uma gold que mostrasse a faixa ao lado do total diria à diretora se a pendência importa para a decisão dela. Calcular a faixa custa uma leitura agrupada por `id`. O teorema vale para a soma porque ela trata cada `id` em separado; com junções, filtros e regras entre linhas, a resposta consistente pode ficar bem mais difícil de calcular.

## Reconhecer a mesma pessoa é a promessa mais cara da silver
"Unir os registros do cliente entre sistemas" aparece como um item da lista da silver [@fabricmedallion]. É o mais difícil dela. Sem chave comum, resta comparar nomes, datas e endereços, e o número de pares cresce com o quadrado do número de cadastros [@binette2022, p. 6].

A conta mostra por que um acerto alto por par ainda dá um resultado ruim:

```python rodar
cadastros, pessoas_repetidas = 10_000, 500
pares = cadastros * (cadastros - 1) // 2
print(f"{pares:,} pares para {pessoas_repetidas} repetições")
for erro in (0.001, 0.0001, 0.000001):
    falsos = erro * (pares - pessoas_repetidas)
    certos = 0.95 * pessoas_repetidas
    acerto = certos / (certos + falsos)
    print(
        f"erro de {erro:.4%} por par: {falsos:>8,.0f}",
        f"uniões falsas, {acerto:.1%} das uniões certas",
    )
```

Em dez mil cadastros há quase 50 milhões de pares, e só 500 são a mesma pessoa. Um comparador que erra um par em mil, e que acha 95% das repetições, produz cerca de 50 mil uniões falsas: menos de 1% das uniões feitas está certa. Para que nove em dez estejam certas, o erro por par precisa ser de um em um milhão. É por isso que se compara antes só quem tem algo em comum, como a mesma data de nascimento. Os números são da aula; o cálculo vale para qualquer base.

A teoria clássica desse problema, de Fellegi e Sunter, não força a decisão entre "é" e "não é". Há uma terceira resposta, "talvez", e o melhor procedimento é o que respeita os limites de erro escolhidos com o menor número de "talvez" [@binette2022, p. 13]. Leve isso para a camada: a silver precisa de um lugar para a dúvida. Unir duas pessoas por engano mostra a uma o histórico da outra, e desfazer a união exige saber quais linhas vieram de quem. Guarde o cadastro original e a **ligação** entre eles, com a regra e a data, em vez de sobrescrever.

## Refazer dá o mesmo resultado só se a receita for determinística
A frase "a silver pode ser refeita a qualquer momento" esconde uma hipótese. A mesma bronze e o mesmo código precisam dar a mesma silver. Três coisas quebram isso no SQL de todo dia:

- **a hora atual**: `WHERE data > current_date - 30` muda de resultado amanhã;
- **o empate**: `row_number() OVER (PARTITION BY id ORDER BY recebido_em)` escolhe qualquer uma quando duas linhas têm o mesmo horário;
- **o mundo de fora**: uma consulta de cotação, de endereço ou a um modelo de linguagem responde hoje uma coisa e amanhã outra.

O remédio para os dois primeiros é trazer a decisão para o dado: gravar a data de referência como coluna ou parâmetro e desempatar por uma coluna única. Para o terceiro, trate a resposta como dado que chegou e guarde-a na bronze.

A questão não é só de elegância. Os sistemas que atualizam camadas aos poucos dependem dela. O artigo de 2026 que descreve o Enzyme, o motor da Databricks para isso, conta que funções como a de hora atual não se encaixam na teoria geral e pedem tratamento próprio, e que, diante de uma função de usuário não determinística, o sistema desiste e recalcula tudo [@yadav2026, p. 5 do PDF].

## Atualizar aos poucos: quando $f(A + B) = f(A) + f(B)$
Chegaram as vendas de hoje. É preciso reprocessar a bronze inteira? Depende da forma da função.

```python rodar
def limpar(linhas):
    return [v for v in linhas if v is not None]


def sem_repetir(linhas):
    return sorted(set(linhas))


def media(linhas):
    return [sum(linhas) / len(linhas)]


ontem, hoje = [10, 20, 30], [30, 70]
for f in (limpar, sem_repetir, media):
    tudo = f(ontem + hoje)
    partes = f(ontem) + f(hoje)
    certo = "igual" if tudo == partes else "diferente"
    print(f"{f.__name__}: de uma vez {tudo}, em partes {partes},", certo)
```

::: teorema Limpeza linha a linha é incremental
Se $f$ decide o que fazer com cada linha olhando só para ela, então, para quaisquer lotes $A$ e $B$, aplicar $f$ aos dois juntos dá o mesmo que aplicar $f$ a cada um e empilhar os resultados.
:::
::: demonstracao
Por hipótese existe uma função $h$ que leva uma linha a zero ou mais linhas, e $f(A)$ é o empilhamento dos $h(x)$ para $x$ em $A$. Então $f(A + B)$ empilha $h(x)$ para $x$ em $A$ e depois para $x$ em $B$, que é $f(A)$ seguido de $f(B)$.
:::

Conversão, padronização e recusa por linha têm essa forma. Tirar repetição e calcular média não têm, como o programa mostrou. Elas ainda podem ser feitas aos poucos, desde que se guarde um **estado** maior que o resultado:

```python rodar
from collections import Counter


def juntar(estado, lote):
    soma, quantos = estado
    return soma + sum(lote), quantos + len(lote)


lotes = [[10, 20, 30], [30, 70], [5]]
estado = (0, 0)
for lote in lotes:
    estado = juntar(estado, lote)
    print("estado", estado, "média", round(estado[0] / estado[1], 2))
tudo = [v for lote in lotes for v in lote]
print("de uma vez, média", round(sum(tudo) / len(tudo), 2))

vistos = Counter()
for lote in lotes:
    vistos.update(lote)
print("distintos:", sorted(vistos))
vistos.subtract([30])
print("tira um 30:", sorted(+vistos))
vistos.subtract([30])
print("tira o outro:", sorted(+vistos))
```

A média não se junta, mas soma e contagem se juntam, e a média sai delas. O Enzyme faz essa mesma troca: guarda soma e contagem na tabela de trás e mostra a média na frente [@yadav2026, p. 3 do PDF]. Para o distinto, é preciso guardar **quantas vezes** cada valor apareceu; sem a contagem, ao apagar um dos dois 30 ninguém saberia se o 30 continua na lista.

Há uma teoria geral para isso: Budiu e colegas apresentam um algoritmo que transforma consultas de uma linguagem ampla, com junção, agregação e recursão, em versões que processam só a mudança [@budiu2022]. Que seja sempre possível não quer dizer que sempre compense. No teste padrão do artigo do Enzyme, atualizar aos poucos trouxe ganho grande sobre recalcular tudo em seis de oito tabelas. Em uma, foi pior: mais de 95% das pessoas reapareciam a cada carga, e uma coluna com a data da última aparição obrigava a regravar quase todas as linhas. Na outra, pequena, o ganho foi limitado [@yadav2026, p. 11 do PDF]. São números do fabricante sobre o próprio produto. A coluna culpada é uma lição de projeto: gravar "visto pela última vez em" dentro da silver faz a tabela inteira mudar todo dia.

# quebre
## A silver "limpa" é uma entre várias silvers possíveis
O erro da parte curta tem uma resposta certa: a venda repetida é repetida. Muitas escolhas da silver não têm. Vale 30 ou 35 a venda reenviada? A venda sem valor sai da média ou conta como zero? Quatrocentos reais é erro ou é a melhor cliente? A venda cancelada entra? Cada resposta é defensável, e cada combinação delas gera uma silver diferente.

Steegen e colegas deram nome a isso em psicologia: **multiverso** de bases de dados. Em vez de escolher um caminho de preparo e mostrar um resultado, a pessoa percorre todos os caminhos razoáveis e mostra o conjunto. Refazendo um estudo publicado, com 502 participantes, eles chegaram a 210 preparos possíveis; o efeito sobre religiosidade aparecia como significativo em 88 deles, ou 42%. No estudo menor, com 275 participantes, em 7 de 120 [@steegen2016, p. 703-707]. O estudo original tinha relatado um caminho só.

O mesmo vale para a venda média de uma loja:

```python rodar
from itertools import product

vendas = [
    (1, 30, "paga"),
    (1, 35, "paga"),
    (2, 45, "paga"),
    (3, None, "paga"),
    (4, 20, "paga"),
    (5, 400, "paga"),
    (6, 25, "cancelada"),
    (7, 40, "teste"),
]
repetida = {"primeira": 0, "última": -1}
sem_valor = {"tira": None, "zero": 0}
enorme = {"mantém": 10**9, "corta em 300": 300}
estado = {"só paga": {"paga"}, "tudo menos teste": {"paga", "cancelada"}}


def media(qual, vazio, teto, aceitos):
    por_id = {}
    for id_, valor, situacao in vendas:
        if situacao in aceitos:
            por_id.setdefault(id_, []).append(valor)
    valores = [v[qual] for v in por_id.values()]
    valores = [vazio if v is None else v for v in valores]
    bons = [v for v in valores if v is not None and v <= teto]
    return sum(bons) / len(bons)


resultados = {}
for a, b, c, d in product(repetida, sem_valor, enorme, estado):
    resultados[a, b, c, d] = media(repetida[a], sem_valor[b], enorme[c], estado[d])
ordem = sorted(resultados.values())
print(len(ordem), "silvers possíveis, a mesma bronze")
print(f"venda média: de {ordem[0]:.2f} a {ordem[-1]:.2f}")
for nome, opcoes, i in (
    ("repetida", repetida, 0),
    ("sem valor", sem_valor, 1),
    ("enorme", enorme, 2),
    ("estado", estado, 3),
):
    grupos = [[v for k, v in resultados.items() if k[i] == o] for o in opcoes]
    m = [sum(g) / len(g) for g in grupos]
    print(f"{nome:>9}: muda a média em {abs(m[0] - m[1]):6.2f}")
```

Dezesseis silvers, todas com justificativa, e a venda média vai de 23,75 a 125 reais. As linhas de baixo dizem o que mais importa: cada escolha **não pesa igual**. Decidir sobre a venda enorme muda a média em 75,86; decidir qual das repetidas vence muda em 1,16. A reunião deve gastar tempo na primeira. São oito linhas inventadas para a aula; com mais dados a distância diminui, mas a técnica é a mesma.

A camada não elimina essa escolha. Ela faz a escolha acontecer **uma vez, em um lugar visível**, em vez de oito vezes em segredo. Isso tem um preço que quase não se comenta: se a escolha for ruim, todos erram juntos, e a concordância entre os painéis dá uma falsa segurança. Oito painéis que leem a mesma silver não são oito confirmações.

::: limite O que a silver compartilhada garante
Ela garante que os números **concordem**. Não garante que estejam certos. A concordância só vira evidência quando existe uma comparação com algo de fora, como o total do sistema de origem ou o extrato do banco.
:::

## O teste passou todo dia, e ninguém quis assinar a silver
Falta dizer quem responde quando a escolha da silver foi ruim. A cena é composta e fictícia, com números inventados.

Uma cooperativa de leite paga 340 produtores pelo volume entregue. O caminhão pesa na fazenda, e cada pesagem vai para a bronze. A silver promete "uma linha por produtor e por dia". A gold soma o mês, e o financeiro paga.

Em março fez muito calor, e 27 produtores tiveram **duas** coletas no mesmo dia. A silver guardou a última e descartou a outra como repetida. Faltaram 41.300 litros, ou R\$ 99.120 a R\$ 2,40 o litro. O teste de linha única passou todos os dias. A promessa é que estava errada.

Na reunião, os três falam a verdade:

- **Zuleide, da coleta:** "mandamos tudo. Está na bronze, pode olhar".
- **Bento, dos dados:** "aplicamos a regra que nos deram. Ninguém falou em segunda coleta".
- **Eneida, do financeiro:** "pagamos o que a gold mandou".

A bronze tem dono e a gold tem dono. Quando Eneida pergunta quem responde pela silver, ninguém fala.

### O silêncio também é informação
Zuleide conhece a segunda coleta, que acontece todo verão. Ninguém lhe mostrou a regra. Ela teme assinar algo que não sabe ler, e com razão.

Bento sabe mudar o programa e não sabe o que é um dia normal na fazenda. Teme que "dono da silver" queira dizer "culpado da silver", porque foi assim da última vez.

Eneida recebe a ligação de quem ficou sem o dinheiro. Ela quer um nome, e a pressa dela em ter um é o que faz os outros dois recuarem.

### Quem deveria ser dono, segundo a pesquisa
Van Alstyne, Brynjolfsson e Madnick trataram a posse de dados como **incentivo**. Quem mantém um dado e não ganha nada com isso tende a cuidar menos; os autores comparam com o carro alugado [@vanalstyne1995, p. 4 do manuscrito]. É uma teoria econômica com casos, e a comparação é argumento, sem medida. A parte mais útil para a cooperativa é a que complica: quando mais de um grupo é indispensável e os dados só valem juntos, **nenhuma** divisão da posse dá a todos o incentivo ideal [@vanalstyne1995, p. 26 do manuscrito]. Zuleide tem a regra, e Bento, o programa. Procurar "o dono certo" é procurar algo que ali não existe. Resta escolher qual custo aceitar.

E o medo de responder pelo resultado? Chang e colegas acompanharam mais de mil pessoas que faziam previsões por dez meses. Umas respondiam pelo resultado, outras pelo processo, outras pelos dois. Quem respondia pelo resultado errou menos do que quem respondia pelo processo, o que contraria muita recomendação anterior. O grupo do processo compartilhou melhor o que sabia, e o misto ficou entre os dois na precisão [@chang2017, p. 610, 618 e 622]. Ali o acerto era claro e voltava logo. Na silver, o erro pode levar um mês para aparecer. Os próprios autores deixam em aberto se o achado vale com menos retorno.

### Três assinaturas pequenas em vez de uma grande
| Desenho | O que ganha | O que custa |
|---|---|---|
| Bento é dono de tudo | uma pessoa só para chamar | a regra volta a ser escrita por quem não conhece a fazenda |
| Zuleide é dona de tudo | a regra fica com quem sabe | ela responde por um programa que não consegue mudar |
| Zuleide assina a regra; Bento, a execução e o alerta; Eneida, a diferença que faz parar o pagamento | cada um responde pelo que pode mudar | mudar a regra passa de um dia para uma semana, e o pagamento pode parar em uma sexta-feira |

Eles escolhem o terceiro e escrevem duas frases a mais. A primeira diz o que assinar **significa**: "quem assina avisa e conserta; o prejuízo é da cooperativa". Sem ela, ninguém teria assinado. A segunda é um teste que faltava: litros da bronze menos litros da silver, por produtor, com o motivo de cada diferença. Em março, ele teria mostrado os primeiros nomes no primeiro dia quente.

Antes de tudo isso, pagam os 27 produtores e contam a eles o que houve. O dono da silver pode esperar uma semana. O dinheiro deles, não.

::: exercicio Escreva o que a assinatura quer dizer
Você precisa que uma colega assine a regra de uma camada, e ela disse: "se der errado, a culpa vai ser minha". Escreva a resposta em até seis frases.
:::
::: solucao
Uma versão: "Entendo, e da última vez foi assim. O que peço é que você assine a regra 'cada coleta conta, mesmo no mesmo dia', porque é você quem sabe o que acontece na fazenda. Se a regra se mostrar errada, o seu papel é dizer qual é a certa; o conserto do programa é do Bento. O prejuízo é da cooperativa, e a gerência já escreveu isso na folha, aqui. Todo mês você recebe a lista das diferenças por produtor. O que falta nessa folha para você se sentir segura em assinar?"

**Correção, de 0 a 5.** Reconhece o receio como razoável (1). Diz com precisão o que ela assina e o que não assina (2). Mostra quem garantiu a proteção, por escrito (1). Pergunta o que falta (1). Se a gerência não garantiu nada, não prometa: vá buscar a garantia antes.
:::

**Um degrau acima.** Uma principal reconhece uma camada sem dono pelo silêncio na reunião, e desconfia do teste verde que ninguém da área leu. Uma diretora se pergunta por que "dono" soa como ameaça na empresa dela. Se o último a assinar foi punido por avisar, nenhum quadro de responsabilidades vai ser preenchido com sinceridade.

## Limpar pode piorar
"Mais limpo é melhor" parece dispensar prova. Foi testado. Li e colegas treinaram sete tipos de modelo sobre 14 bases reais, com e sem limpeza, e contaram em quantos experimentos a limpeza ajudou, não mudou ou atrapalhou [@li2021, p. 1, 7-9]:

| Problema tratado | Ajudou | Sem diferença | Atrapalhou |
|---|---|---|---|
| Valores ausentes | 49% | 27% | 24% |
| Valores extremos | 31% | 61% | 8% |
| Grafias inconsistentes | 12% | 88% | 0% |
| Duplicatas | 11% | 67% | 22% |

Tirar duplicatas atrapalhou o dobro das vezes em que ajudou. Ao examinar os casos, os autores viram que os detectores marcavam como repetidos muitos exemplos que não eram, e o modelo perdia informação [@li2021, p. 9]. Três cuidados ao usar a tabela: são experimentos de classificação, não de relatório; a porcentagem conta experimentos, e vários vêm da mesma base; e duplicata ali é registro **parecido** achado por algoritmo, enquanto a nossa é entrega com o mesmo `id`. Com chave confiável, o risco cai muito.

A consequência para o projeto é direta. Uma única silver com tudo "limpo" impõe à cientista de dados as escolhas feitas para o financeiro. Duas saídas: **marcar em vez de apagar**, com uma coluna `suspeita` que cada leitor filtra ou não, e aceitar que a cientista leia uma camada anterior. É a posição do modelo de referência de zonas, que abre a zona bruta a cientistas de dados [@giebler2020, p. 8 do PDF].

## Apagar uma pessoa atravessa todas as camadas
Iara pede que apaguem seus dados. Se eles eram tratados com base no consentimento dela, a LGPD dá esse direito, com as exceções do artigo 16 (art. 18, VI); e, mesmo sem pedido, manda eliminar o dado quando o tratamento termina (art. 16) [@lgpd]. "Guardar tudo para sempre porque a bronze é a prova" não é uma das exceções da lista. O que é base legal e quando ela cabe está em [aula:lgpd].

Quantos lugares guardam a Iara em um projeto de duas camadas?

```python rodar
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq
from deltalake import DeltaTable, write_deltalake


def ler(tabela):
    return DeltaTable(tabela).to_pyarrow_table(engine="datafusion").to_pylist()


def no_disco(tabela):
    achou = 0
    for arquivo in Path(tabela).rglob("*.parquet"):
        nomes = pq.read_table(arquivo)["cliente"].to_pylist()
        achou += "Iara" in nomes
    return achou


def situacao(momento):
    for camada in ("bronze", "silver"):
        nomes = [linha["cliente"] for linha in ler(camada)]
        print(f"{momento:<13} {camada} mostra {nomes},", f"arquivos com Iara: {no_disco(camada)}")


compras = pa.table({"cliente": ["Iara", "Davi"], "valor": [30, 45]})
write_deltalake("bronze", compras)
write_deltalake("silver", compras)
situacao("antes")
DeltaTable("bronze").delete("cliente = 'Iara'")
situacao("DELETE bronze")
DeltaTable("silver").delete("cliente = 'Iara'")
situacao("DELETE silver")
for camada in ("bronze", "silver"):
    DeltaTable(camada).vacuum(retention_hours=0, dry_run=False, enforce_retention_duration=False)
situacao("VACUUM")
```

Leia por blocos. Depois de apagar na bronze, a silver ainda mostra Iara: **uma cópia não sabe que a origem mudou**. Depois de apagar na silver, nenhuma consulta a mostra, e os dois arquivos com o nome dela continuam no disco, à espera de quem peça a versão antiga. Só a limpeza física os remove. O programa usa prazo zero e desliga a proteção para caber na aula; em produção isso pode quebrar leituras em andamento, como explica [aula:viagem].

```svg alt="Quatro momentos em linhas e quatro colunas: consulta e disco na bronze, consulta e disco na silver. Antes, a pessoa aparece nas quatro. Depois do DELETE na bronze some só da consulta da bronze. Depois do DELETE na silver some também da consulta da silver. Só depois do VACUUM some dos dois discos" legenda="A figura de pessoa quer dizer que Iara ainda está ali; o X, que saiu. Desça as colunas de disco: elas só mudam na última linha."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="190" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">consulta</text><text x="250" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">disco</text><text x="310" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">consulta</text><text x="365" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">disco</text><text x="220" y="48" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">Bronze</text><text x="338" y="48" fill="#cbd5e1" font-size="16" text-anchor="middle" font-weight="700">Silver</text><rect x="8" y="66" width="384" height="42" rx="6" fill="#17202c"/><text x="16" y="93" fill="#e6edf3" font-size="15" text-anchor="start">Antes</text><circle cx="190" cy="79" r="6" fill="#fb8b8b"/><path d="M180 101q0-14 10-14t10 14z" fill="#fb8b8b"/><circle cx="250" cy="79" r="6" fill="#fb8b8b"/><path d="M240 101q0-14 10-14t10 14z" fill="#fb8b8b"/><circle cx="310" cy="79" r="6" fill="#fb8b8b"/><path d="M300 101q0-14 10-14t10 14z" fill="#fb8b8b"/><circle cx="365" cy="79" r="6" fill="#fb8b8b"/><path d="M355 101q0-14 10-14t10 14z" fill="#fb8b8b"/><rect x="8" y="116" width="384" height="42" rx="6" fill="#17202c"/><text x="16" y="143" fill="#e6edf3" font-size="15" text-anchor="start">DELETE bronze</text><path d="M183 130l14 14M197 130l-14 14" stroke="#34d399" stroke-width="3"/><circle cx="250" cy="129" r="6" fill="#fb8b8b"/><path d="M240 151q0-14 10-14t10 14z" fill="#fb8b8b"/><circle cx="310" cy="129" r="6" fill="#fb8b8b"/><path d="M300 151q0-14 10-14t10 14z" fill="#fb8b8b"/><circle cx="365" cy="129" r="6" fill="#fb8b8b"/><path d="M355 151q0-14 10-14t10 14z" fill="#fb8b8b"/><rect x="8" y="166" width="384" height="42" rx="6" fill="#17202c"/><text x="16" y="193" fill="#e6edf3" font-size="15" text-anchor="start">DELETE silver</text><path d="M183 180l14 14M197 180l-14 14" stroke="#34d399" stroke-width="3"/><circle cx="250" cy="179" r="6" fill="#fb8b8b"/><path d="M240 201q0-14 10-14t10 14z" fill="#fb8b8b"/><path d="M303 180l14 14M317 180l-14 14" stroke="#34d399" stroke-width="3"/><circle cx="365" cy="179" r="6" fill="#fb8b8b"/><path d="M355 201q0-14 10-14t10 14z" fill="#fb8b8b"/><rect x="8" y="216" width="384" height="42" rx="6" fill="#17202c"/><text x="16" y="243" fill="#e6edf3" font-size="15" text-anchor="start">VACUUM</text><path d="M183 230l14 14M197 230l-14 14" stroke="#34d399" stroke-width="3"/><path d="M243 230l14 14M257 230l-14 14" stroke="#34d399" stroke-width="3"/><path d="M303 230l14 14M317 230l-14 14" stroke="#34d399" stroke-width="3"/><path d="M358 230l14 14M372 230l-14 14" stroke="#34d399" stroke-width="3"/></svg>
```

A documentação da Databricks descreve exatamente esse caminho: apagar primeiro na bronze, propagar para silver e gold, e depois remover os arquivos antigos, que por padrão ainda ficam sete dias [@databricksgdpr]. Ela avisa também que o caminho automático tem um furo: uma tabela que lê a anterior em fluxo e está configurada para ignorar mudanças **não** recebe a exclusão, e a linha precisa ser apagada nela à parte.

Três pesquisas ajudam a ver o tamanho do problema:

- Abiteboul e Stoyanovich escreveram em 2019 que a exclusão precisa ser permanente e **profunda**, isto é, alcançar o que foi derivado do dado, e que sistemas em produção em geral não têm registro de origem forte o bastante para isso [@abiteboul2019, p. 6 do PDF].
- Sun e colegas analisaram as punições europeias por falha no direito ao esquecimento: 205 nos primeiros cinco anos da lei. Entre as práticas comuns que viraram armadilha estão usar dado pessoal como chave primária, deixá-lo sem etiqueta e errar a profundidade da exclusão [@sun2026, p. 1, 8-9].
- Na dissertação de mestrado de Maciel, na UFPE, o problema aparece por dentro do data lake: o fluxo por muitas zonas gera várias cópias do mesmo dado e dificulta controlar a linhagem [@maciel2022, p. 22]. Ela propõe um modelo de metadados para atender aos pedidos da LGPD; 12 dos 13 profissionais consultados o acharam suficiente [@maciel2022, p. 70]. É opinião sobre o modelo, não teste em um lago real.

Descer a cadeia, da bronze à gold, é o sentido tratável: exige saber quais tabelas dependem de quais. Subir é outra história. Se alguém quer que uma linha suma de uma tabela derivada, apagando na origem o mínimo e sem afetar mais nada, o problema geral é computacionalmente difícil: Buneman, Khanna e Tan provaram que decidir se existe uma exclusão sem efeito colateral é NP-difícil para consultas com junção e projeção [@buneman2002, p. 2 do PDF]. A recomendação prática cabe em uma frase: guarde a chave da pessoa em todas as camadas em que há linha por pessoa, para nunca precisar deduzir de volta.

E a gold agregada? Se a loja vendeu a três mil pessoas, o total não identifica ninguém. Se vendeu só a Iara naquele dia, o total do dia **é** a compra dela. Agregar não anonimiza por si só, e a LGPD só deixa de tratar o dado como pessoal quando a reversão não é possível com esforços razoáveis (art. 12) [@lgpd].

## Uma camada que só copia
O caso mais comum de camada sem função é a silver com `SELECT *`. Ela aparece quando o padrão vira regra da empresa: toda fonte passa pelas três, precise ou não. O teste é a definição do começo da aula. Escreva os invariantes da camada de baixo e os da camada de cima. Se as listas forem iguais, a camada não promete nada novo, e o que ela acrescenta é espera, gravação e mais um lugar de onde apagar a Iara.

A documentação permite pular: o padrão é recomendado, não exigido [@databricksmedallion]. O modelo de referência vai além e diz que qualquer zona pode faltar, menos a bruta [@giebler2020, p. 6 do PDF]. E uma dissertação da PUC-Rio mostra o movimento contrário, quando há motivo para **mais** áreas: em uma arquitetura para empresas brasileiras do setor elétrico, o autor separa chegada, bruta, confiável, refinada e uma área de testes, com a bruta servindo de cópia de segurança [@carvalho2024, p. 39]. O número de camadas é resultado das promessas que você precisa fazer. Começar pelo número inverte a conta.

# agora
## Exercícios, do contrato à prova
::: exercicio 1. De quem é esta tabela?
Diga em qual camada cada tabela satisfaz o contrato da aula, ou por que não satisfaz nenhum: (a) mensagens da maquininha, em texto, com hora de chegada; (b) vendas com `id` único e valor inteiro, nunca testadas; (c) total por loja calculado direto da bronze; (d) vendas com `id` único testado, só da loja do centro.
:::
::: solucao
(a) Bronze. (b) Nenhuma por enquanto: o invariante é plausível, mas ninguém o verificou. Acrescente o teste e ela passa a ser silver. (c) Nenhuma. Tem a forma da gold, e o contrato dela exige bater com a silver. (d) Depende do contrato escrito. Os invariantes de linha valem, mas filtrar uma loja já é dependente de uso. Se o contrato da silver promete **todas** as vendas válidas, ela o descumpre.
:::

::: exercicio 2. O painel das nove
A carga da bronze roda de hora em hora e leva 5 minutos. A silver roda a cada 30 minutos, em relógio próprio, e leva 4. A gold roda quando a silver termina e leva 1. Qual é o atraso médio de uma venda? E o pior caso?
:::
::: solucao
Média: $30 + 5$ da bronze, $15 + 4$ da silver, $0 + 1$ da gold, total de 55 minutos. Pior caso: esperar os intervalos inteiros, $60 + 5 + 30 + 4 + 1 = 100$ minutos. A gold não tem espera porque é disparada pela etapa anterior. A média supõe que os relógios não estejam alinhados; se a silver sempre começar 5 minutos depois da bronze, a espera dela cai a quase zero.
:::

::: exercicio 3. Quanto vale a camada?
Ler a bronze custa 8, limpar custa 3, gravar a silver custa 5 e lê-la custa 4. Há três painéis. Vale a pena? E se um deles pedir uma limpeza diferente?
:::
::: solucao
Limite: $(8 + 3 + 5)/(8 + 3 - 4) = 16/7 \approx 2{,}29$. Com três painéis, vale: sem a camada o custo é $3 \times 11 = 33$; com ela, $16 + 12 = 28$. Se um painel não puder usar a silver, restam dois leitores: $16 + 8$ da camada mais $11$ do painel separado dá $35$, contra $33$. A camada deixa de se pagar em máquina. Ainda pode valer pela regra única, e essa é uma decisão a escrever, não a supor.
:::

::: exercicio 4. A soma fecha e está errada
Uma equipe confere, todo dia, que o número de linhas aceitas mais recusadas é igual ao de linhas da bronze. A conta fecha há um ano. Dê dois erros que ela não pega e uma conferência que pegaria cada um.
:::
::: solucao
Primeiro: a bronze recebeu menos linhas do que a origem mandou. A conta fecha sobre o que chegou. Conferência: comparar contagem e soma com um total informado pela origem. Segundo: a conversão trocou o valor sem recusar a linha, como ler `1.234` como um inteiro e perder a escala. A contagem não muda. Conferência: comparar a **soma** da silver com a soma calculada por outro caminho, ou com o total de controle.
:::

::: exercicio 5. O que a gold sabe
A gold guarda, por loja e mês, a soma e a contagem das vendas. Diga quais perguntas ela determina: (a) média por loja no ano; (b) maior venda do mês; (c) total por semana; (d) se a loja vendeu algo no mês. Prove uma das negativas.
:::
::: solucao
Determina (a), somando as somas e as contagens dos doze meses e dividindo, e (d), pela contagem maior que zero. Não determina (b) nem (c). Prova de (b): duas vendas de 50 e 50, ou de 90 e 10, dão soma 100 e contagem 2; a gold é a mesma e a maior venda é 50 em um caso e 90 no outro. Pela definição, a gold não determina a pergunta. Para (c), ponha a mesma venda na primeira ou na segunda semana.
:::

::: exercicio 6. Questão de qualificação
A silver guarda, para cada `id`, a linha com o maior `recebido_em`, sem empates. (a) Prove que, se a bronze só recebe linhas novas, a silver pode ser atualizada usando só a silver atual e o lote novo. (b) Prove que isso deixa de ser possível quando linhas podem ser apagadas da bronze. (c) Diga o que guardar a mais para que volte a ser possível.
:::
::: solucao
(a) Escreva $m(A)$ para a silver da bronze $A$. Fixe um `id`. A linha vencedora em $A + B$ é a de maior horário entre as linhas de $A$ e as de $B$. Esse máximo é o maior entre o máximo de $A$ e o máximo de $B$, porque o máximo de uma união é o maior dos máximos. Logo $m(A + B) = m(m(A) + m(B))$, que usa só a silver atual $m(A)$ e o lote $B$. Se o `id` só aparece em um dos lados, o argumento vale com o outro lado vazio.

(b) Tome $A_1 = \{(1, 8h, 30), (1, 9h, 35)\}$ e $A_2 = \{(1, 9h, 35)\}$. As duas têm a mesma silver, a linha das 9h. Apague a linha das 9h de cada uma. A silver correta passa a ser a linha das 8h no primeiro caso e vazia no segundo. A silver atual e a mudança são idênticas nos dois casos, e as respostas são diferentes. Nenhuma função dessas duas entradas acerta ambas.

(c) É preciso guardar, por `id`, todas as linhas ainda presentes, ou lê-las da bronze quando a vencedora for apagada. Guardar só as duas mais recentes adia o problema: duas exclusões seguidas o trazem de volta. É por isso que apagar uma pessoa custa mais do que inserir uma, e que muitos sistemas recalculam o grupo inteiro a partir da camada de baixo.
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Quanto do número final depende de escolhas de limpeza que ninguém registrou?

**Método.** Escolha uma gold que alguém usa para decidir. Liste as decisões da silver que a alimenta e, para cada uma, uma alternativa que uma colega da área aceite como razoável. Gere todas as combinações, como no programa do multiverso, e calcule o indicador em cada uma. Ordene as decisões pelo quanto mudam o resultado.

**Dado.** Uma cópia da bronze de um período fechado, em ambiente de teste, sem dado pessoal que não seja necessário.

**Ameaças à validade.** Quem escolhe as alternativas decide o tamanho do multiverso: peça a duas pessoas que as listem separadamente e compare. Combinações podem ser incoerentes entre si; os autores do método excluíram as que eram [@steegen2016, p. 706]. E um indicador estável neste mês pode não ser no próximo.

**O que entregar.** Uma página com a faixa do indicador, as duas decisões que mais pesam e quem deve tomá-las. Se a faixa for estreita, isso também é resultado: a limpeza não é onde está o risco.

# lembrar
## O debate de hoje: gravar as camadas ou descrevê-las
Durante anos, camada queria dizer tabela gravada por um programa agendado. As plataformas passaram a oferecer outra forma: a pessoa escreve a consulta que define cada camada, e o sistema decide quando e como atualizar. A Microsoft apresenta isso como modo de montar o medallion sem escrever a orquestração [@fabricmedallion], e o Enzyme foi feito para esse uso [@yadav2026, p. 1 do PDF].

::: debate Três posições com bons argumentos
**Camadas declaradas.** A definição é a consulta, a ordem sai das dependências e o motor escolhe o modo barato. Vale quando as transformações são SQL determinístico e a empresa aceita depender do motor.

**Camadas programadas.** O time controla cada passo, testa antes de publicar e troca de plataforma com menos dor. Vale quando há lógica fora do SQL ou exigência de provar passo a passo o que aconteceu.

**Menos camadas gravadas.** Uma camada pode ser só uma consulta guardada, sem cópia. O modelo de referência de zonas já admitia isso: a zona harmonizada pode ser cópia **ou visão** da bruta [@giebler2020, p. 8 do PDF]. Vale quando poucos leem ou quando apagar em muitos lugares custa caro.
:::

A conta de "Veja rodar" ajuda a escolher entre a segunda e a terceira. Ela não decide a primeira, que é também uma decisão sobre dependência de fornecedor.

## Problemas em aberto
::: aberto Quantas camadas, e com que efeito
**Pergunta:** equipes com três camadas entregam dado mais correto ou mais rápido do que equipes com duas? **Método:** comparar projetos parecidos da mesma empresa, antes e depois de juntar ou separar camadas. **Dado:** incidentes, tempo até corrigir, custo por execução. **Ameaça:** quem muda de arquitetura costuma mudar também de equipe e de ferramenta, e o efeito se mistura. Em 2024, Schneider e colegas diziam conhecer pouco das experiências de médio e longo prazo e planejavam comparar seu caso com outros [@schneider2024caso, p. 1, 5 do PDF].
:::

::: aberto Limpar para um uso sem prejudicar outro
**Pergunta:** como garantir que uma limpeza feita para relatório não piore um modelo? **Método:** medir o efeito de cada regra da silver em pelo menos dois usos. **Dado:** a mesma bronze, com e sem a regra. **Ameaça:** o resultado varia muito de base para base. Li e colegas pedem uma teoria que quantifique o impacto da limpeza, nos moldes do que já existe para consultas sobre dados inconsistentes [@li2021, p. 11].
:::

::: aberto Provar que a exclusão chegou ao fim
**Pergunta:** depois de um pedido, como mostrar que nenhuma camada, versão antiga ou tabela esquecida guarda a pessoa? **Método:** plantar pessoas fictícias na origem, pedir a exclusão e procurá-las em toda parte após o prazo. **Dado:** inventário de tabelas e arquivos, com as dependências. **Ameaça:** o inventário só acha o que está nele. Sun e colegas ressalvam que o método deles não garante cumprimento total [@sun2026, p. 10].
:::

::: aberto Decidir se uma camada é suficiente para um conjunto de perguntas
**Pergunta:** dado o SQL da silver e uma lista de perguntas, um programa consegue dizer quais ela determina? **Método:** procurar classes restritas de SQL em que a resposta seja sempre possível. **Ameaça:** a classe pode ser restrita demais para o SQL real. O artigo de 2010 deixou aberto o caso das junções simples em bases finitas [@nash2010, p. 2-3 do PDF]; não verificamos aqui o que se provou depois dele.
:::

## O que mudaria a conclusão desta aula
A aula defende contratos por camada, com o número de camadas saindo dos contratos. Três achados a enfraqueceriam. Um estudo comparativo em que a padronização em três camadas, por si só, reduzisse incidentes, mesmo com camadas que só copiam: aí a uniformidade valeria mais que a economia. Um custo de gravação tão baixo que a conta de "Veja rodar" deixasse de discriminar. Ou uma forma confiável de provar exclusão em cópias, que tiraria da bronze completa o seu maior risco.

Enquanto nada disso aparece, três perguntas resolvem a maior parte das reuniões: **o que esta tabela promete, quem testou a promessa, e quem apaga o dado quando a finalidade acabar?**
