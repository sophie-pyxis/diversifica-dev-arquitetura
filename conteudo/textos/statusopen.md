# ideia
## "Situação" é uma afirmação sobre a casa dos outros
Quando o aplicativo Vizinhança escreve "enviado, esperando a confirmação", ele fala de algo que não viu. O dinheiro está no banco da pessoa. A liquidação acontece em um sistema do Banco Central. O Vizinhança fica do lado de fora e repete o que lhe contaram, no instante em que lhe contaram.

::: definicao Situação de um pedido, nesta aula
Uma situação completa tem cinco partes:

1. **Estado**: em que ponto o pedido está, no vocabulário de quem o executa.
2. **Fonte**: quem afirmou isso.
3. **Instante**: quando a fonte afirmou. É outra hora, diferente daquela em que a tela foi desenhada.
4. **Próximo passo**: o que a pessoa pode fazer, inclusive nada.
5. **Prazo**: até quando esse estado pode durar, e o que acontece depois.
:::

A primeira passada cuidou bem da primeira e da quarta. A terceira apareceu na última pergunta. Esta parte longa completa as que faltam. O prazo merece atenção especial: quem espera sem prazo não sabe se está esperando ou se foi esquecido.

## Três pedidos com a mesma cara e relógios de tamanhos diferentes
"Pedido", no Open Finance, cobre pelo menos três coisas. Todas começam com um toque em "autorizar" e todas mostram uma tela com etapas. A semelhança termina aí.

| | Pagamento | Compartilhar dados | Levar o crédito para outro banco |
|---|---|---|---|
| O que a pessoa quer | Pagar agora | Deixar um banco ler dados de outro | Trocar uma dívida cara por uma barata |
| Prazo para ela autorizar | 5 minutos | 60 minutos | Usa a autorização de dados já dada |
| Quanto dura o processo | Segundos, ou até 60 minutos com análise | Minutos para criar; depois vale pelo prazo escolhido | Dias úteis |
| Final bom | `ACSC` | Autorizado | `PORTABILITY_COMPLETED` |
| Fonte do prazo | [@pagamentos] | [@consentimentos] | [@cmn5057, art. 8º; @portabilidade] |

Li esses documentos em 29 de dezembro de 2026. A coluna do meio traz uma pegadinha: quem reaproveitar a contagem de 60 minutos dos dados na tela de pagamento vai mostrar um prazo doze vezes maior que o verdadeiro.

A coluna da direita é a mais nova. O serviço de portabilidade entrou no manual de escopo em vigor desde 3 de novembro de 2026, e começa pelo crédito pessoal sem desconto em folha [@in759, seção 8]. O caso do crédito **com** desconto em folha está em [aula:consignado].

```svg alt="Três linhas: pagamento com 5 minutos para autorizar, 40 segundos para enviar e 30 ou 60 minutos de análise; compartilhar dados com 60 minutos para autorizar; levar o crédito com 3 dias úteis para a oferta do banco, quitação no dia e 2 dias úteis para confirmar" legenda="Cada linha é um tipo de pedido, da esquerda para a direita. Em branco, o prazo de cada etapa. A análise do pagamento só ocorre com suspeita de fraude."
<svg viewBox="0 0 400 324" font-family="system-ui"><rect width="400" height="324" fill="#0f1419"/><text x="14" y="28" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Pagamento</text><rect x="12" y="38" width="120" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="72" y="61" font-size="15" text-anchor="middle" fill="#a9b7c6">autorizar</text><text x="72" y="83" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">5 min</text><rect x="140" y="38" width="120" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="61" font-size="15" text-anchor="middle" fill="#a9b7c6">enviar</text><text x="200" y="83" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">40 s</text><rect x="268" y="38" width="120" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="328" y="61" font-size="15" text-anchor="middle" fill="#a9b7c6">análise</text><text x="328" y="83" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">30 ou 60 min</text><text x="14" y="132" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Compartilhar dados</text><rect x="12" y="142" width="184" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="104" y="165" font-size="15" text-anchor="middle" fill="#a9b7c6">autorizar</text><text x="104" y="187" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">60 min</text><rect x="204" y="142" width="184" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="296" y="165" font-size="15" text-anchor="middle" fill="#a9b7c6">vale</text><text x="296" y="187" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">o que ela escolher</text><text x="14" y="236" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Levar o crédito</text><rect x="12" y="246" width="120" height="56" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="72" y="269" font-size="15" text-anchor="middle" fill="#a9b7c6">oferta do banco</text><text x="72" y="291" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">3 dias úteis</text><rect x="140" y="246" width="120" height="56" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="269" font-size="15" text-anchor="middle" fill="#a9b7c6">quitar</text><text x="200" y="291" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">no dia</text><rect x="268" y="246" width="120" height="56" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="328" y="269" font-size="15" text-anchor="middle" fill="#a9b7c6">confirmar</text><text x="328" y="291" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">2 dias úteis</text></svg>
```

## O que o Banco Central manda dizer a quem usa
Boa parte do que a primeira passada apresentou como boa prática é **obrigação**. O Manual de Experiência do Cliente no Open Finance, versão 9.0, foi divulgado em julho de 2026 e deve ser seguido por todas as instituições participantes [@in760, art. 1º]. Traduzi em requisitos de tela o que ele diz sobre situação:

| O manual pede | O que vira requisito |
|---|---|
| Retorno sobre as ações da pessoa ao longo da jornada; no erro, dizer com clareza qual foi e como proceder (3.4) | Nenhum estado sem frase. Nenhuma falha com "ocorreu um erro". |
| Linguagem simples, sem termo técnico (3.4) | `ACPD` nunca aparece na tela. |
| Ao mandar a pessoa ao banco, deixar claro que **ainda não acabou** (4.1.2, IV) | "Falta confirmar no seu banco", e não "pronto". |
| Informar o **tempo máximo** para confirmar a transação (4.1.2, IV) | A contagem dos 5 minutos é obrigatória. |
| Mostrar o comprovante quando o pagamento se efetiva (4.1.2, VIII) | Comprovante só em `ACSC`. |
| Na portabilidade, dar **data e hora** limites da contraproposta e dizer o que ocorre se a pessoa não responder (4.1.6, IV) | "Até sexta, 18h. Sem resposta, a troca continua." |
| Oferecer um ambiente em que se veem os pedidos vigentes e os pendentes (4.1.8) | Uma lista, e não só a tela do momento. |

O Pix traz mais uma camada. Os requisitos de experiência do Pix, versão 7.3, têm um capítulo para quem inicia pagamentos. Se o banco precisar de tempo extra por suspeita de fraude, **o aplicativo que iniciou** também tem de avisar a pessoa e oferecer o cancelamento. Para que isso seja possível, o banco precisa avisar o aplicativo [@requisitosux, p. 116].

Leia essa última regra como arquiteta. Ela diz que a responsabilidade pela tela não termina onde termina o seu sistema.

## Qual versão vale hoje, e como conferir amanhã
Manual envelhece. A tabela registra o que encontrei no sistema de normas do Banco Central e nos repositórios públicos em 29 de dezembro de 2026.

| Documento | Versão vigente | Norma |
|---|---|---|
| Manual de APIs | 7.0, desde 1º/7/2025 | IN BCB 615/2025 |
| Manual de Experiência do Cliente | 9.0, de 9/7/2026 (partes valem desde 1º/10/2026) | IN BCB 760/2026 |
| Manual de Escopo de Dados e Serviços | 8.0, desde 3/11/2026 | IN BCB 759/2026 |
| Manual de Monitoramento | 3.0, de 29/1/2026 | IN BCB 706/2026 |
| Requisitos de experiência do Pix | 7.3; a 7.4 vale a partir de 1º/3/2027 e a 8.0, de 1º/7/2027 | Regulamento do Pix |
| API de Pagamentos | 4.0.0 | Repositório do Open Finance |

O Manual de APIs é o mais antigo da lista. Procurei uma versão posterior e não há. A 615 aparece sem revogação, e nenhuma instrução normativa publicada depois dela e ligada às duas normas-mãe do Open Finance divulga outra. Em 30 de dezembro, abri também, uma a uma, as de número 771 a 803, a última que o sistema mostrava.

O repositório público tem um atraso que convém conhecer. Em 30 de dezembro de 2026, a última mudança nele era de 19 de dezembro de 2025. O Banco Central exigiu a versão 1.1.0 da API de portabilidade em produção a partir de 3 de novembro de 2026 [@in770, art. 1º e 2º]. No repositório, a mais nova que encontrei é a 1.0.0. Os estados que cito adiante são dela. **Quando o repositório e a norma discordam, a norma manda.** O mesmo cuidado vale para a API de Pagamentos: 4.0.0 é a mais nova **do repositório**. Peça a versão atual pelo portal do desenvolvedor.

A forma de conferir cabe em três passos. Abra a norma pelo número no buscador do Banco Central. Veja se está revogada e por qual. Procure a data de vigência no último artigo, porque ela costuma ser diferente da data da norma.

## A barra de progresso nasceu com um experimento que falhou em parte
Mostrar em que ponto está um trabalho demorado é um hábito com data. Em 1985, Brad Myers apresentou o indicador de porcentagem concluída como uma técnica de interface e fez um experimento com ele. As pessoas preferiram ter o indicador. A segunda parte do estudo tentava confirmar que elas preferem tempos de resposta constantes e que o indicador inverte essa preferência. **Os resultados não foram significativos**, e ele escreveu isso no resumo [@myers1985].

A história serve de aviso. A parte confirmada virou padrão em todos os sistemas. A que falhou quase ninguém cita. Quarenta anos depois, ainda se discute com pouca evidência **o que** uma tela de espera deve dizer, e bastante certeza de que ela deve dizer algo.

O pedido no Open Finance quebra uma premissa daquela barra. Uma porcentagem supõe que se sabe quanto trabalho falta. Aqui, o que falta está com outra empresa. Uma barra que chega a 90% e para é uma barra que inventou os 90. Por isso o desenho desta aula usa **etapas com nome** e uma **hora limite**, e nunca uma porcentagem.

## As siglas vieram de fora, e cada país escolheu as suas
`RCVD`, `ACCP` e `ACSC` são códigos da ISO 20022, uma norma internacional de mensagens financeiras. Isso ajuda sistemas de países diferentes a conversar. Não garante que os estados sejam os mesmos.

O padrão britânico de Open Banking usa a mesma família e outra seleção. Entre "verificado" e "liquidado" ele tem `ACSP`, liquidação em andamento, onde o Brasil usa `ACPD`. E tem um estado que o Brasil não usa: `ACCC`, para dizer que o dinheiro chegou à conta de **quem recebe** [@ukstatus]. O brasileiro para em `ACSC`, cujo nome fala da conta de quem paga e cuja descrição é "efetivada pela detentora ou pelo sistema de liquidação" [@pagamentos].

A diferença tem consequência na loja. Com `ACSC`, dá para dizer a quem pagou "pago". Para dizer a quem vende "o dinheiro está na sua conta", a fonte certa é o banco de quem vende. São duas afirmações, com duas fontes. Quem recebe o Pix e o que ele pode concluir está em [aula:pixreal].

## O que fica com as vizinhas
Por que uma resposta que não veio deixa dúvida, e como repetir sem pagar duas vezes, está em [aula:falhaparcial] e [aula:idem]. Como assinar e reenviar um aviso está em [aula:webhook]. Quando chamar e quando avisar está em [aula:sincassinc]. Juntar respostas de vários bancos em uma tela está em [aula:comporapi]. O que acontece dentro do banco quando ele suspeita de fraude está em [aula:fraudelinha]. Aqui o assunto é um só: o que dizer à pessoa, com que certeza e até quando.

# imagine
## O que o casaco ensina, e onde ele engana
**Onde acerta.** "A costureira recebeu, falta o zíper, volte na quinta" tem as cinco partes da definição. Estado: recebido, falta uma peça. Fonte: a costureira. Instante: agora, no balcão. Próximo passo: voltar. Prazo: quinta. Uma atendente experiente faz isso sem pensar. Um programa só faz se alguém escreveu.

**Onde engana.** No conserto, a atendente pode ir até os fundos e olhar o casaco. O aplicativo não pode. Ele pergunta à outra casa, e a outra casa pode demorar, responder com um código novo ou estar fechada. A frase honesta do aplicativo teria mais uma parte: "foi o que me disseram às 14h02".

**O que esconde.** Três coisas:

- **O casaco não anda sozinho.** O dinheiro anda. Entre a pergunta e a resposta, o estado pode ter mudado.
- **Ninguém deixa dois casacos por engano.** Quem não sabe se pagou paga de novo, e agora há dois pagamentos.
- **"Volte na quinta" cria uma obrigação.** Se na quinta não há casaco, a loja perdeu mais do que se não tivesse dito nada. O prazo mostrado na tela é uma promessa, e precisa ter dono.

# preveja
## "Já esperei tanto, falta pouco"
Faça esta previsão antes de ler a tabela. Uma pessoa pagou e espera há 5 segundos. Outra espera há 30. Para qual das duas falta menos?

O instinto aponta para a segunda, que já gastou 30 segundos da sua espera. O programa usa mil pagamentos inventados: 970 terminam entre 2 e 6 segundos, 20 levam de 10 a 40, e 10 caem em análise e levam de 5 a 30 minutos.

```python rodar
from bisect import bisect_right
from statistics import median


def mil_pagamentos():
    rapidos = [2 + 4 * i / 969 for i in range(970)]
    lentos = [10 + 30 * i / 19 for i in range(20)]
    analise = [300 + 1500 * i / 9 for i in range(10)]
    return sorted(rapidos + lentos + analise)


def abertos(t):
    return [x - t for x in tempos[bisect_right(tempos, t) :]]


def fala(s):
    return f"{s:.0f} s" if s < 90 else f"{s / 60:.0f} min"


tempos = mil_pagamentos()
print("já esperou  ainda abertos  metade acaba em mais")
for t in (0, 5, 7, 15, 30, 41):
    faltam = abertos(t)
    print(f"{t:>7} s {len(faltam):>13} {fala(median(faltam)):>15}")
```

Para quem está em 5 segundos, metade termina em mais 1 segundo. Para quem está em 30, metade termina em mais **7 minutos**. Quanto mais a pessoa esperou, mais falta.

```svg alt="Barras do tempo que falta para metade dos que ainda esperam: 4 s no início, 1 s aos 5 s, 26 s aos 7 s, 21 s aos 15 s, 7 minutos aos 30 s e 17 minutos aos 41 s" legenda="Leia de cima para baixo. A espera que falta encolhe até os 5 segundos e depois dispara."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">já esperou</text><text x="100" y="24" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">metade ainda leva mais que</text><text x="84" y="56" font-size="15" text-anchor="end" fill="#a9b7c6">0 s</text><rect x="100" y="38" width="55" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="162.94" y="57" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">4 s</text><text x="84" y="92" font-size="15" text-anchor="end" fill="#a9b7c6">5 s</text><rect x="100" y="74" width="14" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="122" y="93" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">1 s</text><text x="84" y="128" font-size="15" text-anchor="end" fill="#a9b7c6">7 s</text><rect x="100" y="110" width="110" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="218.218" y="129" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">26 s</text><text x="84" y="164" font-size="15" text-anchor="end" fill="#a9b7c6">15 s</text><rect x="100" y="146" width="104" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="211.911" y="165" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">21 s</text><text x="84" y="200" font-size="15" text-anchor="end" fill="#a9b7c6">30 s</text><rect x="100" y="182" width="192" height="26" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="300.381" y="201" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">7 min</text><text x="84" y="236" font-size="15" text-anchor="end" fill="#a9b7c6">41 s</text><rect x="100" y="218" width="219" height="26" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="326.585" y="237" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">17 min</text><text x="14" y="272" font-size="15" text-anchor="start" fill="#a9b7c6">a barra cresce em escala de dezenas</text></svg>
```

Não há mistério. Quem ainda está esperando aos 30 segundos já não pertence ao grupo dos rápidos. O tempo gasto é uma **pista** de que o caso é dos lentos.

::: teorema A espera longa denuncia o caso lento
Suponha que uma proporção $q$ dos pedidos seja lenta e o resto, rápida. Sejam $S_L(t)$ e $S_R(t)$ as chances de um pedido lento e de um rápido ainda estarem abertos no instante $t$. Se a razão $S_R(t)/S_L(t)$ diminui com $t$, a chance de o pedido ser lento, dado que ainda está aberto, só aumenta.
:::

::: demonstracao
Pela regra de Bayes,
$$ \Pr[\text{lento} \mid \text{aberto em } t] = \frac{q\,S_L(t)}{q\,S_L(t) + (1-q)\,S_R(t)} = \frac{1}{1 + \frac{1-q}{q}\cdot\frac{S_R(t)}{S_L(t)}} . $$
Quando a razão $S_R/S_L$ diminui, o denominador diminui, e a fração aumenta.
:::

A consequência para a tela é direta. **A mesma frase não serve aos 3 e aos 30 segundos.** "Quase lá" é provavelmente verdade no começo e provavelmente mentira depois. A tela precisa mudar de assunto em momentos escolhidos: aqui, perto dos 7 segundos e de novo perto dos 40.

Os momentos saem dos **seus** tempos medidos. Há também marcos oficiais. No Pix, o Banco Central espera que quem paga receba o resultado em até 6 segundos na metade dos casos e em até 10 em 99% deles [@bcbtempos, p. 11]. Passou de 10, a pessoa está em um caso raro, e merece saber.

## "Rejeitado é ruim"
O segundo palpite é traduzir por aparência. A primeira passada mostrou o "accepted" que não aceitava nada. O vizinho dele é o "rejected" que não rejeita ninguém.

Na portabilidade de crédito, `REJECTED` quer dizer que o pedido de mudança terminou sem mudança. Um dos motivos previstos é a pessoa ter **aceitado a contraproposta** do banco em que já estava [@portabilidade]. Ela conseguiu juros menores sem sair do lugar. Uma tela vermelha com "pedido rejeitado" conta a melhor notícia do mês como se fosse um fracasso.

O estado sozinho não escolhe a frase. É preciso o par **estado e motivo**. E a cor também é uma afirmação.

## "Autorizou, então pagou"
O terceiro palpite confunde duas histórias que correm juntas. O consentimento tem os seus estados e o pagamento tem os dele. O consentimento fica `CONSUMED` quando o pagamento é **criado**, e não quando é pago. Se o pagamento for recusado depois, o consentimento continua gasto [@pagamentos].

Quem mostra "autorização concluída" com um sinal verde grande deixa a pessoa fechar o aplicativo antes da hora. E quem escreve "tente novamente" depois de uma recusa precisa saber que "de novo" significa recomeçar a autorização inteira, no banco dela, com mais 5 minutos no relógio.

## "Se o aviso não chegou, nada mudou"
O último palpite é o do silêncio. O aviso por webhook se perde, atrasa, chega duas vezes. O Manual de APIs define metas de tempo e de disponibilidade para quase todas as interfaces e **deixa as de webhook de fora** das duas [@in615, seções 5.3 e 5.4]. O aviso é uma cortesia veloz. A garantia continua sendo a pergunta.

# rodar
## Uma frase para cada trecho da espera
A previsão mostrou que a chance de estar tudo bem cai com o tempo. Dá para transformar isso em um roteiro. O do Vizinhança tem cinco trechos, e cada um troca a frase, a ação e o ritmo das perguntas.

| Trecho | O que a pessoa lê | O que pode fazer | Por que muda aqui |
|---|---|---|---|
| 0 a 2 s | (só o botão desabilitado) | Nada | Uma frase que pisca atrapalha |
| 2 a 10 s | "Enviando pelo seu banco" | Esperar | Onde quase todos terminam |
| 10 a 40 s | "Está demorando mais que o normal. Não pague de novo" | Sair e ser avisada | Passou do que o Pix espera em 99% dos casos |
| depois de 40 s, sem análise | "Ainda sem resposta do seu banco. Consultamos às 14h02" | Ver no extrato, pedir ajuda | O limite de liquidação do Pix é de 40 segundos |
| em `PDNG` | "Seu banco está analisando. Resposta até as 14h32" | **Cancelar** | Prazo de análise da norma |

O quarto trecho é o mais delicado. Pela regra do Pix, uma ordem comum que não se liquida em 40 segundos é rejeitada [@bcbtempos, p. 3]. A tentação é escrever "não foi pago". O aplicativo não sabe disso. Sabe que o prazo passou e que ninguém lhe contou o fim. Depois do prazo, a chance de recusa é alta, e a frase certa ainda é "sem resposta", com a hora.

## O prazo da análise muda às 20 horas
Quando o banco suspeita de fraude, tem até 30 minutos para decidir das 8h às 20h em dias úteis. Nos outros horários e dias, tem 60 [@bcbtempos, p. 5]. Quem escreve "até 30 minutos" fixo mente toda noite e todo domingo.

```python rodar
from datetime import datetime, timedelta


def limite(pedido, feriados=()):
    util = pedido.weekday() < 5 and pedido.date() not in feriados
    dia = 8 <= pedido.hour < 20
    return 30 if util and dia else 60


def frase(pedido, feriados=()):
    m = limite(pedido, feriados)
    ate = pedido + timedelta(minutes=m)
    return f"até as {ate:%Hh%M} ({m} min)"


natal = datetime(2026, 12, 25).date()
for texto in ("2026-12-23 19:59", "2026-12-23 20:00", "2026-12-25 10:00", "2026-12-26 10:00"):
    p = datetime.fromisoformat(texto)
    print(texto, "->", frase(p, (natal,)))
```

Dois detalhes de quem vai pôr isso em produção. O feriado vem de um calendário que alguém mantém: o programa trata o Natal como sexta comum se ninguém avisar. E o relógio da norma começa quando o banco recebe a confirmação do pagamento, e não quando o estado virou `PDNG` [@bcbtempos, p. 5]. Se o aplicativo contar a partir da última mudança de estado, vai prometer tempo a mais. Conte a partir da criação do pagamento, e o erro fica do lado seguro.

O texto da norma diz "das 8h às 20h" e não esclarece o minuto exato das 20h. O programa escolheu 60. Nessas bordas, mostre o prazo maior: quem recebe a resposta antes não reclama.

As transferências inteligentes, de uma conta para outra da mesma pessoa, ficam fora desse prazo ampliado [@bcbtempos, p. 5]. Nelas, uma tela que promete "análise em até 30 minutos" descreve algo que a norma não prevê.

## Perguntar cada vez mais devagar custa um atraso conhecido
O aviso não chegou. De quanto em quanto tempo perguntar? O programa compara duas regras: de segundo em segundo, e com intervalos que crescem 50% a cada vez, até o máximo de um minuto.

```python rodar
def fixo(passo):
    t = passo
    while True:
        yield t
        t += passo


def cresce(primeiro, razao, teto):
    t = passo = primeiro
    while True:
        yield t
        passo = min(passo * razao, teto)
        t += passo


def descobrir(momentos, fim):
    for n, t in enumerate(momentos, 1):
        if t >= fim:
            return n, t - fim


for fim in (4, 38, 1700):
    a = descobrir(fixo(1), fim)
    b = descobrir(cresce(1, 1.5, 60), fim)
    print(
        f"desfecho aos {fim} s:"
        f" fixo {a[0]} perguntas, atraso {a[1]:.0f} s;"
        f" crescente {b[0]}, atraso {b[1]:.0f} s"
    )
```

Para um pagamento que se resolve em 4 segundos, tanto faz. Para um que passa 28 minutos em análise, a primeira regra faz 1.700 perguntas e a segunda faz 37. O preço são 31 segundos de atraso na notícia, depois de 28 minutos de espera.

```svg alt="Em cima, 38 traços iguais, um por segundo. Embaixo, oito pontos cada vez mais afastados; o fim acontece aos 38 segundos e a última pergunta, aos 49" legenda="Cada traço ou ponto é uma pergunta ao banco. A distância entre a linha verde e o último ponto é o atraso."
<svg viewBox="0 0 400 210" font-family="system-ui"><rect width="400" height="210" fill="#0f1419"/><text x="24" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">de segundo em segundo: 38 perguntas</text><path d="M31 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M38 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M45 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M52 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M59 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M66 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M73 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M80 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M87 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M94 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M101 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M108 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M115 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M122 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M129 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M136 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M143 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M150 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M157 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M164 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M171 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M178 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M185 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M192 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M199 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M206 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M213 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M220 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M227 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M234 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M241 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M248 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M255 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M262 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M269 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M276 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M283 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M290 40V62" stroke="#6aaeff" stroke-width="3"/><text x="24" y="100" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">intervalos que crescem: 8 perguntas</text><circle cx="31" cy="126" r="7" fill="#facc15"/><circle cx="42" cy="126" r="7" fill="#facc15"/><circle cx="57" cy="126" r="7" fill="#facc15"/><circle cx="81" cy="126" r="7" fill="#facc15"/><circle cx="116" cy="126" r="7" fill="#facc15"/><circle cx="169" cy="126" r="7" fill="#facc15"/><circle cx="249" cy="126" r="7" fill="#facc15"/><circle cx="369" cy="126" r="7" fill="#facc15"/><path d="M24 126H374" stroke="#a9b7c6" stroke-width="1.5"/><path d="M290 110V152" stroke="#34d399" stroke-width="3"/><text x="290" y="172" font-size="15" text-anchor="middle" fill="#34d399">fim: 38 s</text><text x="388" y="196" font-size="15" text-anchor="end" fill="#facc15">soube aos 49 s</text><path d="M369 136V180" stroke="#facc15" stroke-width="2" stroke-dasharray="4 4"/></svg>
```

::: teorema O atraso é proporcional ao que já se esperou
Se a primeira pergunta é feita em $d$ e cada intervalo é $r$ vezes o anterior, com $r > 1$, então um desfecho em $T \ge d$ é descoberto com atraso menor que $(r-1)T + d$, e o número de perguntas é $\lceil \log_r(1 + (r-1)T/d) \rceil$.
:::

::: demonstracao
A $k$-ésima pergunta acontece em $t_k = d(1 + r + \dots + r^{k-1}) = d(r^k - 1)/(r-1)$. A primeira que alcança $T$ é a menor $k$ com $r^k \ge 1 + (r-1)T/d$, o que dá a contagem. O desfecho ocorreu depois de $t_{k-1}$, então o atraso é menor que $t_k - t_{k-1} = d\,r^{k-1}$. Da fórmula de $t_{k-1}$, $d\,r^{k-1} = (r-1)t_{k-1} + d < (r-1)T + d$.
:::

Com $r = 1{,}5$, o atraso é no máximo metade do tempo esperado, mais a primeira espera. É uma troca que se explica a qualquer pessoa: "quem esperou dez minutos pode esperar mais um". O teto de um minuto limita o pior caso.

Por que não perguntar sempre? O manual pede que cada instituição aguente pelo menos 300 chamadas por segundo, somando todas as que a consultam [@in615, seção 5.1.2]. Trezentas telas abertas perguntando de segundo em segundo ocupariam sozinhas esse mínimo. O que passa da capacidade recebe o código 529, "sobrecarregado". O 429, que acusa **quem** pergunta demais, é para as interfaces com cota por origem, e as de serviço, como a de pagamento, não têm essa cota [@in615, seções 5.1.1 e 5.1.2]. O excesso de um aplicativo, portanto, derruba respostas de todos os outros.

O aplicativo pode ainda parar de perguntar quando ninguém olha. Se a pessoa saiu, o servidor pergunta em ritmo lento e envia uma notificação no fim. A tela só acelera quando alguém volta a ela.

## Um pagamento inteiro, do toque ao fim
Junte as peças em uma história inventada. É sábado, 26 de dezembro de 2026. Tomé compra um fogão usado por R\$ 620 no Vizinhança.

| Hora | O que aconteceu nos sistemas | O que Tomé leu |
|---|---|---|
| 14:02:00 | Consentimento criado | "Confirme no seu banco até 14h07" |
| 14:03:10 | Ele autoriza; o banco devolve a jornada ao aplicativo | "Autorizado. Ainda falta enviar" |
| 14:03:12 | Pagamento criado, `RCVD` | "Seu banco recebeu o pedido às 14h03" |
| 14:03:15 | O banco suspeita e retém, `PDNG`. O aviso se perde | "Enviando pelo seu banco" |
| 14:03:25 | A quinta pergunta descobre o `PDNG` | "Seu banco está analisando. Resposta até 15h03. Cancelar" |
| 14:20 | Ele guarda o celular | Nada muda |
| 14:41:30 | O banco libera, envia, e o Pix se liquida: `ACSC`. O aviso chega | Notificação: "Seu pagamento foi atualizado" |
| 14:41:31 | O servidor consulta e confirma | "Pago às 14h41. Ver comprovante" |

Quatro decisões da tabela merecem um segundo olhar. O prazo da análise é 15h03, e não 14h33, porque é sábado. Ele conta desde as 14:03, quando o banco recebeu a ordem, e não desde a descoberta. Os dez segundos entre `PDNG` e a frase certa são o preço do aviso perdido. E a vendedora do fogão, em outra tela, leu "aguarde" durante 38 minutos e "pode entregar" às 14h41, sem saber que houve análise.

Escreva uma história dessas para cada caminho do seu sistema. É o roteiro de teste, a pauta da conversa com o atendimento e a melhor revisão de frases que existe.

## Uma resposta lenta é normal, e não merece um susto
O Manual de APIs classifica as interfaces de serviços, entre elas a de pagamento, como de alta frequência. Para essas, 95% das respostas de cada dia devem chegar em até 1,5 segundo [@in615, seções 5 e 5.3]. Leia o outro lado da frase: um banco que cumpre a meta pode demorar mais que isso em 5% das vezes.

O roteiro de perguntas crescentes faz oito consultas em 49 segundos. Se cada uma tem 5% de chance de ser lenta, e uma não influencia a outra, a chance de **alguma** ser lenta é $1 - 0{,}95^8 = 34\%$. Uma em cada três pessoas que esperam vai cruzar com uma resposta lenta de um banco saudável. Na vida real as lentidões andam juntas, e o número muda. A lição fica.

Por isso, uma consulta que falha não muda a frase. Ela só deixa de atualizar a hora. A tela continua dizendo "enviado; última resposta às 14h02", o que é verdade. A frase muda quando **o tempo desde a última resposta boa** passa de um limite, como três intervalos seguidos. O manual fixa ainda em 15 segundos o tempo máximo de espera por uma resposta, para quem pergunta e para quem responde [@in615, seção 5.5]. Esperar mais que isso não traz nada.

Quem mostra um erro vermelho a cada consulta perdida ensina a pessoa a ignorar o vermelho. No dia do `RJCT`, ela não vai olhar.

## Quando três pessoas precisam aprovar
Nem toda conta tem uma dona só. Em uma empresa ou associação, o pagamento pode exigir duas ou três assinaturas. O consentimento ganha um estado próprio, `PARTIALLY_ACCEPTED`: alguém aprovou e falta gente [@pagamentos].

O relógio também muda. Os 5 minutos valem para a **primeira** aprovação. As outras têm até as 23h59 do dia do pedido, no horário de Brasília, quando o pagamento é imediato. Quando é agendado, até a véspera da primeira data [@pagamentos].

Imagine a Associação de Moradores do Morro Verde, fictícia. Irene pede o pagamento do eletricista às 9h e aprova. Faltam Caio e Dona Zefa. Três pessoas olham três telas, e cada uma precisa de uma frase:

| Quem olha | O que precisa saber | Frase |
|---|---|---|
| Irene, que pediu | Quem falta e até quando | "Falta 1 de 3 aprovações. Vence hoje às 23h59" |
| Dona Zefa, que falta | Que depende dela, e o que está aprovando | "Irene pediu R\$ 480 para Eletro Sol. Aprove ou recuse até 23h59" |
| O eletricista | Se pode começar | "Pagamento ainda não confirmado" |

O manual manda avisar os aprovadores em tempo de agir, e pede regras para o caso de um deles recusar, com aviso aos demais [@in760, seção 4.1.7]. O erro frequente é avisar só quem pediu. Irene fica olhando uma tela parada, e Dona Zefa nem sabe que existe um pedido.

Há uma questão delicada na primeira linha. Dizer **quem** falta ajuda a resolver e expõe a pessoa: "Dona Zefa ainda não aprovou" pode virar cobrança no grupo da associação. O nome cabe na tela de quem também é aprovador. Para o eletricista, nunca.

Repare que a tentativa de pagar antes da hora não estraga nada. A especificação prevê um erro próprio para isso, e diz que ele não gasta nem invalida o consentimento [@pagamentos]. O aplicativo pode, então, traduzir esse erro como "ainda falta aprovação", e não como falha.

## A contagem regressiva não pode confiar no relógio do celular
O consentimento vence em 5 minutos. A tela mostra "faltam 4:12". De onde sai esse número?

```python rodar
def resta_errado(vence, celular):
    return vence - celular


def resta_certo(vence, servidor, andou):
    return vence - servidor - andou


servidor = 1000
vence = servidor + 300
celular = servidor + 200
print("relógio adiantado, conta direta:", resta_errado(vence, celular), "s")
print("com a hora da resposta:         ", resta_certo(vence, servidor, 0), "s")
print("quarenta segundos depois:       ", resta_certo(vence, servidor, 40), "s")
```

O celular desta conta está 200 segundos adiantado. Isso acontece com relógio acertado à mão, com bateria trocada, com fuso errado. Subtrair a hora do celular da hora de vencimento mostra 100 segundos em vez de 300. A pessoa corre, erra a senha e desiste.

A conta certa usa duas coisas que o celular sabe fazer bem: ler a hora **que o servidor escreveu na resposta** e medir quanto tempo **passou** desde então. Medir duração não exige hora certa. Pela especificação, a resposta traz o momento em que o consentimento expira [@pagamentos]. A hora do servidor vem no cabeçalho da mesma resposta.

Falta uma margem. A resposta levou algum tempo para chegar, e a pessoa ainda vai gastar alguns segundos entre o último toque e a chegada do pedido ao banco. Mostre um pouco menos do que resta, e troque o botão por "recomeçar" alguns segundos antes do fim. E lembre o que a primeira passada disse: quem decide se venceu é o banco.

# linhas
## As linhas de estado: avisos chegam fora de ordem, e a tela não pode andar para trás
A história da previsão é uma lista em ordem. Na rede, a ordem se perde. A consulta feita aos 9 segundos pode responder depois do aviso enviado aos 10. O programa que grava "o último que chegou" mostra "pago" e, um instante depois, "enviado, esperando".

```python rodar
from itertools import permutations

POSTO = {"RCVD": 0, "SCHD": 1, "PDNG": 2, "ACCP": 3, "ACPD": 4}
FINAL = {"ACSC", "RJCT", "CANC"}


def junta(a, b):
    if a == b:
        return a
    if a in FINAL and b in FINAL:
        return "CONFLITO"
    if "CONFLITO" in (a, b):
        return "CONFLITO"
    if a in FINAL or b in FINAL:
        return a if a in FINAL else b
    return max(a, b, key=POSTO.get)


def tela(chegadas):
    estado = "RCVD"
    for novo in chegadas:
        estado = junta(estado, novo)
    return estado


def todas(avisos):
    return {tela(o) for o in permutations(avisos)}


print("sobrescrever:", ["ACSC", "ACPD"][-1])
print("juntar:      ", tela(["ACSC", "ACPD"]))
avisos = ["RCVD", "PDNG", "ACCP", "ACPD", "ACSC", "ACPD"]
print("720 ordens:  ", todas(avisos))
print("dois finais: ", todas(["ACCP", "ACSC", "RJCT"]))
```

A primeira linha da saída é o defeito: sobrescrever faz o pago voltar a pendente. A função `junta` troca a pergunta. Em vez de "o que chegou por último?", pergunta "qual dos dois sabe mais?". Com ela, as 720 ordens possíveis de seis avisos terminam na mesma tela.

```svg alt="Estados empilhados de RCVD a ACPD; acima deles, lado a lado, RJCT, ACSC e CANC; no topo, conflito" legenda="A tela só anda para cima. Dois finais diferentes se encontram no conflito, e uma pessoa é chamada."
<svg viewBox="0 0 400 344" font-family="system-ui"><rect width="400" height="344" fill="#0f1419"/><path d="M200 286L200 300" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 242L200 256" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 198L200 212" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 154L200 168" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 124L70 98" stroke="#fb8b8b" stroke-width="2.5"/><path d="M70 66L200 44" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 124L200 98" stroke="#34d399" stroke-width="2.5"/><path d="M200 66L200 44" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 124L330 98" stroke="#6aaeff" stroke-width="2.5"/><path d="M330 66L200 44" stroke="#a9b7c6" stroke-width="2.5"/><rect x="150" y="300" width="100" height="32" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="322" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">RCVD</text><rect x="150" y="256" width="100" height="32" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="278" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">SCHD</text><rect x="150" y="212" width="100" height="32" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="234" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">PDNG</text><rect x="150" y="168" width="100" height="32" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="190" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">ACCP</text><rect x="150" y="124" width="100" height="32" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="146" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">ACPD</text><rect x="20" y="66" width="100" height="32" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="70" y="88" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">RJCT</text><rect x="150" y="66" width="100" height="32" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="88" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">ACSC</text><rect x="280" y="66" width="100" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="330" y="88" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">CANC</text><rect x="130" y="12" width="140" height="32" rx="8" fill="#17202c" stroke="#e6edf3" stroke-width="2.5" stroke-dasharray="6 4"/><text x="200" y="34" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">CONFLITO</text><text x="330" y="190" font-size="15" text-anchor="middle" fill="#a9b7c6">sabe mais</text><path d="M330 296V208" stroke="#a9b7c6" stroke-width="2.5"/><path d="M330 200l-7 12h14z" fill="#a9b7c6"/><text x="330" y="318" font-size="15" text-anchor="middle" fill="#a9b7c6">sabe menos</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M200 316V82"/></circle></svg>
```

::: teorema Juntar não depende da ordem nem da repetição
Ponha os estados em uma ordem parcial: `RCVD` < `SCHD` < `PDNG` < `ACCP` < `ACPD`, todos abaixo de cada final, os três finais sem relação entre si, e `CONFLITO` acima de tudo. Se `junta(a, b)` devolve o menor estado que está acima dos dois, então o resultado de juntar qualquer lista de avisos é o mesmo em qualquer ordem e com qualquer repetição.
:::

::: demonstracao
Todo par de estados tem um menor estado acima dos dois: entre os não finais, o maior deles; entre um não final e um final, o final; entre dois finais diferentes, `CONFLITO`. O menor limite superior é comutativo, associativo e idempotente ($a$ junto de $a$ é $a$), porque a definição só fala do **conjunto** dos elementos. Juntar uma lista dá o menor estado acima de todos os que aparecem nela. Ordem e repetição não mudam esse conjunto.
:::

A mesma construção está por trás de tipos de dados que convergem sem coordenação, tema de [aula:crdt]. O que ela dá aqui é uma tela que só ganha informação.

Três cuidados separam o teorema da vida real:

- **A ordem é escolha da aula.** A especificação lista os estados e o que cada um significa. Não publica, no trecho que li, um diagrama com todas as passagens permitidas. Confira com registros reais antes de adotar. Se um pagamento agendado puder voltar de análise para agendado, o desenho precisa mudar.
- **`CONFLITO` é um alarme, e não uma tela.** Dois finais diferentes para o mesmo pagamento significam defeito em alguém. A pessoa lê "estamos conferindo com o seu banco", e uma pessoa da equipe é chamada.
- **Um código desconhecido fica fora da ordem.** Guarde-o, mostre "em andamento" e avise. Não o encaixe por palpite.

Note `SCHD`, que a primeira passada deixou de fora. É o pagamento **agendado com sucesso**. Ele pode ficar semanas nesse estado, e pode ser cancelado até 23h59 do dia anterior à data marcada [@pagamentos]. Um agendado parado não é um atraso. Uma tela que mostra uma roda girando para um Pix do mês que vem assusta à toa.

## A linha do `ACSC`: quando uma frase pode ser definitiva
`finais = ["ACSC", "RJCT", "CANC"]` decide mais do que o laço. Decide quais frases podem ser ditas sem ressalva.

::: teorema Só um estado final sustenta uma frase definitiva
Chame de definitiva a frase que nenhum aviso futuro pode desmentir. Se de um estado $s$ ainda se pode chegar a dois finais diferentes, nenhuma frase sobre o desfecho, dita em $s$, é definitiva.
:::

::: demonstracao
Suponha que a frase dita em $s$ afirme o final $x$. Existe uma continuação que termina em $y \neq x$, e nela a frase é desmentida. Se a frase não afirma final nenhum, ela não é sobre o desfecho.
:::

De `ACPD` se chega a `ACSC` e a `RJCT`. Então "pago" em `ACPD` é uma aposta, mesmo quando se ganha em 99 de cada 100 vezes. A loja pode fazer a aposta, e entregar o café antes da confirmação. É uma decisão de negócio, com custo e dono. O que ela não pode é escrever "pago" no recibo de quem comprou.

E depois de `ACSC`, ainda há história: uma devolução, uma contestação. Elas não desmentem "foi pago". São fatos novos, com linha própria na tela.

## A linha que não existe: o aviso não diz o que mudou
Quem lê a documentação do webhook com pressa imagina que o aviso traz o estado novo. Não traz. O corpo da mensagem tem um campo obrigatório: a hora do evento. O endereço diz qual pagamento mudou [@webhook]. A convenção explica o motivo: o aviso informa que **algo** mudou, e quem recebe deve consultar para saber o quê [@convencao].

Isso muda o desenho de três maneiras.

1. **O aviso é um convite a perguntar.** Ele adianta a próxima pergunta do roteiro. Não alimenta a tela.
2. **Avisos repetidos são inofensivos.** Dez avisos geram, no máximo, uma consulta por vez.
3. **Um aviso falso não consegue dizer "pago".** O estado vem de uma conexão que o aplicativo abriu com o banco. É uma proteção que se perde quando alguém "otimiza" e passa a confiar no corpo do aviso.

A hora do evento tem um uso próprio: medir quanto a notícia demorou. A diferença entre ela e o instante em que a tela mudou é o atraso que a pessoa sentiu.

## O banco deve essa notícia ao aplicativo
Se o aplicativo depende do banco para saber, o que obriga o banco a contar? A resolução que criou o Open Finance responde. Quem guarda a conta deve informar a quem iniciou, em tempo útil, que o pedido se efetivou ou **por que não foi possível**. Os motivos devem ser padronizados pela convenção entre os participantes. E cada impossibilidade precisa ficar documentada, com motivo e evidência [@resconj1, art. 26].

Três consequências práticas.

A primeira: um motivo que chega vazio é um caso a abrir com o outro lado, e não um detalhe. A mesma resolução exige que cada instituição ofereça às outras um canal de suporte técnico para isso [@resconj1, art. 30].

A segunda: o aplicativo não pode empurrar a culpa. Cada participante responde pela confiabilidade e pela disponibilidade no compartilhamento em que está envolvido [@resconj1, art. 31]. A frase "o problema é do seu banco" pode ser verdadeira e ainda deixar a pessoa sem saída. Diga de quem é a próxima ação e ofereça a sua ajuda para chegar até lá.

A terceira: guarde o que lhe contaram. Para cada pagamento, a lista dos estados recebidos, com a hora do evento, a hora em que você soube e o identificador da conversa entre os sistemas. Quando a pessoa ligar perguntando, o atendimento lê a história em vez de repetir a tela.

## A linha do `RJCT`: dezessete motivos, cinco coisas a fazer
A frase da primeira passada para a recusa é a mesma em todos os casos. A API oferece mais. Ela tem 17 códigos de motivo para um pagamento recusado [@pagamentos]. Dezessete frases seriam demais. O que organiza é a pergunta de quem lê: **quem resolve isto?**

| Quem resolve | Motivos que caem aqui | O que a tela diz |
|---|---|---|
| A pessoa, agora | Saldo insuficiente; valor acima do limite; contas iguais | O que houve e a ação: "Escolha outra conta ou ajuste o limite no seu banco" |
| Quem cobra | Cobrança inválida ou vencida; valor diferente do código | "Peça um novo código a quem está cobrando" |
| O aplicativo | Pagamento diferente do autorizado; detalhe inválido | "O erro foi nosso. Já estamos vendo" |
| Ninguém aqui; espere | As falhas de infraestrutura, de cinco origens; o código genérico antigo; a falha ao agendar | "O sistema está fora do ar. Nada foi pago" |
| O banco da pessoa | Recusado pelo banco ou pelo sistema de liquidação; não informado | "Seu banco não autorizou. Só ele pode dizer o motivo" |

A soma: três, dois, dois, sete e três. Dezessete.

A terceira linha é a que menos se vê em aplicativos. Quando a culpa é da casa, a tela costuma dizer "tente novamente", e a pessoa repete um defeito. O número dessa linha no painel mede a qualidade do seu próprio código.

A tabela é interpretação da aula. Leve-a a quem atende ao público, com dez casos reais, e corrija.

## A tabela de frases é um contrato, e contrato se testa
A tabela da primeira passada tem sete frases. A API tem oito estados. Ninguém percebeu, porque programa nenhum comparou as duas listas. Este compara.

```python rodar
da_api = {"RCVD", "CANC", "ACCP", "ACPD", "RJCT", "ACSC", "PDNG", "SCHD"}
frases = {
    "RCVD": "Seu banco recebeu o pedido",
    "PDNG": "Seu banco está analisando",
    "ACCP": "Conferido, falta enviar",
    "ACPD": "Enviado, falta a confirmação",
    "ACSC": "Pago",
    "RJCT": "Não foi pago",
    "CANC": "Você cancelou",
}
proibidas = {"ACCP": ["pago"], "ACPD": ["pago"], "PDNG": ["pago", "fraude"]}

print("sem frase:", sorted(da_api - set(frases)))
print("frase sobrando:", sorted(set(frases) - da_api))
for estado, palavras in proibidas.items():
    ditas = [p for p in palavras if p in frases[estado].lower()]
    print(estado, "diz o que não pode:", ditas or "nada")
```

A primeira linha acha o `SCHD` esquecido. As últimas conferem outra coisa: se a frase de um estado intermediário usa uma palavra que só cabe no final, ou acusa alguém de fraude. É um teste pobre, por palavra, e pega o erro mais comum: a revisão de texto que "melhora" a frase do `ACPD` para "pagamento realizado".

Rode-o em dois momentos. Quando alguém muda uma frase. E quando sai uma versão nova da especificação, com a lista de estados lida do próprio arquivo publicado. Um estado novo passa a reprovar o teste na mesa da equipe, e não na tela de quem está pagando.

O teste não sabe se a frase é **entendida**. Para isso, só gente, como na pesquisa sugerida em "Agora você".

## O motivo que se perde no caminho
Olhe de novo o último grupo. A especificação manda informar **suspeita de fraude** com o código `NAO_INFORMADO`, junto de outras validações que não têm código próprio [@pagamentos]. O aplicativo recebe "não informado" e não tem como saber se houve suspeita, defeito ou outra coisa.

Há uma razão defensável: contar a um terceiro que o banco suspeita daquele pagamento expõe a pessoa e pode ajudar quem frauda. E há um custo. O manual pede mensagens claras e específicas sobre o problema [@in760, seção 3.4]. O aplicativo não consegue ser específico sobre o que não lhe contaram.

A saída honesta é dizer **onde** está a resposta: "Seu banco não autorizou e não nos informou o motivo. Fale com ele por este número." Duas frases que parecem melhores são piores. "Pagamento suspeito" acusa sem saber. "Erro desconhecido" faz a pessoa tentar mais três vezes, e três tentativas seguidas parecem ainda mais estranhas ao banco.

## O que a tela de quem vende não pode saber
O mesmo pagamento aparece em duas telas, a de quem paga e a de quem recebe. A segunda deve saber menos.

No Pix Automático pelo Open Finance, o manual proíbe contar a quem recebe que faltou saldo ou limite. A mensagem para ele precisa ser genérica, e a pessoa é orientada a procurar o próprio banco [@in760, seção 4.1.4.4]. O valor máximo que ela autorizou também não pode ser mostrado a quem recebe [@in760, seção 4.1.4.2].

A regra é daquele produto. O motivo serve para todos: "sem saldo" é uma informação sobre a vida de alguém. A síndica do prédio não precisa dela para saber que o pagamento não veio. No desenho, isso significa **duas traduções** do mesmo estado, feitas no servidor. Esconder no aplicativo de quem vende um campo que o servidor mandou não protege ninguém.

## Uma autorização, muitos pagamentos
No Pix Automático, a pessoa autoriza uma vez e paga todo mês. Agora há **dois** objetos com vida própria, e a tela que mostra um só confunde.

A autorização pode estar ativa e a cobrança de março, recusada. A cobrança de abril pode estar agendada e a autorização, revogada ontem. Se a tela diz "Academia: ativo", a pessoa conclui que março foi pago.

O manual trata os dois separadamente. As notificações sobre a **autorização** são obrigatórias para quem iniciou, e a pessoa não pode desligá-las. As notificações sobre cada **pagamento** são opcionais ali, porque a obrigação de avisar está com o banco, que as liga por padrão [@in760, seção 4.1.4.4]. Há também um caso no meio: o primeiro pagamento, avulso, falha e a autorização pode continuar ou não. A tela precisa dizer qual dos dois aconteceu [@in760, seção 4.1.4.2, VI].

O desenho que funciona tem um cabeçalho e uma lista. No cabeçalho, a autorização: ativa, até quando, valor máximo, botão de revogar. Na lista, cada cobrança com o seu estado e a sua data. Nunca um estado só para o conjunto.

## Cancelar, revogar e desistir têm relógios próprios
Três verbos aparecem no mesmo botão vermelho.

| Verbo | O que atinge | Até quando | O que dizer antes |
|---|---|---|---|
| **Cancelar** um pagamento | Um pagamento em análise ou agendado | Agendado: até 23h59 da véspera [@pagamentos] | Que o pagamento não será feito |
| **Revogar** um consentimento | A autorização inteira | A qualquer momento. Efeito em até um dia no pagamento, imediato nos dados [@resconj1, art. 15] | Que não dá para desfazer, e o que deixa de acontecer |
| **Desistir** da portabilidade | O pedido de troca | Antes de o banco atual mandar os dados para a quitação [@in760, seção 4.1.6, V] | Que o crédito continua como está |

O "até um dia" do meio pede cuidado. Alguém revoga às 23h e tem uma cobrança às 8h. A tela que diz "autorização cancelada" promete mais do que a norma garante. "Pedido de cancelamento feito às 23h02. Vale em até um dia; confira a cobrança de amanhã" é mais longa e verdadeira.

O manual exige ainda uma confirmação que explique as consequências antes de revogar [@in760, seção 4.1.8]. E proíbe obstáculos: telas desnecessárias, linguagem que gere insegurança, ofertas no meio do caminho [@in760, seção 2]. As duas regras se encontram em um ponto fino. Explicar a consequência uma vez é cuidado. Perguntar "tem certeza?" três vezes é obstáculo.

## A idade do estado avisa antes da reclamação
A pessoa sente a espera dela. A equipe precisa ver a espera de todos. Um painel que mostra quantos pagamentos estão em cada estado engana, porque um número estável pode esconder gente presa.

```python rodar
LIMITE = {"RCVD": 10, "PDNG": 60 * 60, "ACPD": 40}


def painel(parados):
    for estado, limite in LIMITE.items():
        idades = [s for e, s in parados if e == estado]
        fora = sum(s > limite for s in idades)
        velho = max(idades, default=0)
        print(f"{estado}: {len(idades)} abertos, o mais velho há {velho} s, {fora} fora do prazo")


print("10h00")
painel([("RCVD", 2)] * 90 + [("ACPD", 5)] * 200 + [("PDNG", 900)] * 8)
print("10h05")
painel([("RCVD", 2)] * 90 + [("ACPD", 5)] * 185 + [("ACPD", 290)] * 15 + [("PDNG", 1200)] * 8)
```

Às 10h e às 10h05, há 200 pagamentos em `ACPD`. O contador não mexeu. O mais velho passou de 5 para 290 segundos, e 15 estão fora do prazo. A **idade** conta o que a quantidade esconde.

Três regras fazem esse painel servir para agir:

- O limite de cada estado vem da ficha de frases. Se a tela prometeu 40 segundos, o alarme toca aos 40.
- O alarme tem uma ação: consultar de novo, abrir caso com o banco, trocar a frase de quem espera.
- A mudança de frase é automática. Quem está preso lê "sem resposta desde 14h02" sem que ninguém da equipe precise apertar um botão.

Separe também por banco. Quinze presos espalhados são azar. Quinze presos no mesmo banco são uma pane dele, e as próximas pessoas a escolher aquele banco merecem saber antes de tentar. O manual permite deixar um banco indisponível para escolha, em caráter excepcional, enquanto há um chamado aberto sobre um erro que impede a jornada, com aviso claro a quem usa [@in760, seção 4.1.2, II]. A relação entre fila, idade e chegada está em [aula:falhaparcial].

## Vincular a conta também é um pedido, e termina no celular
Há uma quarta jornada, que fica entre as outras. Para pagar sem ser levada ao aplicativo do banco a cada vez, a pessoa **vincula** a conta uma única vez. O prazo padrão é de cinco anos, e ela pode reduzir, aumentar ou deixar sem prazo [@in760, seção 4.1.3.1].

O vínculo tem um passo que as outras jornadas não têm. Depois de confirmar no banco e voltar, a pessoa ainda precisa validar, com a digital ou a senha do aparelho, a criação de uma chave de segurança [@in760, seção 4.1.3.1, VIII]. Quem fecha o aplicativo ao ver "confirmado pelo banco" deixa o vínculo pela metade. Semanas depois, tenta pagar e não encontra a conta na lista.

A frase do meio precisa carregar o que falta: "Seu banco confirmou. Falta um toque neste celular para terminar." E o vínculo vale **naquele aparelho** [@in760, seção 4.1.3.2, III]. Celular novo pede vínculo novo, e a tela que mostra a lista vazia deve dizer isso, em vez de parecer que a conta sumiu.

Repare no padrão que se repete nas quatro jornadas: o momento mais perigoso é logo depois de uma confirmação parcial. A pessoa sente que terminou. A tela é a única que sabe que não.

## A portabilidade se conta em dias úteis, e o calendário é parte do estado
Aqui o relógio muda de escala. Depois que a pessoa aceita a proposta de um novo banco, o pedido chega ao banco atual. Pela norma, esse banco tem até **três dias úteis**, quando a troca corre pelo Open Finance, para mandar os dados da quitação; por outros sistemas, cinco [@cmn5057, art. 8º]. Nesse intervalo ele pode fazer uma contraproposta.

Os estados da API contam essa história [@portabilidade]:

1. `RECEIVED`: recebido. Os três dias começam no **dia útil seguinte**.
2. `PENDING`: em fase de contraproposta. A bola está com o banco atual e com a pessoa.
3. `ACCEPTED_SETTLEMENT_IN_PROGRESS`: a pessoa ficou com a proposta nova. O novo banco paga a dívida antiga no mesmo dia.
4. `ACCEPTED_SETTLEMENT_COMPLETED`: pago. O banco antigo tem dois dias úteis para confirmar.
5. `PORTABILITY_COMPLETED`: concluído.

Há ainda `PAYMENT_ISSUE`, quando o valor não bateu e precisa de ajuste, além de `CANCELLED` e do `REJECTED` que já vimos.

Peça a alguém para calcular a data. O pedido entra na quinta, 24 de dezembro de 2026. Sexta é Natal. O primeiro dia útil é segunda, 28, e o terceiro é quarta, 30. A tela que diz "em até 3 dias" faz a pessoa olhar o aplicativo no domingo e concluir que algo deu errado. A tela que diz "até quarta, 30 de dezembro" não gera ligação nenhuma.

Se a quinta fosse dia 31, a sexta seria feriado, e a conta andaria outra vez. **Prazo em dia útil se mostra como data.** A conta é do programa, e nunca de quem espera.

# quebre
## "Tente novamente" parece ajuda e pode ser um segundo pagamento
A frase mais comum das telas de erro tem três sentidos, e dois deles são perigosos.

- **Consultar de novo** é seguro. Só pergunta.
- **Reenviar o mesmo pagamento**, com a mesma chave de idempotência, é seguro se o banco reconhecer a chave.
- **Fazer outro pagamento** pode cobrar duas vezes.

Quem lê não sabe qual dos três o botão faz. Às vezes, nem quem programou. O consentimento gasto complica: depois de uma recusa, "de novo" exige nova autorização, e uma nova autorização cria um pagamento com outra chave. Se a "recusa" era só uma falta de resposta, e o primeiro pagamento se concluiu, agora são dois.

A regra do Vizinhança: o botão diz o que faz. "Ver se já foi pago" aparece enquanto não há final. "Fazer outro pagamento" só aparece em `RJCT` ou `CANC`, e traz o valor e o destino escritos. Entre os dois, não existe "tentar novamente".

## Dinheiro reservado parece dinheiro perdido
A primeira passada traduz `RJCT` como "Não foi pago. Nada saiu da sua conta". No fim da história, está certo. No meio dela, há uma sutileza. Antes de enviar, o banco verifica a segurança e **bloqueia o valor** na conta [@bcbtempos, p. 9]. Durante a análise, a pessoa pode abrir o extrato e ver R\$ 900 a menos.

Se o aplicativo diz "nada saiu" e o extrato mostra menos, uma das duas telas parece mentir. Em `PDNG` e `ACPD`, prefira: "O valor pode aparecer reservado no seu banco até a resposta." Em `RJCT`: "Não foi pago. Se o valor ainda aparecer reservado, seu banco libera." Quanto tempo ele leva para liberar, a norma que li não diz. Pergunte aos bancos com que você trabalha antes de prometer.

## O que o silêncio faz com quem espera
Uma tela parada incomoda. Por quê? A pesquisa separa ingredientes que costumam vir misturados.

**A incerteza, mais que a demora.** Archy de Berker e colegas pediram a 45 pessoas que adivinhassem se levariam um choque na mão. O estresse, relatado e medido no corpo, acompanhou a **incerteza**, que é máxima quando a chance é de 50% [@deberker2016]. Um choque quase certo estressava menos do que um duvidoso. Um laboratório com choques não é um pagamento, e a transposição é da aula. Ela sugere que "vai demorar 30 minutos" pode incomodar menos do que "em breve".

**O pior caso, mais que a média.** Evgeny Kagan, Kyle Hyndman e Andrew Davis fizeram, em 2026, experimentos com 1.114 pessoas, em que as escolhas entre esperas tinham consequência real em dinheiro ou tempo. Elas evitavam esperas mais variáveis e, quando podiam escolher que informação receber, preferiam saber sobre os **piores** casos [@kagan2026, p. 1, 3-4]. Um segundo estudo do mesmo texto corrige a leitura apressada: variar mais nem sempre incomodou. O que as pessoas mais evitavam era a espera longa concentrada em um ponto, como "quase sempre rápido, e às vezes meia hora" [@kagan2026, p. 1, 3-4]. Um pagamento que pode cair em análise tem essa forma, na leitura da aula. O texto ainda não passou por revisão por pares, e as pessoas foram recrutadas na internet. Para a tela: "quase sempre em 10 segundos; se houver análise, até 14h32" informa mais do que "tempo médio: 6 segundos".

**A informação certa depende do tamanho da espera.** Michael Hui e David Tse compararam, em 1996, informar a duração e informar a posição na fila. Em esperas curtas, nenhuma das duas fez diferença. Nas médias, a duração ajudou mais; nas longas, ajudou menos que a posição [@huitse1996]. A leitura para nós: não encha de números os 5 primeiros segundos. Na análise, mostre a hora limite. Na portabilidade, que leva dias, mostre a **etapa**.

**O motivo da demora.** Em outro experimento, Hui e colegas viram que pesa se o atraso ameaça ou não o sucesso da tarefa, e que isso muda conforme a pessoa está perto do fim [@hui1998]. "Seu banco está analisando" é uma demora que ameaça. A tela não deve disfarçá-la de lentidão.

**A parada no fim dói mais.** Robert Bray analisou 4,68 milhões de entregas de encomendas na China, com o rastreamento que os clientes viam. Um período parado perto do fim derrubava mais a nota do que o mesmo período no começo. Em uma entrega de 100 horas, deslocar as atividades para o fim valia tanto quanto chegar 27 horas antes [@bray2023, p. 812]. Um pagamento parado em "enviado", a um passo do final, é a versão curta disso. É também onde a tela costuma ter menos a dizer.

Os outros estudos clássicos sobre espera, e quanto eles pesam, estão em [aula:sincassinc].

## Transparência mostra também o que não anda
Mostrar o trabalho costuma ajudar. Até mostrar que ele não acontece. Ryan Buell, Ethan Porter e Michael Norton estudaram o aplicativo em que moradores de Boston pedem consertos à prefeitura. Quem recebeu fotos do serviço feito mandou 60% mais pedidos nos treze meses seguintes. Em outro estudo, ver os pedidos e o trabalho da cidade aumentou a confiança em 14%. Mas quem viu também o **acúmulo** de pedidos sem solução não confiou mais do que quem não viu nada [@buellporter2021].

Uma linha do tempo bonita com um passo parado há três dias é um anúncio da própria falha. Isso não é motivo para esconder o passo. É motivo para a linha do tempo trazer, em cada etapa, quem está com o pedido e até quando. E para a equipe olhar a mesma tela que a pessoa olha.

## Três versões de uma frase, na sexta à tarde
O exemplo de Boston diz o que acontece quando a tela mostra o que parou. Falta quem decide mostrar. A cena é composta e fictícia, com números inventados.

O Vizinhança vai lançar a portabilidade de crédito. Falta uma frase: a do quarto dia útil, quando o banco atual da pessoa ainda não respondeu. Há três rascunhos no documento, cada um com um autor.

1. **"Quase lá! Seu pedido está na reta final."** É de Petrônio, que responde pelo produto.
2. **"Solicitação em processamento, sujeita à análise das instituições envolvidas."** É de Ursulina, do jurídico.
3. **"O seu banco atual ainda não respondeu. O prazo dele terminou ontem."** É de Agenor, que coordena o atendimento.

Cada frase protege alguém. A de Petrônio protege a pessoa da ansiedade, e o painel de desistências dele. A de Ursulina protege a casa de afirmar o que não consegue provar. A de Agenor protege quem está esperando, e as ligações do piloto, que a equipe dele atende sem ter o que dizer. **Nenhum dos três quer enganar Zenaide**, que está no piloto e já avisou o marido que a parcela vai cair.

### A conta que tirou uma frase da mesa
Agenor pediu os tempos do piloto. De 500 pedidos, 430 receberam a resposta do banco atual em até três dias úteis, que é o prazo da norma para trocas pelo Open Finance [@cmn5057, art. 8º, II]. Setenta passaram. Desses, 28 foram respondidos nos dois dias seguintes.

Então, para quem lê a tela no quarto dia, a chance de "quase lá" ser verdade é de 28 em 70, ou 40%. É a mesma armadilha de "Já esperei tanto, falta pouco", no começo desta aula. Petrônio olha o número e risca a própria frase. "No segundo dia ela seria boa." Seria mesmo, e fica guardada para o segundo dia.

### A objeção de Ursulina melhora a frase de Agenor
"O prazo dele terminou" afirma que outra instituição descumpriu uma norma. E se a resposta chegou e o nosso sistema a perdeu? Agenor tinha escrito como quem sabe. O que o Vizinhança sabe é menos: **não recebemos**, até tal hora.

Sobra uma disputa verdadeira. O banco em questão é parceiro do Vizinhança em outro produto, e Petrônio teme o telefonema de segunda. As opções são nomear o banco ou escrever "a outra instituição". Omitir evita o telefonema e deixa Zenaide sem saber a quem cobrar. Nomear dá a ela o próximo passo e custa a Petrônio uma conversa ruim. Eles nomeiam, com uma condição dele: avisar o banco **antes** do lançamento, mostrando a tela.

A frase que foi ao ar, como alguém a leria em uma quinta-feira: *"Até as 9h de hoje, não recebemos a resposta do Banco Tal, onde está o seu crédito. O prazo era ontem, quarta. Cobramos de novo hoje. Avisamos você na sexta, até as 18h, com ou sem resposta. Seu crédito continua como está, e a parcela também: pague normalmente."*

A última oração veio do atendimento. Duas pessoas do piloto tinham deixado de pagar, achando que a troca já valia.

### Quem dá a má notícia paga um pouco por ela
Petrônio tinha um receio que não disse com todas as letras: que a pessoa ficasse com raiva do aplicativo por um atraso que não era dele. A pesquisa lhe dá razão. Leslie John, Hayley Blunden e Heidi Liu fizeram onze experimentos, e em geral quem trazia má notícia era visto como menos simpático, mesmo sem culpa nenhuma. O efeito crescia quando a notícia era **inesperada**. E diminuía quando ficava clara a boa intenção de quem a trazia [@john2019]. Lemos o resumo. Eram pessoas, e não telas.

Se valer também aqui, o estudo não manda calar. Sugere duas coisas para o texto. Avisar no primeiro dia que alguns pedidos passam do prazo, para que o quarto não seja surpresa. E mostrar o que o aplicativo está fazendo pela pessoa, "cobramos de novo hoje", desde que a cobrança exista. Uma frase de boa intenção sem ninguém cobrando é a pior das três.

::: exercicio A frase do dia seguinte
Zenaide leu a frase acima na quinta. Agora é sexta, 17h50, e não houve resposta. Escreva o que Zenaide lê, em até quatro frases. Depois, em duas frases, o que você diz a Petrônio, que propôs adiar o aviso para segunda.
:::
::: solucao
**Para Zenaide:** "Prometemos notícias até as 18h de hoje, e o Banco Tal ainda não nos respondeu. Seu crédito continua lá, nas mesmas condições: pague a parcela normalmente. Você pode reclamar direto com ele, com este número do pedido, ou desistir da troca aqui. Voltamos a avisar na terça, até as 12h."

**Para Petrônio:** "Eu também preferia ter uma notícia melhor. Mas a única coisa que prometemos, e que depende só de nós, é avisar hoje."

**Correção, de 0 a 5.** Cumpre o aviso, mesmo sem novidade (1). Diz o que sabe e até que hora (1). Dá um passo que ela possa dar, sem empurrar (1). Marca nova data que dependa de você, e não do banco (1). Responde a Petrônio pelo compromisso, sem acusá-lo de esconder (1).
:::

**Um degrau acima.** Quem é principal tira essa briga da sexta à tarde: cada estado que pode atrasar já nasce com a frase do atraso, o dono da cobrança e a data do próximo aviso. Uma diretora repara no contrato que ela mesma assinou com o banco parceiro, com meta de volume e nenhuma linha sobre prazo de resposta. Petrônio tinha medo do telefonema porque **ela nunca disse de que lado ficaria quando ele tocasse**. Dizer isso, por escrito, custa menos do que qualquer uma das três frases.

## O resultado que chegou depois que a pessoa foi embora
Um hospital vive o mesmo problema com outro nome. A pessoa recebe alta, e o exame ainda não ficou pronto. O resultado chega dias depois. Quem lê?

Christopher Roy e colegas seguiram 2.644 altas em dois hospitais universitários dos Estados Unidos. Em 41% delas, algum resultado chegou depois da saída. Desses resultados, 9,4% pediam possivelmente alguma ação. A equipe perguntou aos médicos sobre uma parte deles e recebeu 105 respostas. Em **65** delas, o médico não sabia do resultado [@roy2005].

O estado "pendente" existia no sistema. O que faltava era alguém **encarregado** de olhar quando ele mudasse. A passagem para pagamentos é da aula, e o dano não se compara. A estrutura é igual: um pedido que muda de estado depois que todos fecharam a tela.

Para cada estado que pode durar mais que a atenção da pessoa, responda por escrito: quem é avisado quando mudar, por qual meio, e o que acontece se o aviso não for lido? No Vizinhança, `PDNG` manda notificação com o nome do banco e o valor. Na tela bloqueada do celular, o texto é mais discreto, "seu pagamento foi atualizado", porque outra pessoa pode estar olhando. O valor aparece depois de desbloquear.

## O comprovante é uma imagem, e imagem se fabrica
A loja que não confia na própria tela pede: "me mostra o comprovante". A pessoa mostra o celular, e a loja entrega. Isso transfere a decisão para uma imagem que quem compra controla.

Glener Pizzolato, na Universidade Federal do Pampa, organizou os golpes que usam o Pix em uma taxonomia com quinze tipos e montou um conjunto de 142 comprovantes reais, de 13 instituições, para que outros possam estudar a detecção de falsos [@pizzolato2026]. O fato de existir a pesquisa já diz algo: no comércio, o comprovante faz um papel para o qual não foi feito.

Para o desenho, a regra é curta. **Quem vende confirma pela própria fonte**: a tela da loja, alimentada pelo servidor, ou o aviso do banco dela. O comprovante serve à pessoa que pagou, para a memória e para uma contestação. Ele deve trazer o identificador da transação, que permite conferir. E a loja que recebe uma imagem no lugar da confirmação precisa de uma frase pronta e gentil: "aqui ainda não apareceu; assim que confirmar, eu entrego".

## A notificação de situação é também a fantasia preferida do golpe
"Seu pagamento está retido. Clique para liberar." A frase falsa imita a verdadeira, e chega na hora em que a pessoa está ansiosa por notícia. Quem desenha mensagens de situação está, sem querer, ensinando o formato que será copiado. Isso pede regras que a imitação não consegue seguir:

- **A mensagem nunca pede nada.** Informa e manda abrir o aplicativo. Quem recebe um pedido de senha, código ou depósito sabe que não é ela.
- **Sem endereço clicável.** A pessoa abre o aplicativo como sempre abre.
- **O aplicativo confirma.** Tudo o que a mensagem diz está na lista de pedidos, com a mesma hora. O que não está lá é falso.
- **Texto de terceiros não vira ligação.** Os requisitos do Pix já seguem essa lógica: a descrição que acompanha um pagamento é mostrada caractere por caractere, sem transformar endereço em link [@requisitosux, p. 16].

Conte essas regras à pessoa uma vez, na primeira compra, e cumpra-as sempre. Uma única exceção, em uma campanha apressada, desfaz o aprendizado. A lista é da aula, e a eficácia dela com as pessoas que usam o seu aplicativo é uma pergunta a testar.

## Uma norma que põe preço no atraso
O Brasil diz ao banco quanto tempo ele tem e, vencido o prazo, manda rejeitar. A Índia acrescentou uma peça em 2019 e a renovou em 24 de dezembro de 2026, ao reunir em uma só norma as regras de proteção de quem paga. Ela trata de transações que falharam sem culpa de quem pagou. Na transferência instantânea em que o dinheiro saiu e não chegou, o estorno é automático até o dia seguinte. No pagamento a uma loja que não recebeu a confirmação, até cinco dias. Passado o prazo, **100 rupias por dia**, creditadas sem que a pessoa precise pedir [@rbi2026, item 4.8 e tabela 1].

Duas ideias são boas de copiar mesmo sem norma. A primeira é tratar "saiu e não se sabe se chegou" como uma categoria com prazo próprio, e não como azar. A segunda é o "sem que a pessoa precise pedir": o sistema sabe que atrasou antes de qualquer reclamação.

A mesma norma tem uma terceira ideia, próxima do Vizinhança. No sistema de pagamento por celular, o aplicativo de terceiro que serviu para pagar também precisa receber a reclamação ali mesmo, ligado ao sistema de disputas, que dá um número para acompanhar a situação [@rbi2026, item 5.5]. Quem mostrou o botão de pagar mostra o de reclamar. Não encontrei avaliação do efeito dessas regras sobre as falhas ou sobre as pessoas.

## A tela que só funciona para quem lê rápido
Danielle Sousa entrevistou, no mestrado na Universidade Católica de Brasília, pessoas que usam e que evitam o Open Finance. Entre as barreiras apareceram a falta de informação clara, a segurança, problemas de qualidade e a confiança [@sousa2024]. São entrevistas, e não uma medida do país. As quatro, porém, se encontram na tela de situação: é nela que a pessoa decide se o sistema é confiável.

Manuela Lorenzo, no doutorado na Fundação Getulio Vargas, encontrou percepções do Pix que mudam com o grupo socioeconômico, com preocupações próprias de segurança e inclusão [@lorenzo2025]. Uma frase testada só com colegas de trabalho foi testada com um grupo.

Quatro defeitos tiram gente da tela e não aparecem em relatório de erro:

- **O estado só na cor.** Verde e vermelho somem para parte das pessoas e na tela sob o sol. Escreva a palavra.
- **A mudança muda.** Quem usa leitor de tela não percebe que "enviado" virou "pago" se a página não anunciar. O critério técnico está em [aula:comporapi].
- **O tempo que some.** "Há 2 min" envelhece na tela aberta. Uma captura de tela enviada ao atendimento, com "há 2 min", não diz nada. "Às 14h02" diz.
- **A hora de quem?** Mostre o horário local da pessoa e guarde o de Brasília: os prazos da norma usam Brasília, e o Acre está duas horas atrás.

## O número que falta
Quantas pessoas ficam presas no meio? O Banco Central manda acompanhar a **taxa de conversão**: de cada pedido de autorização, quantos chegam ao fim [@in706, seção 2.6.2]. A meta é móvel: 80% da média das três melhores instituições. O índice conta quem terminou. Não diz por que os outros pararam, nem quantos acharam que tinham terminado.

Procurei, em 29 de dezembro de 2026, a proporção de iniciações de pagamento que se concluem, em fonte oficial, e não encontrei. Textos de mercado trazem números que discordam entre si, sem método. Fica o aviso: se alguém lhe mostrar uma "taxa do Open Finance", pergunte o que está embaixo da divisão.

# agora
## A ficha de frases
Preencha uma linha para cada estado **antes** de programar, com alguém do atendimento na sala. O exemplo é o do Vizinhança.

| Estado | O que sabemos | A tela diz | Botões | Prazo e o que vem depois |
|---|---|---|---|---|
| Consentimento aguardando | Falta a pessoa autorizar | "Confirme no seu banco até 14h05" | Abrir o banco; desistir | 5 min; depois, recomeçar |
| `RCVD` | O banco recebeu | "Seu banco recebeu o pedido" | Nenhum | Segundos |
| `PDNG` | O banco está analisando | "Seu banco está analisando. Resposta até 14h32" | **Cancelar** | 30 ou 60 min; depois, não será pago |
| `ACCP`, `ACPD` | Conferido; enviado | "Enviado. Falta a confirmação" | Avise-me | 40 s; depois, "sem resposta desde 14h02" |
| `ACSC` | Efetivado | "Pago às 14h03" | Comprovante | Fim |
| `RJCT` | Recusado, com motivo | A frase do grupo do motivo | Depende do grupo | Fim |
| `CANC` | Cancelado a pedido | "Você cancelou às 14h10" | Fazer outro pagamento | Fim |
| `SCHD` | Agendado | "Marcado para 5 de janeiro" | Cancelar | Até 23h59 da véspera |
| Código novo | Não sabemos | "Em andamento" | Ajuda | Equipe avisada na hora |
| Dois finais | Defeito | "Estamos conferindo com o seu banco" | Ajuda | Uma pessoa assume |

A coluna "o que sabemos" é a que evita as outras de mentir. Se ela está vazia, a frase não pode afirmar nada.

## Quatro testes que cabem em uma tarde
1. **Embaralhe.** Mande os avisos de um pagamento em dez ordens diferentes. A tela final é a mesma?
2. **Emudeça.** Desligue o webhook. Em quanto tempo a tela descobre o fim?
3. **Invente um código.** Responda `XPTO`. A tela cai, diz "pago" ou diz "em andamento"?
4. **Leia em voz alta.** Mostre cada frase a alguém de fora e pergunte duas coisas: "o dinheiro saiu?" e "o que você faria agora?".

O quarto teste custa menos e reprova mais.

## Exercícios
::: exercicio 1. Onde está o erro?
A tela diz: "Pagamento aprovado! Você receberá a confirmação em instantes." O estado é `ACCP`. Aponte dois problemas e reescreva.
:::
::: solucao
"Aprovado" afirma um desfecho que ainda pode ser desmentido: de `ACCP` se chega a `RJCT`. "Em instantes" não é um prazo. Uma versão: "Conferido pelo seu banco às 14h02. Falta enviar. Costuma levar menos de 10 segundos." Se a loja quiser entregar já, essa é uma decisão dela, e fica fora da tela de quem paga.
:::

::: exercicio 2. Quantas perguntas?
Primeira pergunta em 2 segundos, intervalos que dobram, sem teto. O desfecho acontece aos 100 segundos. Quantas perguntas são feitas e qual é o atraso?
:::
::: solucao
Os momentos são 2, 6, 14, 30, 62 e 126. São **6** perguntas, e o atraso é de 26 segundos. A fórmula confere: $\lceil\log_2(1 + 100/2)\rceil = \lceil\log_2 51\rceil = 6$. O limite do teorema é $(2-1)\cdot 100 + 2 = 102$ segundos, bem acima do que ocorreu: é um pior caso.
:::

::: exercicio 3. A data da contraproposta
Um pedido de portabilidade pelo Open Finance é recebido na terça, 29 de dezembro de 2026. Os dias 1º de janeiro (sexta) e o fim de semana não são úteis. Até que dia o banco atual tem os três dias úteis? O que a tela diz?
:::
::: solucao
A contagem começa no dia útil seguinte: quarta, 30, é o primeiro; quinta, 31, o segundo; sexta é feriado; segunda, 4 de janeiro, é o terceiro. A tela: "Seu banco atual pode fazer uma oferta até segunda, 4 de janeiro. Se você não aceitar nenhuma, a troca continua."

Um cuidado: 31 de dezembro costuma ter expediente bancário especial. O calendário oficial de dias úteis é um dado a buscar, e não a deduzir.
:::

::: exercicio 4. O aviso que "economiza" uma chamada
Uma colega propõe um acordo com um banco parceiro: o aviso por webhook passará a trazer o estado, e o aplicativo deixará de consultar. Que ganhos e riscos você aponta?
:::
::: solucao
Ganha-se uma chamada e algumas dezenas de milissegundos. Perde-se: a proteção contra um aviso falso ou repetido com estado antigo; a compatibilidade com os outros bancos, que seguem a convenção; e um caminho único de código. Se o aviso se perder, o aplicativo continua precisando da consulta, então ela não pode ser apagada. Uma resposta equilibrada: aceitar o estado do aviso como **dica** para adiantar a consulta, e só mudar a tela para um final depois de consultar.
:::

::: exercicio 5. Prove que "juntar" protege do atraso e não do engano
Mostre que, com a função `junta`, um único aviso errado de final leva a tela a um lugar de onde ela não volta sozinha. O que isso exige do resto do sistema?
:::
::: solucao
Seja $x$ um final afirmado por engano. Para todo estado não final $s$, `junta(x, s) = x`. Para o final correto $y \ne x$, `junta(x, y)` é `CONFLITO`. Como o resultado nunca desce na ordem, nenhuma lista de avisos posteriores leva a $y$. A propriedade que protege do atraso, só subir, é a mesma que impede a correção.

Exige três coisas. Só aceitar finais vindos da consulta autenticada. Tratar `CONFLITO` como incidente, com alguém capaz de corrigir à mão e registrar por quê. E guardar todos os avisos recebidos, para que a correção tenha prova. Um sistema que precise corrigir finais com frequência deve usar versões numeradas por quem é dono do estado, em vez desta ordem.
:::

::: exercicio 6. Quando a frase deve mudar?
Com os mil pagamentos da previsão, a equipe quer trocar "enviando" por "está demorando" no instante em que a chance de o caso ser lento passar de 50%. Lentos são os 30 que não terminam em 6 segundos. Os rápidos terminam espalhados por igual entre 2 e 6 segundos. Que instante é esse?
:::
::: solucao
Queremos que os rápidos ainda abertos sejam menos de 30. Em $t$ entre 2 e 6, restam cerca de $970 \times (6-t)/4$ rápidos. Igualando a 30: $6 - t = 120/970 \approx 0{,}124$, ou $t \approx 5{,}9$ segundos. Antes disso, quem espera provavelmente é rápido.

O resultado é quase o fim do grupo rápido, e isso não é coincidência: com só 3% de lentos, a suspeita demora a vencer. Se a equipe trocar a frase aos 3 segundos, vai assustar 727 pessoas rápidas para avisar 30 lentas. O limite de 50% é uma escolha. Se pagar de novo é um erro caro, vale avisar um pouco antes.
:::

## Um caso de qualificação
::: exercicio 7. A feira que entrega antes
A plataforma Feira da Vila, fictícia, reúne 400 barracas. Quem compra paga pelo aplicativo, com Pix iniciado pelo Open Finance, e retira na hora. Os fatos:

- 96% dos pagamentos chegam a `ACSC` em até 8 segundos. 3% são recusados. 1% entra em análise.
- As barracas entregam quando a tela mostra verde. Hoje ela fica verde em `ACCP`, "para não formar fila".
- No último sábado, com 12 mil pagamentos, 40 foram entregues e depois recusados. O valor médio é de R\$ 35.
- A equipe de atendimento recebe 150 mensagens por sábado com a pergunta "paguei?".
- Uma feirante pede para ver o motivo da recusa, "para saber em quem confiar".
- O webhook ficou fora 25 minutos naquele sábado. As telas mostraram "enviado" até serem fechadas.
- A diretoria quer trocar todas as frases por uma animação: "é mais leve".

Escreva a recomendação em uma página. Diga o que muda na tela de quem compra, na de quem vende e no servidor, com a conta.
:::
::: solucao
Não há resposta única. Uma boa resposta passa por estes pontos.

**O verde em `ACCP` tem preço conhecido.** Quarenta entregas de R\$ 35 são R\$ 1.400 por sábado, pagos pelas barracas. Esperar `ACSC` custa até 8 segundos a 96% das compras. A decisão pode até ser manter a entrega antecipada, se a feira assumir o prejuízo e houver um teto por compra. O que não se sustenta é uma tela que diz "pago" sem saber e deixa a conta com quem confiou nela.

**Duas telas, duas verdades.** Para quem compra: enviado, pago, recusado com motivo. Para quem vende: "aguarde" e "pode entregar". A feirante não vê o motivo. "Sem saldo" conta a vida de alguém, e uma recusa por falha do sistema viraria fama de má pagadora. O pedido dela tem um problema legítimo por trás, o prejuízo, e é esse que se resolve.

**O 1% em análise são 120 compras por sábado.** Trinta minutos em pé diante da barraca não é um plano. A tela oferece cancelar e pagar de outro jeito, e o aviso de que a compra **só** será entregue depois do pago. Aos sábados, o prazo da análise é de 60 minutos, e não de 30, porque não é dia útil. Quem escreveu 30 errou.

**As 150 mensagens medem a tela.** Classifique uma amostra: em que estado a pessoa estava ao perguntar? Se a maioria estava em "enviado" durante a queda do webhook, o conserto é a consulta de apoio, e não uma resposta automática no atendimento.

**Os 25 minutos sem aviso** mostram que a consulta não existe ou parou. Com intervalos crescentes e teto de um minuto, cada tela descobriria o fim com até um minuto de atraso. Teste desligando o aviso de propósito na semana seguinte.

**A animação esconde a pergunta.** Ela serve aos dois primeiros segundos. Depois deles, a pessoa quer palavras e hora.

**Critérios de correção.** Tirar o verde do `ACCP`, ou assumir o risco com dono e teto (3 pontos). Separar as duas telas e negar o motivo a quem vende, com razão (2). Perceber os 60 minutos do sábado (1). Consulta de apoio com o atraso calculado (2). Usar as mensagens como dado (1). Dizer o que falta saber, como os motivos das recusas (1). Perde pontos quem responde só com "melhorar o webhook".
:::

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** As pessoas entendem as suas frases de estado do jeito que você as escreveu?

**Método.** Escreva as frases de cinco estados em cartões. Mostre a dez pessoas de idades e profissões variadas, uma por vez, em ordem sorteada. Para cada cartão, pergunte: "o dinheiro saiu da conta?", "já posso levar o produto?" e "o que você faria agora?". Anote as palavras exatas.

**Dado.** Para cada frase, quantas pessoas responderam as três perguntas de acordo com o estado real.

**O que o resultado permite.** Achar frases que induzem a pagar de novo ou a ir embora cedo demais. Uma única pessoa que diga "eu pagaria outra vez" diante de "enviado" já justifica reescrever.

**Ameaças à validade.** Dez pessoas mostram problemas, e não proporções. Ninguém está com pressa nem com dinheiro em jogo diante de um cartão. E quem pergunta sinaliza, sem querer, a resposta: peça a outra pessoa para conduzir.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Em que se apoia |
|---|---|
| Só um estado final sustenta uma frase definitiva | Prova desta aula |
| Juntar pela ordem dá a mesma tela em qualquer ordem de chegada | Prova desta aula; a ordem dos estados é escolha dela |
| Informar o prazo para confirmar é obrigatório | Manual 9.0, lido em 29 de dezembro de 2026 |
| Prazos de análise e de liquidação do Pix | Manual de Tempos 7.0, lido na mesma data |
| Incerteza incomoda mais que demora | Um laboratório com 45 pessoas e choques; a transposição é da aula |
| Parada no fim pesa mais | 4,68 milhões de encomendas, em outro setor |
| Cinco grupos de motivo bastam | Proposta da aula, a testar com o atendimento |

## O debate de agora: dizer tudo ou dizer o necessário?
**Dizer mais.** O manual pede mensagens claras e específicas. A pessoa tem direito de saber o que acontece com o dinheiro dela. Esconder uma etapa transfere a dúvida para o atendimento.

**Dizer menos.** Cada etapa a mais é uma chance de entender errado. O próprio manual proíbe informação desnecessária e linguagem que gere insegurança [@in760, seção 2]. Um rastreador de sete passos para algo que dura 4 segundos é ruído.

**A leitura da aula.** A quantidade de informação acompanha a duração e o que a pessoa pode fazer. Em 4 segundos, nada. Em 30 minutos, a hora limite e o botão de cancelar. Em três dias, a etapa, a data e quem está com o pedido. O critério que resolve a maioria das brigas é: **esta informação muda o que ela faz agora?** Se não muda, fica no detalhe, a um toque.

## Quem deve dar a notícia?
O pagamento aparece em três lugares: no aplicativo que iniciou, no banco da pessoa e na loja. A regra do Pix manda que os dois primeiros avisem sobre a análise [@requisitosux, p. 7, 116]. A pessoa pode receber duas mensagens com palavras diferentes sobre o mesmo fato e achar que são dois pagamentos.

O manual tenta resolver com uma terminologia comum, que todas as instituições devem usar [@in760, seção 4.1.9]. Sobra uma escolha de cada equipe: a notificação do aplicativo deve citar o banco pelo nome, o valor e a hora, para que a segunda mensagem seja reconhecida como a mesma notícia.

## Problemas em aberto
::: aberto Prever a espera sem prometer
Kagan e colegas mostram que as pessoas querem saber do pior caso, e que revelar a distribuição pode ajudar ou atrapalhar, conforme a forma dela [@kagan2026, p. 4]. **Investigar:** em pagamentos reais, comparar "até 14h32" com "quase sempre em 5 minutos, no máximo até 14h32". **Medir:** segundos pagamentos e contatos com o atendimento. **Ameaça:** quem cai em análise já é um grupo diferente dos outros.
:::
::: aberto O motivo que o banco não pode contar
Como dizer a verdade a quem foi parado por suspeita, sem expô-la a um terceiro nem ensinar quem frauda? A especificação atual responde com "não informado". **Investigar:** mensagens que indiquem onde perguntar, testadas com pessoas que foram paradas por engano. **Ameaça:** quem foi parado por engano e desistiu não aparece na amostra. O outro lado dessa pergunta está em [aula:fraudelinha].
:::
::: aberto Quantos ficam no meio
Não encontrei, em fonte oficial, quantos pagamentos iniciados se concluem e em que ponto os outros param. **Investigar:** publicar a conversão por etapa e por motivo, com o denominador escrito. **Ameaça:** desistir por ter mudado de ideia e desistir por não ter entendido deixam o mesmo registro.
:::

## Para a segunda-feira
1. Abra o seu aplicativo e procure "tente novamente". Pergunte a quem programou o que o botão faz.
2. Liste os códigos que chegam da outra ponta e os que têm frase. A diferença é o seu risco de hoje.
3. Ache o lugar em que a tela diz "pago". Que estado autoriza essa palavra?
4. Desligue os avisos em ambiente de teste e conte quanto tempo a tela leva para descobrir o fim.
5. Troque um "em breve" por uma hora. Um só já ensina onde está a informação que faltava.

## O que faria esta aula mudar de opinião
- Um novo estado na API que confirme o crédito a quem recebe, como o britânico. A loja passaria a ter uma fonte melhor.
- Um aviso com estado assinado e numerado por quem é dono dele. A consulta deixaria de ser obrigatória para acreditar.
- Um experimento em pagamentos reais mostrando que a hora limite aumenta a ansiedade ou as desistências.
- Uma versão nova dos manuais. As tabelas desta aula têm data, e precisam ser conferidas antes do uso.

Quando não usar este desenho: se tudo se resolve em um segundo, uma tela de etapas é peso. Mostre o resultado. O cuidado com estados e prazos vale para o pedido que pode ficar no meio.
