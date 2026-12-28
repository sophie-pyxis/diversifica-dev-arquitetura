# ideia
## Pântano é um lago onde o dado entra e não consegue mais sair
A primeira passada deu a causa: guardar ficou barato, e explicar ficou para depois. Falta uma definição que permita dizer se um lago específico já virou pântano. A palavra circula há mais de dez anos e quase sempre como xingamento.

O **lago de dados** foi proposto em 2010 por James Dixon, então diretor de tecnologia de uma empresa de software de análise. A imagem era a de um grande corpo de água em estado natural, em contraste com a água engarrafada de um depósito já organizado [@gahi2026, p. 1]. Quatro anos depois, a consultoria Gartner avisou que, sem metadados e sem governança, o lago viraria pântano: ninguém saberia o significado, a qualidade nem a origem do que estava lá dentro [@hai2023, p. 3]. **Metadado** é o dado que descreve outro dado: dono, sentido, origem, data, prazo.

Pegdwendé Sawadogo e Jérôme Darmont, que revisaram a literatura técnica, dão a versão mais seca: no pântano, os dados entram e nunca mais podem ser extraídos. Os dois observam também que, até onde sabiam, não havia modo objetivo de medir a eficiência de um sistema de metadados de lago [@sawadogo2020, p. 18].

::: definicao Pântano, como esta aula o usa
Um acervo em que, para boa parte dos conjuntos guardados, **descobrir se um dado serve custa mais do que buscá-lo de novo na origem**. O critério é a comparação entre dois custos, e não o tamanho, a tecnologia ou a feiura dos nomes. A formulação é da aula.
:::

A definição tem três consequências. Um lago enorme pode ser limpo, e um com doze tabelas pode ser um pântano. O mesmo lago pode ser claro para quem o encheu e turvo para quem chegou ontem. E o pântano pode piorar sem que ninguém ponha nada nele: quando a pessoa que sabia vai embora, o custo de descobrir sobe naquele dia.

## A primeira régua com números ainda não foi testada
Em 2026, Youssef Gahi, pesquisador no Marrocos, propôs uma definição que se pode medir. O lago seria um pântano se tivesse três ou mais destes seis sinais [@gahi2026, p. 7]:

| Sinal | Limite proposto |
|---|---|
| Conjuntos sem responsável | mais de 50% |
| Campos obrigatórios preenchidos | menos de 40% |
| Conjuntos sem uso nos últimos 90 dias | mais de 40% |
| Origem dos fluxos críticos | sem registro |
| Conjuntos duplicados | mais de 20% |
| Checagem automática na entrada | ausente |

A proposta ajuda porque troca adjetivo por contagem. Leia-a com duas cautelas. O próprio autor diz que os limites são hipóteses ainda não validadas e que a tendência ao longo dos trimestres informa mais do que o corte [@gahi2026, p. 5, 7]. E um dos sinais repete o erro de Gil: contar conjuntos parados sem perguntar por quê.

O trabalho reúne 64 fontes, das quais 16 são acadêmicas revisadas por pares, e um caderno com quase quinhentas anotações de campo do autor, feitas em bancos e telefonia no Marrocos e na África Ocidental [@gahi2026, p. 4]. É um olhar raro de fora do eixo dos Estados Unidos e da Europa. É também a memória de alguém que participava dos projetos, e o texto reconhece isso. As porcentagens de fracasso que ele cita, como "60% a 85% dos projetos", vêm de consultorias que não mostram o método. O autor as lista com essa ressalva [@gahi2026, p. 2]. Não as leve para um slide.

## O dado escuro mostra que o problema não nasceu com o lago
A ciência tem outro nome para a mesma coisa. Björn Schembera e Juan Durán chamam de **dado escuro** o que está guardado e disponível, mas de cuja existência quem poderia usar não sabe [@schembera2019, p. 3]. Eles contaram o que havia no arquivo em fita do centro de supercomputação de Stuttgart, na Alemanha, em dezembro de 2017.

De 262 contas, 57 eram de pessoas já desligadas e 72 estavam inativas havia cinco anos. Somadas, davam 49,2% das contas. O volume que elas deixaram, 669 terabytes, era 3,41% do total [@schembera2019, p. 8-11].

```svg alt="Duas barras horizontais. Em contas, 49,2 por cento está em amarelo, de pessoas desligadas ou inativas. Em espaço na fita, só 3,4 por cento está em amarelo" legenda="O mesmo acervo, medido em duas unidades. Por contas, metade não tem quem responda. Por espaço, quase nada. Stuttgart, dezembro de 2017, dados de Schembera e Durán."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="16" y="50" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">contas</text><rect x="16" y="62" width="368" height="34" rx="6" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="16" y="62" width="181" height="34" rx="6" fill="#facc15"/><text x="209.05599999999998" y="85" font-size="18" text-anchor="start" fill="#e6edf3" font-weight="700">49,2%</text><text x="16" y="142" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">espaço na fita</text><rect x="16" y="154" width="368" height="34" rx="6" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="16" y="154" width="13" height="34" rx="6" fill="#facc15"/><text x="40.5488" y="177" font-size="18" text-anchor="start" fill="#e6edf3" font-weight="700">3,4%</text><text x="200" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">amarelo: ninguém para responder</text></svg>
```

Guarde o contraste, porque ele muda a conversa com quem paga. Medido em **contas**, metade do acervo não tinha quem respondesse. Medido em **bytes**, era quase nada. Quem procura justificar a limpeza pela economia de disco pode ouvir, com razão, que não compensa. O custo do pântano está no tempo de quem procura, no risco do que ninguém sabe que guarda e na decisão tomada com a tabela errada. É um centro só, com um tipo de usuário bem particular, e a proporção do seu lago será outra. A pergunta serve para qualquer um: por qual unidade você está medindo?

## O Brasil já conhecia este pântano em papel
Muito antes do primeiro lago, arquivistas brasileiros lidavam com a **massa documental acumulada**: caixas transferidas para um depósito sem classificação, sem avaliação e sem prazo. Cleuter Nascimento estudou o fenômeno na Polícia Militar do Distrito Federal, em dissertação na Universidade de Brasília. O diagnóstico registrou cerca de 8.335 metros lineares de documentos. Depois de um esforço de eliminação feito por comissão, tinham saído 659 metros, ou 8% [@nascimento2025, p. 91-93].

O mecanismo que ele descreve é o do lago. Na falta de classificação, o documento sai do setor quando deixa de ser útil ali e vai para o repositório; a massa se forma por baixa consulta e prazo vencido [@nascimento2025, p. 60-61]. A conclusão liga as duas pontas: o acúmulo persiste onde o programa de gestão de documentos não existe ou não funciona [@nascimento2025, p. 27]. O estudo é um caso, centrado em papel.

Raquel Valentim, da Universidade Federal Fluminense, levou a ideia para o digital. Segundo o resumo do artigo dela, o problema migrou de ambiente, e no digital os danos vão da dificuldade de achar a informação até a perda permanente [@valentim2023].

O parentesco traz um presente. A arquivologia resolveu, por escrito e com lei, a pergunta em que as equipes de dados travam: quem pode mandar eliminar, com que aviso e com que registro. Voltaremos a isso.

## Descrever é um trabalho que beneficia outra pessoa
Por que ninguém descreve, se todo mundo reclama? A economia tem uma explicação que não depende de preguiça. Quem escreve a descrição paga o custo hoje. Quem ganha é outra pessoa, em outro setor, daqui a meses. Chama-se isso de **externalidade**: um efeito que cai sobre quem não participou da decisão. Quando o benefício é dos outros, faz-se menos do que conviria ao conjunto.

O pântano, visto assim, é o resultado de muitas decisões razoáveis. A autora da tmp_final_v3 tinha pressa e economizou dez minutos. Do ponto de vista dela, a conta fechou.

A explicação aponta três consertos possíveis, e é bom reconhecer qual deles sua organização está tentando:

1. **Fazer quem produz pagar**, com uma regra de entrada. É a escolha da secretaria.
2. **Fazer o benefício voltar a quem produz**, por exemplo, com menos perguntas repetidas no telefone.
3. **Baratear a descrição**, colhendo sozinho o que a máquina consegue ver.

## A organização esquece mais depressa do que conta
Economistas mediram o esquecimento onde menos se esperava, na indústria. Quem fabrica muito aprende a fabricar melhor, e supunha-se que esse saber se acumulasse. Linda Argote, Sara Beckman e Dennis Epple acompanharam a produção em várias organizações e concluíram que o conhecimento adquirido **se deprecia depressa**. A quantidade total já produzida, usada como medida do que se sabe, exagera bastante o que ficou [@argote1990].

Pablo de Holan e Nelson Phillips estudaram alianças internacionais e propuseram uma tipologia do esquecimento nas organizações [@holan2004]. Dos dois trabalhos lemos o resumo. A ideia que tiramos deles para o lago é nossa: há dois esquecimentos, e o pântano troca um pelo outro. Esquecer **sem querer** é perder o que "rep" significa. Esquecer **de propósito** é descartar o que já serviu. O pântano esquece o sentido, que devia guardar, e guarda os bytes, que devia soltar.

O tamanho do acervo, por isso, engana do mesmo jeito que a produção acumulada. "Temos doze anos de dados" descreve o disco. O que a organização sabe sobre esses doze anos pode caber em três pessoas.

## Uma teoria rival: descrição perfeita também não resolve
Paul Edwards e colegas acompanharam grandes projetos de ciência ambiental e viram algo que incomoda os três consertos. Segundo o resumo do estudo, descrições muito úteis eram improvisadas, incompletas e mutáveis. Eles propõem olhar o metadado como um **processo de comunicação** entre pessoas, e não só como um produto acabado; os produtos quase sempre precisam desse processo ao lado [@edwards2011].

A diferença é prática. Se a ficha é um produto, o pântano se resolve preenchendo campos. Se ela é parte de uma conversa, o campo mais importante é o que diz **com quem falar**, e uma ficha de três linhas com uma pessoa viva atrás vale mais que uma de trinta sem ninguém. A copia_onibus tinha descrição, e a descrição não foi suficiente.

Esta aula fica no meio. A ficha segura o que não pode depender da memória. A dona responde o que a ficha não previu.

## Quem deve decidir o que some? Um século de discussão
A pergunta que trava a reunião de Gil dividiu os arquivistas desde 1922. A dissertação de Rubens Guimarães, na Universidade de Brasília, refaz o percurso.

**O inglês Hilary Jenkinson** dizia que destruir não era função do arquivista. A escolha cabia a quem produziu o documento, e só era segura por inteiro no caso de cópias idênticas [@guimaraes2018, p. 34, 38].

**O americano Theodore Schellenberg**, nos anos 1950, separou dois valores. O **primário** é o uso administrativo, legal ou fiscal para quem produziu. O **secundário** é o uso como prova ou informação para outras pessoas [@guimaraes2018, p. 35]. Quem produz conhece o primeiro e costuma ignorar o segundo.

**O alemão Hans Booms**, em 1972, tirou a decisão dos dois: os documentos deveriam ser avaliados por critérios da época em que nasceram, refletindo as demandas de todos os setores da sociedade [@guimaraes2018, p. 35-36].

**Angelika Menne-Haritz**, já diante do documento eletrônico, trocou o motivo. O que torna a avaliação urgente, para ela, não é quantidade, espaço nem custo. É a necessidade de **reduzir a redundância**, para que se consiga achar e interpretar [@guimaraes2018, p. 39].

| Escola | Quem decide | No lago da secretaria |
|---|---|---|
| Jenkinson | Quem produziu | Caio decide sobre a merenda |
| Schellenberg | Quem produziu, e depois quem olha pelos outros | Caio diz se ainda usa; uma pessoa de fora pergunta quem mais usaria |
| Booms | Critério social, e não o do órgão | A lista de transporte pode importar às famílias |
| Menne-Haritz | A clareza do conjunto | A copia_onibus sai porque confunde, e não porque ocupa |

Cada escola enxerga um erro diferente. Só com Jenkinson, Gil teria apagado a copia_onibus quando o colega mudou de área, porque ninguém mais respondia por ela. A regra desta aula segue Schellenberg, com duas perguntas em vez de uma, e fica com o motivo de Menne-Haritz: limpa-se para achar, e não para economizar disco.

## O que fica com as aulas vizinhas
| Pergunta | Onde está |
|---|---|
| Que camadas um lago deve ter? | [aula:medallion] |
| Como funciona um catálogo por dentro? | [aula:catalogo] |
| Quanto custa guardar o que ninguém lê? | [aula:classearmaz] |
| O que faz a dona, o custodiante e o produto? | [aula:papeldado] |
| O dado chega a tempo e com qualidade? | [aula:metricadado] |
| O que fazer com o painel que ninguém abre? | [aula:vaidade] |

Aqui a pergunta é uma: como um acervo perde a memória, e como devolvê-la sem apagar o que não podia sumir.

# imagine
## O congelador acerta na etiqueta e engana no preço
A pensão mostra bem o ponto central: a dúvida paralisa. Ninguém come o molho e ninguém o joga fora, e o pote continua ocupando lugar. Um acervo sem descrição trava as duas saídas ao mesmo tempo, o uso e o descarte.

A comparação engana em três pontos.

**O congelador enche.** Quando não cabe mais nada, alguém é obrigado a decidir. O lago não enche. A falta de um limite que doa é o que permite adiar por anos, e por isso o prazo precisa ser escrito: ele substitui a porta que não fecha.

**Comida estragada cheira.** O dado errado tem a mesma cara do dado certo. Uma tabela de matrículas de 2019 abre, soma e gera gráfico em 2026 sem nenhum aviso.

**O pote é um só.** Dado se copia. Quando Gil arquiva a copia_onibus, pode haver mais três, com outros nomes, em outros lugares. Jogar fora um pote resolve o pote. Apagar uma tabela resolve uma tabela.

A história esconde ainda quem são os moradores. No congelador, o molho é de quem cozinhou. Na tmp_final_v3, os endereços são dos alunos, que não moram na pensão, não sabem que o pote existe e são os que mais têm a perder com ele.

# preveja
## Noventa dias parados enganam em três de cada quatro dias do ano
A pergunta da primeira passada parecia capciosa: a tabela mais parada era justamente uma das que ficavam. Vale medir o tamanho dessa armadilha. Uma tabela lida uma vez por ano passa os primeiros 90 dias depois da leitura com cara de viva. Nos outros 275, aparece em qualquer lista de "mais de 90 dias sem uso".

$$ \frac{365-90}{365}\approx 75\% $$

Escolha um dia ao acaso para fazer a faxina. A chance de o fechamento anual estar na lista de Gil é de três em quatro, com a tabela perfeitamente viva.

```svg alt="Uma barra de um ano: 90 dias verdes depois da leitura e 275 vermelhos na lista de faxina. Abaixo, uma espera de 30 dias que termina bem antes da próxima leitura" legenda="Leia da esquerda para a direita. A tabela está viva o ano inteiro, e em três quartos dele a regra dos 90 dias a chama de abandonada. Uma espera de 30 dias quase nunca alcança a próxima leitura."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><text x="20" y="30" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">uma tabela lida uma vez por ano</text><rect x="20" y="62" width="89" height="44" fill="#34d399"/><rect x="109" y="62" width="271" height="44" fill="#fb8b8b"/><text x="64.38356164383562" y="90" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">90 dias</text><text x="244.3835616438356" y="90" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">275 dias na lista de Gil</text><text x="20" y="128" font-size="15" text-anchor="start" fill="#a9b7c6">leitura</text><text x="380" y="128" font-size="15" text-anchor="end" fill="#a9b7c6">a próxima</text><rect x="168" y="150" width="30" height="30" rx="4" fill="none" stroke="#facc15" stroke-width="3"/><path d="M198 165H372" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="5 6"/><path d="M380 165l-11 -6v12z" fill="#a9b7c6"/><text x="159.94520547945206" y="170" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">aviso</text><text x="182.73972602739727" y="202" font-size="15" text-anchor="middle" fill="#facc15">30 dias de espera</text><text x="376" y="202" font-size="15" text-anchor="end" fill="#a9b7c6">tarde demais</text><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M20 84H380"/></circle></svg>
```

Repare que o erro não some com um prazo mais longo. Com 180 dias, a chance ainda é de 51%. Só um prazo maior que um ano deixa a tabela anual em paz, e aí a faxina esquece de arrumar quase tudo.

## O esquecimento é grande, e quem esqueceu quer decidir
Há uma previsão comum entre quem cuida da infraestrutura: "se a pessoa não mexe, é porque não quer mais". E uma entre quem guardou: "eu sei o que tenho". Um estudo com armazenamento pessoal em nuvem contraria as duas.

Mohammad Khan e colegas mostraram a 100 pessoas dez arquivos das contas delas mesmas. Elas tinham **esquecido que metade estava lá**. E 83% quiseram apagar ao menos um dos arquivos que viram, segundo o resumo do artigo [@khan2018]. O contexto é doméstico, e não de empresa. Mesmo assim, ele sugere duas coisas úteis: a memória de quem guardou é pior do que ela pensa, e mostrar o item, em vez de perguntar em geral, já destrava a decisão.

## A data da última mudança prevê mal o que ainda serve
O mesmo grupo foi adiante e tentou prever, por programa, que arquivos a pessoa consideraria sem utilidade. Entre as previsões simples, testou a regra de Gil: quanto mais tempo sem mudança, menos útil. Em imagens, ela foi a melhor das regras simples e, ainda assim, ficou em 0,35 em uma medida de acerto que vai de 0 a 1. Um modelo que olhava também o conteúdo chegou a 0,71. Em documentos, o melhor atalho deu 0,65 e o modelo, 0,82 [@khan2021, p. 13-14].

A leitura desta aula: a idade ajuda um pouco, e o assunto do arquivo ajuda bem mais. São dados de pessoas em casa, com arquivos delas, e a medida foi feita por item. Em tabelas de empresa, a ficha faz o papel do conteúdo.

## Quem guarda organizado também guarda demais
Outra intuição diz que as pessoas arrumadas acumulam menos. Steve Whittaker e Julia Hirschberg acompanharam funcionários de um laboratório de pesquisa durante uma mudança de escritório, ocasião perfeita para jogar papel fora. Esperavam que quem arquiva em pastas tivesse acervos menores e mais consultados. Encontraram o contrário: **quem classificava juntava mais e consultava menos** do que quem empilhava. Os autores sugerem que o esforço de classificar deixa a pessoa com pena de descartar [@whittaker2001]. Só lemos o resumo.

A previsão que sai daí é desconfortável para esta aula. Uma porta de entrada com ficha pode produzir um lago mais bem descrito **e maior**, porque a tabela com ficha parece merecer ficar. Por isso a ficha da secretaria leva também um prazo. Descrição sem data de saída troca um pântano por um museu.

Antes de seguir, faça uma previsão sobre o lugar onde você trabalha. De cada dez tabelas, quantas têm alguém que responda por elas hoje? Anote. Daqui a pouco você terá um jeito barato de conferir.

# rodar
## Escrever agora ou quando alguém pedir: a conta de meia hora
A regra da secretaria cobra ficha de tudo o que é de uso geral e deixa o dado bruto entrar sem ela. A separação parece um meio-termo político. Ela sai de uma conta.

Chame de $e$ o custo de escrever a ficha hoje, com a pessoa que sabe por perto. Chame de $R$ o custo de reconstruir o sentido depois, sem ela. A tabela tem chance $q$ de ser procurada um dia por alguém de fora. E há uma chance $F$ de, nesse dia, quem sabia já ter saído ou esquecido.

- **Escrever agora** custa $e$, sempre.
- **Esperar** custa zero se ninguém procurar. Se procurarem, custa $e$ de qualquer jeito, mais $R$ quando a memória se perdeu.

::: teorema Quando a ficha na entrada compensa
Com $e>0$, $R>0$ e $0\le q\le 1$, escrever agora tem custo esperado menor que esperar exatamente quando
$$ q>\frac{e}{e+FR} $$
Em particular, se a memória nunca se perde ($F=0$), esperar nunca é pior.
:::

::: demonstracao
O custo esperado de esperar é $q(e+FR)$. O de escrever agora é $e$. Escrever agora é menor quando $e<q(e+FR)$. Como $e+FR>0$, dividir os dois lados preserva a desigualdade e dá a condição. Com $F=0$, ela vira $q>1$, o que é impossível.
:::

Ponha números inventados e plausíveis: meia hora para escrever, oito horas para reconstruir.

| Chance de a memória ter sumido | Conta | Escreva agora se a chance de procurarem passar de |
|---|---|---|
| 10% | 0,5 ÷ (0,5 + 0,8) | 38% |
| 30% | 0,5 ÷ (0,5 + 2,4) | 17% |
| 60% | 0,5 ÷ (0,5 + 4,8) | 9% |

A tabela de uso geral vai ser procurada quase com certeza: a ficha se paga em qualquer linha. O arquivo bruto, aquele que alimenta uma carga e quase nunca é aberto, pode ter 2% de chance, e a ficha completa é desperdício em qualquer linha. Gil e Nair estavam certos ao mesmo tempo, sobre dados diferentes.

O modelo deixa três coisas de fora. Supõe que a primeira pessoa a reconstruir escreve a ficha; se cada uma reconstrói sozinha e não conta a ninguém, o prejuízo se multiplica pelo número de leitores. Não inclui o dano de usar a tabela errada sem perceber. E ignora o dado pessoal, para o qual a pergunta não é quanto custa, e sim se podia estar ali.

## A memória some em um ritmo que já foi medido
O valor de $F$ não precisa sair do ar. Timothy Vines e colegas pediram os dados originais de 516 artigos de biologia, publicados entre 1991 e 2011. Receberam 19%. Entre os autores que disseram o que tinha acontecido com os dados, a chance relativa de eles ainda existirem caía 17% a cada ano de idade do artigo. Dos artigos de 2011, todos ainda tinham os dados; dos de 1991, um terço [@vines2014].

A **chance relativa** é a chance de existir dividida pela de não existir. Caindo 17% ao ano, ela cai à metade em menos de quatro anos:

$$ \frac{\ln 0{,}5}{\ln 0{,}83}\approx 3{,}7 $$

São cientistas de uma área, com dados em gavetas e disquetes, e o que se perdeu ali foi o arquivo. No lago, o arquivo fica e o sentido se perde. A ordem de grandeza serve de alerta para um hábito comum: prometer que a documentação será feita "no ano que vem".

O estudo traz outro dado que vale para o aviso de Gil. A chance de achar um endereço de e-mail que funcionasse caía 7% ao ano [@vines2014]. Parte do silêncio depois de um aviso não é consentimento. É caixa postal de quem já foi embora.

## Limpar uma vez e não mexer na entrada devolve o pântano
A secretaria recusou a faxina anual como única medida porque "a sujeira volta". Dá para mostrar com que rapidez.

Suponha que entrem $a$ tabelas por mês, que uma fração $g$ já venha com ficha, e que o acervo sem ficha diminua por conta própria a uma taxa $c$ ao mês, porque alguém completa ou descarta uma aqui e outra ali. O estoque sem ficha muda assim:

$$ S_{t+1}=(1-c)S_t+a(1-g) $$

::: teorema O destino não depende da faxina
Se $0<c<1$, o estoque caminha para $S^*=a(1-g)/c$, qualquer que seja o ponto de partida. A vantagem de uma faxina que retira $k$ tabelas encolhe para $k(1-c)^t$ depois de $t$ meses.
:::

::: demonstracao
O valor $S^*$ é o que não se altera: $(1-c)S^*+a(1-g)=S^*$ dá $cS^*=a(1-g)$. Subtraindo essa igualdade da equação do estoque, sobra $S_{t+1}-S^*=(1-c)(S_t-S^*)$. A distância até $S^*$ é multiplicada por $1-c$ a cada mês e vai a zero, porque $0<1-c<1$. Compare agora dois acervos iguais, um deles com $k$ tabelas a menos no começo. Os dois seguem a mesma equação, e a diferença entre eles também é multiplicada por $1-c$ a cada mês. Depois de $t$ meses, vale $k(1-c)^t$.
:::

Um exemplo inventado: 40 tabelas novas por mês, 20% com ficha, 2% do acervo sem ficha resolvido por mês. O estoque está parado em $40\times 0{,}8\div 0{,}02=1.600$ tabelas. Três caminhos:

| Meses depois | Só o mutirão, que resolve 1.000 | Só a porta, com 90% de ficha | Os dois |
|---|---|---|---|
| 0 | 600 | 1.600 | 600 |
| 12 | 815 | 1.299 | 514 |
| 24 | 984 | 1.062 | 446 |
| 36 | 1.117 | 876 | 393 |
| 60 | 1.302 | 617 | 319 |

```svg alt="Três curvas de tabelas sem ficha em 60 meses. O mutirão sozinho começa em 600 e volta a 1.302. A porta sozinha começa em 1.600 e cai a 617. Os dois juntos vão de 600 a 319. As duas primeiras se cruzam no mês 27" legenda="A altura é o número de tabelas sem ficha. O mutirão compra dois anos. A porta decide para onde o lago caminha. Números inventados, no modelo desta aula."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><path d="M56 216H376" stroke="#22303d" stroke-width="1.5"/><text x="50" y="221.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><path d="M56 132H376" stroke="#22303d" stroke-width="1.5"/><text x="50" y="137.0" font-size="15" text-anchor="end" fill="#a9b7c6">800</text><path d="M56 48H376" stroke="#22303d" stroke-width="1.5"/><text x="50" y="53.0" font-size="15" text-anchor="end" fill="#a9b7c6">1.600</text><text x="56.0" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="119.6" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="183.2" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="246.79999999999998" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">36</text><text x="310.4" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">48</text><text x="374.0" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">60</text><text x="216" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">meses depois</text><path d="M56.0 153.0L61.3 150.9L66.6 148.8L71.9 146.8L77.2 144.8L82.5 142.9L87.8 141.0L93.1 139.2L98.4 137.3L103.7 135.5L109.0 133.8L114.3 132.1L119.6 130.4L124.9 128.7L130.2 127.1L135.5 125.5L140.8 124.0L146.1 122.5L151.4 121.0L156.7 119.5L162.0 118.1L167.3 116.7L172.6 115.3L177.9 114.0L183.2 112.7L188.5 111.4L193.8 110.1L199.1 108.9L204.4 107.6L209.7 106.4L215.0 105.3L220.3 104.1L225.6 103.0L230.9 101.9L236.2 100.8L241.5 99.8L246.8 98.7L252.1 97.7L257.4 96.7L262.7 95.8L268.0 94.8L273.3 93.9L278.6 92.9L283.9 92.0L289.2 91.2L294.5 90.3L299.8 89.5L305.1 88.6L310.4 87.8L315.7 87.0L321.0 86.2L326.3 85.5L331.6 84.7L336.9 84.0L342.2 83.3L347.5 82.6L352.8 81.9L358.1 81.2L363.4 80.5L368.7 79.9L374.0 79.2" fill="none" stroke="#fb8b8b" stroke-width="4"/><path d="M56.0 48.0L61.3 50.9L66.6 53.8L71.9 56.6L77.2 59.4L82.5 62.1L87.8 64.8L93.1 67.4L98.4 69.9L103.7 72.4L109.0 74.9L114.3 77.3L119.6 79.6L124.9 82.0L130.2 84.2L135.5 86.4L140.8 88.6L146.1 90.7L151.4 92.8L156.7 94.9L162.0 96.9L167.3 98.8L172.6 100.7L177.9 102.6L183.2 104.5L188.5 106.3L193.8 108.1L199.1 109.8L204.4 111.5L209.7 113.2L215.0 114.8L220.3 116.4L225.6 118.0L230.9 119.5L236.2 121.0L241.5 122.5L246.8 124.0L252.1 125.4L257.4 126.8L262.7 128.1L268.0 129.5L273.3 130.8L278.6 132.1L283.9 133.3L289.2 134.6L294.5 135.8L299.8 137.0L305.1 138.1L310.4 139.3L315.7 140.4L321.0 141.5L326.3 142.5L331.6 143.6L336.9 144.6L342.2 145.6L347.5 146.6L352.8 147.6L358.1 148.5L363.4 149.5L368.7 150.4L374.0 151.3" fill="none" stroke="#6aaeff" stroke-width="4" stroke-dasharray="9 5"/><path d="M56.0 153.0L61.3 153.8L66.6 154.7L71.9 155.5L77.2 156.3L82.5 157.0L87.8 157.8L93.1 158.5L98.4 159.3L103.7 160.0L109.0 160.7L114.3 161.4L119.6 162.0L124.9 162.7L130.2 163.3L135.5 164.0L140.8 164.6L146.1 165.2L151.4 165.8L156.7 166.4L162.0 167.0L167.3 167.5L172.6 168.1L177.9 168.6L183.2 169.1L188.5 169.7L193.8 170.2L199.1 170.7L204.4 171.1L209.7 171.6L215.0 172.1L220.3 172.5L225.6 173.0L230.9 173.4L236.2 173.9L241.5 174.3L246.8 174.7L252.1 175.1L257.4 175.5L262.7 175.9L268.0 176.3L273.3 176.7L278.6 177.0L283.9 177.4L289.2 177.7L294.5 178.1L299.8 178.4L305.1 178.7L310.4 179.1L315.7 179.4L321.0 179.7L326.3 180.0L331.6 180.3L336.9 180.6L342.2 180.9L347.5 181.2L352.8 181.5L358.1 181.7L363.4 182.0L368.7 182.2L374.0 182.5" fill="none" stroke="#34d399" stroke-width="4" stroke-dasharray="2 5"/><text x="372" y="70" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">só o mutirão</text><text x="76" y="44" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">só a porta</text><text x="372" y="206" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">os dois</text><circle cx="198" cy="109" r="7" fill="#facc15"/><text x="197.51" y="137.2245384841092" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">mês 27</text></svg>
```

Leia a tabela como quem vai apresentá-la. **O mutirão ganha por mais de dois anos.** As curvas só se cruzam por volta do mês 27. Quem propõe só a porta vai passar dois anos com um lago ainda sujo, e pode perder o apoio antes de ter razão. Quem propõe só o mutirão terá uma festa bonita e, em cinco anos, quatro quintos do pântano de volta. A decisão da secretaria junta os dois, e agora se vê o motivo.

Os números são inventados, e a taxa de entrada nunca é constante. O que não depende deles é a forma: o mutirão muda onde você está, e a porta muda para onde você vai.

## Trinta dias de silêncio pegam uma tabela anual em cada nove
A tmp_final_v3 recebe um aviso com prazo. Quanto tempo precisa durar a espera para que alguém com uso raro apareça?

::: teorema A quarentena curta é quase cega para o uso periódico
Uma tabela é lida exatamente uma vez a cada $P$ dias, e a data em que a olhamos não tem relação com o calendário dela. Sabendo que ela está parada há mais de $d$ dias, com $d<P$, a chance de a próxima leitura cair dentro de uma espera de $Q$ dias é
$$ \min\left(1,\ \frac{Q}{P-d}\right) $$
:::

::: demonstracao
Se a data da olhada é qualquer, os dias desde a última leitura têm distribuição uniforme entre 0 e $P$. Saber que são mais de $d$ deixa a uniforme entre $d$ e $P$. Faltam, então, $P$ menos esses dias para a próxima leitura, e esse resto é uniforme entre 0 e $P-d$. A chance de ele ser no máximo $Q$ é $Q/(P-d)$, limitada a 1.
:::

Com uso anual e corte de 90 dias, sobram 275.

| Espera depois do aviso | Tabelas anuais que se revelam |
|---|---|
| 30 dias | 11% |
| 90 dias | 33% |
| 180 dias | 65% |
| 275 dias | 100% |

A quarentena de um mês, que tanta equipe adota, deixa passar oito de cada nove. Duas saídas custam pouco. A primeira é arquivar por **mais de um ciclo do negócio**, treze meses, antes de eliminar. A segunda é perguntar pelo calendário no próprio aviso: "esta tabela serve a algo que acontece uma vez por ano?". Nair responderia em uma linha.

## Quantas tabelas vivas há na lista de Gil?
Junte tudo em um acervo inventado. De cada 100 tabelas, 60 foram abandonadas, 30 têm uso mensal e 10 têm uso anual. A regra pega todas as abandonadas, 75% das anuais e uma parte das mensais. Para estas, suponha leituras ao acaso, doze por ano em média: a chance de passar 90 dias sem nenhuma é $e^{-12\times 90/365}\approx 5\%$.

| Tipo | Por 100 tabelas | Na lista de "mais de 90 dias" | Parte da lista |
|---|---|---|---|
| Abandonada | 60 | 60,0 | 87% |
| Uso anual | 10 | 7,5 | 11% |
| Uso mensal | 30 | 1,6 | 2% |

A lista de Gil acerta em 87% dos casos. Parece bom. Em 500 tabelas, são 66 vivas, e apagar por essa regra significa 66 telefonemas como o de Nair em dezembro. Arquivar custa um pouco de espaço e transforma cada um deles em um pedido de recuperação.

Repare no que melhora a lista. Aumentar o prazo mexe devagar nesses números. Uma coluna, "uso periódico?", tira quase todas as anuais de uma vez.

## Cinco tabelas parecidas custam duas horas a cada pessoa que chega
Falta contar o preço que ninguém lança em planilha: o de escolher. Uma analista nova procura "matrículas" e acha cinco tabelas com nomes parecidos. Só uma é a certa. Ela abre uma por vez, em qualquer ordem, e leva 40 minutos em cada para se convencer.

A certa pode ser a primeira ou a quinta, com a mesma chance. Em média, ela abre $(k+1)/2$ tabelas de $k$. Com cinco, são três, ou duas horas. Se dez pessoas fazem essa busca em um ano, lá se vão 20 horas. A ficha que diz "use esta; as outras quatro são cópias antigas" custa meia hora.

A conta é otimista. Ela supõe que a analista reconhece a certa quando a vê. Na prática, a segunda tabela parece boa, os totais são plausíveis, e a busca para ali. O custo deixa de ser tempo e vira um relatório errado com cara de certo. Por isso o caso das cópias parecidas merece atenção antes do caso das tabelas órfãs: a órfã não é usada, e a sósia é.

Daí uma prioridade que a lista por leituras não mostra. Procure grupos de tabelas com nomes ou colunas quase iguais e, em cada grupo, **eleja uma**. Escreva nas outras "não use; veja tal". Leva minutos, não apaga nada e resolve a pergunta mais frequente de quem chega.

## Uma amostra diz quanto dado pessoal há no fundo
A solução do desafio terminou com um alerta: a tabela que ninguém lê pode ser a mais perigosa. Abrir 6.000 tabelas é inviável. Sortear 200 cabe em duas semanas.

Se nenhuma das 200 tiver dado pessoal, o que se pode dizer? A chance de sortear 200 sem achar nada, quando uma fração $p$ do acervo tem, é cerca de $(1-p)^{200}$. Ela só cai abaixo de 5% quando $p$ passa de 1,5%:

$$ 1-0{,}05^{1/200}\approx 1{,}5\% $$

Em 6.000 tabelas, "não achamos nenhuma" ainda é compatível com umas 89. A frase honesta para o relatório é essa, e não "não há dado pessoal". Para poder dizer "menos de meio por cento", seria preciso olhar cerca de 600 sem achar nada.

::: experimento Faça com o seu acervo em uma tarde
Sorteie 30 tabelas, e sorteie de verdade: numere a lista e use dados ou um aplicativo de sorteio. Não escolha as que você conhece. Para cada uma, dê dez minutos e responda a três perguntas: alguém responde por ela hoje? Você consegue dizer o que é uma linha? Há dado de pessoa? Compare a primeira resposta com a previsão que você anotou.

Com 30 tabelas, a margem é larga. Se 15 não tiverem responsável, a proporção real pode estar entre 31% e 69%. Serve para decidir se vale começar. Não serve para comparar duas áreas.
:::

# linhas
## "Responde Nair" precisa apontar para alguém que ainda atende
A primeira linha da folha parece resolvida, e é a que envelhece mais depressa. O nome de uma pessoa vale enquanto ela está no posto. No centro de Stuttgart, uma em cada cinco contas do arquivo era de alguém que já tinha sido desligado [@schembera2019, p. 8]. A ficha dizia de quem era. Só não havia mais ninguém.

Três cuidados mantêm o campo vivo:

- **um papel ao lado do nome**: "Nair, coordenação de matrículas". Quando Nair muda, sobra a quem perguntar;
- **um evento que obriga a rever**: a saída de alguém da equipe só se conclui quando os dados dela têm nova dona;
- **uma pergunta por ano**: "você ainda responde por estas sete tabelas?". Quem não responde em duas semanas perde o posto, e não a tabela.

O que a dona decide, e o que ela não decide, está em [aula:papeldado] e [aula:donosdados3].

## A descrição boa diz o que uma linha é e o que ela não serve para dizer
"Alunos por escola" passa na regra da aula e já ajuda. Uma pessoa de fora ainda erraria: o aluno que pediu transferência em maio conta uma vez ou duas?

Timnit Gebru e colegas propuseram, para dados de aprendizado de máquina, uma ficha com perguntas sobre motivo, composição, coleta, usos e manutenção. Uma delas interessa a quem combate pântano: há limite de tempo para guardar dados sobre pessoas, e como ele será cumprido? [@gebru2021, p. 10]. Os autores não querem que a ficha seja preenchida por máquina, porque o objetivo é fazer quem criou **refletir** [@gebru2021, p. 3]. E admitem o preço: fazer a ficha sempre toma tempo, e os incentivos da organização precisam mudar [@gebru2021, p. 11].

A ficha completa deles tem dezenas de perguntas. Nair pediu uma que coubesse em uma tela. Esta versão é da aula e responde a sete.

| Campo | matriculas, preenchido |
|---|---|
| O que é uma linha | Um aluno em uma escola em um ano letivo |
| Para que serve | Planejar turmas; informar a lista de transporte |
| Para que **não** serve | Contar alunos da cidade: quem mudou de escola aparece duas vezes |
| De onde vem, e quando | Sistema de matrícula, toda madrugada |
| Quem responde | Nair, coordenação de matrículas |
| Tem dado de pessoa? | Sim: nome, idade, endereço. Acesso só da coordenação |
| Quando sai, e por qual regra | Cinco anos letivos; depois, avaliação da comissão de documentos |

O campo mais útil é o terceiro. Quem produz conhece as armadilhas e raramente as escreve, porque para ela são óbvias. Pergunte assim: "que erro alguém de fora vai cometer com isto na primeira semana?".

O caso é fictício, e o prazo de cinco anos é um exemplo. O seu sai da lei e da tabela de prazos da sua organização.

## A meia hora com Caio, pergunta por pergunta
Quem pede "documente a sua tabela" recebe a lista de colunas. O que se quer está na cabeça de Caio, e ele não sabe que os outros não sabem. Uma conversa curta, com outra pessoa escrevendo, rende mais do que um formulário. Este roteiro é da aula.

| Minutos | Pergunta | O que ela traz |
|---|---|---|
| 0 a 5 | "Me mostre uma linha e conte a história dela." | O que é uma linha; quem digita, e quando |
| 5 a 12 | "Que coluna você teve de perguntar a alguém quando chegou?" | "rep", e as outras que ninguém explica |
| 12 a 18 | "Quando este número está errado, como você percebe?" | As checagens que ele faz de cabeça |
| 18 a 24 | "Que conta alguém de fora faria, e sairia errada?" | O campo "para que não serve" |
| 24 a 28 | "Se isto sumisse hoje, quem ligaria, e em que mês?" | Uso periódico e leitores escondidos |
| 28 a 30 | "Quem mais entende disto?" | A segunda pessoa |

Leia o texto de volta antes de sair, e peça que Caio corrija. Se a última resposta for "ninguém", a ficha acabou de revelar um risco maior do que a falta dela. Ele tem aula própria, [aula:pessoachave].

A ordem importa. Começar por uma linha concreta puxa a memória; começar por "qual é a finalidade deste conjunto?" puxa uma frase de relatório.

## A máquina lê a coluna; o sentido de "rep" ainda mora em Caio
Caio era a única pessoa que sabia o que era a coluna "rep". Um modelo de linguagem não teria descoberto sozinho? A pergunta já tem uma medida.

Niklas Wretblad e colegas, na Universidade de Linköping, pegaram 797 colunas de bancos de dados públicos e pediram a especialistas que dissessem quanto dava para entender só com o que estava no banco. Quase metade se explicava pelo nome. Outras saíam olhando os valores. O resto não saía com segurança [@wretblad2024, p. 4-5].

```svg alt="Quatro barras: 47 por cento das colunas se explicam pelo nome, 23 por cento olhando os valores, 27 por cento admitem mais de uma leitura e 2 por cento dependem de conhecimento de fora" legenda="De cima para baixo, a máquina precisa mais das pessoas. Os dois grupos de baixo somam quase 30%. São 797 colunas de bancos públicos; a soma não dá 100 por arredondamento."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="16" y="30" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">o nome já diz</text><rect x="16" y="38" width="301" height="22" rx="5" fill="#34d399"/><text x="326.8" y="55" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">47%</text><text x="16" y="82" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">olhar os valores ajuda</text><rect x="16" y="90" width="147" height="22" rx="5" fill="#6aaeff"/><text x="173.20000000000002" y="107" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">23%</text><text x="16" y="134" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">cabe mais de uma leitura</text><rect x="16" y="142" width="173" height="22" rx="5" fill="#facc15"/><text x="198.8" y="159" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">27%</text><text x="16" y="186" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">só com quem sabe</text><rect x="16" y="194" width="13" height="22" rx="5" fill="#fb8b8b"/><text x="38.8" y="211" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">2%</text></svg>
```

Depois compararam seis modelos. Na nota média dada por avaliadores humanos, o melhor tirou 3,83 nas colunas evidentes e 1,93 nas que dependiam de conhecimento de fora. Outro modelo, nesse último grupo, ficou em 1,12 [@wretblad2024, p. 6]. As autoras e os autores avisam que o melhor resultado pode estar inflado, porque o gabarito foi montado com ajuda do mesmo modelo [@wretblad2024, p. 7].

Em uma empresa financeira, um sistema que aproveitava descrições de tabelas parecidas teve de 87% a 88% das descrições de colunas e tabelas aceitas como estavam ou com retoque pequeno por quem cuida dos dados. Os autores trabalham na própria empresa, e ela já tinha mais de cem mil colunas descritas para o modelo imitar [@singh2025, p. 6, 9]. Quem está em um pântano não tem esse ponto de partida.

As duas leituras cabem juntas. A máquina faz bem a parte chata: tipo, formato, valores, tabelas parecidas. Ela não tem como saber que "rep" é repetição de prato, e o perigo é responder mesmo assim, com frase bem escrita. Uma regra prática desta aula: descrição gerada entra marcada como **sugerida**, com um campo aberto, "o que falta confirmar?", e só vira ficha quando uma pessoa a assina.

## "Parada há 140 dias" depende de quem você deixou de contar
A quinta coluna da folha de Gil parece um fato bruto. Ela é uma escolha. A cópia de segurança lê todas as tabelas toda noite. O robô do catálogo abre cada uma para contar linhas. Um painel que ninguém olha recarrega às seis. Se tudo isso conta como leitura, nada está parado.

A Meta, dona do Facebook, descreve como resolveu. O sistema dela para achar dados sem uso soma leituras de fontes relevantes e **ignora o tráfego das cópias de segurança**. E olha uma segunda coisa: se algum programa ainda menciona aquele dado, mesmo sem rodar [@meta2023]. São duas provas independentes, o que aconteceu e o que está escrito que pode acontecer. A menção em um programa teria salvado o fechamento anual: a rotina de dezembro existe em julho, só não está rodando.

Para o seu acervo, escreva três regras antes de tirar o relatório: que leitores não contam, que janela você olhou, e se a janela inclui o mês do fechamento. O que as nuvens registram como acesso, e o que elas deixam de fora, está em [aula:classearmaz].

## A copia_onibus mostra por que cópia precisa de um campo próprio
"Rotas antigas" descreve o assunto e esconde o fato decisivo: é cópia de quê? Uma cópia pode ser eliminada quando a original está segura. Uma tabela que **parece** cópia e tem três linhas a mais do que a original é um documento novo.

Will Brackenbury e colegas testaram, em repositórios reais, se programas que agrupam arquivos parecidos conseguiriam organizar um pântano sozinhos. O resumo relata que não: os métodos não extraíam o que os usuários precisavam para decidir. Propõem juntar medidas de semelhança com pessoas no processo, e separam três perguntas: o conteúdo é parecido, a origem é a mesma, a situação atual é igual? [@brackenbury2018].

A segunda pergunta é a que falta na folha. Duas tabelas com o mesmo conteúdo e origens diferentes confirmam uma à outra. Duas com a mesma origem são uma só, guardada duas vezes.

## A linha da regra tem quatro passos, e cada um protege alguém
"Avisar e arquivar" cabe em poucas palavras. Na execução, são quatro passos, e o segundo costuma ser esquecido.

1. **Avisar**, com nome, data e uma pergunta que se responda em uma linha. Protege quem usa pouco.
2. **Fechar antes de apagar.** O dado continua lá, e a leitura passa a dar erro. Protege quem não leu o aviso.
3. **Arquivar**, com menos gente com acesso do que antes, e uma data de saída. Protege quem está nos dados.
4. **Eliminar, com registro** do que saiu, quando, por qual regra e quem autorizou. Protege quem vier perguntar.

O segundo passo é o mais engenhoso. No sistema da Meta, depois do aviso, toda leitura e gravação passa a ser recusada por um período, como ensaio do que aconteceria se o dado sumisse de verdade. Se algo quebra, abre-se de novo. Só então vem a eliminação [@meta2023]. O serviço que ninguém lembrava reclama em horas, enquanto ainda dá para voltar atrás.

Leia com cuidado o que eles fizeram com o silêncio. O sistema **não espera** a resposta da equipe avisada; a eliminação segue se ninguém objetar. A justificativa é a escala, e as cópias de segurança ficam como última rede [@meta2023]. A mesma escolha seria imprudente na secretaria, que não tem a análise de programas, tem uso anual e guarda dado de criança. O texto é da própria empresa, sobre o próprio produto.

O registro do quarto passo também tem uma sutileza. Ele precisa dizer que a tabela existiu sem guardar o que ela continha. "tmp_final_v3, 412 linhas com nome e endereço de alunos, eliminada em 3 de março pela regra 4, autorizada por" é um bom registro. Anexar uma amostra das linhas desfaz a eliminação.

## Em órgão público, apagar tem lei própria e mais antiga que a LGPD
Aqui a aula precisa corrigir a si mesma. A secretaria do caso é um órgão público, e a regra "avisar, arquivar, eliminar" não é decisão dela sozinha.

A Lei 8.159, de 1991, considera arquivo o conjunto de documentos produzidos e recebidos por órgãos públicos no exercício das suas atividades, **qualquer que seja o suporte** [@lei8159, art. 2º]. E manda que a eliminação de documentos de instituições públicas ocorra mediante autorização da instituição arquivística pública competente [@lei8159, art. 9º].

O Conselho Nacional de Arquivos detalhou o rito, e em 2020 incluiu de modo expresso os documentos digitais. Uma comissão permanente avalia; a tabela de prazos precisa ter sido aprovada pelo arquivo público; faz-se uma lista do que vai sair; e publica-se um edital para que qualquer pessoa saiba [@conarq44, arts. 1º a 3º]. Depois, um termo registra o que foi eliminado [@conarq40, art. 4º].

| Passo da aula | Equivalente no serviço público |
|---|---|
| Regra escrita com prazo | Tabela de temporalidade e destinação, aprovada |
| Aviso com data | Edital de ciência de eliminação |
| Lista do que sai | Listagem de eliminação de documentos |
| Registro do que saiu | Termo de eliminação |
| Quem autoriza | Comissão, titular do órgão e arquivo público |

O detalhe sobre quem autoriza é disputado. O Ministério Público Federal pediu na Justiça a anulação da resolução de 2020, por entender que ela enfraquecia o controle externo; o conselho respondeu em nota que a autorização continua existindo, agora dada na aprovação da tabela [@conarqnota2022]. Não encontramos o desfecho nesta busca. Confirme a regra vigente com o arquivo público do seu município ou estado.

Nem toda tabela do lago é documento de arquivo. Uma cópia de trabalho pode não ser. Essa classificação é da comissão, e não da equipe de infraestrutura. Fora do setor público, a lei de arquivos não manda pedir essa autorização, e outras regras de guarda, como as trabalhistas e as fiscais, continuam valendo.

## E a LGPD puxa para o outro lado
A lei de proteção de dados manda eliminar os dados pessoais depois do término do tratamento e lista quatro motivos para conservar: obrigação legal ou regulatória, estudo por órgão de pesquisa, transferência a terceiro dentro das regras, e uso exclusivo de quem controla, com os dados anonimizados [@lgpd, art. 16]. O término acontece, entre outras hipóteses, quando a finalidade foi alcançada ou o dado deixou de ser necessário [@lgpd, art. 15].

Uma lei tem medo de que se apague demais. A outra, de que se guarde demais. Elas não se contradizem: a obrigação legal de guarda é o primeiro motivo da lista do artigo 16. Mas o encontro das duas só se resolve para uma tabela que alguém consiga **descrever**. Sem saber o que é a tmp_final_v3, não dá para dizer se ela é documento a preservar ou dado a eliminar. A ficha vem antes das duas leis.

A LGPD exige ainda que se mantenha registro das operações de tratamento [@lgpd, art. 37]. Um pântano, por definição, não consegue cumprir isso.

## A mesma ficha responde a três cobranças
Quem defende a ficha perante a direção de um órgão público brasileiro não precisa falar em pântano. Três normas já pedem partes dela, quase sempre a equipes que não conversam.

| Quem cobra | O que pede | Que campo da ficha responde |
|---|---|---|
| Proteção de dados | Registro das operações de tratamento [@lgpd, art. 37] | Dado de pessoa, para que serve, quem tem acesso |
| Gestão de documentos | Classificação e prazo de cada conjunto [@conarq44, art. 2º] | O que é, quando sai, por qual regra |
| Dados abertos, no Executivo federal | Criar e manter inventários e catálogos de dados [@decreto8777, art. 5º, § 2º, I] | O que é uma linha, de onde vem, quem responde |

Um município não está sujeito ao decreto federal de dados abertos, e para ele aquela linha serve como ideia. A conta que convence é outra: hoje, três pessoas preenchem três planilhas sobre as mesmas tabelas, com respostas diferentes. Uma ficha só, com três vistas, custa menos do que as três.

::: limite O que isto não é
Resumo de curso não substitui orientação jurídica nem arquivística. Antes de eliminar dado pessoal ou documento público, fale com a pessoa encarregada de dados e com o arquivo da sua instituição.
:::

# quebre
## Todos seguiram o procedimento, e as fitas da Lua sumiram
A faxina apressada de Gil tem um parente famoso. Em julho de 1969, três estações na Terra gravaram o sinal de televisão da Apollo 11 como ele chegava da Lua, com qualidade melhor do que a imagem que o mundo viu. As fitas foram para um depósito. Décadas depois, um grupo de aposentados resolveu procurá-las.

O relatório da NASA conta o que encontraram. As caixas de fitas estavam registradas com uma única expressão, **"magnetic tapes"** (fitas magnéticas), sem dizer de que missão eram nem o que continham [@nasa2009, p. 8]. O gerente que conhecia a operação tinha morrido em 1997 [@nasa2009, p. 11]. Um livro de controle tinha buracos na numeração. No começo dos anos 1980 faltou fita no mercado, e a agência retirou mais de 40 mil caixas do depósito para reaproveitar [@nasa2009, p. 10, 12]. A conclusão foi que cerca de 45 fitas com a caminhada na Lua tinham sido apagadas e usadas de novo, ou descartadas [@nasa2009, p. 13, 16].

O trecho mais instrutivo é o que absolve. Segundo o relatório, **todos os procedimentos foram cumpridos**. O conteúdo tinha sido avaliado, e o programa informou que não precisava mais dele. Em nenhum momento alguém notou que aquelas fitas tinham algo único [@nasa2009, p. 16].

Três lições, que são leituras desta aula:

- **A ficha existia e não dizia nada.** Um campo preenchido com o nome do tipo de coisa equivale a um campo vazio.
- **"Ainda precisamos disto?" foi respondida por quem usava, e não por quem poderia usar.** Uma pergunta a mais, "isto existe em outro lugar com esta qualidade?", teria mudado a conversa.
- **O valor só apareceu quando a tecnologia mudou.** Nenhuma ficha prevê isso. É o limite honesto de tudo o que esta aula propõe.

O relato é da própria agência, sobre uma falha dela, e trata a conclusão como a mais provável, e não como certeza.

## O arquivo que não sabia apagar
O erro oposto também tem processo público. Em 2017 e em 2019, a autoridade de proteção de dados de Berlim inspecionou uma grande empresa imobiliária. O sistema de arquivo dela **não oferecia a possibilidade de remover** dados que já não eram necessários. Lá estavam comprovantes de salário, extratos bancários e dados de saúde de inquilinos, alguns com anos de idade. Nem a empresa sabia dizer se podia guardá-los [@berlim2019].

A autoridade tinha recomendado a mudança na primeira visita. Um ano e meio depois, a empresa ainda não conseguia demonstrar a limpeza nem apresentar motivo legal para a guarda. A multa foi de cerca de 14,5 milhões de euros [@berlim2019].

A história não terminou ali, e quem a cita em apresentação costuma parar cedo. A empresa contestou, e o caso chegou ao Tribunal de Justiça da União Europeia. Em dezembro de 2023, ele decidiu que uma multa dessas exige conduta intencional ou negligente, e que a organização responde também pelo que faz qualquer pessoa agindo em nome dela, sem ser preciso identificar um culpado. O tribunal interpretou a regra e devolveu a decisão do caso à Justiça alemã [@tjue2023]. Não encontramos o desfecho nesta busca.

A comissária usou a expressão "cemitérios de dados" e disse que os encontrava com frequência [@berlim2019]. Para quem desenha um lago, o ponto é de arquitetura: **apagar é uma função que precisa ser construída**. Se o sistema só sabe guardar, a política de descarte é um texto.

## Apagar pela metade: quando a exclusão erra sozinha
Suponha que a secretaria construa a eliminação. Ela também falha. A equipe do Facebook publicou, em um congresso de segurança, um acidente próprio. Em julho de 2018, desenvolvedores descobriram um erro que apagava vídeos que deveriam ficar: um vídeo usado em dois lugares sumia quando um deles expirava. Foram centenas de milhões de vídeos. O problema só foi percebido, por reclamação de usuários, **100 dias depois** de introduzido. A recuperação levou 70 dias e envolveu mais de dez equipes [@cohngordon2020, p. 6].

Compare os 100 dias com o prazo de guarda das suas cópias de segurança. Se a cópia dura 30 dias, o erro descoberto no centésimo já não tem conserto. A espera antes de eliminar precisa ser maior do que o tempo que a organização leva para **notar** uma falta. Esse tempo quase ninguém mediu.

Há o engano contrário, o de achar que apagou. Silvio da Silva testou, na Justiça do Trabalho da Paraíba, a exclusão de registros em um banco de dados e em um sistema de arquivos. A exclusão comum não retirou a informação do disco com segurança [@silva2015, p. 76]. Na nuvem, o mecanismo é outro, e a pergunta é a mesma: quando a tela diz "eliminado", onde o dado ainda está, e até quando?

## Uma secretaria de verdade, um formulário e 3.030 candidatos
O caso da primeira passada é fictício. Um caso real tem parentesco com ele, e vale pela parte que ninguém comenta.

Em 2021, respostas de um formulário de inscrição em um programa de educação precoce do Distrito Federal ficaram acessíveis sem controle. Eram dados cadastrais e de saúde de 3.030 crianças candidatas e de seus responsáveis. A Autoridade Nacional de Proteção de Dados abriu processo. A falha técnica foi corrigida depressa. O que se somou a ela foi a falta de documentos: segundo a nota técnica, o órgão não apresentou o **registro da operação de tratamento** daquele dado, e a autoridade tomou isso como indício de descumprimento do artigo 37 da LGPD [@anpd2022, p. 1-4]. Em janeiro de 2024, saíram quatro advertências [@convergencia2024].

O formulário tinha nascido para resolver um problema justo, o de organizar uma fila de espera confusa. Foi feito fora do sistema oficial, porque o sistema oficial não tinha aquela função. Nenhuma daquelas pessoas quis criar um pântano. O dado nasceu sem ficha e, quando a pergunta chegou, não havia onde procurar a resposta.

A advertência é a sanção mais branda da lei, e os documentos que lemos são da fase de instrução do processo. A matéria de jornal que noticia a decisão descreve a falha de outro jeito, em outro sistema; para o que aconteceu, siga a nota técnica.

## A porta de entrada produz fachada
A secretaria escolheu a porta com ficha obrigatória. A primeira coisa que ela deve esperar é que as pessoas preencham para passar.

Os portais de dados abertos são um laboratório disso, porque publicam as fichas. Sebastian Neumaier e colegas mediram mais de 260 portais, com 1,1 milhão de conjuntos. O endereço do arquivo era válido em quase todos, e faz sentido: sem ele a publicação não funciona. Já o contato de quem responde não tinha e-mail válido em cerca de **60% dos portais** [@neumaier2016, p. 19]. O campo de que a máquina precisa sai certo. O campo de que a outra pessoa precisa sai vazio.

Obrigar mais campos não conserta. Três coisas ajudam mais, na opinião desta aula:

- **pedir poucos campos, e ler alguns**: cinco fichas sorteadas por mês, lidas por quem não é da área, com uma pergunta: "dá para usar?";
- **recusar a ficha que repete o nome da tabela**, com uma checagem automática;
- **mostrar o uso a quem escreveu**: "sua descrição foi aberta 43 vezes neste mês". É o benefício voltando a quem pagou.

O sinal mais sério de que a porta pesou demais é outro: as equipes passam a guardar por fora. A planilha paralela é assunto de [aula:planilha].

## Nem tudo o que dura pouco é pântano
Quem combate pântano tende a querer ficha em tudo. A rotina real desmente. Shrainik Jain e colegas analisaram anos de uso de um serviço de banco de dados aberto a cientistas da Universidade de Washington. Entre as doze pessoas mais ativas, a grande maioria dos conjuntos foi usada em um intervalo de menos de dez dias e nunca mais, e alguns foram usados por anos [@jain2016, p. 10-11].

No Google, um levantamento de 2016 contava 26 bilhões de conjuntos no catálogo interno, com mais de 5% deles apagados a cada dia e quase o mesmo tanto criado, em boa parte resultados intermediários com prazo curto [@halevy2016, p. 3]. Um dado que nasce, serve e some em uma semana é saudável. Exigir uma ficha dele é cobrar certidão de um rascunho.

Os mesmos autores contam que começaram com uma limpeza cautelosa do próprio catálogo, e que ele inchou a ponto de precisarem parar quase tudo por dias, em duas ocasiões [@halevy2016, p. 8]. Até quem constrói a cura pode criar um pântano de fichas.

A regra da secretaria para o dado bruto, expirar em 60 dias salvo se alguém pedir para ficar, resolve o caso comum. Ela inverte o padrão: **para sumir, ninguém precisa fazer nada; para durar, alguém precisa falar**. O perigo mora no intermediário promovido em silêncio, a tabela de rascunho que um relatório passou a ler. Quando algo temporário ganha um leitor fixo, está na hora da ficha.

## Quem acumula às vezes trabalha melhor
Existe pesquisa sobre a pessoa que guarda tudo no computador do trabalho, e ela não confirma o sermão. Changchun Gao e Chin-Cheh Yu fizeram três levantamentos com funcionários. Acumular mais apareceu ligado a **melhor** desempenho, com um efeito contrário por meio do esgotamento [@gaoyu2025]. São questionários em que a pessoa avalia a si mesma, e correlação não diz o que vem antes. Lemos só o resumo.

Use o achado como freio. Quem guarda cinco versões pode estar se protegendo de um sistema que perde coisas, de uma chefia que muda de ideia ou de uma auditoria que pede provas. Antes de cobrar limpeza, pergunte do que a pessoa está se defendendo. Se a cópia particular existe porque a tabela oficial muda sem aviso, o defeito está na oficial.

## Quem perde com a limpeza, e quem perde sem ela
**A pessoa que está nos dados** perde com o pântano, e não foi convidada para a reunião. A criança da lista de transporte não sabe que a tmp_final_v3 existe. A ordem por leituras, da solução do desafio, a deixa por último. Por isso a fila precisa das duas perguntas: quem lê, e quem pode ser prejudicado.

**Quem contesta** perde com a faxina. O que uma instituição considera sem valor pode ser a única prova de alguém que ela tratou mal. O edital público de eliminação existe para isso: dá a quem está de fora a chance de dizer "não apague".

**Quem documenta** costuma ser quem tem menos poder na equipe, e o trabalho não aparece em lugar nenhum. Se a meia hora por tabela não entrar no plano de alguém, ela sairá do almoço da pessoa mais nova.

**Quem herda uma coleção gigante** recebe os defeitos dela ampliados. Abeba Birhane e colegas compararam duas versões de uma coleção de imagens e textos recolhidos da internet, com 400 milhões e 2 bilhões de itens, usadas para treinar modelos. O conteúdo de ódio subiu quase 12% na maior, e modelos treinados nela associaram mais rostos de homens e mulheres negras à palavra "criminoso" [@birhane2023]. Os autores usam no título a palavra desta aula: pântanos de dados. Tamanho não dilui sujeira.

::: debate A metáfora ajuda ou atrapalha?
**A favor.** "Pântano" cabe em uma frase, e a diretoria entende em dez segundos. Deu nome a um problema que os revisores técnicos admitem ter sido tratado mais como risco do que como tarefa [@sawadogo2020, p. 22].

**Contra.** A palavra culpa a água. Quem vende limpeza gosta dela, porque promete um "antes e depois". Ela esconde que o acúmulo é um resultado previsível de quem paga e de quem se beneficia. E um pântano de verdade é um ecossistema rico, que muita cidade se arrependeu de aterrar.

**Leitura desta aula.** Use a palavra para abrir a conversa e largue-a na segunda reunião. A partir daí, fale de contagens: quantas tabelas sem responsável, quantas leituras cobertas, quantas com dado de pessoa.
:::

## O que a evidência sustenta hoje
| Afirmação | Situação |
|---|---|
| Sem descrição, o dado se perde com o tempo | Medida em dados científicos: 516 artigos, 20 anos [@vines2014] |
| Uma parte grande dos acervos não tem quem responda | Medida em poucos lugares; varia muito conforme a unidade |
| Tempo parado sozinho escolhe mal o que apagar | Medida em arquivos pessoais [@khan2021, p. 14]; conta desta aula para tabelas anuais |
| Mais de 60% dos lagos fracassam | Estimativa de consultoria, sem método aberto. Não use |
| Ficha na entrada reduz o pântano | Argumento e modelo. Não encontramos estudo que compare organizações com e sem porta |
| Comprar catálogo resolve | Um estudo com 12 multinacionais descreve iniciativas muito diferentes sob o mesmo nome e aponta a falta de pesquisa sobre a implantação [@labadie2020] |

A quinta linha é a escolha central desta aula, e está escrita como o que é: uma aposta bem argumentada.

# agora
## Um roteiro de doze semanas para o acervo antigo
A decisão da secretaria reservou uma pessoa por um dia na semana, durante três meses. O roteiro cabe nisso. É proposta desta aula.

| Semanas | O que fazer | O que mostrar no fim |
|---|---|---|
| 1 | Fechar a porta: nada novo de uso geral sem ficha; bruto com 60 dias | A regra em uma página |
| 2 | Sortear 30 tabelas e responder às três perguntas | A proporção sem responsável, com a margem |
| 3 e 4 | Procurar dado de pessoa por nome de coluna e por amostra; restringir o acesso no mesmo dia | Quantas foram fechadas |
| 5 a 8 | Ficha para as mais lidas, com quem sabe, em conversas de meia hora | Parte das leituras coberta |
| 9 e 10 | Aviso às demais, com a pergunta do uso anual | Quantas responderam e o que disseram |
| 11 | Recusar leituras das que ninguém reclamou | Quantas reclamações apareceram |
| 12 | Arquivar com data; levar a lista à comissão de documentos ou à área responsável | A lista e quem a assinou |

A semana 1 vem primeiro por causa da conta do estoque: limpar com a porta aberta é enxugar com a torneira ligada. A semana 3 vem antes da 5 porque proteger pessoas não espera a fila das leituras.

O **aviso** decide metade do resultado. Um exemplo:

::: exemplo Aviso que se responde em uma linha
"Nair, a tabela fechamento_anual não é lida há 200 dias. Ela serve a algo que acontece uma vez por ano, ou que só acontece se der problema? Responda **sim, em tal mês**; **não**; ou **não sei, pergunte a fulano**. Sem resposta até 15 de março, a leitura será bloqueada, e nada será apagado. Bloqueou o que você usa? Ligue para o ramal 210, e volta em uma hora."
:::

Ele pergunta pelo calendário, aceita "não sei", diz a data, separa bloquear de apagar e mostra a volta.

## Como dizer isto em cada mesa
O mesmo pântano precisa de quatro frases. Os números são os do caso fictício ou das contas desta aula.

| Com quem | O que a pessoa teme | A frase |
|---|---|---|
| Finanças | Pagar por algo sem retorno | "O disco é barato. O caro são duas horas de cada analista que procura entre cinco tabelas parecidas." |
| Proteção de dados | Um vazamento do que ninguém sabia que tinha | "Hoje não consigo dizer onde há endereço de aluno. Em 30 dias, consigo, com margem." |
| Equipes | Mais um formulário | "São sete linhas, uma vez, em conversa. Em troca, param de ligar para você." |
| Direção | Uma promessa que não se cumpre | "Em doze semanas, as tabelas mais lidas terão quem responda. O resto diminui devagar, e eu mostro a curva." |

Não prometa "o lago limpo". Prometa a parte das leituras coberta por ficha, a parte da amostra sem responsável e quantas tabelas com dado de pessoa foram fechadas. Os três números podem piorar no primeiro mês, porque você passou a olhar.

## Quando não fazer isto
**Com menos de umas trinta tabelas,** uma conversa de uma tarde e uma planilha resolvem. **Se o lago será desligado em meses,** proteja o dado de pessoa, cumpra a guarda obrigatória e não documente o resto. **Se há processo, auditoria ou investigação em curso,** suspenda toda eliminação e fale com o jurídico antes de tocar em qualquer coisa. **Se ninguém tem poder para manter a porta fechada,** consiga isso primeiro.

## Exercícios, do reconhecimento à conta
Os casos são fictícios, e os números, inventados.

::: exercicio 1. Quatro tabelas da farmácia do hospital
Diga o destino de cada uma e que pergunta falta: (a) estoque_lotes, responde Dalva, "lotes por validade", lida ontem; (b) recall_2023, ninguém responde, "pacientes que receberam o lote recolhido", parada há 700 dias; (c) teste_joao, ninguém responde, sem descrição, criada há 12 dias; (d) validade_backup, responde Dalva, "igual à estoque_lotes", parada há 40 dias.
:::

::: solucao
(a) Fica. (b) É a armadilha. Dois anos sem leitura, sem dona, e é a única lista de quem precisa ser chamado se o lote der problema de novo. Restrinja o acesso, porque é dado de saúde, e pergunte à farmácia clínica e à área que cuida da guarda de prontuários; não arquive como as outras. (c) Nada a fazer: é rascunho recente e o prazo do dado bruto cuida dela. Pergunte a João se tem dado de paciente. (d) "Igual a" é uma afirmação a conferir: mesma origem, ou conteúdo parecido? Se for cópia mesmo, sai. Se for a única foto de como o estoque estava em certa data, é outro documento.

A regra dos 90 dias mandaria (b) para o arquivo e ignoraria (d). As duas decisões seriam ruins.
:::

::: exercicio 2. Vale a ficha?
Escrever uma ficha custa meia hora. Reconstruir custa seis. A equipe perde gente depressa: a chance de quem sabe não estar mais lá quando perguntarem é de 40%. (a) A partir de que chance de procura a ficha compensa? (b) Um conjunto bruto tem 5% de chance de ser procurado. O que fazer? (c) O que muda se dez pessoas diferentes forem reconstruir, cada uma por si?
:::

::: solucao
(a) $0{,}5/(0{,}5+0{,}4\times 6)=0{,}5/2{,}9\approx 17\%$. (b) Não escrever a ficha completa. Origem e data, que a carga registra sozinha, e prazo para sair. (c) O custo de esperar cresce com o número de reconstruções. Com dez, a parte perdida vira $10\times 0{,}4\times 6=24$ horas, e o limite cai para $0{,}5/24{,}5\approx 2\%$. Então até os 5% do item (b) justificariam a ficha. A lição: **o número de leitores que não conversam entre si** pesa mais que a chance de procura.
:::

::: exercicio 3. O mutirão e a porta
Uma prefeitura recebe 25 tabelas por mês, 40% com ficha, e resolve sozinha 5% do acervo sem ficha por mês. (a) Para onde vai o estoque? (b) Um mutirão retira 200. Quanto sobra da vantagem em um ano? (c) Uma porta leva a 80% com ficha. Para onde o estoque vai? (d) A diretora só pode aprovar um dos dois. O que você pergunta a ela antes de responder?
:::

::: solucao
(a) $25\times 0{,}6\div 0{,}05=300$. (b) $200\times 0{,}95^{12}\approx 108$. (c) $25\times 0{,}2\div 0{,}05=100$. (d) O prazo e o motivo. Se há uma auditoria em quatro meses, o mutirão ganha. Se a pergunta é onde estaremos em três anos, a porta ganha, e a prefeitura terá paz sem novos mutirões. Uma boa resposta avisa que os 5% ao mês são o número mais frágil: ninguém o mediu, e ele define tudo.
:::

::: exercicio 4. A quarentena do semestre
Um relatório é usado a cada 182 dias. A equipe olha tabelas paradas há mais de 60 dias e espera 45 depois do aviso. (a) Que fração dos relatórios semestrais se revela durante a espera? (b) Que espera pegaria todos? (c) Que hipótese da conta é a mais frágil?
:::

::: solucao
(a) $45/(182-60)=45/122\approx 37\%$. (b) 122 dias. (c) A de que a data da faxina não tem relação com o calendário do relatório. Faxinas acontecem em janeiro e julho, quando há calma, e é justamente quando muitos relatórios semestrais acabaram de ser lidos ou estão para ser. O erro pode ir para os dois lados. Perguntar pelo calendário dispensa a hipótese.
:::

::: exercicio 5. O que a amostra autoriza
Em 1.200 tabelas sem ficha, você sorteou 100 e não achou dado de pessoa. O gerente quer escrever "o acervo não contém dados pessoais". Corrija a frase e diga o que faria em seguida.
:::

::: solucao
$1-0{,}05^{1/100}\approx 3{,}0\%$; em 1.200, até umas 35. A frase: "em 100 tabelas sorteadas não encontramos dado de pessoa; com 95% de confiança, menos de 3% do acervo tem". Em seguida, uma busca por nome de coluna (cpf, nome, endereco, nasc) nas 1.200, que é barata e encontra o que o sorteio não encontra. As duas juntas falham em um caso: coluna chamada "obs", com texto livre. Olhe as "obs" à mão.
:::

::: exercicio 6. Prove que o mais velho não é o mais morto
Um acervo tem tabelas abandonadas, criadas em datas espalhadas ao longo dos anos, e tabelas de uso anual vivas. Alguém propõe apagar "as 10% mais paradas". Mostre que, passado um tempo longo de acúmulo, essa regra quase não atinge as anuais, e explique por que ela ainda pode ser ruim.
:::

::: solucao
Uma tabela anual viva nunca passa de 365 dias parada, porque é lida a cada 365. Uma abandonada acumula dias sem limite. Se mais de 10% do acervo está abandonado há mais de um ano, as 10% mais paradas têm todas mais de 365 dias, e nenhuma anual viva está entre elas. A regra, então, é segura contra uso **anual**.

Continua ruim por dois motivos. Há usos sem período: a lista do lote recolhido, a prova em um processo, que só servem se algo acontecer. O tempo parado não os distingue do abandono, por mais que se espere. E a regra não olha quem está nos dados: a mais perigosa pode ter 300 dias. O resultado limita o erro de um tipo e não diz nada sobre os outros.
:::

::: exercicio 7. Quatro escolas, uma tabela
A tabela reclamacoes_2015 guarda queixas de moradores sobre um loteamento. A área que a criou foi extinta. Ninguém a lê há anos. Diga o que Jenkinson, Schellenberg, Booms e Menne-Haritz fariam, segundo o resumo desta aula, e o que você faria.
:::

::: solucao
**Jenkinson:** a decisão cabia a quem produziu, e quem produziu não existe mais; não sendo cópia idêntica, não se destrói. **Schellenberg:** o valor primário acabou com a área; o secundário é alto, porque prova o que os moradores disseram e quando. Guarda-se. **Booms:** importa para um grupo da sociedade, e o critério deve ser o da época das queixas. Guarda-se. **Menne-Haritz:** depende de haver a mesma informação em outro lugar, por exemplo, nos processos.

As quatro convergem para não apagar sem olhar, por caminhos diferentes. Uma boa resposta percebe que há dado de pessoa, e que o motivo de guarda precisa ser escrito e o acesso, restrito. Também percebe que "ninguém lê há anos" não pesou em nenhuma das quatro.
:::

## Uma questão de qualificação: a ferrovia que quer apagar tudo até dezembro
::: exercicio O caso da Companhia Linha Verde
A Linha Verde opera trens urbanos e tem um lago com 4.000 tabelas. O diretor de tecnologia quer eliminar, até dezembro, tudo o que estiver parado há mais de 180 dias. Você recebeu estes fatos:

1. 2.480 tabelas (62%) não têm responsável. Elas ocupam 4% do espaço e custam R\$ 900 por mês.
2. Tabelas com ficha recebem 81% das leituras feitas por pessoas.
3. Uma amostra sorteada de 150 tabelas sem responsável achou 3 com CPF de passageiros.
4. A fornecedora do catálogo mostra um painel com "95% das tabelas descritas" depois de ligar a geração automática.
5. A segurança operacional diz que investigações de acidente usam telemetria de até cinco anos atrás e que "às vezes ficamos dois anos sem abrir nada".
6. A equipe tem três pessoas, e uma sai em março.

Escreva um parecer de até duas páginas com a recomendação, o preço e o que faria você mudar de ideia.
:::

::: solucao Uma resposta defensável, comentada
**O argumento do custo não se sustenta.** Novecentos reais por mês não pagam nem as horas de discutir o plano. Se a economia for o motivo declarado, o parecer deve dizer isso com educação e perguntar qual é o motivo real. Pode ser risco, e aí a conversa muda.

**O risco é real e tem tamanho incerto.** Três em 150 é 2%, com intervalo de 95% de 0,4% a 5,7%. Nas 2.480, algo entre 10 e 142 tabelas com CPF, com 50 como melhor palpite. A primeira ação é achar e fechar essas, em semanas, sem esperar dezembro. Não depende de saber o que está parado.

**A regra dos 180 dias pega a telemetria.** O fato 5 é o fechamento anual em versão grave: uso sem período, condicionado a um acidente. Essas tabelas saem da regra por assunto, com a segurança operacional como responsável, antes de qualquer lista. Sendo concessão ou empresa pública, verifique também a obrigação de guarda e a autorização arquivística.

**O painel de 95% mede texto, e não descrição.** Sorteie 50 das geradas e dê a alguém da operação. Se a pessoa não conseguir dizer o que é uma linha, o número não vale. Os 81% das leituras cobertas informam mais.

**A saída de março é o prazo verdadeiro.** O que essa pessoa sabe some na data dela, e não em dezembro. As primeiras seis semanas são conversas com ela sobre as tabelas que só ela entende.

**Recomendação A:** porta fechada já; CPF localizado e restrito em 30 dias; conversas até março; aviso com pergunta de calendário e bloqueio de leitura no segundo semestre; arquivo com treze meses antes de eliminar. **Preço:** o diretor não terá "tudo apagado" em dezembro. **Recomendação B:** a mesma, com eliminação em dezembro de um grupo pequeno e seguro, por exemplo, cópias de origem conhecida e resultados intermediários que se refazem. Dá ao diretor uma entrega visível. **O que mudaria a recomendação:** prova de vazamento em curso, que antecipa tudo; ou ordem judicial de guarda, que suspende.

**Critérios de correção:** separar custo, risco e memória (2 pontos); usar o intervalo da amostra (2); tirar a telemetria por assunto, e não por data (2); desconfiar dos 95% com um teste concreto (1); tratar a saída de março (2); dar ao diretor algo que ele possa aceitar (1). Quem só escrever "contratar um catálogo" não passa: já existe um.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Perguntar pelo calendário no aviso reduz os arrependimentos?

**Método.** Em um acervo com ao menos 400 tabelas paradas, sortear metade para o aviso comum ("será arquivada em 30 dias") e metade para o aviso com a pergunta do uso anual. Bloquear, em vez de apagar, nos dois grupos.

**Medida principal.** Pedidos de reabertura em doze meses por cem tabelas bloqueadas. **Secundárias:** taxa de resposta e tempo gasto por quem responde.

**Unidade de sorteio.** A pessoa avisada, e não a tabela: quem recebe dez avisos aprende com o primeiro.

**Ameaças.** Um semestre não vê o ciclo anual inteiro. Comece a contar os pedidos no semestre e publique o ano completo depois. Quem perdeu a tabela pode reconstruí-la calada, sem pedir reabertura; entreviste uma amostra. E uma organização só não autoriza conclusão geral.

**Ética.** Nada é apagado durante o estudo. Tabelas com dado de pessoa ficam fora do sorteio e são tratadas já.

# lembrar
## O debate de agora: ficha na entrada ou busca inteligente depois?
Duas famílias de solução disputam o orçamento.

**Descrever na entrada.** Quem sabe escreve, uma vez, com poucos campos. É a escolha desta aula. O preço é atrito, e o risco é a fachada.

**Recolher depois, sem pedir nada a ninguém.** O sistema do Google descrito em 2016 foi construído assim, de propósito: observa os conjuntos depois de criados, sem mudar o trabalho das equipes, e deduz dono, esquema e ligações [@halevy2016, p. 1, 3]. O preço é a incerteza: os autores tratam várias dessas informações como palpites. E eles mantêm um lugar para a descrição escrita pela dona, que serve de sinal de importância na busca [@halevy2016, p. 5, 9].

**Com modelos de linguagem,** a segunda família ganhou força, porque a máquina agora escreve a frase. O estudo das colunas mostra até onde: vai bem no que está no banco e mal no que está na cabeça de Caio [@wretblad2024, p. 6]. Mads Thomsen chegou a uma conclusão parecida em dissertação na Universidade de Aalborg, com dados de sensores de uma companhia de água dinamarquesa: a melhor facilidade de uso veio do caminho do meio, com parte colhida pela máquina e parte dada por quem conhece a rede [@thomsen2022, p. 6]. Foi um protótipo, avaliado pelo próprio autor.

A leitura desta aula é que as duas famílias respondem a perguntas diferentes. A colheita automática diz **o que há**. A ficha diz **o que significa e quem decide**. Um lago com busca excelente e sem donas é um pântano com boa iluminação.

::: debate E se guardar tudo for a decisão certa?
**A favor.** O disco custa pouco: em Stuttgart, metade das contas sem uso ocupava 3,4% do espaço [@schembera2019, p. 10-11]. As fitas da Lua mostram que o valor pode aparecer décadas depois, com uma tecnologia que ninguém previu. E apagar não tem volta.

**Contra.** Quem defende guardar tudo olha para o dado e esquece quem está nele. A lei brasileira manda eliminar o dado pessoal depois do término do tratamento, salvo exceções [@lgpd, art. 16]. E a massa enterra: Jenkinson já temia, em 1922, o historiador soterrado pelos manuscritos das próprias fontes [@guimaraes2018, p. 38].

**Quando cada lado tem razão.** Para dado sem pessoa, que não se refaz, como a medição de um rio ou a gravação de um evento, guardar com três linhas de descrição é barato e sensato. Para dado de pessoa, a pergunta é a finalidade. Para cópia e resultado que se recalcula, sai. A discussão "guardar ou apagar" costuma ser estéril porque mistura os três.
:::

## Perguntas em aberto
::: aberto Dá para medir quanto um acervo é pântano?
A revisão de Sawadogo e Darmont não encontrou medida objetiva de eficiência dos sistemas de metadados [@sawadogo2020, p. 18], e a régua de Gahi é declarada não validada [@gahi2026, p. 5]. **Pergunta:** os seis sinais preveem o tempo que uma pessoa de fora leva para achar o dado certo? **Método:** em uns vinte acervos, medir os sinais e cronometrar pessoas em tarefas reais de busca. **Dado:** tempo, acerto e desistência. **Ameaça:** quem aceita participar costuma ter o acervo mais arrumado.
:::

::: aberto A porta de entrada empurra o dado para fora?
É a segunda condição de revisão da arquitetura desta aula, e não encontramos medida. **Pergunta:** quando a ficha vira obrigatória, quantas tabelas novas deixam de aparecer porque foram para outro lugar? **Método:** comparar equipes que recebem a porta em meses diferentes. **Dado:** entradas no lago, armazenamento em pastas pessoais, entrevistas. **Ameaça:** o que foi para fora é, por natureza, difícil de contar.
:::

::: aberto Quanto tempo uma organização leva para notar uma falta?
O caso dos vídeos levou 100 dias em uma empresa com muita gente olhando [@cohngordon2020, p. 6]. **Pergunta:** qual é a distribuição desse tempo em acervos comuns? **Método:** registrar a data do bloqueio e a data da primeira reclamação, para toda tabela bloqueada. **Dado:** os próprios registros. **Ameaça:** a falta que ninguém nota não entra na conta, e é a que mais interessa.
:::

::: aberto A eliminação pública por edital funciona em meio digital?
O edital supõe que alguém leia e entenda a lista. Uma listagem com nomes de tabelas não diz nada a uma cidadã. **Pergunta:** editais de documentos digitais recebem manifestação? **Método:** levantar editais publicados desde 2020 e as respostas. **Dado:** diários oficiais e pedidos de acesso à informação. **Ameaça:** a ausência de manifestação pode ser concordância ou desconhecimento.
:::

## O que faria esta aula mudar de ideia
Três resultados mudariam a recomendação central.

1. Um estudo em que organizações com porta e ficha **não** tenham dados mais fáceis de achar do que as sem porta, depois de dois anos.
2. Modelos que acertem o sentido de colunas como "rep" sem ajuda, com aviso confiável quando não sabem. Aí a meia hora por tabela deixaria de se pagar.
3. Evidência de que a ficha obrigatória dobra o dado guardado por fora. O remédio estaria alimentando a doença.

O que não mudaria são as contas: uma tabela anual engana a regra dos 90 dias em três de cada quatro dias, e um mutirão sem porta se desfaz. Elas dependem das hipóteses, que estão escritas ao lado.

## Para a segunda-feira
1. **Fechar a torneira vem antes de enxugar.** Que tabelas entraram neste mês sem ficha?
2. **Perguntar pelo calendário** a quem responde por cada tabela parada.
3. **Bloquear antes de apagar**, por mais tempo do que sua organização leva para sentir falta.
4. **Procurar pessoas nos dados** antes de procurar economia.
5. **Conversar com quem está de saída.** A memória vai embora na data dessa pessoa, e não na do projeto.

E uma pergunta para fazer diante de qualquer tabela sem nome: se eu mandar isto embora hoje, quem vai me ligar, em que mês, e o que vou responder?
