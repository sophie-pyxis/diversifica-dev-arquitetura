# ideia
## Toda conferência tem um ponto cego, e dá para descrevê-lo

A primeira passada mostrou três contas erradas debaixo de dois totais iguais. Para confiar em uma conferência, não chega saber o que ela encontra. É preciso saber **o que ela nunca encontraria**.

Chame de $d_i$ a diferença da conta $i$: o saldo no novo menos o saldo no antigo, com zero para conta que não existe. A lista de todas as diferenças é $d = (d_1, \dots, d_n)$. Os sistemas batem quando todos os $d_i$ são zero e as contas são as mesmas.

::: definicao Ponto cego de uma conferência
O ponto cego é o conjunto das listas $d$, com pelo menos uma diferença, para as quais a conferência responde "tudo certo".
:::

O ponto cego do total cabe em uma linha: são todas as listas em que $d_1 + \dots + d_n = 0$. O da comparação conta por conta é vazio, desde que ela parta da união dos dois lados e compare com igualdade estrita. O de uma amostra são todas as listas cujas diferenças ficaram fora do sorteio.

Essa forma de olhar muda a conversa. Em vez de discutir se a conferência é "boa", a equipe pergunta: *os erros que esta migração costuma produzir caem no ponto cego?* Como veremos, os do total caem, e não por azar.

## Conferir entre sistemas e conferir por dentro são dois trabalhos

A palavra "conferência" cobre duas comparações que se completam.

**Entre sistemas.** O saldo da conta 2 é igual no antigo e no novo? Encontra o que a migração perdeu, repetiu ou traduziu mal. Não encontra o que já estava errado no antigo e foi copiado com fidelidade.

**Por dentro de um sistema.** O saldo de hoje é o de ontem mais os lançamentos do dia? Encontra saldo mexido sem lançamento. Não encontra um lançamento que nunca chegou, porque sem ele o saldo e a lista continuam coerentes.

| Situação | Entre sistemas | Por dentro do novo |
|---|---|---|
| O novo não recebeu um lançamento | Acusa | Não acusa |
| O novo alterou um saldo sem lançamento | Acusa | Acusa |
| Os dois calculam a tarifa errada do mesmo jeito | Não acusa | Não acusa |
| O antigo tinha um erro de 2009, copiado para o novo | Não acusa | Acusa, se a história foi copiada |

A terceira linha é a que assusta. Duas conferências verdes, e a pessoa paga a tarifa errada. Para ela só serve uma terceira ponta: o contrato, o extrato de outra instituição, a contagem física, a reclamação de quem paga. **Reconciliar compara cópias; não compara com o mundo.**

A distância entre a base e o mundo pode ser grande. DeHoratius e Raman examinaram quase 370 mil registros de estoque de 37 lojas de um varejista e encontraram 65% deles em desacordo com a prateleira [@dehoratius2008]. Lemos só o resumo. Se essa rede migrasse de sistema e conferisse tudo com perfeição, teria duas bases idênticas, e erradas no mesmo lugar em dois de cada três produtos.

## A ideia veio da rede, do disco e do caixa

Três ofícios chegaram à mesma prática por caminhos diferentes.

Quem projetava redes percebeu que garantir cada trecho não garante o caminho. Saltzer, Reed e Clark contam um caso do MIT. Cada ligação da rede conferia os dados em trânsito, e as equipes confiaram nisso. Uma das máquinas do meio tinha um defeito raro: ao copiar na própria memória, trocava dois bytes de lugar, mais ou menos uma vez a cada milhão. Arquivos de um sistema operacional passaram por ela muitas vezes, e alguns se estragaram. O conserto foi comparar à mão com listagens antigas [@saltzer1984, p. 3 e 4]. Para esta aula, repare no tipo do erro: dois bytes trocados **não mudam a soma dos bytes**. Era um erro no ponto cego de um total.

Quem mantinha arquivos iguais em lugares distantes tinha linhas caras e muito dado. Em 1983, John Metzner propôs uma estrutura de resumos que descobre, com pouca comunicação, se duas cópias grandes são iguais e, se não forem, **onde** diferem [@metzner1983]. É a ideia de somar por grupos e descer só onde há diferença, que a primeira passada citou como saída para bases grandes.

Quem guarda dinheiro alheio recebeu a exigência por escrito. Em 2024, depois da quebra de uma empresa que ligava aplicativos a bancos, o órgão que garante os depósitos nos Estados Unidos propôs uma regra: bancos com certas contas de terceiros teriam de reconciliar os registros de quem é dono do dinheiro **pelo menos no fechamento de cada dia útil** [@fdic2024, p. 8 do arquivo]. O texto reconhece que há diferenças de tempo, de lançamentos ainda não registrados, e pede que sejam tratadas. Era uma proposta; não verificamos se virou regra final.

As três tradições respondem a perguntas diferentes: *a cópia chegou?*, *onde está a diferença?* e *de quem é este dinheiro?* Uma conferência diária de migração precisa das três.

## Comparar o que está guardado ou acompanhar o que mudou?

::: debate Fotografia ou diário?
**Comparar fotografias.** Lê o estado dos dois lados e acha a diferença, venha de onde vier: carga malfeita, mão humana no banco, disco, programa. Não precisa de história. Eppstein e colegas defendem métodos desse tipo lembrando o que o diário exige: integrar o registro a todo programa que altera dados, guardá-lo e manter a noção de até onde cada par já conversou [@eppstein2011, p. 1].

**Acompanhar o diário.** Lê as mudanças de um lado e confere se cada uma chegou ao outro. É barato e quase imediato, e só vê o que passou pelo diário. Um acerto feito direto na tabela, com o registro desligado, fica invisível.

**O que o Pix faz.** Oferece os dois: o registro contínuo de chaves incluídas e excluídas, que o Banco Central recomenda acompanhar, e o resumo com a lista completa, para verificar [@dict2026, p. 61]. É o desenho que esta aula recomenda para migração. O diário acha cedo o que é comum. A fotografia acha tarde o que ninguém imaginou.
:::

## Quatro vizinhos que têm aulas próprias

**Dois números para a mesma pergunta.** Quando dois relatórios discordam porque contam coisas diferentes, o trabalho é explicar a ponte entre eles, e está em [aula:conflitonumero]. Lá também está a prova de que um saldo pequeno pode esconder um bruto enorme. Aqui os dois lados deveriam ser **iguais**, e toda diferença é defeito ou atraso.

**Contagens.** [aula:c4comp] prova que quantidades iguais não garantem conjuntos iguais. Tudo o que vale lá para contagens vale aqui para linhas de tabela.

**Comparar respostas.** Mandar o mesmo pedido aos dois sistemas e comparar o que respondem é [aula:sombra]. Aquilo testa o comportamento; isto confere o que ficou guardado.

**Quando desligar.** Por quanto tempo manter os dois sistemas e quando parar de comparar é [aula:dualrun].

# imagine
## A cantina ensina a hora, e esconde o tamanho

A analogia dos dois caixas acerta em duas coisas. A soma bateu porque um erro cancelou o outro. E conferir no mesmo dia vale mais do que conferir melhor na semana seguinte, porque alguém ainda lembra da venda de meio-dia.

Ela esconde três dificuldades.

**São dois caixas.** Com dois, conferir um por um não custa nada. Com 40 milhões de contas, a comparação completa disputa a madrugada com o resto do banco. Boa parte desta aula trata de comparar tudo sem ler tudo.

**Os caixas estão fechados.** A escola fecha, ninguém vende, e as gavetas ficam paradas. Um banco recebe Pix às três da manhã. Conferir dois sistemas em movimento é como contar as moedas enquanto alguém paga um suco.

**A culpa parece óbvia.** Faltam 5 em um caixa, e todos olham para quem estava nele. Em sistemas, a diferença quase nunca nasce onde aparece. O caixa com 5 a mais e o com 5 a menos podem ser um único engano: uma nota guardada na gaveta errada. Quem trata cada diferença como falta de alguém perde o par, e pode acusar uma pessoa por um defeito de programa. A aula [aula:conflitonumero] conta um caso em que isso destruiu vidas.

# preveja
## "Seria coincidência demais os erros se anularem"

É o primeiro argumento a favor dos totais, e parece sólido. Se os erros fossem sorteados, um de cada vez e com valores quaisquer, seria mesmo raro eles somarem zero.

Mas os erros de uma migração bancária não são sorteados assim. **Uma transferência entre duas contas do banco tira de uma e põe na outra.** Se o novo perde essa transferência inteira, uma conta fica com dinheiro a mais, a outra com a mesma quantia a menos, e o total não se move. O mesmo vale se ela for aplicada duas vezes, ou com o valor errado nas duas pontas, ou na conta errada.

O cancelamento não é coincidência. É a regra contábil funcionando. O programa mostra duas transferências perdidas.

```sql rodar
create table antigo (conta integer, saldo integer);
insert into antigo values
  (1, 90000), (2, 30000), (3, 52000), (4, 8000), (5, 0);
create table movimento (de integer, para integer, valor integer);
insert into movimento values (1, 2, 20000), (3, 4, 7000), (2, 5, 1500);
create table perdido (de integer, para integer, valor integer);
insert into perdido values (1, 2, 20000), (2, 5, 1500);
create table novo as
select conta, saldo
  + coalesce((select sum(valor) from perdido where de = conta), 0)
  - coalesce((select sum(valor) from perdido where para = conta), 0)
  as saldo
from antigo;
select (select count(*) from antigo) as contas_antigo,
       (select count(*) from novo) as contas_novo,
       (select sum(saldo) from antigo) as total_antigo,
       (select sum(saldo) from novo) as total_novo;
select conta, a.saldo as no_antigo, n.saldo as no_novo,
       n.saldo - a.saldo as diferenca
from antigo a full join novo n using (conta)
where a.saldo is distinct from n.saldo
order by conta;
```

Mesma quantidade de contas, mesmo total, e três pessoas com o saldo errado. Uma delas ficou negativa. A diferença da conta 2, −18.500, ainda mistura duas transferências: faltou entrar 20.000 e faltou sair 1.500.

```svg alt="Dois sistemas: no antigo Ana tem 70 e Bia 50; no novo Ana tem 90 e Bia 30; os dois totais são 120" legenda="Compare linha a linha. As duas diferenças têm o mesmo tamanho e sinais opostos, porque são as duas pontas de um só pagamento."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="100" y="30" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">antigo</text><rect x="20" y="44" width="160" height="44" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="30" y="72" font-size="15" fill="#a9b7c6" text-anchor="start">Ana</text><text x="170" y="72" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">70</text><rect x="20" y="98" width="160" height="44" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="30" y="126" font-size="15" fill="#a9b7c6" text-anchor="start">Bia</text><text x="170" y="126" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">50</text><text x="100" y="172" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">total: 120</text><text x="300" y="30" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">novo</text><rect x="220" y="44" width="160" height="44" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="230" y="72" font-size="15" fill="#a9b7c6" text-anchor="start">Ana</text><text x="370" y="72" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">90</text><rect x="220" y="98" width="160" height="44" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="230" y="126" font-size="15" fill="#a9b7c6" text-anchor="start">Bia</text><text x="370" y="126" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">30</text><text x="300" y="172" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">total: 120</text><path d="M186 66H214" stroke="#fb8b8b" stroke-width="3"/><path d="M186 120H214" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="60" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">+20</text><text x="200" y="114" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">−20</text><text x="200" y="206" font-size="15" fill="#e6edf3" text-anchor="middle">Ana pagou 20 a Bia, e o novo perdeu</text><text x="200" y="228" font-size="15" fill="#fb8b8b" text-anchor="middle">o total não tem como saber</text></svg>
```

::: teorema O total não enxerga transferência interna
Se o novo difere do antigo só porque transferências entre contas do próprio sistema foram perdidas, repetidas ou aplicadas à conta errada, com o mesmo valor nas duas pontas, então os totais são iguais, qualquer que seja a quantidade delas.
:::

::: demonstracao
Uma transferência de valor $v$ muda duas contas, em $-v$ e $+v$. A soma das duas mudanças é zero. Perdê-la equivale a somar o contrário, que também soma zero. Repeti-la, idem. Aplicá-la à conta errada é perder uma transferência e criar outra, e cada passo soma zero. A diferença total é a soma de parcelas iguais a zero.
:::

Vire o resultado do avesso e ele fica útil: **se o total difere, o problema não é (só) transferência interna**. Procure o que entra ou sai do sistema: depósito, saque, pagamento, tarifa, carga inicial.

## "Trinta dias limpos; pode seguir"

Se uma falha aparece em um dia qualquer com probabilidade $q$, a chance de passar $m$ dias sem vê-la é $(1-q)^m$. Trinta dias limpos são compatíveis com um $q$ de até 9,5% por dia, no critério usual de 95% de confiança. Ou seja, uma falha que ocorra **a cada dez ou onze dias**, em média, ainda pode ter ficado escondida por sorte.

Há um engano pior do que o sorteio. Muitos defeitos têm data: virada de mês, ano bissexto, décimo terceiro, dia de pagamento de benefício. Trinta dias em junho não dizem nada sobre o fechamento do ano. Dias limpos contam o que foi exercitado, e a aula [aula:dualrun] tem o caso do erro que só aparece em janeiro.

## "É um centavo; está dentro da tolerância"

A terceira previsão confunde tamanho com importância. Um centavo em uma conta não faz falta a ninguém. Um centavo em metade das contas é uma regra de arredondamento diferente, e daqui a duas seções ele vira um número com nome. O tamanho de uma diferença diz quanto ela custa hoje. O **padrão** diz de onde ela vem.

## "Nossa ferramenta acharia"

A quarta é sobre pessoas. Em tarefas de busca visual, quando o alvo é raro, quem procura passa a deixá-lo passar com frequência perturbadora, segundo Wolfe, Horowitz e Kenner [@wolfe2005]. Lemos só o resumo, e o experimento é com imagens, não com relatórios. A transposição é desta aula: uma equipe que abre a mesma tela vazia há quatro meses olha cada vez menos para ela.

O remédio da primeira passada era apagar uma conta de propósito em ambiente de teste e ver se o relatório acusa. Vale fazer disso uma rotina, com a equipe avisada de que existe e sem saber o dia.

# rodar
## Quatro conferências diante do mesmo erro

O experimento planta um par de erros que se anulam, como uma transferência perdida, em uma base de 100 mil contas. Depois pergunta a quatro conferências se está tudo certo. A tabela mostra em quantas das 20 mil tentativas cada uma respondeu "sim", errando.

- **Total:** uma soma.
- **Grupos fixos:** 16 somas, com as contas em ordem de número, como agências ou faixas.
- **Grupos sorteados:** 16 somas, com cada conta em um grupo ao acaso.
- **Soma com pesos:** uma soma só, em que cada conta é multiplicada por um peso sorteado antes, e o resultado é guardado como o resto da divisão por 1009.

Na primeira coluna, as duas contas do par são quaisquer. Na segunda, são vizinhas de número.

```python rodar
import random


def escapa(diferenca, tipo, sorteio, grupos=16, primo=1009):
    if tipo == "total":
        return sum(diferenca.values()) == 0
    if tipo == "grupos fixos":
        somas = [0] * grupos
        for conta, d in diferenca.items():
            somas[conta * grupos // 100_000] += d
        return not any(somas)
    if tipo == "grupos sorteados":
        somas = [0] * grupos
        for d in diferenca.values():
            somas[sorteio.randrange(grupos)] += d
        return not any(somas)
    pesada = sum(sorteio.randrange(primo) * d for d in diferenca.values())
    return pesada % primo == 0


def taxa(tipo, vizinhas, tentativas=20_000):
    sorteio = random.Random(15)
    falhas = 0
    for _ in range(tentativas):
        a = sorteio.randrange(99_990)
        b = a + 1 if vizinhas else sorteio.randrange(99_990)
        v = sorteio.randint(1, 1000)
        falhas += a != b and escapa({a: v, b: -v}, tipo, sorteio)
    return falhas / tentativas


print(f"{'conferência':<18}{'contas ao acaso':>15}{'vizinhas':>12}")
for tipo in (
    "total",
    "grupos fixos",
    "grupos sorteados",
    "soma com pesos",
):
    acaso, vizinhas = taxa(tipo, False), taxa(tipo, True)
    print(f"{tipo:<18}{acaso:>15.1%}{vizinhas:>12.1%}")
```

O total falha sempre, como o teorema disse. Os grupos fixos parecem bons na primeira coluna e **falham sempre** na segunda. Isso importa porque dinheiro circula entre gente próxima: contas abertas no mesmo dia, na mesma agência, da mesma família, da mesma empresa. Somar por agência é o desenho mais comum, e o ponto cego dele fica exatamente sobre as transferências mais comuns.

Sortear o grupo conserta: a falha cai para cerca de 1 em 16, igual nas duas colunas. E a soma com pesos, que guarda **um número só**, falha em 1 de cada mil. A próxima parte prova esses três comportamentos.

::: limite O que o experimento não mostra
Um par de erros por tentativa é o caso mais difícil para o total e o mais simples de contar. Com muitos erros ao mesmo tempo, qualquer conferência por grupos acusa mais. O experimento também supõe as duas bases paradas. Movimento é assunto da parte final desta seção.
:::

## Quanto conferir por amostra

A segunda pergunta é a que toda equipe faz quando a comparação completa não cabe na madrugada: *quantas contas eu preciso conferir?* Há uma resposta exata, e ela depende de quantas estão erradas. O programa calcula, para 1 milhão de contas, o menor sorteio que tem 95% de chance de conter **pelo menos uma** das erradas.

```python rodar
from math import exp, lgamma


def log_escolhas(n, k):
    return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)


def chance_de_nao_ver(contas, erradas, amostra):
    if amostra > contas - erradas:
        return 0.0
    return exp(log_escolhas(contas - erradas, amostra) - log_escolhas(contas, amostra))


def amostra_para(contas, erradas, risco=0.05):
    baixo, alto = 0, contas
    while baixo < alto:
        meio = (baixo + alto) // 2
        if chance_de_nao_ver(contas, erradas, meio) <= risco:
            alto = meio
        else:
            baixo = meio + 1
    return baixo


contas = 1_000_000
print("contas erradas | conferir para achar uma, com 95%")
for erradas in (10_000, 1_000, 100, 10, 1):
    n = amostra_para(contas, erradas)
    print(f"{erradas:>14,} | {round(n, -2):>9,} ({n / contas:.2%})")
```

Os valores estão arredondados para centenas. Leia de cima para baixo. Se 1% das contas está errado, 300 bastam para ver o defeito. É barato, e serve para achar o arredondamento diferente ou o campo trocado, que atingem muita gente. Um manual de supervisão bancária dos Estados Unidos chega ao mesmo lugar: 299 itens, para tolerância de 1% e confiança de 95% [@occ2020, p. 14].

A última linha encerra a discussão sobre a conta de uma só pessoa. Para ter 95% de chance de achar **a** conta errada, é preciso conferir 95% das contas. Não existe atalho por sorteio. O mesmo manual diz isso em uma nota de rodapé que deveria estar na parede: quando a tolerância é zero, não se pode descartar que haja exceções sem testar a população inteira [@occ2020, p. 11].

A aula [aula:duplaescrita] faz a conta vizinha: o que uma amostra limpa ainda permite supor. Aqui a pergunta é a inversa, e a resposta é a mesma: **amostra encontra defeito de regra; não garante o saldo de ninguém**.

## Rodízio vence sorteio

Se só cabe ler uma parte da base por noite, há dois jeitos de escolher: sortear 1/14 das contas a cada noite, ou dividir a base em 14 partes e ler uma por vez. Os dois leem a mesma quantidade.

Depois de 14 noites, o rodízio leu tudo. O sorteio, não: uma conta escapa de cada noite com chance $13/14$, e de todas as 14 com chance $(13/14)^{14} \approx 35\%$. **Mais de um terço da base continuaria sem ser lido**, depois do mesmo esforço. O rodízio dá um prazo máximo, 14 noites, e o sorteio não dá nenhum.

O sorteio ainda ganha em um ponto: ninguém prevê o que será conferido. Isso importa em auditoria, quando alguém poderia arrumar a parte da vez. Em defeito de programa, prefira o prazo. E sorteie a ordem do rodízio uma vez, para que um defeito concentrado em contas novas não espere pela última noite.

## De quanto em quanto tempo conferir

"Todo dia" é um costume bom, e dá para saber quando ele é pouco ou demais. Chame de $c$ o custo de rodar e tratar uma conferência completa. Erros novos aparecem em média $\lambda$ vezes por dia. Cada erro não visto custa $L$ por dia. Se a conferência roda a cada $T$ dias, um erro espera em média $T/2$. O custo médio por dia é

$$ \frac{c}{T} + \lambda L \frac{T}{2} $$

A primeira parcela cai com $T$ e a segunda sobe. O ponto mais baixo é onde as duas se igualam, em $T^* = \sqrt{2c/(\lambda L)}$.

::: demonstracao
A derivada em $T$ é $-c/T^2 + \lambda L/2$. Ela vale zero quando $T^2 = 2c/(\lambda L)$. Antes desse ponto é negativa e depois é positiva, porque $c/T^2$ diminui com $T$. Logo, é o mínimo.
:::

Com números inventados: rodar custa 600 reais, e um erro escondido custa 3 mil por dia. Em um sistema calmo, com um erro novo a cada 20 dias, o melhor intervalo é de 2,8 dias. No meio de uma migração, com dois erros novos por dia, é de 0,45 dia: uma vez por noite já é pouco, e vale uma rodada ao meio-dia nas contas mais movimentadas.

A fórmula tem raiz quadrada, e isso acalma a discussão: errar o custo por um fator de 4 muda o intervalo por um fator de 2. O que ela não aceita é $L$ desconhecido. Se ninguém sabe dizer quanto custa um dia de saldo errado, a conta a fazer é essa, antes da conferência.

## A carga inicial pede outra conferência

A primeira comparação de uma migração é diferente das seguintes. Na carga inicial, milhões de linhas passam de uma vez, por um programa que nunca mais vai rodar. Os erros típicos são de **massa**: uma partição esquecida, um tipo de conta fora do filtro, um campo deslocado. Amostra e somas por grupo os encontram depressa. No dia a dia, os erros são **avulsos**: uma mensagem perdida, uma ordem trocada, uma regra que só vale para poucos.

Por isso a ordem do trabalho muda. Na carga, comece pelas contagens por grupo e por uma amostra pequena lida por gente, com o contrato na mão, e só depois rode a comparação completa: não adianta produzir 4 milhões de diferenças com a mesma causa. Na rotina, comece pelas somas sorteadas, que não perdem o caso avulso.

E guarde a prova da carga. Se em três meses aparecer uma conta errada, a primeira pergunta será *"já estava errada no primeiro dia?"*. Sem o resultado guardado, com data, contagens e somas por grupo, a resposta custa uma semana.

## Quando os dois lados não param de se mexer

O antigo registra um Pix às 02:59:59. O novo o recebe às 03:00:02. A conferência lê os dois às 03:00:00. A diferença é verdadeira naquele instante e não é erro.

Há três saídas, da mais limpa à mais prática:

1. **Conferir no mesmo ponto da história.** Em vez de "agora", compare o saldo até o lançamento de número tal. Os dois lados calculam o saldo até ali, ainda que em horas diferentes. O programa `pt-table-checksum`, usado com MySQL, faz isso de um jeito engenhoso: a própria consulta de soma viaja pela replicação e é executada em cada cópia, que chega a ela depois das mesmas mudanças [@percona2026].
2. **Fechar um dia.** O corte é um horário e uma regra: o que tem data contábil de hoje entra; o resto fica para amanhã. A regra precisa ser idêntica nos dois lados. A conta 2 da primeira passada mostrou o que acontece quando não é.
3. **Olhar duas vezes.** Rode, espere mais do que o maior atraso conhecido e rode de novo só para as contas que diferiram.

A terceira é a que cabe em qualquer sistema. A consulta abaixo junta duas rodadas e decide o destino de cada diferença. Os dados são inventados.

```sql rodar
create table rodada (hora integer, conta integer, diferenca integer);
insert into rodada values
  (1, 10, 500), (1, 11, -300), (1, 12, 40), (1, 13, 900),
  (2, 11, -300), (2, 12, 75), (2, 14, 60);
select coalesce(a.conta, b.conta) as conta,
       a.diferenca as antes, b.diferenca as depois,
       case when b.conta is null then 'estava em viagem'
            when a.conta is null then 'nova: esperar a próxima'
            when a.diferenca = b.diferenca then 'fila: valor parado'
            else 'fila: valor mudou' end as destino
from (from rodada where hora = 1) a
full join (from rodada where hora = 2) b on a.conta = b.conta
order by conta;
```

As contas 10 e 13 sumiram da lista: o lançamento estava em viagem. A conta 11 tem o mesmo valor nas duas rodadas, e vai para a fila. A conta 12 continua diferente com outro valor, e também vai: movimento sobre erro continua sendo erro. A 14 apareceu agora e ganha o benefício da dúvida até a próxima rodada.

Cuidado com a pressa de arquivar o que sumiu. **Conte também os que estavam em viagem.** Se ontem eram 200 e hoje são 9 mil, nenhum virou erro ainda, e a cópia está ficando para trás.

## Leia na ordem em que o dado anda, e ninguém some no caminho

No Banco Alameda, o lançamento recente mora na base `corrente` e o antigo, na base `histórico`. Toda madrugada, uma rotina **copia** cada lançamento vencido para o histórico e **depois o apaga** da corrente. A conferência precisa ler as duas bases e ver cada lançamento.

Numa terça-feira, faltaram 14. Bento, o gerente, abriu a reunião com uma frase: "A rotina do Tomé apagou sem copiar". Tomé cuida do arquivamento há seis anos e ouviu aquilo pela terceira vez no semestre. Ilana, que desenhou a conferência, pediu um dia. Os 14 estavam no histórico, inteiros. O defeito era dela: a conferência lia o histórico à 1h e a corrente às 3h, e a rotina passava no meio.

::: teorema A leitura que segue o dado não perde ninguém
Um registro começa na corrente. A rotina confirma a cópia no histórico no instante $c$ e o apaga da corrente no instante $d$, com $c < d$. Nada é apagado do histórico. Se a conferência lê a corrente em $t_1$ e o histórico em $t_2$, com $t_1 < t_2$, ela encontra o registro ao menos uma vez.
:::

::: demonstracao
Há dois casos. Se em $t_1$ o registro ainda está na corrente, a primeira leitura o encontra. Se já não está, então $d \le t_1$. Como $c < d$ e $t_1 < t_2$, vale $c < t_2$: a cópia existe quando o histórico é lido, e a segunda leitura o encontra.

Na ordem contrária, com o histórico em $t_1$ e a corrente em $t_2$, o registro some das duas leituras quando $t_1 < c$ e $d \le t_2$: copiado depois da primeira e apagado antes da segunda.
:::

A consulta mostra as duas ordens. Os tempos são minutos depois da meia-noite, e as leituras acontecem nos minutos 60 e 180. Os dados são inventados.

```sql rodar
create table passagem (lanc integer, copiado integer, apagado integer);
insert into passagem values (101, 30, 40), (102, 90, 100),
  (103, 170, 190), (104, 200, 210), (105, null, null);
select lanc,
  (coalesce(copiado, 999) <= 60)::int
    + (coalesce(apagado, 999) > 180)::int as historico_antes,
  (coalesce(apagado, 999) > 60)::int
    + (coalesce(copiado, 999) <= 180)::int as corrente_antes
from passagem order by lanc;
```

O lançamento 102 vale 0 na primeira coluna: ninguém o viu. Na segunda coluna não há zero. Há dois registros vistos duas vezes, e esse é o preço da ordem certa: a união precisa tirar a repetição pelo número original do lançamento, ou a soma sai maior. **Entre ver duas vezes e não ver, escolha ver duas vezes.** A repetição deixa uma pista. A falta, não.

A ideia tem parente ilustre. Em 1977, Leslie Lamport estudou um processo que lê um número enquanto outro o escreve, sem trava. Ele provou que ler os dígitos no sentido contrário ao da escrita limita a mistura de versões que se pode obter [@lamport1977, p. 807]. Aqui também: a rotina escreve primeiro no histórico, e por isso a conferência o lê por último. O teorema dele é sobre versões; o desta aula é outro, e a semelhança é nossa.

::: limite O que derruba a garantia
Uma réplica atrasada do histórico: a cópia foi confirmada no principal e ainda não chegou à que você lê. Uma limpeza que apaga do histórico. Uma rotina que apaga antes de confirmar a cópia. E a folga entre as leituras não é parte da prova; ela só protege contra o dia em que a primeira atrasa e passa da segunda.
:::

Falta a parte que o teorema não resolve. Ilana tinha duas saídas razoáveis. Podia trocar a ordem em silêncio e ver a diferença zerar. Ninguém perguntaria, e Tomé continuaria sendo "a rotina que apaga". Ou podia dizer, **na mesma reunião em que a acusação foi feita**, que o erro era da conferência. Ela escolheu a segunda e pagou por isso: durante semanas, a cada diferença verdadeira, alguém perguntou se não era o relatório de novo.

Cada um tinha um motivo. Bento responde pelo prazo da próxima onda e precisava de uma causa. Tomé defendia o nome da rotina, e a irritação dele trazia uma informação que ninguém pediu: o horário em que ela passa. Nelson Repenning e John Sterman descrevem, a partir de estudos em empresas, a tendência de culpar as pessoas, e não o sistema em que elas trabalham. Quando a chefia age com base nessa ideia, o resultado parece confirmar que ela tinha razão [@repenning2001, p. 77-78]. O trabalho trata de produtividade em fábricas e projetos. A ponte para uma lista de diferenças é da aula.

Na prática da autora, que é experiência e não pesquisa, uma regra evita metade dessas cenas: o relatório nomeia **o passo**, e não a pessoa, até a causa ser provada. "Catorze lançamentos não vistos entre 1h e 3h" convida Tomé a ajudar. "A rotina do Tomé falhou" o convida a se defender.

::: exercicio A mensagem de Ilana
Escreva, em até cinco linhas, a mensagem que Ilana manda a quem estava na reunião.
:::

::: solucao
"Os 14 lançamentos de terça estão no histórico, completos. A falha foi na conferência, que eu desenhei: ela lia as bases na ordem errada. A rotina de arquivamento funcionou como devia, e foi o Tomé quem me deu o horário que explicou o caso. Desde ontem lemos a corrente primeiro. Se o número voltar a aparecer, me chamem antes de procurar a rotina."

**Critérios.** Diz o que aconteceu com os lançamentos antes de falar de culpa? Assume o erro sem se castigar? Desfaz a acusação diante das mesmas pessoas que a ouviram? Dá crédito com um fato? Diz o que mudou? Uma mensagem que fala em "ajuste técnico" e não cita a rotina deixa Tomé onde estava.
:::

Quem é principal lê a mesma cena um degrau acima e pergunta por que duas equipes dependiam de uma ordem que ninguém tinha escrito. Quem dirige a área olha a reunião: se a primeira frase sempre tem um nome próprio, as pessoas vão aprender a esconder diferenças.

# linhas
## Quando o total difere, ele diz por qual porta o erro entrou

O teorema da transferência interna tem um uso que quase ninguém aproveita. Todo movimento de um banco é de um de dois tipos: interno, que tira de uma conta e põe em outra, ou de fronteira, que põe ou tira dinheiro do conjunto. Depósito, saque, pagamento a outro banco, tarifa e juros são de fronteira.

Some, em cada sistema, os movimentos de fronteira do dia, separados por tipo. Se os dois partiram do mesmo total, vale a igualdade

$$ T_{\text{novo}} - T_{\text{antigo}} = \sum_{\text{tipo}} \left( F_{\text{novo}} - F_{\text{antigo}} \right) + E $$

em que $T$ é o total do fim do dia, $F$ é a soma de cada tipo de movimento de fronteira e $E$ é o que mudou sem lançamento nenhum. Os internos não aparecem, porque somam zero.

Com isso, um total diferente deixa de ser um alarme mudo. Uma diferença de 48.200 que coincide com a diferença de tarifas aponta a tarifa. Se todos os tipos batem e o total não, sobra $E$: alguém mexeu em saldo sem lançar, e a conferência por dentro é a próxima parada. E, se tudo bate, volte ao começo desta aula: ainda faltam os internos.

## Nenhuma quantidade de somas fixas fecha o ponto cego

A consulta da primeira passada compara conta por conta. É natural querer algo mais barato: em vez de uma soma, cem somas. Por agência, por produto, por faixa de saldo, por estado. Será que, somando de jeitos suficientes, o ponto cego desaparece?

::: teorema Menos somas do que contas sempre deixam uma saída
Seja uma conferência que compara $m$ somas, cada uma com pesos inteiros fixos sobre $n$ contas, com $m < n$. Então existe uma lista de diferenças inteiras, não toda zero, que passa em todas as $m$ somas.
:::

::: demonstracao
Escreva as $m$ exigências "a soma das diferenças com estes pesos é zero". É um sistema de $m$ equações lineares homogêneas com $n$ incógnitas $d_1, \dots, d_n$. Como há mais incógnitas do que equações, a eliminação deixa pelo menos uma incógnita livre, e o sistema tem uma solução diferente de zero. Os coeficientes são inteiros, e a eliminação só usa as quatro operações; logo, dando à incógnita livre um valor racional, a solução é racional. Multiplique todos os valores pelo produto dos denominadores. A nova lista é inteira, não é toda zero e continua satisfazendo cada equação, porque multiplicar uma soma igual a zero dá zero.
:::

O teorema não diz que esse erro vai acontecer. Diz que ele existe para qualquer conjunto de relatórios que alguém monte, e que comprar mais relatórios só o muda de lugar. A pergunta prática volta a ser a da definição: *onde ficou o ponto cego, e que erros moram lá?*

## Um peso sorteado compra o que cem relatórios não compram

A saída é deixar o acaso trabalhar a favor. O ponto cego continua existindo, só que ninguém sabe de antemão onde ele está, e nenhum defeito do programa consegue cair nele de propósito.

::: teorema Uma soma com pesos sorteados quase nunca erra
Seja $p$ um número primo maior que o módulo de qualquer diferença. Sorteie um peso $r_i$ para cada conta, uniforme entre $0$ e $p-1$, sem olhar os saldos. Compare os restos de $\sum r_i s_i$ na divisão por $p$, calculados em cada sistema. Se existe alguma diferença, a chance de os dois restos serem iguais é exatamente $1/p$.
:::

::: demonstracao
Os restos são iguais quando $\sum r_i d_i$ é múltiplo de $p$. Escolha uma conta $k$ com $d_k \ne 0$ e fixe os pesos de todas as outras. Falta sortear $r_k$. A condição vira: $r_k d_k$ deixa o mesmo resto que um certo número $c$, já determinado. Como $d_k$ não é zero e é menor que $p$ em módulo, não é múltiplo de $p$. Por ser $p$ primo, os produtos $0 \cdot d_k, 1 \cdot d_k, \dots, (p-1) \cdot d_k$ deixam $p$ restos todos diferentes: se dois fossem iguais, $p$ dividiria $(r - r')d_k$ com $0 < \lvert r - r' \rvert < p$, o que é impossível. Então existe exatamente um valor de $r_k$, entre $p$, que faz os restos coincidirem. A chance é $1/p$, sejam quais forem os outros pesos.
:::

No experimento, $p$ era 1009, e a falha ficou em 0,1%. Com um primo perto de $2^{61}$, a chance é menor do que uma em dois quintilhões. O custo é ler cada linha uma vez, multiplicar e somar.

Repare nas duas condições, porque é nelas que as implementações falham. Os pesos precisam ser sorteados **sem olhar os saldos**. E precisam ser **os mesmos** nos dois lados para a mesma conta. O jeito usual de cumprir as duas é calcular o peso a partir do número da conta com uma função de embaralhar e uma semente do dia, igual nos dois sistemas. Com isso, a prova passa a depender da qualidade da função, e deixa de ser exata.

## Por que sortear o grupo é melhor do que usar a agência

::: teorema Grupos sorteados deixam passar no máximo um em G
Cada conta vai para um de $G$ grupos, por sorteio uniforme e independente. Se existe alguma diferença, a chance de todas as somas de grupo baterem é de no máximo $1/G$.
:::

::: demonstracao
Escolha uma conta $k$ com $d_k \ne 0$ e fixe os grupos de todas as outras. Elas já produzem uma soma de diferenças $S_g$ em cada grupo $g$. Ao colocar $k$ no grupo $g$, tudo bate somente se $S_g + d_k = 0$ e se $S_h = 0$ em todos os outros grupos $h$. Suponha que isso valha para dois grupos diferentes, $g$ e $g'$. Do segundo caso, $S_g = 0$; do primeiro, $S_g = -d_k \ne 0$. É uma contradição. Então no máximo um dos $G$ grupos serve, e a chance de $k$ cair nele é de no máximo $1/G$.
:::

A prova não usa quantas diferenças há nem seus valores. Vale para uma transferência perdida e para mil. Com 1.024 grupos, passa no máximo uma em mil. E repetir com outra semente no dia seguinte multiplica as chances: duas noites seguidas de engano, uma em um milhão, se o erro continuar lá.

Somar por agência tem outra utilidade, que o sorteio não tem: a diferença aparece com um endereço que alguém reconhece. **Use as duas.** A soma por agência é para pessoas; a sorteada é para a garantia.

## O número da diferença já é uma pista

Antes de abrir qualquer sistema, olhe o valor. Quem fecha caixa há muitos anos faz isso de cabeça, e há matemática por trás do costume.

::: teorema Dígitos fora de ordem deixam um múltiplo de nove
Se um número foi copiado com os mesmos algarismos em outra ordem, a diferença entre o original e a cópia é múltipla de 9.
:::

::: demonstracao
Cada potência de dez deixa resto 1 na divisão por 9, porque $10^k - 1$ é formado só por noves. Então um número deixa o mesmo resto que a soma dos seus algarismos. Trocar a ordem não muda a soma. Original e cópia deixam o mesmo resto, e a diferença deixa resto zero.
:::

A volta não vale: uma diferença de 900 pode ser só um lançamento de 900. A pista sugere onde olhar primeiro. O programa junta essa com outras quatro. A lista de lançamentos do dia é o terceiro dado de cada caso.

```python rodar
def pista(antigo, novo, lancamentos):
    d = novo - antigo
    if antigo and novo == 100 * antigo:
        return "casa decimal: cem vezes maior"
    if d in lancamentos:
        return "lançamento repetido"
    if -d in lancamentos:
        return "lançamento perdido"
    if abs(d) % 2 == 0 and abs(d) // 2 in lancamentos:
        return "lançamento com sinal trocado"
    if d % 9 == 0 and sorted(str(antigo)) == sorted(str(novo)):
        return "dígitos trocados de lugar"
    return "sem pista: investigar"


casos = [
    (10_000, 12_500, {2_500, 700}),
    (10_000, 7_500, {2_500, 700}),
    (10_000, 8_600, {2_500, 700}),
    (48_310, 43_810, {900}),
    (1_250, 125_000, {300}),
    (10_000, 10_037, {300}),
]
for antigo, novo, lancamentos in casos:
    d = novo - antigo
    texto = pista(antigo, novo, lancamentos)
    print(f"{antigo:>7} -> {novo:>7}  diferença {d:>7}: {texto}")
```

A ordem das perguntas faz parte do projeto. Uma diferença igual a um lançamento é explicação melhor do que um múltiplo de nove. E uma diferença igual ao **dobro** de um lançamento aponta sinal trocado: tirou onde devia pôr.

Essas pistas valem mais no conjunto do que em um caso. Se 80% das diferenças da noite são "lançamento perdido" e todas do mesmo canal entre 02:00 e 02:15, a causa está quase escrita. **Guarde a pista em um campo do caso, e agrupe por ela antes de abrir o primeiro.** A pista não encerra nada: ela diz qual hipótese testar, e quem fecha o caso precisa apontar o lançamento.

## Descer só onde dói

Quando um grupo difere, falta achar a conta. O método é dividir o grupo em dois, somar cada metade e continuar pela que difere. O programa monta essa árvore de somas com pesos e conta quantas comparações faz.

```python rodar
import random


def montar(folhas):
    niveis = [folhas]
    while len(niveis[-1]) > 1:
        n = niveis[-1]
        niveis.append([n[i] + n[i + 1] for i in range(0, len(n), 2)])
    return niveis[::-1]


def descer(a, b):
    olhar, comparadas = [0], 0
    for nivel in range(len(a)):
        comparadas += len(olhar)
        ruins = [i for i in olhar if a[nivel][i] != b[nivel][i]]
        if nivel == len(a) - 1:
            return ruins, comparadas
        olhar = [f for i in ruins for f in (2 * i, 2 * i + 1)]


def testar(contas, erradas, semente=7):
    sorteio = random.Random(semente)
    pesos = [sorteio.randrange(1, 2**31) for _ in range(contas)]
    saldos = [sorteio.randrange(10**6) for _ in range(contas)]
    outro = saldos[:]
    alvo = sorted(sorteio.sample(range(contas), erradas))
    for i, conta in enumerate(alvo):
        outro[conta] += 500 if i % 2 else -500
    a = montar([p * s for p, s in zip(pesos, saldos)])
    b = montar([p * s for p, s in zip(pesos, outro)])
    achadas, comparadas = descer(a, b)
    return achadas == alvo, comparadas


contas = 2**15
for erradas in (0, 1, 2, 10, 100, 1000):
    certo, comparadas = testar(contas, erradas)
    teto = min(1 + 2 * erradas * 15, 2 * contas - 1)
    print(f"{erradas:>5} erradas: todas? {certo}", end=" | ")
    print(f"{comparadas:>6} comparações, teto {teto}")
```

```svg alt="Árvore de somas: a raiz difere, o ramo da esquerda difere, e a descida chega a uma conta; os ramos que batem não são abertos" legenda="Leia de cima para baixo. O sinal de diferente manda descer; o de igual manda parar. As caixas cinzas nunca são comparadas."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M200 52L108 86" stroke="#64748b" stroke-width="2"/><path d="M200 52L292 86" stroke="#64748b" stroke-width="2"/><path d="M108 120L62 154" stroke="#64748b" stroke-width="2"/><path d="M108 120L154 154" stroke="#64748b" stroke-width="2"/><path d="M292 120L246 154" stroke="#64748b" stroke-width="2"/><path d="M292 120L338 154" stroke="#64748b" stroke-width="2"/><path d="M154 188L131 222" stroke="#64748b" stroke-width="2"/><path d="M154 188L177 222" stroke="#64748b" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M200 52L108 86V120L154 154V188L177 222"/></circle><rect x="168.0" y="18" width="64" height="34" rx="7" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="42" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">≠</text><rect x="76.0" y="86" width="64" height="34" rx="7" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="108" y="110" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">≠</text><rect x="260.0" y="86" width="64" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="292" y="110" font-size="20" fill="#34d399" text-anchor="middle" font-weight="700">=</text><rect x="34.0" y="154" width="56" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="62" y="178" font-size="20" fill="#34d399" text-anchor="middle" font-weight="700">=</text><rect x="126.0" y="154" width="56" height="34" rx="7" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="154" y="178" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">≠</text><rect x="218.0" y="154" width="56" height="34" rx="7" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="246" y="178" font-size="16" fill="#64748b" text-anchor="middle" font-weight="700">não lê</text><rect x="310.0" y="154" width="56" height="34" rx="7" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="338" y="178" font-size="16" fill="#64748b" text-anchor="middle" font-weight="700">não lê</text><rect x="111.0" y="222" width="40" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="131" y="246" font-size="20" fill="#34d399" text-anchor="middle" font-weight="700">=</text><rect x="157.0" y="222" width="40" height="34" rx="7" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="177" y="246" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">≠</text><text x="252" y="40" font-size="15" fill="#e6edf3" text-anchor="start">soma de tudo</text><text x="206" y="244" font-size="15" fill="#fb8b8b" text-anchor="start">a conta errada</text><text x="200" y="286" font-size="15" fill="#a9b7c6" text-anchor="middle">só o caminho vermelho é seguido</text></svg>
```

::: teorema O custo da descida acompanha os erros, e não a base
Em uma árvore binária com $n = 2^h$ contas e $k$ contas erradas, se nenhuma soma se cancelar por acaso, a descida compara no máximo $1 + 2kh$ somas.
:::

::: demonstracao
A raiz custa uma comparação. Em cada um dos $h$ níveis abaixo dela, só são olhados os filhos de nós que diferiram no nível de cima. Um nó difere somente se contém pelo menos uma conta errada, e cada conta errada está em exatamente um nó por nível. Então no máximo $k$ nós diferem por nível, e são olhados no máximo $2k$ filhos. Em $h$ níveis, $2kh$.
:::

Com 32.768 contas e uma errada, são 31 comparações. Com mil erradas, o ganho encolhe, e a partir de certo ponto é melhor ler tudo. A descida serve para um sistema **quase** certo, que é o caso de uma migração que já passou da fase inicial.

O que a árvore economiza é **comparação e tráfego**. Ela não economiza leitura: alguém leu cada linha para fazer as somas. Para economizar leitura, as somas precisam ser mantidas a cada gravação, e isso as põe no caminho da transação. O Cassandra, por exemplo, compara cópias com árvores de resumos, chamadas árvores de Merkle; a documentação avisa que o reparo consome disco e rede e recomenda uma versão incremental frequente e uma completa de tempos em tempos, porque a incremental não protege contra dado estragado depois de marcado como bom [@cassandra2026].

::: exemplo Divida pela chave, e não pela posição
Uma equipe divide as tabelas em blocos de mil linhas, na ordem. Falta uma linha no começo de um dos lados. Todos os blocos seguintes ficam deslocados em um, e todos diferem. Andrew Tridgell descreve esse defeito na tese que apresentou o rsync, como a primeira tentativa que quase todo mundo sugere [@tridgell1999, p. 51]. Em tabelas, o conserto é direto: o bloco é uma **faixa de números de conta**, e não uma contagem de linhas. Faltou uma conta, difere um bloco.
:::

## Dá para descobrir quais diferem sem descer?

A descida conversa várias vezes: soma, espera, desce. Entre dois centros de dados, cada ida e volta custa. A pesquisa sobre **reconciliação de conjuntos** pergunta se um único resumo consegue revelar os itens diferentes.

Consegue. Yaron Minsky, Ari Trachtenberg e Richard Zippel codificam cada conjunto como um polinômio e chegam a uma comunicação quase ótima quando há poucas diferenças [@minsky2003]. David Eppstein e colegas usam uma tabela em que cada item cai em várias casas; subtraindo as tabelas dos dois lados, os itens comuns se cancelam e os diferentes são retirados um a um. O tamanho acompanha o número de **diferenças**, e não o de itens [@eppstein2011, p. 1]. Em 2024, Lei Yang e colegas retiraram um incômodo que restava, o de precisar estimar antes quantas diferenças há: o resumo é enviado aos pedaços, até ser suficiente [@yang2024, p. 1].

Para uma conferência diária dentro da mesma empresa, a árvore costuma bastar, e é mais fácil de explicar em uma auditoria. Esses métodos passam a valer quando a rede é o gargalo ou quando os dois lados são organizações diferentes.

## O verificador de sincronismo do Pix, visto por dentro

O Brasil tem uma reconciliação de conjuntos funcionando em escala nacional. Cada instituição guarda uma cópia das chaves Pix de seus clientes, e o diretório central, o DICT, guarda a versão que vale. O manual do Banco Central descreve a conferência assim [@dict2026, p. 61 e 62]:

1. De cada chave, com todos os dados ligados a ela, calcula-se um número de 256 bits, o **CID**. Os dois lados calculam por conta própria.
2. Os CIDs de um tipo de chave são combinados com a operação "ou exclusivo", e o resultado é o **VSync**. São cinco por participante: CPF, CNPJ, telefone, e-mail e chave aleatória.
3. O participante envia os cinco. O DICT responde se cada um confere ou não.
4. Se não confere, há duas saídas: acompanhar o registro de alterações ou pedir a lista de todos os CIDs e comparar um a um.
5. Corrige-se a base do participante e recomeça-se.

É a escada desta aula: um resumo, um grupo por tipo, a lista completa. O número compacto permite conferir milhões de chaves com cinco mensagens curtas. E a lista não leva dado pessoal nenhum, só os resumos.

O "ou exclusivo" merece um olhar de perto. Ele soma sem "vai um": dois valores iguais se apagam. Por isso a ordem não importa, acrescentar ou retirar uma chave custa uma operação, e há um ponto cego próprio, que o programa abaixo exibe em miniatura.

```python rodar
from hashlib import sha256


def marca(linha):
    return int.from_bytes(sha256(repr(linha).encode()).digest()[:8])


def resumo(linhas):
    ou_exclusivo = soma = 0
    for linha in linhas:
        ou_exclusivo ^= marca(linha)
        soma = (soma + marca(linha)) % 2**64
    return len(linhas), ou_exclusivo, soma


certo = [("ana", 100), ("bia", 80), ("caio", 45)]
testes = {
    "outra ordem": certo[::-1],
    "valor trocado": [("ana", 100), ("bia", 81), ("caio", 45)],
    "linha a mais em dobro": certo + [("eva", 7), ("eva", 7)],
}
base = resumo(certo)
for nome, linhas in testes.items():
    iguais = [x == y for x, y in zip(base, resumo(linhas))]
    print(f"{nome:<22} contagem {iguais[0]!s:<6}", end=" ")
    print(f"ou exclusivo {iguais[1]!s:<6} soma {iguais[2]}")
```

Uma linha a mais, repetida duas vezes, some do ou exclusivo. A contagem e a soma acusam. Dwaine Clarke e colegas estudaram esses resumos de coleções e dizem o mesmo em linguagem formal: a versão com ou exclusivo resiste a trocas entre **conjuntos**, sem repetição, e a versão com soma resiste também entre coleções com repetição. A deles ainda carrega a contagem de elementos e uma chave secreta [@clarke2003, p. 2 e 5].

No DICT, a chave Pix não se repete no diretório, e isso afasta o caso do lado central. Do lado do participante, a defesa é a restrição de unicidade na própria tabela. O manual afirma que VSyncs iguais permitem *garantir* que os conjuntos são os mesmos, apoiado no tamanho e na aleatoriedade dos CIDs [@dict2026, p. 61]. Para erros acidentais, com chaves sem repetição, a afirmação é boa: a chance de engano é desprezível. A leitura desta aula é que ela supõe os dois lados honestos, porque o resumo foi feito para achar defeito, e não fraude.

## Tolerância: o que cada centavo permitido esconde

::: teorema Tolerância por conta vira soma escondida
Se a conferência aceita até $\tau$ de diferença em cada uma de $n$ contas, ela pode responder "tudo certo" com até $n\tau$ de diferença no total. Se o total também tem tolerância $T$, o valor bruto escondido ainda pode chegar a $n\tau$, menos no máximo $\tau$ quando $n$ é ímpar e $T < \tau$.
:::

::: demonstracao
Ponha $+\tau$ em todas as contas: cada uma passa, e o total é $n\tau$. É o máximo, porque a soma de $n$ parcelas de até $\tau$ não passa de $n\tau$. Com limite no total, alterne $+\tau$ e $-\tau$. Se $n$ é par, a soma é zero e o bruto é $n\tau$. Se $n$ é ímpar, deixe uma conta com zero: a soma continua zero, e o bruto é $(n-1)\tau$.
:::

Agora um caso realista. O antigo calcula juros arredondando para o centavo mais próximo. O novo corta as casas que sobram. São 50 mil contas inventadas.

```python rodar
def juros(saldo, taxa_por_milhao):
    return saldo * taxa_por_milhao, 1_000_000


def corta(n, d):
    return n // d


def arredonda(n, d):
    q, r = divmod(n, d)
    return q + (2 * r > d or (2 * r == d and q % 2))


def comparar(novo_calcula, contas=50_000):
    diferentes = maior = soma = 0
    for i in range(contas):
        saldo = 10_000 + (i * 7_919) % 990_000
        n, d = juros(saldo, 5_137)
        dif = novo_calcula(n, d) - arredonda(n, d)
        diferentes += dif != 0
        maior = max(maior, abs(dif))
        soma += dif
    return diferentes, maior, soma


for nome, regra in (
    ("arredonda igual", arredonda),
    ("corta", corta),
):
    diferentes, maior, soma = comparar(regra)
    print(f"novo {nome}: {diferentes} contas diferentes,", end=" ")
    print(f"maior diferença {maior} centavo, soma {soma}")
```

Nenhuma conta difere em mais de 1 centavo. Com tolerância de 1 centavo, a conferência fica verde. Mesmo assim, metade das contas difere, sempre para o mesmo lado, e em um dia o banco deixou de pagar R\$ 249,99. O prejuízo por pessoa é invisível, e a cobrança por ele, quando vier, não será.

Duas perguntas pegam esse defeito, e nenhuma olha o tamanho:

- **Quantas contas diferem?** Uma regra igual não produz 25 mil centavos.
- **Para que lado?** Se as diferenças fossem acaso, metade seria para mais e metade para menos. Com 24.999 para menos e nenhuma para mais, não há sorteio que explique.

Fica um critério curto. **A tolerância pertence a uma causa, e não a um campo.** "Até 1 centavo por conta, porque o antigo arredonda por parcela e o novo no total, aprovado por Lia, até 30 de junho, com no máximo 200 contas por dia" é uma tolerância. "Ignorar diferenças até 1 centavo" é um ponto cego com nome bonito.

# quebre
## 126 milhões de libras por conferir o grupo, e não cada empresa

Duas empresas do grupo BNY Mellon, em Londres, guardavam títulos de 6.089 clientes no Reino Unido. Chegaram a ter cerca de 1,3 trilhão e 236 bilhões de libras sob custódia. Em abril de 2015, o regulador britânico aplicou às duas uma multa de 126 milhões de libras [@fcabny2015, p. 2 e 6].

O sistema de custódia era global e **não registrava com qual empresa do grupo cada cliente tinha contrato**. As conferências com os depositários de fora existiam, e eram feitas para o grupo inteiro. As regras pediam registros e conferências por empresa [@fcabny2015, p. 2 e 4].

É o ponto cego desta aula em escala mundial. A soma do grupo podia bater com o depositário enquanto uma empresa tinha títulos a mais e a outra, a menos. Ninguém conseguia afirmar que havia diferença, nem que não havia. O documento é cuidadoso: **não houve perda real de títulos**, e não se concluiu que as empresas agiram de propósito [@fcabny2015, p. 7]. A gravidade estava no dia que não chegou. Se uma das duas quebrasse, quem fosse devolver os títulos precisaria saber o que era de cada uma, e o registro não dizia.

Leve uma pergunta para a sua migração: *a unidade em que confiro é a unidade em que alguém vai cobrar?* Se o cliente é de uma cooperativa, de uma filial ou de um convênio, o total da base não responde por ninguém.

## Conferir todo dia não ajuda se ninguém confere a conferência

Duas empresas da Aviva terceirizaram a administração de dinheiro de clientes, conferências incluídas. Em outubro de 2016, o mesmo regulador as multou em 8,2 milhões de libras. O valor separado para proteger o dinheiro dos clientes ficou abaixo do devido em montantes que foram de 0,4 a 74,4 milhões, entre fevereiro de 2014 e fevereiro de 2015 [@fcaaviva2016, p. 1, 2 e 11].

Os detalhes são um catálogo do que faz uma rotina diária virar cenário:

- As planilhas das checagens diárias e semanais não traziam orientação nem parâmetro, e não havia registro de quem deveria fazer cada uma, nem de quem fez [@fcaaviva2016, p. 11].
- Em uma amostra de 60 conferências, 12 não tinham passado pela checagem semanal, que existia para garantir que as diárias tinham sido feitas [@fcaaviva2016, p. 12].
- Uma checagem mensal confirmou um erro de cálculo, e o resultado negativo não entrou no relatório da direção [@fcaaviva2016, p. 11].

Nenhum desses pontos é de tecnologia. A conferência existia, rodava e produzia arquivos. Faltavam dono, critério e um caminho para a má notícia subir. O último item merece ser relido: o defeito foi achado, e a informação parou em alguém.

## Duzentas poltronas e 79 milhões de reais

O terceiro caso é brasileiro e recente. Um relatório de auditoria interna da Advocacia-Geral da União, sobre o exercício de 2024, comparou o Siafi, onde fica a contabilidade, com o relatório de bens móveis que sai de outro sistema, o Siads. As pendências somavam mais de 100 milhões de reais [@agu2026, p. 31].

Quase quatro quintos vinham de uma linha. Ao cadastrar 200 poltronas, alguém digitou o valor **total** da nota, 395 mil reais, no campo de valor **unitário**. O sistema multiplicou: 79 milhões. A unidade percebeu, excluiu os bens e cadastrou de novo com o valor correto. O saldo errado ficou. Foi aberto um chamado para quem mantém o sistema [@agu2026, p. 30].

O caso ensina quatro coisas.

**A conferência funcionou.** Dois registros independentes discordaram, e isso trouxe o erro à luz.

**Corrigir a linha não corrigiu o total.** Se o saldo é guardado à parte, e não calculado das linhas, o conserto precisa alcançar os dois. A conferência *por dentro*, saldo contra lançamentos, é a que acha isso.

**O maior erro não era o mais antigo.** Em outra unidade, 11,6 milhões estavam pendentes desde janeiro de 2023, já tinham sido apontados na auditoria anterior e foram regularizados em 19 de dezembro de 2024 [@agu2026, p. 29]. Uma fila ordenada por valor teria mostrado um; uma ordenada por idade, o outro. É preciso olhar pelas duas.

**"Erro sistêmico" é uma gaveta.** O relatório usa a expressão para diferenças que dependem de quem mantém o sistema, e o critério era ter um chamado aberto [@agu2026, p. 53]. É um critério honesto para dizer *de quem é a próxima ação*. Ele não encerra a diferença. Uma causa atribuída a outro time continua precisando de prazo e de alguém que cobre.

## Quando nem o valor certo se consegue afirmar

Um relatório do Tribunal de Contas da União sobre as contas de 2022 trata da arrecadação federal. A rede de bancos recolhe os tributos, e a Receita usa controles automáticos que fazem conciliação **diária** entre o que entrou na conta única e os documentos. Os auditores encontraram divergências e escreveram algo raro e valioso: pela complexidade de apurar o valor correto, não era possível afirmar taxativamente a exatidão das divergências. Ainda assim, dava para concluir que havia imprecisão no processo e fragilidade de controle [@tcu2023, p. 20].

A frase separa duas conclusões que costumam vir coladas: *há diferença* e *sei quanto é*. A primeira pode ser firme sem a segunda. Em um relatório seu, escreva as duas em linhas separadas.

## Meses para saber de quem era o dinheiro

A proposta americana citada no começo nasceu de um caso. A Synapse era uma empresa de tecnologia que ligava aplicativos financeiros a vários bancos. Quando ela pediu falência, pessoas ficaram meses sem acesso ao próprio dinheiro. Segundo o texto do órgão que garante os depósitos, os bancos e a administradora judicial tiveram dificuldade significativa para obter, revisar e **reconciliar** os registros da Synapse com os dos bancos. Nenhum daqueles bancos tinha quebrado [@fdic2024, p. 1 e 5 do arquivo].

O dinheiro estava em contas coletivas. O banco sabia o total, e a lista de donos ficava com a intermediária. Enquanto a intermediária funcionou, ninguém precisou comparar as duas coisas linha a linha. No dia em que foi preciso, já não havia a quem perguntar.

Em uma migração, o papel da intermediária é do sistema antigo e das duas ou três pessoas que o entendem. **A conferência precisa ficar pronta enquanto o antigo ainda responde.** Depois do desligamento, uma diferença deixa de ter segundo lado, e a investigação vira arqueologia.

## O comparador que perdoa

Os quatro casos têm conferências que viram pouco. Há também as que foram ensinadas a não ver. Isso acontece aos poucos: um dia o relatório traz 3 mil diferenças de acento, alguém acrescenta uma limpeza, e a lista fica menor. A consulta abaixo junta cinco dessas limpezas. Há quatro contas, e todas têm problema.

```sql rodar
create table antigo (conta varchar, saldo double, nome varchar);
insert into antigo values ('007', 0, 'Ana'), ('8', 10.00, 'Bia '),
  ('9', 25.50, 'Caio'), ('10', 4.00, 'Duda');
create table novo (conta varchar, saldo double, nome varchar);
insert into novo values ('8', 10.004, 'BIA'), ('9', 25.50, 'Caio'),
  ('9', 25.50, 'Caio'), ('10', 4.00, null);
select count(*) as diferencas_que_perdoa
from antigo a left join (select distinct * from novo) n
  on trim(leading '0' from a.conta) = trim(leading '0' from n.conta)
where round(coalesce(a.saldo, 0), 2) <> round(coalesce(n.saldo, 0), 2)
   or upper(trim(a.nome)) <> upper(trim(n.nome));
select conta, a.saldo as no_antigo, n.saldo as no_novo, n.vezes,
       a.nome as nome_antigo, n.nome as nome_novo
from antigo a
full join (select conta, saldo, nome, count(*) as vezes
           from novo group by all) n using (conta)
where a.saldo is distinct from n.saldo
   or a.nome is distinct from n.nome or n.vezes > 1
order by conta;
```

A primeira consulta responde **zero**. A segunda mostra as quatro. Veja o que cada gentileza escondeu:

- O `LEFT JOIN` com `coalesce(..., 0)` transformou a conta 007, que não foi migrada, em uma conta com saldo zero, igual à original.
- O `distinct` apagou a conta 9, que está em dobro no novo.
- O `round` aceitou 10,004 no lugar de 10,00.
- O `upper` e o `trim` igualaram nomes que vão sair diferentes no cartão.
- O sinal `<>` com valor vazio não respondeu nem sim nem não, e a conta 10, que perdeu o nome, ficou de fora.

Limpar antes de comparar não é errado. Às vezes o novo **deve** guardar o nome sem o espaço no fim. O defeito é limpar em silêncio. Cada limpeza é uma decisão de que duas coisas diferentes são iguais, e merece nome, motivo e contagem: *"312 linhas iguais depois de tirar espaços"*. A contagem é o que avisa quando 312 vira 40 mil.

Um cuidado parecido vale para o tipo do número. Se um lado guarda dinheiro em ponto flutuante, somar em outra ordem pode mudar os últimos dígitos, e a comparação de totais acusa um erro que não existe. A tentação é criar uma tolerância. O conserto é guardar e somar dinheiro em centavos inteiros ou em decimal exato.

## Iguais, mas em idiomas diferentes

Raramente os dois lados guardam a mesma coisa. O antigo tem a situação da conta como `A`, `B` e `9`; o novo, como `ativa`, `bloqueada` e `encerrada`. O antigo guarda a data de abertura sem hora. O novo guarda com fuso.

Comparar exige traduzir, e há três lugares para traduzir. Levar o antigo ao formato do novo usa a mesma regra da carga e repete os defeitos dela. Levar o novo ao formato do antigo perde o que o antigo não sabe guardar. Levar os dois a um **terceiro formato**, definido para a conferência, custa mais e tem uma vantagem: a definição fica escrita em um lugar só, que pessoas do negócio conseguem ler e assinar.

O que o formato comum não consegue representar fica fora da conferência. Faça essa lista. Se o antigo tem o campo `motivo do bloqueio` e o novo não, nenhuma diferença será acusada, e o dado se perdeu. A aula [aula:bidirecional] mostra o teste de ida e volta, que acha essas perdas antes da carga.

## O comparador que concorda porque copiou

Se a mesma equipe, com a mesma leitura da regra, escreve a migração e a conferência, as duas erram juntas. Um programa que lê a tabela de destino para conferir e usa a **mesma função de conversão** que a carregou vai confirmar qualquer coisa que essa função faça.

Três separações ajudam, em ordem de custo: consultas escritas a partir da regra de negócio, e não do código da carga; uma pessoa que não fez a carga; e uma fonte que não passou por nenhum dos dois sistemas, como o extrato da câmara de compensação. O engenheiro que planeja a conferência deveria responder: *que erro meu este relatório não consegue mostrar?*

## Corrigir sozinho ou parar e perguntar?

::: debate A conferência deve consertar o que encontra?
**A favor.** O livro de confiabilidade do Google conta que a equipe do Drive ensinou os verificadores a corrigir sozinhos a falta de correspondência entre arquivos e listas de pastas. Em 2013, isso transformou uma possível emergência em um conserto tranquilo na segunda-feira [@google2016]. No Pix, a direção do conserto é fixa: vale o que está no DICT [@dict2026, p. 62].

**Contra.** Consertar apaga a pista. Se o verificador corrige 200 contas toda noite, a base fica bonita, e o defeito que estraga 200 contas por dia continua vivo. O próprio manual do Pix pede que o participante guarde todos os CIDs já gerados, para descobrir qual chave causou a divergência [@dict2026, p. 62].

**O que decide.** As duas experiências têm algo em comum: havia um dono claro do valor certo. Em uma migração, com fases em que o antigo manda e fases em que o novo manda ([aula:fonteverdade]), corrigir sozinho é seguro quando três condições valem: o dono do dado está definido para aquela conta naquele dia; o valor de antes fica guardado; e a **quantidade** de correções tem limite, acima do qual a rotina para. Dinheiro já mostrado a alguém fica fora da correção silenciosa.
:::

## Uma conferência rígida demais também morre

O mesmo capítulo do Google descreve o fim oposto. Quando a validação é estrita demais, mudanças normais a fazem falhar, e a equipe a abandona. A recomendação é validar o que causa desastre para quem usa e deixar o resto para uma frequência menor [@google2016].

Os autores contam que a maior parte dos verificadores do Gmail roda todo dia e acha problemas em até 24 horas. O maior deles foi dividido em 10 a 14 partes, uma por dia [@google2016]. Vale fazer a conta do que essa divisão compra. Com 14 partes, um erro que nasce em um dia qualquer espera de 1 a 14 dias para ser visto, 7,5 em média. É uma escolha aceitável para um metadado, e inaceitável para um saldo. A saída é combinar: somas por grupo em tudo, todo dia; linha a linha em um catorze avos, em rodízio.

## A lista de diferenças também é um risco

O arquivo de uma conferência completa tem número de conta, saldo e às vezes nome e CPF, dos dois lados, em um lugar que não foi pensado para guardar isso. Ele vai para uma pasta, depois para um e-mail, depois para uma planilha com quem investiga. Na prática, a conferência cria uma terceira cópia dos dados do banco, a menos protegida delas.

O arquivo de CIDs do DICT mostra outro caminho: leva só os resumos, sem nenhuma informação a mais, e o manual diz que é assim por segurança [@dict2026, p. 61 e 62]. Quem investiga busca o detalhe no sistema de origem, com a própria permissão e com registro de acesso. Para a sua rotina, três perguntas: o relatório precisa do nome? Quanto tempo o arquivo fica guardado? Quem abriu ontem?

Há ainda a pessoa do outro lado da linha. Ela pode ver um saldo errado por algumas horas e tomar uma decisão com ele: pagar, ou deixar de pagar. Quando a conferência acha uma conta assim, corrigir o número é metade do trabalho. A outra metade é avisar, desfazer a tarifa que o erro gerou e não pedir a ela que prove o que o banco já sabe.

# agora
## A noite de conferência, em uma página

Este é o roteiro do Banco Alameda, fictício. Copie a estrutura e troque os números.

| Hora | O que roda | Se falhar | Quem responde |
|---|---|---|---|
| 00:10 | Marca o ponto da história: último lançamento aceito em cada lado | Sem marca, não há conferência; avisar | Plantão de dados |
| 00:20 | Contagem e soma por agência e por produto | Anota e segue | Automático |
| 00:30 | Soma com pesos em 1.024 grupos sorteados | Desce nos grupos que diferem | Automático |
| 01:10 | Conta a conta nos grupos que diferiram, e em 1/14 da base | Cria os casos | Automático |
| 01:40 | Segunda rodada só dos casos novos | O que sumiu é contado como "em viagem" | Automático |
| 02:00 | Saldo de hoje = saldo de ontem + lançamentos, em cada lado | Cria casos | Automático |
| 07:30 | Uma pessoa lê o resumo e assina | Sem assinatura até 08:30, alerta à gerência | Lia, ou Rui na ausência |
| 08:30 | Abre ou não abre a próxima onda | Decisão registrada | Comitê da migração |

Três linhas merecem defesa. A das 00:10 existe porque comparar dois momentos diferentes fabrica erro. A das 02:00 acha o que as anteriores não acham. E a das 07:30 existe por causa da Aviva: a rotina que ninguém assina é a primeira a parar sem que alguém note.

O resumo que Lia assina tem uma linha a mais do que o costume: **o que a conferência desta noite não olhou**.

## Três cores, e nunca duas

O painel precisa separar três respostas: **conferiu e bate**, **conferiu e difere**, **não conferiu**. Parece detalhe. Um painel de duas cores precisa pôr a terceira resposta em algum lugar, e quase sempre ela cai no verde, porque "nenhuma diferença encontrada" também é o que diz uma consulta que não leu linha nenhuma.

```svg alt="Três faixas de um painel: conferiu e bate, conferiu e difere, não conferiu" legenda="Cada estado tem cor, símbolo e uma frase que diz o que foi lido ou o que fazer."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><rect x="16" y="18" width="368" height="54" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><path d="M34 46l9 9 16-20" stroke="#34d399" stroke-width="4" fill="none"/><text x="76" y="41" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Conferiu e bate</text><text x="76" y="62" font-size="15" fill="#e6edf3" text-anchor="start">40 milhões de linhas lidas</text><rect x="16" y="84" width="368" height="54" rx="7" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><path d="M36 102l20 20M56 102l-20 20" stroke="#fb8b8b" stroke-width="4"/><text x="76" y="107" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">Conferiu e difere</text><text x="76" y="128" font-size="15" fill="#e6edf3" text-anchor="start">9 casos, todos com dono</text><rect x="16" y="150" width="368" height="54" rx="7" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><circle cx="46" cy="177" r="11" fill="none" stroke="#a9b7c6" stroke-width="4"/><path d="M46 170v7h5" stroke="#a9b7c6" stroke-width="3" fill="none"/><text x="76" y="173" font-size="16" fill="#a9b7c6" text-anchor="start" font-weight="700">Não conferiu</text><text x="76" y="194" font-size="15" fill="#e6edf3" text-anchor="start">parou às 02:40: chamar alguém</text><text x="200" y="226" font-size="15" fill="#facc15" text-anchor="middle">a terceira nunca pode parecer a primeira</text></svg>
```

Quatro números, gravados em toda rodada, resolvem isso:

- quantas linhas foram lidas em cada lado;
- até que ponto da história cada lado foi lido;
- quantas ficaram fora, e por qual filtro;
- a que horas terminou.

Se as linhas lidas caem à metade de ontem, é vermelho, mesmo com zero diferenças. Se a rodada não terminou até as 03:00, é cinza, e cinza pede ação. O AWS DMS separa estados parecidos quando valida uma migração: há contagem de linhas validadas, de linhas que falharam, de linhas pendentes e de **suspensas**, que não puderam ser comparadas, por exemplo, por mudarem sem parar [@dmsvalida]. Procure o estado equivalente na sua ferramenta e pergunte quem olha para ele.

## Uma fila que anda

Cada diferença vira um caso com seis campos: conta, valor, idade, causa, dono, próxima ação com data. O relatório da fila não é a lista de casos. É esta consulta:

```sql rodar
create table fila (caso integer, aberto integer, valor integer,
                   causa varchar, dono varchar);
insert into fila values
  (1, 2, 790000, 'cadastro', 'Rui'), (2, 9, -120, null, null),
  (3, 26, 5000, 'corte do dia', 'Lia'), (4, 28, -5000, null, 'Lia'),
  (5, 29, 1, 'arredondamento', 'Rui'), (6, 30, -4999, null, null);
select case when 30 - aberto <= 1 then '1: até 1 dia'
            when 30 - aberto <= 5 then '2: de 2 a 5 dias'
            else '3: mais de 5 dias' end as idade,
       count(*) as casos, sum(valor) as saldo,
       sum(abs(valor)) as bruto,
       count(*) filter (where causa is null) as sem_causa,
       count(*) filter (where dono is null) as sem_dono
from fila group by all order by idade;
```

Leia a linha do meio. O saldo dos casos de 2 a 5 dias é **zero**, e o bruto é 10.000: dois casos que se cancelam, provavelmente uma transferência só. Quem recebe um relatório com o saldo da fila conclui que não há nada ali.

A última linha tem 790 mil de bruto, há 21 dias ou mais, e metade dela sem dono. Se você puder mudar uma coisa na sua reunião de amanhã, troque "quantos casos temos?" por "**qual é o mais antigo sem próxima ação?**".

A fila obedece à aritmética. Chegam 40 casos por dia. Cada um leva 25 minutos, e duas pessoas têm 6 horas úteis cada. Elas fecham 28. A fila cresce 12 por dia e chega a 360 em um mês. Contratar mais uma pessoa resolve por um tempo. Descobrir que 60% dos casos vêm de uma única causa e corrigi-la derruba a chegada para 16, e a fila some sem contratar ninguém. Por isso o campo *causa* vale mais do que o campo *valor*: **conserte causas, e os casos se fecham em lote**.

## Prazos que se podem defender

Prazo único para tudo vira prazo ignorado. Três perguntas separam os casos: alguém está sem dinheiro agora? O erro está crescendo? A causa é conhecida?

| Situação | Prazo para agir | Prazo para fechar |
|---|---|---|
| Uma pessoa com saldo menor do que o devido | No mesmo dia | No mesmo dia, com crédito provisório se preciso |
| Causa desconhecida, em mais de 10 contas | No mesmo dia | Próxima onda parada até a causa aparecer |
| Causa conhecida, correção marcada | Até a data marcada | Conferir na noite seguinte à correção |
| Diferença de horário de corte | Próxima rodada | Se repetir 3 noites, vira causa desconhecida |

São valores da aula, para adaptar. Regras de proteção ao consumidor, contratos e normas do regulador podem exigir menos tempo: confirme com quem responde por elas na sua instituição.

## Exercícios, do reconhecimento à qualificação

::: exercicio 1. Em que ponto cego?
Diga qual conferência encontra cada erro: total, soma por agência, conta a conta ou saldo contra lançamentos. (a) Transferência perdida entre contas de agências diferentes. (b) Transferência perdida dentro da mesma agência. (c) Tarifa calculada errada nos dois sistemas. (d) Conta com saldo zero não migrada.
:::

::: solucao
(a) Soma por agência e conta a conta. O total, não. (b) Só conta a conta. (c) Nenhuma das quatro: os lados concordam, e o saldo é coerente com os lançamentos. É preciso comparar com o contrato. (d) Conta a conta, com `FULL JOIN`, e também uma **contagem** por agência, que não estava na lista. As somas não veem o zero.
:::

::: exercicio 2. Quantos grupos?
O banco aceita chance de no máximo uma em um milhão de deixar passar uma diferença em uma noite, usando somas simples em grupos sorteados. Quantos grupos? E usando uma soma com pesos por grupo, com primo 1.000.003 e um grupo só?
:::

::: solucao
O limite é $1/G$, então $G = 1.000.000$ de grupos. Com pesos sorteados, a chance é $1/p$, e um único número já fica abaixo de uma em um milhão. A diferença entre os dois métodos é que o primeiro mostra onde está o erro e o segundo só diz que existe. Para ter as duas coisas, use somas com pesos em cada um de mil grupos. Atenção à hipótese: o primo precisa ser maior que o módulo de qualquer diferença. Com saldos em centavos, 1.000.003 é pequeno demais, e o certo é um primo na casa de $2^{61}$.
:::

::: exercicio 3. A amostra do auditor
De 200 mil contas, conferiram-se 598 ao acaso, sem diferença. O gerente escreve: "a base está correta com 95% de certeza". Corrija a frase.
:::

::: solucao
Com 598 contas limpas, o maior percentual de erro compatível, com 95% de confiança, é $1 - 0{,}05^{1/598} \approx 0{,}5\%$. A frase correta: "se mais de 0,5% das contas estivessem erradas, teríamos 95% de chance de ter visto pelo menos uma". Isso ainda permite perto de mil contas erradas. A confiança é no **método**, para taxas acima de 0,5%, e não em cada saldo.
:::

::: exercicio 4. Dois pares na mesma noite
Duas transferências independentes foram perdidas, entre quatro contas diferentes e com valores diferentes. Com $G$ grupos sorteados e somas simples, qual é a chance de nada aparecer?
:::

::: solucao
Sejam os valores $u$ e $v$, com $u \ne v$ e os dois positivos. As diferenças são $-u, +u, -v, +v$. Todos os grupos precisam somar zero. Um subconjunto dessas quatro só soma zero se for vazio, um par completo, ou os dois pares: qualquer outra combinação dá $\pm u$, $\pm v$, $\pm(u+v)$ ou $\pm(u-v)$, todos diferentes de zero. Logo, é preciso que as duas contas do primeiro par caiam juntas, e as do segundo também. São sorteios independentes: $1/G^2$. O limite geral $1/G$ continua válido e é folgado. Mais erros, em geral, deixam a conferência mais sensível.
:::

::: exercicio 5. A outra direção
Mostre que comparar o conjunto de pares (conta, saldo) nos dois sentidos, com contagem de repetições, tem ponto cego vazio para o que está na tabela. Diga o que ainda fica de fora.
:::

::: solucao
Se cada par aparece o mesmo número de vezes nos dois lados, as duas coleções são iguais por definição, e não há $d$ diferente de zero. Só um sentido não serve: "tudo do antigo está no novo" aceita contas a mais no novo. Ficam de fora colunas não incluídas no par, linhas que o filtro da consulta excluiu dos dois lados, e tudo o que os dois sistemas erram igual.
:::

::: exercicio 6. Somar e multiplicar
Uma equipe quer uma soma com pesos em que o peso é o próprio número da conta: $\sum i\, s_i$. Ache um erro com três contas que passe na soma simples **e** nessa.
:::

::: solucao
São duas somas fixas e três contas, e o teorema das somas fixas promete uma saída. Para as contas 1, 2 e 3, procure $d_1 + d_2 + d_3 = 0$ e $d_1 + 2d_2 + 3d_3 = 0$. Subtraindo, $d_2 + 2d_3 = 0$. Com $d_3 = 100$, vem $d_2 = -200$ e $d_1 = 100$. Três contas vizinhas, erros de 100, −200 e 100: é o que acontece quando a conta do meio perde o crédito que foi dividido entre as outras duas. Peso previsível não protege.
:::

::: exercicio 7. Quantos filhos por nó?
Em vez de dividir cada grupo em 2, divida em $g$ partes. Com uma conta errada em $n$, quantas comparações a descida faz? Qual $g$ minimiza esse número, e por que alguém escolheria outro?
:::

::: solucao
São $\log_g n$ níveis e $g$ comparações em cada um: $g \log_g n = \ln n \cdot g/\ln g$, mais a raiz. A função $g/\ln g$ tem derivada $(\ln g - 1)/(\ln g)^2$, que vale zero em $g = e \approx 2{,}72$. Entre os inteiros, $3/\ln 3 \approx 2{,}73$ ganha por pouco de $2/\ln 2 \approx 2{,}89$ e de $4/\ln 4 \approx 2{,}89$.

Na prática, o custo está nas **idas e voltas**, e não nas comparações. Com $n = 10^6$ e $g = 100$, são 3 níveis e 300 comparações: cerca de oito vezes mais números do que o mínimo e muito menos espera do que os 20 níveis da árvore binária. Comparar 100 somas em memória não custa nada perto de uma viagem entre centros de dados.
:::

## Um caso de qualificação: noventa e nove vírgula noventa e nove

::: exercicio A decisão da onda 4
O Banco Alameda, fictício, migrou 3 ondas. A onda 4 leva 600 mil contas de quem recebe salário. A equipe apresenta o resumo de 20 noites da onda 3, com 400 mil contas:

- Totais iguais nas 20 noites.
- Conta a conta: em média 40 diferenças por noite, "99,99% de acerto".
- 31 das 40, em média, somem na segunda rodada.
- Das que ficam, 6 têm causa conhecida (horário de corte) e 3 não têm.
- Na noite 14, a rotina não rodou; o painel mostrou verde.
- As 3 sem causa somam, em valor, zero ou quase zero todas as noites.

A diretora de produto quer seguir na sexta, véspera do pagamento. O responsável pela operação lembra que voltar atrás custa uma semana. Escreva a sua recomendação, com o que os dados sustentam, o que falta e a condição para seguir.
:::

::: solucao Uma resposta defensável, com critérios de correção
**O que os dados sustentam.** A cópia chega: 31 de 40 estavam em viagem. O defeito restante é pequeno em quantidade e **persistente**: 3 por noite, em 19 noites conferidas, são até 57 contas.

**O sinal escondido.** Casos sem causa que somam zero toda noite têm a assinatura de transferência interna: uma ponta aparece, a outra não, ou o valor vai à conta errada. Três é um número ímpar, o que sugere uma transferência entre duas contas mais outra coisa, ou um crédito dividido em dois. É a primeira hipótese a testar: emparelhar as diferenças por valor. "Totais iguais" não conta a favor, porque o total é cego para isso.

**A noite 14 é o achado mais grave.** O painel ficou verde sem conferência. Enquanto "não rodou" e "está certo" tiverem a mesma cor, as outras 19 noites valem menos do que parecem. É preciso saber se alguma outra não rodou.

**Sobre 99,99%.** O percentual usa como base todas as contas, e a maioria delas não teve movimento. A base certa é a de contas movimentadas. Se foram 30 mil por noite, 9 persistentes são 0,03%. Na onda 4, com 600 mil contas de salário movimentadas **no mesmo dia**, a mesma taxa daria perto de 180 pessoas com saldo errado no dia do pagamento.

**Recomendação.** Não seguir na sexta. A condição para seguir é ter a causa das 3, com correção no ar, cinco noites sem caso novo sem causa, e um teste que derruba a rotina de propósito e vê o painel ficar vermelho. A data proposta fica depois do pagamento ([aula:diascriticos]).

**Outra resposta defensável.** Seguir com uma fração pequena da onda, de contas sem salário, para não perder o ritmo, mantendo a condição para o resto. Aceita o risco em troca de aprendizado e exige que essas pessoas tenham atendimento preparado.

**Critérios.** (1) Vê que soma zero em casos sem causa é indício, e não alívio. (2) Trata a noite 14 como falha do controle. (3) Troca a base do percentual ou explica por que não troca. (4) Considera o dia do pagamento. (5) Dá condição verificável, e não "quando estiver estável". (6) Diz o que não sabe. Quem aprova por causa de 99,99% ou reprova só por haver diferença não passa.
:::

## Um projeto de pesquisa que cabe em um semestre

**Pergunta.** Em bases com transferências entre vizinhos, quanto a soma por agência perde em relação à soma por grupo sorteado?

**Dado.** Uma base sintética pública de pagamentos ou uma gerada por você, com uma medida declarada de proximidade: a fração de transferências dentro da mesma agência. Não use dado real de clientes.

**Método.** Plante quatro defeitos, um por vez: transferência perdida, repetida, aplicada à conta errada e com arredondamento diferente. Varie a proximidade de 0 a 100%. Meça a fração de noites em que cada conferência acusa, com o mesmo número de somas. Repita com várias sementes e mostre o intervalo.

**Ameaças à validade.** Defeito plantado não tem a distribuição do defeito real, e esse é o limite principal. A proximidade pode variar por hora do dia. E o resultado mede detecção, e não o tempo que uma pessoa leva para achar a causa, em que a agência talvez ganhe.

**O que tornaria o trabalho útil.** Um gráfico com a proximidade no eixo horizontal e o ponto em que a soma por agência deixa de valer a pena.

# lembrar
## O que está provado, o que foi documentado e o que é escolha

**Provado aqui.** O total não enxerga transferência interna. Menos somas fixas do que contas sempre deixam um erro possível. Uma soma com pesos sorteados falha com chance $1/p$, e $G$ grupos sorteados, com chance de no máximo $1/G$. A descida em árvore custa em proporção aos erros. Tolerância por conta permite uma soma escondida.

**Documentado por outros.** Um regulador multou empresas que conferiam pelo grupo, e não por entidade [@fcabny2015], e outras em que a checagem da conferência falhava [@fcaaviva2016]. Uma auditoria brasileira mostrou um erro de 79 milhões de reais que a comparação entre dois sistemas revelou e que o conserto da linha não resolveu [@agu2026]. Casos assim são escolhidos por terem dado errado; não dizem com que frequência isso acontece.

**Escolha da aula.** Tolerância zero para saldo, parada da onda diante de causa desconhecida e assinatura humana todo dia. São posições defensáveis, com preço, e outra equipe pode decidir diferente se escrever o porquê.

## Os erros têm feitio, e isso é boa notícia

Uma conferência melhora quando se sabe que erros esperar. Os auditores estudam isso há décadas. Johnson, Leitch e Neter examinaram os erros de 55 auditorias de contas a receber e de 26 de estoque e relatam que alguns achados contrariaram a expectativa dos auditores [@johnson1981]. Ham, Losell e Smieliauskas observaram que os erros contábeis tendem a ser estáveis no agregado, enquanto as **fontes** deles mudam de um ano para outro [@ham1987]. Dos dois lemos só o resumo.

A segunda observação serve de aviso para quem migra. A taxa de erro da onda 2 pode prever a da onda 3, e as causas da onda 2 podem não ser as da 3. Conferir só o que falhou da última vez é preparar-se para a onda passada.

## A pesquisa brasileira sobre o assunto

Uma dissertação do Mackenzie, de 2019, propõe um manual de conciliação contínua de dados para bancos brasileiros de pequeno e médio porte, da origem da operação à liquidação, para prevenir perdas por erro operacional [@veiga2019]. O texto completo não abriu para nós, e o resumo não traz medida do efeito. Outra, da PUC-SP, de 2025, aponta lacunas na norma brasileira de amostragem em auditoria e propõe dez melhorias, entre elas padronizar o cálculo do tamanho da amostra e definir distorção tolerável [@ferreira2025]. Também lemos só o resumo.

As duas tocam no mesmo ponto desta aula: sem regra escrita para *quanto conferir* e *quanto tolerar*, cada equipe inventa a sua.

## Perguntas em aberto

::: aberto Resumos seguros contra quem mente
A soma com pesos e o ou exclusivo supõem erro acidental. Se um dos lados quiser esconder uma diferença, a análise muda. Clarke e colegas constroem resumos de coleções com prova de resistência a quem procura colisões de propósito [@clarke2003]. Yang e colegas incluem cargas criadas por adversários entre os casos do método deles [@yang2024, p. 1]. Falta saber o que isso custa em uma conferência diária comum, dentro de um banco de dados comum.

*Como investigar.* Compare tempo e tamanho de quatro resumos sobre a mesma tabela, dentro do banco, com 10 milhões de linhas. Ameaça: o resultado depende do banco e do tipo de coluna.
:::

::: aberto Erros que não têm segundo lado
Silenciosamente, um processador pode errar uma conta. Engenheiros do Facebook relatam um caso em que o tamanho de um arquivo válido foi calculado como zero, e o arquivo foi tratado como vazio [@dixit2021, p. 3]. Se o cálculo é feito uma vez e o resultado é copiado, os dois lados concordam. Detectar isso exige recalcular em outra máquina ou guardar uma verificação junto do dado, desde a origem.

*Como investigar.* Pergunte, para cada campo da sua base, em quantos lugares independentes ele é calculado. A resposta "um" marca o limite do que qualquer conferência entre cópias consegue.
:::

::: aberto Quanto tempo uma pessoa leva até a causa
Há muita pesquisa sobre achar **onde** duas bases diferem. Não encontramos, nesta busca, estudo que meça o tempo entre a diferença e a causa em migrações. É a parte cara do trabalho.

*Como investigar.* Uma empresa que guarde idade, causa e dono de cada caso já tem o dado. Compare o tempo com e sem agrupamento por causa. Ameaça: casos fáceis fecham antes, e os abertos no fim do período precisam entrar na conta.
:::

## O que faria esta aula mudar de conselho

Se medições mostrassem que a comparação completa acha muito pouco além das somas por grupo sorteado, a parte linha a linha poderia ficar para uma vez por mês. O teorema diz que a soma detecta; o que a leitura linha a linha acrescenta é o endereço e as outras colunas.

E se uma equipe demonstrasse causa conhecida para todo tipo de diferença, com contagem por tipo, a tolerância zero deixaria de ser o melhor alarme. Seria um luxo merecido.

## Quatro frases para levar

1. Antes de confiar em uma conferência, descreva o que ela nunca veria.
2. Total igual é o que se espera de uma transferência perdida.
3. Amostra acha regra errada; só a comparação completa responde por uma pessoa.
4. Uma diferença só está resolvida quando tem causa, e uma rotina só existe quando alguém assina.
