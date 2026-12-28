# ideia
## O capital é uma conta feita sobre descrições, e não sobre empréstimos
A primeira passada mostrou dois contratos que pagaram o peso cheio porque ninguém achava o registro da garantia. Vale olhar de perto o que a conta enxerga. Ela não enxerga o cliente, a casa nem a conversa na agência. Ela enxerga uma linha de dados que diz: este é o valor, este é o tipo de cliente, esta é a garantia, esta é a avaliação. O peso é escolhido a partir dessa linha.

No Brasil, a norma que manda nessa escolha para a maioria dos bancos é a Resolução BCB 229, de 2022. O art. 2º diz que a parcela de risco de crédito é a soma dos produtos de cada exposição pelo seu fator de ponderação de risco, o **FPR** [@bcb229]. FPR é o nome oficial daquilo que esta aula chama de peso. A leitura das normas citadas aqui foi feita em 28 de dezembro de 2026, na redação vigente nessa data.

::: definicao Ativos ponderados como função dos dados
Seja $E_i$ o valor do contrato $i$ e $x_i$ o conjunto de fatos verdadeiros sobre ele: quem deve, com que garantia, em que valor. A norma define uma função $w$ que leva fatos em peso. O valor correto é $\sum_i E_i\, w(x_i)$. O banco, porém, calcula

$$ \text{RWA} = \sum_{i=1}^{n} E_i \; w(d_i) $$

em que $d_i$ é o que está **registrado** sobre o contrato. A diferença entre as duas somas é erro de dado ou erro de regra. RWA é a sigla inglesa de ativos ponderados pelo risco.
:::

A definição separa três coisas que as reuniões misturam. O **risco** é o que pode acontecer com o dinheiro. O **fato** é o que se pode verificar sobre o contrato. O **registro** é o que o sistema guardou. Quando Gil diz "a garantia existe", ele fala do fato. Quando Marta responde "não tenho o que mostrar", ela fala do registro. Os dois têm razão, e só a frase de Marta entra na conta.

Quanto capital a soma exige, e por que existe um mínimo, é o assunto de [aula:bancocapital]. Aqui o capital é o fim da linha, e o interesse está no caminho até ele.

## Quatro erros diferentes produzem o mesmo número errado
Dizer que "o dado está ruim" não ajuda ninguém a consertar. Os documentos oficiais que lemos permitem separar quatro origens.

| Origem | O que aconteceu | Pergunta que a revela |
|---|---|---|
| Falta | O campo está vazio, ou o contrato não chegou | O que deveria existir e não existe? |
| Falsidade | O campo está cheio e diz algo que não é verdade | Quem ganha se este valor for alto? |
| Interpretação | O dado está certo e a regra foi mal lida | Quem escreveu esta leitura da norma, e quem revisou? |
| Ligação | Cada registro está certo e ninguém os juntou | Que contratos deveriam ser somados e não foram? |

O quadro é desta aula, e cada linha tem um caso documentado adiante. A primeira é a do Banco Alameda, fictício. A segunda aparece nas avaliações de imóveis. A terceira derrubou em 39% o preço das ações de um banco inglês em um dia [@metrofca2022, p. 4]. A quarta é a menos comentada, e pode **aumentar** o capital quando é corrigida.

A separação importa para quem desenha sistemas. Um cadastro único resolve a falta e ajuda na ligação. Ele não resolve a falsidade, porque guarda com cuidado o que recebeu. E pode piorar a interpretação, porque aplica a leitura errada a todos os contratos ao mesmo tempo.

## A ideia nasceu de uma crise em que os bancos não sabiam somar
O Comitê de Basileia escreveu em 2013 os princípios de agregação de dados de risco, conhecidos como BCBS 239. A razão declarada é que a crise iniciada em 2007 mostrou que a tecnologia e a arquitetura de dados dos bancos não davam conta de administrar riscos financeiros de forma ampla [@bcbs2023, p. 2]. A leitura princípio por princípio está em [aula:bcbs].

O acompanhamento desses princípios traz um número que merece ficar na parede de quem planeja prazos. Quase dez anos depois da publicação, os supervisores avaliaram 31 bancos de importância sistêmica global. **Dois** cumpriam todos os princípios. Nenhum dos princípios estava plenamente cumprido por todos os bancos [@bcbs2023, p. 1]. Alguns itens pioraram entre 2019 e 2022, entre eles o prazo e a exatidão dos relatórios [@bcbs2023, p. 4].

::: limite O que esse número mede
É uma nota de 1 a 4 dada pelos supervisores de cada país, com dados de junho de 2022. Os próprios autores avisam que parte da variação pode vir de supervisão mais rigorosa e de fraquezas que antes não tinham sido vistas [@bcbs2023, p. 4]. O retrato vale para bancos enormes. Um banco médio tem menos sistemas, e também menos gente para cuidar deles.
:::

As causas apontadas são conhecidas de qualquer arquiteta: tecnologia fragmentada, sistemas antigos, processo manual, falta de vocabulário comum e de rastreio completo da origem do dado. O relatório acrescenta uma causa que não é técnica: conselhos e diretorias pouco atentos ao assunto, que não garantem orçamento nem responsáveis [@bcbs2023, p. 5].

## Dado de risco serve a dois senhores, e isso muda o seu valor
O mesmo registro alimenta duas decisões. A primeira é **regulatória**: quanto capital o banco precisa ter. A segunda é **econômica**: a quem emprestar, quanto e a que preço. O objetivo desta aula, ligar dado de risco a decisão de crédito, depende de não confundir as duas.

A norma brasileira para bancos que usam modelos próprios transforma essa ligação em obrigação. A Resolução BCB 303 pede que o banco **comprove o uso** dos seus parâmetros de risco em processos concretos: limites, decisão de assumir risco, preço, rentabilidade, originação e acompanhamento dos créditos [@bcb303, art. 106]. O regulador desconfia, com bons motivos, de um número calculado só para ele.

A lógica por trás da exigência é antiga na teoria da decisão. Ronald Howard propôs em 1966 que o valor de uma informação só pode ser medido quando se juntam a incerteza e as consequências econômicas da decisão que ela afeta [@howard1966]. Um dado que não muda nenhuma decisão não tem valor para quem decide, por mais correto que seja. O registro da garantia do Banco Alameda vale porque muda o peso, o preço e o limite.


```svg alt="Cinco caixas empilhadas: fato, registro, peso, capital e decisão. Uma seta tracejada volta da decisão para o registro" legenda="Leia de cima para baixo. O fato só chega ao capital se virar registro. A seta tracejada mostra que cada decisão produz dado para a próxima conta."
<svg viewBox="0 0 400 356" font-family="system-ui"><rect width="400" height="356" fill="#0f1419"/><rect x="20" y="14" width="300" height="42" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><text x="34" y="41" font-size="16" text-anchor="start" fill="#94a3b8" font-weight="700">fato</text><text x="124" y="41" font-size="15" text-anchor="start" fill="#e6edf3">a obra está pronta</text><path d="M60 56V69" stroke="#94a3b8" stroke-width="2.5"/><path d="M60 76l-6 -9h12z" fill="#94a3b8"/><rect x="20" y="76" width="300" height="42" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="34" y="103" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">registro</text><text x="124" y="103" font-size="15" text-anchor="start" fill="#e6edf3">documento, data, origem</text><path d="M60 118V131" stroke="#94a3b8" stroke-width="2.5"/><path d="M60 138l-6 -9h12z" fill="#94a3b8"/><rect x="20" y="138" width="300" height="42" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="34" y="165" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">peso</text><text x="124" y="165" font-size="15" text-anchor="start" fill="#e6edf3">75% vira 30%</text><path d="M60 180V193" stroke="#94a3b8" stroke-width="2.5"/><path d="M60 200l-6 -9h12z" fill="#94a3b8"/><rect x="20" y="200" width="300" height="42" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="34" y="227" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">capital</text><text x="124" y="227" font-size="15" text-anchor="start" fill="#e6edf3">menos dinheiro parado</text><path d="M60 242V255" stroke="#94a3b8" stroke-width="2.5"/><path d="M60 262l-6 -9h12z" fill="#94a3b8"/><rect x="20" y="262" width="300" height="42" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="34" y="289" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">decisão</text><text x="124" y="289" font-size="15" text-anchor="start" fill="#e6edf3">preço, limite, sim ou não</text><path d="M320 283H360V97H330" fill="none" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M321 97l10 -6v12z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M320 283H360V97H330"/></circle><text x="200" y="342" font-size="15" text-anchor="middle" fill="#e6edf3">a decisão nova cria um registro novo</text></svg>
```

## O dado também decide quem recebe crédito
Existe uma literatura longa sobre informação e crédito, e o Brasil contribuiu com experimentos naturais muito bons. Um deles, e um estudo internacional, mostram o efeito do registro fora do capital.

José Renato Ornelas, Raquel de Freitas Oliveira e Ricardo Schechtman, do Banco Central, estudaram a mudança legal de 2019 que permitiu vender notas de crédito calculadas com informação positiva, isto é, com pagamentos feitos e não só com atrasos. Como as notas novas ficaram disponíveis para algumas pessoas antes de outras, foi possível comparar. A taxa média do empréstimo pessoal sem garantia caiu **3,7%** para quem já tinha a nota nova. Nos casos em que a nota melhorou muito, caiu 8,7% [@ornelas2025, p. 4]. Cuidado com a leitura: é queda relativa. Em uma taxa média de 182% ao ano, ela equivale a 6,7 pontos percentuais. O próprio estudo avisa que o período cai entre duas ondas da pandemia, o que limita a generalização.

Fora do crédito pessoal, Inessa Love, María Soledad Martínez Pería e Sandeep Singh compararam empresas de sete países que criaram **registros de garantias móveis**, como máquinas e recebíveis, com três grupos de países que não criaram. O acesso a financiamento bancário aumentou quase 8 pontos percentuais, sobre uma base de cerca de 60% das empresas [@love2015, p. 4]. Uma das funções do registro é avisar a todos que aquele bem já garante outra dívida [@love2015, p. 2].

Nos dois estudos, ninguém ficou menos arriscado de um dia para o outro. O que mudou foi o que os outros conseguiam saber.

# imagine
## O que a etiqueta mostra e o que ela esconde
**Onde acerta.** O balcão cobra pelo que consegue verificar. Dois pacotes com o mesmo conteúdo pagam preços diferentes porque um deles veio descrito. É o que acontece com os contratos B e D.

**Onde engana.** No balcão, a balança está ali do lado. Se a etiqueta mentir, alguém pesa de novo em cinco segundos. No banco, a "balança" é um laudo de avaliação, feito por uma pessoa contratada, semanas antes, em um negócio que muita gente quer fechar. A etiqueta completa pode estar errada, e a aparência de ordem faz com que ninguém confira. A parte sobre o que dá errado traz as medidas desse problema.

**O que esconde.** A história não diz quem paga a faixa cara. No balcão, paga quem mandou o pacote mal etiquetado. No banco, o arquivo pode ter se perdido por culpa do banco, e o preço mais alto chega ao cliente, que entregou todos os papéis e nunca ficará sabendo.

# preveja
## Quatro previsões razoáveis que a evidência desmente
A pergunta da primeira passada tinha uma armadilha pequena: esperar 500 porque as garantias existem. Equipes experientes caem em outras quatro, todas mais caras.

**"Se o total quase não mudou, o dado está bom."** Erros para cima e para baixo se cancelam na soma. Jean du Bouëtiez, da Autoridade Bancária Europeia, examinou como 2.759 instituições classificaram os seus maiores devedores no fim de 2023. O valor devido por bancos estava 104 bilhões de euros abaixo do correto. Esse número pequeno escondia 224 bilhões faltando e 120 bilhões sobrando [@bouetiez2026, p. 17].

**"Quanto mais problemas uma auditoria achar, pior."** Andreas Beyer e Arndt-Gerrit Kund reuniram 267 inspeções de modelos internos que terminaram com exigência de mais capital, em bancos supervisionados pelo Banco Central Europeu entre 2014 e 2020. A quantidade de achados não explicou o tamanho da exigência. A gravidade explicou, e os achados graves estavam ligados sobretudo a regras sobre o tratamento dos dados [@beyer2026, p. 2]. Uma lista com 80 itens leves impressiona mais e custa menos que uma lista com um item grave.

**"Se nada variou de um mês para o outro, está certo."** Comparar com o mês anterior é o teste mais comum, e ele só acha o que mudou. O regulador inglês escreveu isso ao punir dois bancos diferentes: dado incompleto e regra mal lida podem durar muito tempo sem aviso, porque sempre estiveram errados do mesmo jeito [@metropra2021, p. 14] [@citi2019, p. 7].

**"Completar o cadastro sempre reduz o capital."** Esta é a promessa que aparece nos projetos. Ela é falsa em geral, e a próxima parte mostra quando vale.

::: exemplo Juntar dois registros aumentou a conta
Uma pessoa jurídica tem dois cadastros em um banco fictício, cada um com uma dívida de R\$ 3 milhões. Pela norma, a dívida de varejo recebe peso de 75%, desde que o total por cliente não passe de R\$ 5 milhões, entre outras condições [@bcb229, art. 46]. Separados, os dois contratos passam: 6 milhões a 75% dão 4,5 milhões ponderados.

A equipe de dados descobre que os dois cadastros são da mesma empresa. O total é 6 milhões, e ela deixa de ser varejo. Se for uma empresa pequena ou média, o peso passa a 85% [@bcb229, art. 36], e a soma ponderada sobe para 5,1 milhões. O dado melhorou e o capital aumentou. O número antigo estava errado a favor do banco.
:::

## Quem promete só economia escolhe o que vai encontrar
A quarta previsão tem um efeito sobre o projeto. Se a aprovação do orçamento depende de "liberar capital", a equipe procura contratos em que o conserto reduz o peso. Os outros ficam para depois, sem que ninguém decida isso em voz alta. O resultado é uma base corrigida de um lado só, que mostra menos risco do que existe.

Uma previsão honesta tem duas colunas: quanto a correção deve tirar e quanto deve pôr. Se a segunda coluna estiver vazia, a busca foi feita pela metade. A regra é desta aula, e o caso europeu a sustenta: das 571 instituições cujo índice de capital precisaria ser revisto depois da correção, 340 ficariam com índice **menor** [@bouetiez2026, p. 24]. As demais iriam na direção oposta. Nesse caso o erro andava nos dois sentidos, e só um teste nos dois sentidos o revela.

# rodar
## A regra prudente só garante prudência se conhecer o pior caso
Na reunião, Marta aplicou o peso cheio quando faltou a prova. A regra parece óbvia e tem uma condição escondida. Vale escrevê-la.

Suponha que, para um contrato com dados incompletos, os fatos possíveis formem um conjunto $C(d)$. Tudo o que está registrado é verdadeiro, e o que falta pode ser qualquer coisa compatível com o registro. Defina o peso prudente como o maior possível:

$$ \bar{w}(d) = \max_{x \in C(d)} w(x) $$

::: teorema Completar com a verdade não aumenta o peso prudente
Se $d'$ é um registro mais completo que $d$, e tudo o que se acrescentou é verdadeiro, então $\bar{w}(d') \le \bar{w}(d)$. Além disso, o peso correto nunca passa de $\bar{w}(d)$.
:::

::: demonstracao
Cada campo verdadeiro que se acrescenta elimina possibilidades e não cria nenhuma. Logo $C(d') \subseteq C(d)$. O máximo de uma função em um conjunto menor não pode ser maior que o máximo no conjunto que o contém, e daí vem a primeira afirmação. Os fatos verdadeiros $x$ pertencem a $C(d)$, porque tudo o que está registrado é verdadeiro. Então $w(x) \le \bar{w}(d)$, que é a segunda.
:::

A prova é curta e mostra onde a promessa do projeto se quebra. Há duas premissas. A primeira é que o registro existente seja verdadeiro. A segunda é que a regra para o vazio use o **máximo**, e não um valor fixo que alguém achou alto.

Na norma brasileira, 100% não é o máximo. Uma exposição ligada a imóvel que não cumpre os requisitos da garantia recebe **150%** como regra [@bcb229, art. 54]. Há exceções. Se o pagamento não depende do dinheiro gerado pelo imóvel, e não se trata de empreendimento imobiliário, o banco pode usar o peso do próprio cliente [@bcb229, art. 54, § 3º]. A norma também manda usar os pesos de imóvel mesmo quando eles saem **maiores** do que sairiam sem a garantia [@bcb229, art. 22, IV]. Quem programa "vazio vira 100%" pode, portanto, mostrar capital de menos em um financiamento imobiliário comercial. O valor de reserva precisa sair da norma, caso a caso.

## O mesmo caso com pesos de verdade
Agora com a tabela oficial. A norma separa imóvel residencial de não residencial e pergunta se o pagamento da dívida depende do dinheiro que o imóvel gera, como aluguel ou venda. Para o residencial sem essa dependência, o peso sobe em degraus conforme a dívida cresce em relação ao valor avaliado [@bcb229, art. 50].

| Dívida ÷ avaliação | Peso |
|---|---|
| até 50% | 20% |
| acima de 50% até 60% | 25% |
| acima de 60% até 80% | 30% |
| acima de 80% até 90% | 40% |
| acima de 90% até 100% | 50% |
| acima de 100% | 70% |

O programa abaixo usa essa tabela em quatro financiamentos fictícios para moradia. Em dois deles, ninguém achou o "habite-se", o documento da prefeitura que comprova a obra concluída. Sem ele, a exposição não conta como garantida por imóvel [@bcb229, art. 49, § 1º, I]. Como são pessoas físicas que pagam com o salário, o programa usa nesses casos o peso de varejo, 75%. A função `residencial` traduz a tabela; os valores estão em milhares.

```python rodar
def residencial(divida, avaliacao):
    ltv = divida / avaliacao
    faixas = [(0.5, 20), (0.6, 25), (0.8, 30), (0.9, 40), (1, 50)]
    for limite, peso in faixas:
        if ltv <= limite:
            return peso
    return 70


# dívida, avaliação, "habite-se" no arquivo? (valores em mil)
contratos = {
    "Lia": (300, 700, True),
    "Davi": (420, 520, True),
    "Nina": (560, 720, None),
    "Omar": (240, 500, None),
}
VAREJO = 75
politicas = {"branco ajuda": True, "branco pesa": False}

for nome, vazio_vale in politicas.items():
    total = 0
    for divida, avaliacao, habite in contratos.values():
        vazio = habite is None
        completo = habite or (vazio and vazio_vale)
        peso = VAREJO
        if completo:
            peso = residencial(divida, avaliacao)
        total += divida * peso / 100
    capital = total * 0.105
    print(f"{nome}: ponderado {total:.0f}, capital {capital:.1f}")

print("ganho de capital se a prova chegar:")
for pessoa, (divida, avaliacao, habite) in contratos.items():
    if habite is None:
        queda = VAREJO - residencial(divida, avaliacao)
        print(f"  {pessoa}: {divida * queda / 100 * 0.105:.2f}")
```

Leia as duas primeiras linhas. A mesma carteira pede 46,6 mil ou 86,9 mil de capital, conforme o que o sistema faz com o campo vazio. Nenhum cliente mudou. As duas últimas linhas respondem a outra pergunta, a de onde trabalhar primeiro: o documento de Nina vale quase o dobro do documento de Omar, porque a dívida dela é maior, embora a queda de peso seja menor.

::: limite O que o programa deixa de fora
Ele ignora provisões, limites por cliente, moeda, seguro e a comprovação da renda. Também supõe que as avaliações estão certas. Serve para sentir o efeito de um campo vazio, e não para calcular o capital de ninguém.
:::

## Da gravação ao preço: a mesma informação em cinco lugares
O contrato D do Banco Alameda volta à cena. Acompanhe o que acontece com ele no dia em que a avaliação legível finalmente chega.

1. **Captura.** Alguém registra o documento, o valor, a data e quem avaliou. Se o sistema aceitar só o valor, a prova se perde no primeiro dia.
2. **Validação.** Outra pessoa confere se a garantia atende à norma. O resultado é um estado, com data e responsável, e não um "sim" solto.
3. **Peso.** O motor de cálculo lê o estado e escolhe o peso. Ele guarda a versão da regra que usou.
4. **Capital.** A soma cai em 200 milhões, e o capital exigido, em 21 milhões.
5. **Decisão.** O custo do contrato para o banco muda. O limite do cliente e o preço da próxima operação podem mudar junto.

A maioria dos projetos para no passo 4. O valor econômico está no passo 5, e ele não acontece sozinho: alguém precisa levar o número novo até quem define preço e limite.

## Quanto o peso pesa no preço
Dá para escrever o piso do preço de um empréstimo, em termos anuais, como a soma do que ele custa ao banco:

$$ r \;\ge\; f + \text{EL} + c + w\,k\,(r_e - f) $$

Aqui $f$ é o custo de captar dinheiro, $\text{EL}$ é a perda esperada, $c$ é o custo de operar, $w$ é o peso, $k$ é a exigência de capital e $r_e$ é o retorno que os sócios pedem. A última parcela é o custo do capital: a fração $wk$ do empréstimo é financiada por sócios, que custam mais que os depositantes.

::: exemplo O preço de um documento que faltou
Use $k = 10{,}5\%$, sócios a 15% e captação a 10%, todos números inventados. Com peso de 50%, a última parcela é $0{,}5 \times 10{,}5\% \times 5\% = 0{,}26\%$ ao ano. Com peso de 100%, é $0{,}53\%$. A garantia sem registro encarece o contrato em cerca de 0,26 ponto percentual ao ano. Sobre 400 milhões, isso dá pouco mais de 1 milhão por ano.
:::

O modelo é pobre de propósito, e a evidência mostra que o mecanismo existe. No fim de 2010, o Banco Central dobrou o peso de certos financiamentos de veículos, de 75% para 150%, conforme o prazo e a parte financiada. Bruno Martins e Ricardo Schechtman compararam empréstimos parecidos, tomados pela mesma pessoa no mesmo banco, antes e depois. O **spread**, a diferença entre a taxa cobrada e a taxa básica, subiu pelo menos 13% em relação ao dos empréstimos não atingidos. Quando a medida foi retirada, o spread caiu, e caiu menos do que havia subido [@martins2013, p. 3].

A amostra tinha mais de 3 milhões de contratos de 425 instituições, e a comparação principal depende das pessoas que tomaram ao menos dois empréstimos no mesmo banco, pouco mais de 38 mil. Quem compra dois carros financiados em um ano não representa todo mundo. Ainda assim, é a prova brasileira mais direta que encontramos de que o peso chega ao bolso de quem deve.

## Quando o preço não resolve, o banco empresta menos
Preço é uma saída. A outra é não emprestar. Henri Fraisse, Mathias Lé e David Thesmar acompanharam empréstimos de bancos franceses a empresas entre 2008 e 2011. Compararam o que dois bancos emprestavam à **mesma empresa** quando a exigência de capital de cada um era diferente. Um ponto percentual a mais de exigência reduziu em 1% o valor emprestado por quem continuou emprestando. Contando também os bancos que encerraram ou nem começaram a relação, a queda foi de 8% [@fraisse2020, p. 4]. A versão lida é a de 2017, anterior à publicação na revista.

A segunda cifra depende de uma suposição forte, que os autores declaram: só entra como banco possível aquele que já tinha emprestado à empresa no período. O desenho do estudo tem uma beleza que interessa a esta aula. Ele funciona porque os bancos dão **pesos diferentes à mesma empresa**. A descrição que cada um fez do cliente mudou o crédito que o cliente recebeu.

# linhas
## A norma é uma especificação de dados escrita por juristas
Quem projeta o cadastro costuma receber um pedido vago: "guardar as garantias". A norma é muito mais exata. Cada condição para usar um peso menor é, na prática, um campo com regra de validade. Leia o art. 49 da Resolução BCB 229 com essa lente [@bcb229, art. 49, §§ 1º a 12].

| O que a norma exige | Campo que o sistema precisa | De onde vem | Como costuma falhar |
|---|---|---|---|
| Obra concluída, comprovada por "habite-se" ou equivalente | Documento, número, data, imagem | Prefeitura; em certos casos, averbação na matrícula | A imagem existe e ninguém registrou o tipo do documento |
| Garantia que se possa executar em todos os foros relevantes | Parecer jurídico, data, jurisdição | Área jurídica | Um parecer geral vale para contratos que ele não cobre |
| Hipoteca de primeiro grau ou alienação fiduciária válida | Tipo de garantia, grau, registro no cartório | Cartório de imóveis | O grau fica no texto livre |
| Valor avaliado na data da concessão, prudente e independente | Valor, data, quem avaliou, quem contratou | Avaliador | Uma reavaliação apaga o valor original |
| Capacidade de pagamento medida com critério objetivo | Renda usada, fonte, limite aplicado | Análise de crédito | Guarda-se a aprovação e não a conta |
| Dependência do dinheiro gerado pelo imóvel | Sim ou não, com a base da resposta | Análise de crédito | O campo nasce preenchido com "não" |
| Uso residencial, com até 20% de área de outro uso | Área total e área não residencial | Matrícula, vistoria | A loja no térreo não aparece |
| Dívidas de outros bancos com prioridade igual ou maior | Saldo, credor, prioridade, data | Cartório ou o outro credor, atualizado ao menos em junho e dezembro | O campo não existe |

Oito condições, e cada uma tem um dono diferente. O arquivo que resolve isso não é uma tabela de garantias com uma coluna "ok". É um conjunto de fatos com origem, data e validade.

Três detalhes merecem atenção.

**O valor de avaliação é o da concessão.** A norma usa a avaliação feita quando o crédito foi concedido, e proíbe aumentar o valor do imóvel original quando a garantia é trocada ou reforçada [@bcb229, art. 49, § 13]. Um sistema que guarda só a avaliação mais recente destrói o dado que a regra pede. Ele precisa guardar as duas, com o papel de cada uma.

**O fim da lista muda quando a lei muda.** A Lei 14.711, de 2023, permitiu registrar mais de uma alienação fiduciária sobre o mesmo imóvel, com prioridade para as anteriores [@lei14711, art. 22, §§ 3º e 4º da Lei 9.514]. Alienação fiduciária é a garantia em que o bem fica em nome do credor até a dívida acabar. No ano seguinte, a norma de capital passou a pedir que a conta somasse as dívidas com prioridade igual ou maior, inclusive as de outros bancos [@bcb229, art. 49, § 8º]. Uma frase na lei civil virou um campo novo, vindo de fora da empresa, com atualização semestral.

**A prova tem prazo de guarda.** As informações usadas no cálculo devem ficar à disposição do Banco Central por cinco anos [@bcb229, art. 87]. Guardar o resultado não atende. É preciso conseguir mostrar as entradas daquele mês.

## Outras garantias pedem outras provas
O imóvel tem capítulo próprio. Para aplicações financeiras, fiança e proteções compradas de terceiros, quem manda é a Circular 3.809, de 2016, ainda vigente e alterada várias vezes [@circ3809]. Ela reconhece quatro instrumentos: garantia em ativos financeiros, acordo de compensação, garantia pessoal e derivativo de crédito [@circ3809, art. 2º].

Dois requisitos dela interessam à arquitetura. O instrumento de proteção não pode ter o seu valor muito ligado ao do próprio devedor [@circ3809, art. 2º, § 1º, IX]. Ações da empresa como garantia da dívida da mesma empresa são o exemplo clássico: as duas coisas pioram juntas. Verificar isso exige cruzar a base de garantias com a base de clientes.

O segundo: a maior parte dos ativos financeiros só é aceita se estiver registrada ou depositada em entidade autorizada, distinta de instituição financeira, que identifique quem tem direito e que outros compromissos pesam sobre o ativo [@circ3809, art. 4º, §§ 7º e 8º]. O regulador não aceita a palavra do banco sobre o próprio cofre. Ele quer um terceiro com um livro.

E repare no que **não** está na lista de ativos financeiros aceitos: máquina, estoque, safra. Na abordagem padronizada, um cadastro impecável dessas garantias pode ajudar a recuperar dinheiro e não baixar o peso em nada. É o segundo limite da decisão do Banco Alameda, e vale conferir **antes** do projeto.

## Recebíveis: a garantia que muda de tamanho todo dia
O imóvel fica parado. O **recebível**, o dinheiro que uma loja tem a receber das vendas já feitas, nasce, é pago e some em semanas. Rafael Schiozer e Orlando Vilar, da FGV, descreveram em 2017 as três checagens que tornavam essa garantia cara no Brasil: de onde ela veio, se já não garantia outra dívida e quanto dela ainda existe, porque há devolução e renegociação [@schiozer2017, p. 29].

Traduza para arquitetura. A primeira checagem é de **origem**. A segunda é de **unicidade**, e nenhum banco consegue fazê-la sozinho, porque a outra dívida está em outro banco. A terceira é de **atualidade**, e pede um evento a cada venda cancelada. Segundo os autores, a conferência manual fazia com que quase só as duplicatas grandes, de grandes empresas, servissem de garantia. O custo de verificar decidia quem tinha crédito.

Daí a ideia de central de registro, que é uma peça de infraestrutura comum: um livro fora dos bancos, consultado por todos. Ela resolve a unicidade de um jeito que nenhum cadastro interno resolve. O artigo é de divulgação, escrito por pesquisadores, e termina com uma sugestão ao regulador, a de pedir menos capital quando a garantia estiver registrada. Trate essa parte como opinião.

## O peso do cliente também depende de dado que ninguém chama de garantia
A garantia domina a conversa, e a norma usa muitos outros fatos. Alguns exemplos, com a redação lida em 28 de dezembro de 2026:

- **Empresa grande com baixo risco, peso de 65%.** Exige balanço auditado e divulgado, tamanho mínimo, títulos listados e atraso quase nulo no sistema de informações de crédito do Banco Central, o SCR: no máximo 0,05%, medido com dados dos seis meses anteriores [@bcb229, art. 35]. Sem conseguir provar, a mesma empresa vai a 100% [@bcb229, art. 41].
- **Cartão pago em dia, peso de 45%.** Exige 360 dias seguidos sem atraso, parcelamento ou financiamento da fatura [@bcb229, art. 47]. Isso é uma consulta sobre a história de cada cartão, e não sobre o saldo do dia.
- **Crédito com problema, peso de 50% a 150%.** O número depende de quanto já foi provisionado: menos de 20% da dívida, 150%; metade ou mais, 50% [@bcb229, art. 66]. O dado da provisão, assunto de [aula:perdaesperada], entra na conta do capital.
- **Varejo, peso de 75%.** Exige somar tudo o que o cliente e as pessoas ligadas a ele devem. É um problema de identidade: saber que dois cadastros são a mesma pessoa.

A lista muda o desenho. Um "cadastro de garantias" cobre a primeira parte do problema. O que a norma pede é uma **descrição verificável de cada exposição**, e a garantia é um pedaço dela.

## Nos modelos próprios, o dado antigo vale tanto quanto o novo
Bancos autorizados podem calcular o peso com modelos internos, a chamada abordagem IRB. As entradas são a probabilidade de o cliente deixar de pagar, a parte que se perde quando isso acontece e o valor devido na hora. Este curso trata delas em [aula:bancocredito].

Aqui importa o que elas pedem da arquitetura. A Resolução BCB 303 exige história: ao menos cinco anos de dados para o varejo e, para as demais exposições, ao menos sete anos para a perda e o valor devido, de preferência cobrindo um ciclo econômico inteiro [@bcb303, art. 102]. Exige também dados próprios como fonte principal [@bcb303, art. 58] e base representativa dos clientes de hoje [@bcb303, art. 57].

A consequência é dura. O registro de recuperação de garantias que o banco **não** guardou em 2021 não pode ser comprado em 2028. Quem planeja pedir autorização para usar modelos precisa decidir hoje o que guardar, antes de saber se vai usar. É uma decisão com valor de opção, assunto de [aula:opcoes].

O custo de tratar mal esses dados tem medida. No estudo de Beyer e Kund, a soma do capital extra exigido pelas inspeções chegou a uma cifra de dois dígitos em **bilhões** de euros. As multas aplicadas pelo mesmo supervisor até o fim de 2020 somaram 44,3 **milhões** [@beyer2026, p. 4-5]. A conta grande não é a multa.

::: limite O que esse estudo não prova
A amostra final tem 50 bancos em 24 trimestres, com dados confidenciais que ninguém de fora pode refazer. Os autores excluíram um banco com valores extremos e mostraram que o resultado se mantém com outro tratamento. A ligação entre achado grave e regra de dados aparece em um gráfico e em testes de associação. Ela diz que as duas coisas andam juntas, e não que consertar o dado elimina a exigência.
:::

## Qual erro de dado pesa mais em um modelo próprio
Dá para medir o efeito de cada campo, porque a fórmula é pública. Para o crédito residencial, a exigência por real emprestado é [@bcb303, art. 46]

$$ K = \text{LGD}\cdot N\!\left(\frac{N^{-1}(\text{PD})+\sqrt{R}\,N^{-1}(0{,}999)}{\sqrt{1-R}}\right) - \text{PD}\cdot\text{LGD}, \qquad R = 0{,}15 $$

$\text{PD}$ é a probabilidade de o cliente deixar de pagar em um ano. $\text{LGD}$ é a fração que se perde quando isso acontece, e é nela que a garantia entra. $N$ é a distribuição normal acumulada e $N^{-1}$, a sua inversa. A norma traz a fórmula como imagem; a forma acima é a do acordo de Basileia, com as mesmas variáveis.

Olhe a estrutura antes dos números. $\text{LGD}$ multiplica os dois termos, então $K$ é proporcional a ela: errar 10% na perda é errar **10%** no capital, sempre. Já $\text{PD}$ entra dentro da curva, e o seu efeito é amortecido.

| Situação (números fictícios) | $K$ | Mudança |
|---|---|---|
| PD de 2%, LGD de 25% | 3,91% | referência |
| PD 10% maior: 2,2% | 4,14% | +6% |
| LGD 10% maior: 27,5% | 4,30% | +10% |
| LGD de 35%, garantia sem prova de valor | 5,47% | +40% |

A tabela contraria um hábito. As equipes de modelo gastam a maior parte da energia na probabilidade, que tem muitos dados e muitas técnicas. A perda depende de fatos guardados em lugares piores: quanto o imóvel rendeu no leilão, quanto custou o processo, quanto tempo levou. Neste exemplo, um ponto de atenção no dado de recuperação rende mais que o mesmo ponto na nota de risco. A comparação usa erros do mesmo tamanho relativo; se o erro da probabilidade for muito maior, a ordem muda.

A norma parece saber disso. Para o crédito a empresas, ela manda guardar cada estimativa, a **pessoa responsável ou o modelo** que a produziu, os valores que de fato aconteceram e as recuperações de cada contrato não pago [@bcb303, art. 42]. É difícil escrever uma especificação de rastreabilidade mais direta que essa.

## Escreva a leitura da norma como uma ficha
O banco inglês do próximo caso achou o seu erro quando alguém transformou a regra em perguntas. Este é um modelo de ficha, preenchido para o Banco Alameda. As pessoas são fictícias; o conteúdo da regra é o da norma.

| Campo | Exemplo preenchido |
|---|---|
| Regra | Imóvel residencial, sem dependência do dinheiro que ele gera |
| Base | Resolução BCB 229, art. 49 e 50, redação lida em 28/12/2026 |
| Pergunta 1 | A obra está concluída e há documento? Se não, ir para a ficha "imóvel sem requisito" |
| Pergunta 2 | A garantia está registrada e pode ser executada sem depender de outro credor? |
| Pergunta 3 | O laudo é da data da concessão e de quem não participou da venda do crédito? |
| Pergunta 4 | A renda analisada paga a dívida sem o aluguel ou a venda do imóvel? |
| Resultado | Peso da tabela, pela relação entre dívida e avaliação |
| Resposta "não sei" | Vale como "não" nas quatro perguntas |
| Dúvida em aberto | Uso misto: como medir os 20% de área quando a planta é antiga? |
| Quem leu e quem revisou | Marta leu; Celina, do jurídico, revisou |
| Casos de teste | Seis contratos fictícios com o peso esperado, um para cada saída |
| Rever quando | A norma mudar, ou em seis meses |

Três campos fazem o trabalho. **Resposta "não sei"** fecha a porta do campo em branco. **Dúvida em aberto** registra o que a equipe ainda não resolveu, para que ninguém leia a ficha como certeza. **Casos de teste** permitem que o sistema seja conferido por quem entende da norma e nunca abriu o código. Se a norma mudar, os casos mudam primeiro.

## Um degrau transforma um erro pequeno em um salto
A tabela de pesos sobe em degraus. A matemática disso é curta e muda prioridades. Longe de um degrau, errar a avaliação em 1% não muda nada. Perto dele, muda tudo.

::: exemplo Mil reais de diferença no laudo
Uma dívida de R\$ 800 mil, com imóvel avaliado em R\$ 1 milhão, está em 80% exatos. Peso de 30%, ponderado de 240 mil, capital de 25,2 mil a 10,5%. Se o laudo dissesse R\$ 999 mil, a relação seria de 80,08%, o peso iria a 40% e o capital a 33,6 mil. Uma diferença de 0,1% na avaliação mudou o capital em um terço.
:::

O exemplo indica onde colocar gente para conferir. Um contrato com relação de 45% pode ter um laudo ruim sem efeito sobre o capital, embora o efeito sobre a perda futura exista. Um contrato em 79,5% merece uma segunda leitura. E o conjunto merece uma pergunta: **por que há tantos contratos logo abaixo do degrau?**

A pergunta não é retórica. Paul Calem, Lauren Lambie-Hanson e Leonard Nakamura mostraram que mais da metade dos financiamentos nos Estados Unidos fica exatamente em cima de um limite de 80%, 90% ou outros valores redondos [@calem2017, p. 1]. Um gráfico com a contagem de contratos por faixa de um ponto percentual custa uma tarde e mostra se o seu banco tem o mesmo desenho.

## Conferir por amostra: o que dá para afirmar com 60 contratos
Ninguém relê 700 mil contratos. Dá para sortear alguns e tirar uma conclusão com limite conhecido. O banco inglês do próximo caso estimou o tamanho do seu problema em parte assim [@metropra2021, p. 7].

Suponha que você sorteie $n$ contratos e não ache nenhum erro. Se a taxa verdadeira de erro fosse $p$, a chance de não achar nada seria $(1-p)^n$. O maior $p$ ainda compatível com 95% de confiança é o que resolve $(1-p)^n = 0{,}05$:

$$ p = 1 - 0{,}05^{1/n} \approx \frac{3}{n} $$

A aproximação vem de $\ln 0{,}05 \approx -3$ e de $\ln(1-p) \approx -p$ quando $p$ é pequeno. Com 60 contratos sem erro, o limite é 4,9%. Com 300, é 1%.

Duas cautelas. O sorteio dá a mesma chance a um contrato de 1 milhão e a um de 400 milhões, e o capital não. Para falar de **valor**, sorteie com chance proporcional ao valor, ou separe os grandes e confira todos. E a conta só vale se quem confere souber reconhecer o erro. Se a leitura da regra está errada, quem confere erra junto, e a amostra volta limpa. Foi o que aconteceu no caso a seguir.

## Por onde começar: valor da informação
Falta ordenar a fila. A decisão da primeira passada, entre examinar o contrato B e o D, tem uma resposta em termos de probabilidade. Chame de $p$ a chance de a prova chegar a tempo. O ganho esperado de examinar um contrato é

$$ V = p \cdot E \cdot (w_{\text{hoje}} - w_{\text{com prova}}) $$

Para o B, com a pasta completa, $p$ é quase 1 e $V = 300 \times 0{,}5 = 150$. Para o D, $V = p \times 400 \times 0{,}5 = 200p$. O D só ganha se $200p > 150$, ou seja, se a chance de o laudo chegar no trimestre for maior que **75%**. Iolanda não precisa saber qual vai acontecer. Precisa perguntar a quem faz laudos se três em cada quatro chegam em três semanas.

A conta ainda ignora duas coisas. A primeira é o prazo: depois do fechamento do trimestre, o D continua valendo mais. A segunda é o aprendizado, porque o primeiro contrato examinado ensina o roteiro dos seguintes. As duas podem ser escritas como mais parcelas de $V$, e a conversa sobre o tamanho delas é mais útil que a conta.

## Liberar capital vale menos do que a planilha diz
O desafio da primeira passada multiplica o capital liberado por 15% ao ano. Essa conta circula em muitos pedidos de orçamento e é generosa demais. O empréstimo continua existindo e precisa ser financiado. Se 15,75 milhões deixam de vir dos sócios, passam a vir de dívida, que também custa.

| Conta | Ganho por ano | Depois do custo anual de 0,5 | Tempo para pagar 4 milhões |
|---|---|---|---|
| Capital a 15%, sem repor | 2,36 milhões | 1,86 | 2,1 anos |
| Diferença entre 15% e dívida a 10% | 0,79 milhão | 0,29 | cerca de 14 anos |

O mesmo projeto passa de ótimo a ruim. Qual linha vale? Depende do que o banco faz com o capital. Se ele estava **recusando bons empréstimos** por falta de capital, o ganho é o lucro desses empréstimos, e pode ser maior que as duas linhas. Se tem folga, a segunda linha é a mais honesta, e ainda é otimista.

Ela é otimista por um motivo que vem de Franco Modigliani e Merton Miller. Com menos capital próprio, cada real dos sócios carrega mais risco, e eles tendem a pedir retorno maior. O quanto isso anula o ganho é um debate vivo, que Fraisse e colegas resumem bem: de um lado, quem vê efeito pequeno das exigências sobre o custo do dinheiro; do outro, quem aponta atritos que tornam o capital caro [@fraisse2020, p. 2].

Há uma medida que ajuda a calibrar o entusiasmo. Roni Kisin e Asaf Manela observaram quanto 18 bancos americanos pagavam para usar uma brecha que reduzia o capital exigido, entre 2002 e 2007. Quem paga pouco por uma brecha mostra que a exigência incomoda pouco. O custo estimado de um ponto percentual a mais foi de cerca de 14 milhões de dólares por ano para um banco médio da amostra, algo como 0,4% do lucro [@kisin2016]. São poucos bancos, uma brecha específica e um período anterior à crise. Lemos o resumo publicado pelos autores, e não o artigo.

::: definicao Uma frase que aguenta a pergunta do diretor financeiro
"O projeto libera X de capital. Se o banco usar esse capital em novos empréstimos com retorno acima do custo, ganha Y. Se não usar, ganha Z. O capital é a nossa restrição hoje? Quem confirma?" A área de capital responde, e o nome dela fica escrito ao lado.
:::

## O próprio sistema pode diminuir o capital
Até aqui, a arquitetura mexeu no denominador do índice, a soma ponderada. Ela também mexe no numerador, e quase ninguém conta isso à equipe de tecnologia.

Quando o banco desenvolve um software e o registra como ativo, esse valor entra no patrimônio. Na conta do capital, sai. A Resolução CMN 4.955 deduz os ativos intangíveis do capital de melhor qualidade [@cmn4955, art. 4º e 5º, II]. A lógica é prudente: em uma crise, o capital precisa cobrir perdas, e um sistema interno dificilmente seria vendido por algum valor.

::: exemplo Quarenta milhões em software
Um projeto registra 40 milhões como ativo intangível. O capital cai 40 milhões. Com exigência de 10,5%, é o mesmo capital que sustentaria cerca de 381 milhões de ativos ponderados. Um projeto criado para liberar 36,75 milhões de capital, como o do Banco Alameda, começaria devendo. Se o gasto fosse lançado como despesa, reduziria o lucro do ano, e o capital também cairia, por outro caminho. Qual dos dois vale é regra contábil, e não escolha da equipe.
:::

O tratamento é disputado. No fim de 2020, a União Europeia deixou de exigir a dedução completa do software. O regulador inglês respondeu, dias depois, que não tinha encontrado evidência crível de que esses ativos valham algo em uma crise, lembrou que a exceção não vem do acordo de Basileia e anunciou a intenção de voltar à dedução integral [@pra2020]. O argumento europeu é o estímulo ao investimento digital. O inglês é uma pergunta que serve a toda arquiteta: **se o banco quebrar amanhã, quem compra este sistema?**

## O que o sistema precisa saber fazer
Juntando as leituras, a arquitetura tem seis obrigações. Nenhuma delas é um produto.

1. **Guardar fatos, e não conclusões.** Valor, data, origem e quem afirmou. A conclusão "garantia aceita" é calculada.
2. **Distinguir "não" de "não sei".** São dois estados diferentes, com consequências diferentes. O erro proposital da primeira passada nasceu dessa mistura.
3. **Versionar a regra junto com o dado.** Peso de março com a regra de março. Refazer um número antigo é o assunto de [aula:bcbsmodelo].
4. **Juntar o que é do mesmo cliente e do mesmo bem.** Sem isso, varejo, prioridade e concentração ficam errados.
5. **Deixar a exceção visível.** Todo ajuste manual tem autor, motivo, valor e prazo. O guia do Banco Central Europeu pede que ajustes manuais sejam documentados e sujeitos à conferência de uma segunda pessoa [@ecb2024, p. 12].
6. **Dizer o tamanho do que não sabe.** O mesmo guia pede um registro dos problemas de dados com gravidade, causa e **impacto em números** sobre o risco, com prazo de conserto [@ecb2024, p. 11]. É a coluna "700 milhões sem prova" do Banco Alameda.

O guia vale para os grandes bancos da zona do euro. Para um banco brasileiro, ele é referência de boa prática, e não obrigação. E a sexta obrigação é a que mais muda a conversa: um número com a sua ignorância declarada permite decidir. Um número sozinho só permite acreditar.

# quebre
## O campo em branco que favorece quem calcula
A instrução errada da primeira passada dizia "peso cheio quando o campo disser sem garantia". Ela tem uma forma geral, e aprender a reconhecê-la evita uma família de erros. Procure toda regra escrita como **exceção ruim**: "se for problema, faça X; caso contrário, siga normal". O "caso contrário" recolhe tudo o que ninguém preencheu.

A forma segura inverte a frase: "se houver prova, use o desconto; caso contrário, use o valor de reserva". A diferença de poucas palavras decide para que lado cai a ignorância.

O teste é rápido. Pegue o motor de cálculo, apague um campo de um contrato fictício e rode de novo. Se o capital **cair**, a regra premia o vazio. Repita com cada campo. Onde o capital cair, existe um incentivo para não preencher, mesmo que ninguém o tenha desejado.

## Um banco leu a regra errada, e o cadastro perfeito não teria ajudado
O Metro Bank abriu em 2010 e cresceu rápido no Reino Unido. Os fatos abaixo vêm de três fontes públicas: a decisão do regulador prudencial, a do regulador de conduta e a sentença de um tribunal que ouviu as pessoas envolvidas.

O banco dava peso de 50% a empréstimos garantidos por imóveis comerciais. A regra europeia permitia. O regulador inglês, porém, tinha usado o direito de ser mais rígido: 50% só com perdas históricas abaixo de certo limite, e 100% nos outros casos [@metropra2021, p. 3]. O dado estava lá. A leitura da regra é que estava errada.

```svg alt="Linha do tempo vertical de junho de 2017 a janeiro de 2019 com cinco pontos: auditoria, descoberta, aviso, publicação e correção" legenda="De cima para baixo. A distância entre os pontos acompanha, de forma aproximada, o tempo passado. Depois que a equipe percebeu, o número errado ainda foi publicado uma vez."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M112 34V226" stroke="#64748b" stroke-width="3"/><circle cx="112" cy="34" r="8" fill="#94a3b8"/><text x="94" y="39" font-size="15" text-anchor="end" fill="#a9b7c6">jun 2017</text><text x="130" y="39" font-size="15" text-anchor="start" fill="#e6edf3">auditoria chama 50% de prudente</text><circle cx="112" cy="124" r="8" fill="#6aaeff"/><text x="94" y="129" font-size="15" text-anchor="end" fill="#a9b7c6">mai 2018</text><text x="130" y="129" font-size="15" text-anchor="start" fill="#e6edf3">a equipe percebe: é 100%</text><circle cx="112" cy="158" r="8" fill="#c084fc"/><text x="94" y="163" font-size="15" text-anchor="end" fill="#a9b7c6">ago 2018</text><text x="130" y="163" font-size="15" text-anchor="start" fill="#e6edf3">a direção é avisada</text><circle cx="112" cy="192" r="8" fill="#fb8b8b"/><text x="94" y="197" font-size="15" text-anchor="end" fill="#a9b7c6">out 2018</text><text x="130" y="197" font-size="15" text-anchor="start" fill="#e6edf3">o número antigo é publicado</text><circle cx="112" cy="226" r="8" fill="#facc15"/><text x="94" y="231" font-size="15" text-anchor="end" fill="#a9b7c6">jan 2019</text><text x="130" y="231" font-size="15" text-anchor="start" fill="#e6edf3">correção; ações caem 39%</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="6s" repeatCount="indefinite" path="M112 34V226"/></circle><text x="130" y="84" font-size="15" text-anchor="start" fill="#a9b7c6">11 meses até ter certeza</text><text x="200" y="264" font-size="15" text-anchor="middle" fill="#e6edf3">Saber levou 11 meses. Contar levou mais 8.</text></svg>
```

A sequência ensina mais que o erro.

1. **Junho de 2017.** Uma auditoria interna examina os relatórios de capital, a pedido do regulador. Acha erros em outra carteira. Sobre os empréstimos com imóvel comercial, escreve que o banco foi "prudente" ao usar 50% [@metropra2021, p. 5].
2. **Maio de 2018.** Uma consultoria contratada para outro projeto desenha árvores de perguntas para classificar os empréstimos. Ao segui-las, pessoas de finanças e de risco percebem que o peso certo é 100%. A direção não é avisada dos detalhes [@metropra2021, p. 6].
3. **Agosto de 2018.** Alguém da equipe de risco leva a estimativa à direção: cerca de 900 milhões de libras a mais em ativos ponderados [@metropra2021, p. 7].
4. **Outubro de 2018.** O banco publica o número antigo, sem ressalva [@metrofca2022, p. 9].
5. **Janeiro de 2019.** O número correto sai. As ações caem 39% em um dia [@metrofca2022, p. 4].

O ajuste teve três partes: 563 milhões dos imóveis comerciais, 312 milhões de empréstimos a grandes locadores que estavam em 35% e deveriam estar em 100%, e cerca de 25 milhões de itens menores [@metropra2021, p. 8]. O banco nunca ficou abaixo do mínimo exigido [@metrofca2022, p. 7]. Pagou multas de 5,4 e 10 milhões de libras, e gastou mais de 15 milhões no conserto [@metropra2021, p. 1, 9] [@metrofca2022, p. 4].

Quatro lições de arquitetura, nesta ordem de importância.

**A interpretação é um dado, e precisa de dono.** O regulador registrou que as leituras da norma ficavam dentro de planilhas e papéis de trabalho, sem processo de revisão [@metropra2021, p. 12]. Uma regra de peso deveria ter autora, revisora, data e o artigo que a sustenta, como qualquer registro crítico.

**A captura não permitia acertar.** Os sistemas da ponta não guardavam tudo o que a regra pedia sobre o devedor e a garantia, e quem digitava não tinha sido treinado para isso [@metropra2021, p. 13]. A falha de interpretação e a falha de dado conviviam.

**O erro foi achado por quem fez as perguntas uma a uma.** A auditoria olhou o relatório. A árvore de decisão obrigou a percorrer a regra. É um argumento forte para escrever a norma como sequência de perguntas que uma pessoa de fora consiga seguir.

**Entre saber e avisar passaram três meses.** O problema apareceu em maio e chegou à direção em agosto. Nenhum cadastro encurta esse intervalo. Um caminho combinado para levar dúvidas até quem decide, sim.

::: limite Quem conta esta história, e o que ficou de fora
Os dois reguladores escrevem para justificar uma punição, e o banco aceitou um acordo com o primeiro. O tribunal examinou o caso de novo em 2025, a pedido de duas pessoas da antiga direção. Confirmou a responsabilidade delas por negligência, registrou que ninguém alegava desonestidade e **reduziu as multas** em um quarto [@tribunal2025, p. 1]. Também registrou o argumento da defesa de que o anúncio de janeiro trazia outras notícias ruins, o que impede atribuir a queda inteira ao erro de peso [@tribunal2025, p. 110].
:::

## Erros que se cancelam na soma
O segundo caso mostra o que o total esconde. Em 2019, o regulador prudencial inglês multou as operações britânicas do Citigroup em 43,9 milhões de libras. Uma revisão externa tinha achado 106 pontos nos relatórios de capital, liquidez, endividamento e filiais. Em uma das empresas, os ativos ponderados estavam 15,4 bilhões de dólares abaixo do correto, e o índice de capital principal caiu de 11,8% para 10,3% [@citi2019, p. 5].

O documento traz uma ressalva que muita citação do caso esquece. Mais da metade daquele valor vinha de dúvidas de interpretação já comunicadas ou defensáveis. Sem elas, a diferença era de 7,1 bilhões, e o índice ia a 11,0% [@citi2019, p. 5, nota 2]. E a liquidez estava **melhor** do que o relatado. O banco errava contra si mesmo e a favor de si mesmo ao mesmo tempo, e as empresas nunca ficaram abaixo do exigido.

A frase que interessa é outra: excessos em algumas partes dos relatórios compensavam faltas em outras [@citi2019, p. 5]. Dá para escrever por que isso engana. Seja $e_i$ o erro em cada contrato. O que o diretor vê é a soma dos erros com sinal; o que a equipe precisa consertar é a soma sem sinal.

$$ \left| \sum_i e_i \right| \;\le\; \sum_i |e_i| $$

A igualdade só acontece quando todos os erros vão para o mesmo lado. Fora disso, a distância entre os dois lados é o tamanho do problema que ninguém enxerga.

```svg alt="Três barras: 224 bilhões abaixo da linha, 120 acima e o resultado de 104 abaixo" legenda="Barras abaixo da linha são valores que faltavam; acima, valores a mais. A terceira é a única que aparece no total. Dados do estudo europeu; a soma de 344 é conta da aula."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M30 130H370" stroke="#94a3b8" stroke-width="2"/><rect x="50" y="130" width="70" height="112" fill="#fb8b8b"/><rect x="150" y="70" width="70" height="60" fill="#6aaeff"/><rect x="270" y="130" width="70" height="52" fill="#facc15"/><text x="85" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">faltando</text><text x="85" y="194" font-size="19" text-anchor="middle" fill="#14181d" font-weight="700">224</text><text x="185" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">sobrando</text><text x="185" y="106" font-size="19" text-anchor="middle" fill="#14181d" font-weight="700">120</text><text x="305" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">o que se vê</text><text x="305" y="163" font-size="19" text-anchor="middle" fill="#14181d" font-weight="700">104</text><path d="M232 130h22" stroke="#facc15" stroke-width="3"/><path d="M264 130l-11 -6v12z" fill="#facc15"/><text x="200" y="272" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">344 de erro viram 104 no total</text><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">bilhões de euros, dívidas de bancos</text></svg>
```

A pesquisa brasileira encontrou a mesma forma em outro assunto. Na dissertação que defendeu na UnB, Auriel Vasconcelos acompanhou contratos de crédito por doze meses para medir quanto os erros da nota de risco mexiam no capital. Foram 36 bases mensais, com cerca de 4 milhões de contratos cada uma. Em média, o capital calculado ficou 0,34% acima do que teria sido com a nota observada depois. Somando os erros sem deixar que se cancelassem, a diferença era de 0,79%, ou pouco mais de 1 bilhão de reais [@vasconcelos2022, p. 30-31]. A regra de provisão estudada ali foi substituída em 2025, então os valores são de outra época. A forma do resultado continua útil: publique os dois números.

Nos Estados Unidos, o mesmo grupo recebeu em 2024 uma multa de 75 milhões de dólares por não avançar o bastante em uma ordem de 2020. O regulador acrescentou uma falha curta e certeira: faltavam processos para acompanhar o **efeito** dos problemas de dados sobre os relatórios regulatórios [@occ2024, p. 3]. O banco nem admitiu nem negou os fatos. A frase descreve quase toda organização que mede a quantidade de erros e não a consequência deles.

## A prova existe, está arquivada e está inclinada
Até aqui, a prova era a solução. Falta examinar a prova. O laudo de avaliação é feito para um negócio que o vendedor, o comprador, o gerente e, muitas vezes, quem contratou o avaliador querem ver fechado.

Samuel Kruger e Gonzalo Maturana compararam laudos com um modelo estatístico de preços em financiamentos americanos vendidos a investidores entre 2001 e 2007. Os laudos ficaram, em média, quase 5% acima. Em dados internos de uma financeira, o laudo da compra era **exatamente igual** ao preço combinado em 45% dos casos e só ficava abaixo dele em 2% [@kruger2017, p. 3]. Um avaliador independente deveria errar para os dois lados. Os autores simularam explicações inocentes e concluíram que a inclinação era intencional.

Calem, Lambie-Hanson e Nakamura encontraram o mesmo desenho em outras duas bases: menos de 10% dos laudos abaixo do preço, contra cerca de metade que se esperaria [@calem2017, p. 2]. A explicação deles é menos moral e mais incômoda. Um laudo baixo derruba o negócio para todos, então o número perde informação sem que ninguém precise combinar nada.

Volte aos degraus. Uma dívida de 84 com imóvel que vale 100 tem relação de 84%, e o peso é 40%. Um laudo 5% mais alto diz 105, a relação vira 80%, e o peso cai para 30%. O capital encolheu um quarto, e todos os documentos estão em ordem.

```svg alt="Escada de pesos de 20 a 70 por cento conforme a dívida cresce. Um ponto em 84 por cento, peso 40, desce para 80 por cento, peso 30" legenda="A linha azul é a tabela do art. 50. O ponto vermelho é o contrato com o valor verdadeiro. Um laudo 5% maior leva o mesmo contrato ao ponto verde, um degrau abaixo."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M50 36V210H386" fill="none" stroke="#64748b" stroke-width="2"/><path d="M50.0 166.0V166.0H97V155.0H144V144.0H238V122.0H285V99.99999999999999H332V56.0H379" fill="none" stroke="#6aaeff" stroke-width="4"/><text x="44" y="171.0" font-size="15" text-anchor="end" fill="#a9b7c6">20%</text><text x="44" y="149.0" font-size="15" text-anchor="end" fill="#a9b7c6">30%</text><text x="44" y="127.0" font-size="15" text-anchor="end" fill="#a9b7c6">40%</text><text x="44" y="104.99999999999999" font-size="15" text-anchor="end" fill="#a9b7c6">50%</text><text x="44" y="61.0" font-size="15" text-anchor="end" fill="#a9b7c6">70%</text><text x="144" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">60%</text><text x="238" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">80%</text><text x="332" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><circle cx="257" cy="122.0" r="7" fill="#fb8b8b"/><circle cx="235" cy="144.0" r="7" fill="#34d399"/><path d="M257 130.0Q259 166.0 244 150.0" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="5 4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M257 130.0Q259 166.0 244 150.0"/></circle><text x="150" y="70" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">valor real: 84%</text><path d="M205 76L251 116.0" stroke="#fb8b8b" stroke-width="1.5"/><text x="136" y="190" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">laudo 5% maior: 80%</text><path d="M216 180L228 150.0" stroke="#34d399" stroke-width="1.5"/><text x="210" y="258" font-size="15" text-anchor="middle" fill="#e6edf3">dívida dividida pela avaliação</text><text x="50" y="24" font-size="15" text-anchor="start" fill="#e6edf3">peso</text></svg>
```

O caso mostra o limite do verbo "validar". Conferir se o laudo existe, tem assinatura e está no prazo é controle de **forma**. Para testar o **conteúdo**, é preciso uma segunda fonte que não ganhe com o negócio: um modelo estatístico, uma amostra reavaliada, a comparação entre avaliadores. São estudos americanos, de um mercado com regras próprias. Não encontramos, nesta busca, medida equivalente para o Brasil. A norma brasileira pede que a avaliação seja independente da concessão do crédito [@bcb229, art. 49, § 1º, V], o que ataca a causa. Se ataca o bastante, é uma pergunta para os dados do seu banco.

## Quando o próprio banco escolhe a régua
O laudo é um caso particular de algo maior. O capital custa, e quem calcula o risco é quem paga. Dois estudos cuidadosos mediram a consequência.

Markus Behn, Rainer Haselmann e Vikrant Vig usaram a chegada dos modelos internos à Alemanha, em 2007. Eles compararam empréstimos **à mesma empresa** calculados com modelo próprio e com a tabela padrão. Nos primeiros, o peso saía menor, e a inadimplência real, maior. A pista mais reveladora estava no preço: os bancos cobravam juros **mais altos** nesses mesmos empréstimos. Ou seja, sabiam do risco que o relatório não mostrava [@behn2022]. A leitura aqui é da versão de 2016, com 1.603 bancos, dos quais 45 usavam modelos.

Matthew Plosser e João Santos olharam grandes empréstimos feitos em grupo por vários bancos nos Estados Unidos. Todos avaliavam o mesmo devedor na mesma data. Os bancos com menos capital davam notas de risco mais baixas, e a diferença era maior em créditos grandes, arriscados e difíceis de examinar por fora [@plosser2018]. Lemos a versão de 2014 do banco central de Nova York.

Um estudo do Banco de Compensações Internacionais tempera a conclusão. Com dados de 65 bancos grandes entre 2009 e 2022, a perda estimada não acompanhou bem a perda real ao longo do tempo. Ela foi boa, porém, para **ordenar** os bancos do menos para o mais arriscado [@birn2023]. O período é mais recente, e a supervisão ficou mais dura. Os três resultados cabem juntos: o modelo interno costuma acertar a fila e errar a altura.

Para quem desenha sistemas, a lição é de governança. O número que reduz o custo de uma área não pode ser produzido, conferido e corrigido só por ela. E existe um teste barato, tirado do estudo alemão: compare o risco que o banco **relata** com o juro que ele **cobra**. Se dois contratos têm o mesmo peso e preços muito diferentes, alguém sabe algo que o cadastro não sabe.

## Uma boa garantia não faz ninguém pagar em dia
O Banco Alameda pode sair desta aula acreditando que garantia registrada é crédito seguro. Os estudos brasileiros recomendam cautela.

Matheus Paiva e Fernanda Alves da Silva analisaram cerca de 1.500 contratos de capital de giro de micro e pequenas empresas, de 2019, em uma instituição. A exigência de garantia **não** teve efeito significativo sobre atraso e inadimplência. A nota de risco e a taxa de juros tiveram [@paiva2026, p. 1-2]. Os autores falam em banco preguiçoso, aquele que confia na garantia e analisa mal o cliente.

Juliano Assunção, Efraim Benmelech e Fernando Silva estudaram a lei de 2004 que facilitou a venda de carros retomados. Antes, o banco levava em média mais de dois anos entre retomar e vender. Com a lei, os empréstimos ficaram maiores, mais longos e com spread menor, e chegaram a pessoas de renda menor e autônomas. A inadimplência **subiu** [@assuncao2013, p. 1-2].

Parece contradição e não é. A garantia reduz o que o banco **perde quando** alguém deixa de pagar. Ela não reduz, por si, a **chance** de alguém deixar de pagar, e pode aumentá-la, porque permite emprestar a quem antes ouviria não. O primeiro estudo mede a chance, com dados de uma instituição só e sem separar causa de escolha: o banco talvez peça garantia justamente de quem parece pior. O segundo mede uma mudança de lei, com grupo de comparação, em um banco grande.

Na conta do capital padronizada, o peso menor vem do segundo efeito, a perda. Na decisão de crédito, o primeiro conta tanto quanto. Se o sistema só mostra a garantia, a analista perde de vista a pessoa.

## Quem paga pelo arquivo que o banco perdeu
Três efeitos sobre pessoas costumam ficar fora do projeto.

**O cliente paga por um erro que não vê.** O contrato B tem os papéis em ordem, entregues na data certa. O banco não registrou. Se o preço da renovação embute o peso cheio, a empresa paga por uma falha de quem lhe vende. Uma regra decente é separar as duas causas: pendência do cliente pode ir ao preço; pendência do banco, não. Isso exige que o cadastro guarde **de quem** é a pendência.

**A prova custa mais para quem tem menos papel.** O "habite-se" existe onde a prefeitura o emitiu. Em uma casa sem ele, dada em garantia por alguém que paga com o salário, o peso pode sair dos 30% do imóvel para os 75% do varejo, pela mesma dívida e pela mesma renda. A exigência tem razão de ser: sem documento, vender o imóvel é difícil. O efeito de afastar do crédito barato quem mora onde o papel não chegou também é real. Esta leitura é da aula; não encontramos estudo que meça o tamanho dela no Brasil.

**Liberar capital sem reduzir risco deixa o banco mais fino.** Quando a garantia sempre existiu e só faltava o registro, o desconto é justo. A soma, porém, é a mesma carteira apoiada em menos dinheiro dos sócios. Se o projeto é medido só por capital liberado, a equipe aprende a procurar descontos. O resultado agregado é um banco com o mesmo risco e menos folga, e quem está do outro lado da folga são os depositantes e, no limite, todo mundo. O mecanismo é o de [aula:goodhart].

::: debate Consertar na origem ou montar uma camada central?
**A favor da camada central:** existe um lugar para conferir, a regra é aplicada uma vez, e o prazo é de meses. Entre os bancos avaliados pelo Comitê, alguns melhoraram com repositórios centrais e menos sistemas [@bcbs2023, p. 4].

**A favor da origem:** quem corrige no fim corrige todo mês. A captura que não pergunta se o imóvel gera renda vai continuar sem saber, e a camada central vai adivinhar com capricho. No caso inglês, a falta estava na ponta [@metropra2021, p. 13].

**Onde cada uma tem razão:** a camada central serve para **ver** e para calcular com a mesma regra. O conserto pertence à origem. Um sinal de que a camada virou muleta: a lista de correções tem os mesmos campos há três trimestres. A decisão do Banco Alameda só é boa se o cadastro devolver a pendência a quem criou o contrato.
:::

# agora
## Exercícios, da leitura de um campo à decisão de um comitê

::: exercicio 1. Falta, falsidade, interpretação ou ligação?
Classifique a origem de cada erro e diga quem deveria consertar: (a) o laudo de um galpão traz a data de um feriado em que o avaliador não trabalhou; (b) o sistema dá peso de imóvel residencial a um apartamento usado como consultório; (c) dois sócios da mesma empresa têm limites separados e ninguém somou; (d) 40 contratos não têm o campo "depende da renda do imóvel".
:::

::: solucao
(a) **Falsidade**, até prova em contrário. O documento existe e um fato nele não pode ser verdadeiro. Quem conserta é a área que contrata avaliadores, e o conserto inclui rever outros laudos da mesma pessoa. (b) Pode ser **falsidade**, se alguém registrou "residencial", ou **interpretação**, se alguém leu que o tipo do prédio decide sozinho. A norma olha a natureza do imóvel e a aderência às leis de ocupação. Pergunte antes de acusar. (c) **Ligação**. Quem conserta é o cadastro de clientes. (d) **Falta**. Quem conserta é a análise de crédito, na origem.

O item (b) é o mais instrutivo. O mesmo sintoma tem duas causas, e cada uma pede um conserto.
:::

::: exercicio 2. O peso de reserva
Um banco programou: "se faltar documento do imóvel, peso de 100%". Dê um caso em que isso mostra capital demais, um em que mostra capital de menos, e reescreva a regra.
:::

::: solucao
**Demais:** pessoa física, paga com o salário, dívida total pequena. Sem o documento, o peso do cliente é o de varejo, 75% [@bcb229, art. 46 e 54, § 3º]. Usar 100% é mais prudente que a norma.

**De menos:** empréstimo para um prédio de escritórios que será pago com os aluguéis. Sem cumprir os requisitos e com dependência do dinheiro do imóvel, a regra é 150% [@bcb229, art. 54]. Usar 100% subestima.

**Reescrita:** "Se faltar documento, supor que o requisito não foi cumprido e aplicar o peso que a norma dá a esse caso. Se também faltar a informação sobre dependência, supor que há dependência." A regra passa a usar o pior caso compatível com o que se sabe, que é o que o teorema exige.
:::

::: exercicio 3. Os dois totais
Seis contratos têm estes erros no ponderado, em milhões: +12, −15, +8, −6, +3, −4. Calcule o erro que o diretor vê e o erro que a equipe precisa tratar. O que você escreve no relatório?
:::

::: solucao
Com sinal: $12 - 15 + 8 - 6 + 3 - 4 = -2$. Sem sinal: $12 + 15 + 8 + 6 + 3 + 4 = 48$. O total está quase certo por sorte, e há 48 milhões classificados de modo errado.

No relatório: "O ponderado está 2 milhões abaixo do correto. Há 48 milhões de erros que se compensam: 25 a menos e 23 a mais". As duas parcelas permitem investigar se há inclinação. Aqui estão equilibradas, o que sugere descuido, e não interesse. Com seis contratos, é uma suspeita, e não uma conclusão.
:::

::: exercicio 4. A amostra que voltou limpa
A auditoria sorteou 100 contratos de 20 mil, não achou erro e concluiu: "a base está correta". Escreva a frase certa. Depois, diga por que ela pode não servir para o capital.
:::

::: solucao
O limite de 95% é $1 - 0{,}05^{1/100} \approx 2{,}95\%$. A frase: "Com 95% de confiança, menos de 3% dos contratos têm um erro que esta conferência saberia reconhecer". São até 590 contratos.

Não serve para o capital por três razões. O sorteio foi por contrato, e poucos contratos grandes podem concentrar o valor. A conferência só acha o que o roteiro procura, e uma leitura errada da regra passa. E a taxa não diz o tamanho nem o sinal dos erros. O conserto: conferir todos os contratos acima de certo valor, sortear o resto com chance proporcional ao valor e pedir que alguém de fora reescreva a regra a partir da norma.
:::

::: exercicio 5. Uma prova curta
Mostre que, se o peso é uma função em degraus da razão $L = D/A$ (dívida sobre avaliação), e a avaliação verdadeira $A$ foi inflada em uma fração $\beta > 0$, o peso calculado nunca é maior que o correto. Diga em que intervalo de $L$ verdadeiro o peso cai de 40% para 30%.
:::

::: solucao
A razão calculada é $L' = D/(A(1+\beta)) = L/(1+\beta) < L$. O peso $w$ não diminui quando $L$ aumenta, porque os degraus sobem. Logo $w(L') \le w(L)$, como se queria.

O peso é 40% para $0{,}8 < L \le 0{,}9$ e 30% para $0{,}6 < L' \le 0{,}8$. A queda acontece quando $L > 0{,}8$ e $L/(1+\beta) \le 0{,}8$, ou seja, $0{,}8 < L \le 0{,}8(1+\beta)$. Com $\beta = 5\%$, é o intervalo de 80% a 84%. A largura cresce com $\beta$. É por isso que uma inclinação pequena, espalhada por muitos contratos encostados no degrau, tem efeito grande.
:::

## Um caso de qualificação: o comitê das três semanas
::: exercicio 6. Decida com informação que se contradiz
A cooperativa de crédito Ipê, fictícia, tem índice de capital de 11,2% e limite interno de 11,0%. O ponderado é de 10 bilhões. Faltam três semanas para o fechamento. Você recebe quatro papéis:

1. **Dados:** 1,2 bilhão em financiamentos de moradia está com peso de 75% por falta de documento. A equipe acredita que 70% deles têm o papel em alguma agência e iriam a 30%.
2. **Auditoria:** em uma amostra de 80 contratos de imóvel comercial, 12 tinham aluguel como fonte de pagamento e estavam marcados como "sem dependência". A carteira soma 900 milhões, com peso médio de 60%. Com dependência, os contratos da amostra iriam para 90%.
3. **Comercial:** pede aprovação para emprestar mais 300 milhões, com peso de 100%, "já que o projeto de documentos vai liberar capital".
4. **Avaliação:** um terço dos laudos de moradia do último ano deu uma relação entre 79% e 80%.

O comitê quer uma recomendação de uma página. Há mais de uma resposta defensável.
:::

::: solucao Uma resposta defensável, comentada
**Primeiro, as contas.** O capital é 11,2% de 10 bilhões: 1.120 milhões.

- Papel 1, se tudo der certo: $1.200 \times 70\% \times (75\% - 30\%) = 378$ milhões a menos no ponderado.
- Papel 2, estendendo a amostra: $12/80 = 15\%$. Sobre 900 milhões são 135 milhões, que sobem 30 pontos: cerca de 40 milhões a mais.
- Papel 3: 300 milhões a mais.

| Cenário | Ponderado | Índice |
|---|---|---|
| Hoje, como relatado | 10.000 | 11,20% |
| Só o erro da auditoria | 10.040 | 11,15% |
| Erro da auditoria e o empréstimo novo | 10.340 | 10,83% |
| Tudo, com os documentos | 9.962 | 11,24% |

**A decisão.** Corrigir já o papel 2, porque é um erro conhecido, e a favor de quem relata. Não aprovar os 300 milhões agora: sem os documentos, o índice fica abaixo do limite interno. Aprovar em parcelas, ligadas ao ponderado **comprovado** a cada semana. Começar os documentos pelos contratos de maior valor. Sortear 60 contratos entre os que deram relação de 79% a 80% e pedir uma segunda avaliação.

**O que essa resposta admite não saber.** Os 70% são crença, e não medida; uma amostra de 50 pastas na primeira semana troca crença por número. O 15% da auditoria tem margem larga: com 80 contratos, algo entre 8% e 25% é plausível. E a amostra é por contrato, não por valor.

**Outra resposta defensável.** Aprovar uma parte pequena já, por exemplo 50 milhões, se a cooperativa perder clientes bons com a espera. O índice iria a 11,1%, ainda acima do limite. Quem escolhe isso precisa dizer qual gatilho interrompe a liberação.

**Respostas que não passam.** Usar o ganho esperado dos documentos para cobrir o empréstimo. Deixar o papel 2 para o trimestre seguinte "porque é pequeno". Tratar o papel 4 como prova de fraude: a concentração também surge quando o cliente escolhe a entrada para cair no degrau, como na maioria dos financiamentos americanos.

**Critérios de correção (10 pontos).** Contas certas e com sinal (2). Separação entre fato, estimativa e crença (2). Correção imediata do erro que favorece o relato (2). Condição mensurável para o empréstimo (2). Tratamento do papel 4 como hipótese a testar, sem acusação (1). Uma frase dizendo quem é afetado se a escolha estiver errada (1).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em uma instituição, o erro de cadastro de garantias é neutro ou favorece o peso menor?

**Método.** Sorteie 300 contratos com chance proporcional ao valor, em três grupos: logo abaixo de um degrau, logo acima e longe dos degraus. Duas pessoas, sem ver o peso atual, preenchem os campos a partir dos documentos originais. Compare o peso refeito com o relatado, com sinal.

**Dado.** Documentos internos, com acesso autorizado e nomes removidos. Não é preciso saber quem é o cliente.

**Previsão que pode dar errado.** Se o erro for descuido, os sinais se equilibram nos três grupos. Se houver interesse, os erros a favor do banco se concentram logo abaixo do degrau.

**Ameaças à validade.** Contratos sem documento não podem ser refeitos, e talvez sejam os piores: conte-os à parte e refaça a conta supondo o pior caso. As duas pessoas podem errar juntas; meça a concordância entre elas. Uma instituição não representa as outras. E o resultado pode ser usado para culpar pessoas, então combine antes que ele serve para mudar o processo.

# lembrar
## O que está em disputa hoje
**O peso deve seguir o risco de perto, ou ser simples?** Regra sensível pede muitos dados, e cada dado é uma chance de erro ou de escolha. Behn, Haselmann e Vig concluem que regras mais simples podem funcionar melhor quando a complexidade é difícil de fiscalizar [@behn2022]. Do outro lado, peso único trata igual o imóvel meio pago e o imóvel financiado por inteiro. A tabela brasileira fica no meio: tem muitos degraus, e o banco que usa a abordagem padronizada não escolhe a altura deles.

**O regulador deve cobrar capital por dado ruim?** O Comitê de Basileia sugere que supervisores considerem medidas mais fortes, entre elas exigência extra de capital, quando o problema de dados não anda [@bcbs2023, p. 10]. O argumento contrário é prático: capital a mais cobre a perda e não conserta o cadastro. O argumento a favor é que o conserto só entra no orçamento quando tem preço.

**A solução é de cada banco ou de todos?** O estudo europeu propõe uma lista comum de grandes devedores já classificados, para que 379 bancos não respondam a mesma pergunta 379 vezes [@bouetiez2026, p. 8, 29]. Um devedor do estudo recebeu quatro classificações diferentes. Uma lista comum acaba com isso, e cria um ponto em que um erro atinge todo mundo de uma vez.

## Quatro perguntas abertas e como investigar cada uma
::: aberto Quanto do ponderado, no Brasil, muda quando o dado é corrigido?
O estudo europeu olha classificação de setor, em grandes exposições, e se diz um limite inferior. O autor afirma que não conhece trabalho anterior sobre o tema [@bouetiez2026, p. 4]. Não encontramos, nesta busca, medida equivalente para o Brasil.

**Como investigar:** o mesmo devedor aparece em vários bancos no sistema de informações de crédito. Comparar como cada um o descreve daria a mesma medida. **Dado:** só o Banco Central o tem por devedor. **Ameaça:** discordância mostra que alguém errou, e não quem.
:::

::: aberto Achado grave de dados causa capital maior, ou os dois vêm da mesma fraqueza?
Beyer e Kund pedem que o resultado seja testado em outros países e outras regras [@beyer2026, p. 20]. A dúvida de causa continua: um banco mal administrado pode ter dado ruim **e** modelo ruim.

**Como investigar:** comparar bancos parecidos antes e depois de um programa de dados com data imposta de fora. **Ameaça:** programas raramente são impostos ao acaso; quem recebe a ordem já estava pior.
:::

::: aberto Registro de garantia barateia o crédito de quem é pequeno?
Os sete países de Love, Martínez Pería e Singh sugerem que sim para o acesso, com alguma evidência de efeito maior nas empresas menores [@love2015, p. 4]. Falta separar o efeito do **registro** do efeito das leis que mudaram junto.

**Como investigar:** usar a entrada escalonada de tipos de recebível em um registro nacional. **Dado:** taxas por contrato. **Ameaça:** as lojas que registram primeiro podem ser as mais organizadas.
:::

::: aberto Uma segunda avaliação por modelo reduz a inclinação do laudo?
Kruger e Maturana usam modelos estatísticos para **detectar** a inclinação. Não sabemos se avisar o avaliador de que haverá comparação muda o comportamento dele, ou se ele aprende a acertar o modelo.

**Como investigar:** um experimento em que metade dos laudos, por sorteio, é comparada com um modelo e o avaliador sabe disso. **Ameaça:** o modelo também erra, e erra mais onde há poucas vendas, em geral nos bairros com menos dados.
:::

## Leve isto para a segunda-feira
Uma folha com oito perguntas, na ordem em que costumam render mais. Leve-a para quem calcula o capital, e ouça antes de propor sistema.

1. Se eu apagar este campo, o capital sobe ou desce?
2. Que artigo da norma sustenta este peso, quem o leu e quem revisou a leitura?
3. Qual é o peso de reserva em cada caso, e ele é mesmo o pior?
4. Quanto do ponderado está sem prova, em dinheiro?
5. Qual é o erro com sinal, e qual é o erro sem sinal?
6. Quantos contratos estão a um ponto de um degrau?
7. Esta pendência é do cliente ou nossa, e quem está pagando por ela?
8. O capital é a nossa restrição hoje? Quem confirma?

**Quando não usar esta aula.** Se o banco tem folga de capital e a carteira é pequena, conserte o dado pela decisão de crédito, que é onde está o valor. Se a garantia não é aceita pela norma, não prometa peso menor. Se faltam poucos contratos, uma pessoa cuidadosa e uma planilha com histórico resolvem antes de qualquer projeto.

**O que mudaria a conclusão.** Se uma medida brasileira mostrasse que a maior parte da diferença vem de interpretação, o dinheiro deveria ir para a revisão das regras, e não para o cadastro. Se mostrasse que vem de laudos, deveria ir para a segunda fonte de valor. A pergunta "qual dos quatro erros é o nosso?" vem antes da escolha do sistema.

Esta aula explica como a conta funciona. Ela não substitui a área de capital, a jurídica nem a contábil do seu banco. Antes de aplicar um peso, confirme a redação vigente da norma e peça a revisão de quem responde por ela.
