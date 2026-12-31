# ideia
## Toda reação publica alguma coisa
"Bloquear" soa como não fazer nada até entender. Não é o que acontece. Quem bloqueia a carga de hoje deixa no ar a de ontem, e alguém decide com ela. Quem separa sessenta linhas publica um total sem elas. Quem avisa publica tudo e aposta que o aviso será lido. **As três reações põem um número na tela de alguém.** A escolha é qual número, e com que explicação ao lado.

::: definicao Portão de qualidade
Um portão recebe uma carga e um conjunto de regras. Ele devolve três coisas: o que será **publicado**, o que ficou **retido**, com motivo, e o que será **dito** a quem usa. Bloquear é reter a carga inteira. Pôr em quarentena é reter algumas linhas. Avisar é não reter nada e dizer algo.
:::

A terceira devolução é a que falta em quase todo desenho. A primeira passada pediu: publique a contagem junto. A cena desta aula mostra que a contagem, sozinha, consegue enganar.

## Uma ideia da indústria e uma da estatística
**Da fábrica veio o lote.** A inspeção por amostragem aceita ou recusa uma remessa inteira olhando parte dela. São duas saídas, e a decisão é sobre o conjunto. [aula:faseg] conta de onde ela veio.

**Do reconhecimento de padrões veio a terceira saída.** Em 1970, C. Chow tratou de máquinas que leem caracteres e podem dizer "este eu não leio". O resumo do artigo descreve uma regra ótima de recusa e a troca entre errar e recusar [@chow1970]. Quem recusa mais erra menos e dá mais trabalho a alguém. Uma dissertação da Universidade Federal do Ceará resume a finalidade: o caso duvidoso vai para o exame de uma pessoa especialista, e algumas decisões que estariam certas vão junto [@oliveira2016, p. 17 e 18].

Essa última frase é a quarentena. Ela retém também linhas boas. Uma revisão recente da área separa dois motivos para recusar: o caso **ambíguo**, parecido com o bom e com o ruim, e o caso **novo**, diferente de tudo o que se viu [@hendrickx2024, p. 1]. Os dois aparecem no exemplo da primeira passada. "Pagamento sem contrato" é ambíguo. "Canal desconhecido" é novo. O primeiro pede exame. O segundo pede uma pergunta a quem cuida do canal.

## O que fica com as aulas vizinhas
- [aula:contrato] diz que regras existem e quem as combinou. Ela prova quais se decidem linha a linha, e usamos o resultado.
- [aula:evolucao] trata do arquivo cuja **forma** mudou, e do que acontece quando ninguém abre a bandeja. Aqui a forma está certa e o **valor** está errado.
- [aula:sdcontrato] faz a conta de publicar ou segurar quando o alarme erra muito, e [aula:poka] prova o limiar geral de parar.
- [aula:disjuntordados] para a linha inteira por atraso ou repetição de falhas. [aula:dlq] cuida da mensagem que derruba o programa.
- [aula:medallion] mostra que aceitas mais recusadas precisam dar o total.

# imagine
## O portão do festival acerta na fila e esconde quem ficou na mesa
A imagem acerta no principal: três problemas, três reações, e a fila anda. Ela esconde três coisas.

**A pessoa na mesa ao lado está ali.** Todos a veem, e ela reclama. Uma linha retida não reclama. Quem reclama é o fornecedor que não recebeu, dias depois, em outro lugar.

**O festival não precisa dizer quantos ficaram de fora.** Uma tabela precisa. Se o show começa com sessenta pessoas na mesa, a festa é a mesma. Se o total do mês sai com sessenta pagamentos a menos, o total mudou.

**Os ingressos são parecidos.** Cada um vale uma pessoa. Em uma tabela de pagamentos, uma linha pode valer trinta, e outra, sete mil. Contar linhas trata as duas como iguais.

# preveja
## "Só 0,6% ficou de fora"
A primeira passada separou 60 linhas em 10.000. Antes de rodar, escreva que parte do **dinheiro** você acha que elas representam. Os valores são inventados.

::: experimento A mesma quarentena, em linhas e em valor
```sql rodar
create table pagamentos as
select i as id,
       case when i % 166 = 0 and i <= 9960 then null else i end
         as contrato,
       case when i % 166 = 0 and i <= 9960 then 7400 + i % 7 * 15
            else 80 + i % 41 end as valor
from range(1, 10001) t(i);

with soma as (
  select contrato is null as retida, count(*) as n,
         sum(valor) as valor
  from pagamentos group by retida
)
select retida, n as linhas,
       round(100 * n / sum(n) over (), 1) as pct_linhas,
       valor,
       round(100 * valor / sum(valor) over (), 1) as pct_valor
from soma order by retida;
```
:::

Quase um terço. As linhas sem contrato são compras grandes, de fornecedores novos, e as compras pequenas têm tudo preenchido. A frase "99,4% aprovado" é verdadeira, e quem a ouve não adivinha os 31%.

```svg alt="Duas barras da mesma carga. Em linhas, 99,4% publicadas e um risco fino de 0,6% retidas. Em valor, 69% publicado e 31% retido" legenda="São as mesmas sessenta linhas nas duas barras. Só mudou a régua."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="20" y="36" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">em linhas</text><rect x="20" y="48" width="358" height="46" fill="#12281f" stroke="#34d399" stroke-width="2"/><rect x="376" y="48" width="4" height="46" fill="#fb8b8b"/><text x="180" y="77" fill="#34d399" font-size="15" text-anchor="middle">99,4% publicadas</text><text x="380" y="114" fill="#fb8b8b" font-size="15" text-anchor="end">0,6% retidas</text><text x="20" y="150" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">em valor</text><rect x="20" y="162" width="248" height="46" fill="#12281f" stroke="#34d399" stroke-width="2"/><rect x="268" y="162" width="112" height="46" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="144" y="191" fill="#34d399" font-size="15" text-anchor="middle">69% publicado</text><text x="324" y="191" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">31%</text><text x="380" y="230" fill="#fb8b8b" font-size="15" text-anchor="end">retido</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.6s" repeatCount="indefinite" path="M378 118L324 158"/></circle></svg>
```

::: teorema Quanto o corte desloca a média
Seja $q$ a fração de linhas retidas, $\bar{x}_r$ a média delas e $\bar{x}_p$ a média das publicadas. Então a média de todas menos a das publicadas é $q\,(\bar{x}_r - \bar{x}_p)$.
:::
::: demonstracao
A média de todas é $q\,\bar{x}_r + (1 - q)\,\bar{x}_p$. Subtraindo $\bar{x}_p$, sobra $q\,\bar{x}_r - q\,\bar{x}_p$. $\blacksquare$
:::

O erro é um produto. Um $q$ pequeno só garante erro pequeno se as retidas forem **parecidas** com as publicadas. No exemplo, uma linha retida vale em média 7.446, e uma publicada, 100. O produto dá 44, e a média verdadeira é 144.

A regra que sai daqui: todo limite de quarentena precisa de duas réguas, linhas **e** aquilo que o leitor soma. Um limite de 1% das linhas teria deixado passar. Um limite de 1% do valor teria bloqueado.

## "O que não é bom é ruim"
Parece uma definição. Em SQL, é um defeito. A carga abaixo tem três linhas: um valor certo, um negativo e um vazio.

::: experimento Duas tabelas que deveriam somar três
```sql rodar
create table carga(id int, valor int);
insert into carga values (1, 50), (2, -900), (3, null);

create table boas as select * from carga where valor > 0;
create table ruins as select * from carga where not (valor > 0);

select (select count(*) from carga) as chegaram,
       (select count(*) from boas) as publicadas,
       (select count(*) from ruins) as retidas;
```
:::

Chegaram três, e há uma em cada tabela. A linha com valor vazio não está em lugar nenhum. Para ela, `valor > 0` não é verdadeiro nem falso: é desconhecido. `NOT` desconhecido continua desconhecido, e o `WHERE` só aceita o verdadeiro. A causa está em [aula:null]. O efeito aqui é pior do que lá, porque a linha sumiu justamente do lugar criado para que nada sumisse.

::: teorema Quando a regra e a sua negação cobrem tudo
Se uma regra pode dar verdadeiro, falso ou desconhecido, separar por `regra` e `NOT regra` perde exatamente as linhas em que ela dá desconhecido. Separar por `regra IS TRUE` e `regra IS NOT TRUE` não perde nenhuma e não repete nenhuma.
:::
::: demonstracao
`NOT` troca verdadeiro por falso e mantém o desconhecido. Então uma linha passa no primeiro filtro se a regra é verdadeira, passa no segundo se é falsa e não passa em nenhum se é desconhecida. Já `IS TRUE` responde sempre verdadeiro ou falso: verdadeiro em um dos três casos e falso nos outros dois. `IS NOT TRUE` é a resposta contrária nos três. Cada linha cai em um lado, e em um só. $\blacksquare$
:::

::: experimento A mesma carga, sem fresta
```sql rodar
create table carga(id int, valor int);
insert into carga values (1, 50), (2, -900), (3, null);

select id, valor,
       case when (valor > 0) is true then 'publicada'
            else 'retida' end as destino
from carga order by id;
```
:::

O padrão de quarentena da documentação da Databricks marca a linha com `NOT(` regras `)` e depois filtra por marca falsa e marca verdadeira [@databricksq2026, seção Quarantine invalid records]. No exemplo deles as regras são `IS NOT NULL`, que nunca dão desconhecido, e o padrão funciona. Ao trocar por uma faixa de valores, a fresta se abre. Não rodamos naquele produto; a conclusão vem da regra do SQL. Teste na sua ferramenta com uma linha vazia, antes de confiar.

# rodar
## Três saídas, dois limiares
O desafio da primeira passada achou um ponto de virada entre publicar e bloquear. Com a quarentena no meio, há **dois** pontos. Pense em uma linha que tem chance $p$ de estar errada.

- Publicar custa $E$ se ela estiver errada: em média, $p\,E$.
- Descartar custa $V$ se ela estiver certa: em média, $(1 - p)\,V$.
- Reter para exame custa $c$, sempre. Supomos que o exame descobre a verdade.

::: teorema Quando a quarentena vale a pena
A saída mais barata é publicar para $p$ pequeno e descartar para $p$ grande. Existe uma faixa no meio em que reter é a mais barata se, e somente se,
$$ \frac{c}{E} + \frac{c}{V} < 1, $$
e a faixa vai de $c/E$ até $1 - c/V$. Quando ela não existe, a virada entre publicar e descartar é em $V/(E + V)$.
:::
::: demonstracao
Reter vence publicar quando $c < p\,E$, ou $p > c/E$. Vence descartar quando $c < (1 - p)\,V$, ou $p < 1 - c/V$. As duas coisas são possíveis ao mesmo tempo se, e somente se, $c/E < 1 - c/V$, que é a condição do enunciado. Abaixo da faixa, $p\,E \le c$ e, como $p < 1 - c/V$, também $c < (1 - p)\,V$: publicar é a menor. Acima, o argumento é o mesmo com os papéis trocados. Sem a faixa, reter nunca é a mais barata sozinha, e publicar empata com descartar quando $p\,E = (1 - p)\,V$. $\blacksquare$
:::

É uma versão, para linhas, da regra de Chow com custos diferentes para cada erro. A forma de três custos constantes está na revisão de Hendrickx e colegas [@hendrickx2024, p. 12]. A demonstração é nossa. O programa usa custos inventados: 900 por publicar uma linha errada, 300 por perder uma certa.

::: experimento O preço do exame decide se a quarentena existe
```python rodar
def faixas(erro, perda, exame):
    """Onde cada saída é a mais barata, pela chance de erro."""
    publica_ate = exame / erro
    descarta_de = 1 - exame / perda
    if publica_ate < descarta_de:
        return publica_ate, descarta_de
    virada = perda / (erro + perda)
    return virada, virada


casos = {
    "exame barato": (900, 300, 12),
    "exame de um dia": (900, 300, 150),
    "exame caro demais": (900, 300, 240),
}
for nome, custos in casos.items():
    a, b = faixas(*custos)
    print(f"{nome:18} publica até {a:.0%}, descarta de {b:.0%}")
```
:::

Com exame barato, quase tudo o que é duvidoso merece ser retido. Quando o exame ocupa um dia de alguém, a faixa encolhe. Na terceira linha ela sumiu: a quarentena é a pior das três saídas para **qualquer** chance de erro.

```svg alt="Três barras de 0% a 100% de chance de erro. Com exame barato, quase toda a barra é reter. Com exame de um dia, publica até 17%, retém até 50% e descarta depois. Com exame caro demais, a faixa de reter some" legenda="Leia cada barra da esquerda para a direita. Quanto mais caro o exame, mais estreita a faixa do meio."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="26" fill="#a9b7c6" font-size="15" text-anchor="middle">chance de a linha estar errada</text><text x="30" y="62" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">exame barato</text><rect x="30.0" y="70" width="4.5" height="26" fill="#34d399"/><rect x="34.5" y="70" width="321.9" height="26" fill="#facc15"/><rect x="356.4" y="70" width="13.6" height="26" fill="#fb8b8b"/><text x="200.0" y="89" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">R</text><text x="30" y="132" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">exame de um dia</text><rect x="30.0" y="140" width="56.7" height="26" fill="#34d399"/><rect x="86.7" y="140" width="113.3" height="26" fill="#facc15"/><rect x="200.0" y="140" width="170.0" height="26" fill="#fb8b8b"/><text x="58.33333333333333" y="159" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">P</text><text x="143.33333333333331" y="159" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">R</text><text x="285.0" y="159" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">D</text><text x="30" y="202" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">exame caro demais</text><rect x="30.0" y="210" width="85.0" height="26" fill="#34d399"/><rect x="115.0" y="210" width="0.0" height="26" fill="#facc15"/><rect x="115.0" y="210" width="255.0" height="26" fill="#fb8b8b"/><text x="72.5" y="229" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">P</text><text x="242.5" y="229" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">D</text><text x="30" y="258" fill="#a9b7c6" font-size="15" text-anchor="start">0%</text><text x="370" y="258" fill="#a9b7c6" font-size="15" text-anchor="end">100%</text><text x="200" y="280" fill="#e6edf3" font-size="15" text-anchor="middle">P publica, R retém, D descarta</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M30 240H370"/></circle></svg>
```

Aqui mora o depósito esquecido da primeira passada. Quarentena que ninguém esvazia tem custo de exame enorme, porque o exame nunca acontece. A conta diz para fechá-la, e escolher de frente entre publicar com aviso e descartar com registro. **O número que decide é $c$, e $c$ é o tempo de uma pessoa.** Pergunte a ela antes de criar a tabela.

## O mesmo limite, em cargas de tamanhos diferentes
"Bloqueie acima de 1%" parece a mesma regra todos os dias. Suponha que, em um dia comum, 0,6% das linhas falhem, e em um dia ruim, 3%. As linhas são independentes, para a conta ser possível.

::: experimento Com que frequência o limite de 1% dispara
```python rodar
from math import exp, lgamma, log


def chance_de_passar(n, taxa, limite):
    maximo = n * limite // 100

    def termo(k):
        c = lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)
        return exp(c + k * log(taxa) + (n - k) * log(1 - taxa))

    return 1 - sum(termo(k) for k in range(maximo + 1))


print("linhas   dia bom (0,6%)   dia ruim (3%)")
for n in (100, 500, 2_000, 10_000):
    bom = chance_de_passar(n, 0.006, 1)
    ruim = chance_de_passar(n, 0.03, 1)
    print(f"{n:6}{bom:15.1%}{ruim:16.1%}")
```
:::

Com 10.000 linhas, o limite separa os dois dias muito bem. Com 100, ele bloqueia um dia **bom** em cada oito e deixa passar um ruim em cada cinco. Uma falha em 100 já é 1%. Duas passam do limite.

Quem tem filiais grandes e pequenas com a mesma regra está punindo as pequenas. Três remédios, do mais barato ao mais caro: um mínimo em **número** de falhas junto com a taxa, como "acima de 1% e pelo menos 10 linhas"; juntar dias para as cargas pequenas; ou um limite por tamanho, tirado desta conta.

A hipótese frágil é a independência. Falhas de verdade vêm em blocos: uma agência, um lote, uma hora. Em blocos, os dias bons ficam mais desiguais, e o limite dispara mais do que a tabela promete. Use os seus últimos noventa dias no lugar da fórmula, se você os tem.

# linhas
## Linha 3: a soma não aceita quarentena
Por que "soma não bate com o razão" bloqueia tudo, e não separa as linhas que estragam a soma? Porque não há como saber quais são. [aula:contrato] prova que uma regra só aponta linhas quando vale para qualquer parte da tabela e para qualquer pilha de tabelas boas. A soma falha nas duas.

| Tipo de regra | Exemplo | O que a falha aponta | Reação possível |
|---|---|---|---|
| de linha | contrato vazio, valor negativo | a linha | as três |
| de grupo | `id` repetido | o grupo | reter o **grupo**, bloquear ou avisar |
| de tabela | soma, total de linhas | a carga | bloquear ou avisar |

O caso do meio pede cuidado. Diante de dois registros com o mesmo `id`, muita gente guarda o primeiro e retém o segundo. "Primeiro" é a ordem em que o arquivo veio. Se nada na regra diz qual é o certo, retenha os dois e diga que são dois. Escolher um é uma decisão de negócio, disfarçada de limpeza.

Aqui está também o motivo do `limite` na linha 4 da primeira passada. Uma regra de linha com 1% de tolerância deixa de ser regra de linha: a **taxa** é uma medida da tabela. As linhas ruins vão para a quarentena pela regra. A carga para pela taxa. São dois portões, um dentro do outro.

## Reter uma linha arrasta outras
Um contrato é retido porque o fornecedor não existe no cadastro. Os pagamentos daquele contrato estão corretos. Se forem publicados, apontam para um contrato que a tabela não tem. Quem junta as duas perde os pagamentos sem aviso, como em [aula:join].

::: teorema A menor quarentena que não deixa ponta solta
Cada linha pode depender de outras. Seja $B$ o conjunto das linhas ruins. Chame de $B^*$ o conjunto formado por $B$ e por todas as linhas que dependem de alguma de $B$, direta ou indiretamente. Então publicar tudo menos $B^*$ não deixa nenhuma linha apontando para uma retida, e qualquer outra quarentena com essa propriedade que contenha $B$ contém $B^*$.
:::
::: demonstracao
Suponha que uma linha publicada $x$ dependa de uma retida $y$, com $y$ em $B^*$. Então $x$ depende, por meio de $y$, de alguma de $B$, e estaria em $B^*$. Contradição.

Seja agora $Q$ outra quarentena que contém $B$ e não deixa ponta solta. Se uma linha está em $B^*$, há uma corrente de dependências dela até $B$. O último elo está em $Q$, porque $B \subseteq Q$. O anterior depende dele, e precisa estar em $Q$, ou seria uma ponta solta. Subindo elo por elo, a corrente inteira está em $Q$. $\blacksquare$
:::

::: experimento Três linhas ruins, três tamanhos de quarentena
```python rodar
depende = {
    "pagamento 71": "contrato 7",
    "pagamento 72": "contrato 7",
    "pagamento 81": "contrato 8",
    "recibo 71": "pagamento 71",
    "contrato 7": "fornecedor A",
    "contrato 8": "fornecedor A",
}


def arrastar(ruins):
    retidas = set(ruins)
    while True:
        novas = {f for f, pai in depende.items() if pai in retidas and f not in retidas}
        if not novas:
            return sorted(retidas)
        retidas |= novas


print(arrastar({"recibo 71"}))
print(arrastar({"contrato 7"}))
print(len(arrastar({"fornecedor A"})), "de 7")
```
:::

Uma linha na ponta leva só ela. Um fornecedor leva tudo. Calcule o arrasto **antes** de decidir a reação: se reter uma linha retém metade da carga, talvez bloquear seja mais honesto. E se o arrasto for grande demais, há uma quarta saída, publicar a linha marcada como "em exame", para que nada fique solto. O preço é que todo leitor precisa conhecer a marca.

## O portão precisa ficar antes da porta
A documentação do `dbt build` descreve a ordem do trabalho: o modelo é gravado e **depois** os testes de dados rodam sobre ele. Se um teste falha, os modelos que dependem dele são pulados [@dbtbuild2026, seções Skipping on failures e Tests]. Isso protege quem vem depois. Quem lê direto a tabela testada já está vendo o dado que falhou.

A solução é gravar ao lado, conferir e só então trocar o que o nome aponta.

::: experimento Quem lê nunca vê a versão que falhou
```python rodar
import duckdb

b = duckdb.connect()
b.execute("create table dia_1 as select 1 as id, 50 as valor")
b.execute("create view pagamentos as select * from dia_1")


def publicar(tabela, linhas):
    b.execute(f"create table {tabela}(id int, valor int)")
    b.executemany(f"insert into {tabela} values (?,?)", linhas)
    teste = f"from {tabela} where (valor > 0) is not true"
    ruins = len(b.execute(teste).fetchall())
    if ruins:
        return f"{tabela}: {ruins} ruim, fica a anterior"
    b.execute(f"create or replace view pagamentos as select * from {tabela}")
    return f"{tabela}: publicada"


def ver():
    return b.execute("from pagamentos order by id").fetchall()


print(publicar("dia_2", [(1, 50), (2, None)]), ver())
print(publicar("dia_3", [(1, 50), (2, 70)]), ver())
```
:::

O dia 2 foi gravado e reprovado, e a visão continuou no dia 1. A troca é um comando só. Entre conferir e trocar, ninguém pode mexer na tabela nova; em um banco com muita gente, isso pede uma transação ou uma tabela que ninguém mais conhece. O preço é guardar duas versões e um instante de espera. [aula:sdcontrato] usa a mesma troca em um caso completo.

## As três reações não registram a mesma coisa
A documentação da Databricks tem um detalhe que muda a sua segunda-feira. As reações de aviso e de descarte deixam medidas de quantas linhas falharam. A de falha, que interrompe a carga, **não** deixa, porque a execução para quando acha a linha ruim [@databricks2026, seção Expectation tracking metrics]. No dia em que você mais precisa saber quantas linhas estavam ruins, a ferramenta sabe que houve uma.

Há outro detalhe na página de padrões avançados. Uma das formas de escrever a quarentena junta duas regras com "ou" para contar as retidas, enquanto a marca da linha exige as duas [@databricksq2026, seção Quarantine invalid records]. Lendo a lógica, a contagem só vê as linhas em que as **duas** falham, e a marca retém as linhas em que **qualquer uma** falha. O painel mostraria menos do que a tabela retém. É a nossa leitura do exemplo em 30 de dezembro de 2026, sem execução no produto. O hábito que fica vale em qualquer ferramenta: a contagem de retidas sai da tabela de retidas, e não de uma segunda versão da regra.

# quebre
## Um plano de voo, e nenhum lugar para pô-lo de lado
Em agosto de 2023, um único plano de voo parou o processamento automático no Reino Unido. O programa achou um absurdo no plano e se desligou, e o reserva fez o mesmo. A história dos dois sistemas iguais está em [aula:fasecapp], e a das primeiras horas, em [aula:primeirahora]. Aqui interessa um parágrafo do relatório: **por que não havia quarentena?**

A comissão perguntou, e as respostas são boas. O fabricante explicou que nenhuma mensagem podia se perder, porque a ordem importa: um plano pode ser corrigido por outro que chega depois, e a correção sem o original não faz sentido [@caa2024, p. 18]. A empresa de controle aéreo acrescentou que o programa não tinha como saber se o defeito era daquele plano ou de muitos. Seguir adiante sem saber não parecia seguro [@caa2024, p. 18 e 19].

A comissão ouviu e discordou. Para ela, o desenho deveria ter previsto algo melhor, como separar o dado que faria o sistema parar [@caa2024, p. 19]. O conserto do dia, aliás, foi uma quarentena feita à mão: mover aquele plano para uma fila de pausa, quatro horas depois do começo [@caa2024, p. 14].

As duas objeções merecem resposta, e não desprezo. A tabela é nossa.

| Objeção | O que ela exige do desenho |
|---|---|
| a ordem importa | reter também tudo o que depende do retido: o arrasto da seção "Linha a linha" |
| pode ser um ou podem ser muitos | reter até um número, e parar ao passar dele |
| alguém precisa tratar o retido | medir quantos a pessoa trata por hora |

A terceira linha tem número. Em um dia cheio, o sistema tratava de 700 a 800 planos por hora, e o trabalho manual, cerca de 60 [@caa2024, p. 11]. Quarentena para poucos planos, sim. Para muitos, ela seria uma parada com outro nome. **O limite entre separar e bloquear é a capacidade de quem esvazia.**

## Uma quarentena com prazo escrito em norma
Há um exemplo brasileiro desenhado com cuidado. Quando um Pix chega com suspeita de fraude, a instituição de quem recebe bloqueia o valor por cautela. A regra diz o que quase nenhuma tabela de quarentena diz [@bcb1, art. 39-B].

| Pergunta | O que a norma responde |
|---|---|
| Que sinais olhar? | uma lista mínima, e outros a critério de cada instituição (§ 1º) |
| Quem fica sabendo? | quem recebe, **imediatamente** (§ 3º) |
| Até quando? | no máximo 72 horas (§ 4º) |
| O que se faz no intervalo? | avaliar se há indícios que sustentem a suspeita (§ 5º) |
| Como termina? | devolução a quem pagou, ou fim imediato do bloqueio, com aviso (§ 6º) |

Lemos o texto em 30 de dezembro de 2026. Repare no § 6º: há duas saídas, e "continuar esperando" não é uma delas. Copie a tabela para a sua quarentena e veja quantas células ficam vazias. Não é orientação jurídica; quem opera Pix deve falar com a área responsável.

## Quem fica retido?
Uma regra igual para todos pode reter alguns muito mais do que outros. Stefan Grafberger e colegas construíram uma ferramenta que acompanha programas de preparo de dados e compara a proporção de cada grupo antes e depois de cada filtro. A razão, dizem, é que um filtro ou uma junção pode mudar muito quem está representado, e em passos separados isso é difícil de ver [@grafberger2022, p. 1103].

A pergunta se aplica à fiscalização. Edmundo Trench analisou 30 mil declarações de imposto de renda de 2019, do Sudeste, metade retida na malha fina e metade não. Pelo resumo, que é o que lemos, não houve variação significativa por raça ou gênero. Houve por idade, escolaridade, renda, ocupação e estado [@trench2024]. O próprio resumo lista limites, entre eles a falta de outras regiões e de como esses atributos se distribuem entre todos os declarantes. O estudo não conclui se a malha é justa. Ele mostra que a pergunta tem resposta quando alguém a faz.

Faça-a com uma consulta: a taxa de retidas por filial, por canal, por tamanho de fornecedor. Diferença não prova injustiça. Uma filial pode ter um formulário sem o campo que a regra exige. Nesse caso, a regra está certa e o formulário precisa mudar.

## "Você me disse 99,4%"
*Carga de junho aprovada. 99,4% das linhas publicadas.*

Zulmira mandou essa mensagem no dia 3 de julho, às 8h50. Às 9h05, Leocádio respondeu: "Está completo?". Ela escreveu: "99,4%". Os dois lembram das palavras, porque voltaram a elas muitas vezes. O Instituto Maré Cheia, que mantém uma escola técnica e um laboratório, é inventado, assim como as pessoas e os valores.

No dia 5, Leocádio, que cuida da controladoria, mostrou ao conselho que o instituto tinha gasto R\$ 994 mil em junho, para uma previsão de R\$ 1,45 milhão. Sobravam 31%. O conselho aprovou na hora passar R\$ 300 mil para a reforma da quadra, um pedido de quatro anos.

No dia 9, um fornecedor de equipamento telefonou perguntando pelo pagamento. O pagamento existia. Estava na quarentena, com outros 59, porque o setor de compras tinha criado um cadastro novo e os números de contrato ainda não haviam sido copiados. Somavam R\$ 447 mil. Junho custara R\$ 1,44 milhão. Não sobrava quase nada.

### Duas frases verdadeiras
**Zulmira** cumpriu o combinado. O roteiro do portão, escrito por ela e aprovado pela controladoria em março, manda informar a taxa de linhas. A taxa era aquela. A lista das retidas estava na pasta de sempre, com um link no pé da mensagem. "Ninguém abriu", diz ela.

**Leocádio** fez uma pergunta direta e recebeu um número alto. Na língua dele, "99,4%" quer dizer "falta um troco". Ele assinou uma folha com base nisso e agora vai dizer ao conselho que a folha estava errada em R\$ 447 mil. "Eu perguntei", diz ele.

Todd Rogers e colegas estudaram o uso de frases verdadeiras que deixam uma impressão falsa, em negociações. Pelo resumo, que é o que lemos, quem fala se apega à verdade da frase, e quem ouve, à impressão que ficou. O julgamento é mais duro quando a frase responde a uma pergunta direta [@rogers2017]. O estudo trata de quem engana **de propósito**, e não é o caso de Zulmira. Ele ajuda a entender por que Leocádio se sentiu enganado por alguém que não mentiu, e por que repetir "mas a frase era verdadeira" piora a conversa.

### Corrigir em silêncio, corrigir em público
**Deixar junho como está e acertar em julho.** Os sessenta pagamentos entram no mês seguinte, e os totais do ano fecham. Ninguém passa vergonha. Leocádio chegou a propor isso.

**Reemitir junho hoje, com uma nota.** O conselho recebe os dois números, a causa e o que muda. A quadra volta para a fila.

**Bloquear sempre que houver retido.** A controladoria nunca mais vê total incompleto. Também não vê o mês até o último contrato ser copiado, e em junho isso levou seis dias.

Eles reemitiram. O que decidiu foi uma pergunta de Zulmira: "alguém já fez alguma coisa com o número?". O conselho tinha feito. **Correção silenciosa serve quando ninguém decidiu nada com o erro**, e aí o acerto em julho, com registro, teria sido uma escolha razoável.

A nota levou as duas assinaturas. Zulmira escreveu a frase mais difícil: "informei a parte das linhas, e não a parte do valor, que era 31%". Leocádio escreveu a dele: "apresentei o total sem perguntar o que faltava".

O preço foi alto. A quadra parou, e a diretora da escola soube pelo conselho, e não por eles. Compras apareceu na nota como origem do atraso, sem ter sido ouvida antes, e a chefe do setor passou duas semanas respondendo por escrito. Ela tinha razão em se queixar: o cadastro novo foi aprovado sem que ninguém lhe dissesse que o portão lia aquele campo.

A mensagem do portão mudou:

*Junho: R\$ 994 mil publicados. R\$ 447 mil retidos (31% do valor, 60 pagamentos), todos sem número de contrato. **Não use para fechar o mês.** Próxima atualização: hoje, 17h, com Zulmira.*

::: exercicio Responda "está completo?"
São 9h05 do dia 3. Leocádio pergunta se a carga está completa. Você sabe o que Zulmira sabia: a taxa de linhas, a regra que reteve e o link da lista, que ainda não abriu. Escreva a resposta, em até quatro frases.
:::
::: solucao
Uma versão: "Ainda não. Faltam 60 pagamentos, retidos por estarem sem número de contrato, e não sei quanto somam. Olho isso agora e digo até as 9h30. Se você precisar do total antes, me avise para quê, porque talvez ele não sirva."

**Correção, de 0 a 5.** Começa pelo "não" (1). Diz o que falta na unidade de quem pergunta, ou admite que ainda não sabe (2). Dá um prazo curto (1). Pergunta para que o número será usado (1). Quem responde "99,4%, a lista está no link" acerta a taxa e fica com 0 ou 1.
:::

**Um degrau acima.** Uma pessoa especialista trata a mensagem do portão como parte do portão, com teste: dada uma quarentena de 0,6% das linhas e 31% do valor, o texto que sai permite fechar o mês? Quem dirige olha a data. O conselho decidiu em dez minutos sobre uma sobra de 31% em um mês comum, e ninguém na mesa estranhou. Uma boa notícia desse tamanho merecia a mesma desconfiança que uma perda. E foi a direção que aprovou um cadastro novo sem perguntar quem lia o antigo.

## Quando o portão atrapalha
- **O leitor é uma tendência, e o erro é pequeno e conhecido.** Publique com aviso. Atrasar uma curva de seis meses por três linhas não ajuda ninguém.
- **Não há dado de ontem que sirva.** Bloquear deixa a tela vazia. Em um painel de leitos ou de estoque de remédio, talvez um dado marcado como suspeito seja melhor do que nenhum. Quem decide é a pessoa que age com ele.
- **A regra nasceu ontem.** Comece por aviso, como disse a primeira passada, e escreva o dia em que ela será promovida ou apagada. Regra em aviso eterno é ruído.
- **O reparo é conhecido e seguro.** Um espaço a mais no fim do texto não precisa de quarentena. Conserte na passagem, conte quantas foram e guarde o original.

# agora
## A folha do portão
Uma por regra. A coluna da direita é um exemplo com valores inventados.

| Campo | Exemplo |
|---|---|
| Regra e tipo | contrato vazio; regra de linha |
| Reação | reter, com arrasto dos recibos |
| Limite em linhas | 1% e pelo menos 10 linhas |
| Limite em valor | 2% do total do dia |
| Ao passar do limite | bloqueia; fica a versão de ontem, com data |
| Quem esvazia, e quantas por hora | Zulmira e compras; 25 |
| Prazo de cada linha | 2 dias úteis; depois disso, decide a controladoria |
| O que a mensagem diz | valor retido, para que **não** usar, próxima hora |
| Quem fica mais retido | taxa por filial, olhada todo mês |
| Data de revisão | 30 de setembro |

## Exercícios, da reação ao parecer
::: exercicio 1. Que portão é este?
Para cada caso, diga o tipo da regra e uma reação defensável: (a) data de nascimento no futuro, em 3 de 8.000 cadastros; (b) dois pedidos com o mesmo número; (c) o arquivo de hoje tem 40 linhas, e o normal é 9.000; (d) coluna `cor` com um valor nunca visto.
:::
::: solucao
(a) De linha. Reter, ou publicar com o campo vazio e marcado, se a data não entra na decisão de quem usa. (b) De grupo. Reter os dois. (c) De tabela. Bloquear, e telefonar: a quarentena não ajuda, porque as 40 linhas podem estar perfeitas. (d) De linha, e do tipo **novo**. Publicar com aviso e perguntar a quem cuida das cores. Reter aqui puniria o produto recém-lançado.
:::

::: exercicio 2. Ache o limite que protege
Uma carga tem 2.000 linhas e soma 800 mil. Vão para a quarentena 14 linhas, que somam 96 mil. (a) Calcule as duas taxas. (b) O limite é de 1% das linhas: passa? (c) Que limite em valor teria parado? (d) Quanto vale, em média, uma linha retida diante de uma publicada?
:::
::: solucao
(a) 0,7% das linhas e 12% do valor. (b) Passa. (c) Qualquer um abaixo de 12%. (d) Retida: $96.000/14 \approx 6.857$. Publicada: $704.000/1.986 \approx 354$. A razão é de cerca de 19. É um sinal, por si só, de que a regra pega um tipo de linha, e não um azar espalhado.
:::

::: exercicio 3. A quarentena se paga?
Publicar uma linha errada custa 400. Descartar uma certa custa 100. O exame de cada uma custa 60. (a) Existe faixa em que reter é a melhor? (b) O que muda se um formulário melhor baixar o exame para 10? (c) O que a conta esquece?
:::
::: solucao
(a) $60/400 + 60/100 = 0{,}75 < 1$. Existe: de 15% até 40% de chance de erro. (b) De $10/400 = 2{,}5\%$ até $1 - 10/100 = 90\%$. (c) Que o exame pode errar; que ele demora, e a demora custa a quem espera; que o preço de descartar uma linha certa pode cair sobre uma pessoa que não está na conta; e que $p$ quase nunca é conhecido.
:::

::: exercicio 4. Demonstre: duas quarentenas seguidas
Duas regras de linha são aplicadas em sequência: a segunda só olha o que a primeira publicou. Mostre que o conjunto publicado é o mesmo em qualquer ordem. Depois diga o que muda na **contagem por motivo**, e por que isso importa.
:::
::: solucao
Uma linha é publicada se passa nas duas regras. Como cada regra olha só a linha, o resultado de uma não depende de a outra ter rodado antes, e "passa na primeira e na segunda" é o mesmo que "passa na segunda e na primeira".

A contagem muda. Uma linha que falha nas duas é contada pelo motivo da regra que veio antes. Trocar a ordem transfere linhas de um motivo para o outro, e o relatório parece dizer que um defeito diminuiu. Registre **todos** os motivos de cada linha retida, mesmo depois do primeiro.

Com regra de grupo a demonstração não vale. Se a primeira regra retém uma das duas linhas de `id` repetido, a segunda não vê repetição nenhuma e publica a outra. Ali a ordem muda o que é publicado.
:::

::: exercicio 5. A linha volta
Na quinta, 12 linhas da carga de segunda foram corrigidas e saem da quarentena. Escreva três cuidados para que elas entrem na tabela uma vez só e no dia certo.
:::
::: solucao
**Entram com a data do fato, segunda, e com a data em que entraram, quinta.** O total de segunda muda, e quem o usou precisa poder ver os dois números; [aula:viagem] mostra uma forma. **Entram por chave**, trocando a linha se ela já existe, para que uma segunda tentativa não duplique; é o assunto de [aula:backfill]. **Passam pelo portão de novo**, inteiras: quem corrigiu o contrato pode ter estragado o valor. E saem da quarentena no mesmo passo em que entram na tabela, ou a conta de chegadas, publicadas e retidas deixa de fechar.
:::

::: exercicio 6. Qualificação: o banco de leite humano
Uma rede fictícia de 9 postos coleta leite humano e publica, às 6h, a lista do que pode ser distribuído a recém-nascidos internados. Fatos: (1) cada frasco tem posto, doadora, volume, temperatura no transporte e resultado do exame; (2) sem resultado, o frasco não pode sair; (3) na carga de hoje, 4% dos frascos estão sem temperatura, quase todos do posto 7; (4) o posto 7 fica a três horas de estrada e trocou o termômetro na semana passada; (5) a lista de ontem inclui frascos já usados; (6) há uma pessoa para telefonar aos postos, a partir das 5h, e cada ligação leva 10 minutos; (7) o limite atual é "acima de 2% de qualquer falha, bloqueia a lista inteira"; (8) a coordenação quer trocar o limite para 5% hoje, "só para passar".

Decida o que fazer hoje às 5h e o que mudar depois. Diga o que não cabe a você decidir.
:::
::: solucao
**Hoje.** Bloquear tudo é a pior saída: a lista de ontem oferece frascos que não existem, e os postos sem defeito esperam pelo posto 7. Subir o limite para 5% publicaria os frascos sem temperatura, se a regra só avisa abaixo dele. A saída é reter **os frascos** sem temperatura e publicar o resto, com o volume disponível por posto e o aviso do que falta. A regra do exame continua sem tolerância nenhuma.

**A ligação das 5h.** Uma pessoa e seis ligações por hora: a primeira é para o posto 7. A pergunta é se a temperatura foi medida e não chegou, ou se não foi medida. No primeiro caso, alguém digita, e o frasco passa de novo pelo portão. No segundo, fica retido.

**O que não me cabe.** Se um frasco sem registro de temperatura pode ser usado é decisão da responsável técnica pela saúde, com a norma dela na mão. O portão não a substitui, nem com limite de 5%, nem com boa intenção às 5h.

**Depois.** Separar as regras: exame e temperatura são de linha, sem tolerância. O limite por **posto** entra no lugar do limite da rede: "posto acima de 20% sem temperatura: ligar". Um limite em volume, porque é volume que alimenta. E o posto 7 recebe um aviso antes da próxima troca de aparelho, com um teste no mesmo dia. Conferir se os postos distantes ficam retidos mais vezes ao longo do mês; se ficam, o transporte ou o formulário precisa mudar.

**À coordenação.** "O limite de 5% resolveria a mensagem, e não o frasco. Posso publicar 96% agora, sem mudar regra nenhuma."

**Correção, de 0 a 10.** Percebe que a versão de ontem não serve (2). Retém por frasco, e não por lista (2). Mantém tolerância zero onde há risco à saúde (1). Usa a hora e a capacidade reais para ordenar as ligações (1). Diz o que é decisão da área de saúde (2). Recusa a mudança de limite e oferece outra saída (1). Olha se o posto distante é retido mais vezes (1). Quem sobe o limite fica abaixo de 4, mesmo que explique bem.
:::

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** O que as pessoas entendem quando um relatório diz "99,4% das linhas aprovadas"?

**Método.** Mostre o mesmo total a três grupos sorteados. O primeiro lê a taxa em linhas. O segundo, o valor retido. O terceiro, o valor retido e uma frase sobre para que não usar o número. Peça a cada pessoa uma decisão com o total e a confiança que ela tem.

**Dado.** Decisão, confiança, tempo e se a pessoa pediu mais informação antes de decidir.

**Ameaças à validade.** Em um teste, ninguém perde dinheiro, e as pessoas podem ler com mais atenção do que às 9h de um fechamento. A formação pesa: compare quem trabalha com contas e quem não trabalha.

**Por que vale.** Não encontramos, nesta busca, estudo que teste a mensagem de um portão de dados. É uma parte barata de mudar.

# lembrar
## O que está firme e o que é aposta
**Provado aqui.** O corte desloca a média pelo produto da fração retida e da diferença entre os grupos. Separar por regra e negação perde o desconhecido. A quarentena só se paga quando o exame é barato diante dos dois erros. A menor quarentena sem ponta solta é a das linhas ruins com tudo o que depende delas.

**Documentado por outros.** O plano de voo sem lugar para ficar de lado, com as razões de quem o desenhou assim e a discordância da comissão. O bloqueio cautelar do Pix, com prazo e duas saídas. A ordem em que o dbt grava e testa.

**Lido só no resumo.** Três das onze obras desta aula: a regra de recusa de 1970, o estudo sobre frases verdadeiras que enganam e a dissertação sobre a malha fina. Usamos delas o que o resumo diz.

**Escolha desta aula.** Duas réguas por limite, mínimo de linhas junto com a taxa, prazo para cada linha retida. São boas práticas com custo, e não resultados de pesquisa.

## Debates que continuam
::: debate Quem deve abrir a porta quando a regra fecha?
**A equipe de dados.** Ela responde em minutos e conhece a regra. O risco é decidir sobre um negócio que não é dela, como no caso do leite.

**Quem usa o dado.** Conhece a consequência. O risco é ter pressa, e pedir 5% "só para passar".

**O que propomos.** Quem usa decide **se serve** e assina o uso. Quem cuida da regra decide **se a regra muda**, e não no mesmo dia. As duas chaves separadas evitam que a pressa de hoje vire a regra de amanhã. [aula:gateonda] discute a troca de critério no meio do caminho.
:::

::: debate Publicar incompleto ou esperar?
**Publicar.** O incompleto com explicação permite trabalhar, e a espera também tem preço.

**Esperar.** Explicação se perde. O número é copiado para uma apresentação, e a nota fica para trás. Foi o que aconteceu no conselho.

**Quando cada um ganha.** Se o leitor consome linhas, uma por uma, publique as boas. Se ele consome o **total**, e o retido pesa, espere ou mude o nome do total. "Total parcial de junho" é outra coisa, e o nome viaja junto com o número.
:::

## Perguntas em aberto
::: aberto Como escolher o que examinar primeiro?
A revisão de Hendrickx e colegas trata de quando recusar, com custos dados [@hendrickx2024, p. 12]. Na quarentena, o custo muda com a fila: a décima linha do dia custa mais que a primeira. Investigação possível: com um mês de quarentena real, comparar três ordens (chegada, valor, número de linhas arrastadas) pelo valor liberado até o meio-dia. A ameaça é que o tempo de exame depende da linha.
:::
::: aberto Quanto a quarentena distorce as decisões?
A ferramenta de Grafberger e colegas mostra a mudança na proporção dos grupos [@grafberger2022, p. 1103]. Falta ligar essa mudança a uma decisão que teria sido outra. Um começo: guardar o relatório como foi publicado, refazê-lo quando a quarentena esvaziar e contar quantas conclusões mudam.
:::

## O que faria esta aula mudar de conselho
- Se as suas linhas retidas forem parecidas com as publicadas, em valor e em grupo, a taxa em linhas já conta a história.
- Se o exame puder ser feito por uma regra segura, a pessoa sai da conta, e quase toda dúvida merece ser retida.
- Se todos os seus leitores usam linhas e nenhum usa totais, publicar o incompleto deixa de ser arriscado.

## Seis perguntas para a segunda-feira
1. Quanto **valem** as linhas que estão retidas hoje?
2. Chegadas menos publicadas menos retidas dá zero? E com uma linha vazia?
3. Quantas linhas por hora a pessoa que esvazia consegue tratar?
4. Se o portão bloquear agora, que número fica no ar, e quem decide com ele?
5. Quem lê a tabela a vê antes ou depois do teste?
6. Alguém já fez alguma coisa com o número que preciso corrigir?
