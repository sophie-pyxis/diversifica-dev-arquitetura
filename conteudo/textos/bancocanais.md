# ideia
## Um canal é um caminho até o mesmo banco, e os caminhos se comunicam
A primeira passada deu quatro perguntas a um canal. Falta dizer o que é um canal, porque a palavra engana. Aplicativo, internet, telefone, caixa eletrônico, agência, correspondente e Pix aparecem no organograma como coisas separadas. Para quem precisa pagar uma conta hoje, são portas do mesmo prédio. Quando uma emperra, a fila se forma na outra.

::: definicao Canal e operação, nesta aula
**Canal** é um caminho pelo qual uma pessoa pede algo ao banco e recebe a resposta. **Operação** é o conjunto de gente, regra e sistema que cumpre o pedido e o protege. A medida de um canal só está completa quando inclui o que ele empurra para os outros canais e para as pessoas.
:::

A definição é da aula. Ela tem uma consequência prática: o painel "do aplicativo" não consegue julgar o aplicativo sozinho. Parte do custo dele aparece no telefone, parte na agência e parte na casa do cliente.

A regulação brasileira também junta o que o organograma separa. Na Resolução 4.557, fraude externa, interrupção de atividades, falha de sistema e atraso no cumprimento de prazos estão na mesma lista de eventos de risco operacional [@bcb4557]. Quem mede os quatro em quatro painéis, com quatro donos que não conversam, enxerga quatro problemas onde a norma vê uma família.

## Quatro perguntas, quatro disciplinas que quase não se citam
Há um motivo para as quatro medidas viverem separadas: cada uma nasceu em uma profissão, com os seus livros.

| Pergunta | Quem estuda | A unidade que enxerga | O que costuma ficar fora |
|---|---|---|---|
| A pessoa conclui? | Desenho de serviços, interação | Uma sessão, uma jornada | A outra porta e o que vem depois |
| O pagamento chega? | Engenharia de sistemas e filas | Um pedido | Quem desistiu antes de pedir |
| A fraude é barrada? | Estatística, segurança, criminologia | Uma transação, um caso | Quem foi parado sem motivo |
| O serviço volta? | Gestão de continuidade e de risco | Um processo, uma interrupção | A fila que sobra quando o sistema já voltou |

A coluna da direita é a parte útil. Ela descreve, em cada linha, o trabalho de outra linha. A quarta pergunta deixa fora a fila da primeira. A terceira deixa fora a pessoa da primeira. Ler as medidas juntas é menos uma questão de painel e mais uma questão de quem precisa sentar à mesma mesa. A tabela é uma síntese desta aula.

## O canal barato pode aumentar a conta
A história mais repetida sobre canais digitais é a da substituição. Uma operação no aplicativo custa uma fração da operação na agência. Logo, cada pessoa que migra economiza dinheiro. A premissa está certa, e a conclusão depende de uma hipótese escondida: a de que a pessoa faz as mesmas operações de antes, só que em outro lugar.

Dennis Campbell e Frances Frei testaram essa hipótese em um grande banco dos Estados Unidos, com clientes observados por 30 meses. Quem adotou o banco pela internet usou menos o caixa eletrônico e o atendimento automático por telefone. Usou **mais** a agência e a central com atendentes. E fez muito mais operações no total [@campbell2010, p. 16-17].

O banco normalizou o custo de uma operação na agência em 1,00. Na central com atendente custava 0,94; no caixa eletrônico, 0,31; no atendimento automático, 0,18; pela internet, 0,09. Dá para refazer a conta do cliente ativo com a tabela do artigo:

| Canal | Custo de uma operação | Custo por mês antes | Mudança | Custo por mês depois |
|---|---|---|---|---|
| Agência | 1,00 | 1,75 | mais 9% | 1,90 |
| Central com atendente | 0,94 | 0,29 | mais 4% | 0,30 |
| Caixa eletrônico | 0,31 | 1,06 | menos 10% | 0,95 |
| Atendimento automático | 0,18 | 0,52 | menos 59% | 0,21 |
| Internet | 0,09 | 0,00 | 10 operações novas | 0,90 |
| **Total** | | **3,62** | **mais 18%** | **4,27** |

O canal mais barato da lista respondeu por 0,90 do custo novo. Ele não substituiu dez operações caras: criou dez operações que não existiam. Consultar o saldo toda manhã custa pouco e acontece trinta vezes. A lucratividade mensal por cliente caiu cerca de 6% em relação ao grupo de comparação [@campbell2010, p. 18].

Então o banco errou ao abrir o canal? O mesmo artigo responde que não necessariamente. Um cliente ativo na internet tinha retenção em três anos 2 pontos maior, o que equivale a 7% menos saídas [@campbell2010, p. 19]. O canal custava mais e segurava mais gente. Uma decisão tomada só pelo custo por operação teria acertado o número e errado a pergunta.

::: limite O que esse estudo não prova
É um banco, em um país, em meados dos anos 2000, antes do celular. A adoção não foi sorteada: quem adota já era diferente, e o método com efeitos fixos por cliente só corrige as diferenças que não mudam no tempo. Os custos são estimativas internas, que supõem capacidade ajustada à demanda. O estudo serve para derrubar a hipótese automática de economia. Não serve para prever o seu aplicativo.
:::

Rômulo Rondini, em dissertação na FECAP, olhou para o outro lado da balança no Brasil. Ele relacionou a redução de agências, cerca de 14% em 12 anos, com rentabilidade e despesas dos bancos. Encontrou associação com a rentabilidade e com a despesa administrativa, e não encontrou com a despesa de pessoal. Uma explicação que ele levanta é a contratação de gente especializada em tecnologia e retaguarda [@rondini2024]. As duas pesquisas cabem juntas: economiza-se o prédio, e o trabalho muda de endereço. A leitura conjunta é da aula. Como ler custo sobre receita está em [aula:eficiencia], e o custo por transação, em [aula:bancomargem].

## A porta que fecha também ensina quem dependia dela
Um experimento involuntário mostrou o que acontece quando um canal some sem aviso. No Brasil, quadrilhas explodem agências e as deixam sem funcionar por alguns meses. Lucas Mariani, José Renato Ornelas e Bernardo Ricca usaram esses ataques para medir a passagem ao Pix. A vantagem do método é que a agência não fechou por decisão do banco, que escolheria justamente as praças onde o cliente já era digital.

Seis meses depois do ataque, os municípios atingidos tinham cerca de 9% mais transações de Pix e 8% mais valor. O efeito era menor onde havia outras agências para sacar dinheiro. Crédito e depósitos das agências não mudaram [@mariani2023, p. 20]. Parte das pessoas passou a usar bancos digitais. A leitura otimista é que a agência retardava a adoção. A leitura cuidadosa acrescenta que as pessoas mudaram porque **perderam uma opção**.

O artigo não mede quem ficou para trás. Os autores lembram, citando outros estudos, que pessoas mais pobres, mais velhas e com menos escolaridade podem ficar de fora da digitalização [@mariani2023, p. 10]. Nos Estados Unidos, Hoai-Luu Nguyen estudou agências fechadas depois de fusões. O crédito local a pequenos negócios caiu cerca de 453 mil dólares por ano, sobre uma base de 4,7 milhões, e o efeito durou até seis anos [@nguyen2019]. Os dois resultados parecem discordar sobre o crédito. Eles medem coisas diferentes: uma interrupção de poucos meses em um caso, um fechamento definitivo no outro.

O Brasil inventou uma porta intermediária. Correspondentes são lotéricas, correios, farmácias e mercados que prestam serviços de um banco. Eleonora Loureiro, Gabriel Madeira e Fani Bader estudaram a expansão deles entre 2000 e 2008. Eles substituíam agências e também iam para regiões de renda menor, onde as agências não chegavam [@loureiro2016]. Um painel que só conta agência e aplicativo apaga essa porta, e com ela boa parte de quem a usa.

## Fraude não é uma quantidade: são três contas
"Quanto a fraude custa?" parece pedir um número. O grupo de Ross Anderson, que reuniu nove pesquisadores para medir o custo do crime digital, separa três [@anderson2019, p. 3-4]:

1. **Perda direta**: o dinheiro que saiu, mais o tempo e o sofrimento de quem foi enganado.
2. **Perda indireta**: o que a sociedade deixa de fazer por medo ou por bloqueio. O exemplo dos autores inclui a compra honesta recusada pelo antifraude.
3. **Custo de defesa**: sistemas, equipes, avisos e o incômodo que eles causam.

O caso da primeira passada cabe inteiro nessa moldura. Os 800 reais por fraude são perda direta. Os 40 reais por pessoa retida são perda indireta. A equipe de analistas, que só apareceu no desafio, é custo de defesa. A conta de 184 mil contra 230 mil comparou duas das três parcelas.

O mesmo grupo traz um resultado que ajuda a ler o painel da seção "Quebre de propósito". Entre 2012 e 2019, a fraude em pagamentos mais que dobrou em valor e caiu um pouco como proporção do que foi pago [@anderson2019, p. 1]. O sistema cresceu. Os dois números eram verdadeiros ao mesmo tempo, em escala de vários países, como no cartão virtual do Banco Alameda.

## O pagamento instantâneo muda quem decide e quando
No cartão, a disputa vem depois: a pessoa contesta, e as partes resolvem quem paga. No pagamento instantâneo, o dinheiro sai em segundos e pode ser repassado para outra conta em seguida. A janela de decisão fica antes da saída.

Há também uma diferença sobre quem autorizou. Na fraude **não autorizada**, alguém usa a conta da vítima. Na fraude **autorizada**, a própria vítima faz o pagamento, convencida por uma mentira. A literatura inglesa chama a segunda de *authorised push payment*. Senha, biometria e aparelho conhecido protegem contra a primeira e dizem pouco sobre a segunda, porque a pessoa certa está segurando o aparelho certo.

Essa distinção organiza os sinais. "O aparelho é novo?" responde à primeira. "Este destino é novo e a pessoa está com pressa?" responde à segunda. Um banco que mede uma taxa única de fraude não sabe qual das duas defesas está falhando.

O Banco Central do Brasil atua sobre a janela por vários lados. A Resolução BCB 142 fixa limite de mil reais entre 20h e 6h para pagamentos entre pessoas, com possibilidade de alteração a pedido, e exige pelo menos 24 horas para aumentar limites. Desde 2025, manda rejeitar pagamentos para contas com fundada suspeita de fraude [@bcb142]. São regras que tornam o canal mais lento **de propósito**. Quem mede só velocidade vai registrá-las como defeito. Prazo, disponibilidade e contestação do Pix têm aula própria, [aula:metricapix].

## Por que melhorar uma medida piora outra
A frase da primeira passada tem uma teoria por trás. Bengt Holmström e Paul Milgrom estudaram, em 1991, o trabalho com várias tarefas disputando a mesma atenção. Concluíram que o incentivo em uma tarefa deve ser mais fraco quando as outras são difíceis de medir. No limite, pode ser melhor pagar um valor fixo a premiar só o que se mede [@holmstrom1991, p. 26].

Aplique ao banco. Fraude evitada tem número em reais no fim do mês. Pessoa honesta que desistiu, não. Se a equipe de prevenção recebe bônus pela primeira, a atenção migra, sem que ninguém aja de má-fé. A leitura para canais é da aula; o modelo é geral.

Há dois remédios, e os dois custam. O primeiro é medir a tarefa escondida, como fez Elis ao receber a missão de descobrir quanto custa um cliente retido. O segundo é enfraquecer o prêmio da tarefa visível. O que não funciona é manter o prêmio forte e pedir "equilíbrio" em uma apresentação. O estrago de uma medida transformada em alvo é o assunto de [aula:goodhart].

```svg alt="Barras do custo mensal por canal antes e depois da adoção da internet: agência 1,75 e 1,90; central 0,29 e 0,30; caixa eletrônico 1,06 e 0,95; automático 0,52 e 0,21; internet 0 e 0,90" legenda="Compare as duas barras de cada canal. Duas encolhem, e a economia delas é menor que a barra nova da internet. Valores da tabela 5 de Campbell e Frei."
<svg viewBox="0 0 400 316" font-family="system-ui"><rect width="400" height="316" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#94a3b8">antes</text><rect x="66" y="13" width="16" height="16" rx="3" fill="#475569" stroke="#94a3b8" stroke-width="2.5"/><text x="150" y="26" font-size="15" text-anchor="start" fill="#facc15">depois</text><rect x="208" y="13" width="16" height="16" rx="3" fill="#8a6d14" stroke="#facc15" stroke-width="2.5"/><text x="108" y="74" font-size="15" text-anchor="end" fill="#e6edf3">Agência</text><rect x="118" y="48" width="192" height="16" rx="3" fill="#475569"/><rect x="118" y="67" width="209" height="16" rx="3" fill="#8a6d14" stroke="#facc15" stroke-width="1.5"/><text x="317.5" y="62" font-size="15" text-anchor="start" fill="#a9b7c6">1,75</text><text x="334.0" y="82" font-size="15" text-anchor="start" fill="#facc15">1,90</text><text x="108" y="120" font-size="15" text-anchor="end" fill="#e6edf3">Central</text><rect x="118" y="94" width="32" height="16" rx="3" fill="#475569"/><rect x="118" y="113" width="33" height="16" rx="3" fill="#8a6d14" stroke="#facc15" stroke-width="1.5"/><text x="156.9" y="108" font-size="15" text-anchor="start" fill="#a9b7c6">0,29</text><text x="158.0" y="128" font-size="15" text-anchor="start" fill="#facc15">0,30</text><text x="108" y="166" font-size="15" text-anchor="end" fill="#e6edf3">Caixa eletr.</text><rect x="118" y="140" width="117" height="16" rx="3" fill="#475569"/><rect x="118" y="159" width="104" height="16" rx="3" fill="#8a6d14" stroke="#facc15" stroke-width="1.5"/><text x="241.60000000000002" y="154" font-size="15" text-anchor="start" fill="#a9b7c6">1,06</text><text x="229.5" y="174" font-size="15" text-anchor="start" fill="#facc15">0,95</text><text x="108" y="212" font-size="15" text-anchor="end" fill="#e6edf3">Automático</text><rect x="118" y="186" width="57" height="16" rx="3" fill="#475569"/><rect x="118" y="205" width="23" height="16" rx="3" fill="#8a6d14" stroke="#facc15" stroke-width="1.5"/><text x="182.2" y="200" font-size="15" text-anchor="start" fill="#a9b7c6">0,52</text><text x="148.1" y="220" font-size="15" text-anchor="start" fill="#facc15">0,21</text><text x="108" y="258" font-size="15" text-anchor="end" fill="#e6edf3">Internet</text><rect x="118" y="232" width="2" height="16" rx="3" fill="#475569"/><rect x="118" y="251" width="99" height="16" rx="3" fill="#8a6d14" stroke="#facc15" stroke-width="1.5"/><text x="127" y="246" font-size="15" text-anchor="start" fill="#a9b7c6">0,00</text><text x="224.0" y="266" font-size="15" text-anchor="start" fill="#facc15">0,90</text><text x="200" y="300" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">total: de 3,62 para 4,27</text></svg>
```

# imagine
## A porta do show ensina o conflito e esconde quatro coisas
**Onde acerta.** Há dois erros possíveis, e a mesma pessoa na porta responde pelos dois. Apertar a conferência diminui um e aumenta o outro.

**Onde engana.** O ingresso falso é um objeto. Dá para olhar, comparar e decidir. O pagamento feito por alguém enganado é verdadeiro em tudo: a conta, a senha, a pessoa. O que é falso é a história que ela ouviu, e essa história não passa pela porta.

**O que esconde.** São quatro ausências:

- **O tempo da descoberta.** Na porta, o falso aparece na hora. No banco, a vítima pode levar meses para perceber.
- **A segunda porta.** Quem desiste da fila do show vai embora. Quem desiste do aplicativo liga, e a fila muda de lugar.
- **O adversário.** O falsificador observa a lupa e muda o ingresso. A conferência de ontem fica velha sem que ninguém a altere.
- **Quem espera sempre.** Se a lupa cair mais vezes sobre as mesmas pessoas, a média da fila não conta. Alguém passa todos os shows do lado de fora.

# preveja
## Quem ouve "alcança 80%" imagina que o alerta quase sempre acerta
O erro mais comum diante da folha é confundir duas frases. "Das fraudes, 80% viraram alerta" soa parecido com "dos alertas, 80% eram fraude". A segunda, no caso, é 13%. A confusão tem nome: desprezo pela **taxa de base**, isto é, pela raridade do que se procura.

Stefan Axelsson mostrou o tamanho do problema em detecção de invasões. No cenário dele havia duas invasões por dia, cada uma com dez registros, em um milhão de registros. Um detector que pegasse **todas** e errasse em um registro de cada cem mil ainda teria um terço de alarmes falsos. Com cem alarmes falsos por dia, só uns 2% dos alarmes seriam verdadeiros [@axelsson2000, p. 193-194].

A conclusão dele vale para o Banco Alameda: quando o evento é raro, quem manda no acerto é a taxa de alarme falso. Confira com a folha. No limite rígido, 2.600 de 999.500 pagamentos honestos ficam retidos. É 0,26%. Parece um erro minúsculo, e ele produz 87 de cada 100 alertas.

Axelsson supõe ainda que, com alarmes quase sempre falsos, a pessoa de plantão aprende a ignorá-los [@axelsson2000, p. 193]. Ele apresenta isso como crença, não como medição. Guarde a hipótese e meça na sua equipe: a proporção de alertas confirmados muda ao longo do turno?

A psicologia da atenção oferece um motivo independente para levar a hipótese a sério. Jeremy Wolfe, Todd Horowitz e Naomi Kenner estudaram a procura visual de alvos raros, como uma faca na bagagem ou um tumor na mamografia. Quando o alvo quase nunca aparece, as pessoas deixam de notá-lo com frequência preocupante no dia em que aparece [@wolfe2005]. Analisar um pagamento é outra tarefa, com dados e telefone, e a transposição é da aula. A ideia comum é que a raridade não afeta só a conta do alerta. Ela pode afetar quem olha.

## A média do acerto responde à pergunta errada
Há um segundo tropeço, mais fino. Diante de 25% contra 13%, muita gente escolhe o limite folgado porque "acerta mais". A decisão não é entre dois limites soltos. É entre parar no folgado e **continuar** até o rígido. O que importa são os alertas acrescentados.

| | Alertas | Fraudes | Acerto |
|---|---|---|---|
| Limite folgado | 1.000 | 250 | 25,0% |
| Acréscimo até o rígido | 2.000 | 150 | 7,5% |
| Limite rígido | 3.000 | 400 | 13,3% |

O acréscimo acerta 7,5%, bem menos que a média de 13,3%. Mesmo assim ele compensa, porque reter uma fraude evita 800 reais e reter uma pessoa honesta custa 40. A próxima parte mostra onde fica o ponto de virada. Economistas chamam isso de raciocínio na margem, e ele contraria a intuição de comparar médias.

## Avisar mais não protege na mesma proporção
Outra previsão frequente: se a pessoa for avisada do risco, ela para. Jesper Akesson, John Gathergood e Edika Quispe-Torreblanca testaram isso com cerca de 10 mil adultos do Reino Unido, em um aplicativo de banco simulado. Avisos que apelavam para o medo de perder e para o comportamento dos outros reduziram em 18% a proporção que caía no golpe. O efeito deixou de ser significativo quando a fraude vinha no terceiro pagamento da sequência, e não no primeiro. Botões claros para **cancelar ou adiar**, mostrados junto de avisos só nos pagamentos de maior risco, reduziram em 81% [@akesson2023, p. 2-3].

O preço apareceu na mesma tabela. Os botões também diminuíram os pagamentos legítimos concluídos, em 14 pontos percentuais. Já o aviso mostrado só nos casos de risco, sem os botões, não reduziu o golpe e fez os pagamentos legítimos subirem 8 pontos, talvez por tirar telas inúteis do caminho [@akesson2023, p. 12]. A primeira passada oferecia três melhorias, e a terceira era uma pergunta antes do primeiro Pix. O experimento sugere duas perguntas a mais para ela: há um botão de adiar? E quantos pagamentos bons deixam de acontecer?

::: limite Uma tela simulada é uma tela simulada
Os participantes sabiam que faziam tarefas, sem o dinheiro deles em jogo e sem um golpista ao telefone. O estudo foi feito em colaboração com a entidade que implantava o *open banking* no Reino Unido, e uma das autorias trabalhava na consultoria que produziu o relatório. Use o sentido do resultado, e meça o tamanho no seu canal.
:::

# rodar
## O ponto de virada depende de uma razão, e não dos dois custos
Mirela somou as duas parcelas e escolheu a menor. Dá para saber em que condição a escolha dela muda, antes de qualquer número novo. Chame de $L$ a perda de uma fraude que passa e de $c$ o custo de uma pessoa honesta retida. O rígido vence quando

$$ 100L + 2600c < 250L + 750c \iff \frac{L}{c} > \frac{1850}{150} \approx 12{,}3 $$

O lado direito é o preço da troca: 1.850 pessoas honestas a mais para pegar 150 fraudes a mais, ou 12,3 pessoas por fraude. Na folha, $L/c = 800/40 = 20$, e o rígido vence. Com $c$ acima de 64,9 reais, ele perde. É o "uns 65 reais" da reunião.

A razão traz uma boa notícia para quem não consegue medir os dois custos. A pergunta "quanto custa uma pessoa honesta retida?" é difícil. A pergunta "vale a pena parar doze pessoas honestas para evitar um golpe deste tamanho?" uma diretoria consegue discutir. A resposta fixa a razão.

A conta a seguir roda. Troque os custos pelos seus.

```python rodar
def custo(limite, perda, espera):
    passam, honestos = limite
    return passam * perda + honestos * espera


folgado = (250, 750)
rigido = (100, 2600)

for espera in (20, 40, 60, 65, 80):
    f = custo(folgado, 800, espera)
    r = custo(rigido, 800, espera)
    melhor = "rígido" if r < f else "folgado"
    print(f"espera {espera}: {f} x {r} -> {melhor}")

print("razão de virada:", round((2600 - 750) / (250 - 100), 2))
```

## A regra ótima olha pagamento por pagamento
Dois limites prontos são um caso particular. Charles Elkan escreveu a regra geral em 2001, para qualquer decisão em que os dois erros têm preços diferentes: calcule a probabilidade do evento e aja quando o custo esperado de agir for menor [@elkan2001]. Para um pagamento com probabilidade $p$ de ser fraude, deixar passar custa em média $pL$ e reter custa $(1-p)c$.

::: teorema Limiar de custo, adaptado de Elkan
Se reter impede a perda inteira e não há limite de equipe, retenha o pagamento quando $p > p^*$, com

$$ p^* = \frac{c}{L + c} $$
:::

::: demonstracao
Reter é melhor quando $(1-p)c < pL$. Passe $pc$ para o outro lado: $c < p(L + c)$. Como $L + c$ é positivo, dividir por ele preserva a desigualdade e dá $p > c/(L+c)$. Na igualdade, as duas ações custam o mesmo.
:::

Com 800 e 40, $p^* = 40/840 = 4{,}8\%$. Leia devagar: vale reter um pagamento que tem 95% de chance de ser honesto. Isso resolve o incômodo da parte anterior. Os alertas acrescentados pelo limite rígido acertam 7,5% em média, acima dos 4,8%, e por isso o acréscimo compensa.

A média ainda esconde algo. Se entre aqueles 2.000 alertas houver uma faixa com acerto de 2%, ela deveria sair, mesmo com o bloco inteiro compensando. É o que Noa propôs sem fórmula: rigor só onde há risco.

## O valor do pagamento muda o limiar, e isso tem um lado feio
A perda varia com o valor. Se um golpe de $v$ reais custa $v$, o limiar vira $c/(v+c)$. Com $c = 40$:

| Valor do Pix | Limiar para reter |
|---|---|
| R\$ 100 | 28,6% |
| R\$ 300 | 11,8% |
| R\$ 800 | 4,8% |
| R\$ 5.000 | 0,8% |

A regra protege muito o Pix de cinco mil e quase não olha para o de cem. Para o caixa do banco, faz sentido. Para quem vive com um salário mínimo, trezentos reais são a comida da quinzena, e a tabela decidiu que o golpe dela é barato. Trocar $v$ por uma medida de dano, como a parte da renda do mês que se perde, muda a fila. É uma escolha de valor, e o modelo não a faz por ninguém. Escreva quem a fez.

::: limite O que a regra supõe
O limiar supõe probabilidade **calibrada**: entre os pagamentos com nota 5%, uns 5% são fraude mesmo. Nota de modelo costuma ordenar bem e calibrar mal. Supõe também que reter evita a perda toda, que não há reincidência e que o custo de cada retido não depende de quantos já estão na fila. A última hipótese cai na seção sobre a fila.
:::

## Quanto vale descobrir o número de Elis
Mirela deu a Elis a tarefa de medir o custo de um cliente retido. Vale o esforço? Dá para responder antes de medir. A ferramenta se chama **valor da informação**: a diferença entre decidir sabendo e decidir no escuro.

Suponha que ninguém saiba se $c$ é 20, 40, 60, 80 ou 100 reais, e que os cinco pareçam igualmente prováveis. O rígido custa, a mais que o folgado, $1850c - 120\,000$ reais por dia.

| Se o custo for | Rígido menos folgado, por dia | Melhor escolha |
|---|---|---|
| 20 | −83.000 | Rígido |
| 40 | −46.000 | Rígido |
| 60 | −9.000 | Rígido |
| 80 | 28.000 | Folgado |
| 100 | 65.000 | Folgado |

A média é −9.000: no escuro, escolha o rígido. Em dois dos cinco casos você se arrepende, e o arrependimento médio é $(28\,000 + 65\,000)/5 = 18.600$ reais por dia. Esse é o teto do que vale pagar, por dia de uso da regra, para saber o número com certeza. Em um trimestre de 90 dias, são quase 1,7 milhão. Uma pesquisa imperfeita vale menos; ainda assim, uma pesquisa de poucas dezenas de milhares de reais se paga com folga.

O mesmo cálculo diz quando **não** medir. Se todos os valores plausíveis de $c$ ficassem abaixo de 65, a decisão seria a mesma em todos, e o valor da informação seria zero. Medir por curiosidade é legítimo. Só não é urgente.

## A média de 800 reais esconde a vítima
O caso usa um custo único por fraude. Duas histórias muito diferentes têm essa média. Na primeira, 100 pessoas perdem 800 reais cada. Na segunda, 90 perdem 100 reais e 10 perdem 7.100. As duas somam 80 mil.

Para a conta do banco, são iguais. Para as pessoas, não. Dez famílias da segunda história podem ter perdido a reserva inteira. Um painel honesto mostra, ao lado da soma, quantas vítimas perderam mais do que recebem em um mês. O banco costuma ter a renda declarada ou a entrada mensal da conta, e a medida cabe em uma linha. Que uso desses dados é permitido depende da finalidade informada à pessoa.

## A fila cobra antes de chegar a 100%
O desafio da aula encontrou 42 analistas para 3.000 alertas. A conta usa médias: 3.000 dividido por 72 dá 41,7. Com 42 pessoas, a equipe passa 99% do tempo ocupada. Parece eficiente. Fila aleatória não perdoa esse número.

Alertas não chegam em intervalos iguais, nem duram sempre cinco minutos. O modelo clássico para isso, de A. K. Erlang, supõe chegadas independentes e atendimento de duração variável. O prazo do Pix para analisar suspeita em dia útil é de 30 minutos [@bcbtempos]. Descontando os cinco da análise, um alerta pode esperar uns 25.

```python rodar
import math


def fila(por_dia, pessoas, minutos=5, jornada=360):
    chegam = por_dia / jornada
    cada = 1 / minutos
    carga = chegam / cada
    b = 1.0
    for k in range(1, pessoas + 1):
        b = carga * b / (k + carga * b)
    uso = carga / pessoas
    espera = b / (1 - uso * (1 - b))
    folga = pessoas * cada - chegam
    atraso = espera * math.exp(-folga * 25)
    return uso, espera / folga, atraso


for n in (42, 43, 44, 46, 50):
    uso, media, atraso = fila(3000, n)
    print(f"{n}: uso {uso:.1%}, espera {media:.1f} min, além de 25 min {atraso:.1%}")
```

Com 42 pessoas, quase 18% dos alertas esperam mais de 25 minutos. Com **uma** pessoa a mais, 0,1%. O salto não é defeito do programa. Perto da ocupação total, a fila não tem folga para se recuperar de um pico pequeno, e cada atraso se soma ao seguinte. A lógica completa está em [aula:littleproc].

A consequência para a escolha do limite é direta: o custo $c$ de reter uma pessoa **cresce com o próprio limite**. Um limite que gera alertas demais atrasa inclusive os retidos com bom motivo. Limite e equipe precisam ser decididos na mesma reunião.

::: limite A fila do modelo é bem-comportada
O cálculo supõe equilíbrio, atingido depois de muito tempo, e um dia tem só seis horas úteis de análise. Supõe também chegadas em ritmo constante. No dia de pagamento, o ritmo da manhã pode dobrar. Trate a tabela como prova de que 99% é perigoso, e não como previsão. Para dimensionar, use os horários reais.
:::

```svg alt="Colunas da proporção de alertas que esperam mais de 25 minutos: 17,7% com 42 analistas, 0,1% com 43 e zero com 44, 46 e 50" legenda="O salto entre 42 e 43 é o preço de trabalhar sem folga. O modelo supõe ritmo constante e equilíbrio; um pico real desloca as colunas."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="14" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">alertas que esperam mais de 25 min</text><rect x="36" y="57" width="46" height="135" rx="3" fill="#9f3a40" stroke="#fb8b8b" stroke-width="2"/><text x="59" y="47.48000000000002" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">17,7%</text><text x="59" y="214" font-size="15" text-anchor="middle" fill="#e6edf3">42</text><rect x="106" y="189" width="46" height="3" rx="3" fill="#1d5c48" stroke="#34d399" stroke-width="2"/><text x="129" y="179" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0,1%</text><text x="129" y="214" font-size="15" text-anchor="middle" fill="#e6edf3">43</text><rect x="176" y="189" width="46" height="3" rx="3" fill="#1d5c48" stroke="#34d399" stroke-width="2"/><text x="199" y="179" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0,0%</text><text x="199" y="214" font-size="15" text-anchor="middle" fill="#e6edf3">44</text><rect x="246" y="189" width="46" height="3" rx="3" fill="#1d5c48" stroke="#34d399" stroke-width="2"/><text x="269" y="179" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0,0%</text><text x="269" y="214" font-size="15" text-anchor="middle" fill="#e6edf3">46</text><rect x="316" y="189" width="46" height="3" rx="3" fill="#1d5c48" stroke="#34d399" stroke-width="2"/><text x="339" y="179" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0,0%</text><text x="339" y="214" font-size="15" text-anchor="middle" fill="#e6edf3">50</text><path d="M24 193H384" stroke="#94a3b8" stroke-width="2"/><text x="204" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">analistas para 3.000 alertas por dia</text></svg>
```

## Quando a equipe é fixa, ordene pelo ganho
Suponha que não haja verba, e a equipe trate só $K$ alertas por dia. Que alertas escolher? Dê a cada pagamento o ganho esperado de analisá-lo, $g = pL - (1-p)c$, com $L$ daquele pagamento.

::: teorema Com tempo igual por alerta, os maiores ganhos vencem
Se todos os alertas levam o mesmo tempo e cabem $K$, a soma dos ganhos é máxima ao tratar os $K$ maiores valores de $g$, parando antes se $g$ ficar negativo.
:::

::: demonstracao
Tome uma escolha qualquer com $K$ alertas que deixe de fora um alerta $a$ e inclua um $b$ com $g_a > g_b$. Troque $b$ por $a$. O tempo gasto é o mesmo, e a soma cresce $g_a - g_b > 0$. Logo, uma escolha com essa inversão não é ótima. Uma escolha sem inversão contém os $K$ maiores. Se algum deles tem $g < 0$, retirá-lo aumenta a soma.
:::

A forma lembra a proposta do grupo de Andrea Dal Pozzolo, que trabalhou com uma empresa belga de pagamentos. Eles sustentam que a medida certa para um sistema de fraude é quantas fraudes aparecem entre os poucos casos que os analistas conseguem conferir no dia, e não o desempenho médio em todos os limites possíveis [@dalpozzolo2018, p. 1-2]. A diferença é que a precisão conta fraudes, e $g$ conta dano evitado.

## Uma regra por risco precisa vencer um sorteio
O acordo final da reunião usa o limite rígido só para destinatário novo ou pagamento fora do padrão. Como saber se a regra é boa, e não um meio-termo qualquer? Existe um adversário justo: o sorteio entre os dois limites.

Aplique o rígido a uma fração $q$ dos pagamentos, escolhida ao acaso, e o folgado ao resto. Em média haverá $1000 + 2000q$ alertas e $250 + 150q$ fraudes alcançadas. Com metade, são 2.000 alertas e 325 fraudes, sem inteligência nenhuma. Axelsson usa o mesmo argumento para detectores: qualquer ponto na reta entre dois pontos conhecidos se obtém por sorteio, e um detector útil precisa ficar acima dela [@axelsson2000, p. 196-197].

::: exemplo O teste do acordo
Suponha que a regra por risco gere 2.000 alertas e alcance 360 fraudes. Ela supera as 325 do sorteio. Custo do dia: $140 \times 800 + 1640 \times 40 = 177.600$ reais, abaixo dos 184.000 do rígido, com quase mil pessoas honestas a menos na fila. Se alcançasse 325, custaria $175 \times 800 + 1675 \times 40 = 207.000$, mais que o rígido. Os números são inventados; a comparação com o sorteio serve para qualquer regra.
:::

```svg alt="Gráfico de alertas por fraudes alcançadas com os limites folgado e rígido ligados por uma reta tracejada; no meio, o sorteio com 325 e, acima dele, a regra por risco com 360" legenda="Qualquer ponto da reta tracejada se obtém sorteando entre os dois limites. Uma regra só mostra inteligência quando fica acima dela."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M50 30V220H380" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M150.0 113L350.0 49" stroke="#6aaeff" stroke-width="3" stroke-dasharray="8 6"/><circle cx="150.0" cy="113" r="8" fill="#6aaeff"/><circle cx="350.0" cy="49" r="8" fill="#6aaeff"/><circle cx="250.0" cy="81" r="7" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><path d="M250.0 56l10 10-10 10-10-10z" fill="#facc15"/><path d="M250.0 77V72" stroke="#facc15" stroke-width="2"/><text x="150" y="136" font-size="15" text-anchor="middle" fill="#6aaeff">folgado</text><text x="356" y="72" font-size="15" text-anchor="middle" fill="#6aaeff">rígido</text><text x="236" y="54" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">por risco: 360</text><text x="262" y="106" font-size="15" text-anchor="start" fill="#a9b7c6">sorteio: 325</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">alertas por dia, de 0 a 3.000</text><text x="56" y="22" font-size="15" text-anchor="start" fill="#a9b7c6">fraudes alcançadas</text></svg>
```

## O outro lado lê o limite e muda o valor
Todas as contas até aqui trataram a fraude como chuva: ela cai igual, com qualquer telhado. Quem frauda escolhe. Lemonia Dritsoula, Patrick Loiseau e John Musacchio modelaram a detecção como um jogo. A defesa pesa acertos contra alarmes falsos, e o atacante pesa o ganho do ataque contra o risco de ser pego. A análise deles discute, entre outras coisas, por que regras fixas funcionam mal contra quem se adapta e que papel o sorteio pode ter na defesa [@dritsoula2016, p. 1].

Um modelo bem menor, feito para esta aula, mostra a ideia. O golpista escolhe o valor $v$ e é barrado com probabilidade $d(v)$. Seu ganho esperado é $v\,(1-d(v))$. Suponha que o banco barre tudo a partir de mil reais e nada abaixo. O melhor golpe é o de 999 reais. O banco vê sumir a fraude grande, comemora e recebe uma enxurrada de casos pouco abaixo da linha.

Para que nenhum valor seja preferido, o ganho esperado precisa ser o mesmo, digamos $k$, em todos os valores acima de $k$:

$$ v\,(1-d(v)) = k \iff d(v) = 1 - \frac{k}{v}, \quad v > k $$

Com $k = 300$, o banco barraria 70% dos golpes de mil reais e 94% dos de cinco mil. A proteção cresce aos poucos, sem degrau. Dá para usar isso sem fórmula: **procure o amontoado**. Um histograma dos valores fraudados com um pico logo abaixo de um limite conhecido mostra que alguém o conhece também. Regras públicas, como o limite noturno de mil reais, têm esse custo e continuam úteis, porque reduzem o maior golpe possível.

## Quando um canal cai, os outros recebem a conta inteira
As quatro perguntas foram feitas a um dia comum. No dia ruim, elas se misturam. Acompanhe uma conta inventada: o aplicativo do Banco Alameda para por duas horas, e 50 mil pessoas tentam usá-lo.

1. **A demanda muda de porta.** Se 8% ligarem, são 4.000 chamadas.
2. **A porta é estreita.** A central tem 60 atendentes, cada um com 12 chamadas por hora: 720 por hora.
3. **A fila sobrevive à falha.** Para atender 4.000 chamadas são 5,6 horas. O aplicativo volta em duas, e o painel dele fica verde enquanto a central segue lotada.
4. **As pessoas repetem.** Quem desiste liga de novo. A central conta duas chamadas de uma mesma pessoa e conclui que a demanda dobrou.
5. **A fraude aproveita.** Clientes assustados esperam uma ligação do banco. É o momento ideal para alguém se passar por ele.

Os itens 1 a 4 são aritmética. O quinto é uma hipótese da aula, com um caso real por perto, contado em "Quebre de propósito". O tempo de recuperação do sistema mediu o aplicativo. O tempo de recuperação do **cliente** só terminou quando a fila acabou.

## Três portas no mesmo alicerce contam como uma
Por que ter vários canais não protegeu ninguém no exemplo acima? A conta comum diz que protege. Se aplicativo, telefone e agência falham em 1% do tempo, cada um por seu motivo, os três caem juntos em $0{,}01^3$, uma vez em um milhão.

A palavra que sustenta essa conta é **independência**. Os três usam o mesmo cadastro, a mesma rede e o mesmo sistema central. Suponha que um décimo das falhas venha dessa parte comum. Então os três caem juntos em cerca de 0,1% do tempo:

$$ \Pr[\text{todos fora}] \approx 0{,}1 \times 0{,}01 + (0{,}9 \times 0{,}01)^3 \approx 0{,}001 $$

É mil vezes mais do que a primeira conta prometia. O segundo termo, das falhas separadas, quase some. Dobrar a qualidade de cada porta não mexe no primeiro.

Há um agravante que a fórmula não mostra: quando uma porta cai, a carga das outras sobe. Mesmo portas com sistemas separados falham juntas se uma foi dimensionada para um dia comum. A pergunta para a reunião é concreta: se o aplicativo parar às 10h do quinto dia útil, qual caminho continua aberto **para quem precisa sacar o benefício**? Desenhar essa independência é assunto de [aula:riscooper].

# linhas
## "500 fraudes" é uma estimativa com data de validade
A primeira linha da folha parece a mais sólida, e é a mais frágil. Ninguém sabe quantas fraudes houve ontem. O grupo de Dal Pozzolo descreve as duas fontes que o banco tem [@dalpozzolo2018, p. 4]:

- **Retorno dos analistas**: rápido, e restrito aos poucos casos que viraram alerta.
- **Contestação dos clientes**: cobre o resto, e chega depois de dias ou meses. O que ninguém contesta é tratado como honesto por falta de notícia.

Daí sai uma assimetria. O acerto dos alertas fica conhecido depressa, porque alguém analisou cada um. O alcance depende das fraudes que passaram, e essas estão escondidas. Um painel semanal que mostra os dois lado a lado, com a mesma cor e a mesma casa decimal, dá a eles uma certeza igual que não existe.

O atraso não é pequeno. Na avaliação independente da política britânica de reembolso, seis meses de espera captavam 80% do **valor** denunciado dos golpes daquele período de comparação, e três meses captavam 84% da **quantidade** [@frontier2026, p. 24]. Golpes de investimento demoram mais: um levantamento usado pelo relatório fala em até 18 meses em média para a denúncia [@frontier2026, p. 23].

## A mesma perda muda de sinal conforme a maturidade
Volte ao cartão virtual da seção "Quebre de propósito": 3,2 milhões em 8 bilhões, depois 3,6 milhões em 12 bilhões. A taxa caiu de 4 para 3 reais a cada 10 mil. E se o segundo ano ainda não estiver maduro?

Suponha que só uma fração $m$ da perda de 2026 já tenha sido denunciada. A perda final seria $3{,}6/m$ milhões. A melhora desaparece quando

$$ \frac{3{,}6/m}{12\,000} = \frac{4}{10\,000} \iff m = \frac{3{,}6}{4{,}8} = 75\% $$

Com 80% de maturidade, a taxa final é 3,75, e ainda houve melhora. Com 70%, é 4,29, e houve piora. O título "perdemos menos por real pago" depende de um número que não está no painel. O conserto da primeira passada continua certo para dois anos **fechados**. Para o ano corrente, acrescente a linha: "que parte da perda já apareceu?".

Há uma receita antiga para estimar isso. As seguradoras olham quanto da perda de cada mês aparecia após 30, 60 e 90 dias em meses antigos e aplicam a proporção aos novos. A receita quebra quando o ritmo de denúncia muda, por exemplo com um botão novo de contestação. No Brasil, o autoatendimento do mecanismo de devolução do Pix entrou nos aplicativos em outubro de 2025 [@bcbpix2026, p. 10]. Um salto de contestações depois disso pode ser mais fraude ou mais facilidade de contar. Comparar trimestres em volta dessa data sem avisar engana.

```svg alt="Curva da taxa final de perda de 2026 conforme a parte já denunciada: 5 por 10 mil com 60%, 4 com 75% e 3 com 100%, contra a linha de 2025 em 4" legenda="A curva amarela é a mesma perda de 3,6 milhões lida com maturidades diferentes. À esquerda do ponto branco, a manchete se inverte."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M60 26V210H376" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M60 120H366" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="8 6"/><polyline points="60,60 75,70 90,79 105,87 120,95 135,103 150,110 165,117 180,123 195,129 210,135 225,140 240,146 255,151 270,155 285,160 300,164 315,169 330,172 345,176 360,180" fill="none" stroke="#facc15" stroke-width="4"/><circle cx="172" cy="120" r="8" fill="#e6edf3"/><text x="180.5" y="104.0" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">75%: empate</text><text x="362" y="140.0" font-size="15" text-anchor="end" fill="#6aaeff">2025: 4,00</text><text x="80" y="44" font-size="15" text-anchor="start" fill="#fb8b8b">piorou</text><text x="235" y="188.0" font-size="15" text-anchor="end" fill="#34d399">melhorou</text><text x="60.0" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">60%</text><text x="135.0" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">70%</text><text x="210.0" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">80%</text><text x="285.0" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">90%</text><text x="360.0" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><text x="210" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">parte da perda de 2026 já denunciada</text><text x="52" y="65.0" font-size="15" text-anchor="end" fill="#a9b7c6">5</text><text x="52" y="185.0" font-size="15" text-anchor="end" fill="#a9b7c6">3</text></svg>
```

## Data do golpe e data da queixa contam histórias diferentes
O relatório britânico encontrou queda de fraude enquanto a associação dos bancos publicava aumento de pedidos. Os dois estavam certos. A avaliação organizou os golpes pela **data em que aconteceram**; a associação, pela **data em que o caso foi encerrado** [@frontier2026, p. 9]. Quando os golpes caem e os casos antigos continuam chegando, a primeira linha desce e a segunda sobe.

Escreva a data no nome do indicador: "perda por data da transação", "queixas por data de abertura", "casos por data de encerramento". São três séries. Somar ou trocar uma pela outra no meio do gráfico é um erro muito comum e difícil de achar depois.

## Sortear liberados para estimar o que passou custa muita gente
Existe uma saída honesta para a assimetria: sortear alguns pagamentos **liberados** e investigá-los. Ela não depende de contestação. A dificuldade está na conta. Com o limite folgado, passam 250 fraudes em 999 mil liberados, ou 0,025%.

Uma amostra de 10 mil encontraria, em média, 2,5 fraudes. A chance de não encontrar nenhuma é $e^{-2{,}5} = 8\%$, e a equipe comemoraria. Para uma margem de erro relativa de uns 20%, são precisos cerca de 25 casos, já que o erro relativo de uma contagem rara é próximo de $1/\sqrt{25}$. Isso pede 100 mil pagamentos investigados.

O sorteio puro raramente cabe. O caminho viável é sortear **mais** onde a nota fica logo abaixo do limite e **menos** onde ela é baixíssima, guardando a probabilidade de cada sorteio para corrigir a soma. Cada caso vale o inverso da chance que tinha de entrar. Sem guardar a probabilidade, a amostra vira anedota.

## A nota do modelo precisa de uma prova simples
O limiar de custo só funciona se a nota for uma probabilidade de verdade. O teste cabe em uma planilha. Separe os pagamentos por faixa de nota, espere a maturação e compare o que foi prometido com o que aconteceu. Os números a seguir são inventados.

| Faixa da nota | Pagamentos | Fraude prometida | Fraude observada |
|---|---|---|---|
| 0% a 1% | 990.000 | 0,02% | 0,02% |
| 1% a 5% | 7.000 | 3% | 1% |
| 5% a 20% | 2.500 | 10% | 5% |
| Acima de 20% | 500 | 40% | 34% |

O modelo ordena bem: cada faixa tem mais fraude que a anterior. E exagera no meio da escala. Um banco que retém tudo com nota acima de 4,8% acredita estar na linha de equilíbrio, e na faixa de 5% a 20% está bem em cima dela, sem a folga que imaginava. A correção é traduzir a nota pela tabela observada e refazer o teste a cada mês. A nota boa de janeiro não garante a de junho, porque o padrão muda.

Repare no que a tabela **não** mostra. Pagamentos retidos e cancelados pela própria pessoa não viram nem fraude nem honesto. Se forem jogados fora, a coluna observada fica torta. Conte-os em uma linha à parte, e ligue para uma amostra deles.

## Quem o antifraude aprende a ver
O retorno dos analistas cobre só o que o sistema já achava suspeito. O grupo de Dal Pozzolo chama atenção para isso: as amostras que voltam rápido são enviesadas pela própria seleção, e o modelo que aprende só com elas aprende o que já sabia [@dalpozzolo2018, p. 1]. A fraude muda, e o sistema continua olhando para onde olhava.

A pesquisa brasileira acompanha a dificuldade. Rafael Cristovão, em dissertação na USP de São Carlos, trabalhou com transações de cartão de uma loja brasileira na internet. Atualizar o modelo em lotes semanais reduziu em até 30% os gastos com estornos em períodos de mudança no padrão da fraude [@cristovao2023]. Alex Cerqueira Pinto, em tese na UnB, revisou a literatura e listou os obstáculos que se repetem: fraudes raras, resposta em tempo real, explicação das decisões e poucos dados com o rótulo confirmado [@pinto2025]. O último item é a primeira linha da folha, vista de dentro do laboratório.

Como dividir o orçamento de tempo de uma pontuação dentro da autorização está em [aula:fraudelinha].

## Tentativa e pessoa dão respostas opostas sobre a conclusão
A pergunta "conclui?" tem uma armadilha própria nos dias ruins. Suponha que cada tentativa de pagamento funcione metade das vezes e que cada pessoa tente até três vezes. De mil pessoas, 500 conseguem de primeira. Das outras 500, 250 conseguem na segunda. Das 250 que sobram, 125 na terceira. No fim, 875 pagaram e 125 desistiram.

Contando pessoas, a conclusão é de 87,5%. Contando tentativas, foram $1000 + 500 + 250 = 1.750$, com 875 sucessos: 50%. O painel de sistemas mostra um desastre, o painel de produto mostra um dia fraco, e os dois leem o mesmo registro. Faltam ainda as 375 pessoas que pagaram depois de repetir. Parte delas pode ter pago **duas vezes**, por achar que a primeira falhou. O regulador registrou pagamentos duplicados desse tipo no caso do TSB, contado adiante [@fcatsb2022, p. 19].

Mostre os três números: pessoas que conseguiram, tentativas que funcionaram e pessoas que precisaram repetir. A escolha do denominador em uma jornada com várias etapas é o centro de [aula:canaldigital].

## A tela explica, e a pessoa pode não decidir melhor
Entre o alerta e a decisão há uma analista com pouco tempo. É comum supor que mostrar os motivos do modelo ajude. Kasun Amarasinghe e colegas testaram com três profissionais de fraude e transações reais de comércio eletrônico, 500 em cada condição.

| O que a pessoa via | Tempo médio | Alarmes falsos | Receita perdida por erro |
|---|---|---|---|
| Só os dados | 79 s | 18,7% | 9,5% |
| Dados e nota do modelo | 51 s | 12,0% | 8,9% |
| Dados, nota e explicação (LIME) | 58 s | 8,0% | 11,6% |
| Dados, nota e explicação sorteada | 56 s | 10,0% | 9,0% |

Com a nota, as pessoas decidiram quase meio minuto mais rápido e bloquearam menos gente honesta. A explicação não melhorou a medida que importa ao negócio, e a explicação **sorteada** se saiu parecida com as verdadeiras [@amarasinghe2022, p. 9-10]. Repare na linha do LIME: tem o menor alarme falso e a maior perda. Se o painel mostrasse só a terceira coluna, ela venceria.

Três pessoas é muito pouco para generalizar, e uma das instituições tinha interesse no tema: a empresa de antifraude Feedzai forneceu contexto e autorias. O valor do estudo está no desenho. Ele mede o resultado do trabalho, e não se a pessoa gostou da tela.

## O que a norma pede quando fala de continuidade
A quarta pergunta, "volta da falha?", tem texto. O artigo 20 da Resolução 4.557 exige análise de impacto que identifique os processos críticos, estratégias, planos com **prazos estimados** para reinício e recuperação, ações de comunicação, e testes com periodicidade adequada. A política precisa considerar serviços de terceiros quando relevantes, e os relatórios gerenciais incluem os resultados dos testes [@bcb4557].

Leia as palavras. A norma fala em prazo estimado **e** em teste. Um painel que mostra só o prazo do plano mostra uma promessa. O número medido em teste é outra coluna. Além disso, a comunicação aparece dentro do plano, e não como tarefa de outra área. A comparação entre a meta e a medida é assunto de [aula:riscooper], e a escolha dos processos críticos, de [aula:bia].

## Uma folha que põe as quatro perguntas na mesma página
Este é um modelo preenchido para o Banco Alameda. Os números são inventados. Repare no que costuma faltar: a maturidade, quem sofre, o que piora se alguém forçar a medida e, na segunda coluna, a data usada na contagem.

| Pergunta | Medida | Valor | Maturidade | Quem sofre | Se forçar, piora |
|---|---|---|---|---|---|
| Conclui? | Pagamentos concluídos por pessoa que tentou | 96,1% | No dia | Quem desistiu | Fraude, se tirarem telas |
| Chega? | Parte dentro do prazo, por hora do dia | 99,4% | No dia | Quem pagou no pico | Análise apressada |
| Barra fraude? | Perda por 10 mil reais, por data da transação | 3,1 | 62% denunciado | Vítimas | Honestos retidos |
| Barra fraude? | Pessoas honestas retidas por dia | 1.640 | Em 7 dias | Quem ficou parado | Fraude que passa |
| Volta? | Tempo até a central voltar ao normal, no último teste | 5 h 40 | Teste de março | Quem depende do telefone | Custo de reserva |

A fraude ocupa duas linhas, sempre juntas. Nenhuma sai do painel sem a outra. A linha de continuidade mede quando o **cliente** voltou a ser atendido, e não quando o servidor ligou. Para apresentar isso a uma diretoria com dono e ação, veja [aula:execpainel].

# quebre
## TSB, 2018: um canal caiu e levou os outros
Em abril de 2018, o banco britânico TSB trocou de plataforma em um fim de semana. Tinha cerca de 5,2 milhões de clientes. Os dados chegaram bem ao destino, e os serviços não. Dois reguladores publicaram a reconstrução em 2022, junto com multas que somaram 48,65 milhões de libras [@fcatsb2022; @pratsb2022]. O que segue vem desses documentos e do relatório anual do banco.

**Segunda-feira, 23 de abril.** Houve umas 900 mil tentativas de entrada. Pela internet, cerca de 10% deram certo. No aplicativo, o sucesso subiu de 65% para 80% ao longo do dia. Entre quem entrou, falharam 48% das tentativas de pagamento no aplicativo e 59% pela internet [@fcatsb2022, p. 15].

**As pessoas ligaram.** Até as 14h eram 69 mil chamadas. O banco tinha se preparado para até 50% a mais. Um erro de configuração deixou disponível cerca de um quarto das linhas. Boa parte das chamadas nem chegou ao atendimento automático. Quem chegou esperou por volta de 90 minutos, e 70% desistiram [@fcatsb2022, p. 15-16].

**As pessoas foram à agência.** Lá, falhavam o leitor de senha, a impressão e o recebimento de dinheiro. Formaram-se filas longas [@fcatsb2022, p. 16].

O regulador usa a expressão "efeito cascata" [@fcatsb2022, p. 3]. A volta ao normal foi declarada em 10 de dezembro, quase oito meses depois. Entre abril de 2018 e abril de 2019, foram 225.492 queixas e 32,7 milhões de libras em reparação [@fcatsb2022, p. 18-19].

Agora leia a conta do próprio banco. O relatório de 2018 soma 330,2 milhões de libras ligados à interrupção. Entre eles estão 122,4 milhões em gente e assessoria extra, 107,3 milhões em reparação e custos associados, 33,5 milhões em receitas a que o banco renunciou e **49,1 milhões em fraude e perdas operacionais** [@tsbara2018, p. 11]. O relatório não separa quanto desse último item é fraude. Mesmo assim, ele responde à dúvida da aula: continuidade e fraude aparecem na mesma nota explicativa, geradas pelo mesmo fim de semana.

```svg alt="Quatro caixas em escada: aplicativo e internet com 48% e 59% de pagamentos que falham; telefone com 90 minutos de espera e 70% de desistência; agência com equipamentos que falham; meses depois, 225.492 queixas" legenda="Siga de cima para baixo. Cada porta recebeu quem a anterior não atendeu, e as três dependiam da mesma mudança. Dados de 23 de abril de 2018, exceto a última caixa."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><rect x="20" y="12" width="318" height="52" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="179" y="34" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Aplicativo e internet</text><text x="179" y="54" font-size="15" text-anchor="middle" fill="#e6edf3">48% e 59% dos pagamentos falham</text><path d="M60 65V80" stroke="#94a3b8" stroke-width="2.5"/><path d="M60 88l-6 -10h12z" fill="#94a3b8"/><rect x="34" y="88" width="318" height="52" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="193" y="110" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">Telefone</text><text x="193" y="130" font-size="15" text-anchor="middle" fill="#e6edf3">90 min de espera, 70% desistem</text><path d="M74 141V156" stroke="#94a3b8" stroke-width="2.5"/><path d="M74 164l-6 -10h12z" fill="#94a3b8"/><rect x="48" y="164" width="318" height="52" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="207" y="186" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">Agência</text><text x="207" y="206" font-size="15" text-anchor="middle" fill="#e6edf3">leitor, impressão e caixa falham</text><path d="M88 217V232" stroke="#94a3b8" stroke-width="2.5"/><path d="M88 240l-6 -10h12z" fill="#94a3b8"/><rect x="62" y="240" width="318" height="52" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="221" y="262" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">Meses depois</text><text x="221" y="282" font-size="15" text-anchor="middle" fill="#e6edf3">225.492 queixas</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M34 30L48 106L62 182L76 258"/></circle></svg>
```

## Os testes existiam, e mediram outra coisa
A tentação é concluir que faltou teste. Os documentos contam algo mais útil. O TSB construiu dois centros de dados para funcionar ao mesmo tempo. O plano previa testar os dois juntos. Semanas antes, aceitou-se testar em um só, para não atrapalhar serviços que já estavam no ar. A decisão ficou fora da governança formal, não foi registrada nem escalada [@pratsb2022, p. 6].

O relatório final do teste dizia que o resultado real deveria ser **melhor**, porque o teste usara metade da capacidade [@pratsb2022, p. 59]. A falha estava na configuração dos dois juntos: a pessoa entrava por um centro, e a operação seguinte caía no outro, que não a conhecia [@pratsb2022, p. 55]. Mais capacidade não ajudava. Era a combinação que quebrava.

O ensaio de crise tem a mesma lição. O banco simulou uma falha grave, comparada a uma falência múltipla de órgãos. A simulação supunha solução em poucos dias, e os roteiros cobriam 48 horas. O fornecedor central não participou como parte ativa [@fcatsb2022, p. 87-88]. Nenhum dos roteiros de atendimento tratava de clientes vulneráveis. O trabalho para localizá-los começou quatro dias depois da migração [@fcatsb2022, p. 89].

Um tempo de recuperação medido em teste, portanto, vale pelo que o teste incluiu. Pergunte três coisas a qualquer número desses: estava na configuração real? Os fornecedores estavam lá? Alguém mediu quando o cliente mais frágil foi atendido?

## Quem é atendido primeiro precisa estar escrito antes
Na crise, a fila por ordem de chegada parece justa. Ela favorece quem tem tempo, bateria e paciência para esperar 90 minutos. O TSB mostrou que decidir isso no quarto dia é tarde. Um roteiro mínimo, sugestão desta aula, cabe em meia página e responde a quatro coisas:

1. **Que pedidos não podem esperar.** Bloquear conta sob golpe, sacar o benefício, pagar remédio, receber salário. Escolha pelo dano de esperar um dia, e não pelo valor da conta.
2. **Como a pessoa avisa sem falar com ninguém.** Uma opção na primeira tela do atendimento automático, um código por mensagem, um balcão marcado na agência.
3. **Quem pode decidir uma exceção na hora**, até que valor, e o que registra. Sem isso, toda exceção sobe, e a fila sobe com ela.
4. **O que o banco vai dizer quando não souber o prazo.** O TSB tinha mensagens escritas como se o problema já estivesse resolvido [@fcatsb2022, p. 88]. Prepare a frase de quem ainda não resolveu. O conteúdo dela é assunto de [aula:primeirahora].

Uma linha separada para golpe merece cuidado: na confusão, ela é a mais procurada por quem quer se passar por banco. Divulgue o número onde a pessoa já confia, como o verso do cartão.

::: debate De quem é esta história
Os documentos são de reguladores que estavam aplicando multa, e o banco aceitou um acordo. O texto tem interesse em mostrar falhas de gestão. O TSB encomendou também uma revisão independente, que esta aula não conseguiu abrir. O sistema foi construído por uma empresa do grupo controlador, que aparece pouco com voz própria. Os números de entradas e chamadas são registros do banco citados pelo regulador e merecem mais confiança que os juízos sobre intenção.
:::

## Tesco Bank, 2016: a defesa contra fraude derrubou o canal
No TSB, a falha do serviço abriu espaço para perdas. No Tesco Bank, dois anos antes, o caminho foi o contrário. O regulador britânico publicou a reconstrução hora a hora.

O ataque começou às 2h de um sábado, com 579 tentativas de compra feitas com números de cartão gerados por programa. Às 4h, o sistema antifraude funcionou: mandou mensagens pedindo que os clientes ligassem. Os clientes ligaram. **As ligações encheram a linha de prevenção a fraude** [@fcatesco2018, p. 1, 10].

A equipe de plantão escreveu para uma caixa de correio que ninguém lia no fim de semana. O procedimento mandava telefonar. Passaram-se 21 horas até o contato com quem criava as regras. Vinte e oito mensagens públicas em rede social reclamavam de fraude e de espera, depois que o banco tinha parado de olhar aquela conta [@fcatesco2018, p. 10-11].

A primeira regra de bloqueio saiu errada: usava o código de uma moeda no lugar do código de um país. Ninguém acompanhou o efeito dela, e o erro só apareceu horas depois. Em um dos picos, houve 80 mil tentativas, com cerca de 90% bloqueadas [@fcatesco2018, p. 2]. Bloquear nove em cada dez ainda deixava milhares de tentativas por conta das regras seguintes.

Para estancar, a direção suspendeu as compras pela internet e por aproximação de todos os cartões de débito. A suspensão durou pouco mais de 13 horas. Alguns clientes ficaram com cartões travados até a quarta-feira [@fcatesco2018, p. 2, 12]. Os golpistas levaram 2,26 milhões de libras em 48 horas. A multa foi de 16,4 milhões.

Ponha as quatro perguntas no caso. O **alcance** era alto. A **fila** da linha de fraude foi o primeiro sistema a cair. A **continuidade** foi sacrificada para conter a **fraude**. E as compras honestas pela internet e por aproximação foram a zero por meio dia. Nenhum painel com uma pergunta só contaria essa história.

O detalhe mais útil para a sua operação é pequeno. O antifraude tinha capacidade para avisar milhares de pessoas em minutos e nenhuma ligação com a capacidade de atendê-las. Todo alerta que pede uma ação humana é uma encomenda à central. Trate o número de mensagens por hora como um limite do canal, com o mesmo cuidado que se dá a acessos por segundo.

## Fazer o banco pagar mudou o banco, e parte da fraude mudou de lugar
Quem deve arcar com o golpe em que a própria vítima autorizou? Desde outubro de 2024, no Reino Unido, os bancos reembolsam a maior parte desses casos, e quem **recebeu** o dinheiro divide o custo meio a meio com quem enviou. O regulador contratou uma avaliação, publicada em julho de 2026.

O valor dos golpes caiu cerca de 21% em relação a 2023, ou 73 milhões de libras por ano. A parte devolvida às vítimas subiu de 54% para 65%. Os bancos gastaram de 44 a 56 milhões a mais por ano em prevenção e tratamento. O saldo fica entre 17 e 29 milhões positivos [@frontier2026, p. 8-11].

A avaliação não parou aí, e é o que a torna útil. Golpes internacionais, fora da regra, cresceram 39 milhões. Se todo esse aumento for fuga causada pela política, e se for somado um benefício ainda não observado de 18 milhões, o saldo passa a ir de **4 milhões negativos a 8 milhões positivos** [@frontier2026, p. 11]. As autorias acham provável que o saldo seja positivo, porque a fraude teria crescido sem a regra. Isso é argumento, e não medida.

Havia o medo de que as pessoas ficassem descuidadas sabendo que seriam reembolsadas. A avaliação não encontrou evidência disso; só 24% das pessoas conheciam a regra [@frontier2026, p. 40]. Também não achou queda no uso dos pagamentos. Encontrou mais atrito em pagamentos e clientes de maior risco [@frontier2026, p. 47].

::: limite A regra atingiu todos ao mesmo tempo
Sem um grupo de bancos fora da regra, não há comparação limpa. As próprias autorias dizem que não conseguem medir o efeito isolando outros fatores e que o período é de um ano [@frontier2026, p. 6-7]. A queda foi maior nas instituições que partiam de taxas maiores. Isso combina com o incentivo, e combina também com a tendência comum de valores extremos voltarem para a média. A segunda leitura é da aula.
:::

A história do cartão com chip dá um caso mais longo. Em muitos países, o chip dificultou a fraude presencial, e a fraude nas compras a distância cresceu logo depois. Fumiko Hayashi, do Federal Reserve de Kansas City, mostra que nos Estados Unidos o salto não aconteceu; a taxa subiu aos poucos entre 2011 e 2021. Ela levanta a hipótese de que, em 2015, as compras pela internet já eram grandes o bastante para o setor ter criado defesas [@hayashi2025, p. 2-4]. O deslocamento é frequente, e não é uma lei. O estudo mostra também para onde vai a conta: na rede de cartões mais usada, a perda dos emissores ficou estável, e a dos lojistas subiu de 10 para 13,4 centésimos de ponto percentual [@hayashi2025, p. 4]. O banco que olhasse só a própria perda diria que nada mudou.

Os dois casos ensinam a desconfiar da fronteira do indicador. Uma medida de fraude que cobre só parte dos caminhos melhora quando a fraude melhora **e** quando ela atravessa a fronteira. Ponha ao lado a fraude que ficou de fora, mesmo com medida pior.

## O que acontece com a pessoa depois do golpe também é operação
Sriram Somanchi, Vamsi Kanuri e Rahul Telang acompanharam clientes de um banco dos Estados Unidos. Quem sofreu fraude e recebeu uma solução **sem** a indicação de quem foi o responsável saiu do banco a uma taxa cerca de 41% maior que a de quem nunca sofreu fraude (intervalo de 95%: 24% a 57%). Quando a solução indicava o responsável, a taxa foi 62% **menor** (31% a 94%) [@somanchi2025].

O segundo resultado surpreende, e pede cautela. O banco identifica o autor em casos diferentes dos que ficam sem resposta, e esses casos podem ter clientes diferentes. O resumo do artigo fala em associação, complementada por um experimento. Fica a pergunta para a segunda linha da folha: os 800 reais incluem a pessoa que fecha a conta? E os 40?

## Quem paga a segurança dos outros
O cliente honesto retido aparece no caso como um número: 2.600. A média esconde a repetição. Se forem 2.600 pessoas diferentes a cada dia, o incômodo se espalha. Se forem sempre as mesmas 5 mil se revezando, há um grupo que **mora** na fila.

Os sinais comuns de risco têm endereço social. Aparelho trocado com frequência, conta recente, renda irregular, pagamentos para muita gente, acesso por rede pública. Quem faz entregas, vende na rua ou divide o celular com a família pode acender todos eles sem fazer nada de errado. A lista é da aula, e não de um estudo. A aula não encontrou, nesta busca, medida pública brasileira da distribuição de Pix retidos por renda ou região. O que se pode fazer é medir na própria casa.

Três perguntas para começar:

1. **Repetição.** De cada cem retenções honestas, quantas são de pessoas já retidas no mês?
2. **Distribuição.** Entre pessoas honestas, a chance de retenção varia por tempo de conta, região, idade ou tipo de aparelho?
3. **Saída.** Quem foi retido e era honesto tem como provar uma vez e não repetir a prova?

O outro lado também paga. Quem cai em golpe costuma ouvir que "autorizou". A palavra descreve o clique e vira julgamento. A avaliação britânica inclui vergonha e ansiedade entre os danos que não aparecem em dinheiro [@frontier2026, p. 10]. Quem sente vergonha pode contar tarde ou nem contar, e a contagem fica menor. Se for assim, uma operação que culpa a pessoa piora o próprio dado. O último passo é inferência da aula.

::: limite Isto não é orientação jurídica
Quem responde pelo prejuízo de um golpe no Brasil depende dos fatos, do contrato, do Código de Defesa do Consumidor e do entendimento dos tribunais, que examinam caso a caso. Para uma situação real, procure o Procon, a Defensoria Pública ou uma pessoa advogada.
:::

# agora
## Exercícios com solução
::: exercicio 1. A frase que mudou de sentido
Um relatório diz: "Nosso antifraude acerta 90%". Em um milhão de pagamentos houve 500 fraudes; o sistema gerou 9.000 alertas e alcançou 450 fraudes. Que medida vale 90%? Qual é o acerto? Reescreva a frase.
:::

::: solucao
O alcance é $450/500 = 90\%$. O acerto é $450/9000 = 5\%$. Frase possível: "Alcançamos 90% das fraudes conhecidas até hoje. De cada 20 alertas, um era fraude, e 8.550 pessoas honestas esperaram." A expressão "conhecidas até hoje" é parte da resposta, porque o total de fraudes ainda pode crescer.
:::

::: exercicio 2. Parar ou continuar
Um terceiro limite, **muito rígido**, geraria 8.000 alertas por dia e alcançaria 450 fraudes. Use 800 e 40 reais. Compare com o rígido pelo acréscimo e pelo custo total. Depois diga por que o acerto médio de 5,6% não resolve a questão.
:::

::: solucao
O acréscimo tem 5.000 alertas e 50 fraudes: acerto de 1%, abaixo do limiar de 4,8%. Não compensa. No total: passam 50 fraudes, ou 40.000 reais; 7.550 pessoas honestas ficam retidas, ou 302.000 reais. Soma: 342.000, contra 184.000 do rígido.

O acerto médio, de 5,6%, está **acima** do limiar e sugeriria aceitar. Ele mistura os bons alertas já obtidos com os ruins que estão sendo comprados. A decisão é sobre os últimos 5.000.
:::

::: exercicio 3. A maturidade que inverte a manchete
No primeiro semestre, perdas de 5,0 milhões em 10 bilhões, série já fechada. No segundo, 4,2 milhões em 12 bilhões, com denúncias ainda chegando. A partir de que maturidade a frase "a taxa caiu" deixa de ser segura? Se historicamente 80% do valor aparece até esta data, o que você escreve?
:::

::: solucao
A taxa do primeiro semestre é 5 reais por 10 mil. A mesma taxa em 12 bilhões daria 6,0 milhões. Logo, $m = 4{,}2/6{,}0 = 70\%$. Com maturidade abaixo de 70%, a taxa teria subido.

Com 80%, a perda final estimada é $4{,}2/0{,}8 = 5{,}25$ milhões, ou 4,4 por 10 mil. Frase: "Estimamos 4,4 por 10 mil, contra 5,0. A estimativa supõe que as denúncias chegam no ritmo de antes. Se só 70% tiver aparecido, não houve queda." A frase diz o número, a hipótese e o ponto em que ela falha.
:::

::: exercicio 4. Demonstre o preço de um limite só
Dois grupos de clientes têm probabilidades de fraude calibradas. No grupo A, um cliente retido custa $c_A$; no grupo B, $c_B > c_A$, porque B não tem outro meio de pagamento. A perda por fraude é $L$ nos dois. Mostre que um limiar único $t$ para ambos nunca custa menos que dois limiares ótimos, e diga quando empata.
:::

::: solucao
O custo total é a soma dos custos dos grupos. O custo do grupo $i$ depende só do limiar aplicado a ele, $C_i(t_i)$. Seja $t_i^*$ um limiar que minimiza $C_i$. Para qualquer $t$, $C_A(t) \ge C_A(t_A^*)$ e $C_B(t) \ge C_B(t_B^*)$. Somando, $C_A(t) + C_B(t) \ge C_A(t_A^*) + C_B(t_B^*)$.

Há empate quando existe um $t$ que minimiza os dois ao mesmo tempo. Pela regra de Elkan, $t_i^* = c_i/(L+c_i)$, crescente em $c_i$. Assim $t_B^* > t_A^*$. O empate ocorre se nenhum pagamento tiver probabilidade entre os dois limiares, porque então qualquer valor desse intervalo produz as mesmas decisões.

A prova não autoriza usar qualquer característica pessoal para formar grupos. Ela mostra que o dano desigual justifica cuidado desigual. Que grupos são legítimos é questão de direito e de ética, e depende de quem é consultado.
:::

## Um caso de qualificação
::: exercicio 5. O trimestre em que tudo melhorou, menos as pessoas
O Banco Alameda, fictício, adotou em julho a regra por risco. A diretoria quer estendê-la a todos os pagamentos com cartão. Você tem estes fatos:

1. A perda por fraude no Pix, por data da transação, caiu de 3,8 para 2,9 por 10 mil reais entre o segundo e o terceiro trimestre. Do terceiro trimestre, 62% do valor costuma estar denunciado nesta data.
2. A fraude em boletos, medida por data da queixa, subiu 30%.
3. Os retidos honestos caíram de 2.600 para 1.640 por dia. Deles, 41% já tinham sido retidos no mesmo mês; antes eram 18%.
4. A fila de análise cumpriu o prazo em 98% dos casos. No quinto dia útil, em 81%.
5. A central recebeu 12% mais ligações, e o atendimento as classificou como "dúvida sobre o aplicativo".
6. O teste de recuperação de agosto levou 50 minutos. O fornecedor da análise de risco não participou.
7. Em julho entrou também o botão de contestação dentro do aplicativo.
8. A chefe da prevenção recebe bônus pela queda da fraude no Pix.

Escreva um parecer de uma página: a regra funcionou? Estende? O que falta saber? Há mais de uma resposta defensável.
:::

::: solucao
**O que os fatos não sustentam.** A manchete da queda. Se o segundo trimestre estiver fechado, 2,9 com 62% de maturidade vira $2{,}9/0{,}62 = 4{,}7$, pior que 3,8. Só que o botão novo pode ter acelerado as denúncias, e nesse caso a maturidade real é maior que 62%. O ponto de virada é $2{,}9/3{,}8 = 76\%$. Ninguém sabe ainda se houve queda.

**O que sugere deslocamento.** O fato 2 é compatível com fuga para boletos. Ele usa data da queixa, e o fato 1 usa data da transação. Não dá para subtrair um do outro. Refazer a série de boletos por data da transação é trabalho de dias, e não de meses.

**O que piorou sem aparecer.** O fato 3 tem duas metades. Menos pessoas honestas por dia, e a repetição mais que dobrou. A regra "fora do padrão" talvez marque sempre quem tem vida irregular. As retenções repetidas subiram de $2600 \times 0{,}18 = 468$ para $1640 \times 0{,}41 = 672$ por dia, em número absoluto.

**O que está escondido na média.** O fato 4: o quinto dia útil é quando muita gente recebe. O fato 5: o nome da categoria apaga a causa. Ouvir cinquenta ligações resolve a dúvida em uma tarde.

**O que não foi testado.** O fato 6 mede a recuperação de um sistema sem uma das peças. Os 50 minutos não podem entrar no painel sem essa nota.

**Duas respostas defensáveis.** (a) *Não estender agora*: manter no Pix, refazer as séries, criar uma saída para quem é retido de novo, e decidir em 60 dias. (b) *Estender como experimento*: aplicar a uma parte sorteada dos cartões, com a regra antiga no resto, medir perda madura, repetição e ligações, e definir antes o que faz parar. A segunda aprende mais e expõe mais gente; precisa de limite de dano e de aviso. Estender para todos agora não se defende com estes dados.

**O conflito.** O fato 8 não prova má-fé. Ele pede que a medida que decide a extensão seja calculada por outra equipe e que a repetição entre no mesmo bônus, ou que o bônus saia.
:::

| Critério de correção | Peso | O que se espera |
|---|---|---|
| Maturidade | 25% | Calcula 4,7 e o ponto de 76%, e reconhece o efeito do botão |
| Fronteira e datas | 20% | Não soma séries por data diferente; trata deslocamento como hipótese |
| Pessoas | 20% | Acha a repetição e propõe uma saída para quem é retido de novo |
| Operação | 15% | Vê o pico do quinto dia e o teste incompleto |
| Decisão | 20% | Escolhe, diz o que faria mudar de ideia e trata o incentivo |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** A retenção de pagamentos honestos se concentra nas mesmas pessoas, e a concentração cai quando existe um caminho para provar uma vez só?

**Método.** Com um banco ou cooperativa parceira, dados anonimizados de seis meses. Primeiro, descreva a concentração: que fração das retenções honestas cabe aos 10% de clientes mais retidos? Compare com a que apareceria por acaso se cada pagamento tivesse a mesma chance. Depois, ofereça a "prova única" a uma parte sorteada de quem foi retido duas vezes, e acompanhe novas retenções, fraude madura em 90 dias e desistência do canal.

**Tamanho.** Se 41% voltam a ser retidos em um mês e a mudança reduzir para 33%, são precisas cerca de 570 pessoas em cada grupo para detectar a diferença com 80% de chance e 5% de erro. A conta usa a fórmula usual para duas proporções.

**Ameaças.** "Honesto" significa "não contestado até agora", e parte pode ser fraude não descoberta. Quem aceita participar pode ser diferente. A parceira pode querer publicar só o resultado bom: combine a publicação antes. Sorteio que mexe com a proteção das pessoas exige avaliação ética e um limite de perda que interrompa o estudo.

# lembrar
## O que se discute de verdade
::: debate Medir por canal ou por pessoa?
**A favor do canal.** Cada canal tem equipe, orçamento e sistema. Uma medida por canal tem dona e pode ser melhorada amanhã.

**A favor da pessoa.** Campbell e Frei mostram o custo crescendo fora do canal adotado [@campbell2010, p. 16-17]. No TSB, o aplicativo derrubou o telefone, e o telefone encheu a agência [@fcatsb2022, p. 3]. A medida por canal não vê nenhum dos dois.

**Quando cada um tem razão.** Para operar o dia, a medida por canal. Para decidir investimento, fechar uma porta ou julgar o resultado, a medida por pessoa e por pedido: "quem precisava pagar conseguiu, por qualquer caminho, com quanto esforço?". A dificuldade é técnica e legal. É preciso ligar registros de canais diferentes à mesma pessoa, com finalidade declarada e acesso restrito.
:::

::: debate Quem paga cuida melhor?
**A favor.** Depois que os bancos britânicos passaram a arcar com o golpe autorizado, a fraude caiu mais onde era maior, e as instituições relataram o reembolso como motivo para investir [@frontier2026, p. 8].

**Contra.** O golpe nasce muitas vezes em rede social, anúncio e telefone. Pessoas ouvidas na avaliação disseram que a regra pode errar o alvo ao deixar de fora quem está na origem [@frontier2026, p. 12]. E o grupo de Anderson, olhando o crime digital em conjunto, defende gastar menos em antecipação e mais em resposta, inclusive em investigar e punir [@anderson2019, p. 1].

**O que separa os dois.** A resposta curta depende de quem consegue agir ao menor custo. A resposta longa inclui quem carrega o dano enquanto as empresas discutem.
:::

::: debate O atrito é defeito ou proteção?
Equipes de produto aprendem a tirar telas. Reguladores mandam pôr espera: 24 horas para aumentar limite, teto noturno [@bcb142]. O experimento de Akesson e colegas mostra que o tipo importa mais que a quantidade: o botão de adiar fez mais que o aviso, e o aviso fora de hora atrapalhou quem pagava certo [@akesson2023, p. 2-3, 12]. A pergunta produtiva deixa de ser "quantas telas?" e passa a ser "para quem, em que momento, com que saída?". Como medir o atrito de uma jornada é o assunto de [aula:canaldigital].
:::

## Problemas em aberto, e como atacar cada um
::: aberto Quanto custa uma pessoa honesta retida?
O custo que decide o caso é o menos medido. **Como investigar.** Perto do limite, pagamentos com notas quase iguais recebem tratamentos opostos: um passa, outro fica. Comparar o que essas pessoas fazem nos meses seguintes, como usar menos o canal ou sair do banco, aproxima um sorteio. **Dado.** Notas, decisões e atividade por seis meses. **Ameaça.** Se analistas ou golpistas conhecem o limite, os dois lados da linha deixam de ser parecidos.
:::

::: aberto O alarme falso repetido ensina a ignorar?
Axelsson afirmou como crença que alarmes quase sempre falsos levam a pessoa a desligar a atenção [@axelsson2000, p. 193]. O experimento de Akesson mediu desgaste em avisos ao **cliente**, em uma sessão [@akesson2023, p. 2]. Não encontramos, nesta busca, medição de meses com analistas de banco. **Como investigar.** Inserir, com aviso prévio à equipe, casos conhecidos em proporções diferentes e medir a detecção. **Ameaça.** A equipe sabe que há casos plantados e fica mais atenta. O estudo de Amarasinghe teve três participantes [@amarasinghe2022], e o tamanho da equipe será o maior obstáculo aqui também.
:::

::: aberto A fraude sumiu ou atravessou a rua?
As autorias da avaliação britânica dizem que não conseguem estimar que parte do aumento fora da regra foi causada por ela [@frontier2026, p. 42]. **Como investigar.** Aproveitar mudanças que atingem um meio de pagamento por vez e acompanhar os outros, por data da transação, com períodos de maturação iguais. **Dado.** Fraude por meio, valor e tipo, de várias instituições. **Ameaça.** Tendências próprias de cada meio e regras que mudam juntas.
:::

::: aberto Que canal é de quem?
Os estudos sobre fechamento e ataque a agências medem crédito, depósito e transações. Falta seguir pessoas. **Como investigar.** Entrevistar moradores de municípios que perderam a agência, inclusive quem não usa celular, e cruzar com o tempo gasto e o dinheiro pago a terceiros para resolver o que antes era um balcão. **Ameaça.** Quem já se mudou ou desistiu não aparece na amostra.
:::

## O que fazer na segunda-feira
1. **Ponha acerto e alcance em toda conversa sobre fraude**, com o nome de cada um. Se alguém disser só "acerta 80%", pergunte: dos alertas ou das fraudes?
2. **Peça o acréscimo.** Antes de apertar um limite, quantos alertas a mais e quantas fraudes a mais? Divida um pelo outro.
3. **Escreva a maturidade ao lado da perda.** "62% do que costuma aparecer já apareceu."
4. **Conte a repetição.** De cada cem pessoas honestas retidas, quantas já tinham sido retidas neste mês?
5. **Compare mensagens e linhas.** Quantos avisos por hora o antifraude pode mandar? Quantas ligações por hora a central atende?
6. **Pergunte o que ficou fora do último teste de recuperação.** Fornecedor, configuração real, horário de pico, atendimento a quem mais depende.
7. **Troque o alvo do bônus** se ele premia só uma das quatro perguntas.

**Quando não usar esta conta.** Quando a decisão é obrigação legal, a conta não a substitui. Quando o dano pode ser irreparável, uma média em reais esconde o caso que não se aceita. E quando os custos foram escolhidos para dar o resultado desejado, a folha só empresta aparência de rigor.

## O que mudaria a conclusão desta aula
A aula sustenta que as quatro perguntas precisam ser lidas juntas, porque cada ganho pode sair de outra. Três achados a enfraqueceriam. Se um sinal novo separasse golpe de pagamento honesto quase sem erro, o conflito entre fraude e conclusão encolheria. Se o custo de reter alguém honesto se mostrasse desprezível em estudos bem desenhados, os limites rígidos venceriam quase sempre. E se canais de fato substituíssem uns aos outros um a um, medir cada um em separado seria suficiente. A evidência reunida aqui aponta contra a terceira hipótese e deixa as duas primeiras abertas.
