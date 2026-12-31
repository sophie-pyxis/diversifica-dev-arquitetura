# ideia
## Cinco definições, e cada uma protege uma pessoa diferente
Peça a cinco especialistas que definam "produto de dados". As respostas não se contradizem de frente. Cada uma foi escrita para resolver a dor de alguém, e deixa de fora a dor do vizinho.

| De onde vem | O que é um produto de dados | A quem serve | O que esquece |
|---|---|---|---|
| Equipe de uma plataforma pública norueguesa | Um conjunto de dados mais a sua documentação [@vestues2022, p. 9] | Quem precisa começar | Quem responde quando falha |
| Dehghani, 2020 | A menor peça que se publica sozinha: programa, dado com descrição e infraestrutura, juntos [@dehghani2020] | Quem constrói | Se alguém quer aquilo |
| Hasan e Legner, 2023 | Um artefato gerenciado que atende a uma necessidade **recorrente** e empacota o dado para consumo [@hasan2023; @blohm2024, p. 644] | Quem usa | Como se desliga |
| Visão de negócio, resumida por Blohm e colegas | Algo com proposta de valor, alguém que promova o uso e, às vezes, preço [@blohm2024, p. 646] | Quem paga | Quem está descrito no dado |
| Padrão aberto de contratos | Um arquivo com esquema, qualidade, preço, equipe, papéis e nível de serviço [@odcs2026] | A máquina que confere | A conversa que decide |

A segunda linha usa uma expressão da arquitetura, *quantum*, para dizer que a tabela sem o programa que a refaz não anda sozinha. Quem já herdou uma tabela "pronta" cujo programa sumiu sabe o que falta. A terceira traz a palavra que mais separa produto de favor: **recorrente**. Uma análise para a reunião de terça pode ser excelente e não é produto. A história mais longa da ideia, que vem dos anos 1990, está em [aula:podados].

::: definicao Produto de dados, nesta aula
Um conjunto de dados que se publica para uma necessidade **que se repete**, com cinco coisas escritas: **quem responde** por ele, **o que promete** e como se mede, **para que não serve**, **o que acontece** quando a promessa falha e **como termina**. Se uma das cinco não tem resposta, o que existe é uma tabela publicada, e convém chamá-la assim.
:::

A terceira e a quinta são as raras. Você verá números sobre isso na seção "Preveja".

## O rótulo existe porque quem usa não vê a fábrica
Por que escrever tudo isso? A economia tem uma explicação que serve melhor do que "boas práticas". Quem publicou a tabela de vagas sabe que ela falha às segundas. Quem a usa não sabe. Uma parte tem informação que a outra não tem, e a que não tem precisa decidir assim mesmo.

O mercado enfrenta isso com rótulos, notas e selos, e há uma literatura inteira sobre quando funcionam. David Dranove e Ginger Jin organizaram a pesquisa em uma revisão de 2010. Eles partem de um raciocínio bonito e perguntam por que ele falha [@dranove2010]. Vale refazê-lo, porque ele diz algo surpreendente sobre as suas tabelas.

::: teorema Se o rótulo é grátis e verdadeiro, o silêncio conta tudo
Suponha produtos com níveis de qualidade diferentes, em que quem publica conhece o seu nível e pode mostrá-lo sem custo e sem mentir. Quem usa confia em um produto sem rótulo conforme a qualidade média dos que estão sem rótulo. Então, em equilíbrio, só o pior nível pode ficar calado.
:::

::: demonstracao
Suponha que dois ou mais níveis fiquem sem rótulo. A confiança que recebem é a média deles. O melhor do grupo está acima dessa média e ganha mostrando o que é. Ele sai do grupo. A média cai, e o segundo melhor passa a estar acima dela. Repita. O processo só para quando resta um nível sem rótulo, e esse é o pior, porque quem sai é sempre o melhor do grupo.
:::

Leia a conclusão pensando no seu catálogo: **tabela sem promessa deveria ser lida como a pior tabela**. Na vida real, ninguém faz isso. E o defeito está nas hipóteses, uma por uma.

| Hipótese | Na organização |
|---|---|
| Rotular é grátis | Custa horas da dona, que já está atrasada |
| Quem publica conhece a qualidade | Muitas vezes nunca mediu |
| Não dá para mentir | "Atualizada diariamente" ninguém confere |
| Quem usa nota o silêncio | A pessoa supõe que está tudo bem |

Cada linha é uma tarefa para a arquitetura. Baratear o rótulo. Medir pela dona. Conferir por fora. E ensinar quem usa a estranhar a ausência: uma faixa "sem promessa" na página vale mais do que dez memorandos.

## A posição do produto na corrente muda o que ele pode prometer
Neal Ford e colegas distinguem três tipos de produto em uma malha: o que fica junto da origem, o que agrega várias fontes e o que é feito sob medida para um uso [@ford2021, p. 391-392]. A classificação foi escrita para desenhar sistemas. Aqui ela serve para outra coisa: prever que promessa cabe em cada um. A leitura é da aula.

| Tipo | Na Bem-te-vi | Promete bem | Promete mal |
|---|---|---|---|
| **Junto da origem** | Vagas por dia | Hora, completude, fidelidade ao sistema | Que o dado responda a qualquer pergunta |
| **Agregado** | Ocupação da rede por semana | Definição única, soma que fecha | Hora melhor que a da fonte mais lenta |
| **Sob medida** | Lista de encaixes para a recepção | Servir a **esta** decisão | Continuar igual quando a decisão mudar |

Muita briga nasce de cobrar de um tipo a promessa do outro. Renata não pode garantir a ocupação da rede, porque ela depende de três clínicas. E a lista de encaixes, feita para um uso, não tem por que resistir dez anos.

O tipo do meio merece cuidado extra. Um agregado junta o trabalho de várias donas e costuma nascer sem nenhuma. Se ninguém responde por ele, a diretoria decide com um número órfão. Dê um nome a ele **antes** de pôr no painel.

## Uma tabela não vira produto ganhando campos
A tentação é tratar "produto" como nível mais alto de uma escada em que toda tabela deveria subir. A maioria não deve. A pergunta que separa é se alguém **de fora** toma decisões repetidas com aquilo.

```svg alt="Três faixas. Passo interno: só o time usa, precisa de comentário. Tabela publicada: outros olham às vezes, precisa do aviso sem promessa. Produto: decisões de fora se repetem, precisa dos cinco itens" legenda="Leia de baixo para cima. Cada faixa pede um cuidado diferente, e nenhuma é um fracasso. O erro é prometer com o cuidado da faixa de baixo."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><rect x="62" y="10" width="276" height="82" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="36" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">produto</text><text x="200" y="59" font-size="15" text-anchor="middle" fill="#e6edf3">decisões de fora se repetem</text><text x="200" y="80" font-size="15" text-anchor="middle" fill="#a9b7c6">pede: os cinco itens</text><rect x="38" y="100" width="324" height="82" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="126" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">tabela publicada</text><text x="200" y="149" font-size="15" text-anchor="middle" fill="#e6edf3">outros olham às vezes</text><text x="200" y="170" font-size="15" text-anchor="middle" fill="#a9b7c6">pede: o aviso “sem promessa”</text><rect x="14" y="190" width="372" height="82" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="200" y="216" font-size="17" text-anchor="middle" fill="#a9b7c6" font-weight="700">passo interno</text><text x="200" y="239" font-size="15" text-anchor="middle" fill="#e6edf3">só o time usa</text><text x="200" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">pede: um comentário</text></svg>
```

A faixa do meio é honesta e pouco usada. "Publicada sem promessa: pode mudar ou sumir sem aviso; se você decidir algo com ela, fale conosco" ocupa uma linha. Ela protege a dona e faz uma coisa melhor: convida o consumidor escondido a se apresentar.

## O que fica com as aulas vizinhas
| Pergunta | Onde está |
|---|---|
| Que cinco itens um produto precisa ter, e como se provam? | Esta aula |
| Que trabalho entra na lista, e quantos consumidores você não conhece? | [aula:podados] |
| Como mudar uma coluna sem quebrar ninguém? | [aula:sdcontrato] |
| Vale manter, mudar ou aposentar? | [aula:revisaodados] |
| Quem autoriza um uso novo? | [aula:donosdados3] |
| Que condições a organização precisa ter? | [aula:mesh2] |

# imagine
## O rótulo do iogurte também muda quem faz o iogurte
**Onde acerta.** Fabricante, ingredientes, validade e telefone respondem a quem, o quê, até quando e a quem reclamar. São quase os cinco itens da aula. O que o pote não traz é "para que não serve", e a embalagem de um remédio traz.

**Onde engana.** O pote sai da fábrica e não muda mais. A tabela de vagas muda todo dia, e o rótulo escrito em março pode estar mentindo em maio sem que ninguém tenha mentido. Rótulo de dado precisa ser **medido de novo**, e não só impresso.

**O que esconde.** Pensamos no rótulo como informação para quem compra. Uma metanálise de 60 estudos de rotulagem de alimentos, feita por Shangguan e colegas, achou efeito nos dois lados. As pessoas consumiram em média 6,6% menos energia. E os fabricantes mexeram nas receitas: 8,9% menos sódio e 64,3% menos gordura trans artificial [@shangguan2019].

A última conta vem de três estudos e a do sódio, de quatro. Os outros ingredientes não mostraram mudança clara do lado de quem fabrica. Mesmo assim, a pista é boa para dados: **o primeiro efeito de escrever uma promessa costuma ser em quem a escreve**. Ao preencher "pronta até as 7h em 95% dos dias", Renata descobriu que nunca tinha contado os dias.

# preveja
## "Quem publica, documenta"
Existe um lugar enorme para testar essa previsão. O Hugging Face é um repositório público de conjuntos de dados para inteligência artificial, e oferece um modelo pronto de ficha. Xinyu Yang, Weixin Liang e James Zou leram tudo o que havia em março de 2023: 24.065 conjuntos [@yang2024, p. 3].

Só 30,9% tinham ficha com algum conteúdo. Entre os cem mais baixados, 86,0% das fichas traziam todas as seções sugeridas. Entre as fichas de conjuntos que ninguém baixou, 7,9% [@yang2024, p. 3-4].

```svg alt="Barras. Fichas completas entre os cem mais baixados: 86 por cento. Entre os sem nenhum download: 7,9 por cento. Parte do texto dedicada a limites e cuidados: 2,1 por cento" legenda="As duas primeiras barras contam fichas completas. A terceira mede outra coisa: quanto do texto das melhores fichas fala de limites. Dados de Yang, Liang e Zou, 2024."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><text x="14" y="30" font-size="15" text-anchor="start" fill="#e6edf3">fichas completas, 100 mais baixados</text><rect x="14" y="40" width="300" height="26" rx="5" fill="#17202c"/><rect x="14" y="40" width="258" height="26" rx="5" fill="#34d399"/><text x="388" y="59" font-size="17" text-anchor="end" fill="#34d399" font-weight="700">86,0%</text><text x="14" y="100" font-size="15" text-anchor="start" fill="#e6edf3">fichas completas, nenhum download</text><rect x="14" y="110" width="300" height="26" rx="5" fill="#17202c"/><rect x="14" y="110" width="23.7" height="26" rx="5" fill="#fb8b8b"/><text x="388" y="129" font-size="17" text-anchor="end" fill="#fb8b8b" font-weight="700">7,9%</text><text x="14" y="170" font-size="15" text-anchor="start" fill="#e6edf3">do texto fala de limites</text><rect x="14" y="180" width="300" height="26" rx="5" fill="#17202c"/><rect x="14" y="180" width="6.3" height="26" rx="5" fill="#facc15"/><text x="388" y="199" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">2,1%</text></svg>
```

A leitura rápida é "documentar traz uso". O estudo mostra que as duas coisas andam juntas, e não qual puxa qual. Talvez o conjunto popular ganhe ficha porque recebe perguntas demais. Para a sua organização, as duas direções dão o mesmo conselho: comece pelas tabelas que já têm gente em volta.

## "As limitações estão escritas em algum lugar"
Nas cem fichas mais baixadas, a parte sobre cuidados no uso ocupava 2,1% do texto. A descrição e a estrutura, juntas, quase 70% [@yang2024, p. 4]. Quando a seção de limites existia, porém, tinha bom tamanho, em torno de 98 palavras [@yang2024, p. 5].

Não é má vontade. Descrever o que se tem é agradável. Escrever "não use para comparar bairros" é admitir um defeito com o próprio nome embaixo. Marco Rondina e colegas foram ainda mais finos e conferiram campo por campo 100 conjuntos populares em quatro repositórios. O que encontraram é um retrato do que se esquece **depois** de publicar [@rondina2023, p. 8-9].

| Campo | Presente em |
|---|---|
| Usos anteriores do dado | 95% |
| Quem mantém | 84% |
| Contato de quem responde | 30% |
| Usos **não** recomendados | 2% |
| Lista de erros conhecidos | nenhum |
| O que acontece com as versões antigas | nenhum |

São dados públicos de aprendizado de máquina, e não tabelas de empresa. O que assusta é a escolha: eram os **mais populares** de cada lugar. A distância entre "quem mantém", 84%, e "como falar com essa pessoa", 30%, é a manhã de Ivo ligando para três ramais.

## "Dezoito em vinte prova que o produto é ruim"
A primeira passada foi clara, e continua certa: a promessa daquele mês foi quebrada. Outra pergunta parece igual e não é. **O processo de Renata é de 90%, ou é de 95% em um mês de azar?**

Suponha que a tabela seja mesmo de 95%, com cada dia independente dos outros. A chance de um mês com 18 dias bons ou menos é de 26%. Um mês em cada quatro, sem que nada tenha mudado. Vinte dias bastam para dizer se a promessa valeu no mês. Não bastam para dizer que tipo de produto é este.

A diferença muda o que se faz na segunda-feira. O aviso às recepções sai de qualquer jeito, porque elas viveram aquele mês. A reforma cara, essa espera mais dias ou uma causa conhecida. No caso da aula havia uma: o arquivo não chegou, e nenhum alerta tocou. Causa achada vale mais do que estatística.

## "Se o número melhorou, a recepção melhorou"
Esta falha com gente competente. Renata pode chegar a 95% trocando a hora prometida, tirando da conta os dias de feriado ou medindo no lugar mais confortável. Cada mudança tem uma razão defensável. As três juntas produzem um quadro verde e uma fila em pé às 7h10. A próxima seção mostra três medidas honestas do **mesmo** mês que não combinam entre si.

# rodar
## O mesmo mês vale 90%, 98% ou 4,75 minutos
Volte aos 20 dias da Bem-te-vi e acrescente uma informação inventada: as três recepções recebem, somadas, 120 pessoas por dia para marcar consulta. No dia 3, com 5 minutos de atraso, 3 pessoas ficaram sem resposta. No dia 13, com 90 minutos, foram 45.

| Pergunta | Conta | Resultado |
|---|---|---|
| Em quantos dias a promessa valeu? | $18/20$ | 90% |
| Que parte das pessoas foi atendida com as vagas na tela? | $(2.400 - 48)/2.400$ | 98% |
| Qual foi o atraso médio? | $(5 + 90)/20$ | 4,75 min |

Nenhuma mente. A do meio é a mais bonita e a mais perigosa. Diluir 45 pessoas em 2.400 faz o dia 13 quase desaparecer. E ela é também a única que sabe a diferença entre os dois dias ruins: para a contagem de dias, 3 pessoas e 45 pesam igual.

```svg alt="Três réguas do mesmo mês. Dias no prazo: 90 por cento, abaixo da meta de 95. Pessoas atendidas: 98 por cento, acima. Atraso médio: 4,75 minutos, sem meta" legenda="A mesma meta de 95% reprova uma régua e aprova a outra. Escolher a régua depois de ver o resultado é escolher o resultado."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="30" y="38" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">dias no prazo</text><path d="M30 66H370" stroke="#3b4a5c" stroke-width="10" stroke-linecap="round"/><path d="M30 66H200" stroke="#fb8b8b" stroke-width="10" stroke-linecap="round"/><circle cx="200" cy="66" r="9" fill="#fb8b8b"/><text x="200" y="96" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">90%</text><text x="30" y="122" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">pessoas atendidas</text><path d="M30 150H370" stroke="#3b4a5c" stroke-width="10" stroke-linecap="round"/><path d="M30 150H336" stroke="#34d399" stroke-width="10" stroke-linecap="round"/><circle cx="336" cy="150" r="9" fill="#34d399"/><text x="336" y="180" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">98%</text><path d="M285 24V152" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="285" y="18" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">meta 95%</text><text x="30" y="212" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">atraso médio</text><text x="370" y="212" font-size="17" text-anchor="end" fill="#6aaeff" font-weight="700">4,75 min</text><text x="30" y="236" font-size="15" text-anchor="start" fill="#a9b7c6">sem meta, e parece ótimo</text></svg>
```

A escolha precisa sair da decisão de quem usa. Se a recepção **abre** às 7h e improvisa quando falta a tela, a unidade é o dia: um dia quebrado estraga o turno. Se a tabela alimentasse um aplicativo aberto o dia inteiro, a unidade seria o pedido. Escreva a unidade na promessa, antes do primeiro mês. E ponha ao lado o pior dia, porque nenhuma das três réguas o mostra.

## Vinte minutos de aviso valem mais que quarenta e cinco de conserto
Renata tem verba para **uma** melhoria antes do próximo trimestre. Volte ao dia 13: 90 minutos sem a tela, 45 pessoas sem resposta, uma a cada dois minutos. Compare três propostas, com números inventados.

| Proposta | O que muda no dia 13 | Pessoas sem resposta | Horas para fazer |
|---|---|---|---|
| Conserto mais rápido | O atraso cai de 90 para 45 minutos | 22 | 60 |
| Alerta às 5h10, quando o arquivo não chega | Paulo começa antes; a tela aparece às 7h20 | 10 | 12 |
| Aviso às recepções às 6h50, com a lista de papel já impressa | O atraso continua de 90 minutos | cerca de 5, enquanto a lista não chega ao balcão | 6 |

A terceira proposta não melhora o dado em nada. A porcentagem de dias no prazo continua 90%. E é a que mais ajuda Ivo, por um décimo do custo da primeira. Ela funciona porque a tabela não é o fim: o fim é alguém marcar uma consulta.

Isso não dispensa o alerta, que custa pouco e evita que o dia 13 se repita. O que a conta ensina é a ordem. Pergunte primeiro o que quem usa consegue fazer **sem** você. Em seguida, quanto tempo antes precisa saber. Só então quanto vale chegar mais cedo.

## Quanto tempo é preciso para saber com quem você está lidando
A meta pede 95%. Imagine três produtos: um excelente, com 99% de dias bons; um no limite, com 95%; e um fraco, com 90%. Cada um é avaliado por uma janela. O programa calcula a chance de cada um **cumprir a meta** na janela.

```python rodar
from math import ceil, comb


def cumpre(dias, bom):
    precisa = ceil(dias * 95 / 100)
    return sum(comb(dias, k) * bom**k * (1 - bom) ** (dias - k) for k in range(precisa, dias + 1))


print("janela  precisa   99%   95%   90%")
for dias in (20, 60, 120, 250):
    chances = [cumpre(dias, p) for p in (0.99, 0.95, 0.90)]
    texto = "  ".join(f"{c:4.0%}" for c in chances)
    print(f"{dias:6d}  {ceil(dias * 95 / 100):7d}  {texto}")
```

Com 20 dias, o produto fraco cumpre a meta em 39% dos meses. Quem olha um mês de cada vez vai comemorar quatro ou cinco vezes por ano. Com 60 dias, um trimestre, a chance cai para 14%. Com 250, um ano de trabalho, é quase zero.

A coluna do meio incomoda. O produto que é **exatamente** de 95% reprova em parte dos períodos, em qualquer janela, e em um ano reprova quase metade das vezes. Prometer 95% exige trabalhar acima de 95%. Se a operação entrega 95, prometa 90 e diga por quê.

| Para decidir | Janela | Por quê |
|---|---|---|
| Avisar quem usa | O próprio dia | A pessoa está na fila agora |
| Dizer se a promessa valeu | O mês combinado | É o que foi escrito |
| Mudar o processo ou a promessa | 60 dias, ou uma causa conhecida | Um mês confunde azar com defeito |
| Dar ou tirar um selo | 60 a 120 dias, com medida de fora | Custa caro voltar atrás |

::: limite A independência é a hipótese mais frágil
O cálculo supõe que um dia ruim não puxa outro. Na prática, um fornecedor de arquivos quebrado estraga três dias seguidos. Falhas em bloco deixam os meses mais desiguais: muitos perfeitos e alguns péssimos. A janela curta fica ainda menos confiável. Olhe a sequência dos dias, e não só o total.
:::

## Uma janela de 30 dias enxerga um terço de quem usa por trimestre
A seção sobre a tabela que ninguém usava mostrou um relatório trimestral invisível. Dá para dizer quão invisível.

::: teorema A janela vê a fração dela no ciclo
Um consumidor usa o produto a cada $c$ dias, e o dia em que ele começou é qualquer um, com a mesma chance. Uma janela dos últimos $w$ dias contém pelo menos um uso dele com probabilidade $\min(1, w/c)$.
:::

::: demonstracao
Olhe para trás a partir de hoje. O último uso aconteceu há $u$ dias, e $u$ é sorteado por igual entre 0 e $c$. A janela o contém quando $u \le w$. Se $w \ge c$, isso sempre acontece. Se $w < c$, acontece em uma fração $w/c$ dos casos.
:::

| Ciclo de uso | Janela de 30 dias | Janela de 100 dias | Janela de 400 dias |
|---|---|---|---|
| Semanal | 100% | 100% | 100% |
| Trimestral, 90 dias | 33% | 100% | 100% |
| Anual, 365 dias | 8% | 27% | 100% |

Se dez áreas usam a tabela uma vez por trimestre, a janela de 30 dias encontra, em média, três. As sete que faltam são as que fecham balanço, prestam contas e pedem verba.

```svg alt="Linha do tempo de um ano com quatro usos trimestrais. Uma janela de 30 dias cai entre dois usos e não encontra nenhum. Uma janela de 100 dias, começando antes, encontra um" legenda="Os pontos são os usos. Deslize a janela curta com os olhos: em dois terços das posições ela fica vazia, embora o consumidor nunca tenha faltado."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><path d="M20 100H380" stroke="#a9b7c6" stroke-width="3"/><rect x="246.849" y="62" width="29.589" height="76" rx="6" fill="#fb8b8b" fill-opacity=".25" stroke="#fb8b8b" stroke-width="2.5"/><path d="M177.808 154V162H276.438V154" stroke="#34d399" stroke-width="3" fill="none"/><circle cx="39.726" cy="100" r="9" fill="#facc15"/><circle cx="128.493" cy="100" r="9" fill="#facc15"/><circle cx="217.26" cy="100" r="9" fill="#facc15"/><circle cx="306.027" cy="100" r="9" fill="#facc15"/><text x="261.644" y="48" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">30 dias: vazia</text><text x="227.123" y="184" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">100 dias: acha um uso</text><text x="84.1096" y="84" font-size="15" text-anchor="middle" fill="#a9b7c6">90 dias</text><text x="20" y="128" font-size="15" text-anchor="start" fill="#a9b7c6">janeiro</text><text x="380" y="128" font-size="15" text-anchor="end" fill="#a9b7c6">dezembro</text><text x="200" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">cada ponto é um uso do relatório trimestral</text></svg>
```

A regra da primeira passada, duas vezes o ciclo mais sete dias, tem uma garantia que também se demonstra. Quem pula **uma** vez e se atrasa até uma semana fica calado no máximo $2c + 7$ dias, porque os dois usos em volta do que faltou estão a $2c$ de distância. Portanto, ela nunca põe em dúvida quem falhou uma vez só. Ela põe quem falhou duas. É generosa com o relatório anual: 737 dias. Para ciclos longos, não espere o silêncio. Telefone.

A estimativa de quantos consumidores estão escondidos, com duas listas, está em [aula:podados]. As duas contas se ajudam: aquela diz **quantos** faltam, e esta diz **quais** a janela tende a perder.

# linhas
## Uma promessa tem seis partes, e a que falta é onde se briga
"Pronta até as 7h em 95% dos dias úteis" parece completa. Leia como quem quer escapar dela.

| Parte | Na promessa de Renata | A briga, se faltar |
|---|---|---|
| **O quê** | A tabela de vagas das três clínicas | "A da clínica Norte chegou" |
| **Pronta quer dizer** | Visível na tela da recepção | "Saiu do nosso lado às 6h58" |
| **Quanto** | Em 95% dos dias úteis | "Quase sempre está lá" |
| **Em que janela** | Por mês, e também nos últimos 60 dias | "No ano estamos bem" |
| **Quem mede** | Um programa da recepção, e não o da carga | "O nosso painel está verde" |
| **O que acontece** | Aviso às recepções até as 7h10, com nome | "Abra um chamado" |

A segunda e a quinta são as que mais enganam. O relógio de Paulo marca a hora em que o programa terminou. O de Ivo marca a hora em que a tela mostrou. Entre os dois há uma cópia, uma atualização e, às vezes, onze minutos. **Meça na porta de quem usa.** Se só der para medir na saída, escreva isso na promessa e desconte a diferença.

O padrão aberto que serviu de fonte à primeira passada lista as propriedades que um nível de serviço pode ter. Aparecem disponibilidade, taxa de erro, frequência e atraso. Aparecem também três que quase ninguém promete: **tempo para detectar**, **tempo para avisar** e **tempo para consertar** [@odcs2026]. Para Ivo, a do meio vale mais do que a hora de chegada. Uma tabela atrasada com aviso às 6h50 é um incômodo. A mesma tabela atrasada em silêncio é uma manhã perdida.

## A ficha inteira cabe em uma página
::: exemplo Ficha de "vagas por dia", versão de março
**Para que serve.** Marcar consulta na recepção, no mesmo dia e nos seguintes.

**Para que não serve.** Medir a produtividade de profissionais; somar a rede inteira por mês, porque vagas reabertas contam duas vezes.

**Quem responde.** Renata, do agendamento. Nas ausências, Wilson. Telefone no alto da página.

**Promete.** Na tela das três recepções até as 7h, em 95% dos dias úteis do mês. Medido na recepção.

**De quem depende.** Do arquivo de escalas, que chega às 5h. Se ele falhar, esta promessa falha.

**Se falhar.** Aviso até as 7h10, com a hora prevista. A recepção pode marcar pela lista de papel do dia anterior, e ninguém será cobrado pelas remarcações.

**Se mudar.** Nenhuma coluna sai com menos de 90 dias de aviso.

**Como termina.** Depois de um ciclo inteiro sem uso, ou quando a agenda nova mostrar as vagas direto. Data, substituto e nome no aviso.

**Quem está no dado.** Profissionais, com nome e horário. Nenhum paciente. Dúvidas com a encarregada de proteção de dados.
:::

Três linhas quase nunca aparecem. **Para que não serve** poupa Renata de uma reunião em agosto, quando alguém da diretoria tentar comparar profissionais com ela. **De quem depende** impede que se prometa 99% em cima de um arquivo que chega em 96% dos dias: uma promessa não fica mais firme do que aquilo que a sustenta, a não ser que haja um plano B. E **se falhar** dá à recepção uma permissão por escrito. Gente de linha de frente é cobrada pelos dois erros, o de esperar e o de improvisar.

A origem da pergunta "o que não fazer com isto" merece nome. Em 2018, Timnit Gebru e colegas propuseram que todo conjunto de dados viesse com uma folha de especificação, como os componentes eletrônicos. A versão final tem perguntas sobre motivação, coleta, usos e manutenção, e entre as de manutenção está esta: as versões antigas continuarão no ar, e, se não, como quem usa ficará sabendo? [@gebru2021, p. 1-2 e 10]. Cinco anos depois da proposta, a contagem de Rondina não achou nenhuma resposta para ela.

## Cinco consequências que existem sem multa
"Promessa sem consequência é um desejo", disse a primeira passada. Dentro de uma organização, a consequência quase nunca é dinheiro. Isso não quer dizer que não haja nenhuma. Há pelo menos cinco, da mais leve à mais pesada.

1. **Aviso com nome.** Alguém assina a mensagem até uma hora combinada.
2. **Permissão para improvisar.** Quem usa pode trabalhar sem o dado naquele dia, e o prejuízo não cai sobre ele.
3. **Prioridade.** A causa entra na frente dos pedidos novos até a meta voltar.
4. **Etiqueta.** A página passa a mostrar "abaixo da promessa" até o mês fechar bem.
5. **Revisão da promessa.** Depois de dois meses seguidos, a promessa muda em reunião, com quem usa na mesa.

A segunda é a mais barata e a mais justa. A quinta é a que falta: sem ela, a promessa vencida continua na parede por anos, e todos aprendem que o papel não vale. O cálculo de quanto erro cabe antes de parar as novidades é o orçamento de erro, em [aula:slo].

## A mensagem das 6h50, linha por linha
O aviso de falha é a parte do produto que as pessoas mais leem. Costuma ser escrito em pé, com pressa, por quem está consertando. Escreva o modelo em um dia calmo.

::: exemplo Dois avisos para a mesma manhã
**O que se manda.** "Informamos que o sistema de vagas apresenta instabilidade. A equipe está atuando. Agradecemos a compreensão."

**O que ajuda.** "A tabela de vagas **não estará na tela às 7h**. Previsão: 8h30. Até lá, use a lista de papel, que está na impressora da recepção. As vagas de **ontem à noite em diante** podem estar ocupadas: confirme por telefone. Dúvidas: Renata, ramal 214. Próxima notícia às 7h45, mesmo que nada tenha mudado."
:::

A segunda mensagem tem seis peças: o que não haverá, até quando, o que fazer no lugar, **onde** o dado substituto erra, quem atende e a hora da próxima notícia. A quarta é a que se esquece. A lista de papel é da véspera, e quem não souber disso vai marcar duas pessoas no mesmo horário.

A sexta peça acalma mais que todas. "Próxima notícia às 7h45" tira de Ivo o trabalho de telefonar, e de Renata o de atender. Cumpra a hora ainda que a notícia seja "nada mudou".

## Quem quer 99% precisa saber quanto custa
A diretora de uma das clínicas pede: "para nós, 99%, e às 6h". Dizer sim por cortesia é prometer com o fim de semana de Paulo. Dizer não sem número parece má vontade. A resposta boa é uma tabela com preço, em horas.

| Nível | Promessa | O que exige | Custo por semana, inventado |
|---|---|---|---|
| Padrão | 7h, 95% | Uma pessoa, alerta de arquivo | 4 horas |
| Reforçado | 7h, 98% | Fonte reserva para as escalas, substituta treinada | 9 horas |
| Crítico | 6h, 99% | Plantão às 5h30, ensaio mensal de falha | 22 horas |

Agora a conversa é outra. A clínica quer o nível crítico? São 18 horas por semana a mais, e alguém as tira de algum lugar. Muitas vezes, com o preço à vista, descobre-se que a necessidade era diferente: ela abre às 6h30 só às segundas. Um combinado para as segundas custa um décimo.

Cuidado com a promessa **particular**. Se a diretora conseguir as 6h por telefone, sem registro, haverá duas promessas para o mesmo produto, e só uma na página. Quando falhar, a clínica que não tem o telefone de ninguém será a última a saber.

## A ficha envelhece em três velocidades
Uma ficha perfeita em março pode estar errada em setembro sem que ninguém a tenha tocado. As partes envelhecem em ritmos diferentes, e uma revisão anual de tudo é tarde para umas e cedo para outras.

| Parte | O que a envelhece | Quem percebe primeiro | Quando rever |
|---|---|---|---|
| Quem responde, telefone | Férias, mudança de cargo | Quem liga e ninguém atende | Todo mês, com uma ligação de teste |
| Promessa e medida | Nova clínica, novo horário | Quem usa | A cada trimestre, com o histórico na mão |
| Para que não serve | Um uso novo que ninguém previu | Quase ninguém | Toda vez que aparecer um consumidor |
| De quem depende | A fonte troca de sistema | O programa que falha | Quando a fonte avisar, e uma vez por semestre |
| Quem está no dado | Uma coluna nova | Às vezes, a própria pessoa | Antes de cada coluna |

A primeira linha tem o teste mais barato desta aula. Ligue para o número da ficha às 7h05 de uma quinta-feira qualquer. Se ninguém atender, você achou o defeito em um dia bom.

## Que tamanho deve ter um produto?
A consultoria que popularizou a malha de dados diz ver dois erros em sequência. Um é fazer um produto para cada uso, e ninguém reaproveita nada. O outro é juntar demais, e recriar o silo [@thoughtworks2026]. Ela não dá uma regra. Esta é a da aula, em três perguntas.

1. **A mesma pessoa responde por tudo?** Se vagas e faturamento têm donas diferentes, são dois produtos, mesmo que morem na mesma tabela.
2. **A mesma promessa serve a todos?** Se a recepção precisa das 7h e a diretoria olha uma vez por mês, talvez baste um produto com dois níveis. Se um uso exige história de cinco anos e o outro só hoje, separe.
3. **O mesmo aviso de mudança serve?** Quem pode mudar em uma semana não deve ficar preso a quem precisa de um semestre.

Três "sim", um produto. Qualquer "não" é candidato a corte. Repare que nenhuma pergunta fala de tamanho em linhas ou em colunas. O produto termina onde a **responsabilidade** muda.

## O teste do incêndio: apague e refaça
Dehghani inclui no produto o programa e a infraestrutura, e não só o dado [@dehghani2020]. Parece detalhe de quem constrói. Há um teste, barato e um pouco cruel, que mostra por que interessa a quem promete.

Em um ambiente de ensaio, finja que a tabela sumiu. Peça a **Wilson**, e não a Paulo, que a refaça só com o que está escrito. Marque o tempo.

| O que Wilson descobre | O que faltava no produto |
|---|---|
| O programa está no computador de Paulo | O código não faz parte do produto |
| Há um passo manual às quintas | A promessa das quintas depende de uma pessoa |
| O arquivo de escalas de abril foi apagado na origem | O passado não pode ser refeito |
| Ninguém sabe por que se descartam 14 linhas | Uma regra sem dono dentro do programa |

A terceira linha muda a ficha. Se o passado não pode ser refeito, a tabela é a **única cópia** de algo, e precisa de guarda própria. Quem responde pela cópia está em [aula:papeldado]. A quarta costuma ser a mais interessante: as 14 linhas são de uma profissional que mudou de nome, e o programa as joga fora desde janeiro.

O primeiro ensaio vai mal em quase todo lugar. Marque o segundo para dali a três meses, e ponha o tempo na ficha: "se sumir, volta em quatro horas". É uma promessa que ninguém pede, até precisar.

## O IBGE já tratava estatística como produto, com regra para o dia da falha
Existe no Brasil um texto que faz quase tudo o que esta aula pede, e não usa a palavra produto. É o Código de Boas Práticas das Estatísticas do IBGE, na edição de 2021. Leia algumas regras com os olhos de Ivo.

| O que o código diz | Página | O equivalente em uma tabela interna |
|---|---|---|
| O calendário de divulgação é anunciado com antecedência; mudança de data é avisada e justificada | [@ibge2021, p. 33] | A promessa é pública, com hora |
| Cada estatística tem dia **e hora**; se não sair, avisa-se antes, com motivo e **nova data** | [@ibge2021, p. 58] | O aviso das 6h50, e não o silêncio |
| Data não cumprida conta como **erro de divulgação**, ao lado de número errado | [@ibge2021, p. 34] | Atraso entra na mesma lista dos defeitos |
| Erro é corrigido e publicado o quanto antes | [@ibge2021, p. 34] | A lista de erros conhecidos |
| Revisão programada **não** é erro | [@ibge2021, p. 34] | Dizer antes que o número de ontem pode mudar |
| Mudança importante de método é anunciada antes | [@ibge2021, p. 35] | O aviso de 90 dias |

A terceira linha é a mais dura e a mais útil. Para o instituto, prometer uma data e não cumprir pertence à mesma família de publicar um valor errado. Em muita organização, o atraso é "coisa da operação" e o erro é "coisa séria". Para quem está na recepção, os dois produzem a mesma tela inútil.

A quinta linha evita uma confusão. Uma estatística que muda porque chegaram respostas novas funciona como previsto. Uma que muda porque alguém errou precisa de outro tipo de aviso. Se a sua tabela corrige o passado, separe os dois casos, ou quem usa vai desconfiar de todos.

O código é uma declaração do que o instituto se obriga a fazer. Não lemos nele quantas vezes cada regra foi cumprida.

## O fim tem duas datas, e a primeira é a que dói menos
No padrão aberto há duas propriedades vizinhas: **fim do suporte** e **fim da vida** [@odcs2026]. A diferença resolve muita briga.

No fim do suporte, a tabela continua lá, e ninguém mais conserta. No fim da vida, ela some. Entre uma data e outra há um período em que quem se atrasou ainda lê, por sua conta. Para a tabela antiga de vagas, o plano da primeira passada fica assim:

| Data | O que acontece | O que quem usa pode esperar |
|---|---|---|
| 1º de março de 2027 | Aviso, com substituto e nome | Tudo igual |
| 30 de abril | Fim do suporte | Lê, sem promessa de hora nem conserto |
| 30 de maio | Fim da vida | A tabela para de responder, com uma mensagem que diz para onde ir |

De 1º de março a 30 de abril são 60 dias; até 30 de maio, 90, como na conta da solução. A mensagem no lugar do dado custa uma hora e poupa uma semana: o relatório esquecido quebra **alto**, dizendo o que fazer. O pior fim é a tabela que fica no ar e para de ser atualizada. Ela responde, com cara de saúde, o número de maio em novembro. As etapas completas de uma aposentadoria, com volta em cada uma, estão em [aula:revisaodados].

# quebre
## O selo que caiu: a pesquisa de emprego do Reino Unido
Se há um produto de dados em que um país inteiro confia, é a taxa de desemprego. No Reino Unido ela sai de uma pesquisa em domicílios que existe desde os anos 1970, feita pelo instituto de estatística, o ONS. O banco central a usa para pensar nos juros. Outro órgão, a autoridade que regula as estatísticas, dá ou tira de cada publicação um selo de estatística **acreditada** [@osr2024blog].

A pesquisa depende de gente que aceite responder. A cada ano, menos gente aceitava. Em 2020, a autoridade já tinha escrito que a taxa de resposta caía sem parar e pedido providências. A pandemia piorou o quadro, e em julho de 2023 terminou um reforço temporário da amostra [@osr2024blog]. No trimestre de julho a setembro, a base tinha cerca de 44 mil respostas, contra 84 mil no fim de 2019 [@ons2026lfs].

O que veio depois é uma aula sobre o fim da vida de uma promessa.

```svg alt="Linha do tempo. 2020: aviso sobre a queda das respostas. Outubro de 2023: publicação suspensa. Novembro de 2023: perde o selo. Fevereiro de 2024: volta, com a etiqueta em desenvolvimento. Junho de 2025: um ministério pede para perder o próprio selo. Agosto de 2026: a suspensão vira cancelamento" legenda="Siga de cima para baixo. Entre o aviso e a suspensão passaram-se três anos. A etiqueta mudou antes de o dado melhorar, e continuou mudada depois."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><path d="M106 28V288" stroke="#3b4a5c" stroke-width="4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M106 28V288"/></circle><circle cx="106" cy="28" r="9" fill="#facc15"/><text x="88" y="33" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">2020</text><text x="126" y="33" font-size="15" text-anchor="start" fill="#e6edf3">aviso: menos gente responde</text><circle cx="106" cy="80" r="9" fill="#fb8b8b"/><text x="88" y="85" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">out. 2023</text><text x="126" y="85" font-size="15" text-anchor="start" fill="#e6edf3">publicação suspensa</text><circle cx="106" cy="132" r="9" fill="#fb8b8b"/><text x="88" y="137" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">nov. 2023</text><text x="126" y="137" font-size="15" text-anchor="start" fill="#e6edf3">o selo cai</text><circle cx="106" cy="184" r="9" fill="#6aaeff"/><text x="88" y="189" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">fev. 2024</text><text x="126" y="189" font-size="15" text-anchor="start" fill="#e6edf3">volta, “em desenvolvimento”</text><circle cx="106" cy="236" r="9" fill="#c084fc"/><text x="88" y="241" font-size="15" text-anchor="end" fill="#c084fc" font-weight="700">jun. 2025</text><text x="126" y="241" font-size="15" text-anchor="start" fill="#e6edf3">um ministério tira o próprio selo</text><circle cx="106" cy="288" r="9" fill="#a9b7c6"/><text x="88" y="293" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="700">ago. 2026</text><text x="126" y="293" font-size="15" text-anchor="start" fill="#e6edf3">suspenso vira cancelado</text></svg>
```

Em outubro de 2023, o instituto **parou de publicar**. Em novembro, o selo caiu. Em fevereiro de 2024, os números voltaram com outra etiqueta, a de estatísticas em desenvolvimento, e com o aviso de que se usassem também outras fontes [@osr2024blog; @osr2024revisao, p. 2 e 4].

Três detalhes valem mais do que a cronologia.

**O aviso vago não serve.** Ao rever a volta, a autoridade reclamou das palavras. Dizer que os números tinham "volatilidade" e pedir "cautela" não dava a quem usa informação suficiente para usar bem. Pediu que se apontasse **onde** estava a incerteza [@osr2024revisao, p. 4-5]. Releia a sua última mensagem de falha procurando "instabilidade".

**Quem depende também precisa se mexer.** Um ministério publicava estimativas de emprego no setor digital feitas com uma pesquisa ligada a essa. Em junho de 2025, a sua estatística-chefe escreveu à autoridade pedindo que tirassem o selo **da própria** publicação, e disse que cortaria os recortes com amostra pequena [@dsit2025]. Repare no gesto. Ninguém a obrigou naquele dia. A promessa dela estava em cima de outra que tinha cedido.

**Recuperar o dado não devolve o selo.** Com mais entrevistadores e incentivos, a base voltou a 81 mil respostas entre abril e junho de 2026 [@ons2026lfs]. Em agosto, o instituto decidiu não pedir o selo de volta e guardar o esforço para a pesquisa nova, que vai substituir aquela [@ons2026carta]. A autoridade trocou "suspenso" por "cancelado" e fez questão de dizer que a mudança não era um juízo sobre a qualidade [@osr2026]. É uma escolha madura e desconfortável: um produto bom, em uso, a caminho da aposentadoria, sem a medalha.

::: limite O que esta leitura não alcança
Lemos cartas, revisões e notas das duas instituições, e não o que pensavam as pessoas lá dentro. A regra de leitura "faça como eles" tem limites: poucas tabelas internas merecem um regulador. O que se transporta é a separação entre **quem faz** e **quem dá o selo**, e a coragem de parar de publicar.
:::

## A nota na porta do restaurante, e uma discussão de dezesseis anos
Rótulos funcionam? Por muito tempo, a resposta favorita da economia veio de Los Angeles. Em 1998, o condado passou a exigir que os restaurantes mostrassem na janela uma nota de higiene. Ginger Jin e Phillip Leslie concluíram que as notas melhoraram, que as pessoas passaram a escolher pela nota e que as internações por doença transmitida por alimentos caíram [@jin2003].

Em 2019, Daniel Ho, Zoe Ashwood e Cassandra Handan-Nader refizeram o trabalho com mais dados. A queda nas internações não resistiu. O maior surto de salmonela da história do estado tinha atingido a região **antes** das notas, e qualquer coisa parece melhora depois de um surto. Pior: condados vizinhos, que não mudaram nada, mostravam o mesmo "efeito" [@ho2019].

Os autores do primeiro estudo responderam na mesma revista. Mantiveram a conclusão, com uma concessão grande: a queda é forte contra o resto do estado e não é significativa contra os vizinhos do sul [@jin2019]. Dos três textos, lemos os resumos.

Duas lições para a sua próxima apresentação. **Um número melhora sozinho depois de um mês péssimo.** Se você lançar o rótulo logo após o dia 13, abril será melhor que março com ou sem rótulo. Compare com um produto que não mudou nada. E **o argumento a favor do rótulo não precisa do resultado mais bonito**. O que sobrou em pé é modesto: quem é visto se arruma um pouco.

## Quarenta e três planos de dados abertos, do zero aos 100%
No Brasil, cada órgão federal publica um plano dizendo que dados vai abrir e quando. É uma promessa pública, com lista e prazo. Marcela da Silva, em dissertação na Universidade de Brasília, partiu do painel oficial de acompanhamento e listou 43 instituições da administração indireta, com a parte do plano que cada uma tinha cumprido [@silva2020, p. 37-38].

Dezesseis estavam em 100%. Seis estavam em zero. As seis tinham plano aprovado e publicado. **O documento existia nos dois extremos.** A dissertação procurou o que separava os casos e destacou os arranjos organizacionais, como o envolvimento de quem participa e um canal formal de comunicação, e as habilidades com apoio educacional [@silva2020, p. 92-93]. É uma comparação de poucos casos, com respostas de questionário, e não prova causa.

O painel mede o cumprimento do plano. Ele não diz se alguém usou o dado. Um órgão com 100% pode ter aberto dez conjuntos que ninguém pediu, e outro, com 40%, o único que importava. Troque "plano" por "catálogo" e a frase serve para a sua organização.

## Dois "passageiros ativos" e um selo dourado
A Rota Serena, empresa de ônibus fictícia, inaugurou em maio um catálogo de dados com uma estrela dourada: "produto de referência". Domitila, principal de arquitetura, é quem a concede. Em junho chegou isto, de Rutênio, o vice-presidente:

"Domitila, temos dois números de passageiros ativos. Comercial diz 412 mil, Fidelidade diz 268 mil. Preciso de **um** na apresentação a investidores de sexta. Dê a estrela ao certo. Obrigado."

Ela abriu as duas fichas.

| | Comercial, de Clóvis | Fidelidade, de Eulália |
|---|---|---|
| Ativo é quem | Comprou nos últimos 12 meses | Viajou ou entrou no aplicativo nos últimos 6 |
| Ficha | Três linhas | Impecável, com exemplos |
| Promessa medida? | 19 de 20 dias, pelo próprio time | Não mede; "em geral, às segundas atrasa" |
| Bônus da área | Ligado ao número subir | Ligado ao número subir |

Os dois números estavam certos. Respondiam a perguntas diferentes, e o cuidado com perguntas parecidas está em [aula:conflitonumero]. O que Rutênio pedia era outra coisa. Uma estrela dada na quarta decidiria, na sexta, qual área cresceu.

Havia um detalhe que só Domitila sabia que os outros sabiam. No ano anterior, foi Eulália quem defendeu, na diretoria, o orçamento do catálogo. Sem ela, não haveria estrela.

**O que cada um defendia.** Rutênio tinha um motivo decente: já passou vergonha diante de um investidor que somou dois slides. Clóvis achava a definição da Fidelidade "coisa de aplicativo", e metade dos passageiros dele compra no guichê, em dinheiro. Eulália achava a de Clóvis inflada: quem comprou uma passagem em agosto não é cliente ativo em junho. E os dois tinham razão em desconfiar de um selo que apareceu um mês antes, com uma regra que cabia em uma frase.

**O que a pesquisa oferece.** A revisão de Dranove e Jin separa uma pergunta para quem certifica: o intermediário relata sem viés? [@dranove2010]. O caso britânico mostra um arranjo que ajuda, porque quem publica escolhe a etiqueta modesta, e outra instituição concede a alta. Do outro lado, Dehghani escreveu que certificar conjuntos "de ouro" em um centro deixa de fazer sentido na malha: cada área garante a qualidade do que publica, medida por um padrão comum [@dehghani2020]. Domitila gostava da ideia. Só que as duas áreas, medindo a si mesmas e ganhando bônus com o resultado, já faziam exatamente isso.

Ela pensou em três respostas. Dar a estrela a Clóvis, o único que media: defensável, e Rutênio teria o slide. Dar as duas, com nomes diferentes: gentil, e a estrela viraria enfeite. Recusar por não ser "assunto de arquitetura": seguro, e na sexta alguém escolheria pior.

O que ela mandou, na quarta à noite, com cópia aos dois:

"Rutênio, a estrela não vai para nenhum dos dois esta semana. Ela vai passar a dizer uma coisa só: *a promessa deste produto foi medida por 60 dias por alguém de fora da área*. Hoje ninguém cumpre isso, nem eu tinha escrito. O erro foi meu, ao lançar uma estrela sem critério.

Para sexta, sugiro as duas linhas, com nome: *412 mil compraram no último ano; 268 mil viajaram ou usaram o aplicativo no último semestre*. Um investidor entende. Se só couber uma, a escolha é sua, e peço que a definição vá junto, no slide.

Preciso dizer também que Eulália apoiou o orçamento do catálogo no ano passado. Por isso a medição será feita pela equipe de operações, e não pela minha."

A sexta não foi boa. Rutênio usou só o 412 mil, sem a definição, e comentou na frente de outros que tinha pedido uma resposta e recebido uma tese. Eulália ligou: "eu te defendi quando ninguém queria pagar por isso". Domitila não tinha uma resposta boa. Disse que sabia, que era grata, e que aquilo era o motivo da última frase. Ficaram meses sem almoçar juntas.

Em agosto, com 60 dias medidos pela operação, o produto de Clóvis fez 56 de 60, 93%, abaixo do prometido. Ninguém ganhou a estrela. Clóvis consertou uma carga e ganhou em outubro. Eulália baixou a promessa para "terça-feira, 8h", que consegue cumprir, e escreveu na ficha: "não use para comparar com vendas". É a frase mais lida do catálogo.

::: exercicio Um selo com nome e regra
Alguém com mais poder que você pede que declare "oficial" um de dois dados. Escreva: (a) a frase única que o seu selo afirma, e o que ele **não** afirma; (b) quem mede, quem concede e quem pode pedir a retirada; (c) a resposta à pessoa, com algo que ela possa usar no prazo dela; (d) um interesse seu no assunto e como você o declara.
:::

::: solucao
(a) "Este produto cumpriu a promessa escrita por 60 dias, medida na ponta. O selo não diz que a definição é a melhor, nem que serve para o seu uso." (b) Mede a operação; concede o grupo de três áreas, por escrito; qualquer pessoa pode pedir a retirada, inclusive a dona. (c) "Até sexta, você tem os dois números com uma linha de definição cada. O selo só pode sair em agosto." (d) "Uma das áreas financiou o meu projeto. Por isso não meço e não voto."

**Correção, de 0 a 5.** O selo afirma uma coisa verificável e diz o que não afirma (1). Separa quem faz, quem mede e quem concede (1). Entrega algo útil no prazo, em vez de só recusar (1). Declara o interesse antes que alguém o aponte (1). Prevê a retirada, com quem a pede e o que acontece depois (1).
:::

**Um degrau acima.** Quem é principal reconhece que lançou um símbolo antes da regra, e que símbolo sem regra vira moeda na mão de quem tem pressa. A leitura para a diretoria é mais séria. Rutênio pagava bônus a duas áreas pelo crescimento de dois números que ele mesmo confundia, e pediu a uma terceira pessoa que resolvesse isso com uma estrela. Nenhum catálogo conserta esse desenho. Enquanto subir o número render dinheiro a quem o define, a disputa pela definição será sempre por dinheiro, vestida de rigor.

## Quem perde quando o dado ganha rótulo
**Quem não cabe no nível padrão.** A clínica pequena, que abre antes das outras, descobre que a promessa foi feita para a média. Pergunte quem usa em horário diferente antes de fixar o seu.

**A dona, quando o papel vem sem horas.** Ela agora tem o nome no alto da página e o telefone tocando às 7h05. O preço declarado na decisão, meio dia por semana, precisa sair da lista de alguém.

**Quem está no dado.** A ficha da aula lembra que as vagas trazem nomes de profissionais. Um produto bem-feito é mais fácil de achar e de juntar com outros. O dado de uma pessoa pode ficar mais exposto justamente porque ficou melhor. O que fazer com isso está em [aula:lgpd] e em [aula:anonimo].

**O dado sem cliente que pede.** O registro de falhas de um equipamento antigo não tem três recepções telefonando. Pode ser o que evita um acidente. Nem tudo o que importa tem consumidor barulhento.

## Quando não fazer
- **O uso é único.** Entregue a análise, com data, e não crie manutenção.
- **Só o seu time usa.** Um comentário no programa resolve.
- **Ninguém pode responder às 7h.** Publique "sem garantia de horário", em letra grande. Promessa que depende de uma pessoa sem substituta é uma dívida com o sono dela.
- **A definição ainda está em briga.** Rotular agora congela um lado. Dê nomes diferentes às duas coisas e espere.
- **O rótulo é para a auditoria.** Se a ficha existe para ser mostrada uma vez por ano, ela vai mentir nos outros onze meses.

# agora
## Duas semanas para a primeira ficha de verdade
Comece por **uma** tabela, a que faria mais falta amanhã às 7h. Os tempos são sugestão da aula.

1. **Dia 1, uma hora.** Escreva os cinco itens de memória: quem responde, o que promete, para que não serve, o que acontece na falha, como termina. Deixe em branco o que não souber. O branco é o resultado do dia.
2. **Dia 2, com quem usa.** Pergunte a duas pessoas: "a que horas isto precisa estar aí, e o que você faz quando não está?". Não mostre a sua resposta antes.
3. **Dias 3 a 12, à mão.** Anote a hora em que a tabela aparece **na tela delas**. Dez linhas em um papel.
4. **Dia 13, a promessa.** Ponha a meta um degrau abaixo do que você mediu. Dez dias dizem pouco: escreva "provisória, até junho".
5. **Dia 14, publicar.** A ficha vai para onde a tabela está, e não para um documento que ninguém abre. Mande um aviso de três linhas a quem usa, com o telefone.

O passo 3 é chato de propósito. Um programa faria melhor, e levaria duas semanas para existir. Quem anota dez manhãs descobre coisas que o programa não veria, como a pessoa que liga a tela às 6h40 e atualiza até aparecer.

## Exercícios, da ficha ao parecer
::: exercicio 1. Tabela, publicação ou produto?
Classifique e diga o que falta: (a) uma planilha que o financeiro manda a quatro áreas todo dia 5, sem hora combinada; (b) uma tabela intermediária que só o programa seguinte lê; (c) a análise de um acidente, pedida pela diretoria; (d) um painel com dona, meta de 99% e nenhum acesso nos últimos dois anos.
:::

::: solucao
(a) Produto sem saber que é: a necessidade se repete, e há decisões de fora. Falta tudo o que protege quem espera. (b) Passo interno. Um comentário resolve. (c) Entrega única. Merece data e capricho, e não manutenção. (d) Tem ficha e não tem necessidade. Antes de aposentar, veja o ciclo: dois anos passam de qualquer ciclo comum, e uma obrigação legal pode ter um ciclo de cinco. Pergunte.

Quem chamou (d) de produto exemplar olhou para a ficha. Olhe para a decisão.
:::

::: exercicio 2. As seis partes
"Dados de estoque atualizados em tempo real, com 99,9% de disponibilidade." Aponte o que falta usando as seis partes e reescreva a promessa para uma loja que faz pedidos ao fornecedor às 14h.
:::

::: solucao
Falta dizer o que é "atualizado" e onde se vê; "tempo real" não tem número; 99,9% de quê, em que janela; quem mede; o que acontece se falhar.

Uma versão: "O estoque de cada loja, na tela de pedidos, reflete as vendas até as 13h30, em 97% dos dias de um trimestre. A loja mede. Se às 13h45 não estiver, a loja recebe aviso e pode usar a contagem da manhã; o excesso de pedido daquele dia não conta contra ela." O número ficou menor, e a promessa ficou mais forte. A loja não precisava de tempo real. Precisava das 13h30.
:::

::: exercicio 3. Azar ou defeito?
Um produto promete 90% e fez 16 de 20 dias. (a) Se ele for mesmo de 90%, qual a chance de um mês com 16 ou menos? (b) No mês seguinte fez 15 de 20. E agora? (c) Um colega diz: "dois meses ruins, o processo piorou". Que explicação concorrente você verificaria antes?
:::

::: solucao
(a) É a soma das chances de 0 a 16 em 20, com 0,9 por dia: cerca de 13%. Acontece em um mês de cada oito. (b) A chance de 15 ou menos é cerca de 4%. Juntando os dois meses, foram 31 em 40, e a chance de 31 ou menos em 40 é perto de 1,5%. O azar puro ficou difícil de defender.

(c) Falhas em bloco. Se as nove falhas vieram de uma mesma troca de fornecedor, são **um** acontecimento, e não nove, e a conta acima não vale. Olhe as datas. Verifique também se a medida mudou, porque medir na tela em vez de na saída derruba a taxa sem nada ter piorado.
:::

::: exercicio 4. A janela certa
Uma tabela tem três usos conhecidos: diário, mensal e a declaração anual, de ciclo de 365 dias. (a) Que janela garante ver os três? (b) Você só guarda 90 dias de registro. Qual a chance de a declaração anual aparecer? (c) Mostre que, com $n$ consumidores anuais independentes, a chance de a janela de 90 dias perder **todos** é $(1 - 90/365)^n$, e calcule para $n = 5$. O que você faz com isso?
:::

::: solucao
(a) 365 dias. (b) $90/365 \approx 25\%$. (c) Cada um escapa com probabilidade $1 - 90/365$. Independentes, as chances se multiplicam. Para cinco, $0{,}753^5 \approx 24\%$. Em quase uma vez em cada quatro, o registro diria que ninguém usa por ano, com cinco pessoas usando.

O que fazer: perguntar em vez de esperar, e pedir a cada consumidor que registre o seu ciclo, como na primeira passada. Se consumidores anuais se concentram em abril, a independência cai: ou se veem todos, ou nenhum.
:::

::: exercicio 5. Prove ou derrube
"Se todas as minhas fontes cumprem 95%, o meu produto cumpre pelo menos 95%." Trate o caso em que ele depende de duas fontes no mesmo dia e não tem plano B.
:::

::: solucao
Falsa. O produto só fica bom quando as duas ficam. Se $A$ e $B$ são os dias ruins de cada fonte, com 5% cada, o produto falha em $A \cup B$. A chance de $A \cup B$ está entre 5%, quando as falhas caem nos mesmos dias, e 10%, quando nunca coincidem. O produto cumpre, portanto, entre 90% e 95%, **antes** de contar as falhas próprias dele. No melhor dos mundos, empata com a fonte.

Três saídas: prometer menos; ter uma segunda origem para uma delas; ou publicar sem a fonte atrasada, com a ausência marcada. A terceira muda a promessa, e precisa estar na ficha.
:::

## Um caso de qualificação: o estoque do hemocentro
::: exercicio 6. Quem recebe sangue às 6h
Um hemocentro fictício publica o **estoque por tipo sanguíneo**, usado por hospitais da região. A promessa: atualizado de hora em hora, em 95% das horas. Fatos, todos inventados:

1. No último trimestre, 96,2% das horas foram cumpridas.
2. As falhas se concentram entre 5h e 7h, quando o sistema de origem faz a sua rotina. É a hora em que os hospitais planejam as cirurgias do dia.
3. O maior hospital pediu 99,9% e ofereceu pagar por isso. Os outros onze não foram consultados.
4. Um hospital pequeno, a 200 km, não aparece no registro há 50 dias. Consulta por telefone quando a internet cai.
5. A ficha não diz "para que não serve". Um jornal usou os números para comparar cidades e concluiu que uma delas "doa menos". O estoque baixo era de uma transferência entre unidades.
6. A versão antiga continua no ar, sem atualização desde fevereiro. Recebe 40 consultas por mês.
7. A dona é a enfermeira Marlene, sem substituta. Ela responde de casa aos domingos.

Escreva um parecer de até duas páginas: o que os 96,2% dizem; o que fazer esta semana; o que responder ao hospital grande; a promessa nova, com as seis partes; e o que mediria em 90 dias.
:::

::: solucao Uma resposta defensável, comentada
**Os 96,2%.** A promessa foi cumprida, e o produto falha na hora que importa. Se um trimestre tem 90 dias, são 2.160 horas, e 3,8% são cerca de 82 horas ruins. As horas das 5h às 7h são 180. Se quase todas as falhas caem ali, em perto de 45% dessas horas o hospital planeja no escuro. A medida tratou as 3h da tarde e as 6h da manhã como iguais.

**Esta semana.** *Primeiro*, tirar do ar a versão antiga, ou trocar o dado por uma mensagem. Quarenta consultas por mês leem um estoque de fevereiro. É o risco mais grave da lista, e o mais barato de resolver. *Segundo*, marcar na tela a hora do último dado, em letra grande. *Terceiro*, um telefone das 5h às 7h que **não** seja o de Marlene.

**Marlene.** Uma pessoa só, aos domingos, é um defeito do produto. Substituta e horas, antes de qualquer meta nova.

**O hospital grande.** A necessidade dele deve ser a das 6h, e é a mesma dos outros onze. Aceitar dinheiro por um nível particular cria uma fila de quem paga em um serviço de saúde. A resposta: "o conserto das 5h às 7h será para todos. Se quiserem financiar, o acordo é público e o benefício também". Leve ao jurídico e à direção antes de responder.

**O hospital pequeno.** Cinquenta dias de silêncio não querem dizer desuso. Ele usa quando a internet cai, que é quando mais precisa. O telefone faz parte do produto: escreva na ficha.

**A promessa nova.** "O estoque por tipo, na tela dos doze hospitais e por telefone, com no máximo 60 minutos de idade às 6h, em 97% dos dias de um trimestre. Medido por dois hospitais, um grande e um pequeno. Se às 5h45 não estiver, ligamos aos doze com a última contagem." E: "não serve para comparar doação entre cidades, porque o estoque muda com transferências".

**Em 90 dias.** Dias com o dado bom às 6h; ligações feitas quando falhou; domingos de Marlene sem telefone; e um caso contado por um hospital.

**Outra resposta que se sustenta:** mudar a rotina do sistema de origem para as 2h, antes de mexer em promessa. Se for possível, resolve a causa e dispensa boa parte do resto. Falta ainda tratar a versão antiga e a pessoa sozinha.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Medida | Comemora 96,2% | Nota as 5h às 7h | Refaz a conta na hora que importa |
| Risco | Trata tudo igual | Vê a versão antiga | Resolve a versão antiga primeiro, e diz por quê |
| Equidade | Vende o nível alto | Recusa | Liga o pedido ao problema de todos |
| Silêncio | Corta o hospital pequeno | Pergunta | Põe o telefone dentro do produto |
| Pessoas | Não cita Marlene | Pede substituta | Faz disso condição para a meta |
| Limite | Ignora o jornal | Escreve o que não serve | Explica por que o estoque engana |

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Escrever "para que não serve" diminui os usos errados, ou só diminui os usos?

**Método.** De 20 a 30 tabelas publicadas, com fichas parecidas. Por sorteio, metade ganha uma linha clara de usos não recomendados. Dezesseis semanas.

**Dado.** Consumidores novos por tabela; perguntas recebidas pela dona; e, em entrevistas curtas com dez consumidores de cada grupo, que decisão tomaram. Duas pessoas, sem saber o grupo, classificam cada decisão em adequada ou não.

**Análise.** Diferença entre os grupos, com intervalo que respeite as tabelas como unidade. O plano é publicado antes.

**Ameaças.** Quem escreve o limite também passa a cuidar melhor da tabela. Consumidores leem fichas dos dois grupos. E um uso errado pode não ser confessado: pergunte pela decisão, e não pelo erro.

**Ética.** Se uma tabela sem a linha estiver sendo usada de um jeito perigoso, avise na hora e tire-a do estudo.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Situação |
|---|---|
| Com rótulo grátis e verdadeiro, só o pior fica calado | Demonstrado aqui; as hipóteses quase nunca valem |
| Um mês de 20 dias confunde azar com defeito | Calculado, supondo dias independentes |
| Uma janela de $w$ dias vê a fração $w/c$ de quem tem ciclo $c$ | Demonstrado aqui |
| Limites e versões antigas são o que menos se documenta | Medido em repositórios públicos [@yang2024; @rondina2023] |
| Rotular alimentos mudou um pouco quem compra e, em dois ingredientes, quem fabrica | Metanálise de 60 estudos [@shangguan2019] |
| Notas de higiene reduziram internações | Contestado [@ho2019; @jin2019] |
| Tratar dado como produto melhora as decisões | Não encontramos medida, nesta busca |

A última linha é a promessa da ideia inteira. Hasan, Finkel e Legner mostram uma ferramenta para desenhar produtos e o seu uso em uma grande empresa de software [@hasan2025], o que prova que se consegue usar, e não quanto se ganha.

**Até onde lemos.** Seis obras desta aula foram lidas só no resumo: Dranove e Jin, Jin e Leslie (duas), Ho e colegas, e os dois trabalhos do grupo de Legner sobre produtos de dados, de 2023 e 2025. O repositório da universidade delas não respondeu no dia da leitura. A definição de 2023 foi tirada do artigo de Blohm e colegas, em que Legner é coautora.

## Debates que continuam
::: debate O selo central tem lugar?
**Não**, na proposta original da malha: certificar conjuntos de dados em um centro deixa de ser relevante, porque cada área garante o que publica dentro de um padrão comum [@dehghani2020].

**Sim**, no arranjo britânico: quem produz não concede a si mesmo o selo mais alto, e perdê-lo é um sinal público [@osr2024blog].

**A posição desta aula.** Os dois falam de coisas diferentes com a mesma palavra. A **promessa** é da área. A **conferência** de alguns poucos produtos, aqueles em que o erro cai sobre quem não está na sala, precisa de gente de fora. Se a estrela cobre cem tabelas, ela já não confere nenhuma.
:::

::: debate "Produto" é uma boa palavra?
**A favor.** Trouxe para a sala o cliente, a promessa e o fim. **Contra.** Traz também a vontade de crescer, e um produto de dados saudável às vezes encolhe: menos colunas, menos cópias, menos gente com acesso. A pessoa descrita no dado não é cliente, e a palavra não tem lugar para ela, como mostra [aula:podados].

Use a palavra com quem precisa entender que há compromisso. Troque por "serviço" quando perceber que alguém está contando produtos publicados como se fossem vitórias.
:::

## Perguntas em aberto
::: aberto Quem usa lê a ficha?
**Por que está aberta.** Os estudos que lemos medem se a ficha **existe**, e não se muda uma decisão. **Como investigar.** Dar a mesma tarefa a dois grupos, com e sem a ficha, em uma tabela com um limite escondido, e contar quem escolhe errado. **Ameaça.** Em um estudo, as pessoas leem com mais atenção do que às 7h da manhã. **O que mudaria esta aula.** Se ninguém ler, o esforço deve ir para conferências que barram o uso errado, e não para textos.
:::

::: aberto Que promessa fazer a um programa que lê sozinho?
**Por que está aberta.** Um assistente automático consulta a tabela às 3h, não telefona e não estranha. O balanço de 2026 da Thoughtworks já fala em produtos pensados para pessoas e para agentes [@thoughtworks2026], sem dizer o que muda na promessa. **Como investigar.** Comparar os erros que chegam ao fim quando a falha é avisada por mensagem, por um campo no dado ou pela recusa em responder. **Ameaça.** Os programas mudam de versão durante o estudo. **Hipótese da aula.** Para eles, a recusa explícita vale mais do que qualquer aviso.
:::

::: aberto Quando perder o selo ajuda?
**Por que está aberta.** O caso britânico mostra a retirada como sinal, e não mede o que ela fez com quem usa. **Como investigar.** Seguir relatórios que citavam a estatística, antes e depois, e ver se trocaram de fonte, se acrescentaram ressalvas ou se seguiram iguais. **Ameaça.** O dado também piorou no mesmo período. **O que mudaria esta aula.** Se nada muda no uso, a etiqueta fala só com especialistas.
:::

## O que faria esta aula mudar de conselho
- Um experimento em que a ficha não alterasse nem quem a escreve nem quem a lê.
- Conferência automática tão boa que a promessa pudesse ser calculada, e não escrita.
- Evidência de que fichas afastam o consumidor legítimo mais do que afastam o uso errado.

## Para a segunda-feira
1. Qual tabela faria falta amanhã às 7h? Escreva só uma.
2. Ligue para o número de quem responde por ela. Atendeu?
3. Pergunte a quem usa: "qual foi a última vez que você decidiu algo com isto?".
4. Escreva a frase "não serve para". Se nada vier, pergunte a quem usa.
5. Ache a versão antiga que continua no ar. Sempre há uma.

## Para guardar
Produto de dados é uma promessa com nome, medida e fim. Escolha a régua antes de ver o resultado, e meça na porta de quem usa. Um mês julga a promessa; um trimestre começa a julgar o processo. O campo mais útil da ficha é o que ninguém quer escrever: para que isto **não** serve. E, quando a fonte que o sustenta ceder, seja você a tirar o próprio selo.
