# ideia
## "Ativo" quer dizer duas coisas, e a segunda é mais estreita
Quando uma diretora diz "nosso sistema é um ativo", ela costuma ter razão no sentido econômico: a empresa vive dele. Quando a contabilidade responde "não é", ela também costuma ter razão. As duas falam de coisas diferentes.

No sentido econômico, ativo é o que ajuda a produzir valor no futuro. Nesse sentido são ativos a equipe que conhece o sistema, a confiança dos clientes e o hábito de testar antes de publicar. No sentido contábil, ativo é o que passou por uma sequência de portões e ganhou uma linha no balanço, com um valor em dinheiro. Quase tudo o que sustenta uma empresa de tecnologia fica do lado de fora.

O CPC 04 monta quatro portões para um software feito em casa.

1. **Identidade.** O recurso pode ser separado da empresa e vendido, licenciado ou alugado, ou então nasce de um direito legal ou de contrato [@cpc04, item 12].
2. **Controle.** A empresa consegue obter os benefícios e restringir o acesso de outras pessoas a eles [@cpc04, item 13].
3. **Fase e prova.** O gasto é de desenvolvimento, e os seis pontos estão demonstrados [@cpc04, itens 54 e 57].
4. **Custo.** Só entra o que foi gasto a partir da data da prova e que se liga diretamente à criação do software [@cpc04, itens 65 a 67].

```svg alt="Quatro portões em sequência, de cima para baixo: identidade, controle, prova dos seis pontos e custo direto depois da data. Quem falha em qualquer um sai pela direita, para a despesa" legenda="Desça portão por portão. Uma resposta negativa em qualquer altura leva à despesa. Passar pelos três primeiros não resolve: o quarto ainda separa cada gasto pela data e pela ligação com o software."
<svg viewBox="0 0 400 368" font-family="system-ui"><rect width="400" height="368" fill="#0f1419"/><rect x="14" y="14" width="236" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="28" y="36" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">1. Identidade</text><text x="28" y="57" font-size="15" fill="#a9b7c6" text-anchor="start">dá para separar?</text><path d="M250 41H292" stroke="#fb8b8b" stroke-width="2.5"/><path d="M284 35l8 6-8 6" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="270" y="32" font-size="15" fill="#fb8b8b" text-anchor="middle">não</text><path d="M60 68V88" stroke="#34d399" stroke-width="2.5"/><path d="M54 81l6 8 6-8" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="74" y="84" font-size="15" fill="#34d399" text-anchor="start">sim</text><rect x="14" y="90" width="236" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="28" y="112" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">2. Controle</text><text x="28" y="133" font-size="15" fill="#a9b7c6" text-anchor="start">é nosso de fato?</text><path d="M250 117H292" stroke="#fb8b8b" stroke-width="2.5"/><path d="M284 111l8 6-8 6" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="270" y="108" font-size="15" fill="#fb8b8b" text-anchor="middle">não</text><path d="M60 144V164" stroke="#34d399" stroke-width="2.5"/><path d="M54 157l6 8 6-8" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="74" y="160" font-size="15" fill="#34d399" text-anchor="start">sim</text><rect x="14" y="166" width="236" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="28" y="188" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">3. Prova</text><text x="28" y="209" font-size="15" fill="#a9b7c6" text-anchor="start">seis pontos mostrados?</text><path d="M250 193H292" stroke="#fb8b8b" stroke-width="2.5"/><path d="M284 187l8 6-8 6" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="270" y="184" font-size="15" fill="#fb8b8b" text-anchor="middle">não</text><path d="M60 220V240" stroke="#34d399" stroke-width="2.5"/><path d="M54 233l6 8 6-8" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="74" y="236" font-size="15" fill="#34d399" text-anchor="start">sim</text><rect x="14" y="242" width="236" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="28" y="264" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">4. Custo</text><text x="28" y="285" font-size="15" fill="#a9b7c6" text-anchor="start">direto e depois da data?</text><path d="M250 269H292" stroke="#fb8b8b" stroke-width="2.5"/><path d="M284 263l8 6-8 6" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="270" y="260" font-size="15" fill="#fb8b8b" text-anchor="middle">não</text><path d="M60 296V316" stroke="#34d399" stroke-width="2.5"/><path d="M54 309l6 8 6-8" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="74" y="312" font-size="15" fill="#34d399" text-anchor="start">sim</text><rect x="296" y="14" width="92" height="282" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="342" y="160" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">despesa</text><rect x="14" y="318" width="374" height="38" rx="8" fill="#17352b" stroke="#34d399" stroke-width="2"/><text x="201" y="343" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">custo do ativo</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M14 41V314"/></circle></svg>
```

O segundo portão explica uma ausência que incomoda. A equipe não aparece no balanço porque a empresa não controla pessoas. A norma diz isso sem rodeio: o controle sobre os benefícios de uma equipe especializada e do treinamento dela é insuficiente para formar um ativo [@cpc04, item 15]. O programa fica quando alguém pede demissão. O conhecimento de por que ele foi escrito daquele jeito, muitas vezes, não fica. O balanço registra o que permanece sob controle, e uma arquiteta precisa lembrar a sala do que foi embora.

::: definicao Ativo intangível gerado internamente
Recurso não monetário, identificável e sem substância física, controlado pela entidade, do qual se esperam benefícios futuros, criado por ela mesma, e cujo desenvolvimento passou pelos seis pontos. Seu custo é a soma dos gastos diretos **a partir** da data em que passou [@cpc04, itens 8, 13, 57 e 65].
:::

## A palavra decisiva é "demonstrar"
Leia de novo a condição da norma. O ativo é reconhecido somente se a entidade *puder demonstrar* todos os aspectos [@cpc04, item 57]. A frase não pergunta se o projeto é viável. Pergunta o que a empresa consegue mostrar.

A diferença muda o trabalho da equipe técnica. Um projeto excelente, sem registro, gera despesa. Um projeto mediano, com prova técnica, orçamento aprovado e uso definido, gera ativo a partir daquela data. O balanço não mede qualidade de software. Ele mede o momento em que a dúvida ficou pequena o bastante e alguém escreveu por quê.

A norma também diz que tipo de prova pesa mais: a empresa usa o próprio julgamento, com base nas evidências disponíveis naquele momento, e dá maior peso às evidências externas [@cpc04, item 23]. A opinião de quem quer o projeto vale menos que um teste com clientes, um contrato assinado ou um laudo independente.

## No Brasil, o portão já foi muito mais largo
A Lei das Sociedades por Ações, de 1976, tinha um grupo chamado **ativo diferido**. Cabiam nele despesas que contribuiriam para o resultado de mais de um exercício [@lei6404, art. 179, redação original]. Não havia exigência de controle. Um projeto de reorganização, um estudo ou a implantação de um sistema podiam ficar no balanço porque o benefício viria depois.

A porta foi fechada em duas etapas. A Lei 11.638, de 2007, criou o grupo do intangível e estreitou o diferido, que passou a excluir o que fosse só redução de custo ou ganho de eficiência. Em dezembro de 2008, uma medida provisória, convertida na Lei 11.941 de 2009, retirou o diferido da lista. Quem tinha saldo antigo pôde mantê-lo até terminar de amortizar [@lei6404, arts. 179 e 299-A].

A história ajuda a entender um desencontro comum. Pessoas que aprenderam contabilidade antes de 2008 aprenderam que "gasto com benefício futuro é ativo". Era uma leitura correta da lei daquele tempo. Hoje o benefício futuro é uma das condições, e a mais fácil de alegar.

## A mesma linha de código, três contabilidades
O portão contábil não é o único jeito de decidir se software é investimento. Há pelo menos três, e elas discordam no ponto mais interessante: **o que fazer com o fracasso**.

| Quem mede | Para quê | O que conta como ativo | E o projeto que falhou? |
|---|---|---|---|
| Contabilidade da empresa, CPC 04 | informar quem investe e empresta | o desenvolvimento depois da prova | despesa, ou baixa se já era ativo |
| Contas nacionais, manual SNA | medir a economia do país | o gasto com criar software e pesquisa | na pesquisa, entra no valor |
| Economia dos intangíveis | explicar crescimento e lucro | gastos estimados por fórmula, inclusive organização e marca | entra, diluído na estimativa |

A segunda linha surpreende quem vem da contabilidade. Ao explicar a nova série das contas do país, o IBGE cita a regra internacional para a pesquisa sem preço de mercado: por convenção, ela vale a soma dos custos, *incluindo os da pesquisa que não deu certo* [@ibge2015, p. 6]. Para um país, os caminhos errados fazem parte do preço de achar o certo. O mesmo órgão conta que o software já era ativo fixo no manual de 1993, mas só entrou no investimento brasileiro na série com referência em 2010 [@ibge2015, p. 5].

O movimento segue. A revisão de 2025 do manual internacional recomenda tratar também os dados produzidos para uso próprio como ativos de capital. As estimativas experimentais dos Estados Unidos sugerem que a economia de lá teria crescido cerca de 0,07 ponto percentual a mais por ano entre 2002 e 2024 com essa mudança, e a produtividade medida, um pouco menos [@bea2026]. O mundo é igual nos dois cálculos. Mudou o que se chama de investimento.

Quem está certa, a empresa ou o país? Cada regra serve à sua pergunta. O país quer saber quanto esforço foi posto em criar capacidade. Quem empresta dinheiro a uma empresa quer saber o que ela tem hoje. Um erro frequente em apresentações é justificar um tratamento contábil com um argumento das contas nacionais: "software é investimento, o PIB reconhece". Reconhece, com outra finalidade e com os fracassos dentro.

## O que o portão tenta equilibrar
Há uma briga antiga sobre a altura desse portão, e ela não se resolve com boa vontade.

De um lado está a ideia de que o balanço ficou cego. Se fábricas aparecem e programas não, o lucro de quem investe em software é castigado, e quem lê perde informação. David Aboody e Baruch Lev estudaram empresas de software dos Estados Unidos sob a regra de 1985, que permitia ativar parte do desenvolvimento. O valor ativado acompanhava o retorno da ação, e os autores não acharam apoio para a queixa de que o julgamento estragaria a qualidade do lucro [@aboody1998].

Do outro lado está a incerteza. Richard Barker, Andrew Lennard, Stephen Penman e Alan Teixeira propõem trocar a pergunta. O problema não seria ser intangível. Seria **quanta dúvida há sobre o retorno** e se dá para separar o gasto dos demais. Quando a dúvida é grande, qualquer plano de amortização erra o alvo, e o erro contamina o lucro dos anos seguintes. Lançar como despesa, nesse caso, também informa: avisa que o resultado é incerto [@barker2020, p. 1, 12, 15-16].

O CPC 04 fica no meio. Ele obriga a ativar quando a dúvida caiu, e proíbe quando ela ainda é grande. O preço desse meio-termo é entregar a decisão a um julgamento. O resto desta aula trata de como esse julgamento é feito, medido e, às vezes, abusado.

## O setor pediu a regra e depois pediu o fim dela
O estudo de Aboody e Lev traz um episódio que vale por uma aula de política contábil. A regra dos Estados Unidos que deixava ativar software é de 1985. Em março de 1996, a própria indústria de software pediu que ela fosse abolida.

O que mudou em onze anos? Não foi a natureza dos programas. No começo, as empresas ativavam muito e amortizavam pouco, porque ainda não havia ativo antigo. O lucro subia. Com o tempo, as parcelas do passado alcançaram o valor novo. Em 1995, o efeito das amortizações sobre o lucro quase anulava o da ativação. Os autores levantam a hipótese de que essa perda de vantagem ajude a explicar o pedido [@aboody1998].

É uma hipótese, e eles a escrevem assim. O mecanismo, porém, é certo, e está demonstrado em [aula:capex]: ativar melhora o lucro enquanto o gasto cresce. Quem ouve que "a regra não reflete mais a realidade do setor" pode perguntar em que ano a regra parou de ajudar.

## O slide dos 80%
Uma imagem aparece em quase toda palestra sobre o tema: o valor de mercado das grandes empresas dos Estados Unidos era 20% intangível em 1975 e chegou a 80% em 2020. A conclusão sugerida é que a contabilidade deixou de enxergar a economia.

Brownen-Trinh, Clatworthy, Livne e Xu refizeram a conta e a estenderam para trás. Em 1965, a proporção já estava perto de 60%. O ano de 1975 foi um ponto baixo da bolsa, e começar nele exagera a mudança. Usando patrimônio e previsões de lucro, os modelos deles explicavam em média cerca de 87% do valor de mercado [@iasb2026evid, parágrafo 42].

Há ainda um defeito de definição. A proporção é calculada por diferença: valor de mercado menos patrimônio. O que sobra recebe o nome de "intangível", e nele cabem expectativa, juros e entusiasmo. Chamar a sobra de ativo é dar um nome antes de olhar o que há dentro. O estudo é citado aqui pelo resumo da equipe do IASB.

## Quem é dona do software?
O portão do controle tem uma resposta legal no Brasil, e ela depende do vínculo. Pela Lei do Software, salvo acordo em contrário, pertencem ao empregador, ao contratante de serviços ou ao órgão público os direitos sobre o programa desenvolvido durante um contrato destinado a isso, ou em que essa atividade esteja prevista. O programa que a pessoa faz sem relação com o contrato e sem recursos da empresa pertence a ela [@lei9609, art. 4º].

A palavra "salvo" importa mais do que parece. Um contrato de consultoria pode deixar a propriedade do software com a fornecedora e dar à cliente uma licença. O repositório estar na empresa não resolve a questão. Antes de discutir viabilidade técnica, alguém precisa ler a cláusula de propriedade intelectual.

Um programa também raramente é inteiro da casa. Ele usa bibliotecas abertas que qualquer pessoa pode baixar. A empresa controla o que escreveu, e não as peças públicas. O custo ativado é o do trabalho próprio, e isso costuma vir sozinho, porque a biblioteca não teve preço. O cuidado é não descrever o conjunto como exclusivo em um laudo que outras pessoas vão ler. Esta última recomendação é leitura da aula, e não texto da norma.

## O que não se confunde com isso
**Registro do programa ou patente.** Um registro ajuda a provar controle. Não prova viabilidade nem uso. Volto a isso com o caso de uma universidade brasileira.

**Valor de mercado da empresa.** A diferença entre o que a bolsa paga e o patrimônio não é o custo dos intangíveis esquecidos. A própria norma avisa [@cpc04, item 50].

**Prazo de amortização.** Por quantos anos repartir é a pergunta de [aula:depreciar]. Aqui a pergunta é se existe algo a repartir.

**CAPEX.** O envelope do orçamento e a linha do balanço têm donos diferentes. O encontro dos dois está em [aula:capex].

# imagine
A estufa acerta em separar visita de obra. Acerta também em mostrar que o dinheiro das visitas não foi mal gasto: sem ele, a estufa ficaria no lugar errado. Despesa não é sinônimo de desperdício.

Ela engana em três pontos. A família sabe o dia em que levanta a estufa. Em um sistema feito aos poucos, a busca continua durante a obra, e ninguém toca um sino quando a dúvida acaba.

A estufa pronta é uma só. Um sistema tem partes, e uma delas pode estar provada enquanto outra ainda é aposta. Decidir o que conta como "uma estufa" vai se mostrar mais difícil do que decidir a data.

E a estufa não some quando o plano muda. Um software abandonado perde quase tudo no mesmo dia, porque servia a um único uso, dentro de uma única empresa. A analogia esconde essa fragilidade, e dois casos da parte sobre falhas a mostram com valores.

# preveja
## A intuição erra a data porque já sabe o final
Quem responde "vira ativo, porque é construção" comete um erro com nome conhecido: julga o passado com a informação de hoje. Em dezembro, o sistema existe e funciona. Parece evidente que em março ele já era viável. Em março, ninguém tinha como mostrar.

A norma se protege desse efeito com duas travas. O custo conta a partir da data em que os critérios foram atendidos [@cpc04, item 65], e o que já foi despesa não volta [@cpc04, item 71]. As travas são duras de propósito. Sem elas, cada fim de ano ofereceria a chance de escolher, com o resultado na mão, quanto do passado reclassificar.

A ciência enfrentou a mesma tentação e chegou a uma solução parecida. Brian Nosek e colegas descrevem o problema de quem formula a hipótese depois de ver o dado e, sem má-fé, passa a acreditar que já a tinha. O remédio que defendem é o **pré-registro**: escrever a pergunta e o plano de análise antes de olhar o resultado [@nosek2018]. A data dos seis pontos faz esse papel no balanço. Ela separa o que se sabia do que se descobriu.

A comparação também mostra onde o remédio falha. Um pré-registro vago aceita qualquer resultado. Uma ata que diz "o projeto é considerado viável", sem dizer que teste foi feito e que resultado o derrubaria, tem o mesmo defeito.

## Ativar é comum ou raro? O mesmo número responde as duas coisas
Tente prever: as empresas costumam ativar o que gastam em desenvolvimento? Dois levantamentos grandes, com autores em comum, dão respostas que parecem brigar.

| Levantamento | O que foi contado | Resultado |
|---|---|---|
| 2019, pesquisa e desenvolvimento em geral [@mazzi2019] | casos em que **tudo** virou despesa | 62,2% |
| 2021, software [@dionysiou2021, p. 5] | casos em que **algo** virou ativo | 62,2% |

O número é igual por coincidência, e o sentido é oposto. No segundo levantamento, com 40.241 observações de empresas de 39 países entre 2015 e 2019, o Brasil está entre os lugares em que mais de 80% das observações ativam software [@dionysiou2021, p. 5].

As autoras e os autores explicam a diferença pela incerteza. Um software de uso interno tem prazo mais curto, custo mais previsível e um uso que a própria empresa define, sem depender de haver mercado [@dionysiou2021, p. 7]. É uma conjectura razoável, e eles a apresentam como conjectura.

Existe outra explicação, menos elegante, que o próprio relatório permite. As bases de dados comerciais não separam o software feito em casa do comprado pronto, e as empresas raramente informam essa divisão [@dionysiou2021, p. 7, 38]. Uma licença comprada atravessa os portões com muito mais folga: a norma considera a condição de probabilidade sempre atendida quando o intangível é adquirido à parte [@cpc04, item 25]. Parte dos 62,2% pode ser compra, e não criação.

Os valores também esfriam a conversa. O software ativado somava, na média, 0,6% do ativo total, e 0,2% na mediana [@dionysiou2021, p. 6]. Muita empresa ativa, e quase todas ativam pouco.

## Quem decide de perto prefere a despesa
Um terceiro estudo ouviu as pessoas por trás dos números. Mazzi, Slack, Tsalavoutas e Tsoligkas entrevistaram 11 profissionais que preparam demonstrações e 10 que auditam, de vários países. Nos dois grupos apareceu a mesma inclinação: na dúvida, despesa [@mazzi2026, p. 1, 15-17].

O motivo mais citado foi o medo de errar em público. Ativar hoje abre a possibilidade de uma baixa amanhã, com explicações a dar. Lançar como despesa encerra o assunto. Em conversas separadas, alguém que prepara e alguém que audita usaram a mesma comparação para o ato de ativar: apostar [@mazzi2026, p. 19].

São 21 entrevistas, colhidas com quem aceitou falar. Elas não medem frequência. Elas explicam um mecanismo: a norma escreve "deve ser reconhecido", e a sala ouve "pode ser reconhecido, se você quiser se incomodar".

Guarde os três resultados juntos. O levantamento amplo diz que ativar software é comum. O de pesquisa em geral diz que não ativar é comum. As entrevistas dizem que a preferência pessoal é não ativar. Os três podem ser verdade, porque medem populações diferentes. Quem citar um só em uma reunião vai parecer seguro e estará incompleto.

## Três previsões para testar
**A equipe usa método ágil, então não há como ativar.** Falso como regra. Algumas empresas dão exatamente esse motivo nas notas explicativas [@iasb2026jan, parágrafo 32]. A equipe técnica do IASB concluiu que os dois jeitos de desenvolver têm a mesma substância econômica: nos dois, a pergunta é quando, e com que prova, os critérios foram atendidos [@iasb2026out, parágrafos 43 e 44].

**Se o projeto fracassou, a ativação estava errada.** Não necessariamente. A decisão se julga pela evidência que existia no dia. Um fracasso pede baixa agora. Só pede correção do passado se a prova já era insuficiente e isso podia ser sabido, assunto que [aula:depreciar] trata como erro.

**Uma boa funcionalidade traz benefício provável.** Ronny Kohavi e colegas reuniram a experiência de testes controlados na Microsoft: só cerca de um terço das ideias melhorou a medida que pretendia melhorar. Um terço não mudou nada, e um terço piorou [@kohavi2009, p. 7-8]. São ideias que alguém competente quis construir. O texto admite um viés, porque se testa mais quando há dúvida. Ainda assim, "a equipe acredita que vai ajudar" é uma prova fraca para o quarto ponto da norma.

# rodar
## O calendário da prova vale mais que o tamanho do gasto
Na Candeia, 50 ficaram fora do ativo por causa de uma data. Se a prova tivesse saído no mês 2, com a mesma equipe e o mesmo código, eles teriam entrado. Isso convida a uma pergunta honesta e a uma desonesta. A desonesta é "como antecipamos a data no papel?". A honesta é "como descobrimos mais cedo se isto funciona?".

A segunda tem uma resposta que a pesquisa operacional conhece bem. Suponha um projeto que só serve se todas as partes derem certo. Cada parte custa $c_i$ para ser construída e testada, e tem chance $p_i$ de funcionar. Em que ordem trabalhar?

::: teorema Primeiro o que elimina dúvida por menos dinheiro [@deshpande2013, p. 3 do arquivo]
Se o projeto para na primeira parte que falha, e as chances são independentes, o gasto esperado é mínimo quando as partes são feitas em ordem crescente de $c_i / (1 - p_i)$.
:::

::: demonstracao
Tome duas partes vizinhas, $a$ e depois $b$, e seja $P$ a chance de o projeto chegar até elas. O gasto esperado das duas é $P(c_a + p_a c_b)$. Trocando a ordem, é $P(c_b + p_b c_a)$. O que vem antes e depois não muda, porque o produto $p_a p_b$ é o mesmo. A primeira ordem é melhor quando $c_a + p_a c_b \le c_b + p_b c_a$, isto é, $c_a(1-p_b) \le c_b(1-p_a)$, ou $c_a/(1-p_a) \le c_b/(1-p_b)$. Enquanto houver um par vizinho fora dessa ordem, trocá-lo não piora o custo. Depois de um número finito de trocas, todas as partes estão em ordem crescente.
:::

O resultado é conhecido na área como regra para testar uma conjunção; a prova acima é da aula. Aplique a regra a um sistema de encomendas fictício e meça duas coisas: o gasto esperado e quanto do desenvolvimento acontece **depois** de a dúvida técnica acabar. A dúvida acaba quando nenhuma parte que falta tem chance menor que 95%. Esse corte é inventado, porque a norma não dá número.

| Parte | Custo | Chance de funcionar | Custo ÷ chance de falhar |
|---|---|---|---|
| pagamento | 30 | 70% | 30 ÷ 0,30 = 100 |
| cálculo de frete | 40 | 80% | 40 ÷ 0,20 = 200 |
| relatórios | 60 | 98% | 60 ÷ 0,02 = 3.000 |
| telas | 90 | 99% | 90 ÷ 0,01 = 9.000 |

A regra manda seguir a última coluna, do menor para o maior. Agora calcule o gasto esperado nas duas ordens. O custo de cada parte é multiplicado pela chance de o projeto ainda estar de pé quando ela começa.

**Fácil primeiro:** telas, relatórios, frete, pagamento.

| Parte | Chance de chegar até ela | Gasto esperado |
|---|---|---|
| telas | 100% | 90,0 |
| relatórios | 99% | 60 × 0,99 = 59,4 |
| cálculo de frete | 0,99 × 0,98 = 97% | 40 × 0,97 = 38,8 |
| pagamento | 0,97 × 0,80 = 78% | 30 × 0,776 = 23,3 |
| total | | 211 de 220 |

**Dúvida primeiro:** pagamento, frete, relatórios, telas.

| Parte | Chance de chegar até ela | Gasto esperado |
|---|---|---|
| pagamento | 100% | 30,0 |
| cálculo de frete | 70% | 40 × 0,70 = 28,0 |
| relatórios | 0,70 × 0,80 = 56% | 60 × 0,56 = 33,6 |
| telas | 0,56 × 0,98 = 55% | 90 × 0,549 = 49,4 |
| total | | 141 de 220 |

Falta o que vem depois da prova. Na primeira ordem, a última dúvida é o pagamento, que é também a última parte: sobra 0. Na segunda, a dúvida acaba com o frete, e sobram relatórios e telas: 60 + 90 = 150.

As duas ordens entregam o mesmo sistema. Começar pelas telas agrada nas demonstrações, custa 211 em média e deixa a dúvida para o fim: quando ela acaba, não sobra desenvolvimento para ativar. Começar pelo pagamento e pelo frete custa 141 em média, porque o fracasso, quando vem, vem barato. E 150 dos 220 são gastos depois da prova.

Leia a consequência na direção certa. **A ordem é boa porque poupa dinheiro e revela o fracasso cedo.** O ativo maior é um efeito colateral. Se alguém propuser reordenar o projeto só para aumentar o ativo, a sequência deixou de servir ao projeto. A regra supõe chances independentes e um projeto que não serve pela metade. Quando partes isoladas já têm uso, o raciocínio é outro, e é o assunto do próximo título.

## Um jogo, três balanços
O que é "o ativo" quando um sistema tem várias partes? Em outubro de 2026, a equipe técnica do IASB levou essa pergunta a público com um caso [@iasb2026out, apêndice B]. Uma empresa aprova em janeiro um jogo com cinco funcionalidades. As duas primeiras usam técnica conhecida. A terceira só fica provada no fim de junho. O jogo é lançado em outubro com essas três. As duas últimas são abandonadas em dezembro.

O documento compara três jeitos de definir a unidade. Os valores a seguir são da aula: 10 por mês nas funcionalidades 1 e 2 juntas, 10 na terceira, 10 nas duas últimas.

```svg alt="Linha do ano com três faixas por visão. Na visão A, projeto inteiro, nada vira ativo. Na visão B, cada funcionalidade, entram 125. Na visão C, menor conjunto útil, entram 70, de julho a meados de outubro" legenda="O mesmo gasto de 290 em três visões. Em cada uma, a primeira faixa são as funcionalidades 1 e 2, a segunda é a 3, e a última são a 4 e a 5. O verde é o que entra no ativo. As datas vêm do caso do IASB; os valores são inventados."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><text x="24.0" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">jan</text><text x="204.0" y="22" font-size="15" fill="#facc15" text-anchor="middle">prova</text><text x="309.0" y="22" font-size="15" fill="#c084fc" text-anchor="middle">estreia</text><path d="M204.0 30V266" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><path d="M309.0 30V266" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 5"/><text x="24" y="52" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">A. Projeto inteiro</text><text x="384" y="52" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">ativo 0</text><rect x="39.0" y="58" width="270.0" height="11" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5"/><rect x="39.0" y="71" width="270.0" height="11" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5"/><rect x="39.0" y="84" width="330.0" height="11" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5"/><text x="24" y="128" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">B. Cada funcionalidade</text><text x="384" y="128" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">ativo 125</text><rect x="39.0" y="134" width="270.0" height="11" fill="#1f6b50" stroke="#34d399" stroke-width="1.5"/><rect x="39.0" y="147" width="165.0" height="11" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5"/><rect x="39.0" y="160" width="330.0" height="11" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5"/><rect x="204.0" y="147" width="105.0" height="11" fill="#1f6b50" stroke="#34d399" stroke-width="1.5"/><text x="24" y="204" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">C. Menor conjunto útil</text><text x="384" y="204" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">ativo 70</text><rect x="39.0" y="210" width="165.0" height="11" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5"/><rect x="39.0" y="223" width="165.0" height="11" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5"/><rect x="39.0" y="236" width="330.0" height="11" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5"/><rect x="204.0" y="210" width="105.0" height="11" fill="#1f6b50" stroke="#34d399" stroke-width="1.5"/><rect x="204.0" y="223" width="105.0" height="11" fill="#1f6b50" stroke="#34d399" stroke-width="1.5"/><rect x="24" y="276" width="16" height="14" fill="#1f6b50" stroke="#34d399"/><text x="48" y="289" font-size="15" fill="#e6edf3" text-anchor="start">entra no ativo</text><rect x="200" y="276" width="16" height="14" fill="#3f2529" stroke="#fb8b8b"/><text x="224" y="289" font-size="15" fill="#e6edf3" text-anchor="start">fica na despesa</text></svg>
```

- **Visão A, o projeto inteiro.** As funcionalidades 4 e 5 continuam incertas até serem abandonadas. A dúvida delas contamina tudo. Ativo: zero, mesmo com o jogo vendendo desde outubro.
- **Visão B, cada funcionalidade.** As duas primeiras entram desde 15 de janeiro, e a terceira, desde 30 de junho. Ativo: $90 + 35 = 125$. Só que ninguém pretendia vender as duas primeiras sozinhas.
- **Visão C, o menor conjunto que traz benefício.** As três primeiras formam a unidade, que fica provada em 30 de junho. Ativo: $20 \times 3{,}5 = 70$.

A equipe técnica se inclina pela terceira, e avisa que é uma inclinação inicial, sem decisão do conselho [@iasb2026out, parágrafos 34 a 38]. O apelo dela é ligar a unidade ao que a administração de fato pretende usar. Uma arquiteta reconhece a ideia: é o recorte que as equipes chamam de primeira versão útil.

O resultado incomoda e ensina. Entre zero e 125, nenhuma linha de código mudou, nenhuma data mudou, nenhum valor foi escondido. **Mudou o que se chamou de uma coisa.** A decisão sobre a unidade vem antes dos seis pontos, e quase nunca aparece na ata. Ponha na ata.

## Por que a unidade grande quase nunca fica pronta
A visão A tem um problema que cresce com o tamanho. Se a unidade só passa quando *todas* as partes estão provadas, a chance do conjunto é o produto das chances.

| Partes no projeto | Chance de cada uma já estar provada | Chance de todas estarem |
|---|---|---|
| 1 | 95% | 95% |
| 4 | 95% | 81% |
| 8 | 95% | 66% |
| 20 | 95% | 36% |

Oito partes quase certas formam um conjunto duvidoso. A conta supõe independência, e partes do mesmo projeto costumam falhar juntas, então os números servem para mostrar a direção, e não a medida.

A arquitetura entra aqui com um argumento próprio. Se as partes têm contratos claros entre si e podem ser usadas em separado, cada uma pode ser uma unidade, com sua prova, sua data e sua vida. Se tudo depende de tudo, a contabilidade não consegue separar o que a engenharia não separou. **A fronteira do ativo segue a fronteira do sistema.** Dividir só no papel, sem que as partes tenham uso próprio, não passa: o teste é o benefício que a administração espera, e não o desenho do diagrama.

## Uma taxa única envelhece em silêncio
Empresas com centenas de projetos pequenos procuram um atalho: descobrir uma vez que fração do gasto é desenvolvimento e aplicar a mesma taxa todo ano. A tabela acompanha uma empresa que gasta 100 por ano e usa 78% para sempre. O trabalho muda: com mais sistemas para manter, a fração real de desenvolvimento cai até 58%. O valor ativado é amortizado em três anos, a partir do ano seguinte.

A conta de cada ano tem três passos. O **excesso** é 78 menos a fração real. O que **volta** como despesa é um terço dos excessos dos três anos anteriores. O **efeito no lucro** é o excesso menos o que volta. No ano 4, por exemplo: excesso de 78 − 66 = 12; voltam (0 + 4 + 8) ÷ 3 = 4; o lucro fica 8 maior do que devia.

| Ano | Fração real | Excesso no ativo | Volta como despesa | Efeito no lucro | Saldo indevido |
|---|---|---|---|---|---|
| 1 | 78 | 0 | 0 | 0 | 0 |
| 2 | 74 | 4 | 0 | 4,0 | 4,0 |
| 3 | 70 | 8 | 1,3 | 6,7 | 10,7 |
| 4 | 66 | 12 | 4,0 | 8,0 | 18,7 |
| 5 | 62 | 16 | 8,0 | 8,0 | 26,7 |
| 6 | 58 | 20 | 12,0 | 8,0 | 34,7 |
| 7 | 58 | 20 | 16,0 | 4,0 | 38,7 |
| 8 | 58 | 20 | 18,7 | 1,3 | 40,0 |
| 9 | 58 | 20 | 20,0 | 0 | 40,0 |
| 10 | 58 | 20 | 20,0 | 0 | 40,0 |

```svg alt="Dez anos. As barras do efeito no lucro sobem até 8, caem e chegam a zero no ano 9. A linha do saldo indevido sobe até 40 e fica lá" legenda="Barras: quanto o lucro do ano ficou maior do que devia. Linha: quanto o balanço tem a mais. No ano 9 o lucro já não denuncia nada, e o balanço continua errado em 40."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><path d="M30 220H388" stroke="#a9b7c6" stroke-width="2"/><text x="52" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="77" y="204.8" width="22" height="15.2" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="88" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><rect x="113" y="194.5" width="22" height="25.5" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="124" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="149" y="189.6" width="22" height="30.4" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="160" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="185" y="189.6" width="22" height="30.4" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="196" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><rect x="221" y="189.6" width="22" height="30.4" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="232" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><rect x="257" y="204.8" width="22" height="15.2" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="268" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">7</text><rect x="293" y="215.1" width="22" height="4.9" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="304" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="340" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">9</text><text x="376" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><polyline points="52,220.0 88,204.8 124,179.3 160,148.9 196,118.5 232,88.1 268,72.9 304,68.0 340,68.0 376,68.0" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><circle cx="52" cy="220.0" r="4" fill="#fb8b8b"/><circle cx="88" cy="204.8" r="4" fill="#fb8b8b"/><circle cx="124" cy="179.3" r="4" fill="#fb8b8b"/><circle cx="160" cy="148.9" r="4" fill="#fb8b8b"/><circle cx="196" cy="118.5" r="4" fill="#fb8b8b"/><circle cx="232" cy="88.1" r="4" fill="#fb8b8b"/><circle cx="268" cy="72.9" r="4" fill="#fb8b8b"/><circle cx="304" cy="68.0" r="4" fill="#fb8b8b"/><circle cx="340" cy="68.0" r="4" fill="#fb8b8b"/><circle cx="376" cy="68.0" r="4" fill="#fb8b8b"/><text x="340" y="56" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">40</text><text x="30" y="28" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">linha: saldo indevido</text><text x="30" y="50" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">barra: lucro a mais</text><text x="160" y="180" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">8</text><text x="358.0" y="206" font-size="15" fill="#6aaeff" text-anchor="middle">zero</text><text x="210" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">anos com a mesma taxa</text></svg>
```

O ano 9 é o que interessa. O lucro está certo. A amortização do excesso antigo cancela o excesso novo, e nenhum alarme baseado no resultado toca. O balanço, porém, carrega 40 que não deveriam existir. Há uma conta curta para esse tamanho.

::: teorema O erro que fica
Se a empresa ativa $x$ a mais todo ano e amortiza em $n$ parcelas iguais a partir do ano seguinte, depois de $n$ anos o efeito no lucro anual é zero e o saldo indevido no fim de cada ano é $x(n+1)/2$.
:::

::: demonstracao
Depois de $n$ anos, cada ano recebe $x$ de excesso novo e devolve uma parcela $x/n$ de cada um dos $n$ excessos anteriores, isto é, $x$. O efeito é zero. No fim do ano, do excesso recém-criado resta $x$ inteiro, do anterior resta $x(n-1)/n$, e assim por diante até $x/n$. A soma é $\frac{x}{n}(1 + 2 + \dots + n) = x(n+1)/2$.
:::

Com $x = 20$ e $n = 3$, dá 40, como na tabela. A lição para quem controla é procurar o erro no lugar em que ele mora: comparar a taxa usada com o trabalho real, e não esperar que o lucro reclame. O modelo é inventado. A parte sobre falhas mostra um banco que usou 78% por mais de uma década.

# linhas
## Os seis pontos, com a prova que cada um pede
O caso da Candeia tratou os seis pontos como um bloco. Na vida real, cada um depende de uma pessoa diferente e fica pronto em um dia diferente. **A data do ativo é a do último.**

| Ponto do item 57 | A pergunta de verdade | Quem sabe | Prova que resiste | Prova fraca |
|---|---|---|---|---|
| (a) viabilidade técnica | a parte mais difícil já funcionou? | engenharia | teste da parte arriscada, com data e resultado | "a tecnologia é conhecida" |
| (b) intenção de concluir | alguém com poder decidiu ir até o fim? | patrocinadora | ata de aprovação | item no quadro de tarefas |
| (c) capacidade de usar ou vender | há permissão, dados, integração e gente para operar? | operação, segurança, jurídico | pareceres sem pendência | "depois resolvemos" |
| (d) benefício futuro provável | quem vai usar, e o que muda? | negócio | uso medido em piloto, contrato, custo que some | retorno estimado sem fonte |
| (e) recursos para concluir | o dinheiro e as pessoas estão garantidos até o fim? | finanças | orçamento aprovado para o total | aprovação da primeira fase |
| (f) custo mensurável | dá para separar o gasto deste software? | controladoria | registro por projeto e natureza | rateio de dezembro |

Dois pontos enganam. O terceiro parece redundante e quase nunca é: um sistema pronto que não pode entrar no ar por falta de um parecer não está em condição de uso. O quinto pede o total. A norma aceita um plano de negócios que mostre os recursos e a capacidade de garanti-los [@cpc04, item 61]. Verba liberada para três meses de um projeto de doze prova três meses.

Sobre o quarto, o uso interno conta. Se o software não será vendido, demonstra-se a utilidade dele [@cpc04, item 57]. O benefício pode ser redução de custo [@cpc04, item 17]. E se ele só funciona junto com outros ativos, avalia-se o conjunto, pelo conceito de unidade geradora de caixa [@cpc04, item 60].

## O que entra no custo, hora por hora
Passada a data, ainda há uma peneira. Entram os gastos diretamente atribuíveis: serviços e materiais usados, e salários e benefícios de quem criou o software [@cpc04, item 66]. Ficam fora gastos administrativos e gerais que não se liguem à preparação do ativo, treinamento, e **ineficiências identificadas** [@cpc04, item 67].

Veja uma semana inventada de uma pessoa da equipe, depois da data.

| Horas | O que fez | Destino provável | Por quê |
|---|---|---|---|
| 16 | escreveu o módulo de entrega | custo do ativo | criação direta |
| 6 | testou o módulo | custo do ativo | teste para verificar se funciona |
| 5 | corrigiu falha em outro sistema, já no ar | despesa | mantém o que existe |
| 4 | reuniões do setor | despesa | não se ligam a este software |
| 3 | treinou o atendimento | despesa | treinamento |
| 4 | refez uma tela por erro de especificação | despesa, se a ineficiência for identificada | item 67 |
| 2 | estudou alternativa para uma versão futura | despesa | pesquisa |

São 22 horas de 40. A mesma pessoa, no mesmo projeto, na mesma semana. Quem multiplica o salário inteiro pelo número de meses do projeto está ativando reuniões, treinamento e retrabalho.

A linha do retrabalho é a mais delicada. Refazer faz parte de aprender, e quase todo desenvolvimento refaz algo. A palavra da norma é "identificadas": quando há uma falha reconhecida, com nome e custo, ela não melhora o ativo. Transformar isso em caça a culpados destrói a informação, porque ninguém mais anota o erro. Combine a regra antes e trate a linha como dado do projeto, sem nome de pessoa.

## Depois que o sistema está no ar
A maior parte da vida de um software vem depois da estreia, e a norma é econômica com ela. A maioria dos gastos posteriores mantém o benefício esperado do ativo que já existe, e só em raras ocasiões entra no valor dele [@cpc04, item 20].

"Raras ocasiões" soa estranho para quem publica versões toda semana. A pergunta que separa os casos é o que o sistema passou a fazer que antes não fazia. Só que essa pergunta tem uma dificuldade prática, medida em outro campo.

Kim Herzig e dois colegas da Universidade do Sarre leram, um por um, 7.401 registros de tarefas de cinco projetos abertos em Java. O objetivo era conferir as etiquetas: isto é mesmo conserto de defeito, ou é melhoria? Dos registros marcados como defeito, 33,8% eram outra coisa, como funcionalidade nova, documentação ou reorganização interna [@herzig2013, p. 392]. Os dois que classificaram discordaram entre si em 340 dos 3.093 casos relidos [@herzig2013, p. 393].

O estudo não é sobre contabilidade, e projetos abertos não são empresas. Ele testa a matéria-prima. Se a divisão entre manter e melhorar vem do tipo marcado na ferramenta de tarefas, ela pode errar um terço das vezes na categoria mais comum. Os três apontam uma causa que qualquer equipe reconhece: em muitas ferramentas, "defeito" é a opção que já vem marcada, e quase ninguém corrige depois [@herzig2013, p. 396].

A consequência é barata de aplicar. Sorteie quarenta tarefas por trimestre. Duas pessoas as classificam sem ver a resposta uma da outra. Se discordam muito, o problema é a regra, e não as pessoas. Os exercícios trazem a conta.

## Quando a melhoria é um ativo novo
Suponha que o sistema da Candeia esteja no ar há um ano e receba três obras, em valores inventados.

| Obra | Custo | O que muda | Leitura provável |
|---|---|---|---|
| trocar a versão da linguagem | 30 | nada que a loja perceba | despesa: mantém |
| acelerar a tela de pedidos | 25 | o mesmo, mais rápido | despesa, salvo se abrir um uso que não existia |
| vender para outras livrarias, com contas separadas | 90 | um serviço que não existia | candidata, com nova unidade e nova prova |

A terceira passa de novo pelos quatro portões, desde o começo. Ter passado uma vez não dá passe livre ao que vem depois. Houve busca de alternativas? É pesquisa outra vez. A demanda de outras livrarias foi mostrada, ou suposta?

Falta a pergunta esquecida: a obra **substituiu** alguma coisa? Se o módulo antigo de contas foi desligado, o saldo dele não pode continuar no balanço ao lado do novo. Profissionais ouvidos pelo IASB apontam essa como uma dificuldade real, porque é raro saber quanto do valor antigo pertence à parte trocada [@iasb2026jan, parágrafo 22]. Quem registra o custo por módulo desde o começo tem a resposta. Quem registrou "projeto, 200" vai estimar.

## Enquanto não fica pronto, ele é testado todo ano
Um ativo já em uso é testado quando há sinal de perda. Um intangível **ainda não disponível para uso** é testado ao menos uma vez por ano, com ou sem sinal [@cpc01, item 10]. Faz sentido: é o período em que mais dinheiro se acumula e menos se sabe.

O CPC 01 também lista indícios que a empresa deve considerar, e vários moram na área técnica: mudança adversa no ambiente tecnológico, ativo que se torna ocioso, plano de descontinuar a operação, e evidência *em relatório interno* de que o desempenho é ou será pior que o esperado [@cpc01, item 12].

Leia a última devagar. Um relatório de situação com sinal vermelho é, para a norma, uma fonte de informação sobre o valor do ativo. Se o quadro do projeto diz "atrasado e sem solução" e o balanço diz que está tudo bem, uma das duas folhas está errada. A ligação entre elas raramente existe por processo. Existe quando alguém resolve criá-la.

## O software que é de outra empresa
Para software acessado por assinatura, a decisão de 2021 do comitê da IFRS manda olhar o que a configuração criou. Se a cliente não controla o que foi configurado e a atividade não gera um recurso separado, não há intangível. Um código adicional pode ser outra história, se a cliente obtém os benefícios e restringe o acesso alheio [@ifric2021]. O calendário da despesa em cada tipo de contrato está em [aula:capex].

A pergunta técnica que resolve a maioria das dúvidas cabe em uma linha: *se cancelarmos a assinatura amanhã, o que continua funcionando nas nossas mãos?* Um conector próprio, publicado em infraestrutura da casa, continua existindo, embora perca a serventia. Uma regra escrita dentro da tela do fornecedor some junto.

## O desenvolvimento que não tem fases
A norma pede que se separe a fase de pesquisa da fase de desenvolvimento, e manda tratar tudo como pesquisa se não der [@cpc04, itens 52 e 53]. O texto foi escrito com a imagem de um projeto em etapas. Em ciclos curtos, a equipe pesquisa na segunda e constrói na quarta.

Profissionais ouvidos pelo IASB relataram três dores: dizer quando a pesquisa acabou, dizer o que é "um ativo" e rastrear custos sem folha de horas detalhada. Algumas firmas de auditoria viram um padrão: empresas grandes tendem a lançar tudo como despesa, e as pequenas, a ativar o máximo que podem [@iasb2026jan, parágrafos 18, 22 e 23].

Em outubro de 2026, a equipe técnica pôs três caminhos na mesa.

| Caminho | Como funciona | Ganha | Arrisca |
|---|---|---|---|
| A, por atividade | pergunta a cada tarefa se é pesquisa ou desenvolvimento | aceita pesquisa no meio da obra | exige registro contínuo e caro |
| B, por fase, com guia | define um começo do desenvolvimento e inclui tudo depois | uma decisão só por projeto | pode ativar pesquisa |
| C, sem fases | ficam só os seis pontos | combina com ciclos curtos | aumenta o peso do julgamento e o risco de ativar cedo |

A inclinação inicial é pelo terceiro [@iasb2026out, parágrafos 49 a 59]. Nada disso vale ainda. Uma empresa brasileira que fecha as contas de 2026 aplica o CPC 04 como está, com o item 53 inteiro.

Os Estados Unidos já mudaram a regra deles para software de uso interno. As etapas saíram do texto. A ativação começa quando a administração autorizou e se comprometeu a pagar, e quando é provável que o projeto termine e seja usado. Há um freio: enquanto houver incerteza importante de desenvolvimento, por novidade não testada ou por requisitos que ainda mudam muito, a condição não está cumprida. Vale para exercícios iniciados depois de 15 de dezembro de 2027, com adoção antecipada permitida [@iasb2026jan, parágrafos 9 a 11].

## Dados e inteligência artificial passam pelos mesmos portões
Em janeiro de 2024 entrou em vigor na China uma orientação do Ministério das Finanças sobre dados como recurso da empresa. Ela não inventou critério: aplicou aos dados os mesmos pontos, inclusive viabilidade, intenção, utilidade e custo mensurável [@iasb2026dados, apêndice A]. O que mudou foi o convite.

O resultado do primeiro ano cabe em três números. Cerca de 100 das 5.400 empresas listadas reconheceram dados no balanço de 2024. Eles somavam em média de 1% a 2% do ativo. E perto de um quarto das empresas que reconheceram **alterou o valor depois** [@iasb2026dados, parágrafo 31]. Os números vêm de dois levantamentos citados pelo IASB, que não abrimos. Mesmo assim, a proporção de correções diz algo sobre a dificuldade de responder "o que é nosso, quanto custou e o que isso traz" quando o recurso é uma tabela que muda todo dia.

Com aplicações de IA, a prática relatada é lançar como despesa, porque a viabilidade e o benefício só ficam demonstráveis perto do fim [@iasb2026dados, parágrafo 20]. Combina com o modelo da parte anterior: quando a dúvida é a última a sair, quase nada sobra para ativar. Ajustar um modelo de terceiro acrescenta a pergunta do controle. Se o contrato acabar, uma empresa relatou que perde o modelo e fica com os próprios dados [@iasb2026dados, parágrafo 11].

## O imposto tem outro calendário e outra definição
Ser despesa ou ativo no balanço não decide sozinho o imposto. A Lei 11.196, conhecida como Lei do Bem, permite à empresa que cumpre as condições deduzir, no próprio período, os gastos com pesquisa tecnológica e desenvolvimento de inovação classificáveis como despesa operacional pela legislação do imposto [@lei11196, art. 17].

A definição também é outra. Para essa lei, inovação inclui agregar funcionalidades que tragam melhoria incremental e ganho efetivo de qualidade ou produtividade [@lei11196, art. 17, § 1º]. Um mesmo trabalho pode ser desenvolvimento para o CPC 04, inovação para o incentivo, as duas coisas ou nenhuma.

A consequência para a equipe técnica é prática: pedirão a ela dois registros parecidos, com perguntas diferentes, para leitores diferentes. Vale desenhar um só apontamento que sirva aos dois, com data, natureza e o que foi aprendido. O enquadramento é da área tributária, que precisa confirmar a redação e as condições vigentes no ano.

## Em banco, o balanço ganha e o capital não
Uma instituição financeira tem um leitor a mais, e ele não gosta de intangíveis. No Brasil, os ativos intangíveis estão entre os elementos descontados no cálculo do capital [@cmn4955, art. 5º]. O gasto ativado melhora o lucro do ano e é descontado do capital do mesmo jeito. Na conta prudencial, ativar não compra tempo.

A União Europeia afrouxou essa regra em 2020 e trocou o desconto integral do software por uma amortização prudencial de até três anos, contada a partir da data em que ele fica disponível para uso [@eba2020]. A escolha do prazo mostra desconfiança: três anos é menos do que muitos sistemas centrais duram. O regulador pergunta quanto valeria aquele software se o banco quebrasse, e a resposta costuma ser pouco.

Para quem desenha sistemas em banco, a pergunta muda de "podemos ativar?" para "quem perde se ativarmos e der errado?". O caso britânico da próxima parte responde.

# quebre
## Uma taxa de 78% que ninguém conseguia explicar
Em novembro de 2023, o Royal Bank of Canada fechou acordos com reguladores dos Estados Unidos, de Ontário e do Quebec por causa da contabilidade do software que desenvolvia. O banco não admitiu nem negou as conclusões. Os documentos são públicos e descrevem o método com detalhe raro.

Projetos grandes eram avaliados um a um. Os pequenos, estimados em até 5 milhões de dólares canadenses, iam para um conjunto, e o banco ativava **78% do custo de todos eles**. O motivo era compreensível: olhar projeto por projeto daria trabalho demais. Em 2020 o conjunto passava de 1.200 projetos e consumia de 600 a 700 milhões de dólares canadenses por ano [@sec2023, parágrafos 9 a 12].

De onde vinha o 78%? De 2008 a 2016, de uma divisão: salários, benefícios e honorários sobre o custo total, que incluía também aluguel, energia e treinamento. Se o resultado ficasse perto de 78, a taxa continuava [@sec2023, parágrafo 15]. Olhe o que essa conta mede. Ela diz quanto do gasto era *com gente*. Não diz quanto do trabalho dessa gente era *desenvolvimento*. Planejamento e manutenção entraram no ativo porque também eram feitos por pessoas [@osc2023, parágrafo 22].

Em 2017 o banco passou a fazer estudos: uma pesquisa com quem trabalhava nos projetos e uma amostra deles. O acordo com o regulador de Ontário lista o que deu errado, e a lista serve de prova de estatística [@osc2023, parágrafos 24 e 25]:

- Quando a resposta da pesquisa não combinava com a ideia interna de quanto aquele cargo deveria dedicar ao desenvolvimento, a resposta era **substituída** por outro valor.
- A amostra tinha de 27 a 45 projetos por ano, para um conjunto de mais de mil.
- Projetos de manutenção e de desligamento estavam codificados como desenvolvimento. Quando apareciam na amostra, eram retirados dela como casos fora da curva. Ninguém voltava ao conjunto para procurar os iguais.
- Projetos cancelados permaneciam no ativo.

O segundo item se corrige com mais dados. O primeiro e o terceiro não: cada dado contrário ao 78% era removido antes de contar. O estudo não podia discordar da taxa. **Um controle que não consegue dar uma resposta incômoda não é um controle.**

Agora as proporções, que os reguladores também registram. Não houve alegação de desonestidade, nem prova de dano a investidores, nem efeito material nas demonstrações. O banco corrigiu os processos antes de saber da investigação [@osc2023, parágrafos 32 a 39]. O pagamento aos Estados Unidos foi fixado em 6 milhões de dólares, com abatimento do que fosse pago no Canadá [@sec2023, item IV.B]. É um caso de registro ruim, e não de fraude. Por isso serve tanto: a maioria das empresas que lê esta aula está mais perto dele do que da WorldCom de [aula:capex].

Compare com o modelo da taxa fixa. Um banco que lucrava bilhões por ano não veria a diferença no resultado. O erro só aparece para quem compara a taxa com o trabalho.

## O sistema que nunca entrou no ar, e o capital que já estava gasto
Em 2007, o Co-operative Bank, do Reino Unido, decidiu trocar seus sistemas centrais. Em 2013, cancelou. Uma revisão independente, publicada em 2014, reconstituiu o caminho.

O programa custou 349 milhões de libras até o cancelamento. Enquanto andava, o gasto virava ativo intangível. Em 2012, com o programa pausado, o banco baixou 150 milhões. No meio de 2013, com o cancelamento, mais 148,4 milhões. O restante correspondia a partes que foram entregues e funcionaram [@kelly2014, parágrafos 7.60 a 7.62].

```svg alt="Uma barra de 349 milhões de libras dividida em três: 150 baixados em dezembro de 2012, 148,4 baixados em junho de 2013 e 50,6 que ficaram, com partes entregues" legenda="O gasto de seis anos em uma barra. As duas partes vermelhas somam 298,4 milhões, reconhecidos como perda em seis meses. O valor verde é a diferença calculada pela aula."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><text x="20" y="30" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">349 milhões de libras</text><text x="20" y="54" font-size="15" fill="#a9b7c6" text-anchor="start">gasto do programa, 2007 a 2013</text><rect x="20" y="70" width="154.7" height="66" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="174.7" y="70" width="153.1" height="66" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="327.8" y="70" width="52.2" height="66" fill="#17352b" stroke="#34d399" stroke-width="2"/><text x="97.36389684813753" y="100" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">150</text><text x="251.26647564469914" y="100" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">148,4</text><text x="353.9025787965616" y="100" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">50,6</text><text x="97.36389684813753" y="122" font-size="15" fill="#fbb" text-anchor="middle">dez 2012</text><text x="251.26647564469914" y="122" font-size="15" fill="#fbb" text-anchor="middle">jun 2013</text><path d="M20 150v10H327.8v-10" fill="none" stroke="#fb8b8b" stroke-width="2"/><text x="173.9025787965616" y="182" font-size="15" fill="#fb8b8b" text-anchor="middle">perda reconhecida: 298,4</text><path d="M353.9 140v52" stroke="#34d399" stroke-width="2"/><text x="380" y="210" font-size="15" fill="#34d399" text-anchor="end">partes entregues</text></svg>
```

Seis anos de gasto, seis meses de perda. Entre os dois, os avisos. A revisão lista sete avaliações externas entre 2008 e 2011, e todas apontavam falhas de escopo, planejamento, governança ou capacidade [@kelly2014, parágrafos 7.44 e 7.45]. O programa teve três executivos responsáveis em cinco anos [@kelly2014, parágrafo 7.29]. Os relatos ao conselho falavam em progresso satisfatório, apesar dos percalços [@kelly2014, parágrafo 7.50].

Ponha isso ao lado dos seis pontos. Viabilidade técnica, capacidade de usar, recursos para concluir: cada avaliação externa era uma evidência sobre um deles. O CPC 01 cita relatório interno desfavorável como indício de perda. A revisão não afirma que a contabilidade foi irregular nesse ponto, e nós também não podemos afirmar. A pergunta que fica é de processo: *quem, naquele banco, tinha a tarefa de levar o relatório do projeto até a mesa de quem avaliava o ativo?*

Há um segundo andar no caso. Como intangíveis são descontados do capital, o ativo foi registrado em uma empresa de serviços do mesmo grupo, e não no banco. De início, o banco descontou o valor mesmo assim. Em outubro de 2010, deixou de descontar, em uma mudança que a revisão chama de deliberada, feita para aliviar o capital no curto prazo [@kelly2014, parágrafos 11.23 a 11.27]. Quando o sistema morreu, o golpe veio de uma vez. A revisão do regulador contábil levou o banco a refazer a conta de 2012, e o principal índice de capital caiu de 8,8% para 7,4% [@kelly2014, parágrafo 11.32].

A opinião divergente merece registro. Algumas pessoas ouvidas achavam que o programa tinha melhorado e foi parado cedo demais. A revisão as contradiz [@kelly2014, parágrafos 7.57 a 7.59]. Não há como rodar a história de novo.

## Zero em um dia, sem uma avaliação técnica
A BBC tentou construir, entre 2007 e 2013, um sistema para produzir e guardar programas em formato digital. Gastou 125,9 milhões de libras, ou 98,4 milhões descontado o que recebeu de um fornecedor que saiu. Em maio de 2013, encerrou o programa e reduziu o valor dos ativos a zero [@nao2014, parágrafos 2.17 e 3.2 a 3.3].

O órgão de auditoria registrou um detalhe que inverte o caso anterior. Ao cancelar, a BBC **não tinha** uma avaliação técnica sobre se o sistema poderia ser concluído, nem quanto custaria [@nao2014, parágrafo 2.17]. E algo sobreviveu: um banco de dados de arquivo, com cerca de 5.200 usuários cadastrados e 640 pessoas por semana. Custava 5,3 milhões por ano para operar, contra 780 mil do sistema antigo, que ainda não tinha sido desligado [@nao2014, parágrafo 3.7].

Um ativo com valor zero que centenas de pessoas usam toda semana parece contradição. Não é. O valor contábil olha o benefício líquido esperado. Um sistema pode ser usado e, ao mesmo tempo, custar mais do que devolve. A auditoria também avisa que a sua revisão durou quatro semanas e se apoiou em estudos de outros [@nao2014, parágrafo 2].

Repare por que tudo caiu junto. A explicação dada ao Parlamento foi que grande parte do que se fez só serviria se o conjunto ficasse pronto [@nao2014, parágrafo 2.18]. É a visão A do jogo, vivida: uma unidade grande, em que nada vale até tudo valer. **Partes que funcionam sozinhas são boa arquitetura e também limitam a perda.**

## O que os três casos têm em comum
| | Royal Bank of Canada | Co-operative Bank | BBC |
|---|---|---|---|
| Onde falhou | a medida do que é desenvolvimento | a ligação entre os alertas e o valor | a unidade, grande demais |
| Sinal ignorado | respostas trocadas, casos retirados | sete avaliações externas | entregas fáceis tomadas por progresso |
| O que faltou | regra que pudesse dar outro número | alguém que levasse o alerta | partes úteis em separado |
| Fonte | acordos com reguladores | revisão independente | auditoria pública |

A terceira linha de "sinal ignorado" vem de um achado preciso: a BBC entregou primeiro as partes mais simples, e elas não eram indicadores confiáveis do que faltava [@nao2014, parágrafo 7]. É o "fácil primeiro" do modelo, com valores de verdade.

Três casos não provam frequência. Foram escolhidos porque existe documento público bom, e isso acontece quando algo dá errado. Empresas em que o processo funcionou não geram relatório de auditoria.

## Ativar faz bem ou mal? Depende do que se compara
A literatura sobre os efeitos é grande e dividida. A própria revisão do IASB, de outubro de 2026, qualifica a evidência recente como mista [@iasb2026evid, parágrafo 14].

| Estudo | O que comparou | O que encontrou | O que não resolve |
|---|---|---|---|
| Aboody e Lev, 1998 [@aboody1998] | empresas de software sob a regra dos EUA de 1985 | valor ativado acompanha retorno e lucro futuro | quem ativa escolheu ativar |
| Mohd, 2005 [@mohd2005] | antes e depois da mesma regra, e quem ativa com quem não ativa | menos assimetria de informação entre investidores | uma só regra, um só país |
| Oswald, Ryu e Zarowin, 2026 [@oswald2023] | empresas britânicas obrigadas a mudar em 2005 | quem passou a ativar parou de cortar pesquisa para bater meta e investiu melhor | os grupos diferem em setor e tamanho |
| Motohashi, Takada e Tseng, 2025, citado em [@iasb2026evid, parágrafo 57] | Japão, antes e depois de proibir a ativação | sem a ativação, mais patentes e patentes menos citadas | lemos o resumo do IASB |
| Almaghrabi e outros, 2024, citado em [@iasb2026evid, parágrafo 63] | 311 empresas britânicas | o sinal do valor ativado é mais fraco quando a direção é confiante demais; boa governança compensa | confiança medida pelo tom do texto |

O terceiro é o mais forte sobre causa, porque a lei mudou, e não a vontade da empresa. Ele traz um resultado que contraria a suspeita comum. Obrigadas a ativar, as empresas continuaram cuidando do lucro. Mudou o instrumento: em vez de **cortar** pesquisa, passaram a **ativar** uma fração maior [@oswald2023, p. 2-4]. Maquiar no papel custa menos à empresa do que cancelar um bom projeto. É uma defesa incômoda da ativação: ela melhora o investimento porque oferece um jeito menos destrutivo de enfeitar o número.

Há um dado que impede o otimismo. No levantamento de 39 países, as empresas que ativam software tendem a ser maiores, mais endividadas e a ter incentivos para atingir metas de lucro [@dionysiou2021, p. 6]. É associação, colhida em bases de dados. Ela não diz que o valor ativado é falso. Diz que o motivo para ativar pode não ser só a prova.

Contra isso, David Johnstone e Stephen Penman argumentam que um valor ativado só informa se quem lê consegue avaliar a chance de erro ou de viés. Quando a dúvida sobre o projeto é grande, o ativo pode dar confiança demais [@iasb2026evid, parágrafo 61]. As duas posições se encontram em uma condição: a ativação vale o que vale o processo que a decide.

## Um resultado que perdeu um pedaço e precisou ser refeito
Existe um temor específico para quem trabalha com projetos: depois de ativado, um projeto ruim fica mais difícil de matar, porque a morte aparece como perda no balanço.

Nicholas Seybert testou isso em 2010, em um experimento com estudantes de MBA. Quem havia iniciado o projeto insistiu mais em um projeto ruim quando o gasto estava ativado, e o efeito foi maior em pessoas atentas à própria imagem [@seybert2010]. O artigo tinha também uma pesquisa com executivos. Em 2015, a revista publicou uma retratação parcial, que retirou essa seção [@seybert2015]. O motivo foram dúvidas sobre a origem dos dados.

Em 2016, o autor refez a pesquisa com 79 executivos experientes. As respostas foram na mesma direção: eles acham que a direção continuaria um projeto que fracassa com mais facilidade quando ele está ativado. O artigo novo avisa que repetir o resultado não atesta a veracidade dos dados originais [@seybert2016].

Como usar isso? O experimento continua de pé, com estudantes e papel. A pesquisa refeita mede *crenças* de executivos, e não decisões. O mecanismo é plausível e tem prova moderada. O que uma empresa pode fazer com ele custa pouco: quem decide continuar não deve ser quem assinou a ativação. O tema de encerrar projetos tem aula própria, [aula:matar].

## A decisão que ninguém toma sozinho
A imagem de um profissional que lê a norma e aplica não corresponde ao que as entrevistas mostram. O tratamento sai de uma conversa entre quem prepara e quem audita, com vaivém, e cada lado atribui ao outro parte da cautela. Um dos preparadores disse que, na prática, o julgamento deixa de ser da administração e passa a ser da auditoria [@mazzi2026, p. 22-23].

Isso não torna o resultado arbitrário. Torna o resultado sensível a quem está na sala e ao que levou. Uma equipe técnica que chega com o teste da parte difícil, datado, muda a conversa. Uma equipe que não é chamada deixa os outros dois negociarem sobre uma coisa que nenhum deles viu funcionar.

## Quem paga pela medida
Para separar horas, alguém precisa registrar horas. O apontamento detalhado custa tempo e muda a relação de trabalho: a mesma folha que sustenta o ativo pode virar régua de produtividade individual. Três cuidados reduzem o dano. Registre por projeto e natureza, em blocos de meio dia. Combine por escrito que o dado não será usado para avaliar pessoas. E não deixe que alguém saiba qual resposta agrada: a história dos 78% mostra o que acontece quando a organização já conhece o número que quer.

Há também um efeito de prestígio. Se o trabalho que "vira ativo" recebe aplauso, quem mantém o sistema no ar aparece como custo. Manutenção vai para a despesa porque preserva um benefício que já existia, e não porque vale menos. O caso do banco britânico termina com essa conta: durante os anos do programa, outras melhorias foram adiadas à espera da plataforma nova, e sobrou um acúmulo de trabalho atrasado nos sistemas antigos [@kelly2014, parágrafo 7.63].

# agora
## Uma página que protege a data
O registro abaixo é da Candeia, com valores inventados em milhares de reais. Ele cabe em uma página e é escrito no dia, por quem viu a prova.

| Campo | Exemplo preenchido |
|---|---|
| unidade, em uma frase | sistema de encomendas: pedido, pagamento e entrega. Indicação de leituras fica fora |
| por que esta unidade | é o menor conjunto que a loja consegue usar |
| data em que todos os pontos passaram | 10 de abril |
| ponto que ficou pronto por último | (c), parecer de segurança sobre pagamento |
| viabilidade técnica | pagamento e cálculo de frete testados em 2 de abril; relatório no repositório |
| intenção e recursos | ata de 28 de março; orçamento aprovado até a estreia |
| benefício | 300 pedidos por mês feitos por telefone; piloto com duas lojas reduziu o tempo de 9 para 4 minutos |
| controle | código da livraria; contrato da consultoria cede os direitos, cláusula 8 |
| como as horas são separadas | por projeto e natureza, em blocos de meio dia |
| o que derrubaria esta conclusão | recusa do provedor de pagamento; custo para concluir acima de 260 |
| quem escreveu, quem revisou, quem decide | líder técnica; auditoria interna; controladoria |

O campo mais útil é o penúltimo. Escrito no começo, ele diz o que será sinal de perda antes que alguém tenha motivo para não ver. Quando o provedor recusar, a conversa sobre baixa já terá um gatilho combinado.

Não use a página para gastos pequenos: pergunte à controladoria a partir de que valor ela quer ser avisada. E não a escreva para trás. Um registro de abril criado em dezembro, com data de abril, é documento falso. Um registro de dezembro que reúne provas de abril, com a data em que foi escrito, é honesto, e a contabilidade decide quanto ele vale.

## A conversa de quarenta minutos
A página funciona melhor quando nasce de uma conversa. Esta é inventada, entre Teresa, líder técnica, Caio, da controladoria, e Lívia, da auditoria interna.

**Caio:** Dá para ativar desde fevereiro? O desenvolvimento começou lá.

**Teresa:** Começou pelas telas. A dúvida grande era o pagamento, e ela só acabou em 2 de abril. Tenho o relatório do teste.

**Lívia:** O que esse teste poderia ter mostrado de ruim?

**Teresa:** Recusa acima de 5% ou resposta em mais de três segundos. Deu 1,2% e um segundo e meio. Se desse ruim, trocaríamos de provedor, e o projeto atrasaria uns três meses.

**Lívia:** Então em abril estava tudo pronto?

**Teresa:** Faltava segurança. O parecer saiu no dia 10. Sem ele, não poderíamos receber cartão.

**Caio:** E o orçamento?

**Teresa:** Aprovado em 28 de março, até a estreia.

**Caio:** Fico com 10 de abril. O que foi gasto antes é despesa, inclusive as telas. E a indicação de leituras?

**Teresa:** Não sabemos se funciona. Deixo fora da unidade e aviso se isso mudar.

Repare em três movimentos. A pergunta de Lívia, "o que poderia ter dado errado?", separa um teste de uma demonstração para plateia. Teresa oferece a data que *atrasa* o ativo, porque a pergunta foi sobre o que estava pronto. E Caio diz em voz alta quem decide. Ninguém pediu a Teresa que classificasse nada: ela trouxe fatos com data.

## Cinco perguntas para a segunda-feira
1. **Que taxa ou regra usamos para separar desenvolvimento do resto, e de quando ela é?** Se ninguém sabe a origem, comece por aí.
2. **Que sistema desligado ainda tem saldo no ativo?** Cruze a lista de desligamentos com o cadastro. O banco canadense passou a pôr duas pessoas para fazer isso todo mês [@osc2023, parágrafo 29].
3. **Qual projeto está há mais de um ano sendo ativado sem ninguém usar?** É nele que o teste anual importa.
4. **Quem leva um relatório vermelho até quem avalia o ativo?** Se a resposta for "ninguém", nomeie.
5. **O que passou a ser "um ativo" na última decisão, e está escrito?**

## Exercícios
::: exercicio 1. Portão por portão
Diga em qual portão cada gasto para, se parar: (a) curso de segurança para a equipe; (b) lista de clientes montada pela própria empresa; (c) comparação entre três bancos de dados; (d) módulo próprio, provado, mas sem dinheiro garantido para terminar; (e) conserto de uma falha em sistema em uso.
:::

::: solucao
(a) No controle: a empresa não controla as pessoas nem o que aprenderam, e treinamento é despesa por regra expressa. (b) É vedada pelo próprio texto: listas de clientes geradas internamente não são reconhecidas, porque o gasto não se separa do negócio como um todo [@cpc04, itens 63 e 64]. (c) Na fase: busca de alternativas é pesquisa. (d) Na prova, ponto (e): recursos para concluir. (e) No custo: mantém um benefício que já existia.
:::

::: exercicio 2. Refaça a semana
Na tabela das 40 horas, o salário com encargos da pessoa custa 100 por hora. Quanto entra no ativo? Quanto entraria se a empresa ativasse o mês inteiro dela, com quatro semanas iguais? Qual taxa essa equipe deveria usar?
:::

::: solucao
Entram 22 horas por semana, ou 2.200. Em quatro semanas, 8.800, contra 16.000 se tudo fosse ativado: um excesso de 7.200. A taxa seria 55%.

A ressalva vale metade da nota. Uma semana de uma pessoa não estima a taxa de ninguém. Ela mostra o método. Para a taxa, seria preciso sortear semanas, pessoas e projetos, e repetir quando o trabalho mudar.
:::

::: exercicio 3. O erro que não aparece
Uma empresa ativa 12 a mais por ano e amortiza em cinco parcelas a partir do ano seguinte. (a) Qual é o saldo indevido depois de muitos anos? (b) Em que ano o efeito no lucro some? (c) No ano 10, a empresa descobre o erro e passa a usar a taxa certa. O que acontece com o lucro nos anos seguintes, se ela não corrigir o passado?
:::

::: solucao
(a) $12 \times 6 / 2 = 36$. (b) No ano 6: cinco parcelas de excessos anteriores somam 12 e cancelam o excesso novo. (c) O excesso novo passa a ser zero, mas as parcelas antigas continuam: 12, 9,6, 7,2, 4,8 e 2,4, que somam 36. O lucro fica *menor* do que deveria por cinco anos, e a equipe que consertou o processo parece ter piorado o resultado. Por isso a correção precisa ser conversada com a contabilidade, que avalia se é erro a corrigir para trás.
:::

::: exercicio 4. Duas pessoas, quarenta tarefas
Ana e Bruno classificam 40 tarefas em desenvolvimento ou manutenção, sem ver a resposta um do outro. Os dois marcam desenvolvimento em 22 e manutenção em 8. Só Ana marca desenvolvimento em 7. Só Bruno, em 3. Calcule a concordância simples e a concordância além do acaso, $\kappa = (p_o - p_e)/(1 - p_e)$. O que você faz com o resultado?
:::

::: solucao
Concordam em 30 de 40: $p_o = 0{,}75$. Ana marca desenvolvimento em 29 de 40, ou 0,725. Bruno, em 25 de 40, ou 0,625. O acaso daria $p_e = 0{,}725 \times 0{,}625 + 0{,}275 \times 0{,}375 = 0{,}556$. Logo $\kappa = 0{,}194 / 0{,}444 = 0{,}44$.

"Concordam em 75%" soa bem, e boa parte viria do acaso. O próximo passo é ler as 10 divergências, e não tirar a média. Se 7 delas são melhorias pequenas em telas existentes, falta uma regra para melhoria pequena. Reescreva a regra, sorteie outras 40 e meça de novo. A taxa ativável fica entre 62,5% e 72,5% conforme a pessoa: até reduzir isso, a empresa não deveria afirmar uma taxa com precisão maior.
:::

::: exercicio 5. A ordem que revela
Um projeto tem três partes, e só serve inteiro: A custa 50 e tem 90% de chance; B custa 20 e tem 50%; C custa 60 e tem 60%. Ache a melhor ordem e o gasto esperado. Depois explique por que a resposta não autoriza a começar por B se B depender de A.
:::

::: solucao
As razões são: A, $50/0{,}1 = 500$; B, $20/0{,}5 = 40$; C, $60/0{,}4 = 150$. A ordem é B, C, A. O gasto esperado é $20 + 0{,}5 \times 60 + 0{,}5 \times 0{,}6 \times 50 = 65$. Na ordem A, C, B, seria $50 + 0{,}9 \times 60 + 0{,}9 \times 0{,}6 \times 20 = 114{,}8$.

A prova trocou partes vizinhas livremente. Se B só pode ser feita sobre A, a troca é proibida. A saída técnica é construir uma versão descartável de A, o bastante para testar B. Essa versão provavelmente é pesquisa, e continua valendo a pena.
:::

::: exercicio 6. Questão de qualificação: a data da operadora Bem-te-vi
A Bem-te-vi é uma operadora de saúde fictícia. Construiu em 2026 um aplicativo de agendamento. Valores inventados, em milhões de reais. O gasto foi de 0,6 por mês, o ano todo. De junho a novembro, 0,2 desses 0,6 foram para uma triagem por inteligência artificial, cancelada em novembro. A primeira versão, sem triagem, entrou em uso em 1º de outubro. As áreas trazem versões que não combinam:

- **Diretoria**: a decisão foi tomada em 1º de janeiro, em reunião. Metade da verba saiu ali; o restante, em 15 de junho.
- **Engenharia**: a integração com os consultórios, parte mais arriscada, funcionou em 10 de maio, com relatório.
- **Segurança**: o parecer sobre dados de saúde saiu em 2 de julho. Sem ele, o aplicativo não poderia operar.
- **Folha de horas**: 71% do tempo está marcado como desenvolvimento.
- **Auditoria interna**: releu 40 tarefas. Uma pessoa achou 72,5% de desenvolvimento, e a outra, 62,5%.
- **Finanças**: propõe ativar desde janeiro, incluindo a triagem, "porque tudo era um projeto só".

Escreva o parecer técnico para a controladoria: unidade, data, valor com faixa, tratamento da triagem, o que falta provar.
:::

::: solucao
**Unidade.** Agendamento e integração, que foram usados sem a triagem. Tratar tudo como um projeto só tem um custo que Finanças não viu: pela visão do projeto inteiro, a dúvida da triagem impediria ativar até o fim. A triagem é avaliada à parte, nunca passou nos pontos e é despesa: $6 \times 0{,}2 = 1{,}2$.

**Data.** Janeiro não serve: faltavam viabilidade, metade do dinheiro e o parecer. Dez de maio também não, porque a verba para concluir ainda não existia. Sobram duas respostas defensáveis.

- *15 de junho*, para quem sustenta que o parecer era provável e que a capacidade de usar já estava demonstrada. Precisa mostrar por escrito, com data anterior, que o risco era baixo.
- *2 de julho*, para quem sustenta que, em dados de saúde, não poder operar é não ter capacidade de usar. É a leitura mais segura quando não há prova anterior.

**Valor.** A ativação para em 1º de outubro. O gasto do agendamento nesse intervalo é 0,4 por mês, somando 1,4 a partir de 15 de junho ou 1,2 a partir de 2 de julho, arredondando dois dias. Só a parte de desenvolvimento entra.

| Data | Com 62,5% | Com 71% | Com 72,5% |
|---|---|---|---|
| 15 de junho | 0,88 | 0,99 | 1,02 |
| 2 de julho | 0,75 | 0,85 | 0,87 |

A proposta de Finanças daria $9 \times 0{,}6 = 5{,}4$, mais de cinco vezes o maior valor da tabela.

**O que falta.** Resolver as divergências das 40 tarefas. Conferir se as horas incluem reuniões e treinamento. Ver o contrato de quem fez a integração, para o controle. Combinar com a controladoria a amortização a partir de 1º de outubro.

**Respostas que não passam.** Escolher maio porque "é a prova técnica", sem olhar os outros cinco pontos. Usar 71% sem dizer que duas leituras independentes divergem em 10 pontos. Ativar a triagem e baixar em novembro, "que dá no mesmo": o resultado do ano fecharia igual, e a empresa teria declarado viável o que nunca demonstrou.

**Critérios de correção.** Unidade justificada pelo uso, 20 pontos. Data ligada ao último ponto, com a alternativa apresentada, 25. Triagem separada e com motivo, 15. Valor com faixa e fonte da taxa, 20. Lacunas e dono de cada uma, 10. Decisão entregue à controladoria, sem pedir resposta favorável, 10.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Empresas brasileiras que descrevem desenvolvimento ágil nas notas explicativas ativam uma fração menor do gasto com software?

**Dado.** Demonstrações de 2021 a 2025 de companhias abertas, na CVM. Escolha 50 dos setores de tecnologia, varejo, finanças e saúde. Colha adições ao intangível, gasto com tecnologia quando informado, e o texto da política contábil.

**Método.** Codifique o texto com duas pessoas: menciona ciclos curtos, menciona o item 57, diz quando começa a ativar, separa o comprado do feito em casa. Publique a tabela descritiva antes de qualquer regressão. Complete com oito entrevistas, quatro na contabilidade e quatro na engenharia **das mesmas empresas**, com a mesma pergunta: "em que dia este sistema virou ativo, e como você sabe?".

**Ameaças.** Quem escreve sobre método ágil pode ser quem investe mais em tecnologia. A equipe do IASB teve dificuldade em identificar pelo relatório anual quem usa método ágil, mesmo procurando [@iasb2026jan, parágrafo 30]. A comparação entre as duas entrevistas da mesma empresa é a parte mais original, e não depende do tamanho da amostra.

# lembrar
## O que está em disputa agora
**A regra pode mudar, e ainda não mudou.** Em novembro de 2026, a equipe técnica do IASB recomendou duas frentes em paralelo: uma revisão dirigida dos critérios de reconhecimento da IAS 38 e uma melhora das informações exigidas em notas. Diz também que não encontrou apetite, entre quem usa balanços, por *mais* ativos reconhecidos. O que essas pessoas pedem é poder comparar [@iasb2026nov, parágrafos 6 e 20]. Uma nova discussão sobre software desenvolvido em ciclos curtos está prevista para o começo de 2027 [@iasb2026out, parágrafo 68]. São recomendações de equipe. O que vale é a norma em vigor.

**Reconhecer ou explicar.** Uma corrente quer ampliar o que entra no balanço. Outra quer manter o portão e mostrar mais nas notas: quanto se gastou, em quê, o que foi abandonado. A segunda ganhou terreno. Para a equipe técnica, isso significa que as perguntas sobre projetos virão da área de relatórios também, e com prazo.

**Obrigação ou escolha.** No papel, quem demonstra os seis pontos deve reconhecer o ativo. Nas entrevistas, quem prepara e quem audita descrevem algo parecido com uma escolha. As duas descrições convivem há quase trinta anos, e nenhuma cancelou a outra.

## Valor no papel e uso de verdade, em uma universidade brasileira
Uma dissertação de 2025 na Universidade de Brasília mostra o problema pelo lado oposto ao dos bancos: o do ativo que existe e não aparece. A universidade tinha 867 proteções de propriedade intelectual, das quais **312 programas de computador**, e 48 transferências de programas a terceiros. Nos balanços de 2018 a 2024, o intangível registrado se referia principalmente a softwares *comprados* [@fernandes2025, p. 40-42].

O autor evita a conclusão apressada. A falta de registro pode vir da dificuldade de separar pesquisa de desenvolvimento e de medir o custo de cada uma [@fernandes2025, p. 43]. Ele propõe um roteiro para a universidade e usa uma escala de maturidade tecnológica como apoio, sem fixar um nível a partir do qual se ativa [@fernandes2025, p. 5]. A equipe do IASB cita a mesma escala como possível informação adicional [@iasb2026out, parágrafo 59].

O caso separa três coisas que costumam andar coladas. Registrar um programa prova quem é a dona. Ter quem o use prova utilidade. Saber quanto custou, a partir de que dia, exige um processo que ninguém tinha motivo para criar. É um estudo de uma só instituição, e o roteiro ainda não tinha sido posto em prática e medido.

## Problemas em aberto, e como investigar
::: aberto Quem abandona mais tarde: quem ativou ou quem lançou como despesa?
A prova de que a ativação prende um projeto ruim vem de laboratório e de opinião.
**Método:** acompanhar projetos de software de uma mesma empresa acima e abaixo do valor a partir do qual ela passa a ativar. O limite é arbitrário, e os projetos perto dele são parecidos.
**Dado:** data do primeiro alerta grave e data do encerramento.
**Ameaça:** equipes podem dimensionar o projeto para cair de um lado do limite. Teste se há acúmulo suspeito de projetos perto dele.
**O que mudaria a conclusão:** tempo igual entre alerta e encerramento nos dois lados.
:::

::: aberto Duas empresas dariam a mesma data ao mesmo projeto?
Não encontramos nesta busca um experimento que meça isso para software. Usuários de balanços relatam que o nível de ativação varia muito e que o motivo raramente fica claro [@iasb2026jan, parágrafo 28].
**Método:** entregar o mesmo dossiê, com seis documentos datados, a 60 profissionais. Metade recebe também uma regra escrita sobre a unidade.
**Medida:** dispersão das datas nos dois grupos.
**Ameaça:** um caso no papel não tem chefe, meta nem auditoria.
:::

::: aberto O que fazer com um sistema que aprende sozinho?
Profissionais apontam que, em aplicações de IA, é difícil separar desenvolvimento, melhoria e manutenção quando o sistema é ajustado o tempo todo [@iasb2026dados, parágrafo 18]. A equipe do IASB acha que a dificuldade é parecida com a do software em ciclos curtos, e não um caso à parte [@iasb2026dados, parágrafo 36].
**Método:** pegar o histórico de um modelo em uso, com data e custo de cada ajuste, e pedir a três contadoras que o classifiquem.
**O que mudaria a conclusão:** se a discordância for bem maior do que a de um software comum com o mesmo número de versões, o caso é à parte.
:::

## O que levar
Uma empresa pode depender de algo e não poder pôr esse algo no balanço. A diferença se chama controle.

A data vem da última prova, e não da primeira boa notícia. Quem trabalha para descobrir cedo o que não funciona poupa dinheiro e, de passagem, melhora a prova.

A decisão sobre o que é "uma coisa" muda mais o resultado do que a decisão sobre a data. Escreva as duas.

E o processo que decide precisa conseguir dizer não. Uma taxa que nenhum dado derruba, um relatório que não chega a quem avalia e um registro escrito para trás têm o mesmo defeito.

Esta aula não é aconselhamento contábil, jurídico nem tributário. O tratamento de um caso real é de quem tem habilitação, com o contrato e a norma vigente na mão.
