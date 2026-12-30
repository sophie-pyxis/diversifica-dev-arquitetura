# ideia
## Evoluir uma plataforma é escolher qual camada muda e quais ficam paradas
"Precisamos evoluir a plataforma de dados" parece o anúncio de um projeto. É uma frase sem objeto. Uma plataforma tem pelo menos quatro coisas que podem mudar em separado: o **dado** guardado, a **definição** do que cada número conta, a **entrega** (o caminho e a velocidade até a tela) e a **tela** que a pessoa abre. Cada proposta mexe em algumas e deixa as outras como estão.

Na Universidade Aroeira, "matrículas ativas" tem dois valores. O defeito mora na definição. Ponha as três propostas nessa grade e metade da entrevista se resolve.

| Proposta | Dado | Definição | Entrega | Tela |
|---|---|---|---|---|
| cache na frente | fica | **fica** | muda | fica |
| camada comum de métricas | fica | **muda** | muda um pouco | fica, em grande parte |
| trocar tudo por uma ferramenta nova | fica | só muda se alguém decidir | muda | muda inteira |

```svg alt="Quatro camadas empilhadas: tela, entrega, definição e dado. O cache muda só a entrega. A camada comum muda a entrega e a definição. A troca de ferramenta muda a tela e a entrega. A definição, onde mora o defeito, só é tocada pela camada comum" legenda="Um círculo cheio diz que a proposta mexe naquela camada. Procure quem tem marca na linha amarela, onde está o defeito do enunciado."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="250" y="24" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">cache</text><text x="311" y="24" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">camada</text><text x="370" y="24" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">troca</text><rect x="8" y="38" width="216" height="46" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="1.5"/><text x="116" y="58" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">tela</text><text x="116" y="76" font-size="15" text-anchor="middle" fill="#a9b7c6">o que a pessoa abre</text><circle cx="250" cy="61" r="11" fill="none" stroke="#6aaeff" stroke-width="2"/><circle cx="311" cy="61" r="11" fill="none" stroke="#34d399" stroke-width="2"/><circle cx="370" cy="61" r="11" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><path d="M365 61l4 5l7 -9" stroke="#0f1419" stroke-width="2.5" fill="none"/><rect x="8" y="94" width="216" height="46" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="1.5"/><text x="116" y="114" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">entrega</text><text x="116" y="132" font-size="15" text-anchor="middle" fill="#a9b7c6">caminho e velocidade</text><circle cx="250" cy="117" r="11" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><path d="M245 117l4 5l7 -9" stroke="#0f1419" stroke-width="2.5" fill="none"/><circle cx="311" cy="117" r="11" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M306 117l4 5l7 -9" stroke="#0f1419" stroke-width="2.5" fill="none"/><circle cx="370" cy="117" r="11" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><path d="M365 117l4 5l7 -9" stroke="#0f1419" stroke-width="2.5" fill="none"/><rect x="8" y="150" width="216" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="116" y="170" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">definição</text><text x="116" y="188" font-size="15" text-anchor="middle" fill="#a9b7c6">o que o número conta</text><circle cx="250" cy="173" r="11" fill="none" stroke="#6aaeff" stroke-width="2"/><circle cx="311" cy="173" r="11" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M306 173l4 5l7 -9" stroke="#0f1419" stroke-width="2.5" fill="none"/><circle cx="370" cy="173" r="11" fill="none" stroke="#f472b6" stroke-width="2"/><rect x="8" y="206" width="216" height="46" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="1.5"/><text x="116" y="226" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">dado</text><text x="116" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">o que foi guardado</text><circle cx="250" cy="229" r="11" fill="none" stroke="#6aaeff" stroke-width="2"/><circle cx="311" cy="229" r="11" fill="none" stroke="#34d399" stroke-width="2"/><circle cx="370" cy="229" r="11" fill="none" stroke="#f472b6" stroke-width="2"/><text x="116" y="278" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">amarelo: onde está o defeito</text></svg>
```

A linha do cache mostra por que ele não resolve: ele acelera a camada certa para outro problema. A última linha é a que engana mais gente. Trocar a ferramenta obriga a refazer 150 telas e **não obriga ninguém a escolher** qual das duas contas vale. É possível terminar a migração inteira e ter, na ferramenta nova, os dois números antigos.

::: definicao Rubrica de evolução
É um acordo escrito antes de olhar as propostas, com cinco partes: os **critérios**, o que **cada nota** quer dizer em fatos observáveis, o **mínimo** dos critérios obrigatórios, a **prova** que sustenta cada nota e a **situação de hoje** avaliada pela mesma régua.
:::

A definição é desta aula. As três primeiras partes já estavam na folha de Pilar. As duas últimas são o que falta em quase toda tabela de comparação, e são o centro do que vem adiante.

## Os três caminhos brigam menos do que parece
O enunciado apresenta cache, camada e troca como rivais. Eles respondem a perguntas diferentes, e por isso podem ser combinados.

O guia do governo britânico para avaliar propostas públicas trata disso com método. Ele separa cada opção em partes, o que será feito, com qual solução, por quem, em que ritmo e com que dinheiro, descarta as escolhas que não atendem ao indispensável e **recombina as que sobram** [@greenbook2026, § 5.13 e 5.21]. Aplicado à Aroeira:

- **Escopo:** uma métrica, as doze que divergem ou todas.
- **Solução:** definição comum, cópia rápida, ferramenta nova.
- **Ritmo:** de uma vez ou em ondas.
- **Quem faz:** o time central, as áreas ou os dois.

De repente há dezenas de opções, e não três. "Camada comum para as métricas que divergem, em ondas, com cache só no horário de pico" é uma delas, e não estava no enunciado. Mostrar em um minuto que a lista recebida pode ser aberta é um sinal forte de senioridade. Abrir a lista toda e não escolher é o erro oposto.

## Ninguém evolui uma plataforma a partir do zero
"Trocar tudo" tem um charme que as outras opções não têm: um desenho limpo. A pesquisa sobre infraestruturas de informação explica por que ele costuma decepcionar.

Ole Hanseth e Kalle Lyytinen estudaram sistemas que crescem compartilhados e abertos, como a internet, e descrevem dois problemas que puxam para lados opostos. O primeiro é **dar partida**: no começo, a coisa nova precisa ser útil para as primeiras pessoas, mesmo sem as outras. O segundo é **adaptar-se**: o desenho local precisa aguentar um tamanho e usos que ninguém conhece. As regras que eles propõem respondem a cada um: simplicidade e utilidade imediata para o primeiro, partes modulares para o segundo [@hanseth2010]. O artigo foi lido no resumo, e a comparação com a Aroeira é nossa.

Passe as três propostas por essas duas perguntas. A ferramenta nova só fica útil quando os 150 painéis chegarem, ou quase: ela tem um problema de partida. O cache é útil no primeiro dia e não prepara nada: tem um problema de adaptação. A camada comum em ondas é útil com **uma** métrica e aceita a segunda sem refazer a primeira. Essa é a defesa mais curta da escolha de Pilar, e ela não usa nota nenhuma.

## De onde veio a ideia de definir a métrica uma vez
A camada comum não é novidade de fornecedor. Julian Hyde e John Fremlin contam a história em um artigo de 2024. As ferramentas de análise dos anos 1990 traziam um modelo próprio, separado do banco. A contribuição principal daquela camada, segundo eles, não foi o cubo. Foi a possibilidade de definir **uma única vez** as contas centrais do negócio. O preço era usar a linguagem de cada fornecedor. A proposta dos autores é pôr a medida dentro do próprio SQL, como um tipo novo de coluna [@hyde2024, seção 2].

A Microsoft chegou ao mesmo lugar pelo lado dos experimentos. Craig Boucher e colegas descrevem o estado anterior: a métrica era escrita à mão, na linguagem de cada motor, e não havia um jeito confiável de compartilhar a definição, nem de usá-la ao mesmo tempo em um experimento e em um painel. Trocar de motor obrigava a reescrever tudo, com custo e erro. Eles separaram a definição do cálculo e guardaram as definições em um só repositório [@boucher2019, p. 1 a 3].

Repare no que a segunda história diz sobre a Aroeira: **quem define a métrica fora da ferramenta torna barata a próxima troca de ferramenta**. A camada comum e a ferramenta nova não são só compatíveis. Uma prepara a outra. Como escrever uma métrica assim está em [aula:semantica], e onde ela pode morar está em [aula:camadasemantica].

## O que fica com as aulas vizinhas
- O que é um peso, como tirar pesos de um grupo e o que a soma supõe estão em [aula:ponderar]. Quem dá nota e o quanto as pessoas concordam está em [aula:rubrica]. Testar todos os pesos está em [aula:matrizestilo].
- Copiar um banco em serviço está em [aula:migrarbanco]. Um relatório com duas origens está em [aula:doislagos]. Pagar por dois sistemas ao mesmo tempo está em [aula:dualrun]. Desenhar ondas está em [aula:ondas], e saber o quanto já migrou, em [aula:medirmig].
- Investigar por que dois números divergem está em [aula:conflitonumero], e a conversa sobre muitos painéis e pouca confiança, em [aula:casepainel].
- Dividir os quarenta e cinco minutos está em [aula:metodosd], e abrir a conversa, em [aula:abrircaso].

Aqui fica a parte do meio: **comparar caminhos de evolução com honestidade, em pé, na frente de alguém que discorda**.

# imagine
## O que o concurso de bolos acerta e o que ele não tem
A ficha impressa antes do primeiro bolo ensina a regra mais importante da aula. O aviso sobre o bolo cru ensina a segunda: há defeito que não se compensa com enfeite.

A imagem falha em três pontos, e os três aparecem no caso.

O concurso tem bolos prontos. Pilar julga **receitas**. A nota 3 em "um número só" para a camada comum é uma previsão, porque a camada ainda não existe. Uma ficha de concurso não precisa de uma coluna para a prova. A de Pilar precisa.

No concurso, alguém tem de ganhar. Na Aroeira, "ficar sem bolo" é uma opção e tem nota: é a situação de hoje. Quem esquece de avaliá-la não percebe quando uma proposta empata com não fazer nada.

E um bolo não vira outro. Um caminho de evolução pode começar como um e terminar como outro, e muitas vezes é assim que ele fica bom.

# preveja
## "Matrícula ativa é um fato; uma das ferramentas está errada"
É a primeira hipótese de quase todo mundo, e costuma estar errada. Leia o que o Inep orienta às instituições no Censo da Educação Superior. Quem saiu e não ocupa mais vaga é informado como desvinculado e não passa para o censo do ano seguinte. Quem trancou a matrícula **continua com a vaga assegurada** e é levado adiante [@inep2026].

Então a pessoa que trancou está ativa? Para reservar vaga, sim. Para contar quantas refeições servir em agosto, não. Suponha que a Aroeira tenha 12.000 pessoas assistindo aulas e 900 com matrícula trancada. Um painel diz 12.000, o outro diz 12.900, os dois fizeram a conta direito, e a diferença de 7,5% vai para o jornal como erro. Os números são inventados.

O problema também começa antes do painel. Rodrigo Ferreira estudou a qualidade dos registros que a Universidade do Estado da Bahia envia a esse censo. Entre as coordenações acadêmicas que responderam ao questionário, 67% mostraram desconhecer o censo e o que ele implica para a avaliação dos cursos [@ferreira2018]. O estudo foi lido no resumo, que não informa quantas pessoas responderam. O achado sustenta uma pergunta útil em qualquer entrevista sobre número divergente: **quem digita sabe para que serve?**

## "Ferramenta nova, número novo"
A troca de ferramenta copia as fórmulas junto com as telas. Quem converte 150 painéis com prazo apertado reproduz o que cada um calculava, porque a prova de que a conversão deu certo é o número ficar **igual ao antigo**. O teste de sucesso da migração preserva a divergência.

Só há um momento em que a troca resolve: quando alguém para e decide a definição. Esse trabalho é o da camada comum, feito dentro de um projeto maior, mais caro e com mais pressa.

## "O cache vai responder 80%"
O desafio da primeira passada supõe 80% de acerto. É um bom número para treinar a conta e um número otimista para prometer.

Na frota do Amazon Redshift, cerca de 80% das consultas se repetem na metade dos bancos. O cache de resultados, porém, acerta perto de 20% no conjunto da frota. As consultas repetidas perdem o cache por motivos corriqueiros: a tabela mudou, a consulta usa a data de hoje, a transação também grava [@vanrenen2024, p. 3695, 3700 e 3701]. Repetir e aproveitar são coisas diferentes.

Painel de universidade tem uma vantagem: o dado muda uma vez por noite, e as pessoas abrem as mesmas telas. O acerto pode ser bem maior do que o da frota. Pode. A frase certa é "suponho 80%, e mediria na primeira semana", e mais adiante calculamos o acerto abaixo do qual o plano quebra.

## "Se é melhor no teste, é melhor aqui"
Em 2020, Rodrigo Silveira comparou, na Universidade de Brasília, o banco relacional que servia as análises acadêmicas com uma arquitetura distribuída. O resultado depende do tamanho, e de um jeito que inverte a escolha.

| Registros | Consultas em que o antigo foi mais rápido | Soma dos cinco tempos, antigo | Soma, novo |
|---|---|---|---|
| 7 milhões | 5 de 5 | 18 s | 43 s |
| 58 milhões | 1 de 5 | 649 s | 262 s |

Os tempos são da dissertação [@silveira2020, p. 66 e 67]; as somas são nossas. O banco tinha cerca de 13 milhões de registros em 2019 [@silveira2020, p. 42]. O trabalho investigava o crescimento futuro e concluiu, com razão, que a arquitetura nova ganha quando o volume aumenta. Quem lesse só a conclusão, sem a coluna do tamanho, poderia trocar um sistema que **naquele momento** era mais rápido.

Toda nota de desempenho precisa vir com o volume, a data e a consulta. Sem os três, é uma opinião com casas decimais.

# rodar
## A linha que faltava na tabela: deixar como está
Edson aceitou a folha de Pilar e fez uma pergunta que ela não esperava: "que nota tiraria não fazer nada?".

Ela preenche na hora. Um número só: 0, porque é o defeito de hoje. Voltar atrás: 4, porque não há de onde voltar. Custo: 4. Prazo: 4.

| Opção | Um número só (3) | Voltar atrás (3) | Custo (2) | Prazo (2) | Soma |
|---|---|---|---|---|---|
| deixar como está | 0 | 4 | 4 | 4 | **28** |
| cache na frente | 0 | 4 | 4 | 4 | **28** |
| camada comum | 3 | 3 | 2 | 2 | 26 |
| trocar tudo | 4 | 0 | 1 | 1 | 16 |

O cache tem exatamente a nota de não fazer nada. A soma que parecia premiar uma boa ideia estava premiando a **ausência de esforço**: três dos quatro critérios medem o quanto a mudança incomoda. Quem não muda nada tira nota máxima neles.

Essa é a razão mais forte para avaliar a situação de hoje. O guia britânico manda levar o "como está" até a comparação final em todos os casos, mesmo quando ele não atende aos objetivos, porque serve de referência. As outras opções que não atendem saem antes [@greenbook2026, § 2.16 e 5.18]. E ele avisa que manter não é ficar parado: continuar também tem custo, ganho e risco [@greenbook2026, § 4.15]. Na Aroeira, continuar custa a hora de quem concilia os dois números antes de cada reunião.

Guarde o teste: **se uma proposta tira a mesma nota que não fazer nada, ou ela não serve ou faltou um critério.**

## A quarta opção nasce da tabela
Olhe de novo para as linhas. O piso eliminou três e deixou uma. Quando só uma opção passa, há duas leituras: a escolha é clara, ou a lista era fraca. O mesmo guia sugere levar perto de cinco opções à comparação, para que haja escolha de verdade, e inclui entre elas a que faz **o mínimo necessário** [@greenbook2026, § 5.17 e 5.18].

Pilar propõe a dela: definição comum só para as doze métricas que aparecem com duas fórmulas. As outras ficam onde estão.

| Opção | Um número só | Voltar atrás | Custo | Prazo | Soma |
|---|---|---|---|---|---|
| camada mínima, doze métricas | 2 | 4 | 3 | 3 | **30** |
| camada comum, completa | 3 | 3 | 2 | 2 | 26 |

A mínima passa no piso e ganha na soma. Isso não derruba a decisão da primeira passada, que era ir em ondas: mostra qual é a primeira onda e dá a ela um ponto de parada. Se depois das doze métricas a divergência acabar, a universidade pode decidir **parar ali**, com três meses de trabalho no lugar de seis. A camada completa deixa de ser o plano e passa a ser a continuação, aprovada só se a primeira parte mostrar que vale.

As notas e o prazo de três meses são inventados. O movimento é o que importa: a tabela serviu para inventar uma opção melhor do que as recebidas.

## A conversa, com as provas pedidas
O diálogo é inventado e cobre dez minutos de aprofundamento.

**Edson:** "Você deu 3 para a camada em 'um número só'. Por que não 4?"

**Pilar:** "Porque 4 quer dizer que as duas ferramentas mostram o mesmo valor em todas as métricas. A camada só garante isso nas que ela define. Alguém ainda pode criar uma conta na própria tela."

**Edson:** "E como você sabe que não é 1?"

**Pilar:** "Hoje eu não sei. É uma previsão. A prova é barata: em uma semana, uma pessoa define matrículas ativas uma vez, liga nas duas ferramentas e compara por curso. Se os cursos baterem, mantenho o 3. Se uma das ferramentas não conseguir ler a definição, a nota cai para 1, a camada não passa no mínimo, e eu volto aqui sem opção aprovada."

**Edson:** "Você arrisca a sua opção favorita em uma semana?"

**Pilar:** "É melhor do que arriscar seis meses. É a única nota da folha que pode me derrubar, então é a primeira que eu testo."

**Edson:** "Vânia, da tecnologia, quer a ferramenta nova. O que você diz a ela?"

**Pilar:** "Que ela pode ter razão daqui a um ano. O zero dela é em voltar atrás, e ele existe porque as fórmulas estão presas dentro dos painéis. Com as definições fora, trocar a ferramenta passa a ser trocar telas. A nota dela sobe, e aí vale comparar de novo."

**Edson:** "E se eu disser que o contrato da ferramenta antiga acaba em oito meses?"

**Pilar:** "Muda a rubrica, e eu digo onde. Prazo vira obrigatório: tudo precisa estar fora dela em oito meses. As doze métricas em três meses ainda cabem, e sobram cinco para refazer as telas daquela ferramenta. A ordem fica igual. O que muda é que parar depois da primeira onda deixa de ser permitido."

Três coisas valem nota nessa conversa. Ela separou **o que sabe do que prevê**. Ela testou primeiro a nota que a derrubaria. E, quando o enunciado mudou, ela mexeu na régua em voz alta, em vez de mexer nas notas em silêncio.

## A semana da prova: total igual não quer dizer número igual
Pilar prometeu um teste de uma semana. O jeito errado de fazê-lo é comparar os totais e comemorar. Veja o que duas ferramentas podem devolver, com dados inventados.

```sql rodar
create table lida (curso text, tela_a int, tela_b int);
insert into lida values
  ('Letras', 420, 450), ('Física', 180, 150),
  ('Dança', 90, 90), ('Computação', 610, 610);

select sum(tela_a) as total_a, sum(tela_b) as total_b,
       sum(abs(tela_a - tela_b)) as fora_do_lugar
from lida;

select curso, tela_b - tela_a as diferenca
from lida where tela_a <> tela_b order by curso;
```

Os totais batem: 1.300 e 1.300. Trinta estudantes estão em cursos trocados, e a soma das diferenças em valor absoluto denuncia 60. Quem dirige Física perdeu um sexto da turma na segunda tela.

O critério de aceite precisa dizer **em que recorte** os números têm de bater. Para a Aroeira: por curso, por mês e por situação da matrícula, com diferença zero ou explicada por escrito. Se o recorte ficar para depois, o teste passa, e a reclamação chega pela pessoa que conhece a própria turma. As provas de igualdade mais fortes, para bancos inteiros, estão em [aula:migrarbanco] e [aula:reconciliar].

## Por onde começar: destravar painéis não é escolher métricas famosas
A primeira onda precisa de uma lista. O palpite comum é definir as métricas mais citadas. Um painel, porém, só fica livre da divergência quando **todas** as métricas dele estão prontas.

```python rodar
from itertools import combinations

PAINEIS = [  # métricas que usa, aberturas por dia
    ({"matrículas"}, 50),
    ({"matrículas", "evasão"}, 90),
    ({"matrículas", "notas"}, 80),
    ({"matrículas", "vagas"}, 70),
    ({"bolsas", "custo"}, 100),
    ({"bolsas", "custo"}, 60),
]
METRICAS = sorted(set().union(*(m for m, _ in PAINEIS)))


def livres(prontas):
    return sum(a for usa, a in PAINEIS if usa <= set(prontas))


def procura(metrica):
    return sum(a for usa, a in PAINEIS if metrica in usa)


famosas = sorted(METRICAS, key=lambda m: (-procura(m), m))
for k in range(1, 5):
    melhor = max(combinations(METRICAS, k), key=livres)
    print(
        f"{k}: as mais citadas liberam {livres(famosas[:k])};"
        f" a melhor escolha, {livres(melhor)}:"
        f" {', '.join(melhor)}"
    )
```

Com uma métrica, a escolha é a óbvia: matrículas. É o que a reitoria pediu, e resolve o painel dela. Com duas, a intuição tropeça. As mais citadas são matrículas e bolsas, e juntas não liberam nada além do que matrículas já liberava, porque nenhum painel usa as duas. Bolsas com custo libera 160 aberturas por dia, três vezes mais.

Repare ainda que a melhor dupla não está dentro do melhor trio. **A melhor primeira onda pode não ser o começo da melhor segunda.** Por isso não dá para montar a fila escolhendo a melhor de cada vez e ter certeza do resultado. A próxima parte mostra que essa dificuldade não é falta de esperteza.

## Quanto tempo as pessoas passam vendo o número errado
Duas propostas podem terminar no mesmo mês e fazer estragos muito diferentes pelo caminho. Meça a área, e não só a data final: some, mês a mês, a parte das aberturas que ainda mostra um valor divergente.

O programa supõe que o uso cai com a posição do painel na lista, de modo que o segundo mais aberto tem metade das aberturas do primeiro, e que a equipe libera 25 painéis por mês.

```python rodar
PAINEIS, MESES = 150, 12
uso = [1 / posto for posto in range(1, PAINEIS + 1)]
TOTAL = sum(uso)


def divergente(prontos_no_mes):
    soma = 0
    for mes in range(MESES):
        prontos = prontos_no_mes(mes)
        soma += 1 - prontos / TOTAL
    return soma


planos = {
    "ondas, mais abertos primeiro": lambda m: sum(uso[: 25 * m]),
    "ondas, menos abertos primeiro": lambda m: sum(uso[::-1][: 25 * m]),
    "tudo no fim do 6º mês": lambda m: TOTAL * (m >= 6),
    "trocar a ferramenta em 12": lambda m: 0,
}
print(f"os 20 primeiros têm {sum(uso[:20]) / TOTAL:.0%} do uso")
for nome, plano in planos.items():
    print(f"{nome}: {divergente(plano):.1f} meses de divergência")
```

```svg alt="Quatro barras com meses equivalentes de divergência em um ano: ondas pelos mais abertos, 1,7; ondas pelos menos abertos, 5,3; tudo no fim do sexto mês, 6; trocar a ferramenta em doze meses, 12" legenda="Barra mais curta é melhor. As três primeiras terminam no mesmo mês. O que muda é quanta gente viu o número errado enquanto esperava. Uso dos painéis inventado."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Meses vendo o número errado, em um ano</text><text x="14" y="56" font-size="15" text-anchor="start" fill="#a9b7c6">ondas, mais abertos primeiro</text><rect x="14" y="63" width="48" height="20" rx="4" fill="#34d399"/><text x="70" y="79" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">1,7</text><text x="14" y="110" font-size="15" text-anchor="start" fill="#a9b7c6">ondas, menos abertos primeiro</text><rect x="14" y="117" width="148" height="20" rx="4" fill="#facc15"/><text x="170" y="133" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">5,3</text><text x="14" y="164" font-size="15" text-anchor="start" fill="#a9b7c6">tudo no fim do 6º mês</text><rect x="14" y="171" width="168" height="20" rx="4" fill="#facc15"/><text x="190" y="187" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">6</text><text x="14" y="218" font-size="15" text-anchor="start" fill="#a9b7c6">trocar a ferramenta em 12</text><rect x="14" y="225" width="336" height="20" rx="4" fill="#fb8b8b"/><text x="358" y="241" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">12</text></svg>
```

As três primeiras linhas acabam no sexto mês e custam o mesmo. A primeira expõe as pessoas a 1,7 mês de divergência; a terceira, a 6. A ordem das ondas vale mais do que acelerar a equipe, e não custa nada. Para a proposta de trocar tudo, o cálculo supõe que ninguém vê melhora antes do fim, que é o que acontece quando a virada é única.

Leve a frase: "com a mesma equipe e o mesmo prazo, a ordem reduz a exposição a menos de um terço".

## A folha do outro lado da mesa
Edson também tem uma rubrica. Conhecer a forma dela ajuda a treinar e, se um dia você conduzir a entrevista, a ser justa. Esta é uma proposta da aula, com âncoras que descrevem o que se ouve.

| O que se avalia | 0 | 2 | 4 |
|---|---|---|---|
| causa | compara soluções sem dizer o defeito | diz o defeito quando perguntam | liga cada opção à causa que ela toca |
| régua | dá notas sem dizer o que valem | tem critérios e pesos | tem mínimos escritos antes, e avalia a situação de hoje |
| incerteza | apresenta previsão como fato | admite dúvida em geral | aponta a nota que a derruba e o teste |
| caminho | só descreve o destino | divide em etapas | tem primeira entrega, ponto de parada e volta |
| pessoas | não aparecem | cita usuários | diz quem perde e o que combinou com essa pessoa |

Repare no que ficou fora: nome de produto, quantidade de caixas no desenho e velocidade da fala. Quem prefere outra opção e a defende com causa, régua e teste tira 4 em tudo. Se a sua rubrica de entrevista não permite isso, ela mede concordância com você. Quanto uma entrevista assim prevê sobre o trabalho está em [aula:contratar].

# linhas
## Linha 1: uma nota é uma frase que alguém pode desmentir
"Voltar atrás: 3." Três de quê? Sem a frase, a nota é um humor. Uma boa âncora descreve um fato que outra pessoa conseguiria verificar sem perguntar a você.

| Critério | 0 | 2 | 4 | Prova mais barata |
|---|---|---|---|---|
| um número só | cada ferramenta calcula a sua | as métricas mais usadas batem, por curso e por mês | todas batem, e criar outra conta é barrado | uma métrica, duas ferramentas, uma semana |
| voltar atrás | não há como | em até um mês, com trabalho | no mesmo dia, sem refazer nada | desfazer de propósito em um painel |
| custo | mais de 12 pessoas-mês novas por ano | de 6 a 12 | quase nada além do atual | proposta escrita e a conta de quem mantém |
| prazo | mais de um ano até a primeira pessoa notar | até seis meses | até um mês | data em que alguém usa, e não em que fica pronto |

As faixas são inventadas e servem de modelo. A última coluna é a que costuma faltar. Ela troca a discussão sobre a nota por uma tarefa pequena. Quando duas pessoas discordam entre 1 e 3, a pergunta útil é **que experiência de uma semana mostraria quem tem razão?**

Uma revisão de estudos sobre rubricas no ensino superior chega perto disso: a clareza da linguagem é uma preocupação central para a validade, e uma rubrica bem usada leva pessoas diferentes a leituras parecidas [@reddy2009]. Ela trata de avaliação de estudantes. A passagem para escolhas de arquitetura é nossa.

Escreva ainda ao lado de cada nota uma letra: **M** para medida, **R** para relato de outra organização, **P** para previsão. A camada comum da Aroeira tem P em quase tudo. Isso não a elimina. Mostra onde gastar a primeira semana.

## Linha 2: o piso não cabe dentro da soma, e isso se prova
Alguém vai propor simplificar: "em vez de um mínimo, aumente o peso do critério importante". Parece equivalente. Não é, e a diferença tem tamanho.

::: teorema Quanto peso um mínimo exige
As notas são inteiras, de 0 a $M$. Um critério obrigatório tem peso $w$, e os demais somam peso $W$. A soma ponderada só garante que **qualquer** opção que cumpre o mínimo fique acima de **qualquer** opção que não cumpre se
$$ w > M\,W $$
:::

::: demonstracao
Considere o pior caso. Uma opção cumpre o mínimo por um ponto e tira 0 em todo o resto. A outra fica um ponto abaixo do mínimo e tira $M$ em todo o resto. A diferença entre as somas é $w - M W$. Ela é positiva só quando $w > MW$. Em qualquer outro par, a vantagem no critério obrigatório é de pelo menos um ponto e a desvantagem no resto é de no máximo $MW$, então a condição é também suficiente.
:::

Na folha de Pilar, $M = 4$ e os outros critérios somam 7. O peso teria de passar de 28, no lugar de 3. Seriam 80% da decisão em um critério só, e os outros três virariam desempate. Quem quer um piso e usa um peso acaba com uma régua que ignora quase tudo.

Com dois critérios obrigatórios, a situação é pior.

::: teorema Dois mínimos não cabem na mesma soma
Suponha dois critérios obrigatórios, com mínimos $b_1$ e $b_2$ abaixo da nota máxima $M$. Nenhum par de pesos faz a soma ponderada pôr toda opção que cumpre os dois acima de toda opção que falha em algum.
:::

::: demonstracao
Sejam $w_1$ e $w_2$ os pesos. Compare uma opção que cumpre os dois mínimos por um triz, com $b_1$ e $b_2$ e zero no resto, com outra que tira $b_1 - 1$ no primeiro e a nota máxima no segundo. Para a primeira ganhar é preciso $w_1 > (M - b_2)\,w_2$. Trocando os papéis, é preciso $w_2 > (M - b_1)\,w_1$. Como os mínimos ficam abaixo de $M$, os dois fatores valem pelo menos 1. Então $w_1 > w_2$ e $w_2 > w_1$, o que é impossível.
:::

A Aroeira tem dois obrigatórios. **Nenhum ajuste de pesos faria a soma respeitar os dois.** O mínimo não é um capricho de método: é uma informação que a soma não consegue guardar.

A distinção tem nome antigo. Em 1970, Hillel Einhorn chamou de *não compensatórios* os modos de julgar em que uma qualidade não paga a falta de outra, e mostrou que eles descreviam certos dados de decisão melhor do que a soma [@einhorn1970]. As pessoas já pensam assim. A planilha é que esquece.

Há um preço a declarar. O piso trata 1 e 2 como mundos diferentes e 2 e 3 como quase iguais. Se a nota tem erro de um ponto, o piso transforma esse erro em eliminação. Por isso a prova vem primeiro nos critérios obrigatórios, e nas opções que ficaram **perto** da linha.

## Linhas 3 a 5: o que perguntar depois que o piso eliminou
Uma opção eliminada por um critério merece uma última pergunta: **o que teria de mudar para ela passar, e quanto custa?**

- *Cache.* Precisaria mexer na definição. Então deixaria de ser só um cache. Vira um complemento da camada.
- *Trocar tudo.* O zero é em voltar atrás. Se os 150 painéis ficarem no ar nas duas ferramentas durante a mudança, dá para voltar, e a nota sobe. O custo desce, porque a universidade paga pelas duas. A conta dessa convivência está em [aula:dualrun].
- *Deixar como está.* Precisaria de um acordo entre as áreas sobre qual painel vale em cada situação. Custa duas reuniões. Às vezes é a melhor opção do ano, e quase ninguém tem coragem de propô-la em uma entrevista.

O exercício é barato e tem um efeito colateral bom: quem defendia a opção eliminada ouve o caminho de volta, e não só a recusa.

## Quanto custa deixar como está, em horas
"Custo: 4" para a situação de hoje quer dizer que nada novo é pago. Não quer dizer que é de graça. Faça a conta antes que Edson peça.

Suponha que doze pessoas gastem duas horas por semana conciliando números antes de reuniões. São 24 horas por semana. A camada mínima pede três pessoas por três meses, cerca de 1.440 horas. Só pelas horas poupadas, ela se paga em **sessenta semanas**, se acabar com toda a conciliação, o que não vai acontecer.

O resultado é incômodo e útil. O argumento de produtividade é fraco, e uma pessoa cuidadosa não o usa como principal. O que sustenta o projeto é outra coisa: a reitoria responde por aquele número em público, e um valor errado levado ao ministério ou ao jornal custa mais do que as horas. Diga isso com essas palavras, em vez de inflar as horas até a conta fechar. Transformar esse tipo de risco em decisão está em [aula:casodados].

## O meio do caminho também tira nota
As notas da folha descrevem o destino. As pessoas vão morar meses na transição, e nela "um número só" pode **piorar** antes de melhorar.

Hoje, matrículas ativas tem dois valores. Quando a camada comum entra, os primeiros painéis passam a mostrar o valor novo. Os que ainda não mudaram continuam com os antigos. Durante essas semanas existem **três** números para a mesma pergunta. Se ninguém avisar, a reitoria conclui que o projeto criou mais um problema.

| Momento | Valores no ar | O que combinar antes |
|---|---|---|
| hoje | 2 | dizer qual vale em cada reunião |
| onda em curso | até 3 | marcar cada painel como "definição nova" ou "em revisão" |
| fim da onda | 1 para as métricas da onda | apagar as fórmulas antigas |
| se parar no meio | 1 em parte, 2 no resto | lista pública do que ficou de fora |

A tabela sugere uma regra para montar as ondas: mude **todos os painéis de uma métrica na mesma semana**, em vez de espalhar uma métrica por três ondas. Ela briga com a regra de começar pelos painéis mais abertos, e a briga é real. O desempate que usamos: métrica que vai a público muda de uma vez; as demais seguem o uso.

Em uma entrevista, peça a si mesma a nota do **pior mês**, além da nota do final. Se o pior mês tira zero em um critério obrigatório, o caminho precisa de outro desenho, mesmo que o destino seja bom.

## Voltar atrás tem prazo de validade
A nota 3 em "voltar atrás" vale no começo e encolhe. Na primeira semana, voltar é religar a fórmula antiga. Depois de três meses, alguém já montou relatórios sobre a definição nova, e voltar quebra esses também. Quando as fórmulas antigas são apagadas, a volta vira um projeto.

Escreva o prazo ao lado da nota: "volta em um dia até o fim da onda; depois, em um mês". E escolha o dia de perder a volta **de propósito**, com uma condição: duas semanas sem diferença inexplicada por curso. Manter a volta para sempre tem um preço, que é cuidar de duas contas. Perdê-la sem perceber tem outro. Graus de reversão e como prová-los estão em [aula:reversivel].

## Quanto vale poder parar no meio
A camada mínima ganhou um ponto a mais em "voltar atrás". O valor dela também aparece em outra conta.

::: teorema Quando começar pequeno compensa
Fazer tudo de uma vez custa $a + b$. Fazer primeiro a parte de custo $a$ permite parar com chance $p$; se for preciso continuar, a segunda parte custa $b$ mais um retrabalho $r$. Começar pequeno sai mais barato, em média, quando
$$ p > \frac{r}{b + r} $$
:::

::: demonstracao
O custo médio de começar pequeno é $a + (1-p)(b + r)$. Ele é menor que $a + b$ quando $(1-p)(b+r) < b$, isto é, $1 - p < \frac{b}{b+r}$, que equivale a $p > \frac{r}{b+r}$.
:::

Com nove pessoas-mês em cada metade e duas de retrabalho, o limite é $2/11 = 18\%$. Se houver uma chance em cinco de a divergência acabar com doze métricas, começar pequeno já compensa. Note que a fórmula nem conta o que se aprende no caminho.

O retrabalho decide. Se a primeira parte for feita de um jeito que precise ser refeita, $r$ cresce, e o limite sobe: com $r = 9$, seria preciso 50% de chance de parar. Por isso a primeira onda usa a **mesma** forma de definir métricas da camada completa, com menos métricas, e não um atalho diferente. O valor de poder desistir tem teoria própria em [aula:opcoes].

## Escolher a primeira onda é difícil de verdade
O programa da parte anterior testou todas as combinações. Com seis métricas, são poucas. Com sessenta, escolher vinte dá mais de quatro mil trilhões de combinações.

::: teorema Destravar o máximo de painéis é difícil
Dados painéis, as métricas que cada um usa e um limite de $k$ métricas, decidir se é possível liberar pelo menos $q$ painéis é um problema NP-difícil, mesmo que cada painel use só duas métricas e todos tenham a mesma importância.
:::

::: demonstracao
Parta do problema do clique, que é NP-difícil: dado um desenho de pontos e linhas, existem $k$ pontos ligados dois a dois? Faça de cada ponto uma métrica e de cada linha um painel que usa as duas métricas das pontas. Pergunte se $k$ métricas liberam $q = k(k-1)/2$ painéis. Entre $k$ pontos há no máximo $k(k-1)/2$ linhas, e esse número só é alcançado quando todos estão ligados entre si. A resposta é sim exatamente quando o clique existe. Um método rápido para os painéis daria um método rápido para o clique.
:::

O problema geral, com valores e custos diferentes, foi estudado com o nome de mochila de união de conjuntos. Olivier Goldschmidt, David Nehme e Gang Yu mostraram que ele continua difícil mesmo em casos muito restritos, e citam a divisão de bancos de dados entre as aplicações [@goldschmidt1994].

O que fazer com isso em uma entrevista? Três coisas práticas. Primeira: desconfie de quem apresenta a ordem perfeita. Segunda: com até umas vinte métricas, o computador testa tudo em segundos. Terceira: com mais, agrupe os painéis que usam o mesmo conjunto e escolha **grupos**, e não métricas soltas. Foi o que "bolsas e custo" ensinou.

## As contas do cache, com o número que vale decorar
O cache voltou no desafio da primeira passada, no papel certo. Falta saber até onde ele pode errar.

Pelo raciocínio de [aula:little], a quantidade média de consultas abertas é o que escapa do cache por segundo, vezes a duração. Se $\lambda$ é a chegada, $s$ a duração, $h$ o acerto e $C$ o limite do banco, a conta fecha quando $\lambda (1-h) s \le C$. Isole o acerto:

$$ h^\ast = 1 - \frac{C}{\lambda s} = 1 - \frac{30}{48 \times 2} \approx 69\% $$

O plano que "tem 80%" tem onze pontos de folga. E a média não conta tudo, porque as consultas chegam em grupos.

```python rodar
from math import exp

POR_SEGUNDO, DURA, CABEM = 48, 2, 30


def passa_de(limite, media):
    termo = soma = exp(-media)
    for n in range(1, limite + 1):
        termo *= media / n
        soma += termo
    return 1 - soma


print(f"acerto mínimo: {1 - CABEM / (POR_SEGUNDO * DURA):.0%}")
for acerto in (0.8, 0.75, 0.7, 0.4, 0.2, 0):
    abertas = POR_SEGUNDO * (1 - acerto) * DURA
    print(
        f"acerto {acerto:.0%}: {abertas:.0f} abertas em média,"
        f" acima de {CABEM} em {passa_de(CABEM, abertas):.0%}"
        " do tempo"
    )
```

O programa supõe chegadas independentes, caso em que o número de consultas abertas segue a distribuição de Poisson. Com 80% de acerto, o banco passa do limite em cerca de 1% do tempo. Com 75%, em 10%. Com 70%, que ainda cabe na média, em mais de um terço. **Entre "folgado" e "travado" há dez pontos de acerto.**

```svg alt="Gráfico de barras: com acerto de 80% o banco passa do limite em 1% do tempo; com 75%, em 10%; com 70%, em 37%; com 40%, o tempo todo" legenda="Leia da esquerda para a direita. De 80% a 70%, o acerto cai dez pontos e o tempo acima do limite dispara; a última barra salta para 40%. O corte de 69% é onde a média empata com o limite."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Tempo com o banco acima do limite</text><rect x="30" y="193" width="60" height="3" rx="3" fill="#34d399"/><text x="60" y="185" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">1%</text><text x="60" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">80%</text><rect x="122" y="182" width="60" height="14" rx="3" fill="#facc15"/><text x="152" y="174" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">10%</text><text x="152" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">75%</text><rect x="214" y="144" width="60" height="52" rx="3" fill="#fb8b8b"/><text x="244" y="136" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">37%</text><text x="244" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">70%</text><rect x="306" y="56" width="60" height="140" rx="3" fill="#fb8b8b"/><text x="336" y="48" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">100%</text><text x="336" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">40%</text><path d="M20 196H390" stroke="#94a3b8" stroke-width="1.5"/><path d="M290 60V200" stroke="#c084fc" stroke-width="2" stroke-dasharray="5 4"/><text x="284" y="58" font-size="15" text-anchor="end" fill="#c084fc">a média empata em 69%</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">acerto do cache</text></svg>
```

Duas horas do dia derrubam o acerto. Uma é a primeira da manhã, depois da carga da noite, quando tudo o que estava guardado ficou velho: o acerto começa em zero e 96 consultas disputam 30 lugares. A outra é o dia de matrícula, quando todo mundo filtra pelo próprio curso e ninguém repete a pergunta de ninguém. Para a primeira existe um remédio barato, que é abrir os vinte painéis mais usados por programa antes das oito.

## O que muda na folha quando muda quem lê
A rubrica foi escrita para decidir. A mesma folha, lida pela reitoria, responde a outra pergunta. Prepare três versões da mesma linha:

- Para **Ciro**, da reitoria: "em um mês, matrículas terá um valor só, e o senhor saberá o que ele conta".
- Para **Vânia**, da tecnologia: "as definições saem de dentro das ferramentas; a troca que você quer fica mais barata".
- Para **Ubiratan**, da análise: "seus painéis continuam; doze contas passam a vir prontas, e você diz se alguma ficou errada".

São três frases sobre a mesma decisão, sem uma contradizer a outra. Se você só consegue escrever duas, há alguém que perde com o plano e ainda não foi avisado.

# quebre
## A universidade que trocou tudo e perdeu o telefone
Existe um estudo de caso quase com o enunciado da Aroeira. Uma universidade privada dos Estados Unidos tinha três sistemas que não conversavam, com papel levando informação de um para o outro. A direção escolheu um único armazém integrado. Michael Curran entrevistou, por noventa minutos cada, quatro pessoas que dirigiam unidades acadêmicas e viveram a mudança [@curran2012, p. 17 a 19].

No papel, o critério "um número só" foi atendido. Na prática, apareceram três efeitos:

- **Menos acesso.** Dados que essas pessoas consultavam sozinhas passaram a ficar visíveis só para a chefia delas. Uma delas contou que, sem conseguir os dados para um relatório diário sobre estudantes em risco, passou a inventar os números [@curran2012, p. 20].
- **Mais erro.** Um estudante com o nome completo em uma base e com uma inicial na outra virou duas pessoas. Quem via o erro não podia corrigir [@curran2012, p. 20].
- **Isolamento.** O sistema substituiu os telefonemas que resolviam as exceções. Mais de um ano depois, a satisfação delas não tinha voltado [@curran2012, p. 22].

As quatro dizem que receberam treinamento adequado e que os problemas eram visíveis desde o primeiro dia, e ninguém quis ouvir [@curran2012, p. 23]. O sistema passou por um piloto de seis meses, segundo uma delas [@curran2012, p. 21].

É um estudo pequeno, com pessoas escolhidas por conveniência, e o próprio pesquisador tinha participado da migração e as conhecia. Ele não mede com que frequência isso acontece. Mostra **que critério faltou na folha**: nenhuma linha perguntava quem perderia acesso, nem quem poderia corrigir um erro. Acrescente à sua rubrica uma pergunta obrigatória: *depois da mudança, quem hoje consegue fazer o próprio trabalho deixa de conseguir?*

## O caso contrário: trocar o motor e segurar a tela
A dissertação da Universidade de Brasília conta a outra metade. A proposta trocava o banco por baixo e tinha uma exigência: manter as ferramentas de análise que as pessoas já usavam. O motivo está escrito. Elas tinham levado meses para se adaptar e já construíam os próprios relatórios sem ajuda [@silveira2020, p. 69]. A compatibilidade com a ferramenta da casa pesou na escolha do banco novo [@silveira2020, p. 40 e 41].

É a rubrica desta aula em ação, com um critério obrigatório que não era técnico. O mesmo trabalho mostra um limite de método. A decisão entre dois bancos candidatos foi tomada por comparação de vantagens e desvantagens, sem teste de desempenho entre eles, e um deles foi eliminado porque não conseguia fazer uma das consultas [@silveira2020, p. 39]. Isso é um piso, bem aplicado: não adianta medir a velocidade de quem não responde à pergunta.

O estudo não relata o uso em produção. Não sabemos se a troca aconteceu nem o que as pessoas acharam.

## A conta certa para o problema genérico
Neal Ford, Mark Richards, Pramod Sadalage e Zhamak Dehghani descrevem uma armadilha que cabe inteira na nossa tabela. Alguém compara duas soluções em muitos critérios, e uma ganha com folga. Quando se acrescenta o contexto daquele problema específico, a maior parte dos critérios deixa de importar e a escolha se inverte [@ford2021, p. 405 a 407].

O cache da Aroeira é isso. Em "soluções para melhorar painéis", ele vai bem em quase tudo. Em "dois valores para matrículas ativas", três dos quatro critérios quase não falam do problema. A defesa é uma pergunta por linha: **este critério continuaria na folha se o enunciado fosse outro?** Se continuaria em qualquer enunciado, ele descreve o seu gosto. Pode ficar, desde que não decida sozinho.

## A régua que muda de tamanho quando a favorita entra
Pilar pensou em mexer no peso e desistiu. A tentação foi medida. Em experimentos de Eric Uhlmann e Geoffrey Cohen, pessoas que avaliavam candidaturas passaram a considerar mais importante a qualidade que o candidato preferido tinha. Quem se comprometeu com os critérios **antes** de ver as candidaturas não mostrou essa preferência, no experimento que testou o remédio [@uhlmann2005, p. 476 e 478]. O detalhe do estudo e o que ele diz sobre gênero estão em [aula:ponderar].

O equivalente para arquitetura custa um minuto: escreva critérios, mínimos e a data, mostre a quem vai decidir e só depois abra as propostas. Em uma entrevista, diga em voz alta: "antes de comparar, combino com você o que não pode faltar". Quem ouve passa a ser testemunha da régua.

## "Dar nota e peso" é recomendado contra
Uma objeção séria merece espaço. A edição de 2026 do guia britânico **desaconselha** decidir por análise de critérios simples, a de dar notas e pesos, porque falta a ela uma base objetiva e ela pode reduzir a transparência. Ele aceita uma versão mais rigorosa, em que o peso sai do tamanho da diferença entre a pior e a melhor opção, com uma pessoa especialista conduzindo, e só para fazer a lista curta [@greenbook2026, § 5.14 e 5.15].

::: debate Então a rubrica desta aula é má prática?
**Contra a rubrica.** Pesos como 3 e 2 foram escolhidos por parecerem razoáveis. Ninguém perguntou quanto dinheiro vale um ponto em "voltar atrás". O número final dá ar de medida a uma opinião.

**A favor.** O guia fala de gasto público, com meses de análise e gente especializada. Pilar tem quarenta e cinco minutos. A alternativa real à tabela dela não é uma análise de custo e benefício: é a preferência de quem fala mais alto.

**Onde ficamos.** A objeção acerta na soma e poupa o piso. Nesta aula, quem decide é o mínimo, e ele não depende de peso nenhum. A soma só ordena quem passou, e a decisão entre duas aprovadas merece uma frase com motivo, e não a diferença entre 30 e 26. Se a escolha envolver muito dinheiro ou gente de fora, faça a versão rigorosa.
:::

## A linha "deixar como está" também puxa
Pôr a situação de hoje na tabela corrige um defeito e pode trazer outro. As pessoas tendem a ficar com a opção que já está em vigor pelo fato de ela estar em vigor.

William Samuelson e Richard Zeckhauser mostraram isso em 1988. Em 2021, Qinyu Xiao e colegas repetiram quatro das situações com mais de trezentas pessoas em cada um de dois experimentos registrados antes da coleta. O efeito reapareceu em três, entre elas uma de repartir orçamento. Em uma, a de escolher a cor de um carro, não houve apoio substancial [@xiao2021]. O estudo novo foi lido no resumo, e o de 1988, por meio dele.

Na folha de Pilar, o risco é alguém olhar o 28 da primeira linha e respirar aliviado. Duas defesas, da aula: escreva a situação de hoje **com o que ela custa por mês**, e não só com notas altas; e pergunte "se já tivéssemos a camada comum, alguém proporia voltar para dois números?". Se ninguém proporia, a força da primeira linha vem do hábito.

## A camada comum também quebra
A opção escolhida precisa ouvir a mesma dureza.

**Ela vira fila.** Se toda métrica nova passa por três pessoas, as áreas esperam ou fogem. Fugir é recriar a conta na própria tela, e a divergência volta com outro nome. Quem cuida das regras e quem faz o trabalho é assunto de [aula:sdlake].

**Ela pode apagar uma diferença legítima.** A diretoria de ensino e o restaurante universitário precisam mesmo de contagens diferentes. "Um número só" não pode querer dizer uma pergunta só. O certo são dois nomes: *matrículas com vaga* e *matrículas em aula*. O critério de Pilar, bem escrito, é "um nome, um valor".

**Ela dá poder.** Quem escolhe a definição escolhe o que aparece. Se trancamento conta como ativo, a evasão parece menor. Essa decisão pertence a quem responde pelo número diante da sociedade, e não à equipe que escreve o SQL.

**Ela exige que todos leiam dali.** Uma ferramenta que não consegue consultar a definição fica de fora, e com ela os seus painéis. Descubra na primeira semana.

## O argumento novo: máquinas que respondem perguntas sobre os dados
Desde 2023 há mais um motivo para definir métricas fora das telas. Juan Sequeda e colegas fizeram 43 perguntas de negócio a um modelo de linguagem sobre o banco de uma seguradora. Lendo só as tabelas, ele acertou 16,7%. Com uma descrição formal do significado dos dados, 54,2% [@sequeda2023, p. 2]. Os autores trabalhavam em uma empresa que vende esse tipo de descrição, e quase metade das respostas continuou errada.

Um estudo de 2026, de um único autor, sem revisão por pares e com cem perguntas sobre dados artificiais, acrescenta uma ressalva importante. Dar as definições ao modelo ajudou a acertar a métrica e **não impediu** que ele mostrasse dados que aquela pessoa não podia ver. Foi preciso conferir cada consulta contra a regra de acesso [@pillai2026, resumo]. Definir bem e proteger bem são dois trabalhos.

Se a reitoria pedir "um assistente que responda sobre matrículas", a resposta honesta liga as duas pontas: sem uma definição, o assistente escolhe uma das duas contas por você, e não avisa qual.

## A bitola: conviver também é um plano
Martin Kleppmann lembra um caso de migração do século XIX. As ferrovias inglesas tinham trilhos com distâncias diferentes. Escolhido o padrão, em 1846, a saída foi pôr um **terceiro trilho** nas linhas antigas. Os dois tipos de trem rodavam no mesmo caminho, e o trilho antigo saía quando ninguém mais precisava dele. Foi caro e levou anos, e por isso ainda existem bitolas fora do padrão [@kleppmann2017, p. 496].

A camada comum é o terceiro trilho. As duas ferramentas andam sobre ela. O aviso do fim da história também serve: **o trilho antigo só sai se alguém tiver a tarefa de tirá-lo.** Ponha na decisão a data em que as fórmulas antigas serão apagadas dos painéis, e o nome de quem apaga.

## Quando uma rubrica atrapalha
- **Só há uma opção possível.** Contrato que vence, lei com data. Escreva o plano e os riscos. A tabela seria teatro.
- **A causa ainda é desconhecida.** Se ninguém sabe por que os números divergem, compare hipóteses, e não soluções.
- **Dá para testar as duas.** Quando experimentar custa menos do que discutir, experimente.
- **Quem decide já decidiu.** Uma rubrica usada para enfeitar uma escolha pronta gasta a confiança que a próxima vai precisar.

# agora
::: exercicio Aquecimento: a nota de não fazer nada
Um centro de saúde fictício compara três caminhos para o painel de vacinas. Os critérios são dado correto (peso 4, obrigatório, mínimo 2), custo (2) e prazo (2), com notas de 0 a 4. O fornecedor propõe um painel mais bonito: notas 1, 3 e 3. Dê notas à situação de hoje, em que o dado tem o mesmo erro, e compare.
:::
::: solucao
Hoje: dado correto 1, custo 4, prazo 4. Soma $4 + 8 + 8 = 20$. A proposta soma $4 + 6 + 6 = 16$. Ela fica **abaixo** de não fazer nada, e as duas falham no mínimo.

A conclusão para a reunião: nenhuma das duas serve, e falta uma opção que mexa no dado. Se o fornecedor disser que o painel novo ajuda a achar o erro, peça que ele mostre como, e então a nota 1 muda com motivo.
:::

::: exercicio Escreva a âncora
Reescreva a nota "4 em facilidade de uso" como um fato que outra pessoa possa verificar em uma tarde.
:::
::: solucao
Uma versão: "cinco pessoas que nunca viram o painel acham o número de matrículas do próprio curso em menos de dois minutos, sem ajuda". O 2 seria "três das cinco"; o 0, "nenhuma".

O teste de qualidade da âncora: duas pessoas que não gostam uma da outra chegariam à mesma nota? "Interface intuitiva" não passa nesse teste.
:::

::: exercicio Onde o piso vira soma
Com notas de 0 a 4 e um só critério obrigatório de mínimo 2, os outros critérios somam peso 5. (a) Que peso garantiria o piso pela soma? (b) Que parte da decisão ele ocuparia? (c) Com a escala de 0 a 10, o que acontece?
:::
::: solucao
*(a)* $w > 4 \times 5 = 20$, então 21 com pesos inteiros. *(b)* $21/26 \approx 81\%$. *(c)* $w > 50$, ou mais de 91% do total. Quanto mais fina a escala, mais o critério obrigatório precisa engolir os outros. O piso explícito faz o mesmo trabalho sem mexer em peso nenhum, em qualquer escala.
:::

::: exercicio O cache no dia de matrícula
No primeiro dia de matrícula, chegam 2.000 pessoas às 9h, no lugar de 1.200. O resto da conta da primeira passada não muda: cada uma abre um painel a cada 300 segundos, com 12 consultas de 2 segundos, e o banco aguenta 30 ao mesmo tempo. (a) Qual é o acerto mínimo do cache? (b) Ele é realista? (c) O que você propõe além do cache?
:::
::: solucao
*(a)* Chegam $2.000 \times 12 / 300 = 80$ consultas por segundo. $h^\ast = 1 - 30/(80 \times 2) = \text{81,25}\%$. Isso empata a média com o limite; para ter folga parecida com a de um dia comum, com média perto de 19, seriam 88%.

*(b)* É pouco provável. Nesse dia cada pessoa filtra o próprio curso, e a repetição cai justamente quando a carga sobe.

*(c)* Reduzir as consultas por tela, de 12 para 4, corta a carga a um terço e baixa o acerto mínimo para cerca de 44%. Publicar uma página simples com os números do dia, gerada a cada dez minutos, tira da fila quem só quer o total. E combinar o que aparece quando não couber: o último resultado, com a hora à vista.
:::

::: exercicio A dupla que engana
Acrescente ao programa das ondas um painel que usa bolsas e matrículas, com 30 aberturas. (a) A melhor dupla muda? (b) Prove que escolher sempre a métrica que mais libera painéis naquele momento pode ficar tão longe do ideal quanto se queira.
:::
::: solucao
*(a)* Não. Matrículas e bolsas passam a liberar $50 + 30 = 80$, ainda abaixo dos 160 de bolsas e custo.

*(b)* Tome um painel que usa só a métrica $a$, com 1 abertura, e outro que usa $b$ e $c$ juntas, com $X$ aberturas. Há orçamento para duas métricas. No primeiro passo, $a$ libera 1, e $b$ e $c$ sozinhas liberam 0. A regra gulosa escolhe $a$. No segundo passo, nenhuma métrica sozinha completa o painel grande. O resultado é 1; o ideal é $X$. Como $X$ pode ser qualquer número, a distância não tem limite. $\blacksquare$

O remédio prático é deixar a regra escolher **pacotes**: avaliar de uma vez o conjunto de métricas que cada painel exige.
:::

::: exercicio Conserte a fala
Reescreva em até três frases: "Eu iria de camada semântica, porque é a melhor prática e resolve a governança, e depois a gente migra os painéis."
:::
::: solucao
Uma versão: "O problema é que matrículas ativas tem duas fórmulas, então a primeira coisa que muda é a definição, e não a ferramenta. Começo por doze métricas que divergem, em três meses, e paro ali se a divergência acabar. A nota que me derruba é a de as duas ferramentas lerem a mesma definição, e eu testo isso na primeira semana."

O que mudou: "melhor prática" virou causa; "depois a gente migra" virou um escopo com ponto de parada; e apareceu o teste que faria a pessoa desistir.
:::

::: exercicio Nível de qualificação: a rubrica de quem já perdeu
O Instituto Federal do Vale do Jacuí, fictício, tem 90 painéis em uma ferramenta cujo contrato acaba em dez meses. A renovação sai pelo dobro. Chegaram estes papéis.

| Origem | O que diz |
|---|---|
| Direção | Rubrica com cinco critérios. "Atendimento ao contrato" tem peso 5; acesso das coordenações não aparece. |
| Tecnologia | "Convertemos 10 painéis em um mês. Os 90 levam nove meses." Os dez eram os mais simples. |
| Coordenações | Carta: "na última troca perdemos os relatórios de evasão por um semestre". |
| Registro de uso | 22 painéis têm 85% das aberturas. Outros 41 não foram abertos nos últimos doze meses. |
| Auditoria | Dois painéis de evasão com valores diferentes. Um deles vai para o ministério. |

A direção pede uma recomendação de uma página. (a) O que falta na rubrica? (b) O prazo da tecnologia é confiável? (c) Que caminho você propõe, com mínimos e datas? (d) O que faria você mudar de ideia?
:::
::: solucao
**Há mais de uma resposta defensável.** Esta é uma.

*(a)* Faltam três linhas. A situação de hoje, que inclui pagar o dobro. O acesso: *nenhuma coordenação fica sem os relatórios que usa*, como mínimo, porque a carta mostra que isso já aconteceu. E a definição: o painel que vai ao ministério precisa de um valor só. "Atendimento ao contrato" é um prazo, e vira mínimo com data em vez de peso 5.

*(b)* Não. Dez em um mês foi a velocidade dos simples. Se os outros forem duas vezes mais demorados, os 80 restantes levam 16 meses. O número também responde à pergunta errada: 41 painéis não foram abertos em um ano, e talvez não precisem ser convertidos.

*(c)* Primeiro mês: arquivar uma cópia dos 41, avisar os donos e dar trinta dias para alguém reclamar. Definir a evasão uma vez, com a pessoa que responde ao ministério. Meses 2 a 5: converter os 22 mais abertos, com as coordenações conferindo os próprios relatórios antes de a tela antiga sair. Meses 6 a 8: os 27 restantes. Sobram dois meses de folga. No quinto mês há uma decisão marcada: se menos de 22 estiverem aceitos, negociar já uma extensão curta para poucos usuários, e não descobrir isso no décimo.

A conta: 49 painéis a converter, dez já feitos. Se todos os dez estiverem entre eles, sobram 39, cerca de seis por mês até o oitavo. É menos do que os dez já demonstrados, com margem para os difíceis.

*(d)* Mudaria se a maioria dos dez convertidos estivesse entre os 41 sem uso; se algum dos 41 fosse exigido por lei uma vez por ano ou menos, o que o registro de doze meses pode não mostrar; ou se o fornecedor aceitasse uma extensão barata, que transforma o prazo em custo.

**Critérios de correção.** Uma boa resposta (1) avalia não mudar, com o preço dobrado; (2) transforma acesso em mínimo; (3) desconfia da amostra de painéis simples; (4) não converte o que ninguém usa, e protege o uso raro e obrigatório; (5) separa a definição da evasão da troca de ferramenta; (6) marca um ponto de decisão antes do fim. Perde pontos quem soma as notas da rubrica recebida sem questioná-la.

**Outra resposta defensável:** renovar por um ano, pagando o dobro, e usar o tempo para definir métricas primeiro. Ela é boa se o dobro for pequeno perto do custo de errar o número do ministério. Precisa vir com a data em que a segunda renovação será recusada.
:::

## A folha que Pilar levaria, pronta para copiar
| Campo | Preenchido para a Aroeira |
|---|---|
| Problema, em uma frase | "matrículas ativas" tem dois valores, e a reitoria não sabe qual dizer |
| O que não pode faltar | um nome, um valor; dá para voltar em um mês; ninguém perde acesso ao que usa |
| Situação de hoje, pela mesma régua | falha no primeiro; passa nos outros dois |
| Opções, com quem perde em cada uma | camada mínima, camada completa, cache, troca, como está |
| A nota que me derruba, e o teste | as duas ferramentas leem a mesma definição? uma semana, uma pessoa |
| Primeira entrega | matrículas, em trinta dias, com dona e data |
| Ponto de parada | três meses: se a divergência acabou, não continuar por hábito |
| O que será apagado, quando e por quem | as fórmulas antigas nos painéis da onda, no fim de cada onda |
| O que me faria refazer esta folha | contrato que acaba, regra nova do ministério, ferramenta que não lê a definição |

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Pôr a situação de hoje como uma linha da tabela muda a escolha de quem avalia opções de arquitetura?

**Desenho.** Sessenta pessoas que trabalham com dados recebem o mesmo caso fictício, com três opções e quatro critérios. Metade, por sorteio, recebe a tabela com uma quarta linha, "deixar como está", já com notas. Todas dão a recomendação e escrevem o motivo.

**Medidas.** Quantas escolhem a opção que não resolve o problema. Quantas pedem uma opção nova. Se citam o defeito original no motivo.

**Análise.** Diferença de proporções com intervalo. Com trinta por grupo, só diferenças grandes aparecem: por exemplo, 50% contra 15%. Trate como piloto e publique o resultado mesmo se for nulo.

**Ameaças à validade.** Uma linha a mais também dá mais tempo de leitura; um terceiro grupo com uma linha neutra ajudaria a separar os efeitos. Voluntárias de uma comunidade não representam comitês de verdade. As notas prontas podem sugerir a resposta, e um segundo estudo deveria pedir que a pessoa as preencha.

# lembrar
## O que está firme e o que é aposta
**Firme**, porque se demonstra: um mínimo não cabe em um peso razoável, e dois mínimos não cabem em peso nenhum; escolher as métricas que liberam mais painéis é difícil no caso geral; existe um acerto de cache abaixo do qual a conta não fecha.

**Observado, com pouca gente ou em um lugar só:** a perda de acesso e de contato depois de uma integração total; a inversão de desempenho conforme o volume; a definição formal que ajuda máquinas a acertar mais.

**Aposta:** que a camada comum da Aroeira chegue a 3 em "um número só". Foi por isso que Pilar marcou o teste para a primeira semana.

## Debates que continuam
**Definir no centro ou nas áreas?** A definição única reduz a divergência e cria uma fila. A definição por área corre mais e volta a divergir. Os textos lidos aqui descrevem os ganhos da centralização pelo olhar de quem construiu a camada [@boucher2019; @hyde2024]. Não encontramos, nesta busca, um estudo independente que medisse as duas formas lado a lado.

**A definição deve morar no banco ou em um serviço à parte?** Hyde e Fremlin defendem o próprio SQL, porque todo mundo já fala a língua [@hyde2024, seção 1]. Quem vende camadas separadas argumenta que uma empresa tem mais de um banco. As duas posições têm interesse no resultado. A pergunta que decide é da casa: quantos motores precisam ler a mesma métrica?

## Problemas em aberto
- **Quanto custa a divergência?** Todo mundo a sente, e quase ninguém a mede. *Como investigar:* registrar por um trimestre, em algumas organizações, as horas gastas conciliando números antes de reuniões. *Ameaça:* quem registra passa a conciliar menos, ou a notar mais.
- **A rubrica melhora a decisão ou só a explicação dela?** *Como investigar:* acompanhar decisões de plataforma por dois anos, com e sem régua escrita antes, e comparar quantas foram refeitas. *Ameaça:* equipes organizadas usam rubrica e também decidem melhor por outros motivos.
- **Quem perde acesso depois de uma integração?** O estudo de Curran ouviu quatro pessoas [@curran2012]. *Como investigar:* comparar, antes e depois, as permissões e as consultas de cada cargo. O registro já existe em quase todo banco.
- **A orientação para o Censo elimina a divergência dentro das instituições?** Ferreira propôs um manual para as coordenações da universidade baiana [@ferreira2018]. *Como investigar:* medir as correções enviadas antes e depois do uso do manual.

## O que faria esta aula mudar de conselho
- Se as ferramentas de análise passassem a ler definições umas das outras por um padrão aberto, a camada separada perderia boa parte do motivo.
- Se um estudo mostrasse que equipes com piso explícito recusam opções boas com frequência, por causa de notas incertas, o piso passaria a valer só depois do teste.
- Se a troca de ferramenta ficasse quase gratuita, com conversão automática e volta garantida, o zero de "voltar atrás" sumiria, e a opção de Vânia mereceria outra tarde.

## Na segunda-feira
1. Pegue a última decisão de plataforma da sua equipe e dê notas a "deixar como está". Compare.
2. Ache um número com dois valores. Escreva as duas definições em uma linha cada. Pergunte se as duas podem existir com nomes diferentes.
3. Em cada nota da sua próxima tabela, escreva M, R ou P. Escolha o P que mais pode derrubar você e marque o teste.
4. Conte quantos painéis ninguém abriu em um ano, e pergunte por eles antes de migrá-los.
5. Escreva o nome de quem perde acesso com a mudança. Ligue para essa pessoa.

## Para uma banca, em quatro frases
"O defeito está na definição, então a primeira coisa que muda é a definição. O cache tira a mesma nota que não fazer nada, e a troca não tem volta; por isso ficam de fora agora. Começo por doze métricas em três meses, e paro ali se a divergência acabar. A suposição que me derruba é as duas ferramentas lerem a mesma definição: em uma semana eu volto com a resposta."
