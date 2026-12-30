# ideia
## "Mínimo" quer dizer três coisas, e a reunião costuma misturar as três
Quando Tiago, Lia e Sônia dizem "o mínimo", cada um ouve uma palavra. O **piso** é o que a lei ou o bom senso não deixam faltar. O **começo** é a primeira versão de algo que vai crescer. O **ponto de equilíbrio** é a quantidade certa para o tamanho da escola, que pode ficar assim por anos.

Os três levam a decisões diferentes. O piso não se negocia por falta de tempo. O começo precisa de uma regra que diga quando crescer. O equilíbrio precisa de uma regra que diga quando **encolher**. Um projeto que chama tudo de "mínimo" costuma tratar o piso como começo, e deixa para depois justamente o que não podia esperar.

::: definicao Governança mínima viável, nesta aula
Um conjunto de combinados sobre poucos dados em que três condições valem ao mesmo tempo. **Cobre o piso**: nenhum dado capaz de machucar alguém fica sem responsável e sem regra de acesso. **Cabe**: as pessoas que existem conseguem cumprir, no tempo que têm. **Não sobra**: retirar qualquer item deixaria uma falha que alguém sentiria.
:::

A definição é da aula. A palavra "viável" mora na segunda condição, e "mínima", na terceira. Repare que a primeira não depende das outras duas. Se o piso não couber no tempo disponível, a resposta certa é guardar menos dados, e não cuidar pior dos que se tem.

## Governar é decidir quem decide
Vijay Khatri e Carol Brown separam duas coisas que se confundem. Gerir é tomar e executar decisões. Governar é definir **que decisões precisam existir e quem as toma** [@khatri2010]. Breno, quando atualiza um telefone, gere. A escola, quando combina que só Breno e Sônia abrem a planilha de matrículas, governa.

O artigo deles organiza o assunto em cinco domínios: princípios, qualidade, metadados, acesso e ciclo de vida. Vale pôr os quatro combinados da escola ao lado.

| Domínio de Khatri e Brown | Combinado da escola | Está coberto? |
|---|---|---|
| Princípios: para que serve o dado e quem responde | Dono | Em parte |
| Metadados: o que o dado significa | Definição | Sim |
| Acesso: quem pode ver e usar | Acesso | Sim |
| Qualidade: o dado serve ao uso? | Conferência | Sim |
| Ciclo de vida: até quando guardar | Nenhum | **Não** |

O quinto domínio ficou de fora dos quatro combinados, e é honesto dizer isso. A escola guarda a ficha de quem saiu há seis anos? Enquanto a resposta for "não sei", existe um risco sem dono. A proposta desta aula é não criar um quinto combinado, e sim pendurar uma pergunta no primeiro: **o dono diz também quando apagar**. O caminho para fazer isso com segurança está em [aula:revisaodados].

A pesquisa brasileira mostra que a divisão em cinco não é sagrada. Na dissertação que defendeu na Universidade Católica de Brasília, Nirian dos Santos partiu dos cinco domínios, ouviu duas empresas maduras no assunto e terminou com quatro, porque metadados e acesso apareceram juntos nas decisões [@santos2016, p. 56]. Dois casos não derrubam um modelo. Lembram que a lista serve para perguntar.

## Pequena não é uma grande encolhida
Quase tudo o que se escreve sobre governança de dados nasceu em empresas enormes. Kristin Weber, em sua tese em St. Gallen, constrói um modelo de referência para conglomerados globais, com seus papéis e comitês [@weber2009]. Ela e colegas defendem uma ideia que joga a favor da escola: não existe desenho único, e o certo depende da estratégia, da estrutura, da regulação do setor e do modo de decidir da organização [@weberotto2009].

A tese acrescenta uma confissão útil. O tamanho aparece entre as condições que influenciam o desenho, mas a ciência da época dizia pouco sobre como cada condição age [@weber2009, p. 50].

E quando se leva um modelo desses a quem tem dez funcionários? Carolyn Begg e Tom Caira fizeram o teste na Escócia. Escolheram o modelo mais simples que acharam, o de Khatri e Brown, e trabalharam com dez organizações de menos de 30 pessoas, incluindo o setor voluntário [@begg2012, p. 7]. O resultado merece ser lido devagar.

- Todas reconheceram que seus sistemas estavam abertos demais a abuso interno, e que confiavam nas pessoas para compensar [@begg2012, p. 9].
- Nenhuma tinha documentado o que seus dados significam. O significado passava de boca em boca [@begg2012, p. 9].
- Os termos do modelo não faziam sentido para elas. "Metadados" não foi entendido nem depois de explicado [@begg2012, p. 9].

Os autores concluem que até o modelo mais simples não servia para organizações pequenas [@begg2012, p. 12]. São dez casos em uma região, com os pesquisadores atuando como consultores. Mesmo assim, o achado orienta duas escolhas desta aula. Os combinados têm nomes que qualquer pessoa entende: dono, definição, acesso, conferência. E o acesso vem primeiro, porque era o buraco que todas já enxergavam.

## Em uma casa pequena, os papéis cabem em menos gente, e as decisões são as mesmas
Um modelo de empresa grande distribui a governança entre patrocinador, comitê, dono, curador e equipe técnica. Quem lê a lista em uma escola com duas pessoas disponíveis conclui que aquilo não é para ela. O erro está em contar cadeiras, quando o que importa é contar decisões.

| Decisão que precisa existir | Em uma empresa grande | Na escola |
|---|---|---|
| Quanto tempo e dinheiro dedicar | Patrocinador | Diretoria, uma vez por ano |
| Desempatar conflitos | Comitê | Sônia, na reunião de 40 minutos |
| O que o dado significa e quem o vê | Dono do dado | Sônia, para matrículas; Lia, para doações |
| Manter correto no dia a dia | Curador | Breno |
| Aplicar o acesso no sistema | Equipe técnica | Breno |

Duas linhas têm o mesmo nome no fim: Breno corrige os dados e também abre a porta. Em um banco isso seria um problema de controle. Na escola é inevitável, e pede uma compensação: outra pessoa olha a lista de acessos de vez em quando. As decisões continuam cinco. O que encolheu foi o número de crachás, e com ele o número de reuniões para combinar o que já está combinado.

## A expressão veio dos projetos, e trouxe uma ambiguidade
"Mínimo viável" chegou à governança pelo mundo dos produtos digitais, onde nomeia a primeira versão que permite aprender com usuários reais. Sandeep Mathur e colegas estudaram o termo em iniciativas de ciência de dados de um órgão de transporte da Austrália. Partem de um dilema bem formulado: governança demais sufoca a inovação, e de menos desperdiça recursos. Do caso tiram oito princípios para calibrar [@mathur2023]. É um caso só, e dele lemos o resumo.

A transposição tem um risco. Um produto mínimo pode falhar, e aprende-se com a falha; o usuário perde alguns minutos. Uma proteção mínima que falha ensina à custa de quem estava no dado. Por isso a lógica de "lançar e corrigir" serve para a definição, para a conferência e para a pauta da reunião. Para o acesso, inverta: **comece fechado e afrouxe com o que aprender**.

## Duas escolas: "depende" e "ninguém fica abaixo disto"
**A escola do depende** é a de Weber e colegas. O desenho deve caber no contexto, e copiar o do vizinho é erro.

**A escola do piso comum** vem da segurança da informação. O Center for Internet Security separa um primeiro grupo de 56 medidas que chama de higiene essencial, pensado para organizações pequenas, com pouca gente especializada [@cisig1]. O NIST, dos Estados Unidos, publicou um guia de início rápido que inclui escolas e organizações sem fins lucrativos entre os leitores, com o cuidado de avisar que o modelo não é tamanho único [@nist1300].

As duas têm razão em partes diferentes do problema. O **quanto** depende: quantos conjuntos, quantas reuniões, que formalidade. O **piso** não depende: o endereço de uma criança tem o mesmo valor em uma escola de 40 alunos e em uma rede de 40 mil. Note também que 56 medidas, para duas pessoas com 6 horas por mês, já não são mínimas. O mínimo de uma área vira o excesso de outra quando ninguém confere a condição "cabe".

## Os vizinhos desta aula
Quem é dono, quem guarda e quem usa está em [aula:donos] e [aula:papeldado]. Como escrever e testar a regra de acesso é [aula:politicaacesso]. O que fazer quando a empresa já vive de planilhas é [aula:governancareal]. Quem é controlador e quem é operador perante a lei fica em [aula:lgpdpapeis]. O uso do guia da DAMA para não esquecer temas está em [aula:dmbok].

O que fica aqui: quanto é o mínimo, por que o acesso abre a fila e como saber que ele cresceu demais.

# imagine
## O acampamento acerta nas regras feitas por quem dorme ali
O acampamento é uma imagem melhor do que parece. Elinor Ostrom passou décadas estudando grupos que dividem um recurso, como pescadores, irrigantes e comunidades de floresta. Procurou as regras que garantiam o sucesso e desistiu: elas variavam demais de um lugar para outro. O que se repetia nos grupos duradouros eram princípios. Está claro quem faz parte. As regras combinam com o lugar. Quem é afetado ajuda a fazê-las. Alguém confere, e presta contas ao grupo. Existe um jeito rápido e barato de resolver briga [@ostrom2009, p. 422].

Leia de novo pensando na escola de música. Lista de acesso, regra do tamanho da casa, conversa com quem usa, conferência e reunião curta: os quatro combinados e os 40 minutos mensais têm parentes ilustres. O paralelo é da aula. Ostrom falava de água e de peixe, que acabam quando se tira demais; dado não acaba.

A imagem engana em um ponto sério. No acampamento, quem corre o risco está sentado em volta do fogo e pode reclamar. Nas matrículas, quem corre o risco é a criança cujo endereço está na planilha, e ela não foi convidada para a reunião.

# preveja
## "Aqui todo mundo se conhece"
É a frase mais comum em equipes pequenas, e ela descreve uma vantagem real. Nas dez organizações escocesas, o tamanho reduzido ajudava mesmo a corrigir erros, porque as pessoas conversavam todos os dias [@begg2012, p. 9].

A previsão falha quando estende essa vantagem ao acesso. Confiança evita má-fé de quem está dentro. Não evita o computador esquecido aberto, a conta de quem saiu em agosto, o anexo enviado ao endereço errado. A maioria das exposições de uma organização pequena não precisa de vilão. A pergunta de Sônia, "quem se machuca?", funciona porque não acusa ninguém.

## "Eu sei quem tem acesso"
Diana Smetters e Nathan Good, em um laboratório de pesquisa, trocaram a pergunta pela medida. Olharam mais de dez anos de uso de um sistema de documentos. Entre 49.672 documentos e pastas, só 5,2% tiveram a permissão definida ou alterada de propósito [@smetters2009, p. 9]. O resto herdou a regra da pasta onde caiu.

Duas consequências. A primeira: quem decide o acesso, quase sempre, é o lugar onde o arquivo foi salvo, e ninguém percebe que decidiu. A segunda: as pessoas participavam de muito mais grupos de compartilhamento do que o relato delas, em estudos anteriores, fazia supor. O estudo encontrou também três grupos fechados cujo único membro era, na prática, "qualquer pessoa da rede" [@smetters2009, p. 6]. Quem os criou provavelmente os achava privados.

É uma organização só, de gente acostumada com tecnologia. O que ela sugere para a escola é um exercício de dez minutos: escreva de memória quem abre a planilha de matrículas, e depois olhe a tela de compartilhamento. A diferença entre as duas listas é o primeiro item da agenda.

## "Primeiro a gente abre, depois a gente fecha"
Parece que a ordem não importa: no fim, a lista será a mesma. Importa por três razões, e só uma é técnica.

**O passado não fecha.** Tirar o acesso hoje não recolhe a cópia baixada ontem. O que ficou aberto por um mês precisa ser tratado como visto.

**Tirar é diferente de não dar.** Quem nunca teve acesso pede, explica e recebe a parte que precisa. Quem tinha e perdeu sente que foi acusado. A mesma regra, na outra ordem, custa uma briga. Esta leitura é da aula, e qualquer pessoa que já recolheu chaves a reconhece.

**O estado inicial fica.** Os 94,8% de arquivos que herdaram a permissão da pasta mostram a força da inércia: aquilo que vale no primeiro dia tende a valer no milésimo. Se o primeiro dia é aberto, a organização inteira será aberta, sem que ninguém tenha escolhido isso.

## "Somos pequenos, a lei não é para nós"
A lei é para todos, com modo simplificado para alguns. A Resolução nº 2 de 2022, da autoridade brasileira de proteção de dados, inclui na categoria de pequeno porte as entidades sem fins lucrativos e lhes dá prazos em dobro, registro simplificado e dispensa de indicar encarregado, desde que exista um canal para atender as pessoas [@anpd2022, art. 2º, 9º, 11 e 14].

Há uma porta de saída desse regime, e ela passa perto da escola. Quem faz tratamento de **alto risco** perde o benefício. Alto risco é a soma de pelo menos um critério geral, como larga escala ou possibilidade de afetar de modo significativo direitos das pessoas, com pelo menos um específico. Entre os específicos está o uso de dados de crianças e adolescentes [@anpd2022, art. 3º e 4º]. A escola de música já cumpre a segunda metade. Se cumpre a primeira, é uma avaliação que pede uma pessoa habilitada. A conclusão que cabe nesta aula é menor e segura: **ter alunos menores de idade tira a escola da zona de conforto**.

A primeira multa aplicada pela autoridade, em 2023, foi para uma microempresa. A seção "Quebre de propósito" conta por quê.

## "Todo mundo já se adequou"
Os números brasileiros são melhores e piores do que se imagina. A pesquisa TIC Organizações sem Fins Lucrativos ouviu 1.306 entidades em 2025. Em 52% há uma área ou pessoa responsável por aplicar a lei de proteção de dados; em 2022 eram 29%. O salto vem sobretudo das organizações religiosas, de 27% para 76%. Em cultura e recreação, onde a nossa escola provavelmente cairia, o número ficou parado em 33% [@cetic2026, p. 27].

Entre as que têm site, 67% publicam uma política de segurança da informação [@cetic2026, p. 26]. Mas só 46% têm site, e só 31% deram algum treinamento interno sobre a lei [@cetic2026, p. 26, 27]. Os dados são de declaração, dados por telefone pela direção da entidade. Entre as empresas brasileiras o retrato é parecido: em 2025, só 14% tinham nomeado encarregado, e 38% das pequenas fizeram alguma reunião sobre proteção de dados, contra 66% das grandes [@ceticpriv2026, p. 4, 6]. Mesmo aceitos sem desconto, eles contam a história desta aula: escrever é mais comum que ensinar.

# rodar
## O silêncio que nega é descoberto em um dia; o que permite, talvez nunca
A primeira passada terminou com a ideia de que falta de lista quer dizer "não". Ela tem mais de meio século. Jerome Saltzer e Michael Schroeder a escreveram em 1975 entre os princípios de projeto de sistemas protegidos: basear o acesso em permissão, e não em exclusão. O argumento deles é sobre **como os erros se revelam**. Quando o sistema nega por engano, alguém reclama e o erro aparece logo. Quando permite por engano, nada acontece, e a falha pode passar despercebida no uso normal [@saltzer1975].

```svg alt="Dois quadrantes de erro: negar por engano gera queixa em um dia; permitir por engano fica em silêncio até a conferência" legenda="Cada linha é um erro que começa no mesmo dia. O ponto amarelo é o momento em que alguém percebe."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="20" y="34" font-size="15" fill="#34d399" font-weight="700">negou por engano</text><path d="M20 62H56" stroke="#34d399" stroke-width="10" stroke-linecap="round"/><circle cx="60" cy="62" r="9" fill="#facc15"/><text x="80" y="67" font-size="15" fill="#e6edf3">queixa no dia seguinte</text><text x="20" y="120" font-size="15" fill="#fb8b8b" font-weight="700">permitiu por engano</text><path d="M20 148H352" stroke="#fb8b8b" stroke-width="10" stroke-linecap="round"/><circle cx="360" cy="148" r="9" fill="#facc15"/><text x="380" y="180" font-size="15" text-anchor="end" fill="#e6edf3">só na conferência, se houver</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M20 148H352"/></circle><text x="20" y="214" font-size="15" fill="#a9b7c6">o tempo corre para a direita</text></svg>
```

Dá para pôr isso em conta. A folha tem conjuntos com lista e, por descuido, alguns sem. Em um conjunto esquecido, chame de $B$ o prejuízo por dia de quem fica sem trabalhar e de $E$ o prejuízo por dia de exposição. Um bloqueio indevido dura $d$ dias, até a queixa. Uma abertura indevida dura até a próxima conferência; se elas ocorrem a cada $T$ dias e o esquecimento cai em um dia qualquer, dura em média $T/2$.

::: teorema Quando fechar por padrão é melhor
Fechar por padrão custa menos que abrir por padrão, em cada conjunto esquecido, se, e somente se,
$$ B\,d < E\,\frac{T}{2} $$
:::

::: demonstracao
Com o padrão fechado, um conjunto esquecido causa bloqueio por $d$ dias, ao custo $Bd$. Com o padrão aberto, causa exposição do momento do esquecimento até a conferência seguinte. Se esse momento é uniforme no intervalo de $T$ dias, o tempo restante médio é $T/2$, ao custo $E\,T/2$. A quantidade de conjuntos esquecidos multiplica os dois lados e some na comparação.
:::

Com conferência mensal e queixa em um dia, $T/2 = 15$ e $d = 1$. O padrão aberto só ganharia se um dia sem acesso custasse quinze vezes mais que um dia de exposição. Para o cardápio, custa: ninguém se machuca com ele aberto, e a cozinha para se ele estiver fechado. Para as matrículas, não.

O teorema mostra também uma dependência que passa despercebida. **Quanto menos a organização confere, mais forte é o argumento para fechar.** Quem diz "deixa aberto, a gente revisa depois" precisa ser quem mais revisa, e costuma ser quem menos revisa.

::: limite O caso em que fechar machuca
Há dados cujo bloqueio fere no mesmo instante: a alergia de um aluno durante um passeio, o telefone da família quando ele passa mal. Ali $B$ é enorme. A saída é abrir uma exceção **antes** da emergência, com nome e registro, como a seção "Linha a linha" detalha. Usar o caso raro para abrir a planilha inteira todos os dias é trocar um risco por outro maior.
:::

## De quanto em quanto tempo conferir
A conferência das matrículas pode ser semanal, mensal ou semestral. Existe um ponto certo, e ele não é "sempre que der".

::: teorema O intervalo que equilibra
Uma conferência custa $c$ horas. Erros surgem à taxa de $\lambda$ por mês, e cada erro não corrigido causa dano $h$ por mês, medido em horas equivalentes. Conferindo a cada $T$ meses, o custo médio por mês é $\dfrac{c}{T} + \dfrac{\lambda h T}{2}$, e ele é o menor possível quando
$$ T^{*} = \sqrt{\frac{2c}{\lambda h}} $$
:::

::: demonstracao
Em um intervalo de $T$ meses surgem em média $\lambda T$ erros, cada um com espera média $T/2$ até a conferência, o que dá dano $\lambda T \cdot h \cdot T/2$ por intervalo, ou $\lambda h T/2$ por mês. Some $c/T$. A derivada é $-c/T^2 + \lambda h/2$, que se anula em $T^{*}$. A segunda derivada, $2c/T^3$, é positiva, e portanto o ponto é um mínimo.
:::

O problema de quando inspecionar algo que falha em silêncio é estudado desde os anos 1960 na engenharia de confiabilidade, com modelos bem mais gerais que este; há versões em que o dano depende da duração do intervalo em que a falha acontece [@munford1989]. A raiz quadrada traz uma notícia boa para quem tem pouco tempo: se os erros quadruplicam, dobrar a frequência das conferências resolve. E uma ruim: cortar o intervalo pela metade dobra o trabalho e não dobra o benefício.

## O cardápio não custa caro; tratá-lo por igual, sim
Na escola, o tempo é fixo. Das 6 horas mensais, digamos que 3 sirvam para conferir. Os números de erro e dano abaixo são inventados para a aula. O programa reparte as horas do melhor modo possível, primeiro entre os dois críticos e depois entre os três.

```python rodar
from math import sqrt

# horas por conferência, erros por mês, dano por mês de erro
CONJUNTOS = {
    "matrículas": (1.0, 2.0, 8.0),
    "doações": (1.5, 1.0, 6.0),
    "cardápio": (0.5, 3.0, 0.1),
}


def repartir(nomes, horas_por_mes):
    def raiz(n):
        c, erros, dano = CONJUNTOS[n]
        return sqrt(c * erros * dano)

    soma = sum(raiz(n) for n in nomes)
    dano_total = 0
    for n in nomes:
        c, erros, dano = CONJUNTOS[n]
        meses = soma * sqrt(c / (erros * dano)) / horas_por_mes
        dano_total += erros * dano * meses / 2
        print(f"  {n}: a cada {meses * 30:.0f} dias")
    print(f"  dano médio por mês: {dano_total:.1f}")


print("só os críticos, com 3 horas")
repartir(["matrículas", "doações"], 3)
print("os três conjuntos, com as mesmas 3 horas")
repartir(["matrículas", "doações", "cardápio"], 3)
```

O resultado surpreende quem esperava um desastre. Incluir o cardápio com o peso certo piora pouco: ele recebe uma olhada a cada três meses, e as matrículas quase não perdem. O estrago vem da outra proposta, a de Tiago. Se as 3 horas forem divididas em partes **iguais**, uma para cada conjunto, o dano médio sobe para 12,6, metade a mais que o da lista curta. As doações passariam a ser conferidas a cada 45 dias, e o cardápio a cada 15.

```svg alt="Barras do dano médio por mês: lista curta 8,2; três conjuntos com pesos 9,1; três conjuntos por igual 12,6" legenda="Quanto mais curta a barra, melhor. As três usam as mesmas 3 horas por mês. O salto está na última: repartir por igual."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="20" y="30" font-size="15" fill="#a9b7c6">dano médio por mês</text><text x="20" y="64" font-size="15" fill="#e6edf3">só os dois críticos</text><rect x="20" y="72" width="189" height="24" rx="4" fill="#34d399"/><text x="219" y="90" font-size="16" font-weight="700" fill="#34d399">8,2</text><text x="20" y="126" font-size="15" fill="#e6edf3">os três, com pesos</text><rect x="20" y="134" width="209" height="24" rx="4" fill="#6aaeff"/><text x="239" y="152" font-size="16" font-weight="700" fill="#6aaeff">9,1</text><text x="20" y="188" font-size="15" fill="#e6edf3">os três, por igual</text><rect x="20" y="196" width="290" height="24" rx="4" fill="#f472b6"/><text x="320" y="214" font-size="16" font-weight="700" fill="#f472b6">12,6</text></svg>
```

Daí uma formulação mais precisa do que a primeira passada ensinou. A lista de críticos é uma forma barata de aproximar a repartição certa sem fazer conta nenhuma. Quem consegue dar pesos diferentes pode incluir mais coisas. Quem só sabe tratar tudo igual precisa de uma lista curta.

## Quantos dados críticos cabem em seis horas?
A condição "cabe" da definição também se calcula. Veja para onde vão as 6 horas da escola.

| Uso do tempo | Horas por mês |
|---|---|
| Reunião de 40 minutos, duas pessoas | 1,3 |
| Conferências | 3,0 |
| Pedidos de acesso e correções | 1,7 |

A reunião custa quase o mesmo com dois ou com cinco conjuntos. O resto cresce com a lista. Dois conjuntos consomem 4,7 horas, o que dá cerca de 2,3 horas para cada um. Um terceiro conjunto crítico, como as fotos dos recitais, levaria o total para perto de 8,4. **Não cabe.**

Só há três saídas honestas. Conferir menos cada um, sabendo pelo teorema quanto dano isso traz. Conseguir mais duas horas e meia por mês de alguém. Ou reduzir o que as fotos pedem: publicar menos, guardar só as autorizadas, apagar o resto no fim do ano. A quarta saída, incluir as fotos na lista e não falar do tempo, é a mais comum. Ela transforma os três conjuntos em conjuntos mal cuidados, e a folha continua dizendo que está tudo combinado.

## Acesso se acumula como poeira
Pessoas entram em projetos, pedem acesso, terminam e vão embora. A entrada tem um pedido. A saída não tem nada. Suponha dois acessos novos por mês, cada um necessário por seis meses.

```python rodar
def acumular(meses, novos, uso, revisao=None):
    entradas, foto = [], {}
    for mes in range(1, meses + 1):
        entradas += [mes] * novos
        if revisao and mes % revisao == 0:
            entradas = [m for m in entradas if mes - m < uso]
        usados = sum(1 for m in entradas if mes - m < uso)
        if mes % 12 == 5:
            foto[mes] = (len(entradas), usados)
    return foto


casos = {"sem revisão": None, "a cada 6 meses": 6}
for nome, revisao in casos.items():
    print(nome)
    quadro = acumular(36, 2, 6, revisao)
    for mes, (total, usados) in quadro.items():
        sobra = total - usados
        nota = f"{total} acessos, {sobra} sem uso"
        print(f"  mês {mes}: {nota}")
```

Sem revisão, no mês 29 há 58 acessos vivos e 46 não servem para nada. Com uma limpeza a cada seis meses, o total para de crescer em 22. Ainda sobram 10 sem uso logo antes da limpeza seguinte, e esse é o preço de não olhar todo dia.

Existe um jeito de obter o mesmo efeito sem reunião: dar a cada acesso uma **data de fim** no momento em que ele é concedido. Quem ainda precisa pede de novo, e o pedido leva um minuto. A pergunta de quem age quando ninguém faz nada, tratada em [aula:noventadias], tem aqui uma resposta quase sempre certa: o acesso termina.

## Oito cópias não são oito vezes a mesma planilha
Volte à decisão de Breno, na primeira passada. Suponha 120 alunos, com nome, horário, telefone e endereço. Enviar a planilha inteira aos oito professores põe em circulação $8 \times 120 \times 4 = 3.840$ informações. Enviar a cada um o nome e o horário da própria turma põe $120 \times 2 = 240$. São dezesseis vezes menos, para o mesmo trabalho na segunda-feira.

O número de cópias pesa por outro motivo. Se cada cópia tem 2% de chance de parar em mão errada durante o semestre, a chance de que ao menos uma pare é $1 - 0{,}98^8 \approx 15\%$. Os 2% são inventados, e a independência entre as cópias é suposição. O formato da conta, porém, não depende deles: **o risco cresce com as cópias, e o dano, com as colunas**. As 3 horas que Breno gastou cortaram os dois.

# linhas
## A pergunta de Sônia vira um teste que outra pessoa consegue aplicar
"Quem se machuca?" é uma ótima pergunta e um critério ruim, porque duas pessoas respondem diferente. A escola a transformou em regra de uma frase, na primeira passada. Aqui ela ganha a forma de um teste com quatro perguntas, na ordem em que eliminam mais rápido.

| Pergunta | Se a resposta for sim |
|---|---|
| 1. Identifica uma pessoa, sozinho ou junto com outro arquivo? | É crítico |
| 2. Sustenta uma prestação de contas, um pagamento ou uma obrigação? | É crítico |
| 3. Se sumir hoje, alguma atividade para amanhã? | É crítico |
| 4. Nenhuma das anteriores | Uso livre, com a data em que a pergunta será refeita |

O "junto com outro arquivo" da primeira pergunta pega o que escapa. Uma grade de horários sem nomes parece inofensiva. Ao lado da lista de turmas publicada no mural, ela diz onde uma criança estará na quinta-feira às cinco.

Passe a régua uma segunda vez ao contrário, para testar o excesso. Se mais da metade dos conjuntos deu crítico, volte à primeira pergunta e procure o que pode ser **apagado**. A forma mais barata de tirar um conjunto da lista é deixar de guardá-lo. Quem pede data de nascimento para calcular idade pode guardar o ano.

## Os quatro combinados das matrículas, por extenso
A folha da primeira passada tinha sim e não. Esta é a versão que se afixa ao lado do computador.

::: exemplo Matrículas, versão de março
**Dono:** Sônia. Decide o que entra na planilha, quem vê e quando apagar. Quando ela viaja, Lia decide.
**Definição:** aluno matriculado é quem assinou o termo do semestre e ainda não pediu saída. Quem está na lista de espera não conta. Quem tranca continua contando até o fim do mês.
**Acesso:** Breno e Sônia, tudo. Cada professor, nome e horário da própria turma. Todo acesso termina em 31 de julho. Sem lista, a resposta é não, e o pedido vai para Sônia.
**Conferência:** toda primeira terça-feira, Breno sorteia dez fichas e compara com o termo assinado. Anota quantas estavam erradas e o que as causou.
**Quando apagar:** telefone e endereço saem no semestre seguinte à saída. O que a contabilidade precisa guardar fica em outro arquivo, sem endereço.
:::

Observe o tamanho. São cinco linhas, uma pessoa por linha e nenhuma palavra técnica. A definição de aluno resolve a briga mais comum da escola, a de por que a coordenação conta 118 e a tesouraria conta 126. A última linha é a que faltava no modelo de quatro. O prazo de cada guarda depende de obrigações fiscais e contratuais, e merece uma conversa com a contadora da escola antes de virar regra.

## Por que dez fichas sorteadas, e o que elas não veem
Conferir 120 fichas todo mês não cabe em 6 horas. Dez sorteadas cabem. O que elas mostram?

Se 5% das fichas tiverem erro, a chance de uma amostra de dez não encontrar nenhum é perto de $0{,}95^{10} \approx 60\%$. A conferência mensal, sozinha, é cega a erros raros. Em três meses, com sorteios independentes, a chance de não ver nada cai para $0{,}95^{30} \approx 21\%$. O valor está na repetição e no que se faz com o erro achado: perguntar **o que o causou** vale mais que corrigi-lo.

Dois ajustes baratos aumentam a visão. Sorteie só entre fichas novas ou alteradas no mês, porque é ali que os erros nascem. E mantenha uma ficha "armadilha", com um erro combinado, para saber se a conferência está mesmo sendo feita. Se ela passar três meses sem ser notada, a tarefa virou assinatura.

## O que a norma brasileira pede de quem é pequeno
Nenhuma norma lista os quatro combinados. Eles são da aula. Mas cada um tem apoio em texto oficial, e convém saber qual.

| Combinado | Onde se apoia |
|---|---|
| Dono e canal | Pequeno porte pode não indicar encarregado, mas precisa oferecer um canal de comunicação [@anpd2022, art. 11] |
| Definição e registro | O registro das operações pode ser simplificado [@anpd2022, art. 9º] |
| Acesso | Medidas para impedir acesso não autorizado são obrigação de todos [@lgpd, art. 46]; o guia da autoridade recomenda o menor nível de acesso necessário a cada atividade [@anpdguia2021, p. 11] |
| Conferência e tamanho | O programa deve ser adaptado à estrutura, à escala, ao volume e à sensibilidade dos dados [@lgpd, art. 50] |

Três recomendações do guia de 2021 valem ouro em organização pequena. Não compartilhar conta nem senha entre funcionários. Trocar a senha que veio de fábrica. Usar uma segunda prova de identidade no acesso a dados pessoais [@anpdguia2021, p. 11-12]. A primeira é a que mais incomoda, porque a conta única da secretaria é cômoda. Sem ela, porém, a lista de acesso é ficção: ninguém sabe quem abriu.

O guia não obriga; apresenta boas práticas. Já a Resolução permite uma **política simplificada** de segurança, que leve em conta custo, estrutura e volume, e diz que a autoridade considera a existência dela ao avaliar o agente [@anpd2022, art. 13]. A folha afixada ao lado do computador é um bom rascunho dessa política.

Por haver crianças, um artigo pesa mais que os outros. O tratamento dos dados delas deve ocorrer no seu melhor interesse, e a participação em atividades não pode ser condicionada a fornecer mais informação que a estritamente necessária [@lgpd, art. 14]. A ficha de inscrição que pede a profissão dos pais precisa de um motivo ligado às aulas. Isto é leitura de quem ensina dados, e não parecer jurídico: a escola deve levar a folha a uma pessoa habilitada, sobretudo para saber se seu tratamento conta como de alto risco.

## A reunião de quarenta minutos tem cinco itens, sempre os mesmos
Uma pauta que muda todo mês pede preparo, e preparo é o que falta. A da escola é fixa.

1. **Pedidos de acesso parados** (5 minutos). Quem pediu, para quê, resposta.
2. **O que a conferência achou** (10 minutos). Quantos erros e a causa mais comum.
3. **Um desacordo** (15 minutos). Só um por mês, o que mais atrapalhou.
4. **O que entra e o que sai da lista de críticos** (5 minutos).
5. **Quem não veio e deveria ter vindo** (5 minutos). Professor, mãe, aluno mais velho.

O quinto item é o princípio de Ostrom aplicado a uma sala pequena: quem é afetado ajuda a fazer a regra. Ela relata um experimento em que moradores de vilas dividiam um recurso. Quando recebiam uma regra de fora, com fiscalização rara, acabavam retirando mais do que quando podiam conversar e não tinham regra nenhuma [@ostrom2009, p. 425-426]. Uma professora que ajudou a escrever a lista de acesso não a contorna.

Se a pauta couber em vinte minutos por três meses seguidos, faça a reunião a cada dois. Reunião que sobrevive ao motivo é o primeiro sinal de excesso.

## A porta de emergência é combinada antes
Um aluno passa mal, Breno e Sônia não atendem. Um professor precisa do telefone da família em dois minutos.

A solução clássica é o vidro que se quebra: um acesso excepcional, que qualquer pessoa autorizada pode usar, e que deixa marca. Na escola, é um envelope lacrado na recepção, com nome e telefone de emergência de cada aluno. Quem abre assina, com hora e motivo. Na terça-feira seguinte, Sônia lê as assinaturas e troca o envelope.

Um aviso vem do estudo de Smetters e Good. Entre os erros que eles encontraram estavam pessoas ausentes, por falha de digitação, justamente dos grupos de emergência. O defeito só seria descoberto na hora em que o acesso fosse mais necessário [@smetters2009, p. 8]. Porta de emergência que nunca foi testada é decoração. Abra o envelope uma vez por semestre, de propósito, e veja se os telefones atendem.

## O piso também tem um lado que abre
Seria um engano concluir que governar é fechar. As doações da escola mostram o outro lado: elas entram na lista de críticos porque alguém tem direito de **ver** a prestação de contas.

Se a escola tiver parceria com a prefeitura ou outro órgão público, isso é lei. A entidade deve divulgar, na internet e em local visível da sede, todas as parcerias com a administração pública. A lista mínima inclui o objeto, os valores e a situação da prestação de contas. Inclui também o total pago à equipe com recursos da parceria, com as funções e a remuneração prevista para cada uma [@lei13019, art. 11].

Então o mesmo combinado de acesso precisa responder a duas perguntas. **Quem não pode ver?** e **quem tem direito de ver?** Na planilha de doações, o total por projeto é público; o nome de quem doou, a escola só mostra se a pessoa tiver concordado. Uma folha que só fala de proibição está pela metade, e é usada como escudo por quem não quer prestar contas. O critério para separar os dois lados é o mesmo de Sônia: quem se machuca se isto for visto, e quem se machuca se não for?

## As fotos dos recitais, resolvidas em uma tarde
O desafio da primeira passada pôs as fotos entre os críticos. Falta dizer o que fazer com elas, porque ali nenhum dos quatro combinados se escreve sozinho.

::: exemplo Fotos dos recitais, primeira versão
**Dono:** Tiago, que organiza os recitais.
**Definição:** foto oficial é a que a escola tirou. As que as famílias tiram são delas, e a escola pede em voz alta, no início, que não publiquem crianças dos outros.
**Acesso:** a pasta completa, só Tiago e Sônia. As publicáveis, em outra pasta, aberta à equipe.
**Conferência:** antes de publicar, Tiago compara com a lista de autorizações do semestre. Sem autorização, a foto não sai, mesmo que seja a melhor.
**Quando apagar:** as não escolhidas, em 30 dias. As publicadas, quando a família pedir.
:::

Duas pastas resolvem mais que uma regra comprida, porque aproveitam o que Smetters e Good mediram: a permissão que vale é a da pasta. A linha de apagar em 30 dias é a que mais reduz trabalho. De 400 fotos por recital, a escola guarda 20. O conjunto continua crítico, e agora cabe.

## Como dizer não a quem é simpático
A regra de acesso é testada por pessoas queridas. Ensaiar a resposta evita que ela dependa do humor de Breno.

::: exemplo Quatro pedidos em uma semana
**Professora de piano:** Preciso do telefone da mãe da Lívia.
**Breno:** Para quê? Se for mudança de horário, eu ligo agora. Se for conversa sobre a aluna, anoto e ela te retorna hoje.
**Tesoureiro da associação de pais:** Me manda a lista de famílias, é para o convite da festa.
**Breno:** Eu mando o convite. A lista não sai daqui.
**Professor substituto:** Sou só até sexta. Preciso da turma de quarta.
**Breno:** Nome e horário, com fim na sexta. Pronto.
**Diretora:** Me passa tudo, é urgente.
**Breno:** O que você precisa decidir? Talvez um número resolva.
:::

Em nenhum dos quatro casos a resposta foi um não seco. Breno pergunta a finalidade e atende a finalidade, em vez do arquivo. O quarto pedido é o mais difícil, porque vem de quem manda. A folha precisa dizer que a regra vale para a direção, ou deixará de valer para todos na semana seguinte.

## Uma folha para vinte escolas
Se cada escola de música do estado escrever sozinha a sua folha, vinte Brenos gastarão as mesmas horas para chegar a textos parecidos. A lei já abre outro caminho: as regras de boas práticas podem ser formuladas individualmente **ou por meio de associações** [@lgpd, art. 50].

Mário de Melo, em uma dissertação de mestrado sobre a lei e os pequenos negócios, chega a uma previsão modesta e sensata. Não será pela iniciativa isolada de cada pequeno que se verão programas de governança; a tendência está nas entidades que os representam, com modelos aprovados pela autoridade [@melo2021, p. 63]. O trabalho é anterior à Resolução nº 2 e discutia propostas para ela.

O modelo comum economiza a redação, e não a decisão. A associação pode escrever a definição de aluno, o prazo de guarda e a pauta da reunião. Quem é a dona, quem entra na lista e o que fica de fora continua sendo escolha de cada casa. Uma folha com o nome de outra escola no rodapé é o sinal de que a cópia foi longe demais.

## Quando crescer, e em que ordem
O mínimo não é um voto de pobreza. A escola escreveu na decisão três condições para rever a escolha. Aqui elas ganham um próximo passo, para que crescer não signifique recomeçar.

| O que aconteceu | O que muda | O que não muda |
|---|---|---|
| Um terceiro conjunto passou a ter dado pessoal | Entra na lista antes do primeiro uso | A reunião de 40 minutos |
| A lista passou de dez conjuntos | A conferência é automatizada; um programa sorteia as fichas | Uma pessoa decide sobre cada erro |
| Dois donos discordam todo mês | Alguém acima dos dois desempata, com prazo | Os donos continuam donos |
| Entraram dados de saúde | Lista de acesso própria, conversa com pessoa habilitada | Os quatro combinados |
| A escola virou rede | Decidir o que é comum e o que é de cada unidade, como em [aula:federar] | O piso, igual em todas |

A ordem importa. Automatize a conferência antes de criar um comitê. Uma máquina que sorteia fichas custa uma tarde. Um comitê custa uma tarde por mês, para sempre. E só compre um catálogo quando as pessoas começarem a se perder na lista, porque ferramenta comprada antes da necessidade fica vazia.

## O primeiro mês, hora por hora
As 6 horas são o limite. Este é um roteiro possível, na ordem do dano evitado.

| Semana | O que fazer | Horas |
|---|---|---|
| 1 | Olhar quem tem acesso às matrículas hoje, fechar tudo, reabrir para dois | 1,5 |
| 2 | Recortar as listas dos professores; combinar o prazo de fim | 1,5 |
| 3 | Escrever a folha das matrículas e lê-la em voz alta para um professor | 1,5 |
| 4 | Primeira conferência de dez fichas; reunião de 40 minutos | 1,5 |

```svg alt="Quatro semanas em sequência: olhar e fechar, recortar as listas, escrever a folha, conferir e reunir, cada uma com uma hora e meia" legenda="Leia de cima para baixo. Cada degrau usa 1,5 hora. O acesso ocupa os dois primeiros, porque é o que mais protege."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><path d="M40 40V250" stroke="#94a3b8" stroke-width="3"/><rect x="76" y="18" width="300" height="48" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="92" y="48" font-size="15" fill="#e6edf3">olhar quem vê, e fechar</text><circle cx="40" cy="42" r="18" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5"/><text x="40" y="48" font-size="16" font-weight="700" text-anchor="middle" fill="#fb8b8b">1</text><rect x="76" y="84" width="300" height="48" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="92" y="114" font-size="15" fill="#e6edf3">cada professor, a sua turma</text><circle cx="40" cy="108" r="18" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><text x="40" y="114" font-size="16" font-weight="700" text-anchor="middle" fill="#facc15">2</text><rect x="76" y="150" width="300" height="48" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="92" y="180" font-size="15" fill="#e6edf3">escrever a folha e ler alto</text><circle cx="40" cy="174" r="18" fill="#0f1419" stroke="#6aaeff" stroke-width="2.5"/><text x="40" y="180" font-size="16" font-weight="700" text-anchor="middle" fill="#6aaeff">3</text><rect x="76" y="216" width="300" height="48" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="92" y="246" font-size="15" fill="#e6edf3">conferir dez fichas e reunir</text><circle cx="40" cy="240" r="18" fill="#0f1419" stroke="#34d399" stroke-width="2.5"/><text x="40" y="246" font-size="16" font-weight="700" text-anchor="middle" fill="#34d399">4</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M58 40V250"/></circle><text x="200" y="296" font-size="15" text-anchor="middle" fill="#a9b7c6">semana a semana, 6 horas ao todo</text></svg>
```

Doações já tinham os quatro combinados e ficam para o segundo mês. O cardápio não aparece. E a primeira semana começa por **olhar**, antes de fechar, porque a lista dos acessos atuais conta quem vai reclamar na segunda-feira. Avise essas pessoas antes. Um fechamento sem aviso ensina a contornar.

# quebre
## Uma escola, um aplicativo e a planilha dos funcionários
O governo britânico publica, para as escolas, exemplos de incidentes que servem de estudo. Um deles é a história do silêncio que permite, em versão digital.

Alguém da equipe subiu para o aplicativo da escola uma planilha com os dados de todos os funcionários: nome, endereço, conta bancária, informações sobre deficiência e número do seguro nacional. Todo usuário do aplicativo podia abri-la, e isso incluía as famílias. O erro ficou no ar por mais de 24 horas, até que **uma mãe ou um pai** avisou. A escola retirou o arquivo, pediu às famílias que apagassem as cópias, comunicou a autoridade e avisou os funcionários. Um dos motivos para comunicar foi a falta de controle sobre qualquer distribuição posterior [@govuk2026].

O texto não diz qual escola é, nem quantas pessoas abriram. Mesmo curto, ele confirma três coisas desta aula. O arquivo herdou a permissão do lugar onde caiu. Quem descobriu foi alguém de fora da equipe. E o pedido de apagar foi feito sem meio de saber se foi atendido, a mesma esperança da primeira opção de Breno.

Compare com outro exemplo da mesma página. Um tablet foi roubado de uma creche, com dados das crianças. Estava desligado, cifrado, com senha, e foi apagado à distância. A creche avaliou que não havia risco a comunicar [@govuk2026]. Duas organizações pequenas, dois azares, consequências opostas. O que mudou foi o que já estava combinado na véspera.

## A primeira multa brasileira foi para quem não respondeu
Em julho de 2023, a autoridade brasileira aplicou sua primeira multa a uma microempresa que oferecia listas de contatos de mensagem a candidatos em uma eleição municipal [@anpdautos2023]. O processo é público e ensina mais pelo caminho que pelo valor.

Foram três punições. Uma multa de 7.200 reais por tratar dados sem base legal. Uma advertência por não ter indicado encarregado. E outra multa de 7.200 reais por **não atender às requisições da fiscalização** [@anpdautos2023, p. 52-56]. Os cálculos do relatório dão valores muito menores, 396 e 2.880 reais; o mínimo previsto para cada infração empurrou a conta para cima, e o teto de 2% do faturamento a segurou em 7.200 [@anpdautos2023, p. 53, 56].

O caso não é de acesso mal controlado, e seria desonesto usá-lo como se fosse. Ele mostra outra coisa. O porte limitou o valor, e não livrou da punição. E metade da multa veio de não haver quem recebesse a carta e respondesse. Um dono com nome, e um canal que alguém lê toda semana, custam menos que qualquer controle técnico. É o primeiro combinado, visto do lado de fora.

## Três listas mínimas, e nenhuma tem o tamanho da escola
Quem procura "o mínimo" pronto encontra vários, e a comparação ensina a desconfiar da palavra.

| Lista | Para quem | Tamanho | O que pressupõe |
|---|---|---|---|
| Primeiro grupo do CIS [@cisig1] | Organizações com pouca especialização em segurança | 56 medidas | Alguém que entenda de rede e de computadores |
| Guia rápido do NIST [@nist1300] | Pequenos negócios, escolas, entidades sem fins lucrativos | 6 funções, com ações para cada uma | Tempo para ler e escolher |
| Guia da autoridade brasileira [@anpdguia2021] | Agentes de pequeno porte | 17 páginas e uma lista anexa | Que haja rede interna, em parte das medidas |

As três tratam de **segurança**. Nenhuma pergunta o que "aluno matriculado" quer dizer, nem quem desempata quando dois números discordam. E o CIS avisa que seu primeiro grupo mira organizações cujos dados são pouco sensíveis, em geral de funcionários e de finanças [@cisig1]. A escola, com endereço de crianças, tem o tamanho desse grupo e um dado mais delicado que o dele.

Use as listas ao contrário. Escreva primeiro a folha de cinco linhas. Depois percorra uma das listas com um lápis e marque o que machucaria alguém se faltasse. Na escola, sobram três ou quatro itens: conta individual, segunda prova de identidade, cópia de segurança testada e computador que se bloqueia sozinho. O resto fica anotado, com a data da próxima leitura.

## O mesmo manual pesa sessenta vezes mais em uma casa pequena
Suponha um manual que exija 40 horas por mês para ser cumprido, qualquer que seja o tamanho de quem o adota. Em uma empresa com mil pessoas a 160 horas, isso é 0,025% do tempo de trabalho. Em uma escola com dez, 2,5%. A proporção é de cem vezes. Se a escola tiver dezesseis pessoas, ainda serão mais de sessenta.

O exemplo é inventado, e o formato é geral: custo que não varia com o tamanho pesa na razão inversa do tamanho. É o argumento de quem pede regras diferentes para os pequenos, e ele está certo quanto ao **trabalho**. Ele não diz nada sobre o **dano**, que depende do dado. Por isso a boa simplificação corta papel e mantém proteção. A ruim faz o oposto, e as duas se apresentam com o mesmo nome.

## A lista de verificação que salvou vidas, e a que não mudou nada
Listas curtas têm fama de milagre, e a fama nasceu em centros cirúrgicos. Em 2009, um estudo em oito hospitais de oito cidades acompanhou a adoção de uma lista de 19 itens. As mortes caíram de 1,5% para 0,8%, e as complicações, de 11% para 7% [@haynes2009].

Depois, a província canadense de Ontário incentivou o uso em todos os seus hospitais. Outra equipe comparou os três meses antes e os três depois, em 101 hospitais e mais de 200 mil procedimentos. A mortalidade ajustada foi de 0,71% para 0,65%, diferença compatível com o acaso. As complicações quase não se mexeram [@urbach2014].

::: debate O que explica a diferença?
Uma leitura: o primeiro estudo comparou antes e depois sem grupo de controle, em hospitais que escolheram participar, e parte do ganho pode ser de outra origem. Outra: em Ontário a lista chegou como exigência, e marcar os itens não é o mesmo que ter a conversa que eles provocam. As duas cabem nos dados, e os resumos que lemos não decidem entre elas.
:::

Para a escola, a consequência é a mesma nas duas leituras. **Ter os quatro combinados escritos não prova nada.** Uma folha preenchida por obrigação dá a sensação de cuidado e nenhum cuidado. O teste é perguntar a um professor, no corredor: "quem pode ver o telefone dos alunos?". Se ele souber, a folha existe. Se não souber, existe papel.

## Quem decide a regra não é quem aperta o botão
Lujo Bauer e colegas entrevistaram treze pessoas que administravam acesso, a arquivos ou a salas. Três problemas voltavam. Várias pessoas faziam e aplicavam a mesma política. Quem decidia não era quem executava. E o sistema nem sempre conseguia fazer o que se queria [@bauer2009].

Os detalhes são de rir e de chorar. Um administrador procurava a dona de uma pasta e descobria que ela tinha saído da universidade. Outro departamento anotava em fichas de papel quem recebeu cada chave; quando a fechadura era trocada, ninguém corrigia as fichas [@bauer2009, p. 903-904]. Quem decide costuma não enxergar a regra que está valendo: precisa pedir um relatório a quem executa [@bauer2009, p. 904].

Na escola são só Sônia e Breno, e o problema já existe. Sônia decide que a professora que saiu perde o acesso. Breno é quem precisa saber, no mesmo dia. O conserto cabe em uma linha da folha de desligamento: "avisar Breno". Peça também que ele mostre a tela a Sônia uma vez por mês. O documento diz o que se quis. A tela diz o que é.

## Fechado demais também quebra
Um acesso negado que ninguém resolve produz uma cópia. O professor que esperou três dias pede ao colega, que fotografa a tela e manda por mensagem. A escola agora tem um vazamento que não aparece em lista nenhuma, criado pela própria regra.

Por isso o combinado do acesso precisa de um segundo número, ao lado da lista: **em quanto tempo um pedido é respondido**. Na escola, um dia útil. Se Sônia não consegue cumprir, a regra está errada, e não os professores. Saltzer e Schroeder já incluíam na sua lista o que chamaram de aceitação psicológica: a proteção tem de ser cômoda o bastante para ser usada direito no automático [@saltzer1975].

Conte os contornos. Uma vez por semestre, pergunte sem punição: "alguém precisou dar um jeito para trabalhar?". Cada jeito é um pedido de mudança que não chegou à reunião.

### O caminho pronto no lugar do formulário
Do que as pessoas contam sai o conserto. Breno sugeriu um formulário de pedido, com nome, finalidade, prazo e assinatura. Sônia perguntou o que a professora de piano ganharia ao preenchê-lo. Nada. Ela só queria avisar três famílias de uma mudança de horário.

A prática da autora troca o formulário por um **caminho pronto**: um jeito de fazer que já traz a regra dentro e poupa trabalho de quem o usa.

| O que a equipe precisa | O formulário pediria | O caminho pronto entrega |
|---|---|---|
| Avisar famílias | Acesso aos telefones, com motivo | A professora escreve o recado e escolhe a turma; a secretaria envia |
| Começar o semestre | Autorização para ver a planilha | A lista da turma, com nome e horário, chega no primeiro dia e termina em 31 de julho |

Na primeira linha, ninguém pede o telefone, porque ninguém precisa dele. A regra é a mesma de antes, e deixou de ser um obstáculo. Um teste separa os dois: a pessoa escolheria este caminho se a regra não existisse? Se não, é um formulário com outro nome. O caminho também tem dono e custo, e sai das mesmas 6 horas. Comece pelo pedido que mais se repete.

### A IA que a equipe já usa sem contar
Quando Sônia fez a pergunta sem punição, Tiago contou o jeito dele. Ele cola a lista da turma em um assistente de IA gratuito e pede um recado para cada família. Ganha uma hora por semana. A lista leva nome e horário de crianças e, naquela semana, um comentário sobre a família de um aluno.

Tiago tem companhia. A Universidade de Melbourne, em parceria com a KPMG, que ajudou a pagar o trabalho, ouviu 48.340 pessoas em 47 países entre o fim de 2024 e janeiro de 2025. Entre quem usa IA no trabalho, 48% disseram já ter posto informação da empresa em ferramenta pública, e 56% usaram sem saber se podiam [@gillespie2025, p. 75].

O mesmo estudo enfraquece a saída mais rápida, que é proibir. Pôr informação sensível em ferramenta pública foi mais relatado onde a organização **proíbe** a IA, 67%, do que onde há regra de uso, 56%, e onde não há regra nenhuma, 33% [@gillespie2025, p. 75]. Isso não prova que a proibição causa o vazamento. Quem já tinha o problema pode ter proibido por causa dele, e quem conhece a regra reconhece melhor a própria falta. O que se pode dizer é que nem a proibição nem a regra escrita seguram sozinhas.

::: exemplo IA, primeira versão da folha
**Pode:** recado, convite de recital, plano de aula.

**Não entra:** nome, contato, foto ou comentário sobre aluno.

**Caminho pronto:** um modelo de recado com [aluno] e [horário] no lugar dos dados. A IA ajuda no texto, e Breno preenche os campos dentro da escola.

**Quem responde:** Sônia, em um dia útil. Uma pessoa lê tudo antes de enviar.

**Rever:** a cada seis meses, porque a ferramenta muda as regras dela.
:::

A terceira linha faz a maior parte do trabalho: Tiago continua com a hora que ganhou, e o dado da criança não sai. As outras cobrem o que o modelo não previu. E a folha tem um limite que nenhum caminho pronto dispensa: se a saída da IA pesar em uma decisão sobre a saúde ou um direito de alguém, uma pessoa a revê e responde por ela.

Tiago contou porque a pergunta veio sem bronca. Se tivesse levado uma, a próxima ferramenta não apareceria na conversa. Quem decide isso em uma organização com vários times está em [aula:papeis]. O que o fornecedor guarda está em [aula:fornia].

## Regra ruim não é a mesma coisa que regra demais
Existe um medo legítimo de que o mínimo seja o primeiro degrau de uma escada sem fim. A pesquisa sobre regras em organizações ajuda a separar o que é medo do que é mecanismo.

Martin Schulz acompanhou a produção de regras em uma grande universidade americana ao longo do tempo. A teoria da burocratização previa que regra gera regra, cada vez mais depressa. Ele encontrou o contrário: quanto mais regras existiam, menos regras novas nasciam, porque as situações já tinham resposta [@schulz1998]. Uma universidade não é o mundo. Mas o resultado sugere que o crescimento não é destino. O que incha uma organização pequena costuma vir de fora: o modelo pronto, o consultor, o edital.

Leisha DeHart-Davis fez a pergunta oposta à da burocracia inútil: o que faz uma regra funcionar? Com um estudo de funcionários municipais, propôs cinco atributos que atuam juntos. A regra está escrita. O meio leva ao fim. O controle é na medida. A aplicação é a mesma para todos. E as pessoas entendem o motivo [@dehart2009]. Ponha a regra "todo acesso termina em 31 de julho" nesse crivo. Ela passa nos cinco, desde que a coordenadora também perca o acesso na data e que a frase "porque professores saem no meio do ano" esteja escrita ao lado.

## O que os programas reais dizem quando alguém escuta
Michael Walsh, John McAvoy e David Sammon releram vinte estudos de caso sobre programas de governança de dados. Concluem que a teoria não faz sentido para quem pratica, e que lidar com pessoas e com o comportamento delas é o que mais influencia o resultado [@walsh2025]. Só lemos o resumo, e estudos de caso publicados tendem a vir de organizações maiores que a nossa.

Vale como aviso para quem gosta de quadros, inclusive os desta aula. Se a conversa com Tiago só funciona quando ele aprende a palavra "metadado", a conversa está errada.

## No dia em que Sônia sai
O arranjo inteiro da escola passa por uma pessoa. Ela é dona, aprova os pedidos, lê as assinaturas do envelope e conduz a reunião. Funciona tão bem que ninguém nota a fragilidade. Um dia ela aceita outro emprego.

O que se perde não é a folha, que está na parede. São os motivos. Por que a lista de espera não conta como aluno? Porque em 2024 alguém contou, e a prestação de contas saiu errada. Quem chega não sabe disso e muda a regra de volta. Metade dos combinados de uma organização pequena mora em histórias assim, e as dez organizações escocesas passavam o significado dos dados exatamente desse jeito, de pessoa para pessoa [@begg2012, p. 9].

Dois hábitos baratos protegem. Escreva o **porquê** ao lado de cada regra, em uma frase com data. E deixe a substituta exercer a função de verdade duas vezes por ano, com Sônia em outra sala. A primeira ausência real não deveria ser o primeiro ensaio. Como medir e reduzir essa concentração é assunto de [aula:pessoachave].

## Quem paga pelo mínimo
**Breno paga com horas.** As horas do combinado, divididas com outra pessoa, se somam às que ele já tinha. Em organização sem fins lucrativos, é comum que esse trabalho seja voluntário e invisível. Escreva-o na descrição da função, e tire outra coisa do lugar.

**Quem é dono paga com o nome.** Pôr Sônia como dona sem dar a ela o poder de dizer não é transferir culpa. O combinado só vale com a contrapartida: a diretoria se compromete por escrito a não passar por cima.

**As famílias pagam se ninguém lhes contar.** A escola decidiu o que é crítico sem uma mãe na sala. Conte a elas, em uma página, que dados a escola tem, quem vê e a quem reclamar. É dever e é cortesia.

**Alguém pode pagar com vigilância.** Registrar quem abriu a planilha protege os alunos. O mesmo registro serve para medir a que horas Breno chega. Combine o uso do registro junto com ele, e diga para o que **não** servirá. Isso é assunto de [aula:dadospessoastime].

## Quando o mínimo vira desculpa
A palavra também protege quem não quer fazer. Três sinais mostram que o mínimo virou teto.

O primeiro é a data. "Por enquanto" sem revisão marcada é o improviso sem fim de [aula:noventadias].

O segundo é o tamanho desatualizado. A escola abriu outra unidade, passou a guardar laudos de saúde para adaptar aulas, e a folha ainda diz "dois conjuntos". Laudo é dado sensível, com proteção maior na lei, e muda o piso.

O terceiro é o orgulho. "Nunca tivemos problema" pode significar que não houve, ou que ninguém conferiu. Uma organização que confere encontra erros. Zero erros em um ano merece a mesma desconfiança que erros demais.

# agora
## Exercícios, da lista de críticos à conta do intervalo
::: exercicio 1. Classificar
Aplique o teste de quatro perguntas a cinco conjuntos de um clube de bairro: a lista de aniversariantes do mês afixada no salão; o controle de chaves; as mensalidades pagas; a tabela do campeonato interno; a planilha de restrições alimentares da colônia de férias.
:::

::: solucao
Aniversariantes: identifica pessoas, portanto entra; a saída mais barata é pedir autorização ou deixar de afixar. Chaves: não presta contas, mas se sumir para o clube, terceira pergunta, entra. Mensalidades: prestação de contas, entra. Campeonato: se tiver só apelidos de times, uso livre; com nomes de crianças, volta à primeira pergunta. Restrições alimentares: entra, e com cuidado extra, porque pode revelar saúde ou religião, que são dados sensíveis. Resposta que marca todos como críticos sem propor apagar nada está incompleta.
:::

::: exercicio 2. O padrão certo
Um conjunto esquecido, se bloqueado, custa 40 por dia até a queixa, que leva 2 dias. Se aberto, custa 5 por dia de exposição. A conferência acontece a cada 60 dias. Qual padrão escolher? E se a conferência passasse a ser semanal?
:::

::: solucao
Fechar custa $40\times 2 = 80$. Abrir custa $5\times 30 = 150$. Fechar é melhor. Com conferência a cada 7 dias, abrir custa $5\times 3{,}5 = 17{,}5$, e abrir passa a ser melhor. A regra "fechar por padrão" é forte porque quase ninguém confere toda semana. Quem confere de verdade ganha o direito de abrir mais.
:::

::: exercicio 3. O intervalo
Conferir as doações custa 1,5 hora. Surge um erro por mês, e cada erro não corrigido causa dano equivalente a 6 horas por mês. Calcule o intervalo ótimo. O que muda se a conferência for automatizada e passar a custar 0,1 hora?
:::

::: solucao
$T^{*} = \sqrt{2\times 1{,}5/(1\times 6)} = \sqrt{0{,}5} \approx 0{,}71$ mês, perto de 21 dias. Com 0,1 hora, $T^{*} = \sqrt{0{,}2/6} \approx 0{,}18$ mês, ou 5 a 6 dias. O custo caiu quinze vezes, e o intervalo, cerca de quatro. A automação vale também porque diminui o dano, e não só o trabalho.
:::

::: exercicio 4. Dez fichas
A escola sorteia 10 fichas por mês. Quantos meses seguidos sem encontrar erro são precisos para afirmar, com 95% de confiança, que menos de 5% das fichas têm erro?
:::

::: solucao
Procure o menor $n$ com $0{,}95^{n} \le 0{,}05$. Dá $n = \ln 0{,}05/\ln 0{,}95 \approx 58{,}4$, ou 59 fichas: seis meses. A conta supõe sorteios independentes e uma taxa de erro estável. Se a secretaria trocou de pessoa no terceiro mês, a contagem recomeça.
:::

::: exercicio 5. A regra no crivo
Uma ONG tem a regra: "Todo compartilhamento de dados deve ser aprovado pela diretoria". Analise com os cinco atributos de DeHart-Davis e reescreva.
:::

::: solucao
Está escrita. O meio não leva ao fim: a diretoria não conhece os dados e aprova tudo. O controle passa da medida: vale para o telefone de um fornecedor e para o laudo de uma criança. A aplicação não será igual, porque ninguém espera a diretoria para o caso banal. O motivo não aparece. Uma versão melhor: "Dado que identifica pessoa atendida só sai com o sim da coordenadora do programa, em um dia útil, com finalidade e data de fim. O motivo: essas pessoas nos contaram coisas que não contariam a outros." O resto fica livre.
:::

::: exercicio 6. Quando a lista curta deixa de servir
Dois conjuntos têm o mesmo custo de conferência $c$ e pesos $w_1 > w_2$, em que $w = \lambda h$. As horas somam $H$ por mês. Compare o dano da repartição ótima com o da repartição igual e mostre quando a diferença é grande.
:::

::: solucao
Se o conjunto $i$ recebe $x_i$ horas, seu intervalo é $c/x_i$ e o dano é $w_i c/(2x_i)$. Na repartição igual, $x_i = H/2$, e o dano total é $\dfrac{c\,(w_1+w_2)}{H}$. Na ótima, $x_i$ é proporcional a $\sqrt{w_i}$, e o dano é $\dfrac{c\,(\sqrt{w_1}+\sqrt{w_2})^2}{2H}$. A razão entre as duas é
$$ \frac{2\,(w_1+w_2)}{(\sqrt{w_1}+\sqrt{w_2})^2} $$
Com pesos iguais, vale 1. Quando $w_2$ tende a zero, tende a 2. Tratar dois conjuntos por igual custa, no máximo, o dobro. Com $n$ conjuntos e um só importante, o mesmo cálculo dá $n$. É por isso que o erro de Tiago é tolerável em uma escola com três planilhas e desastroso em uma empresa com trezentas.
:::

## Um caso de qualificação: a clínica-escola que cresceu
**A situação, fictícia.** A Clínica Ipê é uma associação que oferece atendimento de fonoaudiologia por estudantes supervisionados. Tem quatro funcionários, 30 estudantes por semestre e 400 crianças atendidas. Estes são os fatos.

- As fichas de atendimento estão em uma pasta compartilhada. A senha é a mesma para todos, e está em um papel no mural.
- Trinta estudantes saem a cada seis meses. Ninguém trocou a senha em dois anos.
- A supervisora precisa ver todas as fichas. Cada estudante atende, em média, 13 crianças.
- Uma prefeitura quer assinar convênio e pede "a política de governança de dados" em 20 dias.
- Um consultor ofereceu um manual de 60 páginas por um preço que cabe no orçamento do ano.
- A coordenadora dispõe de 8 horas por mês para o assunto.
- No semestre passado, uma mãe perguntou quem tinha lido a ficha do filho. Ninguém soube responder.

**A tarefa.** Decida o que fazer nos primeiros três dias, nos 20 dias e em seis meses. Escreva a folha das fichas de atendimento. Responda à prefeitura em até dez linhas. Diga o que você não sabe.

::: solucao
**O que não admite discussão.** Trocar a senha hoje, e hoje mesmo acabar com a senha única. Nos últimos dois anos passaram por ali cerca de 120 estudantes, e todos ainda podem abrir as fichas. São dados de saúde de crianças, e nenhuma resposta deve começar pelo manual nem pela prefeitura.

**O que é defensável de dois modos.** **Primeiro modo:** uma pasta por estudante, com as 13 crianças de cada um e data de fim no último dia do semestre. Dá mais trabalho a cada seis meses e deixa clara a responsabilidade. **Segundo modo:** acesso por dupla ou por turno, porque crianças faltam e colegas substituem. Abre um pouco mais e evita a fotografia de tela. A escolha depende de quantas substituições acontecem, dado que o caso não traz e que se pergunta à supervisora.

**A prefeitura.** Mandar a folha de uma página, dizer desde quando vale e o que ainda falta, com datas. Um convênio que recebe um manual comprado recebe uma promessa que a clínica não cumpre. Se o convênio exigir documento maior, negocie prazo.

**A mãe.** Ela merece resposta, ainda que atrasada: não sabemos, isto estava errado, e a partir de tal data saberemos. É a única das partes que não tem como descobrir sozinha.

**O que não se sabe.** Se houve acesso indevido, e se há obrigação de comunicar alguém. Essa pergunta vai para uma pessoa habilitada na primeira semana. O volume e o tipo de dado também tornam arriscado supor que o regime simplificado se aplica.

**Critérios de correção.** Acesso resolvido antes do documento (30%). Reconhecimento dos ex-estudantes como exposição atual (20%). Folha que cabe em 8 horas por mês (15%). Resposta honesta à prefeitura (15%). Resposta à mãe (10%). Dúvida jurídica separada e encaminhada (10%).

**Erro que reprova.** Comprar o manual e manter a senha no mural.
:::

## Para usar na segunda-feira
Reserve quarenta minutos e faça três coisas, nesta ordem.

1. Abra a tela de compartilhamento do arquivo mais sensível que você conhece. Conte as pessoas. Tire quem saiu.
2. Escreva uma linha para cada combinado: dono, definição, acesso, conferência. Na do dono, acrescente até quando guardar.
3. Pergunte a alguém que usa o arquivo: "a quem você pediria acesso?". Se a resposta for "a ninguém, eu já tenho", volte ao passo 1.

Se só houver dez minutos, faça o primeiro.

## Uma pesquisa pequena que cabe em um semestre
**Pergunta:** em organizações pequenas, a lista de quem as pessoas **acham** que tem acesso coincide com a lista de quem tem?
**Método:** em 15 a 20 organizações, escolher com a coordenação um arquivo sensível. Pedir a três pessoas a lista de memória. Comparar com a tela de compartilhamento, sem que os pesquisadores vejam o conteúdo do arquivo.
**Dado:** nomes a mais e a menos em cada lista, reduzidos a contagens; tempo desde a última saída de alguém da equipe; existência de data de fim nos acessos.
**Análise:** proporção de acessos desconhecidos, com intervalo de confiança que respeite o agrupamento por organização.
**Ameaça à validade:** quem aceita participar cuida mais do que a média, e o resultado será otimista. Links abertos, que não mostram nomes, precisam de contagem própria.
**Cuidado:** a pesquisa encontra falhas reais. Combine antes que a organização receberá o resultado no mesmo dia, e que nada identificará ninguém.

# lembrar
## O que está firme e o que é aposta
**Provado, dentro das suposições.** Fechar por padrão custa menos sempre que o bloqueio de um engano sai mais barato que meia conferência de exposição. O intervalo que equilibra trabalho e dano cresce com a raiz do custo. Tratar tudo por igual pode multiplicar o dano pelo número de conjuntos.

**Medido, em outros lugares.** Dez organizações pequenas sabiam que seus sistemas estavam abertos demais. Em um sistema de documentos, 5,2% dos itens tiveram a permissão escolhida de propósito. No Brasil, pouco mais da metade das entidades sem fins lucrativos declara ter um responsável pela lei de dados. Uma mesma lista de verificação teve resultado forte em um estudo e nenhum resultado detectável em outro.

**Aposta razoável.** Os quatro combinados com a pergunta sobre apagar, a pauta de cinco itens, o roteiro de quatro semanas e a escada de crescimento são propostas da aula. Têm apoio em peças separadas da pesquisa. Ninguém testou o conjunto, que saibamos.

## O que ainda se discute
**Um piso igual para todos protege ou exclui?** Quem defende o piso comum lembra que o dano à pessoa não depende do tamanho de quem guardou o dado. Quem defende a adaptação lembra que uma exigência fixa pesa muito mais para quem é pequeno. Mário de Melo, sobre a lei brasileira, considera desproporcional exigir um encarregado da maioria dos pequenos negócios [@melo2021, p. 30]. A Resolução nº 2 ficou no meio: dispensou o cargo, manteve o canal, e tirou o benefício de quem oferece alto risco [@anpd2022, art. 3º e 11]. É uma regra que varia com o risco, e não só com o porte. A dúvida que resta é prática: quantas entidades pequenas sabem de que lado estão?

**Regras por escrito ou combinado de boca?** Os casos escoceses mostram que a conversa funciona em grupos minúsculos [@begg2012, p. 9]. Eles também mostram o limite: quando alguém de fora precisa do dado, ou quando alguém sai, o combinado de boca não acompanha. Esta aula escolheu escrever pouco. Não sabemos dizer com quantas pessoas a escrita passa a compensar.

**A governança deve partir do valor ou do risco?** Boa parte dos textos começa pelo dado que rende. Esta aula começou pelo dado que machuca, porque a escola não tinha tempo para os dois. Uma empresa que vive de vender análise pode fazer a escolha contrária para a segunda fase. Para a primeira, o argumento do silêncio continua valendo.

## Três perguntas abertas e como investigar cada uma
::: aberto Que modelo serve de fato a quem tem menos de trinta pessoas?
**Por que está aberta:** Begg e Caira concluíram que o modelo mais simples não servia e pediram outros estudos [@begg2012, p. 12]. Em 2026, uma proposta de avaliação feita para pequenas e médias empresas ainda se apresenta como contribuição de método, sem teste de resultado [@pradervand2026].
**Método:** duas ou três folhas curtas, sorteadas entre organizações de uma mesma associação, com medida de acessos sobrando após seis meses.
**Ameaça:** a atenção da pesquisa melhora todo mundo. Inclua um grupo que só responde à medida inicial e à final.
**O que mudaria a conclusão:** se a folha não vencer a visita de alguém que pede para ver a tela, o valor está na visita.
:::

::: aberto Data de fim em todo acesso reduz sobra, ou só cria renovação automática?
**Por que está aberta:** é a mesma dúvida das leis com prazo, em [aula:noventadias]. Não encontramos, nesta busca, um experimento em organizações pequenas.
**Método:** metade dos acessos novos com data de fim, metade sem, por sorteio. Medir uso real depois da renovação.
**Ameaça:** quem renova sem precisar aparece como uso. Compare com o registro de abertura.
:::

::: aberto Contar às famílias muda o que a escola guarda?
**Por que está aberta:** o princípio de que os afetados participem da regra vem de outros recursos [@ostrom2009, p. 422], e transportá-lo para dados pessoais é uma suposição.
**Método:** escolas que publicam uma página simples para as famílias, comparadas com escolas que ainda vão publicar. Contar campos coletados na ficha de inscrição, antes e depois.
**Ameaça:** a escola que publica primeiro já se importava mais. Sorteie a ordem.
:::

## O que faria esta aula mudar de conclusão
Se conferências semanais fossem baratas e automáticas em qualquer organização, o argumento para começar fechado perderia força em dados de baixo dano. Se um estudo mostrasse que fechar no primeiro dia produz mais cópias clandestinas do que evita exposições, a ordem dos combinados teria de mudar: primeiro o prazo de resposta aos pedidos, depois a lista. E se a escola descobrisse que consegue ensinar sem telefone e sem endereço, metade desta aula deixaria de ser necessária para ela. Seria a melhor notícia possível.

## Leve isto com você
- O piso não depende do tamanho; a quantidade de reuniões, sim.
- Quem não confere precisa fechar.
- Uma lista curta vale porque quase ninguém sabe dar pesos.
- Todo acesso nasce com data para acabar.
- Um prazo de resposta curto protege a regra dos atalhos.
- O dado mais seguro é o que você deixou de guardar.
