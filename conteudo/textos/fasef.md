# ideia
## Um plano de migração só existe quando três calendários concordam
A primeira passada escolheu um conjunto de pacotes que cabia em uma verba. Havia uma verba e uma escolha. Na maior parte das organizações, o dinheiro chega em pedaços, um por ano, e cada pedaço tem prazo para acabar. A pergunta muda de "o que cabe?" para "**o que cabe em cada ano, e o que acontece se o próximo ano não vier?**".

::: definicao Quatro documentos que a reunião chama de "plano"
**Roteiro**: os pacotes e a ordem que as dependências permitem. É o que a fase anterior entrega.

**Plano financiado**: o roteiro com dinheiro, pessoas, datas e nomes, ano a ano, e com a regra do que sai se a verba cair.

**Orçamento**: a autorização para gastar, dada por quem pode dar, por um período.

**Contrato**: a obrigação de pagar alguém que entrega.
:::

As definições são desta aula. O roteiro segue o calendário do **trabalho**. O orçamento segue o calendário da **autorização**. O contrato segue o calendário do **compromisso**. O plano financiado é o lugar em que os três se encontram. Quando ele falta, cada um anda sozinho: o contrato promete três anos, o orçamento garante um, e o trabalho precisa de quatro.

## O que o padrão diz, e até onde esta aula o leu
A fase F pertence ao ADM, o método do TOGAF, padrão do The Open Group, com direitos reservados. Lemos a página pública do padrão, que dá a edição, as partes e a correção técnica de maio de 2025 [@c220]. Os capítulos do ADM pediram cadastro quando tentamos abri-los, em 29 de dezembro de 2026, e **não foram lidos**. O que vem a seguir é explicação desta aula, com base em pesquisa, lei e auditoria.

O papel da fase, na leitura deste curso: receber pacotes e estados intermediários de [aula:fasee] e devolver um plano que alguém financia, com ordem, custo, benefício, risco e acordo entre as áreas. Quem confere se a obra segue o desenho é [aula:faseg].

## Três maneiras de o dinheiro chegar
| Forma | O que se aprova | O que acontece com a sobra | O que acontece se o plano mudar |
|---|---|---|---|
| **Teto anual** | Um limite para o ano | Some no fim do ano | Pede-se de novo no ano seguinte |
| **Envelope de vários anos** | Um total e um prazo | Passa para o ano seguinte | Muda-se dentro do total |
| **Parcela por resultado** | A próxima etapa, quando a anterior provar algo | Fica retida até a prova | A etapa seguinte pode não vir |

As três convivem na mesma empresa. O erro comum é escrever o plano como se fosse a segunda, assinar contratos como se fosse a segunda e viver a primeira.

A escolha entre pagar um time contínuo e pagar um projeto com fim é outra pergunta, e está em [aula:orcaproduto]. A diferença entre investimento e despesa corrente está em [aula:capex]. Aqui interessa a **ordem** dos pacotes sob cada forma.

## O teto anual existe por um bom motivo
É tentador tratar o teto anual como um defeito. Ele resolve um problema real. Quem autoriza o dinheiro quer poder mudar de ideia, e dinheiro prometido por cinco anos é decisão tomada por quem talvez não esteja mais ali. No setor público, a anualidade é princípio escrito em lei [@lei4320, art. 2º], e o ano do orçamento coincide com o ano civil [@lei4320, art. 34]. Em uma empresa, o ciclo anual obriga cada área a voltar à mesa e disputar de novo.

O preço aparece quando o trabalho não cabe no ano. O teto anual protege quem decide **contra o plano**; o envelope protege o plano **contra quem decide**. A boa pergunta de governança é quanto de cada proteção este programa merece. Um programa que já entregou duas paradas merece mais da segunda. Um que só entregou relatórios merece mais da primeira.

## Um problema de 1955, ainda aberto na sala de reunião
James Lorie e Leonard Savage dividiram a gestão financeira de uma empresa em três tarefas: organizar o processo de pedir e revisar verbas, prever os fluxos de caixa e **racionar** o capital entre projetos que disputam o mesmo dinheiro. Escreveram sobre a terceira, em 1955, e abriram uma literatura inteira [@lorie1955]. Lemos o resumo.

O racionamento importa porque ele desfaz uma regra que muita gente aprendeu: "faça tudo o que vale mais do que custa". Com dinheiro contado, há projetos bons que ficam de fora, e a ordem entre os que entram muda o valor de todos. A escolha deixa de ser sobre cada projeto e passa a ser sobre o calendário.

## Aprovar inteiro ou aprovar aos pedaços
Existe uma discussão antiga no governo dos Estados Unidos que ajuda qualquer comitê. O órgão de auditoria do Congresso separa duas maneiras de financiar algo que dura mais de um ano. No **financiamento completo**, aprova-se de uma vez o custo inteiro do ativo, ou de uma etapa dele que funcione sozinha. No **financiamento por pedaços**, aprova-se uma parte do custo, mesmo que ela não resulte em nada utilizável [@gao2001, p. 2].

A auditoria prefere o primeiro, por uma razão de honestidade: o compromisso aparece no dia em que é assumido. No segundo, a primeira parcela parece barata, e as seguintes chegam como fato consumado. Ela contou projetos civis em andamento com 76,2 bilhões de dólares ainda por aprovar, uma conta que os orçamentos futuros já deviam sem que ninguém a tivesse somado [@gao2001, p. 2]. Também registrou o receio de que a aprovação aos pedaços premie quem estima baixo no começo [@gao2001, p. 3].

Há uma exceção, e ela interessa a quem trabalha com tecnologia. Projetos muito incertos, próximos de pesquisa, podem ser financiados aos pedaços, porque cada pedaço ensina algo mesmo que o seguinte não venha [@gao2001, p. 2].

Leia a definição de novo e procure a frase "uma etapa que funcione sozinha". É a **parada** da aula anterior. A ponte entre as duas fases cabe em uma linha: **aprove paradas inteiras, e nunca meia parada**.

## O que fica com as vizinhas
- Como calcular a fila quando um item destrava outro: [aula:wsjf] e [aula:portfolio].
- Quando o investimento se paga: [aula:payback].
- Quanto vale poder desistir: [aula:opcoes].
- O pacote de papéis que vai à diretoria: [aula:projeto18].
- Uma vez só ou aos poucos: [aula:bigbang] e [aula:strangler].
- A noite da troca, as ondas e o que medir: [aula:corte], [aula:ondas] e [aula:medirmig].
- O aluguel dos dois sistemas: [aula:dualrun].

O que resta para esta aula é o calendário do dinheiro.

# imagine
## O que a festa mostra e o que ela esconde
**Onde acerta.** A verba é fechada, e o telão sem som não serve. Comprar pela melhor pechincha deixa a comissão com objetos, e sem festa.

**Onde engana.** A festa acontece em uma noite, e a verba chega inteira antes dela. Uma migração atravessa vários anos. Imagine uma comissão que recebe um terço do dinheiro a cada junho, com uma regra: o que não for gasto até dia 30 volta para a prefeitura. No primeiro ano, ela compra bandeirinhas a mais, porque o dinheiro ia embora. No segundo, falta para o som.

**O que esconde.** A comissão deste ano pode não ser a do ano que vem. Quem aluga um palco por três anos deixa um compromisso para gente que não foi ouvida. E quem dança em um chão pela metade, no meio da obra, também não votou na ordem.

## A pergunta que a imagem deixa
Se a festa de agora fosse a última, o que compramos teria valido a pena? A comissão que consegue responder "sim" a cada ano montou um bom plano, mesmo que o dinheiro dure dez.

# preveja
## Quatro previsões que o calendário desmente
**"Se a verba cair um pouco, o plano atrasa um pouco."** Nem sempre na mesma proporção. Um corte pode cair em um ano com folga e não mudar nada, ou cair no ano de uma obra que não se divide e derrubar tudo o que vinha depois. Na seção seguinte há os dois casos, com o mesmo corte de 30%.

**"Aprovaram o primeiro ano. O resto vem."** Suponha que cada renovação tenha 90% de chance. Um programa de cinco anos precisa de quatro renovações. A chance de todas saírem é $0{,}9^4 = 66\%$. Com 80% em cada uma, 41%. A conta supõe que as decisões sejam independentes, e elas não são: quem perde o apoio em um ano costuma perdê-lo de vez. O número serve para lembrar que quatro "prováveis" em fila fazem um "talvez".

Há medida para projetos pequenos de governo. Martin Williams reuniu mais de 14 mil deles em Gana, como escolas e latrinas, e estimou que um terço dos que começam nunca termina. Eles consomem quase um quinto do investimento dos governos locais [@williams2017]. No Brasil, uma pesquisa da PUC-Rio com mais de 75 mil projetos estimou que mais de 40% dos iniciados não são concluídos [@ferreira2020]. Lemos os resumos. São obras pequenas, e não sistemas.

**"Começar todos mostra compromisso com todos."** Mostra, e atrasa todos. A seção "Linha a linha" prova que, com uma verba só, terminar um de cada vez nunca deixa ninguém mais tarde.

**"Sobrou dinheiro no fim do ano, então estamos bem."** Pode ser o contrário. Sobra em dezembro, em um plano que está esperando dinheiro para janeiro, é sinal de que a **ordem** e o **calendário da verba** não se encaixam.

## Faça a sua antes de continuar
A Águas de Serra Clara é uma autarquia municipal fictícia. Cuida da água de 90 mil ligações. O sistema de cobrança tem 22 anos. O roteiro chegou com cinco pacotes, em milhares de reais. **Números inventados.**

| Pacote | Custo | Duração | Benefício por ano, depois de pronto | Espera por |
|---|---|---|---|---|
| A. Cadastro único das ligações | 400 | 1 ano | 100 | nada |
| B. Leitura no celular, com foto | 500 | 1 ano | 300 | A |
| C. Cobrança nova | 600 + 600 | 2 anos | 600 | A |
| D. Atendimento no balcão e no telefone | 400 | 1 ano | 250 | A |
| E. Retirada do sistema antigo | 200 | 1 ano | 80 | B e C |

O total é 2.700. A presidente da autarquia, Célia, oferece 900 por ano durante três anos: exatamente 2.700. Moacir, de finanças, confere a soma e sorri.

Anote três previsões. Em que ano o último pacote fica pronto? Quanto dinheiro se perde no caminho? E qual pacote a equipe vai propor cortar primeiro?

# rodar
## A soma fechava, e o plano não cabia
Ivo, da tecnologia, põe os pacotes no calendário. No primeiro ano, só A pode começar, porque todos esperam por ele. Gastam-se 400. Os outros 500 daquele ano não têm onde entrar. A autarquia trabalha com teto anual, e **o que não se usa até dezembro volta para o caixa do município**.

No segundo ano, há 900. B e D cabem juntos: 500 mais 400. A cobrança nova, C, pede 600 e fica para depois. No terceiro e no quarto, C. No quinto, a retirada.

| Ano | O que se faz | Gasto | Verba | Volta para o caixa |
|---|---|---|---|---|
| 1 | A | 400 | 900 | 500 |
| 2 | B e D | 900 | 900 | 0 |
| 3 | C, primeira metade | 600 | 900 | 300 |
| 4 | C, segunda metade | 600 | 900 | 300 |
| 5 | E | 200 | 900 | 700 |

Três anos de 900 davam 2.700 e pareciam suficientes. O plano precisa de **cinco** anos de teto. Até o quarto, 1.100 voltaram para o caixa enquanto a equipe esperava. O problema nunca foi o total.

Testamos por programa todas as ordens possíveis dentro desse teto, com um horizonte de sete anos. A tabela mostra a melhor delas: 5.310 de benefício acumulado.

## O mesmo dinheiro, com licença para esperar
Tainá, do planejamento, pergunta o que mudaria se a sobra de um ano passasse para o seguinte. O valor é o mesmo, 900 por ano. Muda a regra.

| Ano | O que se faz | Gasto | Disponível, com a sobra | Passa adiante |
|---|---|---|---|---|
| 1 | A | 400 | 900 | 500 |
| 2 | B e C, primeira metade | 1.100 | 1.400 | 300 |
| 3 | C, segunda metade, e D | 1.000 | 1.200 | 200 |
| 4 | E | 200 | 1.100 | 900 |

O plano termina um ano antes. O benefício em sete anos sobe de 5.310 para 5.740.

A equipe faz então a pergunta ao contrário. **Quanto precisaria ser o envelope para empatar com o teto de 900?** A resposta da conta é 700. Com 700 por ano e licença para guardar, sai o mesmo calendário e o mesmo benefício do teto de 900 que expira. Nesta autarquia, a regra da sobra vale 200 mil por ano.

```svg alt="Dois calendários com cinco colunas de anos. No de cima, teto anual: A no ano 1, B e D no ano 2, C nos anos 3 e 4, E no ano 5. No de baixo, envelope: A no ano 1, B e a primeira metade de C no ano 2, a segunda metade de C e D no ano 3, E no ano 4" legenda="Os mesmos cinco pacotes e a mesma verba por ano. Em cima, a sobra expira. Embaixo, ela passa para o ano seguinte, e a cobrança nova chega um ano antes."
<svg viewBox="0 0 400 400" font-family="system-ui"><rect width="400" height="400" fill="#0f1419"/><text x="50.0" y="24" font-size="15" text-anchor="middle" fill="#b9c5d2">ano 1</text><text x="124.0" y="24" font-size="15" text-anchor="middle" fill="#b9c5d2">ano 2</text><text x="198.0" y="24" font-size="15" text-anchor="middle" fill="#b9c5d2">ano 3</text><text x="272.0" y="24" font-size="15" text-anchor="middle" fill="#b9c5d2">ano 4</text><text x="346.0" y="24" font-size="15" text-anchor="middle" fill="#b9c5d2">ano 5</text><text x="16" y="54" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Teto anual: a sobra expira</text><path d="M12 172H388" stroke="#64748b" stroke-width="2"/><rect x="16" y="135.0" width="68" height="36.0" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="50.0" y="159.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">A</text><rect x="90" y="125.5" width="68" height="45.5" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="124.0" y="154.25" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">B</text><rect x="90" y="87.5" width="68" height="36.0" rx="6" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="124.0" y="111.5" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">D</text><rect x="164" y="116.0" width="68" height="55.0" rx="6" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="198.0" y="149.5" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">C</text><rect x="238" y="116.0" width="68" height="55.0" rx="6" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="272.0" y="149.5" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">C</text><rect x="312" y="148" width="68" height="23" rx="6" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="346.0" y="165.5" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">E</text><text x="50.0" y="192" font-size="15" text-anchor="middle" fill="#b9c5d2">400</text><text x="124.0" y="192" font-size="15" text-anchor="middle" fill="#b9c5d2">900</text><text x="198.0" y="192" font-size="15" text-anchor="middle" fill="#b9c5d2">600</text><text x="272.0" y="192" font-size="15" text-anchor="middle" fill="#b9c5d2">600</text><text x="346.0" y="192" font-size="15" text-anchor="middle" fill="#b9c5d2">200</text><path d="M12 206H388" stroke="#33404f" stroke-width="1.5"/><text x="16" y="234" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Envelope: a sobra passa adiante</text><path d="M12 352H388" stroke="#64748b" stroke-width="2"/><rect x="16" y="315.0" width="68" height="36.0" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="50.0" y="339.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">A</text><rect x="90" y="296.0" width="68" height="55.0" rx="6" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="124.0" y="329.5" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">C</text><rect x="90" y="248.5" width="68" height="45.5" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="124.0" y="277.25" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">B</text><rect x="164" y="296.0" width="68" height="55.0" rx="6" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="198.0" y="329.5" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">C</text><rect x="164" y="258.0" width="68" height="36.0" rx="6" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="198.0" y="282.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">D</text><rect x="238" y="328" width="68" height="23" rx="6" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="272.0" y="345.5" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">E</text><text x="50.0" y="372" font-size="15" text-anchor="middle" fill="#b9c5d2">400</text><text x="124.0" y="372" font-size="15" text-anchor="middle" fill="#b9c5d2">1.100</text><text x="198.0" y="372" font-size="15" text-anchor="middle" fill="#b9c5d2">1.000</text><text x="272.0" y="372" font-size="15" text-anchor="middle" fill="#b9c5d2">200</text><text x="346.0" y="330" font-size="15" text-anchor="middle" fill="#34d399">livre</text><text x="200" y="392" font-size="15" text-anchor="middle" fill="#b9c5d2">Gasto por ano, em mil. Números inventados.</text></svg>
```

O resultado é destes números. Em um plano com gasto igual todos os anos, a regra da sobra não valeria nada. Ela vale quando o trabalho tem **degraus**: um pacote que precisa vir sozinho no começo e outro que não se divide no meio.

## O plano mais rápido cava um buraco mais fundo
Antes de pedir o envelope, Moacir soma o saldo de cada ano. O benefício de um pacote começa no ano seguinte ao da entrega.

| Ano | Teto: gasto | Teto: benefício | Teto: saldo acumulado | Envelope: gasto | Envelope: benefício | Envelope: saldo acumulado |
|---|---|---|---|---|---|---|
| 1 | 400 | 0 | −400 | 400 | 0 | −400 |
| 2 | 900 | 100 | −1.200 | 1.100 | 100 | −1.400 |
| 3 | 600 | 650 | −1.150 | 1.000 | 400 | −2.000 |
| 4 | 600 | 650 | −1.100 | 200 | 1.250 | −950 |
| 5 | 200 | 1.250 | −50 | 0 | 1.330 | 380 |
| 6 | 0 | 1.330 | 1.280 | 0 | 1.330 | 1.710 |
| 7 | 0 | 1.330 | 2.610 | 0 | 1.330 | 3.040 |

O envelope termina com 430 a mais. E passa pelo terceiro ano com **2.000** postos e ainda não recuperados, contra 1.200 no pior momento do outro. Alguém precisa ter esse dinheiro.

Há também o risco de parar. Se o programa fosse interrompido no fim do segundo ano, o plano lento teria gastado 1.300 e deixado três pacotes prontos, que rendem 650 por ano. O rápido teria gastado 1.500 e deixado dois, que rendem 400, mais meia cobrança que não serve a ninguém. Um ano depois a situação se inverte, porque a cobrança já está inteira.

Essa é a troca que a fase F precisa pôr na mesa: velocidade contra exposição. Quem mostra só a última linha esconde a terceira.

```svg alt="Duas linhas de saldo acumulado ao longo de sete anos. A do teto anual desce até menos 1.200 no segundo ano e termina em 2.610. A do envelope desce até menos 2.000 no terceiro ano e termina em 3.040, cruzando a outra entre o terceiro e o quarto ano" legenda="Abaixo da linha do zero, a autarquia pôs mais do que recebeu. O envelope termina melhor e passa por um ponto mais fundo. As duas alturas precisam aparecer no plano."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="56" y="227.0" font-size="15" text-anchor="end" fill="#b9c5d2">−2.000</text><path d="M62 222.0H350" stroke="#33404f" stroke-width="1.5"/><text x="56" y="155.0" font-size="15" text-anchor="end" fill="#b9c5d2">0</text><path d="M62 150.0H350" stroke="#94a3b8" stroke-width="2"/><text x="56" y="83.0" font-size="15" text-anchor="end" fill="#b9c5d2">2.000</text><path d="M62 78.0H350" stroke="#33404f" stroke-width="1.5"/><polyline points="66,164 112,193 158,191 204,190 250,152 296,104 342,56" fill="none" stroke="#6aaeff" stroke-width="4"/><polyline points="66,164 112,200 158,222 204,184 250,136 296,88 342,41" fill="none" stroke="#facc15" stroke-width="4" stroke-dasharray="9 5"/><circle cx="112" cy="193" r="7" fill="#6aaeff"/><circle cx="158" cy="222" r="7" fill="#facc15"/><text x="244" y="60.0" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">envelope</text><text x="302" y="182.4" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">teto anual</text><text x="66" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">1</text><text x="112" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">2</text><text x="158" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">3</text><text x="204" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">4</text><text x="250" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">5</text><text x="296" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">6</text><text x="342" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">7</text><text x="200" y="284" font-size="15" text-anchor="middle" fill="#b9c5d2">Ano. Saldo acumulado, em mil, números inventados.</text></svg>
```

## O corte de 30% que não fez nada, e o que fez
No terceiro ano, a arrecadação cai. A verba passa de 900 para 630.

**Com o teto anual**, nada acontece. Aquele ano ia gastar 600. O corte levou uma folga que ninguém usava. Célia conclui que o plano é resistente. É sorte de calendário. O mesmo corte no segundo ano não deixaria B e D entrarem juntos. A melhor saída seria fazer a cobrança antes, e o benefício em sete anos cairia para 4.810.

**Com o envelope**, o terceiro ano ia gastar 1.000. Somando o que veio até ali, 900 + 900 + 630 = 2.430, faltam 70 para os 2.500 previstos. D escorrega para o quarto ano. O benefício cai de 5.740 para 5.490, ainda acima dos 5.310 do teto intacto.

Moral para a ata: **o corte não se mede em porcentagem da verba. Mede-se pelo pacote que ele tira do lugar.**

## Corte por corte, o ano importa mais que o tamanho
Moacir não se contenta com um exemplo. Pede a conta de todos os cortes, um de cada vez, com teto anual. Para cada um, o programa refaz a melhor ordem possível, supondo que o corte seja avisado antes do começo. Sem corte, o benefício em sete anos é 5.310.

| Corte | Só no ano 2 | Só no ano 3 | Só no ano 4 | Em todos, do 2 em diante |
|---|---|---|---|---|
| 10% | 4.810 | 5.310 | 5.310 | 4.560 |
| 30% | 4.810 | 5.310 | 5.310 | 4.560 |
| 50% | 4.330 | 4.630 | 4.430 | 1.850 |

Três leituras. Cortar 10% no segundo ano dói tanto quanto cortar 30%, porque os dois tiram a mesma coisa: a possibilidade de fazer B e D juntos. Cortar 30% no terceiro não tira nada. E um corte pequeno e **permanente**, de 10% em todos os anos, custa o mesmo que um de 30%. A redução "só de um pouquinho, para todo mundo" é a mais fácil de aprovar e, neste plano, tira 750 do benefício.

Com 50% em todos os anos, a cobrança nova não cabe nunca, porque cada metade dela custa 600 e o teto é 450. Sobram A e D. O programa deixa de ser uma versão menor de si mesmo e passa a ser outro programa.

Célia guarda a tabela para a próxima reunião de cortes. Ela não diz se a autarquia deve cortar. Diz em que ano o corte sai barato.

## E se faltar gente, e não dinheiro?
O envelope ganhou do teto por um ano inteiro. Rosa desconfia. "Quem vai fazer três coisas ao mesmo tempo?" Ivo conta as pessoas: A pede 4; B, 5; C, 6 por ano; D, 3; E, 2.

O calendário do envelope põe B e C juntos no segundo ano: 11 pessoas. O do teto nunca passa de 8. Tainá refaz a conta do envelope com um limite de equipe:

| Pessoas disponíveis | Melhor benefício com teto | Melhor benefício com envelope |
|---|---|---|
| 7 | 4.560 | 4.560 |
| 8, 9 ou 10 | 5.310 | 5.310 |
| 11 | 5.310 | 5.740 |

Com até dez pessoas, **a licença para guardar dinheiro não vale nada**. Os dois calendários ficam iguais. O dinheiro deixou de ser o que aperta.

Por isso a pergunta que abre a reunião da verba não é sobre verba. É "o que nos segura: dinheiro, gente, contrato ou decisão?". Pedir um envelope quando o aperto está na equipe é ganhar uma briga que não muda nada. E contratar três pessoas em janeiro não cria três pessoas que conhecem o sistema de 22 anos.

## O atraso que custa metade do ganho
Agora o caso que todos temem. A cobrança nova precisa de um terceiro ano, com mais 600. No calendário do teto, C termina no quinto ano, e a retirada, no sexto.

O benefício de C cai de três anos para dois: menos 600. O da retirada, de dois para um: menos 80. O gasto sobe 600. O saldo final sai de 2.610 para 1.330, praticamente a metade.

Rosa, do atendimento, faz a conta que faltava. "Nesse ano a mais, o sistema de 22 anos continua sendo o que cobra as pessoas. Quem me avisa se ele não aguentar?" A pergunta vira uma linha do plano: o que mantém o antigo de pé se o novo atrasar, e quanto isso custa.

Há uma segunda dúvida, sobre o outro lado da conta. E se o benefício vier menor? O gasto total é 2.700 e o benefício, 5.310. O plano empata quando o benefício chega a $2.700 / 5.310 = 51\%$ do estimado. Parece uma margem enorme. Ela esquece dois custos, que entram na seção "Linha a linha", e supõe que alguém recolha o benefício. Mais adiante há um fundo em que quatro de seis projetos terminados não chegaram à economia prometida.

## Por que a retirada parece um mau negócio
Olhe o pacote E sozinho. Custa 200 e, no calendário do teto, rende dois anos de 80: 160. **Prejuízo de 40.** Qualquer planilha que ordene pacotes por retorno vai propor cortá-lo.

Há três respostas honestas. A primeira: em um horizonte maior que sete anos, ele se paga. A segunda: no calendário do envelope ele chega no quarto ano, rende 240 e já se paga. O valor da retirada depende da data dela. A terceira está fora da planilha: um sistema sem manutenção guarda dados pessoais e uma porta aberta, e isso tem preço mesmo que ninguém o tenha estimado.

A resposta desonesta é aprovar E "para depois" sem data. O custo de manter os dois está calculado em [aula:dualrun].

# linhas
## A regra da pechincha falha duas vezes
A folha da primeira passada mostrou a primeira falha: comprar por valor dividido por custo pode deixar de fora o item que dá sentido aos outros. Com vários anos aparece a segunda: a ordem que parece melhor por item pode não caber nas **caixas** de cada ano. Quem calcula a fila por valor e atraso encontra o método e os limites em [aula:wsjf]. Aqui o assunto é o que o calendário do dinheiro acrescenta.

São três regras. Termine antes de começar. Ponha cedo o que rende se tudo parar. Feche cada ano em um lugar onde se possa ficar.

## Termine antes de começar
Imagine quatro projetos iguais, de 300 cada, e uma verba de 300 por ano. Dá para fazer um por ano. Dá também para pôr 75 em cada um, todos os anos, e agradar às quatro áreas. No segundo jeito, os quatro terminam no quarto ano. No primeiro, terminam no primeiro, no segundo, no terceiro e no quarto. **Ninguém fica pior, e três ficam melhor.**

::: teorema Uma verba, um projeto de cada vez
Suponha que a verba seja a única coisa que limita o ritmo, que cada projeto possa receber qualquer parte dela e que só renda depois de pronto. Para qualquer maneira de repartir a verba existe uma ordem, um projeto de cada vez, em que nenhum projeto termina mais tarde.
:::

::: demonstracao
Tome uma maneira qualquer de repartir e anote a ordem em que os projetos terminam: $1, 2, \dots, n$, com custos $c_1, \dots, c_n$. Seja $G(t)$ a verba total liberada até o momento $t$.

Quando o projeto $k$ termina, no momento $t_k$, os projetos de $1$ a $k$ já estão pagos. Logo $G(t_k) \ge c_1 + \dots + c_k$.

Agora faça os projetos na mesma ordem, um de cada vez, com toda a verba. O projeto $k$ termina no primeiro momento em que a verba liberada chega a $c_1 + \dots + c_k$. Como $G(t_k)$ já alcançou esse valor, esse momento não é posterior a $t_k$. Vale para todos os $k$.
:::

A prova não escolhe a ordem. Ela diz que, dada qualquer mistura, há uma fila que a vence ou empata.

::: limite Onde a prova deixa de valer
Pessoas não se somam como dinheiro: pôr a verba inteira em um projeto não o termina em um mês. Quando a equipe de um projeto espera por laudo ou por compra, vale ter outro em andamento. E pode haver obrigação legal com data. A regra útil é a versão fraca: **quem quer começar mais um precisa mostrar o que falta para terminar os que já começaram.**
:::

```svg alt="Dois quadros com quatro projetos e quatro anos. À esquerda, cada projeto recebe uma fatia por ano e todos terminam no ano 4. À direita, um projeto por ano, com términos nos anos 1, 2, 3 e 4" legenda="Cada linha é um projeto, e a bandeira marca o fim. A verba por ano é a mesma. Repartir faz os quatro chegarem juntos, no último dia possível."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="98" y="28" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">Um pouco de cada</text><text x="300" y="28" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Um de cada vez</text><path d="M200 14V236" stroke="#33404f" stroke-width="1.5"/><rect x="16" y="48" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="216" y="48" width="34" height="30" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="52" y="48" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="254" y="48" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><rect x="88" y="48" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="292" y="48" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><rect x="124" y="48" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="330" y="48" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><path d="M164 78V50" stroke="#fb8b8b" stroke-width="2.5"/><path d="M164 50l16 7l-16 7z" fill="#fb8b8b"/><path d="M254 78V50" stroke="#34d399" stroke-width="2.5"/><path d="M254 50l16 7l-16 7z" fill="#34d399"/><rect x="16" y="94" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="216" y="94" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><rect x="52" y="94" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="254" y="94" width="34" height="30" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="88" y="94" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="292" y="94" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><rect x="124" y="94" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="330" y="94" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><path d="M164 124V96" stroke="#fb8b8b" stroke-width="2.5"/><path d="M164 96l16 7l-16 7z" fill="#fb8b8b"/><path d="M292 124V96" stroke="#34d399" stroke-width="2.5"/><path d="M292 96l16 7l-16 7z" fill="#34d399"/><rect x="16" y="140" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="216" y="140" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><rect x="52" y="140" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="254" y="140" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><rect x="88" y="140" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="292" y="140" width="34" height="30" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="124" y="140" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="330" y="140" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><path d="M164 170V142" stroke="#fb8b8b" stroke-width="2.5"/><path d="M164 142l16 7l-16 7z" fill="#fb8b8b"/><path d="M330 170V142" stroke="#34d399" stroke-width="2.5"/><path d="M330 142l16 7l-16 7z" fill="#34d399"/><rect x="16" y="186" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="216" y="186" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><rect x="52" y="186" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="254" y="186" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><rect x="88" y="186" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="292" y="186" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><rect x="124" y="186" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="330" y="186" width="34" height="30" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><path d="M164 216V188" stroke="#fb8b8b" stroke-width="2.5"/><path d="M164 188l16 7l-16 7z" fill="#fb8b8b"/><path d="M368 216V188" stroke="#34d399" stroke-width="2.5"/><path d="M368 188l16 7l-16 7z" fill="#34d399"/><text x="32" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">1</text><text x="233" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">1</text><text x="68" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">2</text><text x="271" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">2</text><text x="104" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">3</text><text x="309" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">3</text><text x="140" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">4</text><text x="347" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">4</text><text x="200" y="284" font-size="15" text-anchor="middle" fill="#b9c5d2">Colunas: anos. Linhas: projetos. Bandeira: pronto.</text></svg>
```

## O risco de o programa acabar é uma taxa de juros
Volte à autarquia. A cada ano, a direção decide de novo se o programa continua. Chame de $p$ a chance de renovar. Se não renovar, o que está pronto continua rendendo, e o que está pela metade se perde.

Um pacote que termina no ano $t$ só existe se o programa sobreviveu a $t - 1$ renovações. O gasto do ano $t$ também só acontece nesse caso. Então o valor esperado do plano é

$$ V(p) = \sum_{t=1}^{H} p^{\,t-1}\,\bigl(R_t - g_t\bigr) $$

em que $g_t$ é o gasto do ano $t$ e $R_t$ é todo o benefício futuro, até o horizonte $H$, dos pacotes que terminam em $t$.

Quem conhece valor presente reconhece a forma. O $p^{\,t-1}$ ocupa o lugar do desconto. **Uma chance de 90% por ano pesa como uma taxa de 11% ao ano**, porque $1/0{,}9 - 1 \approx 0{,}11$, e se soma à que a área financeira já usa. Programas de longo prazo em organizações instáveis enfrentam juros que ninguém escreveu.

Compare três ordens, com os números da seção anterior:

| Plano | $p = 1$ | $p = 0{,}9$ | $p = 0{,}8$ | $p = 0{,}7$ |
|---|---|---|---|---|
| Teto anual, B e D antes da cobrança | 2.610 | 2.228 | 1.894 | 1.603 |
| Teto anual, cobrança antes de B e D | 2.110 | 1.639 | 1.240 | 910 |
| Envelope, a mais rápida | 3.040 | 2.533 | 2.076 | 1.670 |

Leia as duas primeiras linhas. "Fazer logo a parte difícil" perde 500 quando tudo dá certo e perde quase 700 quando a renovação é duvidosa. Leia a primeira contra a terceira. A vantagem do envelope cai de 430 para 67 conforme o apoio fica mais frágil. Onde o programa pode acabar a qualquer momento, um calendário veloz vale menos do que parece.

::: limite O que esse modelo não sabe
A chance de renovar não é um número da natureza. Ela muda com o que se entrega: um pacote que as pessoas percebem no segundo ano ajuda a aprovar o terceiro. Isso reforça a ordem que rende cedo. E o modelo tem um perigo político. Quem quiser adiar para sempre a parte difícil e invisível encontrará nele um argumento. O contrapeso é escrever o que piora a cada ano sem ela.
:::

## Feche cada ano em um lugar onde se possa ficar
::: definicao Ano que se fecha
Um ano do plano **se fecha** quando, no último dia da verba, tudo o que foi pago está em uso ou serve sozinho, e a organização aceitaria ficar ali.
:::

No calendário do teto, os anos 1, 2, 4 e 5 se fecham. O ano 3 não: há meia cobrança. O plano precisa dizer isso com todas as letras e escolher um dos três remédios:

1. **Dividir** a obra até que a metade sirva a alguém. Por exemplo, a cobrança nova primeiro para as ligações comerciais.
2. **Aprovar os dois anos juntos**, com o dinheiro do segundo já comprometido. É o financiamento de uma etapa que funciona sozinha.
3. **Aceitar o risco por escrito**, com o nome de quem o aceita e o valor que se perde: aqui, 600.

O plano que não faz nenhuma das três escolheu a terceira sem contar a ninguém.

## A folha do plano financiado tem nove linhas
A folha vale para uma página por programa. A coluna da direita diz de onde sai cada número.

| Linha | O que contém | De quem é |
|---|---|---|
| 1. Pacotes por ano | O calendário, com a metade não utilizável marcada | Tecnologia e área dona |
| 2. Investimento | O que se paga uma vez | Finanças |
| 3. Operação do novo | O que se paga todo ano, para sempre | Quem vai operar |
| 4. Convivência | O antigo funcionando ao lado, com data para acabar | Operações |
| 5. Benefício | Por pacote, com o mês em que começa e a pessoa que responde | Área dona |
| 6. Exposição máxima | O ano mais fundo do saldo acumulado | Finanças |
| 7. Reserva | Quanto, para quê e quem libera | Patrocínio |
| 8. Ordem de saída | O que sai primeiro se a verba cair 10%, 30% e 50% | Todos, antes |
| 9. Pessoas | Quem é necessário em dois pacotes no mesmo mês | Quem lidera cada time |

As linhas 3 e 8 são as que mais faltam. A terceira porque o pedido de investimento é avaliado sem ela. A oitava porque parece pessimismo. É o contrário: a organização que combina a ordem de saída em um mês calmo não a improvisa em uma semana ruim.

Sobre a reserva, uma regra que evita discussões longas. Se um único atraso custa 600, uma reserva de 180, que é 30% de chance vezes 600, **não paga atraso nenhum**. A média serve para um conjunto grande de programas, que se compensam. Um programa sozinho precisa de uma reserva que cubra o evento, ou de uma linha 8 que diga o que sai quando ele acontecer. O tamanho do erro de estimativa está em [aula:cone] e [aula:estimativa].

## Duas linhas esquecidas mudam o ano mais fundo
Até aqui a conta da autarquia tinha investimento e benefício. Faltavam as linhas 3 e 4. Tainá as preenche, com o calendário do teto. Depois de prontos, os pacotes custam por ano, para funcionar: A, 10; B, 40; C, 90; D, 60. E, nos anos 3 a 5, manter o antigo ao lado do novo custa 120 a mais por ano.

| Ano | Investimento | Benefício | Operação do novo | Convivência | Saldo do ano | Acumulado |
|---|---|---|---|---|---|---|
| 1 | 400 | 0 | 0 | 0 | −400 | −400 |
| 2 | 900 | 100 | 10 | 0 | −810 | −1.210 |
| 3 | 600 | 650 | 110 | 120 | −180 | −1.390 |
| 4 | 600 | 650 | 110 | 120 | −180 | −1.570 |
| 5 | 200 | 1.250 | 200 | 120 | 730 | −840 |
| 6 | 0 | 1.330 | 200 | 0 | 1.130 | 290 |
| 7 | 0 | 1.330 | 200 | 0 | 1.130 | 1.420 |

O ganho em sete anos cai de 2.610 para 1.420. Isso já era de se esperar. A surpresa está na última coluna: o ponto mais fundo **mudou de ano**. Era 1.200 no segundo. Agora é 1.570 no quarto, bem quando a cobrança nova está quase pronta e a diretoria já esperava boas notícias. Um plano sem as duas linhas teria prometido alívio no ano do maior aperto.

A folga também encolhe. O plano empatava com 51% do benefício. Com 3.890 de custo total, precisa de 73%.

Nada disso manda desistir. Manda avisar. O momento em que mais programas são interrompidos por susto é aquele em que o saldo piora sem que ninguém tenha dito que pioraria. Essa última frase é experiência de ofício, e não resultado de estudo.

## A revisão anual tem quatro perguntas, e a primeira é se termina
Um plano de cinco anos escrito uma vez envelhece no segundo. O que o mantém útil é uma revisão curta, na mesma época em que a organização decide o orçamento. Quatro perguntas, nesta ordem:

1. **Se este programa fosse proposto hoje, do ponto em que está, nós o aprovaríamos?** O que já foi gasto fica fora da conta. O que custa sair entra.
2. **O que ficou em uso no ano que passou, e quem confirma?** Vale a confirmação de quem usa.
3. **O que aprendemos sobre as nossas estimativas?** Se dois pacotes custaram 30% a mais, o terceiro também vai. Corrija os que faltam antes de pedir.
4. **A ordem ainda é esta?** Uma lei nova, um fornecedor que saiu e uma equipe que mudou alteram as setas.

A primeira pergunta incomoda, e é a que dá valor às outras. Sem a possibilidade de um "não", a revisão vira cerimônia. Para que o "não" seja possível, o plano precisa ter anos que se fecham. As duas regras se sustentam.

Quem conduz a revisão não deve ser quem propôs o programa. Não por desconfiança: ninguém enxerga bem a primeira pergunta de dentro.

## Um acordo que sobrevive à próxima reunião
O plano financiado é um acordo entre áreas que vão receber em anos diferentes. Quem recebe no quarto ano apoia o segundo em troca de uma promessa. Se a promessa for só verbal, vale pouco, e todos sabem disso. O resultado aparece no pedido: cada área tenta pôr um pedaço do seu no primeiro ano, e a carteira se enche de começos.

Há maneiras de tornar a promessa mais firme. Nenhuma é perfeita.

| Compromisso | O que segura | Onde falha |
|---|---|---|
| Ordem de saída assinada por todas as áreas | A tentação de mudar a fila em silêncio | Muda a chefia, e a assinatura é de outra pessoa |
| Verba do pacote inteiro reservada no começo | O corte no meio | Prende dinheiro que poderia servir a algo melhor |
| Data pública para quem usa | O adiamento sem explicação | Expõe quem prometeu cedo demais |
| Pacote seguinte pago com o ganho do anterior | A disputa por verba nova | O ganho precisa existir e ser recolhido |
| Regra de só começar depois de terminar | O excesso de obras abertas | Pede coragem de dizer "ainda não" a quem manda |

A lista é desta aula. A pesquisa sobre obras em Gana aponta a mesma direção: o que elevou a taxa de conclusão foram regras que reduzem o efeito prático das mudanças de escolha, e não pedidos de boa vontade [@williams2017].

## A frase que mudou entre a assinatura e a véspera
Volte à ordem de saída da Águas de Serra Clara. Cinco áreas assinaram uma frase que custou uma tarde: **D não sai para salvar B.** O atendimento no balcão não seria sacrificado pela leitura no celular.

Três semanas depois, finanças avisa que a verba do segundo ano pode cair de 900 para 630 mil. Na véspera do conselho, Célia, a presidente, manda uma mensagem a Tainá, do planejamento, que guarda o plano: "Troque B e D na linha 8. Falei com o Norberto, faz mais sentido. Não precisa reunir ninguém."

Norberto chefia o campo. É antigo na casa, atende o telefone às cinco da manhã e almoça com Célia às quintas. Rosa, do atendimento, não almoça com ninguém: às quintas o balcão lota.

### Primeiro, a conta, porque Norberto pode ter razão
Tainá refaz o plano com o corte, um caminho de cada vez. O programa procura a melhor ordem que resta em cada um.

| No ano 2, com 630 mil | O que fica para depois | Benefício em sete anos |
|---|---|---|
| Fazer D, o balcão | B espera até o ano 5 ou C atrasa um ano | 4.330 |
| Fazer B, a leitura | O balcão espera até o ano 5 | 4.560 |
| Começar C, a cobrança | B e D, juntos, no ano 4 | 4.810 |

Norberto tem razão contra Rosa: B antes rende 230 mil a mais. E os dois perdem para uma saída que ninguém pediu, porque ela não tem padrinho. Tainá ficou incomodada com as duas descobertas. A linha assinada não era a melhor, e a troca pedida também não.

O número muda a conversa, e não a encerra. **Rosa assinou uma promessa. Se a promessa cai, ela precisa saber por Célia, e não pela ata.**

### O que se sabe de quem está perto
Markus Glaser, Florencio Lopez-de-Silanes e Zacharias Sautner abriram os registros internos de um conglomerado: cinco anos de verba planejada e verba realizada em vinte unidades. Em perto de 85% das vezes, a unidade acabava investindo menos do que tinha orçado: havia gordura no pedido. Quando entrava dinheiro inesperado, as unidades de chefias mais poderosas ou mais ligadas à direção aumentavam o investimento cerca de 40% mais do que as outras. Na versão de trabalho, os autores observam que a fase de orçar era longa e formal, e que a de executar era mais curta, menos formal e deixava mais espaço para favores [@glaser2013, p. 6 e 7 da versão de 2011]. O artigo publicado acrescenta que essas unidades depois renderam menos.

É uma empresa, e o caso medido é o de dinheiro que **sobra**. O nosso é de corte. A lição que atravessa é o lugar do risco: o plano se defende na reunião e se perde depois dela.

### O que Tainá responde às 21h
Ela pode trocar a linha, que é uma ordem de quem manda. Pode recusar e levar o documento antigo, o que deixa Célia exposta no conselho com um plano pior. Escolheu escrever:

"Célia, fiz a conta. Norberto está certo contra a linha que assinamos, e há uma terceira saída melhor que as duas. Não consigo mudar o texto sozinha, porque são cinco assinaturas. Proponho 20 minutos amanhã, às 8h, com Rosa e Norberto. Se você decidir trocar mesmo assim, a decisão é sua, e eu escrevo na folha: alterado por Célia em 14 de maio, motivo, e o que o balcão perde."

**O preço.** Célia chegou irritada, e a reunião levou 45 minutos. Rosa ouviu que o balcão novo sairia do segundo para o quarto ano, dois anos de fila com gente idosa em pé. Pediu quatro cadeiras e uma pessoa às quintas, e levou. Norberto perdeu a vez. E Tainá não foi chamada para a conversa seguinte sobre verba.

::: exercicio Mudar um acordo assinado
Quem preside a sua organização pede, de madrugada, que você altere uma linha acertada entre cinco áreas. A mudança talvez seja boa. Escreva a resposta em até cinco frases e a linha que ficaria no documento se a mudança for feita.
:::
::: solucao
Uma versão: "Vi o pedido. A mudança poupa dinheiro, e tira das filiais o que prometemos para julho. Não posso alterar em silêncio, porque há cinco assinaturas. Consigo reunir quem perde às 9h, por vinte minutos. Se preferir decidir já, registro como decisão sua e aviso as filiais antes da reunião". No documento: "Linha 8 alterada em 12/08 por decisão da presidência; motivo: corte de 270 mil; efeito: filiais adiadas para março; avisadas em 12/08".

**Correção, de 0 a 5.** Trata o mérito com número, mesmo quando ele favorece quem pediu (1). Não muda o texto em silêncio (1). Reconhece o direito de decidir de quem preside (1). Garante que quem perde saiba antes do público (1). Deixa autoria, motivo e efeito na linha (1).
:::

**Um degrau acima.** Quem é principal escreve, no dia da assinatura, como a ordem de saída se muda: quem pode pedir, quem precisa ouvir e em quanto tempo. Quem dirige tem uma tarefa mais desconfortável. Célia gosta de resolver andando, e isso já salvou a autarquia em duas enchentes. O mesmo hábito ensinou às chefias que a assinatura vale até o próximo almoço. Se ela quer áreas que cedam no segundo ano em troca do quarto, precisa ser a primeira pessoa que a folha consegue segurar.

## No setor público, o calendário é lei
Tudo o que foi dito vale para uma empresa. Em um órgão público brasileiro, parte da folha é preenchida pela Constituição. Lemos os textos atualizados publicados pela Câmara dos Deputados em 30 de dezembro de 2026. **Isto explica a estrutura e não substitui o parecer da área jurídica e da contabilidade do seu órgão.**

| Regra | O que ela diz, em palavras desta aula | O que muda no plano |
|---|---|---|
| Três leis [@cf1988, art. 165] | Um plano de quatro anos, uma lei de diretrizes por ano e um orçamento por ano | O programa precisa aparecer nas três |
| Início proibido fora do orçamento [@cf1988, art. 167, I] | Programa ou projeto não começa sem estar na lei do ano | O primeiro pacote tem data limite: o projeto de lei |
| Mais de um exercício [@cf1988, art. 167, § 1º] | Investimento que passa de um ano precisa estar no plano plurianual, ou em lei que autorize a inclusão | Sem isso, o plano de cinco anos é uma intenção |
| Investimento longo no orçamento [@lrf, art. 5º, § 5º] | A lei do ano não reserva dinheiro para ele se não houver essa previsão | A checagem se repete todo ano |
| Previsão para anos seguintes [@cf1988, art. 165, § 14] | O orçamento anual pode trazer previsões de despesa para exercícios futuros, com os investimentos em andamento | Abre espaço para mostrar o programa inteiro |
| Limitação no meio do ano [@lrf, art. 9º] | Se a receita ameaça a meta, empenhos são limitados nos 30 dias seguintes ao bimestre | A verba do ano pode encolher com o ano andando |
| Fim de mandato [@lrf, art. 42] | Nos dois últimos quadrimestres, não se assume obrigação sem dinheiro em caixa para pagá-la | O calendário político entra no calendário técnico |

O plano federal em vigor cobre 2024 a 2027, e define investimento plurianual como o que tem início e término e afeta o programa em mais de um exercício [@lei14802, arts. 1º e 2º]. O próximo começa em 2028. Um programa que nasce em 2027 atravessa dois planos.

Três cuidados. Estados e municípios têm leis próprias e seguem a mesma estrutura. O dever de executar o que está no orçamento e o anexo que reserva recursos para investimentos em andamento valem, pelo texto, só para a União [@cf1988, art. 165, § 13]. E previsão não é dinheiro: constar no plano de quatro anos autoriza pedir, e não garante receber.

## O caminho que uma despesa percorre
Pertencem ao ano as despesas **empenhadas** nele [@lei4320, art. 35]. Empenhar é o ato que cria a obrigação de pagar [@lei4320, art. 58]. É proibido gastar sem empenho prévio [@lei4320, art. 60]. O que foi empenhado e não foi pago até 31 de dezembro vira **restos a pagar** [@lei4320, art. 36].

```svg alt="Quatro caixas em linha: lei do ano, empenho, entrega conferida e pagamento. Uma linha vertical marca 31 de dezembro. O que passa dela depois do empenho vai para uma caixa embaixo, restos a pagar. O que não foi empenhado volta ao caixa" legenda="A data corta o caminho. Se o empenho já foi feito, a despesa atravessa o ano como resto a pagar. Se não foi, a autorização acaba ali."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="14" y="20" width="150" height="52" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="89" y="42" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Lei do ano</text><text x="89" y="62" font-size="15" text-anchor="middle" fill="#b9c5d2">autoriza</text><path d="M89 72V95" stroke="#a9bdd3" stroke-width="2.5"/><path d="M89 104l-6 -11h12z" fill="#a9bdd3"/><rect x="14" y="104" width="150" height="52" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="89" y="126" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Empenho</text><text x="89" y="146" font-size="15" text-anchor="middle" fill="#b9c5d2">cria a obrigação</text><path d="M89 156V179" stroke="#a9bdd3" stroke-width="2.5"/><path d="M89 188l-6 -11h12z" fill="#a9bdd3"/><rect x="14" y="188" width="150" height="52" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="89" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Entrega</text><text x="89" y="230" font-size="15" text-anchor="middle" fill="#b9c5d2">alguém confere</text><path d="M89 240V259" stroke="#a9bdd3" stroke-width="2.5"/><path d="M89 268l-6 -11h12z" fill="#a9bdd3"/><rect x="14" y="268" width="150" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="89" y="295" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Pagamento</text><path d="M208 14V316" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="8 6"/><text x="216" y="30" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">31 de dezembro</text><path d="M164 130H231" stroke="#a9bdd3" stroke-width="2.5"/><path d="M240 130l-11 -6v12z" fill="#a9bdd3"/><rect x="240" y="104" width="146" height="52" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="313" y="126" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Restos a pagar</text><text x="313" y="146" font-size="15" text-anchor="middle" fill="#b9c5d2">atravessa o ano</text><path d="M164 58H232" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 4"/><text x="240" y="56" font-size="15" text-anchor="start" fill="#b9c5d2">sem empenho,</text><text x="240" y="76" font-size="15" text-anchor="start" fill="#b9c5d2">a verba acaba</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M89 72V130H240"/></circle></svg>
```

Os restos a pagar funcionam como uma licença parcial para esperar, parecida com a do envelope. Parcial, porque pedem o contrato assinado antes da virada e porque têm prazo. David Freitas, em dissertação na Universidade de Brasília, estudou esse prazo no Ministério da Justiça e Segurança Pública. Decretos de 2015 e 2018 criaram bloqueio e cancelamento automáticos e encurtaram a validade de cinco para três anos. As pessoas entrevistadas consideraram três anos suficientes para despesas simples e insuficientes para obras, transferências e investimentos mais complexos. O efeito que ele destaca: quando um resto é cancelado, a despesa volta e ocupa o orçamento do ano corrente [@freitas2023, resumo].

Desde maio de 2024, a lei de licitações protege uma parte. Restos a pagar ligados a contratos de vários anos não são cancelados automaticamente antes do fim do contrato [@lei14133, art. 105, parágrafo único]. A mesma lei permite contratos de até cinco anos para serviços contínuos, inclusive o uso de programas de informática, desde que a cada ano se ateste que há crédito e que ainda vale a pena; sem crédito, o órgão pode encerrá-los sem ônus na data de aniversário [@lei14133, art. 106].

Leia a última frase como quem planeja. O contrato dura cinco anos, e a garantia dura um. O fornecedor sabe disso e põe no preço.

## A regra "termine antes de começar" está na lei
O teorema tem versão jurídica. A lei orçamentária só deve incluir **projetos novos depois de atendidos adequadamente os que estão em andamento**, e contempladas as despesas de conservar o que já existe [@lrf, art. 45]. São as duas primeiras perguntas da folha: o que falta terminar e quanto custa manter.

A palavra difícil é "adequadamente". Ninguém descumpre a lei por ter muitas obras, se cada uma recebeu alguma coisa. A próxima seção mostra o que o Tribunal de Contas da União encontrou quando tentou medir.

# quebre
## Oitenta e quatro obras e dinheiro para menos de um terço
Em 2026, o Tribunal de Contas da União examinou a construção de rodovias federais e calculou um número que toda carteira de projetos deveria ter. Havia 84 contratos ativos, no valor de 21 bilhões de reais. Para cumprir os prazos assinados, eles pediam 7,95 bilhões naquele ano. O órgão vinha investindo, em média, 2,21 bilhões por ano nesse grupo. A divisão dá **3,6** [@tcu2026, p. 74].

O relatório chama essa razão de fator de portfólio, e diz que o descompasso tende a pulverizar os recursos e a esticar os prazos. O outro número combina com isso: mais de 40% das obras levam mais de três vezes o prazo original [@tcu2026, p. 74].

```svg alt="Duas barras. A de cima, comprida, mostra 7,95 bilhões que os contratos pedem em 2026. A de baixo, curta, mostra 2,21 bilhões, a média investida por ano. Ao lado, a razão 3,6" legenda="A barra de cima é o que foi prometido para um ano. A de baixo é o que costuma existir. Dividindo uma pela outra, a carteira pede 3,6 anos de dinheiro a cada ano."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="14" y="30" font-size="15" text-anchor="start" fill="#b9c5d2">O que os contratos pedem em 2026</text><rect x="14" y="42" width="372" height="44" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="71" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">R$ 7,95 bilhões</text><text x="14" y="118" font-size="15" text-anchor="start" fill="#b9c5d2">O que se costuma investir por ano</text><rect x="14" y="130" width="103.33333333333333" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="65.66666666666666" y="159" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">2,21</text><rect x="117.33333333333333" y="130" width="103.33333333333333" height="44" rx="8" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="5 5"/><rect x="220.66666666666666" y="130" width="103.33333333333333" height="44" rx="8" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="5 5"/><rect x="324.0" y="130" width="61.99999999999999" height="44" rx="8" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="5 5"/><text x="200" y="208" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">Cabem 3,6 anos de dinheiro na barra de cima.</text></svg>
```

É o teorema da seção anterior, com asfalto. E há uma sutileza que impede a leitura fácil. A auditoria encontrou **aderência** à lógica da lei: a maioria expressiva dos contratos novos de 2025 continuava obras já iniciadas, e a manutenção ficou com 68% do gasto em intervenções entre 2021 e 2024 [@tcu2026, p. 74]. O que faltava era como demonstrar que os projetos em andamento estavam adequadamente atendidos. Sem o número, cada decisão isolada parecia correta.

Outro achado serve para qualquer painel de programa. Dois indicadores registravam a entrega **na data em que o contrato era assinado** [@tcu2026, p. 77]. Uma ponte contratada contava como ponte recuperada. Confira o seu: em que dia um pacote fica verde?

Para levar ao comitê, a conta tem uma linha: some o que os projetos em andamento precisam receber no próximo ano para cumprir a data prometida e divida pelo que a organização costuma liberar. Acima de 1, alguma data já é falsa.

A mesma edição traz o começo de uma resposta. O Tribunal, que desde 1997 informa ao Congresso quais obras não deveriam receber dinheiro, passou a testar um método para dizer quais **precisam** dele para acabar. A matriz tem seis eixos: o que impede a retomada; a qualidade e a maturidade do projeto; a ligação com o planejamento; o impacto; quanto já foi feito e se é viável terminar; e o interesse ou a capacidade de quem executa [@tcu2026, p. 45]. O piloto escolheu dez obras de estrada, às quais faltavam 524,8 milhões [@tcu2026, p. 47].

Os seis eixos servem quase sem tradução para uma carteira de tecnologia. O último é o mais esquecido: há projeto bom, quase pronto e com verba, sem ninguém que queira terminá-lo. Dinheiro não resolve esse.

## O plano de quatro anos que executa metade
André Oliveira, em dissertação na Universidade de Brasília, comparou o que três planos plurianuais do Distrito Federal previam para infraestrutura com o que foi executado. No plano de 2012 a 2015, 43%. No de 2016 a 2019, 31%. No de 2020 a 2023, 54% [@oliveira2025, p. 32, 35, 38]. Dentro do primeiro, um programa de drenagem com 332 milhões previstos executou 0,38%, e outro, de desenvolvimento urbano, 73% [@oliveira2025, p. 32].

O estudo mede previsto contra executado e não diz por quê. Também cobre um governo só. Ainda assim, dá uma referência útil contra o otimismo: um plano plurianual é um teto de intenção. O número que interessa ao seu programa é o histórico da sua casa. Quanto do que o último plano previa foi feito?

## Por que se abandona uma obra que todos queriam
A explicação de bar é corrupção. Martin Williams testou essa hipótese em Gana, com seus 14 mil projetos, e não foi ela que os dados apoiaram, nem a troca de favores por votos. O que combinou com os padrões foi um problema de **decisão coletiva ao longo do tempo**. Um grupo de lideranças políticas decide a cada ano onde pôr um dinheiro curto, e ninguém consegue prometer que a escolha do ano passado será mantida. Projetos começam porque alguém ganhou aquela rodada, e param porque outra pessoa ganhou a seguinte. As regras fiscais que reduzem o efeito prático dessas mudanças aumentam as conclusões [@williams2017].

No Brasil, a pesquisa da PUC-Rio comparou municípios em que a eleição para a prefeitura foi decidida por pouco. Quando o grupo no poder muda, projetos herdados em fase de construção sofrem, e projetos mais recentes melhoram. A leitura do estudo é que ninguém quer terminar a obra que dará crédito a outra pessoa [@ferreira2020].

Troque "eleição" por "nova diretora de tecnologia". A transposição é desta aula, e a pergunta serve: **o que no seu plano continuaria valendo a pena para alguém que chegasse amanhã e não pudesse assinar o começo?** Um pacote que já serve a pessoas sobrevive melhor do que um pacote que carrega o nome de quem o propôs.

## Dinheiro para construir, e nenhum para manter
O órgão nacional de auditoria britânico olhou os sistemas antigos do ministério do meio ambiente e alimentação. Em 2022, contou perto de duas mil aplicações, e 30% delas sem suporte do fornecedor [@nao2022, p. 7]. O diagnóstico do dinheiro tem quatro partes, e elas se repetem em empresas:

- **É mais fácil conseguir verba para construir do que para manter.** Departamentos entregam serviços digitais sem dinheiro para a manutenção, e muitas vezes nem a citam no pedido [@nao2022, p. 8].
- **A verba do sistema antigo é a primeira a ser cortada**, às vezes no meio do ciclo de orçamento [@nao2022, p. 8].
- **O dinheiro muda de urgência.** O que tinha sido aprovado em 2015 para transformar aplicações foi levado para o trabalho de saída da União Europeia [@nao2022, p. 8].
- **O pedido não é o recebido.** Em 2021, o ministério obteve 58% do que pediu. Foi suficiente para parte dos riscos mais graves, e insuficiente para a transformação ampla [@nao2022, p. 9].

O mesmo relatório traz uma prática que vale copiar. Em 2022, uma mesa com a direção e as entidades ligadas ao ministério escolheu 109 projetos, depois de seis reuniões, e passou a tratá-los como uma carteira só, com licença para mover dinheiro de quem não conseguisse gastar [@nao2022, p. 9]. E traz um aviso junto. Dos 132,3 milhões de libras daquele ano, 24 milhões tinham sido gastos até setembro [@nao2022, p. 9]. **Aprovar não é gastar, e gastar não é entregar.** São três datas, e o painel precisa das três.

Um ano antes, o mesmo órgão tinha escrito para o governo inteiro uma recomendação que vale emoldurar: retirar do processo de aprovação o incentivo a afirmar com plena confiança aquilo que ainda não se sabe [@nao2021, p. 7].

## Quando a condição do dinheiro redesenha o projeto
Outro caso britânico mostra um risco menos falado. Para pagar agricultores segundo regras novas, válidas a partir de 2015, o ministério montou um programa. O órgão que liberava verbas de tecnologia impôs, como condição para o dinheiro, mudar o modo de trabalhar: métodos ágeis, fornecedores menores, nuvem. Podiam ser boas ideias. A equipe não tinha gente com experiência nelas, não conseguiu contratar, e o apoio de quem impôs a condição foi irregular. Faltava também um plano detalhado, aceito por todos, com dependências [@nao2021, p. 37].

Em março de 2015, com o prazo legal chegando, o sistema na internet foi retirado, e as pessoas voltaram ao papel e ao correio eletrônico [@nao2021, p. 37].

A lição para a fase F é estreita: **condição de financiamento é um pacote**. Ela tem custo, dura um tempo e pede gente. Quem aceita a verba com a condição e não a põe no calendário aceitou um trabalho que o plano não mostra.

## Planos de tecnologia que ninguém segue
Desde os anos 1980, a pesquisa pergunta por que planos de sistemas ficam na gaveta. Albert Lederer e Vijay Sethi ouviram 80 organizações. Os dois problemas considerados mais graves foram conseguir o compromisso da alta direção para executar o plano e ter de fazer muita análise adicional antes de começar. A conclusão deles é dura com o próprio gênero: os métodos podem produzir planos satisfatórios em organizações que não têm como segui-los [@lederer1988].

O que ajuda? Petter Gottschalk recebeu 471 respostas de organizações norueguesas, das quais 40% tinham estratégia formal de tecnologia, e testou dez características do documento. Duas se ligaram à execução: **dizer quem responde por ela** e **dizer como as pessoas usuárias participam** [@gottschalk1999]. Recursos descritos, tecnologia detalhada e clareza do texto não apareceram como significativos.

Edward Hartono e colegas, com 105 pessoas experientes em planejamento, encontraram algo parecido. Planejar a execução durante o plano anuncia a execução. E mais análise das necessidades da organização pode **atrapalhar** [@hartono2003].

São questionários, com a memória e a opinião de quem respondeu, em três décadas diferentes da nossa. Lemos os resumos. Não provam causa. Mas dão uma ordem de prioridade para a próxima versão do seu documento: nomes antes de páginas.

O Tribunal de Contas da União fez a pergunta brasileira em 2025. Examinou os planos diretores de tecnologia de sete órgãos. Encontrou necessidades mal definidas e mal priorizadas, planos de orçamento e de pessoas genéricos, compras pouco ligadas ao plano e comitês que não acompanhavam resultados intermediários [@tcu2025]. É a folha de nove linhas, em negativo.

Sete meses depois, outra auditoria do Tribunal olhou 110 universidades, institutos e centros federais de ensino. Achou 225 centros de dados próprios, compras separadas para os mesmos produtos e **falta de informação confiável sobre o que se gasta com tecnologia** [@tcu2026b]. O último achado vem antes de todos os outros. Quem não sabe quanto gasta para manter não consegue preencher a terceira linha da folha, e pede investimento no escuro.

## Um fundo criado para financiar a modernização
Os Estados Unidos criaram em 2017 um fundo para trocar sistemas antigos do governo. O desenho parece feito para esta aula. O dinheiro sai em parcelas, condicionadas a marcos escritos no acordo [@gao2019, p. 12]. O órgão devolve ao fundo o que recebeu, e pode usar a economia obtida para isso [@gao2019]. É a terceira forma da nossa tabela, com regras de verdade.

A auditoria de julho de 2026 permite olhar o resultado depois de oito anos. O fundo investiu 1,03 bilhão de dólares em 68 projetos. Vinte e quatro esperavam economizar, ao todo, 1,06 bilhão. Até junho de 2025, a economia realizada era de 13,5 milhões, **pouco mais de 1%** [@gao2026].

Antes de concluir que fracassou, leia o calendário. Os projetos que somam 98% da economia prometida só a esperavam a partir de 2027 [@gao2026]. O número é pequeno **e** esperado. O que preocupa é outra linha. Dos seis projetos já terminados que prometiam economia, dois ficaram perto da meta e quatro não. As razões citadas incluem funções retiradas do escopo e uma migração mais cara do que o previsto [@gao2026]. Seis é uma amostra minúscula, e é a que existe.

E 37 projetos não prometiam economia alguma. Foram aprovados por outros motivos, como reduzir risco de segurança [@gao2026]. Um plano honesto pode ter pacotes assim. O erro é inventar uma economia para eles porque a planilha tem uma coluna.

## O envelope de vários anos também falha
Seria cômodo concluir que o orçamento anual é o vilão e o plurianual, a solução. A evidência é menos dócil.

**A favor.** Jeffrey Liebman e Neale Mahoney mostraram que o governo dos Estados Unidos gasta na última semana do ano quase cinco vezes a média das outras, e que projetos de tecnologia iniciados nela recebem notas piores. O único departamento com licença para guardar a sobra de tecnologia não mostrou essa queda, embora com poucos projetos [@liebman2013, p. 1 a 4]. O caso está em [aula:orcaproduto] e [aula:capex].

**Contra.** Salvatore Schiavo-Campo avaliou a moda dos quadros de despesa de médio prazo em países em desenvolvimento e escolheu um título com a imagem das aldeias de fachada. Na maior parte dos casos, escreveu, produziram estruturas vistosas e caras sem melhorar o orçamento. Houve ganhos, como olhar além da urgência. Pesaram mais a falta de apropriação local e o esforço cobrado de equipes pequenas. A recomendação dele é começar pela versão modesta, que só projeta despesas [@schiavocampo2009].

As duas coisas cabem na mesma frase. O prazo mais longo ajuda onde **já existe** alguém que confere, prioriza e termina. Onde não existe, ele aumenta o tamanho do que não se confere. Um programa de cinco anos com revisão anual séria é melhor do que cinco anos de silêncio aprovados de uma vez.

## O dinheiro que ninguém sabe quando vem
O reator de pesquisa em construção em Iperó, em São Paulo, deve custar cerca de 3 bilhões de reais e servirá para produzir material usado em exames e tratamentos. A auditoria de 2026 apontou a insuficiência e a **falta de previsibilidade** dos recursos como o principal risco para a conclusão, com possível aumento de custo e atraso do benefício [@tcu2026, p. 91].

O caso mostra que imprevisibilidade é um custo separado do corte. Quem sabe em janeiro que terá 60% planeja 60%. Quem descobre em outubro pagou nove meses de equipe para um plano de 100%.

Em tecnologia, o efeito já foi colhido de quem executa. Na auditoria americana sobre entregas a cada seis meses, usada em [aula:fasee], os cinco departamentos citaram o mesmo obstáculo: verba insuficiente ou recebida mais tarde do que o necessário [@gao2014].

## Cinco modos de estragar um plano financiado
**A soma sem calendário.** "São 2.700, e temos 2.700." Foi o começo da Águas de Serra Clara. Conserto: uma coluna por ano, e a pergunta "o que se perde em dezembro?".

**O corte igual para todos.** Cortar 10% de cada pacote preserva a paz e atrasa os cinco. Conserto: a ordem de saída, combinada antes.

**A primeira parcela como isca.** Pede-se 400 para um programa de 2.700, com o total em um anexo. Conserto: o número grande na primeira linha, com a exposição máxima ao lado.

**O benefício sem sobrenome.** "Ganho de eficiência: 600." Conserto: a pessoa que responde por ele, e o que ela deixará de fazer ou de pagar.

**A verba que vira prova de virtude.** Gastar 100% até dezembro é comemorado, e a sobra é punida no ano seguinte. Conserto: elogiar em público a primeira área que devolver dinheiro cedo e não a cortar por isso.

## Quem paga a ordem escolhida
Pôr cedo o que rende mais tem um lado escuro. Na Águas de Serra Clara, a leitura no celular rende 300 por ano. Uma parte é o salário de quem fazia a leitura e a digitação. O atendimento no balcão, onde vão as pessoas que não usam aplicativo, rende 250, e um pedaço disso é estimativa de reclamação evitada, mais fácil de contestar em uma reunião apertada. Se a verba cair, qual dos dois sai?

A folha não decide isso, e não deveria. Ela obriga a escrever. Três linhas bastam para começar: quem recebe cada benefício, quem perde trabalho ou serviço com cada pacote e quem não foi ouvido. Um plano que rende mais tirando de quem reclama menos continua sendo uma escolha de alguém, com nome.

## Quando não fazer este plano
Se há um pacote só, com verba aprovada, combine data, responsável e volta. Se ninguém sabe ainda se a ideia funciona, um plano de cinco anos é ficção com colunas: peça dinheiro para aprender, pouco e com prazo, e use [aula:opcoes]. E se a obrigação é legal e tem data, a ordem está dada; o trabalho é achar o que mais atrasar.

# agora
## O plano da Águas de Serra Clara em uma página
Empresa fictícia, números inventados, em milhares de reais.

| Linha | Conteúdo |
|---|---|
| Pedido | 2.700 em cinco anos, com teto de 900 por ano. Exposição máxima: 1.570, no quarto ano, já com operação e convivência |
| Primeira aprovação | Anos 1 e 2, pacotes A, B e D: 1.300. Fecha em lugar onde se pode ficar |
| Segunda aprovação | Anos 3 e 4 juntos, cobrança nova: 1.200. Meia cobrança não serve a ninguém |
| Terceira aprovação | Ano 5, retirada: 200. Entra na ata hoje, para não sumir |
| Benefício | 650 por ano a partir do terceiro; 1.250 a partir do quinto; 1.330 a partir do sexto |
| Quem responde | B: Ivo e a chefia de campo. C: Moacir. D: Rosa. E: Ivo |
| Operação e convivência | 200 por ano quando tudo estiver pronto; 120 a mais nos anos 3 a 5, com o antigo ao lado. Contrato de suporte com cláusula de um ano a mais |
| Reserva | 600, liberada por Célia, só para a cobrança |
| Ordem de saída | Corte de até 300 no ano 3 ou 4: nada sai. Acima disso, a cobrança espera um ano inteiro. D não sai para salvar B |
| O que não sabemos | Quanto do benefício de D aparece; quantas ligações têm cadastro errado |

A linha "ordem de saída" foi a que mais demorou. A frase sobre D custou uma tarde, e ninguém precisará discuti-la em uma semana de corte.

## Uma tarde para montar o seu
1. **20 min.** Escrevam os pacotes com custo, duração e espera. Sem calendário ainda.
2. **20 min.** Perguntem a finanças: o que acontece com a sobra em dezembro? Quem decide a verba do ano seguinte, e em que mês?
3. **30 min.** Ponham os pacotes nas caixas de cada ano. Marquem de vermelho cada ano que termina com meia entrega.
4. **20 min.** Somem gasto e benefício por ano e circulem o ponto mais fundo.
5. **30 min.** Simulem três cortes: 10%, 30% e 50%, um ano de cada vez. Anotem o **pacote** que sai do lugar.
6. **20 min.** Escrevam nomes: benefício, reserva, ordem de saída.
7. **10 min.** Leiam em voz alta a primeira linha do pedido. O número grande está nela?

Chamem alguém que vai operar o novo. É a pessoa que conhece a linha 3.

## Dois minutos em pé
Célia vai ao conselho da autarquia. É assim que ela abre:

"Peço 2.700 em cinco anos, com até 900 por ano. O pior momento é o quarto ano: teremos posto 1.570 a mais do que recebemos. Vai piorar antes de melhorar, e por isso aviso agora. Hoje peço a aprovação de 1.300, para três pacotes. Se pararmos depois deles, ficamos com cadastro certo, leitura com foto e atendimento melhor, e o sistema de cobrança continua velho.

"Volto em dois anos para pedir a cobrança nova, inteira, porque metade dela não serve a ninguém. Se houver corte, já combinamos entre nós o que espera. O que não sabemos é quanto do ganho no atendimento vai aparecer. Rosa mede a partir de março e traz o número, bom ou ruim."

Repare no que ela faz. O número grande vem primeiro. A dívida aparece sem que ninguém pergunte. A dúvida tem dona e data. E o conselho recebe uma decisão que cabe a ele, sem ser empurrado para as outras.

## Cinco perguntas para o plano que outra pessoa trouxe
- Em que ano o saldo acumulado é mais fundo, e quem aceitou esse número?
- Se o programa parar no fim deste ano, o que está em uso?
- Quanto os projetos em andamento precisam receber no próximo ano, dividido pelo que costumamos liberar?
- Quem paga a operação depois que o projeto acabar?
- O que sai primeiro?

## Exercícios
::: exercicio 1. O total que cabia
X custa 300 e dura um ano. Y espera por X, custa 700 e dura dois anos, 350 em cada. A diretoria oferece 500 por ano por dois anos, porque a soma é 1.000. Quando Y termina? Que teto anual menor daria o mesmo calendário?
:::

::: solucao
Ano 1: X, 300, e 200 expiram. Anos 2 e 3: Y, 350 em cada. Y termina no **terceiro** ano, fora dos dois oferecidos. Com teto de 350, o calendário é idêntico. A diretoria pode dar menos por ano e mais um ano. Pedir 500 por dois anos era pedir mais e receber menos.
:::

::: exercicio 2. O fator da sua carteira
Três projetos precisam de 12, 8 e 10 milhões para terminar. A empresa libera 15 por ano. As três datas prometidas são para daqui a um ano. Calcule o fator e proponha uma ordem.
:::

::: solucao
O fator é $30/15 = 2$. Repartindo em partes proporcionais, os três terminam em dois anos. Um de cada vez, do menor para o maior: 8 em $0{,}53$ ano, 10 em $1{,}2$ e 12 em $2$. Dois ganham, e nenhum perde.

Fazer o menor antes minimiza a soma das esperas quando os três valem o mesmo. Se o de 12 rende muito mais, a ordem muda: é a conta de [aula:wsjf]. Falta conferir se 15 milhões cabem em um projeto só em um ano. Muitas vezes, não cabem.
:::

::: exercicio 3. Grande ou em partes
Horizonte de cinco anos. **Inteiro:** 100 no ano 1 e 100 no ano 2; fica pronto no fim do segundo e rende 150 por ano. **Em partes:** 100 no ano 1, que rende 60 por ano a partir do segundo; 100 no ano 2, que rende mais 60 por ano a partir do terceiro. A chance de renovar no fim do primeiro ano é $p$. Quando o inteiro ganha?
:::

::: solucao
Inteiro: $-100 + p\,(3 \times 150 - 100) = -100 + 350p$. Em partes: $(4 \times 60 - 100) + p\,(3 \times 60 - 100) = 140 + 80p$. O inteiro ganha quando $270p > 240$, ou seja, $p > 0{,}89$.

Com certeza absoluta, o inteiro rende 250 contra 220. É preciso confiar bastante na renovação para que essa vantagem de 30 compense o risco de ficar com nada.
:::

::: exercicio 4. Demonstração
Dois planos têm a mesma soma de $d_t = R_t - g_t$ no horizonte $H$. As somas parciais do primeiro, ano a ano, nunca são menores que as do segundo. Prove que $V_1(p) \ge V_2(p)$ para todo $p$ entre 0 e 1.
:::

::: solucao
Seja $S_t$ a diferença entre as somas parciais até o ano $t$, primeiro menos segundo. Então $S_t \ge 0$ e $S_H = 0$. A diferença do ano $t$ é $S_t - S_{t-1}$, com $S_0 = 0$. Logo

$$ V_1 - V_2 = \sum_{t=1}^{H} p^{\,t-1}(S_t - S_{t-1}) = \sum_{t=1}^{H-1} S_t\,(p^{\,t-1} - p^{\,t}) + S_H\,p^{\,H-1} $$

Cada termo da soma tem $S_t \ge 0$ e $p^{\,t-1} \ge p^{\,t}$. O último é zero. A diferença não é negativa.

Leitura: entre dois planos com o mesmo total, o que está na frente em todos os anos ganha **qualquer que seja** a chance de renovação. Ninguém precisa estimar $p$. Quando as curvas se cruzam, a estimativa volta a importar.
:::

::: exercicio 5. A reserva de um e a de dez
Um programa tem 30% de chance de um atraso que custa 600. Quanto reservar? E se houver dez programas iguais e independentes?
:::

::: solucao
Um só: ou nada, ou 600. Reservar 180 não resolve nenhum dos dois futuros. Reserve 600, ou escreva o que sai se o atraso vier.

Dez: a média é $10 \times 180 = 1.800$. A chance de mais de cinco atrasos em dez é de 4,7%. Uma reserva comum de 3.000 cobre os outros 95%, ou seja, 300 por programa, metade do que cada um precisaria sozinho. A economia vem de juntar, e depende da independência. Se os dez usam o mesmo fornecedor, eles atrasam juntos, e a conta volta para a de um só.
:::

::: exercicio 6. O programa que atravessa a virada
Uma secretaria municipal quer começar em outubro um programa de tecnologia de três anos. Tem verba no ano corrente para o primeiro pacote. O mandato termina em dezembro do ano seguinte. Que perguntas você leva à contabilidade e à área jurídica antes de qualquer data?
:::

::: solucao
O programa está no plano plurianual, ou é preciso lei que o inclua? O pacote está no orçamento deste ano com valor suficiente? Dá para empenhar antes de 31 de dezembro, com contrato assinado, ou a verba acaba ali? Quanto será pago nos últimos oito meses do mandato, e haverá dinheiro em caixa para as parcelas que ficarem? O contrato de vários anos prevê o que acontece sem crédito?

E uma pergunta de arquitetura: qual é o menor pacote que serve a alguém até a virada do mandato? Ele precisa valer a pena para quem chegar. A resposta que propõe assinar tudo depressa "para garantir" cria a obra que a próxima gestão vai herdar.
:::

::: exercicio 7. O aperto mudou de lugar
Uma cooperativa pede mais 200 mil por ano para acelerar três pacotes de dados. Hoje ela gasta 70% da verba. Os três pacotes dependem da mesma analista, Joana, que passa metade do tempo respondendo a chamados do sistema antigo. O que você recomenda?
:::

::: solucao
A verba não aperta: sobram 30%. Mais 200 mil aumentariam a sobra. O aperto é o tempo de Joana, e metade dele vai para o sistema que o programa quer retirar.

Uma resposta boa muda a ordem: primeiro, o menor pacote que elimine a maior fonte de chamados. Outra usa a sobra para que mais alguém aprenda o sistema antigo com ela, sabendo que os primeiros meses serão mais lentos. As duas reconhecem que o plano depende de uma pessoa, e que isso é um risco para ela também: ninguém deveria precisar adiar férias por causa de um calendário. A resposta fraca aprova a verba e escreve "contratar" na linha de pessoas.
:::

## Uma questão de qualificação: o hospital universitário
**O caso, fictício.** O Hospital do Vale do Tucum é público e atende 400 mil pessoas. O programa tem cinco pacotes, em milhões de reais: prontuário único (P, 8, dois anos), agenda (G, 3, um ano, espera a primeira metade de P), laboratório ligado (L, 4, um ano, espera P), farmácia (F, 5, um ano, espera P) e retirada de quatro sistemas (T, 2, um ano, espera todos). O orçamento foi de 6 por ano nos últimos três anos, e o executado foi 4,5, 5,8 e 3,9.

**Os dados não combinam.** A direção apresenta "22 milhões em quatro anos, cabe com folga nos 24". A farmácia diz que o sistema dela perde o suporte em 18 meses. O fornecedor do prontuário oferece 15% de desconto por contrato de cinco anos assinado em dezembro. A contabilidade avisa que a verba do ano três depende de um fundo que ainda não foi renovado. O laboratório foi reformado e já comprou os aparelhos.

**O pedido.** Em até três páginas: o calendário, a exposição, as aprovações que você pede agora, a ordem de saída e o que **não** sabe.

::: solucao
Há mais de uma resposta que se defende.

**A conta que ninguém fez.** O histórico é de $4{,}5 + 5{,}8 + 3{,}9 = 14{,}2$ em três anos, 4,7 por ano, e não 6. Com 4,7, o programa pede cinco anos cheios. "Cabe com folga" é falso antes de qualquer ordem.

**Uma resposta.** P nos anos 1 e 2, aprovado inteiro, com G no segundo, somando 7 naquele ano, acima do histórico: ou G escorrega, ou se pede esse ano por escrito. F vem antes de L, por causa do suporte. O fim do suporte chega antes de P terminar, então o plano precisa de uma prorrogação ou de uma travessia para a farmácia, com preço.

**Outra.** Separar F do prontuário, com um pacote pequeno que ligue os dois sistemas por um tempo, e tratá-la primeiro. Ganha-se segurança e paga-se por uma peça provisória.

**O desconto.** 15% de 8 são 1,2 milhão. O contrato de cinco anos aposta que o hospital ficará com aquele fornecedor em uma casa que não sabe se terá o ano três. A resposta boa pergunta o custo de sair, e procura o desconto por dois anos.

**Correção, em sete pontos.** Usa o executado, e não o orçado. Mostra o ano mais fundo. Aprova P inteiro. Dá um destino à farmácia nos 18 meses. Trata a verba do ano três como incerta, com ordem de saída. Não deixa T sem data. Diz quem atende os pacientes se dois sistemas pararem na mesma semana. Falha grave: aceitar os 24 e distribuir os pacotes por igual.
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** Em órgãos federais, o fator de portfólio dos contratos de tecnologia se relaciona com o atraso?

**Método.** Escolha de 10 a 15 órgãos com dados abertos de contratos. Para cada um, some o valor que os contratos vigentes pedem no ano e divida pela média liquidada nos três anos anteriores. Compare com o atraso mediano, medido por aditivos de prazo.

**Dado.** Portais públicos de contratos e de execução orçamentária.

**Ameaças à validade.** Aditivo de prazo pode ser mudança de escopo. Contrato de serviço contínuo não "termina" e precisa ficar fora. Órgãos com fator alto podem ter obras mais difíceis. Com 15 casos, o estudo descreve e sugere; não prova. Publique a planilha: o fator por órgão já seria uma contribuição.

# lembrar
## O que está firme e o que é aposta
**Demonstrado.** Com uma verba só, terminar um projeto de cada vez nunca deixa algum mais tarde do que repartir. Entre dois planos de mesmo total, o que está na frente em todos os anos vale mais para qualquer chance de renovação. São provas, dentro das suas hipóteses.

**Medido.** Projetos públicos pequenos são abandonados em proporção alta em Gana e no Brasil [@williams2017; @ferreira2020]. A carteira de rodovias federais pedia 3,6 vezes o dinheiro disponível [@tcu2026, p. 74]. Verba que expira concentra gasto na última semana e piora os projetos de tecnologia iniciados nela, no governo dos Estados Unidos [@liebman2013, p. 1 a 4].

De seis projetos de modernização terminados que prometiam economia ao fundo americano, quatro não chegaram a ela [@gao2026].

**Opinião colhida com método.** Nome de quem responde e participação de quem usa andam junto com a execução do plano [@gottschalk1999].

**Aposta razoável.** Que essas lições de estradas, escolas e governos valem para programas de arquitetura em empresas. O mecanismo é o mesmo: dinheiro curto, decisão anual e pessoas que mudam. Não encontramos nesta busca um estudo que siga planos de migração de arquitetura do papel ao fim e meça o que os financiou.

## O que ainda se discute
**Aprovar inteiro ou aprovar por prova?** O argumento da auditoria a favor do financiamento completo é a transparência [@gao2001, p. 3]. O argumento da engenharia a favor de parcelas é o aprendizado. Os dois concordam em um ponto que a disputa esconde: a parcela precisa ser uma **etapa que sirva sozinha**. O conflito real aparece quando a primeira etapa útil é cara. Como dividir honestamente uma fundação que ninguém percebe?

**Mais análise ajuda?** Hartono e colegas sugerem que analisar demais as necessidades pode dificultar a execução [@hartono2003]. O Tribunal de Contas encontrou planos com necessidades mal definidas [@tcu2025]. As duas coisas podem ser verdade: falta análise sobre o que decide, e sobra sobre o que enfeita. Um estudo que contasse quantas páginas do plano foram abertas depois da aprovação ajudaria.

**O prazo longo protege ou acomoda?** O envelope protege o trabalho de cortes sem sentido. Também protege programas que deveriam acabar. Falta saber que tipo de revisão anual separa uma coisa da outra. Uma pesquisa compararia programas com o mesmo prazo e revisões diferentes, e mediria quantos foram encerrados por decisão, e não por falta de dinheiro.

## O que faria esta aula mudar de conselho
- Um estudo mostrando que programas com ordem de saída escrita são cortados mais do que os que a escondem, sem ganho para quem é atendido.
- Evidência de que fazer a parte difícil antes aumenta tanto a chance de renovação que compensa render tarde.
- Mudança nas regras de orçamento. As citadas aqui foram lidas em dezembro de 2026; confira a redação do dia.

## Se você guardar cinco frases
1. A soma não é o plano. O plano é a coluna de cada ano.
2. Termine antes de começar, e peça a conta a quem quer começar.
3. Aprove etapas que servem sozinhas; nunca meia etapa.
4. O corte se mede pelo pacote que ele tira do lugar.
5. Escreva hoje, com calma, o que sai primeiro.
