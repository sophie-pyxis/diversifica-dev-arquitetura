# ideia
## Uma empresa nunca escolhe só um sistema
A primeira passada comparou três propostas. Vale olhar de perto o que cada proposta é. Quem diz "escolhemos a B" escolheu quatro coisas, e elas podem falhar separadas:

| O que se escolhe | A pergunta | Quem sofre se falhar |
|---|---|---|
| O produto | faz o trabalho de hoje, com os nossos dados? | quem opera |
| Quem implanta | já fez isto, com estas pessoas? | a equipe do projeto |
| O contrato | o que acontece quando algo dá errado, e no fim? | quem paga |
| A vida depois | quem atualiza a regra fiscal, conserta e atende? | quem ficar |

A lista é desta aula. Ela explica por que duas empresas com o mesmo ERP contam histórias opostas. E mostra onde uma prova com 200 pedidos enxerga bem, na primeira linha, e onde não enxerga nada, nas outras três.

::: definicao Escolha defensável, nesta aula
Uma escolha em que outra pessoa, com os mesmos papéis e um ano depois, consegue dizer por que cada opção saiu, o que se sabia, o que foi suposto e o que faria mudar de ideia. Ela pode dar errado. O que ela não pode é ser impossível de explicar.
:::

## Duas regras de decisão, e a ordem entre elas
A eliminatória e a nota são dois jeitos antigos de decidir. A primeira é **não compensatória**: um zero no que é obrigatório não se paga com nada. A segunda é **compensatória**: uma qualidade compra outra. Escreva $E_1, \dots, E_m$ para as eliminatórias e $v$ para a nota. A regra da Enseada é

$$ \text{escolher } \arg\max_{p \in S} v(p), \qquad S = \{\, p : E_1(p) \wedge \dots \wedge E_m(p) \,\} $$

Uma consequência ajuda na reunião: se entrar uma quarta proposta, ela não muda o "não" de ninguém. A eliminação depende da proposta e da exigência, e nunca das concorrentes. Com notas relativas isso pode falhar, e [aula:ponderar] mostra como.

Kjetil Hansen, Moutaz Haddara e Marius Langseth revisaram os métodos de escolha de ERP. Concluíram que é um problema de muitos critérios, que se costuma combinar mais de um método e que poucos artigos olham só para a fase de escolha [@hansen2023]. No Brasil, a tese de Alberto de Medeiros Júnior propôs um procedimento multicritério para empresas pequenas e médias, partindo de uma dificuldade que quem escolhe conhece: o resultado, bom ou ruim, só aparece muito tempo depois [@medeiros2007].

É essa demora que torna a escolha difícil de aprender. Quem escolhe uma vez a cada dez anos não tem segunda tentativa para corrigir a primeira.

## A proposta que ninguém apresenta: ficar
Três fornecedores mandaram propostas. A quarta opção não manda apresentação, porque ninguém ganha comissão com ela: continuar com o sistema atual. Ela merece a mesma folha, com as mesmas perguntas.

Na Enseada, ficar reprova na hora: o contrato acaba em 14 meses. Em muitas empresas não é assim. O sistema velho emite a nota, devolve os dados porque está em casa, e acerta os 200 pedidos, já que foi ele que os processou. Perde em outras coisas: ninguém novo sabe mexer, a próxima regra fiscal é um projeto, o servidor não tem peça. Escreva-as com número.

Comparar com "ficar" muda o tom da escolha. O sistema novo deixa de competir com um ideal e passa a competir com uma terça-feira conhecida. Às vezes a conclusão é trocar uma parte. Quando a versão perde o suporte, a conta tem prazo e método próprios, em [aula:trocaversao].

## O que quem escolhe diz que pesa
Mark Keil e Amrit Tiwana pediram a gestores de 126 organizações que avaliassem perfis hipotéticos de ERP, 1.008 avaliações ao todo. Função e confiabilidade pesaram mais. Custo, facilidade de uso e facilidade de adaptar também contaram. **Facilidade de implantar e reputação do fornecedor não apareceram como significativas** [@keil2006].

Alexander Benlian e Thomas Hess repetiram a ideia com 358 organizações e incluíram programas de código aberto. Ali, facilidade de implantar e suporte pesavam muito mais para o ERP aberto que para o proprietário [@benlian2010]. A pergunta que o ERP livre provoca é outra: quem me atende?

Guarde uma desconfiança. Nos dois estudos, as pessoas avaliaram fichas, sem chefe, sem prazo e sem vendedor simpático. O próximo estudo mostra gente de verdade escolhendo, e a reputação volta à mesa com força.

## A comparação não estava pronta: foi construída
Neil Pollock e Robin Williams acompanharam por quase um ano uma prefeitura britânica escolhendo um CRM. O livro de método diria: critérios, notas, vencedor. O que eles viram foi uma equipe sem uma régua que servisse às três propostas. Uma não tinha produto pronto. Outra tinha produto e não conseguia mostrá-lo. A terceira tinha um único cliente parecido [@pollock2007].

A equipe foi inventando medidas pelo caminho: cartas de clientes, uma prova técnica, a opinião de uma consultoria de mercado, visitas. Cada medida separava algumas opções e deixava outras embaralhadas. A conclusão dos autores fica no meio de duas caricaturas. A decisão não foi um cálculo. Também não foi só política com planilha por cima: as medidas mudaram de verdade a preferência das pessoas [@pollock2007].

Debra Howcroft e Ben Light, estudando a escolha de um CRM em uma empresa pequena, insistem no outro lado: poder aberto e poder escondido atravessam o processo, entre diretoria, gerência de tecnologia, vendedores, consultores e usuários [@howcroft2006]. As duas leituras convivem. **A régua é feita por pessoas com interesses, e ainda assim, uma vez escrita, ela segura as pessoas.** É por isso que vale brigar pela régua cedo.

## ERP e CRM: duas escolhas, uma ligação
O ERP costuma ser escolhido por quem responde por dinheiro e estoque. O CRM serve a quem passa o dia com clientes. Ben Light, Christopher Holland e Karl Wills compararam comprar tudo de uma casa com montar um conjunto de especialistas, e encontraram diferenças em complexidade de implantação, em alcance das funções, em ajuste ao processo e em manutenção [@light2001]. Não há vencedor geral. Há uma troca: menos ligações para cuidar, ou mais ajuste para quem usa. Se comprar os dois do mesmo lugar compensa é discutido em [aula:erpcrm].

## O que esta aula deixa para as vizinhas
Escrever o pedido de proposta, conduzir a disputa e dar nota em grupo são de [aula:rfp]. Pesos e sensibilidade, de [aula:ponderar]. Comprar, construir ou alugar, de [aula:makebuy]. As linhas da TOTVS, de [aula:totvslinhas]. Implantar, de [aula:implantarerp]. Medir a dependência e planejar a saída, de [aula:lockin] e [aula:saida]. Aqui ficam quatro perguntas: em que ordem testar, o que uma prova prova, como dois sistemas se escolhem juntos e o que os tribunais e auditores encontraram quando alguém escolheu mal.

# imagine
## O que o portão ensina, e quem dirige a van
**Onde acerta.** Dois metros são dois metros. O portão não negocia, não muda de humor e responde antes de alguém se apaixonar pela cor. E o teste custa uma fita métrica. As melhores eliminatórias são assim: baratas, claras e feitas cedo.

**Onde engana.** O portão já existe e é medido por fora. Boa parte das exigências de um ERP foi escrita por alguém, há anos, para um sistema que está saindo. Antes de recusar a van alta, a banda deveria perguntar se vai continuar naquela garagem.

**O que esconde.** A cena não mostra quem dirige. O baterista pensa no portão; quem passa seis horas ao volante pensa no banco. Na Enseada, nove pessoas dirigem esse sistema em portos sem sinal, e nenhuma delas estava na loja.

# preveja
## "Vimos funcionando"
É a frase mais dita depois de uma demonstração. Um tribunal inglês teve de examinar quanto ela vale. O Kingsway Hall, hotel de 170 leitos no centro de Londres, viu duas demonstrações de um sistema de reservas, foi vê-lo em um clube londrino e comprou. Meses depois, rejeitou o sistema.

O juiz descreveu as demonstrações assim: elas mostravam os benefícios e **não** mostravam os problemas, nem os limites, nem como lidar com eles. Sobre a visita, observou que a pressa de um clube não se compara à recepção de um hotel movimentado [@kingsway2010, § 178]. Nenhuma das queixas do primeiro mês tinha aparecido na tela do vendedor. A parte 6 conta o resto.

A previsão certa é modesta. Uma demonstração prova que **existe um caminho** em que aquilo funciona. Não prova que é o seu.

## "Quem já usa recomenda"
Na prefeitura estudada por Pollock e Williams, a equipe recebeu cartas de clientes dos três fornecedores. Eram quase todas elogiosas. Quando contavam um problema, vinha a ressalva: a culpa tinha sido também da casa. Como todas diziam bem, não serviram para separar ninguém [@pollock2007].

Há uma razão estrutural. Quem escolhe a referência é o vendedor. Uma dissertação brasileira sobre três empresas usuárias de ERP mostra o mesmo filtro na pesquisa, e com honestidade: as empresas foram alcançadas por intermédio do fornecedor, e o autor avisa que não dá para generalizar [@maganha2014]. Se a universidade tem de fazer essa ressalva, a sua planilha também.

Peça a lista inteira de clientes do seu porte e escolha você. Peça um que **saiu**. E pergunte a quem opera, e não a quem assinou.

## "No treinamento todo mundo gostou"
Cheri Speier e Viswanath Venkatesh ouviram 454 vendedoras e vendedores de duas empresas que implantaram ferramentas de automação de vendas. Logo depois do treinamento, a opinião era boa. **Seis meses depois, a ferramenta tinha sido amplamente rejeitada**, e faltas e pedidos de demissão tinham aumentado de forma significativa [@speier2002].

É um estudo de 2002, com ferramentas de outra geração, e sem grupo que não tivesse recebido o sistema, até onde o resumo informa. Ele vale como alarme, e não como taxa. Para Lívia, o recado é direto: a prova do CRM não pode terminar no dia do treinamento. Precisa de uma terça-feira de chuva, no porto, na terceira semana.

## "Vou ouvir as três com a mesma cabeça"
Michael DeKay resume uma linha de experimentos: quando alguém começa a preferir uma opção, passa a avaliar a informação seguinte de um modo que favorece a favorita. O efeito costuma ser grande e aparece também com mais de duas opções [@dekay2015]. A proposta apresentada primeiro, se agrada, passa a ser a régua das outras.

::: exemplo Um antídoto barato
Antes de abrir cada proposta, cada pessoa escreve, sozinha, o que a faria dizer não àquela. Depois da apresentação, compara com o que ouviu. Não elimina o efeito. Deixa um rastro que alguém pode questionar, e isso já muda a conversa.
:::

# rodar
## Cento e noventa e um é melhor que cento e oitenta e três?
Na prova, a C acertou 191 pedidos e a B, 183. Oito a mais. Marta pergunta se a diferença é de verdade ou se, com outros 200 pedidos, a ordem poderia se inverter.

A tentação é comparar 95,5% com 91,5%. Isso joga fora a informação mais valiosa: **os pedidos eram os mesmos**. Um pedido que as duas acertaram não separa ninguém, e um que as duas erraram também não. Só interessam os pedidos em que uma acertou e a outra errou. A ideia é de Quinn McNemar, de 1947 [@mcnemar1947].

::: teorema O teste dos pedidos discordantes
Sejam $b$ os pedidos que só a primeira errou e $c$ os que só a segunda errou. Se as duas tivessem a mesma chance de errar, então, dado o total $b + c$, o número $c$ seguiria uma binomial com $b+c$ tentativas e chance $1/2$.
:::

::: demonstracao
Para cada pedido há quatro resultados. Seja $p_{10}$ a chance de só a primeira errar e $p_{01}$ a de só a segunda errar. As chances totais de erro são $p_{10} + p_{11}$ e $p_{01} + p_{11}$; elas são iguais exatamente quando $p_{10} = p_{01}$. Dado que um pedido é discordante, a chance de o erro ser da segunda é $p_{01}/(p_{10}+p_{01}) = 1/2$. Com pedidos independentes, a contagem entre $b+c$ discordantes é binomial.
:::

A B errou 17 e a C errou 9. Quantos erros são **os mesmos pedidos**? A folha de Marta não diz. O programa mostra o quanto isso importa: a última coluna é a chance de ver uma diferença desse tamanho, ou maior, se as duas fossem igualmente boas.

from math import comb


def acaso(so_b, so_c):
    n, menor = so_b + so_c, min(so_b, so_c)
    cauda = sum(comb(n, k) for k in range(menor + 1))
    return min(100, 200 * cauda / 2**n)


print("erram juntas  só a B erra  só a C erra  acaso")
for juntas in [0, 3, 6, 9]:
    so_b, so_c = 17 - juntas, 9 - juntas
    chance = acaso(so_b, so_c)
    print(f"{juntas:12}{so_b:13}{so_c:13}{chance:6.1f}%")

Se os erros caíram em pedidos diferentes, a vantagem da C pode ser sorte: aconteceria em 17 de cada 100 provas. Se os nove erros da C também foram erros da B, quase não há dúvida. **O mesmo placar, duas conclusões.** A informação estava na mesa e foi perdida quando alguém somou as colunas.

```svg alt="Dois quadros com 17 marcas da proposta B e 9 da C. No de cima, todas coloridas, e a chance de ver essa diferença por acaso é de 17%. No de baixo, nove marcas de cada uma são cinzas, restam 8 da B e nenhuma da C, e a chance por acaso cai para 0,8%" legenda="Cada barrinha é um pedido errado. O placar é igual nos dois quadros, 183 contra 191. O que muda é quantos erros caíram no mesmo pedido, e só a tabela linha a linha guarda isso."
<svg viewBox="0 0 400 336" font-family="system-ui"><rect width="400" height="336" fill="#0f1419"/><text x="12" y="30" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">nenhum erro em comum</text><text x="24" y="63" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">B</text><rect x="44.0" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="64.4" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="84.8" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="105.2" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="125.6" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="146.0" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="166.4" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="186.8" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="207.2" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="227.6" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="248.0" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="268.4" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="288.8" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="309.2" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="329.6" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="350.0" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="370.4" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><text x="24" y="99" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">C</text><rect x="44.0" y="80" width="16" height="26" rx="3" fill="#facc15"/><rect x="64.4" y="80" width="16" height="26" rx="3" fill="#facc15"/><rect x="84.8" y="80" width="16" height="26" rx="3" fill="#facc15"/><rect x="105.2" y="80" width="16" height="26" rx="3" fill="#facc15"/><rect x="125.6" y="80" width="16" height="26" rx="3" fill="#facc15"/><rect x="146.0" y="80" width="16" height="26" rx="3" fill="#facc15"/><rect x="166.4" y="80" width="16" height="26" rx="3" fill="#facc15"/><rect x="186.8" y="80" width="16" height="26" rx="3" fill="#facc15"/><rect x="207.2" y="80" width="16" height="26" rx="3" fill="#facc15"/><text x="12" y="140" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">chance por acaso: 17%</text><text x="12" y="180" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">nove erros em comum</text><text x="24" y="213" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">B</text><rect x="44.0" y="194" width="16" height="26" rx="3" fill="#475569"/><rect x="64.4" y="194" width="16" height="26" rx="3" fill="#475569"/><rect x="84.8" y="194" width="16" height="26" rx="3" fill="#475569"/><rect x="105.2" y="194" width="16" height="26" rx="3" fill="#475569"/><rect x="125.6" y="194" width="16" height="26" rx="3" fill="#475569"/><rect x="146.0" y="194" width="16" height="26" rx="3" fill="#475569"/><rect x="166.4" y="194" width="16" height="26" rx="3" fill="#475569"/><rect x="186.8" y="194" width="16" height="26" rx="3" fill="#475569"/><rect x="207.2" y="194" width="16" height="26" rx="3" fill="#475569"/><rect x="227.6" y="194" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="248.0" y="194" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="268.4" y="194" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="288.8" y="194" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="309.2" y="194" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="329.6" y="194" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="350.0" y="194" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="370.4" y="194" width="16" height="26" rx="3" fill="#6aaeff"/><text x="24" y="249" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">C</text><rect x="44.0" y="230" width="16" height="26" rx="3" fill="#475569"/><rect x="64.4" y="230" width="16" height="26" rx="3" fill="#475569"/><rect x="84.8" y="230" width="16" height="26" rx="3" fill="#475569"/><rect x="105.2" y="230" width="16" height="26" rx="3" fill="#475569"/><rect x="125.6" y="230" width="16" height="26" rx="3" fill="#475569"/><rect x="146.0" y="230" width="16" height="26" rx="3" fill="#475569"/><rect x="166.4" y="230" width="16" height="26" rx="3" fill="#475569"/><rect x="186.8" y="230" width="16" height="26" rx="3" fill="#475569"/><rect x="207.2" y="230" width="16" height="26" rx="3" fill="#475569"/><text x="12" y="290" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">chance por acaso: 0,8%</text><text x="12" y="322" font-size="15" fill="#a9b7c6" text-anchor="start">cinza: pedido que as duas erraram</text></svg>
```

Guarde a prova como uma tabela de 200 linhas por três colunas, com certo ou errado e o motivo. É um arquivo pequeno, e responde a perguntas que ninguém fez ainda.

::: limite A conta supõe que os 200 pedidos representam alguma coisa
São de março. A balança de dezembro e a safra que só vem em julho não estão ali. Os pedidos de um mesmo cliente se parecem, e isso enfraquece a independência. O teste diz se a diferença é maior que o acaso **dentro daquela gaveta**. Se a gaveta é a certa, só Valdemar sabe.
:::

## Como se enche uma gaveta de casos feios
Duzentos pedidos sorteados parecem muitos. Se um caso aparece em 1 de cada 100, a chance de ele não estar entre os 200 é $0{,}99^{200} \approx 13\%$. Se aparece em 1 de cada 1.000, é de 82%. **Sorteio encontra o comum. O raro precisa ser convidado.**

Por isso a gaveta tem duas metades. A primeira é sorteada em um mês inteiro, e serve para estimar com que frequência as coisas dão errado. A segunda é escolhida, e serve para descobrir **se** o sistema aguenta. Não some as duas em uma porcentagem só: a metade escolhida é difícil de propósito.

Para achar os casos da segunda, pergunte a cada área:

- qual foi o pedido que mais deu trabalho neste ano?
- o que vocês fazem fora do sistema, em papel ou planilha?
- o que só acontece em dezembro, no fim do mês ou quando alguém está de férias?
- que caso ninguém novo consegue resolver sozinho?

Troque nomes e documentos antes de entregar a gaveta. A lei brasileira de dados pessoais limita o uso ao mínimo necessário para a finalidade [@lgpd2018, art. 6º, III], e uma prova de sistema quase nunca precisa saber quem é o cliente. Confira também a coluna de observações, que costuma guardar um telefone, uma dívida, um apelido.

## O erro que pesa não é o mais frequente
Dos 17 erros da B, 11 sumiram com um ajuste. Sobraram 6 devoluções parciais, que pedem um passo a mais. Seis em 200 parecem 3%. Veja em horas. Se a Enseada tem 24 mil pedidos por ano e 3% têm devolução parcial, são 720. A 15 minutos cada um, dão 180 horas: um mês de trabalho de uma pessoa, todo ano. Se a C erra 9 pedidos no imposto, talvez sejam 9 cargas paradas.

Então a pergunta depois do placar tem três partes: **com que frequência acontece, quanto custa cada vez e quem paga.** Um erro raro que para o caminhão vale mais que um comum que irrita. A nota de 0 a 10 esconde as três.

## Em que ordem perguntar
Havia nove sistemas na lista longa e quatro perguntas: serve ao nosso porte, emite a nota, devolve os dados, passa na prova com os nossos pedidos? Cada resposta custa dias de trabalho. A ordem decide quantos dias se gastam com quem vai sair de qualquer jeito.

::: teorema A ordem mais barata
Cada teste $i$ custa $c_i$ e tem chance $p_i$ de ser vencido, com $0 \le p_i < 1$, e os testes são independentes. Uma proposta para no primeiro que perde. O custo esperado é mínimo quando os testes vão em ordem crescente de
$$ r_i = \frac{c_i}{1 - p_i} $$
:::

::: demonstracao
Tome uma ordem em que $i$ vem imediatamente antes de $j$, e seja $q$ a chance de chegar até ali. Só a contribuição dos dois muda se forem trocados. Com $i$ antes: $q(c_i + p_i c_j)$. Com $j$ antes: $q(c_j + p_j c_i)$. A primeira é menor ou igual quando $c_i + p_i c_j \le c_j + p_j c_i$, ou seja, $c_i(1-p_j) \le c_j(1-p_i)$, que é $r_i \le r_j$. O que vem depois não muda, porque a chance de passar pelos dois é $p_i p_j$ em qualquer ordem. Uma ordem que não seja crescente em $r$ tem algum par vizinho fora de lugar; trocá-lo nunca aumenta o custo, e repetindo a troca chega-se à ordem crescente.
:::

O resultado é conhecido na inspeção de peças em fábrica, com o nome de sequência de testes de menor custo [@kumar2004]. Aqui, cada proposta é uma peça. Os números do programa são inventados.

from itertools import permutations

testes = {"porte": (1, 45), "nota": (3, 60),
          "saída": (5, 50), "prova": (15, 80)}   # dias, % que passa


def dias_esperados(ordem):
    chega, total = 1.0, 0.0
    for nome in ordem:
        dias, passa = testes[nome]
        total += chega * dias
        chega *= passa / 100
    return 9 * total


ordens = sorted(permutations(testes), key=dias_esperados)
for ordem in [ordens[0], ordens[-1]]:
    print(f"{dias_esperados(ordem):5.1f} dias:", " > ".join(ordem))
for nome, (dias, passa) in testes.items():
    print(f"{nome}: {dias / (1 - passa / 100):.1f} dias por saída")

São 51 dias de trabalho em vez de 184, com as mesmas perguntas e os mesmos eliminados. Repare que a prova com dados próprios, a mais reveladora, vem por último: custa quinze dias e reprova pouco. E que a pergunta sobre porte, quase de graça, limpa mais da metade da mesa.

```svg alt="Duas barras de dias de trabalho. Em cima, porte, nota, saída e prova somam 51 dias. Embaixo, com a prova primeiro, somam 184, quase tudo na prova" legenda="O comprimento é o tempo gasto com os nove sistemas, em média. As perguntas e os eliminados são os mesmos. O amarelo encolhe porque, em cima, poucos chegam até a prova. Números inventados."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="12" y="28" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">barato primeiro: 51 dias</text><rect x="12.0" y="42" width="16.8" height="44" fill="#34d399"/><rect x="30.3" y="42" width="23.1" height="44" fill="#6aaeff"/><rect x="54.8" y="42" width="23.3" height="44" fill="#c084fc"/><rect x="79.6" y="42" width="35.4" height="44" fill="#facc15"/><text x="12" y="132" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">prova primeiro: 184 dias</text><rect x="12.0" y="146" width="272.5" height="44" fill="#facc15"/><rect x="286.0" y="146" width="71.6" height="44" fill="#c084fc"/><rect x="359.1" y="146" width="20.4" height="44" fill="#6aaeff"/><rect x="381.1" y="146" width="3.0" height="44" fill="#34d399"/><rect x="12" y="226" width="14" height="14" fill="#34d399"/><text x="32" y="239" font-size="15" fill="#e6edf3" text-anchor="start">porte</text><rect x="108" y="226" width="14" height="14" fill="#6aaeff"/><text x="128" y="239" font-size="15" fill="#e6edf3" text-anchor="start">nota</text><rect x="204" y="226" width="14" height="14" fill="#c084fc"/><text x="224" y="239" font-size="15" fill="#e6edf3" text-anchor="start">saída</text><rect x="300" y="226" width="14" height="14" fill="#facc15"/><text x="320" y="239" font-size="15" fill="#e6edf3" text-anchor="start">prova</text></svg>
```

A conta deixa duas coisas de fora. O tempo do fornecedor também é de alguém, e pedir uma prova de duas semanas a nove empresas para contratar uma é um abuso com cara de rigor. E os testes nem sempre são independentes: um sistema feito para o seu porte talvez também emita a sua nota. Nesse caso, pergunte primeiro o que mais elimina **entre os que sobraram**.

## Quantas eliminatórias uma lista aguenta
Trezentas linhas marcadas "obrigatório" parecem rigor. Faça a conta com nove sistemas e suponha, com generosidade, que cada um cumpra 80% das exigências, de modo independente.

| Eliminatórias | Sistemas que sobram, em média | Chance de não sobrar nenhum |
|---|---|---|
| 2 | 5,8 | quase zero |
| 5 | 2,9 | 3% |
| 10 | 1,0 | 36% |
| 20 | 0,1 | 90% |

A média é $9 \times 0{,}8^k$, e a chance de ninguém passar é $(1 - 0{,}8^k)^9$. Com vinte exigências "inegociáveis", o mais provável é que a empresa negocie alguma às pressas, na última semana, sem registro. **Lista longa não elimina sistemas: elimina a própria regra.** Quem escreve a décima eliminatória deveria dizer qual das nove anteriores aceita transformar em nota.

## O melhor ERP e o melhor CRM podem não formar o melhor par
Outra empresa, também fictícia, já sabe que precisa dos dois. O ERP X custa menos que o Y. O CRM vendido pelo Y é o que sai mais barato, somando o preço e o trabalho que ele deixa no papel. Escolher o melhor de cada lista parece razoável. O programa soma também a ligação entre os dois, em mil reais por cinco anos.

erp = {"X": 1500, "Y": 1700}            # mil reais em 5 anos
crm = {"do X": 260, "do Y": 140, "avulso": 240}
ligar = {("X", "do X"): 0, ("Y", "do Y"): 0,
         ("X", "do Y"): 380, ("Y", "do X"): 380,
         ("X", "avulso"): 100, ("Y", "avulso"): 100}
falta = {"do X": 180, "do Y": 90, "avulso": 0}   # trabalho no papel

contas = {}
for (e, c), ponte in ligar.items():
    contas[e, c] = erp[e] + crm[c] + ponte + falta[c]
for (e, c), total in sorted(contas.items(), key=lambda x: x[1]):
    print(f"ERP {e} + CRM {c}: {total}")

O par feito dos dois campeões, X com o CRM do Y, fica em quinto lugar entre seis. A ligação entre produtos rivais custa 380 e come a vantagem dos dois.

Isso não contradiz o conselho de separar as escolhas. **Teste separado, decida somando.** O dia da vendedora se testa sem pensar no ERP. O estoque se testa sem pensar no CRM. Quando os sobreviventes de cada lista forem conhecidos, monte os pares, com o custo da ligação escrito por quem vai cuidar dela. Com três ERPs e três CRMs são nove linhas. Cabem em uma folha.

## Quanto custa o papel das nove pessoas?
De volta à Enseada. O CRM que não funciona sem sinal custa 90 mil em três anos. O outro, com a ligação, custa 220 mil. A diferença é de 130 mil, e a reunião discute se "vale a pena".

Vire a pergunta. Nove pessoas, 220 dias de trabalho por ano, três anos: são 5.940 jornadas. Dividindo, $130.000 / 5.940 \approx 21{,}90$ reais por pessoa e por dia. **O CRM mais caro se paga se o papel custar mais que isso a cada uma delas.** Trinta minutos digitando à noite, a 45 reais a hora, já são 22,50.

Agora existe uma pergunta que alguém consegue responder: quanto tempo elas gastam de noite? Lívia não precisa convencer ninguém de que a equipe sofre. Precisa de nove relógios e uma semana. E a conta tem um lado que ela não gosta de ver: se forem dez minutos, o dinheiro está do lado do pacote, e o argumento passa a ser outro, como o contato que se perde e a hora de descanso que não é da empresa.

# linhas
## Linha 1: "hoje, em teste" são três palavras de defesa
A eliminatória da nota tem um verbo, um lugar e uma data. "Atende à legislação" não tem nenhum dos três. Reescrever uma exigência até que duas pessoas cheguem à mesma resposta é o trabalho mais útil das primeiras semanas:

| Como chegou | Como ficou |
|---|---|
| "ser aderente à legislação" | emitir, no ambiente de testes, uma nota de peixe com peso real, conferida por Socorro |
| "ter boa integração" | receber um pedido pela interface publicada e devolver o número em até um minuto |
| "ser escalável" | processar os 1.900 pedidos da véspera de feriado, de uma vez, em menos de uma hora |
| "suporte excelente" | responder a um chamado aberto às 22h de sexta, com nota parada |

Repare na última. Ela não pode ser provada em uma sala. Peça o registro de chamados de um cliente parecido, com horário de abertura e de fechamento, e aceite que a resposta seja uma amostra.

No Brasil de agora, a primeira linha tem um capítulo próprio. As regras dos tributos sobre o consumo estão mudando com datas marcadas, e dois sistemas convivem por anos. Além de "emite hoje?", pergunte **como** a regra nova entra: vem em uma atualização, em uma tabela que alguém preenche, ou em um projeto cobrado à parte? Veja [aula:ibscbs].

## Cada eliminatória dá um veto a alguém
"Quem confere é Socorro" parece um detalhe de organização. É uma transferência de poder. A partir dali, uma pessoa do fiscal consegue tirar da mesa uma proposta de quase dois milhões com uma palavra. Isso é bom, desde que todos saibam que aconteceu.

O veto tem três efeitos que ninguém escreve na planilha. Quem o recebe vira o alvo da simpatia dos vendedores: Socorro ganhou três convites para almoço em uma semana. Quem não o recebe tenta conseguir o seu, e a lista cresce por ciúme, e não por necessidade. E quem o tem pode usá-lo por outro motivo, até sem perceber, como o cansaço de aprender uma tela nova.

A defesa é a mesma para os três: a exigência diz **como** se confere, e outra pessoa consegue repetir. Socorro não decide se a A é boa. Ela mostra uma nota emitida ou recusada, com o arquivo. Se um colega fizer o mesmo teste e chegar a outro resultado, o veto cai. **Um veto que se consegue repetir é uma medida. Um que só uma pessoa sabe explicar é uma preferência com cargo.**

## Linha 2: a porta de saída tem quatro dobradiças
"Entregar todos os dados em tabelas" parece completo. Iuri descobriu que faltava o lote. Uma saída utilizável pede quatro coisas:

1. **Os registros**, inclusive os antigos e os cancelados.
2. **O significado**: o que quer dizer o código 7 na coluna situação.
3. **As ligações**: qual fatura veio de qual pedido.
4. **Os anexos**: o arquivo da nota, a foto da avaria, o contrato assinado.

A terceira é a que mais se perde. Quem recebe clientes, pedidos e faturas em três tabelas sem a chave comum tem três listas, e não um histórico. A prova certa é a que Iuri fez, com um passo a mais: carregar os 200 pedidos em outro lugar e responder a uma pergunta de verdade, como "quais cargas saíram do lote 4417?". Prazo, preço e formato são assunto de [aula:clausulas]; o ensaio completo, de [aula:saida].

## Linhas 3 a 5: quanto a saída pesa na conta
A aula somou o custo de sair e inverteu a ordem: A foi de 1,5 para 2,1 milhão, e B de 1,7 para 1,8. Marta levanta a mão. "E se a gente nunca sair?"

É uma boa pergunta, e tem resposta. Seja $s$ a chance de a empresa precisar sair dentro do horizonte. Em milhões, o custo esperado é

$$ A(s) = 1{,}5 + 0{,}6\,s \qquad B(s) = 1{,}7 + 0{,}1\,s $$

As duas se igualam em $s = 0{,}2 / 0{,}5 = 0{,}4$. **Abaixo de 40% de chance de sair, a A é mais barata em média; acima, a B.** Somar a saída inteira, como a aula fez, é supor certeza.

```svg alt="Duas retas. A proposta A começa em 1,5 e sobe até 2,1; a B começa em 1,7 e sobe pouco, até 1,8. Elas se cruzam em 40% de chance de sair" legenda="À esquerda do ponto amarelo a A sai mais barata em média; à direita, a B. Somar a saída inteira, como na primeira passada, é olhar só para a ponta direita do gráfico."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M52 230H384M52 230V36" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M52 205.0L372 55.0" stroke="#f472b6" stroke-width="3.5"/><path d="M52 155.0L372 130.0" stroke="#34d399" stroke-width="3.5"/><path d="M180.0 145.0V230" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><circle cx="180.0" cy="145.0" r="7" fill="#facc15"/><text x="308.0" y="71.0" font-size="18" fill="#f472b6" text-anchor="end" font-weight="700">A</text><text x="327.2" y="159.5" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">B</text><text x="46" y="210.0" font-size="15" fill="#a9b7c6" text-anchor="end">1,5</text><text x="46" y="160.0" font-size="15" fill="#a9b7c6" text-anchor="end">1,7</text><text x="52" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="180.0" y="252" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">40%</text><text x="372" y="252" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><text x="200" y="276" font-size="15" fill="#a9b7c6" text-anchor="middle">chance de precisar sair</text><text x="12" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">custo médio em 5 anos, em milhões</text></svg>
```

Então a decisão da Enseada estava errada? Não, por dois motivos que a média não mostra. O horizonte: em cinco anos a chance talvez seja 20%; em quinze, algum dia todo sistema sai. E o poder: a saída aberta vale mesmo quando ninguém passa por ela, porque muda a conversa na renovação. Quem está preso negocia como preso, e disso trata [aula:lockin].

O que a conta ensina é a honestidade da frase. "A B é mais barata" é falso para muitos futuros. "A B custa 200 mil a mais e nos protege de um futuro em que sair custaria 600" é verdadeiro. A segunda frase resiste a Marta.

## Linha 5: promessa com data também pode ser resposta, se alguém a segurar
A C trocou um "não" por "em oito meses". A Enseada recusou porque não tinha oito meses. Outra empresa, com dois anos de folga, poderia pensar diferente, e há três jeitos honestos de receber uma promessa.

O primeiro é **esperar sem assinar**: marcar uma nova prova para o oitavo mês e seguir conversando. Custa tempo, e não custa liberdade. O segundo é **assinar com condição**: o contrato só começa a valer, e a pagar, quando a nota sair no teste. Poucos fornecedores aceitam. A recusa informa. O terceiro é **perguntar pelo caminho**: quem está fazendo, o que já roda, que parte falta. É a lição do caso da Sky, que a parte 6 conta: um prazo é uma afirmação sobre um cálculo.

O jeito desonesto é o mais comum: marcar "sim, em desenvolvimento" na planilha e somar como se fosse sim.

## Linha 6: dos 17 erros ao anexo do contrato
A prova terminou, e a tabela de erros costuma morrer na apresentação. Ela deveria virar anexo. Para cada tipo de erro, cinco campos: o que acontece, exemplo com o número do pedido, quem conserta, até quando, e como se confere.

Os 11 de peso real viram: "configuração mostrada em 14 de abril; entregue ativada; conferida com os mesmos 11 pedidos". Os 6 de devolução viram uma escolha escrita: ou o fornecedor muda, com data, ou a Enseada aceita o passo a mais e soma as 180 horas por ano ao preço da B. O que não pode é ficar na frase "isso a gente vê na implantação".

## Os pedidos feios não são uma emboscada
Valdemar quer entregar os casos difíceis na hora, para ver o susto. Iuri prefere mandá-los uma semana antes. Os dois testam coisas diferentes.

Na surpresa, aparece o que o sistema faz **hoje**, e também o nervosismo de quem apresenta. Um bom sistema nas mãos de uma analista de seis meses de casa pode ir mal. Com aviso, aparece o que o fornecedor **consegue** fazer com a sua regra, e fica a dúvida de quanto foi maquiado para aquele dia.

A Enseada fez as duas coisas: mandou vinte dos trinta casos antes e guardou dez. A diferença entre os dois resultados virou uma informação que ninguém tinha previsto. E Valdemar abriu a manhã dizendo à analista da B: "Dez destes são novos. Não esperamos que passem todos. Quando travar, nos diga o que você faria". O preço da gentileza foi perder o susto. O ganho apareceu na devolução parcial, quando ela disse "isso o produto não faz, e o contorno é ruim". Um vendedor acuado não diria.

## A linha que falta: quem vai implantar
A folha de Marta não diz quem instala o sistema. Muitas vezes é um parceiro, e não o fabricante. É uma segunda escolha, com eliminatórias próprias:

- as pessoas que vieram à apresentação são as que virão ao projeto? Com que dedicação?
- esse time já implantou **neste** produto, **neste** ramo? Podemos falar com o cliente sem eles na linha?
- quem escreve o que ficou pronto, e quem assina que ficou?
- se o parceiro sair no meio, o que já foi feito pertence a quem?

E uma pergunta que raramente se faz em voz alta: **quem está nos ajudando a escolher ganha se escolhermos um deles?** A auditoria pública da Índia encontrou essa situação em uma fabricante estatal de aeronaves. Uma empresa ligada a ela participou do plano de tecnologia, integrou o grupo que decidiu a compra do ERP e depois recebeu o contrato para implantá-lo. O auditor registrou que a seleção não foi transparente. Registrou também que a empresa não obteve a documentação do desenho do sistema e ficou dependente do fornecedor até para mudanças pequenas [@cag2008, itens 3.7.1.1 e destaques].

Isso não prova má-fé de ninguém. Quem conhece o assunto é, muitas vezes, quem vende o serviço. A defesa é declarar o interesse por escrito e tirar aquela pessoa da votação, sem tirá-la da conversa.

# quebre
## O hotel que viu tudo, exceto o que importava
O caso do Kingsway Hall chegou ao tribunal porque o hotel rejeitou o sistema seis meses depois de instalado e pediu o dinheiro de volta. O pacote tinha custado £49.999 [@kingsway2010, § 3 e 4].

O fornecedor se defendeu com argumentos que você ouvirá um dia: era um produto de prateleira; houve duas demonstrações e uma visita; o hotel teve toda a chance de examinar; até o gerente de tecnologia do hotel tinha trabalhado para o fornecedor; e os problemas vinham de falta de treinamento [@kingsway2010, § 9 a 15].

O juiz decidiu a favor do hotel. Reservas de **grupo** eram parte importante do negócio, e o fornecedor sabia. Alterar a reserva de um hóspede de um grupo exigia mudar a reserva dele e depois a do grupo, em uma longa sequência de passos, impraticável em um balcão cheio [@kingsway2010, § 178 e 222 a 228]. O hotel tinha confiado na recomendação do fornecedor. Os documentos de operação, que mostrariam os limites, não foram entregues antes da assinatura, e as cláusulas que excluíam a responsabilidade não valeram ali [@kingsway2010, § 257 e 258]. A condenação ficou em cerca de £111 mil, bem abaixo do que o hotel pedia em lucros perdidos [@kingsway2010, § 7 e 294 e 295].

Traduza para a Enseada. Reserva de grupo é a devolução parcial: não é o caso mais comum, todo mundo sabe que existe, e ninguém a pediu na tela. **A pergunta que faltou cabia em uma frase: "agora mude um hóspede deste grupo de trinta, com fila".** O hotel ganhou a causa em maio de 2010, três anos e meio depois de instalar o sistema. Vencer um processo não devolve um Natal de reservas erradas.

## Nove meses que ninguém tinha calculado
Em 2000, a operadora de TV britânica Sky fez uma concorrência para um novo CRM. Restaram duas propostas, e ela escolheu a da EDS. O plano era estrear em nove meses e terminar em dezoito. O orçamento de base era de £47,6 milhões. Segundo a Sky, as funções só ficaram completas em 2006, por cerca de £265 milhões [@sky2010, § 4 a 6 e 14 a 19].

A sentença tem mais de dois mil parágrafos, e a Sky perdeu boa parte das acusações: as que falavam de recursos, de custo, de tecnologia comprovada e de método foram rejeitadas [@sky2010, § 2330 a 2334]. Uma ficou de pé. A EDS afirmou ter feito uma análise adequada do **prazo**. Não tinha feito. O juiz concluiu que um diretor sabia disso, que a afirmação foi desonesta e que a Sky escolheu a EDS confiando nela [@sky2010, § 2331].

```svg alt="Linha do tempo de 2000 a 2006. A barra do plano vai do contrato, no fim de 2000, a março de 2002, com 47,6 milhões de libras. A barra do que a Sky relatou vai até março de 2006, com cerca de 265 milhões" legenda="As datas e os valores são os que a sentença atribui ao plano e à própria Sky, no parágrafo 6. A diferença entre as barras não é toda culpa do fornecedor: a sentença rejeitou várias das acusações."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M40 40V196" stroke="#2b3646" stroke-width="1"/><text x="40" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">2000</text><path d="M92 40V196" stroke="#2b3646" stroke-width="1"/><text x="92" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle"></text><path d="M144 40V196" stroke="#2b3646" stroke-width="1"/><text x="144" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">2002</text><path d="M196 40V196" stroke="#2b3646" stroke-width="1"/><text x="196" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle"></text><path d="M248 40V196" stroke="#2b3646" stroke-width="1"/><text x="248" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">2004</text><path d="M300 40V196" stroke="#2b3646" stroke-width="1"/><text x="300" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle"></text><path d="M352 40V196" stroke="#2b3646" stroke-width="1"/><text x="352" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">2006</text><text x="87.8" y="60" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">plano</text><rect x="87.8" y="68" width="65.0" height="30" rx="4" fill="#6aaeff"/><text x="160.8" y="89" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">£47,6 mi</text><text x="87.8" y="136" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">o que a Sky contou</text><rect x="87.8" y="144" width="274.6" height="30" rx="4" fill="#facc15"/><text x="222.0" y="165" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">cerca de £265 mi</text><text x="200" y="246" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">só a afirmação sobre o prazo</text><text x="200" y="266" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">foi julgada desonesta antes do contrato</text></svg>
```

É um caso extremo, e fraude é rara. A lição para quem escolhe é mais cotidiana: **um prazo é uma afirmação sobre um cálculo, e você pode pedir o cálculo.** Que tarefas? Quantas pessoas, de que tipo, em que mês? O que precisa ser verdade para caber? Um fornecedor sério mostra a planilha, com dúvidas marcadas. Quem responde "é a nossa experiência" pode até estar certo, e você ainda não sabe nada.

O caso tem outro lado desconfortável. A Sky tinha anunciado ao mercado financeiro, antes da concorrência, quanto gastaria e que tudo estaria no ar em doze meses [@sky2010, § 14]. Quem publica a resposta antes de fazer a pergunta costuma ouvir a própria voz de volta. Isso não desculpa quem mentiu. Explica por que a mentira era a frase mais fácil de vender.

## A prefeitura em que o sistema estava sempre fora do ar
Volte ao CRM de Pollock e Williams. O fornecedor maior tinha clientes no setor e nome conhecido. A equipe viajou para ver o sistema em uso. "Infelizmente, hoje está fora do ar." Foi a outro lugar, e aconteceu o mesmo. Parte dela voltou a um deles oito semanas depois, e nada. Por fim, a demonstração foi feita por uma linha telefônica, na sede da prefeitura. Funcionou, e mostraram a coisa errada. O fornecedor se retirou [@pollock2007].

O médio impressionou todos com uma prova técnica. Depois alguém perguntou onde o produto estava rodando. Não estava: a prefeitura seria a cobaia. O que uma área tinha achado brilhante, "vão construir para nós", virou o defeito. Ganhou o menor, com um único cliente parecido, que a equipe inteira foi visitar a 200 milhas de distância [@pollock2007].

Os autores notam que ver o sistema funcionando teve um peso maior do que a informação que trazia. Vale para os dois lados. Ver junto alinhou a equipe, e isso tem valor. E uma tarde boa em outra cidade não responde sobre contrato, saída ou imposto. **Quando a sala inteira concorda de repente, pergunte o que a convenceu, e se era isso que faltava saber.**

## O livre não é de graça, e o motivo não é a licença
Juliano Correa e Mauro Spinola acompanharam a adoção de um ERP livre em uma organização não governamental de São Paulo. O custo inicial baixo contou a favor. Na hora de contratar serviço, o valor da hora era parecido com o dos ERPs proprietários, havia poucas consultorias, faltava gente que conhecesse o programa, e a adaptação às regras fiscais brasileiras aparecia tratada de modo pouco claro pelas empresas que a tinham feito [@correa2015].

É um caso só, de uma organização pequena, com o pesquisador dentro do projeto, e as empresas citadas são as daquela época. A pergunta que ele deixa não envelheceu: **quantas pessoas, na minha região, conseguem consertar isto na semana que vem?** Se a resposta for uma, o fornecedor único voltou pela porta dos fundos, e agora tem nome próprio.

Também não é argumento contra o livre. Uma empresa com equipe forte, regra própria e disposição para manter pode preferi-lo com razão. A Enseada recusou porque tem duas pessoas e 14 meses.

## A lista longa também foi escrita por alguém
De onde vieram os nove nomes da Enseada? Quatro de uma busca, três do parceiro que ajudou, dois de um evento. Cada origem tem um filtro. A página de um fornecedor diz a quem ele quer vender: a da TOTVS, por exemplo, apresenta quatro linhas e descreve porte e ramo de cada uma [@totvs2026]. É útil para achar candidatos e não diz nada sobre quem foi atendido mal. O parceiro lembra dos sistemas que sabe instalar. O evento reúne quem pagou o estande.

O sistema que falta nessa lista não aparece como erro. Ninguém o recusou, então ninguém o defende. Um teste rápido: pergunte a duas empresas do seu ramo, que não sejam clientes de nenhum dos nove, o que elas usam e por quê. Se surgir um nome novo, a lista tinha um dono. O que vale não é aumentar a mesa. É saber quem a montou.

## Quando a decisão precisa ser desfeita
Na compra de um ERP para a defesa da Austrália, uma revisão independente encontrou problemas na licitação para escolher quem implantaria. As decisões já tomadas foram anuladas, etapas foram acrescentadas e uma nova banca avaliou tudo outra vez. A auditoria do país considerou o processo, no conjunto, em boa parte eficaz [@anao2021].

Guarde esse exemplo para o dia em que alguém disser que voltar atrás é fracasso. Refazer uma escolha antes de assinar custa semanas. Também custa a cara de quem já tinha anunciado o vencedor, e é por isso que quase ninguém faz. Se a sua régua mudou no meio, há uma saída limpa: escreva o que mudou, avise todos e julgue todas as propostas de novo pela régua nova. Mudar em silêncio para uma só é o que não tem conserto.

## Quem perde quando a escolha dá certo
Uma troca de ERP que cumpre tudo ainda tira algo de alguém. A pessoa do estoque que sabia os atalhos do sistema velho volta a ser iniciante aos cinquenta e poucos anos. A filial que tinha um jeito próprio de dar desconto perde o jeito. O escritório contábil de fora, que digitava as notas, perde o cliente. O dono do sistema antigo, que o manteve de pé por onze anos, vê a foto dele em um slide chamado "situação atual".

Nenhuma dessas perdas é motivo para não trocar. São motivo para **não descobrir na estreia**. Uma pergunta no começo do processo muda a qualidade das outras: "quem fica pior se escolhermos bem?". As pessoas dessa lista costumam ser as que melhor conhecem os casos feios. Se ouvirem primeiro que vão perder e depois que precisam ajudar, entregam os casos fáceis. O que a implantação faz com elas é assunto de [aula:implantarerp].

## Lívia e Iuri: quem acorda quando a ligação cai
Na quinta-feira, Iuri manda a ata da escolha do CRM. No campo de riscos do sistema que Lívia prefere, ele escreveu: "integração complexa; equipe sem capacidade; alto risco de perda de pedidos". No do pacote: "limitações pontuais de uso offline".

Lívia lê no corredor de um porto, com uma barra de sinal. "Limitações pontuais" são nove pessoas dela. Escreve no grupo da diretoria: "Mais uma vez a tecnologia decide como vendas trabalha." Marta responde com um polegar. Ninguém sabe a quem.

Os dois têm um pedaço da verdade, e cada um chamou o seu pedaço de fato.

Iuri não inventou o risco. Ele e um colega cuidam de tudo. Na última integração, foram três madrugadas em um mês, e a filha dele aprendeu a palavra "reprocessar". Mas a ata não diz "quem vai atender de madrugada?". Diz "alto risco", que parece uma medida. É uma objeção técnica verdadeira com um medo dentro, e ele não contou qual era.

Lívia não está sendo difícil. Há dois anos a equipe dela perdeu uma planilha com 300 contatos, e disseram que faltou disciplina. Agora, pela segunda vez, quem trabalha longe do escritório aparece como detalhe. Mas a mensagem no grupo tornou público o que ela ainda não tinha perguntado a ele.

Marta não é neutra. O pacote cabe no orçamento que ela defendeu diante dos sócios.

**O que fazer na sexta de manhã?** Lívia pode levar os 8 cenários à diretoria e pedir que decidam. É legítimo, e ela talvez ganhe: terá o CRM e um colega que fará o combinado, e nada além. Iuri pode corrigir a ata e seguir a escolha dela. Parece generoso, e as madrugadas continuam sem dono. A terceira via é mais lenta: os dois reescrevem os dois campos juntos, antes de qualquer reunião, com uma regra de Marta: **todo risco na ata precisa dizer quem o sente, quando e quanto.**

Levam uma hora e meia. Começa mal. Ele diz que ela o expôs no grupo. Ela diz que sim, e que não faria de novo, e que "limitações pontuais" também foi em público. Aí ela pergunta: "o que acontece com você quando a ligação cai às três da manhã?". Ele conta. Ele pergunta: "o que elas fazem com o papel?". Ela não sabe direito, liga para uma vendedora, põe no viva-voz, e os dois escutam sobre um caderno molhado.

A ata nova diz: "Ligação entre CRM e ERP: se parar à noite, pedidos esperam até as 7h; a espera é aceitável, desde que nada se apague. Quem atende: Iuri e colega, das 7h às 19h, sem plantão. Custo: 12 mil por ano mais 40 mil. Sem uso offline: 9 pessoas digitam à noite; tempo a medir por uma semana."

O risco encolheu porque alguém perguntou se era preciso acordar. E a decisão continua aberta. Se a medida mostrar dez minutos por noite, o pacote de Marta volta a ser a melhor compra, e Lívia concordou com essa regra antes de saber o resultado. Foi o que ela pagou. Iuri pagou de outro jeito: disse à diretora que a equipe dele não aguenta plantão, e essa frase agora está escrita.

O estudo de Howcroft e Light ajuda a dar nome à cena sem chamar ninguém de vilão. Na escolha de um pacote, o poder aparece às claras, em quem vota, e também às escondidas, no modo como o assunto é apresentado [@howcroft2006]. Quem escreve o campo de riscos tem um poder que não aparece no organograma. Pollock e Williams acrescentam a boa notícia: uma medida combinada consegue mudar preferências, inclusive as de quem a escreveu [@pollock2007].

::: exercicio Reescreva dois riscos
Transforme cada frase em um risco com quem sente, quando e quanto. Depois diga que interesse legítimo pode estar por trás dela. (a) "O fornecedor menor é pouco robusto." (b) "Os usuários vão resistir."
:::
::: solucao
(a) "Se o fornecedor fechar, ficamos sem mudança fiscal a partir da próxima data da lei; Socorro sente em até 60 dias; sair custaria cerca de 600 mil. Pedimos o balanço e a cláusula de entrega do código." Interesse possível: quem assina a compra não quer ser cobrado por uma aposta.

(b) "Doze pessoas do estoque passam de 3 para 7 toques por caixa; quem sente é o turno da manhã, no primeiro mês; estimativa a medir com duas delas." Interesse possível: quem lidera o estoque teme a queda de ritmo, e tem razão.

**Correção, de 0 a 5.** Cada risco com pessoa, momento e tamanho (1,5 cada). Interesse dito com respeito, sem acusar (1 cada). Zero no item que trocar um adjetivo por outro.
:::

**Um degrau acima.** Uma principal lê a ata e nota que a palavra "risco" estava fazendo o trabalho de "não quero", e muda o formulário para todos. Uma diretora lê a mesma ata e vê a si mesma. Marta deu a duas pessoas o trabalho de cinco, chamou o pacote de "economia" diante dos sócios e respondeu com um polegar. As duas áreas brigaram pelo que ela não decidiu: quanto a empresa paga para que ninguém atenda telefone às três da manhã. A resposta pode até ser "nada". Precisa ser dela, e dita.

# agora
## A folha da escolha, preenchida
Uma página que outra pessoa entende daqui a um ano. É a da Enseada, com números inventados.

| Campo | Conteúdo |
|---|---|
| Pergunta | qual ERP substitui o atual antes do fim do contrato, em 14 meses? |
| Eliminatórias, e quem confere | nota emitida hoje, em teste: Socorro. Dados de volta em tabelas ligadas: Iuri |
| Quem saiu, e por quê | A: devolve PDF. C: nota em oito meses. Cinco por porte ou ramo; o livre, por equipe |
| O que a prova mostrou | B: 183 de 200; 11 de peso real, 6 de devolução; tabela por pedido guardada |
| O que a prova **não** mostrou | dezembro; suporte de madrugada; quem virá implantar |
| O que supusemos | menos de 24 mil pedidos por ano; regra fiscal entregue em atualização comum |
| O que perdemos | relatórios melhores e 200 mil da A; o acerto maior da C |
| Quem discordou | vendas, sobre a ordem das duas escolhas; registrado com as palavras dela |
| Quando rever | terceiro mês, se as devoluções falharem |
| Interesses declarados | o parceiro que ajudou na lista longa representa a A; não votou |

As linhas que doem são a quinta, a oitava e a última. São também as que salvam alguém dois anos depois.

## Dez semanas, sem parar a empresa
1. **Semana 1. A pergunta de Marta.** "Em que caso diríamos não, mesmo que o resto fosse perfeito?" Cada área traz no máximo duas respostas. Vendas incluída.
2. **Semana 2. Escreva como se confere** cada exigência, e quem confere. A que ninguém souber conferir vira pergunta, e não eliminatória.
3. **Semanas 2 e 3. Encha a gaveta.** Duzentos pedidos sorteados e trinta escolhidos, com a resposta certa ao lado e os nomes trocados.
4. **Semana 3. Lista longa.** Use a página dos fornecedores para saber a quem dizem servir [@totvs2026], e nunca como prova. Porte e ramo primeiro.
5. **Semanas 4 a 6. Eliminatórias**, na ordem mais barata.
6. **Semanas 6 a 8. A prova**, com as duas ou três que restarem. Cada área opera; o fornecedor olha.
7. **Semana 8. Dois clientes** escolhidos por você, de preferência um que saiu.
8. **Semana 9. O ensaio de saída** e os pares com o CRM.
9. **Semana 10. A folha**, com uma leitura em voz alta para quem não participou.

Se alguém trouxer uma exigência nova depois da semana 6, ela pode entrar. Vale para todas as propostas, e fica escrito quem pediu e quando.

## O que perguntar a quem já usa
Quarenta minutos por telefone, com quem opera, sem o fornecedor na linha. Estas perguntas pedem fatos, e fatos são mais difíceis de elogiar:

1. O que vocês ainda fazem fora do sistema?
2. Qual foi a última coisa que parou, e quanto tempo levou para voltar?
3. Quem veio à venda e quem veio ao projeto?
4. O que custou e não estava na proposta?
5. Como entrou a última mudança de lei?
6. Vocês já pediram os dados de volta, ou uma parte deles?
7. O que vocês fariam diferente na primeira semana?
8. Quem aí não gosta do sistema, e por quê?

A oitava é a melhor. Uma empresa que responde "ninguém" está sendo educada.

## Quando não fazer nada disto
Se o sistema novo é alugado por mês, se troca em uma semana e guarda pouca coisa, experimente dois e fique com um. Se a lei ou a matriz já decidiu, não encene uma escolha: use a energia para negociar a saída e a implantação. E se o problema for um processo que ninguém combinou, nenhum ERP o combina por vocês. Resolva a briga antes de comprar o ringue.

## A empresa pequena não precisa de um processo grande
Edward Bernroider e Stefan Koch estudaram como empresas de tamanhos diferentes escolhem ERP. Olharam critérios, pesos, tamanho da equipe, métodos e esforço, e trataram empresas pequenas e grandes como casos distintos [@bernroider2001]. Placide Poba-Nzaou, Louis Raymond e Bruno Fabi acompanharam uma pequena indústria e concluíram que uma gestão muito formalizada **não** foi necessária para reduzir o risco. O que ela tinha eram poucos princípios e práticas seguidos de verdade [@poba2008]. É um caso só.

Para quem é a equipe inteira, a versão curta tem uma tarde e cinco coisas. Duas eliminatórias. Dez pedidos feios, conferidos à mão. Uma ligação para um cliente do mesmo ramo que você mesma achou. A exportação completa, aberta em uma planilha, com uma pergunta respondida. E o nome de quem atende quando a nota não sai. Uma dissertação paulista de 2002, feita com especialistas em implantação, já punha a visita a empresas usuárias entre as etapas críticas da escolha, e dizia que a montagem do grupo que escolhe talvez fosse a mais importante [@paulo2002].

## Uma conversa com Marta, que já gosta da A
"A A é mais bonita, mais barata e a diretora financeira de lá é minha amiga. O que eu perco?"

Uma resposta possível, em um minuto: "Você perde a porta de saída. Em cinco anos, a A custa 200 mil a menos. Se um dia tivermos de sair, custa 600 mil a mais, porque eles devolvem dez anos de pedidos em PDF. A conta empata se a chance de sair for de 40%. Eu não acho que seja tão alta em cinco anos. Acho que em quinze é quase certa, e que até lá eles sabem disso em toda renovação. Se você conseguir que a A escreva no contrato que devolve tabelas, com o ensaio antes da assinatura, eu mudo de lado hoje. Quer fazer essa ligação?"

Note o que essa fala não faz. Não discute a amizade. Não finge que a A é ruim. Diz o número que incomoda a própria tese, os 40%. E transforma a preferência de Marta em um pedido que só ela consegue fazer.

## Exercícios
::: exercicio 1. Eliminatória, nota ou pergunta?
Uma padaria industrial escolhe um ERP. Classifique e reescreva cada exigência para que duas pessoas cheguem à mesma resposta: (a) "rastrear a farinha"; (b) "tela moderna"; (c) "fornecedor sólido"; (d) "folha de pagamento integrada", sabendo que a folha é feita por um escritório externo satisfatório.
:::
::: solucao
(a) Eliminatória: "dado um pão vendido ontem, mostrar o lote da farinha e os outros clientes que o receberam, em até cinco minutos". (b) Nota: "uma pessoa nova registra dez vendas sem ajuda; medir o tempo". (c) Pergunta, até virar algo conferível: balanço, clientes do porte, cláusula se fechar. (d) Fora da lista: resolve um problema que a empresa não tem. **Correção:** um ponto por classe com motivo; um ponto extra se (a) incluir "outros clientes", que é o que se precisa em um recolhimento.
:::

::: exercicio 2. A tabela perdida
Duas propostas foram provadas com os mesmos 120 casos. A P errou 12 e a Q errou 4. (a) Se três casos foram errados por ambas, qual é a chance de ver diferença desse tamanho por acaso? (b) E se nenhum foi comum? (c) O que você pediria antes de decidir?
:::
::: solucao
(a) Discordantes: 9 só da P e 1 só da Q. Com 10 tentativas e chance de meio, $2 \times (1 + 10)/2^{10} = 22/1024 \approx 2{,}1\%$. (b) Discordantes: 12 e 4. $2 \times (1 + 16 + 120 + 560 + 1820)/2^{16} = 5034/65536 \approx 7{,}7\%$. (c) O motivo de cada erro, o custo e quem paga, porque doze erros de centavos podem valer menos que quatro cargas paradas. **Correção:** (a) 2, (b) 2, (c) 1.
:::

::: exercicio 3. Ordene os testes
Quatro testes: referência com cliente, 2 dias, 70% passam; nota fiscal, 4 dias, 50%; saída, 6 dias, 60%; preço dentro do teto, meio dia, 80%. Qual ordem custa menos em média? Que motivo faria você contrariar a conta?
:::
::: solucao
Razões: preço $0{,}5/0{,}2 = 2{,}5$; referência $2/0{,}3 \approx 6{,}7$; nota $4/0{,}5 = 8$; saída $6/0{,}4 = 15$. Ordem: preço, referência, nota, saída. Motivos para contrariar: pedir preço cedo pode ancorar todos em um número antes de saber se o sistema serve; ligar para um cliente gasta a boa vontade dele, e é justo fazer isso só com finalistas. **Correção:** razões (2), ordem (1), um motivo que a conta não vê (2).
:::

::: exercicio 4. O ponto de virada da saída
A proposta M custa 900 e tem saída de 50. A proposta N custa 780 e tem saída de 350. A partir de que chance de sair a M é mais barata em média? O que mudaria se a N aceitasse baixar a saída para 200?
:::
::: solucao
$900 + 50s = 780 + 350s$ dá $s = 120/300 = 40\%$. Com 200, $s = 120/150 = 80\%$: a N passa a ser melhor em quase todo futuro provável. Negociar a saída valeu mais que discutir o preço de entrada. **Correção:** primeira conta (2), segunda (1), a conclusão sobre o que negociar (2).
:::

::: exercicio 5. O argumento da sentença
Uma colega diz: "O hotel de Londres ganhou, então, se a demonstração enganar, o tribunal nos protege. Não precisamos de tanta prova." Responda em até cinco frases.
:::
::: solucao
Uma resposta: "O hotel ganhou em outro país, com outra lei e por fatos bem específicos, entre eles a falta dos documentos de operação [@kingsway2010, § 257 e 258]. Recebeu cerca de £111 mil, bem menos do que pediu, três anos e meio depois. Durante esse tempo, operou mal, trocou de sistema e pagou advogados. A sentença nos ensina o que pedir antes: o caso difícil na tela e os documentos na mão. O que a lei brasileira faria por nós é pergunta para o jurídico." **Correção:** diferença de país e de fatos (2), custo e tempo (1), lição útil antes da assinatura (1), não dar parecer (1).
:::

## Uma questão de qualificação: a cooperativa de laticínios
::: exercicio 6. Cooperativa Serra do Umbu
Fictícia: 640 famílias produtoras, 210 pessoas empregadas. Vai escolher ERP e um CRM para a equipe de 16 técnicos de campo. Os dados discordam, de propósito.

- Proposta 1: 1,9 milhão em cinco anos, ERP e CRM juntos, 25% de desconto até sexta. O CRM funciona sem sinal "na próxima versão".
- Proposta 2: ERP por 1,5 milhão. Na prova, errou 14 de 150 pagamentos a produtores; 13 deles por não aceitar dois donos do mesmo tanque.
- Proposta 3: ERP livre, com um parceiro local de quatro pessoas. Errou 9 dos mesmos 150. Um dos quatro é cunhado do gerente de tecnologia, que contou isso à diretoria por iniciativa própria.
- A consultoria que montou a lista recebe comissão da Proposta 1. Isso apareceu na nota de rodapé da página 38.
- O presidente já disse na rádio local que "em janeiro o produtor recebe pelo celular".
- Duas técnicas de campo pediram para ver o CRM. Ouviram que "a fase de usuários é depois".
- O sistema atual perde a atualização fiscal em 11 meses. As três propostas pedem de 8 a 10.

Escreva uma página: a recomendação, a conta que você faria primeiro, três ações para esta semana e o que faria você mudar de ideia.
:::
::: solucao
**O que toda boa resposta nota.** Pagamento ao produtor é o coração da cooperativa: é a reserva de grupo do hotel. Os 13 erros têm **uma** causa. A pergunta desta semana é se a Proposta 2 aceita dois donos por configuração, por mudança paga ou nunca. A folga é de um a três meses, então o tempo elimina mais que o preço.

**A comissão e o cunhado são casos diferentes.** O gerente declarou cedo e por conta própria; sai da votação e fica na conversa. A consultoria escondeu em um rodapé; a lista longa precisa ser refeita por outra pessoa, mesmo que chegue aos mesmos nomes.

**Caminho A: Proposta 2, com os 13 casos resolvidos e mostrados na tela antes de assinar**, CRM decidido em seis meses, com prova de campo. Defensável. Exige dizer ao presidente que o pagamento pelo celular não sai em janeiro.

**Caminho B: Proposta 3**, se o parceiro mostrar quem atende quando os quatro estiverem de férias, e se houver um segundo parceiro capaz de assumir o código. Defensável com esse seguro.

**Resposta fraca:** aceitar a Proposta 1 pelo desconto, com "próxima versão" no lugar de uma eliminatória. O prazo de sexta é do vendedor. O de 11 meses é da cooperativa.

**Três ações para a semana:** os 14 casos reabertos com o fornecedor 2, um a um; duas técnicas com o CRM na mão, em um dia de curral sem sinal; e uma conversa reservada com o presidente, com uma frase pronta para a rádio que seja verdadeira.

**Critérios, de 0 a 10.** Agrupa os 13 erros (2). Trata os dois conflitos de interesse de modo diferente, com motivo (2). Usa a folga de tempo (1). Recusa a promessa de versão futura (1). Põe as técnicas na prova (1). Cuida da situação do presidente sem humilhar (1). Separa as duas escolhas ou justifica juntá-las (1). Diz o que faria mudar de ideia (1).
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** Os erros encontrados na prova com dados próprios são os mesmos que aparecem nos três primeiros meses de uso?

**Método.** Doze empresas que fizeram prova com casos próprios e guardaram a tabela. Comparar a lista de erros da prova com os chamados abertos nos noventa dias seguintes à estreia.

**Dado.** Tipo de erro, se estava na prova, se foi escrito no contrato, custo estimado por quem opera.

**Análise.** Proporção de chamados previstos pela prova; que tipos nunca aparecem nela; diferença entre casos sorteados e escolhidos.

**Ameaças.** Quem guardou a tabela é mais organizado que a média. Muitos chamados serão sobre treinamento, e não sobre o sistema. E falta o grupo sem prova, então o estudo descreve, e não mede o efeito dela.

# lembrar
## O que está firme, o que foi decidido e o que é aposta
**Demonstrado.** Com os mesmos casos, só os discordantes separam duas propostas. A ordem mais barata de testes independentes segue o custo dividido pela chance de reprovar. O melhor de cada lista pode não formar o melhor par.

**Decidido por juízes, na Inglaterra.** Em um caso, demonstrações que mostravam os benefícios e não os limites, somadas à recomendação do fornecedor, pesaram contra ele [@kingsway2010]. Em outro, afirmar um prazo sem ter feito a análise foi tratado como declaração falsa e desonesta [@sky2010].

**Observado, com limites.** Depois de seis meses, uma ferramenta bem recebida no treinamento foi rejeitada em duas empresas [@speier2002]. Em uma prefeitura, medidas combinadas mudaram a preferência das pessoas [@pollock2007].

**Aposta desta aula.** Casos feios escolhidos por quem opera preveem problemas melhor que listas de funções. Parece razoável, e não encontramos nesta busca um estudo que compare as duas coisas. É a pesquisa proposta acima.

**Até onde lemos.** Das 22 obras desta aula, 12 foram lidas só no resumo, e delas dissemos só o que o resumo traz. As duas decisões inglesas foram lidas em parte: a do hotel, nas conclusões e em boa parte dos fatos; a da Sky, no resumo final e nos trechos citados.

## O que está em disputa
::: debate A escolha é um cálculo ou é política?
**É cálculo.** A maior parte da literatura revisada trata a escolha de ERP como decisão com muitos critérios e procura o método que melhor os combina [@hansen2023].

**É política.** O poder entre diretoria, tecnologia, vendedores, consultores e usuários atravessa cada etapa, às claras ou não [@howcroft2006].

**Como juntar.** Pollock e Williams mostram a régua sendo construída por gente interessada e, depois, segurando essa mesma gente [@pollock2007]. O método não elimina a política. Ele a obriga a escrever.
:::

::: debate Reputação do fornecedor deve contar?
**Não pesou**, nas avaliações hipotéticas de 126 organizações [@keil2006].

**Pesou muito** na prefeitura: uma consultoria disse que nunca tinha ouvido falar de um dos fornecedores, e a frase circulou até derrubá-lo, apesar de a própria consultoria avisar que isso não o tornava ruim [@pollock2007].

**O que decide.** Reputação responde a uma pergunta que a prova não alcança: vocês estarão aqui em dez anos? Use-a para essa, e só para essa. Balanço, clientes do seu porte e cláusula de continuidade respondem melhor.
:::

## Perguntas em aberto
::: aberto Quanto vale uma prova com dados próprios?
Ela custa semanas de gente ocupada e do fornecedor. **Como investigar:** em compras repetidas, como as de redes de lojas ou de órgãos públicos, sortear quais fazem a prova completa e quais fazem a demonstração comum, e comparar chamados e custo no primeiro ano. **Ameaça:** quem fica sem a prova pode fazê-la por conta própria.
:::

::: aberto Uma inteligência artificial pode conduzir a prova?
Ela já consegue gerar casos, preencher telas e comparar resultados. O risco é ela gerar casos parecidos com os que todo mundo já conhece. **Como investigar:** dar a mesma empresa a uma equipe e a um programa, e contar quantos problemas reais do primeiro trimestre cada gaveta teria pegado. **Ameaça:** o fornecedor também usará a ferramenta para treinar a demonstração.
:::

## O que faria esta aula mudar de conselho
Formatos comuns e obrigatórios de saída, que fizessem qualquer ERP devolver dados carregáveis: a segunda eliminatória viraria detalhe. Um estudo com grupo de comparação mostrando que a prova com casos próprios não reduz problemas: dez semanas virariam três. Ou contratos de poucos meses, com troca barata: escolher errado deixaria de custar dez anos, e experimentar venceria analisar.

## Se você guardar quatro frases
1. Elimine com perguntas que alguém consegue conferir hoje.
2. Guarde a prova linha a linha; o placar apaga o que importa.
3. Teste separado, decida somando a ligação.
4. Um risco só entra na ata com quem sente, quando e quanto.
