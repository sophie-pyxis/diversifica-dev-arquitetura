# ideia
## "Um pedido por venda" são duas promessas, e cada uma falha de um jeito
A frase parece uma só. Separe as duas metades e o projeto inteiro muda de forma.

::: definicao As duas metades, nesta aula
**No máximo um.** Em nenhum momento o ERP tem dois pedidos da mesma venda. Uma violação é um fato: dá para apontar o dia, a hora e os dois números.

**Pelo menos um, com prazo.** Toda venda fechada ganha um pedido em até um tempo combinado. Uma violação é uma ausência: ela só existe porque alguém sabia que o pedido deveria estar ali.
:::

A primeira metade se protege **na porta**, no instante de gravar. A segunda não tem porta. Nenhum programa do lado do ERP pode recusar um aviso que não chegou. Ela precisa de alguém que olhe o relógio e a lista do outro lado.

Por isso a solução do viveiro tem duas peças, e não uma peça e um reforço. A referência única cuida do que veio demais. A conferência cuida do que não veio. Tirar a segunda "porque a primeira já funciona" é um corte comum no fim do orçamento, e a parte "Veja rodar" mostra o que ele custa.

Vale notar quem sofre com cada falha. O pedido dobrado aparece logo: Nilton separa as mudas duas vezes, e o caminhão volta cheio. O pedido ausente é silencioso. Quem descobre é a cliente, na data da entrega.

## O caso que os manuais descrevem é este mesmo
A situação do viveiro não tem nada de exótica. O guia de padrões de integração da Salesforce abre um dos capítulos com ela: a oportunidade fecha no CRM, o CRM não processa pedidos, e o pedido precisa nascer em outro sistema, sem que o CRM fique esperando [@sfpatterns2026, p. 16]. O nome do padrão, em inglês, quer dizer "dispare e esqueça".

O nome engana. Quem dispara pode esquecer. A **empresa** não pode. No mesmo capítulo, o documento conta o que sobra para alguém lembrar: em um dos meios oferecidos, as novas tentativas automáticas param em 24 horas, e o que falhou vai para uma lista que uma administradora precisa vigiar [@sfpatterns2026, p. 21]. O esquecimento do programa vira o trabalho de uma pessoa. Se ninguém disser quem é ela, o trabalho não some; some a pessoa.

Do lado do ERP, a preocupação é a outra metade. A documentação da SAP para um adaptador que entrega documentos avisa: se ninguém define o identificador da mensagem, o adaptador cria um novo, e uma mensagem já entregue pode ser processada de novo quando alguém repete o envio [@sapidoc2026]. Leia as duas páginas juntas e a costura aparece. Um fornecedor diz "posso mandar mais de uma vez". O outro diz "só reconheço a repetição se você mantiver o nome". O contrato que une as duas frases não está em nenhum dos dois manuais. Ele é seu.

## A venda não vira pedido: ela autoriza um pedido
Dizemos "a venda vira pedido", como se um documento se transformasse no outro. [aula:erpcrm] mostrou que eles afirmam coisas diferentes: um conta que houve acordo, o outro manda a empresa trabalhar. Entre os dois existe uma decisão, e a integração a toma sozinha, dezenas de vezes por hora.

Que decisão? A de que **já se pode trabalhar**. Digitando à mão, alguém passava os olhos: o endereço existe? É a mesma cliente? Cabe no caminhão? Quando a digitação some, essas perguntas não são respondidas. Elas só deixam de ser feitas, a menos que alguém as escreva no contrato.

| O que a venda sabe | O que o pedido precisa | Quem completa |
|---|---|---|
| cliente do CRM, `C1` | cliente do ERP, `000001` | a tabela de pares, de [aula:mestreerp] |
| valor combinado | itens, quantidades, preço de cada um | o CRM, se vender por item |
| "entregar na semana que vem" | data, endereço, quem recebe | vendas |
| nada sobre imposto | operação fiscal e tributos | o ERP, com a área fiscal |
| nada sobre o chão da cliente | se dá para entregar naquele dia | hoje, ninguém |

A última linha parece um detalhe de viveiro. Ela é o centro da cena que está em "Agora você".

## Uma visita rápida às aulas que sustentam esta
Este caso junta peças já estudadas. Ele usa os resultados delas e não os repete.

- Por que gravar em dois sistemas e avisar depois sempre deixa uma fresta: [aula:duplaescrita].
- Como guardar o aviso junto com a gravação: [aula:outbox].
- O que uma conferência enxerga e o que nenhuma enxerga: [aula:reconciliar].
- Quem manda em cada campo do cliente: [aula:mestreerp].
- O que acontece depois do pedido, da remessa ao dinheiro: [aula:pontaponta].
- Como cada produto recebe a chamada: [aula:sapidoc], [aula:protheusrest], [aula:sfcdc].
- O que ligar um sistema de fora pode custar em licença: [aula:licencaindireta].

O que fica para esta aula é a **montagem**: que garantia sai da soma das peças, em que condições ela deixa de valer, quem atende o que sobra e o que a empresa perde quando a digitação desaparece.

# imagine
## O prego numerado acerta na recusa e esconde o corte
**Onde a imagem acerta.** Ramiro não pergunta se o bilhete é o primeiro ou o segundo. Ele olha o prego. A resposta depende do que já existe, e não da memória de quem mandou.

**Onde engana.** No ateliê, pendurar o bilhete e ver que o prego está ocupado é um gesto só. Em um programa, olhar e gravar são dois instantes. Se dois costureiros olham o mesmo prego vazio, os dois cortam o tecido. A parte "Linha a linha" conta em quantas ordens isso acontece.

**O que esconde.** Primeiro, os pregos acabam. Se no fim do ano alguém limpa a parede, a encomenda 1 do ano passado volta a ser aceita. Segundo, Dalva lê o caderno em voz alta **todo dia**, e a história não diz o que acontece quando ela sai de férias. Terceiro, Ramiro às vezes gritava lá para cima: "essa gola não combina com esse pano!". Um cesto que desce sozinho leva o bilhete e não traz o grito de volta.

# preveja
## "É só tentar de novo"
Tentar de novo é a reação certa a uma falha de rede e também a origem do pedido dobrado. Ganesan Ramalingam e Kapil Vaswani partem dessa tensão. O caminho natural diante de uma falha é repetir, e repetir só dá certo quando a operação aguenta ser repetida. O trabalho deles trata juntas duas coisas que costumam ser estudadas em separado, a queda do processo e a mensagem duplicada [@ramalingam2013].

A previsão errada não está em repetir. Está em achar que o **silêncio** quer dizer "não aconteceu". O silêncio tem dois passados possíveis: o ERP nunca recebeu, ou recebeu, gravou, e a resposta se perdeu na volta. De quem mandou, os dois parecem iguais.

## "Chamar direto é mais simples do que avisar"
Mais simples de desenhar, sim. A opção recusada pela arquitetura, o CRM chamando o ERP na hora, tem uma seta só. Conte as situações em que Cecília fica sem resposta: o ERP parado, o ERP lento, a rede entre os dois, a resposta perdida. Em todas, ela vê uma tela girando depois de a cliente ter dito sim. O que ela faz? Clica de novo.

A chamada direta não elimina a repetição. Ela troca de autor: em vez de um programa que repete com a mesma referência, uma pessoa que repete com pressa. Se a tela criar uma referência nova a cada clique, a porta não reconhece ninguém.

## "Se o total bate, está tudo lá"
O CRM fechou 400 vendas, e o ERP tem 400 pedidos. Uma venda faltou, e outra entrou duas vezes. O total é o mesmo.

[aula:reconciliar] prova que nenhuma soma fecha esse ponto cego. Há uma novidade recente que mostra o mesmo erro em outro tipo de funcionária. Boao Dong pôs seis configurações de agentes de inteligência artificial diante de uma operação que falhou sem dizer se tinha acontecido, em 6.840 execuções simuladas. Quando o sistema deixava consultar **o registro**, os agentes quase nunca duplicavam: de 0 a 7% dos casos de falha. Quando a consulta devolvia só uma contagem ou um saldo, uns reenviavam e outros paravam. Houve configuração com até 70% de repetições perigosas [@dong2026, p. 1]. E das 442 execuções que duplicaram olhando só o total, 422 terminaram com um relatório de sucesso [@dong2026, p. 2].

É um teste em laboratório, com tarefas inventadas, de um autor só, ainda sem revisão por pares. A lição combina com a do viveiro e serve para gente e para máquina: ofereça a pergunta "**existe pedido desta venda?**", e não "quantos pedidos existem?".

::: exemplo Antes de seguir, aposte
O viveiro liga tudo como a aula desenhou. Seis semanas depois, nenhuma venda se perdeu e nenhuma se repetiu. Mesmo assim, uma prefeitura perde 140 mudas em uma manhã, e a causa é a ligação. Escreva em uma frase o que você acha que aconteceu. A resposta está em "Agora você".
:::

# rodar
## As 27 histórias de um aviso, contadas uma a uma
Em vez de discutir se a chave "deve ser suficiente", dá para listar tudo o que pode acontecer. Suponha até três tentativas. Cada uma tem um de três destinos: se perde no caminho; o ERP grava e a resposta se perde; o ERP grava e a resposta chega. São $3^3 = 27$ histórias. O programa passa todas por quatro desenhos.

```python rodar
from itertools import product


# destino de cada tentativa:
# P = perdida no caminho
# S = o ERP gravou, e a resposta se perdeu
# C = o ERP gravou, e a resposta chegou
def tentativas(historia, repete):
    feitas = []
    for destino in historia:
        feitas.append(destino)
        if destino == "C" or not repete:
            break
    return feitas


def pedidos(historia, repete, chave, confere):
    gravou = sum(d in "SC" for d in tentativas(historia, repete))
    if chave:
        gravou = min(gravou, 1)
    if confere and gravou == 0:
        gravou = 1
    return gravou


desenhos = {
    "só avisar": (False, False, False),
    "avisar e repetir": (True, False, False),
    "repetir com chave": (True, True, False),
    "chave e conferência": (True, True, True),
}
print("desenho              nenhum   um  vários")
for nome, opcoes in desenhos.items():
    conta = [0, 0, 0]
    for historia in product("PSC", repeat=3):
        conta[min(pedidos(historia, *opcoes), 2)] += 1
    print(f"{nome:20}", *(f"{n:6}" for n in conta))
```

Leia uma linha por vez.

**Só avisar** perde a venda em 9 das 27 histórias. É o desenho de quem confia na rede.

**Avisar e repetir** quase não perde, e cria pedidos dobrados em 10. A equipe que "resolveu" as perdas com um laço de repetição trocou um defeito silencioso por um barulhento.

**Repetir com chave** acaba com os dobrados. Sobra **uma** história com zero pedidos: a das três tentativas perdidas. Ela é uma linha em 27 na tabela, e não uma chance de 1 em 27. As histórias não são igualmente prováveis. Quando o ERP passa a tarde fora do ar, essa linha deixa de ser rara e vira a única.

**Chave e conferência** termina com um pedido em todas. O programa supõe que a conferência roda, enxerga a venda e consegue gravar. As três suposições têm nome e prazo, e a parte "Linha a linha" cuida delas.

## A venda das 14h59 não está pronta às 15h
A restrição do viveiro é o ERP parado uma hora por dia. Suponha que a parada vá das 14h às 15h. São 40 vendas por hora, e a ligação consegue criar 120 pedidos por hora quando o ERP está de pé. Os números continuam inventados. A que horas cada venda vira pedido?

```python rodar
CHEGAM = 40 / 60  # vendas por minuto
SAEM = 120 / 60  # pedidos que a ligação cria por minuto
PARADA = 60  # minutos, das 14h às 15h


def relogio(minutos):
    total = 14 * 60 + round(minutos)
    return f"{total // 60}h{total % 60:02}"


def pronto(venda):
    na_frente = venda * CHEGAM
    return max(venda, PARADA + na_frente / SAEM)


for venda in (0, 30, 59, 70, 80, 95):
    fim = pronto(venda)
    print(f"fechada {relogio(venda)}  pedido {relogio(fim)}  espera {fim - venda:3.0f} min")
acaba = PARADA * SAEM / (SAEM - CHEGAM)
print("a fila acaba às", relogio(acaba))
```

```svg alt="Gráfico: a fila sobe de 0 a 40 vendas entre 14h e 15h, com o ERP parado, e desce até zero às 15h30; uma linha verde às 15h20 marca quando fechar a lista de separação" legenda="Ande da esquerda para a direita. A subida é a parada; a descida é a sobra de capacidade. A linha verde é o primeiro momento em que todas as vendas até as 15h têm pedido."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M50 40V200H384" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="50" y="48" width="186.0" height="152" fill="#3f2529" opacity=".55"/><text x="143.0" y="66" font-size="15" text-anchor="middle" fill="#fb8b8b">ERP parado</text><path d="M50.0 200.0L236.0 56.0L329.0 200.0H384" fill="none" stroke="#6aaeff" stroke-width="3.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M50.0 200.0L236.0 56.0L329.0 200.0"/></circle><path d="M298.0 88V200" stroke="#34d399" stroke-width="2.5" stroke-dasharray="6 5"/><text x="316.6" y="82" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">feche a lista</text><text x="50.0" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">14h</text><text x="236.0" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">15h</text><text x="329.0" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">15h30</text><text x="22" y="61" font-size="15" text-anchor="start" fill="#a9b7c6">40</text><text x="26" y="204" font-size="15" text-anchor="start" fill="#a9b7c6">0</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#6aaeff">vendas esperando pedido</text></svg>
```

A venda das 14h59 ganha pedido às 15h20. A fila só acaba às 15h30, e durante essa meia hora até quem fechou depois da parada espera. A promessa "fechou até as 15h, sai no caminhão da tarde" depende de uma frase que não estava no projeto: **Nilton só pode fechar a lista de separação depois das 15h20**. Se ele fecha às 15h, como sempre fez, 40 vendas ficam para o dia seguinte. O programa está certo, o ERP está certo, e a promessa quebrou.

A conta geral cabe em uma linha. Se a parada dura $D$, as vendas chegam a um ritmo $\lambda$ e a ligação escoa a um ritmo $\mu$, maior que $\lambda$, a fila acaba

$$ \frac{D\,\lambda}{\mu - \lambda} $$

depois da volta. Com 40 e 120, é metade da parada. Se a ligação só escoasse 60 por hora, seriam duas horas. **A sobra de capacidade é o que compra a tarde de volta**, e quase ninguém a pede, porque nos dias bons ela parece desperdício.

Há um cuidado com o outro lado. Escoar mais rápido também empurra mais trabalho ao ERP no minuto em que ele acabou de voltar. Combine o ritmo com quem cuida dele. [aula:cascata] mostra o que uma volta apressada pode causar.

## Três minutos de paciência, e quantos alarmes falsos eles evitam
A conferência olha as duas pontas em um instante. Uma venda fechada há vinte segundos ainda está a caminho, e parecerá falta. Quantas são? A lei de [aula:little] responde: em média, o ritmo de chegada vezes o tempo de travessia. Com 40 vendas por hora e 3 minutos de travessia, há $40 \times 3/60 = 2$ vendas no caminho a qualquer momento. Sem folga, toda conferência acusa umas duas faltas que não existem. São 20 por dia, em 10 rodadas.

Vinte alarmes falsos por dia ensinam a pessoa a não olhar. Por isso a folga precisa ser maior que a travessia **ruim**, e não que a média. Aqui, 15 minutos cobrem um dia comum. No dia da parada, não cobrem, e a resposta certa não é aumentar a folga para 90 minutos todos os dias. É a conferência saber que o ERP estava fora e dizer isso.

A consulta faz essa distinção. O minuto é contado desde o começo do turno; `erp_ate` é até quando a leitura do ERP é confiável.

```sql rodar
create table vendas(venda text, valor int, minuto int);
insert into vendas values ('V1', 900, 10), ('V2', 400, 95),
  ('V3', 700, 20), ('V4', 250, 118), ('V5', 300, 101);
create table pedidos(venda text, valor int);
insert into pedidos values ('V1', 900), ('V2', 450),
  ('V8', 120);
create table leitura(agora int, folga int, erp_ate int);
insert into leitura values (120, 15, 100);

select coalesce(v.venda, p.venda) as venda, case
    when v.venda is null then 'pedido sem venda'
    when p.venda is not null and p.valor = v.valor then 'certo'
    when p.venda is not null then 'valor diferente'
    when v.minuto > agora - folga then 'a caminho'
    when v.minuto > erp_ate then 'não consegui conferir'
    else 'falta' end as resposta
from vendas v full join pedidos p on p.venda = v.venda
cross join leitura order by 1;
```

São seis respostas, e não duas. V4 fechou há dois minutos: está a caminho. V5 já passou da folga, mas fechou depois do último instante em que o ERP foi lido. Chamar V5 de falta seria acusar a venda por um defeito da leitura. Só V3 é uma falta de verdade.

O último texto da primeira passada sobre a quebra pedia essa diferença entre "não falta nada" e "não consegui conferir". A coluna `erp_ate` é o que permite cumprir o pedido. Sem ela, a conferência que não leu nada e a que leu tudo devolvem a mesma tela.

# linhas
## O que exatamente está garantido, e sob que condições
A primeira passada diz: a chave impede a repetição e a conferência acha a falta. Dá para dizer isso de um jeito que alguém possa derrubar. É o que torna a frase útil em uma revisão de arquitetura.

::: teorema Um pedido, e um só
Suponha quatro condições:
1. **Uma porta.** Todo pedido vindo de venda nasce por uma operação que verifica a referência e grava em um passo só, e a referência nunca é esquecida.
2. **Um nome.** Cada venda tem uma referência, sempre a mesma, e duas vendas nunca têm a mesma.
3. **Um olhar.** Toda venda fechada continua visível para a conferência até ter pedido.
4. **Uma volta.** A conferência roda de novo e de novo, e para cada venda que falta chega um momento em que a porta responde "criado" ou "já existia".

Então, em todo instante, cada venda tem no máximo um pedido; e toda venda fechada acaba tendo exatamente um. Isso vale para qualquer número de avisos repetidos, perdidos ou fora de ordem.
:::
::: demonstracao
**No máximo um.** Suponha dois pedidos da venda $v$. Pela condição 1, os dois passaram pela porta, um depois do outro, porque cada passagem é um passo só. Pela 2, trouxeram a mesma referência. Quando o segundo chegou, a referência do primeiro já estava gravada e não tinha sido esquecida. A porta teria respondido "já existia", sem gravar. Contradição.

**Pelo menos um.** Suponha que $v$ foi fechada e nunca ganha pedido. Pela condição 3, ela aparece como falta em toda rodada da conferência. Pela 4, em alguma rodada a porta responde "criado", e então há pedido, ou "já existia", e então já havia. Contradição.

As duas metades juntas dão exatamente um. Nenhum passo usou o número nem a ordem dos avisos.
:::

Repare no que a demonstração **não** usou: o aviso. A ligação inteira continua correta se nenhum aviso chegar. O aviso só compra velocidade. Essa é a pergunta para fazer a qualquer proposta de integração: *se o caminho rápido sumir por um dia, o que ainda é verdade?*

As condições são o lugar onde o projeto quebra de verdade. Uma por vez.

## Condição 1: a referência que alguém arquivou
"Nunca esquecida" parece exagero. Veja o ERP daqui a três anos. Para deixar as telas rápidas, alguém move os pedidos antigos para outra tabela. A regra de não repetir vale na tabela viva. Se uma conferência reprocessa vendas antigas, por engano ou por migração, a porta não reconhece nenhuma e cria todas outra vez.

A defesa é separar duas durações. O **pedido** pode ser arquivado. A **referência** fica, em uma tabela pequena com o código da venda, o número do pedido e a data. São poucos bytes por venda. Com 400 vendas por dia, 250 dias por ano, são 100 mil linhas por ano.

E "um passo só"? O programa põe duas cópias da ligação, A e B, diante da mesma venda V7. Cada uma pergunta e depois grava. Há seis ordens possíveis.

```python rodar
from itertools import permutations


def rodar(ordem, chave_unica):
    erp, viu, criados = [], {}, 0
    for copia in ordem:
        if copia not in viu:
            viu[copia] = "V7" in erp
        elif not viu[copia]:
            if chave_unica and "V7" in erp:
                continue
            erp.append("V7")
            criados += 1
    return criados


ordens = sorted(set(permutations("AABB")))
for ordem in ordens:
    print(
        " ".join(ordem), "| só pergunta:", rodar(ordem, False), "| chave única:", rodar(ordem, True)
    )
```

Quem só pergunta antes de gravar cria pedido dobrado em quatro das seis ordens. As duas que se salvam são aquelas em que uma cópia termina antes de a outra começar. É o que acontece no teste, com uma pessoa só clicando. Por isso o defeito passa na homologação e aparece na primeira tarde cheia.

Com a chave única, quem recusa é o banco, no instante de gravar. Se o seu produto não oferece essa regra em um campo que você possa usar, a frase "nós verificamos antes" não substitui. Peça ao fornecedor o nome do campo e o comportamento com dois pedidos simultâneos, por escrito. O contrato público de pedido da TOTVS, por exemplo, tem lugar para o número do pedido do cliente [@totvsorder]. A página do contrato não diz que esse campo recusa repetição. É a pergunta que falta fazer.

## Condição 2: quem dá o nome decide o que é "a mesma coisa"
Há quatro candidatos a referência, e cada um define "repetido" de outro jeito.

| Referência | Reconhece | Deixa passar | Bloqueia sem razão |
|---|---|---|---|
| número do **aviso** | o mesmo aviso reenviado | dois avisos da mesma venda | nada |
| código da **venda** | qualquer aviso da mesma venda | nada, enquanto a venda gerar um pedido só | o segundo pedido legítimo da mesma venda |
| **conteúdo**: cliente, itens, valor | reenvio idêntico | reenvio com uma vírgula mudada | duas compras iguais no mesmo dia |
| número criado **a cada tentativa** | nada | tudo | nada |

A última linha parece absurda e acontece muito. É o padrão do adaptador da SAP quando ninguém define o identificador [@sapidoc2026]. É também o que fez a maioria dos modelos no teste de Dong: três de cinco só acrescentavam a chave **na segunda tentativa**, quando ela já não pode reconhecer a primeira [@dong2026, p. 1]. A chave precisa nascer com a venda, antes da primeira chamada.

A terceira linha também foi medida. Artem Trofimov e Boris Novikov examinaram tentativas de recuperação de agentes que tinham feito parte do trabalho e falhado. Se o sistema reconhecesse repetições pelo conteúdo da chamada, teria pegado toda gravação danosa em 14 a 18 dos 30 casos com dano, e barrado gravações **necessárias** em outros 30 episódios [@trofimov2026, p. 4]. Duas prefeituras podem comprar 50 ipês por 1.500 no mesmo dia. A mesma pode comprar duas vezes.

O código da venda é a melhor escolha do viveiro, e carrega uma decisão escondida: *uma venda gera um pedido*. No dia em que uma prefeitura fechar uma venda para três praças, com três entregas, a chave correta vai recusar o segundo pedido. O conserto é dar nome ao que se repete, com a chave **venda mais entrega**: `V9-1`, `V9-2`, `V9-3`. Decida isso antes da primeira venda grande. Trocar a regra da chave depois exige reescrever a referência dos pedidos que já existem.

## Condição 3: sete dias é muito ou pouco?
A arquitetura do viveiro compara as vendas dos últimos 7 dias, de hora em hora. O número parece um palpite confortável. Dá para calcular o mínimo.

::: teorema O tamanho da janela
Seja $f$ a folga antes de chamar de falta e $S$ o maior tempo entre duas conferências seguidas que **terminaram bem**. Se a janela alcança pelo menos $f + S$, toda venda que o aviso perdeu é encontrada. Se é menor, existe uma venda que escapa.
:::
::: demonstracao
A venda fecha no instante $t$ e só pode ser acusada a partir de $t + f$. A próxima conferência que termina bem chega, no máximo, $S$ depois disso. Nesse momento a venda tem idade de até $f + S$. Se a janela alcança essa idade, a venda está nela.

Para a segunda frase, escolha o pior caso: a venda fica acusável logo **depois** de uma conferência boa, e a próxima boa demora $S$ inteiros. A idade dela será quase $f + S$. Uma janela menor já a deixou para trás, e nenhuma conferência futura volta a olhá-la.
:::

Com folga de 15 minutos, 7 dias aguentam $S$ de até 6 dias, 23 horas e 45 minutos. Um feriado longo cabe. Uma conta de acesso bloqueada na véspera das férias de Tadeu, não. Repare que $S$ não é o intervalo do agendamento. "De hora em hora" é o plano; $S$ é o que aconteceu no pior mês do ano.

```svg alt="Três barras a partir do fechamento da venda: novas tentativas por 24 horas, evento guardado por 72 horas e janela da conferência de 7 dias; só a última passa da faixa de um feriado de 4 dias" legenda="Cada barra é quanto tempo uma peça ainda se lembra da venda. Só a que passa da faixa amarela serve depois do feriado. Os dois primeiros prazos são de um guia de fornecedor, lido em 30/12/2026."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="28" y="30" width="196.79999999999998" height="206" fill="#3a3214" opacity=".6"/><text x="134.39999999999998" y="50" font-size="15" text-anchor="middle" fill="#facc15">feriado: 4 dias sem ninguém</text><text x="36" y="76" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">novas tentativas</text><rect x="28" y="84" width="49.199999999999996" height="20" rx="4" fill="#6aaeff"/><text x="85.19999999999999" y="99" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">24 horas</text><text x="36" y="132" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">evento guardado</text><rect x="28" y="140" width="147.6" height="20" rx="4" fill="#c084fc"/><text x="183.6" y="155" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">72 horas</text><text x="36" y="188" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">janela da conferência</text><rect x="28" y="196" width="344.4" height="20" rx="4" fill="#34d399"/><text x="364.4" y="211" font-size="15" text-anchor="end" fill="#0f1419" font-weight="700">7 dias</text><text x="36" y="258" font-size="15" text-anchor="start" fill="#a9b7c6">a venda fecha aqui</text><path d="M28 34V244" stroke="#e6edf3" stroke-width="2"/></svg>
```

Compare com os prazos do outro lado, que não são seus. No guia da Salesforce, um dos meios repete por 24 horas; outro guarda o evento por 72 horas, para quem quiser buscá-lo de novo [@sfpatterns2026, p. 21]. São números da versão 68, lidos em 30 de dezembro de 2026; confirme os do seu contrato. Um fim de semana prolongado passa de 72 horas. Quem confia só no replay perde a segunda-feira. A janela da conferência precisa ser **maior** que a memória do meio de transporte, porque ela existe para quando essa memória acaba.

Há uma saída mais forte do que a janela grande: trocar "os últimos 7 dias" por "todas as vendas fechadas que ainda não têm número de pedido". A venda só sai da lista quando o número volta do ERP e é gravado nela. Essa lista não tem idade. O próprio guia sugere esse caminho de volta, em que o CRM guarda o identificador do registro criado do outro lado [@sfpatterns2026, p. 18]. O preço é mais uma gravação, que também pode se perder. Então fique com as duas: a lista sem idade para achar, e a leitura do ERP para confirmar.

## Condição 4: uma porta que responde "não" para sempre
"Chega um momento em que a porta responde criado". Para V3, do cliente sem par, esse momento não chega enquanto Odete não ligar o cadastro. A ligação pode insistir de hora em hora por um mês. Pior: a insistência entra na mesma fila das vendas boas.

Separe as respostas por **quem pode mudá-las**.

| Resposta | O que muda a resposta | Quem age | Depois de quanto tempo sobe |
|---|---|---|---|
| fora do ar | o tempo | o programa, com espera crescente | 1 hora, para Tadeu |
| cliente sem par | uma pessoa do cadastro | Odete | 1 dia útil; 1 hora se há entrega marcada |
| item que não existe no ERP | uma pessoa de produtos | Nilton | 1 dia útil |
| valor diferente | o dono do campo | quem aprovou a mudança | antes da fatura |
| pedido sem venda | uma investigação | Tadeu, com vendas | 2 dias úteis |

As vendas que esperam por gente saem do caminho das outras e ganham uma lista própria. O nome técnico e os cuidados estão em [aula:dlq]. O que essa tabela acrescenta é a última coluna. Uma lista sem prazo é um arquivo.

## O contrato visto por quem recebe
O desenho do contrato, na primeira passada, tinha quatro respostas. Falta a quinta, a que causa mais estrago: **nenhuma**. O tempo acabou e ninguém sabe. A regra cabe em três linhas:

1. Silêncio não é "não". Repita com a **mesma** referência.
2. "Já existia" é sucesso, e deve trazer o número do pedido, para o CRM guardar.
3. "Já existia **com outro valor**" não é sucesso. Devolva os dois valores e pare.

A terceira linha costuma faltar. Suponha que Cecília corrija a venda de 400 para 450 e feche de novo. O aviso novo traz a referência antiga. Se a porta responde apenas "já existia", a ligação marca como pronto, e o pedido fica com 400 para sempre. A conferência de valores pega isso mais tarde. A porta poderia ter dito na hora.

# quebre
## 208 milhões de prejuízo em um trimestre, com a troca do sistema de pedidos no meio
Em agosto de 2004, a Hewlett-Packard divulgou o resultado preliminar do trimestre. A área de servidores e armazenamento para empresas teve prejuízo operacional de 208 milhões de dólares, contra 20 milhões um ano antes. A empresa apontou três causas. A primeira foi a passagem, nos Estados Unidos, para um sistema novo de processamento de pedidos e de cadeia de suprimentos, "mais perturbadora do que o planejado". As outras duas foram problemas com os canais de venda na Europa e vendas fracas de armazenamento [@hp2004].

O que esse caso autoriza dizer? Que uma empresa com muitos recursos perdeu o passo entre pedir e entregar ao trocar a peça do meio, e contou isso a investidores. O que ele **não** autoriza é repartir os 208 milhões entre as três causas, nem culpar uma ligação específica. O comunicado não faz isso, e quem o escreveu tinha interesse em explicar o trimestre.

Vinte anos depois, a Lamb Weston, que produz batata congelada, contou uma história com mais detalhe. Ao passar os sistemas centrais da América do Norte para um ERP novo, perdeu de vista parte do estoque dos centros de distribuição. As vendas do trimestre caíram 135 milhões de dólares por entregas não feitas. Dos 16% de queda em volume, a empresa atribuiu cerca de 8 pontos a pedidos não atendidos [@garland2024].

Dois detalhes dessa reportagem ensinam mais do que o total. Os pedidos **mistos**, com vários produtos, sofreram mais do que os de um produto só, e eram os dos clientes mais lucrativos. E a diretora financeira explicou a diferença para a etapa seguinte: nas fábricas, dá para ligar uma de cada vez e isolar o efeito; nos sistemas centrais, não deu [@garland2024]. Para o viveiro, viram duas regras. Teste a ligação com o pedido mais complicado do mês passado, e não com o mais comum. E ligue primeiro um pedaço que possa falhar sozinho.

## Quatro jeitos de ter a chave e continuar errado
**A chave está certa, e a venda reabriu.** Cecília reabre V1 para corrigir o endereço e fecha outra vez. Mesma referência, e a porta responde "já existia". O endereço novo não chega. O contrato da primeira passada avisou que só cria. A quebra acontece porque a **tela** do CRM continua deixando reabrir. Uma regra que mora só no documento da integração não segura um botão.

**A conferência conserta sozinha o que não devia.** Para V2, o ERP tem 450 e o CRM, 400. Alguém "melhora" a conferência para igualar os dois. Na noite seguinte, ela apaga uma muda que a cliente pediu por telefone e Nilton acrescentou com autorização. [aula:bidirecional] explica por que nenhuma regra acerta olhando só os valores.

**O painel mede o que a ligação faz, e não o que a empresa promete.** "99,9% dos avisos entregues" quer dizer que, a 400 vendas por dia, um aviso se perde a cada dois ou três dias. Meça a promessa: a parte das vendas fechadas até as 15h que tinham pedido antes de a lista de separação fechar.

**Duas empresas, a mesma V1.** A loja virtual começa a mandar pedidos e também numera as vendas a partir de 1. A primeira compra da loja encontra a V1 de Cecília e ouve "já existia". Ninguém vê erro nenhum. A cliente da loja paga e não recebe. O nome precisa trazer o sobrenome, com a origem na frente: `CRM-V1`, `LOJA-V1`.

::: limite Quando este desenho é grande demais
Se o viveiro fechasse 8 vendas por dia, a digitação levaria meia hora. Uma pessoa com uma lista impressa das vendas do dia e um lápis faria a conferência melhor do que o programa, porque faria também as perguntas da tabela da parte "A ideia". Uma ligação de 70 mil para economizar meia hora por dia leva anos para se pagar. O sinal de que chegou a hora não é o volume sozinho. É a primeira venda esquecida que ninguém consegue explicar.
:::

## A falta que vale a pena, e a que não vale
Quanto dinheiro a conferência protege? Suponha que um aviso em cada 500 se perca, que uma venda média valha 500 e que o viveiro trabalhe 22 dias por mês. São $400 \times 22 / 500 = 17{,}6$ vendas perdidas por mês, ou 8.800 em vendas. A margem é menor. Com 30%, são 2.640 por mês, contra os 2 mil de custo da ligação inteira.

A conta é apertada de propósito. Ela não inclui a cliente que não volta, e ninguém tem esse número. Também não inclui o ganho verdadeiro da ligação, que são as 27 horas de digitação. Quem defende a conferência só pelo dinheiro da venda perdida pode perder a discussão com um número honesto. Defenda pelo que ela permite dizer: "todas as vendas de ontem têm pedido, e eu sei, porque conferi".

## O que a pesquisa sobre CRM e ERP não responde
Quem procura prova de que ligar os dois sistemas dá lucro encontra pouco. Kevin Hendricks e colegas compararam anúncios de implantação com o desempenho das empresas e acharam alguma melhora de lucratividade com ERP, e nenhum sinal de melhora com CRM [@hendricks2006]. O estudo olha cada sistema, e não a ligação entre eles. No Brasil, a dissertação de Ricardo Said estudou uma siderúrgica e concluiu que ter o ERP sólido **antes** é o que mais pesa para ligar soluções de venda pela internet [@said2007]. É um caso, e lemos os dois trabalhos pelo resumo.

A ordem que Said defende tem lógica própria. Uma ligação rápida entre um CRM caprichado e um ERP com cadastro ruim leva os problemas mais depressa ao lugar onde eles custam mais.

# agora
## Quarenta segundos do sim ao caminhão, e 140 mudas na calçada
A ligação do viveiro está no ar há seis semanas. Aurélio, o diretor, mostrou o resultado na reunião geral: entre Cecília fechar e o pedido nascer, o tempo caiu de **dois dias para quarenta segundos**. Houve palmas.

Na terça, Cecília fecha a V2210: 900 mudas para a prefeitura de Lajeado Fundo, 27 mil. O pedido nasce em quarenta segundos. Nilton encontra a lista pronta, separa, e o caminhão sai na quarta cedo. Às 11h, a engenheira da prefeitura liga. As covas da avenida ainda não foram abertas. A máquina vem na segunda. As mudas ficaram na calçada, em um dia de 36 graus. Morreram 140, ou 4.200 em mudas.

Às 14h, a conversa no corredor já tem dois lados.

- Cecília: "Eu vendi certo. O sistema mandou antes da hora."
- Tadeu: "A ligação fez o que estava escrito. Venda fechada, pedido criado."
- Nilton não diz nada. Depois, sozinho com você, conta uma coisa que ninguém tinha perguntado. Antes, quando o pedido passava de cem mudas, ele ligava para a cliente: *"as covas estão abertas?"*. Se não estavam, deixava o papel na gaveta de cima. "Era isso que o pessoal chamava de atraso do estoque."

Volte ao documento que aprovou o projeto. A justificativa estava lá: "o estoque leva até dois dias para começar um pedido". O número era verdadeiro. Ninguém perguntou o que acontecia dentro dos dois dias.

**Ouça cada um com calma.** Cecília é medida por venda fechada, e fechar cedo era o combinado. Nilton responde pelas perdas de mudas, viu o telefonema virar "atraso" em um slide e concluiu que reclamar pareceria defesa do emprego. Tadeu entregou 70 mil em projeto, no prazo, e a primeira falha pública cai no nome dele. Aurélio contou aquela história a pessoas que respeita. Nenhum deles escondeu nada. O telefonema não estava em sistema nenhum, e por isso não entrou no levantamento.

A pesquisa conhece essa gaveta. Robert Davison e colegas entrevistaram 31 pessoas em uma multinacional com um sistema imposto que não cabia no trabalho local. Os desvios que elas inventaram e combinavam entre si iam contra a política da empresa, e permitiam concluir atividades essenciais, com valor para a firma e para os clientes [@davison2021]. Lise Justesen e Ursula Plesner dão nome a uma parte disso: trabalho invisível em volta do digital, que conecta, compensa e limpa, e costuma ficar fora da conta [@justesen2024]. Lemos os dois pelo resumo. Eles ajudam a ver o telefonema. Não dizem que todo desvio é bom: a mesma gaveta também pode ter guardado pedido por esquecimento.

### Três respostas razoáveis, com a conta de cada uma
**Um campo obrigatório no CRM, "local pronto para receber?", em toda venda.** São 20 segundos por venda. Com 400 vendas, são mais de duas horas de vendas por dia. A resposta fica com quem falou com a cliente. O risco é o de todo campo obrigatório: em duas semanas, a resposta será "sim" sempre, porque "não" atrasa a comissão.

**Todo pedido espera Nilton liberar.** Um minuto por pedido são 6 horas e 40 minutos por dia. O telefonema volta, e o caminhão da tarde acaba. É desfazer o projeto sem dizer que se está desfazendo.

**Só os pedidos acima de cem mudas nascem "a confirmar".** São 6% das vendas, 24 por dia. A três minutos de telefone, 72 minutos por dia de Nilton. A ligação continua criando o pedido em segundos, com a referência e tudo, e ele não entra na lista de separação enquanto o local não for confirmado. Custa cerca de 12 mil para acrescentar um estado ao contrato. E custa a Cecília aquilo de que ela mais gostava, justo nas maiores vendas dela: não depender de ninguém.

```svg alt="A venda fechada se divide: até 100 mudas o pedido nasce liberado; acima, nasce a confirmar, Nilton liga e pergunta se as covas estão abertas, e o sim leva à lista de separação" legenda="Siga a seta da direita. O pedido já existe, com número e referência, antes do telefonema. Só a separação espera."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="130" y="12" width="140" height="46" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200.0" y="40.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">venda fechada</text><path d="M170 58L100.1 92.1" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M92 96L97.9 87.6L102.3 96.6z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M170 58L92 96"/></circle><path d="M230 58L299.9 92.1" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M308 96L297.7 96.6L302.1 87.6z" fill="#a9bdd3"/><text x="66" y="84" font-size="15" text-anchor="middle" fill="#a9b7c6">até 100</text><text x="338" y="84" font-size="15" text-anchor="middle" fill="#facc15">mais de 100</text><rect x="10" y="98" width="164" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="92.0" y="122.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">pedido liberado</text><text x="92.0" y="142.0" font-size="15" text-anchor="middle" fill="#b9c5d2">376 por dia</text><rect x="226" y="98" width="164" height="56" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><text x="308.0" y="122.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">a confirmar</text><text x="308.0" y="142.0" font-size="15" text-anchor="middle" fill="#b9c5d2">24 por dia</text><path d="M308 154L308.0 181.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M308 190L303.0 181.0L313.0 181.0z" fill="#a9bdd3"/><rect x="226" y="192" width="164" height="56" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="308.0" y="216.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Nilton liga</text><text x="308.0" y="236.0" font-size="15" text-anchor="middle" fill="#b9c5d2">“covas abertas?”</text><path d="M226 220L185.0 220.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M176 220L185.0 215.0L185.0 225.0z" fill="#a9bdd3"/><text x="201" y="210" font-size="15" text-anchor="middle" fill="#34d399">sim</text><path d="M92 154L92.0 181.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M92 190L87.0 181.0L97.0 181.0z" fill="#a9bdd3"/><rect x="10" y="192" width="164" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="92.0" y="225.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">lista de separação</text></svg>
```

A aula fica com a terceira. Repare no que ela é: o conhecimento de Nilton escrito no contrato, com um limite, um dono e uma data para revisar. O preço não some. Se o limite de cem mudas estiver errado, o erro agora é oficial. E Nilton perde a gaveta, que era também o lugar onde ele decidia sozinho.

O que poderia mudar a escolha? Se a maioria das confirmações vier "sim" por dois meses, o limite sobe. Se aparecer uma perda abaixo de cem mudas, ele não era a variável certa. Talvez seja a espécie, ou a distância.

::: exercicio Noventa segundos com Aurélio
Você tem um minuto e meio com o diretor, antes da reunião em que ele vai repetir a história dos quarenta segundos. Fale em voz alta e grave. Ele precisa sair sabendo o que houve, o que você propõe, o que se perde e o que você quer dele. Não use as palavras "resistência", "falha humana" nem "o sistema". Depois compare com o modelo.
:::
::: solucao
"Aurélio, antes de você contar os quarenta segundos: eles são verdadeiros, e na quarta custaram 140 mudas. O caminhão chegou, e as covas não estavam abertas.

Aqueles dois dias do estoque tinham um telefonema dentro. O Nilton perguntava se o lugar estava pronto. Nós lemos o número como demora, e eu também li assim. O telefonema não estava no projeto.

Proponho que os pedidos acima de cem mudas nasçam 'a confirmar'. São 24 por dia. Os outros 376 continuam em quarenta segundos. Perdemos a velocidade nas maiores vendas, e a Cecília vai sentir. Custa 12 mil e leva três semanas. Até lá, o Nilton volta a ligar, com uma lista que eu mando às 15h20.

De você, preciso de duas coisas hoje: o sim para os 12 mil, e que o Nilton seja citado na reunião como quem achou o problema."

**Correção, um ponto cada.** Diz a perda e o número logo no começo, sem culpar ninguém? Conta o que os dois dias escondiam? Assume a própria parte? Diz o que se perde, e quem sente? Termina com um pedido que ele pode atender ali? Tire um ponto se passou de noventa segundos.
:::

**Um degrau acima.** Quem é principal guarda uma pergunta para o próximo projeto: *o que acontece dentro do tempo que vamos cortar?* Uma espera pode ser fila, e pode ser cuidado. No relatório, as duas são o mesmo número. Quem dirige pode ler um pouco mais fundo. Foi Aurélio quem pediu "atraso por área", e a planilha saiu com o nome do estoque na primeira linha. Nilton leu aquilo antes de todo mundo. A partir dali, contar que ele segurava pedidos de propósito teria soado como confissão. A informação que faltou ao projeto não estava escondida por alguém. Ela ficou cara demais para ser dita.

Há um estudo útil para essa conversa, com um limite grande. Shao Hung Goh e Stephen Eldridge ouviram 568 praticantes de planejamento conjunto de vendas e operações, de 87 países. O que mais andou junto com bom desempenho foi o alinhamento estratégico entre as áreas, com coeficiente 0,44. O procedimento formal e o calendário tiveram efeito **negativo**, de −0,19 [@goh2019, p. 27-28]. É opinião de quem pratica sobre a própria empresa, medida em um só questionário. Serve de hipótese: uma reunião semanal a mais entre Cecília e Nilton não substitui os dois quererem a mesma coisa. Hoje, uma ganha por fechar, e o outro perde por muda morta.

## A folha da ligação, em uma página
Preencha antes de escrever código. Este é o modelo do viveiro.

| Item | Resposta |
|---|---|
| O que prometemos | venda fechada até as 15h tem pedido até as 15h20 |
| Referência | origem, código da venda, número da entrega: `CRM-V9-1` |
| Onde ela não se repete | campo único no ERP; cópia em tabela que não se arquiva |
| O que cria pedido | só a porta; aviso, conferência e tela usam a mesma |
| Silêncio | repete com a mesma referência, com espera crescente |
| "Já existia com outro valor" | para e mostra os dois |
| Conferência | de hora em hora; folga de 15 min; vendas sem número de pedido, sem limite de idade |
| Quando o ERP não responde | escreve "não consegui conferir desde as 14h" |
| Quem olha a lista | Tadeu; nas férias dele, Odete, com treino feito em março |
| Quem pode desligar | Nilton, sem pedir licença, se a separação estiver errada |
| Como sabemos que está viva | uma venda de teste por dia, que a conferência precisa achar |

A penúltima linha costuma causar espanto. Quem recebe o efeito precisa de um jeito de parar a entrada. Se só a equipe da ligação pode desligá-la, um erro às 6h da manhã vira caminhão às 7h.

## Como ligar sem apostar o viveiro inteiro
1. **Uma semana sem criar nada.** A ligação lê as vendas e escreve o pedido que **criaria**. Compare com os que foram digitados. As diferenças mostram as regras que ninguém contou. Foi aqui que os pedidos segurados por Nilton teriam aparecido: digitados com dois dias de diferença, e só os grandes.
2. **Um pedaço que falha sozinho.** Só os paisagistas de uma região, por uma semana. A digitação continua no resto. Nunca os dois caminhos para a mesma venda: a referência única protege, se quem digita também a preencher.
3. **Uma parada ensaiada.** Desligue o acesso ao ERP em uma manhã calma, com todos avisados. Conte o tempo até a fila acabar e veja se a conferência disse que não conseguiu conferir.
4. **O resto, com volta marcada.** Defina antes o número que faz voltar atrás. Por exemplo: mais de dez vendas sem pedido às 15h20, por dois dias.

## Exercícios
::: exercicio 1. Qual metade quebrou?
Diga se cada fato viola "no máximo um", "pelo menos um, com prazo" ou nenhum: (a) dois caminhões na mesma praça; (b) a cliente liga perguntando por uma compra que o ERP não conhece; (c) o painel conta 412 avisos para 400 vendas; (d) o pedido nasceu às 17h, para uma venda das 14h50.
:::
::: solucao
(a) "No máximo um", provavelmente. Confira antes se não são duas entregas da mesma venda. (b) "Pelo menos um". (c) Nenhum: aviso repetido é normal, e a porta existe para isso. (d) "Pelo menos um, com prazo": o pedido existe e a promessa quebrou. Quem conta só pedidos ausentes não vê esse caso.
:::

::: exercicio 2. A fila depois da parada
O ERP para das 10h às 11h30. Chegam 50 vendas por hora, e a ligação cria 90 pedidos por hora. A que horas a fila acaba? Quanto a ligação precisaria escoar para acabar às 12h?
:::
::: solucao
A fila acaba $1{,}5 \times 50 / (90 - 50) = 1{,}875$ hora depois das 11h30: por volta das 13h22. Para acabar em meia hora, $75/(\mu - 50) = 0{,}5$, então $\mu = 200$ por hora. Mais do que o dobro. Antes de pagar por isso, pergunte se alguém separa mudas entre 12h e 13h22.
:::

::: exercicio 3. A janela curta
A conferência roda uma vez por dia, com folga de uma hora, e olha as vendas das últimas 48 horas. Quantas noites seguidas ela pode falhar sem perder nenhuma venda? Escreva um caso que escapa.
:::
::: solucao
Nenhuma. A janela aguenta $S$ de até $48 - 1 = 47$ horas. Uma noite perdida já faz $S = 48$.

Um caso: a venda fecha na sexta, às 23h30, e o aviso se perde. A conferência que roda meia hora depois a considera "a caminho". A da noite seguinte falha. Na outra, a venda tem 48 horas e meia e saiu da janela. Ninguém mais vai procurá-la. Repare como "48 horas, com conferência diária" soa como uma folga de um dia inteiro.
:::

::: exercicio 4. Uma prova pequena
Mostre que, se a porta garante "no máximo um", rodar a conferência duas vezes ao mesmo tempo, em duas máquinas, não estraga nada. E se a conferência também **alterasse** valores?
:::
::: solucao
As duas acham a mesma falta e chamam a porta com a mesma referência. A primeira cria. A segunda ouve "já existia". O resultado é o mesmo de uma só. A prova usa só as condições 1 e 2.

Com alteração, a conclusão cai. Uma máquina leu 400 e a outra, que começou depois, leu 450. Se a primeira grava por último, o valor velho fica. "Criar se não existe" pode ser repetido em qualquer ordem. "Gravar este valor" depende da ordem, e precisa de uma versão ou de um dono.
:::

::: exercicio 5. O agente no lugar da ligação
Um fornecedor propõe trocar a ligação por um agente de inteligência artificial que "lê as vendas e cria os pedidos". Escreva três exigências, com base no que esta aula mostrou, e diga como testaria cada uma.
:::
::: solucao
Exemplos que valem. **A referência nasce no CRM, e não no agente.** Teste: peça duas vezes a mesma venda, em conversas diferentes, e conte os pedidos. Trofimov e Boris Novikov observaram, em um teste piloto pequeno, que identificadores escolhidos pelo modelo não reduziram o dano, porque ele inventa outro para a mesma operação [@trofimov2026, p. 1]. **A consulta mostra o registro.** Teste: corte a resposta do ERP depois da gravação e veja se o agente procura o pedido da venda antes de repetir. **O relatório dele não é a conferência.** Teste: faça o agente falhar e compare o que ele disse com o que o ERP tem. A conferência continua sendo um programa que olha as duas pontas.
:::

## Um caso de qualificação: a editora, a loja e o e-mail das 18h
A Editora Lapa, fictícia, vende livros a escolas. As vendas fecham no CRM. O ERP recebe pedidos de três origens: a ligação com o CRM, a loja virtual e uma planilha que Zenaide, do atendimento, importa às 18h com as compras que chegam por e-mail. Os dados de setembro:

| | Vendas ou compras na origem | Pedidos no ERP |
|---|---|---|
| CRM | 1.200 | 1.187 |
| Loja | 3.400 | 3.400 |
| Planilha | 260 | 291 |
| **Total** | **4.860** | **4.878** |

- A referência gravada no ERP é o número que cada origem usa. O CRM usa `10001` em diante; a loja, também.
- A conferência compara **totais** por dia e aceita diferença de até 1%.
- Em 12 de setembro, a loja mudou de versão e reenviou as compras de dois dias.
- Zenaide conta que, quando a importação trava, "importo de novo, e às vezes ela aceita".
- O diretor comercial quer cancelar a planilha até sexta. As escolas do interior só compram por e-mail.

Escreva até uma página: o que provavelmente aconteceu em cada linha, o que você confere primeiro, o que muda no desenho e como responde ao diretor.

::: solucao
**A linha da loja parece perfeita, e é a mais suspeita.** O reenvio de dois dias não gerou excesso, o que sugere que a porta recusou as repetidas. Ótimo. Mas a referência não traz a origem, e as duas numerações se cruzam. Uma venda do CRM com o número de uma compra da loja ouviria "já existia". As 13 faltas do CRM podem ser isso. A primeira consulta é barata: das 13 vendas sem pedido, quantas têm o mesmo número de um pedido da loja?

**A planilha tem 31 a mais.** A frase de Zenaide explica: a importação repetida cria linhas novas porque não traz referência própria. Não é descuido dela. O programa trava e não diz o que já entrou.

**O total esconde tudo.** A diferença é de 18 em 4.860, ou 0,37%, dentro da tolerância. São pelo menos 44 pedidos errados, 13 a menos e 31 a mais.

**Desenho.** A referência passa a trazer a origem. A planilha ganha um número por linha, criado quando o e-mail chega, e a importação responde linha a linha: criado, já existia, recusado. A conferência passa a ser venda por venda. Os 31 são conferidos com o estoque antes de cancelar: algum pode já ter saído.

**O diretor.** Cancelar a planilha até sexta resolve 31 linhas e corta 260 compras de quem não tem outro caminho. A resposta curta: "a planilha errou 31 vezes porque o programa não reconhece repetição. Conserto em uma semana. Se ela acabar, as escolas do interior ficam sem comprar, e a falha do CRM, que ninguém viu, continua". Zenaide precisa saber do diagnóstico antes dele.

**Correção, de 0 a 10.** Desconfia da colisão de numeração e propõe a consulta (3). Explica o excesso da planilha sem culpar quem importa (2). Mostra que a tolerância de 1% escondeu 44 erros, e não 18 (2). Dá uma ordem que protege o que já pode ter saído (1). Responde ao diretor com alternativa e com o efeito sobre as escolas (2). Quem apostar em outra causa para as 13 faltas ganha os três pontos se disser como a testaria.
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** Em empresas que ligaram o CRM ao ERP, que verificações informais existiam no tempo de espera anterior, e quantas foram escritas no contrato?

**Método.** Seis empresas que ligaram os sistemas no último ano. Em cada uma, sorteie 40 pedidos digitados antes da ligação que tenham demorado mais de um dia. Reconstrua com quem os digitou o que aconteceu no intervalo. Classifique em fila, dúvida sobre cadastro, conversa com a cliente, esquecimento. Depois procure cada verificação no contrato atual.

**Ameaças à validade.** A memória melhora o passado: quem perdeu a tarefa lembra dela como cuidado. Confira com registros de telefone e mensagens, quando houver permissão. Empresas com ligação malsucedida podem recusar o convite. Seis casos mostram tipos, e não proporções.

**O que mudaria esta aula.** Se quase todo o tempo de espera for fila, a pergunta "o que acontece dentro do tempo que vamos cortar?" continua barata, e deixa de merecer uma seção.

# lembrar
## O que está provado, o que foi observado e o que é escolha
**Provado, com as condições escritas.** Uma porta que grava e recusa em um passo só, uma referência que nasce com a venda, uma conferência que enxerga toda venda sem pedido e uma resposta que chega um dia dão um pedido por venda, e um só. O aviso não entra na prova. A janela precisa cobrir a folga e o maior tempo entre duas conferências boas.

**Observado por outras pessoas, com limite.** Agentes de inteligência artificial duplicam muito menos quando podem consultar o registro, em teste de laboratório. Uma empresa grande apontou a troca do sistema de pedidos como uma de três causas de um trimestre ruim. Desvios combinados entre funcionários criaram valor em uma multinacional.

**Dito por fornecedor.** Os prazos de repetição e de guarda dos eventos vêm da documentação, com versão e data. Eles mudam. Confira os seus.

**Escolha desta aula.** A folha da ligação, o limite de cem mudas, a venda de teste por dia e a ordem para ligar. São propostas de ofício, sem experimento que as compare.

**Até onde lemos.** Das 15 obras, 6 foram lidas só no resumo: Ramalingam e Vaswani; Davison e colegas; Justesen e Plesner; Homburg e colegas; Hendricks e colegas; Said. As outras foram lidas em parte ou por inteiro, como a lista informa.

## O debate: um caminho com garantia ou dois caminhos imperfeitos?
Há quem prefira investir tudo no transporte. Um meio que guarda, repete e confirma, bem configurado, dispensaria a conferência. O argumento é bom: menos peças, menos lugares para errar.

O outro lado diz que nenhum transporte sabe o que **deveria** ter sido enviado. Se a regra que dispara o aviso tem um defeito e ignora as vendas de um tipo, o transporte entrega com perfeição tudo o que recebeu. Devam Gupta descreve a mesma escolha em sistemas de mensagens ligados a CRMs: um caminho por aviso, outro por consulta periódica, e uma gravação que dá o mesmo resultado seja qual for a ordem. Ele defende a propriedade no texto e não traz medições [@gupta2026, p. 5].

Esta aula fica com os dois caminhos, por um motivo prático. O primeiro é da equipe de tecnologia. O segundo fala a língua de vendas e do estoque: "estas três vendas não têm pedido". É a única peça do desenho que Cecília e Nilton conseguem ler sem intérprete.

## Quem conversa com quem depois que o papel some
A ligação também muda uma relação. Christian Homburg e colegas estudaram a fronteira entre marketing e vendas em 337 empresas europeias. As configurações de mais sucesso tinham ligações estruturais fortes entre as duas áreas [@homburg2008]. O estudo não trata de estoque nem de sistemas, e lemos o resumo. A ponte é nossa: quando a única ligação entre duas áreas era um papel que alguém levava, automatizar o papel pode acabar com a ligação. Vale combinar de propósito o encontro que antes acontecia por necessidade.

## Perguntas em aberto
::: aberto Como descobrir a regra que ninguém escreveu, antes de automatizar?
A semana sem criar nada mostra diferenças de resultado. Ela não mostra a pergunta que Nilton fazia e que quase sempre terminava em "sim". **Como investigar:** em duas filiais parecidas, uma liga os sistemas depois de observar o trabalho por três dias, e a outra, depois de entrevistas. Conte as regras achadas e as perdas em três meses. **Ameaça:** quem é observado trabalha de outro jeito.
:::
::: aberto De onde deve vir a identidade da operação quando quem chama é um modelo?
Trofimov e Novikov concluem que nem o identificador dado pelo modelo nem o conteúdo da chamada são suficientes, e deixam a questão aberta [@trofimov2026, p. 4]. **Como investigar:** comparar a identidade que nasce no sistema de origem com a que o ambiente do agente calcula, em tarefas com repetições legítimas. **Ameaça:** tarefas de laboratório têm menos compras iguais do que uma tarde de setembro.
:::

## O que faria esta aula mudar de conselho
- Se os dois sistemas passarem a gravar no **mesmo** banco, uma transação só resolve, e metade do desenho sai.
- Se a venda puder mudar depois de fechada todos os dias, criar deixa de ser o centro. O contrato precisa de versão, e a conferência compara versões.
- Se a conferência passar um ano achando zero e a venda de teste for sempre encontrada, rode-a uma vez por dia. Desligar, não: o ano em que ela não acha nada é o ano em que ninguém mais lembra por que ela existe.

## Quatro frases para levar
1. A chave cuida do que veio demais; a conferência, do que não veio.
2. O aviso compra velocidade. A garantia mora nas outras peças.
3. Pergunte "existe pedido desta venda?", e nunca só "quantos existem?".
4. Antes de cortar um tempo de espera, descubra o que alguém fazia dentro dele.
