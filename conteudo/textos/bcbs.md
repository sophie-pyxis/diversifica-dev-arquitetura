# ideia
## Onze princípios para bancos, três para quem os fiscaliza
O documento de 2013 tem quatorze princípios em quatro blocos. Conhecer os blocos evita o erro mais comum, que é tratar tudo como assunto de tecnologia.

| bloco | princípios | a quem fala |
|---|---|---|
| governança e infraestrutura | 1 governança; 2 arquitetura de dados | conselho e direção |
| capacidade de agregar | 3 exatidão e integridade; 4 completude; 5 tempestividade; 6 adaptabilidade | quem produz o dado |
| relatório de risco | 7 exatidão; 8 abrangência; 9 clareza e utilidade; 10 frequência; 11 distribuição | quem decide com o dado |
| supervisão | 12 revisão; 13 medidas corretivas; 14 cooperação entre países | supervisores |

Os dois primeiros são chamados de **precondições**: sem eles, os outros não se sustentam [@bcbs2392013, par. 26]. E os princípios 3 a 6 aparecem de novo, com outro nome, nos de 7 a 11. A exatidão existe duas vezes: no dado e no relatório. Um banco pode ter a base certa e um gráfico errado, e o contrário também.

A abertura do texto traz dois versos de T. S. Eliot que perguntam pela sabedoria perdida no conhecimento, e pelo conhecimento perdido na informação. É raro em documento de supervisor. Quem escreveu sabia que o problema não era falta de número.

## A pergunta de 2008 era "quanto temos com eles?"
Quando um grande banco quebra, todos os outros se fazem a mesma pergunta: quanto essa empresa nos deve, somando tudo, em todos os países? Em 2007 e 2008, muitos não souberam responder depressa. O Comitê abre o documento com essa constatação: a tecnologia e a arquitetura de dados não davam conta de juntar exposições no nível do grupo [@bcbs2392013, par. 1].

O retrato mais franco saiu dois anos antes, de um grupo de supervisores de dez países. Em 2010, já com projetos em andamento, algumas instituições ainda levavam **dias ou semanas** para somar as exposições com exatidão, e poucas conseguiam em um dia útil [@ssg2010, p. 10].

O mais útil naquele texto são as causas. Nenhuma é "falta de ferramenta":

- as áreas de negócio disputavam o mesmo dinheiro, e não havia acordo sobre a estratégia de longo prazo;
- o orçamento de infraestrutura era cortado para melhorar o resultado do ano;
- quem dirigia os projetos trocava de lugar no meio;
- cada fusão trazia mais um sistema, com os seus próprios nomes para as coisas [@ssg2010, p. 10].

O BCBS 239 nasceu dessa lista. Ele parece um documento sobre dados. É um documento sobre o que acontece com os dados quando ninguém no alto cuida deles.

## Cada palavra tem definição, e elas não se substituem
O anexo 1 define os termos, e vale ler devagar os cinco que mais se confundem.

::: definicao Os cinco termos que mais se confundem
**Exatidão**: o quanto o registro se aproxima do valor verdadeiro. **Completude**: o dado relevante está disponível para **todas** as partes do grupo. **Integridade**: o dado está livre de alteração e manipulação não autorizadas. **Tempestividade**: o dado agregado sai dentro do prazo que permite fazer o relatório na frequência combinada. **Conciliação**: comparar itens ou resultados e **explicar** as diferenças. São os sentidos do anexo 1, com as nossas palavras [@bcbs2392013, anexo 1].
:::

Aplique ao caso do Alameda. O leasing com 180 no lugar de 200 falha em exatidão. A financeira ausente falha em completude. Se alguém tivesse trocado 200 por 180 de propósito, a falha seria de integridade. Mesmo número, três responsáveis diferentes.

A ideia de separar "o que está é verdade" de "tudo o que é verdade está" vem de antes dos bancos. Amihai Motro propôs, em 1989, que a integridade de um banco de dados é a soma das duas: **validade**, que deixa de fora o falso, e **completude**, que garante o verdadeiro lá dentro [@motro1989]. Quase todas as regras que escrevemos em sistemas cuidam da primeira. "Valor não pode ser negativo" nunca vai avisar que falta uma empresa.

## Agregar não é somar
Para o documento, agregar é definir, reunir e processar dados de risco conforme o que o relatório pede. Inclui ordenar, juntar **e separar** [@bcbs2392013, par. 8]. A soma é só o caso mais comum, e tem três armadilhas que uma arquiteta precisa conhecer.

**Contar duas vezes.** O banco do Alameda garante um empréstimo que a financeira fez. Se cada empresa declarar a sua exposição ao cliente, o mesmo risco entra duas vezes. O total do grupo pede uma regra para o que uma empresa do grupo deve ou garante a outra, e essa regra é da contabilidade.

**Juntar o que não se junta.** Dez milhões emprestados, dez milhões em limite de cartão ainda não usado e dez milhões em um contrato que só paga se o câmbio subir não são trinta milhões de coisa nenhuma. O texto não exige uma medida única para todos os riscos. Exige que cada sistema diga **como** agregou, para que quem dirige saiba ler [@bcbs2392013, par. 42].

**Supor que tudo dá errado junto, ou nada.** Somar as perdas máximas de duas carteiras supõe que o pior dia das duas será o mesmo. Descontar demais supõe o contrário. A conta das perdas esperadas está em [aula:perdaesperada].

Quando alguém disser "o total é 880", há uma pergunta antes da conferência: **total de quê, somado por qual regra?**

## Princípio não é regra malfeita
Quem vem da engenharia lê "em tempo" e pergunta: quantas horas? O documento não diz, e é de propósito. O prazo depende da natureza e da volatilidade do risco, e cada banco define o seu [@bcbs2392013, princípio 5]. O mesmo vale para "material", "quando couber" e "em grande parte automatizado".

Julia Black, da London School of Economics, estudou esse estilo de regulação e mostrou que ele vive de paradoxos. O que mais se vê em bancos é o terceiro da lista dela: princípios dão liberdade para escolher como cumprir, mas a dúvida sobre o que o fiscal aceitará leva as empresas a copiar umas às outras e a agir como se houvesse regra detalhada [@black2008, p. 28]. Consultorias espalham o modelo. O setor inteiro acaba com a mesma planilha.

Há outro, o quinto, que explica muita coisa. Esse tipo de regulação depende dos controles internos do banco, e só fortalece os que **já** eram fortes [@black2008, p. 4 e 5]. Quem mais precisava do princípio é quem tem menos condição de traduzi-lo.

A sua tarefa nesta aula é o antídoto. Traduzir um princípio é escolher um significado, escrever a escolha e aceitar ser cobrada por ela. Um controle copiado não tem quem o defenda.

::: limite O que o princípio permite
Há uma válvula: trocas entre princípios são aceitas em situações excepcionais, como um pedido urgente sobre um risco novo, desde que não mudem de modo relevante a decisão e que quem decide **saiba** delas [@bcbs2392013, par. 22]. E há espaço para o julgamento de especialistas quando o dado falta, documentado e aberto a revisão [@bcbs2392013, par. 25]. Entregar 880 com a falta escrita cabe aqui. Entregar 880 calado, não.
:::

## Quem está obrigado, e por quem
O documento se dirige primeiro aos bancos de importância sistêmica global, com prazo de janeiro de 2016, e sugere com força que cada país o aplique também aos sistêmicos locais, três anos depois de serem designados [@bcbs2392013, pars. 13 a 15]. O Comitê não tem poder de lei. O próprio relatório de 2023 lembra que nem todas as jurisdições exigem o cumprimento, porque algumas não trouxeram os princípios para as suas regras [@bcbs2023, p. 1].

Na zona do euro, o BCE usa os princípios como referência de boas práticas e ancora a cobrança na lei bancária europeia. O guia de 2024 diz que não cria exigência nova, e descreve o que considera o mínimo [@ecb2024, p. 3 e 5].

No Brasil, procuramos na regra central de gestão de riscos, a Resolução CMN 4.557, de 2017, no texto do portal do Banco Central lido em 30 de dezembro de 2026. Ela não cita o BCBS 239. Pede várias coisas parecidas, com força de norma:

| o que a Resolução 4.557 pede | onde | parente no BCBS 239 |
|---|---|---|
| relatórios tempestivos à diretoria, ao comitê de riscos e ao conselho, com os valores **agregados** de exposição | art. 7º, X, a | 4, 5 e 8 |
| sistemas de informação que meçam e reportem, em condição **normal ou de estresse**, a dimensão, a composição e a qualidade das exposições | art. 7º, § 2º | 2, 3 e 6 |
| que o reporte **explicite as deficiências ou as limitações** das estimativas de risco e das premissas dos modelos | art. 7º, § 3º, III | 7 e 9 |
| sistemas capazes de **identificar e agregar, de forma contínua**, as exposições sujeitas a risco de concentração | art. 23, XVII | 4 |
| que conselho, comitê, diretor de riscos e diretoria **entendam as limitações** das informações dos relatórios | art. 51, II | 1 |

A coluna da direita é leitura desta aula, e não do regulador [@cmn4557]. Não procuramos em todas as normas brasileiras, e a resolução é alterada com frequência. Confirme a redação do dia com quem responde pela regulação na sua instituição. Como ler uma norma assim é assunto de [aula:norma].

## O que fica com as vizinhas
Conferir dois sistemas todos os dias, com amostras e tolerâncias: [aula:reconciliar]. Comparar dois números que respondem à mesma pergunta: [aula:conflitonumero]. Descobrir de onde veio um dado: [aula:catalogo]. Refazer um indicador publicado e explicar por que mudou: a aula seguinte, [aula:bcbsmodelo]. Dividir quem opera, questiona e avalia: [aula:tresLinhas]. Aqui a pergunta é: **como uma frase escrita em Basileia vira algo que falha, de forma visível, em uma terça-feira?**

# imagine
## A professora conta com a lista de outra pessoa
**Onde acerta.** A contagem só tem valor porque a lista vem de fora do ônibus. É o coração do princípio 4. E a professora tem um nome para procurar, o que transforma "faltam pessoas" em "falta o Caio".

**Onde engana.** Em uma escola, a lista da manhã vale para a tarde. Um grupo financeiro compra e vende empresas no meio do mês, e a lista envelhece enquanto o ônibus anda. Além disso, Caio ou está ou não está. Uma exposição pode estar **em parte**: chegaram 180 de 200, e a cadeira parece ocupada.

**O que esconde.** A pressa de quem quer ir embora. São seis da tarde, todos cansados, o motorista olhando o relógio. É nessa hora que alguém diz "acho que estão todos". O BCBS 239 foi escrito para essa hora. No dia calmo, qualquer lista serve.

E quem paga por esperar? Vinte e oito crianças que estão no ônibus. A professora que segura a saída por causa de uma tem razão, e precisa explicar a razão às outras.

# preveja
## Prevemos que dez anos são tempo de sobra
O documento saiu em janeiro de 2013, com prazo de três anos para os maiores bancos do mundo. Eles tinham dinheiro, gente, supervisores atentos e uma crise recente na memória. Quantos dos cerca de trinta cumpriam tudo em 2022?

Dois. E nenhum princípio, sozinho, era cumprido por todos [@bcbs2023, p. 1 e 3].

O caminho até lá é mais instrutivo do que o número final.

```svg alt="Barras: um banco cumpria todos os princípios em 2016, três em 2017, nenhum no fim de 2018 e dois em 2022. Uma linha tracejada lembra a previsão de mais 24 até o fim de 2018" legenda="Leia primeiro a previsão, no alto; a linha tracejada é um lembrete e não está em escala. As barras sobem e descem também porque os supervisores mudaram o quanto olhavam de perto."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Bancos que cumpriam tudo</text><path d="M24 196H380" stroke="#a9b7c6" stroke-width="2"/><rect x="40" y="165" width="52" height="31" rx="4" fill="#34d399"/><text x="66" y="157" font-size="22" text-anchor="middle" fill="#34d399" font-weight="700">1</text><text x="66" y="218" font-size="16" text-anchor="middle" fill="#e6edf3">2016</text><rect x="128" y="103" width="52" height="93" rx="4" fill="#34d399"/><text x="154" y="95" font-size="22" text-anchor="middle" fill="#34d399" font-weight="700">3</text><text x="154" y="218" font-size="16" text-anchor="middle" fill="#e6edf3">2017</text><text x="242" y="188" font-size="22" text-anchor="middle" fill="#fb8b8b" font-weight="700">0</text><text x="242" y="218" font-size="16" text-anchor="middle" fill="#e6edf3">2018</text><rect x="304" y="134" width="52" height="62" rx="4" fill="#34d399"/><text x="330" y="126" font-size="22" text-anchor="middle" fill="#34d399" font-weight="700">2</text><text x="330" y="218" font-size="16" text-anchor="middle" fill="#e6edf3">2022</text><path d="M24 60H380" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><text x="26" y="52" font-size="15" text-anchor="start" fill="#facc15">previsão para o fim de 2018: mais 24</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">Cerca de trinta bancos avaliados a cada vez.</text></svg>
```

No prazo, em janeiro de 2016, um banco cumpria tudo [@bcbs2017, p. 7]. Naquele relatório, os supervisores esperavam que **24** outros chegassem lá até o fim de 2018. No fim de 2017 eram três [@bcbs2018, p. 7]. No fim de 2018, nenhum [@bcbs2020, p. 1]. Os três deixaram de ser.

Isso não quer dizer que pioraram. O relatório de 2023 dá duas explicações que valem para qualquer programa seu: a régua ficou mais exigente, porque os supervisores passaram a olhar mais de perto, e a pandemia mostrou fraquezas que ninguém conhecia [@bcbs2023, p. 4]. O documento de 2018 acrescenta que cumprir é um estado que se perde com uma fusão, um produto novo ou um país novo.

**"Estamos em conformidade" é uma frase com data de validade.** Quando ouvir, pergunte: segundo quem, medido quando, e o que mudou na empresa depois?

## Prevemos que o relatório é tão bom quanto o dado
Na primeira autoavaliação, em 2013, trinta bancos deram nota a si mesmos. Oito se declararam plenamente em dia no princípio 8, a abrangência dos **relatórios**. No princípio 4, a completude dos **dados**, zero [@bcbs2013prog, p. 4].

Pense no que isso afirma. O relatório cobre todos os riscos do grupo. Os dados que o alimentam não cobrem todas as empresas do grupo. As duas frases, juntas, só se explicam se alguém completa o relatório à mão, ou se quem avalia o relatório olha a capa.

No ano seguinte, a mesma pesquisa mostrou notas **caindo**. No princípio 3, exatidão, cinco bancos subiram a nota e oito baixaram [@bcbs2015, p. 8 do PDF]. O Comitê leu parte disso como bom sinal: conheciam melhor o que se pedia. A distância entre o que os bancos dizem de si e o que os supervisores veem continua, e está contada em [aula:catalogo].

## Prevemos que o padrão da casa vale para o grupo
O banco principal costuma ter tudo: dono do dado, dicionário, painel. A direção olha para ele e estende a imagem ao grupo. O relatório de 2013 encontrou esse atalho no papel: em muitos casos, a autoavaliação olhava só o nível do grupo, sem descer a cada empresa ou unidade relevante. E algumas usavam a própria definição de "relevante" para justificar uma nota maior do que a merecida [@bcbs2013prog, p. 3].

A palavra técnica é **materialidade**. O documento a define pela decisão: só pode ficar de fora o que não mudaria o julgamento de quem decide, e isso vai além do tamanho [@bcbs2392013, par. 23]. Uma empresa com 2% dos ativos pode concentrar 60% dos empréstimos a um setor em crise. Pequena no balanço, enorme na pergunta que importa.

Teste rápido: peça a lista do que ficou de fora do relatório por ser "imaterial", com o motivo e o nome de quem decidiu. Se a lista não existir, a materialidade foi usada como borracha.

## Prevemos que o plano sabe quando termina
Volte aos 24 bancos. Quem errou não eram amadores: a previsão era dos supervisores, com o plano de cada banco na mão. O relatório de 2018 explica o erro com três frases que servem de lista para o seu próximo cronograma: o alvo se mexe; o esforço com sistemas antigos foi subestimado, e com ele a dependência entre projetos; e a exigência subiu no caminho [@bcbs2018, p. 7].

Repare no segundo item. Ninguém deixou de ver o próprio projeto. Deixou de ver que ele esperava por outros quatro. Se o seu plano de dados depende da troca do sistema da subsidiária, a data dele **é** a data da troca, e escrever outra coisa é um ato de fé.

## Prevemos que falta tecnologia
A causa apontada em 2023 está em outra parte: falta de prioridade, pouca responsabilidade assumida pelo conselho e pela direção, programas com pouco dinheiro e escopo pequeno [@bcbs2023, p. 1 e 6]. Em janeiro de 2026, o Comitê ouviu supervisores e bancos e listou o que ainda atrapalha: resistência à mudança, responsabilidade fragmentada e pouca atenção de quem dirige [@bcbsnl2026].

Isso não absolve a tecnologia. Sistemas antigos e muitos processos manuais aparecem em todos os relatórios. A ordem é que importa. **O dado é ruim onde ninguém com orçamento se incomoda com ele.** É uma leitura nossa, e os treze anos de relatórios combinam bem com ela.

# rodar
## Três problemas dentro de dois totais iguais
A manhã de Otávio e Marta começou com sorte: os totais não batiam. Veja o que teria acontecido em um dia de azar. O programa compara as duas listas empresa por empresa, e depois acrescenta à base de risco uma corretora de 120 que o grupo vendeu no ano passado e que ninguém tirou da carga.

```python rodar
contabil = {"banco": 700, "leasing": 200, "financeira": 100}
risco = {"banco": 700, "leasing": 180}


def conciliar(referencia, base):
    linhas = []
    for quem in sorted(set(referencia) | set(base)):
        a, b = referencia.get(quem), base.get(quem)
        if b is None:
            linhas.append((quem, "ausente na base", a))
        elif a is None:
            linhas.append((quem, "fora da lista", b))
        elif a != b:
            linhas.append((quem, "valor diferente", a - b))
    return linhas


for linha in conciliar(contabil, risco):
    print(linha)
print("a base com ela mesma:", conciliar(risco, risco))

risco["corretora"] = 120
print("totais:", sum(contabil.values()), sum(risco.values()))
for linha in conciliar(contabil, risco):
    print(linha)
```

Na segunda rodada, os totais são 1.000 e 1.000. A financeira continua ausente, o leasing continua com 20 a menos, e agora há uma empresa que não existe. Três erros, diferença zero.

```svg alt="Duas colunas da mesma altura. Contábil: banco 700, leasing 200, financeira 100. Risco: banco 700, leasing 180 e uma empresa desconhecida de 120" legenda="Compare as cores, e não as alturas. Três problemas cabem dentro de dois totais iguais."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Dois totais de 1.000</text><text x="69" y="56" font-size="15" text-anchor="middle" fill="#a9b7c6">contábil</text><rect x="14" y="70" width="110" height="150.5" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><text x="69" y="150.25" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">banco 700</text><rect x="14" y="220.5" width="110" height="43.0" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="69" y="247.0" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">leasing 200</text><rect x="14" y="263.5" width="110" height="21.5" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="69" y="279.25" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">financ. 100</text><text x="269" y="56" font-size="15" text-anchor="middle" fill="#a9b7c6">risco</text><rect x="214" y="70" width="110" height="150.5" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><text x="269" y="150.25" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">banco 700</text><rect x="214" y="220.5" width="110" height="38.7" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="269" y="244.85" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">leasing 180</text><rect x="214" y="259.2" width="110" height="25.8" fill="#f472b6" stroke="#0f1419" stroke-width="2"/><text x="269" y="277.09999999999997" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">? 120</text><text x="200" y="310" font-size="15" text-anchor="middle" fill="#f472b6">A rosa não está na lista de ninguém.</text></svg>
```

Existe um teorema sobre isso em [aula:reconciliar], com a conta de quantos desvios uma soma não enxerga. Para o BCBS 239, a consequência é uma pergunta: **em que nível a sua conciliação compara?** Se for no total do grupo, você tem um alarme que só toca quando os erros não se compensam. O princípio 4 dá a pista ao pedir o dado disponível por linha de negócio, empresa, tipo de ativo, setor e região [@bcbs2392013, princípio 4]. É nesses cortes que se confere.

A linha do meio da saída mostra o painel do Alameda por dentro. A base conferida com ela mesma devolve uma lista vazia. Não é azar. É inevitável.

::: teorema Nenhuma conferência de dentro encontra uma ausência
Seja $B$ o que chegou à base e $M$ o que deveria ter chegado, com $B \subseteq M$. Qualquer conferência que use só $B$ dá o mesmo resultado quando nada falta e quando falta qualquer coisa.
:::

::: demonstracao
A conferência é uma função $f(B)$. No mundo em que $M = B$, nada falta, e ela devolve $f(B)$. No mundo em que $M = B \cup \{x\}$, falta $x$, e ela recebe o mesmo $B$: devolve o mesmo $f(B)$. Como o resultado é igual nos dois mundos, ele não distingue um do outro.
:::

A prova é quase constrangedora de tão curta, e vale contra ferramentas caras. Contagem de linhas, percentual de campos preenchidos, faixa de valores: tudo isso é $f(B)$. Para ver uma ausência é preciso trazer informação **de fora**, que pode ser uma lista, o dia anterior ou um total declarado por quem enviou.

## Quem declara o que está completo
Trazer uma lista de fora empurra a pergunta: quem garante a lista? Simon Razniewski e Werner Nutt trataram disso a partir de um problema concreto na província de Bolzano, na Itália. Cada escola cuida dos próprios dados, e a base da província vive incompleta. De tempos em tempos, a partir dos relatórios de estatística, a administração decide que turmas abrem e que professores vão para onde. A área de tecnologia queria saber que partes precisavam estar completas para aquele relatório sair certo [@razniewski2011, p. 749].

A resposta deles é usar **declarações de completude**: alguém afirma "as matrículas do ensino fundamental da escola tal estão completas". A partir daí, um procedimento diz quais consultas podem ser confiadas.

Isso muda a conversa com as subsidiárias. Em vez de exigir "dados completos", o que ninguém consegue prometer, o Alameda pede a cada empresa uma frase assinada por dia: "os contratos fechados até as 18h de ontem estão todos aí". A frase pode ser falsa. Mas tem hora, alcance e nome. E o relatório da diretoria só usa a parte coberta por alguma frase.

## Quantas empresas nenhuma das duas listas conhece?
Suponha que Jussara cruze duas listas de contratos de garantia, a do jurídico e a da operação. Uma tem 80, a outra tem 60, e 48 aparecem nas duas. Juntas, conhecem 92. Será que faltam contratos nas duas?

Biólogos resolvem um problema irmão quando contam peixes de um lago. Marcam alguns, soltam, pescam de novo e olham quantos voltam marcados.

::: teorema A estimativa pelas duas listas
Se as listas encontram os contratos de forma independente, e todos têm a mesma chance de aparecer em cada uma, o total se estima por $\hat N = \dfrac{a\,b}{m}$, em que $a$ e $b$ são os tamanhos das listas e $m$ é o número em comum.
:::

::: demonstracao
Sob independência, a parcela da lista $b$ que também está em $a$ deve ser próxima da parcela de **todos** os contratos que estão em $a$. Isto é, $m/b \approx a/N$. Isolando $N$, sai $ab/m$.
:::

```python rodar
def estimar(na_a, na_b, nas_duas):
    vistas = na_a + na_b - nas_duas
    total = na_a * na_b / nas_duas
    return vistas, total


for nome, a, b, ab in [
    ("independentes", 80, 60, 48),
    ("copiam uma da outra", 80, 60, 58),
    ("fogem uma da outra", 80, 60, 42),
]:
    vistas, total = estimar(a, b, ab)
    print(f"{nome}: vistas {vistas}, estimadas {total:.0f}, faltariam {total - vistas:.0f}")
```

Com 48 em comum, a conta dá 100: faltariam 8 que ninguém viu. Repare nas outras linhas, porque nelas mora o perigo. Se uma lista foi **copiada** da outra, a sobreposição sobe, e a conta diz que não falta quase nada. É o pior engano possível: as listas concordam porque têm a mesma cegueira.

A saúde pública usa o método há décadas, e também tropeça nele. Um estudo sobre tuberculose na Inglaterra cruzou três fontes de 1999 a 2002. O cruzamento melhorou o dado. Mas a completude estimada pelo modelo ficou muito distante do que se esperava por outros caminhos, e os próprios autores puseram a validade do método em dúvida [@vanhest2008].

**Use como lanterna, e não como balança.** Um número grande de "faltantes" manda procurar. Um número perto de zero não autoriza parar.

## Quanto tempo procurar antes de entregar
A decisão das 17h tem uma forma simples por trás. Investigar reduz o que não se explica. Esperar custa para quem precisa decidir.

Chame de $E_0$ o valor sem explicação agora, suponha que ele caia pela metade a cada $m$ horas de trabalho e que cada hora de atraso custe $c$, na mesma moeda. O custo de parar em $h$ horas é $C(h) = c\,h + E_0\,2^{-h/m}$.

::: teorema A hora de entregar
O melhor momento é $h^* = \dfrac{m}{\ln 2}\,\ln\!\left(\dfrac{E_0 \ln 2}{m\,c}\right)$ quando a fração é maior que 1. Senão, entregue já.
:::

::: demonstracao
$C'(h) = c - \frac{E_0 \ln 2}{m}\,2^{-h/m}$, que cresce com $h$. Logo há no máximo um mínimo. Igualando a zero, $2^{h/m} = \frac{E_0 \ln 2}{m\,c}$, e o logaritmo dá o enunciado. Se a fração não passa de 1, a derivada já começa positiva ou nula, e esperar só encarece.
:::

```python rodar
from math import exp


def perda(horas, por_hora=1.0, erro0=40.0, meia=3.0):
    sobra = erro0 * exp(-0.693 * horas / meia)
    return por_hora * horas + sobra


for nome, preco in [("dia comum", 1), ("semana tensa", 4), ("crise", 12)]:
    melhor = min(range(0, 49), key=lambda h: perda(h, preco))
    resto = perda(melhor, 0)
    print(f"{nome:12} parar em {melhor:2} h, com {resto:4.1f} milhões ainda sem explicação")
```

Os números são inventados: 40 milhões sem explicação, metade a cada três horas. No dia comum, vale trabalhar dez horas e entregar com 4 em aberto. Na crise, com a hora doze vezes mais cara, a resposta é entregar **na hora**, com 40 em aberto e escritos na primeira página.

O modelo diz com álgebra o que o princípio 5 diz em prosa: o prazo certo depende da volatilidade do risco e da situação. E ele põe à mostra o que costuma ficar escondido. Quem segura o relatório está dizendo, sem dizer, que a hora da diretoria é barata. Quem o solta está dizendo que o erro é pequeno. Peça às duas pessoas que ponham número no próprio silêncio.

## O ensaio de quinta-feira
O Comitê recomenda aos supervisores exercícios de emergência, e alguns bancos contaram que eles ajudam a achar o equilíbrio entre prazo, exatidão e abrangência [@bcbs2023, p. 10]. Jussara convence o Alameda a fazer um. A pergunta, dada às 9h em um envelope: **"quanto temos com a Construtora Itaguará, em todas as empresas do grupo?"**. O limite é de quatro horas.

**9h12.** O banco responde: 41 milhões. Otávio sorri.

**9h40.** O leasing responde: nada. Célio estranha, porque lembra de guindastes.

**10h30.** Alguém percebe que no leasing o cliente é "Itaguará Eng. e Constr. Ltda.", com outro número de cadastro. São 13 milhões.

**11h15.** Da financeira, silêncio. O telefone toca na mesa de Adélia. Ela faz, sozinha, há seis anos, a planilha que sobe para o grupo. Está de férias até segunda.

**12h20.** Uma colega acha o arquivo, com o nome "definitivo_2". Há uma linha com a construtora e uma cor amarela que ninguém sabe o que significa.

**13h.** O relatório sai com 54 milhões, a frase "financeira: 6 milhões prováveis, não confirmados", e quatro nomes no rodapé.

Na conversa de encerramento, Raul, que dirige o programa de dados, diz que foi um fracasso. Marta discorda: "a gente soube hoje de três coisas que o painel não mostrava". O nome do cliente muda entre empresas. Uma pessoa é o sistema da financeira. E uma cor de célula carrega uma informação de risco.

Ninguém ali fala de Adélia como problema, e isso foi combinado antes. Quando ela volta, Jussara vai até a sala dela com um café e uma pergunta: "o que o amarelo quer dizer?". Queria dizer que a garantia estava em discussão na Justiça. Era a informação mais importante da planilha, e nunca tinha saído dela porque **ninguém tinha perguntado**.

O ensaio custou uma manhã de nove pessoas. Mostrou os princípios 2, 3, 4, 5 e 6 falhando, cada um em um lugar com endereço. Nenhum documento de cem páginas faria isso até o almoço.

# linhas
## Doze parágrafos viram doze perguntas de terça-feira
Traduzir é escolher. A tabela abaixo é a escolha desta aula para os parágrafos que mais dão trabalho. A segunda coluna diz o que o texto pede, resumido por nós. As outras são tradução.

| par. | o texto pede | a pergunta que testa | a prova que fica |
|---|---|---|---|
| 22 | trocas entre princípios, conhecidas por quem decide | o conselho sabe o que trocamos por rapidez? | a frase na primeira página, com data |
| 23 | excluir só o que não muda a decisão | quem disse que isto não muda, e com que conta? | a conta e o nome |
| 27 | níveis de serviço para dado de risco, próprio ou contratado | o que acontece se a carga atrasar três horas? | o acordo e os atrasos do trimestre |
| 29 | considerar o dado em aquisições e produtos novos | o último produto lançado chegou à base de risco em que dia? | a data do lançamento e a da primeira linha |
| 33 | identificadores únicos para empresas, clientes e contas | quantos nomes tem o nosso maior cliente? | a lista dos nomes |
| 34 | dono do dado no negócio e na tecnologia | quem atende se este campo estiver errado às 18h? | o nome, e a última vez que atendeu |
| 36 | conciliar com as fontes, inclusive a contábil quando couber | qual foi a maior diferença do mês, e por quê? | o registro com causa e dono |
| 39 | documentar os processos, com os contornos manuais | quantos passos dependem de alguém digitar? | a contagem, mês a mês |
| 43 | medir e acompanhar a completude | contra qual lista, e quem a mantém? | a lista e a data dela |
| 47 e 70 | prazos para dia normal e crise, testados | quando foi o último ensaio, e quanto demorou? | o relógio do ensaio |
| 53 | inventário das regras de validação | alguma regra falhou este ano? | a falha e o que se fez |
| 69 | confirmar com quem recebe se o relatório serve | que página ninguém lê? | a página que saiu |

Repare na terceira coluna. Nenhuma pergunta aceita "sim" como resposta. "Vocês têm dono do dado?" sempre rende um sim. "Quem atende às 18h?" rende um nome ou um silêncio.

## A ficha de um controle, preenchida
Um controle sem ficha vira costume, e costume muda de lugar com as pessoas. Esta é a ficha que o Alameda escreveu para a financeira.

| campo | conteúdo |
|---|---|
| princípio | 4, completude |
| frase traduzida | toda empresa que está na lista da contabilidade tem linha na base de risco, todo dia útil |
| fonte de fora | lista de empresas do grupo, mantida pela contabilidade; muda por ato societário |
| quando roda | às 7h, antes do cálculo |
| o que falha | empresa ausente; empresa fora da lista; lista com mais de 30 dias sem confirmação |
| quem recebe | a área de cargas; se não resolver até as 11h, Jussara; até as 15h, a diretora de risco |
| o que o relatório faz | sai com a ausência escrita, em valor do dia anterior |
| prova | resultado diário guardado, com quem tratou |
| teste do controle | uma ausência plantada por trimestre, combinada com a diretora de risco |
| preço | 20 minutos por dia de uma pessoa, e um relatório atrasado a cada tanto |
| quem pode desligar | só a diretora de risco, por escrito, com data de volta |

Três linhas costumam ser esquecidas. **A lista também vence**: um controle completo contra uma lista de março não vê a empresa comprada em maio. **O controle é testado**: o que nunca falhou pode estar quebrado, e a única forma de saber é provocá-lo. **Alguém pode desligá-lo**: em uma noite ruim, alguém vai querer. Melhor que haja um caminho do que um atalho.

## O que um supervisor europeu escreveu com número
Os princípios evitam números. O guia do BCE, de maio de 2024, deu alguns, a partir do que os inspetores encontraram.

- **Prazo.** Um relatório mensal ou trimestral que leve mais de **20 dias úteis** para ficar pronto não permite reagir a tempo, em situação normal [@ecb2024, p. 12 e 13]. O mesmo guia conta que em muitos casos o relatório mensal levava 40 dias úteis ou mais [@ecb2024, p. 2, nota 7]. Faça a conta: o de janeiro chegava em março.
- **Alcance.** Relatórios internos, contábeis e de supervisão; os modelos principais; e os indicadores de apetite por risco, com os **elementos de dado críticos** por baixo deles [@ecb2024, p. 8].
- **Linhagem.** Completa e atualizada, no nível de atributo, para os indicadores do escopo [@ecb2024, p. 10 e 11].
- **Registro de problemas.** Gravidade, causa raiz, impacto em número, responsável, prazo e data do conserto com evidência [@ecb2024, p. 11].
- **Trabalho manual.** Enquanto existir, com quatro olhos, documentação e trilha das mudanças [@ecb2024, p. 12].
- **Gente.** Um ou dois membros da direção respondem pela implantação, sem tirar a responsabilidade do conjunto [@ecb2024, p. 6].

Os números valem para os bancos que o BCE supervisiona. Fora dali, servem como régua emprestada. Diga que é emprestada.

## Uma base só, ou várias que se conferem?
O caso recusou "trocar todos os sistemas por uma base única". O documento dá apoio a essa recusa em uma nota de rodapé que muita proposta comercial esquece de citar: não é preciso ter um modelo de dados só; havendo vários, é preciso ter conciliação automatizada e robusta entre eles [@bcbs2392013, nota 16]. Ao mesmo tempo, pede que o banco **busque** uma fonte autorizada única para cada tipo de risco [@bcbs2392013, par. 36]. As duas frases convivem: uma fonte por assunto, e não uma fonte para tudo.

A conta mostra onde fica a fronteira. Se cinco sistemas precisam bater entre si, dois a dois, são $5 \times 4 / 2 = 10$ conferências. Se todos batem com uma referência no centro, são 5. Com doze sistemas, 66 contra 12. A referência central ganha depressa em **número de conferências**.

E o que ela custa? Todo mundo passa a depender dela. Um erro na referência passa por todas as doze conferências como se fosse verdade, porque todas comparam com ela. É a cegueira comum de [aula:tresLinhas], agora em forma de banco de dados. Por isso, mesmo com a referência no centro, guarde duas ou três conferências diretas entre pares que importam. No Alameda, contabilidade contra banco.

Em qualquer dos desenhos, a peça que decide é a mais humilde: o **identificador**. Se a Itaguará tem três nomes, nenhuma arquitetura soma. A tabela que diz "estes três são o mesmo cliente" é o produto de dados mais valioso do grupo, e costuma ser mantida por alguém que ninguém lembra de convidar.

## O registro de diferenças, com sete colunas
O Alameda fechou a manhã do caso com duas linhas. Aqui estão elas, no formato que passou a usar.

| nº | onde | valor | causa | dono | até quando | como saberemos que acabou |
|---|---|---|---|---|---|---|
| 31 | financeira | 100 | carga não rodou; a falha só avisa quem está de plantão | área de cargas | hoje, 11h | linha presente por 5 dias úteis |
| 32 | leasing | 20 | contrato fechado às 18h40; a carga lê até as 18h | Célio | dia 30 | nenhum contrato após o corte no mês |

A última coluna separa consertar de prometer. Na linha 32, "corrigir o contrato" levaria dez minutos e faria os 20 sumirem hoje. O problema voltaria na próxima assinatura depois das 18h. A causa é o horário de corte, e o conserto é uma conversa entre o leasing e a área de cargas.

Conte uma vez por trimestre quantas linhas têm a mesma causa. Se a palavra "corte" aparecer onze vezes, você não tem onze problemas.

## Cinco perguntas para quem vende a solução
Muita gente oferece "BCBS 239 pronto". Nenhuma ferramenta cumpre um princípio, porque os dois primeiros são sobre pessoas e responsabilidade. Algumas ajudam muito. Estas perguntas separam uma coisa da outra:

1. **"De onde vem a lista do que deveria estar aqui?"** Se a ferramenta só olha o que chegou, ela é uma $f(B)$, e o teorema de "Veja acontecer" vale para ela.
2. **"Mostre uma falha que ela achou, e quanto tempo levou para alguém tratar."** Achar é a metade barata.
3. **"O que acontece com o passo manual que fica fora dela?"** Peça que apareça no mapa, mesmo desligado.
4. **"Quem, na nossa casa, vai manter as regras daqui a dois anos?"** O nome precisa ser de alguém que você conhece.
5. **"Podemos fazer um ensaio com ela antes de assinar?"** Uma manhã, uma pergunta em envelope, os nossos dados.

## Comece pela decisão, e desça até o dado
A tentação é começar inventariando campos. Milhares deles. O documento sugere outra ponta: quem recebe o relatório **define o que precisa** e avisa quando ele não serve [@bcbs2392013, pars. 64 e 65].

1. **Escolha uma decisão** que o conselho toma com dado de risco. No Alameda: o limite de crédito por grupo econômico.
2. **Escreva o que mudaria a decisão.** Um erro de 5 em 1.000 não muda. A ausência de uma empresa inteira muda.
3. **Ache o indicador** e os poucos campos que o sustentam. Costumam ser menos de dez.
4. **Para cada campo, uma frase de controle** e uma fonte de fora.
5. **Ensaie com cronômetro.**
6. **Só então** passe à decisão seguinte.

O caminho parece lento. Compare com a alternativa: dezoito meses de dicionário, quatro mil termos, e o conselho ainda sem saber se a financeira entrou na conta.

# quebre
## Quatrocentos milhões, e depois mais setenta e cinco
Em outubro de 2020, o regulador americano dos bancos nacionais aplicou ao Citibank uma multa de 400 milhões de dólares por falhas em governança de dados, gestão de riscos e controles internos. O texto cita, com essas palavras, a agregação de dados de risco e o reporte ao regulador [@occ2020, p. 1 a 4]. O banco assinou sem admitir nem negar os fatos, como é costume nesses acordos.

Dois achados daquele documento interessam mais que o valor.

- **O relatório ao conselho sobre a própria qualidade do dado era insuficiente**, e isso atrapalhava a fiscalização que o conselho deveria fazer [@occ2020, p. 3 e 4]. O conselho não sabia o quanto não sabia.
- **Os programas de remuneração não incentivavam uma gestão de riscos eficaz** [@occ2020, p. 3]. Está na lista de achados, ao lado da tecnologia.

Em julho de 2024, nova multa, de 75 milhões. O regulador registrou que o banco tinha tomado providências e continuava a tomar, e que o avanço não era suficiente nem sustentável. Acrescentou que faltavam processos para acompanhar o **efeito** dos problemas de dados sobre o que era enviado aos reguladores [@occ2024, p. 2 e 3]. Na mesma data, uma emenda acrescentou exigências à ordem de 2020. Em dezembro de 2025, essa emenda foi encerrada [@occ2025]. O documento de encerramento trata da emenda, e não da ordem original.

O que levar para uma empresa que não é banco? Quatro anos de trabalho de verdade podem não aparecer, se ninguém souber dizer **que número ficou melhor por causa deles**. Peça ao seu programa de dados uma frase por trimestre: "antes a gente errava X; agora erra Y". Se só houver frases sobre entregas, o programa está medindo a si mesmo.

::: limite O que estes documentos são
São textos do regulador, em acordo com o banco. Não trazem a versão do banco nem os detalhes técnicos. Não dizem que um cliente perdeu dinheiro por causa disso. E um banco multado não é, por isso, pior do que um que ninguém examinou.
:::

## A condição que se perdeu entre duas áreas
Em março de 2013, uma comissão do Senado americano ouviu gestores do JPMorgan sobre as perdas de uma carteira de derivativos no ano anterior. Um trecho do depoimento parece escrito para esta aula.

O banco tinha um modelo novo para medir o risco daquela carteira. A área que revisa modelos o aprovou com uma condição: **automatizar a entrada dos dados**. Isso não aconteceu. O próprio autor do modelo digitava os dados à noite, em planilhas que tinham erros de fórmula. Na audiência, o senador perguntou à executiva que chefiava a unidade se sabia da condição. Ela respondeu que na época não sabia, e que uma exigência dessas teria ido para a área de riscos [@psi2013].

Ninguém ignorou o controle. Ele foi feito, por gente competente, e produziu a frase certa. A frase caiu entre duas áreas. Cada uma podia dizer, com sinceridade, que era da outra.

**Aprovação com condição é uma dívida com data.** No Alameda, ela entra no registro de diferenças, com dono e prazo, e o modelo perde a validade no dia em que o prazo vence. É a diferença entre "aprovado, desde que" e "aprovado até".

## O número fica menos confiável quando mais se precisa dele
Taylor Begley, Amiyatosh Purnanandam e Kuncheng Zheng examinaram 497 trimestres de grandes bancos dos Estados Unidos, da Europa e do Canadá, entre 2002 e 2013. Cada banco declara quanto pode perder em um dia ruim. Depois se conta quantas vezes a perda passou do declarado.

Quando o capital próprio de um banco caía, as surpresas do trimestre seguinte aumentavam: um desvio padrão a menos de capital vinha com 1,17 surpresa a mais, para uma média de 0,54 [@begley2017, p. 3 e 4]. A subestimação era mais frequente em períodos de risco sistêmico alto. As autorias resumem com uma frase dura: as medidas que os bancos informam são menos informativas justamente quando mais importam [@begley2017, resumo].

Eles atribuem isso ao incentivo de poupar capital, e usam uma descontinuidade das regras para sustentar a causa. É sobre modelos de mercado, e não sobre a soma de créditos do Alameda. O alerta vale para os dois. O dia do aperto muda o dado **e** muda quem o produz. Um controle que depende da boa vontade de quem será julgado pelo resultado enfraquece na mesma hora em que o resultado piora.

O outro lado da cerca também importa. Anna Costello, João Granja e Joseph Weber mostraram que bancos americanos sob supervisores mais rigorosos corrigem com mais frequência relatórios já entregues, sobretudo antes de recessões [@costello2019]. Correção é feia, e pode ser sinal de que alguém olhou.

## O programa que vira o próprio fim
Patricia Bromley e Walter Powell separam dois descolamentos. O primeiro é antigo: a regra diz uma coisa e a prática faz outra. O segundo é mais comum hoje, e mais difícil de ver: a prática **segue** a regra, e ninguém sabe se ela leva ao resultado. As consequências que eles listam descrevem muitos programas de dados. A estrutura interna fica cada vez mais complexa, a organização vive em reforma permanente, e recursos se afastam do objetivo central [@bromley2012].

Os sinais, no nosso assunto: o dicionário cresce e ninguém o consulta; a linhagem está "87% completa" e ninguém diz de quê; há um comitê para acompanhar o comitê. Tudo isso é cumprimento. Nada disso responde quanto o grupo tem com a Itaguará.

O teste é aquele envelope das 9h. Um ensaio de meio dia por semestre mede o fim. O resto mede o meio.

## Verde, verde, verde
Faltam seis dias para a reunião do conselho. Raul, que dirige o programa de dados há dois anos, manda a versão final da página dele. Dois anos de orçamento, onze princípios, onze luzes verdes. No princípio 4, ao lado do verde: "completo".

```svg alt="Três degraus subindo: a financeira, digitado à mão, vermelho; o programa, com plano, amarelo; o conselho, completo, verde" legenda="Suba os degraus pela esquerda. Ninguém mentiu em nenhum deles. Cada um arredondou um pouco."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">A cor mudou enquanto subia</text><rect x="8" y="168" width="122" height="70" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="69" y="197" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">a financeira</text><text x="69" y="221" font-size="15" text-anchor="middle" fill="#fb8b8b">digitado à mão</text><rect x="139" y="112" width="122" height="70" rx="10" fill="#3a3214" stroke="#facc15" stroke-width="2.5"/><text x="200" y="141" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">o programa</text><text x="200" y="165" font-size="15" text-anchor="middle" fill="#facc15">“com plano”</text><rect x="270" y="56" width="122" height="70" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="331" y="85" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">o conselho</text><text x="331" y="109" font-size="15" text-anchor="middle" fill="#34d399">“completo”</text><text x="200" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">O mesmo fato, no mesmo dia.</text></svg>
```

Jussara lê e para na luz do princípio 4. Ela esteve na manhã do ensaio. A financeira continua mandando a planilha de Adélia. Chega todo dia, o que é novo. É digitada por uma pessoa, o que não é.

Raul não está mentindo. A palavra dele quer dizer "todas as empresas aparecem na base". É verdade desde novembro. Ele tem três outras coisas na cabeça. O diretor financeiro disse, em outubro, que não haveria uma terceira renovação. Oito pessoas do time dele têm contrato até março. E, no ano passado, um amarelo honesto de outra área virou quarenta minutos de perguntas e um corte de verba.

Marta, da contabilidade, já escolheu um lado. Ela quer que a luz fique vermelha, porque há meses pede que a base contábil seja a oficial, e uma derrota de Raul ajudaria. Diz isso a Jussara no corredor, com mais franqueza do que devia: "você viu com os próprios olhos. Só fala".

Repare no lugar em que Jussara está. Ela responde pela arquitetura do grupo inteiro. Precisa de Raul para arrumar a financeira. Precisa de Marta para manter a lista de empresas. Os dois a querem como testemunha.

Antes de procurar qualquer um dos dois, ela reescreve a própria frase até caber em algo que os dois possam conferir: "a financeira chega todo dia; o valor é digitado por uma pessoa; no ensaio, levou mais de quatro horas". Não há adjetivo nela.

Depois vai à sala de Raul, na segunda-feira, com a porta fechada.

"A sua luz está certa para o que ela diz. O que me preocupa é o que o conselho vai entender. Eles vão ouvir que podem confiar no total em uma crise. Hoje não podem: a financeira depende de uma pessoa."

"Se eu puser amarelo, em março não tem mais programa. Aí a financeira fica assim para sempre. É isso que você quer?"

É uma boa pergunta, e ela não tem resposta pronta. Existem dois caminhos honestos, e os dois custam.

**Trocar a cor.** Amarelo no princípio 4, com uma linha: "a financeira chega todos os dias, digitada por uma pessoa; automatizar custa quatro meses". Raul fica exposto. Pode perder a verba, e com ela o único time capaz de fazer o conserto.

**Manter a cor e trocar a legenda.** Verde quer dizer "todas as empresas presentes", escrito embaixo, com a nota da financeira na mesma página. É verdade, e protege Raul. Se o conselho não ler a legenda, e conselhos leem cores, Jussara terá assinado um mal-entendido.

Ela propõe uma terceira coisa, que só existe porque foi conversar antes: **dividir a luz em duas**. "Chega" fica verde, e o mérito é dele. "Aguenta uma crise" fica amarelo, com o ensaio de quinta-feira como prova e o pedido dos quatro meses ao lado. O amarelo deixa de ser uma nota baixa e vira a justificativa da renovação.

Raul pensa até quarta. Aceita, e pede para ser ele a apresentar o ensaio. Jussara concorda na hora. Marta fica desapontada, e Jussara vai falar com ela também: "a discussão sobre a base oficial é boa e merece uma pauta própria. Nesta, eu só levo o que vi".

O conselho renovou por seis meses, e não por doze. Ninguém ganhou tudo.

A pesquisa ajuda a entender por que a cena é tão comum. Frances Milliken, Elizabeth Morrison e Patricia Hewlin entrevistaram quarenta pessoas: a maioria já tinha calado diante de quem chefia sobre algo que a preocupava. O motivo mais citado foi o medo de ser vista de modo negativo e estragar relações [@milliken2003]. Do lado dos bancos, os supervisores notaram que muitos se julgavam mais avançados do que eram, e alguns se declaravam em dia enquanto corrigiam problemas graves havia anos. A explicação que o Comitê dá é generosa: eles entendiam os princípios de modo **estreito** [@bcbs2023, p. 6]. Como Raul.

::: exercicio Duas frases para o corredor
Marta insiste: "Se você não disser ao conselho que é vermelho, digo eu, e conto que você sabia". Escreva a resposta de Jussara em até quatro frases. Depois diga o que ela deve fazer nas duas horas seguintes.
:::
::: solucao
Uma resposta possível: "O que eu sei está escrito na página, com o meu nome, e o conselho vai ler. Se faltar um fato, me diga qual, e eu incluo hoje. Se for a discussão sobre a base oficial, eu apoio que ela tenha hora própria, e você apresenta. Prefiro que você ouça de mim: não vou usar a financeira para decidir isso."

Nas duas horas seguintes: avisar Raul de que a conversa existiu, sem contar o tom; conferir se a página tem mesmo o fato que Marta cita; e, se tiver havido ameaça de verdade, contar a quem chefia Jussara, com as palavras exatas, e não com a interpretação.

**Correção, de 0 a 5.** Não esconde nada que o conselho precise saber (2). Convida a corrigir com fato (1). Separa os dois assuntos (1). Não diminui Marta, que tem razão sobre a base oficial em parte dos casos (1). Resposta que prometa silêncio, para um lado ou para outro, vale zero no primeiro item.
:::

**Quem é principal** percebe que o conflito estava na palavra "completo", e que uma luz só não cabia em dois significados. O trabalho de arquitetura naquela semana foi uma legenda. **Quem está no conselho** deveria perceber algo sobre si. No ano anterior, o conselho castigou um amarelo com quarenta minutos de perguntas e um corte. Ensinou à empresa inteira que cor usar. Se quiser saber a verdade sobre os dados, comece agradecendo, em ata, a próxima luz amarela.

## Por que a financeira nunca pediu para melhorar
Durante seis anos, a financeira soube que a carga era frágil. Por que não consertou? A resposta rápida é descaso. A conta diz outra coisa.

Automatizar custa 12 de esforço, em uma unidade qualquer. Para a própria financeira, o ganho é 5: Adélia tira férias tranquila. Para o grupo, o ganho é 60: a diretoria decide certo em uma crise. Somando, vale muito a pena. Só que quem decide gastar é a financeira, que compara 12 com 5. Ela não faz, e do ponto de vista dela está certa.

É o mesmo desencontro que os supervisores viram em 2010, quando notaram áreas disputando o mesmo dinheiro e projetos de infraestrutura cortados em nome do resultado do ano [@ssg2010, p. 10]. E explica por que o regulador americano pôs a remuneração na lista de achados.

Três consertos mudam a conta, e cada um tem um defeito:

- **O grupo paga.** A financeira compara zero com 5, e faz. O defeito: ela pede tudo o que sempre quis, e chama de dado de risco.
- **O grupo manda.** Faz-se por ordem. O defeito: sem dinheiro novo, algo some, e ninguém avisa o quê.
- **O grupo mede e mostra.** A meta de quem dirige a financeira inclui a carga completa. O defeito está em [aula:goodhart]: a carga chega completa, com valores repetidos da véspera.

Jussara costuma propor o primeiro com um limite: o grupo paga a **primeira** automatização, a financeira paga a manutenção, e as duas assinam. Antes de chamar uma área de resistente, faça a conta do lugar dela.

## Quem paga pela soma perfeita
- **A empresa pequena do grupo.** O padrão é desenhado para o banco e chega à financeira com doze pessoas. O princípio de proporcionalidade existe e vale invocá-lo [@bcbs2392013, par. 13].
- **Quem fecha o mês.** Cada conferência nova cai nas mesmas mãos, na mesma semana. Some as horas antes de aprovar o décimo controle.
- **Quem digita.** Adélia manteve o grupo informado por seis anos e aparece no relatório como "contorno manual". Quando o trabalho dela for automatizado, combine antes o que ela passa a fazer. E dê crédito pelo amarelo.
- **O orçamento de todo o resto.** Uma estimativa de consultoria, citada por Joerg Orgeldinger, fala em cerca de 230 milhões de dólares para um banco global médio e 75 milhões para um sistêmico local [@orgeldinger2018, resumo]. A origem é de quem vende o serviço. Tome como ordem de grandeza.

E compensa? Não encontramos um estudo que meça o efeito do BCBS 239 sobre perdas. Existe um indício vizinho. Nicola Pierri e Yannick Timmer acharam que bancos americanos com mais tecnologia antes da crise de 2008 tiveram menos empréstimos em atraso durante ela: um desvio padrão a mais de adoção veio com 10% menos, em relação à média [@pierri2022, p. 2]. Eles medem computadores por pessoa, e atribuem o ganho à seleção melhor de quem recebe crédito, e não ao relatório de risco. É bom sinal, sobre outra coisa.

## Quando não usar o BCBS 239 como régua
**Você não é um grupo financeiro.** As ideias servem: lista de fora, ensaio, limite declarado. A sigla, não. Em uma rede de clínicas, ela só acrescenta medo.

**A decisão não depende de soma.** Se cada loja decide sozinha, agregar em quatro horas resolve um problema que ninguém tem.

**O dado da origem está errado.** Agregar depressa um cadastro ruim entrega o erro mais cedo. Comece pela origem.

**Existe exigência específica.** Quando o seu supervisor disser como fazer, vale o que ele disse, e não a tradução desta aula.

# agora
## Uma hora na segunda-feira
1. **Escolha um número** que alguém acima de você usa para decidir.
2. **Pergunte contra qual lista ele é conferido.** Se a resposta for o próprio sistema, pare aqui: este é o seu achado.
3. **Compare por partes,** e não pelo total. Use a divisão em que os donos são diferentes.
4. **Procure o passo digitado.** Pergunte "quem faz isto quando você está de férias?".
5. **Escreva uma ficha de controle,** só uma, com o teste e o preço.
6. **Marque um ensaio** de duas horas, com uma pergunta em envelope.
7. **Leve ao dono do número uma frase sem adjetivos** sobre o que ele não inclui.

::: exemplo A nota que passou a sair na primeira página
"Exposição de crédito do grupo em 14 de maio: 880 milhões. **Não inclui** a financeira (100 milhões na véspera; a carga falhou às 6h50). O leasing está 20 milhões abaixo da contabilidade, por contratos fechados após as 18h. Com os dois, o total ficaria perto de 1.000. Nenhum limite muda de faixa com essa diferença. Conferido por Otávio e Marta às 16h20."
:::

A frase que faz diferença é a penúltima. Dizer o que falta é honesto. Dizer **se isso muda a decisão** é útil.

## Frases para a hora do aperto
- **Quando pedem o número já:** "Tenho 880 agora, e faltam duas partes. Entrego em cinco minutos com as faltas escritas. Serve para o que vocês vão decidir?"
- **Quando dizem "é imaterial":** "Pode ser. Imaterial para qual decisão? Se escrevermos o motivo, eu assino junto."
- **Quando a subsidiária se fecha:** "Não quero trocar o seu sistema. Quero uma frase por dia: até que hora os contratos estão completos."
- **Quando o painel está todo verde:** "Que bom. O que faria uma destas luzes ficar amarela?"
- **Quando o ensaio dá errado:** "Descobrimos hoje, com café. Vamos anotar três coisas e marcar o próximo."

## Exercícios
::: exercicio 1. Qual princípio falhou?
(a) O relatório traz a soma certa, mas o gráfico usa a escala de outro mês. (b) O risco de uma subsidiária estrangeira não entra, por limite legal de partilha de dados. (c) O sistema responde bem todo mês e leva três dias para uma pergunta nova. (d) Alguém altera um valor na base sem registro. (e) O relatório certo chega a uma diretora que saiu há dois meses.
:::
::: solucao
(a) 7, exatidão do relatório. (b) 4, completude; e o texto pede que a direção conheça a limitação, inclusive a legal [@bcbs2392013, par. 30]. (c) 6, adaptabilidade. (d) 3, na parte de integridade. (e) 11, distribuição. Em (b), marcar "não aplicável" é o erro: a ausência tem motivo, e continua sendo ausência.
:::

::: exercicio 2. O total que consola
Compare por empresa. Referência: A 300, B 300, C 400. Base: A 340, B 290, C 370. (a) Qual é a diferença do total? (b) E a soma das diferenças sem sinal? (c) Um colega propõe aceitar diferenças de até 1% do total. O que você responde?
:::
::: solucao
(a) $1.000 - 1.000 = 0$. (b) $40 + 10 + 30 = 80$, ou 8% do total. (c) O limite de 1% sobre o total líquido aprovaria este caso, em que as três empresas estão erradas. Aplique a tolerância **por empresa**, e olhe também a soma sem sinal. A diferença de 40 em A é 13% de A: quem decide o limite de A está decidindo com um número muito errado.
:::

::: exercicio 3. Demonstre
Prove que uma conferência que recebe a base $B$ e o **número** esperado de linhas $n$ detecta qualquer ausência única, mas não detecta uma ausência junto com uma linha a mais. Que informação de fora resolveria?
:::
::: solucao
Se falta uma linha e nada sobra, a base tem $n-1$ linhas, que é diferente de $n$: detecta. Se falta uma linha certa e há uma indevida, a base tem $(n-1)+1 = n$ linhas. Como a conferência só vê o tamanho e o conteúdo de $B$, e nenhum elemento de $B$ diz se é devido, ela aceita. Resolve a **lista dos identificadores** esperados, e não a contagem. É o caso da corretora vendida.
:::

::: exercicio 4. A hora de entregar
Há 24 milhões sem explicação. O valor cai pela metade a cada 2 horas, e cada hora de atraso custa 2 milhões. (a) Até quando vale investigar? (b) Quanto fica em aberto? (c) Qual é o ponto fraco de defender esse número em uma reunião?
:::
::: solucao
(a) $\frac{E_0 \ln 2}{mc} = \frac{24 \times 0{,}693}{2 \times 2} = 4{,}16$. O logaritmo é $1{,}425$, e $h^* = \frac{2}{0{,}693} \times 1{,}425 \approx 4{,}1$ horas. (b) $24 \times 2^{-4{,}1/2} \approx 5{,}8$ milhões. (c) O custo da hora de atraso foi inventado por alguém. Mostre a conta com 1 e com 4 milhões. Se a resposta mudar de "hoje às 15h" para "agora", a reunião é sobre esse custo, e não sobre a fórmula.
:::

::: exercicio 5. Duas listas
O jurídico conhece 150 garantias, a operação conhece 120, e 100 estão nas duas. (a) Quantas há no total, pela estimativa? (b) Descobre-se que a operação recebe a lista do jurídico todo mês e só acrescenta. O que acontece com a sua conclusão?
:::
::: solucao
(a) $150 \times 120 / 100 = 180$. As duas juntas conhecem $150 + 120 - 100 = 170$, e faltariam 10. (b) A independência cai. A sobreposição foi fabricada, e a estimativa passa a ser um **piso** pouco útil. Procure uma terceira fonte com outra origem, como o registro em cartório de uma amostra.
:::

::: exercicio 6. Traduza um princípio
Escolha o princípio 9, clareza e utilidade. Escreva uma ficha de controle com fonte independente, prova e teste. Evite "pesquisa de satisfação".
:::
::: solucao
Uma ficha possível. *Frase:* cada página do relatório de risco sustentou ao menos uma decisão ou pergunta nos últimos seis meses. *Fonte de fora:* as atas do comitê, que quem produz o relatório não escreve. *Quando:* a cada semestre. *Prova:* uma linha por página, com a ata que a cita. *Teste:* retirar uma página não citada, com aviso, e ver se alguém pede de volta em dois meses. *Preço:* quatro horas por semestre.

**Correção, de 0 a 5.** Fonte que o autor do relatório não controla (2). Algo que possa falhar (1). Um teste do próprio controle (1). Preço (1). "O relatório tem resumo executivo" não pontua: descreve a página, e não a utilidade.
:::

## Um caso de qualificação: a compra que fecha em trinta dias
::: exercicio 7. O que o conselho precisa saber antes de assinar?
O Grupo Mirassol, fictício, vai comprar a Credifácil, que empresta a pequenos comércios. Os fatos:

1. A Credifácil tem 900 milhões emprestados, em 61 mil contratos.
2. A carteira roda em um sistema próprio, de um fornecedor que não atende mais telefone. A única pessoa que conhece o programa pediu demissão, com saída em 40 dias.
3. Dos contratos, 7% estão sem número de cadastro válido do cliente.
4. O grupo leva 6 dias úteis para somar a exposição mensal. A carga da Credifácil, em teste, levou mais 9.
5. O diretor comercial diz: "a integração se resolve depois; a oportunidade, não".
6. O diretor financeiro mostra um plano em que a integração custa 4 milhões. A área de dados estima entre 9 e 20.
7. O supervisor já perguntou, em carta, pelo prazo dos relatórios do grupo.
8. O conselho decide em 30 dias. Você tem uma página.

Escreva a página. Diga o que recomenda, o que mudaria a recomendação, quais fatos não se somam e o que fazer amanhã de manhã.
:::
::: solucao
**O que um bom texto percebe.** O princípio 1 trata exatamente disto: em uma compra relevante, o conselho deve considerar de modo explícito o efeito sobre a agregação de dados de risco [@bcbs2392013, par. 29(b)]. O fato 2 é o mais urgente: em 40 dias, o conhecimento sai pela porta, com ou sem compra. Os prazos do fato 4 podem não se somar, se as cargas puderem correr juntas; a conta honesta é entre 9 e 15 dias, com pergunta aberta. Os 7% do fato 3 são cerca de 4.270 contratos, e ninguém disse **quanto valem**. E os 4 milhões do fato 6 estão fora da faixa de quem vai fazer o trabalho.

**Uma página defensável.** *Recomendo comprar com três condições.* Um: contrato de retenção com a pessoa que conhece o sistema, assinado antes do fechamento, por doze meses e com uma segunda pessoa ao lado. Dois: preço que reflita a integração em 15 milhões, o meio da faixa, ou uma parte retida até a primeira carga conferida. Três: por seis meses, o relatório do grupo mostra a Credifácil **em linha separada**, com o prazo dela, para que a mistura não esconda o atraso. *Mudaria a recomendação:* os 7% concentrarem os maiores clientes, ou a pessoa recusar ficar.

**Amanhã de manhã:** pedir o valor dos contratos sem cadastro, por faixa. É uma consulta de uma hora, e decide mais do que a página inteira. E ligar para a pessoa que pediu demissão, para ouvir por quê.

**Também é defensável** pedir mais 30 dias, se o supervisor já demonstrou incômodo. Custa a oportunidade, e o texto precisa dizer isso ao diretor comercial com o nome e o valor dela.

**Critérios, de 0 a 10.** Trata a saída da pessoa como risco principal (2). Pergunta o valor, e não só a contagem, dos 7% (2). Não soma os prazos sem ressalva (1). Usa a divergência 4 contra 9 a 20 sem acusar ninguém (1). Condições que possam ser verificadas (2). Diz ao conselho o que ele não verá nos primeiros meses (1). Reconhece o custo da própria recomendação (1). "Não comprar, por causa do BCBS 239" sem conta vale no máximo 4.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Escrever na primeira página o que um número **não** inclui muda a decisão de quem o recebe?

**Método.** Convide pessoas que decidem com relatórios, em empresas ou em cursos de gestão. Todas recebem o mesmo caso de limite de crédito. Por sorteio, o relatório traz: só o total; o total com a ausência em nota de rodapé; ou o total com a ausência e a frase "isto muda (ou não muda) a faixa do limite". Registre o limite escolhido, a confiança declarada e se a pessoa pediu mais informação.

**Dado.** Cerca de 240 respostas, 80 por versão.

**Ameaças.** Decisão de papel não tem consequência. Quem aceita participar lê mais do que a média. A ordem dos casos ensina: use um caso só por pessoa. Publique o desenho antes de coletar.

# lembrar
## O que está firme e o que é tradução nossa
**Firme.** O texto do documento, lido inteiro: princípios, parágrafos e definições [@bcbs2392013]. A conta dos bancos em dia: um, três, nenhum, dois [@bcbs2017; @bcbs2018; @bcbs2020; @bcbs2023]. A prova de que uma base não acusa as próprias ausências.

**Medido por outros.** Bancos com capital em queda subestimam mais o risco que declaram [@begley2017]. Supervisão mais rigorosa vem com mais correções [@costello2019, resumo].

**Tradução desta aula.** As doze perguntas, a ficha, o registro de sete colunas, os limites de horas e a tabela que aproxima a Resolução 4.557 do BCBS 239. Um supervisor pode ler de outro jeito, e a leitura dele vale mais.

**Até onde lemos.** Das 27 obras desta aula, 7 foram lidas só no resumo: Motro, van Hest, Costello, Bromley, Milliken, Prorokowski e a dissertação de Veiga.

## Princípio ou regra: a discussão que não termina
De um lado, quem pede números. Orgeldinger critica o documento por ser vago: não define "governança" nem "dado de risco", e diz pouco sobre como fazer. Para ele, está ali uma das maiores distâncias entre teoria e prática nas regras do Comitê [@orgeldinger2018, p. 65]. Lukas e Hubert Prorokowski, ouvindo 29 instituições, defendem o outro lado: tratar os princípios como mais uma tarefa de conformidade desperdiça o que eles têm de bom [@prorokowski2015].

O guia do BCE mostra o que acontece com o tempo. Onze anos depois, apareceram os 20 dias úteis, os papéis, a linhagem por atributo. O princípio foi virando regra por baixo, como Black previa: todo mundo pergunta "quanto?" até alguém responder.

A saída que nos parece melhor é escrever a sua regra **e** guardar o princípio ao lado. A regra diz se passou. O princípio diz se a regra ainda serve.

## No Brasil, um caminho pouco percorrido
A busca por "BCBS 239" na biblioteca nacional de teses devolveu zero resultados em 30 de dezembro de 2026. Isso não prova que ninguém estudou: pode estar com outro nome. O trabalho mais próximo que achamos é a dissertação de Evaldo Veiga, no Mackenzie, de 2019. Ele propõe um manual de conciliação contínua de dados para bancos pequenos e médios, da origem da operação à liquidação [@veiga2019]. É justo o público que os princípios não alcançam.

## Problemas em aberto
- **Agregar melhor reduz perda?** Falta um estudo que compare bancos antes e depois, com um grupo parecido que não mudou. A dificuldade é que as avaliações por banco são secretas. Só o supervisor poderia fazer, e talvez já tenha o dado.
- **A quem serve a inteligência artificial aqui?** O Comitê registra que ela promete e que o uso está no começo, e lembra que o resultado depende da qualidade do dado que entra [@bcbsnl2026]. Uma pergunta medível: um modelo que concilia nomes de clientes acha mais Itaguarás do que uma pessoa, e quantas ele inventa?
- **O contorno manual pode ser melhor?** O texto prefere automação, e admite equilíbrio [@bcbs2392013, par. 38]. A cor amarela de Adélia mostra que a mão carrega informação que o campo não tem. Ninguém mediu quanto se perde na troca.
- **Como somar o que não se pode partilhar?** Leis de dados e de sigilo impedem que alguns países mandem o detalhe. Totais por faixa ajudam pouco para achar um cliente comum.

## O que faria esta aula mudar de conselho
Um estudo mostrando que ensaios de emergência não preveem o desempenho em crises reais. A aula aposta neles. Ou a prova de que relatórios com a ausência na primeira página levam a decisões piores, por susto. O projeto de pesquisa acima serviria para começar.

## Para levar
- A lista vem de fora, e ela também vence.
- Dois totais iguais podem esconder três erros. Compare onde os donos são diferentes.
- "Completo" precisa de complemento: completo contra o quê, até que hora, segundo quem.
- Um ensaio de quatro horas vale mais do que um documento de cem páginas.
- Agradeça a luz amarela. É assim que chega a próxima.
