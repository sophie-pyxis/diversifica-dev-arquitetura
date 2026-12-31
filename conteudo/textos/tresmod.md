# ideia
## Responder é não confundir dois passados
A primeira passada mostrou três modelos que dão o mesmo número. Eles deixam de concordar quando a pergunta muda. Para saber **quais** perguntas cada um aguenta, não é preciso discutir preferência. Há um critério exato.

Pense no que chega ao banco como uma lista: em tal dia, tal sistema disse que o saldo valia tanto desde tal data. Essa lista é a **história**. Um modelo guarda uma parte dela e descarta o resto.

::: definicao O que um modelo sabe responder
Seja $m(h)$ o que o modelo guarda depois da história $h$, e $q(h)$ a resposta certa de uma pergunta. O modelo **responde** a $q$ quando existe uma consulta $c$ tal que $q(h) = c(m(h))$ para toda história possível $h$.
:::

::: teorema O teste dos dois passados
Um modelo responde a uma pergunta se, e só se, não existem duas histórias que ele guarda do mesmo jeito e que pedem respostas diferentes.
:::
::: demonstracao
Se existe a consulta $c$ e as duas histórias têm $m(h) = m(h')$, então $q(h) = c(m(h)) = c(m(h')) = q(h')$. Não há par que atrapalhe.

Se não existe par que atrapalhe, defina $c$ assim: dado um estado guardado, pegue qualquer história que leve a ele e devolva a resposta dela. Como todas as histórias com aquele estado têm a mesma resposta, a escolha não importa, e $c$ está bem definida.
:::

O teorema não depende de banco nem de linguagem. A segunda metade diz que alguma consulta existe, e não que ela seja curta ou rápida. Comparar esquemas pelo que conseguem responder é um tema antigo da teoria de bancos, e a versão acima é uma simplificação desta aula. [aula:medallion] usa a mesma família de ideias para decidir o que uma camada pode descartar.

## Quem lembra do quê, sem opinião
O teste dá para fazer por força bruta. O programa monta todas as histórias de três dias em que, a cada dia, pode chegar um saldo, 4 ou 5 mil, do sistema A ou do B, valendo desde aquele dia ou desde um anterior. Depois procura pares que atrapalhem.

São quatro modelos, e não três, porque a estrela tem duas vidas. A **foto** é gravada toda noite e nunca mais tocada. A **refeita** é recalculada quando chega uma correção.

::: experimento Quatro perguntas contra quatro memórias
Para caber na página, a última chegada sempre manda.
```python rodar
from itertools import product


def chegadas(dia):
    casos = product((4, 5), "AB", range(1, dia + 1))
    return [None] + list(casos)


def ate(historia, dia):
    return [c for c in historia[:dia] if c]


def saldo(lista, vale_em=9):
    serve = [c for c in lista if c[2] <= vale_em]
    return serve[-1][0] if serve else 0


guarda = {
    "3FN": lambda h: saldo(ate(h, 3)),
    "foto": lambda h: tuple(saldo(ate(h, d), d) for d in (1, 2, 3)),
    "refeita": lambda h: tuple(saldo(ate(h, 3), d) for d in (1, 2, 3)),
    "vault": lambda h: h,
}
pergunta = {
    "saldo de hoje": lambda h: saldo(ate(h, 3)),
    "dia 2, como se sabia": lambda h: saldo(ate(h, 2), 2),
    "dia 2, como se sabe": lambda h: saldo(ate(h, 3), 2),
    "quem informou": lambda h: (ate(h, 3) or "?")[-1][1:2],
}


def responde(modelo, q, historias):
    visto = {}
    for h in historias:
        r = pergunta[q](h)
        if visto.setdefault(guarda[modelo](h), r) != r:
            return "não"
    return "sim"


historias = list(product(*(chegadas(d) for d in (1, 2, 3))))
print(len(historias), "histórias possíveis")
print(f"{'':22}" + "".join(f"{m:>9}" for m in guarda))
for q in pergunta:
    linha = [responde(m, q, historias) for m in guarda]
    print(f"{q:22}" + "".join(f"{x:>9}" for x in linha))
```
:::

```svg alt="Grade de quatro perguntas por quatro modelos; a 3FN responde a uma, cada estrela a duas, e o vault a quatro" legenda="Casa cheia: o modelo responde. Casa tracejada: existem dois passados que ele confunde. As duas estrelas trocam de lugar nas linhas do meio."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="174" y="26" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">3FN</text><text x="236" y="26" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">foto</text><text x="298" y="26" fill="#f472b6" font-size="15" text-anchor="middle" font-weight="700">refeita</text><text x="360" y="26" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">vault</text><text x="10" y="69" fill="#e6edf3" font-size="15" text-anchor="start">saldo de hoje</text><rect x="146" y="44" width="56" height="38" rx="6" fill="#6aaeff"/><text x="174" y="69" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">sim</text><rect x="208" y="44" width="56" height="38" rx="6" fill="#facc15"/><text x="236" y="69" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">sim</text><rect x="270" y="44" width="56" height="38" rx="6" fill="#f472b6"/><text x="298" y="69" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">sim</text><rect x="332" y="44" width="56" height="38" rx="6" fill="#34d399"/><text x="360" y="69" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">sim</text><text x="10" y="115" fill="#e6edf3" font-size="15" text-anchor="start">dia 2: sabia</text><rect x="146" y="90" width="56" height="38" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="174" y="115" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">não</text><rect x="208" y="90" width="56" height="38" rx="6" fill="#facc15"/><text x="236" y="115" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">sim</text><rect x="270" y="90" width="56" height="38" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="298" y="115" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">não</text><rect x="332" y="90" width="56" height="38" rx="6" fill="#34d399"/><text x="360" y="115" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">sim</text><text x="10" y="161" fill="#e6edf3" font-size="15" text-anchor="start">dia 2: sabe</text><rect x="146" y="136" width="56" height="38" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="174" y="161" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">não</text><rect x="208" y="136" width="56" height="38" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="236" y="161" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">não</text><rect x="270" y="136" width="56" height="38" rx="6" fill="#f472b6"/><text x="298" y="161" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">sim</text><rect x="332" y="136" width="56" height="38" rx="6" fill="#34d399"/><text x="360" y="161" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">sim</text><text x="10" y="207" fill="#e6edf3" font-size="15" text-anchor="start">quem disse</text><rect x="146" y="182" width="56" height="38" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="174" y="207" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">não</text><rect x="208" y="182" width="56" height="38" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="236" y="207" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">não</text><rect x="270" y="182" width="56" height="38" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="298" y="207" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">não</text><rect x="332" y="182" width="56" height="38" rx="6" fill="#34d399"/><text x="360" y="207" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">sim</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="9s" repeatCount="indefinite" path="M174 36V232H236V36H298V232H360V36"/></circle></svg>
```

Leia as linhas do meio com calma. A foto diz o que o banco **sabia** no dia 2, e não consegue dizer o que hoje se sabe sobre o dia 2. A refeita faz o contrário. As duas se chamam estrela, têm as mesmas colunas e o mesmo nome de tabela, e respondem a perguntas opostas. Em "Quebre de propósito", essa diferença vai parar na mesa de uma auditora.

A última coluna diz "sim" quatro vezes por uma razão pouco nobre: o vault do programa guarda tudo. O que ele cobra por isso é o assunto de "Veja rodar".

## O que os estudos comparam quando comparam os três
Yessad e Labiod estudam cada abordagem, comparam e recomendam [@yessad2016]. Bojičić e colegas acrescentam um quarto modelo e usam critérios como resistência a mudança na origem, tratamento do tempo e rastreabilidade [@bojicic2016]. Dos dois, lemos só o resumo. Repare no tipo de resultado: são tabelas de qualidades, sem tempo medido.

Naamane e Jovanovic construíram as duas coisas, um armazém no estilo de Kimball e outro com Data Vault e estrela por cima, com dados de teste de telecomunicações. O título promete o efeito no desempenho. A tabela final traz palavras, como "alta" e "complexa", e nenhum tempo de consulta [@naamane2016, p. 29-31]. Isso não torna o trabalho inútil: ele mostra que a construção é possível. Não serve para dizer que um modelo é mais rápido que outro, e às vezes é citado para isso.

Esta aula não repete o que é cada modelo. A história e a disputa entre os caminhos estão em [aula:estrelafloco], e as peças do vault, em [aula:vault]. A escolha de ter ou não ter um vault está em [aula:quandovault]. Aqui a pergunta é outra: **com os três em pé, quanto custa cada pergunta em cada um?**

## Vizinhos com que a comparação se confunde
- **Formato do arquivo.** Guardar por linha ou por coluna é uma decisão separada, de [aula:colunar]. Mais adiante você verá um experimento em que ela pesou mais do que o modelo.
- **Camadas.** Bronze, silver e gold dizem o quanto o dado foi tratado, e não que forma ele tem. Veja [aula:medallion].
- **Camada semântica.** É onde a regra dos 90 dias deveria morar, e serve a qualquer modelo por baixo. Veja [aula:semantica].

# imagine
## Os três papéis concordam porque alguém os confere
A cena da viagem acerta em um ponto que a discussão de modelos costuma perder: ninguém pergunta qual papel é o certo. Pergunta-se para quê.

Ela engana em três outros.

**Os papéis da cena nasceram sozinhos.** Cada um foi feito por alguém que olhou a cidade. No banco, um sai do outro. Se o metrô é desenhado a partir do mapa de ruas, um erro de rua vira erro de estação, e os dois concordam no engano. Dois modelos que batem só confirmam algo que nasceu antes da divisão entre eles.

**O diário tem um autor.** No vault, cada anotação veio de um sistema, e dois sistemas podem anotar horas diferentes para a mesma parada. Ele guarda as duas. Não diz qual vale.

**Mapa velho parece mapa novo.** O papel não avisa que a ponte fechou ontem. Na tabela, a hora da última carga precisa estar escrita junto do número. Sem ela, comparar dois modelos é comparar dois momentos.

# preveja
## Três apostas sobre custo
Antes da próxima parte, escolha uma resposta para cada frase.

1. "O vault é lento por causa das junções."
2. "Para buscar um contrato só, a estrela é a mais rápida."
3. "Em 30 dias de história, a estrela ganha com folga em qualquer banco."

As três são falsas no nosso ensaio, e a primeira é a mais interessante, porque quase todo mundo a repete.

## Menos tabelas, menos erro de quem pergunta?
Existe um custo que nenhum plano de execução mostra: a pessoa escrever a consulta errada. A intuição diz que uma tabela larga erra menos. Três grupos de pesquisa mediram coisas próximas, e o conjunto é melhor do que qualquer um deles.

**1989, pessoas.** Robert Phillips deu seis perguntas a 143 estudantes, em sua tese de doutorado na Virginia Tech. Uns viam tabelas normalizadas, outros viam tabelas já juntadas, outros viam as duas. Nas perguntas que pediam junção, quem tinha a tabela pronta cometeu menos erros de raciocínio. Nas perguntas em que era preciso **desfazer** a repetição, foi o contrário. A conclusão dele: nenhum nível domina, a não ser que se diga que tipo de pergunta será feita [@phillips1989, p. 105-108].

**2011, pessoas.** Schuff, Corral e Turetken compararam estrela e esquema relacional tradicional e **não** encontraram diferença significativa de compreensão. O resultado contraria estudos anteriores, inclusive de parte do mesmo grupo [@schuff2011]. Só vimos trechos do resumo.

**2025, programas.** Ryosuke Kohita fez a mesma pergunta a oito modelos de linguagem que escrevem SQL. Com dados sintéticos e sem exemplos, a tabela única acertou de 87% a 100%, e a terceira forma, de 30% a 68%. Com cinco exemplos na instrução, a terceira forma passou de 90% em sete dos oito. Com uma base real de artigos científicos, a ordem **virou**: os esquemas normalizados ganharam, e nas perguntas de soma e contagem a diferença média foi de 0,30 [@kohita2025, p. 4-6].

::: debate Tabela única contra estrela, em português
Jonas Orso testou o mesmo tipo de programa com dados públicos de Santa Catarina, em português e em inglês. A tabela única venceu a estrela de modo consistente: o melhor modelo acertou 71,74% nela e 60,00% no melhor caso citado da estrela [@orso2025]. Lemos o resumo.

Parece contrariar Kohita. Há uma diferença que pode explicar: a tabela perdedora dele **repetia** artigos, e contar linhas dava errado. Uma tabela larga com um grão só não tem esse defeito. A explicação é desta aula, e nenhum dos dois a testou.
:::

Separados por 36 anos, Phillips e Kohita descrevem o mesmo mecanismo. Juntar é um erro que o banco às vezes denuncia. Somar duas vezes a mesma dívida é um erro que **sempre roda**. A pergunta útil para o seu caso deixa de ser "qual modelo é mais claro?" e passa a ser "neste modelo, qual é o erro que sai sem aviso?".

Um detalhe da tese de 1989 merece ir para a parede de qualquer equipe de dados. Quem recebeu as tabelas prontas **e** as normalizadas tendeu a ignorar as prontas, mesmo quando elas ajudavam [@phillips1989, p. 105]. Publicar a estrela ao lado das tabelas de origem não garante que alguém a use.

# rodar
## O custo de uma pergunta tem quatro parcelas
$$ \text{custo} = \underbrace{\text{ler}}_{\text{bytes}} + \underbrace{\text{ligar}}_{\text{junções}} + \underbrace{\text{escolher a versão}}_{\text{história}} + \underbrace{\text{aplicar a regra}}_{\text{definição}} $$

A 3FN paga caro na segunda e na quarta. A estrela já pagou as três últimas na carga, e quem consulta só lê. O vault cobra as quatro na hora. A fórmula é um roteiro desta aula para não esquecer parcela, e não um modelo com constantes.

Falta uma quinta, que não é da consulta: **manter**. Ela aparece adiante.

## Medimos as três, em dois bancos
Montamos o mesmo crédito nos três modelos: 200 mil contratos, 6 parcelas cada, 100 mil clientes. A estrela tem 30 fotos diárias, 6 milhões de linhas. O vault tem duas cargas de cada parcela e chave por hash guardada como texto. Os saldos não mudam entre os dias, para que as respostas possam ser comparadas. São iguais nos três, e o programa confere isso antes de medir.

Cada número é a mediana de sete execuções, com tudo em memória, em um portátil com processador Apple M4 e 16 GB. O PostgreSQL 18.7 guarda por linha, com índices nas chaves. O DuckDB 2.0.1 guarda por coluna, com 4 tarefas em paralelo. O roteiro não roda na página, porque precisa de um servidor.

| Pergunta | Banco | 3FN | Estrela | Vault |
|---|---|---|---|---|
| vencido por produto, hoje | PostgreSQL | 216 ms | 58 ms | 2.508 ms |
| | DuckDB | 13 ms | 6 ms | 131 ms |
| um contrato, hoje | PostgreSQL | 0,1 ms | 0,1 ms | 0,3 ms |
| | DuckDB | 1,8 ms | 1,6 ms | 17 ms |
| vencido em cada um de 30 dias | PostgreSQL | 552 ms | 668 ms | não medido |
| | DuckDB | 25 ms | 11 ms | não medido |

```svg alt="Barras de tempo: no PostgreSQL, 216, 58 e 2508 milissegundos; no DuckDB, 13, 6 e 131" legenda="A escala é logarítmica: cada passo igual multiplica o tempo. O vault no DuckDB é mais rápido do que a 3FN no PostgreSQL. Motor e modelo pesam os dois, e nenhum explica o tempo sozinho."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="12" y="24" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">vencido por produto, hoje</text><text x="12" y="58" fill="#a9b7c6" font-size="15" text-anchor="start">PostgreSQL, por linha</text><text x="90" y="81" fill="#6aaeff" font-size="15" text-anchor="end">3FN</text><rect x="96" y="66" width="139" height="18" rx="4" fill="#6aaeff"/><text x="241" y="81" fill="#e6edf3" font-size="15" text-anchor="start">216 ms</text><text x="90" y="105" fill="#facc15" font-size="15" text-anchor="end">estrela</text><rect x="96" y="90" width="96" height="18" rx="4" fill="#facc15"/><text x="198" y="105" fill="#e6edf3" font-size="15" text-anchor="start">58 ms</text><text x="90" y="129" fill="#34d399" font-size="15" text-anchor="end">vault</text><rect x="96" y="114" width="220" height="18" rx="4" fill="#34d399"/><text x="322" y="129" fill="#e6edf3" font-size="15" text-anchor="start">2.508 ms</text><text x="12" y="164" fill="#a9b7c6" font-size="15" text-anchor="start">DuckDB, por coluna</text><text x="90" y="187" fill="#6aaeff" font-size="15" text-anchor="end">3FN</text><rect x="96" y="172" width="47" height="18" rx="4" fill="#6aaeff"/><text x="149" y="187" fill="#e6edf3" font-size="15" text-anchor="start">13 ms</text><text x="90" y="211" fill="#facc15" font-size="15" text-anchor="end">estrela</text><rect x="96" y="196" width="21" height="18" rx="4" fill="#facc15"/><text x="123" y="211" fill="#e6edf3" font-size="15" text-anchor="start">6 ms</text><text x="90" y="235" fill="#34d399" font-size="15" text-anchor="end">vault</text><rect x="96" y="220" width="123" height="18" rx="4" fill="#34d399"/><text x="225" y="235" fill="#e6edf3" font-size="15" text-anchor="start">131 ms</text><circle class="pulso" r="6" fill="#fb8b8b"><animateMotion dur="4s" repeatCount="indefinite" path="M96 123H314"/></circle></svg>
```

Agora as apostas.

**"O vault é lento por causa das junções."** Só em parte. No DuckDB, trocamos a busca da versão mais recente por uma tabela que já trazia só as versões atuais, e deixamos todas as junções. Naquela rodada, o tempo caiu de 90 para 50 ms. Quase metade do custo era **escolher a versão**, a terceira parcela. É por isso que existem as tabelas auxiliares de [aula:vault2].

**"Para um contrato só, a estrela é a mais rápida."** No PostgreSQL, os três respondem em menos de meio milissegundo. Com índice, a pergunta pequena é barata em qualquer modelo. Quem escolhe estrela para telas de atendimento resolve um problema que não tem.

**"Em 30 dias, a estrela ganha com folga."** No PostgreSQL ela não ganhou. A mediana foi pior, e as faixas se cruzam: de 499 a 697 ms na 3FN, de 462 a 968 na estrela. Seis milhões de linhas são muita leitura para quem guarda por linha. No DuckDB, que lê só três colunas, ela levou menos da metade do tempo.

::: limite O que não se pode concluir daqui
Um computador, um tamanho, três perguntas. Entre duas rodadas do DuckDB, a mesma consulta do vault deu 131 e 90 ms, então diferenças pequenas não valem nada. A 3FN só acertou os 30 dias porque os saldos deste teste não mudam: com pagamentos no meio, ela não teria como responder, e a comparação de tempo perderia o sentido. A chave por texto de 32 letras pesa contra o vault; em binário, ela ocupa metade.
:::

## O experimento mais citado, refeito com os números dele
[aula:quandovault] cita uma dissertação de mestrado de Rostock que comparou estrela e vault em 13 consultas, no mesmo servidor, por linha e por coluna. Ela publica os tempos em um anexo [@schiller2016, p. 76]. O programa usa esses tempos, em segundos, arredondados.

```python rodar
from math import exp, log

linhas_estrela = [62.0, 59.2, 60.7, 48.8, 30.5, 33.6, 56.8, 53.4, 41.2, 40.2, 80.1, 80.8, 51.2]
linhas_vault = [70.0, 61.4, 62.3, 58.2, 60.3, 47.1, 51.8, 56.7, 42.0, 40.3, 80.2, 133.7, 49.3]
colunas_estrela = [1.39, 1.30, 1.32, 1.98, 2.00, 1.98, 1.97, 2.10, 1.98, 1.90, 2.80, 2.90, 2.76]
colunas_vault = [4.14, 5.08, 5.03, 8.59, 8.97, 8.21, 9.64, 9.27, 8.56, 8.56, 14.80, 13.73, 13.62]


def razoes(vault, estrela):
    r = sorted(v / e for v, e in zip(vault, estrela))
    media = exp(sum(map(log, r)) / len(r))
    return media, r[0], r[-1]


for nome, v, e in (
    ("por linha", linhas_vault, linhas_estrela),
    ("por coluna", colunas_vault, colunas_estrela),
):
    media, menor, maior = razoes(v, e)
    print(f"{nome:11} vault/estrela: média {media:.1f}, de {menor:.1f} a {maior:.1f}")
total = sum(linhas_vault) / sum(colunas_vault)
print(f"trocar linha por coluna no vault: {total:.0f} vezes")
```

Por linha, o vault ficou 20% mais lento na média, e em duas consultas foi um pouco mais rápido. Por coluna, ficou 4,3 vezes mais lento. A última conta é a que muda a conversa: no próprio vault, trocar o armazenamento de linha para coluna rendeu 7 vezes. **A decisão de formato pesou mais do que a de modelo.**

Três cuidados antes de levar isso a uma reunião.

**A máquina tinha 4 GB de memória e disco giratório** [@schiller2016, p. 59]. Um vault de 13 GB não cabe ali. Por linha, os dois modelos passavam a maior parte do tempo esperando o disco, o que aproxima qualquer coisa de qualquer coisa.

**Cada consulta foi executada em uma sequência, com a memória esvaziada antes** [@schiller2016, p. 61]. Não achamos repetições nem medida de variação.

**Os anexos não batem entre si.** Na primeira tabela, a consulta Q3.1 da estrela leva 56.801,662 ms. Na terceira tabela de tempos, a mesma consulta, no mesmo modelo, leva 79.801,662. A Q3.2 passa de 53.411,981 para 79.411,981 [@schiller2016, p. 76, 84]. As casas decimais são iguais, então parece erro de transcrição. Não sabemos qual das duas é a certa, e o gráfico comparativo depende disso. Usamos a primeira tabela.

O autor é franco: diz que o teste não permite conclusão completa, porque usou um tamanho só, e que o vault testado já trazia uma tabela calculada para ajudar [@schiller2016, p. 70]. Quem cita só o título perde essa parte.

## Manter também custa, e a conta tem um ponto de virada
Ter a estrela pronta só compensa se alguém pergunta bastante.

::: teorema Quando a cópia se paga
Uma pergunta custa $b$ na tabela de base e $e < b$ na estrela. Refazer a estrela custa $M$ por dia. Com $n$ perguntas por dia, mantê-la gasta menos trabalho quando
$$ n > \frac{M}{b - e} $$
:::
::: demonstracao
Sem estrela, o dia custa $nb$. Com ela, $M + ne$. A segunda é menor quando $M < n(b - e)$, e $b - e$ é positivo.
:::

Com os tempos do nosso PostgreSQL, $b - e = 216 - 58 = 158$ ms. Se a carga levar 60 segundos, o empate está em 380 perguntas por dia. No DuckDB, a diferença é de 7 ms, e o empate passa de 8.500. O tempo de carga é inventado.

Quanto mais rápido o motor, mais difícil justificar a cópia **por velocidade**. É a terceira condição da validade desta aula: a estrela pode virar uma visão, sem dado copiado. O que uma visão não faz é lembrar. Se a estrela guarda fotos, ela deixou de ser cópia e passou a ser memória, e a conta acima não decide sozinha.

# linhas
## Linhas 4 e 9: "vencido" cabe em três somas
O exemplo da primeira passada tem uma parcela por contrato, e isso esconde uma pergunta. A consulta da 3FN soma **parcelas** atrasadas. A da estrela soma o saldo do **contrato** que está atrasado. Com uma parcela só, é a mesma coisa. Com duas, deixa de ser.

::: experimento A mesma tabela, três totais
Ana tem dois contratos, e uma parcela atrasada há 120 dias. Bia atrasou 30.
```sql rodar
CREATE TABLE parcela (cliente VARCHAR, contrato VARCHAR,
                      saldo INTEGER, atraso INTEGER);
INSERT INTO parcela VALUES
  ('Ana', 'C1', 500, 120), ('Ana', 'C1', 500, 90),
  ('Ana', 'C1', 500, 0),   ('Ana', 'C2', 2000, 0),
  ('Bia', 'C3', 800, 30),  ('Bia', 'C3', 800, 0);
SELECT sum(saldo) FILTER (atraso > 90) AS por_parcela,
       sum(saldo) FILTER (pior_contrato > 90) AS por_contrato,
       sum(saldo) FILTER (pior_cliente > 90) AS por_cliente
FROM (
  SELECT *,
         max(atraso) OVER (PARTITION BY contrato) AS pior_contrato,
         max(atraso) OVER (PARTITION BY cliente) AS pior_cliente
  FROM parcela
);
```
:::

```svg alt="Três caixas, uma dentro da outra: a parcela atrasada de 500, o contrato de 1.500 e a cliente com 3.500" legenda="A dívida é a mesma. Cada definição de vencido desenha uma caixa maior em volta da anterior, e por isso as somas nunca trocam de ordem."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><rect x="10" y="14" width="380" height="196" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="24" y="50" width="250" height="146" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><rect x="38" y="88" width="104" height="94" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="376" y="38" fill="#34d399" font-size="15" text-anchor="end" font-weight="700">cliente Ana</text><text x="262" y="76" fill="#facc15" font-size="15" text-anchor="end" font-weight="700">contrato C1</text><text x="90" y="112" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">atrasada</text><rect x="50" y="124" width="80" height="44" rx="6" fill="#6aaeff"/><text x="90" y="152" fill="#10151c" font-size="17" text-anchor="middle" font-weight="700">500</text><rect x="150" y="124" width="50" height="44" rx="6" fill="#facc15"/><text x="175" y="152" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">500</text><rect x="208" y="124" width="50" height="44" rx="6" fill="#facc15"/><text x="233" y="152" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">500</text><rect x="288" y="124" width="88" height="44" rx="6" fill="#34d399"/><text x="332" y="152" fill="#10151c" font-size="17" text-anchor="middle" font-weight="700">2.000</text><text x="12" y="234" fill="#6aaeff" font-size="15" text-anchor="start">parcela: 500</text><text x="200" y="234" fill="#facc15" font-size="15" text-anchor="middle">contrato: 1.500</text><text x="388" y="234" fill="#34d399" font-size="15" text-anchor="end">cliente: 3.500</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M90 118H175H233H332"/></circle></svg>
```

500, 1.500 e 3.500. Nenhuma está errada, e cada uma serve a alguém. Quem cobra quer saber o que já venceu: 500. A norma brasileira caracteriza como problemático o **instrumento** com atraso superior a 90 dias [@cmn4966, art. 3º], o que leva ao contrato: 1.500. E, quando um instrumento cai no terceiro estágio de risco, ela manda levar junto os outros da mesma contraparte, com exceção para os de risco bem menor [@cmn4966, art. 37, § 5º e 6º]: 3.500. A leitura das três consultas à luz da norma é desta aula, e não é orientação contábil. O que significa cada estágio está em [aula:perdaesperada].

::: teorema As três somas têm ordem
Se os saldos não são negativos, então, para qualquer corte,
$$ \text{por parcela} \le \text{por contrato} \le \text{por cliente} $$
:::
::: demonstracao
Se uma parcela passa do corte, o pior atraso do contrato dela também passa, e o do cliente também. O conjunto de linhas somado na primeira conta está dentro do da segunda, que está dentro do da terceira. Somar mais linhas de saldo não negativo não diminui o total.
:::

O teorema dá um alarme barato. Se um dia o total por contrato aparecer **menor** que o total por parcela, há defeito em alguma carga, seja qual for a regra adotada.

## Linhas 5 e 12: guarde a causa, e não o veredito
A estrela da aula guarda `dias_atraso`. Poderia guardar uma coluna `vencido`, com sim ou não. Ocuparia menos e pareceria mais clara. Seria um erro caro.

::: teorema O número responde a todos os cortes; o veredito, a um só
Com `dias_atraso` gravado, a soma do que passou de $t$ dias se calcula para todo $t$. Com o veredito "passou de 90" gravado, não se calcula para nenhum outro $t$ inteiro, a partir de zero.
:::
::: demonstracao
Para o número, a condição $\text{dias} > t$ se avalia linha a linha. Para o veredito, use o teste dos dois passados. Se $t < 90$, compare um contrato com $t$ dias de atraso e outro com $t + 1$: o veredito é "não" nos dois, e só o segundo passa de $t$. Se $t > 90$, compare um com 91 dias e outro com $t + 1$: o veredito é "sim" nos dois, e só o segundo passa de $t$.
:::

```sql rodar
CREATE TABLE foto (contrato VARCHAR, saldo INTEGER, dias_atraso INTEGER);
INSERT INTO foto VALUES ('C1', 8000, 0), ('C2', 5000, 95),
                        ('C3', 12000, 75), ('C4', 3000, 120);
CREATE TABLE corte (regra VARCHAR, desde INTEGER);
INSERT INTO corte VALUES ('gestão', 60), ('norma', 90), ('cobrança', 5);
SELECT c.regra, c.desde, sum(f.saldo) AS vencido
FROM corte AS c JOIN foto AS f ON f.dias_atraso > c.desde
GROUP BY ALL
ORDER BY c.desde;
```

Três áreas, três cortes, uma tabela. O corte virou dado, com nome. Compare com o conserto da primeira passada, que tinha um corte só: ele serve quando a empresa concorda em uma definição. Quando há três definições legítimas, forçar uma só empurra as outras duas para planilhas.

Há um limite. Uma regra como a do cliente, com a exceção da norma, não é um corte em uma coluna. Nesse caso, grave a causa **e** o veredito, com a versão da regra que o produziu.

## O que a conferência diária prova
A decisão da aula manda comparar os três modelos todo dia. Quando os totais batem, o que se sabe?

::: experimento Dois dias iguais e um defeito que já existia
A visão `foto` soma por contrato. A outra conta soma por parcela.
```sql rodar
CREATE TABLE parcela (contrato VARCHAR, saldo INTEGER, atraso INTEGER);
CREATE VIEW foto AS
SELECT contrato, sum(saldo) AS saldo, max(atraso) AS atraso
FROM parcela GROUP BY contrato;
CREATE VIEW confere AS
SELECT (SELECT sum(saldo) FROM parcela WHERE atraso > 90) AS tfn,
       (SELECT sum(saldo) FROM foto WHERE atraso > 90) AS estrela;
INSERT INTO parcela VALUES ('C2', 5000, 95), ('C3', 12000, 75);
CREATE TABLE dias AS SELECT 1 AS dia, * FROM confere;
INSERT INTO parcela VALUES ('C5', 700, 40), ('C5', 700, 10);
INSERT INTO dias SELECT 2, * FROM confere;
UPDATE parcela SET atraso = 91 WHERE contrato = 'C5' AND atraso = 40;
INSERT INTO dias SELECT 3, * FROM confere;
SELECT *, estrela - tfn AS diferenca FROM dias ORDER BY dia;
```
:::

Nos dias 1 e 2, tudo bate. As duas definições já eram diferentes. Faltava um contrato que as separasse. A conferência diária testa os **dados de hoje**, e não a igualdade das regras.

Dá para provar a igualdade em vez de esperar? Em geral, não há programa que decida. Para a linguagem de consultas em que se baseia a parte principal do SQL, saber se uma consulta está sempre contida em outra é um problema indecidível [@abiteboul1995, cap. 6]. E, se houvesse programa para decidir a igualdade, haveria para a inclusão: $A$ está contida em $B$ quando $A$ e "$A$ e $B$" são iguais.

O que se faz é criar os contratos que separam as regras, antes que a carteira os crie. Para esta pergunta, uma lista curta resolve muito: um contrato com duas parcelas, só uma vencida; um com exatamente 90 dias; um cliente com dois contratos; um contrato quitado; um saldo zerado; uma correção com data antiga. Rode os modelos sobre essa carteira de mentira a cada mudança de código. Como comparar os dados de verdade, contrato por contrato, está em [aula:reconciliar].

## A ordem em que se carrega também é parte da resposta
Um último motivo de diferença não está em regra nenhuma. Se a 3FN é lida às 8h02 e a estrela foi carregada às 6h, os pagamentos das 7h explicam a diferença. Antes de investigar, compare os três **até o mesmo instante**. [aula:htap] prova que a parte mais atrasada decide qual instante é possível.

# quebre
## A estrela que foi corrigida
O defeito da primeira passada, um corte escrito em dois lugares, faz barulho: dois números diferentes na mesma tela. Este não faz.

O contrato C2 valia 4.000 desde 15 de setembro, segundo o sistema central. No dia 28 chegou um ajuste: desde o dia 15, o valor certo era 5.000. Qual era o saldo no dia 20?

```sql rodar
CREATE TABLE chegou (contrato VARCHAR, vale_em DATE, carga DATE,
                     saldo INTEGER, origem VARCHAR);
INSERT INTO chegou VALUES
  ('C2', '2026-09-01', '2026-09-01', 5000, 'central'),
  ('C2', '2026-09-15', '2026-09-15', 4000, 'central'),
  ('C2', '2026-09-15', '2026-09-28', 5000, 'ajuste');
SELECT q.pergunta, c.saldo, c.origem
FROM (VALUES
  (1, 'o que o banco sabia no dia 20', DATE '2026-09-20'),
  (2, 'o que se sabe hoje do dia 20', DATE '2026-09-30')
) AS q(n, pergunta, sabido_ate)
JOIN chegou AS c
  ON c.vale_em <= DATE '2026-09-20' AND c.carga <= q.sabido_ate
QUALIFY row_number() OVER (
  PARTITION BY q.n ORDER BY c.vale_em DESC, c.carga DESC) = 1
ORDER BY q.n;
```

As duas respostas estão certas. Quem pergunta "qual era o saldo no dia 20?" quase nunca diz qual das duas quer. A diferença entre as duas datas, a do fato e a da chegada, está em [aula:fato] e [aula:scd]. O que é próprio desta aula: **cada modelo escolhe uma leitura sem avisar**. A foto nunca refeita responde à primeira. A estrela refeita, à segunda. A 3FN responde a hoje e não sabe que havia pergunta.

Uma estrela pode mudar de lado em uma noite. Um reprocessamento bem-intencionado, para "corrigir setembro", troca a primeira leitura pela segunda em todas as linhas. O nome da tabela continua igual. Quem a usava como prova ficou sem ela.

Duas defesas baratas: uma coluna `refeita_em` em cada foto, e a proibição de reprocessar uma foto que já foi entregue a alguém de fora. Quem quiser as duas leituras cria duas tabelas.

## Três contratos em quarenta
O Banco Alameda, as pessoas e os números desta cena são fictícios.

Em março, a auditora Noêmia pediu o saldo de 40 contratos "em 20 de setembro". Raul cuida da estrela. Respondeu em uma tarde, com a planilha e um gráfico. Ninguém reclamou.

Em outubro veio a segunda rodada: para os mesmos 40, de qual sistema saiu cada saldo? A estrela não guarda isso, e o pedido foi para Iolanda, que cuida do vault. Ela trouxe a origem e, por hábito, o saldo. Em 37, tudo igual. Em 3, não. Raul tinha escrito 5.000 onde o banco, no dia 20, sabia 4.000.

Iolanda demorou uma hora para entender e outra para decidir o que fazer com aquilo. A estrela tinha sido refeita em 29 de setembro. Raul não errou a consulta. Respondeu "o que se sabe hoje". Noêmia, pelo pedido de outubro, queria "o que se sabia".

```svg alt="Linha do tempo de setembro: no dia 15 chega 4.000, no dia 28 chega um ajuste de 5.000 que vale desde o dia 15, e a pergunta é sobre o dia 20" legenda="O ajuste do dia 28 volta no tempo e muda a resposta sobre o dia 20. À esquerda, o que o banco sabia naquele dia. À direita, o que sabe agora."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><path d="M20 92H384" stroke="#a9b7c6" stroke-width="3"/><circle cx="70" cy="92" r="8" fill="#6aaeff"/><text x="70" y="122" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">15</text><circle cx="188" cy="92" r="8" fill="#facc15"/><text x="188" y="122" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">20</text><circle cx="300" cy="92" r="8" fill="#f472b6"/><text x="300" y="122" fill="#f472b6" font-size="16" text-anchor="middle" font-weight="700">28</text><text x="70" y="72" fill="#6aaeff" font-size="15" text-anchor="middle">chega 4.000</text><text x="300" y="72" fill="#f472b6" font-size="15" text-anchor="middle">ajuste: 5.000</text><text x="188" y="72" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">a pergunta</text><text x="12" y="28" fill="#a9b7c6" font-size="15" text-anchor="start">setembro</text><path d="M300 54Q188 18 78 54" fill="none" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="6 5"/><rect x="12" y="142" width="180" height="70" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="102" y="168" fill="#e6edf3" font-size="15" text-anchor="middle">o que se sabia</text><text x="102" y="196" fill="#6aaeff" font-size="18" text-anchor="middle" font-weight="700">4.000</text><rect x="208" y="142" width="180" height="70" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="298" y="168" fill="#e6edf3" font-size="15" text-anchor="middle">o que se sabe</text><text x="298" y="196" fill="#f472b6" font-size="18" text-anchor="middle" font-weight="700">5.000</text><circle class="pulso" r="6" fill="#f472b6"><animateMotion dur="4s" repeatCount="indefinite" path="M300 54Q188 18 78 54"/></circle><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="4s" repeatCount="indefinite" path="M20 92H188"/></circle></svg>
```

Ela procurou Raul primeiro. Ele ficou em silêncio e depois disse: "a pergunta era ambígua". Era. Disse também: "se você mandar só a origem, sem o saldo, ninguém nota". Também era verdade, e os dois sabiam disso.

Raul tinha um motivo que não era vaidade. No ano anterior, um colega avisou de um erro dele mesmo, e o aviso apareceu na avaliação como "retrabalho com a auditoria". Berenice, que coordena a área, contava com o terceiro ano sem apontamentos e tinha escrito isso no plano da equipe. Noêmia, por sua vez, já tinha fechado um capítulo do relatório com a planilha de março. Reabrir custaria a ela uma semana e uma conversa difícil com o próprio chefe.

Os quatro perdiam alguma coisa com a verdade. Nenhum deles tinha feito nada errado.

### O erro do colega é o que mais se cala
Anna Gold, Ulfert Gronewold e Steven Salterio testaram uma situação parecida com 198 auditores de uma grande firma na Alemanha. Cada um lia um caso em que se descobre um erro em um papel de trabalho já revisado, e dizia, de 0 a 10, qual a chance de avisar. O erro era próprio ou de um colega. O escritório do caso era descrito como aberto a erros ou como um lugar em que errar tem consequência [@gold2010, p. 18-19].

Quando o erro era **próprio**, o clima não mudou a disposição de avisar: 8,65 no escritório aberto e 8,80 no outro, sem diferença significativa. Quando era **de um colega**, mudou: 8,91 contra 7,86 [@gold2010, p. 24]. Onde se pune, a pessoa denuncia a si mesma e protege o outro.

As ressalvas importam. É a versão preliminar do estudo, e o artigo publicado em 2014 pode trazer ajustes. Todos responderam sobre um caso no papel, e um terço marcou a nota máxima. Dizer que avisaria não é avisar. O estudo também tratou de erro, e o de Raul nem era um erro. O uso aqui é modesto: o silêncio de Iolanda, se viesse, não seria falta de caráter. Seria o efeito previsível do que aconteceu com o colega no ano anterior.

### Três caminhos, nenhum de graça
**Mandar só a origem.** Ninguém se expõe hoje. Noêmia assina um relatório com três saldos que não respondem à pergunta dela, e a diferença está guardada no vault, com data, esperando a próxima pessoa curiosa.

**Mandar a correção como "ajuste técnico".** Sai rápido. Se ela perguntar o que mudou, a resposta curta vai parecer esconderijo.

**Mandar as duas leituras, dizendo por que a primeira resposta foi a outra.** É o caminho mais caro. Reabre o capítulo de março e expõe que a estrela foi refeita sem registro.

Foram pelo terceiro, com uma condição que Raul pôs e que era justa: a mensagem sairia assinada pelos dois, e com a palavra "leitura", e não "erro". Iolanda pôs outra: que saísse no mesmo dia, antes de alguém pedir a Berenice que revisasse o texto.

"Noêmia, a sua pergunta de março tem duas leituras, e em 3 dos 40 contratos elas dão números diferentes. A planilha de março traz o saldo do dia 20 como o conhecemos hoje. Se a pergunta é o que o banco sabia naquele dia, os valores são os da coluna nova. A diferença vem de ajustes que chegaram em 28 de setembro. Qual das duas leituras o seu teste usa? As duas podem ser refeitas, e a segunda só no vault. A estrela foi recalculada em 29 de setembro e não registrou isso; a partir desta semana, registra."

O preço veio. Noêmia ampliou a amostra de 40 para 120 contratos, e Iolanda e Raul perderam nove dias. O relatório trouxe um apontamento sobre o reprocessamento sem registro. Berenice perdeu o terceiro ano limpo e ficou dois dias sem falar com ninguém. Depois disse a frase que mudou alguma coisa: que o "retrabalho" do ano anterior também tinha sido isto, e que ela ia corrigir aquela avaliação.

Não se sabe se foi a melhor saída. Se Noêmia tivesse respondido "a leitura de hoje me serve", os nove dias teriam sido gastos por um escrúpulo. Eles decidiram sem saber.

::: exercicio A resposta que já foi entregue
Um hospital informou à vigilância o número de leitos ocupados em 12 de maio: 318. O dado veio de uma tabela refeita depois. No dia, o painel mostrava 291, porque uma ala lançou as internações com atraso. A vigilância pede agora a "série como foi vista na época". Você descobre a diferença, e quem respondeu da primeira vez está de férias. Escreva a mensagem à vigilância, em até oito linhas, e diga com quem fala antes de enviar.
:::
::: solucao
**Antes:** quem coordena a área e responde pela informação, no mesmo dia. A pessoa de férias não precisa ser interrompida, e o nome dela não entra na mensagem.

**Uma versão:** "O número de 12 de maio tem duas leituras. No dia, o painel mostrava 291. Uma ala registrou internações com atraso, e a contagem corrigida é 318, a que enviamos em junho. Os dois estão certos para perguntas diferentes: 291 é o que se via, e 318 é o que havia. Segue a série com as duas colunas e a data de cada correção. Para os dias anteriores a abril, não guardamos o que se via, e a coluna está vazia por isso. Se a decisão de vocês usou o número de junho como 'o que se via', podemos conversar hoje."

**Correção, de 0 a 5.** Dá os dois números e diz o que cada um mede (1). Explica a causa sem apontar pessoa ou ala como culpada (1). Diz o que não consegue recuperar (1). Oferece ajuda sobre o efeito da resposta anterior (1). Avisa quem responde pela área antes, sem usar isso para adiar (1).
:::

**Um degrau acima.** Uma principal lê o caso e muda o formulário: todo pedido de auditoria com uma data passa a trazer a pergunta "como se sabia ou como se sabe?", e a resposta traz o nome da tabela e o dia em que foi refeita. Quem dirige lê a própria parte. "Três anos sem apontamentos" era uma meta que media silêncio. Enquanto valesse, o caminho mais seguro para todo mundo era não olhar para o saldo.

## O que mais costuma quebrar com três modelos
| O que se vê | O que costuma ser |
|---|---|
| a estrela tem contratos que a 3FN não tem | exclusão na origem que a carga não captura; veja [aula:cdc] |
| o vault tem dois saldos para o mesmo dia | dois sistemas discordam, e ninguém escolheu quem vale |
| tudo bate, menos no primeiro dia do mês | fusos ou horários de corte diferentes |
| a diferença é sempre a mesma | uma linha fixa, como o cliente "desconhecido", de um lado só |
| bate no total e não por produto | contrato mudou de produto, e um dos modelos guarda o antigo |

A última linha é a mais traiçoeira. O total esconde trocas dentro dele. Compare no menor nível que as duas pontas têm.

# agora
## Exercícios, da leitura à qualificação
::: exercicio Quem responde?
Para cada pergunta, diga quais modelos a respondem: 3FN só com valores atuais, foto diária nunca refeita, vault completo. (a) Quantos contratos existem hoje? (b) Em que dia o saldo do C2 mudou pela última vez? (c) Quantas correções chegaram com data antiga em setembro? (d) Qual era o vencido por produto no dia 12, como se sabia?
:::
::: solucao
(a) Os três. (b) A foto responde com precisão de um dia, e só para o que ela viu: duas mudanças no mesmo dia viram uma. O vault responde. A 3FN, não. (c) Só o vault: a foto guarda o saldo de cada noite, e um saldo que muda por correção é igual a um que muda por pagamento. (d) A foto e o vault. No vault, a consulta precisa também da regra dos 90 dias.
:::

::: exercicio Dois modelos juntos
Um banco guarda a foto nunca refeita **e** a refeita. Das quatro perguntas do programa de "A ideia", quais passam a ter resposta? E ele precisa ainda de um vault?
:::
::: solucao
Juntas, elas respondem a tudo o que cada uma respondia: saldo de hoje, dia 2 como se sabia e dia 2 como se sabe. Falta "quem informou". Para ver que falta mesmo, use o teste: duas histórias com os mesmos saldos e datas, uma toda do sistema A e outra toda do B, deixam as duas fotos iguais.

Se a auditoria nunca pergunta a origem, o par resolve com muito menos peças. Se pergunta, uma coluna de origem na foto cobre o caso de um sistema por contrato, e deixa de cobrir quando dois sistemas informam o mesmo contrato no mesmo dia.
:::

::: exercicio Quando a ordem se quebra
O teorema das três somas supõe saldo não negativo. Dê um exemplo em que o total por contrato é menor que o por parcela, e diga se é defeito.
:::
::: solucao
Um contrato tem uma parcela vencida de 500 e um crédito de −200, de um pagamento em dobro. Por parcela, 500. Por contrato, 300. Não é defeito de carga: é uma regra que falta. Alguém precisa decidir se o crédito abate a dívida. Enquanto não decide, o alarme do teorema continua útil, porque leva a pergunta a quem pode responder.
:::

::: exercicio A cópia se paga?
Um painel faz 900 consultas por dia. Cada uma leva 0,8 s na base e 0,1 s na estrela. A carga da estrela leva 12 minutos. (a) Ela se paga? (b) O motor é trocado, e a consulta na base cai para 0,15 s. E agora? (c) Que motivo faria você mantê-la mesmo assim?
:::
::: solucao
(a) $M/(b-e) = 720/0{,}7 \approx 1.029$ consultas. Com 900, não se paga em trabalho de máquina. Pode valer pela espera: 0,8 s é muito para uma tela, e a conta soma o tempo da madrugada com o do meio-dia como se fossem iguais. (b) $720/0{,}05 = 14.400$. Longe. (c) Se ela guarda fotos que a base não guarda, ou se é o único lugar com a regra escrita e testada. O primeiro motivo é memória. O segundo se resolve com uma visão.
:::

::: exercicio Refaça o experimento de Rostock
Você tem os tempos de 13 consultas em dois modelos, uma execução de cada. Escreva o que mudaria no desenho para poder afirmar "o vault é X vezes mais lento", e o que ainda não poderia afirmar.
:::
::: solucao
Repetir cada consulta ao menos dez vezes, em ordem sorteada, e publicar a faixa. Usar três tamanhos, um deles maior do que a memória. Testar o vault com e sem tabela de versões atuais, porque são custos separados. Dar aos dois modelos as mesmas perguntas de história, já que é para isso que o vault existe: medir só o presente avalia uma ferramenta pelo que ela não promete. Registrar versão e configuração.

Ainda não daria para falar de outro banco, de outra proporção entre fatos e dimensões, nem de quanto tempo uma pessoa leva para escrever cada consulta.
:::

::: exercicio Nível de qualificação: o banco que ficou pequeno
Uma cooperativa de crédito tem os três modelos. As seis fontes viraram duas depois de uma fusão de sistemas. O motor novo responde às perguntas do painel em 0,2 s direto na 3FN. A auditoria anual fez, nos últimos três anos, 4 perguntas sobre "o que se sabia", e 31 sobre valores atuais. A conferência diária falhou 11 vezes no ano, 9 por horário de carga. Duas pessoas cuidam de tudo, e uma sai em junho. Recomende.
:::
::: solucao
Há pelo menos duas respostas defensáveis.

**Reduzir a dois.** Congelar o vault, com o que tem, legível e com cópia. Passar a guardar o bruto das duas fontes com data de chegada. Transformar a estrela em visão, menos as fotos diárias, que continuam gravadas e nunca refeitas. As 4 perguntas da auditoria são respondidas pela foto, e a origem, pelo bruto, com trabalho manual. Isso corta uma estrutura e quase toda a conferência.

**Manter o vault e cortar o resto.** Duas fontes ainda discordam, e a cooperativa é regulada. A estrela vira visão sobre o vault com uma tabela de versões atuais. Fica mais caro de manter, e a pessoa que sai em junho é justamente o risco.

As 9 falhas de horário não falam de modelo nenhum: somem quando os três são lidos até o mesmo instante. Descontá-las muda a impressão de que "os modelos divergem".

**Correção, de 0 a 10.** Separa cópia de memória e não joga fora as fotos (2). Usa as 4 perguntas, e não o medo da auditoria (1). Percebe que 9 das 11 falhas têm outra causa (2). Trata a saída de junho como parte da decisão (1). Diz o que se perde na opção escolhida (2). Diz o que faria voltar atrás, com um sinal que se mede (1). Garante que o vault congelado continua legível (1).
:::

## Uma pesquisa que cabe em um mês
**Pergunta.** Na sua organização, quantos pedidos com data no passado dizem qual leitura querem?

**Método.** Junte os pedidos de dados dos últimos seis meses que citam uma data. Duas pessoas, separadas, marcam cada um: "como se sabia", "como se sabe" ou "não dá para saber". Calcule a concordância. Para dez dos ambíguos, responda das duas formas e veja se o número muda.

**Dado.** A parcela de pedidos ambíguos e a de respostas que mudariam.

**Ameaças.** Quem marca conhece os sistemas e adivinha mais do que deveria. Pedidos feitos por voz não aparecem. Dez casos mostram que o problema existe, e não o tamanho dele.

# lembrar
## O que é prova, o que foi medido e o que é escolha
| Afirmação | De que tipo é |
|---|---|
| Um modelo responde se não confunde dois passados com respostas diferentes | provado nesta aula |
| Guardar os dias de atraso atende a qualquer corte; guardar o veredito, a um | provado |
| Por parcela, por contrato e por cliente formam uma escada | provado, com saldo não negativo |
| Escolher a versão atual custou quase metade do tempo do vault | medido por nós, em um computador |
| Por coluna, o vault levou 4,3 vezes o tempo da estrela | medido em 2016, uma execução por consulta [@schiller2016] |
| O tipo de pergunta decide em qual esquema se erra menos | medido com 143 estudantes [@phillips1989] e com oito modelos de linguagem [@kohita2025] |
| Um modelo por papel | escolha: depende de quantas fontes há e de quem pergunta pelo passado |

**Até onde lemos.** Das 11 obras desta aula, quatro foram vistas só no resumo ou em trechos dele: Yessad, Bojičić, Orso e Schuff. A nota de cada uma diz qual foi o caso. Nenhum argumento central se apoia só nelas.

::: debate Três modelos ou um modelo e várias visões?
**Vários.** Kohita sugere manter versões do esquema para tipos diferentes de consulta, com as tabelas normalizadas para o que exige integridade e as largas para busca [@kohita2025, p. 6]. É a decisão do Banco Alameda, defendida por outro caminho.

**Um só.** Cada cópia precisa de carga, de dono e de conferência, e o nosso ensaio mostra que motores por coluna encurtam a vantagem da estrela para poucos milissegundos.

**O que decide.** Separe as duas razões para ter outra tabela. Se é **velocidade**, meça, e aceite que a resposta muda com o motor. Se é **memória**, nenhum motor substitui: o que não foi guardado não volta.
:::

## Perguntas em aberto
::: aberto Escolher o modelo pela pergunta, sozinho
Kohita propõe um passo que leia a pergunta e escolha o esquema antes de escrever a consulta, e deixa isso como trabalho futuro [@kohita2025, p. 6-7]. **Falta saber** se a escolha errada custa mais do que ter um esquema só. **Método:** mesmas perguntas, com e sem o passo, em uma base com história. **Ameaça:** perguntas de teste são mais claras do que as reais.
:::

::: aberto Um teste justo para os três
Não encontramos, nesta busca, um experimento publicado que meça 3FN, estrela e vault com as mesmas perguntas de presente **e** de passado, em mais de um tamanho e com repetição. **Dado:** uma carteira gerada, com correções de data antiga. **Medida:** tempo, espaço, e respostas certas. **Mudaria a conclusão:** se as consultas de passado na estrela custarem o mesmo que no vault, sobra a este só a origem.
:::

## Para onde levar isto
- Em [aula:catalogo], como achar de qual carga saiu um número.
- Em [aula:contrato], onde a frase "como se sabia" vira parte do combinado.
- Em [aula:backfill], como refazer um período sem apagar o que já foi entregue.

Duas perguntas para a segunda-feira. A primeira, para a sua estrela: **"esta foto já foi refeita, e onde está escrito?"**. A segunda, para o próximo pedido com data: "você quer o que se sabia naquele dia, ou o que se sabe hoje?".
