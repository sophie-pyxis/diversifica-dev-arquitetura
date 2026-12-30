# ideia
## Uma decisão com relógio tem uma resposta a mais: "não soube a tempo"
Um classificador de fraude, no papel, recebe um pagamento e devolve um número. Dentro da autorização, ele pode devolver outra coisa: nada. A rede engasgou, o banco de dados demorou, a máquina reiniciou. O pagamento não espera por essa explicação. Alguém ou alguma coisa vai decidir naquele instante, com o que houver na mesa.

::: definicao Decisão com prazo, nesta aula
Uma decisão com prazo é um conjunto de quatro escolhas, feitas **antes** do primeiro pagamento:

1. **Prazo** $D$: o instante em que a decisão sai, com ou sem a nota.
2. **Ações**: o que se pode fazer. Aqui são aprovar, pedir confirmação, segurar para análise e rejeitar.
3. **Regra com nota**: a ação para cada nota que chegou até $D$.
4. **Plano de atraso**: a ação para quando a nota não chegou, com um teto de perda e o nome de quem aprovou.
:::

A maioria das equipes escreve a terceira com cuidado e descobre a quarta durante uma pane. O programa da previsão já traz as quatro. Esta parte longa trata do que ele deixou implícito: de onde sai o prazo, quanto custa o plano, o que se pode afirmar sobre quem foi recusado e o que a lei e a norma exigem de cada ação.

## O relógio não é um só: há pelo menos seis
Os 200 milissegundos do Banco Alameda são escolha da casa. Em volta deles há relógios que o banco não escolheu. Li os do Pix em 29 de dezembro de 2026, nos documentos do Banco Central.

| Relógio | Duração | De onde vem |
|---|---|---|
| Etapa da nota | 200 ms | Escolha do Banco Alameda, inventada |
| Envio pelo banco de quem paga | 0,9 s na metade dos casos; 1,5 s em 95% | Indicador do Manual de Tempos [@bcbtempos, p. 10] |
| Espera de quem paga, do toque ao aviso | 6 s na metade; 10 s em 99% | O mesmo manual [@bcbtempos, p. 11] |
| Autorização sem suspeita de fraude | 34 s | Instrução Normativa 243 [@in243, art. 18] |
| Autorização com suspeita de fraude | 30 min das 8h às 20h em dias úteis; 60 min no resto | [@bcbtempos, p. 5] |
| Bloqueio na conta de quem recebe | até 72 h | Regulamento do Pix [@pixreg, art. 39-B] |

Falta o relógio mais lento, que não está em norma nenhuma: o tempo até alguém descobrir que aquele pagamento era fraude. Ele se mede em semanas e meses, e uma seção mais adiante é toda dele.

```svg alt="Linha vertical com seis relógios: 200 milissegundos para a nota, 1,5 segundo para 95% dos envios, 34 segundos de teto sem suspeita, 30 minutos de análise de suspeita durante o dia, 72 horas de bloqueio na conta de quem recebe e meses até o rótulo amadurecer" legenda="De cima para baixo, cada relógio é maior que o anterior. À direita, quantas vezes maior. O primeiro é escolha da casa; os quatro seguintes vêm de norma do Banco Central."
<svg viewBox="0 0 400 372" font-family="system-ui"><rect width="400" height="372" fill="#0f1419"/><path d="M44 26V356" stroke="#94a3b8" stroke-width="3"/><circle cx="44" cy="40" r="10" fill="#34d399"/><text x="66" y="38" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">200 ms</text><text x="66" y="58" font-size="15" text-anchor="start" fill="#e6edf3">etapa da nota</text><text x="388" y="74" font-size="15" text-anchor="end" fill="#a9b7c6">× 7,5</text><circle cx="44" cy="100" r="10" fill="#6aaeff"/><text x="66" y="98" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">1,5 s</text><text x="66" y="118" font-size="15" text-anchor="start" fill="#e6edf3">95% dos envios</text><text x="388" y="134" font-size="15" text-anchor="end" fill="#a9b7c6">× 23</text><circle cx="44" cy="160" r="10" fill="#facc15"/><text x="66" y="158" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">34 s</text><text x="66" y="178" font-size="15" text-anchor="start" fill="#e6edf3">teto sem suspeita</text><text x="388" y="194" font-size="15" text-anchor="end" fill="#a9b7c6">× 53</text><circle cx="44" cy="220" r="10" fill="#c084fc"/><text x="66" y="218" font-size="17" text-anchor="start" fill="#c084fc" font-weight="700">30 min</text><text x="66" y="238" font-size="15" text-anchor="start" fill="#e6edf3">análise de suspeita, de dia</text><text x="388" y="254" font-size="15" text-anchor="end" fill="#a9b7c6">× 144</text><circle cx="44" cy="280" r="10" fill="#fb8b8b"/><text x="66" y="278" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">72 h</text><text x="66" y="298" font-size="15" text-anchor="start" fill="#e6edf3">bloqueio em quem recebe</text><text x="388" y="314" font-size="15" text-anchor="end" fill="#a9b7c6">× 30</text><circle cx="44" cy="340" r="10" fill="#a9b7c6"/><text x="66" y="338" font-size="17" text-anchor="start" fill="#a9b7c6" font-weight="700">meses</text><text x="66" y="358" font-size="15" text-anchor="start" fill="#e6edf3">o rótulo amadurece</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M44 40V340"/></circle></svg>
```

A tabela explica os 200 milissegundos. O banco de quem paga tem 0,9 segundo, na metade dos casos, para fazer **tudo**: conferir a senha, checar o saldo, reservar o valor, avaliar a fraude, montar e assinar a mensagem. No caso de pessoas físicas, o manual começa a contar antes de qualquer verificação de segurança [@bcbtempos, p. 9]. A nota de fraude disputa esse tempo com o resto. Dar a ela 200 milissegundos é dar pouco mais de um quinto do orçamento da mediana.

A ordem de grandeza combina com o que se vê fora do Pix. Uma equipe de engenheiros da Feedzai, empresa de detecção de fraude, descreve a exigência de seus clientes como menos de 250 milissegundos em 99,9% dos pagamentos [@railgun2020, p. 1]. É o relato de um fornecedor sobre a própria clientela, e não uma medida do setor.

## Passar dos 200 ms não autoriza a segurar por 30 minutos
Aqui há uma sutileza que a primeira passada não mostrou. O prazo longo existe para um caso: transação **com suspeita de fraude** [@bcbtempos, p. 5]. Um modelo que demorou não é uma suspeita. É um problema do banco.

Então o que o banco pode fazer entre 200 milissegundos e 34 segundos? Muita coisa. Pode tentar de novo, usar um modelo mais leve, consultar uma segunda fonte, pedir uma confirmação. Os 200 ms são o ponto em que a jornada deixa de contar com a primeira resposta. Os 34 segundos são o ponto em que a norma deixa de contar com o banco.

Segurar para uma pessoa, por minutos, pede um motivo além do atraso. No programa da previsão, o motivo é o valor. Um valor alto e fora do costume **daquela conta**, com o destino nunca visto, pode sustentar uma suspeita. Um valor alto sozinho, na conta de quem faz isso toda semana, sustenta mal. Esta leitura da norma é da aula. Leve ao jurídico antes de escrever o plano, e registre em cada retenção qual foi o motivo.

Duas exceções limitam ainda mais o plano. O prazo longo não vale para saque e troco, nem para as transferências inteligentes do Open Finance [@bcbtempos, p. 5]. Nesses casos, os 34 segundos são tudo.

## Segurar, rejeitar e bloquear são três atos diferentes
No corredor, tudo vira "o sistema barrou". Na norma, são três atos, com autores, motivos e prazos próprios.

| Ato | Quem faz | Quando | O que a pessoa tem direito a saber |
|---|---|---|---|
| **Segurar** para análise | Banco de quem paga | Suspeita de fraude | Que há uma análise, quanto tempo ela pede e que dá para cancelar [@requisitosux, p. 7] |
| **Rejeitar** | Banco de quem paga | Fundada suspeita, ou prazo de autorização vencido [@pixreg, art. 38] | Que o Pix não foi feito e por quê |
| **Bloquear** por cautela | Banco de quem **recebe** | Suspeita, depois do crédito | Motivo, valor, quem pagou e o prazo máximo de 72 horas [@requisitosux, p. 44] |

Repare na segunda linha. A palavra "fundada" muda o grau. Com suspeita, o banco ganha tempo. Com fundada suspeita, ele **precisa** rejeitar. A primeira passada disse "nunca recuse de vez por causa de uma nota". A frase continua de pé, e agora dá para completá-la: a nota levanta a suspeita, e outra coisa a funda. Um telefonema em que a cliente diz "não fui eu" funda. Um relato de outra instituição, conferido, funda. Um número entre 0 e 1, sem mais nada, pede análise.

Repare também no "ou". Se a análise passa do prazo, o regulamento manda **rejeitar** [@pixreg, art. 38, I]. Não existe a opção de deixar a pessoa esperando até segunda-feira, nem a de liberar porque ninguém olhou. A fila de análise tem um fim escrito, e o fim é um "não". Guarde isso: quem dimensiona o plantão decide, sem perceber, quantas pessoas honestas serão rejeitadas por falta de gente.

## O desenho em andares foi inventado várias vezes
A ideia de decidir rápido na frente e com calma atrás aparece em lugares que não se leem uns aos outros.

**No cartão.** Andrea Dal Pozzolo e colegas, com uma empresa belga de pagamentos, descreveram cinco camadas. O terminal confere senha, saldo e limite em poucos milissegundos. Regras de bloqueio, escritas à mão, olham só o que veio no pedido, sem histórico. Só depois de autorizar entram as regras de pontuação, o modelo e, no fim, os investigadores [@dalpozzolo2018, p. 2]. Duas coisas chamam atenção. As regras da frente precisam ser rápidas **e muito precisas**, porque o erro delas é uma recusa. E o modelo, naquele desenho, roda **depois** da autorização, em tempo quase real [@dalpozzolo2018, p. 3].

Isso funciona no cartão, em que se pode cancelar e disputar depois. No pagamento instantâneo o dinheiro chega em segundos, e o modelo precisou subir para o andar da frente. É essa mudança que criou o problema desta aula.

**Na visão por computador.** Paul Viola e Michael Jones construíram em 2001 um detector de rostos com classificadores em sequência, cada um mais caro que o anterior. Os primeiros descartam depressa o fundo da imagem, e o cálculo pesado fica para as regiões promissoras [@violajones2001]. A analogia com pagamentos é da aula, e tem um preço que provo adiante: quem o primeiro andar deixou passar, o segundo nunca vê.

**Nos servidores de modelos.** O sistema Clipper, da Universidade da Califórnia em Berkeley, junta as respostas de vários modelos. Seus autores escolheram um princípio de projeto: entregar uma previsão atrasada é pior do que entregar uma imprecisa. No fim do prazo, o sistema responde com os modelos que chegaram e informa que a confiança caiu [@clipper2017, p. 10]. É o plano de atraso, com outro nome.

## O que fica com as vizinhas
Precisão, cobertura e o custo de cada erro estão em [aula:confusao] e [aula:limiar]. Calibração está em [aula:calibra]. A conta de onde pôr o limite, a fila de analistas em dia comum e o jogo com quem frauda estão em [aula:bancocanais]. O teorema que impede três ideias de justiça ao mesmo tempo está em [aula:riscoia]. A cauda dos tempos está em [aula:cauda], e a espera por uma parte opcional, em [aula:comporapi]. O desenho de uma arquitetura inteira de antifraude, em entrevista, é assunto de [aula:sdantifraude].

Aqui fica o encontro dessas peças no meio de um pagamento, quando o relógio está correndo.

# imagine
## O que a mesa ao lado da porta ensina, e o que ela esconde
**Onde acerta.** A porta e a mesa têm tempos diferentes, e por isso fazem perguntas diferentes. A porta pergunta "tem algo estranho?". A mesa pergunta "o que aconteceu?". Trocar os papéis quebra os dois: a porta que ouve histórias para a fila, e a mesa que decide em três segundos vira outra porta.

**Onde engana.** Na porta, quem é parado continua ali. Dá para olhar no rosto, pedir desculpas e abrir a passagem. No pagamento, quem foi retido está na farmácia, com o remédio no balcão, ou na estrada, com o guincho esperando. A espera tem um custo que a porta não vê, e que ninguém conta ao sistema.

**O que esconde.** Quatro coisas:

- **A mesa tem lugar para poucas pessoas.** Se o leitor trava em uma noite cheia, mandar todo mundo para a mesa cria uma segunda fila, pior que a primeira.
- **Os erros da mesa aparecem; os da porta, nem sempre.** Quem entrou com ingresso falso pode ser notado meses depois, no fechamento do caixa. Quem foi mandado embora com ingresso verdadeiro some, e ninguém fica sabendo que era verdadeiro.
- **O leitor não trava ao acaso.** Ele trava quando chega gente demais ao mesmo tempo, e essa pode ser justamente a hora de quem quer entrar sem ingresso.
- **A pessoa da porta aprende com quem ela parou.** Se ela para sempre o mesmo tipo de gente, vai achar problema sempre no mesmo tipo de gente.

As quatro voltam nas próximas partes, com números.

# preveja
## "Acerta 99,9%" pode prender doze honestos para cada fraude
Faça a previsão antes da conta. Uma em cada 10 mil transações é fraude. O modelo alcança 80% das fraudes e se engana com 0,1% das honestas. De cada cem pagamentos que ele acusa, quantos são fraude?

Quem responde "uns 80" ou "uns 99" está em boa companhia. A resposta é **7**.

```python rodar
def lote(taxa, alcance, engano, n=10_000_000):
    fraudes = n * taxa
    pegas = fraudes * alcance
    honestas = (n - fraudes) * engano
    return pegas, honestas, pegas / (pegas + honestas)


taxa = 0.0001
for engano in (0.01, 0.001, 0.0001, 0.00001):
    p, h, acerto = lote(taxa, 0.80, engano)
    print(f"engano {engano:.3%}: {p:.0f} fraudes, {h:.0f} honestos, acerto {acerto:.1%}")

print()
chance = taxa / (1 - taxa)
for nome, forca in (("nota alta", 200), ("confirma", 0.1), ("analista", 30)):
    chance *= forca
    p = chance / (1 + chance)
    print(f"depois de '{nome}': {p:.2%}")
```

Leia a segunda linha. Em dez milhões de pagamentos há mil fraudes, e o modelo pega 800. Honestos são quase dez milhões, e 0,1% deles são 9.999 pessoas. As 800 fraudes chegam à mesa misturadas com mais de doze honestos cada uma.

```svg alt="Três pares de barras com 800 fraudes pegas: com engano de 0,1% vêm junto 9.999 pessoas honestas; com 0,01%, 1.000; com 0,001%, 100" legenda="A barra vermelha não muda. Só a azul encolhe, e ela depende da taxa de engano."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">800 fraudes pegas e quantos honestos juntos</text><text x="14" y="62" font-size="15" text-anchor="start" fill="#a9b7c6">engano 0,1%</text><rect x="14" y="72" width="20" height="16" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><rect x="14" y="92" width="250" height="16" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="42.002" y="85" font-size="15" text-anchor="start" fill="#fb8b8b">800</text><text x="272" y="105" font-size="15" text-anchor="start" fill="#6aaeff">9.999</text><text x="14" y="138" font-size="15" text-anchor="start" fill="#a9b7c6">engano 0,01%</text><rect x="14" y="148" width="20" height="16" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><rect x="14" y="168" width="25" height="16" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="42.002" y="161" font-size="15" text-anchor="start" fill="#fb8b8b">800</text><text x="47.0025" y="181" font-size="15" text-anchor="start" fill="#6aaeff">1.000</text><text x="14" y="214" font-size="15" text-anchor="start" fill="#a9b7c6">engano 0,001%</text><rect x="14" y="224" width="20" height="16" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><rect x="14" y="244" width="3" height="16" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="42.002" y="237" font-size="15" text-anchor="start" fill="#fb8b8b">800</text><text x="25" y="257" font-size="15" text-anchor="start" fill="#6aaeff">100</text><rect x="14" y="278" width="20" height="14" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="42" y="291" font-size="15" text-anchor="start" fill="#fb8b8b">fraudes</text><rect x="150" y="278" width="20" height="14" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="178" y="291" font-size="15" text-anchor="start" fill="#6aaeff">pessoas honestas</text></svg>
```

A regra de Bayes diz por que isso acontece. Seja $\pi$ a taxa de base, $a$ o alcance e $e$ a taxa de engano. A chance de ser fraude, dado que foi acusado, é

$$ \Pr[F \mid \text{acusado}] = \frac{\pi a}{\pi a + (1-\pi)e} . $$

Quando $\pi$ é muito pequeno, essa fração vale quase $\pi a / (\pi a + e)$. Para que metade das acusações acerte, $e$ precisa cair até $\pi a$. Com os números acima, até 0,008%: menos de um engano a cada 12 mil honestos. Melhorar o alcance de 80% para 100% ajuda pouco. Reduzir o engano ajuda muito.

A taxa de um em 10 mil é inventada, e a realidade pode ser mais rara. Bashir Zeimarani e colegas, de instituições de Manaus, leram as séries abertas do Banco Central: em 2025, 0,030% das transações Pix foram contestadas, e 0,0056% tiveram a contestação aceita [@pixsim2026, p. 6]. O número não conta o que ninguém denunciou. Mesmo assim, mostra a escala: a cada 100 mil transações, cinco ou seis fraudes reconhecidas.

A história completa desse erro, com médicos, juízes e quem discorda da explicação, está em [aula:taxabase]. Aqui interessa a consequência para o desenho: **com fraude tão rara, a nota sozinha quase nunca funda uma recusa**. Não é um defeito a corrigir na próxima versão do modelo. É aritmética.

## Um hospital fez a mesma conta com gente na maca
A raridade não é problema só de banco. Centenas de hospitais dos Estados Unidos usavam um programa que recalculava, a cada 15 minutos, o risco de cada pessoa internada ter sepse, uma reação grave a infecção. Andrew Wong e colegas o testaram de fora, em 38.455 internações de um hospital universitário. A sepse apareceu em 7% delas. O programa disparou em 6.971 internações e deixou de apontar 1.709 dos 2.552 casos [@wong2021].

Faça a divisão que falta: dos 2.552 casos, 843 tiveram alerta. São 843 em 6.971, ou **12%** de acerto. A sepse ali era setecentas vezes mais comum do que a fraude do nosso exemplo, e mesmo assim sete em cada oito alertas não eram.

O paralelo serve para três coisas. Mostra que um desempenho anunciado pelo fabricante não substitui a medida na sua casa: o artigo achou um resultado bem pior que o divulgado. Mostra que um alerta erra dos dois lados ao mesmo tempo. E mostra um limite da comparação: no hospital, o alerta chama alguém para olhar, e ninguém perde o acesso ao próprio dinheiro enquanto isso.

## Sinais se multiplicam, desde que cada um traga notícia nova
A segunda metade da saída conta uma história em três passos. Ela usa a regra de Bayes em outra forma, que cabe em uma conversa: **chance depois = chance antes × força do sinal**. A força é quantas vezes o sinal é mais comum entre fraudes do que entre honestos.

1. Começa em um em 10 mil. A nota alta é 200 vezes mais comum em fraudes. A chance sobe para 2%.
2. O banco pede confirmação no aparelho de sempre, e a cliente confirma. Nesta conta inventada, isso é dez vezes mais comum entre honestos. A chance cai para 0,2%.
3. Uma analista vê algo que o modelo não via, com força 30. A chance sobe para quase 6%.

Três lições moram aí. A primeira: a confirmação **libera** gente, e é barata. Por isso a faixa do meio do programa pede confirmação em vez de segurar.

A segunda: a força da confirmação depende do tipo de fraude. Se alguém tomou a conta e está com outro aparelho, a confirmação separa bem. Se a própria vítima foi convencida por uma mentira, ela confirma, e a força fica perto de 1. O mesmo botão protege de um golpe e não diz nada sobre o outro. Um banco que não separa os dois tipos vai superestimar o botão. A diferença entre fraude autorizada e não autorizada está em [aula:bancocanais].

A terceira é uma armadilha. Multiplicar supõe que cada sinal traga informação **nova**, dado o que já se sabia. Se a analista só repete o que a nota já usou, a força verdadeira dela é 1, e contar 30 é contar o mesmo sinal duas vezes. É por isso que a mesa precisa ver coisas que o modelo não viu: ligar para a cliente vale mais do que reler a tela.

## "O serviço cai ao acaso" é o palpite mais caro
Peça a uma equipe para escolher o plano de atraso, e a conversa costuma supor que os pagamentos atrasados são uma amostra qualquer. Se fossem, a taxa de fraude entre eles seria a de sempre, e o plano poderia ser generoso.

Só que o serviço não cai ao acaso. Ele cai com carga. E a carga sobe no quinto dia útil, na sexta à noite, na promoção e **durante um ataque**. Um ataque manda muitos pagamentos de uma vez, e eles mesmos atrasam a nota deles. O atraso e a fraude passam a andar juntos. Na seção "Linha a linha" essa suspeita vira conta.

## "A nota chegou baixa, então o atraso não fez mal"
O caso da previsão tem uma casca de banana. A nota do Pix de R\$ 5.000 era 0,10, baixa. Quem olha o registro no dia seguinte diz: "seguramos à toa, a nota era boa". O julgamento usa uma informação que ninguém tinha aos 200 milissegundos. Uma decisão se avalia pelo que se sabia na hora, e o plano de atraso só pode ser avaliado pelo **conjunto** dos pagamentos que caíram nele, nunca por um.

O erro inverso também acontece. Se a nota atrasada fosse 0,97 e o pagamento tivesse sido aprovado, alguém pediria para "esperar um pouco mais, só nesses casos". O sistema não sabe quais são esses casos antes de a nota chegar.

# rodar
## Duzentos milissegundos não se dividem por quatro
O desenho desta parte divide os 200 ms em regras, dados, modelo e folga. De onde saem as fatias? A tentação é medir o p99 de cada etapa, somar e ver se cabe. O programa faz isso com tempos sorteados. A etapa de dados lê três fontes ao mesmo tempo e espera a mais lenta.

```python rodar
import random


def quantil(xs, q):
    return sorted(xs)[int(q * len(xs))]


def simular(limite_dados=None, n=20000):
    s = random.Random(7)
    lento = s.lognormvariate
    etapas, totais, faltou = [[], [], []], [], 0
    for _ in range(n):
        regras = lento(3.0, 0.3)
        leituras = [lento(3.2, 0.6) for _ in range(3)]
        dados = max(leituras)
        if limite_dados and dados > limite_dados:
            dados, faltou = limite_dados, faltou + 1
        modelo = lento(3.6, 0.35)
        for lista, x in zip(etapas, (regras, dados, modelo)):
            lista.append(x)
        totais.append(regras + dados + modelo)
    return etapas, totais, faltou / n


for limite in (None, 80):
    etapas, totais, faltou = simular(limite)
    p99 = [quantil(e, 0.99) for e in etapas]
    tarde = sum(t > 200 for t in totais) / len(totais)
    print("limite da leitura:", limite or "nenhum")
    print("  p99 de cada etapa:", [round(p) for p in p99])
    print("  soma dos p99:", round(sum(p99)), " p99 do total:", round(quantil(totais, 0.99)))
    print(f"  passou de 200 ms: {tarde:.1%}", f" nota com dado a menos: {faltou:.1%}")
```

Somar os p99 deu 248 ms, e o desenho seria reprovado. O p99 do conjunto é 193, e ele cabe. Os dois números discordam porque é raro as três etapas terem o seu pior dia **no mesmo pagamento**. A explicação completa está em [aula:cauda]; aqui fica a regra de uso: some para ter um teto grosseiro, e meça o total para decidir.

```svg alt="Três barras contra o limite de 200 ms: a soma dos p99 das etapas dá 248 e estoura; o p99 do total medido dá 193; com a leitura de dados cortada em 80 ms, dá 164" legenda="A primeira barra reprova um desenho que cabe. A terceira mostra a folga comprada com o corte da leitura."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><text x="20" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">somar o p99 de cada etapa</text><rect x="20" y="38" width="47" height="30" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="43.6538" y="59" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">41</text><rect x="67" y="38" width="144" height="30" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="139.423" y="59" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">125</text><rect x="212" y="38" width="95" height="30" rx="4" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><text x="227.538" y="59" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">82</text><text x="314.154" y="59" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">248</text><text x="20" y="106" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">p99 do total, medido</text><rect x="20" y="118" width="223" height="30" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="131.346" y="139" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">193</text><text x="20" y="186" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">leitura cortada em 80 ms</text><rect x="20" y="198" width="189" height="30" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="114.615" y="219" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">164</text><path d="M251 32V240" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><text x="250.769" y="258" font-size="15" text-anchor="middle" fill="#fb8b8b">200 ms</text><text x="20" y="284" font-size="15" text-anchor="start" fill="#34d399">verde: regras</text><text x="150" y="284" font-size="15" text-anchor="start" fill="#6aaeff">azul: dados</text><text x="265" y="284" font-size="15" text-anchor="start" fill="#c084fc">roxo: modelo</text></svg>
```

A segunda rodada mostra a decisão que importa. Ao cortar a leitura de dados em 80 ms, quase nenhum pagamento passa dos 200. Em troca, 7,4% das notas são calculadas **sem uma das fontes**. O atraso não sumiu. Ele mudou de forma: em vez de poucos pagamentos sem nota, muitos com nota mais pobre.

Qual é melhor? Depende de duas coisas que se pode medir: quanto a nota piora sem aquela fonte, e quanto custa o plano de atraso. A terceira opção, deixar tudo como está e torcer, também tem preço: 0,7% dos pagamentos no plano. Em 100 mil pagamentos por hora, são 700.

::: limite O que a simulação supõe
As três etapas são sorteadas de forma independente. Em produção elas dividem máquina, rede e banco de dados, e os piores dias coincidem mais. O p99 real do conjunto fica entre o valor simulado e, no pior caso, perto da soma. Por isso a medida em produção vale mais do que qualquer conta desta página.
:::

## Meia nota no prazo costuma valer mais do que uma nota inteira atrasada
Quando falta uma fonte, há três saídas: preencher o buraco com um valor típico, usar um modelo treinado **sem** aquela fonte ou desistir da nota.

Maytal Saar-Tsechansky e Foster Provost compararam as duas primeiras, em 2007, com árvores de classificação em 15 conjuntos de dados. O nome que usam para o modelo treinado sem a fonte é modelo reduzido. Ele ganhou do preenchimento por valor previsto em 14 dos 15 conjuntos, e do preenchimento usado por um algoritmo clássico em 13. Na média, perdeu 3,76% de acerto em relação a ter tudo, contra 8,73% e 12,98% dos outros dois [@saar2007, p. 7]. Os dados não são de fraude, e a medida é acerto simples, que diz pouco quando a fraude é rara. A direção, porém, é útil: o modelo que **sabe** que não tem a informação erra menos do que o que finge ter.

Na prática, treine duas versões. A completa, para o dia comum. E uma reduzida, que usa só o que está na memória do próprio serviço: o pedido, o aparelho, um resumo da conta atualizado de hora em hora. As duas começam juntas. No prazo, vale a melhor que chegou.

O Clipper mede o mesmo efeito em outra área. Com conjuntos de modelos cada vez maiores, a espera pelo mais lento estourava o objetivo de 20 ms. Ao responder no prazo com quem chegou, a demora ficou limitada, e o acerto caiu pouco [@clipper2017, p. 10-11]. Os testes são de imagem e fala. Se a queda é pequena com a sua fraude, só o seu experimento dirá.

Três cuidados tornam isso honesto:

- **A nota reduzida tem limites próprios.** O 0,9 do modelo completo não quer dizer o mesmo no reduzido. Cada um é calibrado à parte.
- **O registro diz qual modelo decidiu.** Sem isso, o painel mistura dois comportamentos e ninguém entende a semana ruim.
- **A versão reduzida roda sempre**, em sombra, mesmo quando a completa responde. Plano que só funciona na pane é plano que ninguém testou. A técnica está em [aula:sombra].

## O plano de atraso tem um preço, e dá para escolher o limite por ele
Sem nenhuma nota, resta o que se sabe do pedido. O programa da previsão usa o valor e corta em R\$ 300. O número veio de onde? Este cálculo monta uma hora inteira sem nota, com 100 mil pagamentos em cinco faixas de valor. A taxa de fraude de cada faixa é inventada, e sobe com o valor. Segurar uma pessoa honesta custa R\$ 15, também inventados.

```python rodar
def plano(faixas, custo, limite):
    """faixas: (valor, quantos, proporção de fraude)"""
    perda = incomodo = retidos = 0
    for valor, quantos, taxa in faixas:
        if valor > limite:
            retidos += quantos
            incomodo += quantos * (1 - taxa) * custo
        else:
            perda += quantos * taxa * valor
    return perda, incomodo, retidos


hora = [
    (50, 60000, 0.00002),
    (200, 25000, 0.00008),
    (600, 9000, 0.0003),
    (2000, 4500, 0.0012),
    (8000, 1500, 0.0040),
]
print("limite  perda  incômodo  retidos  total")
for limite in (0, 50, 200, 600, 2000, 8000):
    p, i, r = plano(hora, 15, limite)
    print(f"{limite:>6} {p:>6.0f} {i:>9.0f} {r:>8} {p + i:>6.0f}")
```

Os extremos são ruins, como se esperava. Segurar tudo incomoda quase 100 mil pessoas para evitar 61 mil reais de perda. Aprovar tudo perde os 61 mil. O melhor limite desta conta é R\$ 2.000: perda de 12.880, incômodo de 22.410 e **1.500 pessoas** na mesa em uma hora.

O corte de R\$ 300 da primeira passada fica entre as linhas de 200 e 600. Nesta conta ele seguraria 15 mil pessoas por hora. Ele é cauteloso demais para uma pane geral, e pode ser razoável para um atraso isolado. **O mesmo plano não serve para os dois casos**, e quase ninguém escreve isso no documento.

## De onde saem os quinze reais de uma pessoa honesta parada
O número que decidiu o limite foi inventado. No seu banco, alguém também o inventou, e talvez não tenha avisado. Vale abrir a conta, porque ela tem parcelas de naturezas diferentes:

- **O que o banco gasta:** minutos de análise, ligação, reclamação na ouvidoria.
- **O que o banco perde:** o pagamento que não aconteceu, e a cliente que passa a usar outra conta.
- **O que a pessoa perde:** tempo, vergonha no caixa, multa por atraso, o remédio que ficou no balcão.

As duas primeiras saem de sistemas do banco. A terceira não está em nenhum, e a tentação é escrever zero. Procurei medida independente do quanto uma recusa injusta afasta clientes e achei, nessa busca, só levantamentos de empresas que vendem antifraude, sem método descrito. Não os uso aqui.

Dá para medir em casa sem fazer mal a ninguém. O corte de 0,9 cria um experimento natural. Quem tirou 0,89 e quem tirou 0,91 são quase iguais, e só o segundo foi segurado. Compare os dois grupos, **já sem as fraudes confirmadas**, noventa dias depois: quantos seguiram usando a conta, quantos reclamaram, quantos fizeram o mesmo pagamento por outro caminho. A diferença, perto do corte, é o efeito de segurar. O nome técnico é regressão descontínua. Ela supõe que ninguém consiga escolher de que lado do corte vai cair, e só vale para notas próximas dele.

Uma média de R\$ 15 ainda esconde a forma. Para noventa e nove pessoas, a espera custa um suspiro. Para a centésima, custa o guincho na estrada à noite. Um botão "é urgente", com resposta em cinco minutos, trata a centésima sem mudar o limite de ninguém.

## O plano barato no papel pode não caber no plantão
Mil e quinhentas pessoas por hora são 25 por minuto. Cada análise leva 8 minutos. Pela conta do desafio, seriam 200 analistas ocupados sem parar. O Banco Alameda tem 40 naquela noite, que terminam 5 casos por minuto.

A fila cresce 20 por minuto. Em quanto tempo alguém passa do prazo regulado?

```python rodar
def primeira_a_vencer(chegam, atende, prazo, analise):
    """tudo por minuto; minuto em que chega quem vai vencer"""
    if chegam <= atende:
        return None
    espera_max = prazo - analise
    return espera_max * atende / (chegam - atende)


atende = 40 / 8
for chegam in (4, 6, 10, 25, 100):
    for prazo in (30, 60):
        t = primeira_a_vencer(chegam, atende, prazo, 8)
        fala = "não vence" if t is None else f"{t:.0f} min"
        print(f"{chegam:>3} por minuto, prazo {prazo}: {fala}")
```

Com 25 chegadas por minuto e prazo de 30, a primeira pessoa que vai vencer o prazo chega **seis minutos** depois do começo da pane. Daí em diante, quase todo mundo que entra na fila vence. E, pelo regulamento, vencer é ser rejeitado.

A conta é uma linha. Quem chega no minuto $t$ encontra $(\lambda - \mu)t$ pessoas na frente e espera $(\lambda-\mu)t/\mu$. Se o prazo é $D$ e a análise leva $s$, a espera precisa ficar abaixo de $D - s$. Então

$$ t^* = \frac{(D - s)\,\mu}{\lambda - \mu} . $$

Olhe a primeira linha da saída e a última. Com 4 chegadas por minuto, nada vence nunca. Com 100 e prazo de 30, tudo vence a partir do primeiro minuto. Entre uma e outra não há meio-termo suave. O modelo supõe ritmo constante, e a fila aleatória de um dia comum piora um pouco mais cedo, como mostra [aula:bancocanais].

O simulador de Zeimarani e colegas dá uma medida parecida, em um Pix de mentira ajustado às estatísticas do Banco Central. Com a equipe pela metade, um limite fixo de nota deixou **77%** dos alertas vencerem sem análise. Uma regra que aperta o limite quando a fila cresce deixou vencer 12% [@pixsim2026, p. 14-15]. E houve um ganho que não custou nem uma hora a mais de trabalho: distribuir as mesmas pessoas conforme o horário dos pagamentos derrubou os vencidos de 52% para 2% [@pixsim2026, p. 14]. É simulação, de um único grupo, ainda não revisada por pares. O mecanismo é o mesmo da fórmula acima.

## A segunda chance mora entre 200 ms e 34 segundos
Se segurar 1.500 pessoas por hora não cabe, e aprovar tudo é caro, falta uma terceira ideia. Ela estava na tabela dos relógios. Entre o prazo da casa e o teto da norma há mais de trinta segundos vazios.

O plano revisto do Banco Alameda usa esse espaço em degraus:

1. **Até 200 ms:** nota completa. Caminho de quase todos.
2. **De 200 ms a 1 s:** vale a nota reduzida, que já está pronta. Se ela é baixa e o valor também, aprova.
3. **De 1 a 10 s:** a tela diz "conferindo" e o sistema tenta a nota completa mais uma vez, em outra máquina. Quem espera sabe por quê.
4. **De 10 a 30 s:** pede confirmação à cliente, com os dados do destino à vista. Ela pode desistir.
5. **Antes dos 34 s:** decide. Aprova, ou segura **se houver suspeita registrada**, ou rejeita com a mensagem de falha e o convite para tentar de novo.

A regra dos dez segundos não é enfeite. O Banco Central espera que 99% das pessoas vejam o resultado em até 10 segundos [@bcbtempos, p. 11]. Cada pagamento que desce ao degrau 4 pesa nesse indicador, e transações seguradas com suspeita ficam fora dele. Alguém pode querer "consertar" o indicador marcando atraso como suspeita. Seria falso, e a pessoa pagaria com meia hora de espera. O que uma meta faz com quem é medido por ela está em [aula:metricapix].

A tentativa do degrau 3 só ajuda se a pane for de uma máquina. Se o serviço inteiro está sobrecarregado, tentar de novo joga lenha. Por isso o degrau tem um disjuntor na frente, como em [aula:breaker].

# linhas
## Linha do prazo: por que usar a nota quando ela chega a tempo
A função começa perguntando pelo tempo, e só depois pela nota. Parece óbvio que a nota ajuda. Vale provar, porque a prova mostra a condição.

::: teorema Uma nota calibrada nunca piora a decisão, em média
Seja $I$ o que se sabe do pedido sem a nota, e $S$ a nota. Seja $C(d)$ o custo da ação $d$, incerto porque depende de haver fraude. Se o banco escolhe sempre a ação de menor custo esperado, então conhecer $S$ dá custo médio menor ou igual ao de não conhecer.
:::

::: demonstracao
Sem a nota, o banco escolhe a ação $d_0$ que minimiza $\mathbb{E}[C(d) \mid I]$. Com a nota, escolhe a que minimiza $\mathbb{E}[C(d) \mid I, S]$. Para cada valor de $S$,
$$ \min_d \mathbb{E}[C(d) \mid I, S] \le \mathbb{E}[C(d_0) \mid I, S], $$
porque $d_0$ é uma das ações disponíveis. Tire a média sobre $S$, dado $I$. O lado direito vira $\mathbb{E}[C(d_0) \mid I]$, que é o custo sem a nota. O esquerdo é o custo com ela.
:::

A diferença entre os dois lados é o **valor da nota**, e ela é zero quando a nota não muda ação nenhuma. Daí sai um teste barato: em que faixas de valor a nota muda a decisão? Num Pix de R\$ 12, talvez em nenhuma. Nessas faixas, não espere pela nota. Aprove no degrau 1 e use os recursos onde eles decidem algo.

A condição está escondida em "custo esperado": o banco precisa que a nota queira dizer probabilidade. Nota mal calibrada pode piorar a decisão, e a prova deixa de valer.

## Linha do plano: o atraso também é um sinal
`if tempo > PRAZO` separa os pagamentos em dois grupos. O plano de atraso precisa da taxa de fraude do **segundo** grupo, e quase sempre recebe a do primeiro.

::: teorema A chance de fraude entre os atrasados
Seja $\pi$ a taxa de base. Se a nota atrasa com probabilidade $q_F$ nas fraudes e $q_H$ nas honestas, então a chance de fraude entre os atrasados é a chance de sempre multiplicada por $q_F/q_H$:
$$ \frac{\Pr[F \mid \text{atrasou}]}{\Pr[H \mid \text{atrasou}]} = \frac{\pi}{1-\pi} \cdot \frac{q_F}{q_H} . $$
:::

::: demonstracao
Pela definição de probabilidade condicional, o numerador é $\pi q_F / \Pr[\text{atrasou}]$ e o denominador é $(1-\pi)q_H / \Pr[\text{atrasou}]$. O termo comum se cancela.
:::

Em um dia calmo, $q_F = q_H$ e o atraso não diz nada. Durante um ataque, as fraudes chegam juntas e atrasam juntas. Se 5% delas atrasam contra 1% das honestas, a chance quintuplica. O limite de R\$ 2.000 calculado antes fica frouxo exatamente quando é mais usado.

A consequência é uma regra de projeto. O plano de atraso precisa de um **teto que não dependa da taxa estimada**. Um teto por pagamento, um por conta somando todos os pagamentos aprovados sem nota, e um para o banco inteiro por hora. Batido o terceiro, o plano muda de fase: menos aprovação, mais confirmação, gente chamada. A soma por conta importa porque um teto só por pagamento não limita nada: vinte pagamentos pequenos passam onde um grande não passaria.

## Linha do retorno: a nota que chega depois não reescreve a decisão
Aos 450 ms chega 0,97. O pagamento já foi aprovado aos 200. O que fazer com ela?

```python rodar
class Pagamento:
    def __init__(self):
        self.estado, self.diario = "aberto", []

    def decidir(self, resultado, origem):
        if self.estado != "aberto":
            self.diario.append(f"tarde: {origem} -> {resultado}")
            return False
        self.estado = resultado
        self.diario.append(f"valeu: {origem} -> {resultado}")
        return True


p = Pagamento()
p.decidir("aprovado", "plano de atraso")
if not p.decidir("retido", "nota 0,97 aos 450 ms"):
    p.diario.append("aberta conferência depois do envio")
print(p.estado)
print("\n".join(p.diario))
```

A primeira decisão vale, e a segunda vira um fato novo. O programa registra as duas e abre uma conferência. Se o dinheiro ainda não saiu, dá para segurar. Se saiu, o banco avisa a cliente e, com indício de golpe, aciona a contestação. O que não pode acontecer é o estado mudar por baixo, porque a tela já disse "enviado".

Por que tanta cerimônia? Porque duas respostas concorrentes disputam o mesmo pagamento, e a ordem delas muda. Um só lugar decide, uma vez, e quem chega depois recebe um "já foi". A prova e as armadilhas estão em [aula:falhaparcial].

A nota tardia tem ainda uma segunda vida: ela mede o plano. Junte todas as notas que chegaram depois e pergunte o que o plano teria feito com elas em mãos. A resposta diz se o limite está bom, sem esperar meses por uma denúncia.

## Linha dos andares: o primeiro andar decide o que o segundo pode ver
Dois andares em sequência, o segundo só olha o que o primeiro segurou. O alcance do conjunto não pode passar do alcance do primeiro.

::: teorema O teto do primeiro andar
Se $A_1$ é o evento "o primeiro andar segura" e $A_2$ é "o segundo confirma", o alcance final é $\Pr[A_1 \cap A_2 \mid F] \le \Pr[A_1 \mid F]$. O engano final é $\Pr[A_1 \cap A_2 \mid H] \le \Pr[A_1 \mid H]$.
:::

A prova é que uma interseção nunca é maior que uma das partes. O que ela ensina vale mais do que o tamanho sugere. O segundo andar **só conserta um tipo de erro**: devolve honestos à vida normal. A fraude que o primeiro aprovou não volta. Por isso o corte do primeiro andar deve ser frouxo para segurar e o do segundo, rigoroso para rejeitar. E por isso o segundo andar precisa ser rápido: enquanto ele pensa, os honestos esperam.

Para que o segundo andar também alcance o que passou, ele precisa de outra entrada: uma amostra dos aprovados. Os problemas de sorteá-la com fraude tão rara estão em [aula:bancocanais].

## A linha que falta: o rótulo amadurece devagar
O programa não tem uma linha para o depois. É lá que mora a pergunta "os limites estão bons?". Para respondê-la, é preciso saber o que era fraude, e essa notícia chega aos poucos.

No sistema descrito por Dal Pozzolo, há duas fontes. O retorno dos investigadores vem rápido e cobre só o que foi alertado. As contestações dos clientes vêm depois, com tempos muito variados. Passado certo número de dias sem queixa, tudo o que sobrou é tratado como honesto, por falta de notícia [@dalpozzolo2018, p. 4].

Olhe agora o painel do Banco Alameda em 30 de junho. A proporção de denúncias que chegam em cada mês de espera foi medida em anos anteriores: 35% no mesmo mês, mais 20% no seguinte, e assim por diante. Os números são inventados.

```python rodar
chega = [0.35, 0.20, 0.12, 0.08, 0.05, 0.20]
ate = [round(sum(chega[: i + 1]), 2) for i in range(6)]

meses = ["jan", "fev", "mar", "abr", "mai", "jun"]
contadas = [100, 82, 78, 74, 57, 36]
print("mês  vistas  maturidade  estimativa")
for i, (mes, vistas) in enumerate(zip(meses, contadas)):
    m = ate[5 - i]
    print(f"{mes} {vistas:>7} {m:>10.0%} {vistas / m:>11.0f}")
```

O painel mostra 100, 82, 78, 74, 57 e 36. Qualquer diretoria comemora. A última coluna conta outra história: junho deve terminar com 103, igual a janeiro. **Nada caiu.** O que faltava era tempo.

```svg alt="Colunas de janeiro a junho: fraudes já denunciadas caem de 100 para 36, e a estimativa final de cada mês fica entre 100 e 110" legenda="As colunas amarelas parecem uma queda. O contorno tracejado mostra que o que falta é tempo, e não fraude."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">fraudes de cada mês, vistas em 30 de junho</text><rect x="24" y="67" width="44" height="145" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><rect x="24" y="67" width="44" height="145" rx="4" fill="#facc15"/><text x="46" y="87" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">100</text><text x="46" y="61" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><text x="46" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">jan</text><rect x="86" y="63" width="44" height="149" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><rect x="86" y="93" width="44" height="119" rx="4" fill="#facc15"/><text x="108" y="113.1" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">82</text><text x="108" y="57.375" font-size="15" text-anchor="middle" fill="#a9b7c6">102</text><text x="108" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">fev</text><rect x="148" y="61" width="44" height="151" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><rect x="148" y="99" width="44" height="113" rx="4" fill="#facc15"/><text x="170" y="118.9" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">78</text><text x="170" y="55.2" font-size="15" text-anchor="middle" fill="#a9b7c6">104</text><text x="170" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">mar</text><rect x="210" y="52" width="44" height="160" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><rect x="210" y="105" width="44" height="107" rx="4" fill="#facc15"/><text x="232" y="124.7" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">74</text><text x="232" y="45.8507" font-size="15" text-anchor="middle" fill="#a9b7c6">110</text><text x="232" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">abr</text><rect x="272" y="62" width="44" height="150" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><rect x="272" y="129" width="44" height="83" rx="4" fill="#facc15"/><text x="294" y="149.35" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">57</text><text x="294" y="55.7273" font-size="15" text-anchor="middle" fill="#a9b7c6">104</text><text x="294" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">mai</text><rect x="334" y="63" width="44" height="149" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><rect x="334" y="160" width="44" height="52" rx="4" fill="#facc15"/><text x="356" y="179.8" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">36</text><text x="356" y="56.8571" font-size="15" text-anchor="middle" fill="#a9b7c6">103</text><text x="356" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">jun</text><rect x="14" y="248" width="20" height="14" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="42" y="261" font-size="15" text-anchor="start" fill="#facc15">já denunciadas</text><rect x="180" y="248" width="20" height="14" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 4"/><text x="208" y="261" font-size="15" text-anchor="start" fill="#a9b7c6">estimativa final</text></svg>
```

Atuários usam essa correção há muito tempo para sinistros que já aconteceram e ainda não foram avisados. Ela tem um ponto fraco: supõe que as pessoas denunciam hoje no ritmo de antes. Um botão de contestação no aplicativo acelera as denúncias, e a estimativa passa a exagerar. O Brasil viveu isso em outubro de 2025, quando entrou no ar o autoatendimento da contestação [@relatoriopix, p. 10]. Séries que atravessam essa data precisam de duas curvas.

O modelo sofre do mesmo mal. Treinado em 30 de junho, ele aprende que 45% das fraudes de maio eram pagamentos honestos. Dal Pozzolo e colegas propõem treinar dois modelos, um só com o retorno recente dos investigadores e outro só com rótulos maduros, e juntar as notas [@dalpozzolo2018, p. 7]. Balaji Kothandaraman, em um estudo de 2026 com dados sintéticos, traz um resultado que esfria o entusiasmo: quando só se pode atualizar o modelo uma vez, seguir um calendário fixo foi muitas vezes tão bom quanto esperar um alarme de desempenho [@kothandaraman2026, p. 1]. Na dissertação de Fidel Beraldi, na USP, com dados de uma empresa brasileira de pagamentos eletrônicos, a atualização contínua ganhou com folga de um modelo parado: medida F de 58% contra 29% [@beraldi2014].

Os três juntos dizem: atualize, com rótulo maduro, em um ritmo combinado, e desconfie do alarme que promete saber a hora certa.

## O rótulo que não veio porque alguém teve vergonha
Uma parte do atraso não é demora. É silêncio, e ele tem um formato que o painel não mostra. A cena é composta e fictícia, com números inventados.

Romilda cuida das contas de uma oficina há vinte anos. Em uma quinta, convencida por uma ligação falsa, manda R\$ 4.300 a quem não devia. O aplicativo perguntou se era ela mesma. Era. Ela percebe o golpe na mesma noite, e passa **19 dias** sem contar a ninguém. Quando enfim liga ao Banco Alameda, a conversa é esta:

- "A senhora reconhece que confirmou a transação?"
- "Confirmei, mas..."
- "E confirmou por quê?"
- "Deixa. Obrigada."

Lisandra, que atendeu, seguiu o formulário. As duas perguntas eram os dois primeiros campos obrigatórios. O chamado fecha como "encerrado pela cliente", e o pagamento entra na base de treino com o rótulo **honesto**.

**Um mês depois, em outra sala.** Macário, que cuida dos modelos, mostra a conta da pergunta "foi você?". De mil pagamentos confirmados no mês, 14 viraram denúncia. Aristides, de produto, conclui: "incomodamos 986 pessoas para achar 14. Vamos tirar a pergunta e a opção de pedir ajuda". A conta está certa. O 14 é que não é o número de golpes. É o número de pessoas que aguentaram o formulário até o fim.

Aristides defende quem está com pressa e não fez nada de errado, e essas pessoas existem. Macário defende a base, e não tem como ver o que não chegou. Lisandra desconfia de tudo isso há meses. Ninguém lhe perguntou, porque o chamado encerrado não gera reunião.

### Vinte horas para saber o tamanho do silêncio
Lisandra propõe ligar para 200 dos mil confirmados, sorteados, e fazer outra pergunta. São 6 minutos cada, 20 horas de gente que sairá da fila de análise. Se a proporção verdadeira fosse 1,4%, ela acharia uns 3 casos. Se fosse 4%, uns 8.

A equipe discute o preço, que é alto dos dois lados. Quase duzentas pessoas honestas receberão uma ligação do banco sobre um pagamento, e é assim que muito golpe começa. Por isso a ligação não pede dado nenhum e convida a pessoa a desligar e chamar o número do cartão. A alternativa é decidir sobre a pergunta com um número que todos sabem ser baixo.

Acham **8**. Projetado para os mil, seriam 40, com folga larga: uma amostra desse tamanho traria de 3 a 14 casos em 97% das vezes. É o suficiente para não tirar a pergunta. Não é suficiente para dizer que ela funciona. Pelo contrário: se são 40, a confirmação deixou passar todos.

### Vergonha explica quanto?
Cassandra Cross, Kelly Richards e Russell Smith entrevistaram 80 pessoas da Austrália que perderam dez mil dólares australianos ou mais em golpes pela internet. Vergonha ou constrangimento estava entre as reações mais comuns [@cross2016, p. 4]. Algumas ouviram de quem deveria ajudar que tinham entregado o dinheiro por vontade própria [@cross2016, p. 10]. E elas são as que **denunciaram**. Os autores avisam que podem não representar as outras [@cross2016, p. 8].

Steven Kemp analisou duas edições de uma pesquisa representativa na Catalunha e chegou a outro lugar. Os motivos mais comuns para não denunciar eram o custo de fazê-lo, em tempo e trabalho, e a utilidade esperada pesava mais que os fatores sociodemográficos. A fraude pela internet era até **mais** denunciada que a outra [@kemp2020]. Lemos o resumo.

Os dois cabem juntos, e mudam o conserto. Se fosse só vergonha, trocar o tom resolveria. Se fosse só custo, encurtar o formulário resolveria. Sem saber a proporção, o Alameda faz as duas coisas: três campos no lugar de onze, e um rótulo novo, "autorizou enganada", que não obriga ninguém a escolher entre "fui eu" e "não fui eu".

::: exercicio Troque a primeira pergunta
Reescreva o começo da conversa com Romilda: as três primeiras falas de Lisandra. O banco ainda precisa saber se ela mesma fez o pagamento.
:::
::: solucao
Uma versão: "Que bom que a senhora ligou. Isso acontece com muita gente, e quem errou foi quem enganou." Depois: "Vou abrir a contestação agora, enquanto a gente conversa. Foi a senhora que fez o envio, acreditando em alguém, ou foi outra pessoa usando a sua conta? Os dois casos podem ser contestados." E: "O número do protocolo é este. Não posso garantir que o dinheiro volte, e a senhora vai receber a resposta por escrito."

**Correção, de 0 a 5.** Começa a agir antes de investigar (1). Pergunta quem fez o envio com duas saídas dignas (2). Não promete a devolução (1). Não pede senha nem código, e não pergunta "por quê?" (1). Perde um ponto quem consola tanto que esquece o protocolo.
:::

**Um degrau acima.** Quem é principal escreve, ao lado de cada métrica de fraude, de quem ela depende para existir: esta depende de alguém envergonhado vencer onze campos. Uma diretora lembra o que comemorou. No trimestre anterior, ela elogiou a queda das denúncias e pediu que o tempo de atendimento caísse também. Os dois números caíram juntos, e **o segundo produziu parte do primeiro**. Se você está no lugar de Romilda agora, os passos e os canais oficiais estão em [aula:pixreal]. Avisar cedo é o que mais ajuda.

## Quanto se pode saber sobre quem foi recusado
O painel também mostra "acerto das recusas". Esse número tem um buraco no meio. De quem foi recusado, só se sabe o que alguém investigou ou o que a própria pessoa veio contar.

::: teorema Limites do que se sabe
De $B$ pagamentos recusados, $k$ foram confirmados como fraude, $h$ foram confirmados como honestos e $u = B - k - h$ ficaram sem resposta. Sem suposição adicional, a proporção de honestos entre os recusados está entre $h/B$ e $(h+u)/B$, e nenhum intervalo menor é garantido.
:::

::: demonstracao
Os $h$ são honestos, então a proporção é pelo menos $h/B$. Os $k$ não são, então ela é no máximo $(B-k)/B = (h+u)/B$. Para ver que não dá para apertar, imagine dois mundos: em um, todos os $u$ são fraudes; no outro, todos são honestos. Os dois produzem exatamente os mesmos registros. Nenhuma conta feita sobre os registros distingue um do outro.
:::

Com 400 recusas, 90 fraudes confirmadas, 130 pessoas que provaram ser honestas e 180 silêncios, a recusa errada está entre 32,5% e 77,5%. O relatório que escreve "acerto de 90 em 220, ou 41%" escolheu ignorar os silêncios, e supôs que eles são iguais aos outros. Não são. Quem fica em silêncio pode ser o fraudador que sumiu ou a pessoa que desistiu de ligar.

O fenômeno tem nome, **rótulos seletivos**, e aparece no próprio conjunto de dados público de fraude em abertura de contas: os autores avisam que o rótulo verdadeiro só existe para quem foi aceito [@jesus2022, p. 2-3]. Maria De-Arteaga e colegas mostram por que as correções comuns falham aí. Elas exigem que todo tipo de pessoa tenha alguma chance de ser aceita. Se um grupo é recusado **sempre**, nada se aprende sobre ele, e o modelo extrapola [@dearteaga2018, p. 1-2].

Gaurav Dhama levou a ideia ao extremo em 2026, em um trabalho teórico sobre cartões. Ele junta quatro perdas de informação: rótulo que atrasa, fraude que ninguém relata, queixa falsa e recusa que apaga o desfecho. Pela conta dele, elas se multiplicam, e melhorar a qualidade dos relatos pode render mais do que um modelo mais complexo [@dhama2026, p. 1, 8, 11]. É um texto de autor único, de uma empresa de pagamentos, sem revisão por pares, e o resultado é um limite inferior, e não uma previsão. A ordem de prioridade que ele sugere, porém, dá para testar em casa: some as recusas sem resposta e veja se cabe ligar para uma parte delas.

Reduzir $u$ é a única saída que não depende de suposição. Um botão "este pagamento era meu", na própria mensagem de recusa, vale mais do que uma semana de ajuste de modelo.

## A linha que ninguém escreve: o registro de cada decisão
Sem registro, nenhuma das contas desta parte se refaz. O mínimo cabe em nove campos, gravados **no momento da decisão** e nunca reconstruídos depois.

| Campo | Para que serve |
|---|---|
| Qual regra decidiu: completa, reduzida ou plano | Separa os comportamentos no painel |
| Versão do modelo e da regra | Permite repetir a decisão um ano depois |
| Nota e limite usados | Mede a distância do corte |
| Fontes que faltaram, pelo nome | Acha o zero escondido |
| Tempo de cada etapa | Refaz o orçamento |
| Indícios vindos de fora | Permite corrigir quando um deles cai |
| Tipo de motivo informado à pessoa | Confere se a mensagem disse a verdade |
| Quem reviu, quanto demorou e o que mudou | Distingue revisão de carimbo |
| Desfecho e **data** em que se soube | Calcula a maturidade |

O último campo é o mais esquecido. Quem grava só "fraude: sim" perde a data da descoberta, e com ela a curva de maturidade. O registro contém dados pessoais e decisões sensíveis: tem prazo de guarda, acesso restrito e dono, como em [aula:lgpdregistro].

## Ouvir antes ou ouvir depois: o direito já fez essa conta
O segundo andar levanta uma pergunta que os tribunais conhecem bem. Quando se pode agir primeiro e ouvir depois?

Em 1976, a Suprema Corte dos Estados Unidos julgou o caso de um homem que perdeu o benefício por incapacidade sem uma audiência prévia. O tribunal disse que a resposta depende de três fatores: o interesse da pessoa atingida; o **risco de erro** do procedimento usado, com o valor provável de uma garantia a mais; e o interesse do governo, incluído o custo dessa garantia [@mathews1976, p. 332-335]. Ali, considerou suficiente ouvir depois.

Leia de novo com os olhos desta aula. Interesse vezes risco de erro, contra o custo de reduzir o erro: é o custo esperado, escrito por juízes. E o tribunal comparou aquele caso com outro, de 1970, sobre assistência a famílias pobres. Lá exigiu ouvir **antes**, porque a pessoa dependia do dinheiro para viver, enquanto o benefício por incapacidade não era ligado à pobreza [@mathews1976, p. 339-343].

A regra vale para governos, naquele país, e não obriga um banco brasileiro. Como ferramenta de projeto, ela traz o que a fórmula do limite não tinha: o mesmo erro pesa mais sobre quem não tem outra conta. Três perguntas decorrem dela, e a resposta delas muda o plano. Quem é segurado tem outro jeito de pagar hoje? O erro se conserta depois, ou o prejuízo já aconteceu? Uma garantia a mais, como um telefonema em cinco minutos, custa quanto?

O caso contado em "Quebre de propósito" é o de quem respondeu mal às três ao mesmo tempo.

## Linha a linha, agora no artigo 20
O programa decide sobre uma pessoa usando dados dela. A Lei Geral de Proteção de Dados tem um artigo para isso, e vale lê-lo com a calma que se dá a um código [@lgpd, art. 20].

| O que está escrito | O que pesa no projeto |
|---|---|
| A pessoa pode pedir **revisão** | É um direito acionado por ela. Precisa haver um caminho, e ela precisa saber dele. |
| de decisões tomadas **unicamente** com base em tratamento automatizado | Se alguém decide de verdade, o artigo não se aplica do mesmo modo. Se alguém só aperta "confirmar", a discussão está aberta. |
| que afetem **seus interesses** | Um pagamento recusado afeta. Uma ordem de fila interna, dificilmente. |
| O controlador fornece **informações claras** sobre critérios e procedimentos, observados os segredos comercial e industrial (§ 1º) | Dizer o tipo de motivo cabe. Entregar o limite exato, não é o que se pede. |
| Se ele alegar segredo, a autoridade pode **auditar** em busca de discriminação (§ 2º) | A medição por grupo precisa existir antes da pergunta. |

E um texto que **não** está lá: o § 3º, que exigiria revisão por pessoa natural, foi vetado. A lei garante a revisão e não diz quem revisa.

Os juristas brasileiros discordam sobre o que fazer com esse silêncio. Maria Regina Korkmaz dedicou a sua tese de doutorado na UERJ, de 2022, a saber se a revisão, do jeito que ficou na lei, protege de verdade. Ela discute o que torna uma decisão totalmente automatizada e liga o tema à dimensão coletiva: o dano atinge grupos, e não só quem reclama [@korkmaz2022]. Nazareno Reis, no IDP, enumerou os direitos que a lei já dá a quem sofre a decisão [@reis2021]. Maria Eugênia Lacerda, na USP, olhou para a auditoria do § 2º e concluiu que ela deve ser feita por pessoas supervisionando sistemas, em três partes: governança, modelo e aplicação [@lacerda2023].

A autoridade de proteção de dados ainda não fechou a questão. Na tabela de acompanhamento atualizada em 28 de dezembro de 2026, o artigo 20 aparece em dois projetos da agenda de 2025-2026, o de direitos dos titulares e o de inteligência artificial, ambos em andamento [@anpd2026]. A agenda de 2027-2028, aprovada em 21 de dezembro, mantém a revisão de decisões automatizadas entre os temas [@anpd2027]. Não encontrei, nesta leitura, regulamento publicado sobre o assunto.

Os tribunais já começaram. Em junho de 2024, o Superior Tribunal de Justiça julgou o caso de um motorista descredenciado por um aplicativo. Entendeu que os dados que levaram ao descredenciamento são pessoais, e que ele pode exigir a revisão das decisões automatizadas que definam o seu perfil. Entendeu também que, em casos graves, a plataforma pode suspender **na hora**, desde que garanta a defesa depois. No caso concreto, o motorista perdeu: a Turma considerou que ele soube dos motivos e pôde se defender [@velloso2025, p. 208-209]. A forma do raciocínio é a do segundo andar: agir rápido, ouvir em seguida, corrigir. É um caso de aplicativo de transporte, e a aplicação a bancos é inferência da aula.

Na Europa, o Tribunal de Justiça da União Europeia tratou de uma pergunta vizinha em 2023: quem só **calcula** a nota está decidindo? Para a nota de crédito, respondeu que sim, quando os clientes dela, como os bancos, lhe dão papel determinante [@schufa2023, p. 1]. Se o banco compra a nota de fraude de um fornecedor e a segue sempre, dizer "quem decide é o banco" convence pouco.

# quebre
## Um filtro decidiu sozinho por oito meses
Em 2020, com o desemprego em alta, um grande banco dos Estados Unidos distribuía o seguro-desemprego de 12 estados em cartões pré-pagos. As queixas de saque não reconhecido dispararam. Até então, cada queixa era investigada: comparar o lugar do saque com a casa da pessoa, ver a câmera do caixa, telefonar.

Em 28 de setembro, o banco trocou a investigação por um filtro automático. A queixa que acendesse um de **três indicadores** levava o sistema a concluir que não houve erro e a congelar a conta. O que se segue são achados do órgão de proteção ao consumidor financeiro, na ordem que encerrou o caso [@cfpb2022, p. 7-17]:

- Uma apresentação interna, do mesmo mês, dizia que separar fraude de engano exigiria olhar conta por conta, e que o volume tornava isso inviável.
- O banco sabia, ou deveria saber, que nem toda conta apontada pelo filtro era fraude.
- Mais de 100 mil pessoas tiveram a queixa negada só pelo filtro.
- Houve gente semanas ou meses sem o benefício. Vieram multas por atraso, contas de luz e telefone sem pagar, e também despejo e carro tomado.
- Na Califórnia, as cartas de negativa não avisavam que a conta estava congelada.
- Ali, para reabrir a conta, o banco em geral mandava a pessoa confirmar a identidade no órgão estadual do benefício. Em agosto, esse órgão resolvia 1% das ligações que recebia.

A decisão só pelo filtro terminou em junho de 2021. A multa desse órgão foi de 100 milhões de dólares [@cfpb2022, p. 34].

Leia o caso com as ferramentas desta aula. **Faltou o segundo andar**: a decisão rápida era também a final. **Faltou o relógio**: ninguém fixou em quanto tempo uma conta congelada seria revista. **A saída era de mentira**: havia um caminho para reclamar, e ele levava a uma porta fechada. E **o incômodo não estava em painel nenhum**. Do ponto de vista do filtro, tudo funcionava.

Há um detalhe que incomoda mais. O filtro nasceu de uma pressão real, com fraude de verdade e uma equipe soterrada. Pessoas razoáveis, sem tempo, fizeram o que o seu sistema permitia. O plano de atraso existe para que essa decisão seja tomada antes, com calma, por quem responde por ela.

O que não se sabe: a ordem traz a versão do órgão, e não há nela a taxa de acerto do filtro.

## Um `or 0` transforma "não sei" em "está limpo"
O defeito mais comum em produção cabe em quatro caracteres. Uma consulta conta quantos alertas existem sobre o destino do pagamento. A nota é inventada e simples de propósito.

```python rodar
def nota(alertas):
    return min(1, 0.2 * alertas)


def decidir(alertas):
    n = nota(alertas or 0)
    return "aprovar" if n < 0.6 else "reter"


print("consulta respondeu:", decidir(4))
print("consulta caiu:     ", decidir(None))


def decidir_direito(alertas, valor):
    if alertas is None:
        return "plano de atraso: " + ("segunda tentativa" if valor > 300 else "aprovar e conferir")
    return decidir(alertas)


print("com ausência dita: ", decidir_direito(None, 900))
```

Quando a consulta responde "quatro alertas", o programa segura. Quando ela **cai**, `None or 0` vira zero alertas, e o mesmo pagamento é aprovado. Nenhum erro aparece no registro. A nota foi calculada, chegou no prazo, e está errada.

Repare no perigo do desenho: a falha só acontece quando a fonte cai, e quando ela cai o sistema fica **mais permissivo sem avisar**. O plano de atraso existia e nunca foi chamado, porque do ponto de vista do programa não houve atraso.

O conserto tem duas partes. A ausência chega com nome até a decisão, como em [aula:comporapi]. E o painel mostra, por minuto, quantas notas foram calculadas com cada fonte ausente. Um teste simples pega o defeito: desligue uma fonte por vez, no ambiente de teste, e confira se **alguma** decisão muda para o plano de atraso. Se nada muda, há um zero escondido.

O inverso também existe. Quem preenche o buraco com um valor alto, "por segurança", segura todo mundo quando a fonte cai. As duas escolhas são planos de atraso. A diferença é que ninguém os aprovou.

## O mesmo corte pesa quase oito vezes mais sobre quem é novo
A primeira passada mostrou o bairro como variável, e tirou-o. Tirar a coluna resolve aquele caso. O programa seguinte mostra um caso em que **nenhuma** coluna fala do grupo, a taxa de fraude é igual nos dois e a injustiça aparece assim mesmo.

A nota mede distância do costume da conta. Contas antigas têm muito histórico, e o costume delas é bem conhecido. Contas novas têm pouco, e tudo nelas parece um pouco estranho. A nota sai mais espalhada.

```python rodar
from math import ceil
from statistics import NormalDist


def erros(corte, honesto, fraude):
    engano = 1 - NormalDist(*honesto).cdf(corte)
    alcance = 1 - NormalDist(*fraude).cdf(corte)
    return engano, alcance


antiga = ((0, 1.0), (3, 1.0))
nova = ((0, 1.3), (3, 1.3))
for nome, corte in (("conta antiga", 3.0), ("conta nova", 3.0), ("conta nova", 3.9)):
    g = antiga if nome == "conta antiga" else nova
    e, a = erros(corte, *g)
    print(f"{nome}, corte {corte}: engano {e * 10000:.1f} em 10 mil, alcança {a:.0%}")


def pessoas(taxa, razao, z=1.96 + 0.84):
    outra = taxa * razao
    return ceil(z**2 * (taxa + outra) / (outra - taxa) ** 2)


print()
for razao in (1.25, 1.5, 2, 4):
    n = pessoas(0.001, razao)
    print(f"ver razão {razao}: {n:,} honestos por grupo")
```

Com o mesmo corte, as contas novas têm 105 retenções injustas a cada 10 mil, contra 13,5 das antigas: quase oito vezes. O alcance é igual, 50%. Quem são as contas novas? Quem abriu a primeira conta há pouco, jovens, migrantes, gente que recebeu o primeiro benefício pelo aplicativo. O modelo não sabe disso. O efeito sabe.

```svg alt="Dois pares de curvas com o mesmo corte. Nas contas antigas, as curvas são estreitas e 13,5 honestas em 10 mil passam do corte; nas novas, são largas e passam 105,1" legenda="A linha amarela está no mesmo lugar nas duas. A curva azul de baixo é mais larga, e por isso mais gente honesta cai do lado errado."
<svg viewBox="0 0 400 344" font-family="system-ui"><rect width="400" height="344" fill="#0f1419"/><text x="20" y="30" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">conta antiga</text><path d="M20 130H380" stroke="#a9b7c6" stroke-width="2"/><path d="M20 130L27 130L33 130L40 130L46 129L53 129L59 128L66 127L72 125L79 122L85 117L92 111L99 104L105 94L112 84L118 72L125 61L131 51L138 42L144 37L151 35L157 37L164 42L171 51L177 61L184 72L190 84L197 94L203 104L210 111L216 117L223 122L229 125L236 127L243 128L249 129L256 129L262 130L269 130L275 130L282 130L288 130L295 130L301 130L308 130L315 130L321 130L328 130L334 130L341 130L347 130L354 130L360 130L367 130L373 130L380 130" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M20 130L27 130L33 130L40 130L46 130L53 130L59 130L66 130L72 130L79 130L85 130L92 130L99 130L105 130L112 130L118 130L125 130L131 130L138 130L144 129L151 129L157 128L164 127L171 125L177 122L184 117L190 111L197 104L203 94L210 84L216 72L223 61L229 51L236 42L243 37L249 35L256 37L262 42L269 51L275 61L282 72L288 84L295 94L301 104L308 111L315 117L321 122L328 125L334 127L341 128L347 129L354 129L360 130L367 130L373 130L380 130" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="392" y="52" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">13,5</text><text x="392" y="70" font-size="15" text-anchor="end" fill="#facc15">em 10 mil</text><text x="20" y="180" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">conta nova</text><path d="M20 280H380" stroke="#a9b7c6" stroke-width="2"/><path d="M20 279L27 279L33 278L40 278L46 276L53 275L59 273L66 270L72 267L79 263L85 258L92 252L99 246L105 239L112 232L118 226L125 220L131 214L138 210L144 208L151 207L157 208L164 210L171 214L177 220L184 226L190 232L197 239L203 246L210 252L216 258L223 263L229 267L236 270L243 273L249 275L256 276L262 278L269 278L275 279L282 279L288 280L295 280L301 280L308 280L315 280L321 280L328 280L334 280L341 280L347 280L354 280L360 280L367 280L373 280L380 280" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M20 280L27 280L33 280L40 280L46 280L53 280L59 280L66 280L72 280L79 280L85 280L92 280L99 280L105 280L112 280L118 279L125 279L131 278L138 278L144 276L151 275L157 273L164 270L171 267L177 263L184 258L190 252L197 246L203 239L210 232L216 226L223 220L229 214L236 210L243 208L249 207L256 208L262 210L269 214L275 220L282 226L288 232L295 239L301 246L308 252L315 258L321 263L328 267L334 270L341 273L347 275L354 276L360 278L367 278L373 279L380 279" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="392" y="202" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">105,1</text><text x="392" y="220" font-size="15" text-anchor="end" fill="#facc15">em 10 mil</text><path d="M249 40V284" stroke="#facc15" stroke-width="3"/><text x="249.091" y="304" font-size="15" text-anchor="middle" fill="#facc15">mesmo corte</text><rect x="20" y="318" width="20" height="12" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="48" y="329" font-size="15" text-anchor="start" fill="#6aaeff">honestas</text><rect x="150" y="318" width="20" height="12" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="178" y="329" font-size="15" text-anchor="start" fill="#fb8b8b">fraudes</text></svg>
```

A última linha da primeira parte mostra o preço do conserto. Para igualar o engano, o corte das contas novas sobe de 3,0 para 3,9, e o alcance ali cai de 50% para 24%. Menos gente honesta parada, e mais vítimas sem proteção **no mesmo grupo**.

::: teorema Igualar o engano muda o erro de lugar
Suponha que, em um grupo, a nota das honestas seja normal com média 0 e desvio $\sigma$, e a das fraudes, normal com média $\delta > 0$ e o mesmo desvio. Se o corte é escolhido para dar engano $\alpha$, o alcance é $\Phi(\delta/\sigma - z_\alpha)$, com $z_\alpha = \Phi^{-1}(1-\alpha)$. Ele diminui quando $\sigma$ aumenta.
:::

::: demonstracao
O engano é $1 - \Phi(t/\sigma) = \alpha$, então $t = \sigma z_\alpha$. O alcance é $1 - \Phi((t-\delta)/\sigma) = 1 - \Phi(z_\alpha - \delta/\sigma) = \Phi(\delta/\sigma - z_\alpha)$. Como $\Phi$ é crescente e $\delta/\sigma$ cai quando $\sigma$ sobe, o alcance cai.
:::

O teorema diz onde está a saída boa. Mexer no corte troca um dano por outro. **Reduzir $\sigma$** melhora os dois: mais informação sobre contas novas, uma confirmação que sirva a elas, uma análise mais rápida para esse grupo. A saída cara é a que resolve.

Não é só teoria. José Pombal e colegas usaram dados reais de abertura de contas em um grande banco europeu, com mais de 500 mil pedidos e cerca de 1% de fraude, e injetaram neles colunas artificiais para criar cada tipo de viés [@pombal2022, p. 4]. Encontraram dois padrões que servem de mapa:

- Quando um grupo tem **mais fraude**, os honestos dele são mais parados. Esconder o grupo do modelo, naquele caso, ajudou a equilibrar os erros [@pombal2022, p. 6].
- Quando a fraude de um grupo é **mais difícil de distinguir**, com a mesma taxa, os honestos dele são mais parados e os fraudadores dele escapam mais. Aí esconder o grupo **piorou** a diferença entre os enganos [@pombal2022, p. 6].

A receita "tire a coluna sensível" funciona em um caso e falha no outro. Sem medir por grupo, não dá para saber em qual dos dois você está. Eles notam ainda que, com um grupo pequeno, o mesmo processo ora sai justo, ora injusto, por sorteio [@pombal2022, p. 6-7].

A segunda parte da saída mostra o tamanho desse sorteio. Com engano de 1 em mil, são precisos 23.520 honestos **por grupo** para enxergar uma diferença de duas vezes, com 80% de chance de percebê-la. Para enxergar uma diferença de 25%, mais de 280 mil. O painel mensal que diz "sem diferença significativa" para um grupo de 5 mil pessoas está dizendo que não consegue ver.

## A recusa de hoje vira o motivo da recusa de amanhã
Uma marca de fraude viaja. No Pix, a marca de fundada suspeita fica ligada ao CPF ou CNPJ por **cinco anos**, e outras instituições a leem [@pixreg, art. 78-HD]. Quem a criou precisa rejeitar **todo** Pix daquela pessoa, como pagadora ou recebedora, salvo devoluções [@pixreg, art. 89, § 2º]. Em paralelo, os bancos são obrigados a compartilhar indícios de fraude entre si [@resconj6, art. 2º]. A intenção é boa: quem engana em um banco não deveria recomeçar no vizinho. O efeito colateral é que um engano deixa de ser de um banco só.

A resposta da norma melhorou em 2026. A Resolução BCB 587, de setembro, tornou explícito que quem marca responde pela marca, precisa oferecer um caminho para contestá-la, decide em até **sete dias** e guarda os fundamentos do que decidiu. A partir de 1º de fevereiro de 2027, terá também de **avisar** a pessoa da marca e do canal para pedir revisão [@res587, art. 2º e 5º]. Até lá, alguém pode estar marcado sem saber. A resolução sobre compartilhamento também garante à pessoa ver o que há sobre ela e corrigir o que estiver errado [@resconj6, art. 4º].

Sobra uma pergunta para o projeto, que a norma não responde inteira: quando uma marca é cancelada, **quem refaz as decisões tomadas com ela?** A nota calculada ontem usou o indício errado. O modelo treinado no mês passado também. Guarde, junto de cada decisão, quais indícios externos pesaram. Sem isso, a correção chega ao cadastro e nunca chega à pessoa.

Um cuidado parecido vale dentro de casa. Se "já foi retida antes" entra como sinal, a primeira retenção injusta aumenta a chance da segunda. O sinal mede a desconfiança do banco, e não o comportamento da cliente. Use "retida e **confirmada** como fraude", ou deixe de fora.

## Pôr uma pessoa no fim não conserta sozinho
O segundo andar é a promessa central desta aula, e a pesquisa pede cautela com ele. Ben Green reuniu os estudos sobre pessoas que supervisionam algoritmos em governos. Elas costumam discordar nas horas erradas, explicações não melhoram a correção, e quem recebe a ordem de considerar tudo continua dando mais peso ao que a máquina destacou [@green2022, p. 8]. Pior: a presença da pessoa dá uma sensação de segurança que autoriza usar um sistema ruim, e empurra a culpa para quem está na ponta [@green2022, p. 9].

Um experimento mais próximo do assunto traz um número melhor. Kasun Amarasinghe e colegas puseram três analistas profissionais de fraude diante de transações reais. Com a nota do modelo na tela, o tempo médio caiu de 79 para 51 segundos, e a proporção de honestos recusados, de 18,7% para 12% [@amarasinghe2022, p. 9]. As explicações acrescentadas depois não trouxeram ganho na medida principal. São três pessoas, e uma loja virtual.

Juntando os dois, o que separa um segundo andar de verdade de um carimbo é verificável:

1. **A pessoa vê algo que o modelo não viu.** O telefonema, o histórico escrito, a resposta da cliente.
2. **Ela pode dizer não, e isso não a prejudica.** Meta de casos por hora é ameaça disfarçada.
3. **Ela tem tempo.** Uma mediana de quatro segundos por caso é um carimbo com cadeira.
4. **As reversões são contadas.** Zero reversões em um mês não prova que o modelo acerta. Prova que ninguém está revendo.

## A simulação e a norma discordam sobre o fim do prazo
Um cuidado de leitura, com uma obra que esta aula usa. No simulador de Zeimarani e colegas, o alerta que vence sem análise é **liberado** [@pixsim2026, p. 2-3]. O Regulamento do Pix diz que a transação cujo tempo de autorização passou do máximo **deve ser rejeitada** [@pixreg, art. 38, I]. Os dois modelos dão prejuízos diferentes: no primeiro, falta de gente vira fraude; no segundo, vira recusa injusta.

Os números de alertas vencidos continuam úteis, porque não dependem do desfecho. As perdas em dinheiro, não. Quando ler um estudo sobre retenção, procure essa linha antes de copiar a conclusão. E procure-a também no código do seu banco: o que acontece com o caso que ninguém abriu?

# agora
## A ficha do plano de atraso
Uma página, assinada antes da primeira pane. O exemplo é o do Banco Alameda, com números inventados.

| Pergunta | Resposta do Alameda |
|---|---|
| Quando o plano entra? | Nota completa ausente aos 200 ms, por pagamento |
| O que decide no lugar dela? | Nota reduzida; depois valor, costume da conta e destino novo |
| Teto por pagamento sem nota nenhuma | R\$ 300 |
| Teto por conta, somando o que passou sem nota | R\$ 500 a cada 24 horas |
| Teto do banco | R\$ 20 mil por hora de perda esperada; acima disso, só com confirmação |
| Quem pode ser segurado? | Só com suspeita registrada, e a tela avisa o prazo e o cancelamento |
| O que acontece no fim do prazo? | Rejeita, com mensagem e convite a refazer |
| Sinal de que o plano virou rotina | Mais de 2% dos pagamentos em 15 minutos: chama a engenharia |
| Conferência depois | Notas tardias em até 1 hora; retidos sem desfecho em até 2 dias |
| Dona da regra e validade | Diretora de risco; vence em 6 meses ou depois de cada pane |

Os tetos ficam **fora** de qualquer página pública e do código aberto a todo mundo. A pessoa retida recebe o tipo do motivo, e não o limite.

## A mensagem para quem ficou esperando
Escreva-a antes de precisar. Esta segue o que os requisitos do Pix pedem, avisar da análise adicional e oferecer o cancelamento [@requisitosux, p. 7], e acrescenta o que uma pessoa na farmácia quer saber.

**Seu Pix de R\$ 900 para Ana Lima está em análise.** O valor e o destino fogem do costume da sua conta. Vamos responder até as 14h32. O dinheiro continua na sua conta.

- *Fui eu, pode enviar.* Isso acelera a análise.
- *Quero cancelar.* Nada será cobrado.
- *Alguém me pediu para fazer este Pix.* Falamos com você agora.

Se a análise não terminar até as 14h32, o Pix **não** será feito, e você pode tentar de novo ou falar com uma pessoa no número do cartão.

Três escolhas dessa mensagem têm motivo. O horário é um relógio, e não "em breve". A terceira opção fala com quem está sendo enganado naquele minuto, sem acusar ninguém. E o motivo é verdadeiro e não revela o limite.

## Exercícios
::: exercicio 1. Mil acusações
Em 1 milhão de pagamentos, a taxa de fraude é 0,02%. O modelo alcança 70% das fraudes e se engana com 0,05% das honestas. Quantas pessoas honestas são seguradas para cada fraude pega? Qual é o acerto?
:::
::: solucao
Fraudes: 200. Pegas: 140. Honestas: 999.800, e 0,05% delas são cerca de 500. São 3,6 honestas por fraude pega. Acerto: $140/640 \approx 22\%$. Note que a taxa de fraude aqui é o dobro da usada no texto, e a de engano é metade.
:::

::: exercicio 2. O modelo que "acerta 99,8%"
Uma empresa oferece um modelo com 99,8% de acurácia. A fraude é de uma em 10 mil. Compare com o modelo que nunca acusa ninguém.
:::
::: solucao
Quem nunca acusa erra só as fraudes: acurácia de 99,99%. O modelo oferecido erra **vinte vezes mais** (0,2% contra 0,01%). Isso não prova que ele é inútil, porque os erros são de tipos diferentes. Prova que a acurácia não serve para comparar. Peça alcance e engano, medidos em dados do seu banco e de um período posterior ao treino.
:::

::: exercicio 3. O atraso que acusa
A nota atrasa em 0,5% das honestas e em 4% das fraudes. A taxa de base é de uma em 10 mil. (a) Qual é a chance de fraude entre os atrasados? (b) Se segurar custa R\$ 15 e uma fraude que passa custa o valor do pagamento, a partir de que valor compensa segurar? (c) E se a equipe usar a taxa de base?
:::
::: solucao
(a) A chance é multiplicada por $4/0{,}5 = 8$. De uma em 10 mil passa a cerca de oito em 10 mil, ou 0,08%.

(b) Compensa segurar quando $p\,v > (1-p)\,15$. Com a chance de 0,0008, $v > 15/0{,}0008$, cerca de R\$ 18.750.

(c) Com a taxa de base, o limite sairia perto de R\$ 150 mil. A equipe deixaria passar oito vezes mais valor por pagamento do que o próprio critério dela manda.

O limite alto surpreende. Ele diz que, só com o atraso, quase nunca compensa segurar **uma pessoa**. O plano precisa de outro sinal, como a nota reduzida, e não de mais gente na mesa.
:::

::: exercicio 4. O silêncio dos recusados
De 400 pagamentos recusados, 90 foram confirmados como fraude, 130 como honestos e 180 não tiveram resposta. A equipe liga para 60 dos silenciosos, sorteados, e descobre 45 honestos. O que dá para afirmar agora?
:::
::: solucao
Antes: a recusa errada estava entre $130/400 = 32{,}5\%$ e $310/400 = 77{,}5\%$. Sem suposição nova, o intervalo certo agora é $175/400 = 43{,}75\%$ a $295/400 = 73{,}75\%$, porque restam 120 silêncios.

Como os 60 foram **sorteados**, dá para ir além: cerca de 75% dos silenciosos são honestos, e a estimativa central é $(130 + 0{,}75 \times 180)/400 \approx 66\%$, com a incerteza de uma amostra de 60. Duas ressalvas: quem não atendeu o telefone faz parte do problema, e uma pessoa pode mentir ao telefone. O sorteio é o que autoriza a conta. Sessenta escolhidos entre os que ligaram para reclamar não autorizariam.
:::

::: exercicio 5. A pane da sexta
A pane dura 90 minutos. Chegam 12 casos por minuto à mesa, com 48 analistas e 6 minutos por caso. O prazo é de 30 minutos. A partir de que minuto os casos começam a vencer? Quantos vencem se a regra não mudar?
:::
::: solucao
A mesa termina $48/6 = 8$ por minuto. A espera máxima é $30 - 6 = 24$. Então $t^* = 24 \times 8/(12-8) = 48$ minutos.

Os que chegam entre 48 e 90 encontram uma espera acima de 24 minutos. São $42 \times 12 = 504$ casos. Se quem venceu sai da fila sem ser atendido, a mesa continua ocupada com casos no limite, e parte dos 504 é salva: a mesa atende 8 por minuto e perde os 4 que excedem, cerca de 168. A resposta depende da **ordem de atendimento e do que se faz com o vencido**, e é por isso que a ficha precisa dizer. A troca de regra deve acontecer antes do minuto 48, e não depois da primeira queixa.
:::

::: exercicio 6. Quanto o segundo andar pode salvar
Prove que, se o segundo andar libera uma proporção $r_H$ dos honestos e $r_F$ das fraudes que recebeu, a chance de fraude entre os que ele **mantém** é maior do que entre os que recebeu se, e somente se, $r_H > r_F$. O que isso diz sobre um segundo andar que libera ao acaso?
:::
::: solucao
Sejam $f$ e $h$ as quantidades de fraudes e honestos recebidas. A razão entre fraude e honesto passa de $f/h$ para
$$ \frac{(1-r_F) f}{(1-r_H) h} . $$
Ela aumenta se, e somente se, $(1-r_F)/(1-r_H) > 1$, isto é, $r_H > r_F$ (supondo $r_H < 1$). Quem libera ao acaso tem $r_H = r_F$, e a razão não muda: ele gasta tempo, reduz a fila e não melhora a decisão. Medir $r_H$ e $r_F$ separados é o teste de que a mesa vê algo que o modelo não viu.
:::

## Um caso de qualificação
::: exercicio 7. A noite da Cooperativa Ipê Roxo
A cooperativa, fictícia, processa 50 mil Pix por dia. A fraude estimada é de uma em 10 mil. Os fatos:

- O modelo alcança 70% das fraudes e se engana com 0,2% das honestas.
- Três analistas trabalham das 8h às 22h. Cada caso leva 10 minutos. Um quinto dos pagamentos acontece entre 22h e 8h.
- O jurídico sustenta que o artigo 20 da LGPD não se aplica, porque uma pessoa clica em "confirmar". A mediana desse clique é de 4 segundos.
- A diretoria propõe, à noite, rejeitar sozinho tudo o que tiver nota de 0,95 para cima, "porque ninguém está vendo".
- Contas abertas há menos de três meses são retidas cinco vezes mais. A área de dados responde que o modelo "não usa idade nem renda".
- Seis em cada dez pessoas recusadas nunca respondem ao aviso.
- O serviço da nota fica fora cerca de 40 minutos no quinto dia útil. Nesses minutos, tudo é aprovado.

Escreva a recomendação em uma página, com a conta que a sustenta e o que você ainda precisa saber.
:::
::: solucao
Não há resposta única. Uma boa resposta passa por estes pontos.

**A conta do dia.** São 5 fraudes por dia. O modelo pega 3,5 e segura 100 honestos. Acerto perto de 3%. À noite caem cerca de 21 casos, 20 deles honestos.

**A proposta da diretoria falha pela aritmética antes de falhar pelo direito.** Rejeitar sozinho à noite recusa quase só gente honesta. Falta saber o acerto **acima de 0,95**, que ninguém informou, e essa é a primeira pergunta. Mesmo com um acerto alto ali, a nota levanta suspeita e não a funda.

**A noite já é uma rejeição automática, sem ninguém ter decidido.** O prazo é de 60 minutos nesse horário, e ninguém trabalha. Todo caso vence, e vencer é rejeitar. Vinte e um casos de 10 minutos são três horas e meia de trabalho. Uma pessoa de plantão dá conta na média. A alternativa mais barata é mandar os casos de nota média para confirmação da própria cooperada e reservar a pessoa para o resto.

**Quatro segundos não são uma revisão.** Se a pessoa não vê nada além da nota e não muda decisão alguma, sustentar que a decisão não é unicamente automatizada fica difícil. A aula não resolve a tese jurídica. Recomenda tratar como se o artigo valesse: caminho de revisão, informação clara, registro das reversões.

**"Não usa idade" responde à pergunta errada.** A diferença de cinco vezes é um fato, e a causa pode ser a nota mais espalhada de contas novas. Também pode haver mais fraude nelas. As duas causas pedem remédios opostos, e o teste que as separa é medir engano e alcance por grupo, com rótulos maduros.

**Seis em dez silêncios** deixam a taxa de recusa errada quase desconhecida. Ligar para uma amostra sorteada custa pouco e muda a conversa.

**O quinto dia útil é previsível.** Aprovar tudo em um horário conhecido é o plano mais perigoso do caso. Nota reduzida, tetos por conta e reforço de capacidade nesse dia.

**Critérios de correção.** Conta de base feita e usada para recusar a proposta (3 pontos). Perceber que a noite já rejeita sozinha (2). Separar as duas causas da diferença entre grupos e propor o teste (2). Plano para o quinto dia útil com teto que não depende da taxa (1). Tratar os silêncios como intervalo, e não como acerto (1). Dizer o que falta saber e o que cabe ao jurídico (1). Perde pontos quem resolve o caso com "um modelo melhor".
:::

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** Com que frequência as decisões do seu sistema saem sem a informação completa, e alguém percebe?

**Método.** Escolha um serviço que decide algo sobre pessoas com prazo curto. Durante duas semanas, registre em cada decisão quais fontes responderam e quanto demoraram. Em ambiente de teste, desligue uma fonte por vez e compare as decisões com as do dia comum, nos mesmos pedidos.

**Dado.** Para cada fonte, a proporção de decisões sem ela e a proporção de decisões que mudaram.

**O que o resultado permite.** Ordenar as fontes pelo efeito que têm, e achar as que faltam em silêncio. Uma fonte cuja falta nunca muda nada é candidata a sair do caminho.

**Ameaças à validade.** Pedidos de teste não têm a mistura dos reais. Desligar uma fonte por vez não mostra o que acontece quando duas caem juntas. E decisões que mudaram não são decisões que pioraram: para saber isso, é preciso esperar os rótulos.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Em que se apoia |
|---|---|
| Com fraude muito rara, o acerto depende quase só da taxa de engano | Aritmética, provada |
| Uma nota calibrada, no prazo, não piora a decisão em média | Prova desta aula |
| Sem resposta dos recusados, só há um intervalo para o erro | Prova desta aula |
| Rejeitar quando há fundada suspeita ou quando o prazo venceu | Norma, lida em 29 de dezembro de 2026 |
| Modelo reduzido vence o preenchimento de buracos | 15 conjuntos de dados, nenhum de fraude |
| Distribuir o plantão pelo horário reduz vencidos | Uma simulação, sem revisão por pares |
| Pessoas revisam bem quando veem algo novo e têm tempo | Inferência da aula, a partir de estudos com poucos participantes ou de outra área |

## O debate de agora: quanto atrito um pagamento deve ter?
**A favor de mais tempo.** O golpe que convence a vítima não deixa rastro técnico, e só uma conversa o desfaz. O Reino Unido foi nessa direção. Um regulamento de 2024 passou a permitir que o banco atrase um pagamento por até **quatro dias úteis**, com motivo razoável para suspeitar, para falar com a cliente ou com terceiros. O governo explicou, na nota sobre a versão quase final, que o banco precisa dizer que há atraso, por que e o que a pessoa pode fazer [@hmt2024, p. 9]. É muito mais que os 30 ou 60 minutos do Pix.

**Contra.** Quatro dias sem poder pagar o aluguel é um dano certo, para evitar um dano provável. Com um acerto de 7%, treze em cada catorze esperas atingem quem não fez nada. E prazo longo reduz a pressão para ter gente na mesa.

**A leitura da aula.** O tempo só ajuda se for usado para saber algo novo. Meia hora com um telefonema vale mais do que quatro dias de fila. Antes de pedir um prazo maior, meça quanto do prazo atual é análise e quanto é espera.

## Reter com limite ou decidir com a fila na mão?
A segunda discussão é técnica. A regra de limite fixo se explica e se audita melhor. A regra que aperta conforme a fila usa melhor a equipe quando ela é pequena. Na simulação de Zeimarani e colegas, com equipe folgada o limite fixo perdeu menos dinheiro. Com metade da equipe, os dois ficaram empatados. Uma vantagem da regra adaptativa, que aparecera com quatro analistas, **não se confirmou** quando os autores repetiram com sorteios novos [@pixsim2026, p. 14-15]. Eles publicaram a falha, e isso dá mais confiança no resto.

Há um custo que a simulação não mede. Com a regra que olha a fila, dois pagamentos iguais têm destinos diferentes conforme a hora. Explicar isso a quem foi retido, ou a quem audita, é mais difícil.

## Problemas em aberto
::: aberto Quem deve ir para qual analista
O conjunto de dados FiFAR foi publicado porque faltava base pública para estudar a divisão de casos entre pessoas e modelos com limite de capacidade. Ele traz 50 analistas **sintéticos** [@alves2023, p. 1]. **Investigar:** repetir com registros de analistas reais, com consentimento. **Ameaça:** analistas que sabem que são observados mudam o ritmo.
:::
::: aberto Quando atualizar, com o rótulo atrasado
Kothandaraman compara calendários e alarmes com uma só atualização permitida e avisa que o seu resultado não prova que calendário seja melhor em geral [@kothandaraman2026, p. 1]. **Investigar:** repetir com várias atualizações e com rótulos que chegam aos poucos, como no Pix. **Ameaça:** dados sintéticos têm o atraso que alguém programou.
:::
::: aberto Garantias quando a decisão apaga o desfecho
Métodos recentes prometem controlar o erro sob certas condições de regularidade. Quem recusa um pagamento quebra essas condições, porque nunca vê o que teria acontecido. Os autores do PixSim apontam isso e guardam a verdade de cada transação simulada para poder testar [@pixsim2026, p. 4]. **Investigar:** quanto sorteio de aprovados é preciso para recuperar uma garantia. **Ameaça:** aprovar por sorteio um pagamento suspeito tem uma vítima do outro lado.
:::

## Para a segunda-feira
1. Peça o registro de ontem e conte quantas decisões saíram sem a nota completa. Se ninguém souber responder, comece por aí.
2. Pergunte o que acontece com o caso retido que ninguém abriu. Leia no código, e não no documento.
3. Divida os pagamentos retidos pelos confirmados. Diga o número em voz alta como pessoas: "doze honestas para cada golpe".
4. Meça o tempo mediano de cada revisão e o número de reversões do mês.
5. Leia a mensagem que a pessoa retida recebe. Leia em pé, com pressa, como quem está no caixa.

## O que faria esta aula mudar de opinião
- Um experimento com analistas reais mostrando que a revisão rápida, sem informação nova, corrige erros tanto quanto a lenta.
- Um regulamento da autoridade de proteção de dados que defina revisão ou decisão unicamente automatizada de outro modo.
- Uma mudança do Banco Central no que acontece ao fim do prazo de autorização.
- Dados públicos mostrando que a maioria dos recusados em silêncio era mesmo fraude. A pressa em recusar ficaria mais defensável, e o segundo andar, menor.

Quando não usar este desenho: se a decisão pode esperar minutos sem prejudicar ninguém, não a ponha dentro da autorização. O melhor plano de atraso é não ter prazo curto onde ele não faz falta.
