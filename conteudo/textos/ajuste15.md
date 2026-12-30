# ideia
## A pergunta que falta no quadro de Breno: qual foi o motivo original?
Breno trouxe seis práticas e a frase "é o que um banco grande faz". Téo somou horas. Jandira olhou o nível da equipe. Wilma abriu a norma. Os três consertaram o plano, e ninguém fez a pergunta que explicaria o plano inteiro: **por que o banco grande faz assim?**

Um comitê de arquitetura nasce quando trinta equipes tomam decisões que se atravessam e ninguém enxerga o conjunto. A regra testada na esteira nasce quando cem pessoas mudam o mesmo código e não cabem em uma sala. Tire a causa, e sobra um costume. As cinco pessoas da Ipê já estão na mesma sala. O comitê resolveria um problema que elas não têm.

Três aulas irmãs cuidam de partes desta conversa. [aula:ajuste14] trata do núcleo que não se negocia em um sistema distribuído. [aula:ajuste17] pergunta o que cada prática supõe. [aula:ajuste18] mostra até onde girar cada botão quando o assunto é gestão. Esta fica com o que é próprio da arquitetura de soluções: documentos, desenhos, verificações e controles que existem para **proteger decisões**. E fica com um caso que as outras deixaram de lado, o da casa pequena que recebe uma exigência de casa grande.

::: definicao Função, forma e prova de uma prática de arquitetura
A **função** é o dano que a prática evita ou a pergunta que ela responde. A **forma** é o jeito de fazer: comitê, planilha, esteira, conversa. A **prova** é o que uma pessoa de fora consegue conferir depois.

Adaptar é trocar a forma, mantendo a função e deixando alguma prova. Se a função sumiu, houve abandono. Se a prova sumiu, ninguém sabe dizer qual das duas coisas aconteceu.
:::

Aplique ao que a Ipê decidiu. A revisão de acessos tem a função de tirar permissões que sobraram. A forma pode ser uma ferramenta que cruza sistemas ou uma planilha lida em voz alta uma vez por mês. A prova é a lista do que foi retirado, com data e nome. Uma planilha assinada em que **nada nunca é retirado** mantém a forma e a prova, e talvez tenha perdido a função. O teste é perguntar qual foi a última permissão que saiu.

## O direito já tem três perguntas para medir excesso
"Isto é demais para nós" é uma frase que aparece em toda reunião sobre controle. Ela costuma ser dita como sentimento. O direito público precisou transformá-la em método, porque juízes julgam todos os dias se uma medida do Estado foi longe demais.

A lei brasileira do processo administrativo manda haver adequação entre meios e fins, e proíbe impor obrigação em medida superior à estritamente necessária ao interesse público [@lei9784, art. 2º, parágrafo único, VI]. A teoria que está por trás tem três exames, feitos em ordem: a medida é **adequada**, isto é, ajuda a alcançar o fim? É **necessária**, isto é, não há outra que alcance o mesmo fim com menos peso? E, pesando tudo, o ganho justifica a restrição? [@rosa2024, p. 82].

Maria Fernanda Rosa e Rafael Simioni leram como os tribunais usam essas palavras no Brasil e fizeram uma crítica que serve às nossas reuniões. Muitas vezes, dizem eles, "proporcional" aparece como ficha retórica: enfeita uma decisão que já estava tomada, sem que os exames sejam feitos [@rosa2024, p. 78]. Quantas vezes você ouviu "vamos ser proporcionais" seguido da opção mais barata?

Traga os três exames para a mesa, um de cada vez.

| Exame | A pergunta para uma prática | O comitê na Ipê | A revisão de acessos na Ipê |
|---|---|---|---|
| Adequação | Ela ataca o dano que nos preocupa? | Não. O dano seria equipes que não se falam | Sim. Permissão esquecida é porta aberta |
| Necessidade | Existe forma mais leve com o mesmo efeito? | A conversa de corredor já faz | Uma planilha mensal pode fazer o que a ferramenta faria |
| Peso final | O ganho vale o que ela tira? | 16 das 20 horas | 4 horas por uma das portas mais usadas |

A ordem importa. Quem começa pelo peso final discute preço de coisa inútil. Quem para na adequação compra a versão mais cara de uma coisa útil. **A segunda pergunta é a que quase ninguém faz**, e é nela que mora a adaptação.

O uso que esta aula dá aos exames é uma analogia. Eles foram feitos para o Estado limitar direitos, e não para uma cooperativa escolher ferramenta. A estrutura viaja; a autoridade jurídica, não.

## O excesso tem um irmão, e ele não aparece na reunião
A mesma tradição jurídica tem uma ideia pouco lembrada: ao lado da proibição do excesso existe a proibição da **proteção deficiente** [@rosa2024, p. 82]. Fazer de menos também viola o dever.

Repare como isso muda a conversa. Na Ipê, todo mundo sabia reclamar de excesso. Havia uma soma de horas, 38, contra um teto, 20. A deficiência não tinha soma. O plano de Jandira, com o ADR e o desenho, parecia prudente porque o que faltava não ocupava espaço no quadro. Só apareceu quando alguém leu outro documento.

Uma consequência prática: toda proposta de reduzir uma prática leva duas linhas, e não uma. *O que deixamos de gastar.* *O que deixa de estar protegido, e quem perde se der errado.* Se a segunda linha estiver em branco, o texto ainda não está pronto.

## Engenharias de alto risco graduam o rigor por escrito
Como fazem as áreas em que errar mata? Elas não aplicam tudo a tudo. Graduam, e publicam a régua.

**A área nuclear** chama isso de abordagem graduada. A definição do glossário da agência internacional diz que o rigor dos controles acompanha a chance e as consequências de perder o controle, *na medida do praticável* [@iaea1980, p. 5]. O método tem três passos: dizer qual é a decisão, levantar e ordenar os fatores que pesam nela e integrá-los para decidir quanto recurso pôr [@iaea1980, p. 6]. A introdução admite um incômodo: em missões de revisão, a maior parte dos países recebeu recomendação ou sugestão sobre o assunto, e há países que relatam dificuldade em graduar de forma sistemática e documentada [@iaea1980, p. 1]. Se quem fiscaliza reatores tropeça nisso, a Ipê não precisa se envergonhar.

**A agência espacial dos Estados Unidos** publica a régua para software. São seis classes. Na A está o que mantém gente viva no espaço. Na F, sistemas de gestão. Uma tabela diz quais exigências valem para cada uma [@nasa7150, p. 55 e 79]. Contamos as marcas dessa tabela, uma a uma.

```svg alt="Seis barras: classes A e B com 100 exigências, C com 92, D com 64, E com 12 e F com 65" legenda="Conte da esquerda para a direita. A classe vem do uso do programa, e não do tamanho nem da experiência da equipe. Contagem desta aula sobre a matriz da norma."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">exigências por classe de software</text><path d="M20 200H380" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><rect x="30" y="60" width="40" height="140" rx="4" fill="#6aaeff" /><text x="50" y="52" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">100</text><text x="50" y="220" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><rect x="90" y="60" width="40" height="140" rx="4" fill="#6aaeff" /><text x="110" y="52" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">100</text><text x="110" y="220" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">B</text><rect x="150" y="71.2" width="40" height="128.8" rx="4" fill="#6aaeff" /><text x="170" y="63.2" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">92</text><text x="170" y="220" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">C</text><rect x="210" y="110.4" width="40" height="89.6" rx="4" fill="#6aaeff" /><text x="230" y="102.4" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">64</text><text x="230" y="220" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">D</text><rect x="270" y="183.2" width="40" height="16.8" rx="4" fill="#34d399" /><text x="290" y="175.2" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">12</text><text x="290" y="220" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">E</text><rect x="330" y="109" width="40" height="91" rx="4" fill="#f472b6" /><text x="350" y="101" font-size="16" fill="#f472b6" text-anchor="middle" font-weight="700">65</text><text x="350" y="220" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">F</text><text x="150" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">engenharia: de tripulado a exploratório</text><text x="350" y="242" font-size="15" fill="#f472b6" text-anchor="middle">gestão</text><text x="200" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">a norma tem 100; cada classe recebe uma parte</text></svg>
```

A classe E, de software exploratório, recebe 12 das 100 exigências. Entre as que caem está a de registrar a arquitetura do programa: ela vale para as classes A, B e C, e não para D, E nem F. **A organização que manda foguete para o espaço dispensa a si mesma de documentar arquitetura quando o programa é um experimento.** Quem diz "a agência espacial exige" sem dizer a classe está contando metade da regra.

Três detalhes dessa norma valem mais que a tabela, e voltam na parte "Linha a linha". A classe sai do **uso** do programa e de quem depende dele; a norma soma ainda criticidade, complexidade e investimento. O tamanho e a experiência do time não entram. Quando mais de uma classe parece servir, vale a mais alta. E nenhuma redução acontece em silêncio: o pedido leva o motivo, a avaliação de risco e a assinatura de quem responde pela área.

## A tradição rival: existe um ponto certo, e ele é um número
Nem todos aceitam que "depende" seja a resposta. Uma linha da engenharia de sistemas procurou o ponto ótimo. Eric Honour levantou 48 programas de 16 organizações e comparou o esforço de engenharia de sistemas, que inclui arquitetura e coordenação técnica, com o estouro de custo e prazo. A apresentação do estudo aponta um alvo: cerca de **14,4%** do custo do programa [@honour2013, lâminas 5, 8 e 11].

É um número tentador para levar à diretoria. Antes, leia o resto da mesma apresentação. Quase todas as atividades se associaram a melhor controle de custo e prazo. Com a qualidade técnica do sistema entregue, o resumo diz que **nenhuma** se associou [@honour2013, lâminas 6 e 12]. O detalhe é um pouco menos seco: a relação do esforço total com a qualidade fica no limite do acaso, e só a experiência de quem lidera e a compreensão dos requisitos mostram ligação leve [@honour2013, lâminas 15 e 22]. Programas que faziam mais engenharia terminavam mais perto do combinado, sem sinal claro de um produto melhor. O próprio autor lembra que correlação não mostra causa [@honour2013, lâmina 21].

Os programas da amostra tinham mediana de 14,4 milhões de dólares; o valor igual ao do percentual é coincidência. A Ipê gasta 20 horas por mês. Levar os 14,4% para lá é copiar com casas decimais. [aula:arqagil] apresenta uma teoria oposta, construída com 36 organizações, em que forças do contexto decidem quanto desenhar antes, e discute o estudo de custo por tamanho que deu origem a essa busca.

O que sobra do número é uma pergunta boa: **mais arquitetura melhora o quê, exatamente?** Se a resposta for "prazo e custo", meça prazo e custo. Se for "o sistema fica melhor", o estudo não dá apoio, e você precisa de outra prova.

# imagine
As três cozinhas acertam no principal. O papel cresce com quem depende dele: quem come, quem se reveza, quem fiscaliza. O registro de lote da fábrica existe para o dia em que uma criança passa mal e alguém precisa achar as outras quatrocentas fatias.

A imagem engana em três pontos.

**A cozinha de casa não tem fiscal, e a Ipê tem.** Ela é pequena e guarda dinheiro alheio. Seria preciso imaginar uma cozinha de casa que vende para a escola: o fogão é de casa, e a folha de lote é obrigatória. É o caso mais desconfortável dos três, e o mais comum no Brasil.

**O tamanho não muda sozinho no desenho.** Na vida, a cozinha de casa aceita uma encomenda grande numa terça-feira, e ninguém avisa a geladeira. A receita presa com ímã continua ali, atendendo quarenta pessoas. O papel deveria ter mudado no dia da encomenda, e não no dia da intoxicação.

**A história esconde quem escreve as folhas.** Na fábrica há alguém pago para isso. Em casa, a mesma pessoa cozinha, limpa e anota, às onze da noite. Quando se diz "é uma planilha pequena", vale perguntar em que hora de quem.

# preveja
## Quanto pesa a mesma exigência em uma casa pequena?
As duas exigidas somam 8 horas por mês. Na Ipê, com 20, elas tomam 40%. Pense em uma instituição com 400 horas por mês de arquitetura e o mesmo conjunto de exigências. Que parte do tempo iria para elas? Escreva antes de olhar.

```svg alt="Três barras: 8 horas são 40% de 20, 10% de 80 e 2% de 400" legenda="A faixa escura é todo o tempo que a casa tem para arquitetura. A parte colorida é o que a norma já ocupou. Números inventados."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">as mesmas 8 horas de exigência</text><text x="14" y="60" font-size="15" fill="#e6edf3" text-anchor="start">casa com 20 horas por mês</text><rect x="14" y="66" width="300" height="26" rx="4" fill="#24303f" /><rect x="14" y="66" width="120" height="26" rx="4" fill="#fb8b8b" /><text x="326" y="85" font-size="17" fill="#fb8b8b" text-anchor="start" font-weight="700">40%</text><text x="14" y="122" font-size="15" fill="#e6edf3" text-anchor="start">casa com 80 horas por mês</text><rect x="14" y="128" width="300" height="26" rx="4" fill="#24303f" /><rect x="14" y="128" width="30" height="26" rx="4" fill="#facc15" /><text x="326" y="147" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">10%</text><text x="14" y="184" font-size="15" fill="#e6edf3" text-anchor="start">casa com 400 horas por mês</text><rect x="14" y="190" width="300" height="26" rx="4" fill="#24303f" /><rect x="14" y="190" width="6" height="26" rx="4" fill="#34d399" /><text x="326" y="209" font-size="17" fill="#34d399" text-anchor="start" font-weight="700">2%</text><text x="200" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">o trabalho é igual, e o peso não</text></svg>
```

A resposta depende de uma suposição escondida: que o trabalho não cresça com o tamanho. Ela nunca é verdadeira por inteiro. Revisar os acessos de 5 pessoas leva menos que revisar os de 500. Aprender a revisar, escrever o procedimento e preparar o relatório leva quase o mesmo.

Alguém mediu? Thomas Siems usou dez anos de um questionário anual com bancos comunitários dos Estados Unidos, de 2015 a 2024, respondido por cerca de 10% deles em cada ano. No quarto de bancos com menos ativos, entre 11,0% e 15,5% do gasto com pessoal ia para cumprir normas. No quarto maior, entre 5,6% e 9,6%. Em processamento de dados, de 16,5% a 22,4% contra 10,1% a 14,0%. A diferença apareceu em quatro das cinco categorias; em despesas jurídicas, não [@siems2025, p. 11 e 13 e resumo].

Leia com dois cuidados. Os bancos estimaram o próprio gasto, e quem se queixa de uma regra tem motivo para arredondar para cima. E o trabalho saiu de uma associação de supervisores estaduais, que defende regulação sob medida. O sentido do resultado é plausível, porque vem de uma conta de divisão. O tamanho exato merece reserva.

Para Jandira, a leitura é esta: a sensação de que "a norma pesa mais em nós" **não é desculpa, é aritmética**. A aritmética, porém, não responde à norma. Ela diz onde procurar alívio: em dividir com outras casas a parte do trabalho que não depende do tamanho.

## "Os pequenos vão adotar quando houver um modelo para pequenos"
Outra previsão comum. Carlos Rombaldo Junior, Ingolf Becker e Shane Johnson reuniram 132 estudos sobre segurança em pequenas e médias empresas, publicados entre 2017 e 2024. Cerca de um quarto deles tocava na falta de soluções sob medida, e todos esses concordavam que as existentes não servem. Só três tentaram descrever o que existe. **Nenhum explicou por que** o que existe não atende [@junior2026, p. 10].

É um consenso sem investigação. A mesma revisão aponta outra raiz: o conhecimento limitado de segurança estaria por trás da falta de percepção do risco e da falta de dinheiro para ele [@junior2026, resumo]. Se isso estiver certo, um modelo mais fino, entregue a quem não sabe para que serve, vira a mesma gaveta com menos folhas.

Teste em casa. Antes de pedir "uma versão para o nosso tamanho", explique a função da prática em uma frase, sem consultar. Se não sair, o que falta não é tamanho.

## "Depois a gente documenta"
A terceira previsão é a de quem tem pressa. Renata Souza, Orges Cico e Ivan Machado ouviram 140 pessoas que desenvolvem software em startups brasileiras. No início e na fase de validação, as práticas eram escolhidas caso a caso, com o que o time já conhecia. Quando a empresa passava a crescer, vinha o reconhecimento: teria valido adotar práticas melhores **antes** [@souza2021, resumo].

Carmine Giardino e colegas viram o mesmo movimento por dentro, com entrevistas em 13 startups. Uma delas explicou a falta de documentos com um argumento honesto: seria preciso atualizá-los a cada mudança, e não há tempo. A dívida cobrava depois, na hora de crescer [@giardino2016, p. 10 da versão aberta].

Os dois estudos descrevem quem sobreviveu até ser entrevistado. Uma empresa que documentou tudo e fechou por falta de clientes não está em nenhum dos dois. Por isso a conclusão desta aula é estreita: **não documente mais; documente o que será caro redescobrir**. Em cinco pessoas, isso cabe em uma página por decisão, e é por esse motivo que o ADR entrou no plano na maturidade 1.

# rodar
## Três meses seguidos: quanto a Ipê vai esperar?
A regra combinada para subir de nível pede três meses completos **seguidos**, e não três meses somados. A parte curta mostrou um semestre. Falta saber o que a regra faz em muitos semestres. Suponha que cada mês saia completo com a mesma chance, sem que um mês influencie o outro. São duas simplificações, e voltaremos a elas.

```python rodar
def espera(p, k):
    """meses, em média, até k meses completos seguidos"""
    return (1 - p**k) / (p**k * (1 - p))


def sobe_ate(meses, p, k=3):
    """chance de já ter k seguidos depois de tantos meses"""
    estado = [1.0] + [0.0] * k
    for _ in range(meses):
        novo = [0.0] * k + [estado[k]]
        for seguidos in range(k):
            novo[0] += estado[seguidos] * (1 - p)
            novo[seguidos + 1] += estado[seguidos] * p
        estado = novo
    return estado[k]


print("mês completo   espera   sobe em 6   sobe em 12")
for p in (0.50, 0.72, 0.80, 0.90, 0.95):
    linha = f"{p:12.0%} {espera(p, 3):8.1f}"
    print(linha, f"{sobe_ate(6, p):10.0%} {sobe_ate(12, p):11.0%}")
```

A linha de 72% merece atenção. Ela é o que se obtém se a revisão de acessos sai em 90% dos meses, o ADR sai em 80% e um não depende do outro: $0{,}9 \times 0{,}8 = 0{,}72$. Dois hábitos bons, cada um olhado sozinho, dão um conjunto que espera **seis meses** em média. A regra parece pedir três e pede seis.

Leia agora a primeira linha pelo outro lado. Uma equipe que falha metade dos meses tem 31% de chance de cumprir a regra dentro de um semestre, e 58% dentro de um ano. A regra não é um detector de maturidade. É um filtro com furos conhecidos. Se subir de nível custar caro, peça mais do que três. Se custar pouco e puder voltar atrás, três servem.

```svg alt="Cinco barras: com 50% de chance, 14 meses; 72%, 6; 80%, 4,8; 90%, 3,7; 95%, 3,3" legenda="A regra é a mesma em todas as barras. Quem falha metade dos meses espera, em média, mais de um ano. As médias escondem a sorte: alguns sobem logo."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">meses, em média, até três seguidos</text><path d="M20 200H380" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><rect x="30" y="60" width="46" height="140" rx="4" fill="#fb8b8b" /><text x="53" y="52" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">14</text><text x="53" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">50%</text><rect x="102" y="140" width="46" height="60" rx="4" fill="#facc15" /><text x="125" y="132" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">6</text><text x="125" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">72%</text><rect x="174" y="152.3" width="46" height="47.7" rx="4" fill="#6aaeff" /><text x="197" y="144.3" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">4,8</text><text x="197" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">80%</text><rect x="246" y="162.8" width="46" height="37.2" rx="4" fill="#6aaeff" /><text x="269" y="154.8" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">3,7</text><text x="269" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">90%</text><rect x="318" y="166.7" width="46" height="33.3" rx="4" fill="#6aaeff" /><text x="341" y="158.7" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">3,3</text><text x="341" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">95%</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">chance de o mês sair completo</text><text x="200" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">o hábito fraco espera quatro vezes mais</text></svg>
```

A regra tem uma virtude que a conta não mostra. Ela transforma "acho que estamos prontos" em um quadro que qualquer pessoa pode ler. Téo não perdeu uma discussão em março. Perdeu uma contagem.

::: experimento Meça o seu mês completo
Escolha dois hábitos que a sua equipe diz ter. Olhe os últimos doze meses e marque, em cada um, se os **dois** aconteceram. Divida o número de meses completos por doze e procure a linha mais próxima na tabela. A maior parte das pessoas espera 90% e encontra perto da metade; é um palpite desta aula, e por isso vale medir.
:::

## Cinco pessoas conseguem separar funções?
Separar funções é impedir que a mesma pessoa peça, aprove e execute. Em um banco grande, isso vira três departamentos. Em cinco pessoas, a resposta comum é "não dá, somos poucos". Dá? O programa procura a menor equipe que aguenta ausências, com a regra posta de dois jeitos.

```python rodar
from itertools import combinations


def cobre(pessoas, tarefas, faltam, fixa):
    """fixa: cada pessoa só pode ter uma tarefa, sempre a mesma.
    solta: qualquer pessoa faz qualquer uma, uma por pedido."""
    equipe = [n % tarefas for n in range(pessoas)]
    for ausentes in combinations(range(pessoas), faltam):
        presentes = [n for n in range(pessoas) if n not in ausentes]
        if fixa:
            ok = len({equipe[n] for n in presentes}) == tarefas
        else:
            ok = len(presentes) >= tarefas
        if not ok:
            return False
    return True


print("três tarefas que brigam: menor equipe")
print("ausências   tarefa fixa   tarefa por pedido")
for faltam in (0, 1, 2):
    menor = {}
    for fixa in (True, False):
        n = 3
        while not cobre(n, 3, faltam, fixa):
            n += 1
        menor[fixa] = n
    print(f"{faltam:9} {menor[True]:13} {menor[False]:19}")
```

Com tarefa fixa, cada pessoa pertence a uma das três funções, sempre a mesma. Para que ninguém seja insubstituível, são precisas **seis** pessoas. A Ipê tem cinco: alguma função fica sem reserva, e um dia de férias obriga a furar a regra.

Com tarefa por pedido, qualquer pessoa pode fazer qualquer função, desde que não faça duas **no mesmo pedido**. Agora quatro pessoas aguentam uma ausência, e cinco aguentam **duas**. Nada foi afrouxado. A regra continua dizendo que ninguém aprova o que pediu. Ela saiu do organograma e foi para o pedido.

```svg alt="Em cima, duas pessoas por tarefa em duas tarefas e uma só na terceira, com um lugar vazio; embaixo, três pessoas em ação e duas de reserva" legenda="Cada cor é uma tarefa: pedir, aprovar, executar. As pessoas são as mesmas cinco nos dois desenhos. O que muda é onde a regra foi posta."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">cinco pessoas, três tarefas que brigam</text><text x="14" y="58" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Cada pessoa tem uma tarefa fixa</text><g opacity="1"><circle cx="40" cy="84" r="9" fill="#6aaeff"/><path d="M26 114q0 -18 14 -18t14 18z" fill="#6aaeff"/></g><g opacity="1"><circle cx="96" cy="84" r="9" fill="#6aaeff"/><path d="M82 114q0 -18 14 -18t14 18z" fill="#6aaeff"/></g><g opacity="1"><circle cx="152" cy="84" r="9" fill="#facc15"/><path d="M138 114q0 -18 14 -18t14 18z" fill="#facc15"/></g><g opacity="1"><circle cx="208" cy="84" r="9" fill="#facc15"/><path d="M194 114q0 -18 14 -18t14 18z" fill="#facc15"/></g><g opacity="1"><circle cx="264" cy="84" r="9" fill="#f472b6"/><path d="M250 114q0 -18 14 -18t14 18z" fill="#f472b6"/></g><circle cx="320" cy="84" r="9" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/><path d="M306 114q0 -18 14 -18t14 18z" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/><text x="14" y="142" font-size="15" fill="#fb8b8b" text-anchor="start">falta uma: sem reserva para a terceira tarefa</text><path d="M14 158H386" fill="none" stroke="#334155" stroke-width="2" stroke-linecap="round" /><text x="14" y="184" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">A tarefa muda a cada pedido</text><g opacity="1"><circle cx="40" cy="210" r="9" fill="#6aaeff"/><path d="M26 240q0 -18 14 -18t14 18z" fill="#6aaeff"/></g><g opacity="1"><circle cx="96" cy="210" r="9" fill="#facc15"/><path d="M82 240q0 -18 14 -18t14 18z" fill="#facc15"/></g><g opacity="1"><circle cx="152" cy="210" r="9" fill="#f472b6"/><path d="M138 240q0 -18 14 -18t14 18z" fill="#f472b6"/></g><g opacity="0.55"><circle cx="208" cy="210" r="9" fill="#a9b7c6"/><path d="M194 240q0 -18 14 -18t14 18z" fill="#a9b7c6"/></g><g opacity="0.55"><circle cx="264" cy="210" r="9" fill="#a9b7c6"/><path d="M250 240q0 -18 14 -18t14 18z" fill="#a9b7c6"/></g><text x="14" y="268" font-size="15" fill="#34d399" text-anchor="start">três agem, e sobram duas de reserva</text></svg>
```

É o melhor exemplo de adaptação que esta aula conhece. Mesma função, mesma força, outra forma. O preço também é claro. O sistema precisa lembrar quem fez o quê em cada pedido e recusar a repetição. Cinco pessoas precisam aprender três trabalhos. E um grupo de três que combine fraudar consegue, nas duas formas.

::: limite O que o programa não vê
Que duas pessoas da equipe são casadas, ou que uma é chefe da outra e "aprovar" quer dizer obedecer. Que o acesso de emergência, usado às três da manhã, costuma pular as três funções. Separar tarefas protege contra o erro de uma pessoa e contra a tentação de uma pessoa. Contra um grupo, é preciso outra coisa.
:::

## O plano da Ipê, refeito com as três perguntas
Volte ao quadro de seis linhas e acrescente a coluna que faltava, a da forma mais leve com o mesmo efeito.

| Prática | Função | Forma leve na Ipê | Prova que fica |
|---|---|---|---|
| ADR | Não rediscutir em seis meses | Uma página, escrita na própria reunião | O arquivo, com data e gatilho |
| Desenho de contexto | Saber quem é atingido quando algo muda | Um desenho, revisto quando entra fornecedor | A data da última conferência |
| Revisão de acessos | Tirar o que sobrou | Planilha lida em voz alta | A lista do que saiu |
| Teste de intrusão | Ouvir de quem não nos conhece onde estamos abertos | Contratado, com escopo no que é nosso | Relatório e plano de correção |
| Regra na esteira | Pegar o erro antes do ar | Uma pergunta fixa na revisão de cada mudança | A resposta, escrita ao lado da mudança |
| Comitê | Enxergar o conjunto | Os últimos dez minutos da reunião de segunda | Os ADRs abertos ali |

As duas últimas linhas tinham sido recusadas, e voltaram custando minutos. A Ipê não precisava do comitê. Precisava da **função** do comitê, e ela cabia em dez minutos. A regra na esteira continua adiada como automação e passa a existir como pergunta. Uma pergunta falha mais que um teste, porque depende de memória. Também encontra coisas que o teste não encontraria, e ensina a equipe a escrevê-lo quando a hora chegar.

## O semestre da Ipê, depois da reunião
Um plano só mostra o que vale quando encontra um mês ruim. Eis o que aconteceu com o da Ipê, em um semestre inventado.

**Janeiro.** A primeira revisão de acessos leva sete horas, e não quatro. Três foram gastas descobrindo quantos sistemas a cooperativa tem. Eram onze; a equipe apostava em sete. O desenho de contexto, feito na mesma semana, ganha quatro caixas. As duas práticas, que pareciam separadas, alimentaram uma à outra.

**Março.** O relatório do teste de intrusão chega com 23 achados. Só dois são graves, e um deles está em um sistema que não aparecia na lista de janeiro. Téo passa as quatro horas do mês lendo com a empresa contratada, e não acompanhando.

**Abril.** Uma pessoa sai de licença por três semanas. O plano tinha 14 horas de 20, e agora existem 16. Ele continua cabendo. Com as 24 horas que Breno queria somar ao plano, a revisão de abril não teria acontecido. **A folga era a parte do plano que ninguém tinha defendido.**

**Maio.** Terceiro mês completo. A Ipê pode subir, e Jandira pergunta para quê. É a melhor pergunta do semestre. Subir quer dizer transformar uma pergunta em teste automático, e a candidata já existe: a pergunta "este dado sai da nossa rede?" pegou o mesmo erro três vezes. Eles automatizam **essa** regra, e não as dez do modelo de Breno.

**Junho.** A revisão falha. Ninguém a derrubou: a pessoa que a fazia estava migrando um fornecedor. A Ipê combina com a cooperativa vizinha a troca de revisores nos meses de pico. O conserto não foi "ter mais disciplina". Foi não depender de um nome.

Repare em quantas decisões vieram de números que o plano não tinha: onze sistemas, 23 achados, três repetições. Um plano pequeno, em andamento, produz a informação que o plano grande fingia ter.

# linhas
## A norma lida com régua na mão: o que ela deixa ajustar
Wilma leu dois artigos em voz alta. Vale ler o resto com três canetas, uma para cada tipo de frase. A leitura é da Resolução CMN 4.893 com a redação que vale desde a mudança de dezembro de 2025, feita em 29 de dezembro de 2026. Confirme com o jurídico se ela alcança você e o que mudou desde então.

| O que a norma diz | Que tipo de frase é | O que a Ipê ajusta |
|---|---|---|
| A política deve ser compatível com porte, perfil de risco, modelo de negócio e sensibilidade dos dados (art. 2º, § 1º) | **Graduada** | O tamanho e o detalhe do documento |
| Um sistema cooperativo de crédito pode ter uma política única (art. 2º, § 2º, II) | **Compartilhável** | Quem escreve e mantém |
| Os controles incluem, no mínimo, catorze itens, da autenticação à inteligência no ambiente cibernético (art. 3º, § 2º) | **Piso** | A forma de cada um, e não a lista |
| A revisão das permissões é periódica e tempestiva, em especial para pessoal terceirizado (art. 3º, § 9º, II) | **Piso sem número** | O intervalo, com motivo escrito |
| O teste de intrusão é feito ao menos uma vez por ano (art. 22-A, I) | **Piso com número** | Nada no prazo; o escopo, sim |
| Ele é feito com independência, por pessoa ou empresa contratada para isso (art. 22-A, II) | **Piso com condição** | Quem contratar |
| Quem contrata nuvem ou processamento de dados relevante continua responsável pelo serviço (art. 14) | **Intransferível** | Nada |
| Política e plano são revisados ao menos uma vez por ano (art. 10) | **Piso com número** | Nada no prazo |

Todas as linhas vêm do mesmo texto [@cmn4893]. O exercício vale mais que o resultado. Uma pessoa apressada lê a norma e devolve "temos de fazer tudo isso". Lida com as três canetas, ela tem uma linha que se gradua, uma que se divide e várias que não se mexem. **O alívio da Ipê está na segunda linha**, e ninguém na reunião a tinha visto.

A folha da parte curta também era um recorte. A mesma norma pede plano de resposta a incidentes (art. 6º), diretor responsável (art. 7º), relatório anual (art. 8º) e resumo público da política (art. 5º). Seis linhas em um quadro nunca são "tudo o que a norma pede", e o quadro precisa dizer isso.

## Dividir o que não depende do tamanho
A política única para o sistema cooperativo não é um favor informal. Quem usa essa opção precisa formalizá-la em reunião do conselho de administração ou, se não houver, da diretoria (art. 2º, § 3º). A ata fica à disposição do Banco Central por cinco anos (art. 23, II) [@cmn4893]. O caminho mais leve também deixa prova.

A regra de gestão de riscos tem uma porta parecida: um sistema cooperativo pode ter estrutura centralizada de gerenciamento, e as instituições do segmento de menor porte seguem uma estrutura simplificada, que deve ser proporcional à dimensão da exposição [@cmn4557, arts. 3º e 4º]. As duas normas dizem o mesmo com palavras diferentes: **o pequeno pode repartir e simplificar, e não pode sumir**.

O que dá para repartir? Separe o trabalho em duas partes. A parte **fixa** é igual para 5 ou para 500 pessoas: ler a norma, escrever a política, montar o roteiro da revisão, escolher quem faz o teste. A parte **própria** cresce com a casa: conferir cada permissão, corrigir cada falha encontrada. Só a primeira fica mais barata ao ser dividida. Se das 8 horas exigidas 5 forem fixas e 3 próprias, dividir a parte fixa por quatro cooperativas leva a conta de 8 para 4,25 horas, mais o tempo de combinar.

Esse tempo de combinar é o limite do truque. Cada casa a mais no grupo traz outra agenda e outra opinião. E há um risco que não aparece na planilha: se as quatro usam o mesmo roteiro e o roteiro esquece uma coisa, **as quatro esquecem**. [aula:cincofitness] prova que uma peça comum põe um piso na chance de todas falharem juntas. Dividir a escrita e manter uma pessoa de cada casa perguntando "isto serve aqui?" custa minutos e quebra parte desse piso.

O estado de Washington, que audita governos locais minúsculos, chegou à mesma ideia por outro caminho. O guia dele, feito para órgãos em que às vezes uma pessoa faz tudo, sugere buscar supervisão independente em alguém eleito ou em uma comunidade vizinha, com quem se possa **trocar** a tarefa de supervisionar [@washington2019]. Você revisa os meus acessos, e eu reviso os seus. Não custa dinheiro, e ninguém revisa a si mesmo.

## Quando a forma original não cabe: o controle que compensa
O catálogo americano de controles, já citado na parte curta, tem uma palavra para a troca de forma: controle **compensatório**. Ele entra no lugar de outro quando o original é tecnicamente inviável, caro demais ou atrapalha a missão, e a proteção continua necessária [@nist80053b, p. 13].

O texto dá um exemplo que parece escrito para a Ipê. Em uma organização pequena, auditoria mais frequente, treinamento por papel ou seleção mais cuidadosa de pessoal podem substituir a separação de funções. E procedimentos bem definidos, com treino e auditoria mais frequente, podem entrar no lugar de um mecanismo automático [@nist80053b, p. 13, nota 33]. O próprio documento reconhece que os pontos de partida dele supõem uma organização com gente dedicada, e que cidades pequenas e pequenos negócios podem não ter [@nist80053b, p. 9, nota 22].

Duas exigências vêm junto. É preciso escrever por que o substituto cumpre a função e por que o original não pôde ser feito. E a nota seguinte fecha a porta do atalho: um controle compensatório não serve para fugir da exigência [@nist80053b, p. 13, nota 34].

O documento vale para o governo dos Estados Unidos. No Brasil, ele empresta o vocabulário e não muda uma vírgula da norma: um controle compensatório bem escrito não autoriza a Ipê a pular o teste anual.

## O que a agência espacial faz quando quer pular uma linha
Volte à tabela das seis classes. A parte que mais ensina está no procedimento de exceção [@nasa7150, seções 2.2.5 a 2.2.8].

1. O pedido traz a razão, a avaliação do risco e as referências que o sustentam.
2. Quem pede avisa o nível de cima **a tempo**, e as áreas que podem ser atingidas precisam concordar.
3. Quem aprova é a autoridade técnica indicada na linha, e não o gerente que ganharia tempo com a dispensa.
4. Se o sistema mudar de uso e passar para uma classe mais alta ou mais baixa, o plano é refeito.

O quarto item é o que mais falta fora dali. Um experimento da classe E que vira ferramenta de operação muda de classe **no dia em que alguém passa a depender dele**. Na Ipê, seria a planilha de simulação que Téo fez em uma tarde e que a gerência passou a usar para aprovar crédito. O arquivo é o mesmo. A classe é outra. Ninguém mandou aviso, porque nada no arquivo mudou.

Traduza os quatro itens para cinco pessoas, e eles cabem em um bilhete: *o que estamos pulando, por quê, quem seria atingido, quem concordou, o que faria a gente voltar atrás*. É um ADR. A casa pequena não precisa de um processo de exceção, porque já tem um.

## A prova dos seis meses
O programa usou uma fórmula para a espera. Ela merece demonstração, porque a intuição erra nela por metade.

::: teorema Espera por uma sequência
Cada mês sai completo com chance $p$, com $0 < p < 1$, e os meses são independentes. O número médio de meses até aparecerem $k$ completos seguidos é
$$ E_k = \frac{1 - p^k}{p^k\,(1 - p)} $$
:::
::: demonstracao
Seja $E_k$ a espera média. Para chegar a $k$ seguidos, é preciso antes chegar a $k-1$, o que leva $E_{k-1}$ meses em média. Então vem mais um mês. Com chance $p$ ele sai completo, e acabou. Com chance $1-p$ ele falha, e a contagem volta ao zero, com mais $E_k$ meses pela frente em média. Logo
$$ E_k = E_{k-1} + 1 + (1-p)\,E_k, \qquad \text{ou seja,} \qquad E_k = \frac{E_{k-1} + 1}{p}. $$
Com $E_0 = 0$, temos $E_1 = 1/p$, $E_2 = 1/p + 1/p^2$ e, repetindo, $E_k = 1/p + 1/p^2 + \dots + 1/p^k$. É uma soma geométrica, e vale $\frac{1}{p^k}\cdot\frac{1-p^k}{1-p}$. A média é finita porque, a cada bloco de $k$ meses, há chance de pelo menos $p^k$ de terminar.
:::

A soma $1/p + 1/p^2 + 1/p^3$ mostra de onde vem o peso. O último mês é o mais caro de todos, porque perdê-lo joga fora os anteriores. Com $p = 0{,}72$: $1{,}39 + 1{,}93 + 2{,}68 = 6{,}0$.

Na vida, meses não são independentes. Quem falhou em julho por causa de férias tem chance maior de falhar em agosto, e quem criou o hábito falha menos a cada mês. O primeiro efeito alonga a espera, e o segundo a encurta. A fórmula dá a ordem de grandeza e avisa que "seguidos" é uma palavra cara.

## A prova das cinco pessoas
::: teorema Separar por cargo ou por pedido
Há $k$ tarefas, e ninguém pode fazer duas delas no mesmo pedido. A equipe precisa funcionar com quaisquer $a$ pessoas ausentes.

**Por cargo:** se cada pessoa só pode ter uma tarefa, sempre a mesma, o menor tamanho é $k(a+1)$.

**Por pedido:** se cada pessoa sabe as $k$ tarefas e pode fazer qualquer uma, uma por pedido, o menor tamanho é $k + a$.
:::
::: demonstracao
*Por cargo.* Se alguma tarefa tiver $a$ pessoas ou menos, elas podem ser justamente as ausentes, e a tarefa fica sem ninguém. Cada tarefa precisa de pelo menos $a+1$ pessoas. Como ninguém pertence a duas tarefas, os grupos não se sobrepõem, e o total é pelo menos $k(a+1)$. Com exatamente $a+1$ em cada tarefa, sempre sobra uma em cada: o número é atingido.

*Por pedido.* Um pedido usa $k$ pessoas diferentes. Com $a$ ausentes, precisam restar $k$, e o total é pelo menos $k+a$. Com $k+a$ pessoas que sabem tudo, restam $k$ em qualquer ausência, e cada uma recebe uma tarefa.
:::

A diferença entre as duas é $a(k-1)$. Sem ausência, não há diferença: por isso a regra por cargo parece igual no papel e quebra em janeiro. Para a Ipê, com três tarefas e uma ausência, são 6 contra 4.

A prova usa uma hipótese forte, a de que **todas** sabem fazer tudo. Se só duas pessoas sabem executar, a equipe para quando as duas faltam, por mais gente que haja. O treino é parte do controle, e não um extra. É também o que [aula:pessoachave] pede por outro motivo.

## O desenho também se adapta: a parada de domingo
Até aqui falamos de papel e verificação. A solução também muda de tamanho, e o maior desconto costuma estar em uma pergunta que ninguém faz: **o sistema pode parar?**

Boa parte do bloco de migração deste nível existe para trocar as peças com tudo no ar: duas versões da mesma tabela, cópia contínua, tráfego-sombra, volta testada a quente. É o que se faz quando parar custa caro. A Ipê tem um sistema interno de propostas que ninguém usa aos domingos. Com quatro horas de parada, a troca vira: avisar, fechar, copiar, conferir, abrir. A volta é o arquivo de sábado.

Passe pelos três exames. A migração sem parada é adequada. Não é necessária, porque a janela alcança o mesmo fim com menos peso. E o que ela tira, semanas de trabalho de cinco pessoas, sairia da revisão de acessos.

O mesmo raciocínio muda de resposta na peça ao lado. O aplicativo que recebe pagamentos de associados não tem domingo. Há metas de disponibilidade em norma para quem participa do arranjo de pagamentos, e [aula:ajuste14] mostra como a faixa acompanha o volume. **Dois sistemas da mesma casa, com as mesmas cinco pessoas, pedem arquiteturas diferentes.** Quem aplica um padrão "da empresa" erra em um dos dois.

Três perguntas trocam muita engenharia por uma conversa.

- *Pode parar? Quando, por quanto tempo, e quem precisa saber?*
- *O dado pode chegar atrasado, se a pessoa vir a hora dele?*
- *Se der errado, dá para refazer à mão? Quantos casos por dia?*

Uma resposta "sim" a qualquer uma delas retira uma peça do desenho. Anote a resposta com data, porque ela vence. O domingo da Ipê acaba no dia em que o aplicativo oferecer propostas às dez da noite.

## Quantos níveis de decisão cabem em cinco pessoas?
A aula [aula:adr] apresenta uma escada de cinco níveis para os registros, modelo original de Sophie Pyxis, autora do curso: operacional, componente, plataforma, estratégico e princípio. Breno a poria inteira no quadro dele. Faça a pergunta das outras práticas: qual é a função? Um nível existe para mudar **quem assina** ou **o que a página precisa trazer**. Se dois níveis têm as mesmas pessoas e a mesma página, são um só com dois nomes.

Téo conta as decisões do semestre. Os números são inventados.

| Nível | Decisões | Na Ipê, quem assina | O que a página traz |
|---|---|---|---|
| **1 operacional** | 18 | quem fez | uma linha ao lado da mudança |
| **2 componente** | 5 | outra pessoa, que não propôs | uma página |
| **3 plataforma** | 0 | ninguém: há um time só | dorme, até haver um segundo time |
| **4 estratégico** | 3 | Téo e Jandira | custo em 3 anos e dado pessoal, com Wilma lendo |
| **5 princípio** | 0 | a direção, ao aderir à política única | a adesão, registrada em reunião |

São três níveis acordados. O terceiro dorme, porque o vizinho que ele protege não existe. O quinto existe e quase não dá trabalho: a Ipê o divide com as outras cooperativas do sistema.

O ganho está na primeira linha. Se as 26 decisões passassem pela reunião de segunda, cada uma das 18 operacionais esperaria três dias e meio em média, 63 dias somados, para ouvir "pode". O risco está na segunda. Em cinco pessoas, a tentação é assinar a própria ideia. Assinar é mais uma tarefa **do pedido**, como na prova das cinco pessoas: quem propõe não assina, e qualquer uma das outras quatro serve.

**Quando acordar o terceiro?** Quando a decisão de um time surpreender outro pela segunda vez. A Ipê que incorpora a Jatobá, no exercício final, terá treze pessoas e duas casas. Ali o nível 3 volta no primeiro dia.

A pesquisa dá um apoio modesto a escadas curtas. Em uma empresa com quinze times entrevistados, cada time decidia o que era seu, e só o que passava dele subia a um grupo de arquitetura ou a um comitê [@dasanayake2017, p. 5]. São dois degraus, em uma casa bem maior que a Ipê. O estudo descreve o costume e não testa se outro número seria melhor.

::: limite O que uma escada curta esconde
Com menos degraus, uma decisão cara pode descer para não esperar. "É operacional" vira a frase a vigiar. Uma vez por trimestre, leia dez decisões de nível 1 e pergunte quais seriam caras de desfazer. Se aparecer uma, suba-a. Se aparecerem três, a regra do nível não está clara.
:::

## O nível inteiro em uma folha: a menor forma que ainda funciona
Este nível tem quase cem aulas. Ninguém aplica todas. A tabela dá, para cada bloco, a menor forma que mantém a função em uma casa pequena, o sinal de que ela ficou pequena demais e o sinal de que já pode sair. É um julgamento desta aula, feito a partir do que cada uma ensina, e não o resultado de um estudo.

| Prática do nível | Menor forma viva | Aumente quando | Retire quando |
|---|---|---|---|
| Registro de decisão ([aula:adr]) | Uma página por decisão cara de desfazer | Alguém de fora perguntar "por que é assim?" duas vezes | Nunca apague; marque como substituído |
| Não escopo ([aula:naoescopo]) | Três linhas no pedido | O mesmo pedido recusado voltar com outro nome | O projeto terminar |
| Matriz de opções ([aula:tradeoff]) | Dois critérios e a opção recusada | A decisão mudar com um ponto de peso | A escolha for reversível em um dia |
| Contexto em C4 ([aula:c4ctx]) | Um desenho, com pessoas e sistemas vizinhos | Entrar um fornecedor novo | O sistema sair do ar |
| Contêineres ([aula:c4cont]) | Um desenho por sistema que guarda dado | Duas pessoas desenharem versões diferentes de memória | Uma peça só, e todos a conhecem |
| Regra testada ([aula:fitness]) | Uma pergunta fixa na revisão | A pergunta pegar o mesmo erro pela terceira vez | A regra não reprovar nada em um ano e ninguém souber a função |
| Separar em serviços ([aula:micro]) | Não separar; módulos com fronteira | Duas equipes precisarem publicar em ritmos diferentes | As peças só mudarem juntas |
| Malha e gateway ([aula:mesh], [aula:gateway]) | Uma porta de entrada, sem malha | O mesmo código de repetição aparecer em cinco serviços | A porta só repassar |
| Desvio gradual ([aula:strangler]) | Uma jornada, com data para desligar a antiga | A primeira terminar | O legado for desligado |
| Conferência diária na migração | Contar e somar dos dois lados | Uma diferença levar mais de um dia para ser explicada | A migração acabar, e não antes |
| Modelo de ameaças | Quatro perguntas sobre o desenho de contexto | Entrar dado sensível ou acesso de fora | Nunca; muda a frequência |
| Menor privilégio | Planilha mensal do que foi usado | A lista passar de uma hora de leitura | Nunca |
| Tempo real | Dizer à pessoa a hora do dado | Alguém perder dinheiro por ler um número velho | O uso acabar |

A quarta coluna é a que ninguém escreve. Uma prática sem condição de saída só cresce. As três que dizem "nunca" protegem coisas que não acabam: a memória das decisões e a porta de casa.

A terceira coluna tem um padrão. Os sinais não falam de quantidade de pessoas nem de maturidade. Falam de **algo que se repetiu**. Uma pergunta feita duas vezes, um erro pego três vezes, uma diferença que demorou. O tamanho certo aparece no uso.

# quebre
## A coluna sumiu, e o quadro ficou mais convincente
Breno tirou a marca de "exigida" para limpar a página. O estrago não veio de má-fé. Veio de um princípio de boa apresentação aplicado à coluna errada.

O quadro sem a coluna tem uma propriedade perigosa: ele é **coerente**. Cada prática espera a sua vez, a escada é bonita e a nota de rodapé dá uma razão. Quem o recebe na diretoria não tem como notar a falta, porque o que falta não deixa buraco. O quadro feio, com uma marca atrapalhando a ordem, era o que obrigava a perguntar.

O conserto estrutural é pequeno. Separe em duas folhas o que tem naturezas diferentes. Na primeira, as exigências: nome, artigo, forma escolhida, data. Na segunda, as escolhas: função, horas, maturidade. Ninguém consegue "esperar a maturidade" em uma folha em que essa coluna não existe.

## Um caso real: a versão leve que ninguém tinha definido
Nos anos 1990, a agência espacial dos Estados Unidos fez uma grande adaptação. Em vez de poucas missões enormes, muitas menores, com menos dinheiro e menos cerimônia. O lema prometia fazer mais depressa, melhor e mais barato. Em 1999, duas missões a Marte se perderam em menos de três meses.

A primeira perda ficou famosa por uma troca de unidades de medida, que outras aulas do curso contam. O que interessa aqui é o que as comissões acharam ao redor dela.

A equipe independente que avaliou o programa inteiro fez uma busca que parecia burocrática: a definição do lema. **Não encontrou nenhuma estabelecida**, e teve de escrever a sua para poder avaliar [@mpiat2000, p. 11 do PDF]. Durante anos, cada projeto tinha decidido por conta própria o que cortar. A mesma equipe calculou que o projeto das duas missões recebeu pelo menos 30% menos dinheiro do que precisava [@mpiat2000, p. 25 do PDF].

A outra comissão, a do acidente, descreveu o movimento em uma frase que cabe em qualquer empresa: o alcance e a novidade aumentaram ao mesmo tempo que o custo caiu, até o risco passar do aceitável em alguns projetos [@mib2000, p. 11]. E afirmou que os processos já existiam: a maior parte das perdas de missão e dos erros graves vinha de falha de comunicação ou de não segui-los [@mib2000, p. 7-8].

O desfecho surpreende quem espera um elogio à burocracia. A equipe independente **manteve a ideia**. Disse que o modo leve funciona se for bem aplicado, e recomendou continuar com ele [@mpiat2000, p. 9 do PDF]. A norma de software com classes, lida nas seções anteriores, faz o que faltava: diz por escrito o que se pode deixar de fazer, em que tipo de sistema e com a assinatura de quem. Essa ligação entre o caso e a norma é leitura da aula; as comissões não falaram dela.

Traga para cinco pessoas. "Aqui a gente faz a versão enxuta" é uma frase sem conteúdo até alguém escrever **o que a versão enxuta deixou de fora**. Escreva a lista do que não será feito, como ensina [aula:naoescopo]. Se ela assustar quem lê, é porque estava funcionando como segredo.

::: limite O que o caso não prova
São duas missões, julgadas depois da perda, por quem já sabia o final. Outras missões do mesmo modo leve deram certo. O caso não mostra que falta de definição causa acidentes. Mostra que, sem ela, ninguém conseguia dizer se um corte tinha ido longe demais.
:::

## Isentar os pequenos também tem efeito colateral
"Então a lei deveria dispensar quem é pequeno." É uma posição séria, e há dados dos dois lados.

Nos Estados Unidos, uma lei de 2002 passou a exigir que empresas de capital aberto avaliassem os próprios controles internos. As menores ganharam prazo maior, com um corte em 75 milhões de dólares de ações em circulação. O corte criou um experimento por acaso.

::: debate Regra igual para todos ou dispensa para os pequenos?
**A regra pesou.** Peter Iliev comparou empresas logo abaixo e logo acima do corte. A exigência levou a lucros declarados de forma mais conservadora, como se queria. Trouxe também custos reais. No saldo, reduziu o valor de mercado das firmas pequenas [@iliev2010].

**A dispensa também pesou.** Feng Gao, Joanna Wu e Jerold Zimmerman olharam para quem ficou de fora. Algumas empresas passaram a ter motivo para **continuar pequenas**: investiram menos, distribuíram mais dinheiro a acionistas e divulgaram mais notícias ruins que as firmas de comparação [@gao2009].

**Onde isso deixa a Ipê.** Os dois efeitos nascem do mesmo desenho, um degrau. Quem está perto dele paga ou se encolhe. Uma regra que acompanha o porte aos poucos, como a brasileira ao falar em política *compatível*, evita o degrau e cria outro trabalho: alguém precisa argumentar o que é compatível, e escrever. Lemos os resumos dos dois estudos, sobre empresas com ações em bolsa de outro país.
:::

[aula:ajuste18] traz o caso brasileiro de um corte por número de empregados. O padrão geral é que toda régua com degrau vira também um incentivo.

## O controle leve que não controla nada
A planilha mensal é uma boa forma leve. Também é o lugar onde o controle morre sem barulho. Quatro mortes comuns, com o sinal de cada uma.

| Como morre | O sinal | O conserto |
|---|---|---|
| **Todo mês igual.** A lista é assinada e nada sai | Doze meses sem uma retirada | Plante uma permissão de teste e veja se alguém nota |
| **Quem revisa é quem concede.** Na prática, a pessoa aprova a si mesma | O mesmo nome nas duas colunas | Troque de revisor com a casa vizinha |
| **A lista vem errada.** O sistema exporta só usuários ativos no cadastro central | Alguém entra em um sistema que não está na lista | Comece pelos sistemas, e não pelas pessoas |
| **O motivo virou sigla.** "Mantido, conforme política" | Nenhuma frase que outra pessoa entenda | Exija o nome da tarefa que usa a permissão |

O primeiro conserto merece uma palavra. Plantar um erro conhecido é a forma mais barata de testar uma verificação humana, e [aula:antiadr] mostra como estimar o que passou a partir do que foi achado. Faça com aviso prévio de que isso acontece às vezes. Uma armadilha secreta ensina a equipe a desconfiar de você, e não da planilha.

## A linha 14 da planilha é a Jandira
A primeira das quatro mortes tem uma versão que não cabe na tabela. A lista é lida, permissões saem, e há **uma linha que ninguém lê em voz alta**.

Fevereiro, segunda-feira. As cinco pessoas de tecnologia da Ipê e a gerente geral estão em volta da mesa. Nilo, que chegou por último, lê a planilha.

"Linha 12, Rúbia, consulta de contas, usou ontem." Mantida.

"Linha 13, usuário de teste, sem uso desde agosto." Retirada.

"Linha 14, Jandira. Aprova pagamento a fornecedor. Executa pagamento a fornecedor. Último uso, novembro."

Ninguém fala. Jandira está olhando o celular. Téo diz: "Próxima".

### Cinco pessoas que se gostam
Por trás do silêncio há uma história boa. Em novembro, duas pessoas estavam de licença, e a conta de luz do centro de dados venceria naquela tarde. Jandira pediu o acesso, aprovou, executou e salvou o dia. Depois esqueceu. Foi também ela quem defendeu, no conselho, as 20 horas de arquitetura por mês. Téo sabe disso e acha feio corrigir quem o protege.

Nilo viu a pausa. Aprendeu em três segundos uma regra que não está escrita: a planilha vale até a linha 13.

Falta dizer o que a linha permite. Aprovar e executar o mesmo pagamento é o que a separação por pedido proíbe a qualquer uma das cinco. Se a senha de Jandira for roubada, o controle inteiro da Ipê cai por ali. E, no dia em que faltar dinheiro, a primeira pergunta será para ela, que não terá como provar que não foi.

Uma casa pequena revisa a si mesma com gente que almoça junta. Yuyan Guan e colegas olharam para um laço bem mais fraco. Na China, compararam auditorias em que quem auditava tinha estudado na mesma universidade que a direção da empresa auditada. Nesses casos, os pareceres favoráveis eram mais frequentes, sobretudo para empresas em dificuldade, e as contas eram corrigidas para baixo mais vezes depois [@guan2016]. Lemos o resumo. É uma associação, em grandes auditorias de outro país, e não fala de cooperativa. Serve de aviso: **se a mesma faculdade já pesa, a mesma mesa pesa mais**, e ninguém precisa mentir para isso.

### Três jeitos de voltar à linha 14
Nilo poderia ter perguntado na hora. Seria correto e o deixaria sozinho, com a gerente de um lado e o silêncio de quatro colegas do outro.

Téo poderia falar com ela em particular e apagar a permissão à tarde. É gentil, e esconde o conserto. Nilo continuaria achando que a linha 14 é proibida.

O que Téo faz junta as duas coisas. Naquela tarde, vai à sala dela. "Eu pulei a sua linha hoje, e o erro foi meu. Você aprova e executa pagamento desde novembro. Posso pedir uma coisa? Em março, a gente começa por você, e quem lê é você."

Jandira ri, tira o acesso na hora e aceita. Em março, abre a reunião assim: "Linha 1, eu. Tinha uma coisa aqui que não devia, desde novembro. Saiu. Quem é a próxima?". Levou vinte segundos. Nilo riu também.

Falta o mês em que ela não quiser rir. Por isso a Ipê combina com a cooperativa vizinha: a gerente de lá lê as linhas da chefia de cá, e o contrário. São 5 horas por mês no lugar de 4, e o plano passa de 14 para 15 das 20.

**O que se perdeu.** Uma hora de folga, e um pouco de intimidade. Uma pessoa de fora agora sabe quem manda em quê na Ipê, e foi preciso escrever o que ela pode guardar. Téo passou uma tarde ruim antes de bater naquela porta.

::: exercicio Você é Nilo
Você lê a linha da pessoa mais poderosa da sala, e alguém diz "próxima". Escreva o que diz ali, em até três frases. Depois escreva o que faz se ela mesma responder: "Pode deixar essa".
:::
::: solucao
Na sala: "Só para eu preencher direito: ponho mantida ou retirada? Se for mantida, preciso do nome da tarefa que usa". Se ela responder "pode deixar essa": "Certo. Escrevo 'mantida, a pedido, sem tarefa informada', com a data de hoje, e a gente vê de novo em março".

Depois da reunião, uma palavra com quem conduz o rito, e não com os colegas no café.

**Correção, de 0 a 5.** Pergunta pelo campo da planilha, e não pela honestidade (1). Usa a mesma exigência das outras linhas (1). Não discute com a chefia em público (1). Deixa a decisão registrada como foi (1). Leva o assunto a quem pode mudar a ordem da leitura (1).
:::

**Um degrau acima.** Quem é principal não mede a revisão pelo que saiu. Presta atenção em **como foi lida a linha de quem manda**: no mesmo tom, ou em uma pausa. Quem dirige pode encontrar ali uma frase antiga sua. No primeiro ano da Ipê, Jandira disse com carinho: "Entre nós, não precisa dessa formalidade". Foi essa frase que Téo obedeceu quando disse "próxima".

## Contratar tira o trabalho e deixa a responsabilidade
Quem é pequeno compra pronto. É uma boa escolha, e a que mais produz um engano: achar que o risco foi embora com o trabalho.

A revisão sobre pequenas empresas encontrou esse engano em dois estudos sobre nuvem. Eles sugerem que as empresas percebem menos risco por dois motivos: supõem que o provedor cuida do que é delas, e não enxergam os riscos novos de pôr a infraestrutura na casa de outro. A revisão avisa que nenhum trabalho testou essas hipóteses [@junior2026, p. 13]. A mesma página traz o outro lado, com estudos em que a contratação melhorou a disponibilidade e a resposta a incidentes. Os dois podem ser verdade na mesma empresa, no mesmo mês.

Para serviços relevantes de nuvem e de processamento de dados, a norma brasileira resolve a parte da responsabilidade em uma frase. A instituição contratante responde pela confiabilidade, pela integridade, pela disponibilidade, pela segurança e pelo sigilo do serviço contratado. Precisa também ter **competência própria** para gerir o que contratou [@cmn4893, arts. 12, § 4º, e 14]. Ninguém terceiriza a capacidade de entender o relatório.

Para a Ipê, a mesma lógica reescreve as 4 horas do teste de intrusão. A extensão é da aula: esses dois artigos não falam dele. As horas não são para "acompanhar". São para que uma pessoa da casa leia cada achado e consiga dizer o que ele permitiria fazer. Se ninguém consegue, a primeira pergunta à empresa contratada deveria ser: "quanto custa explicar para nós?".

## Uma casa pequena também pode copiar a pequena errada
A cooperativa vizinha tem cinco pessoas, dez anos de estrada e um sistema comprado. A Ipê tem cinco pessoas, um sistema próprio e dois fornecedores novos. O plano da vizinha parece mais confiável que o do banco, porque o tamanho combina. O que decide a arquitetura, porém, é o que cada uma **construiu e expõe**.

O vício tem sinal. A conversa termina na frase "eles são do nosso tamanho". Peça mais três fatos antes de copiar: o que eles fizeram em casa, quem entra de fora e o que perderiam em um dia ruim. Se os três forem parecidos, copie com gratidão. [aula:ajuste14] conta o que a pesquisa encontrou sobre quem imita.

## A escada pode virar uma promessa sobre pessoas
"Somos nível 1" começa como descrição de hábitos. Repetida por seis meses, vira descrição de gente. Téo passa a ouvir que o time "não é maduro", e a frase entra na conversa sobre salário.

A escala desta aula mede uma coisa: quantos meses seguidos dois hábitos aconteceram. Ela não sabe se Téo é bom arquiteto. Não sabe se uma das cinco pessoas cuidou da mãe em junho, o mês em que a revisão falhou. Use o número para decidir o tamanho do próximo passo, e nunca para comparar pessoas nem casas. [aula:medonumero] mostra o que acontece com o registro quando ele começa a julgar quem registra.

## Quando a exigência de um cliente é maior que a da lei
Há um terceiro tipo de casa, que a cozinha não mostrou: a pequena que vende para uma grande. O contrato chega com um anexo de duzentas perguntas e a exigência de comitê, política em quarenta páginas e certificado.

Três saídas honestas, da mais usada à menos.

- **Responder pela função.** "Não temos comitê. As decisões caras são registradas em uma página e revistas por outra pessoa; seguem três exemplos." Muita gente que envia o questionário aceita, porque o que precisava era de uma resposta que resistisse a uma auditoria.
- **Aceitar com data.** "Teremos revisão por terceiros até junho." Vale se o dinheiro do contrato paga o trabalho, e se a data é verdadeira.
- **Recusar.** Um contrato que exige 30 horas por mês de quem tem 20 é um pedido para mentir.

A saída desonesta é escrever a política de quarenta páginas que ninguém seguirá. Ela resolve a venda e cria uma prova contra você no dia do incidente. O bloco de segurança do nível tem uma aula sobre responder a esses questionários ligando cada resposta a uma evidência.

## Quando copiar inteiro é a melhor adaptação
Depois de tantos avisos, o contrário também precisa ser dito. Não adapte criptografia, forma de guardar senha, protocolo de autenticação nem o formato de mensagem de uma rede em que você é participante. Nesses casos, a função depende da forma exata, e uma mudança pequena destrói tudo sem dar sinal.

Não adapte também o que você ainda não entendeu. Uma prática com resultado conhecido, copiada inteira por três meses, ensina mais do que uma versão inventada no primeiro dia. A regra desta aula: **adapte o que você consegue explicar; copie o que ainda não consegue; e recuse o que ninguém explica**.

# agora
## Para a segunda-feira: uma folha com duas caras
Leva uma hora e pede três pessoas: quem faz, quem decide e quem lê a norma ou o contrato.

1. **Dez minutos.** Escreva o teto: horas por mês que existem de verdade, descontadas férias e plantão.
2. **Vinte minutos, primeira cara.** Liste o que é exigido, com artigo ou cláusula. Pinte cada linha: piso, graduada, compartilhável ou intransferível. Ponha a forma escolhida e a data.
3. **Quinze minutos, segunda cara.** Liste as práticas que vocês escolheram ou querem escolher. Para cada uma, a função em uma frase. Quem não conseguir escrever a função risca a prática até conseguir.
4. **Dez minutos.** Some. Se passar do teto, não corte da primeira cara. Procure forma mais leve ou alguém para dividir a parte fixa.
5. **Cinco minutos.** Escreva o que faria aumentar e o que faria retirar cada linha da segunda cara. Marque quem olha de novo, e quando.

Uma folha preenchida por uma pessoa só não serve. O valor está no momento em que alguém diz "eu achava que isso era obrigatório" e outra pessoa responde "e eu achava que não era".

## A conversa que Téo precisa ter com Jandira
Téo quer reduzir uma prática. Compare duas maneiras de dizer.

*Primeira:* "Jandira, somos cinco. Não dá para ficar fazendo relatório de acesso todo mês."

*Segunda:* "Jandira, a revisão de acessos evita que alguém que saiu continue entrando. Hoje levo quatro horas, e duas são só juntando as listas. Proponho revisar por mês os sistemas que mexem com dinheiro e por trimestre os outros. O que fica menos protegido: um acesso esquecido no sistema de avisos pode durar até três meses. Se aparecer um caso desses, volto ao mensal. A norma pede que seja periódica e a tempo, e Wilma leria comigo se três meses se defendem."

A primeira é verdadeira e pede confiança. A segunda pode ser contestada em cada frase. **É isso que a torna boa.** Jandira pode dizer que o sistema de avisos tem o telefone de todo mundo, e a proposta melhora ali mesmo.

## Exercícios
Pessoas, casas e números são fictícios. Responda por escrito antes de abrir a solução.

::: exercicio 1. Básico: função, forma ou prova?
Classifique cada frase: (a) "o comitê se reúne às terças"; (b) "ninguém publica sem que outra pessoa tenha lido"; (c) "a ata com três nomes está na pasta"; (d) "o desenho fica na parede do corredor"; (e) "sabemos quem é atingido se o fornecedor cair".
:::
::: solucao
(a) forma. (b) função, dita como regra; a forma pode ser revisão na ferramenta, por e-mail ou lado a lado. (c) prova. (d) forma, e talvez prova, se tiver data. (e) função: é a pergunta que o desenho de contexto responde.

Repare que (b) e (e) continuam verdadeiras em uma casa de cinco ou de quinhentas pessoas. As outras três mudam. Se você trocou (a) por função, volte à primeira seção: reunir-se às terças não evita dano nenhum.
:::

::: exercicio 2. Básico: com quantas casas dividir?
As duas exigidas custam 8 horas por mês: 5 fixas, que podem ser divididas, e 3 próprias. Cada casa a mais no grupo acrescenta meia hora de combinação para todas. Quantas casas dão o menor custo por casa? Vale a pena ir de três para quatro?
:::
::: solucao
O custo por casa é $c(m) = 5/m + 3 + 0{,}5\,(m-1)$. Com uma casa, 8,00. Com duas, 6,00. Com três, $1{,}67 + 3 + 1 = 5{,}67$. Com quatro, 5,75. Com cinco, 6,00. Três é o melhor número, por muito pouco.

Quase todo o ganho está na **primeira** parceria: duas horas por mês. Da segunda para a terceira são vinte minutos. Uma cooperativa que espera formar um grupo de cinco para começar perde o que já teria com uma vizinha e um café. E a conta não vê o risco comum: com três casas usando o mesmo roteiro, um esquecimento vale por três.
:::

::: exercicio 3. Intermediário: a planilha que mudou de classe
Téo escreveu em uma tarde uma planilha para simular parcelas. A gerência gostou. Oito meses depois, ela decide se um pedido de crédito vai para análise ou é negado na hora. Ninguém mudou uma fórmula. O que mudou, que práticas passam a valer e quem deveria ter percebido?
:::
::: solucao
Mudou o uso, e a classe vem do uso. Antes, um erro irritava Téo. Agora, nega crédito a uma pessoa que não saberá por quê.

O que passa a valer, na menor forma: um ADR dizendo que a planilha decide e o que ela não considera; uma segunda pessoa que saiba lê-la; dez casos conhecidos para conferir a cada mudança; registro de quem foi negado e por qual regra; e um caminho para a pessoa pedir revisão. A lei de proteção de dados tem regras para decisões automatizadas, e Wilma precisa entrar na conversa.

Quem deveria perceber não é uma pessoa. É uma pergunta na reunião de segunda: "alguém começou a depender de algo que era rascunho?". Culpar a gerência ou Téo mantém o buraco aberto para a próxima planilha.
:::

::: exercicio 4. Intermediário: três seguidos ou três em quatro?
Jandira propõe afrouxar a regra: sobe quem tiver três meses completos **em qualquer janela de quatro**. Com $p = 0{,}72$, a espera média cai de 6,0 para 4,6 meses. Com $p = 0{,}50$, a chance de subir em seis meses vai de 31% para 48%. Que regra você defende para (a) deixar de fazer uma conferência manual e (b) começar a escrever ADRs em dois sistemas em vez de um?
:::
::: solucao
As duas regras erram, em direções diferentes. A mais dura faz esperar quem já tem o hábito. A mais frouxa deixa passar quase metade das equipes que falham mês sim, mês não.

(a) Fique com a dura, e talvez peça quatro. Largar uma conferência é difícil de notar quando dá errado, e o dano aparece longe. Vale pagar com espera. (b) Use a frouxa, ou nenhuma. Escrever mais um registro custa uma hora e se desfaz em um dia. Exigir seis meses de prova para isso é proteger a casa de um hábito bom.

A regra certa depende do custo de errar para cada lado. É a mesma lógica de [aula:reversivel], aplicada à própria equipe.
:::

::: exercicio 5. Avançado: nem todo mundo sabe executar
Na Ipê, as cinco pessoas podem pedir, quatro podem aprovar e só duas sabem executar. Ninguém faz duas tarefas no mesmo pedido. (a) A equipe aguenta uma ausência qualquer? (b) E duas? (c) Que treino, e de quantas pessoas, faria aguentar duas? Demonstre.
:::
::: solucao
Chame de P, A e E os grupos que sabem pedir, aprovar e executar, com 5, 4 e 2 pessoas. Dá para atender um pedido quando é possível escolher três pessoas diferentes, uma de cada grupo. O teorema de Hall diz quando isso acontece: todo conjunto de tarefas precisa ter, somando quem sabe alguma delas, pelo menos tantas pessoas quantas são as tarefas.

(a) Sim. Com uma ausência, restam pelo menos 1 em E, 3 em A e 4 em P. Tarefa sozinha: há gente. Duas tarefas: a união tem pelo menos 3 pessoas. As três: 4 pessoas. A condição vale.

(b) Não. Se faltarem as duas de E, ninguém executa.

(c) Duas ausências deixam E com ao menos uma pessoa se E tiver três. Então a menor mudança é treinar **uma** pessoa. Confira o resto: A fica com pelo menos 2, P com 3, a união de A e E com pelo menos 2, e as três juntas com 3. A condição vale.

O teorema desta aula pedia que todos soubessem tudo. O de Hall mostra que uma pessoa a mais em um único ponto já alcança a mesma resistência. Treino bem posto custa menos que treino para todos.
:::

::: exercicio 6. Avançado: quantas planilhas valem uma ferramenta?
Uma permissão indevida surge em um dia qualquer. Uma revisão a cada $T$ dias a encontra com chance $q$; se não encontra, tenta de novo na próxima. (a) Mostre que o tempo médio de exposição é $T\left(\frac{1}{2} + \frac{1-q}{q}\right)$. (b) Compare a planilha mensal com $q = 0{,}7$, a quinzenal com o mesmo $q$ e uma ferramenta semanal com $q = 0{,}95$. (c) A planilha quinzenal compensa a falta da ferramenta?
:::
::: solucao
(a) Do surgimento até a primeira revisão passa, em média, meio intervalo. O número de revisões que falham antes da primeira que encontra tem média $(1-q)/q$, e cada falha custa mais $T$ dias. Some as duas parcelas.

(b) Mensal: $30 \times (0{,}5 + 0{,}429) = 27{,}9$ dias. Quinzenal: $15 \times 0{,}929 = 13{,}9$. Ferramenta: $7 \times (0{,}5 + 0{,}053) = 3{,}9$.

(c) Em parte. Dobrar a frequência corta a exposição pela metade, e dobra o trabalho. Para igualar a ferramenta com $q = 0{,}7$, a planilha teria de ser feita a cada 4,2 dias. Ninguém fará. Um texto honesto diria: "a revisão quinzenal reduz a exposição média de 28 para 14 dias; a ferramenta reduziria para 4; aceitamos a diferença até dezembro, por escrito".

A hipótese frágil é $q$ igual em todas as tentativas. Se a lista exportada esquece um sistema, a permissão naquele sistema tem $q = 0$, e a exposição não tem fim. Conferir a **lista** vale mais que conferir mais vezes.
:::

::: exercicio 7. Avançado: escreva a recusa
Um cliente grande exige "comitê de arquitetura com ata mensal" de uma empresa de nove pessoas. Escreva a resposta em até seis linhas, sem mentir e sem perder o cliente.
:::
::: solucao
Uma resposta possível: "Somos nove pessoas e não temos comitê. O que entendemos que ele garantiria a vocês: que decisões caras sejam revistas por mais de uma pessoa e possam ser consultadas depois. Fazemos isso com um registro de uma página por decisão, revisto por alguém que não a propôs. Seguem os quatro últimos, com nomes de terceiros retirados. Se a auditoria de vocês precisar da palavra 'ata', podemos juntar os registros do mês em um arquivo com data. Há alguma decisão nossa que vocês gostariam de ver antes de ela ser tomada?"

Uma boa resposta tem quatro partes: a verdade sobre a forma, a leitura da função, a prova e uma oferta que custa pouco. A última pergunta é a mais forte, porque troca o papel por participação. Perde pontos quem promete o comitê e quem responde com ironia sobre burocracia.
:::

## Uma questão de qualificação: duas cooperativas viram uma
::: exercicio 8. O plano dos noventa dias
A Ipê vai incorporar a Jatobá, cooperativa fictícia com 8 pessoas em tecnologia. As duas somam 65 horas por mês para arquitetura: 20 da Ipê e 45 da Jatobá. A incorporação é em 90 dias, e os dois sistemas vão conviver por um ano. Fatos na mesa:

1. A Jatobá se diz no nível 3. Tem doze práticas em um manual. No último trimestre, cinco aconteceram.
2. O último teste de intrusão da Jatobá foi feito pela própria equipe. A Ipê contratou o dela.
3. Na revisão de acessos, a Ipê retirou quatro permissões no mês passado. A Jatobá, nenhuma em catorze meses.
4. As duas pertencem ao mesmo sistema cooperativo e dizem usar a política única. Ninguém acha a ata.
5. A Jatobá tem 40 regras na esteira. Em um ano, 31 nunca reprovaram nada, 6 reprovaram e foram sempre dispensadas, 3 reprovaram e geraram conserto.
6. Breno propõe, "agora que somos treze", um comitê de 16 horas e o manual da Jatobá para todos. A soma do plano dele é 92 horas.
7. Duas pessoas da Jatobá pediram para falar em particular.

Escreva o plano, com horas, e diga o que ainda não sabe.
:::
::: solucao
**O que a soma já decide.** 92 horas não cabem em 65. A conversa sobre preferência acabou antes de começar.

**As exigências, primeiro.** Teste de intrusão da Jatobá: o que foi feito pela equipe pode ser útil, e não atende à condição de independência do art. 22-A. Contratar já, 4 horas, mais 4 da Ipê. Revisão de acessos nas duas casas, 4 e 6 horas. A ata da política única: procurar por uma semana e, se não aparecer, levar o assunto ao conselho e formalizar; cerca de 3 horas, uma vez. Subtotal: 21.

**O que a incorporação cria.** Um desenho de contexto comum, com os dois sistemas e quem depende deles, 4 horas. Registros de decisão, 4, agora com o nível 3 acordado, porque há dois times. Conferência diária entre os sistemas durante a convivência, 16. Ela é a prática mais cara e a única que nenhuma das duas tinha. Subtotal: 24.

**As 40 regras.** Manter as 3 que geraram conserto. As 6 sempre dispensadas têm duas explicações: a regra está errada, ou a dispensa está. Olhar os seis últimos casos de cada. As 31 silenciosas podem estar protegendo ou podem estar desligadas; introduzir de propósito um erro em um ambiente de ensaio e ver quais reagem. Três horas por mês.

**Soma:** $21 + 24 + 3 = 48$. Sobram 17 no primeiro mês e 20 nos seguintes, quando a ata sai da conta. A sobra é a reserva para o que a convivência vai trazer.

**O que se recusa, e por quê.** O comitê: treze pessoas em duas cidades talvez precisem da função dele, enxergar o conjunto, e uma reunião semanal de meia hora com os registros abertos cumpre isso por três meses. O manual de doze práticas: cinco são reais. Pergunte quais e por que sobreviveram; elas sabem algo.

**O fato mais importante** pode ser o 7. Duas pessoas que pedem conversa em particular, em uma casa que se diz nível 3 e não retira uma permissão há catorze meses, talvez queiram contar por quê. Ouça antes de escrever o plano, e proteja quem falou.

**O que não se sabe.** Se a Jatobá tem acesso ativo de quem já saiu. O que o teste interno achou e se foi corrigido. Se a regra que alcança a cooperativa muda depois da incorporação. O que as pessoas da Jatobá acham que vão perder.

**Critérios de correção.** (1) Pôs as exigências antes da soma e notou a falta de independência no teste: 2 pontos. (2) Tratou "nível 3" como alegação a conferir, e não como fato: 2. (3) Viu que zero retiradas em catorze meses é sinal de alarme: 1. (4) Incluiu a conferência diária, que ninguém pediu: 2. (5) Separou os três grupos de regras e propôs como testar as silenciosas: 1. (6) Deu destino à função do comitê, em vez de só recusá-lo: 1. (7) Ouviu as duas pessoas antes de fechar o plano: 1. Também se defende adiar a data da incorporação, com a mesma nota, se o texto mostrar o que se ganharia e quem pagaria. Um plano de 65 horas exatas perde um ponto: sem reserva, a primeira surpresa derruba uma exigência.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Escrever a função de uma prática antes de discutir a forma faz equipes pequenas escolherem formas mais leves sem perder proteção?

**Quem.** De 24 a 30 equipes de 3 a 10 pessoas, de cooperativas, clínicas e pequenas empresas de software, sorteadas em dois grupos.

**Desenho.** As equipes recebem a mesma exigência fictícia e o mesmo teto de horas. Um grupo preenche a folha de função, forma e prova. O outro recebe um modelo pronto de prática leve e o adapta. Seis semanas depois, uma pessoa que não sabe o grupo introduz um problema combinado, como uma conta sem dono, com autorização da direção.

**Medida.** Horas gastas, se o problema foi achado e em quantos dias, e se a prática ainda acontecia no fim.

**Ameaças.** Equipe que aceita participar já se importa com o assunto. Seis semanas medem começo, e não hábito. E o problema plantado pode ser mais visível que os verdadeiros.

**O que mudaria a conclusão.** Se o grupo do modelo pronto achar o problema na mesma proporção, a folha desta aula é um passo dispensável, e seria melhor distribuir bons modelos.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Situação |
|---|---|
| Exigência não espera a maturidade | texto da norma lida, para quem ela alcança |
| Um sistema cooperativo pode ter política única, com registro da opção | texto da norma |
| Cumprir norma toma parte maior do gasto em banco menor | medido por dez anos em um país, com números declarados pelos próprios bancos |
| Três meses seguidos demoram bem mais que três meses | provado aqui, com meses independentes |
| Separar por pedido pede menos gente que separar por cargo | provado aqui, se todos souberem as tarefas |
| Mais engenharia de sistemas anda junto com melhor prazo e custo | associação em 48 programas; sem relação clara com qualidade técnica |
| Soluções prontas não servem para pequenas empresas | repetido em um quarto da literatura; a causa não foi investigada |
| A tabela das menores formas vivas | julgamento desta aula |
| Escrever a função antes da forma melhora a escolha | aposta desta aula, com um teste proposto |

## O que está em disputa hoje
::: debate Quem deveria provar que a forma leve funciona?
**Quem a propõe.** É a posição da agência espacial: o pedido leva razão, risco e assinatura [@nasa7150, seção 2.2.5]. Sem isso, "adaptamos" vira o nome educado de "não fizemos".

**Quem exige a pesada.** Se três quartos das casas não conseguem cumprir uma forma, a forma está mal desenhada, e o custo de argumentar cai sempre sobre quem tem menos gente. A revisão sobre pequenas empresas mostra a falta: muitos textos dizem que as soluções não servem, e nenhum investiga por quê [@junior2026, p. 10].

**A posição desta aula.** A prova fica com quem propõe, e precisa caber em uma página. Um pedido de exceção que leva mais tempo que a exigência é uma recusa disfarçada.
:::

::: debate Dividir controles entre casas pequenas aumenta ou reduz o risco?
**Reduz.** Quem não teria revisão nenhuma passa a ter uma, feita por alguém de fora. É a troca sugerida pelo guia de Washington [@washington2019, p. 6].

**Aumenta.** O mesmo roteiro, o mesmo prestador e o mesmo erro passam a valer para todas no mesmo dia. O que era um incidente em uma casa vira um incidente em vinte.

**Onde cada lado tem razão.** Divida o que é **conhecimento**: modelos, roteiros, leitura da norma. Pense duas vezes antes de dividir o que é **funcionamento**: a mesma chave, o mesmo servidor, a mesma pessoa de plantão. No primeiro caso, o erro comum pode ser corrigido por qualquer uma que o note. No segundo, todas param juntas.
:::

## Perguntas em aberto, e como investigar cada uma
::: aberto Por que as soluções prontas não servem?
A revisão de 2026 mostra que o assunto é afirmado e não explicado [@junior2026, p. 10]. **Pergunta:** o que impede, entre tempo, dinheiro, linguagem e suposição de que existe um departamento? **Método:** acompanhar dez casas enquanto tentam aplicar o mesmo modelo, anotando onde param. **Ameaça:** quem é observado se esforça mais. **Mudaria a conclusão:** se todas parassem no mesmo ponto, o problema seria do modelo, e não do tamanho.
:::

::: aberto Que peso a segmentação brasileira tira, de fato?
A norma brasileira gradua e deixa repartir [@cmn4557, arts. 3º e 4º]. Não encontramos, nesta busca, estudo que medisse as horas que uma cooperativa pequena gasta para cumprir a parte de tecnologia. Emelly de Lima estudou os riscos operacionais em uma cooperativa de crédito e encontrou a segurança cibernética entre os mais importantes, ao lado da gestão de pessoas. Viu também que cada gestor priorizava coisas diferentes, e recomendou alinhar a estratégia [@lima2023, resumo]. **Pergunta:** dividir a política pelo sistema cooperativo reduz horas ou só muda quem as gasta? **Método:** diário de horas em cooperativas com política própria e com política única. **Ameaça:** quem adere à política única já era diferente antes.
:::

::: aberto Quando uma forma leve deixa de funcionar?
Os sinais da tabela desta aula falam de coisas que se repetem. **Pergunta:** quantas repetições antecedem um incidente de verdade? **Método:** ler registros de incidentes de casas pequenas e procurar, nos seis meses anteriores, perguntas e erros repetidos. **Dado:** registros existentes, com nomes retirados. **Ameaça:** depois do incidente, todo sinal parece óbvio; é preciso ler também períodos sem incidente, sem saber qual é qual.
:::

## O que faria esta aula mudar de conselho
- Um estudo com casas pequenas mostrando que a forma pesada, copiada inteira, protege mais do que a leve explicada. A regra de adaptar o que se consegue explicar cairia.
- Uma mudança na norma que tirasse a política única do sistema cooperativo ou pusesse intervalo fixo na revisão de acessos. Releia o texto vigente antes de usar a tabela.
- Evidência de que a separação por pedido é mais fácil de contornar na prática do que a separação por cargo. O teorema continuaria certo, e a recomendação não.

## Quatro perguntas para levar
1. **Que dano esta prática evita, em uma frase?**
2. **Existe forma mais leve com o mesmo efeito, e que prova ela deixa?**
3. **O que a regra fixou, o que ela graduou e o que ela deixa dividir?**
4. **O que, ao se repetir, vai nos dizer que ficou pequeno?**

Se só couber uma, leve a primeira. Breno não soube respondê-la para o comitê, e a reunião inteira teria durado cinco minutos.

A próxima aula, [aula:revisao15], tira os rótulos. As decisões, os desenhos e as migrações aparecem juntos, e a primeira tarefa será descobrir de qual deles é o problema.
