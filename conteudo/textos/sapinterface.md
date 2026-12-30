# ideia
## Uma interface é um pacote de promessas, e o nome mostra só uma
Quando alguém diz "vamos por OData", a frase informa como os bytes viajam. Ela cala sobre o resto. Quem guarda o pedido se o outro lado cair? Uma repetição faz o trabalho duas vezes? Alguém autorizou esse uso?

::: definicao Interface, nesta aula
Uma interface entre dois sistemas é uma lista de seis respostas:

1. **Espera:** quem pergunta fica parado até ouvir?
2. **Guarda:** se o destino não atende, em que lugar o pedido fica, e quem cuida desse lugar?
3. **Repetição:** pedir duas vezes faz o efeito uma ou duas vezes?
4. **Ordem:** dois pedidos chegam na sequência em que saíram?
5. **Volume:** quanto passa por hora sem prejudicar quem mais usa a porta?
6. **Permissão:** quem deixa usar a porta **para este fim**, e onde isso está escrito?

Dois jeitos de ligar com as mesmas seis respostas são a mesma escolha de arquitetura, ainda que os nomes sejam outros.
:::

A definição é desta aula. A ideia de escolher por critérios é antiga na área: Hohpe e Woolf abrem o livro deles sobre integração dizendo que nenhuma abordagem atende bem a todos os critérios, e que uma aplicação pode usar estilos diferentes em ligações diferentes [@hohpewoolf2003, p. 41-42]. Eles comparam transferência de arquivo, banco compartilhado, chamada remota e mensagem. A lista deles trata de acoplamento, prazo e confiabilidade. A sexta pergunta, a da permissão, não aparece nessas páginas. Em 2003, quem tinha o sistema instalado na própria sala quase nunca precisava fazê-la.

## Os quatro nomes respondem a perguntas diferentes
RFC, IDoc, OData e evento costumam aparecer lado a lado, como quatro sabores. Eles não estão na mesma prateleira.

| Nome | O que ele fixa | O que ele deixa em aberto |
|---|---|---|
| RFC | o jeito de **chamar** uma função do sistema | qual variante, e com ela a guarda e a repetição |
| IDoc | o **formato** do documento e o registro do que houve com ele | o transporte que leva o documento |
| OData | o **protocolo**: endereços, filtros, páginas, sobre HTTP | se gravar duas vezes é seguro |
| Evento | o **significado**: "isto aconteceu" | quem entrega o aviso e por quanto tempo o guarda |

Um IDoc precisa viajar por alguma estrada, e uma das estradas é o RFC. A documentação do adaptador da Microsoft para SAP conta que toda entrega de IDoc ao SAP é tratada por dentro como uma chamada RFC transacional, com um número de transação que depois precisa ser confirmado [@msidoc]. A reunião que discute "IDoc ou RFC?" por uma hora pode estar escolhendo entre uma carta e o caminhão dos correios.

A pergunta que separa de verdade é outra: **IDoc levado por quê, e guardado onde?** Voltaremos a ela, porque a parte curta desta aula depende da resposta.

## Uma sigla, cinco promessas
"RFC" sozinho também esconde uma família. O material de estudo da SAP descreve cinco variantes [@sapbapiidoc]. A tabela reúne o que ele diz de cada uma:

| Variante | O destino pode estar fora do ar? | O pedido fica gravado? | Quantas vezes executa? | Mantém a ordem? |
|---|---|---|---|---|
| síncrona (sRFC) | não | não | quem chama descobre pela resposta | a de quem chama |
| assíncrona (aRFC) | **não** | **não** | idem | não promete |
| transacional (tRFC) | sim | sim, no banco de quem envia | uma | não |
| em fila (qRFC) | sim | sim | uma | sim |
| em segundo plano (bgRFC) | sim | sim | uma | se for pedida |

Repare na segunda linha. O próprio texto da SAP avisa que a variante chamada assíncrona não merece bem o nome [@sapbapiidoc]. Ela libera quem chamou para seguir trabalhando, e só isso. Foi essa linha que custou 600 pedidos na parte curta.

Repare também em **onde** a variante transacional grava: no banco do lado que envia. Quem envia precisa ser um SAP, ou um programa que saiba fazer o mesmo papel. A rede parceira da Aroeira usa outro sistema. Para ela, "usem tRFC" é uma tarefa de programação, e não uma caixa de marcar.

## De onde vieram tantas portas
Em 2002, Muriel Mignerat e Benoit Aubert, de um centro de pesquisa em Montreal, fizeram um retrato das ligações do SAP R/3, o avô do sistema atual [@mignerat2002]. A porta mais antiga imitava uma pessoa: um programa preenchia as telas, uma por uma, em lote [@mignerat2002, p. 18]. Depois vieram as que a aula já apresentou.

O relatório guarda um número que explica por que as funções de negócio foram criadas. Citando um livro da época, ele diz que a função de pedido de compra pode usar dados de **mais de cem tabelas** [@mignerat2002, p. 25]. Quem grava direto em uma delas deixa as outras noventa e nove sem saber. A função esconde essa complicação, e o sistema se responsabiliza por deixar todas coerentes.

Ele guarda também uma promessa. As funções publicadas manteriam a mesma definição de uma versão para outra, para que os programas de fora não quebrassem [@mignerat2002, p. 26]. O relatório repete o que o fornecedor dizia, e não mede se foi cumprido. Vale notar a consequência: já ali, o que se comprava com uma interface publicada era **estabilidade**, e não acesso. Acesso, muita gente já tinha por outros meios.

E por que ligar tanta coisa, se o ERP prometia ser um sistema só? Themistocleous, Irani e O'Keefe perguntaram isso a especialistas em 2001. As respostas indicaram que o ERP aumentou a necessidade de integração, porque os sistemas que já existiam continuaram ao lado dele [@themistocleous2001]. Lemos o resumo, e ele não traz o tamanho da amostra.

## A porta também é um instrumento de governo
Até aqui, a interface foi um meio de passar dados. Há outra leitura, vinda dos estudos sobre plataformas, e ela explica a sexta pergunta.

Ahmad Ghazawneh e Ola Henfridsson chamam as interfaces, os manuais e as regras de uso de **recursos de fronteira**. Quem é dono de uma plataforma os desenha com duas forças puxando: dar capacidade a quem está fora, e proteger o próprio controle [@ghazawneh2012]. O caso deles é o iPhone, e lemos o resumo. Uma política de APIs é um recurso de fronteira quase puro: não transporta um byte, e decide quais ligações existem.

Ler assim evita dois erros opostos. O primeiro é tratar a política como um capricho a contornar. O segundo é tratá-la como lei da natureza. Ela é uma decisão de alguém, com motivos técnicos e comerciais misturados, e decisões assim são contestadas e mudam. A parte "Quebre de propósito" traz um caso em que mudaram depressa.

## O que fica com as aulas vizinhas
Escolher entre chamar e avisar, em geral, é assunto de [aula:sincassinc]. O que o chamador não sabe quando a resposta não vem está em [aula:falhaparcial] e em [aula:chamardireto]. Ler as três partes de um IDoc e recusar repetição é a próxima aula, [aula:sapidoc]. Paginar uma API e buscar o detalhe do aviso fica em [aula:sapodata]. As rotas permitidas para copiar dados estão em [aula:sapextrair], e quanto se paga por documento criado de fora, em [aula:licencaindireta].

Aqui fica o que é próprio desta decisão: ler as seis respostas em produtos de verdade, fazer as contas que as separam e tratar a permissão como parte do desenho.

# imagine
## O escaninho fica dentro do prédio que fechou
A portaria acerta no principal: cada jeito de falar combina com um tipo de espera. Ela engana em um ponto que custa caro.

No condomínio, o escaninho está sempre ali. Quem chega às 22h05 deixa o envelope, mesmo com a portaria vazia. No caso da Aroeira, às 22h o **prédio inteiro** fecha, escaninho junto. O SAP em manutenção não recebe IDoc nenhum. O envelope precisa esperar em outro lugar: na mesa de quem escreveu ou em uma caixa de correio da rua, com dono.

A analogia também esconde o preço da sineta. Tocar parece de graça. No sistema, alguém precisa montar o aviso, entregá-lo e guardá-lo enquanto ninguém atende.

E ela esconde quem escreveu a placa. "Só funcionários" pode ter sido posta por segurança, por costume ou porque o condomínio vende um serviço de entregas. As três razões podem ser verdadeiras juntas. A placa vale nas três, e a conversa para mudá-la é diferente em cada uma.

# preveja
## "Assíncrono aguenta a queda"
É o erro da parte curta, e ele tem uma origem honesta. No dia a dia, "assíncrono" quer dizer duas coisas ao mesmo tempo: eu não espero, e a mensagem fica guardada. E-mail faz as duas. A palavra, porém, só promete a primeira.

O teste cabe em uma pergunta: **se eu desligar o destino agora e o computador que enviou daqui a um minuto, onde está o pedido?** Se a resposta for "na memória", ele não existe mais.

## "Se está publicada, eu posso usar"
A previsão junta dois lugares: a lista de interfaces e o uso combinado. A política de APIs da SAP separa os dois. Uma API publicada é oferecida para os fins descritos na documentação dela, e isso recebe um nome próprio: uso documentado [@sapapipolicy, seção 1.1]. A mesma porta serve à loja e não serve à cópia de 40 milhões de linhas.

A intuição falha porque programas não distinguem intenções. A chamada que lê um pedido para a tela e a que lê o pedido número 38.112.904 de uma cópia são idênticas, byte a byte. O sistema responde às duas com a mesma boa vontade, e quem recebe a resposta conclui que foi autorizado.

## "Um intermediário resolve"
Diante do não, alguém sempre propõe: "então o integrador copia, e nós lemos do integrador". A previsão é que a regra olha quem bate à porta. A política olha o que passa por ela. O texto cita serviços intermediários, código próprio, procuradores e portões de rede na lista do que não pode ser usado para contornar os controles [@sapapipolicy, seção 3]. Pôr uma peça no meio muda o desenho e pode ser ótimo por outros motivos. Para a permissão, a soma continua a mesma: 40 milhões de linhas por noite.

## "Evento custa menos que ficar perguntando"
Quase todo mundo acerta a direção em um caso extremo: perguntar a cada segundo por algo que muda uma vez por semana é desperdício. O erro está em estender a regra. Quando as novidades são muitas, um aviso para cada uma, mais uma busca do detalhe para cada aviso, pode dar mais trabalho do que uma pergunta que traz tudo de uma vez.

Antes de seguir, arrisque um palpite para o galpão, que libera 10 entregas por minuto durante 8 horas. Se o programa perguntasse a cada 5 segundos, que parte das respostas seria "nada mudou" **com o galpão aberto**: perto de 10%, de 40% ou de 90%? A próxima parte faz a conta.

# rodar
## Onde o pedido dorme às 22h05
A parte curta diz que o IDoc combina com a hora de manutenção porque o documento espera. Falta dizer onde. Às 22h05 o SAP está fora do ar, e um sistema parado não guarda nada para ninguém. O documento precisa dormir **antes** dele.

Siga um pedido só, o de número 512, enviado às 22h05. Mude o desenho e veja quem está com ele.

| Desenho | Onde está o 512 às 22h05 | Quem o entrega às 23h | Como alguém percebe que ele parou |
|---|---|---|---|
| Chamada OData direta, sem reenvio | em lugar nenhum | ninguém | a loja reclama no dia seguinte |
| Chamada OData direta, com reenvio | no sistema da rede | a rede | a rede avisa, se olhar |
| IDoc em arquivo, em uma pasta da rede | no disco da rede | o programa que varre a pasta | alguém conta os arquivos |
| IDoc por um integrador com fila | na fila do integrador | o integrador | alarme de idade da fila |
| IDoc já gravado no SAP | **impossível às 22h05** | não se aplica | não se aplica |

A última linha é a que as pessoas costumam ter na cabeça. O IDoc gravado dentro do SAP protege de **outra** falha: aquela em que o SAP está de pé, recebe o documento e não consegue lançar o pedido, porque falta um cadastro ou um período está fechado. É uma proteção valiosa, e não é a da manutenção.

A documentação do integrador da própria SAP trata a escolha com clareza. Se o remetente sabe tentar de novo, ele cuida da entrega. Se não sabe, o integrador precisa de uma fila gravada no meio [@sapeo]. Em nenhum dos dois casos o formato resolve sozinho.

```svg alt="Rede envia para o integrador, que guarda três envelopes; a ligação com o SAP desligado está cortada" legenda="Siga o envelope. O SAP desligado não guarda nada: quem protege o pedido é o disco do meio, e ele precisa de dono."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">22h05</text><rect x="14" y="40" width="108" height="104" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="68" y="64" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Rede</text><rect x="146" y="40" width="108" height="104" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="64" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Integrador</text><rect x="278" y="40" width="108" height="104" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="332" y="64" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">SAP</text><path d="M122 92H144" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M138 87l6 5l-6 5" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M254 92H276" fill="none" stroke="#fb8b8b" stroke-width="2"/><path d="M260 85l10 14M270 85l-10 14" fill="none" stroke="#fb8b8b" stroke-width="2"/><rect x="170" y="76" width="26" height="18" rx="2" fill="#facc15"/><path d="M170 76l13 10l13 -10" fill="none" stroke="#0b1220" stroke-width="1.6"/><rect x="182" y="90" width="26" height="18" rx="2" fill="#facc15"/><path d="M182 90l13 10l13 -10" fill="none" stroke="#0b1220" stroke-width="1.6"/><rect x="194" y="104" width="26" height="18" rx="2" fill="#facc15"/><path d="M194 104l13 10l13 -10" fill="none" stroke="#0b1220" stroke-width="1.6"/><text x="332" y="98" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="400">desligado</text><text x="68" y="98" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">envia</text><circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M122 92H144"/></circle><text x="200" y="176" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">o disco com o pedido fica aqui</text><path d="M200 160V148" fill="none" stroke="#34d399" stroke-width="2"/><text x="200" y="206" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">dono, alarme de idade,</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">espaço para 3.000</text></svg>
```

O conserto na folha da Aroeira é uma linha a mais: *"IDoc, com fila no integrador; a fila tem dono, alarme de idade e espaço para uma noite inteira"*. São 600 pedidos por hora e uma hora fora do ar. Se a manutenção passar da hora prevista e a noite toda se perder, são 3.000. A fila precisa caber nos 3.000, e não nos 600.

## Perguntar ou ser avisada: a conta
Cássia propôs consultar a lista a cada 5 segundos. Nair recusou de cabeça, com um argumento que soa certo: quase todas as respostas seriam "nada mudou". Vale conferir. Suponha que as liberações cheguem ao acaso, em média 10 por minuto, só com o galpão aberto.

::: lema Consultas vazias e atraso médio
Se as novidades chegam ao acaso com média $\lambda$ por minuto, e alguém pergunta a cada $T$ minutos, então a chance de uma consulta voltar vazia é $e^{-\lambda T}$, e cada novidade espera em média $T/2$ até ser vista.
:::
::: demonstracao
Chegadas ao acaso com média $\lambda$ formam um processo de Poisson. O número delas em um intervalo de tamanho $T$ tem média $\lambda T$, e a chance de ser zero é $e^{-\lambda T}$. Dado que uma chegada caiu no intervalo, ela pode ter caído em qualquer ponto dele com a mesma chance. A espera até a próxima consulta vai de 0 a $T$, de modo uniforme, e a média é $T/2$.
:::

```python rodar
from math import exp

por_minuto = 10
horas_abertas = 8
print("intervalo  consultas  vazias  aviso chega em (média)")
for segundos in (5, 30, 60, 300):
    por_dia = 86_400 // segundos
    abertas = por_dia * horas_abertas / 24
    vazias = por_dia - abertas + abertas * exp(-por_minuto * segundos / 60)
    print(f"{segundos:>6} s {por_dia:>10} {vazias / por_dia:>7.0%} {segundos / 2:>10.1f} s")
chance = exp(-por_minuto * 5 / 60)
print(f"com o galpão aberto, a cada 5 s: {chance:.0%} vazias")
```

A última linha contraria o argumento. **Com o galpão aberto, só 43% das consultas a cada 5 segundos voltam vazias.** Mais da metade traz trabalho. O número de 81% aparece porque o programa continua perguntando de madrugada, quando não há ninguém para liberar nada. Desligar a consulta fora do expediente elimina 11.520 das 17.280 sem mudar de tecnologia.

A escolha não está perdida para o evento. Ela só precisa de um argumento melhor.

## O ponto em que a resposta vira
Ponha preço nas duas coisas. Uma consulta custa $c$. Um aviso custa $e$, já contando a busca do detalhe que ele provoca. Cada minuto de atraso de cada novidade custa $h$.

::: teorema Muita novidade favorece perguntar
Escolhendo o melhor intervalo, perguntar custa $\sqrt{2ch\lambda}$ por minuto. Avisar custa $e\lambda$. Perguntar sai mais barato exatamente quando $\lambda > 2ch/e^2$.
:::
::: demonstracao
Perguntando a cada $T$, há $1/T$ consultas por minuto, e as $\lambda$ novidades por minuto esperam $T/2$ cada. O custo é
$$ f(T) = \frac{c}{T} + \frac{h\lambda T}{2} $$
A soma de dois termos positivos de produto fixo é mínima quando eles são iguais. O produto é $ch\lambda/2$, então o mínimo é $2\sqrt{ch\lambda/2} = \sqrt{2ch\lambda}$, com $T^* = \sqrt{2c/(h\lambda)}$. Comparando, $\sqrt{2ch\lambda} < e\lambda$ equivale a $2ch < e^2\lambda$.
:::

O custo de avisar cresce em linha reta. O de perguntar cresce com a raiz quadrada, porque uma pergunta traz várias novidades juntas. Por isso a reta sempre acaba passando a curva.

```python rodar
from math import sqrt

pergunta = 1.0  # custo de uma consulta que traz a lista
aviso = 1.5  # custo de um aviso mais a busca dele


def perguntando(por_minuto, atraso):
    intervalo = sqrt(2 * pergunta / (atraso * por_minuto))
    return intervalo, sqrt(2 * pergunta * atraso * por_minuto)


print("atraso custa  avisos/min  perguntar a cada  custo  avisar")
for atraso in (0.5, 10):
    for por_minuto in (0.1, 1, 10, 60):
        cada, custo = perguntando(por_minuto, atraso)
        print(
            f"{atraso:>12} {por_minuto:>11} {cada * 60:>14.0f}"
            f" s {custo:>6.1f} {aviso * por_minuto:>7.1f}"
        )
```

Os custos são inventados: a consulta vale 1, e o aviso com a busca, 1,5. Leia a linha de 10 avisos por minuto com atraso caro. As duas opções quase empatam: 14,1 contra 15. No caso da Aroeira, **o custo de processamento não decide**.

O que decide então? Três fatos que a fórmula deixou fora. O galpão fica 16 horas fechado, e o aviso não custa nada nesse tempo. O atraso máximo pesa mais que o médio, porque um caminhão espera na doca. E amanhã a portaria e a cobrança vão querer a mesma notícia. Com avisos, o SAP a emite uma vez. Com consultas, cada interessada repete a pergunta.

O teorema supõe chegadas ao acaso e atraso com custo proporcional ao tempo. Liberações em rajada, dez de uma vez quando um lote fecha, favorecem ainda mais a pergunta. Cho e Garcia-Molina estudaram a versão geral do problema, a de manter cópias atualizadas de fontes que mudam sozinhas, com dados de 270 sites por mais de quatro meses [@cho2000]. Lemos só o resumo; ele mostra que a regra de quando perguntar muda bastante a atualidade da cópia.

::: limite O aviso também precisa dormir em algum lugar
O serviço de eventos da SAP tem tetos publicados: 1 MB por mensagem e 2 GB para tudo o que estiver guardado em todas as filas [@sapeventmesh]. Com avisos de 2 KB, esses 2 GB comportam um milhão deles, mais de dois meses do galpão funcionando sem parar. Com avisos gordos, de 50 KB, que já trazem a entrega inteira, comportam 40 mil: menos de três dias. A escolha entre aviso magro e gordo é também uma escolha de quanto tempo quem escuta pode ficar fora do ar. Os tetos foram lidos em 30 de dezembro de 2026 e mudam.
:::

## A cópia senta nas cadeiras da loja
Nair parou o pedido de Biel por causa da regra. Suponha que a regra não existisse. Ainda haveria um motivo, e ele se calcula.

Um servidor SAP atende chamadas com um número fixo de processos. Cada chamada RFC ocupa um processo de diálogo enquanto roda, e os mesmos parâmetros controlam quantos pedidos HTTP podem ser atendidos ao mesmo tempo [@saprecursosrfc]. Um deles reserva lugares para as pessoas que usam as telas. O exemplo da documentação: com 10 processos e 3 reservados, as chamadas de fora ocupam no máximo 7 [@sapreserva].

A reserva protege as telas. **Ela não protege a loja da cópia**, porque a loja também chega por HTTP. As duas disputam as mesmas 7 cadeiras.

::: definicao A fila com $c$ cadeiras
Chamadas chegam ao acaso, em média $\lambda$ por segundo, e cada uma dura em média $s$ segundos. A carga é $a = \lambda s$. Se $a < c$, a chance de uma chamada achar todas as cadeiras ocupadas é a fórmula C de Erlang:
$$ C(c,a) = \frac{\dfrac{a^c}{c!}\cdot\dfrac{c}{c-a}}{\displaystyle\sum_{k=0}^{c-1}\frac{a^k}{k!} + \frac{a^c}{c!}\cdot\frac{c}{c-a}} $$
e a espera média na fila é $C(c,a)\, s/(c-a)$. Se $a \ge c$, a fila cresce sem limite.
:::

::: demonstracao
Suponha durações com distribuição exponencial. Seja $p_k$ a fração do tempo com $k$ chamadas presentes, contando a fila. Em equilíbrio, a subida de $k-1$ para $k$ acontece tantas vezes quanto a descida: $\lambda p_{k-1} = \min(k,c)\,p_k/s$. Logo $p_k = p_0\, a^k/k!$ até $k=c$, e daí em diante cada passo multiplica por $a/c$. Se $a<c$, a soma dos estados com $k \ge c$ é uma progressão geométrica: $p_0\,\frac{a^c}{c!}\cdot\frac{c}{c-a}$. Dividir pela soma de todos os estados dá $C(c,a)$. Quem encontra as cadeiras cheias espera, em média, $s/(c-a)$: a fila escoa a $c/s$ por segundo e recebe $\lambda$. Se $a \ge c$, a progressão não converge, e não existe equilíbrio.
:::

As durações reais não são exponenciais, e o modelo serve para ver a forma, e não a segunda casa decimal. Para a loja, use 4 consultas por segundo, de meio segundo cada: carga 2. A cópia abre várias chamadas em paralelo para terminar antes do amanhecer e mantém todas ocupadas.

```python rodar
from math import factorial


def espera(cadeiras, por_segundo, dura):
    carga = por_segundo * dura
    if cadeiras <= carga:
        return None
    todas = carga**cadeiras / factorial(cadeiras) * cadeiras / (cadeiras - carga)
    antes = sum(carga**k / factorial(k) for k in range(cadeiras))
    chance = todas / (antes + todas)
    return chance, chance * dura / (cadeiras - carga)


teto = 7  # 10 processos menos 3 reservados às telas
print("cópia ocupa  sobram  espera na fila  tempo médio")
for copia in range(6):
    r = espera(teto - copia, por_segundo=4, dura=0.5)
    if r:
        texto = f"{r[0]:>13.0%} {0.5 + r[1]:>11.2f} s"
    else:
        texto = "   a fila cresce sem parar"
    print(f"{copia:>11} {teto - copia:>7} {texto}")
```

Repare na forma do estrago. A cópia pode tomar três cadeiras, e a loja quase não sente: 0,54 segundo. Com quatro, 44% das consultas já esperam. Com cinco, a fila nunca mais esvazia, e Janaína perde a cliente. **Entre "funciona" e "parou" há uma cadeira de diferença.**

```svg alt="Quatro linhas de sete cadeiras; a cópia ocupa 0, 3, 4 e 5; a resposta da loja vai de 0,50 a 0,54, 0,72 e para" legenda="Cadeira com X é da cópia. Compare a segunda linha com a última: duas cadeiras separam quase nada de tudo."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">cópia</text><text x="92" y="26" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">loja</text><text x="386" y="26" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">resposta</text><rect x="16" y="42" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="56" y="42" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="96" y="42" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="136" y="42" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="176" y="42" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="216" y="42" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="256" y="42" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="386" y="63" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">0,50 s</text><rect x="16" y="88" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M24 96l14 14M38 96l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="56" y="88" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M64 96l14 14M78 96l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="96" y="88" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M104 96l14 14M118 96l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="136" y="88" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="176" y="88" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="216" y="88" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="256" y="88" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="386" y="109" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">0,54 s</text><rect x="16" y="134" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M24 142l14 14M38 142l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="56" y="134" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M64 142l14 14M78 142l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="96" y="134" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M104 142l14 14M118 142l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="136" y="134" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M144 142l14 14M158 142l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="176" y="134" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="216" y="134" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="256" y="134" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="386" y="155" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">0,72 s</text><rect x="16" y="180" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M24 188l14 14M38 188l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="56" y="180" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M64 188l14 14M78 188l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="96" y="180" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M104 188l14 14M118 188l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="136" y="180" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M144 188l14 14M158 188l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="176" y="180" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M184 188l14 14M198 188l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="216" y="180" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="256" y="180" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="386" y="201" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">para</text></svg>
```

Isso explica por que o teste de Biel não provou nada. Ele copiou um milhão de linhas, com poucas chamadas em paralelo, em uma tarde tranquila. A tabela dele teria parado na linha do 2. É também um motivo técnico plausível para uma regra que proíbe cópia em massa pela porta das consultas. A política da SAP diz querer proteger estabilidade e acesso equilibrado [@sapapipolicy]. O modelo mostra que o risco existe; ele não mostra que era o único motivo.

## O limite por hora é de todos ao mesmo tempo
As cadeiras limitam quantas chamadas rodam **juntas**. Muitos serviços limitam também quantas passam **por hora**, e a política da SAP diz que esses limites são definidos API por API [@sapapipolicy, seção 2.1]. Suponha, para a aula, um teto de 6.000 chamadas por hora na conta da cooperativa.

| Quem chama | Chamadas por hora | Sobra do teto |
|---|---|---|
| Loja, no movimento normal | 1.200 | 4.800 |
| Separação, a cada 5 segundos | 720 | 4.080 |
| Rede parceira, um pedido por chamada | 600 | 3.480 |
| Loja, no sábado antes do Dia das Mães | mais 2.400 | 1.080 |
| Rede, reenviando três vezes cada pedido que falhou | mais 1.800 | **falta: −720** |

Cada linha, sozinha, passaria em qualquer revisão. A soma estoura no pior dia, e a recusa atinge quem chamar na hora errada, e não quem gastou mais. O caixa da loja pode ouvir "tente mais tarde" por causa do reenvio da rede.

Duas providências cabem na folha de decisão. Some os piores dias, e não as médias. E dê a cada ligação a sua fatia, contada do lado de cá, para que a rede esgote a parte dela antes de tocar na da loja. O recuo de quem reenvia é assunto de [aula:dlq].

## Juntar pedidos em um pacote só
A rede manda 600 pedidos por hora. Precisa abrir 600 conversas? Cada envio tem um custo fixo, de abrir a ligação e registrar a chegada. Juntar vários pedidos em um envio divide esse custo e faz o primeiro esperar pelo último.

```python rodar
por_hora = 600
abrir = 2.0  # segundos por envio, com qualquer tamanho
cada = 0.3  # segundos por pedido dentro do envio

print("pedidos por envio  trabalho por hora  espera média")
for tamanho in (1, 5, 20, 100):
    envios = por_hora / tamanho
    trabalho = envios * abrir + por_hora * cada
    espera = (tamanho - 1) / 2 * 3600 / por_hora
    print(f"{tamanho:>17} {trabalho / 60:>14.1f} min {espera / 60:>9.1f} min")
```

Os tempos são inventados. A forma da tabela, não: o maior ganho está nos primeiros passos. De 1 para 5 pedidos por envio, o trabalho cai de 23 para 7 minutos, e a espera média sobe 12 segundos. De 20 para 100, quase nada melhora, e a espera fica cinco vezes maior.

Aqui a conta encontra uma cláusula pequena da documentação. No adaptador de IDoc do integrador da SAP, há dois tipos de conteúdo. O que aceita **vários** documentos por envio não oferece processamento exatamente uma vez. O que oferece essa garantia leva um por vez [@sapidocadapter]. Quem junta pedidos para economizar muda também a terceira resposta da definição, a da repetição, e pode não perceber.

A saída existe: juntar e reconhecer repetidos em quem recebe, como faz [aula:sapidoc]. O que não serve é descobrir a troca em janeiro, na primeira noite em que um pacote de 20 for reenviado inteiro porque o vigésimo falhou.

# linhas
## A permissão não é um critério entre outros
É comum pôr as opções em uma planilha: notas de zero a dez, um peso para cada critério, soma no fim. Se a permissão entrar como mais uma coluna, a planilha pode recomendar o proibido. E isso não é descuido de quem escolheu os pesos.

::: teorema Somar pontos deixa comprar a permissão
Dê notas de 0 a 10 e pesos positivos que somam 1. Seja $w$ o peso da permissão, com nota 10 para o permitido e 0 para o proibido. Só há garantia de que nenhuma opção proibida vença qualquer opção permitida quando $w > 1/2$.
:::
::: demonstracao
A melhor opção proibida imaginável tem nota 10 em tudo, menos na permissão: soma $10(1-w)$. A pior opção permitida tem zero em tudo, menos na permissão: soma $10w$. A proibida nunca vence exatamente quando $10w > 10(1-w)$, ou seja, $w > 1/2$. Para $w \le 1/2$, esse par é um contraexemplo ou um empate.
:::

Dar mais da metade do peso à permissão resolve, e estraga o resto: prazo, custo e volume passam a dividir a outra metade. Faça a pergunta antes, como filtro. Só compare o que sobrou.

```python rodar
from itertools import product

notas = {  # pronta, barata, volume, permitida
    "API da loja": (10, 9, 4, 0),
    "rota de extração": (4, 5, 9, 10),
    "planilha à mão": (7, 8, 1, 10),
}


def vencedoras(opcoes, total=20):
    conta = dict.fromkeys(opcoes, 0)
    for pesos in product(range(total + 1), repeat=4):
        if sum(pesos) != total:
            continue
        soma = {nome: sum(p * n for p, n in zip(pesos, ns)) for nome, ns in opcoes.items()}
        conta[max(soma, key=soma.get)] += 1
    return conta


def mostrar(titulo, conta):
    print(titulo)
    for nome, vezes in conta.items():
        print(f"  {nome:<17}{vezes / sum(conta.values()):>5.0%}")


mostrar("somando pontos:", vencedoras(notas))
podem = {nome: ns for nome, ns in notas.items() if ns[3] > 0}
mostrar("permissão primeiro:", vencedoras(podem))
```

O programa experimenta todas as combinações de pesos em passos de 5% para o pedido da análise, com notas inventadas. Somando pontos, a API da loja vence em 30% das combinações. Três pessoas razoáveis, com pesos razoáveis, poderiam aprová-la em ata. Com o filtro, ela não chega à comparação, e a conversa que sobra é a útil: rota própria ou planilha à mão.

O filtro tem um custo, e convém dizê-lo. Ele supõe que a resposta "pode ou não pode" seja clara. Quando é duvidosa, o filtro vira uma pergunta com prazo e destinatário, e não um não. As aulas [aula:ponderar] e [aula:matrizestilo] tratam do que fazer com os critérios que admitem troca.

```svg alt="À esquerda, a API da loja vence em 30% dos pesos, a rota própria em 44 e a planilha em 26; à direita, a API da loja não entra, e as outras ficam com 52 e 48" legenda="Cada barra é a parte das combinações de pesos em que a opção vence. À esquerda, o proibido ainda ganha às vezes."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="100" y="24" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">somando pontos</text><text x="300" y="24" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">filtro antes</text><path d="M200 12V238" fill="none" stroke="#475569" stroke-width="2"/><text x="14" y="56" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">API da loja</text><rect x="14" y="64" width="72" height="20" rx="4" fill="#fb8b8b"/><text x="92.0" y="80" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">30%</text><text x="214" y="56" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="400">API da loja</text><text x="214" y="80" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">não entra</text><text x="14" y="118" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">rota própria</text><rect x="14" y="126" width="106" height="20" rx="4" fill="#6aaeff"/><text x="125.6" y="142" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">44%</text><text x="214" y="118" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">rota própria</text><rect x="214" y="126" width="125" height="20" rx="4" fill="#34d399"/><text x="344.8" y="142" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">52%</text><text x="14" y="180" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">planilha</text><rect x="14" y="188" width="62" height="20" rx="4" fill="#6aaeff"/><text x="82.4" y="204" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">26%</text><text x="214" y="180" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">planilha</text><rect x="214" y="188" width="115" height="20" rx="4" fill="#34d399"/><text x="335.2" y="204" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">48%</text></svg>
```

## Linha 1, a loja: dois segundos têm dono
"No máximo 2 segundos" soa como um número só. Ele se divide entre a rede sem fio da loja, o programa do caixa, o caminho até o SAP, a fila das cadeiras e a consulta. Escreva a divisão, e a discussão muda de tom. Se 1,5 segundo já foi gasto antes de o SAP ouvir a pergunta, trocar OData por RFC economiza uma parte pequena de meio segundo.

A pergunta que quase ninguém faz é a do dia ruim: **o que Janaína diz à cliente quando a resposta não vem?** "Volte amanhã" e "tinha 6 potes às 14h" são desenhos diferentes. O segundo pede uma cópia local do saldo, com a hora escrita. Uma consulta pode ser repetida sem medo: o padrão do HTTP classifica a leitura como segura, e a repetição tem o mesmo efeito pretendido de uma só [@rfc9110, seção 9.2.2].

## Linha 2, a rede parceira: gravar por OData pede um número
Reenviar uma leitura não faz mal. Reenviar a **criação** de um pedido faz dois pedidos. O mesmo padrão deixa a criação, o `POST`, fora da lista dos métodos que se pode repetir com segurança [@rfc9110, seção 9.2.2].

A comunidade do OData escreveu um complemento para isso. Quem chama manda um identificador do pedido de repetição e a data do primeiro envio. O servidor executa uma vez e devolve a mesma resposta às seguintes [@odatarepete, seção 3.1]. O detalhe da data mostra experiência: ela existe porque o servidor joga fora os identificadores antigos. Se a repetição vier de um tempo que ele já esqueceu, ele é obrigado a devolver erro, em vez de arriscar [@odatarepete, seções 3.1.2 e 5].

É um complemento, e um serviço pode não o oferecer. A pergunta para a folha é concreta: *esta API aceita um identificador de repetição, e por quantos dias o lembra?* Se ninguém souber responder, a resposta para fins de projeto é não.

## Linha 3, a separação: um aviso que não diz tudo
O material da SAP conta que o S/4HANA expõe perto de 600 eventos prontos do tipo notificação, documentados na lista pública [@sapeventos]. Notificação é o aviso magro: diz qual entrega mudou, e não como ela ficou.

O aviso magro tem uma propriedade que passa despercebida. Quem o recebe busca o detalhe **depois**, e vê a entrega como ela está naquele momento, e não como estava quando o aviso nasceu. Se a entrega 88 foi liberada às 10h00 e cancelada às 10h01, o programa que atrasou lê "cancelada" ao tratar o aviso de "liberada". Para separar potes, isso é ótimo. Para contar quantas liberações houve no dia, está errado.

O mesmo material avisa que emitir eventos põe carga no sistema de origem [@sapeventos]. Um evento pedido "para o caso de alguém precisar" é trabalho feito todos os dias para ninguém.

## Linha 4, a balança: o que a função chama por dentro
A função da balança é da cooperativa. A política permite que clientes usem interfaces próprias em instalação própria e em nuvem privada [@sapapipolicy, seção 1.2]. A apresentação que a SAP fez aos grupos de usuários completa: as chamadas que esse código faz às interfaces da SAP continuam sujeitas às regras, e ele não pode servir de atalho para saída de dados em massa [@sapapivisao, p. 11].

A regra é transitiva, e isso muda o que se revisa. Uma lista de interfaces que mostre só a porta de fora diz "função própria, permitida". O problema mora um andar abaixo.

| O que a função faz por dentro | Leitura |
|---|---|
| Lê e grava tabelas da cooperativa | Dentro da casa |
| Chama uma função publicada, para o fim documentado | Permitido |
| Chama uma função interna da SAP, que ninguém publicou | Terreno sem promessa: pode mudar sem aviso |
| Devolve qualquer tabela que o chamador pedir | É uma porta geral disfarçada de balança |

A última linha merece atenção de segurança. Uma função que recebe o nome de uma tabela e devolve o conteúdo parece econômica: uma só atende a todos. Ela também apaga a diferença entre quem pode ver pedidos e quem pode ver salários.

## Linha 5, a análise: por que "somente leitura" não acalma
Biel tem um argumento sério: "eu só leio, não estrago nada". A seção anterior mostrou o que a leitura estraga: a cadeira. Há um segundo custo. Uma cópia feita por páginas leva horas, e nesse tempo os pedidos mudam. A página 1 é das 22h, e a 40.000 é das 4h.

O protocolo OData prevê remédios: ler tudo como em um retrato do mesmo instante, ou pedir ao servidor um endereço que devolva só as mudanças desde a última leitura. Os dois são opcionais, e o cliente precisa descobrir se o serviço os oferece [@odata401, seções 8.2.6 e 11.3]. Quem copia sem isso obtém uma fotografia em que cada pessoa piscou em uma hora.

## E se quem chama for um agente?
A diretoria quer um agente que descubra sozinho quais interfaces chamar. A parte curta mandou parar. Vale entender o que muda, porque o pedido vai voltar.

Nas cinco linhas da folha, alguém escreveu **antes** a sequência de chamadas. Otávio sabe que a loja faz uma consulta por cliente. Com um agente, a sequência nasce na hora. Isso mexe em três das seis respostas. O **volume** deixa de ser previsível: uma pergunta mal entendida pode virar duzentas leituras. A **repetição** ganha um autor novo, que tenta de novo com outras palavras e outros parâmetros, de modo que nenhum identificador de reenvio o reconhece. E a **permissão** já não se resolve lendo a lista de chamadas, porque a lista não existe até acontecer.

A SAP oferece caminhos para isso. Um deles transforma funções RFC escolhidas em ferramentas para agentes, atrás de um portão que limita e registra. Entre os pré-requisitos está liberar funções que **procuram** outras funções e a que **confirma gravações** [@sapmcprfc]. A segunda merece uma reunião. Quem libera a confirmação deu ao agente o poder de tornar permanente o que ele fez.

Um primeiro passo que cabe na folha: o agente lê, por no máximo um número combinado de chamadas por conversa, em nome da pessoa que perguntou. Ele propõe a gravação, e a pessoa grava. Escreva também o que faria a cooperativa dar o passo seguinte, com medida: quantas propostas seguidas uma pessoa aceitou sem corrigir, e o que custaram as que corrigiu.

## Ler a política como quem vai cumpri-la
O documento tem duas páginas. Vale lê-lo inteiro, com três perguntas na margem: o que está claro, o que depende e a quem perguntar.

| O que a política diz, em resumo | O que está claro | O que fica por perguntar |
|---|---|---|
| API publicada serve ao uso documentado (1.1) | A loja consultar saldo | Onde está escrito o uso de cada API que usamos? |
| Interface não publicada não deve ser chamada, salvo exceção (1.2) | Função nova: não começar por aí | O que fazer com as antigas, em uso há anos? |
| Limites de taxa e de saída são por API (2.1) | Existem | Quais são os nossos, e quem os acompanha? |
| Cópia em larga escala só pelas rotas indicadas (2.2.2) | 40 milhões por noite, não | 5 mil linhas por hora são larga escala? |
| Agente que planeja chamadas só em arquiteturas endossadas (2.2.2) | Agente livre, não | Um assistente que sugere e uma pessoa que clica? |
| A SAP pode reduzir, suspender ou encerrar o acesso (3) | O risco é da operação, e não só do contrato | Com que aviso? |

A segunda linha tem uma dificuldade real, e convém não a esconder. A política diz que as interfaces não publicadas **não devem** ser usadas. A apresentação de maio, da mesma empresa, diz que o uso delas é por conta e risco do cliente, que a política não invalida em bloco as ligações antigas e que, até ali, só uma interface específica tinha sido declarada proibida [@sapapivisao, p. 8, 12 e 31]. São dois tons. O documento que integra a documentação do produto é o primeiro; a apresentação mostra como a empresa diz que vai aplicá-lo.

Quem usa o produto notou a folga. A DSAG, associação de usuários de língua alemã, disse em abril de 2026 que falta clareza sobre o valor contratual da política, sobre quais APIs são afetadas e sobre o que conta como uso justo, e pediu que as mudanças não sejam retroativas [@dsagapi2026]. A associação também tem lado: representa clientes, e o interesse deles é pagar menos e mudar menos.

Para o Brasil, há uma lei que costuma aparecer nessa conversa. A Lei do Software diz que não ofende os direitos do titular a integração de um programa a um sistema aplicativo ou operacional, quando ela é tecnicamente indispensável às necessidades do usuário, mantém as características essenciais e serve só a quem a fez [@lei9609, art. 6º, IV]. Isso trata de direito autoral. Não diz se um contrato de nuvem pode limitar chamadas por hora, nem se a sua integração é "indispensável". Se a dúvida valer dinheiro, a pergunta é do jurídico, com o contrato na mão.

## Em nome de quem a chamada entra
Há uma pergunta que atravessa as cinco linhas e que o time esqueceu. Quando a loja consulta o saldo, o SAP vê **Janaína** ou vê um usuário chamado `LOJA`?

Os dois desenhos existem. Com um usuário técnico, a ligação é estável, boa de vigiar por volume e cega: o registro diz que a loja leu, e não quem. Com a identidade da pessoa levada até o fim, o SAP aplica as permissões dela e registra o nome. O preço aparece em detalhes de configuração. No adaptador RFC da SAP, por exemplo, levar a identidade da pessoa obriga a abrir uma conexão nova a cada chamada [@saprfcadapter]. Aquele custo fixo do pacote, que a conta da seção anterior tentou dividir, volta inteiro.

Uma regra de trabalho, que é da aula: identidade da pessoa quando a resposta depende de quem pergunta, ou quando alguém precisará explicar uma gravação; usuário técnico, um **por ligação**, no resto. Um usuário só para todas as integrações junta os dois defeitos. Ninguém sabe quem fez, e desligar a cópia de Biel desliga a loja.

## A folha de decisão, preenchida
Uma decisão de interface cabe em uma página por ligação. Esta é a da rede parceira, com números inventados:

| Campo | Conteúdo |
|---|---|
| Fim | Receber pedidos de venda da rede. Nada além disso |
| Permissão | Uso documentado da interface de pedidos; conferido em 30/12/2026 por Otávio, com o endereço da página |
| Identidade | Usuário técnico só desta ligação; pode criar pedido, e não pode ler salário |
| Espera | A rede não espera o lançamento; recebe "guardado" em até 5 segundos |
| Guarda | Fila do integrador, com 3 dias de espaço. Dono: Otávio; reserva: Lia |
| Repetição | Parceiro mais número do pedido, reconhecido em quem recebe |
| Ordem | Só entre mudanças do mesmo pedido |
| Volume | 600 por hora; pior noite medida, 1.100 |
| Quando para | Alarme aos 15 minutos de idade; às 6h, Cássia recebe a lista do que faltou |
| Revisão | Se a política ou a edição mudar, se a rede passar de 2.000 por hora, ou em 12 meses |

Três campos dessa folha não falam de tecnologia: o fim, o dono e a revisão. São os que faltam com mais frequência, e os que alguém vai procurar no dia do problema.

# quebre
## O conserto certo pode não existir no seu produto
A parte curta conserta o problema das 22h com o RFC transacional. Otávio foi configurar isso no integrador e parou em uma linha da documentação: o adaptador RFC daquele serviço oferece a variante síncrona, e a transacional **não é suportada** nos ambientes que ele usa [@saprfcadapter].

Nada na teoria estava errado. A família RFC tem a variante, e o produto do meio não a oferece. A garantia de uma ligação é a do **pior trecho**, e não a do trecho mais bonito. Uma chamada transacional de SAP para SAP, seguida de uma chamada síncrona do integrador para a rede, tem a guarda da segunda.

Por isso, a coluna "guarda" da folha de decisão se preenche por trecho. Entre a rede e o integrador, quem guarda? Dentro do integrador, onde? Entre ele e o SAP, quem repete? No caso da Aroeira, a resposta que sobrou foi a fila gravada no integrador e o adaptador de IDoc, que sabe reconhecer repetição quando recebe sempre o mesmo identificador [@sapidocadapter].

```svg alt="Dois caminhos de três lugares; no primeiro, o segundo trecho não guarda e o caminho inteiro não guarda; no segundo, os dois trechos guardam" legenda="Olhe o trecho tracejado. Ele sozinho decide a garantia do caminho de cima."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><rect x="14" y="18" width="86" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="57" y="43" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">SAP A</text><rect x="150" y="18" width="86" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="193" y="43" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">integrador</text><rect x="300" y="18" width="86" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="343" y="43" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">rede</text><path d="M100 38H150" fill="none" stroke="#34d399" stroke-width="2" /><path d="M236 38H300" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 5"/><text x="125" y="80" font-size="15" text-anchor="middle" fill="#34d399" font-weight="400">guarda</text><text x="268" y="80" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="400">não guarda</text><text x="200" y="108" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">o caminho não guarda</text><rect x="14" y="136" width="86" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="57" y="161" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">SAP A</text><rect x="150" y="136" width="86" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="193" y="161" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">integrador</text><rect x="300" y="136" width="86" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="343" y="161" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">rede</text><path d="M100 156H150" fill="none" stroke="#34d399" stroke-width="2" /><path d="M236 156H300" fill="none" stroke="#34d399" stroke-width="2"/><text x="125" y="198" font-size="15" text-anchor="middle" fill="#34d399" font-weight="400">guarda</text><text x="268" y="198" font-size="15" text-anchor="middle" fill="#34d399" font-weight="400">fila em disco</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">o caminho guarda</text></svg>
```

## Quem tem força escolhe a porta
A folha de cinco linhas dá a impressão de que a cooperativa decide. Com a rede parceira, ela mal opina. A rede compra de centenas de fornecedores e tem um jeito de mandar pedidos.

Paul Hart e Carol Saunders trataram disso em 1997, sobre a troca eletrônica de documentos entre empresas, o EDI. Quem tem mais força consegue que o parceiro adote o sistema. A forma de usar a força importa: a coerção deixa o lado fraco mais exposto, e essa sensação depois **limita** o quanto os dois aproveitam a ligação [@hart1997]. É um argumento teórico, e lemos o resumo.

Frederick Riggins e Tridas Mukhopadhyay viram o outro lado da mesma moeda em dois sistemas criados por compradores. O ganho do comprador dependia de como o fornecedor ligava a novidade **por dentro**, e o fornecedor muitas vezes não tinha motivo para se esforçar [@riggins1994]. Também só lemos o resumo.

Karine Ferreira encontrou as duas coisas em empresas de alimentos no Brasil. Em uma delas, a troca eletrônica começou por exigência de grandes clientes, e depois a própria empresa passou a sugeri-la a outros [@ferreira2005, p. 101]. Em outra, os pedidos chegavam em formato eletrônico e eram **redigitados** no sistema, porque nada ligava uma coisa à outra. Ela usava a tecnologia sobretudo para atender à exigência do cliente [@ferreira2005, p. 133, 136]. São estudos de caso, com poucas empresas e relatos de quem trabalha nelas.

Vale comparar com uma terceira empresa do mesmo estudo, em que a ligação ia até o fim. Doze pessoas processavam cerca de 300 pedidos por dia. Depois da troca eletrônica ligada ao sistema, nove passaram a processar perto de mil, e os erros de digitação, estimados em 30% antes, quase sumiram [@ferreira2005, p. 124]. São números de quem trabalha lá, sem grupo de comparação, e outras coisas podem ter mudado no período. Ainda assim, as duas empresas receberam o **mesmo formato**. O que as separa é o último trecho, aquele entre o arquivo que chegou e o pedido lançado. É ele que as reuniões sobre tecnologia costumam deixar para a fase dois.

O desenho que nasce daí é modesto. Aceite a porta da rede na borda e não a deixe entrar. Um tradutor recebe o formato dela e entrega o formato da casa. Quando chegar a segunda rede, com outra porta, muda o tradutor. É o assunto de [aula:acl]. E negocie o que ainda é negociável, que costuma ser pouco e valioso: um identificador que não mude no reenvio, um contato às 22h e um aviso antes de mudar o formato.

## A regra pode mudar enquanto você constrói
Biel perguntou, com razão, se valia a pena redesenhar tudo por causa de um documento de abril. E se ele mudar?

Existe um caso público de regra que mudou, estudado de perto. Ben Eaton e colegas leram 4.664 textos de blogs sobre 30 recursos de fronteira do iPhone [@eaton2015, p. 217]. Em abril de 2010, a Apple alterou o contrato de quem programava para o aparelho e proibiu aplicativos traduzidos por ferramentas de terceiros. Uma grande fabricante de ferramentas protestou, e a imprensa noticiou interesse da autoridade de concorrência dos Estados Unidos. Em setembro do mesmo ano, a proibição caiu [@eaton2015, p. 227-229].

Seria fácil concluir "espere, que eles recuam". O mesmo estudo desfaz a conclusão. Outra regra da mesma época, a que restringia o acesso das editoras aos dados de quem assinava, resistiu à pressão e ficou [@eaton2015, p. 234]. A tese de doutorado que deu origem ao trabalho examinou 45 inovações contestadas e defende que a dona da plataforma não decide sozinha o limite do permitido [@eatontese2012]. Dela lemos só o resumo.

O que isso ensina à Aroeira? Que a regra tem três futuros: endurecer, afrouxar e ficar. Construir apostando em um deles é a escolha frágil. Uma arquitetura prudente responde a duas perguntas. Quanto custaria **sair** desta porta em três meses? E quem, na casa, lê a versão nova quando ela sai? A segunda custa meia hora por trimestre e costuma não ter nome ao lado.

A economia tem um nome para o medo de Biel. Quem investe em algo que só serve a um fornecedor fica exposto a uma mudança de condições depois que o investimento foi feito. As aulas [aula:custotransacao] e [aula:lockin] cuidam da teoria. Aqui vale a medida prática: **conte quantas linhas de código sabem que do outro lado há um SAP**. Se são todas, a mudança de regra atinge tudo. Se estão em um tradutor só, atinge um lugar.

::: debate Proteger a plataforma ou proteger o negócio dela?
A SAP justifica a política com estabilidade, segurança e o crescimento do tráfego de agentes automáticos [@sapapivisao, p. 5 a 8]. A associação de usuários aceita a preocupação e teme custo novo, dependência e projetos interrompidos [@dsagapi2026]. Os dois textos têm interesse no assunto.

Um estudo independente ajuda a enquadrar. Wareham, Fox e Cano fizeram 31 entrevistas em torno de um grande fabricante de ERP, que não nomeiam, com gente da empresa, parceiros e clientes, entre 2007 e 2010. Encontraram três tensões permanentes: padrão contra variedade, controle contra autonomia, coletivo contra individual [@wareham2014, p. 3, 19]. A tese deles é que esses pares não se resolvem; administram-se. Páginas do texto de trabalho de 2013. É anterior às regras de hoje, e não julga nenhuma delas.

Para quem projeta, a pergunta "eles têm razão?" rende menos do que "qual é o nosso plano se a leitura mais dura valer?".
:::

## O painel das sete horas
Nair leu a política em voz alta, Biel ficou quieto, e a reunião acabou bem. Faltou uma informação, que ele só deu no corredor.

"Não era teste. Está rodando há três semanas."

Todo dia, às sete, a cópia feita pela porta da loja alimenta um painel. Ele mostra quanto cada rede comprou na véspera e o que ficou sem entregar. Rute, diretora comercial, abre esse painel antes do café. Na segunda-feira, com ele na mão, ela conseguiu que a rede parceira aceitasse um reajuste que a cooperativa pedia havia um ano.

Biel contou o resto olhando para o chão. Ele pediu uma rota oficial em outubro. A resposta foi que o orçamento estava fechado. Rute perguntou se havia "algum jeito". Havia.

Nair tem uma mensagem para escrever a Rute. Ela escreveu três.

**A primeira, às 16h.** *"Rute, identificamos um uso indevido da API da SAP pela equipe de dados. A extração foi suspensa."* Verdadeira, curta, e põe a culpa em uma pessoa que tinha avisado em outubro. Amanhã às sete, Rute abre um painel vazio, liga para Biel e aprende que a arquitetura desliga coisas sem perguntar. Da próxima vez que alguém tiver uma cópia rodando, ninguém contará no corredor.

**A segunda, às 17h.** *"Rute, precisamos conversar sobre a governança das integrações quando você tiver um espaço."* Ninguém fica magoado, e nada muda. A cópia roda mais uma noite, e mais uma. Se a loja parar em um sábado, Nair terá sabido e escrito "governança".

**A terceira, às 18h10**, depois de uma hora com Biel e Otávio, fazendo contas:

*"Rute, o painel das sete copia a base inteira por uma porta feita para o balcão da loja. A regra da SAP não prevê esse uso, e, se a cópia abrir mais uma ligação ao mesmo tempo, a loja começa a esperar. Hoje à noite trocamos a cópia inteira por um arquivo que o próprio SAP grava com os pedidos da véspera, 9 mil linhas. Você continua tendo compras e entregas às sete. Perde o histórico de dois anos e o detalhe por produto, até termos a rota própria: 6 semanas e 48 mil. O Biel pediu essa rota em outubro. Preciso do seu sim para o dinheiro até sexta; se for não, o painel fica do tamanho de hoje, e está tudo certo também."*

A terceira custou mais do que uma hora. Rute perdeu o gráfico que usava para mostrar tendência, na semana seguinte à sua melhor negociação. Biel precisou explicar à equipe dele por que o painel encolheu. Otávio, que já cuida de quatro tipos de ligação, ganhou um quinto para vigiar. E Nair apostou na leitura de que um arquivo gerado por programa da casa, com o pedaço da véspera, não é cópia em larga escala. Ela mandou essa pergunta por escrito ao fornecedor, no mesmo dia, sem saber a resposta.

Falta o quarto personagem. Valter, da consultoria que implantou o SAP, soube na terça e mandou uma proposta: trocar **todas** as ligações por IDoc, com os modelos prontos da casa dele, em 14 semanas. É tentador enxergar só a venda. Valter também tem um motivo técnico: a equipe dele dá suporte a 30 clientes, e a uniformidade é o que permite atender um chamado às 22h sem estudar do zero. O que a proposta não diz é quem, na Aroeira, saberá mexer nela depois. Nair respondeu com a folha de cinco linhas e uma pergunta: "qual destas cinco pessoas fica melhor atendida com IDoc, e qual fica pior?".

### O que se sabe, e o que não
Marie-Claude Boudreau e Daniel Robey acompanharam um ERP em um grande órgão público depois da implantação. As pessoas primeiro evitaram o sistema e depois passaram a contorná-lo de maneiras que ninguém tinha previsto [@boudreau2005]. Robert Davison e colegas entrevistaram 31 pessoas em uma multinacional com sistema imposto pela matriz. Os contornos descumpriam a política de informática **e** permitiam concluir trabalho essencial, com valor para a empresa e para os clientes [@davison2021]. Lemos os dois resumos.

Os dois são estudos de caso, feitos de relatos. Eles não dizem que contornar é bom. Dizem que, atrás de um contorno que dura, costuma haver uma necessidade que o caminho oficial não atendeu. O de Biel tinha data: outubro.

A cena também não absolve ninguém. A cópia punha em risco o balcão, e Janaína não foi consultada. Se a cópia levasse dados pessoais de clientes para um lugar sem controle, o caminho seria outro, com quem responde pela proteção de dados, e no mesmo dia.

::: exercicio A mensagem que sai antes das sete
Em uma rede de laboratórios fictícia, um robô entra toda noite nas telas do sistema e baixa os resultados para uma planilha. A coordenadora das coletas, Íris, usa a planilha para avisar pacientes de repetir exame. O robô usa a senha de uma colega que saiu da empresa. Você descobriu hoje às 15h. Escreva a mensagem a Íris, em até sete frases.
:::
::: solucao
Uma versão: "Íris, a planilha que você usa para chamar os pacientes é montada por um robô que entra com a senha de uma pessoa que já saiu. Essa senha será encerrada hoje às 18h, porque ninguém responde por ela. Para amanhã, o laboratório central exporta a lista das repetições às 6h, e o Caio confere com você às 6h30. A lista não traz telefone; você vai precisar abrir a ficha de cada pessoa, o que deve custar uns 40 minutos. Já avisei a segurança da informação, como a regra manda, e disse que a necessidade é real. Na quinta eu trago duas opções de caminho definitivo, com custo. Se amanhã passar de 30 repetições, me ligue, que ponho mais uma pessoa."

**Correção, de 0 a 5.** Começa pelo que muda no trabalho de Íris (1). Dá hora e motivo do corte, sem apontar culpado (1). Mantém o chamado aos pacientes no dia seguinte (1). Diz o que piora, com número (1). Não promete sigilo sobre a senha, que é caso para a segurança da informação, e diz isso (1).
:::

**Um degrau acima.** Uma principal lê o caso e procura os outros: se a rota oficial levou um "não" em outubro, quantos painéis das sete horas existem hoje? Ela abre um prazo de trinta dias para contar, com a promessa, cumprida, de que ninguém perde o que usa sem receber algo no lugar. Uma diretora olha para outubro. O pedido de Biel foi recusado em uma linha de planilha, sem que a recusa dissesse o que deixaria de existir. Depois ela mesma perguntou se havia "algum jeito". A frase foi dela, e o risco ficou com ele.

## Ensaiar a queda, com hora marcada
A Aroeira sabe que o SAP some às 22h. É um privilégio: a maioria das quedas não avisa. Dá para usar a manutenção de toda noite como ensaio, sem quebrar nada de propósito.

1. **Às 21h, na terça,** escreva a previsão: quantos pedidos vão entrar na fila, qual será o mais velho e a que horas ela esvazia.
2. **Às 22h05,** olhe a fila. Se ela estiver vazia, algo está muito bem ou muito mal; descubra qual antes de dormir.
3. **Às 22h30,** desligue também o integrador, por cinco minutos, em ambiente de teste. A rede reenvia? Com o mesmo identificador?
4. **Às 23h,** cronometre. Com 600 guardados e o SAP lançando 1.200 por hora, a fila some em 30 minutos, porque a rede já parou de mandar. Se a rede mandasse até meia-noite, seriam 60.
5. **Às 7h,** conte três números: pedidos que a rede diz ter mandado, pedidos no SAP, pedidos parados. O primeiro precisa ser a soma dos outros dois.

A conta do passo 4 é a de sempre: o que está guardado, dividido pela sobra de velocidade. Com chegadas de 600 e saída de 1.200, a sobra é 600 por hora.

O passo 5 é o que mais ensina. A diferença entre o que a rede **diz** e o que o SAP **tem** é o único número que não depende de nenhuma tela estar certa. Peça esse total à rede no contrato. É uma linha de texto por noite, e nenhuma das quatro tecnologias o fornece sozinha.

## Quando nenhuma das quatro serve
**Quando uma pessoa resolve.** Trinta confirmações por dia, de um fornecedor que vai trocar de sistema em três meses, cabem em uma tela e dez minutos. A ligação custaria mais do que a digitação e nasceria com data de morte.

**Quando o arquivo é honesto.** Transferir um arquivo por noite parece antigo. Ele tem virtudes que as APIs não têm: dá para abrir, contar, guardar e reenviar inteiro. Hohpe e Woolf o listam como o primeiro dos quatro estilos, com a fraqueza conhecida, a de que os dados chegam velhos [@hohpewoolf2003, p. 41, 45]. Para o painel das sete horas, "velho" quer dizer "de ontem", e ontem é exatamente o que ele mostra.

**Quando a pressa é inventada.** "Tempo real" aparece em pedidos cujo resultado alguém lerá na segunda-feira. Pergunte o que a pessoa fará de diferente se souber em cinco segundos. Se nada, o desenho mais barato ganhou.

**Quando os dois lados são seus.** Se você manda no programa que chama e no que responde, e eles mudam juntos, talvez não devessem ser dois. Isso é assunto de [aula:lugarcerto].

# agora
## Exercícios, do reconhecimento à prova
::: exercicio Seis respostas para uma ligação
Um aplicativo de entregas chama o SAP por OData para registrar "entregue", e a entregadora segue viagem sem olhar a resposta. Se a chamada falhar, o aplicativo tenta de novo até três vezes, em dez segundos. Preencha as seis respostas da definição e diga qual delas deixa um buraco.
:::
::: solucao
**Espera:** ninguém; a entregadora já foi. **Guarda:** na memória do telefone, por dez segundos. **Repetição:** depende de a gravação aceitar um identificador; a frase não diz. **Ordem:** "entregue" pode chegar antes de "saiu para entrega", se esta também estiver sendo repetida. **Volume:** pequeno. **Permissão:** falta conferir o uso documentado.

O buraco principal é a guarda. Um túnel dura mais que dez segundos. O aplicativo precisa gravar a entrega no próprio telefone, com um identificador criado ali, e reenviar até receber confirmação. O segundo buraco é a repetição: sem o identificador, o reenvio que salva a entrega também pode registrá-la duas vezes.
:::

::: exercicio De quanto em quanto tempo perguntar
Uma transportadora consulta notas canceladas. São 3 cancelamentos por hora, ao acaso. Uma consulta custa 1 unidade. Cada minuto de atraso de cada cancelamento custa 0,2, porque o caminhão pode já ter saído. Um aviso com a busca custaria 1,5. (a) Qual é o melhor intervalo? (b) Que parte das consultas volta vazia? (c) Perguntar ou ser avisada?
:::
::: solucao
(a) $\lambda = 3/60 = 0{,}05$ por minuto. $T^* = \sqrt{2 \cdot 1/(0{,}2 \cdot 0{,}05)} = \sqrt{200} \approx 14{,}1$ minutos.

(b) $e^{-0{,}05 \cdot 14{,}14} = e^{-0{,}707} \approx 49\%$.

(c) Perguntar custa $\sqrt{2 \cdot 1 \cdot 0{,}2 \cdot 0{,}05} \approx 0{,}141$ por minuto. Avisar custa $1{,}5 \cdot 0{,}05 = 0{,}075$. Avisar sai pela metade. O ponto de virada seria $2 \cdot 1 \cdot 0{,}2/1{,}5^2 \approx 0{,}18$ por minuto, perto de 11 cancelamentos por hora. No Natal, a resposta pode mudar.
:::

::: exercicio Duas cadeiras
Depois de uma mudança, sobram só 2 processos para a loja. Ela faz 2 consultas por segundo, de meio segundo cada. Calcule à mão a chance de esperar e a espera média. O que acontece se cada consulta passar a durar 1 segundo?
:::
::: solucao
A carga é $a = 2 \cdot 0{,}5 = 1$. O termo do topo é $\frac{1^2}{2!}\cdot\frac{2}{2-1} = 1$. A soma de baixo é $1 + 1 + 1 = 3$. A chance de esperar é $1/3$, e a espera média, $\frac{1}{3}\cdot\frac{0{,}5}{2-1} \approx 0{,}17$ segundo.

Com 1 segundo por consulta, $a = 2 = c$, e a fila cresce sem limite. Dobrar a duração não dobrou a espera: tirou o equilíbrio. Por isso uma consulta que ficou lenta, sem nenhum cliente a mais, derruba uma ligação que parecia folgada.
:::

::: exercicio A garantia do caminho é a do pior trecho
Um pedido passa por $n$ lugares. Cada um pode gravá-lo em disco ou só repassá-lo pela memória. Quem gravou só apaga depois de ouvir "recebido" do seguinte, e reenvia enquanto não ouve. Demonstre: o pedido sobrevive à queda de qualquer lugar, em qualquer instante, **se e somente se** ninguém diz "recebido" em nome próprio antes de ter o pedido em disco. Suponha que toda máquina volta e que discos não se perdem.
:::
::: solucao
**Se.** Afirmamos que, até o destino gravar, sempre existe um disco com o pedido. No começo é o de quem o criou. Um disco só apaga ao ouvir "recebido", e quem disse isso já tinha gravado. Logo, no instante em que um apaga, outro já tem. Um lugar que só repassa não confirma em nome próprio. Se ele cair, quem gravou antes fica sem resposta e reenvia. A propriedade vale em todo instante, e o pedido chega quando as máquinas voltarem.

**Somente se.** Suponha que o lugar $X$ diga "recebido" sem ter gravado. Quem estava antes dele apaga. Derrube $X$ nesse instante, antes de ele repassar: não há disco com o pedido, e ninguém vai reenviar. Uma queda bem colocada é suficiente para perder.

A demonstração garante que o pedido **chega**, e não que chega uma vez só. O reenvio depois de uma confirmação perdida cria a repetição de que trata a próxima aula.
:::

::: exercicio Pode, não pode ou pergunte
Classifique cada uso diante da política lida nesta aula, e escreva a pergunta quando for o caso: (a) a loja virtual lê o preço de um produto por uma API publicada; (b) um programa copia todos os clientes, uma vez, para trocar de CRM; (c) um assistente lê pedidos atrasados e sugere um texto, que uma pessoa envia; (d) uma função da casa chama uma função da SAP que só foi achada lendo código; (e) um parceiro acessa por uma API publicada com a senha da cooperativa.
:::
::: solucao
**(a)** Pode, se o uso estiver descrito para aquela API. **(b)** Pergunte: é extração em larga escala, feita uma vez. "Qual é a rota indicada para esta migração, e ela está no nosso contrato?". A política ressalva obrigações legais de entrega de dados [@sapapipolicy, seção 4]; se couber, é análise do jurídico. **(c)** Pergunte. O texto restringe sistemas que planejam, escolhem ou executam sequências de chamadas. Um assistente que recebe os dados prontos e só escreve está mais longe disso do que um que decide o que ler. "O nosso desenho se enquadra?". **(d)** Não comece por aí. Se já existe, registre, avalie o risco e procure a substituta publicada. **(e)** Pare por outro motivo: senha compartilhada apaga quem fez o quê, antes de qualquer regra de API.

Vale metade da nota dizer o que a resposta depende de confirmar. Quem respondeu "pode" ou "não pode" às cinco leu depressa.
:::

## Um caso de qualificação: a cooperativa de sementes
A Cooperativa Umbuzeiro, fictícia, usa o S/4HANA em instalação própria e vai para a edição pública em 14 meses. Precisa ligar 60 pontos de coleta, que registram pesagem de sementes. Os fatos chegam com lados.

- **Campo:** os pontos ficam sem internet em média 3 horas por dia. No pior, 2 dias.
- **Integradora:** propõe uma função própria chamada por RFC. Pronta em 5 semanas, 60 mil. "Já fizemos doze assim."
- **Dados:** quer cada pesagem em até 10 segundos, "para o painel".
- **Financeiro:** paga o produtor pela pesagem, às 17h. Em 2025, 41 pagamentos saíram em dobro.
- **SAP, por escrito:** existe uma API publicada para o recebimento. Limite por hora: "consulte a documentação", que não traz número.
- **Diretoria:** quer usar um agente para "resolver divergências sozinho".

Em até duas páginas, recomende uma ligação, uma ordem de trabalho e o que fica de fora.

::: solucao
**Uma resposta defensável.** Cada ponto grava a pesagem localmente, com identificador próprio, e envia quando houver rede. Um integrador recebe, guarda e chama a API publicada, no ritmo que ela permitir. O pagamento das 17h só considera pesagens lançadas, e uma lista mostra as que faltam, por ponto. O painel lê do integrador, e não do SAP, com a hora da última pesagem de cada ponto. O agente fica para depois; no lugar, uma tela com as divergências e quem as resolve.

**Por que não a função própria.** Ela é permitida hoje. Em 14 meses a edição muda, e uma função chamada por RFC precisa ser reconferida, talvez refeita. As 5 semanas da integradora são verdadeiras e contam só a primeira obra. Se a mudança de edição for adiada, a conta se inverte, e isso deve estar escrito.

**Onde os dados brigam.** "10 segundos" e "3 horas sem internet" não cabem na mesma frase. O painel precisa mostrar a idade do dado, ou mentirá todo dia. Os 41 pagamentos em dobro valem mais atenção que a velocidade: antes de ligar 60 pontos, descubra se vieram de pesagem repetida ou de cadastro repetido.

**O que falta saber.** O limite por hora. Peça o número por escrito e, enquanto não vier, meça em ambiente de teste, com autorização, e projete com folga.

**Correção, de 0 a 10.** Trata a falta de rede como o fato que manda no desenho (2). Dá identidade à pesagem na origem (2). Considera a mudança de edição no custo (2). Separa o que é permitido do que só funciona, e diz a quem perguntar (1). Protege o pagamento das 17h e investiga os 41 (2). Diz o que recusou e em que condição mudaria de ideia (1). Outra tecnologia ganha a nota inteira se responder aos seis pontos.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quando uma empresa escolhe uma interface com o ERP, a permissão de uso aparece na decisão antes ou depois da tecnologia?

**Método.** Peça a dez empresas os registros das últimas cinco decisões de integração. Codifique, em cada um, a ordem em que aparecem as seis respostas da definição e quais faltam. Dois leitores independentes, com medida de concordância. Depois, entreviste uma pessoa por decisão e pergunte o que deu trabalho no primeiro ano.

**Dado.** Cinquenta documentos e cinquenta conversas curtas.

**Ameaças à validade.** Empresa que guarda registro de decisão já é diferente das outras. A memória de quem conta favorece a escolha feita. E a política de APIs mudou em 2026: decisões de antes e de depois não são comparáveis sem separar os períodos.

**O que daria para concluir.** Uma associação entre perguntas ausentes e problemas relatados. Não uma causa.

## Para a segunda-feira
Escolha uma ligação só, a que mais assusta. Em quarenta minutos, com quem cuida dela:

1. Desligue o destino, em conversa, às 22h05. Onde está o pedido? Aponte o lugar com o dedo.
2. Ache a página que descreve o uso daquela interface. Se ninguém achar, anote a pergunta e para quem ela vai.
3. Escreva o nome de quem recebe o alarme e o de quem substitui essa pessoa nas férias.
4. Pergunte quem mais usa os dados dessa ligação sem ter pedido. Prometa não desligar nada antes de conversar, e cumpra.

# lembrar
## O que está firme, o que é modelo e o que é leitura
**Firme, porque está escrito ou se demonstra.** A variante assíncrona do RFC precisa do destino no ar e não grava o pedido. O IDoc é um formato com registro de situação, e quem o guarda durante a parada é outra peça. Somar pontos permite comprar a permissão, a menos que ela valha mais da metade. Um pedido se perde onde alguém diz "recebido" antes de gravar.

**Modelo.** O ponto de virada entre perguntar e avisar, a fila das cadeiras e o pacote ótimo valem com as hipóteses ditas. Os números são da aula. A forma das curvas ajuda; o valor exato pede medida na sua casa.

**Leitura.** Dizer que uma política de APIs é um recurso de fronteira, e que a regra pode endurecer, afrouxar ou ficar, é interpretação apoiada em estudos de outra plataforma. O iPhone não é um ERP: o cliente de lá é uma multidão, e o daqui assina contrato e tem associação de usuários.

**Até onde lemos.** Das 30 obras desta aula, 8 foram lidas só no resumo: Themistocleous e colegas, Hart e Saunders, Ghazawneh e Henfridsson, Riggins e Mukhopadhyay, Cho e Garcia-Molina, Boudreau e Robey, Davison e colegas e a tese de Eaton. A página de perguntas e respostas da SAP sobre a política recusou a leitura automática; o que dizemos dela vem da apresentação de maio de 2026.

## O debate de fundo: um caminho ou o melhor caminho para cada caso?
Otávio queria uma regra só, e perdeu a discussão da parte curta. O argumento dele merece uma defesa melhor do que teve.

Cada tipo de ligação a mais cobra um preço que não aparece no projeto: outra tela de monitoramento, outro jeito de falhar às 22h, outra pessoa que precisa saber. Quatro tipos com um especialista cada são quatro férias perigosas. Um padrão usado em 80% dos casos deixa a equipe conhecê-lo de verdade.

Do outro lado, o padrão único transfere o custo para quem está na ponta. Alguém fica esperando na tela, ou alguém constrói por fora a fila que faltou. Esse custo existe do mesmo jeito, só que na conta de outra área, onde a arquitetura não o vê.

Não encontramos, nesta busca, estudo que meça os dois lados em integrações com ERP. A posição da aula é prática: **dois padrões e uma lista curta de exceções**, cada exceção com dono e data de revisão. A Aroeira ficou com quatro porque cada uma das cinco linhas perdia algo concreto com menos. Se não houvesse a loja, seriam três.

## Problemas em aberto
**Como verificar "uso documentado" por programa?** A SAP diz que vai ampliar as listas que permitem marcar automaticamente, no código, o uso de interfaces não liberadas [@sapapivisao, p. 8]. Isso alcança **qual** interface se chama. O **fim** da chamada continua fora do alcance de qualquer verificador que só leia código. Dá para investigar pelo padrão de tráfego: volume, horário, varredura em ordem de chave. A ameaça é óbvia: um relatório legítimo de fechamento se parece com uma cópia.

**O que muda quando quem chama é um agente?** A documentação da SAP já ensina a expor funções RFC como ferramentas para agentes, e a lista de pré-requisitos inclui liberar funções de busca e a de confirmar gravação [@sapmcprfc]. Uma pessoa que erra repete a tela uma vez. Um agente pode repetir mil, com educação. Quais das seis respostas bastam para esse chamador, e que sétima pergunta falta? Uma candidata: quem responde pelo que foi pedido.

**Quanto custa sair de uma interface?** Há muita estimativa de projeto e pouca medida publicada. Um estudo que acompanhasse ligações do nascimento à aposentadoria, com horas gastas por ano, responderia mais do que dez comparações de tecnologia.

## O que faria esta aula mudar de conselho
- Uma versão da política com limites em número. A coluna "o que fica por perguntar" encolheria.
- Um serviço de eventos que guardasse avisos por meses e os entregasse em ordem. O evento passaria a servir onde hoje a aula põe a fila.
- Uma medida publicada mostrando que equipes com um padrão só têm menos paradas, com o mesmo atendimento. A opção de Otávio ganharia.

## Quatro perguntas para levar
1. Este uso está escrito em algum lugar, ou só funciona?
2. Se o destino cair agora, em que disco está o pedido?
3. Quem mais senta nas mesmas cadeiras?
4. Quando a regra ou a edição mudar, quem vai saber primeiro, e em quanto tempo saímos?
