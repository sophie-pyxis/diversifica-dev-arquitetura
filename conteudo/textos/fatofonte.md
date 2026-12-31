# ideia
## O banco não guarda o fato, guarda alguém dizendo o fato
A parte curta trata "a biblioteca abre às 9h" como um fato. Olhe de novo para a linha gravada: ela traz também "cartaz da porta" e "10 de janeiro". O que o banco sabe, a rigor, não é o horário. É que **um cartaz dizia 9h em 10 de janeiro**. A biblioteca pode ter aberto às 9h15 naquele dia, e a linha continua correta.

::: definicao Fato registrado
Um **fato registrado** é uma afirmação com o seu contexto: *sobre* o quê, *assunto*, *valor*, *fonte* (quem afirma), *vale desde* (quando passou a ser assim no mundo), *anotado em* (quando nós soubemos) e *situação* (confirmado, pendente, retirado). O **valor vigente** não é gravado: é calculado, por uma regra escrita, a partir dos fatos registrados.
:::

A distinção muda o que conta como erro. Se a biblioteca abre às 10h e a linha diz "cartaz, 9h", o cartaz errou, e o registro acertou. Apagar a linha destruiria a única prova de que o cartaz estava errado. O registro só erra de verdade quando atribui a alguém algo que a pessoa não disse.

Pesquisadores propuseram algo parecido para a ciência em 2010. Paul Groth, Andrew Gibson e Jan Velterop deram o nome de **nanopublicação** à menor unidade que se publica: uma afirmação central, com o contexto associado a ela. O motivo é prático. A mesma afirmação repetida em muitos lugares torna difícil saber de quem ela é e quanto vale [@groth2010]. Lemos o resumo. Uma tabela com fonte e data é uma nanopublicação sem o nome.

## "De onde veio" são três perguntas
Peter Buneman, Sanjeev Khanna e Wang-Chiew Tan separaram duas delas em 2001, para bancos de dados. **Por que** este dado está aqui? São os registros que influíram na sua presença. **De onde** ele foi copiado? É o lugar exato de que o valor saiu [@buneman2001, p. 1 e 2 do manuscrito]. O exemplo deles é uma lista de quem ganha acima da média. Todos os salários explicam *por que* Maria aparece, porque mudar qualquer um muda a média. O telefone dela veio *de* um campo só.

| Pergunta | Na biblioteca | Para que serve |
|---|---|---|
| De onde foi copiado? | do cartaz da porta | conferir o valor |
| Por que está valendo? | porque é o mais novo entre os confirmados | conferir a **regra** |
| Quem responde pelo registro? | Rute, que leu o cartaz e digitou | conferir a cópia |

A terceira linha é a que mais falta. O padrão de procedência do W3C tem lugar para ela: a descrição da origem é, ela mesma, uma coisa com autor e data, e por isso se pode perguntar pela procedência da procedência [@provdm, seção 2.2.2]. Se o cartaz dizia 9h30 e a tabela diz 9h, a fonte está certa e a cópia não. Sem o nome de quem anotou, a biblioteca leva a culpa.

A linhagem entre tabelas, com milhões de linhas e nenhuma pessoa, é assunto de [aula:catalogo]. Aqui cada linha é uma afirmação que alguém poderia contestar.

## O arquivo de papel já sabia que separar da origem estraga
Em 1841, uma instrução do ministério do Interior da França mandou reunir os papéis **pela origem**, e não pelo assunto. É o princípio de respeito aos fundos. Francisco Cougo Junior, da Universidade Federal de Santa Maria, foi ler o texto original e traduziu um trecho que parece escrito para quem desenha tabelas. O rascunho de uma carta e a carta não ficam no mesmo fundo. O rascunho pertence a quem o escreveu, e a carta, a quem a recebeu [@cougo2018, p. 350]. São duas afirmações sobre o mesmo assunto, com donos diferentes.

A mesma instrução já resolvia o caso do papel que interessa a dois lugares: guarde-o em um só, e deixe no outro uma **nota de referência** [@cougo2018, p. 352]. É a chave estrangeira, com 180 anos.

A ideia tem crítica. O artigo registra a opinião de que a instrução foi pouco mais que uma regra para orientar funcionários sem formação, à qual se deu depois um ar de teoria [@cougo2018, p. 356]. Para nós, tanto faz a intenção. O que se aproveita é o alerta: quem copia o telefone da biblioteca para uma lista de "telefones úteis" ganha uma lista melhor de consultar e perde o que permitia julgá-la. Guarde a afirmação junto da origem, e deixe a lista por tema ser uma consulta.

## Quatro regras para quando os fatos discordam
A parte curta usou uma regra: entre os confirmados, vale o mais novo. Ela não é a única, e cada uma tem um defeito com nome.

| Regra | Funciona quando | Falha quando |
|---|---|---|
| **O mais novo** | o mundo muda e as fontes são igualmente boas | a notícia mais nova é um boato |
| **A fonte de maior confiança** | uma fonte é responsável pelo assunto | ela é boa e está atrasada |
| **A maioria** | as fontes são independentes | elas copiam umas das outras |
| **Alguém decide** | o caso é raro e caro | há mil casos por dia |

Essa família de problemas se chama **fusão de dados**. Jens Bleiholder e Felix Naumann a definem como juntar vários registros da mesma coisa do mundo em uma representação única, consistente e limpa, e observam que a maioria dos sistemas comerciais da época parava antes desse passo [@bleiholder2009]. Também é um resumo. Esta aula acrescenta uma ressalva: a representação única é para **ler**. O que se guarda são as afirmações que discordam.

## O que fica com as aulas vizinhas
- Julgar se uma fonte presta, antes de anotá-la: [aula:avaliarfonte].
- Escrever em um texto o que é fonte, conta ou hipótese: [aula:tresmarcas].
- Refazer uma decisão porque a fonte mudou: [aula:corrigirfonte].
- Versões de uma dimensão, para relatórios: [aula:scd].
- Qual **sistema** manda em um dado: [aula:fonteverdade].

Aqui o assunto é a tabela: o que ela precisa guardar, que regra calcula o valor vigente, e o que essa regra faz quando uma fonte erra, envelhece ou pede para sair.

# imagine
## Os dois papéis no poste acertam na data e escondem quem os leu
A comparação com o ponto de ônibus acerta no principal. Com nome e data, o papel velho deixa de ser um erro e vira explicação.

Ela engana em três pontos.

**No poste, a data de colar e a de valer parecem a mesma.** Um papel colado em 20 de março pode dizer "a partir de 2 de abril". Quem só anota uma data vai errar por treze dias, para um lado ou para o outro.

**O papel mais novo pode ser de outra pessoa.** Um passageiro cansado escreve à mão, em maio, "mentira, passa às 8h". É o mais recente. Talvez seja também o mais verdadeiro. A data sozinha não decide, e o logotipo sozinho também não.

**O poste não anota quem parou de olhar.** Um papel de janeiro que continua ali em junho pode estar confirmado todos os dias ou esquecido há meses. Os dois casos têm a mesma aparência.

# preveja
## "Eu lembro quem me contou"
É a previsão que faz as pessoas não anotarem a fonte. Marcia Johnson, Shahin Hashtroudi e Stephen Lindsay reuniram a pesquisa sobre como a memória atribui uma lembrança à sua origem. Pelo resumo, que é o que lemos, a origem não vem gravada como uma etiqueta: a pessoa a **deduz** de qualidades da lembrança, com critérios que variam, e o processo erra. Entre os fenômenos ligados a isso estão a familiaridade atribuída à causa errada e a incorporação de ficção ao fato [@johnson1993].

A lição para uma tabela é modesta e forte. O valor "10h" você talvez lembre em junho. Quem disse, você vai reconstruir, e com a mesma segurança. Anote no momento em que ouve.

## "Se a maioria das fontes diz, está certo"
Xian Li e colegas foram conferir, com dados que todos imaginavam limpos. Juntaram o que dezenas de páginas diziam sobre ações da bolsa e sobre voos, e compararam com valores de referência. Aposte antes de ler: em que parte dos itens as páginas davam mais de um valor?

Em 70% [@li2012, p. 1 do PDF]. Entre as páginas de ações, a exatidão ia de 54% a 97%, fora uma que tinha parado de atualizar e acertava 6%; a média era 86% [@li2012, p. 5 do PDF]. Nas de voos, a média era 80% [@li2012, p. 6 do PDF].

E a maioria? Só 70% dos valores corretos eram ditos por mais da metade das páginas. Mais de 10% deles nem sequer tinham mais adeptos do que o valor errado [@li2012, p. 1 do PDF]. São dois assuntos, em inglês, medidos em 2011, e a referência das ações era ela mesma um voto entre cinco páginas conhecidas. O que se transporta é a ordem de grandeza da surpresa: em dados públicos, importantes e baratos de conferir, discordar era o normal.

O motivo da discordância também merece uma aposta. Em ações, 46% dos casos examinados eram diferença de **significado**: o mesmo nome de campo para períodos diferentes. Dado velho explicava 34% [@li2012, p. 4 a 6 do PDF]. Antes de decidir quem está certo, confira se falam da mesma coisa. Esse é o assunto de [aula:semantica].

## "Sumiu da lista, então acabou"
Xin Luna Dong, Laure Berti-Equille e Divesh Srivastava acompanharam doze guias de restaurantes de Manhattan, uma vez por semana, durante oito semanas. Em 467 casos, algum guia tirou um restaurante da lista. Eles telefonaram para todos. Quantos tinham mesmo fechado?

Foram 280, ou 60% [@dong2009, p. 9 do PDF]. Em quatro de cada dez, o restaurante atendeu o telefone. **Parar de dizer uma coisa não é dizer o contrário.** Para a tabela da biblioteca, a página que deixou de mostrar o horário não informa que ela fechou. Se o silêncio importa, ele merece uma linha própria: "site: horário não aparece mais, visto em 3/6".

Os mesmos dados mostram o preço da prudência. Quando a regra passou a exigir que pelo menos dois guias tirassem o restaurante da lista, 94% das conclusões ficaram certas, e só 34% dos fechados foram achados [@dong2009, tabela 6]. Exigir confirmação troca erro por atraso. A próxima parte põe essa troca em uma conta.

# rodar
## A mesma pergunta tem outra resposta conforme o dia em que se sabia
A função da aula recebe um dia. Falta o segundo. Suponha que a direção mudou o horário em 2 de abril e só avisou no dia 15. E que, em 20 de maio, a portaria contou que em março a biblioteca já abria às 8h.

::: experimento Dois dias em cada pergunta
A coluna `sabendo_ate` diz até onde ia o nosso conhecimento. Preveja as quatro respostas antes de olhar.
```sql rodar
CREATE TABLE fato (id INT, valor VARCHAR, fonte VARCHAR,
                   vale_desde DATE, anotado_em DATE);
INSERT INTO fato VALUES
  (1, '9h',  'cartaz',   '2026-01-10', '2026-01-10'),
  (2, '10h', 'direção',  '2026-04-02', '2026-04-15'),
  (3, '8h',  'portaria', '2026-03-01', '2026-05-20');
CREATE TABLE pergunta (dia DATE, sabendo_ate DATE);
INSERT INTO pergunta VALUES
  ('2026-04-10', '2026-04-10'), ('2026-04-10', '2026-04-30'),
  ('2026-03-15', '2026-04-30'), ('2026-03-15', '2026-05-31');

SELECT p.dia, p.sabendo_ate,
       arg_max(f.valor, (f.vale_desde, f.anotado_em)) AS valor,
       arg_max(f.fonte, (f.vale_desde, f.anotado_em)) AS fonte
FROM pergunta AS p JOIN fato AS f
  ON f.vale_desde <= p.dia AND f.anotado_em <= p.sabendo_ate
GROUP BY p.dia, p.sabendo_ate ORDER BY p.dia, p.sabendo_ate;
```
:::

Sobre 10 de abril, quem perguntou naquele dia ouviu 9h, e quem perguntou no fim do mês ouviu 10h. As duas respostas estão certas. Uma é o que se sabia, e a outra é o que se passou a saber. As aulas [aula:fato] e [aula:sourcing] mostram esse par em vendas e em saldos. Aqui interessa uma propriedade que elas supõem: **a primeira resposta precisa continuar sendo a mesma para sempre.**

```svg alt="Plano com o dia em que se anotou na horizontal e o dia de que se fala na vertical. Quatro perguntas marcadas: as sobre 10 de abril dão 9h e depois 10h; as sobre 15 de março dão 9h e depois 8h" legenda="Escolha uma linha, que é o dia de que se fala, e ande para a direita, que é saber mais. O valor muda sem que o passado tenha mudado."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="14" y="24" font-size="15" fill="#a9b7c6">fala do dia</text><rect x="100" y="44" width="80" height="70" fill="#1e3a5f" stroke="#6aaeff" stroke-width="2"/><rect x="180" y="44" width="200" height="70" fill="#123a2e" stroke="#34d399" stroke-width="2"/><rect x="100" y="130" width="180" height="70" fill="#1e3a5f" stroke="#6aaeff" stroke-width="2"/><rect x="280" y="130" width="100" height="70" fill="#3b3413" stroke="#facc15" stroke-width="2"/><g font-size="20" font-weight="700" text-anchor="middle"><text x="140" y="86" fill="#6aaeff">9h</text><text x="280" y="86" fill="#34d399">10h</text><text x="190" y="172" fill="#6aaeff">9h</text><text x="330" y="172" fill="#facc15">8h</text></g><g font-size="15" fill="#e6edf3"><text x="14" y="84">10 abr</text><text x="14" y="170">15 mar</text></g><path d="M100 216H384M376 210l8 6-8 6" stroke="#64748b" stroke-width="3" fill="none"/><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="180" y="240">15 abr</text><text x="280" y="240">20 mai</text><text x="230" y="262">dia em que ficamos sabendo</text></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M110 104H370"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M110 190H370"/></circle></svg>
```

::: teorema A resposta antiga só se repete se ninguém escreve no passado
Suponha uma tabela em que linhas são acrescentadas e nunca mudadas nem apagadas, e em que `anotado_em` é sempre o dia da inclusão. Então, para qualquer dia $k$ já encerrado, a resposta a "o que valia no dia $d$, sabendo até $k$?" é igual hoje e no fim do dia $k$. Se, ao contrário, alguém puder incluir uma linha com `anotado_em` anterior ao dia da inclusão, existe uma pergunta cuja resposta muda.
:::
::: demonstracao
**Repete.** A resposta depende só das linhas com `anotado_em` $\le k$. As que existiam no fim do dia $k$ continuam lá, iguais. As incluídas depois têm `anotado_em` $> k$ e não entram. O conjunto usado é o mesmo, e a regra é a mesma.

**Muda.** Seja $r$ a linha vigente para um par $(d, k)$. Inclua hoje uma linha com valor diferente, a mesma data de vigência de $r$ ou uma posterior que não passe de $d$, e `anotado_em` igual a $k$, vencendo o desempate. A resposta para $(d, k)$ passa a ser a nova.
:::

Duas consequências. `anotado_em` tem de ser preenchido **pelo sistema**, e nunca por quem digita. E quem quer registrar "eu já sabia disso em março" escreve isso como outra afirmação, com a data de hoje. É desagradável, e é o que separa um registro de uma versão conveniente do passado.

## "O mais novo vale" se cala quando há empate
A regra da aula usa `max` pela data. Se duas fontes falam do mesmo dia, o resultado depende de qual linha chegou primeiro.

::: experimento Três avisos, seis ordens de chegada
A direção diz 10h e o site diz 11h, os dois para 2 de abril. O programa testa todas as ordens de chegada e mostra os finais possíveis.
```python rodar
from itertools import permutations

chegadas = [
    ("10h", "2026-04-02", "direção"),
    ("11h", "2026-04-02", "site"),
    ("9h", "2026-01-10", "cartaz"),
]


def resultados(vence):
    finais = set()
    for ordem in permutations(chegadas):
        atual = ordem[0]
        for novo in ordem[1:]:
            if vence(novo, atual):
                atual = novo
        finais.add(atual[0])
    return sorted(finais)


peso = {"direção": 2, "site": 1, "cartaz": 1}
print("só a data:     ", resultados(lambda n, a: n[1] > a[1]))
print("data ou igual: ", resultados(lambda n, a: n[1] >= a[1]))
print("data e fonte:  ", resultados(lambda n, a: (n[1], peso[n[2]]) > (a[1], peso[a[2]])))
```
:::

Com a data sozinha, a tabela pode terminar em 10h ou em 11h, com os mesmos três avisos. Trocar `>` por `>=` só muda quem ganha. O conserto é um critério que nunca empate entre linhas diferentes: a data, depois o peso da fonte e, por último, o número da linha. O desempate não precisa ser sábio. Precisa ser **escrito**, para que duas pessoas cheguem ao mesmo valor. Quando duas fontes fortes empatam com valores diferentes, a parte curta tem razão: mostre o conflito e pergunte à dona do assunto.

## Quando uma fonte pior, e mais nova, deve ganhar
A direção informou o horário há cinco meses. Ontem, um frequentador disse outro. Em quem acreditar? Depende de três coisas: quanto cada um acerta, há quanto tempo a direção falou e com que frequência esse assunto muda.

Suponha que mudanças cheguem ao acaso, uma a cada $m$ dias em média. Um valor que era certo há $\Delta$ dias continua atual com probabilidade $q = e^{-\Delta/m}$.

::: teorema O dia da virada
A fonte antiga acertava com probabilidade $a$ quando falou, a nova acerta com probabilidade $b$ hoje, os erros são independentes, e as duas dizem valores diferentes. Então a nova tem mais chance de estar certa se, e somente se,
$$ b > a\,e^{-\Delta/m} \quad\Longleftrightarrow\quad \Delta > m \ln\frac{a}{b} $$
:::
::: demonstracao
Chame de $p = a\,e^{-\Delta/m}$ a chance de o valor antigo ser o atual. Os valores são diferentes, então no máximo um está certo. A chance de ser só o antigo é $p(1-b)$, e a de ser só o novo é $b(1-p)$. O novo ganha quando $b(1-p) > p(1-b)$. Os termos $bp$ se cancelam, e sobra $b > p$. Tomar logaritmos dá a segunda forma.
:::

::: experimento A direção contra o frequentador
A fonte antiga acerta 98%, e a nova, 80%. São números inventados. A segunda parte sorteia 40 mil casos e olha só os que discordam.
```python rodar
from math import exp, log
import random


def dia_da_virada(antiga, nova, anos_entre_mudancas):
    return 365 * anos_entre_mudancas * log(antiga / nova)


for anos in (0.5, 2, 10):
    dias = dia_da_virada(0.98, 0.80, anos)
    print(f"muda a cada {anos:>4} anos: o novo ganha após {dias:4.0f} dias")


def simular(dias, antiga=0.98, nova=0.80, anos=2, vezes=40_000):
    sorteio = random.Random(3)
    ainda = exp(-dias / (365 * anos))
    velho = novo = 0
    for _ in range(vezes):
        a = sorteio.random() < antiga * ainda
        b = sorteio.random() < nova
        velho += a and not b
        novo += b and not a
    return velho / (velho + novo)


print("\nquando discordam, a antiga está certa em:")
for dias in (0, 60, 148, 365):
    print(f"  {dias:3} dias: {simular(dias):.0%}")
```
:::

Com um horário que muda a cada dois anos, a direção ganha por cinco meses, e depois perde. O número que manda não é a qualidade das fontes. É o **ritmo do assunto**. Um telefone que muda a cada dez anos aguenta dois anos sem confirmação. Um plantão que muda a cada semestre não aguenta dois meses.

```svg alt="Uma curva que desce de 98% e cruza no dia 148 uma reta horizontal em 80%" legenda="A linha azul é a direção envelhecendo; a verde é o frequentador de hoje. Antes do dia 148 confie na antiga, depois na nova. Confirmar de novo leva a azul de volta ao começo."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M50 30V210H388" stroke="#64748b" stroke-width="3" fill="none"/><path d="M50 74H380" stroke="#34d399" stroke-width="3" stroke-dasharray="8 5"/><polyline points="50,43 66,48 83,52 100,57 116,61 132,65 149,69 166,72 182,76 198,80 215,83 232,87 248,90 264,93 281,96 298,100 314,103 330,105 347,108 364,111 380,114" stroke="#6aaeff" stroke-width="4" fill="none"/><path d="M172 74V210" stroke="#facc15" stroke-width="2" stroke-dasharray="4 4"/><circle cx="172" cy="74" r="7" fill="#facc15"/><g font-size="15"><text x="66" y="32" fill="#6aaeff">98%</text><text x="300" y="66" fill="#34d399">nova, 80%</text><text x="290" y="136" fill="#6aaeff">antiga</text><text x="172" y="232" fill="#facc15" text-anchor="middle">dia 148</text><text x="380" y="232" fill="#a9b7c6" text-anchor="end">dia 400</text><text x="50" y="252" fill="#a9b7c6">chance de o valor ser o atual</text></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M50 43 L66 48 L83 52 L100 57 L116 61 L132 65 L149 69 L166 72 L182 76 L198 80 L215 83 L232 87 L248 90 L264 93 L281 96 L298 100 L314 103 L330 105 L347 108 L364 111 L380 114"/></circle></svg>
```

::: limite O que a conta não garante
Ela supõe mudança ao acaso e erros independentes. Um horário escolar muda em fevereiro, e não em qualquer dia. Um boato e um engano costumam ter a mesma causa. E a conta pesa a chance de acertar, e não o estrago de errar: para uma alergia em um prontuário, a pergunta nunca é "qual é mais provável?". Use a fórmula para decidir **quando reconfirmar**, e não para escolher sozinha.
:::

Confirmar de novo zera o relógio. Por isso, reler o cartaz e achar o mesmo 9h é um acontecimento, e merece uma linha com data. Quem só anota mudanças não distingue "continua assim" de "ninguém olhou". O intervalo de releitura tem uma conta própria em [aula:corrigirfonte].

# linhas
## Oito colunas, e o que cada uma impede
| Coluna | Regra | O que impede |
|---|---|---|
| sobre, assunto | nomes de uma lista, e não texto livre | "horário" e "abre às" virarem dois assuntos |
| valor | como a fonte disse | corrigir a fonte em silêncio |
| fonte | obrigatória | "alguém falou" |
| vale desde | da fonte; pode faltar, e então se diz | confundir com o dia da anotação |
| anotado em | do sistema | escrever no passado |
| anotado por | do sistema | a cópia errada virar erro da fonte |
| situação | confirmado, pendente, retirado | o boato virar verdade pela data |
| corrige | número da linha corrigida | duas versões do mesmo dia sem explicação |

A última merece um exemplo. A direção avisou 10h em 15 de abril. No dia 20, disse que se enganou: era 10h30, desde o mesmo dia 2. **O horário não mudou. Mudou o que sabíamos dele.** Duas linhas soltas pareceriam uma mudança que nunca houve.

::: experimento O valor vigente é uma consulta
A linha 3 corrige a 2. A linha 4 é o comentário de rua do seu desafio.
```sql rodar
CREATE TABLE fato (id INT, assunto VARCHAR, valor VARCHAR,
  fonte VARCHAR NOT NULL, situacao VARCHAR, vale_desde DATE,
  anotado_em DATE, corrige INT);
INSERT INTO fato VALUES
  (1, 'horario', '9h',  'cartaz', 'confirmado', '2026-01-10',
      '2026-01-10', NULL),
  (2, 'horario', '10h', 'direção', 'confirmado', '2026-04-02',
      '2026-04-15', NULL),
  (3, 'horario', '10h30', 'direção', 'confirmado', '2026-04-02',
      '2026-04-20', 2),
  (4, 'horario', 'fechou', 'rua', 'pendente', '2026-06-05',
      '2026-06-05', NULL);
CREATE VIEW vale_hoje AS
SELECT assunto, valor, fonte, vale_desde FROM fato AS f
WHERE situacao = 'confirmado'
  AND NOT EXISTS (SELECT 1 FROM fato AS c WHERE c.corrige = f.id)
QUALIFY row_number() OVER (PARTITION BY assunto
        ORDER BY vale_desde DESC, anotado_em DESC, id DESC) = 1;

SELECT 'vale' AS lista, valor, fonte FROM vale_hoje
UNION ALL
SELECT 'pendente', valor, fonte FROM fato
WHERE situacao = 'pendente' ORDER BY lista DESC;
```
:::

Repare no `NOT NULL` da fonte. Uma linha sem fonte é recusada na entrada, antes de virar um número em um painel. E repare no que a visão **não** responde: ela diz o que vale hoje. Para uma pergunta sobre abril, a correção também precisa passar pelo filtro de `anotado_em`, porque no dia 18 ninguém sabia dela.

## O padrão SQL tem metade disto pronto
Desde 2011, o padrão SQL prevê tabelas com períodos. Krishna Kulkarni e Jan-Eike Michels descrevem os dois tipos: o **período de aplicação**, quando a linha é tida como verdadeira no mundo, e o **período de sistema**, quando ela esteve gravada no banco [@kulkarni2012, p. 2 do PDF]. Uma tabela pode ter os dois, e a consulta diz em que dia do mundo e em que dia do banco quer olhar [@kulkarni2012, p. 8 e 9 do PDF].

Três detalhes evitam surpresa.

- O fim do período **não** está incluído. De 10 de janeiro a 2 de abril quer dizer até 1º de abril [@kulkarni2012, p. 2 do PDF].
- Em uma tabela com período de sistema, `DELETE` não apaga: encerra o período, e a linha vira história [@kulkarni2012, p. 7 do PDF]. Quem precisa apagar de verdade, por lei, tem de usar outro caminho.
- O padrão cuida de *quando*. **De quem** não entra. A fonte e a situação continuam sendo colunas suas.

Os produtos adotam partes diferentes disso. Confira a documentação do seu antes de prometer. Na Universidade de São Paulo, Solange Nice Alves de Souza já propunha em 1998 um modelo de objetos com quatro marcas de tempo por atributo, início e fim no mundo e início e fim no banco [@souza1998]. Lemos o resumo. É a mesma cruz de dois eixos, treze anos antes do padrão.

## Quando uma fonte cai, o que cai junto
Fatos apoiam outros fatos. "O projeto está em risco" foi concluído do custo e do prazo. Se a planilha do custo estava errada, a conclusão cai. E se houver outro caminho até ela?

Jon Doyle deu nome a programas que cuidam disso em 1979, em um artigo sobre sistemas de manutenção da verdade [@doyle1979]. Dele só vimos a ficha, e o que segue é construção desta aula. Cada afirmação lista os **caminhos** que a sustentam. Um caminho vale quando tudo o que ele pede vale.

::: experimento Dois boatos que se citam
O `boato_a` se apoia no `boato_b`, e o contrário também. Além disso, o `boato_a` veio da planilha. Preveja o que sobra quando a planilha é retirada.
```python rodar
apoios = {  # cada caminho pede tudo o que está entre chaves
    "prazo": [{"ata"}, {"telefonema"}],
    "custo": [{"planilha"}],
    "risco": [{"custo", "prazo"}],
    "boato_a": [{"boato_b"}, {"planilha"}],
    "boato_b": [{"boato_a"}],
}


def de_baixo_para_cima(fontes):
    vale = set(fontes)
    while True:
        novas = {
            a
            for a, caminhos in apoios.items()
            if a not in vale and any(c <= vale for c in caminhos)
        }
        if not novas:
            return sorted(vale - set(fontes))
        vale |= novas


def so_tirando(fontes):
    vale = set(apoios) | set(fontes)
    while True:
        caem = {a for a in vale if a in apoios and not any(c <= vale for c in apoios[a])}
        if not caem:
            return sorted(vale - set(fontes))
        vale -= caem


todas = {"ata", "telefonema", "planilha"}
print("com tudo:         ", de_baixo_para_cima(todas))
resto = todas - {"planilha"}
print("caiu a planilha:")
print("  de baixo p/ cima:", de_baixo_para_cima(resto))
print("  só tirando:      ", so_tirando(resto))
```
:::

A primeira função começa nas fontes e sobe. A segunda começa com tudo e vai tirando o que perdeu apoio. As duas concordam sobre o custo e o risco. Discordam sobre os boatos: cada um continua "apoiado" pelo outro, e quem só tira nunca acha por onde começar.

```svg alt="À esquerda, o prazo ligado à ata e ao telefonema, que estão no chão. À direita, dois boatos com setas um para o outro e a ligação com a planilha cortada" legenda="Siga as setas de baixo para cima. O prazo ainda tem chão. Os boatos só têm um ao outro: sem a planilha, nada os segura."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M10 214H390" stroke="#64748b" stroke-width="3"/><text x="200" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">o chão: as fontes</text><rect x="50" y="50" width="100" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="100.0" y="73" text-anchor="middle" font-size="15" fill="#e6edf3">prazo</text><rect x="10" y="172" width="70" height="36" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="45.0" y="195" text-anchor="middle" font-size="15" fill="#e6edf3">ata</text><rect x="92" y="172" width="96" height="36" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="140.0" y="195" text-anchor="middle" font-size="15" fill="#e6edf3">telefonema</text><rect x="222" y="50" width="76" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="260.0" y="73" text-anchor="middle" font-size="15" fill="#e6edf3">boato A</text><rect x="316" y="50" width="76" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="354.0" y="73" text-anchor="middle" font-size="15" fill="#e6edf3">boato B</text><rect x="208" y="172" width="104" height="36" rx="6" fill="#17202c" stroke="#64748b" stroke-width="2.5"/><text x="260.0" y="195" text-anchor="middle" font-size="15" fill="#e6edf3">planilha</text><path d="M247 138L265 156M265 138L247 156" stroke="#fb8b8b" stroke-width="4"/><g fill="none" stroke="#a9b7c6" stroke-width="2.5"><path d="M50 170L84 92M76.300 97L84 92L85 101"/><path d="M136 170L114 92M111 101L114 92L121 98"/><path d="M262 40C272 14 342 14 352 42M344 37L352 42L354 33"/><path d="M352 94C342 122 272 122 262 94M260 103L262 94L270 99"/><path d="M256 168L256 126" stroke="#64748b" stroke-dasharray="4 5"/></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M262 40C272 14 342 14 352 42V94C342 122 272 122 262 94Z"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3s" repeatCount="indefinite" path="M50 170L84 92"/></circle></svg>
```

::: teorema Subir das fontes nunca aceita um círculo sem chão
Seja $S$ um conjunto de fontes e $V$ o conjunto obtido subindo delas até nada novo aparecer. (a) Todo conjunto que contém $S$ e contém cada afirmação cujos apoios ele contém também contém $V$. (b) Se nenhum caminho de um grupo $C$ de afirmações se completa sem usar alguma afirmação de $C$, então nenhuma delas está em $V$.
:::
::: demonstracao
**(a)** Seja $W$ um conjunto assim. Ele contém $S$. Se contém tudo o que foi aceito até uma rodada, contém também o que a rodada seguinte aceita, porque os apoios estão nele. Por indução, contém $V$.

**(b)** Suponha que alguma afirmação de $C$ esteja em $V$, e olhe a primeira rodada em que isso ocorreu. A afirmação entrou porque um caminho dela estava completo **antes** daquela rodada. Esse caminho usa alguma afirmação de $C$, que já estaria aceita. Então aquela não era a primeira rodada. Contradição.
:::

O item (a) diz que $V$ é o menor conjunto coerente com as regras. Em bancos dedutivos, isso é a semântica usual: o menor ponto fixo, que Abiteboul, Hull e Vianu constroem com essa subida [@abiteboul1995, p. 283 e 284]. A justificativa deles serve para a sua tabela: tomar como verdadeiro só o que **pode ser provado** a partir do que foi gravado [@abiteboul1995, p. 282].

Na prática, retirar uma fonte é refazer a subida sem ela. Sai mais caro do que apagar linhas, e é o único dos dois jeitos que percebe o círculo. Dois relatórios que se citam, uma ficha que cita o painel e um painel que cita a ficha: antes de retirar uma fonte, pergunte de cada conclusão "por qual caminho isto ainda chega ao chão?".

# quebre
## Uma lista de mortos em que "verificado" quer dizer "não confira"
O `KeyError` da aula grita. O defeito mais caro de um campo de fonte é silencioso: a palavra está lá, e quem lê entende outra coisa.

A previdência dos Estados Unidos mantém um registro nacional de óbitos, usado para encerrar benefícios. Ele recebe avisos de muita gente, e o manual da agência, na versão de 22 de dezembro de 2026, os separa por **quem avisou** [@poms2026]:

| O que chegou | Como a equipe chama | O que o manual manda fazer |
|---|---|---|
| certidão ou documento equivalente | óbito *provado* | aceitar |
| aviso de parente, representante ou outra pessoa próxima | óbito *verificado* | **não verificar** |
| aviso de um vizinho, de outra agência ou de um serviço estadual | óbito *alegado* | verificar antes de encerrar um benefício |

A segunda linha é a armadilha. Naquele registro, "verificado" descreve a confiança em quem falou, e não uma conferência feita. Para quem não recebe benefício, o manual aceita o aviso sem mais verificação, desde que a pessoa se identifique e traga os dados. Se ela se recusa a dizer quem é, o aviso não entra [@poms2026].

A escolha faz sentido. Confirmar cada morte com uma visita custaria caro, e a família costuma saber. Ela também tem um preço. Em 2015, a inspetoria da agência contou ao Senado que chegavam cerca de 2,5 milhões de avisos por ano e repetiu a estimativa da própria agência: menos de mil casos por mês em que uma pessoa viva era incluída por engano. O texto lembra que um engano desses pode cortar o benefício e causar grande aperto financeiro [@oigssa2015]. No pior caso, são 12 mil em 2,5 milhões, menos de meio por cento. Para quem está vivo e perde o benefício, é tudo.

Três lições para uma tabela pequena:

- **O nome da situação deve dizer o que foi feito.** "Aviso de parente, não conferido" é mais longo e não engana.
- **A regra por tipo de fonte pode ser boa, e precisa estar escrita**, com o que acontece quando ela falha.
- **O caminho de volta é parte do desenho.** Quem está vivo precisa conseguir corrigir a linha, e quem recebeu a cópia precisa saber.

::: limite Até onde lemos esse caso
Do manual, lemos a seção inteira sobre avisos de óbito. Do depoimento de 2015, lemos trechos, por meio de uma ferramenta de leitura. São onze anos entre os dois, e as regras podem ter mudado. A taxa é da própria agência, e não de quem a fiscaliza.
:::

## A cópia que virou maioria
No estudo sobre voos, a regra da maioria acertava 86,4% dos itens. Aí os autores agruparam as páginas que copiavam umas das outras e deixaram uma de cada grupo. Sem nenhum dado novo, a maioria passou a acertar 92,7%. Um dos grupos tinha quatro páginas, com os mesmos valores, e acertava 53% [@li2012, p. 7 do PDF].

A conta que explica esse efeito está em [aula:avaliarfonte]. Para a tabela, a consequência é uma coluna: além de quem disse, **de quem essa fonte recebeu**. "Site do bairro, que copia o cartaz" e "cartaz" são uma voz só. Se a origem da fonte não é conhecida, escreva "não sabemos", e não a conte como confirmação.

## O assistente que sempre acredita no último que falou
Sistemas que dão memória a modelos de linguagem estão reinventando esta aula. O Zep, descrito em 2025 pela empresa que o vende, guarda fatos em um grafo com quatro marcas de tempo: duas para quando o fato valeu e duas para quando o sistema soube e deixou de aceitar. Quando um fato novo contradiz um antigo, um modelo de linguagem percebe o conflito, e o antigo é encerrado. A regra declarada é dar prioridade, sempre, à informação nova [@zep2025, p. 3].

As quatro datas são um bom desenho. A regra é a da seção sobre o frequentador, com $b$ sempre maior que $a$. Se o último a falar foi um boato, o fato certo é encerrado, com data e tudo. O artigo não mede esse caso. A história continua lá, e alguém precisa desconfiar para ir olhá-la.

Dar o texto inteiro ao modelo também não resolve. Atahan Özer e Çağatay Yıldız testaram perguntas cuja resposta muda com os anos. Em perguntas que o modelo já acertava sozinho, receber o documento mais recente **derrubou** o acerto para algo entre 76% e 78%, conforme o modelo. Organizar os fatos em uma lista com assunto e data, antes de perguntar, ficou entre 90% e 92% [@ozer2025, p. 6]. São três modelos abertos, com páginas de enciclopédia como fonte e outros modelos como corretores. A direção combina com a aula: a data ajuda mais quando vira coluna do que quando fica no meio do parágrafo.

## Nem todo formato tem onde escrever a origem
Felipe Ivo da Silva, em dissertação na UFSCar, comparou três padrões de descrição de dados de pesquisa com o modelo de procedência do W3C, termo a termo. Havia correspondência para cerca de 35% dos elementos do Dublin Core, 15% dos do DataCite e pouco mais de 1% dos do DDI Codebook [@silva2025, p. 80, 104 e 145]. A medida é de vocabulário: um padrão pode guardar a origem em um campo de texto e não aparecer na conta.

O recado é para a hora de exportar. Sua tabela pode ter fonte, data e situação, e o arquivo que sai dela ter só o valor. Confira o que sobrevive à viagem. Se o destino não tem as colunas, mande-as em um arquivo ao lado e diga isso na primeira linha.

## "Nunca apagar" tem um limite, e ele está na lei
Guardar a história é a tese desta aula. Quando o fato é sobre uma pessoa, a Lei Geral de Proteção de Dados põe duas exigências na mesa, e elas puxam para lados diferentes [@lgpd].

**A favor da fonte.** Quem pede para saber que dados uma organização tem a seu respeito pode receber uma declaração completa, que indique **a origem dos dados** e os critérios usados, em até 15 dias (art. 19, II). Uma tabela sem coluna de fonte não consegue cumprir isso.

**Contra guardar tudo.** A pessoa pode pedir correção do que está inexato ou desatualizado, e a eliminação do que é desnecessário ou excessivo (art. 18, III e IV). "É histórico" não é uma finalidade.

Uma linha corrigida preserva o valor errado, com data e fonte. Às vezes isso protege a pessoa, porque explica por que lhe negaram algo em março. Às vezes prolonga o dano. A decisão é por assunto e por prazo, com a pessoa encarregada de proteção de dados. O caminho do pedido está em [aula:titular].

## "Adiada para junho, segundo Breno"
A rede de teatros, as pessoas e os números desta cena são fictícios.

Valquíria mantém o **caderno de fatos** da Cortina Aberta, cinco teatros que vão trocar o sistema de bilheteria. São 60 pessoas lendo. O calendário de todas as equipes é calculado dali, pela regra que ela mesma escreveu: *o mais novo vale*.

Na quinta, ao telefone, Breno, gerente de operações, comentou: "a troca vai acabar ficando para 13 de junho, o fornecedor não entrega em 14 de março". Ela anotou, como anota tudo:

`troca da bilheteria | 13/6 | Breno, telefone | confirmado`

Na sexta de manhã, o calendário de 60 pessoas mudou sozinho. À tarde, Breno ligou. "Tira meu nome e apaga essa linha. Agora."

### O que uma linha certa tinha estragado
**Breno** negociava com o fornecedor. O contrato prevê R\$ 3.500 por semana de atraso, e de 14 de março a 13 de junho são 13 semanas: R\$ 45.500. Duas pessoas do fornecedor têm acesso ao caderno. Às dez da manhã, elas souberam que a casa já dava junho como certo.

**Ivone**, da bilheteria de um dos teatros, ia contratar quatro pessoas temporárias para março, a R\$ 2.400 cada. Viu a linha e cancelou. Economizou R\$ 9.600, e escreveu agradecendo.

**Lourdes**, a diretora, descobriu o atraso do próprio projeto olhando uma tabela.

**Valquíria** tinha feito o que a regra pedia. Fonte, data, valor. Ela diz, com razão, que se apagar a linha ninguém entenderá por que o calendário mudou na sexta, nem por que Ivone cancelou quatro contratos.

Ninguém mentiu, e o registro estava completo. O que faltou nele foi a diferença entre **ouvir** e **poder publicar**. Breno disse a uma colega, e a coluna *fonte* transformou a frase em um anúncio com o nome dele.

### O que se sabe, e até onde
Repetir em voz alta o que se vai registrar é um costume antigo na aviação. Joan Barenfanger e colegas o testaram em laboratórios de três instituições de saúde: quem recebia por telefone um resultado crítico precisava repeti-lo. Em 822 ligações, isso revelou 29 mensagens entendidas errado, ou 3,5%, a um custo médio de 12,8 segundos por ligação [@barenfanger2004]. Lemos o resumo. O estudo mede o erro de **ouvir**, e não o de publicar sem licença. A ponte é nossa: a mesma pausa em que se confere o valor serve para perguntar "posso escrever isto, assim, com o seu cargo?".

Há quem tema que perguntar cale as pessoas. O temor tem base. Quando o comitê de juros dos Estados Unidos soube que as suas falas seriam publicadas, a forma de falar mudou muito. Stephen Hansen, Michael McMahon e Andrea Prat acharam os dois efeitos: mais preparo e mais conformidade. No conjunto, o preparo parece ter pesado mais [@hansen2018]. Também é um resumo, e o caso inteiro está em [aula:resumoreuniao]. Uma fonte com nome é mais cuidadosa **e** mais calada. A tabela tem de escolher quanto quer de cada coisa, assunto por assunto.

### As saídas, e quem paga cada uma
Valquíria levou três a Breno e a Lourdes.

- **Apagar a linha.** Protege a negociação e deixa 60 pessoas com um calendário que mudou duas vezes sem explicação. E ensina que, no caderno, quem tem cargo apaga.
- **Deixar como está.** O registro fica íntegro. Breno nunca mais conta nada antes da ata, e outros aprendem com ele.
- **Separar o que se sabe do que se mostra.** A linha fica, com a situação corrigida para *em conversa*, visível a quatro pessoas. O calendário geral volta a 14 de março com um aviso: "data em revisão; próxima palavra em 5 de março; antes disso, não contrate nem cancele".

Escolheram a terceira, e a regra do caderno ganhou uma linha: **conversa não vira "confirmado"; só vira quando a fonte lê a frase e concorda, ou quando há documento.** O histórico da sexta não foi apagado. Diz quem viu, por quantas horas, e quem pediu a mudança.

Custou. O fornecedor não esqueceu o que leu, e a multa saiu por menos do que Breno esperava. Ivone teve de recontratar às pressas, e perdeu duas das quatro pessoas. O aviso "em revisão" fez 60 pessoas entenderem que havia problema, e três telefonaram para perguntar. E, por alguns meses, Breno começava as frases com "isto não é para o caderno". Valquíria ouvia menos do que antes. Achou que era justo, e sentiu falta.

::: exercicio Leia a frase de volta
No elevador, a coordenadora de um posto de saúde diz a você: "a vacinação de sábado não vai acontecer, a câmara fria pifou, mas estou tentando uma emprestada". Você mantém a página que 300 famílias consultam. Escreva: (a) a linha do registro, com fonte, datas e situação; (b) a frase que você lê de volta para ela; (c) o que a página mostra agora.
:::
::: solucao
**(a)** `vacinação de sábado | em risco, câmara fria com defeito | coordenação do posto, conversa | soube em 11/5 | em conversa | rever em 12/5, 10h`. O valor não é "cancelada", porque ela não disse isso.

**(b)** "Vou anotar assim: *vacinação de sábado em risco, por defeito na câmara fria; decisão até amanhã às 10h*. Só a equipe vê. Está certo? E posso avisar as famílias de que a data está em revisão?"

**(c)** "Vacinação de sábado: **em confirmação**. Resposta amanhã, até o meio-dia. Se você vem de longe, espere essa resposta antes de sair."

**Correção, de 0 a 5.** O valor registrado é o que foi dito, sem completar por conta própria (1). A situação não é "confirmado" (1). A leitura de volta traz a frase exata **e** quem vai ver (1). A página diz algo útil às famílias sem expor a conversa (1). Há uma hora para a próxima palavra (1). Tire um ponto se o nome da coordenadora aparece na página pública.
:::

**Um degrau acima.** Uma principal repara que o caderno respondia a duas perguntas com uma coluna só: quem **sabe** e quem **pode anunciar**. Ela pede que as duas existam antes que a tabela tenha 60 leitores. Quem dirige faz a pergunta que dói. Lourdes tinha anunciado 14 de março em um palco, sem perguntar ao fornecedor, e na mesma semana elogiou quem "traz solução, e não problema". Breno sabia do atraso havia nove dias. Contou a uma colega, ao telefone, porque não achou outra porta aberta.

# agora
## Exercícios, da leitura à prova de qualificação
::: exercicio Que data é essa?
Classifique cada data como *vale desde*, *anotado em* ou nenhuma das duas: (a) o contrato assinado em 3 de maio vigora a partir de 1º de junho; (b) o arquivo foi salvo em 9 de maio; (c) Rute digitou o contrato na tabela em 12 de maio; (d) a página foi vista sem mudança em 20 de junho.
:::
::: solucao
(a) 1º de junho é *vale desde*. 3 de maio é a data do **documento**, que identifica a fonte. (b) Nenhuma: salvar um arquivo não diz quando o contrato vale nem quando a tabela soube. (c) *Anotado em*. (d) É uma confirmação: uma linha nova, com o mesmo valor, anotada em 20 de junho. O *vale desde* continua 1º de junho.
:::

::: exercicio O dia da virada
Um telefone de contato muda, em média, a cada 4 anos. A ficha oficial acerta 95%, e as mensagens de clientes, 70%. (a) Depois de quantos dias sem confirmação a mensagem do cliente passa a ser a mais provável? (b) E se o assunto for o plantão da semana, que muda a cada 30 dias? (c) O que você faria com a resposta?
:::
::: solucao
(a) $4 \times 365 \times \ln(0{,}95/0{,}70) \approx 1.460 \times 0{,}3054 \approx 446$ dias. (b) $30 \times 0{,}3054 \approx 9$ dias. (c) Usar os dois números para marcar a **reconfirmação**: o telefone uma vez por ano, o plantão toda semana. E, quando um cliente discorda antes da virada, ligar para o número antigo. Uma ligação custa menos do que escolher por probabilidade.
:::

::: exercicio A mesma tabela, duas respostas para o juiz
Um registro diz: linha 1, endereço A, vale desde 1/2, anotado em 1/2. Linha 2, endereço B, vale desde 10/3, anotado em 25/3. Uma carta foi enviada ao endereço A em 18 de março. (a) A organização errou? (b) O que ela responderia se guardasse só *vale desde*? (c) E se guardasse só *anotado em*?
:::
::: solucao
(a) Em 18 de março, a pessoa morava em B, e a organização só sabia de A. A carta foi para o lugar errado, e o envio seguiu o que se sabia. (b) Veria B valendo desde 10 de março e concluiria que ignorou o endereço certo: acusaria a si mesma sem razão. (c) Veria A até 25 de março e concluiria que a pessoa morava em A no dia 18: negaria um problema que existiu. Com as duas datas, dá para dizer as duas coisas. O que a organização deve fazer por isso é outra pergunta, e pode pedir uma advogada.
:::

::: exercicio Um desempate que parece certo
Uma equipe usa a regra: "vale a linha de maior data; se empatar, a de fonte com maior peso". Mostre três linhas em que o resultado ainda depende da ordem de chegada, e conserte.
:::
::: solucao
Duas fontes de mesmo peso, no mesmo dia, com valores diferentes: (2/4, peso 1, 10h), (2/4, peso 1, 11h) e uma terceira mais velha qualquer. O critério (data, peso) dá o mesmo par para as duas. Acrescente o número da linha no fim. O número é único, então duas linhas diferentes nunca empatam, e o maior de um conjunto com ordem total não depende da ordem em que se compara.

Isso garante que todos vejam o mesmo valor. Não garante que seja o certo. Quando o desempate chega ao número da linha, acenda um aviso: é um conflito de verdade.
:::

::: exercicio O grau de apoio
Com os apoios do experimento, a ata é retirada e a planilha está de pé. (a) O que muda? (b) Que fontes, sozinhas, derrubam "risco" se forem retiradas? (c) Escreva uma regra geral para achar essas fontes.
:::
::: solucao
(a) Nada: o prazo ainda tem o telefonema, e o risco continua. (b) Só a planilha. O custo tem um caminho só, e ele passa por ela. Ata e telefonema se substituem. (c) Para cada fonte, retire-a, refaça a subida e veja se a conclusão some. Com $n$ fontes são $n$ subidas. A lista das que derrubam, sozinhas, é a lista do que reconferir primeiro. Ela não vê pares: retirar ata **e** telefonema também derruba o risco.
:::

::: exercicio Prova de qualificação: o caderno da defesa civil
Um município fictício mantém a situação de 40 pontes: *aberta*, *restrita*, *fechada*. As fontes são a engenharia, que inspeciona a cada 60 dias; a guarda, que informa por rádio; e os moradores, por aplicativo. Fatos, todos inventados:

1. A regra atual é "o mais novo vale". Em janeiro, um morador marcou como *aberta* uma ponte que a engenharia tinha fechado dois dias antes. Um caminhão passou.
2. A direção propôs "só a engenharia muda a situação". Em fevereiro, uma ponte caiu às 22h, e a página a mostrou aberta até as 9h do dia seguinte, embora 14 moradores tivessem avisado.
3. Dos 14 avisos, 11 vieram de um mesmo grupo de mensagens.
4. Uma vereadora pediu a retirada do nome do guarda que fechou a ponte perto do comércio dela.
5. O sistema apaga avisos com mais de 90 dias.

Proponha a regra de vigência, o que a página mostra, e o que fazer com os itens 4 e 5. Diga quem perde com a sua proposta.
:::
::: solucao Uma resposta defensável, comentada
**A regra não pode ser simétrica.** Abrir e fechar têm custos de erro diferentes. *Fechar ou restringir* pode ser feito por qualquer das três fontes, na hora, em caráter provisório. *Abrir* só pela engenharia, com inspeção. O caso de janeiro não aconteceria, e o de fevereiro duraria minutos. A fórmula da virada não serve aqui: ela pesa chances, e não estragos.

**Os 14 avisos valem quantos?** Onze são, talvez, uma voz só. Restam no máximo quatro. Para fechar por precaução, um é suficiente, então a contagem não muda a decisão. Ela mudaria se servisse para abrir.

**A página** mostra a situação, a fonte por função, a hora e, se for provisória, até quando será conferida: "fechada por precaução, aviso de moradores às 22h04; inspeção prevista para as 7h".

**Item 4.** O público precisa da função, "guarda municipal", e não do nome. O nome fica no registro interno. Tirar o nome da página é bom desenho, e deveria valer para todos os guardas. Tirá-lo do registro a pedido de quem tem interesse, não. O pedido também vira linha.

**Item 5.** Noventa dias é pouco para explicar um acidente. A situação das pontes e a sequência de avisos ficam pelo prazo que o jurídico indicar. Os dados pessoais dos moradores podem sair antes, trocados por "morador", porque a pergunta futura é sobre a ponte.

**Quem perde.** O comércio, com fechamentos por engano: alguém pode fechar uma ponte por brincadeira. A engenharia, que passa a ser chamada de madrugada. Conte os fechamentos falsos por três meses e reveja.

**Correção, de 0 a 10.** Trata abrir e fechar de modos diferentes, com o motivo (3). Reconhece a dependência entre os avisos (1). Mostra provisoriedade e hora na página (2). Separa nome de função e registro de exibição (2). Põe prazo e finalidade no histórico (1). Diz quem perde e como vai medir (1). "O mais novo vale, com exceções" sem regra escrita não passa de 4.
:::

## Uma pesquisa que cabe em três semanas
**Pergunta.** Dos valores que a sua equipe usa toda semana, quantos têm fonte e data que outra pessoa consegue seguir?

1. Sorteie 40 valores de documentos e painéis em uso. Não escolha.
2. Para cada um, dê a uma pessoa de fora dez minutos para achar quem disse e quando. Anote: achou, achou outra coisa, não achou.
3. Onde achou, peça a ela que confirme o valor na origem. Anote se continua igual.
4. Separe os que mudaram por assunto e estime de quanto em quanto tempo cada assunto muda.

**O que sai disso.** A fração seguível, a fração que ainda vale, e um intervalo de reconfirmação por assunto, pela conta do dia da virada.

**Ameaças à validade.** Quarenta valores dão uma margem larga, de uns 15 pontos para cada lado. Valores difíceis de seguir podem ser os mais errados, e o passo 3 não os alcança. E quem procura fica melhor com o treino: embaralhe a ordem.

**Antes de publicar.** Mostre a lista a quem escreveu os documentos, sem nomes por linha. O objetivo é achar os assuntos sem dono, e não as pessoas sem cuidado.

# lembrar
## O que é prova, o que foi medido e o que é escolha
| Afirmação | De que tipo é |
|---|---|
| Com anotação automática e sem apagar, a resposta antiga se repete | provado nesta aula |
| A fonte nova passa na frente depois de $m \ln(a/b)$ dias | provado, com mudança ao acaso e erros independentes |
| Subir das fontes não aceita círculo sem chão | provado; a construção é a de livros de bancos dedutivos [@abiteboul1995] |
| Em páginas de ações e de voos, 70% dos itens tinham valores em conflito | medido em 2011 [@li2012] |
| De 467 restaurantes que sumiram de um guia, 280 tinham fechado | medido por telefone, em 2009 [@dong2009] |
| Ler de volta achou erro em 3,5% das ligações | medido em três instituições [@barenfanger2004] |
| Conversa não vira "confirmado" sem a fonte concordar | escolha desta aula: ganha confiança e perde rapidez |

**Até onde lemos.** Das 20 obras desta aula, seis foram lidas só no resumo: a das nanopublicações, a de Bleiholder e Naumann, a de Johnson e colegas, a de Souza, a de Barenfanger e colegas e a de Hansen e colegas. Da de Doyle, só vimos a ficha. É pouco mais de um terço do total, e delas só tiramos o que o resumo afirma. As outras foram lidas nas partes que cada referência indica.

::: debate O mais novo vale, ou a melhor fonte vale?
**O mais novo.** É a regra da parte curta e a de sistemas recentes de memória para assistentes [@zep2025, p. 3]. O mundo muda, e uma fonte excelente e atrasada responde sobre ontem.

**A melhor fonte.** É o desenho do registro de óbitos: o tipo de quem avisa decide se o aviso entra direto ou espera [@poms2026]. Há assuntos em que um engano custa mais do que um atraso.

**A posição desta aula.** As duas são a mesma conta com ritmos diferentes. Quanto mais depressa o assunto muda, mais a novidade pesa. Quanto mais caro o erro, menos qualquer conta deve decidir sozinha. Escreva a regra **por assunto**, e não uma para a tabela toda.
:::

## Perguntas em aberto
::: aberto Estimar o ritmo de um assunto quando só se vê a releitura
**Por que está aberta aqui.** A conta da virada pede $m$, e quem relê uma vez por mês não vê duas mudanças no mesmo mês. Dong e colegas modelam a atualidade das fontes ao longo do tempo e obtêm bons resultados com histórico semanal [@dong2009, p. 9 do PDF]. Uma equipe pequena raramente tem esse histórico. **Como investigar.** Reler com intervalos sorteados e comparar as estimativas. **Ameaça.** Assuntos importantes são relidos mais, e parecem mudar mais. **O que mudaria a conclusão.** Se o ritmo variar muito dentro do mesmo assunto, um intervalo fixo por assunto é um mau conselho.
:::

::: aberto Modelos que respeitam a data e a fonte
**Por que está aberta.** Organizar os fatos antes da pergunta ajudou, e os testes usam textos em que a fonte é quase sempre a mesma [@ozer2025, p. 6]. Falta o caso em que a frase mais nova é a menos confiável. **Como investigar.** Plantar um boato recente entre fatos confirmados e medir quantas vezes ele vence, com e sem a coluna de situação. **Ameaça.** O modelo pode reconhecer o assunto e responder de memória. **O que mudaria esta aula.** Se o texto corrido vencer a tabela, o esforço das colunas perde parte do motivo.
:::

::: aberto Quanto se deixa de contar quando a fonte tem nome
**Por que está aberta.** Não encontramos, nesta busca, um estudo sobre registros internos de decisões que meça o que as pessoas param de dizer. O caso dos juros é de um comitê público. **Como investigar.** Duas versões do mesmo caderno, com fonte por nome e por função, em equipes sorteadas; contar afirmações por semana e quantas se confirmam. **Ameaça.** O que se deixou de dizer não aparece na tabela, e é preciso perguntar em particular.
:::

## Para a segunda-feira
1. Abra a planilha que a sua equipe mais consulta. Acrescente duas colunas, *fonte* e *anotado em*, e preencha só as dez linhas mais usadas.
2. Para cada uma, pergunte: este assunto muda de quanto em quanto tempo? Marque a próxima releitura.
3. Procure uma situação chamada "confirmado" ou "validado". O que foi feito, exatamente, para a linha merecer a palavra?
4. Na próxima conversa que virar registro, leia a frase de volta, e diga quem vai ver.

## Para guardar
O banco guarda quem disse, e o valor de hoje é uma conta. Duas datas contam duas histórias verdadeiras. O mais novo ganha quando o assunto muda depressa, e perde quando quem falou não sabia. Antes de retirar uma fonte, veja o que ainda chega ao chão sem ela. E uma pessoa que virou fonte merece ouvir a frase antes dos outros. O passo seguinte, em [aula:ontologia], é decidir quais perguntas essa tabela precisa saber responder.
