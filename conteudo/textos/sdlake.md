# ideia
## Trinta domínios são um problema de decisões por mês, e não de terabytes
Olívia terminou a primeira passada dizendo que o caso era sobre quem espera quem. Vale dar nome ao que ela contou.

::: definicao Superfície de decisão, nesta aula
A **superfície de decisão** de uma plataforma é a lista de escolhas que alguém precisa fazer por mês para que os dados circulem. Cada escolha tem quatro campos:

1. **O quê**: publicar, mudar uma coluna, classificar, conceder acesso, abrir exceção, aposentar.
2. **Quem decide**: domínio, centro ou máquina.
3. **Com que prova**: o que a pessoa, ou a regra, precisa olhar.
4. **O que acontece enquanto ninguém decide**: espera, segue como estava, ou é negado.
:::

O nome é da aula. Ele muda a primeira conta de um caso. "Quinhentos terabytes" dimensiona armazenamento, um serviço que se compra. "Seiscentas mudanças por mês" dimensiona gente, que se contrata, treina e perde. Com 30 domínios, a segunda conta aperta antes, e a aula [aula:numlake] trata da primeira.

O quarto campo costuma ficar em branco, e é onde uma banca pergunta. Se a conferência cai, o que acontece com quem ia publicar? E com quem ia **ler**? Mais adiante você verá que a primeira passada respondeu bem à primeira pergunta e deixou a segunda pela metade.

## Padronizar e integrar são duas perguntas, e Raízes responde diferente a cada uma
"Centralizar ou descentralizar?" mistura duas perguntas. Jeanne Ross, Peter Weill e David Robertson separam as duas quando ajudam uma empresa a escolher o seu modelo de operação. A primeira: o trabalho de uma área depende dos dados de outra? A segunda: a empresa ganha se todas trabalharem do mesmo jeito? As respostas formam quatro combinações [@ross2006, p. 27-30].

Aplique à cooperativa. O cadastro de cooperados serve a safra, fretes, crédito e assistência técnica: a primeira resposta é **sim**. Fretes agenda caminhão; safra mede chuva e colheita. Obrigar as duas a trabalhar igual não rende nada: a segunda resposta é **não**.

| | Trabalham do mesmo jeito | Trabalham cada uma do seu jeito |
|---|---|---|
| **Dependem dos dados umas das outras** | Um processo só, um dado só | **Raízes**: dado comum, processo livre |
| **Quase não dependem** | Mesma receita, dados separados | Cada uma por si, com serviços comuns |

Essa célula dita o desenho. O centro cuida do que **atravessa** domínios: o identificador da pessoa cooperada, a classificação, o contrato, o catálogo. Não cuida de como a safra calcula produtividade. Quem começa pelas ferramentas costuma padronizar o contrário: todas com o mesmo modelo de pipeline, e cada uma com o seu código de cooperado.

Zhamak Dehghani chega ao mesmo corte por outro caminho. O modelo do domínio fica com quem o conhece. O jeito de identificar alguém que aparece em vários domínios é decisão de todos [@dehghani2020]. A teoria por trás de repartir decisões, com os casos em que centralizar ganhou, está em [aula:federar].

## O que fica no centro muda conforme o autor
"Governança federada" aparece em quase todo desenho, e os autores não concordam sobre o que sobra no meio.

**Dehghani** quer um grupo formado por representantes dos domínios e da plataforma. Ele escreve poucas regras globais, e a plataforma as executa. Certificar conjuntos de dados em um ponto central deixa de fazer sentido [@dehghani2020].

**Arif Wider e colegas**, que construíram uma plataforma dessas na consultoria em que Dehghani trabalhava, conservam uma função central com poder de proibir: quem cuida de proteção de dados define os níveis e as políticas, e a equipe do domínio etiqueta e decide cada pedido [@wider2023, p. 5-6].

**Oliver Angélil e Jan Migon**, em um texto de 2026, defendem um centro forte no começo. Para eles, a maior parte dos fracassos vem de supor que descentralizar já resolve, e a responsabilidade deve migrar aos poucos, de 80% no centro para 25% [@angelil2026, p. 2, 6-7]. As porcentagens são uma proposta, sem medição.

**Gaston Besanson**, economista, monta um modelo em que ninguém tem má vontade e mesmo assim falta o dado que serve a todos, porque quem o prepara paga sozinho [@besanson2026, p. 9-10]. A conta dele aparece em "Preveja".

As quatro posições cabem em uma pergunta para a banca: **o centro escreve, executa, ensina ou produz?** Em Raízes, o centro escreve e executa as regras, ensina os novatos e produz um só dado, o cadastro comum. Diga os quatro verbos, e a palavra "federada" deixa de carregar o desenho sozinha.

## A mesma conversa já aconteceu com os serviços
Nada disso começou com dados. Quando empresas dividiram sistemas em serviços, no começo dos anos 2000, apareceram as mesmas perguntas: quem pode publicar, quem decide o formato, quem avisa sobre uma mudança. Abel Goedegebuure e colegas acharam as duas histórias tão parecidas que usaram as arquiteturas de referência dos serviços para organizar o que 114 textos de mercado diziam sobre data mesh [@goedegebuure2024, p. 1].

Uma lição daquela época serve de aviso. O barramento central, criado para dar ordem, virou o lugar por onde tudo passava e onde tudo esperava. [aula:soa] conta essa parte. Em uma entrevista, a comparação rende uma frase: "não quero que a conferência vire o barramento dos dados; por isso ela só olha o contrato, e nunca transforma o conteúdo".

Há uma diferença que pesa contra os dados. Um serviço que muda quebra quem o chama **na hora**, com um erro. Uma tabela que muda de unidade continua respondendo, e o número errado aparece semanas depois, em um relatório de outra área. O contrato de dados precisa ser mais desconfiado que o de serviço.

## O que o lakehouse resolve sozinho, e o que ele não resolve
Michael Armbrust e colegas propuseram o lakehouse em 2021 como armazenamento em formato aberto, com gestão de tabelas e desempenho de armazém por cima [@armbrust2021, p. 1]. Isso resolve um pedaço do caso: 30 domínios e vários motores leem os **mesmos** arquivos, sem uma cópia por área. A comparação com o armazém e com o data lake está em [aula:lakehouse].

O formato aberto traz um problema de governança que o banco de dados antigo não tinha. No banco, a tabela só se abria pela porta do banco. No lakehouse, os arquivos estão em um endereço, e quem tem acesso ao endereço lê sem passar pelo catálogo. A equipe da Databricks que descreveu o Unity Catalog coloca esse desvio como um dos problemas centrais do projeto. A resposta deles tem duas peças: cada endereço pertence a no máximo um item do catálogo, e ninguém recebe acesso direto ao armazenamento, só uma credencial temporária, emitida depois da conferência [@chandra2025, p. 2].

São autores descrevendo o próprio produto, e o princípio vale para qualquer ferramenta: **se existe um caminho até os arquivos que não passa pela regra, a regra é um pedido**. É a primeira coisa a desenhar, antes das 30 caixinhas dos domínios.

## O que fica com as aulas vizinhas
- Os quatro princípios do data mesh, e se a organização tem condições para eles: [aula:mesh2].
- Gasto, fronteira de publicação e quem paga: [aula:numlake].
- Escrever uma política e testá-la: [aula:politicaacesso]. Os papéis de quem cuida: [aula:donosdados3].
- Catálogo e linhagem por dentro: [aula:catalogo]. Contrato: [aula:contrato]. Permissões no produto: [aula:uc] e [aula:mascara].
- Comparar rotas de evolução de uma plataforma que já existe: [aula:sdmigra].

# imagine
## A feira acerta na divisão e esconde o que acontece embaixo das bancas
**Onde acerta.** A regra comum é curta e fácil de conferir de fora: a balança está aferida ou não. O que é difícil de conferir, como a qualidade da fruta, fica com quem entende.

**Onde engana.** As bancas de uma feira competem, e quase não dependem umas das outras. Domínios de dados se alimentam: a fruta de uma vira o suco da outra. Se a primeira banca trocar a laranja por tangerina sem avisar, na feira ninguém mais sente. Em Raízes, o relatório de crédito para.

**O que esconde.**

- **Quem carrega caixas de madrugada.** A autonomia da banca custa trabalho à banca. Descentralizar não elimina as horas; muda quem as faz.
- **A entrada dos fundos.** Se há um portão sem fiscal, a balança aferida na entrada não prova nada.
- **A barraca vazia.** A feira aceita que um feirante falte. Um domínio que some deixa os outros sem dado.

# preveja
## "Automatizei 90%, então a espera caiu 90%"
Tente prever. Com 10% das mudanças indo para uma pessoa, a espera é curta. Com 20%, dobra? Com 30%, triplica?

A fila não sobe em linha reta. Ela quase não aparece até a equipe encher, e então dispara. A conta está na próxima parte. Por enquanto, guarde o palpite: entre 20% e 30% de exceção, quantas vezes a espera cresce?

## "Os domínios vão publicar o que os outros precisam"
Um desenho com 30 domínios supõe que cada um prepare dados pensando nos demais. Por que fariam isso?

Entrevistas com quinze profissionais em implantações de data mesh trazem a resposta do dia a dia. Para donos de produto de dados, atender outra área era trabalho extra, que disputava com todos os outros itens da lista. Os domínios raramente recebiam algo em troca [@bode2024, p. 11].

Besanson transforma a queixa em conta. Cada domínio escolhe quanto trabalho põe em deixar o dado **geral**: com nomes comuns, documentação, formato estável. O custo é só dele. O ganho se espalha pelos outros. Cada um para no ponto em que o próprio ganho paga o próprio custo, e a distância até o ideal da empresa cresce com o número de domínios [@besanson2026, p. 9-10].

Um exemplo da aula, com números inventados. Padronizar o cadastro de talhões custa 40 horas à safra e poupa 3 horas a cada um dos outros 29 domínios. Para a cooperativa, são 87 horas por 40. Para a safra, são 40 horas por nada. A safra não está sendo egoísta. Ela tem uma colheita para entregar.

```svg alt="A safra gasta 40 horas e ganha zero; os outros 29 domínios ganham, juntos, 87 horas" legenda="Compare as cores. Vale a pena para a cooperativa, e não vale para quem faz o trabalho."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">uma tabela de talhões, em horas</text><text x="14" y="58" font-size="15" text-anchor="start" fill="#fb8b8b">a safra gasta</text><rect x="14" y="66" width="120" height="26" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="142" y="85" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">40</text><text x="14" y="122" font-size="15" text-anchor="start" fill="#a9b7c6">a safra ganha</text><path d="M14 130v26" stroke="#a9b7c6" stroke-width="4"/><text x="26" y="149" font-size="17" text-anchor="start" fill="#a9b7c6" font-weight="700">0</text><text x="14" y="186" font-size="15" text-anchor="start" fill="#34d399">os outros 29 ganham</text><rect x="14" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="23" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="32" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="41" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="50" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="59" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="68" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="77" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="86" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="95" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="104" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="113" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="122" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="131" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="140" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="149" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="158" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="167" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="176" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="185" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="194" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="203" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="212" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="221" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="230" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="239" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="248" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="257" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="266" y="194" width="7" height="26" rx="2" fill="#34d399"/><text x="283" y="213" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">87</text></svg>
```

O modelo de Besanson vem de um autor só, é um texto preliminar, e ele mesmo avisa que os valores em dinheiro não são medidas. A direção ajuda a banca a ver que **a regra "todo produto tem contrato" não cria o produto que falta**. Alguém precisa pagar pelas 40 horas. As saídas usuais: o centro produz os poucos dados que todos usam; a diretoria encomenda e abate da meta do domínio; ou quem precisa manda uma pessoa ajudar.

## "Dobrar os domínios dobra o trabalho"
Dobra o número de publicações. O número de **pares** que podem depender um do outro cresce mais depressa: com $N$ domínios, são $N(N-1)$ ligações possíveis, contando a direção. Com 5, são 20. Com 30, 870. Nem todas existirão. O ponto é que ninguém consegue acompanhá-las em reunião.

Por isso, a segunda regra que uma banca espera ouvir, depois de "quem é o dono", é sobre a ligação: quem consome fica **registrado**. Sem o registro, uma mudança na safra é um tiro no escuro para até 29 áreas.

## "Se todos etiquetarem, saberemos o que é pessoal"
A conferência automática verifica se a etiqueta existe e se está na lista. Ela não sabe se é **verdadeira**. Um arquivo de observações da assistência técnica, marcado como "interno", pode trazer nome, dívida e briga de família de um produtor no meio do texto. O campo passa em todas as regras. Preveja quantos produtos assim existem entre os 300. Quem responde "nenhum" ainda não procurou.

# rodar
## A espera fica escondida até a equipe encher
A primeira passada comparou horas: 180 contra 560. A comparação diz se cabe. Ela não diz quanto se espera, porque os pedidos não chegam em ritmo de relógio. O programa usa a fórmula clássica para uma fila com quatro pessoas, chegadas irregulares e atendimento de duração variável. Os números são os de Olívia.

```python rodar
from math import factorial

PESSOAS, HORAS_MES, HORAS_CASO = 4, 140, 3
MUDANCAS = 600


def espera(parcela, pressa=1.0):
    chegam = MUDANCAS * parcela * pressa / HORAS_MES
    carga = chegam * HORAS_CASO
    uso = carga / PESSOAS
    if uso >= 1:
        return uso, None
    livre = sum(carga**k / factorial(k) for k in range(PESSOAS))
    topo = carga**PESSOAS / factorial(PESSOAS) / (1 - uso)
    chance = topo / (livre + topo)
    folga = PESSOAS / HORAS_CASO - chegam
    return uso, chance / folga


for nome, pressa in (("mês comum", 1), ("semana de pico", 1.8)):
    print(nome)
    for parcela in (0.10, 0.15, 0.20, 0.25, 0.30, 0.40):
        uso, horas = espera(parcela, pressa)
        fim = "sem fim" if horas is None else f"{horas:.1f} h"
        print(f"  {parcela:.0%} de exceção: uso {uso:.0%}, espera {fim}")
```

No mês comum, 20% de exceções custam quarenta minutos de espera. Com 25%, 2,3 horas. Com 30%, 19,4 horas de trabalho, mais de três dias úteis. Entre 20% e 30%, as exceções cresceram metade e a espera cresceu quase **trinta vezes**.

```svg alt="Colunas da espera média: 0,1 hora com 10% de exceções, 0,2 com 15%, 0,7 com 20%, 2,3 com 25%, 19,4 com 30% e sem fim com 40%" legenda="O salto está entre 25% e 30%. Até 20%, o problema quase não aparece."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">espera média, em horas de trabalho</text><rect x="20" y="205" width="46" height="3" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="43" y="197" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0,1</text><text x="43" y="228" font-size="15" text-anchor="middle" fill="#e6edf3">10%</text><rect x="82" y="205" width="46" height="3" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="105" y="197" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0,2</text><text x="105" y="228" font-size="15" text-anchor="middle" fill="#e6edf3">15%</text><rect x="144" y="203" width="46" height="5" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="167" y="195.38" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0,7</text><text x="167" y="228" font-size="15" text-anchor="middle" fill="#e6edf3">20%</text><rect x="206" y="193" width="46" height="15" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="229" y="184.82" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">2,3</text><text x="229" y="228" font-size="15" text-anchor="middle" fill="#e6edf3">25%</text><rect x="268" y="80" width="46" height="128" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="291" y="71.96" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">19,4</text><text x="291" y="228" font-size="15" text-anchor="middle" fill="#e6edf3">30%</text><rect x="330" y="58" width="46" height="150" rx="4" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="353" y="50" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">sem fim</text><text x="353" y="228" font-size="15" text-anchor="middle" fill="#e6edf3">40%</text><text x="200" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">parcela das mudanças que vai para uma pessoa</text></svg>
```

Agora olhe a semana de pico, em que as mudanças chegam 80% mais depressa. Fim de safra, fechamento do ano, uma lei nova. O limite cai para menos de 20%. O sinal de alerta da primeira passada, "reveja se passar de 20% por dois meses", protege o mês comum e chega tarde para o pico. Uma versão melhor vigia a espera: *reveja quando um em cada dez pedidos esperar mais de um dia*.

O modelo supõe equilíbrio e quatro pessoas igualmente capazes de tratar qualquer caso. Na vida, só uma entende de contrato e outra só de dado pessoal, e a fila real é pior. As condições da fórmula estão em [aula:little].

## Ligar os 30 domínios de uma vez não termina antes
Olívia desenhou o estado final. Uma banca experiente pergunta: **e no primeiro mês?** Um domínio novo erra mais, e alguém precisa sentar ao lado dele.

O programa supõe, com números inventados, que cada domínio que entra pede 60 horas do centro e que 60% das suas mudanças viram exceção no mês de entrada, depois 40%, 20% e 10%.

```python rodar
def entrar(por_mes, meses=18, dominios=30, capacidade=560):
    # parcela de exceção no 1º, 2º, 3º mês e depois
    curva = [0.60, 0.40, 0.20, 0.10]
    idades, fila, pior, fim = [], 0.0, 0.0, None
    for mes in range(1, meses + 1):
        novos = min(por_mes, dominios - len(idades))
        idades = [i + 1 for i in idades] + [0] * novos
        excecoes = sum(20 * curva[min(i, 3)] for i in idades)
        trabalho = excecoes * 3 + novos * 60
        fila = max(0.0, fila + trabalho - capacidade)
        pior = max(pior, fila)
        if fim is None and len(idades) == dominios:
            if fila == 0 and min(idades) >= 3:
                fim = mes
    return pior, fim


for ritmo in (30, 15, 10, 6, 5, 4, 3):
    pior, fim = entrar(ritmo)
    print(f"{ritmo:>2} por mês: maior atraso {pior:>5.0f} h, tudo em regime no mês {fim}")
```

Leia as duas colunas juntas. Ligar os 30 de uma vez acumula 2.480 horas de atraso, mais de quatro meses de trabalho da equipe inteira. E o fim chega no mês 9. Ligar cinco por mês também termina no mês 9, com um quarto do atraso. **A pressa não comprou nem um mês.** Quatro por mês quase não atrasa ninguém e termina no 11.

```svg alt="Entrada de domínios: 30 por mês acumulam 2.480 horas e terminam no mês 9; 10 por mês, 1.800 e mês 9; 5 por mês, 620 e mês 9; 4 por mês, 120 e mês 11; 3 por mês, zero e mês 13" legenda="A barra é o maior atraso. À direita, o mês em que todos ficam no ritmo normal. As três primeiras linhas terminam juntas."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">maior atraso acumulado, em horas</text><text x="14" y="64" font-size="15" text-anchor="start" fill="#e6edf3">30 por mês</text><rect x="112" y="47" width="150" height="24" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="270" y="65" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">2.480</text><text x="388" y="64" font-size="15" text-anchor="end" fill="#a9b7c6">mês 9</text><text x="14" y="106" font-size="15" text-anchor="start" fill="#e6edf3">10 por mês</text><rect x="112" y="89" width="109" height="24" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="228.871" y="107" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">1.800</text><text x="388" y="106" font-size="15" text-anchor="end" fill="#a9b7c6">mês 9</text><text x="14" y="148" font-size="15" text-anchor="start" fill="#e6edf3">5 por mês</text><rect x="112" y="131" width="38" height="24" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="157.5" y="149" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">620</text><text x="388" y="148" font-size="15" text-anchor="end" fill="#a9b7c6">mês 9</text><text x="14" y="190" font-size="15" text-anchor="start" fill="#e6edf3">4 por mês</text><rect x="112" y="173" width="7" height="24" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="127.258" y="191" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">120</text><text x="388" y="190" font-size="15" text-anchor="end" fill="#a9b7c6">mês 11</text><text x="14" y="232" font-size="15" text-anchor="start" fill="#e6edf3">3 por mês</text><rect x="112" y="215" width="4" height="24" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="124" y="233" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">0</text><text x="388" y="232" font-size="15" text-anchor="end" fill="#a9b7c6">mês 13</text><text x="388" y="270" font-size="15" text-anchor="end" fill="#a9b7c6">tudo no ritmo normal em...</text></svg>
```

O motivo é a capacidade fixa. As 60 horas por domínio e as exceções somam o mesmo total em qualquer ritmo; o que muda é quanto disso fica esperando. Ligar tudo junto só troca trabalho planejado por fila, e fila tem cliente irritado do outro lado. Quem vive isso conclui que "a governança não funciona", no segundo mês, quando ela ainda nem começou.

Em voz alta: "entram quatro por mês, começando pelo cadastro de cooperados, porque quase todos precisam dele. No mês 11, todos estão no ritmo normal. Se a diretoria quiser antes, o que compra tempo é gente para acompanhar a entrada, e não mais servidores".

## "Cerca de 10 produtos cada" quase nunca é verdade
A folha dá a média. Trinta áreas de verdade não são iguais. Suponha que seis delas façam 60 mudanças por mês e as outras 24, dez. A soma continua 600 e a média continua 20. **Nenhum domínio é médio.**

A diferença muda três coisas no desenho. A ordem de entrada: com os seis maiores primeiro, em dois meses 60% das mudanças já passam pela conferência automática. O tipo de ajuda: os seis precisam de um bom caminho por programa, porque publicam três vezes por dia útil; os 24 precisam de um formulário que se entenda sem treino, porque entre uma publicação e outra já esqueceram como se faz. E o custo relativo: 18 horas por mês não são nada para um time de oito pessoas e são muito para quem cuida de dados às sextas.

Na conversa, uma pergunta resolve: "o volume é parecido entre as áreas, ou poucas concentram?". Quase sempre poucas concentram, e a resposta dá a primeira onda de graça.

## As horas não somem: elas mudam de casa
A conta de 1.800 para 180 horas soa como economia de 90%. Falta perguntar para onde foi o resto. Parte virou regra automática. Parte foi para o domínio.

| Trabalho | Antes, no centro | Depois, no centro | Depois, em cada domínio |
|---|---|---|---|
| Revisar mudanças | 1.800 h/mês | 180 h/mês | 10 h/mês |
| Escrever os contratos dos 10 produtos | | | 40 h, uma vez |
| Responder a quem consome | difuso | | 8 h/mês |
| Manter regras e plataforma | | 200 h/mês | |

Os valores são inventados, e a forma é a que importa. Cada domínio ganhou cerca de 18 horas por mês, mais uma semana de trabalho na entrada. Somando os 30, são 540 horas por mês que ninguém pediu à diretoria. Nas entrevistas de Jan Bode e colegas, essa conta aparece em dois dos seis desafios relatados: a mudança de responsabilidade e a falta de recursos [@bode2024, p. 11].

Diga o total na entrevista. "O centro economiza 1.420 horas, os domínios recebem 540, e a diferença vem da automação." Quem mostra só a primeira parte será corrigido pelo primeiro gerente de domínio que ler a proposta. Em um domínio com três pessoas de dados, 18 horas são 4% do mês. Em um com **meia** pessoa, são um quarto dela.

## Uma publicação, do clique à leitura
O desenho em faixas mostra quem é quem. A banca pede o caminho. Aqui está ele, para uma mudança na tabela de entregas: a coluna `peso` passa de toneladas para quilos.

1. **Proposta.** Fretes altera o contrato em um repositório. A mudança ainda não tocou dado nenhum.
2. **Conferência.** Três regras rodam em segundos. Dono: existe e está ativo. Classificação: está na lista. Contrato: a unidade mudou, e isso quebra quem lê.
3. **Resposta.** Recusada, com o motivo e a saída: "mudar a unidade quebra 4 leitores; publique `peso_kg` ao lado e marque `peso` para sair em 60 dias".
4. **Nova proposta.** Fretes acrescenta a coluna. Agora nada quebra. Aprovada sem ninguém do centro.
5. **Publicação.** Dados e catálogo mudam juntos. Quem consome recebe o aviso da coluna que vai sair.
6. **Leitura.** O painel de crédito pede a tabela ao catálogo. O catálogo confere quem pede, e entrega uma credencial curta para aqueles arquivos.
7. **Registro.** Fica escrito quem leu, o quê e quando. Sessenta dias depois, é assim que Fretes descobre que ninguém mais usa a coluna antiga.

O passo 3 decide se os domínios vão gostar do sistema. "Contrato inválido" manda a pessoa para a fila do centro. Uma recusa que traz a saída resolve o caso em dez minutos.

O passo 5 esconde uma dificuldade. Atualizar várias tabelas de uma vez, sem que alguém leia metade velha e metade nova, não vem de graça nos formatos abertos: a garantia é por tabela [@sheng2026, p. 2]. A fronteira de publicação é o tema de [aula:numlake].

# linhas
## O piso é uma interseção, e por isso o domínio só consegue apertar
"O domínio pode ser mais rígido, nunca mais frouxo." A frase do desafio parece uma promessa de bom comportamento. Dá para construí-la de modo que o contrário seja impossível.

Escreva cada política como o conjunto de pedidos que ela **permite**. A do centro é $C$. A do domínio é $D$. A regra da plataforma é: só passa o que as duas permitem.

::: teorema O domínio nunca afrouxa
Se a permissão efetiva é $E = C \cap D$, então, qualquer que seja $D$:

1. $E \subseteq C$: nada que o centro proíbe passa;
2. se o domínio troca $D$ por $D' \subseteq D$, o conjunto efetivo só diminui;
3. se o centro troca $C$ por $C' \subseteq C$, todos os domínios ficam dentro do novo piso no mesmo instante.
:::

::: demonstracao
(1) Todo elemento de $C \cap D$ está em $C$. (2) Se $x \in C \cap D'$, então $x \in C$ e $x \in D' \subseteq D$, logo $x \in C \cap D$. (3) Pela parte 1 aplicada a $C'$, $C' \cap D \subseteq C'$, para cada $D$.
:::

A terceira linha é a mais valiosa em um lakehouse com 30 domínios. O centro aperta uma regra **uma vez**. Não precisa de 30 reuniões, nem de confiar que as 30 cópias serão atualizadas.

```svg alt="Dois círculos que se cruzam: o que o centro permite e o que o domínio permite. Só passa o que está nos dois" legenda="O domínio pode encolher ou deslocar o círculo tracejado. A parte verde continua dentro do azul."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><circle cx="150" cy="120" r="92" fill="#6aaeff" fill-opacity="0.16" stroke="#6aaeff" stroke-width="3"/><circle cx="250" cy="120" r="92" fill="#facc15" fill-opacity="0.14" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><text x="104" y="104" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">o centro</text><text x="104" y="124" font-size="15" text-anchor="middle" fill="#6aaeff">permite</text><text x="292" y="104" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">o domínio</text><text x="292" y="124" font-size="15" text-anchor="middle" fill="#facc15">permite</text><text x="200" y="112" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">passa</text><text x="200" y="132" font-size="15" text-anchor="middle" fill="#34d399">só aqui</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">o domínio mexe só no círculo dele;</text><text x="200" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">o que passa fica dentro do azul</text></svg>
```

Compare com o desenho de Wider e colegas. No exemplo deles, a regra global nega tudo, e uma regra do domínio de marketing libera os produtos do próprio domínio, prevalecendo sobre a global [@wider2023, p. 6-7]. Isso também é útil, e é **outra coisa**. Uma regra que o domínio pode sobrepor é um *padrão*. Uma que ele não pode é um *piso*. Quase toda plataforma precisa dos dois:

| | Padrão | Piso |
|---|---|---|
| Vale quando | O domínio não disse nada | Sempre |
| O domínio pode | Trocar | Apertar |
| Exemplo em Raízes | Ninguém de fora lê | CPF e telefone escondidos |
| Se o centro errar | O domínio corrige | Todos param |

Escreva de que tipo é cada regra. A confusão entre os dois produz os dois acidentes clássicos: um piso que alguém trata como sugestão, e um padrão que trava 30 equipes porque ninguém sabia que podia mudá-lo. A linguagem Cedar, da Amazon, tem uma construção para o piso: uma proibição sempre vence uma permissão, e sem permissão explícita a resposta é não [@cutler2024, p. 5].

Uma ressalva que a prova esconde: ela supõe que **todo** pedido passe pela interseção. O caminho direto aos arquivos, da parte "A ideia", fica fora de $E$.

## A classificação precisa descer o rio
Safra e fretes publicam certo. Alguém junta as duas tabelas em um relatório e marca "interno". O CPF veio de cooperados, passou por entregas e chegou ao relatório com a etiqueta errada. Ninguém mentiu: quem juntou não sabia.

A saída foi descrita por Dorothy Denning em 1976, para outro problema. Ela modelou as classes de segurança como um reticulado, e tirou dele as condições para um fluxo de informação seguro [@denning1976]. Reticulado é uma ordem em que quaisquer duas classes têm uma menor classe acima de ambas. Junte "interno" e "pessoal", e o resultado é "pessoal". Wider e colegas aplicam a ideia a produtos de dados: a etiqueta de sensibilidade passa, por padrão, do produto de origem para todos os derivados [@wider2023, p. 6].

```python rodar
ORDEM = ["público", "interno", "pessoal"]
PRODUTOS = {
    "clima": ("público", []),
    "cooperados": ("pessoal", []),
    "safra": ("interno", ["clima"]),
    "entregas": ("interno", ["safra", "cooperados"]),
    "painel_regional": ("público", ["entregas"]),
}


def maior(marcas):
    return max(marcas, key=ORDEM.index)


def herdada(nome):
    propria, fontes = PRODUTOS[nome]
    return maior([propria] + [herdada(f) for f in fontes])


for nome, (dita, fontes) in PRODUTOS.items():
    vale = herdada(nome)
    aviso = "" if vale == dita else "  <- pedir revisão"
    print(f"{nome}: diz {dita}, vale {vale}{aviso}")
```

::: teorema A herança não deixa buraco
Num conjunto de produtos sem ciclos, dê a cada um a maior classe entre a própria e as das suas fontes. Então nenhum produto fica abaixo de qualquer produto do qual derive, direta ou indiretamente.
:::

::: demonstracao
Como não há ciclos, ordene os produtos de modo que as fontes venham antes. Prove em ordem. Um produto sem fontes cumpre a afirmação. Suponha que todos os anteriores cumpram, e tome $p$ com fontes $q_1, \dots, q_m$. A classe de $p$ é pelo menos a de cada $q_i$. Qualquer ancestral de $p$ é um $q_i$ ou um ancestral de algum $q_i$, e a classe de $q_i$ é pelo menos a dele, por hipótese. Logo a de $p$ também é.
:::

A regra tem um defeito honesto: ela só sobe. Um relatório com a soma por município não expõe ninguém, e continua marcado como pessoal porque veio de cooperados. Se nada puder descer, em um ano tudo será "pessoal", e a etiqueta perderá o sentido.

Então alguém precisa poder baixar, e aí mora a economia. Wider e colegas propõem: aumentar a sensibilidade é aprovado sozinho; diminuir vai para uma pessoa do centro [@wider2023, p. 6]. **É essa a exceção que merece uma pessoa.** Em vez de "10% das mudanças", a banca ouve um critério: vai para gente o que afrouxa algo. O resto a máquina resolve.

Quem baixa precisa de um motivo que se confira. "Somado por município, com pelo menos dez pessoas em cada grupo" é um. "Tirei o nome" quase nunca é suficiente, porque CPF, talhão e data identificam sem nome.

## Dizer o que se aceita, e testar com o que não se aceita
A primeira passada trocou "recusar se estiver em branco" por "aceitar só três valores". Veja as duas regras diante dos mesmos seis produtos.

```sql rodar
create table produtos (nome text, classe text);
insert into produtos values
  ('safra', 'interno'), ('cooperados', 'a definir'),
  ('fretes', 'intreno'), ('credito', null),
  ('clima', 'público'), ('visitas', 'interno');

select nome, coalesce(classe, '(vazio)') as classe,
  case when classe is null then 'recusa'
       else 'publica' end as regra_antiga,
  case when classe in ('público', 'interno', 'pessoal')
       then 'publica' else 'recusa' end as regra_nova
from produtos order by nome;
```

A antiga deixa passar dois erros. A nova pega os três. E as duas publicam `visitas`, a tabela de anotações com nome e dívida de produtores, marcada "interno" por engano. **A lista fechada garante a forma. A verdade precisa de outra coisa.**

O que serve para a verdade é olhar uma amostra. Sorteie 150 colunas marcadas como "interno" ou "público" e abra os dados. Se 2% das etiquetas estiverem erradas, a chance de a amostra trazer ao menos um erro é de $1 - 0{,}98^{150} = 95\%$. São umas duas manhãs de trabalho por trimestre. Se não achar nenhum, você pode dizer algo com número: provavelmente menos de 2%. Um programa que procura padrões de CPF ajuda a escolher onde olhar primeiro, e erra dos dois lados. A conta desse erro é a de [aula:taxabase].

## Os três campos da regra de Olívia, lidos com desconfiança
"Tem dono, tem classificação, tem contrato." Cada um pode ser cumprido sem servir para nada.

**Tem dono.** O campo aceita `dados@raizes`. Regra melhor: o dono é uma pessoa ativa no cadastro de funcionários, e outra pessoa é a substituta. Quando a primeira sai, o produto não some: entra em uma lista com prazo de 30 dias. Por que nome e poder são coisas separadas está em [aula:donos].

**Tem classificação.** Já vimos: lista fechada, herança e amostra.

**Tem contrato.** O arquivo existe e diz "texto" em todas as colunas. Regra melhor: o contrato é comparado com os dados de verdade a cada carga, e com a versão anterior a cada mudança.

| Mudança no contrato | Quebra quem lê? | O que a conferência faz |
|---|---|---|
| Acrescentar coluna opcional | Não | Aprova |
| Tornar obrigatório o que era opcional | Não para quem lê | Aprova |
| Tornar opcional o que era obrigatório | Sim: aparece vazio | Recusa, sugere valor combinado |
| Apagar ou renomear coluna | Sim | Recusa, sugere conviver 60 dias |
| Mudar unidade ou significado, com o mesmo tipo | Sim, e **em silêncio** | Só pega se a unidade estiver no contrato |

A última linha é a pior. Tonelada e quilo são ambos números. Nenhuma ferramenta percebe se o contrato não tiver um campo para unidade. Se você tiver direito a um só campo a mais, peça esse.

É instrutivo ver o que o mercado escreve. Tom van Eijk e colegas analisaram 43 textos de profissionais sobre plataformas de autosserviço e ouviram seis especialistas. Catálogo de dados apareceu em 28 fontes. Política como código, em 13. **Fazer cumprir o contrato**, em 5 [@vaneijk2024, p. 5]. Os textos são de blogs e empresas, e contar menções não mede uso. Ainda assim, é um bom mapa do que todos lembram de desenhar e do que quase ninguém menciona.

## Quem consome também escreve uma parte do contrato
O contrato que Fretes publica diz o que Fretes promete. Crédito depende de outra coisa: que toda entrega tenha cooperado, e que o atraso de carga não passe de um dia. Se Crédito nunca disser isso, a quebra vem de um lugar que ninguém prometeu.

Wider e colegas propõem que quem consome envie as suas expectativas como um **teste**, e que esse teste rode do lado de quem produz, contra os dados de verdade, com alerta quando falhar [@wider2023, p. 3]. A ideia vem dos serviços, onde se chama contrato guiado por quem consome.

Dois efeitos aparecem na conversa com o domínio. Fretes passa a saber quem depende de quê, e para de adivinhar. E Crédito descobre o preço do que pede: um teste que exige atualização de hora em hora precisa ser negociado, porque alguém vai acordar por causa dele.

Há um cuidado de poder. Se 29 domínios puderem travar a publicação de Fretes com os seus testes, a autonomia acabou por outro caminho. A regra de Raízes: o teste de quem consome **avisa** e não barra. Só o contrato, assinado pelos dois, barra. Um pedido que vira parte do contrato passa por uma conversa.

## O número que junta tudo não deveria ser o CPF
Para cruzar safra, fretes e crédito, todos precisam reconhecer a mesma pessoa. O caminho curto é usar o CPF como chave. Ele já existe, todo mundo tem, e ninguém precisa combinar nada. Em um ano, está em 200 tabelas, e cada uma delas virou um lugar de onde ele pode vazar.

O desenho de Raízes cria um **número interno** para cada pessoa cooperada, sem significado fora da cooperativa. A tabela que liga o número ao CPF fica no catálogo comum, com acesso para poucos. Os domínios cruzam pelo número interno e nunca pedem o CPF, porque não precisam dele para trabalhar.

O que muda:

- Um vazamento em fretes mostra entregas do cooperado 48213, e não de uma pessoa com documento.
- A máscara de CPF deixa de ser uma regra em 200 tabelas e passa a proteger uma.
- Corrigir um CPF digitado errado mexe em uma linha.

O que **não** muda: o número interno continua sendo dado pessoal enquanto existir quem consiga ligá-lo a alguém. A lei brasileira chama a troca de *pseudonimização*, e a define pela informação adicional guardada em separado, em ambiente controlado e seguro [@lgpd, art. 13, § 4º]. A etiqueta "pessoal" fica. Quem a retira porque "não tem mais CPF" cometeu o erro da seção sobre herança.

O custo aparece no começo. Dois cadastros da mesma pessoa, com nomes escritos de jeitos diferentes, recebem dois números, e juntá-los depois dá trabalho. Resolver isso é a tarefa que justifica o centro produzir **um** dado. As dificuldades de reconhecer a mesma pessoa estão em [aula:medallion].

## Três lugares para pôr a porta
A regra precisa ser aplicada em algum ponto entre a pessoa e o arquivo. Wider e colegas comparam três, e cada um falha de um jeito [@wider2023, p. 7-8].

| Onde | Como funciona | Bom para | Onde aperta |
|---|---|---|---|
| **Portaria** | Toda consulta passa por um servidor, que confere e responde | Painéis e consultas em SQL; esconder colunas | Volume muito grande: tudo cruza a mesma porta |
| **Senha curta** | O servidor confere e entrega uma credencial temporária; a leitura é direta | Cargas pesadas, vários motores, arquivos | A regra por coluna depende de o motor colaborar |
| **Cofre** | Os arquivos ficam cifrados; confere-se quem recebe a chave | Dado muito sensível, inclusive cópias | Custo de cifrar e decifrar; pouca ferramenta pronta |

Repare na última coluna da segunda linha. Com a credencial na mão, o motor lê o arquivo inteiro, e é ele quem precisa esconder o CPF. A equipe do Unity Catalog fala, por isso, em motor "confiável": só entrega as regras de linha e coluna a quem garante aplicá-las [@chandra2025, p. 5]. Um notebook com uma biblioteca qualquer não entra nessa lista.

Para Raízes: senha curta como caminho normal, portaria para quem usa planilha e painel, e cofre só para o cadastro completo de cooperados. Uma banca que ouve "depende do motor que lê" percebe que você já pensou em quem vai furar a máscara sem querer.

## Trezentas permissões ou uma regra
Quem pode ler o quê? A resposta por extenso cresce depressa. Trinta domínios, quatro papéis e três ambientes dão 360 grupos. Cada produto novo pede uma linha para cada grupo que o lê. Em um ano ninguém sabe por que a linha 4.112 existe.

A alternativa usa a etiqueta que já existe: *quem não tem a função "cadastro" vê mascarada toda coluna marcada como pessoal*. É uma frase, vale para os 300 produtos e para os que ainda nascerão. A equipe do Unity Catalog descreve esse desenho com o exemplo de uma máscara aplicada a toda coluna etiquetada como pessoal, definida uma vez no alto da árvore [@chandra2025, p. 5].

O preço passou para a etiqueta. Antes, um erro de permissão expunha uma tabela. Agora, um erro de etiqueta expõe a coluna para todos, em silêncio. Por isso a herança e a amostra vêm **antes** da regra por etiqueta na ordem de construção. Quem inverte a ordem automatiza um cadastro errado. As diferenças entre papel e atributo, com exemplos, estão em [aula:politicaacesso].

## Uma casa por domínio, e uma porta comum
Como organizar os nomes? A proposta para Raízes tem três níveis, e cada um responde a uma pergunta.

- **Catálogo**: de quem é e em que ambiente. `fretes_prod`, `fretes_teste`. Aqui mora a administração do domínio.
- **Esquema**: para quem é. `publico` guarda os produtos com contrato; `interno`, o trabalho do domínio, que ninguém de fora enxerga.
- **Tabela**: o que é.

Além dos 30, há o catálogo `comum`, com o cadastro de cooperados e a lista de municípios. O centro é dono dele, e é o único dado que produz.

A separação entre `publico` e `interno` vale mais do que parece. Ela dá ao domínio um lugar para errar. Sem ela, todo rascunho aparece para todos, alguém constrói um relatório em cima, e o domínio perde a liberdade de mudar o próprio rascunho.

Uma revisão da Universidade de São Paulo sobre metadados em data mesh avisa que a orientação prática para isso ainda é limitada [@suguimoto2025]. Trate a proposta como ponto de partida, e não como receita.

O tamanho não assusta: nos números que a Databricks publicou, o serviço administrava mais de 100 milhões de tabelas em 200 mil catálogos, e o mais comum era um catálogo ter cerca de 30 tabelas [@chandra2025, p. 10]. A regra para ambientes e donos, com alternativas, está em [aula:metastore].

## Se a conferência cai, ninguém publica; se o catálogo cai, ninguém lê
"E se a conferência cair?" Olívia respondeu: nada novo é publicado, e a última versão continua no ar. A resposta está certa para a **conferência**. Uma banca atenta continua: "e se cair o catálogo?".

No desenho do passo 6, toda leitura pergunta ao catálogo onde estão os arquivos e recebe dele a credencial. Na operação descrita pela Databricks, 98,2% dos pedidos ao catálogo são leituras [@chandra2025, p. 10]. Se ele para, os dados continuam intactos no armazenamento e ninguém os abre. A última versão existe e não está **disponível**.

São duas peças, com exigências opostas:

| | Conferência de publicação | Catálogo em uso |
|---|---|---|
| Quando trabalha | A cada mudança | A cada consulta |
| Se cair | Publicação espera | Leitura para |
| Comportamento certo | Fechar: na dúvida, não publica | Continuar com o que já foi autorizado, por prazo curto |
| Meta razoável | Voltar em horas | Voltar em minutos |

Por isso, a conferência roda **fora** do catálogo, no caminho de entrega, e pode ser simples e barata. O catálogo merece redundância, e as credenciais curtas já dão algum fôlego: quem recebeu a sua há dez minutos segue lendo. Esse fôlego tem um custo de segurança, porque uma permissão retirada continua valendo até a credencial vencer. Escolha o prazo sabendo dos dois lados. Com quinze minutos, uma pessoa demitida lê por mais quinze, e uma pane curta passa despercebida.

É a correção mais útil desta aula para quem vai defender o desenho: a primeira passada falou de um componente, e há dois.

## Cinco números para o painel, e como cada um engana
A revisão de Goedegebuure e colegas reúne o que o mercado sugere medir: tempo para mudar um produto, número de consumidores, qualidade, conformidade [@goedegebuure2024, p. 11]. A seleção abaixo é da aula, com o engano ao lado.

| Número | O que mostra | Como engana |
|---|---|---|
| Tempo da proposta à publicação, no pior décimo | Se a governança virou fila | Some quando os domínios desistem de propor |
| Parcela que vai para uma pessoa | Se a regra serve | Cai se alguém marcar tudo como simples |
| Exceções aprovadas | Se a pessoa ainda decide algo | Sobe também quando os domínios aprendem a pedir bem |
| Produtos lidos por outro domínio | Se o dado circula | Um painel automático conta como leitor |
| Etiquetas erradas na amostra | Se a proteção é verdadeira | Depende de quem sorteia |

O primeiro e o quarto precisam andar juntos. Uma plataforma vazia tem tempo de publicação excelente. O exercício final desta aula traz uma rede nessa situação.

## Quantos domínios justificam uma plataforma?
A primeira passada diz que, com 3 ou 4 domínios, o time central costuma dar conta. De onde sai o limite?

Cada domínio gera 20 mudanças por mês, ou 60 horas de revisão. O time tem 560. Se ninguém quiser operar acima de 80% de uso, cabem $0{,}8 \times 560 / 60 \approx 7$ domínios. **Até sete, revisar tudo à mão ainda é possível nesta conta**, e a plataforma talvez não se pague.

O número sete não é geral. Ele cai se cada domínio publicar mais, e sobe se a revisão for mais curta. A forma do argumento é que serve: o ponto de troca é *capacidade útil dividida por trabalho por domínio*. Há uso legítimo do lakehouse sem muitas áreas disputando decisões. Uma dissertação de 2026 da Universidade Federal do Maranhão propõe um para juntar medições de vento e de maré, vindas de aparelhos muito diferentes [@ibanez2026]. Lemos o resumo, e o problema que ele descreve é a variedade e o volume dos dados. Lakehouse e governança federada são duas decisões, e muita apresentação vende as duas como uma.

Se Raízes tivesse seis domínios, a resposta correta ao mesmo enunciado seria **não construir** nada disso, e gastar o dinheiro com uma quinta pessoa. Quem diz essa frase em uma entrevista mostra que o desenho veio da conta.

# quebre
## A plataforma era segura, e cada cliente podia deixar a porta aberta
Em 2024, um grupo criminoso entrou em contas de clientes da Snowflake, uma plataforma de dados em nuvem, e levou dados para extorquir as empresas. A Mandiant, do Google, investigou junto com a própria Snowflake e avisou cerca de 165 organizações possivelmente expostas [@mandiant2024].

A apuração não encontrou invasão da plataforma. O grupo usou senhas verdadeiras, roubadas antes por programas maliciosos em computadores de funcionários e de prestadores. Três coisas faltavam nas contas atingidas: um segundo fator de autenticação, a troca de senhas antigas, algumas roubadas anos antes, e uma lista de redes de onde se podia entrar [@mandiant2024].

Traduza para a aula. O recurso existia. Ligá-lo era decisão de cada cliente. Em uma empresa com 30 domínios, o desenho equivalente é a página da intranet que diz "recomendamos o segundo fator". Vinte e oito domínios ligam. O invasor precisa dos outros dois.

**Um piso que depende de alguém ligar é uma recomendação.** Teste cada regra do seu desenho com esta pergunta: se um domínio novo entrar hoje e não fizer nada, ele nasce dentro ou fora dela?

O caso tem um limite como evidência. Quem conta é a empresa que investigou, com a participação da plataforma, e as duas têm interesse em como a culpa é repartida. Os três fatos sobre as contas atingidas são verificáveis; a leitura sobre pisos é desta aula.

## Trocaram o nome do armazém
Um dos entrevistados de Bode e colegas resume o fracasso mais comum: tem a impressão de que o armazém de ontem agora se chama malha, como a reunião de hoje se chama alinhamento. Outros contam de empresas que passaram a chamar todo conjunto de dados de "produto" [@bode2024, p. 11].

Angélil e Migon dão um critério para reconhecer isso: se o time central continua construindo e mantendo os pipelines das áreas, porque elas não têm quem o faça, a responsabilidade não mudou de mãos [@angelil2026, p. 1].

Dá para medir em uma tarde. Pegue as últimas 50 mudanças publicadas. Conte quantas foram escritas por alguém do domínio. Se forem 5, Raízes tem um time central com 30 apelidos. A resposta pode ser aceitável por um ano, enquanto os domínios contratam. O que não serve é desenhar 30 caixas autônomas na lousa e descobrir, na pergunta seguinte, que todas são operadas pelas mesmas quatro pessoas.

## Trinta domínios, sete tabelas de clientes
A autonomia tem um efeito que a conferência automática não vê. Crédito precisa de um cadastro de cooperados com a renda. O comum não tem renda. Crédito copia, acrescenta a coluna e publica. Assistência técnica faz o mesmo, com a área plantada. Em dois anos há sete cadastros, todos com dono, classificação e contrato em dia. **Cada um passou nas três regras. O conjunto falhou.**

Achar essas cópias por programa é menos simples do que parece. Uma dissertação da Universidade Federal de Pernambuco atacou o problema: representou tabelas como grafos e procurou estruturas iguais entre domínios. No cenário mais complexo que testou, com dados sintéticos adaptados de um teste padrão de mercado, a melhor técnica acertou 12,8% [@oliveira2025, p. 101]. O autor aponta a limitação de fundo: duas tabelas podem ter a mesma forma e papéis diferentes no negócio, e só uma pessoa sabe [@oliveira2025, p. 105].

Então a defesa é antes, e é barata. Na publicação de um produto novo, a plataforma mostra os três mais parecidos do catálogo e pergunta: "por que nenhum destes serve?". A resposta fica gravada. Quem lê as respostas uma vez por trimestre descobre o que falta no cadastro comum. Se cinco áreas escreveram "não tem renda", o próximo trabalho do centro está decidido.

Repetir também pode ser certo. Uma cópia que protege o painel de crédito das mudanças da safra compra independência. O que se evita é a cópia que ninguém sabe que existe.

## A exceção que virou regra, e a regra que ninguém revisou
No "Decida" da primeira passada, metade das exceções vinha de um contrato com 12 campos, e quatro eram usados. Como isso acontece com gente competente? Um campo entra porque houve um problema. Ninguém ganha pontos por tirar um campo. Em três anos, são 12.

Trate a regra do centro como um produto, com as mesmas exigências que ele faz aos outros: dono, data de revisão e número de uso. Para cada regra, meça por trimestre:

- **Quantas vezes recusou.** Zero em um ano pode ser sucesso ou enfeite.
- **Quantas recusas viraram exceção aprovada.** Um número alto tem duas explicações, e a próxima seção as separa.
- **Quantos problemas escaparam dela.** Um incidente que passou por todas as regras aponta a que falta.

Com o segundo número acima de metade por dois trimestres, a regra entra em revisão. Combine isso **antes**, quando ninguém está defendendo a própria regra. Como uma exceção vira o caminho normal, com casos, está em [aula:politicaacesso].

## Nove em dez aprovadas: regra ruim ou perigo raro?
Hospitais conhecem esse problema há décadas. Programas de prescrição avisam sobre remédios que não combinam. Uma revisão de 17 estudos encontrou que médicos passam por cima do aviso em **49% a 96%** dos casos. Os autores acrescentam duas coisas: ignorar o aviso muitas vezes é justificado, e a baixa precisão do próprio aviso está entre as causas [@sijs2006].

Faça a conta em Raízes. Suponha que 2% das mudanças sejam perigosas de verdade: 12 em 600. A conferência barra as 12, e barra por engano 8% das outras: 47. Chegam 59 exceções ao centro. A pessoa aprova as 47 e nega as 12. São **80% aprovadas**, com uma regra que não deixou escapar nada.

Portanto a taxa de aprovação sozinha não condena uma regra. O que decide é o preço: 59 casos a 3 horas são 177 horas, ou quase 15 horas de gente para cada mudança perigosa barrada. Se a mudança perigosa expõe o CPF de dez mil pessoas, é barato. Se ela quebra um painel que se conserta em uma hora, é caro.

O sinal de alarme verdadeiro é outro: **as exceções aprovadas que deviam ter sido negadas**. Ele não aparece em relatório nenhum. Sorteie vinte por trimestre e peça que outra pessoa as julgue sem ver a decisão. Quando a segunda pessoa negaria três das vinte, o cansaço já chegou. O hospital ensina o que vem depois: quem aprova o dia inteiro para de ler, e o caso número 12 passa com os outros.

Duas medidas reduzem o ruído sem afrouxar o piso. Trocar a recusa por um aviso quando o erro é reversível. E dar à pessoa que decide o que a máquina não tinha: quantos leitores, que colunas, quem já errou ali.

## A plataforma pode virar a nova fila
O time central deixou de aprovar mudanças e passou a manter a plataforma. Agora todo domínio pede uma função nova a ele: um conector, uma regra de qualidade, um formato. São 30 clientes e quatro pessoas. A fila mudou de assunto.

Os sinais são os mesmos da aprovação manual, e a mesma conta de uso serve. Três freios ajudam. Primeiro, a plataforma aceita contribuição: um domínio pode escrever um conector, e o centro só revisa. Segundo, há um caminho lento sempre aberto, em que o domínio faz por fora o que falta, desde que passe no piso. Terceiro, uma lista pública do que **não** será feito, com o motivo. Em [aula:plataformatime] está o que medir para saber se a plataforma ajuda alguém.

A pergunta de banca é direta: "seu time de quatro pessoas constrói uma plataforma para 30 áreas?". Com a tabela de horas da aula, sobram 180 horas por mês além de exceções e manutenção. É pouco mais de uma pessoa. A resposta honesta: "compro o catálogo e a execução, construo só as três regras e a página de publicação, e recuso o resto no primeiro ano".

## Quem perde com este desenho
Todo desenho de governança move poder, e uma boa candidata sabe dizer de quem para quem.

**A analista do domínio** ganha autonomia e 18 horas de trabalho por mês. Se o cargo e o salário dela não mudarem, ganhou só as horas.

**O time central** perde o poder de dizer não. Para Greice, que revisava tudo, as três regras podem soar como desconfiança do seu trabalho. São o contrário: é o critério dela, escrito. Peça que ela os escreva.

**O domínio pequeno** paga proporcionalmente mais. As regras têm o mesmo tamanho para crédito, com oito pessoas, e para apicultura, com meia.

**Iracema, a cooperada**, não está na sala. O dado sobre ela atravessa os 30 domínios. O piso existe por causa dela, e nenhum indicador do painel a representa. Um que serve: *em quantos dias respondemos a uma cooperada que pergunta quem viu o seu CPF?*. Se o desenho não responde a isso, ele governa tabelas, e não protege pessoas. Os direitos e prazos estão em [aula:dadospessoastime] e [aula:lgpd].

## Quando não usar este desenho
- **Poucos domínios.** Pela conta desta aula, até uns sete. Um time central próximo sai mais barato.
- **Domínios que quase não se cruzam.** Sem dado compartilhado, a plataforma comum rende pouco. Volte à tabela de "A ideia".
- **Ninguém de dados nas áreas.** Entregar a responsabilidade a quem não tem pessoas só muda o nome da fila. [aula:mesh2] traz o critério de entrada.
- **Um prazo legal em três meses.** Uma obrigação urgente pede um time e uma lista, e não uma mudança de organização. Faça à mão, e guarde o que aprendeu para a primeira regra.

# agora
## Cinco desenhos para uma conversa de 45 minutos
Em um caso de governança, a tentação é desenhar a plataforma e ficar nela. A proposta abaixo gasta a lousa com as decisões. A divisão geral do tempo está em [aula:metodosd].

1. **A tabela de duas perguntas** (minuto 5). O que as áreas compartilham, e se trabalham igual. Sai dela o que o centro guarda.
2. **A conta de mudanças** (minuto 10). 600 por mês, 1.800 horas, 560 disponíveis. Sai dela o que a máquina precisa fazer.
3. **O caminho de uma publicação** (minuto 18). Proposta, conferência, recusa com saída, publicação, leitura, registro. É onde a banca costuma aprofundar.
4. **Piso e padrão** (minuto 28). Duas colunas, três exemplos em cada.
5. **A entrada dos domínios** (minuto 36). Quatro por mês, com o cadastro comum primeiro.

O desenho em faixas, com regras em cima e plataforma embaixo, fica para o fecho. Ele resume bem e prova pouco.

::: exemplo O fecho de Olívia
"São 30 áreas, 600 mudanças por mês e quatro pessoas. O centro escreve três regras, que a máquina confere, e produz um único dado, o cadastro de cooperados. O resto é das áreas.

Uma pessoa só olha o que afrouxa uma proteção. O domínio pode apertar o piso, e a plataforma não deixa afrouxar.

Se a conferência cair, a publicação espera. Se o catálogo cair, a leitura para, então é nele que gasto com redundância.

Isso custa cerca de 18 horas por mês a cada área. Se a diretoria não puder dar essas horas, eu faria menos domínios.

O que me faria voltar atrás: um pedido em cada dez esperando mais de um dia, ou mais da metade das exceções sendo aprovadas."
:::

## O que perguntar antes de desenhar
Cada pergunta abaixo elimina um desenho. A lógica está em [aula:abrircaso].

| Pergunta | Se a resposta for... | Morre o desenho |
|---|---|---|
| Quantas mudanças por mês cada área faz? | duas ou três | com plataforma própria |
| Que dado aparece em quase todas as áreas? | nenhum | com catálogo comum obrigatório |
| Quantas áreas têm alguém de dados? | menos da metade | com autonomia para todas já |
| Alguém lê arquivos sem passar pelo catálogo hoje? | sim | que começa pela etiqueta |
| Há dado de pessoas? Quem responde por ele? | sim, e ninguém sabe | sem piso |
| O que a diretoria aceita que pare por um dia? | nada de leitura | com um catálogo sem redundância |

Se só couberem duas, faça a segunda e a terceira. Elas decidem o que o centro guarda e em que ritmo as áreas entram.

## "Quem aprova uma mudança?", em três alturas
1. "O time central, porque é mais seguro." É a primeira resposta de Olívia. Não tem conta.
2. "Uma conferência automática, com o centro só nas exceções." Resolve a fila. Deixa aberto o que é exceção.
3. "A máquina aprova o que não quebra ninguém e não afrouxa proteção. Uma pessoa olha o resto, em um dia útil. São uns 10% hoje; acima de 25% a espera dispara, e aí mudo a regra antes de contratar. O domínio assina o conteúdo, e nenhum dos dois consegue ficar abaixo do piso." Diz o critério, o limite e o que faria em seguida.

A distância entre a segunda e a terceira é de vinte segundos. Ela está no "aí mudo a regra antes de contratar": a frase mostra que a pessoa já viu a fila voltar.

## O registro da decisão, preenchido

| Campo | Raízes |
|---|---|
| Decisão | Regras no centro, conferidas por máquina; trabalho nos domínios |
| O que o centro produz | O cadastro de cooperados e a lista de municípios |
| Piso | CPF e telefone escondidos; dono ativo; classe da lista; leitor registrado |
| Padrão | Ninguém de fora lê; histórico de 12 meses; aviso de 60 dias |
| Vai para uma pessoa | Baixar uma classe; abrir o piso por prazo; quebrar um contrato |
| Prazo da pessoa | Um dia útil; sem resposta, segue como estava |
| Custo para cada domínio | 40 horas na entrada e 18 por mês |
| Recusado | Aprovação central: 1.800 horas. Trinta plataformas: ninguém responde quem viu um CPF |
| Rever quando | 1 em 10 pedidos esperar mais de um dia; metade das exceções aprovada; menos de 8 domínios |

"Sem resposta, segue como estava" merece atenção. O silêncio do centro não pode aprovar um afrouxamento, nem derrubar o que funciona.

## Seis empurrões, e o que cada um testa
- **"Por que não um time central maior?"** Testa a conta. "Para revisar tudo, 13 pessoas, e a espera cresce com cada domínio novo. As mesmas pessoas rendem mais dentro das áreas."
- **"E se um domínio se recusar?"** Testa poder. "Ele pode não publicar. Não pode publicar fora do piso. Se o dado dele for necessário a outros, a decisão sobe para a diretoria, com o custo de cada lado."
- **"Isto não é burocracia automatizada?"** Testa humildade. "Vira, se as regras só crescerem. Por isso cada uma tem revisão, e é revista se mais da metade das recusas for perdoada."
- **"Qual ferramenta?"** Testa se você tem critério. Diga o que ela precisa fazer: uma porta só até os arquivos, etiqueta herdada, proibição que vence permissão. Depois o nome. [aula:apresentarlake] ajuda.
- **"Como sei que funciona?"** Testa medida. "Tempo do pedido à publicação, parcela que vai para uma pessoa, produtos com mais de um leitor de fora."
- **"Corte metade do orçamento."** Testa prioridade. "Fico com a porta única, as três regras e o cadastro comum. Adio máscara fina, painel e metade dos domínios."

## Exercícios

::: exercicio 1. Piso ou padrão?
Classifique cada regra de Raízes e diga o que acontece se o centro errar: (a) dado de menor de idade nunca sai do domínio de origem; (b) tabelas guardam 12 meses de histórico; (c) nome de coluna em minúsculas; (d) produto sem dono ativo por 30 dias deixa de aceitar leitores novos.
:::

::: solucao
(a) Piso: protege alguém de fora da sala. Se o centro errar para mais, um uso legítimo trava, e precisa haver um caminho de exceção com prazo.
(b) Padrão: a safra pode precisar de dez anos. Se for piso, o custo sobe para todos sem motivo.
(c) Padrão, ou nada. Se quebrar uma junção entre domínios, vale para as colunas **compartilhadas**. Como piso, gera recusa sem benefício.
(d) Piso, com efeito escolhido com cuidado: barra leitores novos e não derruba os antigos.

Quem marcou tudo como piso desenhou uma fila.
:::

::: exercicio 2. O décimo segundo domínio
Uma cooperativa vizinha tem 12 domínios, 6 produtos cada, 3 mudanças por produto ao mês, 2 horas por revisão e três pessoas com 140 horas. Revisar tudo cabe? Com quantos domínios deixa de caber, usando 80% da capacidade? O que você recomenda?
:::

::: solucao
São $12 \times 6 \times 3 = 216$ mudanças e 432 horas, contra 420. Não cabe, por pouco. Cada domínio pesa 36 horas. Com 80% de uso, $0{,}8 \times 420 / 36 = 9{,}3$: até nove.

A resposta fácil é copiar Raízes. A melhor começa menor: automatizar **só** as mudanças que não quebram ninguém, como acrescentar coluna. Se forem metade, sobram 216 horas, ou 51% de uso, sem catálogo novo nem mudança de papéis. É uma semana de trabalho contra um ano.
:::

::: exercicio 3. A etiqueta que desce
`vendas` é interno. `cooperados` é pessoal. `ranking` junta os dois e mostra os 50 maiores vendedores por nome. `resumo` soma `ranking` por estado. O dono de `resumo` quer publicar como público. Qual classe cada um herda? O que a pessoa do centro precisa conferir antes de baixar?
:::

::: solucao
`ranking` herda pessoal. `resumo` herda pessoal, embora só tenha somas.

Antes de baixar: quantas pessoas há em cada estado? Com 50 nomes em vários estados, algum terá **uma**. A soma daquele estado é a venda daquela pessoa. Com os outros estados juntos em "demais", em grupos de pelo menos dez, pode descer para interno. Público pede outra pergunta: alguém de fora consegue comparar com uma lista que já existe? A decisão, o critério e a data ficam no registro, e valem só para aquela forma de somar.
:::

::: exercicio 4. Prove, ou ache o erro
"Como o domínio só pode apertar, se todos os domínios seguirem a regra, um relatório que junta dois domínios nunca mostra algo que o centro proíbe." Verdade?
:::

::: solucao
Para cada pedido isolado, sim: $C \cap D_1$ e $C \cap D_2$ estão dentro de $C$. Para a **junção**, não. $C$ pode permitir ver a lista de talhões com a localização, e permitir ver a produção por talhão. Quem junta as duas descobre a renda de uma família, que ninguém quis liberar. O teorema trata pedidos um a um, e a informação se combina.

A correção: uma regra sobre combinações, por exemplo "localização e produção juntas são pessoais", conferida na publicação do produto derivado. Nenhuma lista de combinações fica completa, e por isso a amostra de revisão olha produtos derivados primeiro.
:::

::: exercicio 5. O incentivo que falta
Doze domínios precisam da previsão de chuva por talhão. A safra poderia prepará-la com 60 horas e não ganha nada com isso. Cada um dos outros gasta 9 horas por conta própria. Calcule o ganho da cooperativa. Dê três formas de fazer acontecer, com o defeito de cada uma.
:::

::: solucao
Sem o dado comum: $12 \times 9 = 108$ horas. Com ele, 60. Ganho de 48 horas, que se repete se a preparação for anual.

**O centro produz.** Rápido. O centro não entende de chuva, e cada novo pedido parecido cairá nele.
**A diretoria encomenda à safra** e abate 60 horas da meta dela. Resolve o incentivo. Exige que alguém com poder se importe com chuva.
**Os 12 pagam**, com 5 horas cada em gente emprestada. É justo e trabalhoso de combinar, e quem não emprestar usa de graça.

Não há saída sem defeito. Uma resposta que diz só "a safra deveria colaborar" não entendeu o problema.
:::

::: exercicio 6. Qualificação: a Rede Mandacaru
A rede de escolas técnicas, fictícia, tem 22 unidades, cada uma um domínio. Um relatório da consultoria diz: "governança madura: 97% dos produtos com dono, classificação e contrato". A ouvidoria mostra que três estudantes viram as próprias notas em um painel de outra unidade. O time central, de três pessoas, aprova 91% das exceções em menos de uma hora. A espera média é de 20 minutos. Dezoito unidades não publicaram nada no último trimestre. A diretora pergunta: "estamos bem?". Responda, com os dados que pediria e a primeira ação.
:::

::: solucao Uma resposta defensável, comentada
**Os números não se contradizem.** Eles medem coisas diferentes.

**97%** mede preenchimento. O caso das notas mostra que ao menos uma etiqueta ou uma junção estava errada com todos os campos cheios.

**91% de exceções aprovadas em menos de uma hora** é o dado mais preocupante. Ou a regra recusa o que devia aceitar, ou ninguém está lendo. Peça 20 exceções sorteadas e o motivo de cada aprovação.

**Espera de 20 minutos** parece ótima, e tem uma explicação possível: quase ninguém publica. Dezoito de 22 unidades paradas não formam fila.

**Primeira ação, hoje:** fechar o painel, avisar quem precisa ser avisado e chamar a pessoa responsável por proteção de dados. O prazo e a forma dependem da lei e do risco. **Esta semana:** seguir a etiqueta das notas até a origem e achar onde ela se perdeu. **Este mês:** conversar com três das 18 unidades caladas. Elas não têm o que publicar, não têm gente ou desistiram?

**Resposta à diretora:** "temos formulários em dia. Ainda não sei se temos proteção nem uso. Em 30 dias trago três números: etiquetas erradas na amostra, exceções que deviam ter sido negadas e unidades com alguém de fora lendo os seus dados".

**Critérios de correção.** Tratou primeiro das três pessoas (2 pontos). Leu os 91% como alerta (2). Ligou a espera curta às unidades paradas (2). Separou forma de verdade nos 97% (2). Respondeu à diretora com o que não sabe e quando saberá (2). Quem propôs trocar de ferramenta perde um ponto.
:::

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Uma recusa que explica como corrigir reduz o tempo até a publicação, em comparação com uma que só aponta o erro?

**Método.** Em uma turma ou empresa, monte uma conferência com três regras. Sorteie, por pessoa, a mensagem: só o erro, ou o erro com a saída. Cada uma publica quatro produtos com defeitos plantados.

**Medida.** Tempo da primeira recusa à aprovação, e quantas pessoas pedem ajuda.

**Ameaças.** Quem recebe a saída pronta pode aprender menos: inclua um quinto produto, sem mensagem, e compare. Colegas conversam: sorteie por equipe, se puder. Com poucas pessoas, publique os casos um a um, sem fingir precisão.

# lembrar
## O que está firme e o que é aposta
**Firme, porque é conta ou prova.** A espera dispara perto da ocupação total. Uma permissão que é interseção nunca afrouxa. Uma etiqueta herdada não deixa buraco em um conjunto sem ciclos. Revisar tudo à mão não cabe com os números de Raízes.

**Relatado por quem fez, em entrevistas e textos de mercado.** Governança federada é o ponto mais difícil. O trabalho extra pesa nos domínios. Há mais conversa sobre catálogo do que sobre cumprir contrato.

**Modelo, à espera de dados.** Que os domínios investem pouco no que serve aos outros, e que a falta cresce com o número deles.

**Não encontramos nesta busca.** Uma comparação, com medida antes e depois e um grupo parecido, que mostre que este desenho entrega mais do que um bom time central. A revisão de 114 textos citada na primeira passada também reúne relatos. Defenda o desenho pela conta do seu caso, e não por "todo mundo está fazendo".

## Os debates que continuam
::: debate O centro deve produzir dados?
Dehghani tira do centro a tarefa de certificar e preparar dados. O modelo de Besanson põe a preparação central em segundo lugar, atrás de incentivos perfeitos aos domínios, que ele mesmo considera difíceis de aplicar [@besanson2026, p. 15-16]. A posição da aula fica no meio: o centro produz o que **todos** usam e ninguém quer manter, e publica essa lista. Se ela passar de meia dúzia de tabelas, o centro voltou a ser o armazém.
:::

::: debate Começar com o centro forte ou já distribuir?
Angélil e Migon querem centro primeiro, com a responsabilidade saindo aos poucos. O risco é a saída nunca acontecer, porque ela depende de o centro abrir mão. Quem prefere distribuir logo aposta que as áreas só aprendem com o problema na mão. Nenhum dos lados traz medida. A simulação desta aula dá um critério: distribua no ritmo que o centro consegue acompanhar, e ponha **data** na passagem de cada domínio.
:::

## Problemas em aberto
::: aberto Achar cópias pelo significado, e não pela forma
A dissertação de Pernambuco propõe, como continuação, juntar vocabulários e metadados de significado à comparação de estruturas [@oliveira2025, p. 108]. **Como investigar:** pegar o catálogo de uma organização, pedir a três pessoas que marquem pares realmente repetidos, medir o acordo entre elas e só então comparar programas. Ameaça: se as pessoas não concordam, o programa não tem o que acertar.
:::

::: aberto Quanto a posse distribuída muda o dado
Besanson lista previsões que poderiam falhar, como a ligação entre o número de domínios e o custo de integração, e os dados que as testariam [@besanson2026, p. 16]. **Como investigar:** acompanhar uma empresa que distribui a posse em ondas, como as quatro por mês desta aula, e comparar as áreas que entraram com as que ainda esperam. Ameaça: as primeiras a entrar costumam ser as mais preparadas.
:::

## Para a segunda-feira
1. Conte as mudanças do último mês e quem aprovou cada uma. É a sua superfície de decisão.
2. Tente ler um arquivo do armazenamento sem passar pelo catálogo. Se conseguir, avise antes de qualquer outra coisa.
3. Pegue três regras em vigor e escreva ao lado: piso ou padrão?
4. Sorteie 20 exceções aprovadas e leia o motivo.
5. Pergunte a um domínio quantas horas por mês ele gasta para servir os outros.

## O que faria esta aula mudar de opinião
Um estudo que acompanhasse organizações parecidas, umas com time central e outras com posse distribuída, e mostrasse o mesmo tempo de entrega e a mesma qualidade. Nesse caso, a plataforma seria um custo sem retorno, e a recomendação passaria a ser um bom time central com menos regras.

Também mudaria se conferir a **verdade** de uma etiqueta ficasse barato e confiável por programa. A pessoa que hoje decide o que afrouxa poderia sair do caminho em mais casos, e o limite de sete domínios subiria.
