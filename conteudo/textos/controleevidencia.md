# ideia
## Cumprir e conseguir mostrar são duas coisas
*Textos oficiais lidos em 30 de dezembro de 2026, para estudo. Nada aqui é orientação jurídica nem de auditoria. Confirme alcance, redação e prazo com quem responde por isso na sua organização.*

A primeira passada juntou quatro elos: artigo, controle, dono e prova. Parece uma corrente só. São duas propriedades diferentes, e um sistema pode ter uma sem a outra.

Travis Breaux as separa em sua tese. Um sistema **conforme** não exibe comportamento que a norma proíbe. Um sistema **responsável** permite ligar cada comportamento, permitido ou não, à parte do sistema que o produziu e à regra que o governa. E ele nota o que incomoda: um sistema conforme pode não ser responsável, e então não tem como mostrar o cuidado que teve [@breaux2009, p. 8].

| | Consegue mostrar | Não consegue mostrar |
|---|---|---|
| **Cumpre** | O ideal, e o mais raro | A varredura de Noa: feita toda semana, guardada nunca |
| **Não cumpre** | A conta de Iara, 23 dias aberta, com data e motivo | Ninguém sabe, e o painel está verde |

Noa está na segunda casa da primeira linha. O protesto dela, "eu faço toda semana", era verdadeiro. A linha de baixo guarda a surpresa: **não cumprir e conseguir mostrar** é melhor lugar para estar do que parece. Quem sabe que falhou, quando e por quê, conserta. A última casa é a que afunda organizações, e ela é idêntica, por fora, à primeira.

::: definicao Prova de um controle, nesta aula
Um registro que outra pessoa consegue examinar, produzido **por causa** da execução do controle ou da busca pela falha dele, com três datas conhecidas: quando o fato aconteceu, quando foi registrado e quando foi entregue a quem pediu.
:::

A definição é da aula. As três datas parecem burocracia até o dia em que a segunda é trocada. Esse dia aparece em "Quebre de propósito".

## O controle age, e a prova é o que volta
Pense no chuveiro. Você gira a torneira, a água esquenta, a pele avisa, você gira de novo. Sem a pele, a torneira continua funcionando, e ninguém sabe se a água queima.

Um controle é a mão na torneira. A prova é a pele. Vista assim, ela deixa de ser um documento para a auditoria e vira a parte do sistema que permite **corrigir**. Isso muda três decisões de desenho.

- **Para quem a prova vai primeiro?** Para quem pode consertar. A auditoria lê a mesma, depois.
- **Com que atraso?** Uma prova que chega em março sobre o mês de junho não corrige junho.
- **O que acontece quando ela não chega?** O silêncio precisa ser um sinal, e não um descanso. A pele que parou de sentir é uma emergência.

A imagem é da aula. A regra dos bancos diz algo parecido com outras palavras, como mostra a seção seguinte.

## O que duas resoluções pedem, e o que é escolha sua
A Resolução CMN 4.893 manda instituir **mecanismos de acompanhamento e controle** para assegurar que a política de segurança, o plano de resposta e os requisitos de nuvem sejam implantados e efetivos. Eles incluem processos, testes e trilhas de auditoria; métricas e indicadores adequados; e identificar e corrigir deficiências. A auditoria interna os testa periodicamente, quando aplicável [@cmn4893, art. 21].

A Resolução CMN 4.968, de 2021, é mais larga. Trata do sistema de controles internos inteiro. Pede que os controles sejam contínuos e efetivos, que seu cumprimento seja **verificado** e que os desvios sejam prontamente corrigidos. Pede também um relatório anual com três coisas: a avaliação da efetividade; as recomendações, com cronograma; e a **manifestação das áreas** sobre as deficiências achadas antes e o que fizeram com elas [@cmn4968, art. 4º a 6º].

| Assunto | As resoluções exigem | Não achamos nelas |
|---|---|---|
| Existir acompanhamento, com testes e correção | Sim, para quem elas alcançam | |
| Guardar documentos à disposição do Banco Central | Sim, por cinco anos, com inícios diferentes | |
| Uma matriz de requisito, controle, dono e prova | | A forma é escolha da casa |
| Prazo de validade para cada prova | | A casa define e justifica |
| Número mínimo de casos examinados | | Idem |
| Ferramenta de conformidade | | Idem |

A coluna da direita é onde a arquitetura trabalha. E é onde alguém vai dizer "a norma exige a planilha". Não exige. Ela exige o que a planilha deveria tornar possível.

A proteção de dados traz a mesma dupla, e em uma palavra. Entre os princípios da LGPD está o da **responsabilização e prestação de contas**: demonstrar que se adotaram medidas eficazes e capazes de comprovar o cumprimento das normas, e também a **eficácia** dessas medidas [@lgpd2018, art. 6º, X]. Leia devagar: cumprir, comprovar e mostrar que funcionou. São as três perguntas do ensaio de Ivo. Quando a base do tratamento é o consentimento, a lei ainda diz de quem é a tarefa de provar: do controlador [@lgpd2018, art. 8º, § 2º].

Um cuidado de leitura, que [aula:norma] ensina a fazer. A 4.968 chegou a ter um item sobre **verificar a qualidade** das informações enviadas ao regulador, com testes próprios. O texto compilado mostra que ele foi revogado a partir de 1º de janeiro de 2026 por uma resolução conjunta de novembro de 2025 [@cmn4968, art. 5º, IV]. Não lemos essa resolução. Se você tem um controle que cita o item, o endereço dele ficou vazio, e a pergunta é para onde a exigência foi.

## Quem tem de provar?
A resposta intuitiva é "quem acusa". No processo civil brasileiro, a regra geral reparte: quem pede prova o fato em que se apoia, e quem se defende prova o que impede ou desfaz aquele fato. O juiz pode repartir de outro modo quando for impossível ou difícil demais para um lado, ou mais fácil para o outro. E há um freio: a mudança **não pode** criar uma tarefa impossível ou excessivamente difícil [@cpc2015, art. 373].

A fiscalização de um banco não é um processo civil, e nada aqui se aplica a ela automaticamente. O raciocínio ajuda por outro caminho. Ele separa duas perguntas que as equipes misturam: *quem consegue produzir a prova mais barato* e *quem perde se ela não existir*. Em um sistema, quem consegue é quase sempre quem o opera. Quem perde pode ser uma cooperada que nunca vai saber que a conta dela ficou aberta.

E ele nomeia o caso difícil: provar que algo **não** aconteceu. "Nenhum prestador acessou", "nenhuma renda foi enviada". Mostrar um fato exige um registro. Mostrar uma ausência exige mostrar que você procurou, onde e com que olhos. A parte "Veja acontecer" faz isso com uma conta.

## O que fica com as vizinhas
O que torna uma prova suficiente, relevante e confiável, o tamanho da amostra e o prazo ótimo de renovação estão em [aula:respostaseguranca]. A escada de oito provas, da palavra à falha provocada, em [aula:tresLinhas]. As quatro medidas de um exame e o que acontece quando ele só olha 1% do problema, em [aula:regula60]. Como seguir uma mudança do pedido ao ar, em [aula:rastrearmudanca]. Quanto da verificação uma máquina pode fazer, em [aula:normacodigo].

Aqui ficam quatro perguntas que sobram: a **lista** de onde você tira os casos está completa? Como se prova uma **ausência**? Como saber que a prova **não foi refeita**? E **quais** provas valem o trabalho, se não dá para ter todas?

# imagine
## O que a etiqueta do extintor ainda não conta
A etiqueta ensina bem: nome, data, validade. Quem olha sabe a quem chamar.

**Ela não diz quantos extintores o prédio tem.** O bombeiro lê a etiqueta do corredor. O do subsolo foi retirado na reforma, e ninguém o procura, porque não há etiqueta para ler. A falta que mais importa não aparece em nenhuma prova. Aparece na **lista**.

**Ela pode ter sido escrita hoje.** Uma etiqueta com a data de março se preenche em dezembro, com a mesma caneta. Olhando só para ela, não há como saber.

**Ela diz que alguém revisou, e não que apaga fogo.** O extintor pode estar carregado e ser do tipo errado para um incêndio elétrico. A etiqueta responde à pergunta que foi feita à pessoa que a preencheu.

**Ela esconde o motivo.** Três anos de etiquetas em dia, e um dia alguém pergunta por que existe um extintor naquele canto. Ali funcionava a cozinha, fechada em 2019. A prova continuou sendo produzida depois que o risco foi embora. Ninguém tem coragem de parar.

# preveja
## Quantas organizações conseguem mostrar que a cópia volta?
Em 2021, o Tribunal de Contas da União perguntou a organizações federais como faziam cópias de segurança, e pediu evidências junto. Das 422 procuradas, 410 responderam. Preveja: quantas conseguiriam mostrar um registro de que a cópia foi testada, isto é, de que os dados voltaram?

O quadro das cópias em si é bom. Entre as que tratam bases de dados, 99,2% fazem cópia completa periodicamente [@tcu1109, p. 1]. Agora siga a corrente até a prova.

| Passo | Quantas | De 410 |
|---|---|---|
| Responderam | 410 | 100% |
| Fazem algum teste de restauração | 194 | 47% |
| Dessas, documentam o teste | 78 | **19%** |

```svg alt="Três barras: 410 organizações responderam, 194 testam a restauração e 78 testam e documentam" legenda="Compare a segunda barra com a terceira: 116 organizações fizeram o teste e não guardaram o registro. A última barra é conta da aula."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Da cópia feita à cópia provada</text><text x="14" y="56" font-size="15" fill="#e6edf3" text-anchor="start">responderam ao tribunal</text><rect x="14" y="64" width="307.5" height="26" rx="4" fill="#a9b7c6" /><text x="329.5" y="83" font-size="18" fill="#a9b7c6" text-anchor="start" font-weight="700">410</text><text x="14" y="118" font-size="15" fill="#e6edf3" text-anchor="start">testam a volta de algum modo</text><rect x="14" y="126" width="145.5" height="26" rx="4" fill="#6aaeff" /><text x="167.5" y="145" font-size="18" fill="#6aaeff" text-anchor="start" font-weight="700">194</text><text x="14" y="180" font-size="15" fill="#e6edf3" text-anchor="start">testam e documentam</text><rect x="14" y="188" width="58.5" height="26" rx="4" fill="#34d399" /><text x="80.5" y="207" font-size="18" fill="#34d399" text-anchor="start" font-weight="700">78</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">organizações federais, 2021</text></svg>
```

A última linha é conta nossa: o tribunal informa que 116 das 194 não documentam [@tcu1109, p. 1]. Menos de uma em cada cinco chega ao fim. E são números de 2021, declarados pelas próprias organizações.

Repare no formato, que é o da Girassol em escala de país. Quase todas têm o controle. Metade sabe se funciona. Uma em cinco consegue mostrar. As que testam e não anotam estão na casa de Noa: fizeram a parte cara e perderam a barata.

## "Se houvesse uma falha, o relatório anual diria"
Empresas abertas nos Estados Unidos precisam avaliar os próprios controles sobre as contas e publicar o resultado. Preveja: entre empresas que tiveram de **corrigir** suas demonstrações por causa de controles fracos, quantas tinham avisado antes que os controles eram fracos?

Sarah Rice e David Weber olharam para os relatórios publicados enquanto o erro estava em curso. **32,4%** avisaram [@rice2012]. As outras disseram que os controles funcionavam. E a proporção caiu com o tempo. Lemos o resumo do artigo e o texto que a dupla escreveu sobre ele.

O desenho do estudo é elegante. Como as contas foram refeitas depois, sabe-se que a fraqueza existia. Só falta ver se o relatório a viu. O limite está no mesmo lugar: são empresas em que algo deu errado a ponto de refazer as contas. Nada se conclui sobre as demais.

O estudo achou também **onde** o aviso falhava mais. Empresas maiores, as que precisavam de capital e as que pagavam mais à firma de auditoria por outros serviços avisavam menos. Mais esforço de auditoria e troca recente de auditoria ou de direção andavam com avisar mais. São associações. Elas sugerem que a prova depende de quem ganha com a notícia, o que nenhuma matriz mostra.

## "Auditoria de fora acha mais"
Parece certo. William Kinney e Marcy Shepardson aproveitaram um calendário americano em que empresas pequenas entraram em regras diferentes em anos diferentes. Algumas passaram a ter os controles auditados por uma firma externa. Outras, só a publicar o relatório da própria direção.

A revelação de fraquezas subiu muito nos dois grupos, e subiu de modo **parecido**. O custo da auditoria mais do que dobrou no primeiro [@kinney2011]. Lemos o resumo. O resultado vale para empresas pequenas, daquele período.

Os dois estudos juntos impedem duas conclusões rápidas. A avaliação publicada, sozinha, perde a maioria das fraquezas que viram erro. E a obrigação de **olhar e assinar** já faz aparecer muita coisa, mesmo sem ninguém de fora. A sua matriz faz a segunda parte. Não a venda como se fizesse a primeira.

## "Quanto mais registro, mais controle"
Sueli, da Girassol, tem 60 controles. Um consultor sugere 240 provas por ano, quatro por controle. O número tranquiliza. Guarde a sua previsão sobre ele até "Quebre de propósito", onde Michael Power explica por que os registros crescem mesmo quando todo mundo reclama deles.

# rodar
## A lista de saídas está completa?
Na primeira passada, a equipe pediu ao setor de pessoal e aos contratos a lista de quem saiu, e achou a conta de Iara aberta por 23 dias. O passo certo foi buscar os casos em uma fonte que não é a própria regra. Falta a pergunta seguinte: e quem não está em **nenhuma** das duas listas?

Parece impossível contar o que ninguém anotou. Existe um jeito, inventado para contar peixes. Marque alguns e solte. Pesque de novo e veja que fração já tem marca. A mesma ideia serve para listas de pessoas.

Neste ano, a Girassol tem 40 saídas na lista de pessoal e 18 na de contratos. Doze nomes estão nas duas. Os números são inventados.

::: teorema A conta das duas listas
Seja $N$ o total desconhecido. A lista A tem $a$ nomes, a lista B tem $b$, e $m$ estão nas duas. Se estar em uma lista não muda a chance de estar na outra, então $N$ se estima por
$$ \hat{N} = \frac{a\,b}{m} $$
Se estar em A **aumenta** a chance de estar em B, essa conta tende a dar **menos** que o total verdadeiro.
:::

::: demonstracao
Chame de $p$ a chance de alguém estar em A e de $q$ a de estar em B. Em média, $a = Np$ e $b = Nq$. Sem ligação entre as listas, $m = Npq$, e $ab/m = N$.

Com ligação positiva, a chance de estar nas duas é $pq + d$, com $d > 0$. Então $m = N(pq + d)$, e
$$ \frac{ab}{m} = N\,\frac{pq}{pq + d} < N . $$
Com ligação negativa, $d < 0$, e a conta exagera. O argumento usa as médias no lugar dos valores sorteados, o que é bom com listas grandes e grosseiro com pequenas.
:::

Na Girassol, $40 \times 18 / 12 = 60$. As duas listas juntas mostram $40 + 18 - 12 = 46$ nomes. Cerca de **14 saídas** não estão em lugar nenhum.

```python rodar
import random


def estimar(na_a, na_b, nas_duas):
    return na_a * na_b / nas_duas


print("RH 40, contratos 18, nas duas 12 ->", round(estimar(40, 18, 12)), "saídas ao todo")
print("vistas em alguma lista:", 40 + 18 - 12)


def media(grude, total=600, vezes=60):
    s, soma = random.Random(7), 0
    for _ in range(vezes):
        a = b = ab = 0
        for _ in range(total):
            em_a = s.random() < 0.6
            chance = 0.3 + (grude if em_a else -1.5 * grude)
            em_b = s.random() < chance
            a, b = a + em_a, b + em_b
            ab += em_a and em_b
        soma += estimar(a, b, ab)
    return soma / vezes


casos = [
    ("sem ligação", 0),
    ("uma puxa a outra", 0.1),
    ("uma evita a outra", -0.1),
]
for nome, grude in casos:
    print(f"{nome:<18} real 600, estimado {media(grude):.0f}")
```

```svg alt="Dois círculos que se cruzam: 28 nomes só na lista de pessoal, 12 nas duas, 6 só na de contratos; fora dos círculos, cerca de 14" legenda="O retângulo tracejado é o total, que ninguém viu. O 14 é estimativa e depende de uma lista não puxar a outra. Números inventados."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Quem saiu e não está em lista nenhuma</text><rect x="12" y="42" width="376" height="196" rx="12" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 6"/><circle cx="150" cy="140" r="76" fill="#6aaeff" fill-opacity="0.18" stroke="#6aaeff" stroke-width="2.5"/><circle cx="238" cy="140" r="56" fill="#facc15" fill-opacity="0.18" stroke="#facc15" stroke-width="2.5"/><text x="122" y="136" font-size="24" fill="#6aaeff" text-anchor="middle" font-weight="700">28</text><text x="204" y="146" font-size="22" fill="#34d399" text-anchor="middle" font-weight="700">12</text><text x="264" y="146" font-size="22" fill="#facc15" text-anchor="middle" font-weight="700">6</text><text x="122" y="160" font-size="15" fill="#6aaeff" text-anchor="middle">só pessoal</text><text x="300" y="82" font-size="15" fill="#facc15" text-anchor="start">contratos</text><text x="348" y="176" font-size="24" fill="#fb8b8b" text-anchor="middle" font-weight="700">14?</text><text x="380" y="214" font-size="15" fill="#fb8b8b" text-anchor="end">fora das duas</text><text x="200" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">46 vistas, cerca de 60 ao todo</text></svg>
```

As três últimas linhas testam a hipótese frágil, com um total que conhecemos: 600. Sem ligação, a conta acerta. Se quem aparece em uma lista tende a aparecer na outra, ela erra para baixo, e bastante. Estatísticos que estudam doenças conhecem o problema: nessa área as listas costumam se puxar, e o total sai subestimado [@chatterjee2019, p. 2].

Na cooperativa, os dois erros são plausíveis. Se contratos copia de pessoal, uma lista puxa a outra, e faltam mais do que 14. Se cada saída vai para um setor **ou** para o outro, uma evita a outra, e faltam menos. Com doze nomes em comum, o número é um palpite, e não uma medida.

Para que serve, então? Para mudar a pergunta. "A lista está completa?" recebe "sim". "A conta sugere uns 14 nomes fora das duas; quem poderia ser?" recebe uma tarefa. Davi lembrou dos estagiários, que saem pela escola. Uma terceira lista, a de quem devolveu crachá na portaria, trouxe nove nomes novos.

## Provar que algo não está lá
A Girassol contratou uma empresa para enviar o jornal mensal. O combinado, escrito, é que a **renda** das pessoas cooperadas nunca vai no arquivo. O critério de pronto pede a prova: uma busca pela renda, com resultado zero. Provar a ausência faz parte do pronto na prática da autora, e [aula:dod] a apresenta. Aqui vamos mais fundo: quanto vale um zero?

Noa escreve três buscas no arquivo enviado.

```sql rodar
create table enviado(cod text, nome text, inc_fx int, obs text);
insert into enviado values
  ('c1', 'Dalva', 3, 'mudou de endereço'),
  ('c2', 'Ruy',   2, 'renda 4200, pediu 2a via'),
  ('c3', 'Célia', 5, null);
create table buscas(busca text, achou bigint);
insert into buscas
  select 'coluna com "renda" no nome', count(*)
  from duckdb_columns()
  where table_name = 'enviado'
    and column_name like '%renda%';
insert into buscas
  select 'palavra "renda" no texto livre', count(*)
  from enviado where obs like '%renda%';
insert into buscas
  select 'faixa de renda com outro nome', count(inc_fx)
  from enviado;
select * from buscas;
```

A primeira devolve zero. É a que estava no combinado, e a equipe ia parar nela. A segunda acha um valor digitado no campo de observações. A terceira acha uma coluna inteira: `inc_fx`, faixa de renda, com nome abreviado em outra língua. **O arquivo tinha a renda em dois lugares, e a prova dizia que não.**

A frase honesta sobre a primeira busca não é "não há renda". É "nenhuma coluna tem renda no nome". Uma nota famosa de estatística médica, de Douglas Altman e Martin Bland, tem no título a regra geral: ausência de evidência não é evidência de ausência [@altman1995]. O caso deles é o de estudos pequenos demais para ver um efeito, lidos como prova de que ele não existe. Lemos o resumo. Uma busca que não enxerga é um estudo pequeno.

## Plante para saber se a busca enxerga
Como dar valor a um zero? Descobrindo a chance de a busca **achar**, quando há algo para achar. Ponha exemplos de propósito em uma cópia do arquivo, variados como a vida: renda no texto, em coluna com outro nome, em número por extenso. Conte quantos a busca encontra.

::: teorema Quanto um zero reduz a dúvida
**1.** Antes da busca, você dá probabilidade $p$ de o dado estar lá. A busca o acha, se estiver, com probabilidade $s$, e nunca acusa à toa. Depois de um resultado zero, a probabilidade de ele estar lá é
$$ \frac{p(1-s)}{p(1-s) + 1 - p} $$
**2.** Se você plantou $k$ exemplos independentes, parecidos com os reais, e a busca achou **todos**, os valores de $s$ abaixo de $0{,}05^{1/k}$ ficam descartados com 95% de confiança.
:::

::: demonstracao
**1.** O zero acontece de dois modos. O dado está lá e escapou, com probabilidade $p(1-s)$, ou não está, com probabilidade $1-p$. A fração do primeiro no total é a fórmula.

**2.** Com sensibilidade $s$, achar os $k$ tem probabilidade $s^k$. Se $s^k < 0{,}05$, o que você viu seria raro demais, e aquele $s$ é descartado. Resolvendo $s^k = 0{,}05$, sai $s = 0{,}05^{1/k}$.
:::

```python rodar
from math import ceil, log


def piso(plantados, confianca=0.95):
    """todos achados: menor sensibilidade compatível"""
    return (1 - confianca) ** (1 / plantados)


def resta(antes, sensibilidade):
    escapa = antes * (1 - sensibilidade)
    return escapa / (escapa + 1 - antes)


print("plantados  piso da busca  dúvida que resta")
for k in (0, 1, 5, 10, 29, 59):
    s = piso(k) if k else 0
    print(f"{k:>9} {s:>14.0%} {resta(0.3, s):>17.1%}")
print("para um piso de 90%:", ceil(log(0.05) / log(0.9)), "itens")
```

A coluna do meio é o piso da busca, e a da direita, a dúvida que resta usando esse piso, para quem começou com 30%. Leia a primeira linha: sem plantar nada, o zero **não muda a dúvida**. Trinta por cento antes, trinta depois. Com dez exemplos achados, a dúvida cai para 10%. Para afirmar que a busca enxerga ao menos 90%, são 29.

```svg alt="Barras da dúvida restante: 30% sem plantar nada, 16,2% com 5 exemplos, 10% com 10, 4% com 29 e 2,1% com 59" legenda="A primeira barra é a busca que ninguém testou: o zero dela não muda nada. Cada barra usa o piso de 95% da sensibilidade."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">A dúvida que resta depois de um zero</text><text x="84" y="77" font-size="17" fill="#facc15" text-anchor="end" font-weight="700">0</text><rect x="96" y="60" width="240" height="24" rx="4" fill="#fb8b8b" /><text x="344" y="77" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">30%</text><text x="84" y="113" font-size="17" fill="#facc15" text-anchor="end" font-weight="700">5</text><rect x="96" y="96" width="129.6" height="24" rx="4" fill="#fb8b8b" /><text x="233.6" y="113" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">16,2%</text><text x="84" y="149" font-size="17" fill="#facc15" text-anchor="end" font-weight="700">10</text><rect x="96" y="132" width="80" height="24" rx="4" fill="#6aaeff" /><text x="184" y="149" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">10%</text><text x="84" y="185" font-size="17" fill="#facc15" text-anchor="end" font-weight="700">29</text><rect x="96" y="168" width="32" height="24" rx="4" fill="#6aaeff" /><text x="136" y="185" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">4%</text><text x="84" y="221" font-size="17" fill="#facc15" text-anchor="end" font-weight="700">59</text><rect x="96" y="204" width="16.8" height="24" rx="4" fill="#6aaeff" /><text x="120.8" y="221" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">2,1%</text><text x="12" y="48" font-size="15" fill="#facc15" text-anchor="start">exemplos plantados, todos achados</text><text x="200" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">dúvida inicial: 30%</text></svg>
```

::: limite O que o plantio não garante
Ele mede a busca contra os disfarces que **você** imaginou. O campo `inc_fx` só entra na cópia de ensaio se alguém pensar em nome estrangeiro abreviado. Peça a quem não escreveu a busca que esconda os exemplos. E retire tudo depois, com registro: exemplo plantado que fica no arquivo de verdade vira um vazamento inventado.
:::

A frase final da Girassol ficou assim: "três buscas, em 28 de dezembro, no arquivo enviado e em uma cópia com 29 exemplos escondidos por Rita; todos achados na cópia; zero no arquivo enviado depois da correção". Cabe em duas linhas. Outra pessoa consegue discordar dela com precisão.

## A corrente mostra a emenda, e não a mentira
A etiqueta podia ter sido escrita hoje. Dá para construir um registro em que isso apareça? Bruce Schneier e John Kelsey descreveram um jeito para máquinas em que não se confia totalmente. Cada linha guarda um **resumo criptográfico**, um número curto calculado a partir do texto dela **e do resumo da linha anterior**. Mudar uma linha antiga desencaixa todas as seguintes [@schneier1999, p. 3].

O programa faz uma versão mínima, com três ensaios de volta. O segundo falhou.

```python rodar
from hashlib import sha256


def selo(anterior, texto):
    return sha256((anterior + texto).encode()).hexdigest()[:8]


def lacrar(linhas):
    atual, corrente = "inicio", []
    for texto in linhas:
        atual = selo(atual, texto)
        corrente.append((texto, atual))
    return corrente


def quebra(corrente):
    atual = "inicio"
    for i, (texto, guardado) in enumerate(corrente, 1):
        atual = selo(atual, texto)
        if atual != guardado:
            return f"não fecha na linha {i}"
    return "fecha"


fatos = [
    "02/03 ensaio de volta: 41 min",
    "09/06 ensaio de volta: falhou",
    "10/09 ensaio de volta: 38 min",
]
livro = lacrar(fatos)
fora = livro[-1][1]
print("original:         ", quebra(livro))

mexido = list(livro)
mexido[1] = ("09/06 ensaio de volta: 40 min", livro[1][1])
print("troca uma linha:  ", quebra(mexido))

novo = [t.replace("falhou", "40 min") for t in fatos]
refeito = lacrar(novo)
print("refaz tudo:       ", quebra(refeito))
print("bate com o de fora:", refeito[-1][1] == fora)
```

Três situações. O livro original fecha. Quem troca só a linha do meio é pego: a conta não fecha ali. Mas quem **refaz o livro inteiro**, do começo, produz outro que fecha perfeitamente. A última linha mostra a única defesa: um pedaço do original, o último resumo, tinha sido entregue a outra pessoa. Os dois não batem.

A segurança não mora na corrente. Mora no **pedaço que saiu da sua mão**. Os autores dizem os limites sem rodeio. Nada protege o que é escrito depois que alguém toma a máquina. Nenhum método desses impede que se apague; permite descobrir. E, se existir um canal confiável para mandar cada linha a outra máquina na hora, o truque nem é necessário [@schneier1999, p. 2].

Para uma cooperativa, a versão barata é essa última. O sistema de cópias envia o resultado do ensaio, no mesmo minuto, para uma caixa que Davi lê e **não pode apagar**. Sem criptografia nenhuma, a data deixa de depender de Davi.

E há o que corrente nenhuma alcança. Se a pessoa escrever "deu certo" no dia em que falhou, o registro será perfeito, datado, inviolável e falso. A corrente guarda **quando** foi dito. Se foi verdade, só outra fonte diz.

## Oito exigências, que provas valem as horas?
Sueli não consegue manter 60 controles com a mesma força. Tome um pedaço: oito exigências e oito provas possíveis, cada uma servindo a uma ou mais. As horas por ano são inventadas. Qual é o conjunto mais barato que cobre todas? E o que sobra se uma prova parar?

```python rodar
from itertools import combinations

prova = {
    "lista de acessos": {"acessos", "terceiros", "inativas"},
    "ata de revisão": {"acessos", "terceiros"},
    "ensaio de volta": {"cópias", "retomada"},
    "relatório do teste": {"intrusão", "correção"},
    "fila de correção": {"correção", "inativas"},
    "ensaio de crise": {"retomada", "crise"},
    "critérios de crise": {"crise"},
    "laudo externo": {"intrusão", "cópias"},
}
custo = {
    "lista de acessos": 2,
    "ata de revisão": 4,
    "ensaio de volta": 16,
    "relatório do teste": 30,
    "fila de correção": 3,
    "ensaio de crise": 12,
    "critérios de crise": 3,
    "laudo externo": 40,
}
pedidos = set().union(*prova.values())


def menor(vezes):
    melhor = None
    for n in range(1, len(prova) + 1):
        for grupo in combinations(prova, n):
            if all(sum(p in prova[g] for g in grupo) >= vezes for p in pedidos):
                horas = sum(custo[g] for g in grupo)
                if melhor is None or horas < melhor[0]:
                    melhor = horas, grupo
    return melhor


for vezes in (1, 2):
    horas, grupo = menor(vezes)
    print(f"cada exigência com {vezes} prova(s): {horas} h")
    for g in grupo:
        print("   ", g)
base = set(menor(1)[1])
for g in sorted(base):
    resto = set().union(*(prova[x] for x in base - {g}))
    print(f"se parar {g}: caem", sorted(pedidos - resto))
```

Quatro provas, 51 horas por ano, cobrem as oito exigências. É a resposta que uma planilha de economia daria. Olhe as quatro últimas linhas: a parada de qualquer uma derruba de uma a três exigências. A mais barata do conjunto, a lista de acessos, com 2 horas, sustenta três. É o caso que você resolveu em "Agora você" na parte curta, agora com o motivo: aqui, **a prova mais barata por exigência é também a mais concentrada**.

Pedir duas provas para cada exigência obriga a usar as oito e custa 110 horas, mais que o dobro. Entre os dois extremos existe um meio que nenhum dos programas escolheu. Acrescente às quatro a ata de revisão, de 4 horas, e a fila de correção, de 3. Por **7 horas a mais**, quatro das oito exigências passam a ter apoio duplo: acessos, terceiros, contas inativas e correção.

::: teorema Uma prova que para derruba o quê?
Fixe um conjunto de provas. A parada de **qualquer** uma, sozinha, não deixa exigência descoberta se e somente se cada exigência é sustentada por ao menos duas provas do conjunto.
:::

::: demonstracao
Se cada exigência tem duas, retirar uma deixa ao menos uma. No outro sentido, se alguma exigência tem uma só, a parada dessa prova a deixa descoberta.
:::

O teorema é curto, e a hipótese escondida nele é grande. "Duas provas" só contam como duas se não pararem juntas. A ata de revisão e a lista de acessos podem sair do mesmo sistema. Se ele cair, caem as duas, e a tabela dizia que estava tudo dobrado. [aula:tresLinhas] faz a conta dessa cegueira em comum. Aqui fica uma coluna para a matriz: **de que sistema nasce esta prova?**

O problema de escolher o conjunto mais barato cresce depressa. Com oito provas, o programa testa todos os 255 grupos. Com sessenta, seriam mais de um quintilhão. Na prática, ordene por exigências novas cobertas por hora e pare quando a lista fizer sentido para quem opera. A conta exata serve para um pedaço de cada vez.

# linhas
## Uma linha da matriz, com os campos que faltavam
A primeira passada comentou as cinco linhas da folha. Veja uma delas reescrita, com o que esta aula acrescenta. É um modelo preenchido, com dados inventados.

::: exemplo Linha 7: teste de restauração
**Exigência.** Gestão de cópias de segurança [@cmn4893, art. 3º, § 2º, VII] e testes de continuidade com cenários de incidente [@cmn4893, art. 3º, V, "a"]. Lidas em 30 de dezembro de 2026.

**O que o controle faz.** Restaura o sistema de contas em máquina vazia, a cada 180 dias e depois de mudança grande.

**O que ele não faz.** Não testa volta depois de ataque. Isso é outra linha.

**Dono.** Davi. Substituta: Rita.

**Lista de onde saem os casos.** Os sistemas do inventário marcados como críticos. Hoje são 6; o ensaio cobre 4.

**Prova.** Registro automático de início e fim, mais a conferência de 20 saldos por alguém de fora da equipe de Davi. Nasce no sistema de cópias.

**Três datas.** Aconteceu, registrou, entregou: a segunda é automática, no mesmo minuto.

**O silêncio avisa?** Sim. Sem registro novo em 165 dias, Rita e Davi recebem um aviso.

**Se falhar.** Davi conserta e repete em 10 dias. Sueli é avisada no mesmo dia.
:::

Os campos novos são quatro. **O que ele não faz** impede que alguém marque a linha do ataque como coberta. **A lista de onde saem os casos** mostra que dois sistemas críticos ficaram de fora, e isso não aparecia em lugar nenhum. **De onde a prova nasce** permite achar duas linhas que caem juntas. **O silêncio avisa** transforma a falta de prova em alarme.

Não preencha os nove campos para os 60 controles. Comece pelos cinco que mais doeriam. Uma linha verdadeira ensina mais do que sessenta copiadas.

## Do requisito à pergunta que pode dar errado
Como uma frase de norma vira algo que se testa? Tome um requisito real: a revisão "periódica e tempestiva" das permissões de acesso, "em especial" as de colaboradores terceirizados [@cmn4893, art. 3º, § 9º, II]. São cinco passos, e a maioria das equipes pula o terceiro.

| Passo | Pergunta | Resposta da Girassol, inventada |
|---|---|---|
| 1. Objetivo | Que dano isto evita? | Alguém que não precisa mais entrar continua entrando |
| 2. Controle | O que fazemos para evitá-lo? | Todo mês, cada chefia confirma ou retira os acessos do time; terceiros, a cada 15 dias |
| 3. Afirmação | Que frase precisa ser verdadeira, e **poderia ser falsa**? | "Nenhuma conta ativa hoje pertence a quem saiu há mais de 15 dias" |
| 4. Teste | Como eu a derrubaria? | Cruzar as contas ativas com três listas de saída |
| 5. Prova | O que guardo? | As listas com data, o cruzamento, as exceções e o que se fez com elas |

O terceiro passo muda tudo. "Fazemos revisão mensal" é uma frase sobre esforço, e a prova dela é uma ata. "Nenhuma conta ativa pertence a quem saiu" é uma frase sobre o mundo, e a prova dela é uma procura. A primeira pode ser verdadeira com a segunda falsa: a chefia confirmou sem olhar.

Um jeito de saber se a frase está boa: **você consegue descrever o fato que a derrubaria?** Se não consegue, ela é um desejo. "Os acessos são adequados" não cai com nada.

Escreva também as palavras que a norma deixou abertas. "Periódica" virou mensal, e "tempestiva" virou 15 dias, por escolha da casa. Se alguém perguntar por que 15, a resposta "a norma pede" é falsa. A verdadeira seria: "os contratos de terceiros costumam avisar a saída com atraso de uma semana; dobramos". Guarde essa frase. Ela também é prova.

## Impedir, notar e consertar deixam rastros diferentes
A mesma exigência pode ser atendida por controles de três naturezas, e cada um prova de um jeito.

| O controle | Exemplo | Rastro natural | O que costuma faltar |
|---|---|---|---|
| **Impede** | A porta não abre sem segundo fator | As tentativas recusadas | Prova de que a recusa acontece. Sucesso não deixa marca |
| **Nota** | Um alerta para acesso às 3 h | O alerta, e quem o leu | Prova de que alguém leu, e do que foi **perdido** |
| **Conserta** | Conta esquecida é bloqueada em um dia | A data da falha e a do conserto | Prova de que a causa foi tratada |

O primeiro tipo é o mais forte e o pior de provar. Quando ele funciona, não acontece nada. Um ano sem tentativa recusada pode querer dizer que ninguém tentou ou que o bloqueio está desligado. A saída é tentar de propósito, com autorização, e guardar a recusa.

O segundo traz uma armadilha de contagem. Quem mostra "tratamos os 40 alertas" responde sobre os alertas que tocaram. A pergunta é sobre os que **deviam** ter tocado, e para isso é preciso outra lista de acontecimentos.

O terceiro se mede sem esforço e é o mais ambíguo. Muitos consertos podem ser sinal de equipe atenta ou de um impedimento que não impede. Olhe se a mesma causa volta.

Uma linha madura da matriz junta dois tipos: um impedimento e algo que note quando ele falhar. Se a sua só tem o primeiro, escreva ao lado quem perceberia.

## Cinco anos contados de onde?
"Guarde por cinco anos" parece um número. O artigo 23 da 4.893 tem dez itens, e a contagem não começa sempre no mesmo dia [@cmn4893, art. 23].

| O que guardar | De quando contam os cinco anos, no texto | Um exemplo |
|---|---|---|
| Contratos de nuvem (VII) | Da **extinção** do contrato | Assinado em 2022, extinto em março de 2027: até março de 2032 |
| Resultados dos testes de intrusão e planos de correção (X) | Da data de **execução** do teste | Teste de 10 de abril de 2026: até 10 de abril de 2031 |
| Dados e registros dos mecanismos de acompanhamento (VIII) | Da **implementação** dos mecanismos | Implantados em janeiro de 2022: até janeiro de 2027 |
| Política, plano, relatório anual, critérios de crise e outros (I a VI e IX) | O item não diz | Pergunte |

A primeira linha derruba a rotina mais comum, a que apaga pela data do documento. Um contrato de dez anos precisa ficar guardado por quinze.

A terceira é a que merece uma ficha de dúvida. Lida ao pé da letra, a conta começa quando o mecanismo foi implantado, e não quando cada registro nasceu. Então um registro de novembro de 2026, de um mecanismo de janeiro de 2022, estaria coberto só até janeiro de 2027: dois meses. É difícil imaginar que alguém quisesse isso. Mas o texto diz o que diz.

A saída é a escolha robusta de [aula:norma]: guardar cada registro por cinco anos a partir **dele** e, no início, não apagar nada antes de cinco anos da implantação. Atende às duas leituras. Custa armazenamento e tem um limite do outro lado: se o registro traz dados pessoais, guardar mais do que o necessário também é um problema. [aula:mapanormas] mostra o que fazer quando um piso encontra um teto. Leve a dúvida ao jurídico já com a proposta.

## A segunda data é a que se falsifica
Volte à definição: aconteceu, registrou, entregou. Em uma prova sadia, as três ficam próximas, e cada distância conta algo.

| Distância | O que pode ser | O que perguntar |
|---|---|---|
| Aconteceu e registrou no mesmo dia | Rotina | Quem registrou é quem fez? |
| Registrou meses depois, e **diz isso** | Reconstrução honesta | Em que outros vestígios ela se apoia? |
| Registrou meses depois, e parece antiga | O pior caso desta aula | De quando é o arquivo? Quem pode confirmar? |
| Registrou logo, entregou depois de três cobranças | Falta de rotina, ou alguém escolhendo | O que ficou de fora do que foi entregue? |

```svg alt="Três linhas do tempo. Na primeira, os três pontos ficam juntos. Na segunda, o registro vem meses depois. Na terceira, igual à segunda, uma seta tracejada leva o registro de volta ao começo" legenda="A segunda e a terceira linhas têm os mesmos fatos. A seta tracejada é a única diferença, e é o que faz de um atraso uma falsidade."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Três provas do mesmo ensaio</text><text x="14" y="56" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">rotina: registro na hora</text><path d="M30 78H376" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" /><circle cx="60" cy="78" r="8" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><circle cx="82" cy="78" r="8" fill="#34d399" stroke="#0f1419" stroke-width="2"/><circle cx="110" cy="78" r="8" fill="#c084fc" stroke="#0f1419" stroke-width="2"/><text x="14" y="132" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">tarde, e diz que é tarde</text><path d="M30 154H376" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" /><circle cx="60" cy="154" r="8" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><circle cx="300" cy="154" r="8" fill="#facc15" stroke="#0f1419" stroke-width="2"/><circle cx="330" cy="154" r="8" fill="#c084fc" stroke="#0f1419" stroke-width="2"/><text x="14" y="208" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">tarde, com data de antes</text><path d="M30 230H376" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" /><circle cx="60" cy="230" r="8" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><circle cx="300" cy="230" r="8" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><circle cx="330" cy="230" r="8" fill="#c084fc" stroke="#0f1419" stroke-width="2"/><path d="M300 242C250 264 130 264 86 244" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="5 5"/><path d="M80 239l11 1l-6 9z" fill="#fb8b8b"/><circle cx="20" cy="277" r="6" fill="#6aaeff"/><text x="32" y="282" font-size="15" fill="#6aaeff" text-anchor="start">aconteceu</text><circle cx="148" cy="277" r="6" fill="#facc15"/><text x="160" y="282" font-size="15" fill="#facc15" text-anchor="start">registrou</text><circle cx="280" cy="277" r="6" fill="#c084fc"/><text x="292" y="282" font-size="15" fill="#c084fc" text-anchor="start">entregou</text></svg>
```

A segunda linha merece defesa. Uma prova reconstruída **não é proibida** por natureza. Ela é mais fraca e pode ser verdadeira. O que a estraga é esconder que foi reconstruída. A diferença entre a segunda e a terceira linhas cabe em uma frase no alto da página: "escrito em 28 de dezembro, sobre um ensaio de junho, com base em...".

## Quem cuida de arquivos já separava fiel de verdadeiro
A tecnologia redescobre problemas que os arquivos públicos têm há séculos. O modelo brasileiro de requisitos para sistemas de documentos, o e-ARQ Brasil, distingue duas qualidades que a palavra "prova" embaralha [@earq2022, p. 29].

**Confiável** é o documento capaz de sustentar os fatos que atesta. Isso depende do momento em que ele **nasce**: feito na hora da ação ou logo depois, por quem participou dela, por um procedimento controlado, com os campos completos.

**Autêntico** é o documento que é o que diz ser, sem adulteração. Isso depende do que acontece **depois**: a transmissão, a guarda, a custódia.

A consequência é a parte que ninguém espera. O documento autêntico conserva o mesmo grau de confiabilidade com que nasceu [@earq2022, p. 29]. Guardar bem uma ata ruim produz uma ata ruim muito bem guardada. O próprio modelo reconhece que raramente se pode garantir que o conteúdo é verdadeiro: a veracidade é **inferida** da completeza e do modo de produzir.

| | Guardado sem mudança | Mudado, ou sem como saber |
|---|---|---|
| **Nasceu bem** | O registro automático do ensaio, com a conferência de Rita | O mesmo, copiado para uma planilha que todos editam |
| **Nasceu mal** | "Deu certo", em um sistema inviolável | A ata de junho escrita em dezembro |

Use a tabela para gastar dinheiro no lugar certo. Assinatura digital, corrente e armazenamento que não se apaga melhoram a **coluna**. Só o desenho do controle, quem confere, com que campos e em que hora, melhora a **linha**. Muita casa compra a coluna para resolver um problema de linha.

O modelo foi feito para órgãos e sistemas de gestão de documentos, e não para bancos. O que pegamos dele é o vocabulário.

## Peça prova de um jeito que alguém consiga responder
Metade das provas ruins nasce de pedidos ruins. "Envie as evidências do controle 7" devolve o que estiver à mão.

::: exemplo O mesmo pedido, duas vezes
**Antes:** "Favor enviar evidências da revisão de acessos até sexta."

**Depois:** "Rita, preciso mostrar que contas de quem saiu foram bloqueadas em até um dia. Período: outubro a dezembro. Preciso de três coisas: a lista de saídas que veio de pessoal e de contratos; a data de bloqueio de cada uma, tirada do sistema; e as que passaram de um dia, com o motivo, se você souber. Não precisa formatar nem explicar as falhas: elas são o que eu procuro. Se algo não existir, escreva 'não existe'. Sexta é o meu prazo com a auditoria; se for apertado, me diga na quarta."
:::

O segundo pedido diz para que serve, o período, a origem de cada dado e o que fazer com as faltas. A frase "elas são o que eu procuro" muda o que Rita sente ao achar uma falha. No primeiro pedido, a falha é culpa dela. No segundo, é uma resposta.

A mesma cortesia tem uma função técnica. Quem recebe um pedido vago escolhe o que mandar, e escolhe, sem má-fé, o que está mais bonito.

## Quem guarda a prova tem poder sobre a conversa
Na Girassol, só Rita consegue tirar o relatório de acessos. Leva quinze minutos, e ela o faz de boa vontade. Ainda assim, repare no que esse arranjo produz.

Quando Rita sai de férias, três exigências ficam sem prova. Quando ela está sobrecarregada, o pedido de Sueli concorre com o trabalho dela, e quem decide a ordem é Rita. Quando o relatório mostra algo ruim sobre a área de um diretor, é ela que dá a notícia, e a primeira ligação irritada cai na mesa dela. Ninguém escolheu dar a Rita esse poder **nem** esse peso.

O erro de leitura comum é achar que ela "segura informação". Pergunte antes. Rita contou que em 2024 passou o acesso a outra equipe, alguém exportou a lista inteira com nomes, e quem respondeu por isso foi ela. O cuidado tinha uma história.

A saída não foi tirar o relatório dela. Foi separar três coisas: a **geração**, que passou a ser automática; a **leitura**, liberada a Sueli e à auditoria sem intermediária; e a **explicação** das exceções, que continua com quem entende, com o nome de Rita no crédito. Ela perdeu o controle da torneira e ganhou duas tardes por mês. Disse que sentiu falta por uma semana.

Se você precisa da prova de alguém, pergunte o que aconteceu na última vez em que essa pessoa a entregou. A resposta diz mais sobre o atraso do que o organograma.

## Quando o controle é do fornecedor, a prova chega de segunda mão
Metade dos controles da Girassol roda na nuvem de alguém. A 4.893 não deixa dúvida sobre quem responde: a instituição continua responsável pela confiabilidade, integridade, disponibilidade, segurança e sigilo do que contratou [@cmn4893, art. 14]. E manda o contrato garantir acesso às certificações e aos relatórios de auditoria independente [@cmn4893, art. 17, V, "b"].

Um relatório desses é prova boa de outra pessoa sobre outro período. Três perguntas o ligam à sua linha.

- **O seu serviço está dentro?** O relatório descreve um escopo. O banco de dados que você contratou em agosto pode não estar no documento de julho.
- **O período cobre o seu?** Entre o fim do relatório e hoje há um vão. Escreva o vão na linha, com o que o preenche: uma declaração do fornecedor, um teste seu ou nada.
- **O que ele devolve para você?** Esses relatórios costumam listar controles que o **cliente** precisa ter para que os do fornecedor funcionem, como configurar os próprios acessos. É uma lista de linhas novas para a sua matriz, e é a página que menos gente lê.

Como ler o relatório por dentro está em [aula:duedil]. Aqui, o que importa é que a célula "prova: relatório do fornecedor" nunca fica sozinha. Ao lado dela vai a parte que sobrou para você.

## A máquina que prova sozinha também dá trabalho a alguém
A primeira passada escolheu ligar o sistema à matriz, para a prova nascer sozinha. A escolha é boa, e a pesquisa mostra o preço.

Marcelo Machado de Freitas estudou, em tese na Universidade Federal de Santa Catarina, a auditoria contínua da folha de pagamento de um governo estadual, com entrevistas com oito pessoas da auditoria interna, documentos e observação. Encontrou ganhos: mais abrangência, eficiência, precisão e retorno financeiro. E encontrou três efeitos ruins: muitos **falsos positivos**; papéis que se sobrepõem entre a auditoria e a gestão; e a dificuldade de transformar os apontamentos em melhoria do controle [@freitas2022, p. 9 do arquivo].

O detalhe mais útil está adiante. Alertas mais rápidos nem sempre deram resultado melhor, porque chegavam a equipes de pessoal já sobrecarregadas com a folha do mês [@freitas2022, p. 33 do arquivo]. A prova melhorou, e quem tinha de agir sobre ela não ganhou uma hora sequer. É um caso só, contado por quem o opera.

Antes de automatizar uma prova, faça a conta do outro lado: **quem vai ler os alertas, quantos por semana, e o que deixará de fazer?** Se a resposta for "ninguém", você está prestes a produzir, com rapidez, registros que ninguém vai ler.

# quebre
## As atas foram escritas oito meses depois
Em outubro de 2017, a equipe de inspeção do órgão britânico que fiscaliza a auditoria examinava o trabalho da KPMG sobre as contas da Carillion, uma construtora. Notou uma falta: não havia atas de certas reuniões de encerramento, de janeiro e fevereiro. A resposta de quem auditava foi que as atas tinham ficado fora do arquivo por engano e seriam localizadas [@frc2022, p. 70].

Não existiam. O tribunal disciplinar reconstruiu os três dias seguintes pelos e-mails. Em 11 e 12 de outubro, os textos foram digitados a partir de anotações e lembranças. Uma mensagem de um gerente pedia que eles **parecessem atas feitas na época**. A pessoa mais nova da equipe colou os textos dentro de documentos criados no começo do ano, para que a data do arquivo combinasse [@frc2022, p. 89, 100, 101]. Depois, tudo foi entregue à inspeção.

O tribunal concluiu que houve engano deliberado e desonesto. A firma foi multada em 20 milhões de libras, reduzidos para 14,4 milhões por ter ela mesma comunicado o caso, cooperado e admitido. Quatro pessoas foram excluídas da associação profissional por sete a dez anos, e a mais nova recebeu uma repreensão severa [@frcnota2022].

Quatro detalhes importam para quem desenha controles.

- **As reuniões tinham acontecido.** A decisão da qual partimos trata de quando e como os papéis nasceram, e de parte do conteúdo. A frase "mas nós fizemos mesmo" não salvou ninguém.
- **A inspeção não descobriu.** O tribunal diz que as acusações só vieram à luz porque a firma as comunicou [@frc2022, p. 13]. A prova falsa **passou** no exame.
- **Os metadados contaram a história depois.** Cada versão guardava hora e autoria. A segunda data, a que se tentou apagar, estava no arquivo.
- **A falta das atas era o problema pequeno.** Uma nota dizendo "não fizemos ata; escrevemos hoje, de memória" teria sido um achado de inspeção.

::: limite O que o caso não mostra
É a decisão de um tribunal disciplinar sobre pessoas e fatos determinados. Ela não diz com que frequência isso ocorre, nem avalia a qualidade das auditorias em si. Lemos trechos da decisão, de 141 páginas, e a nota oficial. Omitimos os nomes das pessoas.
:::

## "Deixa com cara de junho"
Segunda-feira, 28 de dezembro de 2026, 21h15. Sueli escreve a Davi. A Girassol, as pessoas e os números são inventados.

*21h15. Sueli:* "Davi, a restauração está vencida desde setembro. Mas nós fizemos uma em junho, lembra? No feriado. Só não escrevemos. Faz a ata com a data de junho e resolve. Não é mentira, você fez."

*21h31. Davi:* "Fiz. Deu certo."

*21h32. Sueli:* "Então. O Téo digita amanhã cedo, você assina."

Téo entrou há três semanas. Na terça, às 8h10, encontra o recado de Davi: "digita com estes pontos, usa o modelo de março, deixa com cara de junho".

### Três pessoas cansadas, nenhuma vilã
**Sueli** passou o ano defendendo a equipe diante do conselho. A federação de cooperativas vai decidir em fevereiro se a Girassol pode entrar em um sistema de pagamentos mais barato, e o relatório pesa. Se atrasar, a tarifa sobe para 31 mil pessoas, muitas com renda de um salário mínimo. Ela não está protegendo só o próprio cargo. E acredita no que escreveu: o teste existiu.

**Davi** fez o ensaio em um feriado, sem hora extra, e ninguém soube. A ata com data de junho é, também, o reconhecimento que não veio. Ele sabe que o modelo de março tem um campo "saldos conferidos por", e que em junho **ninguém conferiu**.

**Téo** está em experiência. Já perguntou duas coisas nesta semana e ouviu "depois eu te explico". O pedido parece uma formatação.

### O degrau é baixo, e é assim que se desce
David Welsh e colegas fizeram quatro estudos em que a oportunidade de trapacear crescia aos poucos. Pequenas faltas graduais abriram caminho para faltas maiores, e o mecanismo que propõem é o **desengajamento moral**: a pessoa vai achando explicações que tiram do ato o seu nome [@welsh2015]. Lemos o resumo. É experimento, e não a Girassol.

Leia as explicações da noite: "não é mentira, você fez"; "só não escrevemos"; "o Téo digita". Cada uma é quase verdadeira. Somadas, produzem um documento que afirma três coisas falsas: que foi escrito em junho, que seguiu o modelo e que alguém conferiu os saldos.

O tribunal britânico tratou de alguém no lugar de Téo. Declarou considerável simpatia por ele: era o mais novo, e esperava-se que cumprisse instruções. Mesmo assim, concluiu que as instruções eram incomuns demais para não levantar uma pergunta, e que ele deveria tê-la feito, ao gestor dele ou à área de ética [@frc2022, p. 100, 102]. É outro país e outra profissão. A frase que atravessa é a mais dura de ouvir para quem está começando: **"me mandaram" explica, e não apaga**.

### O que Téo faz às 8h25
Ele não acusa ninguém. Vai até Davi com o modelo aberto. "Posso digitar agora. Tenho uma dúvida em dois campos. A data do documento é a de hoje, e o ensaio foi em junho, certo? E não sei quem pôr em 'saldos conferidos por'."

Davi olha para o campo. Demora. "Ninguém conferiu."

A pergunta de Téo fez o que um discurso não faria. Pôs o documento falso diante de quem teria de assiná-lo, **campo por campo**. E deixou a Davi a chance de ser quem corrige.

Davi liga para Sueli. A conversa é ruim. Ela diz que ele está jogando fora o trabalho do ano por causa de um carimbo. Ele diz: "o teste de junho foi bom, e eu provo o que dá para provar. O resto eu escrevo que falta". Às 11h, a página está pronta.

::: exemplo A página que foi para a pasta
**Registro feito depois.** Escrito em 29 de dezembro de 2026, por Davi, sobre um ensaio de restauração de 4 de junho de 2026. Não houve ata na época.

**O que sustenta.** Registro do sistema de cópias, com início às 9h12 e fim às 9h53. Mensagem de Davi a Rita, no mesmo dia. Os dois foram guardados sem edição.

**O que falta.** Os saldos não foram conferidos por outra pessoa. Não sabemos se a volta estava completa.

**O que vale hoje.** O ensaio tem 208 dias, e a prova vale 180. Mesmo aceito, está vencido.

**O que faremos.** Novo ensaio entre 4 e 7 de janeiro, com conferência de Rita.
:::

Olhe a quarta linha. A ata falsa **não teria resolvido**: de 4 de junho a 29 de dezembro são 208 dias, e o prazo da casa é de 180. Na pressa da noite, ninguém fez a conta. Quando alguém pede para mudar uma prova, vale refazer a pergunta que ela responderia.

### O que custou
A auditoria registrou a falha. A federação adiou a resposta por um mês, e a tarifa menor começou em abril, e não em março. Para 31 mil pessoas, foi um mês a mais de tarifa. Sueli teve de explicar isso ao conselho sem poder dizer "e valeu a pena", porque ninguém ali viu o que foi evitado.

Davi ganhou o que tinha pedido sem saber: Sueli pôs na avaliação dele o ensaio do feriado, com a data certa. Téo passou da experiência. Por duas semanas, Sueli falou com ele menos do que falava antes.

::: exercicio A pergunta de Téo, em voz alta
Escreva o que Téo poderia dizer nestas três variações, em até três frases cada. (a) Davi responde: "põe o meu nome no campo e vamos". (b) Davi diz: "não é com você, só digita". (c) A própria Sueli aparece e diz: "é só formatação, o prazo é meio-dia".
:::
::: solucao
(a) "Se eu puser o seu nome, o documento diz que você conferiu os saldos. Prefiro escrever 'não houve conferência' e a data de hoje. Digito assim em dez minutos?"

(b) "Entendo. Com a data de junho eu não consigo digitar, porque fui eu que criei o arquivo hoje. Com a data de hoje e uma linha dizendo que é sobre junho, fica pronto agora."

(c) "Consigo entregar ao meio-dia uma página que diz o que temos: o registro do sistema, a mensagem e o que falta. A versão com data de junho eu não posso fazer. Quer que eu comece pela primeira?"

**Correção, de 0 a 5.** Diz com clareza o que não fará (2). Oferece algo que ajuda no prazo (1). Fala do documento, e não do caráter de ninguém (1). Cabe na boca de quem está em experiência (1). Perde dois quem ameaça denunciar na primeira frase; perde três quem digita e "avisa depois".

Se a pressão continuar depois do não, o assunto deixou de ser uma conversa entre colegas. O caminho é o canal de integridade ou a auditoria interna, com o que foi pedido guardado como chegou. Dizer não pode custar a Téo mais do que a qualquer outra pessoa da sala, e é por isso que o canal precisa existir antes.
:::

**Um degrau acima.** Quem é principal conserta o sistema que produziu o recado: um ensaio só conta quando o registro nasce junto, e a página "registro feito depois" passa a ser um modelo oficial, para que exista um jeito honesto de chegar atrasado. Uma diretora olha para a frase que ela mesma disse em novembro, "quero os quatro verdes até janeiro", e percebe que pediu uma **cor**. Se tivesse pedido "me digam o que não conseguimos provar", o recado das 21h15 não teria utilidade para ninguém.

## Procuraram a falha e não acharam nada
Em março de 2017, a empresa de crédito Equifax recebeu o aviso de uma falha grave em um programa muito usado. Fez o que se espera: varreu a rede atrás da versão vulnerável. **Não achou nenhuma.** A versão estava lá, no portal em que consumidores contestavam dados. Meses depois, soube-se que invasores tinham passado por ela [@senado2019, p. 41 a 43]. Outra peça desse caso, um certificado vencido, está em [aula:cia].

Uma comissão do Senado americano examinou por que a busca não viu.

- **A ferramenta não procurou no lugar certo.** Rodou várias vezes, sem descer aos níveis de rede em que a versão estava [@senado2019, p. 9].
- **Não havia lista.** Uma auditoria interna de 2015 já apontara que a empresa não tinha inventário completo dos próprios sistemas [@senado2019, p. 7]. Ninguém podia comparar "o que a busca olhou" com "o que existe".
- **O zero encerrava o assunto.** Se a varredura não acusava falha, supunha-se que o conserto tinha sido feito ou que a falha não existia [@senado2019, p. 7].
- **Quem sabia não foi perguntado.** A pessoa que sabia que o portal usava aquele programa não estava na lista de e-mails do aviso, enviada a mais de 400 pessoas [@senado2019, p. 40].

Duas concorrentes do mesmo setor tinham inventário, acharam as próprias versões vulneráveis e consertaram [@senado2019, p. 11]. O relatório é político e foi escrito depois do dano. Ainda assim, os quatro pontos são as perguntas desta aula, com nome de gente grande: que lista, que alcance, o que o zero significa, quem mais sabe.

Troque "varredura" por "renda" e releia a busca de Noa.

## O registro cresce mesmo quando ninguém acredita nele
Sobrou a previsão sobre as 240 provas de Sueli. Michael Power estuda há décadas o que chamou de sociedade da auditoria, e em 2021 perguntou por que as práticas de registro **crescem** apesar das críticas de quem as faz.

A resposta dele olha para baixo, para o gesto repetido. Primeiro, as pessoas produzem o registro porque precisam, e sabem que ele é uma simplificação. Com a repetição, passam a tratá-lo como um fato sobre o próprio trabalho. No fim, produzem mais, e em lugares novos, sem que ninguém peça [@power2021, p. 23 a 25 do manuscrito]. Os críticos deixam de querer acabar com o registro e passam a querer melhorá-lo.

Patricia Bromley e Walter Powell deram nome a uma das consequências. Além da distância conhecida entre o que a política diz e o que se faz, existe outra: faz-se **exatamente** o que a política diz, e isso não leva ao fim que ela queria. O segundo tipo, para a dupla, é cada vez mais comum, complica a organização por dentro e desvia recursos do que importa [@bromley2012]. Lemos o resumo.

É um retrato possível da Girassol em 2029: 240 provas em dia, nenhum elo faltando, e ninguém lembra que acidente cada uma evita. A matriz desta aula pode produzir isso. Seria desonesto não dizer.

Power não conclui que registrar é ruim. O mesmo processo que esvazia um valor pode **dar corpo** a ele: o que não tinha registro não era visto por ninguém [@power2021, p. 5 do manuscrito]. As contas de quem sai só passaram a ser bloqueadas depois que alguém as contou.

O antídoto que tiramos é da aula, e custa uma tarde por ano. Para cada prova, pergunte a quem a produz: **"se eu parasse de pedir isto, o que você perderia?"**. Se a resposta for "nada, mas a auditoria pede", ligue para a auditoria. Muitas vezes, ela também acha que é o outro lado que precisa.

## Quem paga pela prova
- **Quem opera.** Um pedido de prova custa minutos a quem pede e horas a quem responde. Conte as horas de quem responde, e ponha o número no pedido.
- **Quem é pequeno.** Sessenta controles em um banco grande são uma equipe. Na Girassol são duas pessoas. A 4.968 pede controles compatíveis com o porte e a complexidade [@cmn4968, art. 2º]. Use a palavra.
- **Quem aparece na prova.** Relatórios de acesso têm nome, hora e hábito de gente. Uma prova de que o sistema funciona pode virar um dossiê de quem chega tarde. Decida antes quem lê e quando se apaga.
- **Quem achou a falha.** Se cada achado rende uma pergunta ao dono e nenhuma a quem nunca acha nada, as falhas vão parar de aparecer.
- **Quem deveria ser protegido.** A cooperada cuja renda foi parar no arquivo do jornal mensal não está na matriz. Pergunte, em cada linha: se este controle falhar, alguém avisa a ela?

# agora
## Uma linha verdadeira na segunda-feira
1. **Escolha um controle** cuja falha machucaria alguém de fora.
2. **Ache a última prova.** Anote as três datas: aconteceu, registrou, entregou.
3. **Pergunte de que lista saíram os casos** e procure uma segunda lista. Conte quantos nomes estão nas duas.
4. **Leia a frase da prova em voz alta** e escreva o que ela **não** diz.
5. **Provoque o silêncio.** Pergunte quem seria avisado se essa prova não chegasse neste mês.
6. **Pare uma.** Ache uma prova que ninguém usa e proponha, com nome e data, deixar de produzi-la.

O último passo é o que financia os outros.

## Exercícios

::: exercicio Que casa da tabela?
Diga se cada situação cumpre e se consegue mostrar. (a) A cópia é testada todo mês, e o resultado é dito na reunião. (b) O painel mostra "100% das contas revisadas", calculado sobre a lista que a própria revisão produziu. (c) O acesso de um fornecedor ficou aberto por 9 dias; há o registro, o motivo e o conserto. (d) Uma foto da tela de configuração, de ontem.
:::
::: solucao
(a) Parece cumprir, e não consegue mostrar. (b) Não dá para saber se cumpre, e parece mostrar: o denominador vem do próprio controle. É a mais perigosa. (c) Não cumpriu e consegue mostrar. (d) Mostra o desenho em um instante. Não diz se cumpriu no período.
:::

::: exercicio Duas listas de fornecedores
O financeiro tem 120 fornecedores com pagamento no ano. A segurança tem 45 com acesso a sistemas. Trinta e seis estão nas duas listas. (a) Aplique a conta das duas listas. (b) Por que o resultado aqui **não** quer dizer "número de fornecedores com acesso"? (c) O que fazer com os 9 que só a segurança tem?
:::
::: solucao
(a) $120 \times 45 / 36 = 150$ fornecedores ao todo, com $120 + 45 - 36 = 129$ vistos em alguma lista, e uns 21 em nenhuma.

(b) A conta estima o total da população de que as duas listas são retratos incompletos. Aqui as listas medem coisas diferentes: ter pagamento e ter acesso. Elas não são duas tentativas de pegar os mesmos peixes. O 150, no máximo, estima "fornecedores que existem para a casa", e só se pagamento e acesso não andarem juntos. Quase sempre andam. A fórmula aceita quaisquer números; quem confere a hipótese é você.

(c) É o melhor achado do exercício, e não precisa de fórmula. Nove empresas entram nos sistemas e não receberam pagamento no ano. Contrato encerrado com acesso aberto? Teste gratuito? Comece por elas.
:::

::: exercicio Quanto vale um zero?
Uma busca por números de documento em 2 mil arquivos devolveu zero. Antes dela, você dava 40% de chance de haver algum. (a) A equipe escondeu 12 exemplos em uma cópia, e a busca achou todos. Qual é o piso da sensibilidade, com 95%? Que dúvida resta? (b) E se a busca tivesse achado 9 de 12? (c) Rodar a mesma busca mais cinco vezes ajuda?
:::
::: solucao
(a) $0{,}05^{1/12} = 0{,}779$. A dúvida que resta: $0{,}4 \times 0{,}221 / (0{,}4 \times 0{,}221 + 0{,}6) = 12{,}8\%$.

(b) A melhor estimativa de $s$ cai para 75%, e o piso, para menos. Só que há notícia melhor do que a conta: você tem três exemplos que escaparam. Olhe os três, conserte a busca e recomece o teste com exemplos **novos**. Usar os mesmos mediria a memória, e não a busca.

(c) Não. A busca é a mesma, e o que escapou uma vez escapa de novo. Busca diferente ajuda; repetição, não.
:::

::: exercicio Prove o limite do registro encadeado
Um registro encadeado tem $n$ linhas, e quem o escreve controla a máquina e conhece o método. O último resumo é enviado a uma pessoa de fora a cada $r$ linhas. (a) Que linhas podem ser refeitas sem que ninguém note? (b) O que muda com $r = 1$? (c) Que fraude continua possível mesmo assim?
:::
::: solucao
(a) Só as escritas depois do último envio: no máximo $r - 1$. Refazer uma linha anterior muda todos os resumos seguintes, inclusive o que já saiu, a menos que se ache outro texto com o mesmo resumo, o que se supõe impraticável com um resumo de tamanho completo. O programa da aula mostra oito letras para caber na tela; oito não protegem nada.

(b) Toda linha é fixada ao nascer. Nesse ponto, a corrente quase não acrescenta: mandar a própria linha para fora faz o mesmo.

(c) Escrever uma mentira na hora certa. Não escrever a linha que incomoda. E combinar com quem recebe os resumos. A primeira pede outra fonte. A segunda pede uma lista do que deveria existir. A terceira pede que quem recebe não ganhe com o resultado.
:::

::: exercicio Quando a prova parou de falar do risco?
Uma escola guarda, há seis anos, a prova mensal de que o cofre de provas impressas foi trancado. Desde 2024 as provas são digitais. (a) O controle cumpre? (b) O que perguntar antes de encerrá-lo? (c) Escreva a frase que encerra.
:::
::: solucao
(a) Cumpre com perfeição uma regra cujo motivo foi embora.

(b) Ainda existe algo no cofre? Alguma norma ou contrato cita o controle pelo nome? Que risco ocupou o lugar, isto é, quem abre o arquivo digital da prova antes do dia? E quem fazia o controle passa a fazer o quê?

(c) "Encerrado em 5 de janeiro de 2027. Motivo: não há provas impressas desde 2024. O risco de vazamento passou para o arquivo digital, linha 12, dona Célia. Os registros de 2021 a 2026 ficam guardados até o prazo de cada um."
:::

## Caso de qualificação: a semana em que tudo estava verde
A Clínica Vale do Sol é uma rede fictícia de atendimento, com 9 unidades, e os números são inventados. Ela guarda prontuários e contratou você na segunda. O conselho se reúne na sexta. Você encontra:

1. Um painel com 48 controles: 47 verdes. O critério do verde é "há um arquivo anexado".
2. O controle "acesso de quem saiu é bloqueado" tem, como prova, um relatório do próprio sistema de acessos: 112 bloqueios no ano, todos em até um dia.
3. O setor de pessoal informa 131 desligamentos. Oitenta e oito estão também no relatório. O resto do relatório são prestadores.
4. O controle "nenhum prontuário é enviado ao laboratório parceiro" está verde. A prova é uma busca pela palavra "prontuário" nos arquivos enviados: zero.
5. Três atas de revisão trimestral têm datas de março, junho e setembro. Os três arquivos foram criados em 14 de outubro, entre 16h02 e 16h20.
6. A coordenadora que assinou as atas é respeitada, cobre duas vagas abertas há oito meses e foi quem pediu a sua contratação.
7. O único controle vermelho é o de uma unidade que anotou duas falhas e o conserto.

::: exercicio O que você leva ao conselho, e o que faz antes?
Em uma página: a leitura de cada item, as contas que conseguir, com quem fala antes de sexta e em que ordem, e a frase de abertura para o conselho. Diga o que ainda não sabe.
:::

::: solucao Solução comentada
**A frase de abertura.** "O painel mede se existe um arquivo. Em quatro dias, achamos ao menos 43 desligamentos sem bloqueio registrado, e uma unidade que está melhor do que parece. Peço 30 dias para trocar o critério."

**Itens 2 e 3.** São 131 desligamentos, e 88 estão no relatório: **43 não estão**. O relatório tem $112 - 88 = 24$ prestadores. "Todos em até um dia" é verdadeiro e vale para quem o sistema bloqueou. Os 43 não são, ainda, 43 contas abertas: alguns podem nunca ter tido acesso, ou aparecer com outro nome. É a primeira tarefa da semana, antes de qualquer reunião, porque uma conta aberta em uma clínica expõe pacientes hoje. A conta das duas listas daria $131 \times 112 / 88 \approx 167$ saídas ao todo, uma dica fraca aqui: prestadores não têm como estar na lista de pessoal, e as listas cobrem gente diferente.

**Item 4.** A busca procura a palavra, e prontuário não costuma se chamar "prontuário" por dentro. O zero não diz nada. Peça exemplos plantados em uma cópia e busque por estrutura: data de nascimento, número de registro, texto clínico. Até lá, a cor é cinza.

**Item 5.** Três arquivos em 18 minutos, com três datas antigas. Há explicação inocente: atas em papel, digitadas depois. E há a outra. A data do arquivo mostra quando **ele** nasceu, e não que as reuniões não aconteceram.

**Item 6, e a ordem das conversas.** Fale com ela **antes** do conselho, em particular, com o fato e uma pergunta aberta: "os arquivos são de 14 de outubro. Como essas atas foram feitas?". Não leve a conclusão. Se houver papel, junte e escreva "digitado em outubro". Se não houver, proponha a página de registro feito depois. Se ela pedir que você não conte, diga que o conselho saberá o fato, e que você prefere que saiba por ela. A dívida de gratidão existe, e é o motivo para falar com ela primeiro. Não é motivo para calar.

E leve as duas vagas ao conselho na mesma página. Uma pessoa cobrindo três trabalhos produz atas em 18 minutos. Isso não desculpa a data. Explica onde está o conserto.

**Item 7.** O vermelho é a melhor linha do painel: tem fato, falha e conserto. Diga o nome da unidade em voz alta, com elogio. Se ela sair da reunião como a única com problema, no próximo ano serão 48 verdes.

**Item 1.** Troque o critério: verde só com a lista de onde vieram os casos, as três datas e quem leu. No primeiro mês, muitos verdes vão ficar cinzas. Avise antes, ou alguém concluirá que tudo piorou com a sua chegada.

**O que não sabemos.** Quantos dos 43 tinham acesso. Se o laboratório recebeu algo. Se as reuniões aconteceram. Se os outros 46 verdes são melhores que estes. Se houver sinal de exposição de dados de pacientes, a pergunta vai imediatamente ao jurídico e a quem responde por privacidade, sem esperar sexta.

**Outra resposta defensável.** Levar o item 5 ao conselho sem detalhar a pessoa, como "atas com data anterior ao arquivo, em apuração até tal dia", quando a conversa com ela não couber antes de sexta.

**Resposta fraca.** Abrir com a acusação. Ou omitir o item 5 por lealdade e descrevê-lo como "melhoria de processo".

**Critérios (10 pontos).** Acha os 43 e diz o que eles são e não são (2). Trata as contas antes da reunião (1). Desmonta o zero do item 4 (1,5). Separa data do arquivo de prova de fraude (1,5). Fala com a coordenadora antes, sem prometer silêncio (2). Põe as vagas na mesma página (1). Protege a unidade que mostrou a falha (1).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Oferecer um modelo de "registro feito depois" reduz a quantidade de provas com data anterior ao arquivo?

**Método.** Em uma organização com muitas unidades, metade, por sorteio, recebe o modelo e uma frase da direção dizendo que ele é aceito. A outra metade segue como está. Depois de seis meses, uma equipe que não sabe quem recebeu compara, em 20 provas por unidade, a data escrita com a de criação do arquivo.

**Medidas.** Proporção de provas com mais de sete dias de distância não declarada; quantidade de registros feitos depois; e quantidade de falhas relatadas.

**Ameaças.** Arquivos copiados ganham data nova sem que ninguém tenha feito nada errado. As unidades conversam. O modelo pode **aumentar** o atraso, porque dá um jeito aceito de deixar para depois. Essa terceira é a hipótese contrária, e a medida de registros feitos depois existe para vê-la.

**Cuidados.** Resultado por grupo, nunca por pessoa. A organização combina antes o que fará se aparecer uma fraude.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Em que se apoia |
|---|---|
| A 4.893 e a 4.968 pedem acompanhamento, testes e correção; a forma da matriz é da casa | Texto oficial, em 30 de dezembro de 2026 |
| Os cinco anos do artigo 23 têm inícios diferentes | Texto oficial; o caso dos registros do inciso VIII é dúvida de leitura |
| Metade das organizações federais ouvidas não testava a volta das cópias | Medido em 2021, por declaração e evidências enviadas |
| A maioria das empresas que refez contas não tinha avisado da fraqueza | Um estudo, nos Estados Unidos, só com empresas em que algo deu errado |
| Sem testar a busca, um zero não muda a dúvida | Provado aqui, com hipóteses simples |
| Uma corrente de resumos só prende o que já saiu da casa | Artigo de 1999 e demonstração da aula |
| O modelo "registro feito depois" ajuda | Aposta da aula, a testar |

**Até onde lemos.** Das 19 obras desta aula, 5 foram lidas só no resumo: Altman e Bland, Bromley e Powell, Kinney e Shepardson, Rice e Weber, e Welsh e colegas. De Rice e Weber lemos também o texto de divulgação da dupla.

## O que está em disputa
::: debate Mais provas ou menos?
**Mais.** Uma auditoria nacional achou organizações que testam e não anotam. Em 2015, uma empresa soube que não tinha inventário, e dois anos depois isso custou caro. Registrar é o começo de ver.

**Menos.** Power mostra que o registro cresce sozinho e pode ocupar o lugar do trabalho [@power2021]. Bromley e Powell veem recursos desviados do que importa [@bromley2012].

**A posição desta aula.** O número total diz pouco. Uma prova vale se alguém **age** quando ela falha. Conte quantas das suas mudaram uma decisão no último ano. Corte pelo resto.
:::

::: debate A máquina deve produzir toda prova?
**Sim, onde der.** A data deixa de depender de alguém, e a tentação das 21h15 some.

**Com cautela.** A tese de Santa Catarina mostra alertas demais sobre equipes cheias [@freitas2022]. E uma prova automática repete com perfeição a cegueira de quem a desenhou.

**A posição desta aula.** Automatize o **registro** do que aconteceu. Mantenha gente para perguntar se aquilo ainda é o que importa, e para procurar onde a máquina não olha.
:::

## Problemas em aberto, e como investigar cada um
| Pergunta | Método possível | O que ameaça a resposta |
|---|---|---|
| Quantas provas de uma organização mudaram uma decisão? | Sortear 100 provas e seguir o que aconteceu depois de cada uma | A memória melhora a história |
| Buscas de dado proibido enxergam quanto? | Plantar exemplos variados em arquivos de várias organizações | Disfarces imaginados por quem testa |
| Listas de saídas se puxam ou se evitam? | Comparar três listas na mesma organização, e não duas | Nomes escritos de formas diferentes |
| Permitir registro tardio declarado reduz a falsificação? | O projeto de "Agora você" | O modelo vira hábito |

As perguntas são da aula. Não procuramos respostas para todas.

## Uma folha para levar
1. **De que lista saíram os casos?** Existe outra?
2. **Três datas:** aconteceu, registrou, entregou.
3. **O que esta prova não diz?**
4. **Um zero** só vale com o alcance da busca ao lado.
5. **De que sistema ela nasce?** O que mais cai se ele parar?
6. **Quem age** quando ela falha, e quem avisa quando ela não chega?
7. **Chegou atrasado?** Escreva a data de hoje.

## O que faria esta aula mudar
- Mudança na 4.893 ou na 4.968, ou orientação do Banco Central sobre a contagem do inciso VIII do artigo 23.
- A leitura da resolução conjunta que revogou o item de qualidade da informação da 4.968. Ela pode trazer exigências que esta aula não conta.
- Estudo que mostrasse que avisos automáticos de prova vencida pioram a segurança, por cansaço de quem os recebe.
