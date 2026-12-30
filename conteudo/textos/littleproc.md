# ideia
## O quadro responde a três perguntas parecidas, e a divisão serve bem a uma delas
A aula [aula:little], do nível 14, demonstra por que a lei vale e o que ela exige de um serviço de computador. Aqui o assunto é outro: o que uma pessoa pode dizer a outra, com honestidade, a partir das contagens de um quadro. A dificuldade está na pergunta das famílias. "Quanto demora?" soa como uma pergunta só. São três.

1. **Quanto demorou para quem já saiu?** É uma pergunta sobre o passado. Responde-se com os pedidos terminados.
2. **Há quanto tempo estão aqui os que ainda esperam?** É uma pergunta sobre o presente. Responde-se com a idade do que está aberto.
3. **Quanto vai demorar o meu, que entra hoje?** É uma pergunta sobre o futuro. Ninguém tem esse dado; só dá para prever.

Com o quadro equilibrado por muito tempo, a primeira e a terceira têm a mesma média, e a divisão de 24,8 por 6 fala das duas. Fora do equilíbrio, as três respostas se separam, e você vai ver mais adiante um caso público em que a mesma instituição publica três tempos diferentes, todos corretos.

John Little, meio século depois do artigo que deu nome à lei, separou o passado do futuro com clareza: a igualdade é exata depois do fato, quando o registro já existe. Ela pertence ao negócio de medir, e não ao de prever. Quem quiser prever junta muitos períodos e usa estatística comum [@little2011, p. 538].

::: definicao As contagens de um quadro
Escolha um ponto de início e um ponto de fim para os itens. Observe um período de duração $T$.

- $L$ é a média, no tempo, da quantidade de itens iniciados e não terminados.
- $\theta$ é a **vazão**: itens terminados no período, divididos por $T$.
- $W_k$ é o tempo do item $k$, do início ao fim. A média entre os terminados é $\overline{W}$.
- $a_k$ é a **idade** de um item aberto: o tempo desde o início dele até agora.
:::

As definições acompanham as quatro medidas obrigatórias do guia de Kanban: trabalho em andamento, vazão, idade e tempo de ciclo. O guia avisa que início e fim são escolhas da equipe [@kanbanguide2025]. A diferença para a sala de servidores está no $\theta$. Lá, a chegada costuma vir de fora e é ela que se mede. Em um quadro, o que se conta com segurança é o que saiu.

John Little e Stephen Graves trataram dessa troca. Usar a saída no lugar da chegada é o costume da gestão de operações, e pede duas garantias que o supermercado do exemplo clássico tinha de graça. A primeira é a **conservação**: tudo o que entra termina e sai, e as duas taxas médias são iguais. A segunda é menos conhecida: a **idade média** do que está em andamento não pode estar crescendo nem diminuindo [@littlegraves2008, p. 92-94]. A secretaria do caso conferiu a primeira. A segunda ela não tinha como conferir, porque não guardava datas. O quanto isso custa tem fórmula, e ela aparece na parte em que os números rodam.

```svg alt="Uma linha vertical marca hoje. À esquerda, uma barra completa de pedido terminado. No meio, uma barra que começou antes e chega até hoje. À direita, uma barra tracejada que começa hoje." legenda="Cada barra é um pedido. A azul já terminou e tem duração conhecida. A amarela está aberta: só se conhece a idade. A rosa tracejada começa hoje: a duração é previsão. Perguntar quanto demora sem dizer qual das três mistura passado, presente e futuro."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><path d="M200 34V200" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 5"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">hoje</text><rect x="30" y="66" width="130" height="24" rx="5" fill="#6aaeff"/><text x="30" y="58" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">já saiu</text><text x="212" y="83" font-size="15" fill="#a9b7c6" text-anchor="start">duração conhecida</text><rect x="84" y="118" width="116" height="24" rx="5" fill="#facc15"/><text x="30" y="110" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">ainda aberto</text><text x="212" y="135" font-size="15" fill="#a9b7c6" text-anchor="start">só se conhece a idade</text><rect x="200" y="170" width="150" height="24" rx="5" fill="none" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="8 5"/><text x="212" y="162" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">entra hoje</text><text x="188" y="187" font-size="15" fill="#a9b7c6" text-anchor="end">previsão</text><text x="200" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">cada barra é um pedido</text></svg>
```

## A mesma conta foi descoberta em outras áreas, e cada uma trouxe um aviso
A divisão de um estoque por um fluxo é velha e aparece com muitos nomes. Os avisos que cada área escreveu ao lado dela são a parte útil.

| Área | O estoque | O fluxo | O tempo | O aviso |
|---|---|---|---|---|
| Epidemiologia | casos existentes | casos novos por ano | duração da doença | a população precisa estar em regime estável [@freeman1980] |
| Tribunais | processos pendentes | processos baixados no ano | tempo de giro | mostra o presente; a tendência está em outro índice [@castelliano2023, introdução] |
| Lista de espera para cirurgia | pessoas na lista | pessoas tratadas | espera média | fora do regime estável, não se passa de uma medida à outra [@dixon2009, p. 10-12] |
| Fábrica | peças em processo | peças prontas | tempo de atravessar | peças não podem se perder, e a idade não pode mudar [@littlegraves2008, p. 93-94] |

**Na epidemiologia**, Jonathan Freeman e George Hutchison escreveram em 1980 que, em uma população estável, dois dos três números entregam o terceiro. Acrescentaram uma ideia que serve a qualquer quadro: quem estuda os casos *existentes* e quem estuda os casos *novos* vê durações com distribuições diferentes, e a comparação entre dois tratamentos pode até trocar de sinal conforme a série escolhida [@freeman1980]. Trocando de assunto: duas equipes comparadas pelo que está aberto no quadro podem ficar em ordem inversa à da comparação pelo que terminaram.

**Nos tribunais**, a conta tem até sobrenome. Caio Castelliano e Tomas Guimaraes contam que o índice de estoque, pendentes divididos por resolvidos, também é chamado de índice Cappelletti-Clark, e que a comissão europeia para a eficiência da justiça o usa em mais de quarenta países, porque dados caso a caso são muito difíceis de obter [@castelliano2023, introdução e seção 1]. É a mesma razão da secretaria: usa-se a divisão porque faltam datas.

**Nas listas de cirurgia**, os economistas Huw Dixon e Luigi Siciliani demonstraram a igualdade período a período e registraram que ela é "intuitivamente esperada". O que interessava a eles vinha depois: a distribuição de quem está na lista e a de quem foi tratado são diferentes, e as metas públicas costumavam olhar para a primeira [@dixon2009, p. 10 e 14].

Nenhuma dessas áreas usa a conta como prova de que o serviço vai bem. Todas a usam como um substituto barato para um registro que não existe.

## Onde o relógio começa muda o número e muda de quem é a espera
Suponha que uma família peça a transferência na segunda-feira. A secretaria anota em um caderno, e na outra segunda alguém passa o pedido para o quadro. O cartão fica quatro semanas ali. A secretaria dirá quatro. A família dirá cinco. Os dois números obedecem à lei, cada um com a sua fronteira.

::: teorema Fronteiras que se encaixam
Se todo item passa por uma espera externa e depois pelo quadro, e se as médias existem, então, com a mesma vazão $\theta$ nas duas partes,
$$ \frac{L_{\text{fora}} + L_{\text{quadro}}}{\theta} = \frac{L_{\text{fora}}}{\theta} + \frac{L_{\text{quadro}}}{\theta} = W_{\text{fora}} + W_{\text{quadro}} $$
:::
::: demonstracao
A quantidade de itens na união das duas partes é, em cada instante, a soma das quantidades. A média no tempo de uma soma é a soma das médias. Como todo item atravessa as duas partes, a vazão que sai de uma é a que entra na outra e, em regime estável, é a mesma. Aplique a lei a cada parte e à união. $\blacksquare$
:::

A prova é curta e tem uma consequência política. Uma equipe pode reduzir $W_{\text{quadro}}$ pela metade segurando os pedidos no caderno. A soma não muda, e o painel melhora. Por isso vale perguntar, diante de qualquer prazo médio publicado: **o relógio começa quando a pessoa pede ou quando a equipe aceita?**

O guia de Kanban permite mais de um ponto de início e de fim [@kanbanguide2025]. A sugestão desta aula é medir os dois. O interno ajuda a equipe a melhorar. O externo é o que se diz a quem espera.

::: limite O que a conta não separa
A divisão dá um tempo de permanência. Ela não diz quanto dele foi trabalho e quanto foi espera, nem se a espera era necessária. Para isso é preciso acompanhar pedidos do começo ao fim, assunto de [aula:vsm]. Também não diz o que acontece se a equipe abrir menos itens de uma vez: a aula [aula:wip] trata desse efeito.
:::

# imagine
## O viveiro acerta porque alguém decidiu replantar
**Onde acerta.** Trinta mudas, cinco por semana, seis semanas. Os dois números se veem da porta, e ninguém precisou de etiqueta.

**Onde engana.** No viveiro, uma muda só entra quando outra sai. O equilíbrio foi construído pelo dono. Em uma secretaria, quem decide a entrada são as famílias, e o equilíbrio é um acaso que precisa ser conferido toda semana.

**O que esconde.** Imagine que três das trinta mudas sejam de uma espécie que ninguém compra. Elas ficam no canteiro por anos. O viveiro continua com trinta, continua vendendo cinco por semana, e a conta continua dando seis. Para as mudas que giram, o tempo é menor: 27 divididas por 5, ou 5,4 semanas. Para as três esquecidas, o tempo não tem fim à vista. A média de seis não descreve nenhuma delas. Little e Graves contam história parecida, com bonecas de uma loja, e a conclusão é a mesma: olhe a idade do que está parado, e não só a quantidade [@littlegraves2008, p. 94-95].

# preveja
## Gente muito instruída erra o balanço entre o que entra e o que sai
A resposta certa da previsão era 4 semanas, e o passo que dá direito a ela é a comparação das entradas com as saídas. Esse passo parece banal. A pesquisa mostra que ele falha muito.

Matthew Cronin, Cleotilde Gonzalez e John Sterman mostraram a 173 estudantes de pós-graduação do MIT um gráfico com as pessoas que entravam e saíam de uma loja a cada minuto. A maioria tinha formação técnica, e todos tinham estudado cálculo. Quase todos leram bem o gráfico: 96% acharam o minuto de maior entrada e 95%, o de maior saída. Quando a pergunta foi em que minuto havia **mais gente dentro**, 44% acertaram. Para o minuto com menos gente, 31% [@cronin2009, experimento de base e tabela 1].

O erro tem padrão. Cerca de 29% responderam que a loja está mais cheia quando a *diferença* entre entrada e saída é maior. Os autores chamam isso de heurística da correlação: supor que o estoque tem a mesma forma do fluxo [@cronin2009, experimento de base]. A loja continua enchendo enquanto entra mais gente do que sai, mesmo que a diferença esteja encolhendo. O máximo acontece no instante em que as duas curvas se cruzam.

Os autores tentaram ajudar. Usaram menos pontos, trocaram o gráfico por tabela e por texto, mudaram a loja para uma banheira e para carros. O desempenho continuou baixo [@cronin2009, experimentos 1 e 2]. Para eles, a causa não é falta de atenção nem dificuldade com gráficos.

::: exemplo O mesmo erro em uma reunião de segunda-feira
"Na semana passada entraram 9 e nesta entraram 7. A fila está diminuindo." Com 6 saídas por semana, a fila cresceu 3 e depois cresceu 1. O que diminuiu foi a velocidade do crescimento. A frase correta é: "a fila ainda cresce, mais devagar".
:::

::: limite Até onde vai esse estudo
São tarefas de papel, com estudantes de universidades de elite e sem prêmio alto pelo acerto. O estudo mostra que instrução não protege do erro. Ele não mede com que frequência equipes erram com o próprio quadro na parede.
:::

## A intuição sobre a fila também falha em escala nacional
Prever que mais saída encolhe a fila parece seguro. Michael Goldacre, Anthony Lee e Bernard Don testaram a ideia nas listas de internação de hospitais ingleses e publicaram o resultado em 1987. Não acharam a relação simples que esperavam. Quando as internações da lista aumentavam, o tamanho da lista tendia até a aumentar também. Entre as explicações que consideram, uma é provável, segundo eles: a capacidade de atender faz pacientes e médicos transformarem em pedido uma necessidade que antes ficava calada [@goldacre1987].

Oito anos depois, John Newton e colegas repetiram a pergunta com dados nacionais de 1987 a 1994 e separaram os dois fluxos. As internações andavam junto com as novas inscrições, com correlação de 0,84. Descontado o efeito das inscrições, mais internação vinha, sim, com lista menor: correlação de −0,62. A conclusão do estudo diz que internar mais melhorou o tempo de espera e não reduziu o tamanho da lista, porque as inscrições subiam ao mesmo tempo [@newton1995].

Os dois estudos juntos ensinam a prever melhor. A pergunta "se terminarmos mais, a fila cai?" está incompleta. Falta: **"o que acontece com a entrada quando as pessoas percebem que estamos terminando mais?"**

## O que a memória da equipe oferece no lugar da conta
No caso da aula, Marta disse dez semanas e Edson, duas. Cada um respondeu com o último pedido marcante. A leitura desta aula é que os dois responderam a uma pergunta diferente da que foi feita: qual caso vem à cabeça, e não qual é o tempo típico. Não procuramos aqui um estudo que meça esse erro em equipes de atendimento.

O registro tem o defeito oposto. O tempo de um pedido isolado carrega pouca informação sobre o próximo. John Flournoy e colegas analisaram mais de 55 mil observações mensais de tempo de ciclo, em 216 organizações de software, e concluíram que qualquer observação sozinha é um sinal fraco do desempenho típico, de tanto que o tempo varia entre pessoas e na mesma pessoa [@flournoy2025, resumo]. O caso de dez semanas da Marta aconteceu. Ele só não serve de previsão para quem chega.

# rodar
## O que a divisão cobra de quem termina
Ravi dividiu a média de abertos pelas saídas. A aula do nível 14 demonstra uma versão com sobras calculada sobre quem *chega*. Em um quadro, o que se tem à mão é quem *sai*. A sobra também muda de forma, e ganha um significado que ajuda a gerir.

::: teorema Lei de Little para um quadro que nunca esvazia
Em um período de duração $T$, terminam $n$ itens. Seja $\overline{W}$ a média do tempo completo deles, contado desde o início verdadeiro, mesmo que anterior ao período. Seja $A_0$ a soma das idades dos itens abertos no começo, e $A_T$ a soma das idades dos abertos no fim. Então
$$ \frac{L}{\theta} = \overline{W} + \frac{A_T - A_0}{n} $$
:::
::: demonstracao
Cada item presente no período envelhece um dia por dia enquanto está aberto. O tempo que o item passa dentro do período é, portanto, a idade que ele tinha ao sair da observação menos a idade que tinha ao entrar nela.

Para um item terminado, a idade final é $W_k$. Para um item ainda aberto, é a idade dele em $T$. A idade inicial é zero para quem começou durante o período. Somando todos os itens, o tempo total passado no quadro é
$$ \int_0^T N(t)\,dt = \sum_{\text{terminados}} W_k + A_T - A_0 $$
O lado esquerdo é $L\,T$. Divida tudo por $n = \theta\,T$. $\blacksquare$
:::

Leia o resultado em palavras. A divisão entrega o tempo médio de quem terminou **mais o envelhecimento do que ficou para trás**, repartido entre os que terminaram. Não há hipótese nenhuma sobre sorteio, ordem ou estabilidade. É contabilidade.

Três consequências saem da mesma linha.

- **Idade somada constante.** A sobra é zero, e a divisão dá o tempo médio dos terminados. É a segunda garantia de Little e Graves, agora com tamanho [@littlegraves2008, p. 94].
- **A equipe escolhe os fáceis.** Os difíceis envelhecem, $A_T$ sobe, e a divisão dá um número **maior** que a média dos terminados. Se o painel mostra 3 semanas e a divisão mostra 5, alguém está envelhecendo no quadro.
- **A equipe limpa os antigos.** $A_T$ cai, e a divisão dá **menos** que a média dos terminados. O tempo publicado piora justamente no mês em que a fila melhorou.

## O Judiciário brasileiro publica as três respostas
A terceira consequência parece uma curiosidade até você abrir o relatório *Justiça em Números 2025*, do Conselho Nacional de Justiça, com dados de 2024. Ele traz, para o país inteiro:

- 80,6 milhões de processos pendentes no fim do ano, contra 85,2 milhões no fim do ano anterior [@cnj2025, p. 246 e 248];
- 39,4 milhões de casos novos e 44,8 milhões de baixados [@cnj2025, p. 246];
- **tempo de giro do acervo de 1 ano e 10 meses**, definido como pendentes divididos por baixados [@cnj2025, p. 247];
- **tempo médio dos processos baixados de 2 anos e 6 meses** [@cnj2025, sumário executivo];
- **idade média dos pendentes de 4 anos**, contra 4 anos e 1 mês em 2023 [@cnj2025, p. 275].

Quanto demora um processo no Brasil? Um ano e dez meses, dois anos e meio ou quatro anos? Os três números são oficiais e estão no mesmo documento. Um jornalista apressado escolhe um. Você já sabe que são três perguntas. O teorema permite ir além e perguntar se os três combinam.

```python rodar
INICIO, FIM = 85.2, 80.6  # milhões de processos abertos
ENTRARAM, VOLTARAM, SAIRAM = 39.4, 2.2, 44.8
IDADE_INICIO, IDADE_FIM = 4 + 1 / 12, 4.0  # anos, em média


def em_meses(anos):
    meses = round(anos * 12)
    return f"{meses // 12} a e {meses % 12} m"


esperado = INICIO + ENTRARAM + VOLTARAM - SAIRAM
print(f"estoque esperado {esperado:.1f}, publicado {FIM}")

giro = FIM / SAIRAM
estoque_medio = (INICIO + FIM) / 2
razao = estoque_medio / SAIRAM
envelheceu = FIM * IDADE_FIM - INICIO * IDADE_INICIO
print("tempo de giro           ", em_meses(giro))
print("estoque médio ÷ saídas  ", em_meses(razao))
print(f"idade somada mudou {envelheceu:.0f} milhões de anos")
print("tempo dos que saíram    ", em_meses(razao - envelheceu / SAIRAM))
```

A última linha usou o estoque, as saídas e as idades, e nenhum dado sobre a duração dos processos encerrados. Chegou a 2 anos e 5 meses. O relatório publica 2 anos e 6 meses. Os números de um mesmo país, colhidos por caminhos diferentes, fecham com um mês de diferença.

A sobra explica o que parecia contradição. Em 2024, os tribunais encerraram muitos processos antigos, com uma política específica para execuções fiscais que retirou 5,5 milhões desses processos do acervo [@cnj2025, p. 246]. A idade somada caiu cerca de 26 milhões de anos. Quem encerra casos velhos faz subir o tempo médio dos encerrados e faz cair o tempo de giro. O próprio relatório lê os seus dados assim: os processos mais antigos foram impulsionados naquele ano [@cnj2025, p. 275].

::: limite O que essa conferência não garante
A conta é desta aula, não do relatório. Ela usa médias arredondadas em meses, e meio mês de arredondamento em cada idade desloca o resultado em até dois meses. O estoque médio foi aproximado pela média de duas fotografias, de dezembro a dezembro. O tempo dos pendentes exclui as execuções penais [@cnj2025, p. 272]. Processos suspensos entram no estoque. A concordância é um bom sinal sobre a coerência dos dados. Ela não prova que cada parcela está certa.
:::

## O primeiro teste é o balanço, e ele raramente fecha
Antes de dividir, Ravi somou. O equivalente no relatório nacional é a primeira linha do programa: 85,2 milhões, mais 39,4 que entraram, menos 44,8 que saíram, dá 79,8. Foram publicados 80,6. O relatório explica a direção da diferença: há processos baixados que voltam a tramitar e não contam como novos, e foram 2,2 milhões em 2024 [@cnj2025, p. 247]. Somados, o esperado passa a 82,0, e agora falta 1,4 milhão do outro lado. O texto não comenta essa segunda diferença. Há até um deslize de redação que ilustra o ponto: a queda do estoque aparece como 3,5 milhões em uma página e como 4,5 milhões na seguinte [@cnj2025, p. 246-247]. A subtração dos números do gráfico dá 4,6.

```svg alt="Quatro barras em degraus: começa com 85,2 milhões, sobe 39,4 de novos e 2,2 de reativados, desce 44,8 de baixados e chega a 82,0 esperados, contra 80,6 publicados" legenda="Milhões de processos, Brasil, 2024. Leia da esquerda para a direita. As barras verdes entram, a rosa sai. A distância entre a linha tracejada e o topo da última barra, 1,4 milhão, é o que as contagens publicadas não explicam."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><rect x="18" y="92.0" width="58" height="98.0" rx="3" fill="#6aaeff"/><text x="47" y="85.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">85,2</text><text x="47" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">abertos</text><text x="47" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">fim 2023</text><rect x="94" y="46.7" width="58" height="45.3" rx="3" fill="#34d399"/><text x="123" y="39.7" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">+39,4</text><text x="123" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">novos</text><rect x="170" y="44.2" width="58" height="2.5" rx="3" fill="#34d399"/><text x="199" y="37.2" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">+2,2</text><text x="199" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">voltam</text><rect x="246" y="44.2" width="58" height="51.5" rx="3" fill="#f472b6"/><text x="275" y="37.2" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">−44,8</text><text x="275" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">baixados</text><rect x="322" y="97.3" width="58" height="92.7" rx="3" fill="#6aaeff"/><text x="351" y="90.3" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">80,6</text><text x="351" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">abertos</text><text x="351" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">fim 2024</text><path d="M246 95.7H392" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 4"/><text x="351" y="67.7" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">82,0</text></svg>
```

Uma diferença de 1,4 milhão é menos de 2% do estoque. Em um sistema com dezenas de tribunais, é um resultado bom. O que importa é o hábito: **quem publica o balanço mostra o tamanho do que não sabe.**

A Inglaterra deu nome a essa diferença. O serviço de saúde publica, todo mês, quantas pessoas entraram na lista de espera, quantas completaram o percurso e quantas continuam. As três contagens não fecham, e a sobra é chamada de **remoções não informadas**: estoque inicial, mais entradas, menos completados, menos estoque final [@nhse2026, resumo]. Em média, elas foram 17% de todas as remoções antes da pandemia e 14% desde 2021 [@nhse2026, resumo].

O que há dentro da sobra? Segundo o serviço, tratamentos registrados tarde demais para o mês, cadastros duplicados, faltas à primeira consulta, encaminhamentos recusados, mudança de sistema [@nhse2026, contexto]. O centro de pesquisa Nuffield Trust olhou o mesmo número por outro ângulo. Calculou cerca de 245 mil remoções não informadas por mês, entre abril de 2023 e março de 2025, e lembrou que a lista tinha caído menos de 30 mil entre abril e maio de 2025. A queda que se comemora é bem menor que a parcela que não se explica [@nuffield2025]. O texto não acusa ninguém de fraude. Diz que, sem saber o que há na sobra, a suspeita continua.

As duas leituras são compatíveis. Uma sobra pode ser inteiramente legítima e, ainda assim, impedir que alguém de fora confie na queda.

::: experimento Faça o balanço do seu quadro
Anote os itens abertos hoje. Daqui a duas semanas, conte de novo, junto com os que entraram e os que terminaram. Calcule: abertos de antes, mais entradas, menos terminados, menos abertos de agora. Se não der zero, vá atrás de cada cartão. Costumam aparecer: item apagado, item dividido em três, item que voltou de "pronto", item que nasceu direto na coluna do meio. Cada um é uma regra de contagem que faltava combinar.
:::

## A lei testa uma meta antes de alguém prometê-la
Uma direção pede três coisas ao mesmo tempo: no máximo 30 itens abertos, 10 terminados por semana e tempo médio de duas semanas. Cada pedido parece razoável. Juntos, são impossíveis em regime estável: $30/10 = 3$, e não 2. Entre as três médias há duas escolhas livres, e a terceira é consequência. Uma meta que fixa as três ou é redundante ou é contraditória.

Esse teste leva um minuto e evita um ano ruim, porque uma meta contraditória empurra as pessoas para o único lugar onde ela pode ser cumprida: a definição do que conta. Se 30 e 10 estão garantidos e pedem duas semanas, alguém vai começar o relógio mais tarde.

Aplique o teste ao caso nacional. O relatório compara o tempo de giro do Brasil, 1 ano e 10 meses, com o da Europa, 7 meses [@cnj2025, p. 262]. O que seria preciso para igualar?

- **Mantendo as saídas de 2024**, 44,8 milhões por ano, o acervo precisaria cair a $\text{44,8} \times 7/12 \approx \text{26,1}$ milhões, cerca de um terço do atual. No ritmo de 2024, que foi a maior queda da série, 4,6 milhões por ano, isso levaria uns doze anos.
- **Mantendo o acervo**, as saídas teriam de subir a $\text{80,6} \times 12/7 \approx 138$ milhões por ano, o triplo.

A conta é desta aula, supõe ritmo constante e ignora que os países contam processos de modos diferentes. Castelliano e Guimaraes chegam a uma conclusão parecida por outro caminho: para alcançar a média europeia, os tribunais brasileiros teriam de baixar mais do que recebem por vários anos seguidos, e a pressão que sustenta esse ritmo diminui conforme o acervo cai [@castelliano2023, conclusões]. **A lei não diz se a meta é boa. Ela diz o que mais precisa mudar para que a meta seja possível.**

## Seis semanas de contagem deixam uma margem larga
A secretaria usou seis semanas. Quanto o resultado balançaria se fossem outras seis? A simulação abaixo cria um quadro com tempo médio verdadeiro de quatro semanas. Os pedidos chegam sempre na segunda-feira, seis em média, e cada um precisa de uma, duas, três ou dez semanas completas. O programa sorteia duzentas histórias de seis semanas e aplica a divisão de Ravi a cada uma. Os números são inventados para a aula.

```python rodar
from random import Random

DIAS, SEMANAS = 5, 6


def quadro(semente, dia_da_contagem):
    """Seis semanas de contagens de um quadro estável."""
    sorteio = Random(semente)
    abertos, fotos, saidas = [], [], 0
    for dia in range((60 + SEMANAS) * DIAS):
        medindo = dia >= 60 * DIAS
        if dia % DIAS == 0:
            chegam = sum(sorteio.random() < 0.6 for _ in range(10))
            abertos += [sorteio.choice((5, 10, 15, 50)) for _ in range(chegam)]
        abertos = [resta - 1 for resta in abertos]
        prontos = sum(resta == 0 for resta in abertos)
        abertos = [resta for resta in abertos if resta > 0]
        if medindo:
            saidas += prontos
            if dia % DIAS == dia_da_contagem:
                fotos.append(len(abertos))
    return sum(fotos) / saidas


def resumo(dia_da_contagem):
    casos = [quadro(s, dia_da_contagem) for s in range(200)]
    casos.sort()
    return casos[10], sum(casos) / 200, casos[190]


print("tempo verdadeiro: 4.0 semanas")
for nome, dia in (("segunda", 0), ("sexta", 4)):
    baixo, meio, alto = resumo(dia)
    print(f"contagem na {nome:7}: média {meio:.1f}, de {baixo:.1f} a {alto:.1f} em 90% dos casos")
```

Há duas lições. A primeira é o tamanho da margem: com a contagem na segunda, em 90% das histórias a estimativa ficou entre 3,2 e 5,1 semanas. O 4,1 da secretaria merece ser dito como "entre três e cinco".

A segunda é o viés. Quem conta na sexta à tarde, depois das entregas e antes das chegadas, vê o quadro no seu momento mais vazio. A estimativa sai uma semana menor, *sempre*, e mais seis semanas de dados não corrigem. O caso foi exagerado de propósito, com tudo chegando na segunda e saindo na sexta. O remédio é conhecido: conte todo dia ou alterne o dia. A folha da secretaria registra o fim de cada semana, então o seu 24,8 pode estar abaixo da média verdadeira.

# linhas
## Cada coluna e cada tipo de pedido têm a sua conta
O quadro com três colunas mostrou uma, duas e uma semana. Por que é permitido somar? Porque cada coluna é uma fronteira, e o teorema das fronteiras que se encaixam vale para quantas partes você quiser. A condição é que todo pedido passe por todas elas uma vez.

Quando há retrabalho, a condição cai. Suponha que um em cada dois pedidos volte da emissão para a análise, uma vez. A análise atende, em média, 1,5 passagem por pedido. Com nove cartões na coluna e seis pedidos terminados por semana, a coluna responde por $9/6 = \text{1,5}$ semana **do pedido**, em uma passagem e meia. Cada passagem dura uma semana. Quem divide pelo número de *passagens* mede a etapa; quem divide pelo número de *pedidos terminados* mede quanto a etapa custa a cada família. As duas contas são corretas, e só a segunda pode ser somada às outras colunas.

A outra divisão é por tipo de pedido.

::: teorema A média geral é uma média pesada pela saída
Se os itens são de tipos $j$, com lotação média $L_j$, vazão $\theta_j$ e tempo médio $W_j$, e se a lei vale para cada tipo, então
$$ \frac{L}{\theta} = \sum_j \frac{\theta_j}{\theta}\, W_j $$
:::
::: demonstracao
$L = \sum_j L_j$, porque cada item aberto é de um tipo só. Pela lei em cada tipo, $L_j = \theta_j W_j$. Divida por $\theta$. $\blacksquare$
:::

Suponha que, dos seis pedidos por semana, cinco sejam simples e levem duas semanas, e um exija outra escola e leve quatorze. A lotação é $5 \times 2 + 1 \times 14 = 24$. A média é quatro. **Nenhuma família espera quatro semanas.** E mais da metade dos cartões na parede, 14 de 24, é do tipo raro. Quem olha o quadro conclui que o trabalho da secretaria é feito de casos difíceis. Quem olha as saídas conclui que quase tudo se resolve rápido. Os dois olham para o mesmo serviço.

A regra prática é dividir por tipo sempre que a diferença mudar a resposta que você dará. Dois números, "duas semanas para o simples, quatorze quando depende de outra escola", valem mais que um. Se os tipos forem muitos, a contagem de cada um fica pequena, e a margem da simulação anterior cresce.

## Uma equipe real, medida coluna por coluna
A dissertação de Miika Leskinen, na Universidade Aalto, mediu quatro equipes de sistemas de uma agência finlandesa de transportes. A segunda delas tem sete colunas, com o tempo médio em cada uma [@leskinen2015, p. 75-76].

| Coluna | Média, em dias | Mediana, em dias |
|---|---|---|
| Lista de espera do produto | 23,2 | 7,8 |
| A fazer | 2,8 | 1,1 |
| Em desenvolvimento | 4,5 | 1,2 |
| Esperando o teste de aceitação | 5,3 | 5,0 |
| Teste de aceitação | 0,6 | 0,0 |
| Pronto, esperando seguir | 13,4 | 1,1 |
| Pronto para produção | 7,5 | 0,7 |

As médias somam 57,3 dias, exatamente o tempo médio total que a dissertação publica para a equipe [@leskinen2015, p. 72]. O desenvolvimento responde por 4,5 deles, ou 8%. Quem quisesse acelerar essa equipe contratando gente para programar mexeria em um doze avos do problema.

A tabela ensina mais duas coisas. As **medianas não se somam**: a soma delas dá 16,9 dias, e isso não é a mediana do total nem coisa nenhuma. Só a média tem essa propriedade, e é por isso que a lei fala dela. E a distância entre as duas colunas denuncia casos esquecidos. Na lista de espera, metade dos itens fica até 7,8 dias, e a média é o triplo.

Um entrevistado apontava o teste de aceitação como o gargalo da equipe. As duas colunas dele somam 5,9 dias. A espera depois de "pronto" tem 13,4 [@leskinen2015, p. 75]. A opinião não era absurda, e a medida mostrou um lugar maior para olhar. Como escolher onde agir é o assunto da aula seguinte, [aula:restricao].

A primeira equipe do mesmo estudo ilustra o outro perigo. Em 180 dias, os itens sem solução caíram de uns 280 para 130, uma vitória no gráfico de quantidade. A idade média deles subia [@leskinen2015, p. 73]. A dissertação avisa que o quadro dessa equipe não era atualizado durante o trabalho, então trate o caso como sinal, e não como prova.

## Na fila que cresce, quem sai e quem chega vivem tempos diferentes
A parte curta mostra o aviso que envelheceu na porta. A divisão ali foi por 6, a saída. Por que não por 9, a entrada? Em equilíbrio tanto faz. Fora dele, cada divisor responde a uma pessoa.

::: teorema Dois tempos em uma fila que cresce
Pedidos entram à taxa constante $\lambda$ e saem à taxa constante $\mu < \lambda$, na ordem de chegada. No início há $N_0$ abertos. Trate as quantidades como contínuas. No instante $t$, com $N(t) = N_0 + (\lambda - \mu)t$ abertos:

- quem **chega** em $t$ esperará $N(t)/\mu$;
- quem **sai** em $t$, se chegou depois do início, esperou $N(t)/\lambda$.
:::
::: demonstracao
Quem chega em $t$ sai quando os $N(t)$ que encontrou tiverem saído. Isso leva $N(t)/\mu$.

Quem sai em $t$ chegou em algum $s$. Na ordem de chegada, os abertos em $t$ são exatamente os que chegaram depois dele, entre $s$ e $t$. São $\lambda(t - s)$. Logo $N(t) = \lambda(t-s)$, e o tempo dele, $t - s$, é $N(t)/\lambda$. $\blacksquare$
:::

Aplique às contagens da matrícula, com 24 no início, 9 entrando e 6 saindo.

| Fim da semana | Abertos | Quem sai nesta semana esperou | Quem chega agora vai esperar |
|---|---|---|---|
| 4 | 36 | 4,0 semanas | 6,0 semanas |
| 6 | 42 | 4,7 semanas | 7,0 semanas |
| 8 | 48 | 5,3 semanas | 8,0 semanas |

Na oitava semana, a secretaria que publica a média dos pedidos *terminados* dirá 5,3. A verdade para quem está no balcão é 8. A razão entre as duas colunas é sempre $\mu/\lambda$, aqui dois terços. **Uma medida perfeita do passado atrasa a notícia quando a fila cresce.** No sentido contrário, com a fila encolhendo, a medida do passado assusta mais do que deveria.

```svg alt="Duas linhas sobem no gráfico de total acumulado. Entre elas, dois segmentos horizontais no mesmo tempo, semana oito: um para a esquerda, de 5,3 semanas, e um para a direita, de 8 semanas." legenda="Na vertical, o total acumulado; na horizontal, as semanas. A linha rosa são as entradas e a azul, as saídas. Na semana 8, siga para a esquerda a partir da saída: 5,3 semanas foi o que esperou quem está saindo. Siga para a direita a partir da entrada: 8 semanas é o que espera quem está chegando."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M46 24V212H388" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M46 180.32L274 37.75999999999999" stroke="#f472b6" stroke-width="4"/><path d="M46 212.0L369 77.35999999999999" stroke="#6aaeff" stroke-width="4" stroke-dasharray="10 5"/><path d="M198 85.28V148.64" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="3 4"/><path d="M198 148.64H96.7" stroke="#facc15" stroke-width="3.5"/><path d="M198 85.28H350" stroke="#facc15" stroke-width="3.5"/><circle cx="198" cy="148.6" r="5" fill="#facc15"/><circle cx="198" cy="85.3" r="5" fill="#facc15"/><text x="190" y="140.64" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">sai: 5,3</text><text x="296.79999999999995" y="77.28" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">chega: 8</text><text x="194" y="56.23999999999998" font-size="15" fill="#f472b6" text-anchor="end" font-weight="700">entradas</text><text x="281.6" y="138.07999999999998" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">saídas</text><text x="198" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">semanas (hoje é a semana 8)</text></svg>
```

O teorema supõe ordem de chegada, saída constante e nenhum pedido abandonado. Se amanhã a secretaria ganhar reforço, a previsão de 8 erra para mais. É uma previsão condicional: "se nada mudar".

## Hospitais pagaram para descobrir a mesma diferença
Prontos-socorros dos Estados Unidos anunciam a espera em painéis e na internet. O costume é publicar uma **média móvel** do que esperaram os últimos atendidos. Erjie Ang e colegas compararam esse método com outros quatro, em dados de quatro hospitais. A média móvel erra para menos quando a espera está longa. No hospital de San Mateo, na Califórnia, um em cada vinte pacientes de menor gravidade esperou mais de uma hora e meia **além** do que a melhor média móvel previa [@ang2016, p. 17].

Eles também testaram a divisão pura, a quantidade de trabalho à frente sobre o ritmo de atendimento. Uma versão multiplica o ritmo de cada profissional pelos que estão presentes, e perdeu para a melhor média móvel nos quatro hospitais. A outra usa o ritmo total do serviço, e ganhou em três. O que ganhou em todos foi uma combinação estatística que usa as duas como ingredientes, junto com a hora do dia e o número de profissionais. O erro quadrático médio caiu de 12% a 33% em relação à melhor média móvel [@ang2016, p. 16-17 e tabela 3].

Há uma crítica no mesmo artigo que vale para a secretaria. Muitos hospitais misturam na média os pacientes graves, atendidos em minutos, com os de menor gravidade, que são os únicos que consultam o painel. A média sai baixa demais para quem a lê [@ang2016, p. 9]. É o teorema dos tipos, cobrado de pessoas com dor.

A revisão de Rouba Ibrahim, de 2018, organiza o campo. Prever pela espera recente funciona bem em sistemas grandes e congestionados. Funciona mal em sistemas pequenos, pouco carregados ou com demanda que muda ao longo do tempo [@ibrahim2018, p. 4 do PDF]. Um quadro de equipe é pequeno e costuma ter demanda que muda. A mesma revisão traz um aviso pouco intuitivo: informar melhor nem sempre melhora o sistema, porque as pessoas reagem ao aviso [@ibrahim2018, p. 4 do PDF].

## A idade do que está aberto não é o tempo do que terminou
O relatório da justiça tem pendentes com idade média de 4 anos e baixados com 2 anos e meio. Os pendentes ainda nem terminaram, e já são mais velhos. Há dois efeitos em disputa. O item aberto foi pego **no meio do caminho**, o que encurta a medida. E os itens demorados ficam mais tempo no quadro, portanto **aparecem mais** em qualquer fotografia, o que alonga a medida.

::: teorema Idade média em regime estável
Em um quadro em regime estável, seja $\overline{W}$ o tempo médio dos itens e $c$ o desvio-padrão desses tempos dividido pela média. A idade média dos itens abertos é
$$ \overline{a} = \frac{\overline{W}}{2}\,(1 + c^2) $$
Portanto, os abertos são em média mais velhos que o tempo típico de conclusão exatamente quando $c > 1$.
:::
::: demonstracao
Um item que dura $w$ tem, ao longo da vida, todas as idades de 0 a $w$. A soma das idades dele no tempo é $\int_0^w a\,da = w^2/2$. Em regime estável, por unidade de tempo, entram $\theta$ itens, e a soma média das idades presentes é $\theta\,E[W^2]/2$. A quantidade média de presentes é $\theta\,\overline{W}$. A razão é $E[W^2]/(2\overline{W})$. Use $E[W^2] = \overline{W}^2(1 + c^2)$. $\blacksquare$
:::

A primeira parte da conta usa o mesmo argumento de custos da aula [aula:little]. A consequência é um diagnóstico sem cronômetro. Se $\overline{a} = 4$ e $\overline{W} = \text{2,5}$, então $1 + c^2 = \text{3,2}$ e $c \approx \text{1,5}$: tempos muito desiguais. O acervo brasileiro não está em regime estável, então leia esse 1,5 como ordem de grandeza, e não como medida.

Dixon e Siciliani explicam o mesmo cabo de guerra pela **chance de sair a cada mês**. Se ela é constante, os dois efeitos se anulam, e as médias coincidem. Se ela cai com o tempo, os esquecidos se acumulam, e a lista parece mais velha que os tratados. Se ela sobe, a lista parece mais nova [@dixon2009, p. 15-16]. Nos dados ingleses de 2004 a 2006, valeu o último caso. Em cirurgia geral, em um trimestre, a lista esperava em média 2,60 meses e os tratados, por estimativa deles, 2,87. A parcela que passou de seis meses era de 8,2% na lista e de 13% entre os tratados [@dixon2009, p. 23]. Uma meta escrita sobre a lista contava a história mais bonita.

Os dois países ficam em lados opostos da mesma fórmula. O que os separa é o que acontece com os casos antigos: na Inglaterra daqueles anos havia uma meta que os puxava, e a chance de ser atendido subia perto dos seis meses [@dixon2009, p. 25]; no acervo brasileiro, muitos ficavam parados.

## Quanto falta para quem já esperou oito dias
Uma mãe volta ao balcão. O pedido dela entrou há oito dias, em uma secretaria como a do desafio, que tem média de 15,7 dias. A resposta tentadora é "faltam uns oito". Use a lista do próprio desafio, com 318 pedidos, e refaça a média só com quem passou de cada idade.

| Já esperou mais de | Quantos chegam até aqui | Tempo total médio deles | Quanto ainda falta, em média |
|---|---|---|---|
| 0 dias | 318 | 15,7 | 15,7 |
| 3 dias | 258 | 18,6 | 15,6 |
| 5 dias | 204 | 22,3 | 17,3 |
| 8 dias | 149 | 27,5 | 19,5 |
| 12 dias | 111 | 32,8 | 20,8 |
| 20 dias | 57 | 45,0 | 25,0 |

Quem esperou mais tem, em média, **mais** pela frente. A espera não aproxima do fim: ela revela que o pedido é do tipo demorado. O efeito aparece quando a mistura tem casos muito diferentes, e some quando todos são parecidos.

```svg alt="Seis barras horizontais. O trecho já esperado cresce de 0 a 20 dias, e o trecho que falta também cresce, de 15,7 para 25,0 dias." legenda="Cada linha é um pedido que chegou àquela idade. O trecho cinza já passou; o amarelo é quanto falta, em média. Se a espera aproximasse do fim, o amarelo encolheria de cima para baixo. Ele cresce."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="72" y="26" font-size="15" fill="#a9b7c6" text-anchor="end">já foi</text><text x="96" y="26" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">quanto falta, em média</text><text x="72" y="58" font-size="15" fill="#e6edf3" text-anchor="end">0 dias</text><rect x="84" y="40" width="85" height="25" rx="3" fill="#facc15"/><text x="126.39" y="58" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">15,7</text><text x="72" y="92" font-size="15" fill="#e6edf3" text-anchor="end">3 dias</text><rect x="84" y="74" width="16" height="25" fill="#4b5968"/><rect x="100" y="74" width="84" height="25" rx="3" fill="#facc15"/><text x="142.32" y="92" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">15,6</text><text x="72" y="126" font-size="15" fill="#e6edf3" text-anchor="end">5 dias</text><rect x="84" y="108" width="27" height="25" fill="#4b5968"/><rect x="111" y="108" width="93" height="25" rx="3" fill="#facc15"/><text x="157.71" y="126" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">17,3</text><text x="72" y="160" font-size="15" fill="#e6edf3" text-anchor="end">8 dias</text><rect x="84" y="142" width="43" height="25" fill="#4b5968"/><rect x="127" y="142" width="105" height="25" rx="3" fill="#facc15"/><text x="179.85000000000002" y="160" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">19,5</text><text x="72" y="194" font-size="15" fill="#e6edf3" text-anchor="end">12 dias</text><rect x="84" y="176" width="65" height="25" fill="#4b5968"/><rect x="149" y="176" width="112" height="25" rx="3" fill="#facc15"/><text x="204.96" y="194" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">20,8</text><text x="72" y="228" font-size="15" fill="#e6edf3" text-anchor="end">20 dias</text><rect x="84" y="210" width="108" height="25" fill="#4b5968"/><rect x="192" y="210" width="135" height="25" rx="3" fill="#facc15"/><text x="259.5" y="228" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">25,0</text><text x="200" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">quem esperou mais tem mais pela frente</text></svg>
```

Daí sai uma regra de atendimento que a média única nunca daria. Quando um pedido passa de 20 dias, a frase "está quase" é falsa. A frase honesta é: "o seu caso é do tipo que demora; vou descobrir em que etapa ele parou". A idade do cartão aciona uma pessoa. O guia de Kanban põe a idade entre as quatro medidas obrigatórias [@kanbanguide2025], e a aula [aula:kanban] trata de como mostrá-la na parede.

# quebre
## A saída muda quando a fila muda
A pergunta de recordação da aula pede quantos itens podem ficar abertos para o tempo cair de quatro para duas semanas. A resposta é doze, *se a vazão se mantiver*. Essa condição merece mais desconfiança do que costuma receber, porque pessoas trabalham de modo diferente diante de filas diferentes.

Os tribunais dão a evidência mais longa. A tese de Adalmir Gomes, na Universidade de Brasília, resume estudos de vários países em que uma carga maior por juiz vem acompanhada de mais decisões por juiz. Um deles, israelense, foi além: nomear novos juízes diminuiu a pressão e, com ela, a produção dos que já estavam lá [@gomes2014, p. 32]. Na amostra do próprio Gomes, com 600 juízes titulares da primeira instância paulista em 2012, a carga total de trabalho foi a variável mais ligada à quantidade de sentenças entre as do modelo escolhido, com coeficiente padronizado de 0,33. O modelo inteiro explica cerca de 40% da variação [@gomes2014, p. 66 e 70].

O que isso faz com a conta? Suponha que a equipe termine 6 por semana com 24 abertos e que cada item a menos no quadro reduza um pouco o ritmo. Com 12 abertos, talvez saiam 5. O tempo cai para 2,4 semanas, e não para 2. A lei continua verdadeira nos dois momentos. A previsão é que usou um número velho.

::: limite Associação, e não receita
O estudo paulista é um retrato de um ano só, feito com regressão. Varas com mais processos podem ter mais sentenças por motivos que o modelo não vê, como o tipo de causa. E mais sentenças não quer dizer justiça melhor. Entrevistas da mesma tese registram a queixa de que a busca excessiva por metas compromete a qualidade [@gomes2014, resumo]. Encher o quadro para "motivar" não é conclusão possível deste estudo.
:::

A saída também pode subir pelo motivo errado. Diwas KC e colegas estudaram seis anos de dados de um pronto-socorro. Com mais carga, os médicos tendiam a escolher os casos mais simples. A vazão do turno parecia melhorar. Ajustada pela complexidade do que foi atendido, ficava pior, e o aprendizado com os casos difíceis diminuía [@kc2020].

Junte com o teorema do envelhecimento. Quando a equipe corre para os fáceis, $\theta$ sobe, e a divisão melhora no curto prazo. Os difíceis envelhecem e mantêm $A_T$ em alta. Meses depois, a conta chega. **Uma vazão que sobe junto com a idade do item mais velho é um aviso, e não uma vitória.**

## O caminho mais curto para baixar a média é deixar o difícil por último
O achado do pronto-socorro tem um motivo matemático. Suponha uma pessoa só, uma pilha de pedidos já aberta e a duração de cada um conhecida. Em que ordem trabalhar para a média de espera ser a menor possível?

::: teorema Do mais curto para o mais longo
Com um atendente e $n$ pedidos disponíveis desde o início, a ordem crescente de duração minimiza o tempo médio até o fim e, portanto, a quantidade média de pedidos abertos.
:::
::: demonstracao
Tome uma ordem em que um pedido de duração $x$ vem logo antes de outro de duração $y$, com $x > y$, e suponha que os dois começam no instante $s$. Os términos são $s + x$ e $s + x + y$. Troque os dois: passam a ser $s + y$ e $s + x + y$. A soma dos términos cai $x - y > 0$, e nenhum outro pedido muda. Enquanto houver um par vizinho fora de ordem, a troca melhora. A melhor ordem é a crescente. O período total não muda, e a vazão nele também não. Pela lei, tempo médio menor com a mesma vazão significa menos abertos em média. $\blacksquare$
:::

Com durações de 10, 1 e 1 dias, atender o longo primeiro dá términos em 10, 11 e 12, média de 11. O curto primeiro dá 1, 2 e 12, média de 5. **A média caiu mais da metade sem ninguém trabalhar mais.** O pedido longo termina no dia 12 em vez do dia 10. Quando pedidos curtos continuam chegando, ele pode nunca começar.

Essa é uma escolha legítima quando é dita e quando os longos têm um prazo que os protege. É um problema quando ninguém percebe que ela foi feita. A auditoria interna do INSS examinou a fila de requerimentos entre 2021 e 2023 e descreveu esse quadro sem usar a matemática: por falta de critérios transparentes de prioridade, a redução dos estoques ia para serviços que não tinham os maiores tempos de espera, em prejuízo das demandas paradas havia mais tempo [@inss2023, p. 17]. No recorte do relatório, o recurso ordinário acumulava 2,2 milhões de requerimentos com idade média de 733 dias. A aposentadoria rural por idade, na mesma central, tinha 152 mil e 59 dias [@inss2023, p. 18].

O mesmo documento mostra como a fronteira do relógio aparece em um serviço real. O tempo calculado pela auditoria **desconta** os períodos em que o INSS aguarda documento da pessoa [@inss2023, p. 12]. A escolha é defensável para avaliar o instituto. Para quem espera a aposentadoria, os dias descontados passaram do mesmo jeito.

O Tribunal de Contas da União usou a divisão deste curso como argumento público. Em junho de 2021 havia 745 mil pedidos de compensação previdenciária parados; com a equipe e a produtividade da época, seriam cerca de doze anos de análise [@tcu2022]. Ninguém acredita que a fila levará doze anos exatos. O número serve para tornar visível que o ritmo não está à altura do estoque, e foi para isso que ele apareceu na decisão que pediu um plano de ação.

## A espera pesa mais sobre quem pode menos
A fórmula trata todos os minutos como iguais. A sociologia mostra que eles não são distribuídos por igual. Barry Schwartz defendeu nos anos 1970 que a espera acompanha o poder: quanto mais importante a pessoa, mais o acesso a ela é regulado, e mais os outros esperam. A formulação chega aqui pelo artigo de Javier Auyero, que a discute [@auyero2011, p. 3 do PDF].

Auyero passou seis meses na sala de espera do principal escritório de assistência social de Buenos Aires. Descreve pessoas que esperam horas sem saber se haverá resposta, que voltam várias vezes pelo mesmo pedido e que aprendem que a virtude exigida delas é a paciência. O título joga com a palavra: em vez de cidadãs, tornam-se *pacientes* do Estado [@auyero2011, resumo].

É uma etnografia de um lugar. Ela não mede quanto se espera em outros. O que ela acrescenta à conta é a pergunta sobre a **incerteza**. Duas filas podem ter a mesma média de quatro semanas. Em uma, a pessoa sabe a sua posição e o motivo da demora. Na outra, ouve "volte na quinta". A lei de Little não vê diferença entre as duas.

Por isso o aviso da escola tem mais a oferecer que um número. Ele pode dizer o que acontece em cada etapa, o que depende da família, quem procurar se passar do prazo e quais casos passam na frente. Nada disso muda $L$, $\theta$ ou $W$. Muda quem tem informação na conversa.

## Uma lista curta pode ser uma porta fechada
Em 2014, o órgão de inspeção do Departamento de Assuntos de Veteranos dos Estados Unidos publicou o relatório sobre o hospital de Phoenix, no Arizona. É o caso público mais bem documentado que encontramos do que pode dar errado com um tempo de espera médio.

O sistema tinha uma lista eletrônica oficial para a primeira consulta de atenção primária. Em 22 de abril de 2014, havia cerca de 1.400 pessoas nela. A inspeção identificou mais 3.500 que esperavam **fora** dela, a maioria em listas não oficiais: papéis impressos e um relatório de pedidos que ninguém usava para ligar de volta [@vaoig2014, p. 34-35]. O tempo passado fora da lista não entrava no dado oficial [@vaoig2014, p. 35].

Havia também a troca do ponto de início. A espera era contada a partir da "data desejada". Trinta funcionários disseram usar uma data errada, que fazia a espera aparecer como zero. Onze disseram que "corrigiam", ou eram orientados a corrigir, as consultas com mais de 14 dias: remarcavam para o mesmo dia e hora, com uma data desejada posterior [@vaoig2014, resumo executivo]. Na conta oficial do hospital, 86% das consultas de atenção primária ocorriam em até 7 dias da data desejada. A inspeção refez a conta a partir do primeiro sinal de pedido e estimou 59%. A estimativa nem incluía quem ainda esperava [@vaoig2014, p. 59].

O relatório descreve má qualidade de atendimento em casos analisados e diz, com a mesma clareza, que não pôde afirmar de forma conclusiva que a demora causou as mortes investigadas [@vaoig2014, resumo executivo]. Repita as duas frases juntas. A segunda não absolve a primeira.

```svg alt="Acima de uma linha tracejada, quatorze figuras de pessoas na lista oficial. Abaixo da linha, trinta e cinco figuras de pessoas que esperavam fora dela." legenda="Acima da linha está o que o painel media. Abaixo, quem esperava sem constar. A divisão feita com o número de cima está certa como conta e errada como resposta: a fronteira deixou de fora a maior parte da fila."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="20" y="28" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">na lista oficial: 1.400</text><circle cx="30" cy="50" r="6" fill="#6aaeff"/><path d="M22 69q8-15 16 0z" fill="#6aaeff"/><circle cx="56" cy="50" r="6" fill="#6aaeff"/><path d="M48 69q8-15 16 0z" fill="#6aaeff"/><circle cx="82" cy="50" r="6" fill="#6aaeff"/><path d="M74 69q8-15 16 0z" fill="#6aaeff"/><circle cx="108" cy="50" r="6" fill="#6aaeff"/><path d="M100 69q8-15 16 0z" fill="#6aaeff"/><circle cx="134" cy="50" r="6" fill="#6aaeff"/><path d="M126 69q8-15 16 0z" fill="#6aaeff"/><circle cx="160" cy="50" r="6" fill="#6aaeff"/><path d="M152 69q8-15 16 0z" fill="#6aaeff"/><circle cx="186" cy="50" r="6" fill="#6aaeff"/><path d="M178 69q8-15 16 0z" fill="#6aaeff"/><circle cx="212" cy="50" r="6" fill="#6aaeff"/><path d="M204 69q8-15 16 0z" fill="#6aaeff"/><circle cx="238" cy="50" r="6" fill="#6aaeff"/><path d="M230 69q8-15 16 0z" fill="#6aaeff"/><circle cx="264" cy="50" r="6" fill="#6aaeff"/><path d="M256 69q8-15 16 0z" fill="#6aaeff"/><circle cx="290" cy="50" r="6" fill="#6aaeff"/><path d="M282 69q8-15 16 0z" fill="#6aaeff"/><circle cx="316" cy="50" r="6" fill="#6aaeff"/><path d="M308 69q8-15 16 0z" fill="#6aaeff"/><circle cx="342" cy="50" r="6" fill="#6aaeff"/><path d="M334 69q8-15 16 0z" fill="#6aaeff"/><circle cx="368" cy="50" r="6" fill="#6aaeff"/><path d="M360 69q8-15 16 0z" fill="#6aaeff"/><path d="M0 96H400" stroke="#facc15" stroke-width="3" stroke-dasharray="9 5"/><text x="380" y="90" font-size="15" fill="#facc15" text-anchor="end">o painel mede até aqui</text><text x="20" y="120" font-size="16" fill="#f472b6" text-anchor="start" font-weight="700">fora da lista: 3.500</text><circle cx="30" cy="142" r="6" fill="#f472b6"/><path d="M22 161q8-15 16 0z" fill="#f472b6"/><circle cx="56" cy="142" r="6" fill="#f472b6"/><path d="M48 161q8-15 16 0z" fill="#f472b6"/><circle cx="82" cy="142" r="6" fill="#f472b6"/><path d="M74 161q8-15 16 0z" fill="#f472b6"/><circle cx="108" cy="142" r="6" fill="#f472b6"/><path d="M100 161q8-15 16 0z" fill="#f472b6"/><circle cx="134" cy="142" r="6" fill="#f472b6"/><path d="M126 161q8-15 16 0z" fill="#f472b6"/><circle cx="160" cy="142" r="6" fill="#f472b6"/><path d="M152 161q8-15 16 0z" fill="#f472b6"/><circle cx="186" cy="142" r="6" fill="#f472b6"/><path d="M178 161q8-15 16 0z" fill="#f472b6"/><circle cx="212" cy="142" r="6" fill="#f472b6"/><path d="M204 161q8-15 16 0z" fill="#f472b6"/><circle cx="238" cy="142" r="6" fill="#f472b6"/><path d="M230 161q8-15 16 0z" fill="#f472b6"/><circle cx="264" cy="142" r="6" fill="#f472b6"/><path d="M256 161q8-15 16 0z" fill="#f472b6"/><circle cx="290" cy="142" r="6" fill="#f472b6"/><path d="M282 161q8-15 16 0z" fill="#f472b6"/><circle cx="316" cy="142" r="6" fill="#f472b6"/><path d="M308 161q8-15 16 0z" fill="#f472b6"/><circle cx="342" cy="142" r="6" fill="#f472b6"/><path d="M334 161q8-15 16 0z" fill="#f472b6"/><circle cx="368" cy="142" r="6" fill="#f472b6"/><path d="M360 161q8-15 16 0z" fill="#f472b6"/><circle cx="30" cy="173" r="6" fill="#f472b6"/><path d="M22 192q8-15 16 0z" fill="#f472b6"/><circle cx="56" cy="173" r="6" fill="#f472b6"/><path d="M48 192q8-15 16 0z" fill="#f472b6"/><circle cx="82" cy="173" r="6" fill="#f472b6"/><path d="M74 192q8-15 16 0z" fill="#f472b6"/><circle cx="108" cy="173" r="6" fill="#f472b6"/><path d="M100 192q8-15 16 0z" fill="#f472b6"/><circle cx="134" cy="173" r="6" fill="#f472b6"/><path d="M126 192q8-15 16 0z" fill="#f472b6"/><circle cx="160" cy="173" r="6" fill="#f472b6"/><path d="M152 192q8-15 16 0z" fill="#f472b6"/><circle cx="186" cy="173" r="6" fill="#f472b6"/><path d="M178 192q8-15 16 0z" fill="#f472b6"/><circle cx="212" cy="173" r="6" fill="#f472b6"/><path d="M204 192q8-15 16 0z" fill="#f472b6"/><circle cx="238" cy="173" r="6" fill="#f472b6"/><path d="M230 192q8-15 16 0z" fill="#f472b6"/><circle cx="264" cy="173" r="6" fill="#f472b6"/><path d="M256 192q8-15 16 0z" fill="#f472b6"/><circle cx="290" cy="173" r="6" fill="#f472b6"/><path d="M282 192q8-15 16 0z" fill="#f472b6"/><circle cx="316" cy="173" r="6" fill="#f472b6"/><path d="M308 192q8-15 16 0z" fill="#f472b6"/><circle cx="342" cy="173" r="6" fill="#f472b6"/><path d="M334 192q8-15 16 0z" fill="#f472b6"/><circle cx="368" cy="173" r="6" fill="#f472b6"/><path d="M360 192q8-15 16 0z" fill="#f472b6"/><circle cx="30" cy="204" r="6" fill="#f472b6"/><path d="M22 223q8-15 16 0z" fill="#f472b6"/><circle cx="56" cy="204" r="6" fill="#f472b6"/><path d="M48 223q8-15 16 0z" fill="#f472b6"/><circle cx="82" cy="204" r="6" fill="#f472b6"/><path d="M74 223q8-15 16 0z" fill="#f472b6"/><circle cx="108" cy="204" r="6" fill="#f472b6"/><path d="M100 223q8-15 16 0z" fill="#f472b6"/><circle cx="134" cy="204" r="6" fill="#f472b6"/><path d="M126 223q8-15 16 0z" fill="#f472b6"/><circle cx="160" cy="204" r="6" fill="#f472b6"/><path d="M152 223q8-15 16 0z" fill="#f472b6"/><circle cx="186" cy="204" r="6" fill="#f472b6"/><path d="M178 223q8-15 16 0z" fill="#f472b6"/><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">cada figura vale cerca de 100 pessoas</text></svg>
```

A lei de Little não foi violada em Phoenix. Cada fronteira tinha a sua conta. A falha estava em publicar a conta da fronteira pequena com o nome da grande. Repare em quem ficou de fora: quem pediu e não foi registrado. É gente que não reclama do prazo, porque para o sistema ela não existe.

::: exemplo Três perguntas que teriam mostrado a porta
**Quantas pessoas pediram e ainda não estão na lista?** Compare o canal de entrada, telefone, balcão, formulário, com o quadro.

**Quem pode mudar a data de início, e isso deixa rastro?** Uma data que se edita sem histórico não serve de relógio.

**Quem ganha se este número melhorar?** Em Phoenix, a melhoria do acesso pesava na avaliação de desempenho da direção [@vaoig2014, p. 55].
:::

## Sair da lista sem ser atendido pode ser bom, e precisa ser dito
Nem toda redução de lista é maquiagem. No Brasil, Sabrina Gadenz e colegas avaliaram um projeto que apoiou a regulação de consultas especializadas do SUS no Amazonas, em Belo Horizonte e em Porto Alegre, entre 2019 e 2020. Em seis meses, os casos nas listas analisadas caíram 89%, 77% e 55% [@gadenz2021, resultados]. A explicação dos autores: muitos encaminhamentos podiam ser resolvidos na própria atenção primária, com apoio de médicos a distância [@gadenz2021, discussão].

O tempo de espera não caiu na mesma medida. A mediana passou de 159 para 59 dias no Amazonas e de 241 para 127 em Belo Horizonte. Em Porto Alegre, com mais da metade da lista retirada, ela ficou em 218 dias, no começo e no fim. A melhora ali apareceu nos casos de alto risco [@gadenz2021, tabela 3 e resultados].

Quem lê a lei de Little como "metade da lista, metade da espera" fica surpreso com Porto Alegre. A leitura completa pergunta o que mais mudou. Se saíram da lista pedidos que seriam atendidos depressa, ou se as vagas foram dirigidas aos casos graves, a espera típica dos demais pode ficar onde estava. O artigo não separa essas causas; a hipótese é desta aula.

É um estudo de antes e depois, sem grupo de comparação. Os próprios autores avisam que não puderam medir a tendência anterior nem excluir outras mudanças da mesma época [@gadenz2021, limitações]. Um segundo grupo, no Rio Grande do Sul, comparou encaminhamentos de medicina bucal com e sem o programa. A mediana de espera caiu de 212 para 131 dias [@rados2025]. Esse texto é pré-publicação, e aqui só o resumo foi lido.

A diferença entre Phoenix e o projeto brasileiro não está no tamanho da queda. Está no registro: para cada pessoa que sai da lista sem consulta, existe um motivo clínico anotado e alguém que responde por ele? **Conte as saídas em pelo menos três caixas: atendido, resolvido de outro modo, desistiu ou foi retirado.** Some as três para o balanço fechar. Publique as três.

## A meta de prazo funciona e cobra um preço
Diante de casos assim, há quem conclua que é melhor não ter meta. A evidência é mais incômoda.

Carol Propper e colegas compararam a Inglaterra, que adotou metas de espera com punição para dirigentes, com a Escócia, que não adotou. A proporção de pessoas esperando além de seis, nove e doze meses caiu na Inglaterra em relação à Escócia, com qualquer das bases de dados usadas [@propper2008, resumo]. A meta funcionou naquilo que media.

Gwyn Bevan e Christopher Hood concordam que houve melhora, e mostram o outro lado. Em Bristol, o serviço de oftalmologia cumpriu a meta de primeira consulta cancelando e adiando os retornos, que não tinham meta. A estimativa é de que ao menos 25 pessoas perderam visão em dois anos. Pacientes ficaram dentro de ambulâncias até o pronto-socorro ter certeza de cumprir as quatro horas, porque o relógio começava na porta [@bevan2006, tabela 2 e texto].

O ponto em que os dois grupos discordam é o que fazer. Para Propper e colegas, o efeito medido é real. Bevan e Hood respondem que, quando o número publicado atinge a meta, nem o governo nem o público conseguem distinguir entre "está tudo bem" e "o número foi arrumado". Eles pedem duas coisas: incerteza sobre como a medida será conferida e auditoria independente [@bevan2006].

Para uma secretaria, o equivalente cabe em uma linha: uma vez por mês, uma pessoa de fora sorteia dez pedidos terminados e reconstrói as datas pelo primeiro contato da família.

## A conta deu noventa e um dias, e o secretário já tinha dito trinta
Duzentos e trinta e quatro pedidos abertos. Dezoito terminados por semana, dezenove chegando. $234 \div 18 = 13$ semanas, ou 91 dias. Quitéria refez três vezes. O problema não era a divisão. Na véspera, Heitor, o secretário, tinha prometido no rádio: "vistoria em trinta dias".

O serviço, fictício, vistoria a segurança de pequenas pousadas antes da temporada. Os números são inventados. Quitéria cuida do quadro. Valdir coordena os vistoriadores e apresentará os resultados na segunda, com Heitor na mesa. No sábado, ele devolve os slides com um pedido: "tira o dos 91. Põe os 18 por semana, que é recorde".

### O que cada um está segurando
**Valdir** não quer enganar ninguém. O recorde é verdadeiro, e a equipe trabalhou dois sábados por ele. Na última vez em que mostrou um número ruim, passou quarenta minutos respondendo por que não tinha avisado antes. **Heitor** fez a promessa depois de perguntar no carro "dá para dizer trinta?" e ouvir "vamos trabalhar para isso". Ouviu um sim. **Quitéria** assina a planilha. Se em março alguém perguntar quem sabia, o nome dela está no arquivo.

E há **Neide**, dona de seis quartos na serra. Ela ouviu o rádio e aceitou reservas para o mês que vem.

### A mesma lei, virada para a promessa
Um número que só diz "não" deixa Heitor sem ter o que fazer. Quitéria vira a conta de três jeitos, para uma promessa de 30 dias.

| Se quisermos 30 dias | O que teria de ser verdade | Hoje |
|---|---|---|
| Com a mesma equipe | No máximo 77 pedidos abertos | 234 |
| Com a mesma fila | Quase 55 vistorias por semana | 18 |
| Só para uma parte | Até 77 pousadas que abrem primeiro, em fila própria | Não existe essa fila |

A terceira linha é uma saída, e tem preço: enquanto 18 vistorias por semana vão para essas 77, as outras 157 não andam.

### O que mudar é a conversa, e não o número
Tirar o slide protege Valdir até alguém de fora fazer a mesma divisão. Mostrá-lo de surpresa, com Heitor na mesa, protege Quitéria e encurrala os dois. Ela escolhe um terceiro caminho, que pede coragem de outra pessoa. Diz a Valdir: "o recorde fica no primeiro slide. O 91 também fica, porque eu assino a planilha. Vamos falar com ele no domingo? Eu vou com você".

Valdir não gostou. Ligou mesmo assim. Heitor ficou em silêncio e perguntou: "desde quando vocês sabem?". Na segunda, voltou ao rádio: trinta dias para quem abre antes do feriado, com a lista publicada, e previsão de três meses para os demais. Dois jornais escreveram "recuo".

**O preço da escolha.** Heitor pagou em público por uma frase que ninguém corrigiu a tempo. Valdir passou um mês sem ser chamado para o carro. E Neide, cuja pousada não estava entre as 77, precisou cancelar reservas. Soube em janeiro, e não na véspera. Foi o que a conta pôde dar a ela.

### O risco é medido, e não é só impressão de quem fala
Ethan Burris perguntou se a reação da chefia depende do modo de falar. Em um estudo de campo e dois experimentos, quem falava para **desafiar** o que existe era visto como pior profissional, e suas ideias recebiam menos apoio, do que quem falava para **apoiar** o que existe. A sensação de ameaça e a de deslealdade ajudavam a explicar o efeito [@burris2012]. Lemos o resumo.

Há um modo errado de usar esse achado: concluir que Quitéria deveria embrulhar o 91 até ele soar bem. O estudo mede como a chefia reage, e não se ela decide melhor. O que se pode mudar com honestidade é o que vem junto do número: a hora, a companhia, as saídas. O número fica.

::: exercicio A promessa que não cabe na fila
Uma central tem 120 pedidos abertos e termina 8 por semana. A diretora anunciou "quatro semanas" na reunião geral. Escreva a mensagem a ela, em até seis frases, antes que alguém pergunte.
:::
::: solucao
Uma versão: "Antes que o prazo circule, preciso mostrar uma conta. Com 120 abertos e 8 saindo por semana, quem entra hoje espera em média umas 15 semanas. Quatro semanas pediriam 30 por semana, ou no máximo 32 abertos. Podemos cumprir quatro para um grupo pequeno, e eu trouxe um critério para escolhê-lo. O preço é que os outros esperam mais. Você prefere corrigir no canal ainda hoje, ou que eu prepare o texto?"

**Correção, de 0 a 5.** Faz a conta certa, 15 semanas (1). Vira a lei para mostrar o que a promessa exigiria (1). Oferece uma saída e diz quem paga por ela (1). Chega antes da cobrança, sem culpar quem prometeu (1). Mantém o número inteiro, sem suavizar (1).
:::

**Um degrau acima.** Uma principal deixa a divisão pronta antes do anúncio, porque depois dele a mesma conta vira acusação. Uma diretora revê a pergunta que fez. "Dá para dizer trinta?", em um carro, a quem depende dela, não é consulta. E o slide que Valdir quis tirar foi escrito por aqueles quarenta minutos: ela tinha ensinado o preço de um número ruim.

## O quadro sabe o que alguém lembrou de mover
Há uma fonte de erro sem má-fé nenhuma. Os números saem de cartões, e cartões são movidos por gente ocupada. Na dissertação de Angelica Santos, na UFSCar, sobre o uso de quadros em startups brasileiras de software, um dos achados é que os times costumam fazer acordos de boca e não atualizam o quadro. Outro é que há quem se frustre com o esforço de mantê-lo [@santos2022, p. 48-49]. É um estudo qualitativo com poucas empresas, e serve para levantar a suspeita, não para dizer com que frequência acontece.

Um cartão terminado e não movido entra duas vezes no erro. Aumenta $L$ e diminui $\theta$. As duas coisas empurram o tempo estimado para cima. Se 2 dos 24 cartões já estão prontos e uma saída por semana é registrada com atraso para o período seguinte, a divisão vai de $22/7 = \text{3,1}$ para $24/6 = 4$. Antes de concluir que a equipe demora, passe cinco minutos em frente ao quadro perguntando de cada cartão: "isto ainda está aberto?".

## A média na porta não cumpre a lei
No Brasil, quem presta serviço público tem obrigação de informar prazo. A Lei 13.460, de 2017, exige que a Carta de Serviços ao Usuário traga, para cada serviço, a **previsão do prazo máximo** para a prestação, e que detalhe a previsão do tempo de espera para atendimento [@lei13460, art. 7º, § 2º, IV e § 3º, II].

Máximo é a palavra que interessa. No desafio da aula, a média é de 15,7 dias, e 35% dos pedidos passam dela. Uma escola pública que publicasse só a média estaria informando outra coisa. O prazo máximo é um compromisso, e quem o assume é a direção, com base no histórico completo e nas regras que obrigam o serviço. A média e um percentil ajudam a escolher um prazo que se cumpre.

A escola do caso é fictícia, e esta leitura não é aconselhamento jurídico. Regulamentos de cada município, estado ou da União podem acrescentar exigências. Quem responde por um serviço real deve confirmar com a área jurídica.

## Quando a empresa que conta o sucesso também vende o método
O relato mais citado de uso da lei em quadros de software é o da Siemens Health Services. Os autores contam que 85% das histórias terminavam em até 71 dias, e que, depois de limitar o trabalho em andamento, 85% passaram a terminar em até 43 e depois em até 41 [@vacanti2014, p. 5 e 8]. O resultado é grande e plausível.

Leia com três cuidados. Quem escreve participou da mudança. Não há equipe de comparação, e outras coisas podem ter mudado entre uma entrega e outra. E o texto afirma que diminuir o andamento diminui o tempo, com a ressalva "assumidas certas condições" [@vacanti2014, p. 4]. A condição que mais importa é a da vazão. Os números mais úteis do relato nem dependem da lei: eles são percentis de tempos medidos, item a item. A lei serviu para escolher onde mexer, e o histórico serviu para saber se funcionou. É a mesma ordem que a secretaria da aula escolheu.

# agora
::: exercicio 1. Três perguntas, três contas
Um laboratório de análises tem 80 exames abertos em média e entrega 20 por dia. Entradas e saídas se equilibram há meses. (a) Quanto tempo leva um exame, em média? (b) A gerente quer prometer "4 dias" no balcão. O que falta saber? (c) Os exames simples são 15 por dia e levam 1 dia. Quanto levam os outros?
:::
::: solucao
(a) $80/20 = 4$ dias.

(b) Falta a distribuição. A média não diz quantos passam dela. Falta também saber onde o relógio começa: na coleta ou no pedido médico.

(c) Os simples ocupam $15 \times 1 = 15$ lugares. Sobram $80 - 15 = 65$ para os outros, que saem à taxa de 5 por dia. Logo $65/5 = 13$ dias. Confira pela média pesada: $\frac{15}{20} \times 1 + \frac{5}{20} \times 13 = \text{0,75} + \text{3,25} = 4$. "Quatro dias" não descreve nenhum exame.
:::

::: exercicio 2. O envelhecimento escondido
Observe um quadro por quatro semanas. No começo há dois itens: A, com 2 semanas de idade, e B, com 6. No início da semana 2 entra C; no início da semana 3 entra D. O item A termina no fim da semana 1. C termina no fim da semana 3. B e D continuam abertos. Calcule $L$, $\theta$, $\overline{W}$ e as idades somadas, e confira o teorema. O que o painel diria a quem olha só os terminados?
:::
::: solucao
Tempo passado no quadro durante a janela: A, 1 semana; B, 4; C, 2; D, 2. A soma é 9 e $L = 9/4 = \text{2,25}$. Terminaram dois, então $\theta = 2/4 = \text{0,5}$ por semana e $L/\theta = \text{4,5}$ semanas.

Os terminados levaram: A, $2 + 1 = 3$ semanas; C, 2. A média é $\overline{W} = \text{2,5}$. As idades no começo somam $2 + 6 = 8$. No fim, B tem 10 e D tem 2: somam 12. O teorema dá $\text{2,5} + (12 - 8)/2 = \text{4,5}$, como deveria.

O painel dos terminados mostra 2,5 semanas e parece ótimo. B está ali há dez. A diferença de duas semanas entre as duas contas é o envelhecimento de B e D, cobrado de cada item que saiu.
:::

::: exercicio 3. O aviso que serve a quem chega
Uma oficina de bicicletas tem 30 consertos abertos, recebe 10 por semana e termina 8, na ordem de chegada. (a) Quantos haverá em cinco semanas? (b) Quanto terá esperado quem sair naquela hora? (c) Quanto esperará quem chegar? (d) Escreva o aviso.
:::
::: solucao
(a) $30 + 5 \times 2 = 40$.

(b) $40/10 = 4$ semanas. A fórmula vale porque quem sai na quinta semana chegou na primeira, depois do início.

(c) $40/8 = 5$ semanas.

(d) Uma versão possível: "Se nada mudar, uma bicicleta entregue hoje fica pronta em cerca de cinco semanas. As que saíram esta semana levaram quatro. A fila está crescendo." A última frase é a que ajuda a pessoa a decidir.
:::

::: exercicio 4. Demonstre o viés de escolher os fáceis
Um quadro recebe, por semana, $f$ pedidos fáceis e $d$ difíceis. A equipe termina todos os fáceis em uma semana e nenhum difícil. Mostre que o tempo médio dos terminados fica em 1 para sempre, enquanto $L/\theta$ cresce sem limite.
:::
::: solucao
Todo item terminado é do tipo fácil e leva uma semana, logo $\overline{W} = 1$ em qualquer período. Depois de $t$ semanas há cerca de $f + d\,t$ itens abertos: os fáceis da semana e todos os difíceis acumulados. A vazão é $f$. Na semana $t$, a divisão dá $(f + d\,t)/f = 1 + (d/f)\,t$, que cresce com $t$ sem limite, para qualquer $d > 0$.

Confira pelo teorema em uma semana: a idade somada dos difíceis cresce uma semana para cada um dos $d\,t$ itens. Dividida pelos $f$ que saíram, dá $(d/f)\,t$. É a mesma sobra. Moral: **o tempo médio dos terminados é cego para o que nunca termina.** Um painel precisa mostrar também a idade do item mais velho.
:::

::: exercicio 5. Uma meta para conferir em um minuto
Uma equipe de suporte tem 60 chamados abertos, termina 20 por semana e recebe 20. A direção anuncia: "em três meses, tempo médio de uma semana, sem contratar". (a) Que combinações de abertos e vazão satisfazem a meta? (b) Se a vazão continuar em 20 e a entrada também, a meta pode ser atingida? (c) Descreva duas maneiras de cumprir a meta no papel sem que ninguém espere menos, e como descobri-las.
:::
::: solucao
(a) Todas as que têm $L = \theta \times 1$. Com 20 por semana, 20 abertos. Com 60 abertos, 60 por semana.

(b) Não, se nada mais mudar. Com entrada igual à saída, os abertos continuam em 60, e o tempo, em três semanas. Para chegar a 20 abertos é preciso, por um período, terminar 40 a mais do que entra. Em doze semanas, isso dá cerca de 3,3 por semana acima da entrada. A meta precisa dizer de onde vem essa diferença: menos chamados repetidos, um mutirão temporário, uma causa eliminada.

(c) Primeira: começar o relógio quando alguém aceita o chamado. Descobre-se comparando a data do primeiro contato com a data de início. Segunda: fechar chamados sem solução e pedir que a pessoa abra outro. Descobre-se contando reaberturas e chamados do mesmo cliente em sequência. Nos dois casos, o balanço com três caixas de saída e a idade do mais velho denunciam a mudança.
:::

::: exercicio 6. Questão de qualificação: a ouvidoria que melhorou
A ouvidoria de uma prefeitura fictícia publica o balanço do trimestre, de 90 dias. Os números são inventados.

| Medida | Valor |
|---|---|
| Manifestações abertas no início | 900 |
| Entraram no trimestre | 1.200 |
| Respondidas no trimestre | 1.050 |
| Abertas no fim | 780 |
| Tempo médio das respondidas | 45 dias |
| Idade média das abertas no início | 120 dias |
| Idade média das abertas no fim | 95 dias |

A nota à imprensa diz: "fila 13% menor, resposta em 45 dias". Uma vereadora pede a você um parecer de uma página. O secretário afirma que "a lei de Little confirma os números". Avalie. Diga o que os dados provam, o que sugerem e o que pedir.
:::
::: solucao
**O balanço.** $900 + 1.200 - 1.050 = 1.050$. Foram publicadas 780. Faltam 270 manifestações, um quarto do que foi respondido. Elas saíram da fila sem constar como respondidas.

**A divisão simples.** O estoque médio, aproximado pelas pontas, é 840. Com 1.050 respostas em 90 dias, $840/(1.050/90) = 72$ dias. Já não combina com 45. A diferença, sozinha, não prova nada: a idade do estoque mudou, e a sobra pode ser grande.

**O teorema com idades.** A idade somada passou de $900 \times 120 = 108.000$ para $780 \times 95 = 74.100$ dias. Caiu 33.900. O tempo total passado na fila durante o trimestre foi de $840 \times 90 = 75.600$ dias. Somados, $75.600 + 33.900 = 109.500$ dias precisam ser o tempo completo de todas as manifestações que saíram, por qualquer porta.

As 1.050 respondidas explicam $1.050 \times 45 = 47.250$. Sobram $62.250$ dias para as 270 que sumiram: **cerca de 231 dias cada uma**.

**O que os dados provam.** Se as sete medidas estão certas e o estoque médio está perto de 840, as 270 não são duplicatas recentes. São, em média, as mais velhas da ouvidoria. Pelas regras da aritmética, a fila encolheu porque os casos antigos saíram sem resposta registrada. A "resposta em 45 dias" descreve quem foi respondido e exclui quem mais esperou.

**O que os dados não provam.** Má-fé. Podem ser manifestações transferidas a outro órgão, arquivadas por falta de contato ou respondidas em outro sistema. O estoque médio também foi aproximado: se ele fosse de 700 em vez de 840, o tempo médio das 270 cairia para cerca de 184 dias. A conclusão qualitativa resiste.

**A frase do secretário.** A lei não confirma os números. Ela os confronta, e a sobra tem nome e idade.

**O que pedir.** A lista das 270, com data de entrada, data e motivo da saída e quem autorizou. Vinte delas, sorteadas, para contato com as pessoas. A partir do próximo trimestre, três contagens de saída: respondida, encaminhada, encerrada sem resposta. E o tempo medido do primeiro contato até qualquer uma das três.

**Critérios de correção (10 pontos).** Fazer o balanço e achar 270 (2). Usar as idades, e não só a divisão (3). Chegar à ordem de 230 dias e dizer de que premissas ela depende (2). Separar prova de suspeita, sem acusar (2). Pedir um dado que decide a questão (1). Perde metade quem aceitar 45 dias como "o tempo da ouvidoria" e também quem declarar fraude.
:::

::: experimento Roteiro de pesquisa pequeno e viável
**Pergunta.** Em quadros públicos de projetos de código aberto, com que tamanho a divisão $L/\theta$ se afasta do tempo médio dos itens terminados, e o quanto disso o envelhecimento explica?

**Dado.** Datas de abertura e fechamento de itens de 30 projetos, por três anos. São públicas e não exigem contato com ninguém. Escolha os projetos por sorteio dentro de faixas de tamanho, e registre a lista antes de olhar os resultados.

**Método.** Para cada projeto e trimestre, calcule $L$, $\theta$, $\overline{W}$ e $(A_T - A_0)/n$. A igualdade é exata, então a soma precisa fechar; se não fechar, há erro no seu programa. O achado está na distribuição da sobra: tamanho, sinal e relação com campanhas de limpeza de itens antigos.

**Ameaças à validade.** Item reaberto tem duas durações possíveis; decida a regra antes. Fechar por inatividade não é terminar. Projeto de código aberto não tem as obrigações de uma secretaria, e a conclusão não viaja sozinha para lá.

**O que mudaria a sua prática.** Se a sobra passar de 20% do tempo médio em boa parte dos trimestres, publicar só a média dos terminados fica difícil de defender.
:::

# lembrar
## Três frases que resumem o que mudou desde a primeira passada
- A divisão mede o tempo de quem terminou **mais** o envelhecimento de quem ficou. Sem olhar a idade, você não sabe qual dos dois está vendo.
- Com a fila crescendo, quem sai conta uma história mais curta do que a de quem chega. Para o balcão, divida pela **saída**.
- O número que encolhe pode ser gente atendida, gente resolvida de outro modo ou gente apagada. O balanço mostra que falta alguém; só o registro diz quem.

## O que ainda se discute
::: debate Vale publicar um tempo de espera?
**A favor.** Informar permite que a pessoa se organize. No hospital de San Mateo, os autores relatam que a previsão mostrada na triagem melhorou a experiência de espera [@ang2016, p. 27]. No Brasil, para o serviço público, informar é obrigação legal [@lei13460, art. 7º].

**Contra, ou com cuidado.** A revisão de Ibrahim reúne modelos em que informar mais pode piorar o conjunto, porque todos correm para o mesmo lugar ou desistem ao mesmo tempo [@ibrahim2018, p. 4 do PDF]. Os autores de San Mateo levantam um risco ético: alguém com sintoma leve e doença grave pode ver a espera longa na internet e ficar em casa [@ang2016, p. 28].

**A leitura desta aula.** Os argumentos contra falam de *onde* e *a quem* informar, mais do que de *se*. Um prazo dito por alguém que pode avaliar o caso é diferente de um painel na estrada.
:::

::: debate O tempo de ciclo mede o quê, em trabalho de conhecimento?
Flournoy e colegas, com dados de 216 organizações, acharam associações na direção esperada e pequenas. Quem programa mais dias por semana tem ciclo mais curto; quem tem mais comentários por revisão, mais longo. Quase toda a variação ficou sem explicação [@flournoy2025, resumo e p. 32]. Os autores concluem que mexer no sistema rende mais que cobrar pessoas.

Os defensores das medidas de fluxo, como os autores do caso da Siemens, respondem com o ganho de previsibilidade depois de limitar o trabalho aberto [@vacanti2014, p. 8]. As duas posições podem ser verdadeiras: um limite de equipe é uma mudança no sistema. O que o estudo grande desautoriza é usar o tempo de ciclo para comparar indivíduos.
:::

## Problemas em aberto, e como atacar cada um
::: aberto Prever a espera em sistemas pequenos e que mudam
A espera do último atendido é um bom previsor em centrais grandes, e ruim em sistemas pequenos ou com demanda variável [@ibrahim2018, p. 4 do PDF]. Quadros de equipe são exatamente isso. **Pergunta:** com 10 a 50 itens abertos, qual previsor simples erra menos para quem chega: a divisão pela saída recente, o percentil do histórico ou uma mistura? **Método:** repetir previsões semana a semana sobre dados passados, sem deixar o futuro vazar. **Dado:** históricos de quadros com pelo menos dois anos. **Ameaça:** os quadros guardados são os das equipes que registram bem.
:::

::: aberto Quanto a entrada responde à fila
Os estudos ingleses mostram inscrições e atendimentos subindo juntos [@newton1995], e não dizem qual puxa qual. **Pergunta:** quando um serviço reduz a espera, quantos pedidos novos aparecem que antes nem seriam feitos? **Método:** comparar unidades que ganharam capacidade em datas diferentes, por razões alheias à demanda. **Ameaça:** a capacidade costuma ir para onde a demanda já crescia. O resultado mudaria o conselho desta aula: se a resposta for alta, terminar mais não encurta a fila, e mesmo assim pode ser a coisa certa, porque atende quem estava calado.
:::

::: aberto O que há dentro da sobra
O serviço de saúde inglês descreve os tipos de remoção não informada e as compara com dados individuais mais detalhados [@nhse2026]. O Nuffield Trust sustenta que, com os dados públicos, não dá para saber quanto da sobra é cuidado prestado [@nuffield2025]. **Pergunta:** que parcela das saídas sem registro teve atendimento? **Método:** auditoria por amostra, com sorteio e contato. **Ameaça:** as pessoas mais difíceis de encontrar são as que mais importam para a resposta.
:::

## O que fazer na segunda-feira
1. Escreva onde o relógio começa e onde termina, na visão de quem pede. Cole a frase no quadro.
2. Conte os abertos, as entradas e as saídas. Faça o balanço. Persiga cada unidade que faltar.
3. Se entradas e saídas diferem pouco, divida e diga o resultado em faixa: "entre três e cinco semanas".
4. Se a fila cresce, divida pela saída e avise que está crescendo.
5. Anote a data de início dos itens que já estão abertos, mesmo que aproximada. A partir daí, você acompanha a idade.
6. Marque o dia de aposentar a estimativa. Com três meses de datas, passe a usar o histórico, como ensina a aula [aula:previsao].

**Quando não usar.** Com menos de uns dez itens terminados no período, a margem engole a resposta. Quando existe data de início e fim de cada item, meça. Quando a pergunta é sobre *um* caso, vá atrás do caso. E nunca use o número para avaliar uma pessoa: ele descreve uma fila, e filas têm muitos donos.

## Um aviso preenchido, para adaptar
O aviso abaixo é o da escola fictícia, na época calma. Cada linha responde a um problema visto nesta aula.

| Linha do aviso | Por que ela está ali |
|---|---|
| "Contamos o tempo desde o dia em que você fez o pedido." | O relógio começa em quem pede |
| "Pedidos simples: em geral, entre uma e três semanas." | Uma faixa por tipo, porque a contagem é pequena |
| "Pedidos que dependem de outra escola: conte com mais de três meses." | O tipo raro ocupa o quadro e merece frase própria |
| "Prazo máximo: a data está escrita no seu protocolo." | Compromisso é diferente de média |
| "Hoje há 24 pedidos abertos. O mais antigo está aqui há 13 semanas e parou esperando documento." | A idade do mais velho, com o motivo |
| "Se passar da data, fale com Noemi, no balcão 2." | Uma pessoa responde |
| "Calculado em 4 de março, com as seis semanas anteriores." | O número tem validade |

Na matrícula, a segunda e a terceira linhas saem e entra uma só: "a fila está crescendo cerca de três pedidos por semana; quem entra hoje pode esperar umas oito semanas". O aviso cabe em meia página, e quem o escreve precisa saber de cor o porquê de cada linha: vão perguntar.

## O que mudaria a conclusão desta aula
A aula defende publicar a estimativa e começar a registrar datas. Um estudo que mostrasse famílias mais prejudicadas por uma média publicada do que por nenhuma informação mudaria o conselho. Não encontramos esse estudo nas buscas feitas aqui, e a ausência pode ser da busca. Enquanto ele não aparece, a defesa se apoia em duas coisas: a pessoa que espera já está decidindo a vida dela com algum número, e o da memória do balcão varia de duas a dez semanas.
