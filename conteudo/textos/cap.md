# ideia
## O teorema é menor do que a fama
Em julho de 2000, Eric Brewer mostrou em uma palestra um slide com três palavras: consistência, disponibilidade e tolerância a partições. O slide dizia que um sistema de dados compartilhados pode ter no máximo duas [@brewer2000]. Dois anos depois, Seth Gilbert e Nancy Lynch deram a cada palavra um sentido preciso e provaram uma versão da frase [@gilbert2002]. O que se chama de teorema CAP é essa versão. Ela diz menos do que o slide, e é o "menos" que serve para projetar.

::: definicao As três palavras, no sentido da prova
**Consistência**: o objeto é *linearizável*. Existe uma ordem única de todas as operações em que cada uma parece acontecer em um instante, entre o pedido e a resposta. Uma leitura que começa depois do fim de uma escrita devolve o valor dela ou um mais novo.

**Disponibilidade**: todo pedido recebido por um nó que não falhou termina com uma resposta. Não há limite para a demora.

**Tolerância a partições**: a rede pode perder quantas mensagens quiser entre os nós. As outras duas propriedades precisam valer mesmo assim.
:::

As três definições são da seção 2 do artigo [@gilbert2002, seção 2]. A primeira vem de Herlihy e Wing, que chamaram de linearizabilidade a ilusão de que cada operação sobre um objeto compartilhado tem efeito instantâneo [@herlihy1990].

Repare no tipo de cada uma. A consistência é uma propriedade de *segurança*: diz que algo ruim nunca acontece. A disponibilidade é de *progresso*: diz que algo bom acaba acontecendo. A partição não é propriedade do seu programa. É uma hipótese sobre o mundo em que ele roda. Os próprios autores leram o CAP assim dez anos depois: um caso particular de uma tensão mais antiga, a de que não se garantem segurança e progresso juntos em um sistema sujeito a falhas [@gilbert2012, seções 1 e 3].

Dessa leitura sai a primeira correção ao slogan. "Escolher C e A, abrindo mão de P" é escolher uma hipótese, e não um comportamento. Kleppmann recomenda trocar o verbo: um algoritmo não *fornece* tolerância a partições, ele *supõe* que elas podem ocorrer [@kleppmann2015, seção 2.3]. Quem supõe que não ocorrem, e erra, fica sem garantia nenhuma do que o programa fará.

## A mesma letra significa coisas diferentes para autores diferentes
Boa parte das brigas sobre CAP some quando se pergunta de quem é a definição. A tabela junta quatro usos.

| Letra | Fox e Brewer (1999) | Gilbert e Lynch (2002) | Brewer sobre o Spanner (2017) | Uso em operação |
|---|---|---|---|---|
| C | uma cópia só, com transações | objeto linearizável | serializabilidade | "os dados batem" |
| A | quem consome sempre alcança alguma réplica | todo nó de pé responde | 100% para leitura e escrita | fração de pedidos atendidos a tempo |
| P | o todo sobrevive à divisão entre réplicas | mensagens podem se perder à vontade | tolerância a divisões | incidente de rede |

A primeira coluna vem de [@foxbrewer1999, seção 2], a segunda de [@gilbert2002, seção 2] e a terceira de [@brewer2017, p. 1]. A última resume o uso que Kleppmann descreve em termos de engenharia, a disponibilidade como proporção observada de pedidos bem atendidos [@kleppmann2015, seção 2.1].

A diferença na letra A muda conclusões. Pense em três servidores, com dois de um lado da partição e um do outro. Para Fox e Brewer, se cada pessoa ainda alcança *alguma* réplica que a atenda, há alta disponibilidade. Para Gilbert e Lynch, o servidor sozinho precisa responder também. Se ele recusa, o sistema é indisponível, mesmo que 99% das pessoas não percebam nada. O teorema foi provado para a segunda definição. Usá-lo para prever a porcentagem do painel de operação é aplicar um resultado fora das suas hipóteses.

A letra C também engana, por causa da sigla vizinha. Em ACID, o C fala das regras do banco, como "todo pedido tem um cliente". No CAP, fala da ordem das leituras e escritas em um objeto. A nota 3 do artigo de 2002 já avisava que são ideias diferentes [@gilbert2002, nota 3].

## A tensão era conhecida em 1975
A ideia não nasceu com a web. Em janeiro de 1975, Johnson e Thomas descreveram na RFC 677 como manter cópias de um banco de usuários na ARPANET. Ao tratar de travas em uma rede dividida, eles listam três saídas: deixar os dois lados travarem o mesmo item, e violar a disciplina da trava; fazer os dois esperarem, por um tempo que pode ser arbitrariamente longo; ou dar o controle a um centro, de quem os outros passam a depender [@johnson1975]. São a divergência, a recusa e o lado com maioria da nossa história, 25 anos antes da palestra. No mesmo texto há uma definição de consistência entre cópias muito próxima da que hoje chamamos de eventual: se as mudanças param, e há tempo suficiente, as cópias ficam iguais.

Em 1982, Fischer e Michael publicaram um dicionário replicado que abre mão da serializabilidade para continuar atendendo em uma rede pouco confiável, e disseram para que aplicações isso serve, como agendas e correio [@fischer1982]. Em 1985, Davidson, Garcia-Molina e Skeen já reuniam em um levantamento as estratégias para processar transações em bancos divididos, organizadas pelas duas metas em conflito: correção e disponibilidade [@davidson1985].

O que Brewer fez foi dar nome, público e urgência a uma tensão conhecida. O que Gilbert e Lynch fizeram foi provar um caso limite dela. Vale separar os dois méritos, porque o nome pegou mais do que o enunciado.

## Fora da partição, a conta é outra e corre o dia todo
Em 2012, Daniel Abadi observou que muitos bancos da época relaxavam a consistência *o tempo todo*, e que o CAP não explica isso: sem partição, o teorema não proíbe nada. A explicação dele é a latência. Para sobreviver à perda de um centro de dados é preciso copiar os dados para longe. E, com cópias longe, ou se espera a confirmação ou se responde antes dela [@abadi2012, p. 38-39].

Daí o PACELC: se há partição (P), a troca é entre disponibilidade (A) e consistência (C); senão (E, de *else*), é entre latência (L) e consistência (C). A prova de que o argumento vale para os sistemas como eles eram está no caso do PNUTS, do Yahoo. Na partição, ele *recusava* escritas no lado isolado, ou seja, preferia consistência. No dia normal, servia leituras atrasadas para ser rápido [@abadi2012, p. 41]. Um sistema que escolhe C quando a rede quebra e abre mão de C quando ela funciona não pode estar relaxando a consistência por causa do CAP.

O argumento vale até onde não há rede para cair. Kleppmann lembra que a memória de um computador com vários núcleos também não é linearizável: cada núcleo guarda escritas por perto, e outro pode ler o valor antigo. Ninguém espera que um núcleo siga trabalhando desligado dos demais, então o motivo só pode ser velocidade. Ele estende a conclusão a muitos bancos distribuídos [@kleppmann2017, p. 338].

A tabela traz a classificação que Abadi deu às versões *padrão de 2012*. Ela envelheceu como descrição de produtos e continua boa como exercício de leitura.

| Sistema (2012) | Na partição | Fora dela | Rótulo |
|---|---|---|---|
| Dynamo, Cassandra, Riak | atendem e divergem | respondem rápido | PA/EL |
| VoltDB/H-Store, Megastore, BigTable, HBase | recusam | esperam | PC/EC |
| MongoDB | atende, com conserto manual depois | espera | PA/EC |
| PNUTS | recusa escrita no lado isolado | responde rápido | PC/EL |

A classificação é de [@abadi2012, p. 42]. O próprio autor avisa que PC não quer dizer "totalmente consistente": quer dizer que o sistema não piora a consistência que já tinha quando a rede se divide.

## Entre linearizável e "um dia fica igual" há dezenas de paradas
O CAP usa o modelo mais forte de todos para um objeto. Viotti e Vukolić catalogaram mais de cinquenta noções de consistência em sistemas de armazenamento, só entre as que não envolvem transações, e as organizaram por força [@viotti2016]. A pergunta útil passa a ser: até onde dá para subir sem perder a disponibilidade?

Bailis e colegas responderam para bancos de dados com três faixas, no desenho abaixo [@bailis2013, seção 5 e tabela 3]. A faixa do meio depende de uma condição discreta: a pessoa continua falando com a *mesma* cópia. Eles a chamam de disponibilidade grudada (*sticky*). A leitura repetível da faixa de cima é a da definição de Adya, mais exigente do que a do padrão ANSI.

```svg alt="Três faixas empilhadas. Na de cima, indisponíveis na partição: linearizável, serializável, instantâneo e leitura repetível. Na do meio, disponíveis se a pessoa fica na mesma cópia: causal e ler as próprias escritas. Na de baixo, disponíveis em qualquer cópia: leitura confirmada, leituras monotônicas e atomicidade de escrita." legenda="Leia de baixo para cima: a garantia cresce, e a liberdade de responder sozinho diminui. A linha tracejada é a fronteira que o CAP revela, e ela passa bem abaixo de linearizável."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="16" y="16" width="368" height="92" rx="9" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="30" y="40" font-size="16" fill="#fb8b8b" font-weight="700">Precisa conversar: para na partição</text><text x="30" y="66" font-size="15" fill="#e6edf3">linearizável, serializável</text><text x="30" y="90" font-size="15" fill="#e6edf3">instantâneo (SI), leitura repetível</text><path d="M16 118H384" stroke="#facc15" stroke-width="3" stroke-dasharray="9 6"/><rect x="16" y="128" width="368" height="70" rx="9" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="30" y="152" font-size="16" fill="#6aaeff" font-weight="700">Responde, se ficar na mesma cópia</text><text x="30" y="180" font-size="15" fill="#e6edf3">causal, ler as próprias escritas</text><rect x="16" y="210" width="368" height="76" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="30" y="234" font-size="16" fill="#34d399" font-weight="700">Responde em qualquer cópia</text><text x="30" y="258" font-size="15" fill="#e6edf3">leitura confirmada, leituras</text><text x="30" y="277" font-size="15" fill="#e6edf3">monotônicas, escrita em bloco</text></svg>
```

Dois resultados dão nome ao teto da faixa disponível. Mahajan, Alvisi e Dahlin mostraram que nenhuma consistência mais forte do que uma variante da causal, chamada causal em tempo real, cabe em um sistema sempre disponível em que as cópias conectadas convergem, e que essa variante cabe [@mahajan2011, teorema 3.1]. Attiya, Ellen e Morrison chegaram a um teto parecido, a causal *observável*, para registros que devolvem vários valores e sob hipóteses próprias [@attiya2017]. As duas famílias de hipóteses são diferentes, e por isso é mais correto dizer "perto de causal" do que "exatamente causal".

A consequência prática é grande. Entre "todo mundo vê o mesmo valor" e "vale tudo" cabe uma garantia que nunca mostra a resposta antes da pergunta, e que funciona com a rede partida. Como uma cópia atrasada se comporta é assunto da aula sobre réplica e atraso; como maiorias decidem, da aula sobre quórum; como juntar versões, das aulas sobre edição simultânea. Aqui importa saber de que lado da linha a sua operação está.

# imagine
## Onde os guichês ajudam e onde enganam
A história acerta no essencial: o guichê não sabe se o outro vendeu, e nenhuma esperteza local cria essa informação. Ele acerta também ao mostrar que recusar e arriscar são as únicas saídas *naquele instante*.

Ela engana em três pontos. Primeiro, a linha muda é evidente para quem segura o telefone. Um servidor não ouve o silêncio da linha: ele só percebe que a resposta ainda não veio. Uma partição e uma resposta lenta são iguais vistas de dentro, e isso faz parte do teorema, como a parte das linhas mostra.

Segundo, os dois guichês parecem ter o mesmo peso. Em sistemas reais, quase sempre um lado fica com a maioria e segue vendendo. A pessoa no guichê isolado pode atravessar a rua e comprar no outro. Se o defeito que isolou o guichê também isolou a rua, ninguém chegou lá para ouvir a recusa. Brewer usa esse raciocínio para o Spanner: o que interessa é a disponibilidade *diferencial*, ou seja, quantas pessoas estavam de pé e notaram a falta [@brewer2017, p. 2].

Terceiro, a história tem um ingresso só. Com mil ingressos e quinhentos em cada gaveta, os guichês vendem o dia inteiro sem telefone, e a conversa só faz falta no fim. A analogia esconde a saída mais usada na prática: combinar *antes* o que cada lado pode fazer sozinho. O desafio da aula vai por aí.

# preveja
## Os erros de previsão são quase sempre os mesmos quatro
**"A troca só existe na falha."** Quem aprende CAP sem PACELC costuma responder "nada" à pergunta da previsão. Abadi trata essa omissão como a falha principal do uso do CAP em projeto: a troca entre latência e consistência está presente em toda operação, e a outra, só em um evento que ele descreve como relativamente raro [@abadi2012, p. 41].

**"Partição é cabo cortado."** Em 136 falhas de 25 sistemas atribuídas a partições, 29% vieram de partições *parciais*, em que dois grupos não se falam e um terceiro fala com ambos. Outros 2% vieram de tráfego que só passava em um sentido [@alquraan2018, achado 6]. Nesses casos, os servidores discordam até sobre quem está fora do ar.

**"Com clientes de um lado só, não há perigo."** Parece lógico: se ninguém escreve do outro lado, não há conflito. No mesmo estudo, 64% das falhas não precisaram de acesso nenhum ou precisaram de acesso a um lado só [@alquraan2018, achado 5]. O programa tem trabalho próprio, como eleger líder, mover dados e apagar arquivos velhos, e esse trabalho continua durante a partição.

**"Redundância resolve."** Um estudo dos centros de dados da Microsoft encontrou redes com alta confiabilidade no geral e, ao mesmo tempo, redundância que reduzia o impacto mediano das falhas em cerca de 40% [@gill2011]. As duas metades da frase importam: a partição é rara, e a segunda rota não a elimina.

Há um quinto erro, mais sutil, sobre a própria sigla. "Escolha dois de três" sobrevive em trabalhos acadêmicos, embora o debate que se seguiu à palestra tenha concluído que a fórmula engana [@kleppmann2015, seção 2]. Duas dissertações brasileiras que tratam bem de outros assuntos, a de Porto sobre padrões de escalabilidade [@porto2009, seção 2.4] e a de Morceli sobre níveis de consistência do MongoDB [@morceli2024, seção 2.2.4], apresentam o teorema por essa fórmula. São dois exemplos que encontrei, e não uma amostra. Morceli, porém, também apresenta o PACELC, e seus experimentos são um retrato da segunda metade dele, como se verá na parte da falha.

::: exemplo Teste a sua intuição antes de seguir
Um serviço com três cópias perde o contato com uma delas por 45 minutos, seis vezes no ano. Cada escrita com maioria custa 40 ms a mais. O serviço recebe 4 milhões de escritas por dia, e 30% das pessoas ficam do lado isolado. O que pesa mais em um ano: as recusas ou a espera? Anote um palpite. Os números são inventados para a aula, e a conta está na próxima parte.
:::
# rodar
## A partição custa pouco tempo; a espera custa o ano inteiro
O programa da aula mostra quatro casos. Falta o peso de cada um. Chame de $p$ a fração do tempo em partição, de $q$ a fração dos pedidos que chegam ao lado sem maioria, de $n$ o número de escritas no ano e de $\delta$ a espera extra por confirmar com a maioria. Preferir consistência custa, em um ano:

$$ R = n \, p \, q \quad \text{recusas} \qquad\qquad E = n \, (1-p) \, \delta \quad \text{de espera somada} $$

Com os números inventados da previsão, seis partições de 45 minutos dão $p = 270 / 525\,600 \approx 0{,}000514$. São $4$ milhões de escritas por dia, ou $1{,}46$ bilhão no ano. As recusas somam perto de 225 mil, 15 em cada 100 mil escritas. A espera de 40 ms soma perto de 44 horas *por dia*, espalhadas por todo mundo.

O modelo não diz qual lado pesa mais. Ele diz o que é preciso saber para decidir: quanto vale uma recusa e quanto vale um milissegundo *para esta operação*. Em um pagamento com cartão, a pessoa nem nota 40 ms, e a recusa constrange. Em uma busca que faz trinta leituras em sequência, 40 ms viram 1,2 s em cada tela, e a recusa rara se resolve com uma nova tentativa.

O modelo também supõe duas coisas que podem falhar. Os pedidos chegam por igual ao longo do tempo, e uma partição na hora de pico recusa muito mais. E $q$ não depende de $p$, embora o mesmo defeito possa derrubar a internet de quem ficou isolado, o que *reduz* os pedidos que chegam.

## Onde fica o líder decide quem paga a espera
A latência do PACELC não é um número só. Ela depende de onde está a pessoa, onde está quem ordena as escritas e quão longe está a maioria. O experimento usa tempos médios de ida e volta medidos entre regiões de uma nuvem pública e publicados em 2013: 163,4 ms entre São Paulo e Virgínia, 207,8 ms entre São Paulo e Oregon e 82,9 ms entre Virgínia e Oregon [@bailis2013, tabela 1]. São medições antigas. Use-as pela proporção, e meça a sua rede antes de decidir.

::: experimento Três cópias e três lugares para o líder
A escrita vai da pessoa ao líder. Depois, o líder espera a cópia que completa a maioria; ele mesmo já conta como uma. Em cada linha, os três números são de pessoas em São Paulo, Virgínia e Oregon.

```python rodar
ida_e_volta = {("SP", "VA"): 163.4, ("SP", "OR"): 207.8, ("VA", "OR"): 82.9}


def rtt(a, b):
    return 0 if a == b else ida_e_volta.get((a, b)) or ida_e_volta[(b, a)]


def escrita(cliente, lider, copias, sincrona):
    ate_lider = rtt(cliente, lider)
    if not sincrona:
        return ate_lider
    esperas = sorted(rtt(lider, c) for c in copias)
    maioria = len(copias) // 2 + 1
    return ate_lider + esperas[maioria - 1]


copias = ["SP", "VA", "OR"]
for lider in copias:
    linha = [f"{escrita(c, lider, copias, True):6.1f}" for c in copias]
    solta = [f"{escrita(c, lider, copias, False):6.1f}" for c in copias]
    print("líder em", lider, "| com maioria:", *linha, "| sem esperar:", *solta)
```
:::

Leia a coluna de São Paulo. Com o líder em casa, a escrita leva 163,4 ms, porque a cópia mais próxima está na Virgínia. Com o líder na Virgínia, leva 246,3 ms: o pedido sobe até a América do Norte e o líder ainda confirma com o Oregon. Agora leia a coluna da Virgínia: com o líder lá, são 82,9 ms.

Duas lições. A primeira é que "sem esperar" só é de graça para quem mora perto do líder. Quem mora longe paga a viagem de qualquer jeito, e a conversa entre réplicas é um acréscimo. A segunda é que mudar o *lugar* do líder pode valer mais do que enfraquecer a garantia. Escolher onde o dado de cada pessoa mora é a "partição por usuário" que Gilbert e Lynch listam entre as formas de conviver com o teorema [@gilbert2012, seção 4.4].

O piso dessa conta é físico. Entre São Paulo e Singapura, a luz faria a ida e volta em 106,7 ms, e o *ping* medido levou 362,8 ms em média [@bailis2013, seção 2.2]. Engenharia pode atacar a diferença entre os dois números. O primeiro, não.

## Medições: quanto custa de verdade fora da partição
Bailis e colegas compararam um protótipo em que toda operação de uma chave vai para uma cópia mestre com versões que respondem localmente. Em redes de longa distância, a primeira ficou de 10 a 100 vezes mais lenta, e chegou perto de 800 ms por transação com cinco regiões [@bailis2013, seção 6.3]. É um protótipo, com uma carga de teste, e os autores dizem que a intenção era demonstrar a ordem de grandeza, e não avaliar produtos.

No outro extremo, a dissertação de Mauricio Diana, na USP, comparou o mesmo sistema georreplicado com duas garantias: a eventual e a "linha do tempo", em que uma cópia mestre ordena as escritas. O desempenho foi *semelhante* quando os acessos tinham alta localidade [@diana2013]. Os dois estudos não se contradizem. No primeiro, a cópia mestre é sorteada, e a viagem longa é a regra. No segundo, quem usa o dado costuma estar perto do mestre. É a coluna do experimento acima, medida por outra pessoa.

A consistência relaxada também tem um preço medido: a chance de ler algo antigo. Um modelo alimentado com latências reais de duas empresas estimou que, em um dos ambientes, abrir mão do quórum reduzia em 81,1% a latência no percentil 99,9, em troca de uma janela de 202 ms para chegar a 99,9% de leituras atuais [@bailis2012, seção 1]. "Eventual" pode querer dizer um quinto de segundo ou uma hora. Sem medir, ninguém sabe em qual dos dois mundos está.

# linhas
## A prova inteira cabe em uma frase: o lado 2 vê a mesma coisa nos dois mundos
Vamos provar o teorema com cuidado, porque os limites dele estão nas hipóteses.

**Modelo.** Há pelo menos dois nós. Eles só se comunicam por mensagens. Cada nó decide com base no que recebeu e no próprio estado. As mensagens podem se perder. O objeto guarda um valor e aceita `escreve(v)` e `lê()`. O valor inicial é $v_0$.

::: teorema CAP, no modelo sem relógio (Gilbert e Lynch, 2002)
Nenhum algoritmo implementa um objeto de leitura e escrita que seja, em todas as execuções, inclusive naquelas em que mensagens se perdem, disponível e linearizável [@gilbert2002, teorema 1].
:::

::: demonstracao
Suponha que exista um algoritmo assim. Separe os nós em dois grupos não vazios, $G_1$ e $G_2$, e perca todas as mensagens entre eles.

**Mundo A.** Ninguém escreve. Alguém pede `lê()` a um nó de $G_2$. Pela disponibilidade, o nó responde em algum momento. Pela linearizabilidade, a resposta é $v_0$, porque nenhuma escrita aconteceu.

**Mundo B.** Alguém pede `escreve(v_1)`, com $v_1 \neq v_0$, a um nó de $G_1$. Pela disponibilidade, a escrita termina. *Depois* disso, alguém pede `lê()` ao mesmo nó de $G_2$ do mundo A, que de novo precisa responder.

Os nós de $G_2$ não recebem nada de $G_1$ em nenhum dos mundos. O que eles veem é idêntico nos dois casos. Como decidem com base no que veem, fazem os mesmos passos e dão a mesma resposta: $v_0$.

No mundo B, porém, a leitura começou depois do fim da escrita. A linearizabilidade exige $v_1$. A resposta $v_0$ é proibida, e o algoritmo não existe. $\blacksquare$
:::

O argumento é de *indistinguibilidade*, a ferramenta mais usada em provas de impossibilidade nesta área. Repare que ela não fala de velocidade, de linguagem nem de inteligência do programa. Um algoritmo mais esperto não ajuda, porque a informação não chegou.

```svg alt="Dois mundos lado a lado. No mundo A só o lado 2 lê. No mundo B o lado 1 escreve 1 e depois o lado 2 lê. Uma faixa destaca que a linha do lado 2 é idêntica nos dois mundos, então a resposta é a mesma, zero." legenda="Compare as duas linhas amarelas: são iguais. O lado 2 não tem como saber em qual mundo está, então responde o mesmo nos dois. No mundo B essa resposta está errada."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="100" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Mundo A</text><text x="300" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Mundo B</text><path d="M200 12V278" stroke="#334155" stroke-width="2"/><text x="14" y="66" font-size="15" fill="#6aaeff">lado 1</text><path d="M14 86H186M214 86H386" stroke="#6aaeff" stroke-width="3"/><text x="214" y="66" font-size="15" fill="#6aaeff">lado 1</text><rect x="236" y="74" width="74" height="26" rx="6" fill="#6aaeff"/><text x="273" y="92" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">grava 1</text><path d="M14 122H186M214 122H386" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 6"/><text x="100" y="144" font-size="15" fill="#fb8b8b" text-anchor="middle">nada passa</text><text x="300" y="144" font-size="15" fill="#fb8b8b" text-anchor="middle">nada passa</text><rect x="8" y="160" width="184" height="62" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2"/><rect x="208" y="160" width="184" height="62" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="18" y="180" font-size="15" fill="#facc15">lado 2</text><text x="218" y="180" font-size="15" fill="#facc15">lado 2</text><path d="M18 202H182M218 202H382" stroke="#facc15" stroke-width="3"/><rect x="112" y="189" width="66" height="26" rx="6" fill="#facc15"/><rect x="312" y="189" width="66" height="26" rx="6" fill="#facc15"/><text x="145" y="207" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">lê: 0</text><text x="345" y="207" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">lê: 0</text><text x="100" y="252" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">certo</text><text x="300" y="252" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">errado: já era 1</text></svg>
```

O programa abaixo confere o miolo da prova por força bruta. Ele testa as duas respostas possíveis do lado 2 contra os dois mundos, procurando uma ordem única que respeite o tempo real.

```python rodar
from itertools import permutations


def linearizavel(historia, inicial=0):
    """Cada operação é (tipo, valor, inicio, fim)."""
    for ordem in permutations(historia):
        posicao = {op: i for i, op in enumerate(ordem)}
        respeita_tempo = all(
            posicao[a] < posicao[b] for a in historia for b in historia if a[3] < b[2]
        )
        atual, coerente = inicial, True
        for tipo, valor, _, _ in ordem:
            if tipo == "escreve":
                atual = valor
            elif valor != atual:
                coerente = False
        if respeita_tempo and coerente:
            return True
    return False


for resposta in (0, 1):
    mundo_a = [("lê", resposta, 5, 6)]
    mundo_b = [("escreve", 1, 1, 2), ("lê", resposta, 5, 6)]
    print(
        "o lado 2 responde",
        resposta,
        "| ninguém escreveu:",
        linearizavel(mundo_a),
        "| o lado 1 escreveu 1:",
        linearizavel(mundo_b),
    )
```

Cada resposta acerta em um mundo e erra no outro. A saída que falta na tabela é não responder.

## Sem relógio, nem a rede boa salva
O teorema tem um corolário menos citado e mais incômodo. No modelo sem relógio, não existe algoritmo sempre disponível que seja linearizável *mesmo que só se exija isso quando nenhuma mensagem se perde* [@gilbert2002, corolário 1.1].

A razão está na prova. Pegue o mundo B, espere o lado 2 dar a resposta errada e, só então, entregue todas as mensagens atrasadas. Nessa execução nada se perdeu, e a resposta errada já foi dada. O lado 2 não tinha como saber se a mensagem estava perdida ou a caminho.

Com relógios que medem intervalos e um limite conhecido de atraso, o corolário cai, embora o teorema continue de pé [@gilbert2002, seção 4]. O nó espera o limite; se nada veio, conclui que houve perda. É daí que sai o *timeout* de todo sistema real. E sai também a sua fraqueza: redes comuns não prometem limite de atraso. O prazo que você configura é um palpite. Quando ele é curto demais, uma lentidão é tratada como partição, e o sistema escolhe entre recusar e divergir sem que a rede tenha quebrado.

::: limite O que a prova não cobre
Kleppmann examinou as hipóteses e encontrou três frestas [@kleppmann2015, seção 3]. (1) A prova precisa de partições que podem durar *para sempre*. Se toda partição termina, um algoritmo pode esperar o fim dela e ainda ser "disponível", porque a definição não limita a demora. (2) Só nós de pé precisam responder; um algoritmo que desliga o lado menor satisfaz a letra da definição. (3) Com partição eterna, nem a consistência eventual é possível, então o teorema, lido ao pé da letra, não separa "forte" de "eventual".

Nada disso torna o teorema falso. Mostra que ele fala de um caso extremo, e que a intuição prática precisa de prazo. Por isso o autor propõe discutir a *sensibilidade ao atraso*: a operação espera a rede ou não?
:::

## O que sobra é um lado só, e dá para saber qual
A prova diz o que não existe. Ela também indica o melhor que existe.

::: teorema No máximo um lado atende por completo
Em um objeto linearizável, sejam $G_1$ e $G_2$ dois lados que não se comunicam. Se $G_1$ conclui escritas, então $G_2$ não pode concluir nem *leituras*.
:::

::: demonstracao
Suponha que uma leitura termine em $G_2$ sem nenhuma escrita no sistema. Ela devolve $v_0$. Agora faça $G_1$ concluir uma escrita de $v_1$ antes de essa leitura começar. Para $G_2$ nada mudou, então a leitura termina do mesmo jeito e devolve $v_0$, o que é proibido. Portanto, se $G_1$ conclui escritas, a leitura em $G_2$ não pode terminar em nenhum dos casos. $\blacksquare$
:::

A surpresa está na palavra *leituras*. Muita gente recusa escritas no lado isolado e deixa as leituras passarem, supondo que ler não faz mal. Faz, se a promessa era a de valor atual. É preciso mudar a promessa da tela, por exemplo mostrando "saldo das 10h42", ou recusar também.

E qual lado fica? Attiya, Bar-Noy e Dolev mostraram que um registro linearizável pode ser construído só com mensagens, desde que uma maioria dos processos esteja de pé e conectada [@attiya1995]. Duas maiorias não cabem em lados separados, e por isso a regra da maioria escolhe no máximo um. O teorema acima diz que "um lado" é o máximo; este diz que é possível alcançá-lo.

## A metade do PACELC que é teorema
"Fora da partição, latência ou consistência" também tem prova, e ela é mais velha do que o CAP. O resultado de Lipton e Sandberg, de 1988, vale até para uma garantia *mais fraca* que a linearizável: a consistência sequencial. Nela, existe uma ordem única que respeita a ordem de cada processo, mas ninguém exige que ela siga o relógio da parede.

::: teorema Leitura mais escrita não ficam abaixo do atraso da rede
Suponha que toda mensagem leve pelo menos $d$ para chegar. Em uma memória replicada com consistência sequencial, se toda escrita termina em até $w$ e toda leitura em até $r$, então $r + w \ge d$. O enunciado é de Lipton e Sandberg, como apresentado em [@kleppmann2015, seção 4.2.2]; a demonstração a seguir é da aula.
:::

::: demonstracao
Suponha $r + w < d$. Os valores iniciais de $x$ e $y$ são 0. No instante 0, o processo $P$ escreve 1 em $x$ e, ao terminar, lê $y$. No mesmo instante, o processo $Q$ escreve 1 em $y$ e, ao terminar, lê $x$.

Os dois acabam antes de $d$, ou seja, antes de qualquer mensagem enviada a partir do instante 0 chegar. Para $P$, tudo se passa como se $Q$ não existisse. Nesse mundo sem $Q$, a única resposta correta para a leitura de $y$ é 0; então $P$ lê 0. Pelo mesmo motivo, $Q$ lê 0.

Existe uma ordem única que explique os dois zeros? Para $P$ ler 0 em $y$, a leitura de $P$ vem antes da escrita de $Q$. Para $Q$ ler 0 em $x$, a leitura de $Q$ vem antes da escrita de $P$. Somando a ordem de cada processo:

$$ P \text{ escreve } x \to P \text{ lê } y \to Q \text{ escreve } y \to Q \text{ lê } x \to P \text{ escreve } x $$

É um ciclo, e uma ordem não tem ciclos. Portanto $r + w \ge d$. $\blacksquare$
:::

A enumeração completa confirma que o par de zeros não aparece em nenhuma ordem:

```python rodar
from itertools import permutations

P = ["P escreve x", "P lê y"]
Q = ["Q escreve y", "Q lê x"]


def resultado(ordem):
    memoria, lido = {"x": 0, "y": 0}, {}
    for quem, acao, item in (passo.split() for passo in ordem):
        if acao == "escreve":
            memoria[item] = 1
        else:
            lido[quem] = memoria[item]
    return lido["P"], lido["Q"]


contagem = {}
for ordem in permutations(P + Q):
    if ordem.index(P[0]) < ordem.index(P[1]) and ordem.index(Q[0]) < ordem.index(Q[1]):
        r = resultado(ordem)
        contagem[r] = contagem.get(r, 0) + 1
for r in [(0, 0), (0, 1), (1, 0), (1, 1)]:
    print(
        "P leu",
        r[0],
        "e Q leu",
        r[1],
        "->",
        contagem.get(r, 0),
        "das",
        sum(contagem.values()),
        "ordens",
    )
```

A desigualdade dá uma liberdade de projeto que a frase "latência ou consistência" esconde: a soma é que tem piso. Pode-se deixar a leitura instantânea e a escrita pagar tudo, ou o contrário. Para a consistência linearizável essa liberdade acaba, e as duas operações ficam presas ao atraso. A tabela resume os pisos.

| Garantia | Escrita | Leitura | O que muda quando a rede piora |
|---|---|---|---|
| linearizável | cresce com $d$ | cresce com $d$ | tudo fica lento, e depois para |
| sequencial | cresce com $d$ | pode ser local | dá para escolher qual das duas espera |
| causal | local | local | nada para; as cópias se atrasam |

A tabela é de [@kleppmann2015, tabela 1], que reúne resultados anteriores. Ela simplifica: no caso linearizável, o piso exato depende da *incerteza* do atraso, a diferença entre o maior e o menor, e o autor a aproxima de $d$ porque em redes comuns o maior é muito maior que o menor. Um deles é de Attiya e Welch: com relógios só aproximadamente sincronizados, a linearizabilidade custa mais que a consistência sequencial; com relógios perfeitos, as duas custam o mesmo [@attiyawelch1994]. O tempo compartilhado compra latência, e a próxima aula parte daí. Em 2018, Golab ligou os pontos e deu ao PACELC um tratamento formal, apoiado na prova de 2002 e nesses pisos de latência [@golab2018].

## A pergunta que decide por operação: a união pode quebrar a regra?
O CAP fala de leituras e escritas soltas. Seu sistema tem regras de negócio. A ponte entre os dois é a *confluência de invariantes*, tema da tese de Peter Bailis [@bailis2015, capítulo 3].

::: definicao Confluência em relação a uma regra
Um conjunto de operações é confluente em relação a uma regra $I$ quando, para quaisquer dois estados válidos alcançados separadamente a partir de um mesmo estado válido, a união dos dois também satisfaz $I$.
:::

::: teorema Quando dá para não conversar
É possível executar um conjunto de operações com respostas garantidas, sem comunicação durante a operação, com as cópias convergindo e a regra $I$ sempre válida, se e somente se o conjunto é confluente em relação a $I$ [@bailis2014, teorema 1].
:::

A ida é o argumento da partição outra vez. Se existem dois estados válidos cuja união quebra a regra, ponha um de cada lado da rede cortada: cada lado, sozinho, vê uma operação permitida e a aceita. A volta é uma construção: cada lado confere a regra localmente, aceita e junta depois.

O "se e somente se" vale ouro para quem projeta. O CAP diz que leituras linearizáveis pedem conversa. Este diz que uma *regra* pede, ou não, e a resposta muda com a operação. "Saldo nunca negativo" é confluente para depósitos e não é para saques. "Número único" é confluente se cada lado gera o número com o próprio prefixo, e não é se a pessoa escolhe [@bailis2014, tabela 2].

No teste de referência TPC-C, que imita um atacadista, dez das doze regras são confluentes. As exceções envolvem numeração sequencial de pedidos. Tratando esse número à parte, o protótipo dos autores passou de 12 milhões de pedidos novos por segundo em 200 servidores [@bailis2014, seção 1]. O número é de um protótipo em laboratório, sem todas as obrigações de um banco comercial. A proporção de regras que não pedem conversa é o dado mais útil.

Um parente próximo é o teorema CALM: um programa tem versão distribuída, consistente e sem coordenação se, e somente se, é monotônico, isto é, se receber mais informação nunca o obriga a voltar atrás [@hellerstein2020, teorema 1]. "Existe um caminho entre A e B?" é monotônico. "Não existe?" não é, porque uma nova ligação pode desmentir a resposta. Vale como teste rápido: se a sua operação contém um "não há", um "o último" ou um "no máximo", desconfie.

## Uma terceira saída: quebrar a regra e pedir desculpa
A confluência diz se a regra pode quebrar. Falta perguntar quanto custa quando quebra. Kleppmann separa a *atualidade*, ver o valor recente, da *integridade*, não perder nem corromper dados. Observa que muitos negócios toleram violar uma restrição por um tempo e consertar depois, desde que nenhum registro se perca [@kleppmann2017, p. 524-527]. Coordenar reduz as desculpas por inconsistência e pode aumentar as por indisponibilidade [@kleppmann2017, p. 528].

Isso vira conta, com números inventados. Um teatro fica partido, e o lado isolado recebe 200 pedidos. Se recusar, 60% das pessoas não voltam, e cada venda vale 80 reais: perde 9.600. Se aceitar, seis poltronas saem em dobro, e cada desculpa custa 500: perde 3.000. A virada está perto de 19 poltronas repetidas. O modelo exige que os dois lados guardem todas as vendas, porque sem esse registro ninguém sabe a quem pedir desculpa. E não serve quando o dano não se desfaz, como uma dose de remédio aplicada duas vezes.

O livro e o teorema de Bailis respondem a perguntas diferentes. O teorema diz quando a regra vale *sempre* sem conversa. O livro pergunta se ela precisa valer sempre. Essa pergunta é do negócio, e vem antes.

## "Projetado por quem?"
Na conta do teatro, quem decide e quem perde é a mesma empresa. Quase nunca é assim. A cidade, as pessoas e os números desta cena são fictícios.

A rede de acolhimento noturno de uma cidade distribui camas por duas centrais, a Sul e a Norte. Às 19h10 de uma noite fria, a ligação entre elas cai, com 52 camas livres. A Norte fica sem maioria. Até 21h40, a tela de Iolanda responde a cada pedido: "operação indisponível, tente mais tarde". Ela diz isso a 31 pessoas. Nove vão embora e não voltam.

No dia seguinte, Fábio, que mantém o sistema, escreve no relatório: "comportamento conforme o projeto; nenhuma cama foi distribuída em dobro". Iolanda responde com uma linha: "projetado por quem?".

A resposta honesta era: por ninguém. O banco veio de fábrica recusando no lado sem maioria. Fábio manteve o padrão, que de fato protege contra dois ocupantes para uma cama. Ele nunca soube que havia uma decisão a tomar em nome de Iolanda, e ela nunca soube que alguém poderia ter perguntado.

### Aceitar tudo também tinha rosto
Fábio refez a noite no papel. A Sul distribuiu 21 camas durante o corte. Se a Norte tivesse atendido as 31 pessoas às cegas, escolhendo ao acaso entre as mesmas 52, a média seria de $31 \times 21 / 52 \approx 12{,}5$ camas em dobro. Doze pessoas atravessariam a cidade às dez da noite para achar a cama ocupada.

O medo dele era legítimo. A cama em dobro tem foto, nome e culpado. Os nove que foram embora não aparecem em gráfico nenhum. Mas os dois finais são dano, e o segundo só parece neutro porque a máquina disse "não" em vez de alguém dizer.

### Recusar parece não fazer nada
Siu Kit Yeung, Tijen Yay e Gilad Feldman reuniram 21 amostras de estudos sobre isso. Em média, as pessoas julgam o dano por omissão menos grave do que o mesmo dano causado por uma ação: diferença de 0,45 desvio-padrão, com intervalo de 0,14 a 0,77. O efeito é mais forte ao julgar e culpar do que ao decidir [@yeung2021]. Lemos o resumo, e ele traz as ressalvas: poucos estudos, sinais de viés de publicação e indício de que o **papel** da pessoa muda o resultado.

A passagem para o CAP é desta aula. "Na dúvida, recuse" soa prudente em revisão de código porque a recusa parece uma ausência. Para quem segura o telefone na Norte, ela é um ato. O intervalo largo também pede cuidado: nem toda preferência por recusar é viés. Em um saque, a recusa costuma mesmo ser o dano menor.

### Uma regra com dono
Iolanda, Fábio e Regina, a secretária responsável, sentaram por uma hora. Saiu isto:

- toda tarde, 18 das camas livres, as mais próximas da Norte, ficam reservadas a ela; sem ligação, a Norte as distribui sozinha;
- acabada a reserva, Iolanda confirma cama por cama por telefone, uns quatro minutos cada; naquela noite seriam 13 pessoas e 52 minutos;
- às 22h, com ou sem ligação, um telefonema devolve à outra central o que sobrou.

O custo apareceu na primeira semana. Em uma noite tranquila na Norte, cinco camas ficaram vazias até as 22h, com gente esperando na Sul. Regina assinou sabendo disso. A regra **não elimina** a noite ruim. Ela escolhe quem espera, por quanto tempo, e quem responde por essa escolha.

::: exercicio Faça a pergunta sem dizer CAP
Duas rodoviárias emprestam cadeiras de rodas e usam o mesmo sistema. Se a rede cair, uma delas não consegue confirmar quais estão livres. Escreva à gerente do serviço a pergunta que ela precisa responder, em até seis frases.
:::
::: solucao
Uma versão: "Lúcio, algumas vezes por ano as duas rodoviárias vão ficar sem se falar, por minutos ou horas. Nesse tempo, a menor não saberá quais cadeiras a outra já prometeu. Se ela parar de emprestar, quem desembarca ali fica sem cadeira, mesmo com cadeira no depósito. Se emprestar assim mesmo, de vez em quando duas pessoas terão a mesma prometida. Dá para reservar quatro cadeiras só para ela, e aí faltarão quatro na maior em dia cheio. Qual desses três problemas o seu pessoal prefere resolver no balcão, e quem assina?"

**Correção, de 0 a 5.** Descreve a situação sem sigla nem culpa da rede (1). Diz o que acontece com uma pessoa em **cada** resposta, inclusive na recusa (2). Oferece uma saída combinada antes, com o preço dela (1). Pede uma decisão com dono, e não um "de acordo" (1).
:::

**Um degrau acima.** Uma principal procura no sistema todo "indisponível, tente mais tarde" e pergunta quem diz essa frase em voz alta, e a quem. Regina, na cadeira de diretora, descobre a sua parte. Depois de uma reportagem, ela tinha pedido "zero cama em dobro", e o painel que recebia toda segunda mostrava só isso. As recusas não eram contadas. Quem pede um único zero ensina o sistema, e as pessoas, a esconder o resto.

# quebre
## Quarenta e três segundos sem rede, vinte e quatro horas de conserto
Em 21 de outubro de 2018, às 22h52 UTC, uma manutenção em equipamento óptico cortou a ligação entre o principal centro de dados do GitHub na costa leste dos Estados Unidos e o ponto de rede da mesma região. A ligação voltou em 43 segundos. O serviço ficou degradado por 24 horas e 11 minutos [@warner2018].

O relatório publicado pela empresa permite reconstruir a sequência. O programa que escolhe os líderes dos bancos MySQL usava consenso. Durante o corte, os nós da costa oeste e os de uma nuvem na costa leste formaram maioria e promoveram líderes no oeste. O antigo lado leste tinha um curto período de escritas ainda não copiadas. Quando a rede voltou, as aplicações passaram a gravar no oeste. Cada costa ficou com escritas que a outra não tinha, e não havia como voltar atrás com segurança. Um dos conjuntos mais ocupados tinha 954 escritas nessa situação. O oeste já recebia escritas havia quase 40 minutos quando a equipe avaliou as opções, e a decisão foi preservar os dados e aceitar um conserto mais longo [@warner2018].

```svg alt="Linha do tempo. Em cima, a costa leste grava até o corte e fica com um pedaço de escritas não copiadas. Embaixo, a costa oeste passa a gravar depois da troca de líder. As duas partes que só um lado conhece estão destacadas. O corte dura 43 segundos e o conserto dura 24 horas e 11 minutos." legenda="Os blocos rosa são escritas que só um lado conhece. Com um bloco em cada linha, nenhum lado é a cópia certa. As larguras não estão em escala."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="14" y="40" font-size="16" fill="#6aaeff" font-weight="700">leste</text><rect x="70" y="24" width="82" height="26" rx="5" fill="#6aaeff"/><text x="111" y="42" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">copiado</text><rect x="156" y="24" width="34" height="26" rx="5" fill="#f472b6"/><text x="196" y="42" font-size="15" fill="#f472b6">só no leste</text><text x="14" y="126" font-size="16" fill="#34d399" font-weight="700">oeste</text><rect x="70" y="110" width="82" height="26" rx="5" fill="#34d399"/><text x="111" y="128" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">copiado</text><rect x="236" y="110" width="150" height="26" rx="5" fill="#f472b6"/><text x="311" y="128" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">só no oeste</text><path d="M190 58V166M232 58V166" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 5"/><path d="M198 82l24 18m0-18l-24 18" stroke="#fb8b8b" stroke-width="4"/><text x="211" y="186" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">43 s de corte</text><rect x="70" y="206" width="316" height="30" rx="6" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="228" y="227" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">24 h 11 min de conserto</text><text x="228" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">tempo para juntar as duas histórias</text></svg>
```

O caso ensina porque ninguém errou um comando. O consenso funcionou: a maioria elegeu um líder só. O problema estava uma camada abaixo. A troca de líder era decidida por maioria, e a cópia dos *dados* não era: o líder antigo confirmava escritas antes de a outra costa recebê-las. Decidir quem manda com consistência forte e replicar o que ele manda sem ela abre exatamente a janela do código da aula.

::: experimento A mesma queda com duas regras de confirmação
O líder L1 recebe 20 escritas por segundo e copia para L2 com 60 ms de atraso. A rede cai em $t=0$. Após 30 segundos sem contato, L2 assume. Mudam a duração do corte e a regra: confirmar sozinho, ou só com a outra cópia. Todos os números são inventados.

```python rodar
def simular(corte, detecta, atraso, regra, ritmo=20, total=3000):
    """Tempo em segundos. O líder L1 replica para L2 com `atraso`; a rede cai em t=0."""
    so_l1, so_l2, recusadas = 0, 0, 0
    lider = "L1"
    for tick in range(-total, total):
        t = tick / ritmo
        ligado = not 0 <= t < corte
        if lider == "L1":
            if ligado:
                chegou_em = t + atraso
                if 0 <= chegou_em < corte:
                    so_l1 += 1
            elif regra == "maioria":
                recusadas += 1
            else:
                so_l1 += 1
        else:
            so_l2 += 1
        if not ligado and t >= detecta and lider == "L1":
            lider = "L2"
    return so_l1, so_l2, recusadas


for regra in ("confirma sozinho", "maioria"):
    for corte in (10, 43):
        l1, l2, nao = simular(corte, 30, 0.06, regra)
        print(f"{regra}, corte de {corte} s: só em L1 {l1}, só em L2 {l2}, recusadas {nao}")
```
:::

Com corte de 10 segundos, L1 continua líder e copia o que faltava quando a rede volta. Não há conflito: um lado só tem *a mais*. Com corte de 43 segundos, a troca acontece, e há 602 escritas de um lado e 2.399 do outro. Com a regra da maioria sobra uma escrita em trânsito, que ninguém confirmou ao cliente, e 601 pessoas ouviram "não". Os dois finais têm preço. A diferença é quando ele é pago, e se alguém o escolheu.

O GitHub anunciou que impediria a promoção de líderes para outra região [@warner2018]. Em termos desta aula, decidiu que, naquele caso, parar é melhor do que atravessar o país com uma cópia incompleta.

## O que 136 falhas reais mostram
O estudo mais amplo que encontrei reuniu 136 falhas ligadas a partições em 25 sistemas, entre bancos, filas, sistemas de arquivos e gerenciadores de recursos [@alquraan2018]. Os números que mais importam para projeto:

- 80% tiveram impacto catastrófico, e perda de dados foi o mais comum, com 27%;
- 90% foram silenciosas, sem erro nem aviso a quem usava;
- 88% podiam ser provocadas isolando um único nó;
- 40% passaram pela eleição de líder, e a falha típica foi a convivência de dois líderes;
- 21% deixaram dano que continuou depois que a rede voltou.

Essas porcentagens pedem cuidado. O conjunto junta 88 relatos de sistemas públicos de acompanhamento, 16 de testes do projeto Jepsen e 32 que os próprios autores provocaram com sua ferramenta [@alquraan2018, seção 3]. É uma amostra de falhas *relatadas ou caçadas*, e não das partições que aconteceram no mundo. Ela não diz que 80% das partições causam desastre. Diz que, quando um sistema falha por causa de uma, a falha costuma ser grave e calada.

O resultado que mais mexe com o CAP é outro. Vários desses sistemas prometiam consistência forte e usavam protocolos com base teórica, com ajustes próprios. O teorema diz que uma das duas coisas é possível, e não que o seu programa entrega alguma. É comum perder as duas.

O mesmo grupo estudou depois 51 falhas de partição *parcial* em 12 sistemas. Quase três quartos foram catastróficas, e 84,3% silenciosas. Os autores notam que o limite teórico conhecido trata da divisão completa e não se aplica a esse caso, já que existe um caminho entre todos os nós, passando por um terceiro [@alfatafta2020, seção 1 e achados 1 e 2]. A resposta que propõem é desviar o tráfego por esse terceiro. Aí, a melhor reação à "partição" não é recusar nem divergir: é perceber que ela não separou ninguém.

O programa a seguir reproduz, em miniatura, uma das falhas descritas: a liderança que fica trocando de mão sem parar. A e B não se falam, e C fala com os dois.

```python rodar
def rodadas(ligados, confere, total=8):
    lider, termo, historia, trocas = "A", 1, [], 0
    for _ in range(total):
        historia.append(lider)
        for no in ("A", "B", "C"):
            sem_contato = no != lider and frozenset((no, lider)) not in ligados
            if not sem_contato:
                continue
            votos = [no]
            for outro in ("A", "B", "C"):
                if outro != no and frozenset((no, outro)) in ligados:
                    ouve_lider = outro == lider or frozenset((outro, lider)) in ligados
                    if not (confere and ouve_lider):
                        votos.append(outro)
            if len(votos) >= 2:
                lider, termo, trocas = no, termo + 1, trocas + 1
                break
    return " ".join(historia), trocas, termo


parcial = {frozenset("AC"), frozenset("BC")}
for confere in (False, True):
    historia, trocas, termo = rodadas(parcial, confere)
    print(
        "C confere antes de votar:", confere, "| líder por rodada:", historia, "| trocas:", trocas
    )
```

Sem conferência, B não ouve A, pede votos a C e ganha. Na rodada seguinte, A não ouve B, pede votos a C e ganha de volta. O sistema passa o tempo elegendo líderes. O conserto é C recusar o voto enquanto ainda ouve o líder atual. Ele tem custo: B fica sem atendimento, embora C esteja ao lado. O estudo descreve essa defesa e as suas limitações em sistemas reais [@alfatafta2020, seção 5].

## Escolher disponibilidade também tem dados
A Amazon projetou o Dynamo para um carrinho de compras que sempre aceita escritas, deixando a junção de versões para a leitura [@decandia2007, seção 2.3]. Em 24 horas de medição do carrinho, 99,94% das leituras viram uma versão só. As versões divergentes vieram menos de falhas e mais de escritas simultâneas, muitas delas feitas por robôs [@decandia2007, seção 6.3].

O dado corrige uma imagem comum. A divergência, nesse caso, foi rara, e a causa principal não foi a partição. O dado também tem dono: um dia, um serviço, uma empresa, e autores que construíram o sistema. Um campo que muitas pessoas editam ao mesmo tempo teria outra proporção.

Quinze anos depois, a mesma empresa descreveu o DynamoDB, outro sistema, com um líder por grupo de cópias. As escritas são confirmadas quando um quórum as grava, e a leitura pode ser forte, pelo líder, ou eventual, por qualquer cópia [@elhemali2022, seção 3]. O produto inteiro não cabe em uma etiqueta CP ou AP. A etiqueta é da *operação*, como na decisão desta aula.

## A configuração que parece forte e não é
Na dissertação de mestrado de Caio Morceli, na UFSCar, 21 combinações de parâmetros de consistência do MongoDB passaram por dez baterias cada uma, com uma carga que simula uma economia fechada: o dinheiro muda de conta, e o total não pode mudar [@morceli2024, capítulo 5]. As combinações mais fracas foram mais rápidas e deixaram o total errado. Até aí, é o PACELC com números.

O achado útil é outro. Combinações que esperavam as três cópias na escrita *ainda* terminaram com inconsistência quando a leitura ia para uma cópia secundária. O autor conclui que a garantia na escrita não é suficiente sozinha [@morceli2024, capítulo 5]. A garantia é do par escrita e leitura. Quem ajusta um lado e esquece o outro paga a latência e não leva a consistência. O estudo usou um agrupamento pequeno e uma carga; não autoriza conclusões sobre outras versões do produto.

## "Praticamente CA" é uma medição, e não uma exceção ao teorema
Eric Brewer escreveu em 2017 que o Spanner é, tecnicamente, um sistema CP, e que na prática as pessoas podem tratá-lo como se fosse CA. O argumento é quantitativo: a disponibilidade observada passa de cinco noves, e só 7,6% dos incidentes internos vieram da rede [@brewer2017, p. 1-3]. Um serviço aparentado, o Chubby, teve 99,99958% de disponibilidade média, contando as quedas de 30 segundos ou mais [@brewer2017, p. 2]. Isso dá cerca de 2,2 minutos por ano.

O autor declara o próprio viés, já que trabalha na empresa. Declara também a condição que sustenta o número: uma rede mundial privada, com pelo menos três fibras independentes por centro de dados em geral, e anos de operação [@brewer2017, p. 1 e 3]. O texto diz com todas as letras que os relógios sincronizados *não* são o que garante essa disponibilidade. Quem copia o banco sem copiar a rede leva o CP e não leva o "praticamente".

::: debate Vale a pena continuar usando o CAP?
**Kleppmann** acha que não: as definições se contradizem, a versão provada não corresponde à intuição, e termos como CP e AP deveriam ser abandonados em favor da sensibilidade ao atraso [@kleppmann2015, seções 4 e 5]. No livro de 2017, ele é mais generoso com a história: credita ao CAP ter incentivado novos desenhos de banco, e ainda assim conclui que hoje é melhor evitá-lo [@kleppmann2017, p. 337-338].

**Brewer** defende o papel histórico: o objetivo era fazer projetistas levarem a troca a sério, e ela só é cobrada durante a partição [@brewer2017, p. 1].

**Lee e colegas** ficam com a ideia e trocam as letras: medem inconsistência e indisponibilidade em unidades de tempo e obtêm o CAP como caso limite [@lee2021].

**Leitura desta aula, e não dos autores:** os três têm razão sobre usos diferentes. Como *prova* de que uma promessa é impossível, o CAP é imbatível: encerra em um minuto a proposta de "saldo exato nos dois lados, sempre, sem conversa". Como *descrição* de produtos, ele atrapalha. Como *ferramenta de dimensionamento*, é preciso ir ao PACELC e aos seus números.
:::

## A métrica que esconde a recusa
Se a decisão é recusar no lado isolado, alguém precisa enxergar as recusas. A taxa de sucesso, a métrica mais comum, tem dois defeitos que Hauer e colegas demonstraram com dados do Google. Ela pesa mais quem usa mais, e a diferença entre pessoas chegava a mil vezes. E supõe que ninguém muda de comportamento durante a falha, quando muita gente desiste e para de tentar, o que faz o problema parecer menor [@hauer2020, seção 1].

Na partição, os dois defeitos se somam. O lado isolado é menor, e quem está nele desiste. Uma média de 99,99% convive com uma cidade inteira sem atendimento. Meça por lado e por pessoa, e não só no total.
# agora
## Exercícios, do reconhecimento à prova
::: exercicio Quem precisa conversar?
Para cada caso, diga se a operação pode ser aceita dos dois lados de uma partição sem quebrar a regra. (a) Registrar um depósito, com a regra "saldo nunca negativo". (b) Vender a última poltrona, com a regra "uma pessoa por poltrona". (c) Curtir uma foto, com a regra "o total só cresce". (d) Demitir uma das duas plantonistas, com a regra "sempre há ao menos uma de plantão". (e) Emitir uma nota com número escolhido pelo sistema, com a regra "números não se repetem". (f) A mesma nota, com a regra "números sem buracos".
:::
::: solucao
(a) Pode: dois depósitos válidos, somados, só aumentam o saldo. (b) Não pode: cada lado vende a mesma poltrona a uma pessoa. (c) Pode. (d) Não pode: cada lado demite uma e vê a outra de plantão; juntos, ficam sem nenhuma. (e) Pode, se cada lado usar o próprio prefixo ou a própria faixa. (f) Não pode: para não deixar buraco é preciso saber quantas notas o outro emitiu. Compare (e) e (f): uma palavra na regra, "sem buracos", obriga o sistema a conversar em toda emissão. Vale perguntar ao negócio se ela é mesmo necessária.
:::

::: exercicio A conta do ano
Um serviço recebe 500 mil escritas por dia. A maioria custa 25 ms a mais por escrita. Há em média quatro partições por ano, de 30 minutos cada, com 20% dos pedidos no lado menor. (a) Quantas recusas por ano? (b) Quanta espera somada por ano? (c) O negócio diz que cada recusa custa R\$ 6 em atendimento. Quanto precisaria custar cada segundo de espera para as duas opções empatarem?
:::
::: solucao
$n = 500\,000 \times 365 = 182{,}5$ milhões; $p = 120 / 525\,600 \approx 0{,}000228$. (a) $n\,p\,q \approx 182\,500\,000 \times 0{,}000228 \times 0{,}2 \approx 8\,333$ recusas. (b) $n\,(1-p)\,\delta \approx 4{,}56$ milhões de segundos, perto de 1.267 horas. (c) A pergunta tem uma armadilha: recusa e espera são custos da *mesma* opção, a consistência. Somados, eles se comparam ao custo da outra opção, que é desfazer divergências. Se a pessoa insistir na conta, as recusas custam perto de R\$ 50 mil por ano, e um custo igual em espera exigiria R\$ 0,011 por segundo. Falta o dado que decide: quantas escritas divergentes haveria e quanto custa consertar cada uma.
:::

::: exercicio A relação entre atraso, inconsistência e indisponibilidade
No teorema de Lee e colegas, a indisponibilidade no nó $i$ é $\bar{A}_i = \max(O_i, \max_j (L_{ij} - \bar{C}_{ij}))$, em que $O_i$ é a demora própria do nó, $L_{ij}$ é a latência aparente de $j$ até $i$ e $\bar{C}_{ij}$ é a inconsistência tolerada, tudo em tempo [@lee2021, teorema 1]. Uma tela aceita dados com até 200 ms de atraso, e $O_i = 5$ ms. (a) Qual a indisponibilidade com $L = 40$ ms? (b) E com $L = 350$ ms? (c) E em uma partição? (d) Como obter o CAP daqui?
:::
::: solucao
(a) $\max(5, 40 - 200) = 5$ ms: a tolerância absorve o atraso, e a tela responde na hora. (b) $\max(5, 350-200) = 150$ ms de espera. (c) $L \to \infty$: a espera cresce sem limite, ou a tela aceita uma inconsistência sem limite. (d) O CAP é o caso $L = \infty$ com $\bar{C} = 0$. A fórmula mostra algo que o CAP não mostra: *uma tolerância pequena e declarada elimina quase toda a espera do dia normal*. Repare ainda que $L$ inclui o erro de sincronização entre os relógios. Um relógio ruim se comporta como uma rede lenta [@lee2021, seção 3.5].
:::

```svg alt="Gráfico da espera em função do atraso da rede. Três linhas: tolerância zero sobe junto com o atraso desde o início; tolerância de 100 milissegundos fica plana até 100 e depois sobe; tolerância de 200 fica plana até 200 e depois sobe." legenda="Cada linha é uma tolerância à leitura antiga. A parte plana é o dia normal, em que ninguém espera. À direita, a partição: todas sobem, porque nenhuma tolerância finita vence um atraso infinito."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M56 20V226H386" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="62" y="30" font-size="15" fill="#a9b7c6">espera de quem pede</text><path d="M56 220L256 70" stroke="#fb8b8b" stroke-width="4" fill="none"/><path d="M56 220H146L346 70" stroke="#facc15" stroke-width="4" fill="none"/><path d="M56 220H236L380 112" stroke="#34d399" stroke-width="4" fill="none"/><text x="196" y="64" font-size="15" fill="#fb8b8b" font-weight="700">tolera 0</text><text x="300" y="60" font-size="15" fill="#facc15" font-weight="700">100 ms</text><text x="336" y="106" font-size="15" fill="#34d399" font-weight="700">200 ms</text><path d="M146 220V230M236 220V230" stroke="#94a3b8" stroke-width="2"/><text x="146" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">100</text><text x="236" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">200 ms</text><text x="386" y="268" font-size="15" fill="#a9b7c6" text-anchor="end">atraso da rede, até a partição</text></svg>
```

::: exercicio Um caçador de contraexemplos
Escreva um programa que receba um estado inicial, operações, uma regra e uma função de união. Ele deve procurar dois estados válidos, alcançados sem conversa, cuja união quebre a regra. Teste com saldo, com um limite de consumo e com números únicos. O que o programa prova quando não encontra nada?
:::
::: solucao
```python rodar
from itertools import product


def busca(inicio, operacoes, regra, junta):
    """Procura dois estados válidos, criados sem conversa, cuja união quebra a regra."""
    alcancados = [((), inicio)]
    for tamanho in (1, 2):
        for seq in product(operacoes, repeat=tamanho):
            estado, valido = inicio, True
            for nome in seq:
                estado = operacoes[nome](estado)
                valido = valido and regra(estado)
            if valido:
                alcancados.append((seq, estado))
    for (sa, a), (sb, b) in product(alcancados, repeat=2):
        if not regra(junta(inicio, a, b)):
            return f"precisa combinar: {sa} de um lado, {sb} do outro"
    return "nenhum contraexemplo com até 2 operações por lado"


soma = lambda inicio, a, b: a + b - inicio
nao_negativo = lambda saldo: saldo >= 0
teto = lambda usado: usado <= 100
print("saldo >= 0, depósito:", busca(100, {"+50": lambda s: s + 50}, nao_negativo, soma))
print("saldo >= 0, saque:   ", busca(100, {"-60": lambda s: s - 60}, nao_negativo, soma))
print("uso <= 100, consumo: ", busca(0, {"+60": lambda s: s + 60}, teto, soma))

une = lambda inicio, a, b: a | b
unico = lambda contas: len({numero for numero, dona in contas}) == len(contas)
escolhe = {"Ana quer 7": lambda c: c | {(7, "Ana")}, "Bia quer 7": lambda c: c | {(7, "Bia")}}
recebe = {
    "SP dá SP-1": lambda c: c | {("SP-1", "Ana")},
    "RE dá RE-1": lambda c: c | {("RE-1", "Bia")},
}
print("número único, a pessoa escolhe:", busca(frozenset(), escolhe, unico, une))
print("número único, o lado sorteia:  ", busca(frozenset(), recebe, unico, une))
```

Um contraexemplo é prova: a operação precisa de coordenação para essa regra. A ausência não é. O programa só olhou até duas operações por lado, a partir de um estado. Ele serve como teste barato em uma revisão de projeto, e a prova continua sendo com lápis.
:::

::: exercicio Cotas que se repõem, com prova
O desafio da aula dividiu o saldo em duas cotas fixas. Agora permita que os lados redistribuam as cotas quando a rede está boa. (a) Prove que o saldo nunca fica negativo, mesmo se a mensagem que transfere cota se perder. (b) Prove que duplicar essa mensagem quebra a regra, e conserte. (c) Mostre que nenhuma escolha de cotas elimina todas as recusas desnecessárias.
:::
::: solucao
**Protocolo.** Cada lado $i$ guarda a cota $c_i \ge 0$. Um saque de valor $v$ em $i$ só é aceito se $v \le c_i$, e faz $c_i \leftarrow c_i - v$. Para transferir $t \le c_i$, o lado $i$ primeiro faz $c_i \leftarrow c_i - t$, grava isso, e só então envia "receba $t$". Ao receber, o lado $j$ faz $c_j \leftarrow c_j + t$. Seja $m$ a soma dos valores em trânsito ou perdidos, e $S$ o saldo verdadeiro.

**(a)** O invariante é $c_1 + c_2 + m = S$, com $c_1, c_2, m \ge 0$. Vale no início, com $m = 0$. Um saque diminui $c_i$ e $S$ no mesmo valor. O envio tira $t$ de $c_i$ e põe em $m$. O recebimento tira de $m$ e põe em $c_j$. Uma perda deixa o valor em $m$ para sempre. Em todos os casos a soma se mantém e nenhum termo fica negativo. Logo $S \ge 0$. Uma mensagem perdida congela dinheiro, e não cria dinheiro.

**(b)** Se "receba $t$" for entregue duas vezes, $c_j$ cresce $2t$ e $m$ diminui só $t$. Fica $c_1 + c_2 + m = S + t$, e é possível sacar $t$ a mais. O conserto é numerar cada transferência e fazer $j$ ignorar números já aplicados. Com isso, reenviar também passa a ser seguro, e a perda do item (a) tem cura: repetir até confirmar.

**(c)** Considere um saldo $S > 0$ e uma partição. Se $c_1 < S$, um pedido de valor $S$ no lado 1 é recusado, embora o saldo total baste. Se $c_1 = S$, então $c_2 = 0$, e qualquer pedido no lado 2 é recusado. Não há terceira opção. É o CAP reaparecendo: decidir sempre certo exigiria conhecer o outro lado. $\blacksquare$

A ideia de reservar antes uma parte de um valor agregado é a do método *escrow*, de O'Neil, de 1986, feito para que transações longas não segurassem um registro disputado [@oneil1986]. Balegas e colegas generalizaram as reservas para outras regras e mediram um protótipo entre regiões: quando a reserva já estava no lugar, o desempenho ficou parecido com o de um sistema de consistência causal [@balegas2015, seções 1 e 7].
:::

## O tamanho da cota vale mais do que a existência dela
O programa abaixo simula 320 saques, com 80% da procura em São Paulo e um corte de rede no meio. Compare três políticas de cota com a de consultar sempre, em que o Recife fica sem maioria durante o corte.

```python rodar
import random


def simular(pedidos, parte_sp, repoe, saldo=1000, corte=(200, 260)):
    def dividir(total):
        em_sp = round(total * parte_sp)
        return {"SP": em_sp, "RE": total - em_sp}

    cota, sacado, sem_precisar, viagens = dividir(saldo), 0, 0, 0
    for i, (lado, valor) in enumerate(pedidos):
        rede = not corte[0] <= i < corte[1]
        if cota[lado] < valor and repoe and rede:
            viagens += 1
            cota = dividir(sum(cota.values()))
        if cota[lado] >= valor:
            cota[lado] -= valor
            sacado += valor
        elif sum(cota.values()) >= valor:
            sem_precisar += 1
        assert min(cota.values()) >= 0
    return sacado, sem_precisar, viagens


def sortear(quantos, sorteio):
    return [
        (sorteio.choices(["SP", "RE"], [8, 2])[0], sorteio.randint(1, 5)) for _ in range(quantos)
    ]


pedidos = sortear(320, random.Random(7))
for parte_sp, repoe in ((0.5, False), (0.5, True), (0.8, True)):
    sacado, sem_precisar, viagens = simular(pedidos, parte_sp, repoe)
    print(
        f"SP com {parte_sp:.0%}, repõe {repoe}: sacado {sacado},",
        f"recusas sem precisar {sem_precisar}, viagens {viagens}",
    )
lados, valores = zip(*pedidos)
print("consultar sempre: recusas no corte", lados[200:260].count("RE"), "| viagens", len(pedidos))
print("total pedido:", sum(valores))
```

A cota meio a meio, sem reposição, foi a pior: 75 recusas sem necessidade, porque São Paulo esgotou a sua metade com dinheiro parado no Recife. Com reposição, caiu para 26, todas durante o corte. Com a cota proporcional à procura, nenhuma, e uma viagem no lugar de 320.

Não conclua que cotas vencem sempre. Neste sorteio, o saldo cobria todos os pedidos, e a proporção da procura era conhecida. Mude a semente, baixe o saldo ou inverta a procura durante o corte, e as recusas voltam, como o item (c) garante. Aluguéis de maioria, contratos com prazo e previsão de procura são formas de errar menos.

## O plano para o corte cabe em uma página
Brewer resume a posição de 2012 assim: quem trata as partições de forma explícita consegue algum equilíbrio entre as três propriedades [@brewer2012]. "De forma explícita" quer dizer escrito antes, por operação. A proposta abaixo é desta aula, montada a partir dos casos anteriores. São cinco perguntas, com a resposta que o Banco Alameda, fictício, daria para o saque.

| Pergunta | Resposta para o saque |
|---|---|
| Como percebemos o corte? | três consultas seguidas sem resposta em 500 ms |
| O que acontece se for alarme falso? | o Recife usa a cota por alguns segundos; nada se perde |
| O que cada lado pode prometer sozinho? | saques dentro da cota; o saldo aparece com a hora da última conferência |
| Quando voltamos ao normal? | quando as cotas forem conferidas, e não quando a rede responder |
| Quem revisa o que foi feito no intervalo? | a conciliação do dia, com dono e prazo |

A segunda pergunta é a que mais falta nos projetos. Um prazo curto detecta o corte cedo e erra mais; um prazo longo erra menos e deixa todos esperando. Se a reação ao corte é barata e reversível, como usar uma cota, vale um prazo curto. Se é cara e difícil de desfazer, como promover um líder em outra região, vale esperar mais. O GitHub detectou certo e reagiu do jeito caro.

A quarta também tem história. No caso do GitHub, a rede voltou em 43 segundos, e o serviço, no dia seguinte. *A partição termina quando os dados se reconciliam*, e não quando os pacotes passam.

## Um roteiro de pesquisa que cabe em um semestre
**Pergunta.** Em um sistema real de código aberto, que fração das regras de negócio pede coordenação, e que fração do código a usa?

**Método.** Escolha de três a cinco aplicações com banco relacional. Liste as regras declaradas no esquema e as verificadas no código. Classifique cada par de regra e operação com a tabela de confluência [@bailis2014, tabela 2], com duas pessoas classificando em separado e uma medida de concordância. Depois, registre que nível de isolamento cada operação usa.

**Resultado esperado.** Quatro grupos. Os dois interessantes são as operações que pedem coordenação e não a têm, que são defeitos, e as que têm e não pedem, que são latência desperdiçada.

**Ameaças.** Aplicações de código aberto podem não representar sistemas de empresa. Regras que ninguém escreveu não aparecem. A classificação supõe a união que você escolheu; com outra, a resposta muda.

**Antecedente.** A tese de Bailis fez uma análise desse tipo com aplicações em Ruby on Rails [@bailis2015, seção 6.4]. Repetir em outro ecossistema, incluindo projetos brasileiros, já seria uma contribuição.

# lembrar
## O que está em debate hoje
**A fronteira do que é possível ficou mais nítida.** Em 2025, Attiya, Enea e Román-Calvo publicaram um resultado que engloba o CAP e vai além de leituras e escritas: contadores, conjuntos, transações, SQL. Uma especificação admite implementação disponível se, e somente se, não precisa de uma *ordem total de desempate* entre operações simultâneas para decidir o que uma leitura enxerga [@attiya2025]. É um texto em arquivo aberto, e li a introdução e os exemplos, não as 63 páginas de prova.

A intuição dos autores combina com a próxima aula: trocando mensagens, as cópias conseguem estabelecer no máximo a ordem *causal*. Qualquer coisa que exija escolher "quem foi primeiro" entre fatos que não se conheciam pede conversa.

**As transações têm limites próprios.** Lu e colegas provaram que uma transação só de leitura não consegue ter, ao mesmo tempo, serializabilidade estrita, ausência de bloqueio, uma resposta por servidor em uma só viagem e convivência com transações que escrevem em vários lugares [@lu2016]. Didona e colegas mostraram que leituras rápidas são incompatíveis com transações que escrevem em mais de um objeto mesmo com a garantia modesta da consistência causal [@didona2019]. Os dois resultados valem *sem* partição. São da família do E do PACELC, para quem lê dados espalhados em muitas máquinas.

**Há quem queira mudar a hipótese.** Um texto de 2026, de Paul Borrill, argumenta que o peso prático do CAP depende de uma escolha tratada como lei: a de que o silêncio da rede é ambíguo. Se o enlace garantisse resposta em tempo limitado, a maioria das falhas seria resolvida abaixo da aplicação. O próprio texto afirma que o teorema não é refutado e que cortes totais continuam possíveis [@borrill2026, p. 1-3]. É a posição de um autor ligado a uma proposta comercial, em arquivo aberto e sem revisão por pares que eu tenha encontrado. Leia como provocação útil sobre as hipóteses, e espere medições independentes.

## Problemas em aberto e como atacá-los
::: aberto O limite teórico da partição parcial
**Por que está aberto.** Alfatafta e colegas afirmam que os limites conhecidos para a partição completa não se aplicam à parcial, e que as técnicas dos sistemas estudados são insuficientes [@alfatafta2020, seções 1 e 5].

**Pergunta.** Dado um grafo de quem fala com quem, que garantias são possíveis sem encaminhar mensagens por terceiros, e quantas viagens a mais custa encaminhar?

**Método.** Formalizar o grafo como parte do modelo, provar pisos por indistinguibilidade e comparar com um protótipo sob falhas injetadas.

**Ameaça.** Grafos de laboratório são estáticos, e os reais mudam no meio da eleição de líder.
:::

::: aberto Quanto da troca é decidido e quanto é acidente
**Por que está aberto.** No estudo das 136 falhas, os autores defendem mais pesquisa em projeto, teste e tolerância a partições, porque a maioria das falhas poderia ter sido evitada em revisões de projeto [@alquraan2018, seções 9 e 10].

**Pergunta.** Equipes que registram a escolha por operação têm menos falhas silenciosas do que equipes que herdam o padrão do banco?

**Método.** Estudo com várias equipes: ler os registros de decisão, injetar partições completas e parciais em ambiente de teste e contar quebras de regra.

**Ameaça.** Equipes que registram decisões podem ser melhores em tudo. Será preciso controlar por experiência e por tamanho do sistema.
:::

::: aberto Medir a inconsistência na unidade do negócio
**Por que está aberto.** A formulação de Lee mede inconsistência em tempo e a relaciona com a espera [@lee2021]. Um negócio não perde milissegundos: perde poltronas vendidas em dobro.

**Pergunta.** Que relação existe entre o atraso tolerado e o número esperado de violações, para uma regra e um ritmo de pedidos dados?

**Método.** Um modelo de chegadas para prever violações em função do atraso, conferido com o registro de um sistema real. A previsão probabilística de leituras antigas é um bom ponto de partida [@bailis2012].

**Ameaça.** A procura reage: em uma promoção, pedidos chegam juntos, justo quando o modelo de chegadas independentes erra.
:::

## O que faria esta aula mudar de conclusão
A recomendação de escolher por operação se apoia em três fatos que você pode verificar. Se as cópias passarem a ficar a 1 ms uma da outra, a coluna da espera quase some e a consistência em tudo volta a ser razoável. Se o negócio aceitar um limite de perda, a recusa deixa de ser a única saída segura. E, se quase todas as regras do seu sistema forem confluentes, o padrão pode ser aceitar, com a coordenação como exceção.

O que não muda com engenharia é a prova. Enquanto a informação não chegar, ninguém responde como se ela tivesse chegado. O trabalho de arquitetura é decidir, antes do corte, o que cada lado está autorizado a prometer sozinho.
