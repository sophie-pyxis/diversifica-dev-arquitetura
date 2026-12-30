# ideia
## Duas formas no ar, e uma regra que não pode falhar
Chame de **forma** cada maneira de pedir a mesma coisa: `reservar(dia, mes)` é uma, `reservar_em(data)` é outra. Em qualquer instante, o fornecedor oferece um conjunto de formas, e cada cliente usa uma ou mais delas.

::: definicao Mudança em paralelo
Sejam $O$ o conjunto de formas oferecidas e $U_c$ o conjunto de formas que o cliente $c$ usa. O sistema está **íntegro** quando $U_c \subseteq O$ para todo cliente. Uma mudança em paralelo troca a forma $a$ pela forma $b$ em três fases:

1. **expandir**: $O$ passa de $\{a\}$ para $\{a, b\}$;
2. **migrar**: cada cliente, no próprio dia, troca $a$ por $b$ em $U_c$;
3. **contrair**: $O$ passa a $\{b\}$, e isso só é permitido quando nenhum $U_c$ contém $a$.
:::

Repare em quem tem poder sobre cada parte. O fornecedor controla $O$. Os clientes controlam $U_c$. A condição da fase 3 fala de algo que o fornecedor **não controla e muitas vezes não enxerga**. Quase tudo que dá errado nesta técnica nasce dessa frase, e as partes seguintes voltam a ela.

A definição também mostra o que a técnica não promete. Ela garante que toda chamada encontra uma porta aberta. Não garante que a porta antiga responda *certo*. Isso depende de a tradução ser fiel, e a parte "Linha a linha" trata de quando ela pode ser.

## De onde veio o nome, e quem já fazia isso antes
Danilo Sato descreveu o padrão em 2014, com as três fases e o segundo nome, expandir e contrair. O argumento dele é sobre atenção: mudar uma interface exige duas formas de pensar, a de escrever a mudança e a de atualizar os usos, e fazer as duas ao mesmo tempo é difícil, em especial quando há clientes de fora [@sato2014].

O problema é mais antigo que o nome. Em 2004, Sameer Ajmani defendeu no MIT uma tese sobre atualizar sistemas distribuídos que não podem parar. Como os computadores não trocam de versão no mesmo instante, versões diferentes precisam conversar por muito tempo. A solução dele tem dois adaptadores: um que faz a máquina ainda velha responder como se fosse nova, e outro que faz a máquina já nova responder como se fosse velha [@ajmani2004, p. 15]. A função `reservar` da aula é o segundo tipo. O primeiro quase nunca aparece em textos sobre refatoração, e é útil: permite que um cliente migre *antes* de o fornecedor terminar.

Hyrum Wright trouxe a visão de quem opera. Para ele, código é passivo, e o valor está no que ele faz. Manter dois sistemas com a mesma função cobra duas vezes, e o antigo ainda freia o novo, que precisa continuar compatível com ele. Retirar é um projeto, com dono, marcos e gente, e não um recado [@wright2020dep].

| Quem | Pergunta central | O que acrescenta |
|---|---|---|
| Sato, 2014 | como mudar sem quebrar? | as três fases em código |
| Ajmani, 2004 | o que cada cliente pode observar? | regras para as duas formas dividirem o mesmo estado |
| Wright, 2020 | como fazer a retirada acontecer? | dono, prazo e meios de cobrança |
| Litt e outros, 2020 | e se a retirada nunca vier? | tradutores entre versões que ficam para sempre |

A última linha discorda das outras. Geoffrey Litt, Peter van Hardenberg e Orion Henry propõem uma camada que traduz os dados entre versões, nos dois sentidos, sem prazo para acabar [@litt2020]. Eles têm em mente programas em que ninguém manda em todos os participantes. Sem quem mande, "marque a data da retirada" não tem a quem se dirigir. A parte "Para lembrar" compara as duas posições.

## Vizinhas que parecem a mesma coisa
**Depreciação** é o aviso de que uma forma vai sair ou deixou de ser recomendada. Ela não muda nada no funcionamento. É um instrumento da fase 2, e uma equipe pode depreciar por dez anos sem contrair.

**Versão** é um nome para o conjunto $O$. Dizer "a 3.0 não tem mais `reservar`" informa a contração; não faz ninguém migrar. Esse assunto é de [aula:versaoapi].

**Ramo por abstração** troca a peça *por dentro* e deixa a interface igual: os clientes não migram, porque não há o que migrar. Veja [aula:branchabs].

**Expandir e contrair uma tabela** usa as mesmas fases e acrescenta um problema que função não tem: os dados que já estavam lá. O desafio desta aula mostra a versão curta, e [aula:expandir] trata das duas versões do programa sobre o mesmo banco.

# imagine
A clínica acerta no que importa: há um intervalo com os dois números, alguém conta, e a linha antiga tem custo enquanto existe.

Ela esconde três coisas. A primeira é que a gravação "anote o número novo" convence pouca gente. Em bibliotecas de software isso foi medido, e a parte "Preveja" mostra o tamanho da surpresa.

A segunda é quem liga uma vez por ano. Se a contagem durou um mês, a pessoa da consulta anual não apareceu nela. Zero ligações em um mês é compatível com muita gente que ainda tem o número velho na agenda.

A terceira é que os dois telefones tocam na mesma mesa. Uma consulta marcada por um número precisa aparecer para quem liga no outro. Com telefone isso é automático. Com software, é uma propriedade que alguém tem de garantir.

# preveja
## Três previsões que costumam falhar
**"Se eu avisar, as pessoas migram."** Romain Robbes, Mircea Lungu e David Röthlisberger acompanharam sete anos de projetos em Smalltalk. Nos casos em que a depreciação de um método ou classe provocou reação, a mediana de projetos afetados que reagiram foi de 20%. Tirando os projetos parados, subiu para 40% [@robbes2012, p. 7-8]. Anand Sawant, Romain Robbes e Alberto Bacchelli repetiram a pergunta com 50 bibliotecas Java e quase 300 mil projetos: em 88% dos casos, ninguém fez nada [@sawant2019, p. 3836]. Dos cerca de 165 mil casos classificados, só 36 trocaram a forma antiga pela que os autores recomendavam [@sawant2019, p. 3835].

O segundo número pede cuidado. A classificação automática achou a troca recomendada em 0,02% dos casos, e a leitura humana de uma amostra de 380 achou 3%. É pouco nas duas, e uma diferença de cem vezes entre elas diz que o número exato não merece confiança. Além disso, em 55% dos casos sem reação o arquivo nunca mais foi alterado [@sawant2019, p. 3836], e poucos clientes chegaram a trocar a versão da biblioteca [@sawant2019, p. 3834]. Quem não atualiza não vê o aviso. O dado não prova que avisos são inúteis; prova que o aviso sozinho não é um plano de migração.

A mesma pesquisa traz a lição mais útil para quem planeja. Os autores também *perguntaram* a 79 pessoas como reagem, e 69% disseram que sempre trocam pela forma recomendada. Nos projetos, isso aconteceu em 0,02% dos casos [@sawant2019, p. 3837 e 3839]. Eles explicam parte da distância pela vontade de dar a resposta aceitável. São também dois grupos diferentes, então a comparação é frouxa. Ainda assim, ela derruba um método de trabalho comum: perguntar aos times se já migraram. **Conte chamadas, e não promessas.**

**"Compilou, então é compatível."** Compilar só confere nomes e tipos. Em uma amostra de 384 pacotes do npm, 11,7% tiveram ao menos uma versão cujos testes falharam por causa de uma mudança em algo de que dependiam. E 44% dessas quebras vieram em versões anunciadas como correção pequena, com a mesma proporção em versões de funcionalidade nova [@venturini2023, p. 2 e 12]. Lyuye Zhang e colegas construíram um analisador que procura mudança de *comportamento* com assinatura igual. Em 546 pares de versões de bibliotecas Java, acharam de duas a quatro vezes mais funções com quebra de comportamento do que com quebra de assinatura [@zhang2022, p. 1]. A ferramenta erra perto de um em cada cinco alertas, então trate a proporção como ordem de grandeza.

**"Refatorar é assunto interno."** Dentro do projeto, sim. Para quem está fora, mover e renomear são quebras. Aline Brito e colegas vigiaram 400 bibliotecas Java por 116 dias e escreveram a quem fazia mudanças suspeitas. Das 59 quebras confirmadas, 47% eram refatorações [@brito2018, p. 5]. É a mesma direção do estudo de Dig e Johnson que esta aula já cita, com uma proporção menor. Os dois não medem a mesma coisa: um olhou cinco sistemas ao longo de versões inteiras, e o outro, mudanças do dia a dia confirmadas por quem as fez.

## Quanto as bibliotecas quebram: quatro estudos, quatro números
::: debate Quebrar é comum ou é raro?
| Estudo | O que contou | Resultado |
|---|---|---|
| Xavier e outros, 2017 | mudanças de interface nas duas últimas versões de 317 bibliotecas Java | 27,99% quebram compatibilidade |
| o mesmo | clientes que importam um tipo alterado | mediana de 2,54% |
| Ochoa e outros, 2022 | 119.879 atualizações no repositório Maven Central | 83,4% respeitam a promessa do número de versão |
| Venturini e outros, 2023 | pacotes npm com teste que falhou | 11,7% dos clientes |

Os números não se contradizem. Cada linha tem outro denominador. A primeira divide por *mudanças* [@xavier2017, p. 141]; a segunda, por *clientes* de cada tipo [@xavier2017, p. 143]; a terceira, por *atualizações* [@ochoa2022, p. 4]; a quarta, por *pacotes que rodaram testes* [@venturini2023, p. 12].

O caso de Ochoa é uma repetição, com outra ferramenta e mais anos, de um estudo que tinha concluído que as quebras ignoravam o número da versão. A repetição rejeitou essa conclusão. Ainda assim, 20,1% das versões que prometiam não quebrar quebraram, e 7,9% dos clientes seriam atingidos [@ochoa2022, p. 4 e 25].
:::

Juntando as quatro linhas, sai uma leitura que é da aula, e não dos estudos: **a maior parte das quebras não atinge ninguém, e as que atingem não são reconhecíveis de antemão por quem as faz**. Isso justifica medir o uso antes de decidir quanto cuidado gastar. Uma forma sem nenhum cliente pode sair hoje. Uma forma com um cliente que você não controla pede as três fases.

A dissertação de Laerte Xavier, na UFMG, perguntou também se as pessoas sabiam do risco. Das sete respostas recebidas, cinco mostravam consciência do risco e duas eram vagas [@xavier2017tese, p. 50]. Sete pessoas não sustentam uma regra. Sustentam a suspeita de que o problema não é falta de informação. No estudo de Brito, 17 pessoas explicaram por que não depreciaram a forma antiga antes de mudar, e 8 deram o mesmo motivo: manter as duas dá trabalho [@brito2018, p. 7]. É uma conta de custo, e a próxima parte faz essa conta.

# rodar
## O último uso demora muito mais que a metade
A contagem 2, 1, 0 da aula cai em linha reta porque há duas telas e as duas migram. Com muitos usos em projetos de muita gente, a queda tem outra forma. O modelo mais econômico supõe que cada uso sai em um momento sorteado, sem combinar com os outros, com a mesma chance em cada semana. Se o tempo médio de um uso é $m$, a metade deles terá saído perto de $m \ln 2$, qualquer que seja o total. Já o último de $n$ usos sai, em média, em

$$ m \left( 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n} \right) \approx m\,(\ln n + 0{,}58) $$

A razão é curta. Enquanto restam $k$ usos, a próxima saída vem $k$ vezes mais rápido do que se restasse um. O tempo esperado até ela é $m/k$, e a soma dá a fórmula. O programa sorteia as saídas com $m = 8$ semanas e compara.

```python rodar
import random


def simular(n, taxa, rodadas=4000):
    sorteio = random.Random(13)
    metade, ultimo = 0.0, 0.0
    for _ in range(rodadas):
        saidas = sorted(sorteio.expovariate(taxa) for _ in range(n))
        metade += saidas[n // 2 - 1] / rodadas
        ultimo += saidas[-1] / rodadas
    return metade, ultimo


print("usos  metade saiu  último saiu  conta")
for n in [4, 20, 100, 500]:
    metade, ultimo = simular(n, 1 / 8)
    conta = 8 * sum(1 / i for i in range(1, n + 1))
    print(f"{n:4} {metade:9.1f} sem {ultimo:8.1f} sem {conta:6.1f}")
```

A coluna do meio quase não se mexe entre 20 e 500 usos. A do último passa de meio ano para mais de um. Se você relatar "metade migrou em cinco semanas" e projetar o fim para dez, vai errar por um fator de três a cinco.

O caso real parecido é o da troca de um tipo de ponteiro em C++ no Google, com mais de 500 mil usos. A equipe chegou a mais de 700 mudanças independentes por dia no auge, e o relato fala de uma cauda longa: comportamentos de que alguém dependia sem querer, corridas com outras pessoas e código gerado que a ferramenta não via [@wright2020lsc]. A cauda real é pior que a do modelo, porque os usos que sobram não são sorteados. São os mais difíceis.

## Quando parar de esperar e migrar você mesma
O mesmo modelo responde a uma pergunta de dinheiro. Manter a forma antiga custa $c$ dias de trabalho por semana. Migrar um uso que é de outra pessoa custa $h$ dias, contando ler o código dela e convencê-la. Vale esperar ou fazer?

Com $k$ usos restantes, esperar a próxima saída leva $m/k$ semanas e custa $c\,m/k$. Fazer uma migração custa $h$. Como o modelo não tem memória, a escolha em cada ponto não depende do que veio antes, e compara só esses dois números. Compensa fazer quando

$$ h < \frac{c\,m}{k} \quad\Longleftrightarrow\quad k < \frac{c\,m}{h} $$

No começo, com muitos usos, espere: alguém sai logo, de graça. No fim, faça. A regra dá uma razão econômica ao conselho de Wright de pôr a migração nas mãos de uma equipe só, em vez de mandar cada time fazer a sua [@wright2020dep]. Ela também mostra quando o conselho exagera: se manter a forma antiga quase não custa, $c$ é pequeno, e a cauda pode esperar. O modelo é da aula; troque os números pelos seus.

## O último uso tem um nome, e quase sempre um motivo
A conta acima chama de $h$ o custo de migrar um uso que é de outra pessoa. Do outro lado desse $h$ há alguém que recebeu quatro avisos e, pelo que consta, não respondeu. A cena é composta e fictícia, com números inventados.

Uma rede de óticas trocou o pedido de lentes. A forma antiga, `pedir_lente(grau)`, aceita um grau para os dois olhos. A nova recebe um para cada olho. Nádia cuida dos pedidos e avisou os 20 programas que usavam a antiga. Dezenove migraram. Falta o de convênios, de Everaldo, há 14 semanas. Manter as duas formas custa 1,5 dia por semana, e já são 21 dias. Na reunião, Nádia diz: "ele não se importa".

### Quatro avisos e uma pergunta
Everaldo tem uma equipe de duas pessoas, e fecha a cobrança de onze convênios todo mês. Um campo diferente pode fazer um convênio recusar um lote inteiro. Por isso, qualquer mudança no pedido exige homologar de novo com cada um.

Ao primeiro aviso ele respondeu: "quem paga a nova homologação?". Ninguém escreveu de volta. A resposta caiu em uma caixa de avisos que ninguém lia. Do lado dele, os três avisos seguintes repetiam a ordem e ignoravam a pergunta. Do lado de Nádia, houve silêncio.

Seria tentador dar nome ao que Nádia fez: "explicamos os outros pelo caráter e a nós pela situação". A frase é famosa, e uma metanálise de Bertram Malle com 173 estudos não a sustentou em geral: o efeito médio ficou perto de zero. A diferença aparece em casos mais específicos, entre eles os acontecimentos negativos [@malle2006]. Lemos o resumo. Um atraso é um acontecimento negativo, então a suspeita é legítima **aqui**, e continua sendo suspeita. O que resolve não é diagnosticar Nádia. É abrir a caixa de avisos.

### Quem muda paga a mudança?
Titus Winters conta que o Google mudou de política em 2012. A equipe de infraestrutura passou a ter de migrar ela mesma os usuários internos, ou a atualizar sem quebrar ninguém. O argumento é de escala: um grupo aprende o problema uma vez, em vez de cada time aprender, resolver o seu caso e jogar o aprendizado fora [@winters2020]. É o relato de uma empresa sobre si mesma, em um repositório que todos podem editar. Em uma ótica com dois repositórios e onze contratos externos, a regra vale pela metade: Nádia pode escrever o código, e não pode homologar no lugar de Everaldo.

A regra desta parte ajuda a decidir. Com $m = 8$ semanas, esperar custa $1{,}5 \times 8 = 12$ dias. Escrever a migração custa 9, já contando aprender o código de convênios.

| Caminho | Quem paga | O que se perde |
|---|---|---|
| Desligar na data anunciada | Everaldo, no meio do fechamento | até um mês de cobrança recusada |
| Esperar | a equipe de Nádia, 12 dias em média | a data, e a seriedade do próximo aviso |
| A equipe de Nádia escreve; a de Everaldo revisa e homologa | as duas: 9 dias de um lado, 4 do outro | uma entrega de Nádia atrasa duas semanas |

Eles vão pelo terceiro, com início depois do fechamento. Há um preço menos visível: Everaldo vai manter um código que não escreveu. Ele pede uma tarde com quem escreveu, e consegue. Nádia, que tinha dito "não se importa" diante de doze pessoas, corrige diante das mesmas doze: "ele tinha perguntado no primeiro dia, e fomos nós que não lemos".

Ela também tira uma lição para as próximas retiradas. A saída de Everaldo não era a última por azar. Era a última porque era a mais cara, e ninguém tinha perguntado o preço a ninguém.

::: exercicio Escreva o quinto aviso
Uma equipe não migrou depois de quatro avisos. Escreva a mensagem à pessoa responsável, em até seis frases, sem repetir a ordem.
:::
::: solucao
Uma versão: "Everaldo, você perguntou em agosto quem pagava a nova homologação, e não respondemos. Desculpe. Manter a forma antiga nos custa 1,5 dia por semana, então proponho que a gente escreva a mudança no seu programa. O que só vocês podem fazer é revisar e homologar; calculo quatro dias, e você me diz se errei. Podemos começar depois do fechamento do dia 5. Há algum convênio em que isso não pode mudar este ano?"

**Correção, de 0 a 5.** Responde ao que a pessoa já disse, ou pergunta o que a impede (2). Diz de quem é o ganho e quanto custa esperar (1). Assume parte do trabalho e separa o que só o outro pode fazer (1). Propõe um momento que respeita o calendário dele (1). Copiar a chefia do outro na primeira linha tira um ponto; se já houve conversa e não houve acordo, avise que vai levar a escolha a quem responde pelas duas áreas.
:::

**Um degrau acima.** Uma principal põe os dias de migração dos outros no orçamento de quem propõe a mudança, antes de aprová-la. Uma diretora percebe que assinou as duas metas: "forma antiga desligada até dezembro" para Nádia e "nenhuma cobrança recusada" para Everaldo. Cada um cumpria a sua. O conflito já estava na folha dela em janeiro.

## Enquanto entra uso novo, a contagem não chega a zero
Há uma torneira aberta no balde. Quem escreve código novo copia o código que encontra, e o que encontra usa a forma antiga. Wright relata isso como experiência do Google: os usos existentes puxam os novos, por mais que se peça o contrário [@wright2020dep]. Robbes e colegas viram o mesmo de fora: projetos ativos que *acrescentavam* usos da forma depreciada e nunca tiravam [@robbes2012, p. 8].

Há um novo tipo de quem copia. Chong Wang e colegas pediram a sete modelos de linguagem que completassem código Python. Quando sugeriam uma das duas formas, a depreciada apareceu entre 25% e 38% das vezes, conforme o modelo. O detalhe que importa está na separação por contexto. Quando o código em volta era antigo, a proporção ficou entre 70% e 90%. Quando era atual, entre 9% e 18% [@wang2024, p. 6]. Os modelos testados são de alguns anos atrás, e os números devem ter mudado. O mecanismo, não: quem completa código continua o que está em volta. Uma base meio migrada pede uso antigo.

Se a cada semana sai uma fração $s$ dos usos e entram $e$ novos, a contagem se estabiliza em $e/s$. Com números inventados para a aula, saída de 10% por semana e dois usos novos:

```python rodar
def usos_por_semana(inicio, sai, entra, proibe_em=None):
    usos, serie = inicio, []
    for semana in range(105):
        serie.append(usos)
        novos = 0 if proibe_em is not None and semana >= proibe_em else entra
        usos = usos * (1 - sai) + novos
    return serie


avisa = usos_por_semana(100, sai=0.10, entra=2)
proibe = usos_por_semana(100, sai=0.10, entra=2, proibe_em=12)
print("semana  só avisa  proíbe uso novo na 12")
for semana in [0, 12, 26, 52, 104]:
    print(f"{semana:5} {avisa[semana]:9.1f} {proibe[semana]:12.1f}")
```

Quem só avisa para em 20 usos e fica ali para sempre. Quem proíbe uso novo na semana 12 chega perto de zero, com a mesma velocidade de saída. A ordem de trabalho muda: **feche a torneira primeiro, esvazie depois**. Fechar custa um teste que falha quando aparece um uso que não estava na lista. Esvaziar custa meses.

```svg alt="Gráfico de linhas: as duas curvas caem juntas de 100 usos até a semana 12; depois, a que só avisa se estabiliza em 20 e a que proíbe uso novo segue até perto de zero" legenda="Linhas, com os números do programa. A cheia é quem só avisa; a tracejada é quem proíbe uso novo na semana 12. Compare onde cada uma para."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M52 30V204H384" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M117 78V204" stroke="#64748b" stroke-width="2" stroke-dasharray="4 5"/><polyline points="52.0,44.0 57.4,56.8 62.8,68.3 68.2,78.7 73.6,88.0 79.0,96.4 84.4,104.0 89.8,110.8 95.2,116.9 100.6,122.4 106.0,127.4 111.4,131.8 116.8,135.8 122.2,139.5 127.6,142.7 133.0,145.6 138.4,148.3 143.8,150.7 149.2,152.8 154.6,154.7 160.0,156.4 165.4,158.0 170.8,159.4 176.2,160.7 181.6,161.8 187.0,162.8 192.4,163.7 197.8,164.6 203.2,165.3 208.6,166.0 214.0,166.6 219.4,167.1 224.8,167.6 230.2,168.0 235.6,168.4 241.0,168.8 246.4,169.1 251.8,169.4 257.2,169.7 262.6,169.9 268.0,170.1 273.4,170.3 278.8,170.5 284.2,170.6 289.6,170.8 295.0,170.9 300.4,171.0 305.8,171.1 311.2,171.2 316.6,171.3 322.0,171.3 327.4,171.4 332.8,171.5 338.2,171.5 343.6,171.6 349.0,171.6 354.4,171.6 359.8,171.7 365.2,171.7 370.6,171.7 376.0,171.8" fill="none" stroke="#fb8b8b" stroke-width="3"/><polyline points="52.0,44.0 57.4,56.8 62.8,68.3 68.2,78.7 73.6,88.0 79.0,96.4 84.4,104.0 89.8,110.8 95.2,116.9 100.6,122.4 106.0,127.4 111.4,131.8 116.8,135.8 122.2,142.7 127.6,148.8 133.0,154.3 138.4,159.3 143.8,163.8 149.2,167.8 154.6,171.4 160.0,174.7 165.4,177.6 170.8,180.2 176.2,182.6 181.6,184.8 187.0,186.7 192.4,188.4 197.8,190.0 203.2,191.4 208.6,192.6 214.0,193.8 219.4,194.8 224.8,195.7 230.2,196.5 235.6,197.3 241.0,198.0 246.4,198.6 251.8,199.1 257.2,199.6 262.6,200.0 268.0,200.4 273.4,200.8 278.8,201.1 284.2,201.4 289.6,201.7 295.0,201.9 300.4,202.1 305.8,202.3 311.2,202.5 316.6,202.6 322.0,202.8 327.4,202.9 332.8,203.0 338.2,203.1 343.6,203.2 349.0,203.3 354.4,203.3 359.8,203.4 365.2,203.5 370.6,203.5 376.0,203.6" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="9 4"/><g font-size="15" fill="#e6edf3"><text x="44" y="49" text-anchor="end">100</text><text x="44" y="177" text-anchor="end">20</text><text x="44" y="209" text-anchor="end">0</text><text x="117" y="224" text-anchor="middle">12</text><text x="376" y="224" text-anchor="middle">60</text></g><text x="230" y="243" font-size="15" text-anchor="middle" fill="#94a3b8">semanas</text><text x="284" y="156" font-size="15" text-anchor="middle" fill="#fb8b8b">só avisa: para em 20</text><text x="322" y="190" font-size="15" text-anchor="middle" fill="#34d399">proíbe: vai a zero</text><text x="125" y="90" font-size="15" fill="#a9b7c6">proíbe uso novo</text><text x="60" y="22" font-size="15" fill="#94a3b8">usos da forma antiga</text></svg>
```

## Fechar a torneira na linguagem
Em Python, a marca oficial é o decorador `deprecated`, do módulo `warnings`, que entrou na versão 3.13 [@pywarnings]. Ele faz três coisas úteis: avisa em tempo de execução, aponta a linha de *quem chamou*, e permite que ferramentas de tipos reclamem antes de rodar.

```python rodar
import warnings
from warnings import deprecated


def reservar_em(data):
    return f"reserva em {data}"


@deprecated("use reservar_em('DD/MM'); sai em 30/06/2027")
def reservar(dia, mes):
    return reservar_em(f"{dia:02}/{mes:02}")


def tela_do_balcao():
    return reservar(5, 3)


with warnings.catch_warnings(record=True) as avisos:
    warnings.simplefilter("always")
    print(tela_do_balcao())
print(avisos[0].category.__name__, "na linha", avisos[0].lineno)
print(avisos[0].message)

warnings.simplefilter("error", DeprecationWarning)
try:
    tela_do_balcao()
except DeprecationWarning:
    print("no teste, o uso novo falha")
```

Olhe a linha apontada: é a de dentro da tela, e não a da função antiga. É o que Wright chama de aviso acionável, porque quem lê sabe o que fazer, e relevante, porque chega a quem pode fazê-lo [@wright2020dep]. A mensagem tem o substituto e a data. Gleison Brito mediu, em sua dissertação na UFMG, quantas interfaces depreciadas traziam a indicação do substituto: na mediana dos sistemas, 66,7% em Java e 77,8% em C#. O resumo do trabalho diz que quase não houve melhora com o tempo. As tabelas dizem algo mais fino: em Java a mediana subiu 8 pontos, e em C#, quase 23 [@batista2016, p. xi e 29]. Em JavaScript, Romulo Nascimento não achou nem uma forma padrão de avisar: os projetos usam mensagem no terminal, anotação, comentário ou prefixo no nome, às vezes mais de um no mesmo arquivo [@nascimento2021, p. 39].

A segunda metade do programa transforma o aviso em erro. Faça isso no teste, e não em produção: no teste, o erro para quem está escrevendo o uso novo; em produção, para quem está usando o sistema.

Para uma interface pela rede, os equivalentes são dois cabeçalhos. `Deprecation` diz desde quando a forma deixou de ser recomendada, e não muda o comportamento dela [@rfc9745]. `Sunset` diz quando ela deve parar de responder [@rfc8594]. As duas especificações repetem que se trata de uma dica, que o cliente pode ignorar. Servem para que uma máquina avise uma pessoa. Não substituem a contagem.

# linhas
## Por que as três fases são inevitáveis
A fase intermediária parece uma cautela. Ela é uma necessidade, sob duas hipóteses que valem quase sempre fora de um projeto único. Aqui um estado é íntegro quando todo cliente funciona com o que está sendo oferecido. Um cliente tolerante, que tenta $b$ e, se não achar, usa $a$, funciona com qualquer uma das duas.

::: teorema A convivência é obrigatória
Suponha que (1) cada passo muda *uma* parte, o fornecedor ou um cliente, e (2) há ao menos um cliente. Então toda sequência de passos íntegros que leva de "oferece $\{a\}$, todos usam $a$" a "oferece $\{b\}$, todos usam $b$" passa por um estado em que o fornecedor oferece $a$ e $b$, ou por um estado em que todo cliente aceita as duas.
:::

::: demonstracao
Olhe o primeiro passo em que o fornecedor deixa de oferecer $a$. Ele existe, porque $a$ é oferecida no começo e não no fim. Logo antes desse passo, o fornecedor oferecia $O \ni a$. Logo depois, oferece $O' \not\ni a$.

Se $b \in O$, o estado anterior tinha as duas formas, e a primeira alternativa vale.

Se $b \notin O$, então $O = \{a\}$ e $O' = \{b\}$. O passo só mexeu no fornecedor, então os clientes são os mesmos antes e depois. Antes, cada cliente funcionava com $\{a\}$; depois, funciona com $\{b\}$. Um cliente que funciona com qualquer uma das duas é um cliente que aceita ambas, e a segunda alternativa vale para todos eles.
:::

O teorema diz mais do que "expanda antes". Ele diz que há **dois lugares** para pôr a convivência: no fornecedor, que oferece as duas, ou nos clientes, que aceitam as duas. A escolha é de quem é mais barato mudar primeiro. Se o fornecedor é um e os clientes são muitos, fica no fornecedor. Se o "cliente" é um leitor único de mensagens escritas por muitos programas, fica no leitor.

O programa confere isso por força bruta. Um programa escreve mensagens com o campo `a`, `b` ou os dois; outro lê. Um par é seguro quando o leitor acha algum campo que conhece. A busca percorre todos os caminhos que mudam um lado por vez.

```python rodar
from itertools import product

escreve = {"só a": {"a"}, "a e b": {"a", "b"}, "só b": {"b"}}
le = {"lê a": {"a"}, "lê b ou a": {"a", "b"}, "lê b": {"b"}}
seguro = {(e, l) for e, l in product(escreve, le) if escreve[e] & le[l]}
print("combinações seguras:", len(seguro), "de", len(escreve) * len(le))


def caminhos(estado, fim, visto):
    if estado == fim:
        return [[estado]]
    achados = []
    for e, l in sorted(seguro):
        muda_um = (e == estado[0]) != (l == estado[1])
        if muda_um and (e, l) not in visto:
            for resto in caminhos((e, l), fim, visto | {(e, l)}):
                achados.append([estado, *resto])
    return achados


inicio, fim = ("só a", "lê a"), ("só b", "lê b")
todos = caminhos(inicio, fim, {inicio})
menor = min(map(len, todos))
for caminho in sorted(c for c in todos if len(c) == menor):
    print(" -> ".join(f"{e} / {l}" for e, l in caminho))
```

Sete das nove combinações funcionam. Os dois caminhos mais curtos são exatamente os do teorema: no primeiro, quem escreve passa a mandar os dois campos; no segundo, quem lê passa a aceitar os dois. Os dois levam três passos, e nenhum caminho leva dois. A mudança "de uma vez" exigiria mexer nos dois lados no mesmo instante, que é o que a hipótese (1) proíbe.

## Quando a casca antiga é fiel
A função `reservar` traduz a entrada e chama a nova. Vamos dizer com precisão quando isso preserva o comportamento. Sejam $A$ as entradas antigas e $B$ as novas; $t$ traduz a entrada e $r$ traduz a resposta de volta. A casca é fiel quando, para **toda** entrada $x$ em $A$:

$$ \text{antiga}(x) = r(\text{nova}(t(x))) $$

```svg alt="Quatro caixas em um quadrado: de dia 5, mês 3 para reserva pela promessa antiga, em cima; ou descendo pela tradução para 05/03, passando pela forma nova e subindo pela volta até a mesma reserva" legenda="Leia os dois caminhos da caixa de cima à esquerda até a de cima à direita. A casca é fiel quando eles chegam ao mesmo lugar para toda entrada."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="11.0" y="36" width="126" height="48" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="74" y="65" font-size="15" text-anchor="middle" fill="#e6edf3">dia 5, mês 3</text><rect x="263.0" y="36" width="126" height="48" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="326" y="65" font-size="15" text-anchor="middle" fill="#e6edf3">reserva</text><rect x="11.0" y="166" width="126" height="48" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="74" y="195" font-size="15" text-anchor="middle" fill="#e6edf3">05/03</text><rect x="263.0" y="166" width="126" height="48" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="326" y="195" font-size="15" text-anchor="middle" fill="#e6edf3">reserva nova</text><path d="M137 60H253" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#94a3b8" transform="translate(253 60) rotate(0)"/><path d="M74 84V156" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(74 156) rotate(90)"/><path d="M137 190H253" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#34d399" transform="translate(253 190) rotate(0)"/><path d="M326 166V94" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(326 94) rotate(-90)"/><text x="200" y="46" font-size="15" text-anchor="middle" fill="#a9b7c6">promessa antiga</text><text x="200" y="215" font-size="15" text-anchor="middle" fill="#34d399">forma nova</text><text x="86" y="130" font-size="15" fill="#facc15">traduz</text><text x="314" y="130" font-size="15" text-anchor="end" fill="#facc15">volta</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.6s" repeatCount="indefinite" path="M74 84V190H326V94"/></circle></svg>
```

Duas falhas são comuns. A primeira: $t$ não está definida para tudo que a antiga aceitava. Se alguém chamava `reservar(31, 2)` e recebia um texto sem sentido, a nova que valida datas vai recusar. É uma melhora, e é uma quebra. A segunda: a resposta nova tem casos que a antiga não sabe dizer. Se a nova passa a responder "lista de espera", $r$ precisa escolher uma mentira ou um erro.

A teoria dos tipos resume o que se pode mudar sem casca nenhuma. Barbara Liskov e Jeannette Wing pedem que qualquer propriedade provada sobre o tipo antigo continue valendo para o novo [@liskov1994]. Em termos práticos, que são os da regra de assinaturas e da regra de métodos resumidas por Ajmani [@ajmani2004, p. 34]:

| Mudança | Na entrada | Na resposta |
|---|---|---|
| aceitar ou devolver **mais** casos | segura | quebra quem não espera o caso novo |
| aceitar ou devolver **menos** casos | quebra quem usava o caso | segura |
| campo novo opcional | segura | segura se quem lê ignora o que não conhece |
| campo novo obrigatório | quebra | segura, com a mesma condição |

O caso do meio pega muita gente: acrescentar um valor a uma lista de estados possíveis parece uma soma inofensiva. Se ela aparece na resposta, é uma quebra. O teste que confere essas regras é assunto de [aula:substituir].

## Quando há estado, traduzir a chamada é pouco
Até aqui a função só calculava. Agora as duas formas leem e escrevem o mesmo registro. Ajmani dá as duas exigências que faltavam. **Especificação**: cada forma, vista sozinha, faz o que prometeu. **Sequência**: o que se fez por uma forma aparece para quem olha pela outra, na ordem em que aconteceu [@ajmani2004, p. 36-37].

A sequência é a que quebra na prática. Um cadastro tinha um telefone e passou a ter uma lista. O programa antigo enxerga o primeiro da lista. Ele abre o cadastro, não muda nada, e salva. O que acontece com o segundo telefone?

O problema tem uma teoria pronta. Nathan Foster, Michael Greenwald, Jonathan Moore, Benjamin Pierce e Alan Schmitt chamam de **lente** um par de funções: `ver` extrai do registro completo a visão reduzida, e `gravar` devolve uma visão alterada ao registro completo. Uma lente bem-comportada obedece a duas leis [@foster2005, p. 3]:

$$ \text{gravar}(\text{ver}(c),\, c) = c \qquad\qquad \text{ver}(\text{gravar}(v,\, c)) = v $$

A primeira diz que ler e devolver sem mexer não altera nada. A segunda diz que o que foi gravado é o que se lê depois. O artigo permite funções que não terminam ou não se aplicam a tudo; aqui supomos que sempre respondem, e as leis viram igualdades. O programa testa as duas em todos os cadastros pequenos.

```python rodar
from itertools import product


def ver(novo):
    return novo["fones"][0]


def gravar_ingenuo(fone, novo):
    return {"nome": novo["nome"], "fones": [fone]}


def gravar_cuidadoso(fone, novo):
    return {**novo, "fones": [fone, *novo["fones"][1:]]}


numeros = ["11", "22", "33"]
novos = [{"nome": "Iara", "fones": list(f)} for n in (1, 2) for f in product(numeros, repeat=n)]

for gravar in (gravar_ingenuo, gravar_cuidadoso):
    le_e_devolve = sum(gravar(ver(c), c) != c for c in novos)
    grava_e_le = sum(ver(gravar(f, c)) != f for f in numeros for c in novos)
    print(gravar.__name__)
    print("  ler e devolver estragou:", le_e_devolve, "de", len(novos))
    print("  gravar e ler divergiu:  ", grava_e_le, "de", 3 * len(novos))
```

As duas versões passam na segunda lei. Só a cuidadosa passa na primeira. A ingênua apaga telefones em 9 dos 12 cadastros, e são exatamente os 9 que têm dois números. Um teste que grava e lê pela forma antiga, o mais natural de escrever, não acha o defeito. O dado some sem erro, e quem perde é o cliente **novo**, que tinha feito tudo certo.

Daí uma regra de projeto: durante a convivência, a forma antiga não pode gravar o registro inteiro a partir do que ela enxerga. Ela grava o que mudou, ou recebe o registro atual para completar.

## Três versões não pedem três vezes mais tradutores
Uma retirada atrasa, a próxima mudança chega, e agora há três formas. Escrever um tradutor para cada par cresce depressa: $N$ versões têm $N(N-1)/2$ pares. A saída é traduzir só entre vizinhas, com $N-1$ tradutores, e compor. Para isso funcionar, a composição de duas lentes boas precisa ser boa.

::: teorema Lentes bem-comportadas compõem
Se $(\text{ver}_1, \text{gravar}_1)$ liga $C$ a $B$, $(\text{ver}_2, \text{gravar}_2)$ liga $B$ a $A$, e as duas obedecem às duas leis, então também obedece o par
$$ \text{ver}(c) = \text{ver}_2(\text{ver}_1(c)), \qquad \text{gravar}(a, c) = \text{gravar}_1(\text{gravar}_2(a, \text{ver}_1(c)),\, c) $$
:::

::: demonstracao
*Ler e devolver.* Seja $b = \text{ver}_1(c)$. Então $\text{gravar}(\text{ver}(c), c) = \text{gravar}_1(\text{gravar}_2(\text{ver}_2(b), b), c)$. Pela primeira lei da segunda lente, o miolo é $b$. Sobra $\text{gravar}_1(\text{ver}_1(c), c)$, que é $c$ pela primeira lei da primeira lente.

*Gravar e ler.* Seja $b' = \text{gravar}_2(a, \text{ver}_1(c))$. Então $\text{ver}(\text{gravar}(a, c)) = \text{ver}_2(\text{ver}_1(\text{gravar}_1(b', c)))$. Pela segunda lei da primeira lente, isso é $\text{ver}_2(b')$, que é $a$ pela segunda lei da segunda lente.
:::

A demonstração é curta e a consequência é grande: quem escreve a versão 4 só precisa entender a 3. É a mesma modularidade que Ajmani persegue, com a condição de que cada versão esteja ligada só à anterior [@ajmani2004, p. 21]. Ela tem um preço, que ele também mostra: se um passo do meio não consegue representar uma operação, tudo que passa por ele fica impedido, mesmo que as pontas se entendessem [@ajmani2004, p. 57]. Uma versão intermediária pobre empobrece a corrente inteira.

## O que não dá para traduzir deve ser recusado
Às vezes nenhuma tradução satisfaz as duas exigências. O exemplo clássico é uma promessa sobre a história. Se a forma antiga é um conjunto que só cresce, e alguém confia nisso, a forma nova com `remover` faz a antiga mentir: um item que estava lá some. Não há tradução boa, porque o defeito está na promessa.

A saída de Ajmani é **recusar** chamadas: na forma simulada, as operações que levariam a uma contradição falham de modo explícito. Ele impõe um limite: a forma atual, que é a de verdade, nunca pode ter chamadas recusadas por causa da convivência [@ajmani2004, p. 37]. Ele também aponta o preço: recusar piora o serviço, e às vezes é melhor enfraquecer a relação exigida entre as duas formas [@ajmani2004, p. 49].

Há também a recusa por escolha. No exemplo maior da tese, um servidor de arquivos troca as permissões do Unix por listas de acesso. Toda permissão antiga cabe em uma lista; muitas listas não cabem em permissões. Dá para guardar à parte o que não coube, com bastante trabalho. Ou dá para recusar, enquanto a convivência durar, as listas que a forma antiga não sabe dizer [@ajmani2004, p. 52-55]. A segunda opção limita a forma nova por algumas semanas e corta quase toda a complexidade.

Litt e colegas chegaram ao mesmo muro com um programa de tarefas de verdade. Uma versão tem um responsável por tarefa; a outra, vários. Alguém na versão antiga remove o responsável. O que fazer com os demais? Eles descrevem três objetivos que não cabem juntos: as duas versões veem a mesma realidade, ninguém altera o que não enxerga, e a ação tem o efeito que a pessoa esperava [@litt2020]. Remover todos fere o segundo. Remover só o primeiro faz surgir outro nome no lugar, e fere o terceiro. **Fidelidade tem limite, e a escolha de qual objetivo ceder é de produto**, e não de quem escreve o tradutor.

Traduzido para o dia a dia: se `reservar` não consegue representar a lista de espera, ela deve responder "não sei atender este caso, use `reservar_em`", e não inventar uma reserva confirmada. Um erro claro vira uma conversa. Uma tradução falsa vira um cliente na porta sem lugar.

# quebre
## Zero chamadas não é o mesmo que ninguém
A equipe do exemplo procurou no próprio projeto e não achou ninguém. Trocar a busca por um contador melhora muito, e deixa um erro mais discreto: tratar "não vi" como "não existe".

A estatística médica tem uma regra para isso. Se um efeito ruim não apareceu em $n$ pacientes, o limite superior de 95% para a chance dele é cerca de $3/n$, e não zero [@eypasch1995]. A versão para chamadas usa o tempo no lugar dos pacientes. Se um cliente chama em instantes independentes, com ritmo $\lambda$ por dia, a chance de ele não aparecer em $T$ dias é $e^{-\lambda T}$. Isso só fica abaixo de 5% quando

$$ T \ge \frac{-\ln 0{,}05}{\lambda} \approx \frac{3}{\lambda} $$

Ou seja, a janela precisa ter três vezes o intervalo médio entre as chamadas de quem chama menos.

```python rodar
from math import exp, log

ritmos = {"todo dia": 1, "toda semana": 1 / 7, "todo mês": 1 / 30, "todo ano": 1 / 365}
print("quem chama    não visto em 30 dias  em 90 dias  janela para 95%")
for nome, por_dia in ritmos.items():
    escapa = [exp(-por_dia * dias) for dias in (30, 90)]
    janela = -log(0.05) / por_dia
    print(f"{nome:12} {escapa[0]:16.1%} {escapa[1]:14.1%} {janela:10.0f} dias")
```

Trinta dias sem chamadas, o prazo que muita equipe adota, deixam passar mais de um em cada três clientes mensais e quase todos os anuais. O fechamento do ano, a declaração de imposto, a rematrícula: são chamadas raras e são as que mais doem quando falham.

::: limite O que este modelo não diz
Chamadas de fechamento não são independentes. Têm data marcada. Para elas, o modelo é pessimista quanto ao tempo e cego quanto ao calendário: uma janela de doze meses que inclua o fechamento acha o cliente com certeza, e uma de onze que o exclua não o acha nunca. A saída é perguntar **quais datas** a janela precisa conter, e não só quantos dias. O modelo serve para derrubar prazos curtos, e não para justificar um prazo exato.
:::

## O ensaio de retirada, e o que ele descobre de verdade
Wright conta que, no Google, a equipe que vai desligar algo anuncia paradas planejadas, cada vez mais longas, nos meses anteriores. Elas revelam dependências que ninguém conhecia [@wright2020dep]. A ideia parece encurtar a espera. Faça a conta com quatro paradas, de 1, 4, 24 e 72 horas:

```python rodar
from math import exp

ritmos = {"todo dia": 1, "toda semana": 1 / 7, "todo mês": 1 / 30, "todo ano": 1 / 365}
paradas_h = [1, 4, 24, 72]
print("quem chama   " + "".join(f"{h:>6} h" for h in paradas_h) + "   todas")
for nome, por_dia in ritmos.items():
    achado = [1 - exp(-por_dia * h / 24) for h in paradas_h]
    todas = 1 - exp(-por_dia * sum(paradas_h) / 24)
    print(f"{nome:12} " + "".join(f"{p:8.0%}" for p in achado) + f"{todas:8.0%}")
```

As quatro juntas somam pouco mais de quatro dias, e acham o cliente mensal em 13% das vezes. É a mesma chance de quatro dias de contador ligado, porque a conta depende só do tempo observado. **A parada não enxerga mais longe do que o registro.** Esta conclusão é da aula, tirada do modelo.

O valor dela é outro. O contador diz que *alguém* chamou, muitas vezes só com um endereço de rede. A parada faz esse alguém procurar você. E ela testa uma coisa que nenhum contador mede: se o cliente falha de forma limpa ou se arrasta outros junto. Use o contador para saber se há gente, e a parada para saber quem é e o que acontece.

## O intervalo tem defeitos próprios
Durante a convivência, o sistema roda em uma configuração que não existia antes e não existirá depois. É a menos testada. Yongle Zhang e colegas estudaram 123 falhas reais de atualização em oito sistemas distribuídos muito usados. O verificador que construíram a partir disso achou mais de 800 incompatibilidades de formato de dados entre versões [@zhang2021]. Lemos só o resumo desse trabalho, e ele sustenta um conselho modesto: o teste automático precisa rodar também a combinação "cliente antigo com fornecedor novo", e não só as pontas.

Outros quatro defeitos são comuns no código:

- **A casca ganha regra própria.** Alguém corrige um arredondamento só na função antiga, "por enquanto". Agora são duas regras, e a retirada muda resultados.
- **O efeito acontece duas vezes.** As duas formas enviam a mensagem de confirmação, ou o contador de vendas soma nas duas. A forma antiga deve *chamar* a nova, e o efeito deve morar em um lugar só.
- **O nome sai de um lugar e continua em outro.** Gangqiang He e Guanping Xiao seguiram 830 formas depreciadas de 33 bibliotecas Python. Em 25,2% dos casos com algum fim observado, a definição e a chamada deixaram de valer em versões diferentes, quase sempre porque um apelido manteve viva uma chamada cuja definição já tinha saído [@he2026, p. 1 e 15]. Quem confere a contração procurando a definição no código tira a conclusão errada. Confira *chamando*.
- **A gravação dupla não é uma transação.** No desafio, as duas colunas ficam no mesmo banco e mudam juntas. Em dois sistemas, uma escrita pode falhar e a outra não. Isso é assunto de [aula:duplaescrita].

## Migrações que terminam, e quanto custam
Celal Ziftci e colegas contam uma troca de identificadores de 32 para 64 bits no Google. Feita à mão, uma única instância levou cerca de dois anos [@ziftci2025, p. 3]. Com uma ferramenta que acha os lugares, pede a mudança a um modelo de linguagem e valida com testes, três pessoas fizeram 39 migrações em doze meses: 595 mudanças, das quais 74,45% foram geradas pelo modelo [@ziftci2025, p. 1].

O número mais citado do artigo é "50% menos tempo". Leia a letra miúda, que os autores não escondem. Ele é uma *estimativa* das três pessoas, sem medição do tempo gasto; elas também ajudaram a construir a ferramenta; não houve grupo de comparação; e só se estudou um tipo de migração [@ziftci2025, p. 7 e 9]. O que o estudo mostra com firmeza é que dá para gerar e revisar mudanças mecânicas em volume. Quanto isso economiza segue sem medida.

## O que os estudos desta aula não alcançam
Quase toda a evidência vem de bibliotecas abertas, muitas em Java, em que uma ferramenta compara assinaturas. Isso deixa três buracos.

1. **Comportamento.** Uma função que passa a devolver a lista em outra ordem não muda de assinatura. Os estudos que comparam assinaturas não veem isso. O do npm, que roda testes, vê uma parte. A parte "Preveja" mostrou o tamanho do que falta.
2. **Uso real.** Xavier e colegas contaram como atingido todo cliente que *importa* o tipo alterado, e chamam isso de pior caso [@xavier2017, p. 140]. O número pode ser menor. Não pode ser lido como "2,54% dos programas pararam".
3. **Empresas por dentro.** Dois times na mesma empresa podem se telefonar. Clientes anônimos de uma biblioteca, não. A aula aplica a sistemas internos lições tiradas de ecossistemas públicos, e essa passagem é um argumento, não um resultado.

## Quando as duas formas não cabem no mesmo programa
Em uma biblioteca, a convivência tem um adversário que não aparece em um serviço. Um programa usa as peças P e Q. P pede a versão 1 da biblioteca, Q pede a 2, e a linguagem só deixa carregar uma. Se a versão 2 já contraiu, o programa não tem saída: precisa esperar P migrar, e P é de outra pessoa.

Uma equipe ouvida por Laerte Xavier achou uma saída: publicou a versão incompatível como uma biblioteca *nova*, com outro nome. Quem quisesse podia instalar as duas lado a lado e migrar aos poucos [@xavier2017tese, p. 51]. É a mudança em paralelo feita com nomes de pacote. O custo também é o de sempre, com um agravante: quem procura uma versão mais nova pelo nome antigo não acha nada, e não fica sabendo que ela existe.

## Quando a técnica é um mau negócio
Fazer em paralelo custa a escrita da casca, a manutenção das duas formas por $T$ semanas e a retirada. Fazer de uma vez custa um passo maior, em que tudo muda junto. Se todos os usos estão em um projeto só, cabem em uma revisão e têm testes, o passo único é mais curto e mais seguro, porque não deixa nada para lembrar.

O passo único deixa de caber conforme o projeto cresce. No relato do Google, quanto maior a base e mais gente mexendo nela, *menor* é a maior mudança que se consegue fazer de uma vez, por causa de conflitos, de testes e de revisão [@wright2020lsc]. A pergunta, então, não é se a equipe é cuidadosa. É quantas pessoas podem mexer nesses arquivos enquanto você trabalha.

# agora
## Exercícios
::: exercicio Quebra ou não quebra?
Uma função devolve o estado de um pedido, que pode ser "aberto" ou "entregue". Diga, para cada mudança, se ela quebra algum cliente possível: (a) aceitar também o número do pedido como texto; (b) devolver também "extraviado"; (c) deixar de devolver "aberto"; (d) exigir o CPF, antes opcional.
:::
::: solucao
(a) Não quebra: aceita mais na entrada. (b) Quebra quem tem só dois caminhos no código, porque devolve mais na resposta. (c) Não quebra quem trata os dois casos; o caminho de "aberto" vira código morto. (d) Quebra quem não mandava o CPF.

A assimetria é a da tabela em "Linha a linha": alargue as entradas, estreite as respostas.
:::

::: exercicio Que data prometer?
Há 40 usos, e em média cada um leva 6 semanas para sair. Pelo modelo da parte "Veja rodar", quando a metade terá saído? E 90%? E o último? O que você diria à diretoria?
:::
::: solucao
A metade sai em $6 \ln 2 \approx 4{,}2$ semanas, e 90% saem em $6 \ln 10 \approx 13{,}8$. O último sai, em média, em $6\,(1 + 1/2 + \dots + 1/40) \approx 25{,}7$ semanas.

Diga duas datas: o fim da parte volumosa, em torno de 14 semanas, e o começo do trabalho individual com os quatro usos que restarem. Não prometa o último pela média, porque em cerca de 4 de cada 10 casos ele demora mais que isso, e os usos que sobram costumam ser os mais difíceis. O modelo não sabe disso.
:::

::: exercicio Quanto tempo contar?
O cliente mais raro que você conhece chama uma vez por mês, em dia qualquer. Que janela sem chamadas dá 99% de confiança de que ele parou? E se ele chama sempre no dia 5?
:::
::: solucao
$T \ge -\ln(0{,}01) \times 30 \approx 138$ dias. Se ele chama sempre no dia 5, uma janela de 31 dias contém um dia 5, e zero chamadas nela já mostra que ele parou ou falhou naquele mês. Dois meses separam as duas hipóteses melhor que um. Conhecer o calendário vale mais do que esperar.
:::

::: exercicio Uma lente para nomes
O cadastro tinha `nome completo` e passou a ter o par (nome, sobrenome). A forma antiga lê os dois juntos, com um espaço, e grava separando no primeiro espaço. Que lei falha, e para quem? Conserte o que for possível.
:::
::: solucao
Falham as duas, em casos diferentes.

```python rodar
def ver(c):
    return f"{c[0]} {c[1]}"


def gravar(v, c):
    nome, _, resto = v.partition(" ")
    return (nome, resto)


def gravar_melhor(v, c):
    return c if v == ver(c) else gravar(v, c)


pessoas = [("Iara", "Lima"), ("Ana Maria", "Lima"), ("João", "de Souza")]
visoes = ["Iara Lima", "Ana Maria Lima", "Raoni"]
for f in (gravar, gravar_melhor):
    lei1 = [c for c in pessoas if f(ver(c), c) != c]
    lei2 = [v for v in visoes for c in pessoas[:1] if ver(f(v, c)) != v]
    print(f.__name__, "| ler e devolver:", lei1, "| gravar e ler:", lei2)
```

"Ana Maria Lima" volta como ("Ana", "Maria Lima"): ler e devolver sem mexer estragou o cadastro. A versão melhor compara com a visão atual e, se nada mudou, devolve o registro intacto. A primeira lei passa a valer sempre, por construção.

A segunda continua falhando para "Raoni", que tem um nome só: a leitura acrescenta um espaço no fim. Isso se conserta em `ver`, tirando o espaço quando não há sobrenome.

Sobra um defeito que nenhuma das duas leis acusa. Se a forma antiga muda "Ana Maria Lima" para "Ana Maria Souza", a separação volta a ser um palpite. A informação sobre onde o nome acaba não existe na visão antiga, e nenhum código a inventa. É um caso para recusar a gravação pela forma antiga ou para perguntar à pessoa. Litt e colegas chegam ao mesmo exemplo e à mesma conclusão: juntar nomes é seguro, separar não é [@litt2020].
:::

::: exercicio Esperar ou fazer você mesma?
Restam 20 usos, cada um com tempo médio de 8 semanas. Manter a forma antiga custa 2 dias de trabalho por semana, e migrar um uso dos outros custa 1 dia. A partir de quantos usos restantes compensa fazer você mesma? Quanto se economiza em relação a só esperar?
:::
::: solucao
Pela regra da parte "Veja rodar", compensa quando restam menos de $c\,m/h = 2 \times 8 / 1 = 16$ usos.

Só esperar custa $c\,m\,(1 + 1/2 + \dots + 1/20) \approx 57{,}6$ dias. Esperar até restarem 15 e fazer esses 15 custa $16\,(1/16 + \dots + 1/20) + 15 \approx 19{,}5$ dias. Um terço. Com manutenção de meio dia por semana, o limite cai para 4 e a economia encolhe: 14,4 contra 10,1 dias. O que decide não é a paciência da equipe. É o custo semanal de manter as duas.
:::

::: exercicio Mensagens em trânsito (nível de qualificação)
No programa da parte "Linha a linha", quem lê vê sempre o que acabou de ser escrito. Agora há uma fila: mensagens antigas continuam esperando depois que quem escreve mudou. Modele a fila como o conjunto dos tipos de mensagem que ela ainda pode conter, com o passo "esperar a fila esvaziar". Ache os planos mais curtos e prove que todo plano correto contém uma espera.
:::
::: solucao
O estado passa a ter três partes: quem escreve, quem lê e o que há na fila. Um estado é seguro quando quem lê entende **tudo** que está na fila.

```python rodar
from collections import deque

escreve = {"só a": {"a"}, "a e b": {"a", "b"}, "só b": {"b"}}
le = {"lê a": {"a"}, "lê b ou a": {"a", "b"}, "lê b": {"b"}}


def seguro(leitor, fila):
    return all(escreve[tipo] & le[leitor] for tipo in fila)


def vizinhos(escritor, leitor, fila):
    for novo in escreve:
        if novo != escritor:
            yield f"escreve {novo}", (novo, leitor, fila | {novo})
    for novo in le:
        if novo != leitor:
            yield novo, (escritor, novo, fila)
    yield "espera a fila esvaziar", (escritor, leitor, frozenset({escritor}))


def buscar(inicio):
    pendentes, passos, menor = deque([(inicio, [])]), {inicio: 0}, None
    while pendentes:
        estado, plano = pendentes.popleft()
        if estado[:2] == ("só b", "lê b") and len(plano) <= (menor or len(plano)):
            menor = len(plano)
            print(len(plano), "passos:", " | ".join(plano))
        for nome, novo in vizinhos(*estado):
            curto = passos.get(novo, len(plano) + 1) >= len(plano) + 1
            if seguro(novo[1], novo[2]) and curto:
                passos[novo] = len(plano) + 1
                pendentes.append((novo, [*plano, nome]))


inicio = ("só a", "lê a", frozenset({"só a"}))
buscar(inicio)
```

São os dois caminhos de antes, com uma espera em cada um e em lugares diferentes. Quem dobra a escrita espera antes de mudar a leitura. Quem dobra a leitura espera antes de estreitá-la.

**Prova de que a espera é necessária.** No começo, a fila contém mensagens "só a". O único passo que tira um tipo da fila é a espera; escrever só acrescenta. Em um plano sem espera, "só a" está na fila em todos os estados, inclusive no último. O último tem um leitor que só entende b, e "só a" não tem b. O estado final não é seguro, contradição. $\blacksquare$

Na prática, a espera dura o tempo de retenção da fila. Se ela guarda mensagens por sete dias, o plano leva pelo menos sete dias, por mais rápido que se programe. Se guarda para sempre, a leitura tolerante também é para sempre, e a contração não existe.
:::

## Um roteiro de pesquisa que cabe em um semestre
**Pergunta.** Em um projeto aberto, proibir uso novo acelera a retirada de uma forma depreciada?

**Dado.** Escolha 30 funções depreciadas em bibliotecas com histórico público. Conte os usos em cada mês, separando os que entram dos que saem. Marque o mês em que o projeto passou a falhar o teste para uso novo, se passou.

**Método.** Compare o ritmo de saída antes e depois da proibição, e com funções que nunca a tiveram. O modelo desta aula prevê algo que pode ser desmentido: a proibição muda a *entrada*, e o ritmo de *saída* por uso continua igual. Se a saída também acelerar, a proibição está agindo por outro caminho, talvez como sinal de que a retirada é séria.

**Ameaças.** Quem proíbe uso novo já é uma equipe mais organizada, e a diferença pode vir dela. Usos fora do repositório não aparecem. Trinta casos permitem descrever e sugerir, e não generalizar.

# lembrar
## Retirar ou traduzir para sempre?
::: debate Duas respostas para a mesma cauda
**Retirar.** Wright parte de que manter dois sistemas cobra todo ano e trava o novo. Sem dono e sem prazo, ele diz, a migração não termina: a depreciação só de aviso rende um pouco menos de uso novo e quase nenhuma saída [@wright2020dep]. O contexto dele é um repositório único, em que a equipe enxerga todos os usos e pode editá-los.

**Traduzir.** Litt, van Hardenberg e Henry isolam a tradução em uma camada feita de lentes que se compõem. O programa principal só conhece a forma atual, e as antigas são atendidas pela camada, por tempo indeterminado. O contexto deles é o oposto: programas que rodam na máquina das pessoas e trocam dados sem um centro [@litt2020].

As duas posições dependem de quem paga. Christopher Bogart e colegas entrevistaram pessoas de três ecossistemas de pacotes, Eclipse, npm e CRAN, e mostraram que as regras de cada um *deslocam* o custo da quebra entre quem mantém e quem usa [@bogart2021]. Não há custo zero. Há a decisão de quem fica com ele.
:::

Um critério que combina os três, e que é da aula: **retire quando você consegue enumerar os clientes e ajudá-los; traduza quando não consegue**. No segundo caso, trate o tradutor como produto, com testes das duas leis e com gente responsável. O pior lugar é o meio, em que se promete a retirada e se vive como se ela não fosse acontecer.

## O que ainda está em aberto
::: aberto Detectar quebra de comportamento
**Pergunta.** Dá para avisar, antes da publicação, que uma mudança sem alteração de assinatura vai quebrar clientes? Ochoa e colegas dizem que faltam conjuntos de teste para comparar ferramentas nesse tipo de incompatibilidade [@ochoa2022, p. 41]. Zhang e colegas montaram um, com 671 funções, e o analisador deles achou 90% das quebras, com 81% de acerto nos alertas [@zhang2022, p. 2]. O conjunto foi feito pelos autores da própria ferramenta, e nenhuma decisão automática consegue saber, em geral, se dois programas se comportam igual.

**Como investigar.** Rodar os testes dos clientes contra a versão nova, como fez o estudo do npm, em escala maior. **Ameaça.** Só se vê o que os clientes testam. Um cliente sem testes conta como "não quebrou". **Mudaria a conclusão** mostrar que as quebras achadas assim coincidem com as que as pessoas relatam depois.
:::

::: aberto Quanto a automação economiza
**Pergunta.** Uma ferramenta com modelo de linguagem reduz o trabalho total de uma migração, contando a revisão? Os autores do estudo do Google apontam a falta de medida direta do esforço e de comparação com outras técnicas [@ziftci2025, p. 9].

**Como investigar.** Sortear os lugares a migrar entre dois grupos, com e sem a ferramenta, e cronometrar também quem revisa. **Ameaça.** Quem conhece a ferramenta trabalha mais rápido com ela. **Mudaria a conclusão** achar que o tempo saiu de quem escreve e foi para quem revisa.
:::

::: aberto Por que tanta gente não reage
**Pergunta.** Quem ignora uma depreciação não viu, não pôde ou não quis? As 79 pessoas ouvidas por Sawant e colegas citaram, nesta ordem, a falta de alternativa adequada, o custo alto e a ausência de incentivo [@sawant2019, p. 3826]. São respostas de quem se dispôs a responder.

**Como investigar.** Oferecer a um grupo sorteado de projetos a mudança pronta, e a outro só o aviso. Se o primeiro aceitar em massa, o obstáculo era custo. Se não, era interesse. **Ameaça.** Projetos parados não respondem a nada e precisam ser contados à parte, como fizeram Robbes e colegas.
:::

## O que levar daqui
A técnica cabe em uma linha, e a dificuldade está na última palavra dela. Expandir é código. Migrar é convivência com outras pessoas, e tem uma cauda que cresce com o logaritmo do número de usos. Contrair é uma afirmação sobre o que você não vê. Feche a entrada de usos novos no primeiro dia, conte por uma janela que inclua o cliente mais raro, e trate a tradução entre as duas formas como código de verdade, com duas leis para testar.

O custo de *não* contrair, somado mês a mês, tem um nome, e é o assunto de [aula:divida].
