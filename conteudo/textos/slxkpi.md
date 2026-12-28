# ideia
## Uma sigla só serve se alguém faz algo diferente por causa dela
Na primeira passada, um único número, 99,35%, passou por quatro mesas. Yara mediu, Bento segurou um lançamento, Sílvia não abriu processo, Noel ficou sem resposta. O que separa as siglas não está no número. Está em **quem se levanta da cadeira** quando ele muda.

::: definicao As cinco siglas pela decisão, nesta aula
**SLI**, indicador de nível de serviço: a medida, com numerador, denominador e janela escritos. Sozinha, não manda fazer nada.
**SLO**, objetivo de nível de serviço: uma condição sobre o SLI, com uma consequência **para dentro**. Se falhar, a equipe muda de prioridade.
**SLA**, acordo de nível de serviço: uma condição sobre um SLI, com uma consequência **para fora**, combinada com outra parte.
**KPI**, indicador-chave de desempenho: uma medida do negócio com limite, dono e ação.
**OKR**, objetivo e resultados-chave: uma mudança com começo, alvo e prazo. Quando acaba, sai da parede.
:::

As definições são da aula e se apoiam em textos que você pode abrir. O livro do Google sobre operação de serviços define o SLI como uma medida cuidadosamente definida de algum aspecto do serviço, o SLO como um valor-alvo para essa medida, e o SLA como um contrato, explícito ou implícito, com consequências [@sre2016]. Ele oferece um teste curto para separar os dois últimos: **o que acontece se a meta não for cumprida?** Se não há consequência explícita, é quase certo que você está olhando para um SLO [@sre2016].

Os vizinhos cuidam do resto. A distinção entre métrica, KPI e OKR está em [aula:kpi]. Como construir e alertar sobre um SLO, por dentro, está em [aula:slo]. As cláusulas de um contrato, com seus acordos internos, estão em [aula:sla]. O que cabe em cada quantidade de noves está em [aula:noventanove]. Aqui fica a pergunta que sobra entre eles: dado um número e uma reunião, **que decisão ele autoriza, e de quem?**

## O mesmo nome guarda promessas diferentes
Quem estuda o assunto tropeça primeiro no vocabulário. Os próprios autores do livro do Google avisam, em nota, que a maioria das pessoas diz "SLA" quando quer dizer SLO, e que uma violação de SLA de verdade pode acabar em processo por quebra de contrato [@sre2016]. Veja como quatro documentos sérios usam as mesmas palavras:

| Documento | Palavra usada | O que ela carrega ali |
|---|---|---|
| Livro de operação do Google | SLA | SLO mais consequência; costuma ser assunto de negócio e jurídico [@sre2016] |
| Artigo de Mogul e Wilkes, também do Google | SLA interno | Existe, com consequência interna, como um bônus ou um excesso de alarmes [@mogul2019, p. 137] |
| Página da Amazon para o serviço S3 | Compromisso de serviço | "Esforços comercialmente razoáveis", com crédito na fatura se falhar [@s3sla] |
| Manual de Tempos do Pix, do Banco Central | ANS, a tradução de SLA | Metas que o regulador impõe aos participantes, e também as que ele assume [@pixtempos, p. 7, 26] |

Nenhum documento está errado. Cada um escreve para uma relação: entre equipes, entre fornecedor e cliente, entre regulador e regulado. O engano nasce quando a palavra viaja de uma relação para outra e leva junto a consequência errada. Bento ouve "violamos o SLA" e pensa em uma semana difícil. Sílvia ouve a mesma frase e pensa em dinheiro.

Há ainda uma briga pequena e reveladora sobre "KPI". O livro de exercícios do Google diz que, sem compromisso de decidir com base nele, um SLO vira "apenas mais um KPI", um número de relatório [@workbook2018]. Ali, KPI quer dizer número que ninguém usa. Em [aula:kpi], é o contrário: KPI é o número que faz alguém agir. Os dois textos concordam no fundo. **Número sem decisão é decoração, e cada comunidade xinga a decoração com a sigla da outra.**

## Toda promessa de serviço nasce de uma desconfiança razoável
Por que escrever um número, em vez de confiar? Jeffrey Mogul e John Wilkes explicam a existência do SLA pela economia. Quem vende nuvem quer cobrar pouco e, para isso, divide as mesmas máquinas entre muitos clientes. Quem compra quer previsibilidade. Os interesses puxam para lados opostos, e quem compra não enxerga o que quem vende faz por dentro. É o **problema de agente e principal**: alguém decide em nome de outra pessoa, que arca com o resultado e não vê o esforço. O acordo existe para realinhar os dois [@mogul2019, p. 136].

Daí sai uma consequência que os autores tiram e que quase nenhum contrato respeita: quem compra não deveria depender do relatório de quem vende para saber se a promessa foi cumprida. Deveria preferir medidas que possa conferir sozinho [@mogul2019, p. 138].

A segunda ideia vem de Oliver Hart e John Moore, em 2008. Para eles, um contrato faz mais que dividir dinheiro. Ele vira um **ponto de referência** sobre aquilo a que cada parte sente ter direito. Quem recebe menos do que julga ser seu tende a entregar com menos cuidado [@hart2008, p. 1-2]. A tradução para os serviços é da aula: o número assinado muda o que as pessoas consideram justo. Um serviço de 99,2% parece ótimo para quem assinou 99,0% e parece traição para quem ouviu "sempre no ar" na apresentação de vendas. O sentimento nasce da promessa, e não do serviço.

## Prometer esforço ou prometer resultado: o direito discute isso há um século
"Esforços comercialmente razoáveis" e "o desconto entra sozinho" são duas espécies de promessa, e os juristas têm nome para elas. Na **obrigação de meios**, deve-se diligência: agir com cuidado, mesmo que o resultado não venha. Na **obrigação de resultado**, deve-se a vantagem prometida, e sem ela a pessoa não está quitada. Taarik Castilho conta, em dissertação na Universidade de São Paulo, como a distinção ficou famosa com o tratado de René Demogue, na França, e de lá se espalhou, sempre muito contestada [@castilho2011].

A contestação continua. Em tese na PUC de São Paulo, Felipe Caon reconhece que a maioria dos juristas e dos tribunais brasileiros usa a divisão, por exemplo para decidir quem precisa provar a culpa. E sustenta que ela foi importada sem crítica, não tem critério objetivo e não combina com a lei brasileira [@caon2023]. Lemos os resumos das duas obras, e não os textos completos.

Para a folha da Bilhete Já, a disputa jurídica fica com Sílvia. O que serve a todo mundo é a pergunta embaixo dela: **se falhar, quem precisa provar o quê?** Um SLA com número e desconto automático se comporta como promessa de resultado. Um texto que promete "melhores esforços" obriga o cliente a discutir o esforço de alguém que ele não vê, e devolve o problema de agente e principal que o acordo deveria resolver. A ponte entre o direito e o serviço é da aula.

## Sete perguntas antes de batizar um número
Uma proposta da aula, para usar quando alguém disser "isso é um SLA nosso":

1. Que fração é essa? O que está em cima, o que está embaixo?
2. Sobre que janela: quatro semanas corridas, mês do calendário, trimestre?
3. Quem mede, e quem pode conferir?
4. O que acontece se falhar?
5. Com quem: a própria equipe, outra área, um cliente, um regulador?
6. A consequência é automática ou alguém precisa pedir?
7. Quem pode mudar o número, e avisando quem?

As quatro primeiras definem o SLI e a condição. A quinta escolhe a sigla. A sexta e a sétima separam uma promessa de um enfeite. A aula volta às sete com documentos reais.

```svg alt="Quatro degraus que sobem. SLI: ninguém age. SLO: a equipe age. SLA: a empresa deve algo. KPI: a diretoria muda o rumo. Cada degrau mostra quem se levanta" legenda="Leia de baixo para cima. A medida é o chão comum. Em cada degrau muda quem precisa agir, e não a precisão do número."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="382" y="24" font-size="15" fill="#a9b7c6" text-anchor="end">quem se levanta</text><rect x="12" y="196" width="376" height="46" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="26" y="225" font-size="17" fill="#6aaeff" text-anchor="start" font-weight="700">SLI</text><text x="74" y="225" font-size="15" fill="#e6edf3" text-anchor="start">mede</text><text x="376" y="225" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">ninguém</text><rect x="32" y="142" width="356" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="46" y="171" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">SLO</text><text x="94" y="171" font-size="15" fill="#e6edf3" text-anchor="start">muda a prioridade</text><text x="376" y="171" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">a equipe</text><rect x="52" y="88" width="336" height="46" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="66" y="117" font-size="17" fill="#fb8b8b" text-anchor="start" font-weight="700">SLA</text><text x="114" y="117" font-size="15" fill="#e6edf3" text-anchor="start">gera uma dívida</text><text x="376" y="117" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">a empresa</text><rect x="72" y="34" width="316" height="46" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="86" y="63" font-size="17" fill="#34d399" text-anchor="start" font-weight="700">KPI</text><text x="134" y="63" font-size="15" fill="#e6edf3" text-anchor="start">muda o rumo</text><text x="376" y="63" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">a diretoria</text></svg>
```

# imagine
## Onde o ônibus acerta e onde ele engana
**Onde acerta.** O relógio no ponto, a combinação da garagem, o contrato da cidade e o interesse da prefeitura são quatro conversas sobre os mesmos ônibus. A garagem combina 95 de cada 100 e o contrato pede menos. Essa distância é tempo para trocar a escala antes da multa.

**Onde engana.** Na analogia, todos usam o mesmo relógio e contam os mesmos ônibus. Na vida real, a garagem conta partidas, a cidade conta chegadas e quem espera conta minutos em pé. Se os três contarem coisas diferentes, a distância entre 95 e o número do contrato não protege ninguém. A parte que mostra a reunião faz essa conta e encontra uma garagem no verde com o contrato furado.

**O que esconde.** Cem ônibus parecem todos iguais. O das 5h40, que leva quem abre o hospital, vale um entre cem. Se ele falha todo dia, a garagem continua com 99 de 100. E existe quem não está na conta: a pessoa que desistiu da linha há um mês e agora vai de carona. Para o relógio do ponto, ela não atrasou.

# preveja
## A folga parece uma porcentagem, e é um tempo
Entre a meta de 99,5% e o contrato de 99,0% há meio ponto. Quase todo mundo lê isso como "uma folguinha". Pergunte outra coisa: se tudo parar agora, **em quanto tempo** a equipe sai de um limite e chega ao outro?

Na Bilhete Já, meio ponto são 1.000 falhas. Suponha que a sexta à noite tenha cinco vezes o movimento médio, e a madrugada, um décimo. Com o serviço inteiro parado, as 1.000 falhas chegam em cerca de **40 minutos** na sexta e em mais de **33 horas** de madrugada. A mesma folga, no mesmo contrato, vale um intervalo de jogo ou um fim de semana.

A pergunta útil para Yara muda com isso. Em vez de "nossa meta é mais apertada que o contrato?", ela pergunta: "se o aviso tocar na sexta às 20h, alguém consegue agir em 40 minutos?". Se a resposta for não, a folga existe no papel. Os movimentos são inventados; a conta aparece inteira na próxima parte.

## Três noves são mais raros do que o folheto sugere
Tente prever. De 32 serviços famosos da internet, entre e-mail, vídeo, conversa, loja e nuvem, quantos passaram de 99,9% de tempo no ar, na média dos anos?

Haryadi Gunawi e colegas leram 1.247 notícias e relatos públicos sobre 597 paradas entre 2009 e 2015. Na média anual, **25 dos 32 não chegaram a 99,9%**. No pior ano de cada um, 10 não chegaram nem a 99% [@gunawi2016, p. 4].

O método tem dois limites que os próprios autores apontam. Eles só veem o que virou notícia, e por isso tratam os números como o mínimo. E serviço popular vira notícia com mais facilidade [@gunawi2016, p. 3-4]. A época também passou. A lição que fica não é sobre os serviços de hoje. É sobre o hábito: quem escreve 99,9% em um contrato deveria perguntar em que ano, e por qual medida, aquilo já aconteceu.

## O cliente satisfeito não é o que nunca teve problema
Outra previsão comum: a satisfação cai quando o serviço falha, e pronto. Maxwell Carvalho examinou, em dissertação na Universidade de Brasília, a pesquisa de satisfação que a Aneel, a agência de energia elétrica, faz com consumidores de todo o país. Na edição de 2020, a satisfação média foi de 68,9 entre quem não relatou problema e de 45,6 entre quem relatou [@carvalho2022, p. 79].

Até aí, como esperado. A surpresa está no passo seguinte. Entre quem teve problema e deu nota 9 ou 10 **para a solução**, a satisfação não se distinguiu da de quem nunca teve problema. Só que esse grupo era pequeno: 7,42% das pessoas. A solução foi péssima para 32,5% [@carvalho2022, p. 80].

```svg alt="Duas barras de satisfação: 68,9 para quem não relatou problema e 45,6 para quem relatou. Abaixo, 7,4% deram nota 9 ou 10 à solução e 32,5% a acharam péssima" legenda="Em cima, a satisfação de 0 a 100. Embaixo, o que aconteceu com quem teve problema. Quem recebeu uma solução ótima voltou ao nível da primeira barra, e são poucos."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="16" y="26" font-size="15" fill="#a9b7c6" text-anchor="start">Satisfação média</text><text x="16" y="60" font-size="15" fill="#e6edf3" text-anchor="start">sem problema</text><rect x="124" y="40" width="207" height="28" rx="4" fill="#34d399"/><text x="338.70000000000005" y="60" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">68,9</text><text x="16" y="96" font-size="15" fill="#e6edf3" text-anchor="start">com problema</text><rect x="124" y="76" width="137" height="28" rx="4" fill="#fb8b8b"/><text x="268.8" y="96" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">45,6</text><path d="M16 122H384" stroke="#334155" stroke-width="2"/><text x="16" y="148" font-size="15" fill="#a9b7c6" text-anchor="start">Nota para a solução do problema</text><text x="16" y="180" font-size="15" fill="#e6edf3" text-anchor="start">9 ou 10</text><rect x="124" y="160" width="37" height="28" rx="4" fill="#34d399"/><text x="169.0" y="180" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">7,4%</text><text x="16" y="216" font-size="15" fill="#e6edf3" text-anchor="start">péssima</text><rect x="124" y="196" width="162" height="28" rx="4" fill="#fb8b8b"/><text x="294.5" y="216" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">32,5%</text></svg>
```

::: limite O que essa pesquisa sustenta
É uma fotografia, com respostas da própria pessoa. O autor avisa que a formulação da pergunta não permite concluir causa [@carvalho2022, p. 82]. Pode ser que gente mais satisfeita dê notas melhores a tudo. O dado sustenta uma hipótese forte, e não uma lei.
:::

Leve a hipótese para a reunião de Yara. O SLI conta falhas. Ele não conta **como a falha terminou**. Dois meses com 1.300 falhas podem ser meses opostos: em um, a passagem foi reemitida em dois minutos; no outro, a pessoa perdeu o ônibus e esperou onze dias pelo dinheiro. Nenhuma das cinco siglas da folha enxerga a diferença, a menos que alguém crie uma medida para o conserto.

## Quem promete a mais também erra
A última previsão parece óbvia: um serviço melhor que a meta é sempre boa notícia. O Google tinha um serviço interno de coordenação, o Chubby, que quase nunca parava. As equipes passaram a construir em cima dele como se fosse eterno. Quando enfim falhava, levava junto produtos que nem deveriam depender dele. A solução foi estranha e eficaz, segundo o relato: se em um trimestre nenhuma falha real consumiu a margem, a própria equipe **derruba o serviço de propósito**, de forma controlada [@sre2016].

As pessoas se apoiam no que recebem, e não no que está escrito [@sre2016]. Se a Bilhete Já entrega 99,99% por um ano com um contrato de 99,0%, as empresas de ônibus vão montar a operação em cima dos 99,99%. No dia em que o serviço cumprir exatamente o que prometeu, elas vão se sentir traídas. É o ponto de referência de Hart e Moore, formado sem assinatura nenhuma. A ligação entre os dois textos é da aula.

::: experimento Preveja a sua própria folga
Escolha um serviço seu com meta e contrato. Escreva, sem calcular, quanto tempo você acha que uma parada total na hora mais cheia leva para ir de um limite ao outro. Depois faça a conta: falhas entre os dois limites, divididas pelos pedidos por minuto naquela hora. Guarde os dois números. A distância entre eles mede o quanto a sua equipe conta com um tempo que não tem.
:::

# rodar
## As falhas não chegam uma a uma
A reunião tratou 1.300 falhas como um número só. Yara guardou a lista dos horários, e ela conta outra história: umas 700 falhas pingaram ao longo das quatro semanas, e umas 600 vieram juntas, em um incidente de meia hora. Os números são inventados, e o formato é o comum: um ruído constante e, de vez em quando, um tombo.

Isso muda a pergunta. Se cada pedido falhasse por sorteio próprio, com chance de 0,65%, o total de um período ficaria quase sempre entre 1.230 e 1.370. A meta seria furada todas as vezes, e o contrato, nunca. Com tombos, o total salta de 600 em 600. O programa supõe que os incidentes chegam ao acaso, em média 0,6 por período, e calcula a chance de passar de cada limite.

```python rodar
from math import exp, factorial


def passar(limite, base, ritmo, tamanho=600):
    """Chance de as falhas do período passarem do limite."""
    dentro, n = 0.0, 0
    while base + tamanho * n <= limite:
        dentro += exp(-ritmo) * ritmo**n / factorial(n)
        n += 1
    return 1 - dentro


print("plano                     fura a meta  fura o contrato")
for nome, base, ritmo in (
    ("como está", 700, 0.6),
    ("lançar para todos", 1100, 0.6),
    ("lançar para 1 em 10", 740, 0.6),
    ("metade dos incidentes", 700, 0.3),
    ("metade do ruído", 350, 0.6),
):
    meta = passar(1000, base, ritmo)
    contrato = passar(2000, base, ritmo)
    print(f"{nome:<24}{meta:>12.0%}{contrato:>16.1%}")
```

Leia a primeira linha. Do jeito que está, a equipe fura a meta em 45% dos períodos e o contrato em 2,3%. A distância entre os dois números existe para isso: **a meta é barulhenta de propósito, para que o contrato seja silencioso**.

Agora a segunda. O lançamento para todos soma 400 falhas. Na primeira passada, o total ia a 1.700 e "ainda cabia no contrato". Cabia com **um** incidente. Com dois, são 2.300, e não cabe mais. A chance de dever desconto sobe de 2,3% para 12,2%, cinco vezes mais. O número médio não mostrava isso. O contrato não cobra pela média.

A quarta e a quinta linhas dividem o trabalho de Yara em dois. Evitar metade dos incidentes quase zera o risco do contrato e alivia pouco a meta. Limpar metade do ruído alivia muito a meta e não mexe no contrato. **Trabalhar pelo SLO e trabalhar pelo SLA podem ser tarefas diferentes.** Quem só diz "vamos melhorar a estabilidade" escolheu uma das duas sem saber qual.

```svg alt="Quatro barras de falhas conforme o número de incidentes: 700 com nenhum, 1.300 com um, 1.900 com dois e 2.500 com três. A linha da meta está em 1.000 e a do contrato em 2.000" legenda="Cada barra é um período possível, com a chance dele embaixo. Um incidente já fura a meta. São precisos três para furar o contrato. O lançamento sobe todas as barras em 400, e aí dois são suficientes."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><rect x="50" y="160" width="44" height="46" rx="4" fill="#34d399" fill-opacity="0.35" stroke="#34d399" stroke-width="2"/><text x="72" y="198" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">700</text><text x="72" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">0</text><text x="72" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">55%</text><rect x="114" y="120" width="44" height="86" rx="4" fill="#facc15" fill-opacity="0.35" stroke="#facc15" stroke-width="2"/><text x="136" y="198" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1.300</text><text x="136" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><text x="136" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">33%</text><rect x="178" y="81" width="44" height="125" rx="4" fill="#facc15" fill-opacity="0.35" stroke="#facc15" stroke-width="2"/><text x="200" y="198" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1.900</text><text x="200" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><text x="200" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">10%</text><rect x="242" y="41" width="44" height="165" rx="4" fill="#fb8b8b" fill-opacity="0.35" stroke="#fb8b8b" stroke-width="2"/><text x="264" y="198" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2.500</text><text x="264" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">3+</text><text x="264" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">2%</text><path d="M34 206H314" stroke="#64748b" stroke-width="2"/><path d="M34 140H314" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="320" y="145" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">meta</text><path d="M34 74H314" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="320" y="79" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">contrato</text><text x="320" y="226" font-size="15" fill="#e6edf3" text-anchor="start">incidentes</text><text x="320" y="248" font-size="15" fill="#a9b7c6" text-anchor="start">chance</text></svg>
```

::: limite O que o modelo deixa de fora
Incidentes de verdade variam de tamanho e chamam outros. A taxa de 0,6 sai de poucos períodos e é incerta. E o lançamento não soma só ruído: ele também pode criar incidentes. O livro do Google conta que mudanças causam cerca de 70% das paradas deles [@ebp2018]. O modelo serve para comparar planos, e não para prometer 12,2% a alguém.
:::

## Quanto custa passar de 2,3% para 12,2%
Bento quer uma resposta em dinheiro. Suponha, com números inventados, que o desconto no contrato seja de 90 mil e que cada passagem renda 2. As 5.000 passagens a mais trazem 10 mil. O risco a mais custa, em média, $(0{,}122 - 0{,}023) \times 90.000 \approx 8.900$.

Deu quase empate, e o empate ensina. Se a decisão dependesse do desconto, um erro pequeno na previsão de vendas mudaria tudo. Falta na conta o que nenhum contrato paga: quem ficou no ponto sem passagem, o atendimento que vai ouvir a reclamação, a noite de quem está de plantão. **O SLA põe preço em uma parte do dano, e justamente a parte que já foi negociada.** O SLO existe para decidir antes que a conversa vire preço.

## A mesma parada, duas contas honestas
O conserto da primeira passada somou pedidos antes de dividir. Alguns contratos fazem outra coisa. Leia a definição que a Amazon usa no acordo do S3, em palavras da aula: o mês é cortado em intervalos de 5 minutos; em cada um se calcula a parcela de pedidos com erro; a disponibilidade é 100% menos a **média dessas parcelas**; e um intervalo sem nenhum pedido conta como erro zero [@s3sla]. É a média das médias, escrita em contrato, e por gente que sabe o que faz.

O programa aplica as duas contas às quatro semanas da Bilhete Já. Tudo para por algumas horas, na sexta cheia ou na madrugada vazia.

```python rodar
def duas_contas(horas, movimento):
    """Tudo falha por algumas horas. Dois modos de contar."""
    intervalos = 28 * 24 * 12
    por_intervalo = 200_000 / intervalos
    parados = horas * 12
    falhas = parados * por_intervalo * movimento
    por_pedido = 1 - falhas / 200_000
    por_tempo = 1 - parados / intervalos
    return falhas, por_pedido, por_tempo


print("parada              falhas  por pedido  por intervalo")
for nome, horas, movimento in (
    ("sexta, 3 h", 3, 5),
    ("madrugada, 3 h", 3, 0.1),
    ("madrugada, 8 h", 8, 0.1),
):
    f, pedido, tempo = duas_contas(horas, movimento)
    print(f"{nome:<16}{f:>10.0f}{pedido:>12.2%}{tempo:>15.2%}")
```

Olhe a coluna da direita na primeira e na segunda linha. É o mesmo número, 99,55%, para 4.464 falhas e para 89. **Uma conta mede o relógio, e a outra mede as pessoas.** Na sexta, o contrato por intervalo diz "cumprido" enquanto 2,2% dos pedidos do mês foram perdidos. Na madrugada longa, acontece o contrário: a equipe vê 99,88% e comemora, e o contrato está furado, com 98,81%.

```svg alt="Três pares de barras. Sexta, 3 horas: 2,23% de falhas por pedido e 0,45% por intervalo. Madrugada, 3 horas: 0,04% e 0,45%. Madrugada, 8 horas: 0,12% e 1,19%. A linha do contrato está em 1%" legenda="A barra mostra a parte que falhou em cada conta. Quem passa da linha tracejada fura o contrato. Nos casos 1 e 3, as duas contas dão respostas opostas."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><rect x="16" y="12" width="14" height="14" rx="3" fill="#6aaeff"/><text x="36" y="25" font-size="15" fill="#6aaeff" text-anchor="start">por pedido</text><rect x="150" y="12" width="14" height="14" rx="3" fill="#c084fc"/><text x="170" y="25" font-size="15" fill="#c084fc" text-anchor="start">por intervalo</text><text x="16" y="67" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Sexta</text><text x="16" y="88" font-size="15" fill="#a9b7c6" text-anchor="start">3 horas</text><rect x="112" y="52" width="214" height="18" rx="3" fill="#6aaeff"/><text x="333" y="66" font-size="15" fill="#6aaeff" text-anchor="start">2,23%</text><rect x="112" y="74" width="43" height="18" rx="3" fill="#c084fc"/><text x="216" y="88" font-size="15" fill="#c084fc" text-anchor="start">0,45%</text><text x="16" y="127" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Madrugada</text><text x="16" y="148" font-size="15" fill="#a9b7c6" text-anchor="start">3 horas</text><rect x="112" y="112" width="4" height="18" rx="3" fill="#6aaeff"/><text x="123" y="126" font-size="15" fill="#6aaeff" text-anchor="start">0,04%</text><rect x="112" y="134" width="43" height="18" rx="3" fill="#c084fc"/><text x="216" y="148" font-size="15" fill="#c084fc" text-anchor="start">0,45%</text><text x="16" y="187" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Madrugada</text><text x="16" y="208" font-size="15" fill="#a9b7c6" text-anchor="start">8 horas</text><rect x="112" y="172" width="12" height="18" rx="3" fill="#6aaeff"/><text x="131" y="186" font-size="15" fill="#6aaeff" text-anchor="start">0,12%</text><rect x="112" y="194" width="114" height="18" rx="3" fill="#c084fc"/><text x="233" y="208" font-size="15" fill="#c084fc" text-anchor="start">1,19%</text><path d="M208 42V232" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="208" y="252" font-size="15" fill="#fb8b8b" text-anchor="middle">contrato: 1% de falhas</text></svg>
```

::: teorema A distância entre as duas contas
Divida a janela em $K$ intervalos. No intervalo $i$ chegam $n_i$ pedidos, e a parcela $e_i$ falha. Seja $\bar n$ a média dos $n_i$ e $\bar e$ a média simples dos $e_i$. A falha por pedido é
$$ E = \frac{\sum n_i e_i}{\sum n_i} = \bar e + \frac{1}{K\,\bar n}\sum_{i=1}^{K} (n_i - \bar n)(e_i - \bar e) $$
:::

::: demonstracao
Abra o produto: $\sum (n_i - \bar n)(e_i - \bar e) = \sum n_i e_i - \bar e \sum n_i - \bar n \sum e_i + K \bar n \bar e$. Como $\sum n_i = K\bar n$ e $\sum e_i = K\bar e$, sobram $\sum n_i e_i - K\bar n\bar e$. Divida por $K\bar n = \sum n_i$ e some $\bar e$. O resultado é $\sum n_i e_i / \sum n_i$.
:::

O segundo termo mede se as falhas moram nas horas cheias ou nas vazias. Se moram nas cheias, a conta por intervalo **favorece quem fornece**. Se moram nas vazias, favorece quem compra. O domingo da primeira passada é o segundo caso, com um sinal enorme: 12,6% de falha pela média dos dias e 0,27% por pedido. A manchete e o contrato erram para lados opostos com a mesma fórmula.

Nenhuma das duas é a certa. Um hospital que usa o sistema às três da manhã quer a conta do relógio. Uma loja quer a dos pedidos. O erro é assinar uma e vigiar a outra.

## A folga só protege quem usa a mesma régua
Juntando as peças, dá para dizer com exatidão quando uma meta interna mais dura protege o contrato.

::: teorema Quando o aviso vem antes
Se meta e contrato usam o mesmo SLI, na mesma janela, e a meta é mais exigente ($s > c$), todo período que fura o contrato fura também a meta. Se o SLI ou a janela são diferentes, isso pode falhar.
:::

::: demonstracao
Se o SLI vale $x$ e $x < c$, então $x < c < s$, e a meta foi furada. Para a segunda parte, a madrugada de 8 horas é um contraexemplo: por pedido, 99,88% cumpre a meta de 99,5%; por intervalo, 98,81% fura o contrato de 99,0%.
:::

A primeira passada recusou a opção "mesmo número nos dois" porque a equipe descobriria o problema junto com a multa. Falta uma opção pior e mais comum: **números diferentes em réguas diferentes**, em que a equipe descobre o problema pela multa. Mogul e Wilkes avisam, da experiência deles, que não é trivial fazer uma meta interna disparar sempre antes da externa [@mogul2019, p. 137].

O conserto custa uma tarde. Pegue os últimos doze meses de dados, aplique a fórmula do contrato e a da equipe, e procure um mês em que elas discordem. Se houver, a equipe passa a vigiar as duas.

## De onde sai o 99,5
A primeira passada recusou prometer 100% porque "o custo cresce muito". Dá para transformar a frase em conta. O livro de exercícios do Google resume a economia: cada nove a mais custa mais caro, e a vantagem para as pessoas se aproxima de zero [@workbook2018]. Um modelo simples, da aula, põe as duas coisas na mesma equação.

Chame de $f$ a parcela de falhas. Cada falha causa um dano $h$, e chegam $N$ pedidos. Do outro lado, manter $f$ pequeno custa $k/f$: cortar as falhas pela metade dobra o custo. O total é $C(f) = hNf + k/f$.

::: teorema A melhor parcela de falhas não é zero
O custo total é mínimo em $f^{*} = \sqrt{\dfrac{k}{hN}}$, e nesse ponto o dano e a prevenção custam o mesmo.
:::

::: demonstracao
Para $a, b > 0$, $a + b \ge 2\sqrt{ab}$, com igualdade só quando $a = b$. Com $a = hNf$ e $b = k/f$, o produto é $hNk$, que não depende de $f$. Logo $C(f) \ge 2\sqrt{hNk}$, e o mínimo ocorre quando $hNf = k/f$, ou seja, $f^2 = k/(hN)$.
:::

Com números inventados: 200.000 pedidos, dano de 4 por falha e $k = 20$. Dá $f^{*} = \sqrt{20/800.000} = 0{,}5\%$, uma meta de 99,5%. Se cada falha custasse 100 vezes mais, porque se trata de um remédio e não de uma passagem, a meta iria a 99,95%. O dano cresceu cem vezes, e as falhas toleradas caíram dez.

Três avisos cabem ao lado da fórmula. A curva $k/f$ é um palpite: na vida real, o custo sobe aos degraus. O $h$ é uma média, e o dano de quem perde a última viagem do dia não é o de quem compra para o mês que vem. E o modelo supõe que quem paga a prevenção é quem sofre o dano. Quando são pessoas diferentes, a meta escolhida por uma não é a melhor para a outra, e volta-se à razão de existir um contrato.

## Serviço pequeno não aguenta meta grande
Há um último jeito de o número enganar: faltar gente. A linha de Mirante, uma cidade fictícia, vende 200 passagens por período. Com meta de 99,5%, cabe **uma** falha. O programa compara dois serviços: um bom, que falha 0,3% das vezes, e um ruim, que falha 0,7%.

```python rodar
from math import comb


def mais_que(limite, n, chance):
    """Chance de haver mais falhas que o limite."""
    ate = range(limite + 1)
    return 1 - sum(comb(n, i) * chance**i * (1 - chance) ** (n - i) for i in ate)


print("pedidos  cabem  alarme à toa  problema escondido")
for n in (100, 200, 1000, 5000):
    cabem = n * 5 // 1000
    bom = mais_que(cabem, n, 0.003)
    ruim = 1 - mais_que(cabem, n, 0.007)
    print(f"{n:>7}{cabem:>7}{bom:>14.0%}{ruim:>20.0%}")
```

Com 200 pedidos, o serviço bom dispara o alarme em 12% dos períodos, e o ruim passa despercebido em 59%. É quase jogar moeda. Com 5.000, o SLO enxerga. As falhas aqui são independentes; com tombos, piora.

A decisão não é relaxar a meta. É admitir que, abaixo de alguns milhares de pedidos, porcentagem é o instrumento errado. Quatro saídas:

- **Alongar a janela** para um trimestre e aceitar saber mais tarde.
- **Juntar** linhas pequenas em um grupo, com cuidado para o grupo não esconder a pior delas.
- **Contar casos**: "toda falha em Mirante é lida por uma pessoa". Com uma ou duas por mês, isso é possível.
- **Testar por conta própria**, com compras simuladas de hora em hora. Hauer e colegas alertam que, em aplicações complexas, pedidos simulados não representam o que as pessoas fazem [@hauer2020, p. 547].

# linhas
## Linhas 1 e 2: "pedido que deu certo" esconde quatro escolhas
"200.000 pedidos válidos, 1.300 falharam" parece um fato. São quatro decisões, e cada uma muda o SLI.

| Escolha | Opções da Bilhete Já | Quem fica de fora em cada uma |
|---|---|---|
| Onde medir | No servidor, na porta de entrada ou no celular | Medindo no servidor, some quem nem conseguiu conectar |
| O que é falha | Erro, demora acima de 5 segundos ou passagem errada | Sem a demora, some quem desistiu de esperar |
| O que é um pedido | Cada clique ou cada compra | Contando cliques, quem insistiu cinco vezes pesa cinco |
| Quem conta | Todas as pessoas ou todas as tentativas | Contando tentativas, some quem compra pouco |

A última linha tem evidência. Tamás Hauer e colegas mediram os aplicativos de escritório do Google de duas formas. Em um deles, 1% das pessoas fazia 62% dos pedidos. A taxa de sucesso, que conta pedidos, seguia essa minoria [@hauer2020, p. 552]. Em outro caso, um programa de fora repetia sem parar uma operação que falhava para um punhado de gente, e a taxa do cliente inteiro desabou, sem que os demais sentissem [@hauer2020, p. 553]. A medida proposta por eles conta **minutos de cada pessoa**, com peso igual para todas. Levou cerca de um ano para implantar em todos os produtos, e a maior parte do tempo foi gasta decidindo quais operações uma pessoa chega a perceber [@hauer2020, p. 555].

A lição para a folha é de proporção. A discussão sobre 99,5% ou 99,9% costuma durar uma reunião inteira. A discussão sobre o que é um pedido dura um minuto, e mexe mais no resultado.

## Linhas 3 e 4: a meta que ninguém assinou não segura ninguém
"Abaixo de 99,5%, a equipe para as novidades." O livro de exercícios do Google lista o que precisa ser verdade antes de usar um orçamento de erro: todas as partes aprovaram a meta; quem opera acha possível cumpri-la em condições normais; a organização se comprometeu a decidir com base nela; e existe um processo para revê-la [@workbook2018]. Bento assinou em janeiro. Por isso ele muda de lado sem ser derrotado.

O mesmo livro publica um modelo de política. Vale notar o tom. Ela declara que **não é punição**: serve para dar à equipe permissão de cuidar só da estabilidade quando os dados mostram que isso importa mais [@ebp2018]. Estas são as peças, com o que acrescentamos para a Bilhete Já:

| Peça | No modelo do Google [@ebp2018] | Na Bilhete Já, proposta da aula |
|---|---|---|
| Gatilho | Orçamento das últimas quatro semanas esgotado | O mesmo |
| Ação | Param mudanças, menos urgências e correções de segurança | O mesmo, e a novidade de Bento espera |
| Exceção | A causa foi uma rede da empresa toda ou outra equipe que já parou | A causa foi a operadora do cartão |
| Lição obrigatória | Um incidente que gasta mais de 20% do orçamento pede análise escrita | Acima de 200 falhas de uma vez |
| Desacordo | Sobe para a direção técnica | Noel decide em um dia útil, por escrito |
| Fim | Volta a caber na meta | O mesmo, com data de revisão da meta em junho |

A linha da exceção é a que mais ensina. Sem ela, a primeira parada por culpa de um terceiro desmoraliza a regra. Com ela larga demais, tudo vira culpa de terceiro. Escreva as exceções **antes** e conte quantas vezes foram usadas. Três em um trimestre é sinal de que a meta mede outra coisa. O número três é sugestão da aula.

## Quando a meta furou e ninguém reclamou, a errada pode ser a meta
A reação automática a uma meta furada é trabalhar mais. O mesmo livro oferece uma tabela que cruza três coisas: a meta foi cumprida? Quanto trabalho manual o serviço exige? As pessoas estão satisfeitas [@workbook2018]? Duas linhas surpreendem.

- **Meta furada, gente satisfeita:** afrouxe a meta. Você está pagando por algo que ninguém sente.
- **Meta cumprida, gente insatisfeita:** aperte a meta. Ou, acrescenta a aula, mude a medida.

```svg alt="Quadro de duas por duas casas. Meta cumprida e gente satisfeita: pode arriscar mais. Meta cumprida e gente insatisfeita: aperte a meta ou troque a medida. Meta furada e gente satisfeita: afrouxe. Meta furada e gente insatisfeita: conserte" legenda="A coluna vem do SLI, e a linha vem das pessoas. As duas casas em amarelo são as que a equipe costuma pular, porque nelas quem está errado é o número."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="166" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">meta cumprida</text><text x="312" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">meta furada</text><text x="12" y="84" font-size="15" fill="#a9b7c6" text-anchor="start">gente</text><text x="12" y="104" font-size="15" fill="#a9b7c6" text-anchor="start">satisfeita</text><text x="12" y="180" font-size="15" fill="#a9b7c6" text-anchor="start">gente</text><text x="12" y="200" font-size="15" fill="#a9b7c6" text-anchor="start">insatisfeita</text><rect x="98" y="40" width="138" height="86" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="167" y="78" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">arrisque</text><text x="167" y="100" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">mais</text><rect x="244" y="40" width="138" height="86" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="313" y="78" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">afrouxe</text><text x="313" y="100" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">a meta</text><rect x="98" y="136" width="138" height="86" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="167" y="174" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">aperte ou</text><text x="167" y="196" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">troque a medida</text><rect x="244" y="136" width="138" height="86" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="313" y="174" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">conserte</text><text x="313" y="196" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">o serviço</text></svg>
```

É um conselho de quem pratica, e não um resultado de experimento. O valor dele está em pôr uma segunda fonte na mesa. O livro sugere começar pelo barato: contar chamados de suporte por dia, comparar com o gasto do orçamento por dia e olhar os dias em que os dois discordam. No exemplo deles, houve um dia com 5 chamados e 10% do orçamento perdido, e outro com 40 chamados e nenhuma perda [@workbook2018]. São os dois dias mais interessantes do gráfico. Em um, a medida viu algo que as pessoas não viram. No outro, as pessoas viram algo que a medida não vê.

## Linha 5: um contrato real, lido com as sete perguntas
O acordo público do S3, o serviço de armazenamento da Amazon, cabe em duas páginas. Li a versão de 28 de novembro de 2023, ainda no ar em 28 de dezembro de 2026. As respostas abaixo são resumo da aula para a classe padrão [@s3sla].

| Pergunta | Resposta do documento |
|---|---|
| Que fração? | Erros internos sobre pedidos, em intervalos de 5 minutos, e a média deles |
| Que janela? | O mês de cobrança |
| Quem mede? | O fornecedor calcula. O cliente junta os próprios registros para pedir |
| O que acontece? | Crédito de 10% abaixo de 99,9%, 25% abaixo de 99,0% e 100% abaixo de 95,0%, sobre o gasto naquele serviço |
| Com quem? | O titular da conta |
| É automática? | Não. É preciso abrir um chamado até o fim do segundo mês de cobrança depois do incidente, com datas, horários e registros |
| Quem muda? | O documento é uma política do fornecedor, com data de atualização |

Três detalhes merecem uma leitura lenta. O crédito vale contra **faturas futuras**. Ele é, em regra, o **único remédio** previsto para a indisponibilidade. E ficam fora as causas alheias ao controle razoável do fornecedor [@s3sla]. Nada disso é segredo nem trapaça. É o que se compra pelo preço.

Agora a conta. Suponha que a Bilhete Já gaste 12.000 por mês nesse serviço e que a parada de sexta, de 3 horas, venha dele. Pela média dos intervalos, o mês fecha em 99,55%, e o crédito é de 10%: 1.200. As 4.464 compras perdidas, a 4 de margem cada uma e supondo que ninguém voltou, somam 17.856. O crédito cobre 6,7% da perda. Os valores são inventados, e a ordem de grandeza é a lição: **o SLA de um fornecedor grande não é um seguro**. Ele é um sinal de que o fornecedor acredita no próprio serviço a ponto de apostar algum dinheiro, como dizem Mogul e Wilkes [@mogul2019, p. 137]. Quem precisa de seguro contrata seguro, ou constrói uma saída.

Os mesmos autores trazem a outra metade. Promessas de contrato miram o desastre. Elas ficam longe do resultado esperado, e poucos clientes ficariam felizes com um serviço que só cumprisse o contrato [@mogul2019, p. 137]. Comparar fornecedores pelo SLA é comparar o pior que cada um aceita pagar, e não o que cada um entrega.

## No Brasil, há um SLA que paga sozinho
Compare com a conta de luz. A Aneel fixa limites para a duração e a quantidade de interrupções **de cada consumidor**. Se a distribuidora passa deles, deve uma compensação, que entra como desconto na fatura **sem que a pessoa peça** [@aneel2025].

Em 2024 foram 27,3 milhões de compensações, no total de R\$ 1,122 bilhão [@aneel2025]. Dá cerca de R\$ 41 cada uma, em média. Em 2022, a agência mudou a regra de propósito: menos pagamentos, e cada um cerca de quatro vezes maior, para concentrar o dinheiro em quem tem o pior serviço [@aneel2025].

Repare em duas decisões de projeto escondidas ali, ambas ausentes do contrato de nuvem:

- **Quem prova.** No S3, o cliente. Na luz, ninguém precisa provar nada. Salman Baset comparou acordos de nuvem pública em 2012 e encontrou o mesmo padrão em todos os que examinou: a detecção da falha ficava com o cliente [@baset2012].
- **Para quem vai.** A regra de 2022 trocou muitos trocados por menos pagamentos que se notam. Um crédito de 10% para todo mundo e um crédito grande para quem mais sofreu podem custar parecido e dizem coisas diferentes.

Uma consequência automática transforma o SLA em custo certo de falhar. Uma consequência que depende de pedido o transforma em um teste de paciência, e quem tem menos tempo perde. Esta leitura é da aula.

## O que dizer em cada mesa, com o mesmo 99,35%
Quando o número chega, cada pessoa precisa ouvir a parte que muda o dia dela. Quatro recados prontos, que são modelo da aula:

- **Para o plantão, na segunda às 9h.** "Fechamos com 1.300 falhas, 300 além do que cabia. Seiscentas vieram do incidente de sexta. Hoje a prioridade é a causa dele. As novidades esperam."
- **Para quem cuida do produto.** "A compra da volta sai da agenda desta semana. Volta quando couber na meta: pelo ritmo de hoje, reavaliamos no dia 14. Se houver um motivo para abrir exceção, Noel decide por escrito."
- **Para o jurídico.** "Pela conta do contrato, o mês está cumprido, e cabem mais 700 falhas até o fim. Se passarmos de 1.700, você é a primeira a saber, no mesmo dia."
- **Para a diretoria.** "O serviço ficou abaixo da nossa meta e acima do contrato. Não há desconto a pagar. Ainda não sabemos se as falhas mexeram nas compras, e traremos a comparação em três semanas."

O último recado contém a frase mais difícil: "ainda não sabemos". Ela protege a diretoria de tirar do SLI uma conclusão que ele não dá.

## O Pix separa a meta do ponto em que dói
O Manual de Tempos do Pix mostra outra solução. Cada participante tem dezenas de indicadores, e a meta de todos é 100% de cumprimento. Só que a consequência não nasce ao perder a meta. Ela é avaliada contra um **valor de referência**, por trimestre: 90 para os maiores, 86, 83 e 80 para as faixas seguintes. O próprio manual explica o motivo: dar condições para que os participantes ajustem seus sistemas enquanto convergem para a meta [@pixtempos, p. 24-26]. Abaixo da referência, o Manual de Penalidades prevê multa com valor-base de R\$ 50 mil a R\$ 100 mil, multiplicado por um fator de ponderação [@bcb507, art. 18].

É a mesma arquitetura da Bilhete Já, feita por um regulador: um número que puxa e outro que cobra, com um espaço entre os dois para trabalhar. O manual também decide, com clareza rara, de quem é a culpa. A falha de um fornecedor de tecnologia **conta** contra o participante. A do próprio Banco Central e a do celular da pessoa não contam [@pixtempos, p. 18-19]. As contas desse índice, com a disponibilidade de cada categoria, estão em [aula:metricapix].

## Linha 6: o KPI não é o andar de cima do SLI
"Passagens por cliente ativo" aparece no fim da folha, e dá vontade de imaginar uma escada: SLI bom leva a KPI bom. Entre os dois há preço, rota, concorrência, feriado e hábito. O serviço é uma causa entre muitas, e às vezes pequena. Como ligar um resultado às causas dele é o assunto de [aula:arvore].

A pergunta honesta entre Yara e Noel é estreita: **quem encontrou falha compra menos depois?** Ela pode ser respondida com os dados que a empresa já tem.

1. Separe quem teve ao menos uma falha no mês e quem não teve.
2. Compare as compras dos dois grupos nos três meses **seguintes**.
3. Desconfie na hora. Quem compra mais encontra mais falhas, porque tenta mais. O grupo com falha vai parecer melhor cliente.
4. Compare, então, pessoas com o mesmo número de compras no trimestre anterior.
5. Melhor ainda: use uma falha que atingiu gente ao acaso, como a queda de um servidor que atendia metade das pessoas.

O passo 3 é a armadilha em que se cai sem perceber. Sozinho, ele produziria um relatório concluindo que falhas aumentam a fidelidade. Esse último exemplo é uma caricatura da aula, e o mecanismo é real: chama-se confusão, e está em [aula:lermetrica].

## Onde entra o OKR
O título da aula traz uma quinta sigla. Ela não mede o serviço nem promete nada a ninguém. Ela aparece quando a decisão da semana não resolve.

O orçamento de erro responde a "o que fazer **agora**?". Se a meta furou em três dos últimos quatro períodos, parar novidades virou rotina, e a causa continua lá. Aí o problema muda de sigla:

- **Objetivo:** quem compra na sexta à noite confia que vai dar certo.
- **Resultado-chave:** incidentes com mais de 200 falhas, de 8 para 3 por trimestre.
- **Aposta:** tirar a reserva de assentos do caminho do pagamento.
- **Guarda:** o SLO continua valendo. Ele não é suspenso porque existe um OKR.

O contrário também acontece. O resultado-chave é alcançado, e o número volta a ser vigiado, com 3 como limite. Essa ida e volta entre papéis está em [aula:kpi].

## A folha da segunda-feira, reescrita
Com tudo isso, a folha das seis linhas ganha colunas. É um modelo da aula, preenchido.

| | SLI | SLO | SLA | KPI |
|---|---|---|---|---|
| Pergunta | Quanto deu certo? | Mudamos de prioridade? | Devemos algo? | O negócio vai bem? |
| Conta | Compras concluídas em até 5 s ÷ compras iniciadas | A mesma, ao menos 99,5% | A do contrato, ao menos 99,0% | Passagens ÷ clientes ativos |
| Janela | Cada dia | Quatro semanas corridas | Mês do calendário | Mês |
| Dona ou dono | Yara | Bento e Yara, juntos | Sílvia | Noel |
| Se falhar | Nada | Param novidades | Desconto automático | Reunião de preço e rota |
| Ao lado, sempre | Falhas por cidade | Exceções usadas | A mesma parada na régua da equipe | Quanto da queda é serviço |

A última linha é a que faltava na primeira versão. Cada número leva um companheiro que o desmente quando ele erra.

## A mesma folha para uma tabela de vendas
Uma equipe de dados não tem pedidos que falham. Tem uma tabela que chega tarde ou chega errada. As siglas servem do mesmo jeito, e a fração muda. O exemplo é fictício.

| Sigla | Na tabela de vendas do dia | Quem se levanta |
|---|---|---|
| SLI | Manhãs em que a tabela estava completa às 7h ÷ manhãs úteis | Ninguém |
| SLO | Ao menos 19 de cada 20 manhãs | A equipe de dados para de criar tabelas novas |
| SLA | Se faltar às 9h, a equipe avisa a loja e manda o arquivo de ontem | A loja deixa de esperar e trabalha com o de ontem |
| KPI | Produtos em falta na prateleira | A diretoria de lojas |
| OKR | De 9 para 2 manhãs perdidas por trimestre | Dados e lojas, juntas |

Duas coisas mudam em relação à Bilhete Já. O SLA aqui é **interno**, entre áreas, e a consequência não é dinheiro: é um plano B combinado. Ele cumpre a definição de Mogul e Wilkes [@mogul2019, p. 137] e vale mais que uma multa entre dois orçamentos da mesma empresa. E a amostra é minúscula. São umas 20 manhãs por mês, e uma falha já gasta o orçamento inteiro. Por isso a equipe lê cada manhã perdida, em vez de discutir a porcentagem. Como tratar isso com quem consome os dados é assunto de [aula:podados].

## Uma hora para dar decisão a cada número
O roteiro serve para uma equipe que já tem painel e quer descobrir para que ele serve. Os tempos são sugestão da aula.

1. **Liste os números que aparecem com "SL" ou "KPI" no nome (10 min).** Sem discutir.
2. **Para cada um, complete em voz alta (15 min):** "se cair abaixo de tanto, *fulana* faz *isto*". Se ninguém completar, risque a sigla e escreva "métrica".
3. **Procure dois números com a mesma decisão (5 min).** Um deles sobra.
4. **Procure uma decisão sem número (10 min).** "Quando a gente avisa o cliente?" costuma não ter.
5. **Ponha lado a lado a régua da equipe e a do contrato (10 min).** Mesma fração? Mesma janela? Mesma fonte?
6. **Simule o pior (10 min).** Leia uma parada real do ano passado e pergunte a cada pessoa o que ela teria feito, e em que hora saberia.

O sexto passo é o mais valioso, porque troca opinião por memória. Se três pessoas derem três horários diferentes para "quando soubemos", o problema é anterior a qualquer sigla.

# quebre
## O acordo assinado que não tinha nível nenhum
Thayssa Carvalho acompanhou por dezesseis meses, entre 2006 e 2007, uma fábrica de software de Pernambuco que trabalhava com "acordos de nível de serviço". Eram cinco acordos, um por projeto, cobrindo dezoito demandas. A dissertação, da Universidade Federal de Pernambuco, os examinou com os indicadores de um método de gestão de TI [@carvalho2007, p. 66-72].

O que ela encontrou cabe em quatro linhas:

- Os cinco foram **aprovados pelo cliente**, alguns mais de uma vez.
- Definiam bem o escopo, as responsabilidades e a comunicação.
- **Nenhum nível de serviço estava estabelecido de forma explícita.** A porcentagem de serviços que atendeu ao combinado não pôde ser calculada, porque não havia combinado.
- Nada disso influía no pagamento, para mais ou para menos [@carvalho2007, p. 69-70].

Metade das demandas teve menos de 75% das entregas no prazo. A única pesquisa de satisfação feita em todo o período teve nota 2,38 de 5 [@carvalho2007, p. 72, 85]. A autora conclui que faltar o nível é, provavelmente, a falha mais importante, porque sem ele não há como cuidar da expectativa de ninguém [@carvalho2007, p. 83].

O estudo é de uma empresa só, há quase vinte anos, e os "clientes" eram projetos internos. O valor dele está em ser um caso limpo de algo que continua comum: **o documento tem o nome da sigla, as assinaturas e a capa, e nenhuma decisão mora ali**. O teste leva um minuto. Abra o seu SLA e procure uma frase que comece com "se". Se não houver nenhuma, você tem uma carta de intenções.

## O serviço caiu, e o indicador do negócio subiu
Na sexta-feira, 8 de julho de 2022, uma atualização de rede deu errado na Rogers, uma das maiores operadoras do Canadá. A rede inteira caiu. Ficaram sem funcionar celular e internet, meios de pagamento, serviços do governo e até o acesso ao telefone de emergência, durante boa parte do dia. Muita gente continuou com problemas pelo fim de semana [@cbc2022b].

Agora leia pelas siglas. Os números são os da imprensa e da empresa.

| Sigla | O que aconteceu |
|---|---|
| SLI | Desabou. Não é preciso casa decimal |
| Consequência para o cliente | Cinco dias de crédito, cerca de 150 milhões de dólares canadenses [@cbc2022b] |
| KPI do trimestre seguinte | **221 mil** novas linhas de celular, descontadas as que saíram [@cbc2022b] |
| Decisão de engenharia | 261 milhões para separar a rede de celular da rede de casa [@cbc2022a] |

Quem olhasse o KPI concluiria que a parada não importou. Um especialista ouvido na reportagem oferece outra leitura: os clientes tinham poucas opções para onde ir [@cbc2022b]. **Um KPI de negócio pode ficar verde porque o serviço é bom ou porque a porta de saída é estreita**, e ele não distingue as duas coisas.

Há um terceiro número no caso, e é um vazio. A empresa informou ao regulador que não tinha dados para calcular a perda econômica causada a terceiros [@cbc2022a]. A pessoa que não conseguiu ligar para a emergência não aparece no SLI, no crédito, nem nas novas linhas. O preço do dano maior não estava em lugar nenhum da folha.

Dois limites. Lemos a imprensa, e não o relatório técnico, que não abriu para nós. E os créditos foram uma decisão da empresa depois do fato; não sabemos o que cada contrato previa.

## Cumprir a meta e decepcionar: a energia elétrica brasileira
Uma moradora acha que a distribuidora é ruim. A distribuidora mostra que está dentro dos limites. As duas podem estar certas. Um estudo de 2026 sobre a regulação brasileira parte exatamente desse desencontro: as empresas apresentam resultados alinhados às metas, e as reclamações aumentam. Depois de examinar os documentos legais, a conclusão é que o caminho entre a interrupção e a penalidade é complexo e pouco eficaz, e que os incentivos para melhorar a qualidade são fracos perto dos incentivos para cortar custo [@dasilva2026].

Ponha ao lado os números oficiais de 2024: as interrupções ficaram mais curtas e mais raras na média nacional, e mesmo assim as compensações passaram de R\$ 1 bilhão [@aneel2025]. As médias melhoram, e 27 milhões de vezes no ano alguém teve um serviço pior que o limite individual.

Lemos só o resumo do estudo, e por isso não sabemos como ele mediu a percepção. A aula tira dele uma pergunta, e não uma prova: **a sua consequência chega a quem decide sobre dinheiro, ou se perde em um formulário?**

## A promessa que premia abandonar quem já esperou demais
Muita central promete assim: "80% das ligações atendidas em até 20 segundos". Parece cuidado com quem liga. Siga a fila por dentro. Uma pessoa está esperando há 25 segundos. Para a promessa, **ela já está perdida**: atendê-la agora ou daqui a dez minutos dá no mesmo. A pessoa que acabou de chegar ainda pode ser "salva". Quem persegue o número atende a segunda. O raciocínio e o exemplo são da aula.

Joseph Milner e Tava Olsen estudaram um caso aparentado. Uma central tinha clientes com contrato e clientes sem contrato, e dava preferência aos primeiros **só nas horas vazias**, justamente quando a preferência menos importava. Pela análise deles, com contratos sobre um percentil da espera, esse comportamento é racional. Eles defendem incluir no contrato um termo que reflita a variação da espera, além do percentil [@milner2008].

A central não trapaceou. Ela fez o que o contrato pagava. Para a sua folha, há três consertos, do mais barato ao mais caro:

- Publicar, ao lado do percentil, a **maior espera** do dia.
- Ter uma segunda promessa para quem passou da primeira: "ninguém espera mais de cinco minutos".
- Cobrar pela soma dos minutos além do limite, e não pela contagem de pessoas.

O que acontece quando um número vira alvo é um assunto inteiro, tratado em [aula:goodhart]. Aqui interessa uma parte: em um SLA, a esperteza é **contratada**, e quem a escreveu foi você.

## Quanto mais confiável o serviço, menos o contrato enxerga
Parece natural pagar o fornecedor pelo tempo no ar. Sang-Hyun Kim e colegas mostram um problema para equipamentos críticos, que falham raramente. Se quase não há paradas, o cliente tem pouquíssimas observações para saber se o fornecedor investiu em recuperação ou teve sorte. O modelo deles indica que o contrato por desempenho pode sair **caro** justamente quando o equipamento é muito confiável, porque é difícil dar o incentivo certo com tão pouca informação. E a escolha entre medir a duração média das paradas ou a soma delas cria incentivos diferentes [@kim2010].

Traduza para a nuvem com cuidado, porque o estudo é um modelo de outro setor. Um serviço que para uma vez a cada três anos passa trinta e cinco meses com 100%. O relatório mensal diz a mesma coisa sobre quem tem um plano de recuperação testado e sobre quem não tem. O SLA só vai separar os dois no dia em que já for tarde.

A consequência para quem compra é medir outra coisa enquanto nada acontece: a data do último teste de recuperação, quanto tempo ele levou, quem participou. Isso se pede em contrato, e não aparece em nenhuma porcentagem.

## O contrato rígido e a conversa que ele abafa
Se os contratos falham assim, a saída é confiar mais e escrever menos? Jahyun Goo e colegas ouviram executivos de TI da Coreia do Sul sobre terceirização. O resultado principal contraria a oposição: acordos bem estruturados **andam junto** com relações melhores, com mais confiança e compromisso. Formal e informal se completam. Há uma exceção no próprio estudo. As cláusulas que tratam de **mudanças** apareceram associadas a menos confiança, como se substituíssem a conversa [@goo2009].

É pesquisa de opinião com executivos, em um país, e não prova o que causa o quê. Hart e Moore descrevem a mesma tensão na teoria. Um contrato muito preciso deixa pouco espaço para desacordo e mágoa, e o preço é não conseguir se ajustar quando o mundo muda [@hart2008, p. 2]. A leitura que a aula leva: escreva com firmeza o que se mede e o que acontece se falhar, e deixe espaço para conversar sobre o que vai mudar. Um contrato que tenta prever toda mudança ensina as partes a citar parágrafos.

::: debate Publicar a meta interna para o cliente?
**A favor.** Quem depende do serviço planeja melhor. O livro do Google diz que, sem uma meta publicada, as pessoas inventam a sua, e erram para os dois lados [@sre2016]. Esconder que a equipe mira em 99,5% e promete 99,0% parece jogo.

**Contra.** Publicada, a meta vira ponto de referência. No dia em que falhar, o cliente cobra como se fosse contrato. A equipe passa a escolher uma meta que nunca fura, e o aviso antecipado morre.

**Onde cada lado tem razão.** Entre equipes da mesma empresa, publique: quem constrói em cima precisa do número real. Para fora, publique o **histórico** em vez da meta: "nos últimos doze meses, ficou entre 99,2% e 99,9%". Histórico informa sem prometer. É a sugestão da aula, e tem um custo: o mês ruim também aparece.
:::

## O comparativo que escolheu o fornecedor errado
Um exemplo inventado, montado com peças reais. A Bilhete Já compara dois fornecedores de pagamento.

| | Fornecedor A | Fornecedor B |
|---|---|---|
| SLA | 99,99% | 99,5% |
| Conta | Média de intervalos de 5 minutos, no servidor dele | Pagamentos concluídos, no nosso registro |
| Crédito | 10% da fatura, a pedido | 30% da fatura, automático |
| Fora da conta | Manutenção avisada com 24 horas | Nada |
| Últimos 12 meses, medidos por nós | 99,1% | 99,4% |

A planilha do comitê tinha uma linha só para isso, "SLA", e A ganhou por meio ponto. As outras quatro linhas não cabiam na célula. **Duas porcentagens só se comparam quando a fração, a janela, a fonte e as exceções são as mesmas.** Antes disso, são duas frases em línguas diferentes.

O remédio é pedir a mesma coisa aos dois: os registros brutos de três meses, para a sua própria conta. Quem se recusa também respondeu.

## A regra que só vale quando não dói
O orçamento de erro tem uma fraqueza que nenhum manual resolve. Ele é testado no pior dia: o lançamento prometido ao maior cliente, a campanha já paga, a diretoria olhando. Se a regra ceder ali, todos aprendem que ela é decorativa. A decisão da primeira passada mostra isso na opção "lançar para todo mundo".

Existe também o defeito contrário. Uma equipe com medo de gastar o orçamento passa a adiar mudanças boas, inclusive as que deixariam o serviço mais seguro. O livro de exercícios do Google sugere o oposto: com a meta cumprida e as pessoas satisfeitas, acelere os lançamentos ou cuide de outro serviço [@workbook2018]. **Um orçamento que nunca é gasto também está errado.** Ou a meta é frouxa, ou a equipe parou de tentar.

Procuramos um estudo que comparasse equipes com e sem política de orçamento de erro, medindo falhas e entregas. Não encontramos nesta busca. O que existe é relato de quem usa, escrito por quem inventou. Trate a prática como uma boa hipótese de trabalho, e guarde os seus próprios números de antes e de depois.

## Quem não está em nenhuma das siglas
Volte à folha e procure pessoas.

O **SLI** pesa cada pedido igual. Quem compra uma passagem por ano, para visitar a mãe, pesa um. A agência que compra mil pesa mil. Se o aplicativo falha em celulares antigos, a taxa quase não se move.

O **SLO** protege a prioridade da equipe. Ele também põe alguém acordado às três da manhã. Uma meta mais dura é, na prática, mais noites interrompidas para as mesmas quatro pessoas. O livro de exercícios manda olhar o trabalho manual ao lado da meta [@workbook2018], e a folha da Bilhete Já não tinha essa coluna.

O **SLA** é entre a Bilhete Já e as empresas de ônibus. Quem perdeu a viagem não é parte dele. O desconto vai para a empresa, e a passageira fica com a noite na rodoviária. No Brasil, a relação dela com quem vendeu é outra conversa, com regras próprias de defesa do consumidor, e pede quem é habilitado.

O **KPI** conta clientes ativos. Quem desistiu depois da terceira falha saiu do denominador, e a média de passagens **por cliente ativo** pode até subir com a saída dela.

Três perguntas para fechar a reunião, propostas pela aula: quem falhou mais de uma vez neste mês, e onde mora? Quem parou de tentar? Quem acordou para manter este número verde?

# agora
## Exercícios, da sigla certa à demonstração

::: exercicio 1. Que decisão mora aqui?
Uma rede de bibliotecas tem estas frases no painel. Diga que sigla cabe em cada uma e o que falta: (a) "Tempo médio de resposta do catálogo: 1,8 segundo." (b) "Se menos de 98% das buscas responderem em 3 segundos na semana, a equipe para de mexer no visual." (c) "O fornecedor nos deve 5% se o catálogo ficar fora por mais de 4 horas no mês." (d) "SLA de atendimento: ser cordial." (e) "Visitantes que levam um livro: 31%." (f) "De 31% para 40% até dezembro."
:::

::: solucao
(a) É um SLI incompleto. Média de quê, medida onde, em que semana? E a média esconde quem esperou vinte segundos. (b) SLO completo: medida, janela, limite e consequência para dentro. Falta quem declara que parou. (c) SLA. Falta dizer quem mede e se o desconto é automático. (d) Não é nenhuma das siglas. É um valor bonito, sem medida nem consequência. (e) Métrica do negócio. Vira KPI no dia em que alguém disser o que faz se ela cair. (f) Resultado-chave. Falta o objetivo em palavras.

A letra (d) é tentadora em contratos de verdade. Compare com o caso de Pernambuco.
:::

::: exercicio 2. O orçamento em falhas
Um serviço recebe 2.400.000 pedidos em quatro semanas. A meta é 99,9%, e o contrato promete 99,5%. Houve 3.000 falhas. Calcule o sucesso, o orçamento da meta, quanto dele foi usado e quantas falhas ainda cabem no contrato. Quem age?
:::

::: solucao
Sucesso: $1 - 3.000/2.400.000 = 99{,}875\%$. O orçamento da meta é 0,1%, ou 2.400 falhas. Foram usados 125%. O contrato aguenta 0,5%, ou 12.000, e sobram 9.000. A equipe age. O jurídico fica sentado.

Repare na folga: do limite de dentro ao de fora são 9.600 falhas, quatro vezes o orçamento inteiro. Na Bilhete Já era uma vez. As duas equipes têm "meta mais dura que o contrato", e só uma delas tem tempo.
:::

::: exercicio 3. A fórmula da distância, à mão
Três intervalos tiveram 100, 300 e 800 pedidos, com 0%, 2% e 5% de falha. Calcule a falha pela média dos intervalos e por pedido. Confira a diferença com o teorema. Quem é favorecido se o contrato usar a média dos intervalos?
:::

::: solucao
Média dos intervalos: $(0 + 2 + 5)/3 = 2{,}33\%$. Por pedido: $(0 + 6 + 40)/1.200 = 3{,}83\%$. Diferença de 1,5 ponto.

Pelo teorema, com $\bar n = 400$ e $\bar e = 2{,}33\%$: $(-300)(-2{,}33) + (-100)(-0{,}33) + (400)(2{,}67) = 700 + 33 + 1.067 = 1.800$ em pedidos vezes pontos. Dividindo por 1.200, dá 1,5 ponto.

As falhas moram nas horas cheias, e o contrato por intervalo mostra menos do que as pessoas sentiram. Quem fornece é favorecido, sem ter mentido.
:::

::: exercicio 4. Quatro semanas corridas protegem o mês do calendário? (demonstração)
A equipe confere todos os dias se as falhas dos últimos 28 dias passam de 0,5% dos pedidos desses 28 dias. O contrato olha o mês do calendário, de até 31 dias, com limite de 1%. As duas contas são por pedido. Mostre que, se o mês furar o contrato, a meta terá furado em algum dia **até o fim do mês**. Depois explique por que a prova não vale para um limite interno de 0,6%.
:::

::: solucao
Chame de $F$ as falhas e de $R$ os pedidos do mês, com $F > 0{,}01R$. Considere duas janelas de 28 dias: a que começa no primeiro dia do mês e a que termina no último. Como $28 + 28 \ge 31$, juntas elas cobrem o mês inteiro. As falhas das duas somam ao menos $F$, então uma delas tem ao menos $F/2 > 0{,}005R$ falhas. Os pedidos dessa janela são no máximo $R$. A parcela dela passa de 0,5%, e a meta furou no dia em que ela terminou, que está dentro do mês.

Com 0,6%, o argumento garante só que alguma janela passa de 0,5%, o que não obriga a passar de 0,6%. Pode ainda acontecer; deixa de ser certo. A regra prática que sai daqui: com janelas diferentes, uma meta com **metade** das falhas do contrato resiste ao desencontro. É uma razão para o 99,5% com 99,0% que a primeira passada não contou.

A prova não diz que o aviso vem **cedo**. Ele pode tocar no último dia.
:::

::: exercicio 5. Mesmo percentual, filas diferentes
Uma central promete atender 80% das ligações em até 20 segundos. Em um dia, a fila A atende 80 pessoas em 15 segundos e 20 pessoas em 10 minutos. A fila B atende 100 pessoas em 25 segundos. Qual cumpre? Qual você preferiria? Escreva uma cláusula que ponha a segunda na frente.
:::

::: solucao
A cumpre, com exatos 80%. B falha com 0%. A espera média de A é $(80 \times 15 + 20 \times 600)/100 = 132$ segundos; a de B é 25. Quase todo mundo prefere B.

Uma cláusula possível: "o desconto é proporcional à soma dos segundos acima de 20, em todas as ligações". Em A são $20 \times 580 = 11.600$ segundos. Em B, $100 \times 5 = 500$. Agora B paga pouco, e A paga 23 vezes mais. O preço é explicar a conta para quem assina. Outra saída mantém os 80% e acrescenta "ninguém espera mais de 2 minutos". É menos precisa, e todo mundo entende.
:::

::: exercicio 6. O preço de prometer mais
Com o modelo de incidentes da aula (base de 700 falhas, incidentes de 600, média de 0,6 por período), a Bilhete Já pensa em prometer 99,5% também no contrato, para ganhar um cliente. O desconto é de 90 mil por período furado. Quanto o contrato novo precisa render a mais, por período, só para empatar?
:::

::: solucao
Com limite de 1.000 falhas, um incidente já fura: a chance é $1 - e^{-0{,}6} \approx 45{,}1\%$. Com 2.000, era 2,3%. O custo médio sobe de cerca de 2.080 para 40.600 por período, e o cliente novo precisa trazer uns 38.500 a mais.

A conta favorece quem promete demais, porque deixa de fora o resto: sem folga, todo aviso é também uma multa, e a equipe para de testar qualquer coisa. Antes de vender o meio ponto, reduza a base e os incidentes. Prometer primeiro e melhorar depois é o caminho mais caro.
:::

## Um caso de qualificação: a matrícula que abriu às oito
::: exercicio 7. Contrato cumprido, fila na calçada
Uma prefeitura fictícia contrata um portal de matrícula escolar por 40 mil por mês. Os dados são inventados.

- **Contrato.** Disponibilidade de 99,5% no mês, pela média de intervalos de 5 minutos, medida no servidor do fornecedor. Crédito de 5% da fatura, se pedido em 30 dias, com registros.
- **O dia.** Em janeiro, as vagas abriram às 8h de uma segunda. O portal ficou fora das 8h às 11h. Não houve outra parada no mês, que teve 31 dias.
- **Pedidos.** Foram 500.000 no mês. Nas três horas, chegaram 60.000, e todos falharam.
- **Pessoas.** 1.900 famílias começaram e não terminaram naquele dia. Uma semana depois, 1.300 tinham conseguido. As vagas nas escolas mais procuradas acabaram às 14h da própria segunda.
- **KPI da secretaria.** "Vagas preenchidas até 31 de janeiro": 96%, o melhor ano da série.
- **Por aparelho.** Entre quem usou celular, 71% concluíram a matrícula. Entre quem usou computador, 96%.
- **Uma voz.** Ondina, secretária de escola, digitou à noite as fichas de 340 famílias que foram até lá. Não recebeu hora extra.
- **Duas propostas.** O fornecedor oferece 99,9%, com a mesma conta, por 30% a mais. O secretário quer aplicar "a multa máxima" e anunciar isso na segunda. O contrato vence em março.

Escreva uma página: o que cada sigla diz, o que se pode exigir hoje, o que fazer com as famílias, o que mudar no próximo contrato e o que responder às duas propostas.
:::

::: solucao Uma resposta defensável, comentada
**O que cada sigla diz.** Pelo contrato, foram 36 intervalos parados em 8.928, e o mês fecha em 99,60%. **Cumprido.** Por pedido, 88,0%. O KPI diz que nunca foi tão bom. Os três números estão certos, e nenhum descreve aquela segunda-feira.

**O que se pode exigir hoje.** Crédito, nenhum: o contrato foi cumprido na régua que a prefeitura assinou. A "multa máxima" seriam 2 mil, e nem ela é devida. Anunciar uma punição que não existe expõe a prefeitura. Dá para exigir um relatório da causa, e quem advoga deve verificar se há outra obrigação descumprida, fora dessa cláusula.

**As famílias, primeiro.** As vagas mais disputadas acabaram às 14h, com o portal fora na metade da manhã. Quem insistiu por computador passou na frente. Reabrir a distribuição dessas vagas entre todas as famílias que tentaram na segunda, com critério público, é mais importante que qualquer número deste texto. Ligar para as 600 que não voltaram: elas não reclamaram, e isso não quer dizer que resolveram.

**Ondina.** Pagar as horas. E registrar que o plano de emergência do serviço foi uma pessoa que ninguém escalou.

**O próximo contrato.** A conta por matrículas concluídas, com registro da prefeitura. Uma cláusula para os **dias críticos**, listados com antecedência: naqueles dias, cada hora fora tem consequência própria e automática. Teste de carga acompanhado, duas semanas antes. Resultado aberto por aparelho. Um caminho de papel definido, com gente escalada e paga.

**A proposta de 99,9%.** Recusar como está. Ela custa 144 mil por ano e permite 44 minutos fora por mês, medidos pela mesma média. Se a parada se repetisse, o crédito seria de 5% da fatura nova, uns 2.600. Paga-se caro por um número melhor na régua errada. Vale perguntar quanto custa só o reforço nos dias críticos.

**Os 71% no celular.** São outro problema, que existia antes da parada e vai continuar depois. Pedem um OKR próprio, e não uma cláusula.

**Outra resposta se sustenta.** Trocar de fornecedor em março, se o relatório mostrar que o teste de carga nunca foi feito. Custa migração e risco perto do próximo janeiro. Precisa vir com a conta nova no contrato, ou o fornecedor seguinte cumprirá 99,6% com a mesma fila na calçada.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| A régua | Afirma que o contrato foi furado | Calcula 99,60% e aceita | Mostra 99,60% e 88,0% e explica de onde vem a distância |
| O KPI | Comemora ou ignora os 96% | Diz que não mede acesso | Mostra que vaga cheia não diz **quem** entrou |
| Famílias | Só o próximo contrato | Reabre prazo | Reabre as vagas disputadas e procura quem sumiu |
| Propostas | Aceita 99,9% ou a multa | Recusa as duas | Recusa com conta e diz o que compraria |
| Trabalho invisível | Não cita Ondina | Agradece | Paga, e põe o plano de emergência no contrato |

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Em contratos públicos de serviço digital, quem precisa provar que o serviço falhou?

**Por que importa.** Na conta de luz, a compensação é automática. No contrato de nuvem que lemos, depende de pedido. Ninguém precisa supor o que é comum nos contratos brasileiros: eles são públicos.

**Método.** Estudo documental. Sorteie 60 contratos do portal nacional de contratações públicas. Para cada um, responda às sete perguntas da aula. Duas pessoas codificam em separado, com regras escritas antes, e o acordo entre elas é relatado.

**Análise.** Quantos têm nível numérico? Quantos dizem a fração e a janela? Em quantos o desconto é automático? Dá para relatar tudo com proporções e intervalos.

**Ameaças à validade.** O texto do contrato não é a prática: a fiscalização pode ser melhor ou pior que o papel. Anexos somem. Contratos grandes podem seguir modelos, e 60 documentos viram dez redações.

**Ética.** Documentos públicos. Cite órgãos e cláusulas, e não os nomes de fiscais.

# lembrar
## O que está firme e o que é aposta
**Provado, dentro das suposições.** A meta interna mais dura avisa antes do contrato quando os dois usam a mesma fração e a mesma janela. Com frações diferentes, a equipe pode estar no verde com o contrato furado. A distância entre a média dos intervalos e a conta por pedido depende de as falhas caírem em horas cheias ou vazias. Com 28 dias corridos de um lado e o mês do outro, metade das falhas do contrato é uma margem que resiste.

**Medido, em outros lugares.** Em um grupo de 32 serviços famosos, 25 não chegavam a 99,9% na média dos anos. Em um aplicativo, 1% das pessoas fazia 62% dos pedidos. Consumidores com um problema bem resolvido avaliaram o serviço como quem não teve problema. Cinco acordos assinados não tinham nível nenhum.

**Aposta razoável.** Que parar novidades quando o orçamento acaba melhore o serviço. Que as sete perguntas evitem brigas. Que publicar o histórico seja melhor que publicar a meta. São propostas, algumas de quem pratica e outras desta aula.

## O que ainda se discute
**Prometer resultado ou comportamento?** Mogul e Wilkes duvidam de que promessas de resultado, como velocidade, sejam viáveis em máquinas divididas. Eles propõem expectativas dos dois lados: o que o cliente pode esperar e o que o fornecedor pode esperar do cliente [@mogul2019, p. 139-140]. Quem compra pode ouvir nisso uma desculpa elegante. A Aneel foi pelo caminho oposto, com resultado por consumidor e pagamento automático [@aneel2025]. As duas respostas vêm de mundos diferentes: em um há concorrência e mil usos possíveis; no outro, um monopólio e um produto só.

**Contar pedidos ou pessoas?** Hauer e colegas defendem os minutos de cada pessoa [@hauer2020, p. 548]. Dá mais trabalho e exige guardar o que cada uma fez, com o cuidado que isso pede. A conta por pedido continua atraente porque cabe em uma tarde.

**O SLO é um KPI?** Pelo vocabulário desta aula, um SLO tem limite, dono e ação, e se parece com o KPI de [aula:kpi]. A diferença está no assunto: um fala do serviço, e o outro, do negócio. Se a sua empresa usa uma palavra só para os dois, tudo bem. Não deixe que use uma **decisão** só.

## Três perguntas abertas e como investigar cada uma
::: aberto Parar novidades melhora o serviço?
**Por que está aberta:** a prática é recomendada em guias de quem a criou [@workbook2018], e não encontramos nesta busca uma comparação controlada.
**Método:** em uma empresa com muitas equipes, adotar a regra em datas sorteadas.
**Dado:** falhas por pessoa, mudanças entregues e horas de plantão, seis meses antes e doze depois.
**Ameaça:** equipes que esperam a vez podem mudar por conta própria.
**O que mudaria a conclusão:** se as falhas caírem igual nas equipes que ainda não adotaram, o que ajudou foi medir, e não parar.
:::

::: aberto Como avaliar um SLO?
**Por que está aberta:** Mogul e Wilkes fecham o artigo perguntando como analisar as próprias metas para saber se elas sustentam as decisões que queremos tomar [@mogul2019, p. 141].
**Método:** reunir um ano de decisões de uma equipe e perguntar, uma a uma, se a meta as teria mudado.
**Dado:** decisões tomadas, valor do SLI na data, chamados de suporte na semana.
**Ameaça:** depois do fato, todo mundo jura que a meta foi levada em conta. Use registros da época.
**O que mudaria a conclusão:** se nenhuma decisão mudaria, a meta é relatório.
:::

::: aberto Pagar automaticamente muda o comportamento de quem fornece?
**Por que está aberta:** a compensação da energia é automática, e o estudo de 2026 ainda vê incentivos fracos [@dasilva2026]. Os dois fatos convivem mal.
**Método:** usar a mudança de regra de 2022, que elevou o valor por compensação, e comparar bairros que passaram a render pagamentos maiores com bairros parecidos em que nada mudou.
**Dado:** interrupções por conjunto de consumidores, que são públicas.
**Ameaça:** tempestades e obras mudam no mesmo período.
**O que mudaria a conclusão:** se não houver diferença, o problema é o tamanho do valor ou quem o sente dentro da empresa.
:::

## Leve isto para a segunda-feira
Pegue o serviço mais importante da sua equipe e responda por escrito:

1. Qual é a fração do nosso SLI? O que ficou de fora do denominador?
2. O que fizemos, de verdade, na última vez em que a meta furou?
3. O contrato usa a mesma conta que nós? Alguém já aplicou as duas ao mesmo mês?
4. Na hora mais cheia, quantos minutos separam a meta do contrato?
5. O desconto é automático? Quem na empresa saberia pedir o do nosso fornecedor, e até quando?
6. Quem falhou mais de uma vez neste mês?
7. Se todas as siglas estivessem verdes, quem ainda estaria reclamando?

**Quatro frases para copiar.**

| Sigla | Frase |
|---|---|
| SLI | "Medimos compras concluídas em até 5 segundos, sobre compras iniciadas, no celular da pessoa." |
| SLO | "Se passarem de 1.000 falhas em 28 dias, Bento suspende novidades no mesmo dia, até voltar a caber." |
| SLA | "Se o mês do calendário ficar abaixo de 99,0%, pela mesma conta, o desconto de 10% entra sozinho na próxima fatura." |
| KPI | "Se as passagens por cliente ativo caírem dois meses seguidos, Noel reúne preço, rota e serviço em uma semana." |

**Quando não usar.** Se o serviço tem vinte usos por mês, leia cada falha e esqueça a porcentagem. Se a equipe tem três pessoas e um cliente, uma conversa por semana vale mais que um contrato de nível. E, se ninguém vai parar nada quando a meta furar, não a chame de SLO. Chame de esperança e escolha outra coisa para medir.
