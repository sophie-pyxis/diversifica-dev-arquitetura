# ideia
## A expressão "tudo de uma vez" esconde três decisões
Tobias propôs um domingo, e a reunião discutiu o domingo. Na proposta dele há três escolhas, e cada uma pode ser feita sem as outras.

A primeira é **construir tudo antes de ligar qualquer coisa**. É uma escolha sobre quando se aprende. A segunda é **ligar tudo para todo mundo no mesmo instante**. É uma escolha sobre quantas pessoas sentem um defeito. A terceira é **desligar o antigo nesse mesmo instante**. É uma escolha sobre a volta.

| Escolha | O que ela concentra | Dá para fazer diferente sem mudar as outras? |
|---|---|---|
| Construir tudo antes | A dúvida: ninguém usou nada até o fim | Sim: um piloto real, com gente de verdade, meses antes |
| Ligar tudo para todos | O alcance: o defeito pega todas as pessoas | Sim: a mesma versão, para um bairro |
| Desligar o antigo no mesmo dia | A volta: ela acaba quando o novo começa | Sim: o antigo fica de pé e com os dados em dia |

Cesar de Souza e Ronaldo Zwicker, da Universidade de São Paulo, já separavam duas dessas dimensões ao estudar sistemas de gestão. Uma é a abrangência funcional, quantos módulos entram juntos. A outra é a geográfica, quantas unidades entram juntas. No meio do caminho existe o que chamaram de *small-bang*: tudo de uma vez, em uma unidade pequena [@souza2003, p. 14-15]. A terceira dimensão, a da volta, é acréscimo desta aula. Os casos da parte "Quebre de propósito" mostram que ela decide mais do que as outras duas.

::: definicao Troca única, nesta aula
Mudança em que, em um mesmo intervalo curto, um sistema novo assume **todas** as funções para **todas** as pessoas e o antigo deixa de poder reassumir. Faltando uma das três condições, a troca é parcial em alguma dimensão. **Gradual** é a troca em que cada passo pode ser desfeito, convive com o antigo e é medido antes do seguinte.
:::

A definição tem um efeito prático. A pergunta "vamos de uma vez ou aos poucos?" pede um lado. A pergunta "em qual das três dimensões vamos concentrar?" pede um desenho.

## A má fama tem data, autores e um interesse
No começo dos anos 1990, Michael Brodie, dos laboratórios GTE, e Michael Stonebraker, de Berkeley, escreveram um relatório sobre como trocar sistemas antigos. Chamaram a troca completa de *Cold Turkey*, gíria inglesa para largar um vício de uma vez, e a troca por pedaços de *Chicken Little*. A lista de motivos contra a primeira continua atual [@brodie1993, p. 2-3]:

1. É preciso prometer um sistema **melhor**, porque ninguém paga caro por um igual. A promessa aumenta o tamanho.
2. O negócio não espera. O antigo continua mudando enquanto o novo é escrito.
3. Quase nunca existe especificação. O código é o único documento.
4. Há dependências que ninguém registrou. Em um dos casos dos autores, 1.200 sistemas usavam o antigo.
5. Os dados podem ser grandes demais para copiar no tempo em que o negócio aceita parar.
6. Projeto grande é difícil de dirigir.
7. Atraso não é tolerado, e o projeto é cancelado quase pronto.
8. Projeto grande atrai grupos que não fazem parte dele.

Releia a lista com as três dimensões na mão. Sete dos oito motivos falam de **construir** tudo antes. Só o quinto fala da noite da troca, e nenhum fala da volta. A crítica clássica é contra a obra longa e cega. Ela diz pouco sobre um sistema já provado que troca de lugar em um fim de semana.

Falta também a evidência. O relatório afirma que a troca completa falhou muitas vezes em grandes organizações, sem número nem fonte [@brodie1993, p. 3]. Os autores apresentavam um método concorrente. Isso não torna a afirmação falsa. Torna obrigatório procurar quem contou, e é o que a parte "Quebre de propósito" faz.

A segunda fonte da má fama é a experiência de consultoria. Ian Cartwright, Rob Horn e James Lewis descrevem o programa que promete refazer o sistema igual ao que existe. Levantar o que existe já consome um esforço enorme, e o plano desemboca em uma única troca no fim [@cartwright2021]. Em uma empresa de entregas, boa parte do trabalho foi refazer o tratamento de tipos de pacote que o negócio já tinha decidido abandonar [@cartwright2021]. São relatos de quem vende o caminho gradual, e valem como relatos.

No Brasil, a comparação também circulou como tabela antes de circular como medida. Valdirene Fontanette, em dissertação na Universidade Federal de São Carlos, comparou os dois caminhos em seis critérios, e o gradual venceu em quase todos, com destaque para a recuperação de erros e para o tamanho da equipe [@fontanette2005, p. 26-27]. Manoel Mendonça, na Universidade Federal de Pernambuco, montou outra tabela, para dados: a troca única dispensa manter os dois lados em dia e tira o sistema do ar; a parcelada faz o contrário [@mendonca2009, p. 9]. As duas são análises honestas de quem conhece o ofício. Nenhuma delas contou projetos.

## Quem defende a troca única tem bons argumentos
Bing Wu e colegas fizeram a pergunta que incomoda: os dois sistemas precisam mesmo rodar juntos? O método deles dispensa as peças que ligam o antigo ao novo e poupa as pessoas de usar os dois. O corte final acontece de uma vez, e Stefan Strobl, que o examinou em tese, observa que os riscos da troca única voltam por essa porta [@strobl2019, p. 19-20]. A aula [aula:dualrun] conta essa briga e faz a conta da convivência.

Souza e Zwicker reúnem outros três argumentos. A troca única dispensa as interfaces temporárias, que consomem recursos e vão para o lixo no fim. O prazo é menor. E a certeza de que não há retorno une a empresa: a possibilidade de parar tudo ajudaria a achar defeitos e a resolvê-los depressa [@souza2003, p. 14 e 17]. O terceiro argumento é o mais curioso, porque trata a falta de volta como vantagem.

Há um quarto, menos citado. A troca por fases mantém **dois estados de espírito** ao mesmo tempo. Quem ainda implanta quer mexer em tudo. Quem já usa quer que nada mude. Como as partes são ligadas, a alteração pedida por um módulo novo atrapalha um módulo que já estava estável [@souza2003, p. 16].

::: debate A falta de volta motiva ou cega?
**Motiva.** Com a ponte queimada, ninguém gasta energia defendendo o antigo. Souza e Zwicker ouviram isso de empresas que consideraram a troca única um motivador do sucesso [@souza2003, p. 17].

**Cega.** Quem não pode voltar tem um motivo a mais para acreditar que não vai precisar. O regulador britânico registrou que o TSB não teria seguido adiante se considerasse possível um incidente daquele tamanho, e que por isso o preparo foi insuficiente [@fca2022, p. 8].

**Onde cada lado tem razão.** O primeiro ouviu quem chegou ao fim. O segundo examinou quem caiu. As duas coisas podem ser verdadeiras na mesma empresa: a urgência ajuda **depois** da troca, para consertar, e atrapalha **antes**, para decidir. Separe os momentos. Quem decide ir não deveria ser quem mais perde com um adiamento. Esta leitura é da aula.
:::

## Os economistas tiveram a mesma discussão, com países
No começo dos anos 1990, países inteiros saíam de uma economia planejada. A dúvida era a de Wagner: reformar de uma vez ou por partes?

Kevin Murphy, Andrei Shleifer e Robert Vishny modelaram a reforma **parcial**. Alguns produtores já vendiam a preço livre, e as empresas do Estado ainda compravam a preço tabelado. No modelo, os insumos fogem para quem paga livre, mesmo quando o Estado daria mais valor a eles, e a produção total pode cair. O mesmo modelo oferece uma explicação para a reforma parcial ter funcionado na China e falhado na Rússia [@murphy1992]. O problema está em ter **duas regras abertas ao mesmo tempo**, com gente livre para escolher a que convém.

Mathias Dewatripont e Gérard Roland chegaram ao outro lado. Com informação incompleta e gente que precisa aprovar cada passo, o caminho gradual pode ser parte da reforma ótima [@dewatripont1992]. Dividir dá o que uma votação única não dá: a chance de aprovar o segundo passo depois de ver o primeiro.

Traduza com cuidado, porque um banco de dados não é um país. Duas ideias sobrevivem à tradução. **Dois sistemas abertos criam caminhos de escolha**: quem atende usa aquele em que a regra é mais frouxa, e a divergência nasce daí. **E passo pequeno compra consentimento**, além de segurança. Wagner aceitou o plano por partes porque podia parar no meio. Dos dois artigos lemos os resumos.

## Vizinhas que cuidam do resto
Desviar uma jornada por vez é assunto de [aula:strangler]. O custo de manter dois mundos está em [aula:dualrun]. O que torna um passo possível de desfazer está em [aula:reversivel]. Como conduzir as pessoas pela mudança está em [aula:mudar] e em [aula:kotter]. O plano da noite, com ensaio, ponto sem retorno e volta, pertence a [aula:corte]. Aqui fica a pergunta anterior a todas: quando concentrar o risco em um instante é um erro, e quando é a melhor escolha disponível?

# imagine
## O que as fechaduras mostram e o que escondem
**Onde acerta.** O molde defeituoso é um defeito só, repetido quarenta vezes. Essa é a parte mais forte da analogia: o prédio não sofre quarenta azares, sofre um azar com quarenta vítimas. Trocar por andar transforma quarenta famílias no corredor em dez.

**Onde engana.** Cada porta funciona sozinha. A chave do 12 não depende da fechadura do 34. Em um sistema de contas, a leitura alimenta a tarifa, que alimenta a cobrança, e metade nova com metade antiga exige que alguém traduza no meio. O prédio não tem esse custo.

**O que esconde.** Imagine outra obra: trocar a voltagem do prédio de 110 para 220. Aqui não existe "um andar por vez" sem um transformador em cada divisa, e um aparelho na tomada errada queima. Há mudanças em que o estado misturado é **mais perigoso** que qualquer um dos dois extremos. A primeira pergunta de quem escolhe o tamanho da troca é essa: o meio do caminho é habitável?

# preveja
## Trinta por cento é o caso em que as falhas não se conhecem
A conta de Nádia multiplica chances, e a folha avisa que isso supõe falhas independentes. A ideia de que um conjunto só funciona quando todas as partes funcionam tem um nome na economia: teoria do *O-ring*, de Michael Kremer, em que um erro em qualquer tarefa estraga o produto inteiro [@kremer1993].

Na prática, as falhas se conhecem. A mesma equipe cansada, o mesmo dado mal convertido e a mesma máquina subdimensionada estragam várias partes juntas. O que acontece com os 30%? Quase todo mundo responde que piora. A resposta certa surpreende.

::: teorema Dependência aumenta a chance de noite limpa
Suponha que, dada uma condição da noite $\theta$ (equipe, dados, máquina), cada uma das $n$ partes funcione com chance $\theta$, de forma independente, e que $\theta$ varie de noite para noite com média $p$. Então
$$ \Pr[\text{nenhuma falha}] = E[\theta^n] \ge p^n $$
com igualdade só quando $\theta$ não varia.
:::

::: demonstracao
Dada a condição, a chance de todas funcionarem é $\theta^n$. A chance total é a média $E[\theta^n]$. A função $x^n$ é convexa em $[0,1]$ para $n \ge 1$, e para uma função convexa a média dos valores é maior ou igual ao valor na média (desigualdade de Jensen): $E[\theta^n] \ge (E[\theta])^n = p^n$. Para $n \ge 2$ a convexidade é estrita, e a igualdade exige $\theta$ constante.
:::

Parece boa notícia. É só metade. A quantidade esperada de falhas continua $n(1-p) = 1{,}2$, com ou sem dependência. Se há mais noites limpas e a média não mudou, as outras noites ficaram piores. O programa abaixo usa uma distribuição em que a condição da noite varia pouco ou muito, sempre com média de 97%.

```python rodar
from math import exp, lgamma

PARTES, FALHA = 40, 0.03


def lb(a, b):
    return lgamma(a) + lgamma(b) - lgamma(a + b)


def chance(k, solto):
    a, b = FALHA * solto, (1 - FALHA) * solto
    n = PARTES
    escolhas = lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)
    return exp(escolhas + lb(k + a, n - k + b) - lb(a, b))


print("dependência   limpa   5 ou mais   10 ou mais")
for nome, solto in [("nenhuma", 1e6), ("fraca", 50), ("média", 10), ("forte", 3)]:
    p = [chance(k, solto) for k in range(PARTES + 1)]
    print(f"{nome:11} {p[0]:6.0%} {sum(p[5:]):10.1%} {sum(p[10:]):11.1%}")
```

Leia a última linha. Com dependência forte, a noite limpa passa de 30% para 77%. E a chance de dez partes ou mais quebrarem juntas, que era desprezível, vira **uma em cada 26 noites**.

```svg alt="Quatro linhas, da dependência nenhuma à forte. A noite limpa vai de 30 a 77 por cento; cinco ou mais falhas juntas vão de 0,7 a 8,5 por cento" legenda="Desça as linhas. As duas colunas crescem ao mesmo tempo: mais noites perfeitas e mais noites desastrosas. As barras das duas colunas usam escalas diferentes. A média continua em 1,2 falha."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="150" y="26" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">noite limpa</text><text x="326" y="26" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">5 ou mais</text><text x="326" y="44" font-size="15" fill="#fb8b8b" text-anchor="middle">falhas juntas</text><text x="84" y="82" font-size="15" fill="#a9b7c6" text-anchor="end">nenhuma</text><rect x="94" y="62" width="45" height="28" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="116.5" y="82" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">30%</text><rect x="284" y="62" width="5" height="28" rx="3" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="296.55" y="82" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">0,7%</text><text x="84" y="124" font-size="15" fill="#a9b7c6" text-anchor="end">fraca</text><rect x="94" y="104" width="62" height="28" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="124.75" y="124" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">41%</text><rect x="284" y="104" width="23" height="28" rx="3" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="314.75" y="124" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">3,5%</text><text x="84" y="166" font-size="15" fill="#a9b7c6" text-anchor="end">média</text><rect x="94" y="146" width="92" height="28" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="139.75" y="166" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">61%</text><rect x="284" y="146" width="53" height="28" rx="3" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="344.65" y="166" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">8,1%</text><text x="84" y="208" font-size="15" fill="#a9b7c6" text-anchor="end">forte</text><rect x="94" y="188" width="116" height="28" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="151.75" y="208" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">77%</text><rect x="284" y="188" width="55" height="28" rx="3" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="347.25" y="208" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">8,5%</text><text x="200" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">quanto as falhas dividem a causa</text></svg>
```

Daí saem duas correções para a reunião. A primeira: os 30% de Nádia são um **piso** para este tipo de dependência, e quem disser "a conta exagera" pode ter razão. A segunda: a razão para dividir a troca nunca foi a noite média. É a noite ruim, em que tudo o que podia falhar falha pelo mesmo motivo. Dividir tira do mesmo instante as partes que compartilham a causa.

::: limite O que o modelo não traz
A distribuição foi escolhida pela conveniência, e o grau de dependência é inventado. Ninguém na Nascente sabe em qual linha está. O modelo também trata as partes como iguais. Uma falha na segunda via incomoda; uma na tarifa para a empresa.
:::

## Mudança grande falha mais, e o comitê aprova do mesmo jeito
A autoridade financeira britânica analisou mais de um milhão de mudanças de tecnologia feitas em 2019 por uma amostra de empresas do setor. Em média, 1,6% delas causou incidente. Entre as que as próprias empresas classificavam como **grandes**, quase 68 mil, foram 3,8% [@fca2021]. Mais que o dobro, apesar de receberem mais controle.

O mesmo estudo achou que quem publicava mudanças menores e mais frequentes tinha taxas de sucesso maiores. E olhou para o comitê que aprova mudanças: ele aprovou mais de 90% das grandes que examinou, e em algumas empresas não recusou nenhuma no ano inteiro [@fca2021].

Cuidado com a leitura. É correlação entre empresas que aceitaram participar. Mudança grande também é mudança difícil, e parte da diferença viria de qualquer jeito. Quem publica com frequência talvez tenha equipes melhores. O estudo não prova que cortar uma mudança grande em dez pedaços baixa o risco total. Mostra que o rótulo "grande" separa bem o que quebra, e que uma aprovação unânime informa pouco.

A lição para a sua próxima reunião cabe em uma pergunta: "quando foi a última vez que este comitê disse não?".

## Três previsões que costumam errar
**"Os defeitos que não achamos no teste são pequenos."** No TSB, a configuração que derrubou o acesso digital só existia com os dois centros de dados trabalhando juntos. O teste de carga foi feito com um [@fca2022, p. 63-64]. O defeito era enorme, e o teste não podia vê-lo.

**"Se der errado, damos conta do atendimento."** O banco esperava 2 mil reclamações na primeira semana e recebeu cerca de 37 mil [@fca2022, p. 91]. O erro foi de mais de dezoito vezes.

**"Os problemas somem em poucos dias."** Os exercícios de crise do TSB supunham solução em alguns dias, e muitos eventos levaram semanas [@fca2022, p. 9]. A operação só foi considerada normal em 10 de dezembro, quase oito meses depois da troca [@fca2022, p. 3].

As três têm a mesma forma. A equipe previu a **frequência** da falha e esqueceu de prever o tamanho dela.

# rodar
## Dividir compra tempo de leitura, e só isso
Nádia corrigiu Wagner no quarto passo: em partes, falha o mesmo tanto. É verdade para defeitos independentes. O molde das chaves é outro caso, e ele explica o que a divisão compra de fato.

Separe os defeitos em três famílias. A classificação é desta aula.

1. **Local.** Estraga uma parte e atinge quem a usa. Aparece uma vez, com ou sem ondas. Dividir só espalha no calendário.
2. **Sistêmico.** Está no molde: uma regra mal convertida, uma configuração errada. Atinge todas as pessoas que passarem por ele. Se a primeira onda o revela, as outras não o sentem.
3. **De limiar.** Só existe acima de certa carga. Com 5% do tráfego, tudo parece perfeito. Ondas pequenas não o mostram: ele espera a onda grande.

O ganho da divisão mora na segunda família, e depende de uma única grandeza: quanto tempo o defeito leva para ser visto.

::: teorema O que as ondas expõem
Um plano liga a fração $w_i$ das pessoas no dia $t_i$, com $0 = t_1 < t_2 < \dots < t_k$ e $\sum w_i = 1$. Um defeito sistêmico presente desde o começo é percebido $\delta$ dias depois da primeira onda, e nesse momento o plano para. A fração exposta é
$$ W(\delta) = \sum_{i \,:\, t_i < \delta} w_i $$
Se o defeito causa dano $D$ quando atinge todo mundo, dividir evita $D\,(1 - W(\delta))$. Se $\delta > t_k$, a troca em ondas expõe o mesmo que a troca única.
:::

::: demonstracao
Uma onda sente o defeito se foi ligada antes da descoberta, isto é, se $t_i < \delta$. A soma dessas frações é $W(\delta)$. Na troca única, a fração é 1. A diferença, multiplicada por $D$, é o dano evitado. Se todas as ondas começam antes de $\delta$, a soma vale 1 e a diferença é zero.
:::

A demonstração tem três linhas e derruba muitos planos aprovados. **O número de fases não aparece na fórmula como proteção.** O que protege é o espaço entre elas, comparado com $\delta$. Veja quatro ondas, de 5%, 20%, 25% e 50%, com dois calendários.

```python rodar
ONDAS = [5, 20, 25, 50]  # % das pessoas em cada onda


def expostas(intervalo, demora):
    total = 0
    for i, tamanho in enumerate(ONDAS):
        if i * intervalo < demora:
            total += tamanho
    return total


print("dias até ver   ondas a cada 60 dias   a cada 15 dias")
for demora in [5, 20, 40, 70, 130]:
    a, b = expostas(60, demora), expostas(15, demora)
    print(f"{demora:12}   {a:19}%   {b:13}%")
```

```svg alt="Duas escadas. Com ondas a cada 15 dias, a exposição chega a 100 por cento no dia 45. Com ondas a cada 60 dias, sobe devagar. Uma linha no dia 40 cruza a primeira em 50 por cento e a segunda em 5" legenda="A linha amarela é o dia em que o defeito é visto. Onde ela cruza cada escada está a parte da cidade que já o sentiu. As duas escadas têm as mesmas quatro ondas."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><path d="M50 214H384M50 214V36" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M50 129H384" stroke="#2b3644" stroke-width="1.5"/><text x="44" y="134.0" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><path d="M50 44H384" stroke="#2b3644" stroke-width="1.5"/><text x="44" y="49.0" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><path d="M50 206H84V172H119V129H154V44H384" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="8 5"/><path d="M50 206H188V172H326V129H384" fill="none" stroke="#34d399" stroke-width="3.5"/><path d="M142 40V214" stroke="#facc15" stroke-width="2.5"/><circle cx="142" cy="129" r="6" fill="#facc15"/><circle cx="142" cy="206" r="6" fill="#facc15"/><text x="150.0" y="149.0" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">50%</text><text x="150.0" y="197.5" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">5%</text><text x="376" y="34.0" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">a cada 15 dias</text><text x="196.0" y="193.5" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">a cada 60 dias</text><text x="142.0" y="234" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">dia 40</text><text x="384" y="234" font-size="15" fill="#a9b7c6" text-anchor="end">dias até ver</text></svg>
```

Um defeito de tarifa na Nascente só aparece quando a primeira conta chega e a pessoa reclama: 40 dias. Com ondas a cada 60 dias, 5% da cidade o sente. Com ondas a cada 15, metade.

O plano de governo que mais ilustra a fórmula é o da folha de pagamento do Canadá, que volta adiante. Foram duas ondas, em fevereiro e abril de 2016. Dois meses separavam a primeira da segunda, e os avisos já existiam. A segunda aconteceu assim mesmo [@senado2018, p. 13]. Há um $\delta$ técnico, o dia em que o defeito aparece, e um $\delta$ **político**, o dia em que alguém com poder para parar aceita o que viu. O segundo costuma ser maior.

## As ondas também ensinam, se alguém voltar para contar
A conta de 1,2 falha supõe que a última parte tem a mesma chance de falhar que a primeira. Com ondas, isso pode mudar, porque a equipe da quarta onda já viu três.

O departamento que atende veteranos nos Estados Unidos dá uma medida do ritmo. Ele está trocando o prontuário de 170 centros médicos. Os seis primeiros levaram de outubro de 2020 a março de 2024, com uma parada de cerca de três anos para corrigir o sistema e padronizar o trabalho. Em 2026, foram **13 centros em seis meses** [@gao2026, p. 2 e 12]. Parte da explicação oficial é humana: 156 pessoas que já usavam o sistema em outros lugares foram, como voluntárias, sentar ao lado de quem começava no primeiro grupo de 2026 [@gao2026, p. 16].

Duas ressalvas. A auditoria não verificou a qualidade dos dados de desempenho, e a pesquisa de satisfação ainda não tinha terminado [@gao2026, p. 3 e resumo]. Velocidade não é acerto. E o aprendizado custou caro: a mesma fonte relata que os treze centros já estavam se preparando antes da parada [@gao2026, p. 13]. Mesmo assim, há algo que nenhuma troca única oferece. **Na troca única, a experiência chega quando não há mais onde usá-la.**

Ajuste, portanto, a frase de Nádia. Dividir não reduz as falhas **por si**. Reduz quando a lição de uma onda muda a seguinte, e isso exige intervalo, registro e as mesmas pessoas.

## Quando a conta fecha para o lado do domingo
O teorema dá um critério. Chame de $s$ a chance de haver um defeito sistêmico grave, de $D$ o dano se ele pegar todo mundo e de $C$ o custo **a mais** do caminho gradual: convivência, peças provisórias, trabalho duplo. As ondas se pagam quando
$$ s\,D\,(1 - W(\delta)) > C $$

Com os números da Nascente, $C = 540$ mil. Suponha $s = 50\%$, $D = 1.500$ mil e $W = 5\%$. O ganho é $0{,}5 \times 1.500 \times 0{,}95 = 712$ mil, e as ondas vencem. Mude uma coisa por vez:

| Se mudar | Ganho das ondas | Quem vence |
|---|---|---|
| Nada | 712 mil | Ondas |
| Ondas a cada 15 dias ($W = 50\%$) | 375 mil | Troca única |
| O dano máximo cai para 900 mil | 428 mil | Troca única |
| A chance de defeito sistêmico cai para 30% | 428 mil | Troca única |

Três das quatro linhas dão a vitória ao domingo. A primeira passada, com outra conta, dizia o contrário por 90 mil. A decisão está perto da fronteira, e isso é informação: **o que decide não é a preferência por um método, e sim três números que a empresa pode melhorar**. Ver mais cedo ($\delta$), deixar o dano menor ($D$) e baratear a convivência ($C$).

A conta também mostra o que os ensaios fazem. Um ensaio completo, com dados reais e sem clientes, encontra parte dos defeitos sistêmicos e reduz $s$ antes da noite. Se ele levar $s$ de 50% para 30%, a troca única passa a ganhar. É por essa porta que entram os casos de sucesso da próxima parte.

::: limite O que fica de fora
A conta soma dinheiro. Conta de água errada em casa de quem vive no limite não cabe em $D$ sem distorção. Ela também supõe que a empresa aguenta o pior caso. Se 1.500 mil quebram a companhia, a média não interessa, e a escolha é pela opção que não quebra.
:::

## Quando a média perde o direito de decidir
O limite acima merece uma conta. Suponha que a Nascente tenha 1.200 mil em caixa e que o pior caso da troca única custe 1.500 mil, com chance de 5%. Em média, são 75 mil: parece barato. Só que a empresa não vive a média. Ela vive uma noite, e em uma a cada vinte dessas noites não existe terça-feira.

Faça duas perguntas, nesta ordem. **O pior caso cabe?** Se não cabe, a opção sai da mesa, ou volta com um seguro, uma reserva ou um limite de alcance. **Entre as que cabem, qual custa menos na média?** Só então a conta de $s$, $D$ e $C$ serve.

Dividir em ondas tem aqui seu melhor argumento. Com a primeira onda em 5% e tempo para ver o defeito, o pior caso sistêmico cai de 1.500 para 75 mil. A média mal se mexe. O que muda é que a empresa continua existindo para corrigir. Para um serviço de saúde, um banco ou uma folha de pagamento, troque "empresa" por "a pessoa com menos reserva entre as atendidas". O limite do que cabe costuma ser o dela.

# linhas
## Linha 1: quarenta partes, e quatrocentos remendos possíveis
O fornecedor escreveu "40 partes", e a conta usou o número como quantidade de coisas que podem falhar. Ele também mede o custo do caminho contrário. Quando metade das partes é nova e metade é antiga, as que conversam entre si precisam de um tradutor.

::: teorema O meio do caminho é o ponto mais caro
Se $m$ das $n$ partes já migraram e quaisquer duas partes podem conversar, há até $m(n-m)$ conversas entre um lado e o outro. O máximo acontece em $m = n/2$ e vale $n^2/4$.
:::

::: demonstracao
Cada conversa que atravessa a fronteira liga uma das $m$ partes novas a uma das $n-m$ antigas: são $m(n-m)$ pares. Escreva $m = n/2 + x$. Então $m(n-m) = (n/2+x)(n/2-x) = n^2/4 - x^2$, que é máximo quando $x=0$.
:::

Com 40 partes, o pior ponto tem 400 pares possíveis. Um sistema real liga só uma fração deles; se for um em cada dez, são 40 remendos para construir, testar e jogar fora. Com 10 partes migradas, seriam 30.

O teorema diz onde dói e o que ajuda. **Não pare no meio.** E escolha os cortes que atravessam poucas conversas: uma onda que leva leitura e tarifa juntas pode precisar de menos tradutores que duas ondas separadas. A ordem das ondas é uma decisão de desenho antes de ser uma decisão de calendário.

É aqui que a troca única tem sua melhor razão técnica. Quando quase todas as partes conversam com quase todas, o caminho gradual constrói um segundo sistema, feito só de remendos.

## Linha 2: de onde vem o 97%
A folha avisa que o número é otimista. Uma equipe séria tentaria medi-lo com ensaios. Quantos ensaios limpos provam 97%?

::: teorema O que n ensaios limpos permitem afirmar
Se $n$ ensaios independentes, iguais à noite de verdade, terminaram sem falha, o maior risco de falha ainda compatível com esse resultado, no nível de 95%, é
$$ q = 1 - 0{,}05^{1/n} \approx \frac{3}{n} $$
:::

::: demonstracao
Se o risco por ensaio fosse $q$, a chance de ver $n$ ensaios limpos seria $(1-q)^n$. Riscos que tornam esse resultado mais raro que 5% são descartados. O limite resolve $(1-q)^n = 0{,}05$. Para $q$ pequeno, $\ln(1-q) \approx -q$, e $q \approx -\ln(0{,}05)/n = 3{,}0/n$.
:::

| Ensaios limpos | Risco ainda possível |
|---|---|
| 1 | 95% |
| 3 | 63% |
| 10 | 26% |
| 30 | 10% |
| 59 | 5% |

Três ensaios completos e perfeitos são um luxo em qualquer projeto. Eles ainda são compatíveis com uma noite que falha em mais da metade das vezes. Isso não torna o ensaio inútil. Ele **encontra** defeitos, e esse é o seu trabalho. O que ele não faz é **provar** que não sobrou nenhum. Quem apresenta "três ensaios sem erro" como garantia está usando a ferramenta errada.

O argumento tem uma consequência para o desenho. Como a prova antecipada é fraca, a proteção precisa vir de outro lugar: da quantidade de gente exposta ou da volta. Se nenhuma das duas existe, os ensaios carregam um peso que não aguentam.

## Linha 3: a suposição que ninguém assina
"A falha de uma parte não muda a chance das outras." A frase é uma hipótese de cálculo e, no papel do fornecedor, parece um fato. A parte anterior mostrou para que lado ela puxa: a média não muda, a noite ruim cresce.

Peça a lista das **causas comuns**. Que coisas, se falharem, derrubam várias partes ao mesmo tempo? A conversão dos dados, a rede, o sistema de senhas, a equipe de plantão, o mesmo fornecedor. No TSB, a peça que quebrou foi a que confere quem está entrando, no caminho de quase todo mundo que usava o aplicativo e o site [@fca2022, p. 61-62]. Cinco causas comuns escritas valem mais que uma chance com duas casas decimais.

## O que não cabe em noite nenhuma
Falta na folha do fornecedor a palavra **dados**. Quarenta partes novas vão ler registros escritos pelas quarenta antigas, ao longo de décadas, com regras que mudaram.

Mendonça acompanhou a troca do sistema que controla mercadorias em trânsito na Fazenda de Pernambuco. Antes de copiar, a equipe escreveu um programa de auditoria para cada uma das 145 tabelas de destino, mais 43 regras de negócio complexas [@mendonca2009, p. 104-105]. A reação inicial foi negativa: por que investir em um sistema que ia ser desligado? A auditoria achou períodos em que o **significado** de algumas colunas tinha mudado, sem que ninguém lembrasse quando, e exigiu mais 32 programas de correção [@mendonca2009, p. 102 e 106].

O prazo imposto era de oito meses. O trabalho levou dezoito [@mendonca2009, p. 101].

Esse esforço é igual nos dois caminhos. A diferença está em quando ele aparece. Em ondas, a primeira já revela que os dados são piores do que se pensava. Na troca única, o plano precisa **obrigar** alguém a olhar cedo. Se a proposta de um domingo não tem uma linha para auditar dados reais meses antes, ela não é ousada. É incompleta.

## Linhas 4 e 5: o tamanho e as pessoas
A linha 4 fixa a escolha e a linha 5 diz quem paga. Entre elas falta uma: **quanto tempo o dano dura**. O estrago é o produto de três coisas, as pessoas atingidas, o dano por dia e os dias até a correção. A divisão em ondas reduz a primeira. O monitoramento e o plantão reduzem a terceira.

Um plano que não pode reduzir a primeira precisa gastar mais nas outras duas. Foi o que fizeram os bancos centrais da próxima parte.

## Linha 6: "nunca foi ensaiada" pode querer dizer "não existe"
A volta que nunca foi testada é um problema de disciplina. Há um caso pior, em que ela não existe. No TSB, o contrato e a técnica fechavam as duas portas. O banco tinha avisado o antigo fornecedor de que sairia, e depois da cópia dos dados havia uma janela muito curta até a plataforma antiga ser desativada. Segundo o regulador, voltar era praticamente impossível [@fca2022, p. 27].

O conselho sabia. A ata de dezembro de 2015 registra que o banco não podia ficar em uma posição em que tivesse aberto mão da alternativa e a migração não funcionasse [@fca2022, p. 27]. A frase é de mais de dois anos antes da troca. O risco foi escrito, e o plano andou até a posição que a ata queria evitar.

A diferença muda a folha da Nascente. "Nunca foi ensaiada" se resolve com um sábado de trabalho. "Não existe" se resolve com contrato, dinheiro e desenho, meses antes. Pergunte qual das duas está escrita na sua linha 6. A aula [aula:reversivel] separa os tipos de volta.

## A folha da Nascente, reescrita
O fornecedor entregou seis linhas. Estas são as que a reunião deveria ter recebido. Os valores são inventados.

| Linha | Antes | Depois |
|---|---|---|
| Partes | 40 | 40, com 38 conversas entre elas; 3 causas comuns listadas |
| Chance por parte | 97% | Palpite; duas estreias anteriores tiveram 2 falhas em 25 partes, ou 92% |
| Dependência | Nenhuma | A conversão dos dados afeta 22 partes |
| Data | Um domingo | Domingo, com recusa possível até sexta às 18 h por critério escrito |
| Dano | Contas erradas | Até 310 mil contas; percebido em até 40 dias |
| Volta | Nunca ensaiada | Possível até a primeira conta emitida; depois, não |

A última linha mudou o assunto da reunião. A volta tem prazo, o prazo termina com a primeira conta, e o defeito de tarifa leva 40 dias para aparecer. **A volta acaba antes de o defeito ser visto.** Nenhuma das seis linhas originais dizia isso, e nenhuma estava errada.

# quebre
## TSB, abril de 2018: um plano com fases que terminava em um fim de semana
O TSB nasceu em 2014, separado de um grupo maior, e continuou alugando os sistemas do antigo dono. Em 2015 foi comprado por um banco espanhol que já tinha migrado outros bancos para a plataforma própria. A ideia era repetir a receita no Reino Unido até o fim de 2017 [@fca2022, p. 2].

A plataforma precisou de uma versão nova. O padrão do comprador era mover todos os dados em um único fim de semana. O TSB adotou uma forma **predominantemente única**: alguns serviços foram antes, a partir de 2017, entre eles pagamentos instantâneos, o aplicativo e os caixas eletrônicos. O resto, com a massa de clientes, iria junto [@fca2022, p. 26].

As razões eram razoáveis. Mover por etapas entre dois provedores diferentes era difícil e caro. O banco acreditava que o antigo dono resistiria. E, dividindo por produto ou por agência, a pessoa deixaria de ver tudo o que tem em um lugar só [@fca2022, p. 26]. Nenhuma dessas razões é tola.

O plano atrasou desde o início. Em setembro de 2017, a equipe decidiu replanejar. Nove dias depois, antes de terminar o replanejamento, anunciou em público a nova data, no primeiro trimestre de 2018 [@fca2022, p. 4]. Os testes, pensados para correr em sequência, passaram a correr ao mesmo tempo. O último acabou na véspera da decisão [@fca2022, p. 4].

No domingo, 22 de abril, o acesso digital abriu perto das 18 h. Às 19 h, o banco o tirou do ar: cerca de 40 pessoas avisaram que viam dados da conta de outra [@fca2022, p. 14].

A cópia dos dados deu certo [@fca2022, p. 14]. Guarde isso, porque é o que mais se teme e não foi o que falhou. Falhou a configuração da peça que distribui os acessos entre dois centros de dados. A pessoa entrava por um e o pedido seguinte caía no outro, que não a conhecia [@fca2022, p. 61]. Com o digital instável, todo mundo telefonou; com o telefone cheio, todo mundo foi à agência; e a agência também estava lenta [@fca2022, p. 3].

| O que se mediu | Valor |
|---|---|
| Clientes na época | cerca de 5,2 milhões |
| Reclamações até abril de 2019 | 225.492, perto de 4,3% dos clientes |
| Pago em reparação no período | 32,7 milhões de libras |
| Volta ao funcionamento normal | 10 de dezembro de 2018 |
| Multa desta autoridade | 29,75 milhões de libras, já com desconto de 30% |

Fontes da tabela: [@fca2022, p. 1, 3 e 13].

### O detalhe que derrubou o acesso
A equipe planejava testar a carga com os dois centros de dados juntos, como seria na vida real. Mas alguns serviços já migrados estavam no ar ali. O teste tiraria os caixas eletrônicos do ar por três ou quatro horas. Decidiu-se testar só um dos centros, supondo que os dois eram iguais e que, se um aguentava, dois aguentariam melhor [@fca2022, p. 63-64].

A decisão foi tomada fora do fórum responsável e não foi registrada como risco. Foi vista como assunto técnico [@fca2022, p. 65]. Segundo o regulador, o teste completo provavelmente teria mostrado o defeito [@fca2022, p. 65].

Repare na ironia. As etapas que deveriam reduzir o risco criaram um serviço que não podia parar, e esse serviço impediu o teste que protegeria a etapa grande. Fases mal separadas podem **atrapalhar** a última.

E elas falaram antes. Um relatório de outubro de 2017 achou problemas nos serviços que já estavam no ar, com defeitos de configuração que os testes não tinham visto e recuperação lenta demais. Mesmo assim, o banco não reavaliou a capacidade do fornecedor [@fca2022, p. 77-78]. As ondas pequenas fizeram seu trabalho. Ninguém tinha combinado o que fazer com a resposta.

::: limite O que este caso não prova
A fonte é a decisão de quem puniu, aceita pelo banco em um acordo com desconto. O banco discordou de vários pontos de outra investigação, independente, que ele mesmo encomendou [@fca2022, p. 12]. Não sabemos o que teria acontecido em ondas. Sabemos que o regulador não multou a escolha da troca única. Multou o planejamento, os testes, a gestão do fornecedor e o preparo para uma crise sem volta.
:::

## Phoenix, 2016: duas ondas e nenhuma leitura entre elas
O governo do Canadá trocou um sistema de folha de 40 anos por um pacote pronto adaptado. Ao mesmo tempo, juntou em um só centro o trabalho de especialistas espalhados por 46 órgãos. Eram 290 mil pessoas, 105 acordos de trabalho e mais de 80 mil regras de pagamento [@senado2018, p. 9 e 11].

Veja como as duas mudanças se fecharam uma sobre a outra. Cerca de 1.200 postos de especialista foram eliminados e trocados por 460 no centro novo. Muito pouca gente aceitou mudar de cidade, e o centro contratou pessoas com pouca experiência [@senado2018, p. 13]. Em janeiro de 2016 já havia 95.589 pedidos parados, mais que o dobro do ano anterior [@senado2018, p. 13].

Em fevereiro entraram 34 órgãos. Em abril, com problemas visíveis e avisos dos funcionários e dos sindicatos, entraram mais 67 [@senado2018, p. 13]. A empresa contratada tinha pedido nove meses a mais. Uma consultoria recomendou, no mês da estreia, implantar aos poucos e manter o antigo de reserva; quem tocava o projeto não considerou o relatório. Para caber em prazo e orçamento, já tinham saído funções críticas, parte dos testes e o **piloto** [@senado2018, p. 16-17].

A ministra explicou depois que não havia escolha: não existia mais um sistema antigo para onde ficar, porque não havia mais pessoas para operá-lo [@senado2018, p. 16-17]. A volta não foi perdida na noite da troca. Foi perdida meses antes, nas cartas de aviso aos especialistas.

O que se seguiu foi uma fila. Os pedidos parados chegaram a 494.534 em junho de 2017 e a 633 mil em janeiro de 2018 [@senado2018, p. 13-15]. O projeto custaria 310 milhões de dólares canadenses e pouparia 70 milhões por ano. A comissão do Senado estimou 2,2 bilhões em gastos não planejados [@senado2018, p. 6]. São mais de trinta anos da economia prometida.

Um contraste do próprio relatório mostra que o programa não explica tudo. O órgão de estatística manteve seus especialistas: 20% das pessoas tiveram problema de pagamento, e o número caía. O órgão das prisões dispensou os seus e tem regras de turno complicadas: mais de dois terços foram pagos errado [@senado2018, p. 15]. **O mesmo sistema, com mais de três vezes o dano onde o conhecimento tinha saído.**

### Dez anos depois, a convivência também assusta
Em setembro de 2025, a fila ainda tinha 233.653 pedidos, dois terços com mais de um ano [@oag2026, p. 8-9]. O governo prepara a troca da troca. Desta vez, o plano previa grupos de órgãos em ondas, conforme estivessem prontos, com os dois sistemas lado a lado até 2034 [@oag2026, p. 1-2].

Em janeiro de 2026, o prazo foi encurtado em cerca de três anos. Um dos motivos foi evitar a complexidade e o custo de operar dois sistemas de folha por tanto tempo. A auditora-geral pediu atenção ao risco de um calendário mais curto repetir a história [@oag2026, p. iii]. É o debate desta aula, inteiro, dentro de um só governo.

## HealthCare.gov, 2013: a data estava na agenda do país
Nem toda troca única troca alguma coisa. Em 1º de outubro de 2013, os Estados Unidos abriram um portal para a contratação de planos de saúde. Não havia sistema antigo, e a abertura era para todos no mesmo dia.

A peça que criava as contas não aguentou: foi quase meio milhão de pessoas nas duas primeiras semanas e meia [@gao2015, p. 14]. É o defeito de **limiar** da parte "Veja acontecer". Em algumas semanas daquele mês, o portal ficou fora do ar por uma estimativa de 60% do tempo [@gao2015, p. 16]. O conserto foi, em boa parte, capacidade: de 25 para 400 terabytes por mês. Em dezembro, o portal aguentava mais de 1,8 milhão de visitas por dia [@gao2015, p. 17].

A auditoria acrescenta o dado mais triste. Avaliações independentes de dezembro de 2012 e junho de 2013 já apontavam falha no planejamento de capacidade [@gao2015, p. 14]. A agência conhecia os problemas e abriu mesmo assim, para cumprir a data [@gao2015, p. 13].

Aqui, ondas teriam sido possíveis: por estado, por inicial do nome, por convite. A escolha de abrir para todos não veio da técnica. Veio de uma promessa.

## A data anunciada vira uma peça do sistema
Ponha as três quedas lado a lado e olhe só o calendário. O TSB anunciou a nova data antes de terminar o novo plano. O Canadá tinha demitido os especialistas com data marcada. O portal de saúde tinha um dia fixado para o país. Nos três, a informação de que o sistema não estava pronto **existia antes**, em papel, e chegou a alguém que não podia mais adiar sem perder algo.

Nos dois bancos centrais, a data também era pública, e foi remarcada seis vezes ao todo. Adiar custou dinheiro e críticas: participantes britânicos reclamaram de ter sido avisados tarde das mudanças de calendário [@nao2025, p. 10]. Custou menos do que não adiar.

Daí uma regra de desenho, que é desta aula. Trate a data como trata uma parte do sistema: ela pode falhar, precisa de alternativa e tem dono. **Uma troca única sem o direito de adiar não é uma decisão. É um agendamento.**

## Como um "não" vira "quase" no caminho até quem prometeu
A regra acima diz que a data tem dono. Falta contar por que a informação de que ela vai falhar demora tanto a chegar a ele. A cena é composta e fictícia, com números inventados.

Uma rede de 64 supermercados vai trocar todos os caixas em 1º de novembro. A data nasceu em agosto, no palco de uma convenção. Otília, a presidente, prometeu a 300 fornecedores que o cupom de desconto deles funcionaria em todas as lojas a partir daquele dia. Foi aplaudida de pé. Ninguém da tecnologia estava na sala.

Acompanhe uma mesma informação, em uma semana de outubro:

1. **Segunda, a equipe de testes:** "dos 50 cenários de caixa, 41 passaram. Entre os nove que faltam está vender com a internet fora".
2. **Terça, Priscila, que conduz o projeto, no relatório:** "82% dos cenários concluídos; restam pontos de contingência".
3. **Quarta, Sandro, diretor de lojas, no corredor:** "mais de 80%, reta final".
4. **Quinta, a folha de Otília:** um círculo verde.

Ninguém mentiu. Cada frase é uma versão honesta e um pouco mais curta da anterior. Priscila trocou "sem internet" por "contingência" porque Sandro não gosta de detalhe. Sandro arredondou porque, em setembro, trouxe um problema e ouviu "eu quero solução". Otília viu verde e confirmou a data a mais um fornecedor.

Charalambos Iacovou, Ronald Thompson e H. Jeff Smith perguntaram a 561 gerentes de projetos como relatavam a situação a quem os dirigia. Enfeitar piorava a qualidade do relatório. E três coisas de quem **recebe** mexiam direto com o relato seletivo: o poder que tem, a confiança que inspira e a qualidade com que se comunica [@iacovou2009]. Lemos o resumo; é o que as pessoas dizem de si, em questionário. A pergunta útil deixa de ser "quem enfeitou?" e vira "o que aconteceu com quem trouxe a última má notícia?".

O silêncio também não é uma lei da natureza. Em um experimento de laboratório, ChongWoo Park, Ghiyoung Im e Mark Keil viram a disposição de contar mudar conforme de quem era a falha e quanta pressa havia. Quando a culpa era de um fornecedor de fora, que não conseguiria esconder tudo, contar podia ficar **mais** provável [@park2008]. Também lemos o resumo. A consequência é incômoda: se a má notícia só anda depressa quando a culpa é dos outros, a sua empresa vai saber primeiro dos erros alheios.

### A pergunta que abriu a data
Priscila pede vinte minutos a Otília, com Sandro junto e avisado do assunto. Leva uma folha.

**Priscila:** "Hoje, se a internet de uma loja cair, o caixa novo para. Com as 64 lojas trocadas, uma tarde ruim de dezembro, a 95 mil por loja, custa 6 milhões em vendas. Com seis lojas, 570 mil."

**Otília:** "Eu dei a minha palavra, em um palco."

**Priscila:** "O que a senhora prometeu que eles não podem perder: a data, as 64 lojas ou o cupom no Natal?"

A presidente demora. "O cupom no Natal. Foi por isso que aplaudiram."

A pergunta partiu a promessa em três, e só uma era cara. A proposta: seis lojas em 1º de novembro, escolhidas nas cidades dos maiores fornecedores; as outras 58 em 12 de janeiro; no Natal, o cupom funciona nas 58 por digitação do código no caixa antigo.

Isso custa. Os fornecedores pagariam 420 mil pela campanha completa e descontam a parte das 58 lojas, 381 mil. Manter dois tipos de caixa por dez semanas sai por mais 180 mil. São 561 mil para comprar o direito de falhar pequeno, e talvez nada falhasse. Digitar código cria fila em dezembro, e quem ouve a reclamação é a pessoa do caixa. Otília terá de ligar para cinco fornecedores, ela mesma, antes que saibam por outros. A alternativa, ir com as 64 e uma equipe de prontidão em cada região, também é defensável, desde que alguém escreva quanto se aceita perder em uma tarde.

::: exercicio Desfaça os arredondamentos
Reescreva a folha de quinta-feira para Otília, em até cinco linhas, sem círculo colorido. Depois escreva a pergunta que ela deveria fazer toda semana a quem lhe traz verde.
:::
::: solucao
Uma versão: "Decisão até sexta: manter ou não as 64 lojas em 1º de novembro. Passaram 41 de 50 cenários. O que falta e mais importa: vender com a internet fora, que hoje para o caixa. Consertar e testar leva de quatro a seis semanas. Recomendo seis lojas em novembro e 58 em janeiro, com perda de 561 mil."

A pergunta: "o que ainda não funciona, e quem me contaria se piorasse?".

**Correção, de 0 a 5.** Começa pela decisão e pela data dela (1). Diz o que falta com o efeito na loja, e não com o nome técnico (2). Traz prazo em faixa e o preço da recomendação (1). A pergunta pede o que falta, e não a porcentagem (1). Folha que troca o verde por amarelo e não diz por quê vale zero.
:::

**Um degrau acima.** Uma principal procura a frase original de cada verde e a cola, sem resumir, na folha de quem decide. Otília pode mandar que "tragam os problemas mais cedo", e nada mudará. O que ela causou foi outra coisa: prometeu em público antes de perguntar em particular, e respondeu à primeira má notícia pedindo solução. Quem estava embaixo aprendeu depressa. O verde da quinta-feira foi feito por quatro pessoas, e a primeira delas estava no palco.

## Quando o domingo dá certo
Se a troca única fosse sempre um erro, estes casos não existiriam.

### Banco da Inglaterra, abril de 2025
O sistema que liquida pagamentos entre bancos no Reino Unido movimenta cerca de 790 bilhões de libras por dia. O antigo e o novo **não podiam operar ao mesmo tempo**: o dinheiro de um banco não pode existir em dois livros. O órgão nacional de auditoria chama a estreia pelo nome, *big bang*, e a classifica como parte de alto risco [@nao2025, p. 5 e 17].

Funcionou. O novo entrou no ar em 28 de abril de 2025. O caminho até lá, segundo a auditoria:

- **Separou as mudanças.** O formato novo das mensagens entrou em junho de 2023, com o sistema velho ainda de pé. A troca do sistema veio quase dois anos depois. O programa foi desenhado em estados de transição, cada um capaz de funcionar sozinho se o seguinte não viesse [@nao2025, p. 6 e 40].
- **Adiou sem vergonha.** Foram quatro replanejamentos e cerca de 18 meses de atraso [@nao2025, p. 8].
- **Ensaiou com quem usa.** Os ensaios gerais testaram funções, procedimentos e planos de contingência com os bancos participantes [@nao2025, p. 42].
- **Pôs a decisão perto de quem sabia.** A palavra final ficou com a responsável pelo programa e a direção técnica, dentro de critérios escritos e conferidos por gente de fora [@nao2025, p. 7 e 26].

Custou 431 milhões de libras, 15% acima do orçamento aprovado [@nao2025, p. 8].

Há um ganho que raramente entra na comparação. Ter um plano para desmontar o antigo era um dos critérios de prontidão da estreia. A desmontagem começou em maio de 2025 e estava quase completa em setembro [@nao2025, p. 43]. A troca única não tem última milha. O antigo não sobrevive por esquecimento, porque ninguém mais pode usá-lo.

### Zona do euro, março de 2023
O sistema de grandes pagamentos do euro processava em média 2,2 trilhões de euros por dia [@ecbnota2023]. Todos os países mudaram no mesmo fim de semana, em uma migração que o Banco Central Europeu também chamou de *big bang*. A estreia tinha sido remarcada duas vezes, por um ano e depois por quatro meses [@ecb2023].

O roteiro da migração previa horários, conferência dos saldos por cada banco central e depois por cada participante, e testes com valores mínimos. Tudo saiu conforme o roteiro. No primeiro dia passaram cerca de 400 mil operações, o volume normal. O fechamento atrasou, e o sistema só reabriu para a noite às 23h10 [@ecb2023]. Um sucesso visto de perto também tem problemas; estavam previstos o tempo e as pessoas para eles.

### Brasil, 1º de julho de 1994
Quem viveu a chegada do real participou de uma troca única com o país inteiro dentro. A lei fixou o dia. A partir dele, o cruzeiro real deixava de ser a moeda [@lei8880, art. 3º].

Olhe o que veio antes. De 1º de março a 30 de junho circulou a **URV**, uma unidade de conta sem cédula. Preços podiam aparecer nela, muitos contratos passaram a ser escritos nela, e o pagamento continuava em cruzeiros reais, com uma paridade publicada a cada dia [@lei8880, arts. 1º, 4º, 7º, 8º e 10]. Por quatro meses, o país aprendeu a pensar na moeda nova usando a velha. No dia da troca, um real valia uma URV, e o nome mudou.

Em termos de sistema: o **formato** migrou aos poucos, com um tradutor diário, e só o **meio de pagamento** virou em um dia. Até essa virada teve uma ponta de convivência, porque as notas antigas continuaram valendo, por uma paridade fixa, até serem recolhidas [@lei8880, art. 3º]. A logística começou em abril. Uma reportagem de aniversário fala em cerca de 900 milhões de cédulas prontas para o primeiro dia [@correio2024]. O plano econômico tem críticos e defensores, e esta aula não o julga. Interessa a forma da troca.

### Suécia, 1967
Em 1967, a Suécia deixou de dirigir pela esquerda e passou para a direita. Uma troca gradual, com os caminhões primeiro e os carros depois, seria uma piada. O estado misturado mata.

Felix Roesel comparou os acidentes suecos com os de outros países europeus. Pelo método dele, dirigir pela direita reduziu o risco de morte, ferimento e acidente em cerca de 30%, e uma troca mais cedo teria poupado mais de 4 mil vidas entre 1953 e 1966 [@roesel2017]. Lemos o resumo. É um país só, com um grupo de comparação construído por estatística. O dado traz algo que os relatos de fracasso escondem: **esperar também tem vítimas**.

## O que muda entre os que caíram e os que pousaram
| Pergunta | TSB | Phoenix | Banco da Inglaterra | Euro |
|---|---|---|---|---|
| Por que de uma vez? | Custo, dificuldade, visão única do cliente | Data das demissões | Os dois não podem coexistir | Todos precisam do mesmo sistema |
| Quantas mudanças juntas? | Plataforma, centros de dados, fornecedor | Sistema, centro único, equipe nova | Formato separado do sistema | Formato, contas e plataforma |
| O prazo cedeu? | Só até uma data já anunciada | Uma vez, por poucos meses | Quatro vezes | Duas vezes |
| O teste imitou o dia real? | Não: metade dos centros de dados | Reduzido; piloto cancelado | Ensaios gerais com participantes | Conexões e valores mínimos |
| Quem usa? | 5,2 milhões de pessoas | 290 mil pessoas | Instituições financeiras | Bancos e bancos centrais |
| E se falhar? | Sem volta e sem plano para o tamanho | Sem pessoas para voltar | Contingência ensaiada | Roteiro com folga |

A linha da data merece uma explicação. No caso canadense, a estreia estava prevista para outubro e dezembro de 2015 e foi para fevereiro e abril [@senado2018, p. 16]. A tabela é leitura desta aula sobre fontes diferentes.

Três diferenças se repetem. Quem pousou **mudou uma coisa por vez antes do dia**, para que a noite trocasse só o que não dava para dividir. Quem pousou **podia dizer "ainda não"**, e disse. E quem pousou tinha do outro lado **gente treinada, avisada e com obrigação de se preparar**, e não o público.

A terceira incomoda, porque é a que menos se copia. Os casos de sucesso são sistemas entre instituições. O participante ensaia, lê o manual e tem uma mesa de operações. Quem tem conta de água não tem nada disso.

::: limite Quatro casos não fazem uma lei
Escolhemos os casos depois de saber o final. Os dois sucessos têm relatório porque são importantes, e os dois fracassos porque doeram. Não sabemos quantas trocas únicas de porte médio deram certo sem que ninguém escrevesse. A tabela serve para gerar perguntas. Não serve para calcular a chance da sua.
:::

## Dezessete hospitais em um único dia
Para sair dos casos escolhidos, é preciso um conjunto. Michael Barnett, Ateev Mehrotra e Anupam Jena olharam para hospitais dos Estados Unidos que ligaram um prontuário eletrônico novo **em um só dia**. Acharam 17, com data verificável entre 2011 e meados de 2012, e compararam as internações dos 90 dias antes e depois com as de 399 hospitais das mesmas regiões. A hipótese era de que as mortes subiriam [@barnett2016].

Não acharam mudança significativa em mortes em 30 dias, em reinternações nem em eventos de segurança [@barnett2016]. É a melhor evidência que encontramos a favor da troca em um dia.

Agora leia o intervalo. A mortalidade ajustada mudou 0,43 ponto percentual, com intervalo de 95% entre **−0,11 e +0,99** [@barnett2016]. Os dados são compatíveis com uma pequena melhora. São compatíveis também com quase um ponto a mais, sobre uma base de 7%. Nas 26.453 internações do período posterior, o limite de cima representaria cerca de 260 mortes; o valor central, 114. "Não achamos efeito" e "não há efeito" são frases diferentes.

Os próprios autores acrescentam três cuidados. A maior parte dos hospitais candidatos não tinha data única, porque parecia ter implantado aos poucos, e ficou fora. O resultado pode refletir um esforço caro para compensar a perturbação. E um hospital sozinho não informa nada: dois quaisquer dos 17 levariam a conclusões opostas [@barnett2016]. Esse último aviso vale para esta aula inteira.

Do outro lado do mar, dividir não salvou. Morten Hertzum, Gunnar Ellingsen e Åsa Cajander analisaram documentos sobre a implantação de um grande prontuário na Dinamarca e na Finlândia. Cinco e três anos depois da primeira estreia, a situação continuava difícil, e 32% de quem usava na Dinamarca seguia insatisfeito ou muito insatisfeito [@hertzum2022]. O dano ali não vem da noite. Vem do sistema, e nenhuma forma de ligar conserta um sistema que atrapalha o trabalho.

## O que dizem os grandes conjuntos de projetos
### Tamanho assusta menos do que a cauda
Bent Flyvbjerg e colegas reuniram 5.392 projetos de tecnologia terminados entre 2002 e 2014. A mediana não estourou: custou o que se previa. A média custou 1,8 vez. O pior, 280 vezes [@flyvbjerg2022, p. 609 e 616]. Entre os dois números mora a lição: quase tudo corre razoavelmente, e um pedaço pequeno explode.

O tamanho do projeto muda isso? Quando separaram a amostra por tamanho, as caudas ficaram parecidas, sem diferença significativa [@flyvbjerg2022, p. 620]. Isso contraria a frase "projeto pequeno não estoura". O estouro relativo mais extremo foi de um trabalho orçado em 1.500 dólares [@flyvbjerg2022, p. 616].

A explicação proposta é a **interdependência**. Quando as partes estão soltas, o problema fica em uma. Quando estão ligadas, um problema puxa outro [@flyvbjerg2022, p. 614]. O modelo da parte "Preveja" diz a mesma coisa com outra matemática.

Dois limites. Projetos cancelados não entraram, e quem abriu os dados foram 29 de 367 empresas procuradas, mais o governo dos Estados Unidos [@flyvbjerg2022, p. 615]. E o estudo mede custo. Não diz quem trocou de uma vez.

### Entregar aos poucos ajuda mais os grandes
Magne Jørgensen perguntou a participantes de um seminário na Noruega sobre o último projeto de cada um. Foram 101 respostas completas. Nos projetos pequenos, os ágeis tiveram resultado aceitável em 72% dos casos e os não ágeis em 60%. Nos médios e grandes, os ágeis ficaram com 46% e 67%. Os não ágeis, com **zero** [@jorgensen2018, p. 7-8 do PDF].

Zero de quantos? De nove. O autor avisa: amostra por conveniência, percepção em vez de medida, poucas observações para testar significância, e talvez as equipes mais competentes escolham os métodos ágeis [@jorgensen2018, p. 5-7 do PDF]. Trate como pista de que o tamanho piora quem só aprende no fim.

### No Brasil, a maioria foi de uma vez
Souza e Zwicker receberam respostas de 53 empresas brasileiras que implantavam o mesmo pacote de gestão, em 2001. Esperavam poucas trocas únicas. Acharam **71%** [@souza2003, p. 18-19].

```svg alt="Barras: 71 por cento das empresas ligaram de uma vez, 15 por cento em small-bang, 8 por cento em fases e 6 por cento de outro jeito. Abaixo, 11,9 meses para quem foi de uma vez e 27,3 para os demais" legenda="Em cima, como 53 empresas ligaram o sistema. Embaixo, quanto demoraram. O segundo quadro não compara iguais: quem dividiu era maior. Elaboração desta aula com os dados de Souza e Zwicker."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><text x="20" y="28" font-size="15" fill="#a9b7c6" text-anchor="start">53 empresas no Brasil, 2001</text><text x="114" y="61" font-size="15" fill="#facc15" text-anchor="end">de uma vez</text><rect x="124" y="42" width="213" height="26" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="345" y="61" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">71%</text><text x="114" y="95" font-size="15" fill="#6aaeff" text-anchor="end">small-bang</text><rect x="124" y="76" width="45" height="26" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="177" y="95" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">15%</text><text x="114" y="129" font-size="15" fill="#34d399" text-anchor="end">em fases</text><rect x="124" y="110" width="24" height="26" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="156" y="129" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">8%</text><text x="114" y="163" font-size="15" fill="#a9b7c6" text-anchor="end">outros</text><rect x="124" y="144" width="18" height="26" rx="4" fill="#232b36" stroke="#a9b7c6" stroke-width="2"/><text x="150" y="163" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">6%</text><path d="M20 190H380" stroke="#2b3644" stroke-width="2"/><text x="20" y="214" font-size="15" fill="#a9b7c6" text-anchor="start">meses até ligar, em média</text><text x="114" y="245" font-size="15" fill="#facc15" text-anchor="end">de uma vez</text><rect x="124" y="226" width="90" height="26" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="222.44" y="245" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">11,9</text><text x="114" y="279" font-size="15" fill="#6aaeff" text-anchor="end">os demais</text><rect x="124" y="260" width="207" height="26" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="339.48" y="279" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">27,3</text></svg>
```

Quem foi de uma vez levou em média 11,9 meses para implantar. Quem dividiu, 27,3 [@souza2003, p. 22]. É mais que o dobro. Antes de levar o número à diretoria, veja quem está em cada grupo. Abaixo de 150 usuários, quase todas foram de uma vez, com uma exceção. O grupo que dividiu era maior em usuários [@souza2003, p. 23 e 25]. Parte da diferença de prazo é diferença de tamanho.

O estudo tem duas ausências importantes. Não pergunta se deu certo. E só as empresas de troca única responderam sobre o tempo de estabilização, uns dois meses na média depois de retirar quatro casos bem mais demorados, de 26 a 40 semanas [@souza2003, p. 22]. A resposta honesta à pergunta "o que funciona melhor?" é que esta pesquisa não a fez.

::: limite O que não encontramos
Procuramos um conjunto grande de trocas de sistema em que alguém tivesse registrado o modo da troca (única, piloto, ondas) e o resultado, com ajuste por tamanho. Não encontramos nesta busca. A frase "a maioria das trocas únicas falha", repetida em apresentações, não apareceu com amostra e método em nenhuma das fontes que abrimos. Também não apareceu o contrário.
:::

## O sucesso que o próprio autor não recomenda
Stefan Strobl, na tese de doutorado em Viena, conta a troca do sistema de uma universidade. O núcleo entrou inteiro no começo do ano letivo, a única data possível. Se atrasasse, esperaria mais um ano. Deu certo [@strobl2019, p. 74 e 77].

E ele escreve que a escolha é difícil de defender. O corte não podia ser testado, porque ninguém consegue encenar o primeiro dia de aula da universidade inteira. Quando o sucesso é medido por ter sobrevivido, diz ele, isso já é um sinal. A alternativa teria sido adiar um ano e escrever os dados principais de volta no antigo, o que daria um caminho de retorno. Com um risco próprio: metade da universidade ficar em cada sistema para sempre [@strobl2019, p. 78].

Guarde esse gesto. **Um bom resultado não prova uma boa decisão.** Quem ganhou uma aposta ruim costuma repeti-la.

## Culpar a noite é cômodo
Depois de uma queda, a explicação "foi porque trocaram tudo de uma vez" encerra a conversa. Paul Beynon-Davies estudou uma das falhas mais citadas da área, a do sistema de despacho de ambulâncias de Londres. A conclusão dele vai contra a pressa: a falha tem muitas faces, e olhar só para a tecnologia limita o que se aprende [@beynon1999].

Os casos desta parte confirmam o aviso. No TSB, o modo da troca aparece ao lado de teste reduzido, fornecedor mal conhecido e plano de crise curto. No Phoenix, ao lado da saída dos especialistas. Se os dois tivessem ido em ondas longas com as mesmas pessoas e os mesmos incentivos, talvez tivessem caído mais devagar. O tamanho da troca **amplifica** o que já existe. Quem corrige só o tamanho leva os outros problemas para a próxima onda.

## Quem paga pela noite
Os relatórios falam em operações e reclamações. O do Senado canadense traz também duas histórias. Uma pessoa afastada por acidente teve o salário interrompido, voltou ao trabalho e ficou dois meses sem receber. Outra passou quinze meses consertando o próprio pagamento depois do nascimento de um filho [@senado2018, p. 18].

Elas não estavam em nenhum comitê. A decisão de concentrar o risco em um instante é tomada por quem tem salário garantido naquele instante. Isso não a torna errada. Exige que três coisas entrem na folha: quem sente primeiro, quem tem menos margem para esperar o conserto, e o que essa pessoa recebe **no mesmo dia**, sem precisar provar nada. Um adiantamento automático custa pouco e cabe no plano. Depois da troca, ele vira remendo.

# agora
## Uma folha para decidir o tamanho da troca
Esta folha cabe em uma página e serve antes de qualquer cronograma. A coluna da direita está preenchida com a Nascente; os valores são inventados.

| Pergunta | Resposta da Nascente |
|---|---|
| 1. O estado misturado é habitável? | Sim: uma cidade pode ter dois bairros em sistemas diferentes |
| 2. Quantas conversas atravessam o corte? | 6, se a leitura for primeiro; 19, se for a tarifa |
| 3. O que vai mudar junto e poderia mudar antes? | O formato da conta. Sai do projeto e vai em março |
| 4. Que defeito atinge todo mundo de uma vez? | Conversão da tarifa; envio de cobrança; senha de atendimento |
| 5. Em quantos dias ele seria percebido, e por quem? | 40 dias, por quem reclama; 3 dias, com 200 contas conferidas à mão |
| 6. Até quando dá para voltar? | Até a primeira conta emitida |
| 7. Quem pode dizer "ainda não", e o que perde se disser? | Nádia. Não perde nada; o bônus de Tobias não depende da data |
| 8. Se der errado, o que a pessoa recebe no mesmo dia? | Suspensão de multa e corte por 60 dias, automática |

A resposta 5 é a que mais rende. Conferir 200 contas à mão leva a percepção de 40 dias para 3, e isso vale para ondas e para domingo. **Antes de escolher o caminho, encurte o tempo de ver.**

### Quando recomendar a troca única
Recomende sem constrangimento quando a maior parte destas linhas for verdadeira:

- os dois sistemas não podem dizer coisas diferentes ao mesmo tempo, nem por um dia;
- o sistema é pequeno, ou para uma noite sem prejuízo sério;
- o que podia mudar antes já mudou, e a noite troca uma coisa só;
- existe volta até um momento conhecido, e o defeito grave aparece antes dele;
- quem usa é pouco, treinado e avisado;
- a data pode ceder, e já cedeu alguma vez.

### Quando recusar, mesmo com data marcada
Recuse quando o motivo principal for o calendário de um contrato, quando o ensaio completo tiver sido trocado por um parcial, ou quando ninguém conseguir escrever o que aconteceria no pior dia. A frase para a reunião: "eu apoio a troca única com um ensaio completo e uma sexta-feira em que podemos desistir. Sem essas duas coisas, eu não apoio".

### Como dizer "ainda não" sem travar a sala
Sexta-feira, 17 h, reunião de decisão da Nascente. As pessoas são fictícias.

**Tobias:** "Está tudo verde. Podemos ir?"

**Nádia:** "Dos nove critérios, oito passaram. Falta o da carga: testamos com 60% do volume de segunda-feira."

**Tobias:** "Sessenta passou com folga. Cem passa."

**Nádia:** "Pode ser. Hoje eu não sei, e o combinado era saber. O que perdemos se formos em 14 dias?"

**Wagner:** "Quarenta e cinco mil por mês do antigo. Uns 21 mil."

**Nádia:** "E ganhamos o teste que falta e a chance de voltar com calma. Proponho adiar. Se vocês decidirem ir, eu registro que fomos com um critério aberto e quem decidiu."

Três coisas fizeram a frase caber. O critério estava escrito antes, e ninguém precisou discutir se ele era justo. O adiamento tinha preço, e o preço era pequeno. E ela ofereceu um registro, sem ameaça: quem decide seguir com um critério aberto assina a decisão.

## Na segunda-feira, em trinta minutos
1. Pegue o plano de uma troca que já foi aprovada.
2. Procure a frase "é possível voltar". Escreva ao lado até que dia e quem já voltou uma vez.
3. Conte as fases. Depois meça os dias entre elas e compare com o tempo que um defeito leva para ser visto.
4. Faça a pergunta 7 em voz alta.

## Exercícios
::: exercicio 1. Partes melhores
A equipe da Nascente melhora cada parte de 97% para 99%. Qual é a chance de noite limpa com 40 partes? Quantas falhas são esperadas?
:::
::: solucao
$0{,}99^{40} = 0{,}67$. As falhas esperadas caem de 1,2 para $40 \times 0{,}01 = 0{,}4$. Repare que um terço das noites ainda tem falha. Melhorar as partes ajuda muito e não dispensa o plano para a noite ruim.
:::

::: exercicio 2. Fases coladas
Um plano tem cinco ondas de 20%, uma a cada 7 dias. Um defeito sistêmico leva 18 dias para ser visto. Quanto da base é exposto? Qual intervalo mínimo mantém a exposição em 20%?
:::
::: solucao
As ondas começam nos dias 0, 7, 14, 21 e 28. Antes do dia 18 começaram três: exposição de 60%. Para que só a primeira conte, a segunda precisa começar no dia 18 ou depois. O plano passa de 28 para 72 dias. Outra saída é encurtar a percepção para menos de 7 dias, e ela costuma ser mais barata que esperar.
:::

::: exercicio 3. Três ensaios
Tobias diz: "fizemos três ensaios sem falha, o risco é menor que 5%". Corrija a frase e proponha outra.
:::
::: solucao
Três ensaios limpos são compatíveis, no nível de 95%, com risco de até $1 - 0{,}05^{1/3} = 63\%$. Para afirmar menos de 5%, seriam necessários 59 ensaios independentes e iguais à noite real. Uma frase defensável: "os três ensaios acharam e corrigimos 11 defeitos, o último não achou nenhum, e se algo escapar voltamos até as 6 h". Ela troca uma prova que não existe por três fatos verificáveis.
:::

::: exercicio 4. Uma peça no meio
No teorema das conversas, suponha que uma peça central receba todas as conversas, e que cada parte fale só com ela. Quantos tradutores são necessários no pior momento? O que essa solução custa?
:::
::: solucao
Cada parte tem uma só conversa, com a peça central. Se a peça fala as duas línguas, bastaria um tradutor por parte antiga, no máximo $n$, em vez de $n^2/4$. Com 40 partes, 40 em vez de 400. O preço é que tudo passa por um ponto, que precisa de capacidade, de cuidado e de um dia de retirada. É o assunto da aula sobre a fachada, em [aula:fachada].
:::

::: exercicio 5. Quando a dependência ajuda e quando atrapalha
Duas empresas têm 40 partes com 97% cada. Na empresa A, as falhas são independentes. Na B, dependem muito da mesma causa. Se 1 a 4 falhas custam 100 e 5 ou mais custam 5.000, qual está em situação pior? Use a tabela da parte "Preveja".
:::
::: solucao
Na A: limpa 30%, 5 ou mais 0,7%, de 1 a 4 os outros 69,3%. Custo esperado: $0{,}693 \times 100 + 0{,}007 \times 5.000 = 104$. Na B, dependência forte: limpa 77%, 5 ou mais 8,5%, de 1 a 4 os outros 14,5%. Custo: $0{,}145 \times 100 + 0{,}085 \times 5.000 = 440$. A empresa com mais noites limpas espera um prejuízo quatro vezes maior. Quem mede só a frequência de noites limpas escolheria a B.
:::

::: exercicio 6. Leia o intervalo dos hospitais
Uma diretora lê o estudo dos 17 hospitais e escreve: "está provado que ligar em um dia é seguro". Aponte dois erros e reescreva.
:::
::: solucao
Primeiro erro: ausência de diferença significativa não é prova de ausência. O intervalo vai de −0,11 a +0,99 ponto, e o limite de cima seria grave. Segundo: o estudo comparou antes e depois em hospitais que ligaram em um dia; não comparou "um dia" com "aos poucos". Versão correta: "em 17 hospitais dos Estados Unidos que ligaram em um só dia, não se viu aumento claro de mortes em 90 dias; os dados não excluem um aumento de até cerca de um ponto, e não dizem se ligar aos poucos seria melhor".
:::

::: exercicio 7. Prove o limite do piloto
Um defeito só aparece quando mais de $L$ pessoas usam o sistema ao mesmo tempo. As ondas somam frações $w_1, w_1+w_2, \dots$ de uma base de $N$ pessoas. Mostre que ondas menores que $L/N$, no acumulado, não o revelam, e proponha um teste.
:::
::: solucao
Depois da onda $j$, o uso é no máximo $N(w_1+\dots+w_j)$. Se esse valor for menor que $L$, a condição do defeito não ocorre, e nenhuma observação daquela fase pode mostrá-lo. O defeito aparece na primeira onda em que o acumulado passa de $L/N$, que costuma ser a maior. O remédio é gerar carga artificial **acima** do acumulado seguinte antes de cada onda, no ambiente com a mesma configuração do real. Foi essa a parte que faltou no TSB: a carga existiu, e a configuração não era a mesma.
:::

## Um caso com mais de uma resposta defensável
::: exercicio 8. Questão de qualificação: a folha da Prefeitura de Serra Alta
Serra Alta é fictícia. A prefeitura vai trocar o sistema que paga 9.400 servidores, entre professoras, equipes de saúde e aposentados.

**Os fatos.** O contrato do sistema antigo acaba em 31 de dezembro e pode ser prorrogado por seis meses, a 210 mil por mês, três vezes o preço atual. O fornecedor do novo propõe a virada única em 1º de dezembro, para pegar o 13º salário "já no sistema certo". A lei local tem 312 regras de pagamento; 41 só aparecem em dezembro. Em dois ensaios com a folha de agosto, a diferença entre os sistemas foi de 2,1% e depois de 0,6% dos contracheques. A equipe antiga tem cinco pessoas, e três já aceitaram outro cargo a partir de janeiro. O sindicato pede para começar pela Câmara, que tem 180 servidores com regras simples.

**As pessoas.** A secretária de finanças quer a virada em dezembro, por causa do contrato. O responsável pela folha prefere abril. Uma vereadora lembra que, na última troca, aposentados ficaram três semanas sem receber.

Escreva a recomendação em até uma página: tamanho da troca, data, volta, custo e o que faria você mudar de ideia.
:::
::: solucao
**O que os dados dizem.** 0,6% de 9.400 são cerca de 56 pessoas com contracheque errado, em um mês **comum**. Os ensaios usaram agosto, e 41 das 312 regras só existem em dezembro: 13% das regras nunca foram ensaiadas, e estreariam no mês de maior valor. O estado misturado é habitável, porque cada servidor é pago por um sistema só. A prorrogação completa custa $6 \times 210 = 1.260$ mil. A saída de três das cinco pessoas é o prazo verdadeiro: depois de janeiro, a volta existe no papel e não na prática.

**Uma resposta defensável.** Prorrogar por quatro meses, 840 mil, e pagar para reter duas das três pessoas até abril. Reprocessar no novo sistema dezembro do ano passado, com o 13º, antes de qualquer estreia. Começar em janeiro pela Câmara, em fevereiro uma secretaria com regras difíceis, e o resto em março e abril. A Câmara sozinha não serve como prova: regras simples escondem as 312.

**Outra resposta defensável.** Virada única em fevereiro, o mês com menos regras especiais, com dois ensaios completos sobre dezembro e janeiro reais, critério de no máximo 0,05% de diferença explicada e volta até o dia 20. Custa menos e evita pagar dois sistemas por meses. Exige que as cinco pessoas fiquem até o fim de fevereiro.

**Respostas que não passam.** Virar em dezembro porque o contrato acaba: põe a data do fornecedor acima do salário de 9.400 pessoas. Começar pela Câmara e ligar o resto trinta dias depois, sem dizer o que se espera ver. Prorrogar por seis meses sem reter ninguém: compra tempo e perde a volta.

**Critérios de correção.** Viu que agosto não ensaia dezembro? Transformou 0,6% em pessoas? Tratou a saída da equipe como o prazo da volta? Notou que o primeiro grupo é leve demais para ensinar? Deu critério, data e responsável? Escreveu o que a pessoa sem salário recebe naquele dia? Uma recomendação de troca única pode tirar nota máxima se responder às seis.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Entre trocas de sistema do setor público, o modo de entrada (única, piloto, ondas) está associado ao tempo até o funcionamento normal, depois de descontado o tamanho?

**Método.** Estudo documental. Reúna de 30 a 50 trocas descritas em relatórios de órgãos de controle de três países. Codifique as três dimensões desta aula, o número de pessoas, o intervalo entre fases e a existência de volta. Duas pessoas codificam em separado e medem a concordância antes de discutir.

**Dado.** Relatórios de tribunais de contas e auditorias nacionais. Para o desfecho, a data em que o órgão declarou situação normal.

**Ameaças à validade.** O viés maior é de seleção: auditoria procura o que deu errado. Compense buscando programas avaliados por regra, e não por denúncia. O modo de entrada também não é sorteado: sistemas difíceis de dividir tendem a trocar de uma vez. Por isso, o resultado será uma associação, e a parte mais útil pode ser a descrição dos intervalos entre fases, que quase ninguém publica.

# lembrar
## O que está firme e o que é aposta
**Demonstrado.** Com falhas independentes, a chance de noite limpa é $p^n$; com causa comum, ela sobe e a noite ruim piora. Ondas só protegem de um defeito que é visto antes da onda seguinte.

**Medido, com limites.** Mudanças grandes causam incidente mais que o dobro das vezes na amostra do regulador britânico. A cauda dos estouros é longa em projetos de todos os tamanhos. Em 17 hospitais que ligaram em um dia, não se viu aumento claro de mortes, e o intervalo é largo.

**Contado em casos.** Trocas únicas em sistemas entre instituições funcionaram depois de adiamentos e ensaios. Trocas com fases falharam quando ninguém leu a primeira.

**Aposta desta aula.** A dimensão da volta pesa mais que as outras duas. Os casos apontam nessa direção; nenhum estudo que abrimos a testou.

## O que ainda se discute
::: debate O ensaio pode substituir as ondas?
**Pode, em parte.** Um ensaio com dados reais e a configuração real encontra defeitos sistêmicos sem expor ninguém. Os dois bancos centrais apostaram nisso.

**Não pode.** O comportamento das pessoas não se ensaia. No TSB, foi a multidão que telefonou depois de não conseguir entrar que derrubou o segundo canal. Strobl diz o mesmo do primeiro dia de aula [@strobl2019, p. 78].

**O que decide.** Se o defeito temido vem da máquina, invista em ensaio. Se vem da reação das pessoas, só gente de verdade mostra, e ela precisa entrar em número pequeno.
:::

## Problemas em aberto
::: aberto Qual é o intervalo certo entre duas ondas?
O teorema pede um intervalo maior que o tempo de ver o defeito, e ninguém conhece esse tempo antes. **Como investigar:** em uma organização com muitas mudanças, medir os dias entre a entrada e o primeiro registro de cada defeito, por tipo. **Ameaça:** defeito que ninguém percebeu não está no registro.
:::

::: aberto Por que o sinal da primeira onda não para a segunda?
TSB e Phoenix tiveram avisos. **Como investigar:** comparar programas que pararam com programas que seguiram, olhando quem recebia a informação, o que perderia ao parar e se o critério estava escrito antes. **Ameaça:** quem parou a tempo deixa menos documentos.
:::

## O que faria esta aula mudar de conselho
Um conjunto de trocas comparáveis em que o modo único fosse melhor também para sistemas grandes, com público amplo e estado misturado habitável. Ou uma técnica de ensaio que reproduzisse a reação das pessoas. Ou um custo de convivência que caísse tanto que a segunda parte da conta deixasse de importar.

## Se você guardar quatro frases
1. Troca única concentra três coisas: a dúvida, o alcance e a volta. Pergunte por cada uma.
2. Fase sem tempo de leitura é troca única com mais reuniões.
3. Mude antes tudo o que puder mudar antes; deixe para a noite só o que não se divide.
4. Um bom resultado não prova uma boa decisão, e um mau resultado também não.
