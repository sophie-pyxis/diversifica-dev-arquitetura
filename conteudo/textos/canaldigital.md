# ideia
## Cada medida responde a uma pergunta que as outras não ouvem
A primeira passada juntou conclusão, etapa, erro, tempo e satisfação. A lista parece uma coleção de indicadores bons, dos quais se escolhe o preferido. Ela é outra coisa: um conjunto de perguntas diferentes, feitas a pessoas diferentes, em momentos diferentes.

| Medida | A pergunta | Sobre quem ela fala | Sobre quem ela se cala |
|---|---|---|---|
| Conclusão | Chegou ao fim que nós definimos? | Quem começou | Quem nem começou, e o que veio depois |
| Etapa | Onde parou? | Quem desistiu | Por que parou |
| Erro | O que deu errado no caminho? | Quem o sistema viu falhar | Quem errou sem o sistema perceber |
| Tempo | Quanto durou? | Em geral, só quem terminou | Quem lutou e saiu |
| Satisfação | Como a pessoa avalia? | Quem respondeu | Quem não respondeu |

A última coluna é a razão de combinar. Uma medida entra no painel pelo que ela enxerga e pelo silêncio de outra que ela cobre.

::: definicao Jornada digital medida, nesta aula
Uma sequência de passos com um **início** e um **fim** escritos, contada por **pessoa**, em que cada passo registra quem chegou, quem seguiu e quando. O fim do sistema (a tela de sucesso) e o fim da pessoa (o cartão em casa, funcionando) são dois registros separados.
:::

A definição é da aula. A parte mais discutida em reunião costuma ser a segunda metade: onde termina? O manual de serviços do governo britânico considera concluída a transação quando a pessoa termina a tarefa que o serviço oferece, mesmo que o pedido seja negado depois [@govukconclusao]. Faz sentido para o time do serviço: uma resposta "não" também é resposta. Para quem pediu o cartão, a história continua. As duas contagens são boas, desde que ninguém troque uma pela outra no meio da apresentação.

O que acontece quando o canal inteiro falha, ou quando a proteção contra fraude segura quem é honesto, está em [aula:bancocanais]. Aqui a pergunta é menor e mais fina: como medir **uma** jornada sem se enganar.

## Eficácia, eficiência e satisfação andam juntas?
A pesquisa sobre facilidade de uso trabalha há décadas com três dimensões: a pessoa consegue (eficácia), com quanto esforço (eficiência), e como avalia a experiência (satisfação). A ideia tentadora é que as três sejam caras da mesma moeda. Se fossem, bastaria medir a mais barata.

Erik Frøkjær, Morten Hertzum e Kasper Hornbæk testaram a hipótese em 2000 com dados de 87 estudantes e 20 tarefas de busca de informação. A correlação entre o tempo e a nota da solução foi de −0,156: saber o tempo explicava uns 2% da variação da nota [@frokjaer2000, p. 348]. A satisfação surpreendeu também. As pessoas não preferiram o modo de busca em que se saíram melhor; preferiram o que deixava todas as opções à mão [@frokjaer2000, p. 347]. Os autores concluíram que as três dimensões devem ser tratadas como independentes, a menos que haja estudo do próprio domínio dizendo o contrário [@frokjaer2000, p. 345].

Hornbæk e Effie Law ampliaram a pergunta em 2007, com dados de 73 estudos. As correlações foram baixas: 0,25 entre eficácia e eficiência, 0,20 entre eficiência e satisfação, 0,16 entre eficácia e satisfação [@hornbaek2007, p. 617]. É o resultado citado na primeira passada. O mesmo trabalho deixa dois avisos para quem escreve pesquisa. Questionários padronizados pareceram mais confiáveis que os feitos em casa. E a percepção das pessoas sobre um fenômeno, em geral, não acompanhava a medida objetiva dele [@hornbaek2007, p. 617]. "Achei rápido" e "foi rápido" são dois dados diferentes.

Jeff Sauro e James Lewis discordaram em 2009. Eles reuniram 97 conjuntos de dados de 90 testes feitos em empresas, com mais de 2 mil pessoas. Quando a satisfação era perguntada **logo depois de cada tarefa**, as correlações entre as medidas subiam para a faixa de 0,44 a 0,60. Quando era perguntada só no fim do teste, caíam para a faixa de 0,16 a 0,24 [@sauro2009, p. 1609].

Quem tem razão? Os dois grupos mediram coisas diferentes, e o próprio artigo de 2009 mostra o mecanismo. Os mesmos dados dão correlação média de 0,42 quando cada observação é um ponto, e de 0,67 quando cada ponto é a média de uma tarefa [@sauro2009, p. 1614]. A média apaga as diferenças entre pessoas, e o que sobra é a diferença entre tarefas: tarefa difícil demora mais, falha mais e irrita mais.

Traduza para o painel. No gráfico **por tela**, conclusão, tempo e nota vão parecer dizer a mesma coisa. Na vida **de uma pessoa**, uma não prevê bem a outra. Quem decide que tela consertar pode usar qualquer uma como pista. Quem quer saber se Fábio ficou bem precisa perguntar a Fábio.

::: limite Correlação baixa não prova independência
Uma correlação de 0,2 pode nascer de medidas ruidosas, de tarefas parecidas demais ou de uma relação que não é uma reta. Os estudos são de testes de uso e experimentos, em grande parte sem dinheiro em jogo. A transposição para um aplicativo de banco é inferência desta aula. O que a pesquisa autoriza dizer é mais modesto: não suponha que uma medida substitui a outra sem verificar nos seus dados.
:::

## O funil é uma ferramenta de contagem que virou teoria
O funil do cartão conta pessoas por etapa. Ele traz, escondidas, três afirmações sobre o comportamento humano:

1. As pessoas avançam **em uma ordem**.
2. Quem sai **não volta**.
3. Quem sai **perdeu interesse** ou encontrou um obstáculo.

Na contratação de um cartão, as três falham todos os dias. A pessoa abre a oferta no ônibus, para na foto do documento porque ele ficou em casa, e continua à noite. O funil do dia registra uma desistência às 8h e um início às 21h. Outra pessoa abre duas vezes, e o funil por sessão a conta como duas. Uma terceira parou porque comparou a taxa com a do concorrente e decidiu bem.

A terceira afirmação é a mais cara. Uma parte das saídas é um **sucesso da pessoa**: ela leu, entendeu e não quis. Um funil que trata toda saída como vazamento empurra a equipe a fechar a porta por dentro. A parte sobre o que dá errado volta a isso com um experimento.

A primeira afirmação tem uma história longa fora dos aplicativos. A publicidade trabalhou por muito tempo com modelos em que a pessoa sobe degraus até comprar. Demetrios Vakratsas e Tim Ambler revisaram mais de 250 artigos e livros sobre como a publicidade age e encontraram pouco apoio para uma hierarquia de efeitos no sentido de **sequência no tempo** [@vakratsas1999]. A revisão fala de anúncios, e não de telas. A lição que esta aula tira é de cautela: uma ordem desenhada por quem vende não vira, por isso, a ordem de quem compra. No funil do cartão, a ordem existe porque o sistema obriga. Ela descreve o formulário, e não a decisão.

## Uma contagem com quatro escolhas escondidas
"Conclusão de 58%" depende de quatro escolhas que precisam estar escritas ao lado do número.

1. **A unidade.** Pessoa, sessão ou tentativa. A primeira passada escolheu pessoa.
2. **O começo.** Abrir a oferta ou tocar em "quero pedir"? A mesma jornada passa de 58% para 68,2% (11.600 em 17.000) se o começo for o envio do documento.
3. **A janela.** Quanto tempo a pessoa tem para terminar? Até o fim do dia, sete dias, trinta?
4. **Quem não pode terminar.** Quem não tem idade, já tem o cartão ou foi recusado pela regra de crédito continua no denominador?

Nenhuma escolha é a certa em todos os casos. A falha é mudar uma delas entre dois meses e comemorar a diferença. O manual britânico pede que se excluam os testes internos e os robôs, que se casem o início e o fim de quem salva para continuar depois, e que se conte também quem terminou com ajuda de outra pessoa [@govukconclusao]. A última regra é rara em bancos. Muita gente termina com o neto ao lado, e o registro mostra um cliente autônomo.

```svg alt="Tabela de cinco medidas por quatro momentos: conclusão, tempo e satisfação veem a tela final; etapa vê o caminho e a tela final; erro vê o caminho; nenhuma vê antes de começar nem depois da entrega" legenda="Círculo cheio: a medida enxerga aquele momento, no uso mais comum. As colunas marcadas pedem medidas novas: quem nem começou e o que aconteceu com o cartão."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="148" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">antes</text><text x="216" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">caminho</text><text x="284" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">tela final</text><text x="352" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">depois</text><text x="12" y="65" font-size="15" text-anchor="start" fill="#e6edf3">Conclusão</text><circle cx="148" cy="60" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><circle cx="216" cy="60" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><circle cx="284" cy="60" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="352" cy="60" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><text x="12" y="103" font-size="15" text-anchor="start" fill="#e6edf3">Etapa</text><circle cx="148" cy="98" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><circle cx="216" cy="98" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="284" cy="98" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="352" cy="98" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><text x="12" y="141" font-size="15" text-anchor="start" fill="#e6edf3">Erro</text><circle cx="148" cy="136" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><circle cx="216" cy="136" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="284" cy="136" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><circle cx="352" cy="136" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><text x="12" y="179" font-size="15" text-anchor="start" fill="#e6edf3">Tempo</text><circle cx="148" cy="174" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><circle cx="216" cy="174" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><circle cx="284" cy="174" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="352" cy="174" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><text x="12" y="217" font-size="15" text-anchor="start" fill="#e6edf3">Satisfação</text><circle cx="148" cy="212" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><circle cx="216" cy="212" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><circle cx="284" cy="212" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="352" cy="212" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><rect x="116" y="38" width="64" height="196" rx="10" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><rect x="320" y="38" width="64" height="196" rx="10" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="262" font-size="15" text-anchor="middle" fill="#fb8b8b">nas duas colunas vermelhas, ninguém olha</text></svg>
```

## O objetivo vem antes da lista
Se nenhuma medida serve sozinha, a saída parece ser medir tudo. O painel com quarenta números nasce assim. Kerry Rodden, Hilary Hutchinson e Xin Fu, do Google, publicaram em 2010 uma alternativa usada em mais de vinte produtos e projetos da empresa. Eles agruparam as medidas em cinco famílias: satisfação, envolvimento, adoção, retenção e sucesso na tarefa [@rodden2010, p. 2, 4]. As iniciais em inglês formam HEART, e a sigla ficou famosa. A parte mais útil é a outra, menos citada: três perguntas feitas em ordem [@rodden2010, p. 3-4].

1. **Objetivo.** O que a pessoa precisa conseguir?
2. **Sinal.** Que comportamento mostraria que ela conseguiu, ou que não conseguiu?
3. **Medida.** Como esse sinal vira um número que se acompanha no tempo?

Aplicado ao cartão do Banco Alameda, o exercício fica assim:

| Objetivo | Sinal | Medida |
|---|---|---|
| Decidir sabendo quanto custa | Acerta o valor da primeira fatura quando perguntada | Parte dos aceites que acerta, em amostra |
| Pedir sem ajuda, se quiser | Termina sem ligar nem ir à agência | Conclusão sem contato em 24 horas |
| Ter um cartão que funciona | Desbloqueia e compra | Cartões em uso em 30 dias, por pessoas que abriram |
| Poder desistir | Sai sem telefonar | Minutos entre pedir e confirmar o cancelamento |

Nenhuma linha da primeira coluna apareceria se a equipe começasse pelo que a ferramenta de análise já mostra. As autorias também avisam que um número comum pode ter leitura dupla: mais páginas vistas em uma função podem vir de interesse ou de gente perdida, clicando para sair [@rodden2010, p. 2].

O texto pede leitura crítica. Quem o escreveu trabalhava na empresa que criou o método, os exemplos são de produtos com milhões de usuários, e não há comparação com equipes que mediram de outro jeito. "Envolvimento" faz sentido para uma rede de fotos. Em um banco, a pessoa que resolve tudo em um acesso por mês pode ser a mais bem atendida. A tabela acima é da aula. Como ligar esses números ao resultado da empresa está em [aula:arvore], e como escolher um bom indicador, em [aula:bomkpi].

# imagine
## A trilha mostra a perda e esconde quem desenhou o caminho
**Onde acerta.** O total de quem chega à água não diz onde o grupo parou. É preciso contar em cada travessia, e dividir pelos que chegaram a ela.

**Onde engana.** Na trilha, chegar é sempre bom. No contrato de um cartão, parte de quem chega não devia ter chegado: aceitou sem entender, ou com um botão que dizia "continuar" quando queria dizer "assinar". Mais gente na cachoeira pode ser uma notícia ruim.

**O que esconde.**

- **Quem não foi à trilha.** O guarda conta a partir do estacionamento. A pessoa que usa cadeira de rodas viu a foto da ponte e ficou em casa. Ela não aparece como desistência em lugar nenhum.
- **Quem foi carregado.** Algumas pessoas atravessam no ombro de um amigo. A contagem as registra como caminhantes.
- **O tempo.** Às 15h, muitos ainda estão no meio do caminho. Contar agora e chamar de desistência é erro do relógio.
- **O dono da trilha.** Se ele ganha por pessoa que chega à água, vai cuidar das pontes. Pode também esconder a placa que avisa da correnteza.

# preveja
## A maior etapa atrai o olho, e a menor taxa manda no resultado
Diante da folha, muita gente aponta a primeira passagem, porque 3.000 é o maior número. Outra parte aponta a terceira, porque 20% é a maior perda. Há uma pergunta melhor que as duas: **onde um ponto a mais rende mais no fim?**

A conclusão é um produto: $0{,}850 \times 0{,}853 \times 0{,}800 = 0{,}58$. A próxima parte prova que, em um produto, um mesmo ganho em pontos rende mais na etapa de **menor taxa**, esteja ela no começo ou no fim. Cinco pontos na terceira passagem trazem 725 cartões. Cinco pontos na primeira trazem 682. A diferença existe e é pequena.

Essa é a parte que contraria a intuição. A reunião discutiu com paixão qual etapa atacar, e as três valem quase o mesmo por ponto ganho. O que separa as opções é **quanto custa ganhar um ponto em cada uma**, e isso nenhum funil mostra. A conversa com Fábio, que revelou a taxa escondida na última tela, valeu mais que a divisão.

## Satisfação alta com pouca resposta engana quase todo mundo
Outra previsão que falha: "mil respostas é bastante, então o número é bom". A conta da margem na seção "Agora você" mede só o acaso do sorteio. Suponha que as mil respostas vieram de 12.500 convites. Oito em cada cem responderam.

O que o NPS de **todos** poderia ser? Os que responderam deram 32. Se todos os outros fossem detratores, o total seria $0{,}08 \times 32 - 92 = -89$. Se todos fossem promotores, seria $0{,}08 \times 32 + 92 = 95$. Sem supor nada sobre quem calou, a pesquisa quase não restringe a resposta. A margem de 4,9 pontos continua correta e responde a uma pergunta menor: quanto o número oscilaria **entre pessoas do tipo que responde**.

Os extremos são improváveis. O exercício serve para mostrar onde está a incerteza grande: no silêncio, e não no sorteio. Dobrar o número de convites reduz a margem e não toca no silêncio.

```svg alt="Régua de menos 100 a 100: a faixa possível para todos vai de menos 89 a 95; a margem do sorteio vai de 27 a 37" legenda="Compare as larguras. A faixa verde encolhe com mais respostas. A vermelha só encolhe quando alguém procura quem não respondeu."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">onde pode estar o NPS de todos</text><rect x="49" y="56" width="313" height="34" rx="6" fill="#4a1f2b" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="78" font-size="15" text-anchor="middle" fill="#fb8b8b">92% não responderam</text><rect x="246" y="122" width="17" height="34" rx="3" fill="#1d5c48" stroke="#34d399" stroke-width="2"/><text x="235.9" y="144" font-size="15" text-anchor="end" fill="#34d399">margem do sorteio</text><path d="M22 178H378" stroke="#94a3b8" stroke-width="2"/><path d="M30 172v12" stroke="#94a3b8" stroke-width="2"/><text x="30.0" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">−100</text><path d="M115 172v12" stroke="#94a3b8" stroke-width="2"/><text x="115.0" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">−50</text><path d="M200 172v12" stroke="#94a3b8" stroke-width="2"/><text x="200.0" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><path d="M285 172v12" stroke="#94a3b8" stroke-width="2"/><text x="285.0" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">50</text><path d="M370 172v12" stroke="#94a3b8" stroke-width="2"/><text x="370.0" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text></svg>
```

Há o outro lado. Robert Groves, ao reunir estudos sobre recusa em pesquisas domiciliares, lembra que pouca resposta **pode** produzir viés e não precisa produzir: há casos em que a taxa de resposta e o viés não andam juntos [@groves2006]. Oito por cento não condena a pesquisa. Obriga a verificar. O teste mais barato é ligar para cinquenta pessoas que não responderam e fazer uma pergunta só.

O silêncio também entra pela metade, em uma pergunta pulada. Na dissertação de Fábio Depiné sobre o uso do banco pelo celular por pessoas idosas, 80 dos 201 participantes válidos de Brasília e 11 dos 100 de Taió, no interior catarinense, preferiram não dizer a renda e ficaram fora da análise por renda [@depine2021, p. 64, 76]. O autor avisa. Muitos painéis fazem o mesmo corte sem avisar.

## A memória guarda o pior momento e o final
Também se prevê que a nota refletirá a jornada inteira. Donald Redelmeier e Daniel Kahneman acompanharam pacientes em dois procedimentos médicos, 154 em um e 133 no outro, registrando a dor em tempo real. A lembrança da dor total se ligava ao pior momento e aos três minutos finais. A duração pesava pouco [@redelmeier1996].

Um contrato de cartão não é um exame. A transposição é uma hipótese desta aula, e uma hipótese útil: se a nota é pedida na tela verde de "Parabéns", ela pode medir em boa parte o alívio do fim. Doze telas de contrato podem sumir da nota e continuar expulsando gente. Peça a nota em dois momentos para parte das pessoas, logo depois da etapa difícil e uma semana após a entrega, e compare.

# rodar
## A conclusão é um produto, e isso decide onde mexer
Chame de $r_i$ a proporção que passa da etapa $i$ para a seguinte. A conclusão é

$$ C = r_1 \times r_2 \times \dots \times r_k $$

::: teorema O mesmo ganho em pontos rende mais na menor taxa
Se uma única etapa ganhar $\Delta$ pontos e as outras não mudarem, o aumento de $C$ é $C\,\Delta / r_i$. Logo, ele é maior na etapa com o menor $r_i$.
:::

::: demonstracao
Trocar $r_i$ por $r_i + \Delta$ multiplica o produto por $(r_i + \Delta)/r_i = 1 + \Delta/r_i$. O novo valor é $C + C\,\Delta/r_i$, e o aumento é $C\,\Delta/r_i$. Como $C$ e $\Delta$ são os mesmos para qualquer etapa, o aumento é maior quando $r_i$ é menor.
:::

A hipótese "as outras não mudarem" carrega muito peso. Quem é convencido a passar da primeira tela por um texto mais atraente costuma ser menos decidido e tende a sair depois. O cálculo da primeira passada já descontou parte disso ao supor que os 600 recuperados seguiriam na proporção dos outros. Eles podem seguir em proporção menor.

```python rodar
etapas = [20000, 17000, 14500, 11600]
nomes = ["documento", "selfie", "aceite"]
taxas = [b / a for a, b in zip(etapas, etapas[1:])]
hoje = etapas[-1] / etapas[0]
print(f"hoje: {hoje:.1%}")

for i, nome in enumerate(nomes):
    novas = list(taxas)
    novas[i] = novas[i] + 0.05
    final = 1.0
    for t in novas:
        final = final * t
    mais = round(etapas[0] * (final - hoje))
    print(f"{nome}: {taxas[i]:.1%} mais 5 pontos -> {final:.1%}, {mais} cartões")
```

Para repartir a perda total entre as etapas, use logaritmos, que transformam o produto em soma: $-\log C = \sum_i -\log r_i$. No caso, a primeira passagem responde por 30% da perda, a segunda por 29% e a terceira por 41%. Essa divisão soma 100% e não depende da ordem em que se apresenta, duas coisas que a conta em pessoas não garante.

```svg alt="Barra dividida em três: documento 30%, selfie 29% e aceite 41% da perda; abaixo, em pessoas, 3.000, 2.500 e 2.900" legenda="A barra usa logaritmos e soma 100%. A última passagem perde menos pessoas que a primeira e pesa mais, porque a taxa dela é a menor."
<svg viewBox="0 0 400 186" font-family="system-ui"><rect width="400" height="186" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">de onde vem a perda total</text><rect x="20" y="48" width="105" height="58" rx="6" fill="#1b3b63" stroke="#6aaeff" stroke-width="2.5"/><text x="73.0" y="72" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">30%</text><text x="73.0" y="95" font-size="15" text-anchor="middle" fill="#e6edf3">documento</text><rect x="128" y="48" width="101" height="58" rx="6" fill="#4b2e68" stroke="#c084fc" stroke-width="2.5"/><text x="179.2" y="72" font-size="18" text-anchor="middle" fill="#c084fc" font-weight="700">29%</text><text x="179.2" y="95" font-size="15" text-anchor="middle" fill="#e6edf3">selfie</text><rect x="232" y="48" width="145" height="58" rx="6" fill="#6b5410" stroke="#facc15" stroke-width="2.5"/><text x="305.2" y="72" font-size="18" text-anchor="middle" fill="#facc15" font-weight="700">41%</text><text x="305.2" y="95" font-size="15" text-anchor="middle" fill="#e6edf3">aceite</text><text x="20" y="140" font-size="15" text-anchor="start" fill="#a9b7c6">em pessoas:</text><text x="74" y="166" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">3.000</text><text x="180" y="166" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">2.500</text><text x="306" y="166" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">2.900</text></svg>
```

## Um total pode cair enquanto todos os grupos melhoram
No mês seguinte, o Banco Alameda faz uma campanha. Antes, metade de quem abria a oferta já era cliente e concluía em 70% dos casos; a outra metade vinha de anúncio e concluía em 46%. Total: 58%. Depois da campanha, os clientes concluem em 72% e quem vem de anúncio, em 48%. Os dois melhoraram. Só que agora 14.000 das 20.000 pessoas vêm de anúncio.

$$ \frac{6000 \times 0{,}72 + 14000 \times 0{,}48}{20000} = 55{,}2\% $$

O painel mostra queda de quase três pontos. A composição mudou, e não a jornada.

Dá para dizer quanto cada parte pesou. A melhora das duas taxas vale 2 pontos. A troca de público tirou 20 pontos de peso de um grupo que conclui em média 71% e os deu a outro que conclui em média 47%: $-0{,}20 \times 24 = -4{,}8$ pontos. A soma é $2 - 4{,}8 = -2{,}8$, exatamente a queda de 58,0% para 55,2%. Com essa frase, a reunião discute a campanha, e não a tela. A lição geral, com o nome de paradoxo de Simpson, está em [aula:lermetrica]. Para um canal, a regra prática é mostrar a conclusão **por origem** antes de discutir o total, e guardar a origem no momento da entrada, porque depois ninguém consegue reconstruir.

## Quem ainda está no caminho não desistiu
A contagem do mês tem uma borda. Quem abriu a oferta no dia 30 teve um dia para terminar; quem abriu no dia 1º teve trinta. Contar os dois no mesmo dia 31 trata pressa como desinteresse.

O problema é conhecido na publicidade digital. Abdollah Safari, Rachel Altman e Thomas Loughin, da Universidade Simon Fraser, estudaram quanto tempo passa entre o clique e a compra, que pode ir de instantes a meses. Ignorar o atraso faz **subestimar** a probabilidade de conversão [@safari2017, p. 1-2]. Os métodos para corrigir vêm da análise de sobrevivência, criada para estudos médicos em que muitos pacientes ainda estão vivos quando o estudo termina.

Para o dia a dia, uma tabela por semana de entrada resolve boa parte. Os números são inventados.

| Semana em que abriu | Pessoas | Até 1 dia | Até 7 dias | Até 14 dias |
|---|---|---|---|---|
| 1 | 5.000 | 46% | 55% | 58% |
| 2 | 5.000 | 47% | 56% | 59% |
| 3 | 5.000 | 44% | 52% | ainda não |
| 4 | 5.000 | 43% | ainda não | ainda não |

Leia **descendo pela coluna**, e nunca pela última célula preenchida de cada linha. O total bruto do mês, que mistura semanas maduras e verdes, sempre parece pior no fim. A coluna de um dia mostra a queda da semana 3 enquanto ainda dá para agir. Escreva na tabela a janela que vale para o painel oficial, por exemplo "concluiu em até 14 dias", e publique o mês com 14 dias de atraso.

## O tempo de quem terminou melhora quando os outros vão embora
O time troca a tela do documento. O tempo mediano cai de 6 para 4 minutos. Boa notícia? O programa compara as duas versões com doze pessoas inventadas em cada.

```python rodar
def resumo(nome, fim, saida):
    fim = sorted(fim)
    total = len(fim) + len(saida)
    meio = fim[len(fim) // 2]
    print(f"{nome}: mediana de quem terminou {meio} min")
    for limite in (5, 10, 20):
        ate = sum(t <= limite for t in fim)
        print(f"  até {limite} min: {ate / total:.0%} de todos")


antiga_fim = [3, 4, 4, 5, 6, 7, 8, 11, 14]
antiga_saida = [5, 9, 16]
nova_fim = [3, 4, 4, 5, 6]
nova_saida = [5, 6, 7, 8, 9, 9, 12]

resumo("tela antiga", antiga_fim, antiga_saida)
resumo("tela nova", nova_fim, nova_saida)
```

A mediana de quem terminou melhorou porque as pessoas lentas deixaram de terminar. Na tela antiga, 75% de todos concluíram em até 20 minutos. Na nova, 42%. Ninguém ficou mais rápido por causa disso: quem demorava saiu da conta.

A saída cabe em uma frase: **divida sempre por todos**. "Que parte das pessoas que começaram terminou em até 10 minutos?" Essa medida junta conclusão e tempo, não precisa de nenhuma suposição sobre quem saiu e não melhora quando alguém é expulso. A mediana e o percentil 90 da primeira passada continuam úteis para descrever a experiência de quem termina. Só não servem para comparar versões que mudam **quem** termina.

::: limite Por que não usar uma curva de sobrevivência comum
O método de Kaplan e Meier corrige quem ainda está em observação, supondo que essas pessoas são parecidas com as que continuam. Quem desistiu às 9 da manhã, irritado, não é parecido com quem segue tentando. Tratar desistência como simples falta de informação produziria uma curva otimista: "o tempo até concluir **se ninguém desistisse**". A proporção cumulativa sobre todos evita o problema.
:::

```svg alt="Duas linhas do tempo com doze pessoas cada: na tela antiga nove terminam, com mediana 6 minutos; na nova cinco terminam, com mediana 4, e sete desistem" legenda="Siga a linha amarela da mediana. Ela anda para a esquerda porque os pontos verdes da direita viraram cruzes."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><text x="14" y="30" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">tela antiga: 9 terminam</text><text x="386" y="30" font-size="15" text-anchor="end" fill="#facc15">mediana 6 min</text><circle cx="87" cy="98" r="8" fill="#34d399"/><circle cx="108" cy="98" r="8" fill="#34d399"/><circle cx="108" cy="78" r="8" fill="#34d399"/><circle cx="129" cy="98" r="8" fill="#34d399"/><path d="M123 72l12 12M135 72l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><circle cx="150" cy="98" r="8" fill="#34d399"/><circle cx="171" cy="98" r="8" fill="#34d399"/><circle cx="192" cy="98" r="8" fill="#34d399"/><path d="M207 92l12 12M219 92l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><circle cx="255" cy="98" r="8" fill="#34d399"/><circle cx="318" cy="98" r="8" fill="#34d399"/><path d="M354 92l12 12M366 92l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><path d="M20 112H384" stroke="#94a3b8" stroke-width="2"/><path d="M150 46V118" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="24" y="132" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="129" y="132" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="234" y="132" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="339" y="132" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="14" y="162" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">tela nova: 5 terminam</text><text x="386" y="162" font-size="15" text-anchor="end" fill="#facc15">mediana 4 min</text><circle cx="87" cy="230" r="8" fill="#34d399"/><circle cx="108" cy="230" r="8" fill="#34d399"/><circle cx="108" cy="210" r="8" fill="#34d399"/><circle cx="129" cy="230" r="8" fill="#34d399"/><path d="M123 204l12 12M135 204l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><circle cx="150" cy="230" r="8" fill="#34d399"/><path d="M144 204l12 12M156 204l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><path d="M165 224l12 12M177 224l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><path d="M186 224l12 12M198 224l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><path d="M207 224l12 12M219 224l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><path d="M207 204l12 12M219 204l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><path d="M270 224l12 12M282 224l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><path d="M20 244H384" stroke="#94a3b8" stroke-width="2"/><path d="M108 178V250" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="24" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="129" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="234" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="339" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><circle cx="60" cy="286" r="8" fill="#34d399"/><text x="74" y="291" font-size="15" text-anchor="start" fill="#e6edf3">terminou</text><path d="M194 280l12 12M206 280l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><text x="214" y="291" font-size="15" text-anchor="start" fill="#e6edf3">desistiu</text><text x="384" y="291" font-size="15" text-anchor="end" fill="#a9b7c6">minutos</text></svg>
```

## Mediana, média geométrica e o tamanho da amostra
A primeira passada recomendou a mediana, porque sessões muito longas puxam a média. Com milhares de pessoas, o conselho está certo. Com quinze pessoas em um teste, há coisa melhor. Sauro e Lewis sortearam amostras de 2 a 25 pessoas a partir de 61 tarefas reais. A mediana da amostra pequena superestimava a mediana verdadeira em até 7%. A **média geométrica** teve, em média, 13% menos erro e 23% menos viés. Acima de 25 pessoas, a mediana já servia bem [@saurolewis2010, p. 2349-2350].

A média geométrica é a média feita em logaritmos e trazida de volta. Para três tempos de 2, 4 e 32 minutos, a média comum é 12,7. A geométrica é $(2 \times 4 \times 32)^{1/3} = 256^{1/3} \approx 6{,}3$. O tempo muito longo pesa, sem mandar sozinho.

A troca de fórmula não resolve o problema desta seção. As duas continuam feitas só com quem terminou, e o próprio estudo usou só pessoas que concluíram a tarefa [@saurolewis2010, p. 2348]. Escolha a estatística depois de decidir **quem entra na conta**.

## Quantas pessoas para enxergar dois pontos
A conclusão era 58%, e a equipe acredita que o contrato novo leva a 60%. Para detectar essa diferença com 80% de chance, e 5% de risco de ver uma diferença que não existe, a fórmula usual pede

$$ n = \frac{(1{,}96 + 0{,}84)^2\,(0{,}58 \times 0{,}42 + 0{,}60 \times 0{,}40)}{0{,}02^2} \approx 9.480 $$

pessoas em **cada** versão, sorteadas. O banco recebe 20 mil por mês. Cabe em um mês, por pouco.

Faça a mesma conta com o NPS. A margem de uma medição de mil respostas é 4,9 pontos. A margem da **diferença** entre dois meses é maior, porque os dois oscilam: $4{,}9 \times \sqrt{2} = 6{,}9$ pontos. Para enxergar com segurança uma queda de 2 pontos, seriam precisas umas 24 mil respostas por mês. Quase nenhum banco tem isso em uma jornada só. O NPS mensal de um produto pequeno é, na maior parte do tempo, ruído com casa decimal.

A conclusão prática não é abandonar a nota. É mudar o ritmo: some três ou seis meses, mostre a margem no gráfico e use a leitura dos comentários, que informa com trinta pessoas o que o número não informa com mil.

# linhas
## O registro de cada etapa precisa de sete campos
As quatro contagens da folha saem de registros que o aplicativo grava. Se o registro nasce incompleto, nenhuma análise posterior o conserta. Este é o mínimo para refazer todas as contas desta aula:

| Campo | Exemplo | O que se perde sem ele |
|---|---|---|
| Pessoa (código, sem nome) | p-48213 | Uma pessoa que tenta três vezes vira três |
| Pedido | cartao-7781 | Dois pedidos da mesma pessoa se misturam |
| Etapa e situação | selfie, falhou | Não dá para separar chegar de passar |
| Momento | 2026-11-03 21:14 | Sem coorte, sem tempo, sem retomada |
| Motivo da falha | imagem escura | "Erro" vira uma palavra só |
| Origem | anúncio | A mudança de público parece piora da jornada |
| Versão da tela | contrato-v4 | Ninguém sabe o que a pessoa viu |

Repare no que **não** está na lista: a foto, o número do documento, a renda. Medir a jornada não exige copiar o conteúdo dela para a ferramenta de análise. Guardar menos reduz o dano de um vazamento e simplifica a conversa com quem cuida da proteção de dados.

O sexto campo resolve o caso da campanha. O sétimo resolve uma pergunta que sempre aparece tarde: "em outubro a tela já era a nova?".

## "Erro" são quatro coisas com quatro donos
A palavra cobre situações que pedem respostas opostas.

1. **Falha do sistema.** A tela travou, o serviço não respondeu. Dono: tecnologia.
2. **Recusa da regra.** O crédito foi negado, a idade não permite. Dono: política de crédito. A tela funcionou.
3. **Engano da pessoa que a tela permitiu.** Data com dia e mês trocados, documento do lado errado. Dono: desenho.
4. **Engano que ninguém viu.** A pessoa escolheu a data de vencimento errada, e o sistema aceitou com um sinal verde. Dono: ninguém, até a reclamação chegar.

Os três primeiros aparecem no registro. O quarto é o mais caro e o mais silencioso. Foi ele que produziu as 5.120 reclamações do endereço errado em "Quebre de propósito". Só há um jeito de medi-lo pelo sistema: perguntar depois, comparando o que a pessoa **queria** com o que ficou registrado. Uma amostra de cem ligações por mês, com a pergunta "que dia você acha que vence a sua fatura?", mostra mais que um ano de painel verde.

Há também a ordem das contagens. Se o painel divide erros por sessões, uma tela que obriga a repetir três vezes e enfim funciona parece ter um terço da taxa de falha. Conte **pessoas que tiveram ao menos um erro** e **pessoas que terminaram apesar dele**. A segunda conta mede paciência, e paciência não é infinita.

## O registro conta passos, e a pessoa paga em três moedas
O funil mede onde a pessoa parou. Outra disciplina passou anos medindo **quanto custou** chegar até ali. A administração pública chama de carga administrativa o esforço que o cidadão gasta ao lidar com o Estado, e separa três custos [@halling2023, p. 181]:

- **De aprendizagem**: descobrir que o serviço existe, o que ele pede e se a pessoa tem direito.
- **De cumprimento**: preencher, fotografar, juntar comprovante, esperar.
- **Psicológico**: o desconforto, como medo, vergonha ou a sensação de ser tratada como suspeita.

Aske Halling e Martin Baekgaard revisaram 119 estudos do tema. Trinta e um tratam de quem carrega mais peso. O achado geral é que pessoas de grupos com menos recursos ou à margem enfrentam mais dificuldade com as mesmas barreiras: renda baixa, pouca escolaridade, doença, deficiência [@halling2023, p. 188]. Só cinco dos trabalhos ligam a experiência do esforço ao que aconteceu depois [@halling2023, p. 187]. É um campo forte em descrever o peso e ainda fraco em medir a consequência.

Um banco não é o Estado, e ninguém é obrigado a pedir um cartão. A transposição é da aula, e vale porque as três moedas aparecem na mesma jornada:

| Etapa | Aprendizagem | Cumprimento | Psicológico |
|---|---|---|---|
| Oferta | Entender anuidade e juros | Um toque | Medo de ser golpe |
| Documento | Saber qual serve | Achar, fotografar, repetir | Receio de entregar os dados |
| Selfie | Saber por que pedem | Luz, posição, novas tentativas | Ser recusada pelo próprio rosto |
| Contrato | Achar a taxa em doze telas | Ler e rolar | Assinar sem ter entendido |

Fábio parou na última célula da última linha. O registro guardou "saiu na tela 12". A equipe que só reduz toques trata a coluna do meio. O problema dele estava nas outras duas.

Dá para medir as três sem um projeto grande. Pergunte a uma amostra, depois da etapa: "o que você precisou descobrir?", "o que precisou procurar ou repetir?" e "em que momento pensou em desistir, e por quê?". São três respostas abertas. Leia-as antes de transformá-las em nota.

## Quem a barreira manda embora
Existe um argumento comum contra tirar obstáculos: "quem quer mesmo, termina". Por ele, a dificuldade seleciona os interessados, e a perda no funil seria saudável. É uma hipótese que se pode testar, e a economia dos programas sociais testou.

Amy Finkelstein e Matthew Notowidigdo acompanharam 30 mil pessoas idosas nos Estados Unidos que provavelmente tinham direito a um auxílio para alimentação e não o recebiam. O sorteio criou três grupos. Em nove meses, inscreveram-se 6% de quem não recebeu nada, 11% de quem recebeu a informação e 18% de quem recebeu também oferta de ajuda para pedir [@finkelstein2019]. O obstáculo segurava muita gente que provavelmente tinha direito.

O segundo resultado é o que interessa aqui. As pessoas que entraram por causa da informação ou da ajuda tinham renda **maior** e estavam **menos** doentes que as que entravam sozinhas. A leitura das autorias é que os obstáculos pesam mais justamente sobre quem mais precisa [@finkelstein2019]. Na leitura desta aula, resolver a informação e o formulário traz quem estava perto, e quem está longe pode continuar fora.

Manasi Deshpande e Yue Li olharam o movimento contrário, quando a barreira **sobe**. O fechamento de escritórios que ajudavam a pedir benefício por deficiência reduziu em 16% o número de pessoas atendidas na região. Os pedidos caíram menos, 10%. O efeito foi maior entre pessoas com pouca escolaridade e com condições de gravidade intermediária [@deshpande2019]. A barreira não escolheu os menos necessitados.

Os dois estudos tratam de benefício público, com outra motivação e outro risco. Do banco, eles permitem pedir uma verificação: **antes de dizer que quem saiu não queria, compare quem saiu com quem ficou.** Idade, tempo de conta, aparelho, horário e cidade já estão no registro. Se os dois grupos forem parecidos, a explicação da falta de interesse ganha força. Se quem saiu tem aparelho antigo e mora longe de uma agência, a tela escolheu por ele.

## A selfie não falha igual para todo mundo
A segunda passagem do funil pede uma foto do rosto e a compara com a do documento. A folha registra 2.500 pessoas perdidas ali. Kaniz Fatima e colegas, em um estudo com a administração de serviços do governo dos Estados Unidos, testaram cinco sistemas comerciais desse tipo com 3.991 pessoas, que fizeram o processo com o próprio celular.

Os resultados variaram muito. Um sistema rejeitou por engano 10,5% das pessoas, com desempenho equilibrado entre os grupos. Outro rejeitou **53,1%**. Dois não mostraram diferença entre grupos de idade, gênero, raça e tom de pele. Em um dos outros, pessoas negras e pessoas com pele mais escura foram rejeitadas mais vezes [@fatima2024, p. 1, 5].

Três consequências para quem mede:

**O fornecedor é parte da taxa.** Uma perda de 14,7% na passagem pode ser desinteresse, má iluminação ou um sistema ruim. Sem o motivo da falha no registro, as três têm a mesma cara.

**Tentar de novo ajuda só quando a falha é acaso.** Se cada tentativa falhasse por sorte em 10,5% das vezes, três tentativas deixariam para trás uma pessoa em cada 860. Se o sistema erra sempre com o mesmo rosto, três tentativas deixam para trás as mesmas 105 em cada mil, agora humilhadas três vezes. Para distinguir, olhe a taxa de sucesso na segunda tentativa **entre quem falhou na primeira**. Se for bem menor que a taxa geral, a falha tem endereço.

**A média aprova o que um grupo reprova.** Uma equipe que não registra raça nem tom de pele, por boas razões de privacidade, não vai descobrir isso no painel. O caminho é o teste separado, com participantes voluntários e consentimento, antes de contratar e a cada versão. E sempre um caminho que não dependa da selfie.

::: limite O que transferir desse estudo
Foi feito nos Estados Unidos, com documentos e categorias raciais de lá, e com fornecedores que o texto identifica por apelidos. Pessoas que abandonaram o teste no meio ficaram fora do resultado [@fatima2024, p. 3], o que provavelmente **melhora** as taxas. Não encontramos, nesta busca, um estudo equivalente e público com documentos brasileiros.
:::

## Doze telas no computador e doze telas no celular são jornadas diferentes
O funil do Banco Alameda trata todo mundo como se usasse o mesmo aparelho. No Brasil, essa hipótese tem endereço. A pesquisa TIC Domicílios de 2024 perguntou a quem usa internet por onde usa [@cetic2024].

| Quem usa internet no Brasil | Só pelo celular |
|---|---|
| Todas as pessoas | 60% |
| Renda familiar de até um salário mínimo | 81% |
| Renda acima de dez salários mínimos | 15% |
| 60 anos ou mais | 80% |
| Ensino superior | 22% |

Imagine a equipe que desenha o contrato: ensino superior, duas telas na mesa. Ela revisa as doze páginas em um monitor, onde a taxa aparece a dois movimentos do dedo. Para quatro em cada cinco pessoas de renda mais baixa, a única tela é a pequena, e voltar à página 3 para comparar um número custa caro. Fotografar um documento também muda: quem tem um só aparelho não consegue ler a instrução e segurar a câmera ao mesmo tempo.

A pesquisa não mede bancos nem contratos. Ela mede com que aparelho as pessoas chegam. As duas consequências para o painel são da aula. **Mostre a conclusão por tipo de acesso**, separando quem só tem o celular. E **teste a jornada em um aparelho barato**, com pouco espaço, brilho alto e o plano de dados perto do fim. Se a perda se concentra ali, a palavra "desinteresse" deixa de explicar.

## A conta do NPS, aberta
A primeira passada deu a receita da margem. Ela vem de uma ideia curta. Dê a cada resposta o valor $+1$ (nota 9 ou 10), $-1$ (0 a 6) ou $0$ (7 e 8). O NPS é a média desses valores, vezes cem.

::: teorema Variância do NPS
Se $p$ é a proporção de promotores e $d$ a de detratores, a variância de uma resposta é $p + d - (p - d)^2$.
:::

::: demonstracao
A média é $\mu = p \times 1 + d \times (-1) = p - d$. O quadrado de cada valor é 1 para promotores e detratores e 0 para os outros, e a média dos quadrados é $p + d$. A variância é a média dos quadrados menos o quadrado da média: $p + d - (p-d)^2$.
:::

Com 0,52 e 0,20, dá 0,6176, como na solução. A fórmula mostra algo que a receita escondia. Dois bancos podem ter NPS 32 com variâncias diferentes. Um tem 32% de promotores, ninguém insatisfeito e 68% de indiferentes: variância 0,22. O outro tem 66% de promotores e 34% de detratores: variância 0,90. O segundo tem um terço dos clientes com raiva. O número é o mesmo, e a situação não. **Mostre as três parcelas**, e não só a diferença.

A nota também joga fora informação. Subir de 0 para 6 não muda nada. Subir de 8 para 9 vale um ponto inteiro. Uma equipe premiada por NPS aprende depressa que o esforço rende mais com quem já deu 8, e a pessoa que deu zero deixa de interessar.

## Que pergunta prevê quem fica
Fred Reichheld propôs o NPS como o indicador isolado mais confiável de crescimento. Timothy Keiningham e colegas tentaram repetir a análise com dados de 21 empresas e mais de 15.500 entrevistas do barômetro norueguês e não encontraram a superioridade anunciada [@keiningham2007].

Evert de Haan, Peter Verhoef e Thorsten Wiesel compararam as medidas com um critério mais direto: quem continua cliente. Usaram clientes de 93 empresas em 18 setores. No conjunto, a melhor foi a proporção de respostas nas **duas notas mais altas de satisfação**. Foi também a melhor entre bancos. O índice de esforço, sozinho, quase não previa nada, e ajudava quando combinado com a satisfação [@dehaan2015, p. 2-3, 10-11 do arquivo].

Antes de trocar a pergunta do seu banco, leia os limites. A permanência foi declarada pela própria pessoa, e não observada em conta [@dehaan2015, p. 11 do arquivo]. As diferenças entre medidas eram modestas, e a ordem mudava conforme o setor. Entre os bancos, o NPS ficou logo atrás da campeã [@dehaan2015, p. 10 do arquivo]. O achado mais sólido é o conselho final das autorias: um painel com medidas de tipos diferentes prevê melhor que uma medida só.

Fica uma tarefa para o banco. O estudo perguntou às pessoas se tinham ficado. O banco sabe, sem perguntar, quem ficou, quem usou e quem saiu. Ligar a resposta de hoje ao comportamento de daqui a seis meses, com a finalidade informada à pessoa, responde à pergunta que a literatura precisou contornar.

## A lei brasileira já escreveu parte do indicador
Três normas falam da jornada, e cada uma vira uma pergunta de medição.

A **Resolução CMN 4.949** manda tratar clientes de forma justa, considerando vulnerabilidades, e prestar informação clara e precisa sobre custos, riscos e deveres. Proíbe barreiras desarrazoadas para obter documentos e para **cancelar** [@cmn4949]. Pergunta: quantas telas e quantos minutos para contratar, e quantos para sair? Se a saída exige uma ligação e a entrada não, você tem um número para levar à diretoria.

A **Resolução CMN 4.881** exige que o custo efetivo total da operação de crédito seja informado **antes** da contratação, com demonstrativo [@cmn4881]. A taxa que Fábio só viu na décima segunda tela tecnicamente apareceu antes do aceite. Pergunta: que parte das pessoas chega ao aceite sabendo dizer quanto vai pagar? A norma pede que se informe, e o indicador pode conferir se foi entendido.

A **Lei Brasileira de Inclusão** obriga sítios de empresas com sede ou representação no país a serem acessíveis, conforme as melhores práticas adotadas internacionalmente [@lbi2015]. A referência mais usada é a WCAG, do W3C. Três regras dela cabem direto na jornada do cartão. A conformidade vale para o **processo completo**: se uma única página da sequência não atende, a sequência não atende [@wcag22]. E a autenticação não pode depender só de lembrar, transcrever ou resolver um enigma, sem oferecer alternativa ou ajuda [@wcag22]. Por fim, quando a tela tem limite de tempo, a pessoa precisa poder desligar, ajustar ou estender esse limite, com poucas exceções [@wcag22].

A primeira regra é a mesma matemática do funil. A conclusão é um produto. Para quem usa leitor de tela e encontra um botão sem nome na etapa da selfie, um dos fatores é zero. As outras três telas perfeitas não mudam o resultado.

::: limite Leitura de aula, e não parecer
As normas foram consultadas na redação vigente em 28 de dezembro de 2026. Há regras específicas para instituições de pagamento e para outros produtos. Para decidir o que o seu banco deve fazer, chame o jurídico.
:::

## Oito pessoas acham o problema e não medem a taxa
A equipe convida oito clientes para testar o contrato novo. As oito terminam. "Conclusão de 100%", diz o relatório. A conta comum de margem daria zero, porque multiplica $p(1-p) = 0$. O resultado absurdo é conhecido: Lawrence Brown, Tony Cai e Anirban DasGupta mostraram que esse intervalo dos livros se comporta mal de forma persistente, e recomendaram o de Wilson ou o de Jeffreys para amostras pequenas [@brown2001].

O intervalo de Wilson, para $x$ sucessos em $n$ e $z = 1{,}96$, é

$$ \frac{\hat p + \frac{z^2}{2n} \pm z\sqrt{\frac{\hat p(1-\hat p)}{n} + \frac{z^2}{4n^2}}}{1 + \frac{z^2}{n}} $$

Com 8 em 8, ele vai de 68% a 100%. A frase honesta é: "as oito terminaram; a taxa real pode ser qualquer coisa acima de uns 68%".

Então o teste com oito não serve? Serve para outra pergunta. Se um problema atinge 30% das pessoas, a chance de oito passarem sem que ele apareça é $0{,}7^8 = 6\%$. Se atinge 5%, é $0{,}95^8 = 66\%$. Poucas pessoas acham os problemas comuns e deixam passar os raros. E as oito precisam ser variadas. Oito colegas do escritório, com o mesmo celular e a mesma idade, são quase uma pessoa só.

Jakob Nielsen e Thomas Landauer deram a essa conta a sua forma conhecida. Em 11 estudos, o número de problemas achados conforme se somavam pessoas seguiu bem um modelo de Poisson. No exemplo de tamanho médio deles, a relação entre benefício e custo era máxima com quatro avaliações, e ainda valia a pena ir até 16 [@nielsen1993]. A frase que circula nas empresas guardou o "quatro ou cinco" e perdeu o "vale até 16". O modelo também usa uma chance média de encontrar cada problema. Uma barreira que só existe para quem usa leitor de tela tem chance zero de aparecer em um grupo onde ninguém usa, com quatro pessoas ou com quatrocentas. Essa última observação é da aula.

## Um painel de jornada preenchido
Um modelo para o cartão do Banco Alameda, com números inventados. Cada linha traz a definição junto, porque é nela que a comparação se perde.

| Medida | Definição escrita | Mês | Antes | Leitura |
|---|---|---|---|---|
| Conclusão | Pessoas que aceitaram em até 14 dias, por pessoas que abriram | 58,7% | 58,0% | Dentro da margem de um ponto |
| Pior passagem | Selfie para aceite | 81,5% | 80,0% | Contrato novo em 30% das pessoas |
| Rapidez para todos | Concluíram em até 10 min, por todos que abriram | 31% | 33% | Piorou: ver a fila da selfie |
| Erro que a pessoa sentiu | Pessoas com ao menos uma falha | 22% | 17% | Subiu em aparelhos antigos |
| Resultado real | Cartão entregue e desbloqueado em 30 dias, por pessoas que abriram | 51,8% | 52,4% | O que importa para o cliente |
| Arrependimento | Cancelados em até 7 dias, por aceites | 3,1% | 2,2% | Perguntar por quê |
| Satisfação | Notas 9 e 10; 7 e 8; 0 a 6; respondentes | 50; 28; 22; 9% | 52; 28; 20; 8% | Sem mudança segura |

A conclusão e o resultado real mal se mexeram: com 20 mil pessoas por mês, a diferença entre dois meses tem margem de cerca de um ponto. O arrependimento, sim, cresceu além do acaso. Um painel com a primeira linha sozinha teria dado parabéns. A linha do **arrependimento** é a mais barata de acrescentar e quase nunca aparece. Quem cancela em sete dias pode ter mudado de ideia. Quando são muitos, a tela de sucesso contou como fim o que era começo de um problema.

# quebre
## GOV.UK Verify: a taxa media o meio da jornada
O governo britânico criou um serviço único para provar a identidade pela internet. A pessoa escolhia uma empresa certificada, enviava seus dados e recebia uma conta para usar em vários serviços públicos. É a mesma jornada da folha, em escala nacional: oferta, documento, conferência, acesso. O tribunal de contas do país, o National Audit Office, investigou o caso em 2019.

A projeção de 2015 era de 90% de sucesso. Em fevereiro de 2019, a taxa informada era de **48%**, contada em uma única tentativa [@nao2019, p. 7]. Só isso já seria notícia. O relatório fez algo mais útil e perguntou o que o número contava.

**Não contava quem saía cedo.** Pessoas que desistiam antes de escolher a empresa, por exemplo por não ter o documento à mão, ficavam fora da medida [@nao2019, p. 16].

**Não contava o que vinha depois.** A contagem parava quando a identidade era confirmada. Se os dados não batiam com os do serviço público, a pessoa tinha sucesso no painel e continuava do lado de fora. No órgão de trânsito, 38% conseguiam criar a conta, e 8,3% desses não conseguiam usar o serviço [@nao2019, p. 16]. Faça o produto: $0{,}38 \times 0{,}917 = 34{,}8\%$.

**Escondia para quem falhava mais.** No Universal Credit, o benefício para pessoas com pouca ou nenhuma renda, só 38% conseguiam a verificação pela internet [@nao2019, p. 9]. O serviço funcionava pior justamente para quem mais precisava dele. Uma explicação provável, que é inferência da aula: quem tem histórico de crédito, passaporte e endereço fixo é mais fácil de verificar.

```svg alt="Três barras do órgão de trânsito britânico em 2018: de cada 100 que tentaram pelo Verify, 38 criaram a conta e 34,8 conseguiram usar o serviço; quem saiu antes não é contado" legenda="A taxa oficial terminava na segunda barra. A terceira é a que interessa à pessoa. Dados do National Audit Office; o 34,8 é conta da aula."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="16" y="26" font-size="15" text-anchor="start" fill="#e6edf3">Tentaram pelo Verify</text><rect x="16" y="34" width="310" height="26" rx="4" fill="#1b3b63" stroke="#6aaeff" stroke-width="2"/><text x="336.0" y="53" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">100</text><text x="16" y="92" font-size="15" text-anchor="start" fill="#e6edf3">Criaram a conta</text><rect x="16" y="100" width="118" height="26" rx="4" fill="#6b5410" stroke="#facc15" stroke-width="2"/><text x="143.8" y="119" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">38</text><text x="16" y="158" font-size="15" text-anchor="start" fill="#e6edf3">Usaram o serviço</text><rect x="16" y="166" width="108" height="26" rx="4" fill="#1d5c48" stroke="#34d399" stroke-width="2"/><text x="133.88" y="185" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">34,8</text><path d="M330 100H378M354 100V178" stroke="#a9b7c6" stroke-width="0"/><text x="384" y="124" font-size="15" text-anchor="end" fill="#facc15">o painel para aqui</text><path d="M222 119H176" stroke="#facc15" stroke-width="2"/><path d="M168 119l10 -6v12z" fill="#facc15"/><text x="200" y="228" font-size="15" text-anchor="middle" fill="#fb8b8b">quem saiu antes de escolher: não contado</text></svg>
```

O programa previa 25 milhões de usuários até 2020 e tinha 3,6 milhões [@nao2019, p. 6]. Custou ao menos 154 milhões de libras. Foi revisto mais de vinte vezes, por dentro e por fora [@nao2019, p. 7-8]. O governo anunciou em 2018 que pararia de financiá-lo. A decisão de encerrar está contada em [aula:matar]; aqui interessa a medida.

A tentação é dizer que mediram mal e por isso falhou. O relatório não afirma isso. Os problemas eram conhecidos, e as revisões os apontavam. A lição é mais incômoda: uma medida pode estar à vista de todos, muito abaixo da meta, durante anos, e não disparar uma decisão. Um indicador sem um valor combinado que **obrigue** a parar é decoração.

::: debate O outro lado do Verify
O mesmo relatório registra que uma revisão considerou a plataforma um sucesso técnico, que os padrões de identidade foram úteis e que havia o objetivo de proteger a privacidade, sem um cadastro único do governo [@nao2019, p. 6, 9]. Um sistema mais permissivo teria mais sucesso e mais fraude. A taxa de 48% não diz quantos dos rejeitados eram impostores. Quem compara 48% com 90% está comparando também duas apostas sobre risco.
:::

## Enganar funciona, e a taxa de conclusão aplaude
Jamie Luguri e Lior Strahilevitz fizeram a pergunta que uma equipe de produto evita. Quanto a conclusão sobe quando a tela manipula? Eles mostraram a 1.963 pessoas nos Estados Unidos um serviço pago de proteção de dados e dividiram o grupo por sorteio.

| Tela | Aceitaram |
|---|---|
| Neutra, com aceitar ou recusar | 11,3% |
| Manipulação leve | 25,8% |
| Manipulação agressiva | 41,9% |

A versão agressiva quase quadruplicou a aceitação [@luguri2021, p. 21-22 do rascunho]. Ela também gerou revolta. A leve, não. Por isso os autores a consideram mais perigosa: rende e passa despercebida. E ela pesou mais sobre pessoas com menos escolaridade. Na tela neutra, a escolaridade não fazia diferença [@luguri2021, p. 1, 27 do rascunho].

Ponha o experimento ao lado do funil do cartão. Uma equipe que troca a tela neutra pela leve vê a última passagem disparar. O painel celebra. O teste A/B confirma, com sorteio correto, amostra enorme e significância estatística. Está tudo certo com o método e tudo errado com a pergunta.

O sinal do problema não está na conclusão. Está em outras linhas: cancelamento em sete dias, primeira fatura contestada, reclamação "não pedi isso", uso zero no segundo mês. **Uma melhora que não resiste a trinta dias não era melhora.**

Como reconhecer a manipulação antes de publicar? Gustavo Machado, em dissertação na Universidade Federal de Juiz de Fora, reuniu as definições e encontrou quatro traços: o desenho manipula, afeta a decisão, pode causar prejuízo à pessoa e serve para beneficiar o fornecedor [@machado2023]. A lista serve bem para uma revisão com o jurídico. Para o dia a dia, a aula sugere uma pergunta só: a tela ainda funcionaria se a pessoa soubesse exatamente o que você está tentando fazer? "Mostramos a taxa primeiro" passa. "O botão de recusar é cinza-claro para você não ver" não passa.

## Mostrar o preço cedo pode baixar a conclusão, e ainda ser certo
A primeira passada recomendou pôr a taxa do cartão na primeira tela e estimou 600 cartões a mais. A estimativa é da equipe fictícia, e há evidência real que puxa para o lado contrário.

Tom Blake, Sarah Moshary, Kane Sweeney e Steve Tadelis analisaram um experimento da StubHub, que revende ingressos. Metade dos usuários via o preço com as tarifas desde o início. A outra metade só descobria as tarifas no fechamento. O segundo grupo gastou quase **21% mais** e teve probabilidade de comprar 14% maior [@blake2021, p. 625]. Os que viam o preço cheio cedo saíam antes de explorar; os outros saíam no fim, quando a tarifa aparecia, e mesmo assim compravam mais [@blake2021, p. 620].

Um detalhe da mesma tabela incomoda quem defende a transparência, e precisa ser contado. Entre as pessoas que compraram, o abandono da plataforma em 12 meses foi 3,3% **menor** no grupo que só viu a tarifa no fim [@blake2021, p. 625]. O arrependimento esperado não apareceu como saída. Pode não ter existido. Pode também não ter para onde ir, em um mercado com poucas alternativas. A segunda explicação é da aula. O fato corrige uma esperança: a medida de longo prazo nem sempre denuncia a tela que esconde.

Esconder o preço dá mais conclusão. É por isso que tanta gente esconde.

O caso do cartão difere em pontos importantes. Fábio não achou a taxa cara: teve medo por encontrá-la escondida. O cartão é uma relação de anos, e o ingresso se compra uma vez. E o custo do crédito precisa ser informado antes da contratação [@cmn4881]. Ainda assim, a equipe do Alameda deve se preparar para um resultado possível: a taxa vai para a primeira tela, e a conclusão **cai**. Uma jornada em que menos gente termina, e todas sabiam o preço, pode ser melhor com um número pior.

Escreva isso **antes** do teste. "Aceitamos perder até três pontos de conclusão se o arrependimento em sete dias cair pela metade." Depois do resultado, ninguém consegue combinar esse valor com calma.

## A saída também é uma jornada, e quase ninguém a mede
O painel do cartão acompanha a entrada, etapa por etapa. A saída costuma ser um número só, o de cancelamentos, e ele é lido ao contrário: poucos cancelamentos, clientes satisfeitos.

Liran Einav, Ben Klopack e Neale Mahoney acharam uma situação que separa as duas coisas. Quando um cartão de pagamento é trocado, as assinaturas ligadas a ele exigem uma renovação ativa. Nos meses de troca, os cancelamentos sobem muito. As pessoas continuavam pagando por serviços que, chamadas a decidir, não quiseram manter. Com modelos de inércia, eles estimam que essas barreiras ao cancelamento mais ou menos **dobram** a receita das empresas, em média [@einav2025]. A estimativa depende dos modelos, e os dados são de uma rede de cartões nos Estados Unidos.

Há uma descrição minuciosa de como se constrói uma saída assim. Em 2023, a comissão que protege consumidores nos Estados Unidos processou a Amazon por causa da assinatura Prime. Segundo a petição, entrar levava um ou dois cliques. Sair pela internet passava por quatro páginas, seis cliques e quinze opções, depois de achar o caminho. Quem tinha assinado pela televisão não conseguia cancelar por ela [@ftc2023, p. 43]. É a versão de quem acusa, e deve ser lida assim. Repare no método, que qualquer equipe pode copiar para se examinar: páginas, cliques, opções e aparelho, na entrada e na saída. São números que alguém de fora também consegue contar.

Um cancelamento baixo, portanto, tem duas leituras: gostam do serviço, ou não conseguem sair dele. A norma brasileira manda não criar barreira desarrazoada ao cancelamento [@cmn4949], e o indicador para acompanhar isso é barato. Meça a saída com as mesmas cinco colunas da entrada: conclusão, etapa, erro, tempo e satisfação. Depois ponha as duas lado a lado. Se contratar leva 4 minutos e cancelar leva 25, você tem uma descrição da empresa que nenhum slogan desmente.

## O defeito que fez os indicadores subirem
O buscador Bing, da Microsoft, teve um defeito em um experimento e passou a mostrar resultados muito ruins. As duas medidas de sucesso da empresa melhoraram. As buscas por pessoa subiram mais de 10%, e a receita por pessoa, mais de 30%. Com resultados piores, as pessoas buscavam de novo e clicavam mais nos anúncios [@kohavi2012, p. 2, 4].

A equipe de Ron Kohavi tirou daí uma regra: escolha como critério principal algo que melhore quando a pessoa é bem servida no longo prazo. No caso deles, **quantas vezes a pessoa volta** [@kohavi2012, p. 4].

O banco tem os seus equivalentes. Mais acessos ao aplicativo podem significar confiança ou ansiedade: a pessoa abre cinco vezes para ver se o pagamento caiu. Menos ligações para a central podem significar clareza ou um número escondido. Mais tempo em uma tela pode ser interesse ou confusão. Nenhuma dessas medidas tem sinal próprio. Antes de pôr uma seta verde, escreva uma frase para cada direção: "se subir por um motivo ruim, qual seria?".

## Pessoas idosas aparecem no painel como se fossem lentas
Luciane Mizael entrevistou onze pessoas de 60 a 75 anos para a dissertação dela na ESPM. A segurança era a principal barreira, e a ajuda de familiares e de funcionários, o maior facilitador [@mizael2023, p. 6]. As falas mostram comportamentos que o registro do aplicativo leria errado.

- **O celular que fica em casa.** Várias pessoas mantinham o aplicativo do banco em um segundo aparelho ou no computador, por medo de assalto [@mizael2023, p. 45-46]. O painel vê baixo uso e sugere um aviso para "engajar". A pessoa está se protegendo.
- **O desligamento no meio.** Uma entrevistada viu a tela demorar, desconfiou de golpe e desligou o telefone [@mizael2023, p. 75]. O funil conta uma desistência. Foi uma decisão prudente, provocada por uma lentidão do banco.
- **O filho ao lado.** A mesma pessoa pede ajuda ao filho para configurar algo, e se queixa da impaciência dele [@mizael2023, p. 77-78]. A conclusão assistida aparece como autônoma.

Um estudo com caixas eletrônicos em São Luís, na UFMA, chegou a um achado próximo por outro caminho. De 12 pessoas idosas, oito apontaram o **pouco tempo** entre uma tela e outra como dificuldade, e metade precisava de ajuda para usar o equipamento [@castro2017, p. 86, 88]. O sistema tinha um relógio, e a pessoa era tratada como atraso. O próprio estudo mostra como a exclusão entra sem querer: pessoas não alfabetizadas ficaram fora do teste de uso [@castro2017, p. 72]. A pesquisa de Depiné fez o mesmo com quem não lia o bastante para responder ao questionário [@depine2021, p. 64]. São decisões comuns e declaradas. Um banco que repete o critério vai aprovar uma tela sem ouvir quem mais sofre com ela.

Onze entrevistas, dez delas com mulheres, por indicação de conhecidos, não medem o país. Medem o suficiente para desconfiar de uma leitura do painel. O mesmo vale para o trabalho de Rose Tessima, na Universidade Católica de Brasília, com clientes com deficiência. Uma pessoa entrevistada alertou que o painel de senhas da agência não tinha áudio para avisar quem é cego e que o funcionário não dizia o número [@tessima2018, p. 56]. No registro da agência, quem não ouviu a chamada provavelmente consta como alguém que "não respondeu". A última frase é suposição da aula.

A regra que sai daqui: antes de chamar um comportamento de problema da pessoa, **descreva a situação em que ele seria a coisa mais sensata a fazer**. Se conseguir, vá perguntar.

## Três formas de uma melhora ser fabricada sem mentir
Nenhuma delas exige má-fé. Uma meta e uma definição frouxa já são suficientes.

**Mover o começo.** "Começou" passa a ser quem tocou em "quero pedir". A conclusão vai de 58% a 68% sem que nada mude para ninguém.

**Mover os difíceis.** Uma pergunta de triagem na entrada desvia quem não tem documento digital para a agência. A taxa do aplicativo melhora, e a fila da agência cresce. O efeito em outro canal é assunto de [aula:bancocanais].

**Mover o tempo.** A janela passa de 14 para 30 dias, e o mês antigo não é recalculado.

A defesa é barata: um documento de uma página com a definição, a data de cada mudança e a série antiga recalculada pela regra nova. Quando a definição muda, o gráfico ganha uma linha vertical. Por que uma medida se deforma quando vira meta está em [aula:goodhart].

# agora
## Exercícios com solução
::: exercicio 1. Três taxas para o mesmo mês
Das 20.000 pessoas que abriram a oferta, 800 eram testes internos e 1.200 já tinham o cartão e nem podiam pedir. Nenhuma delas concluiu. Das 11.600 que aceitaram, 900 terminaram com um atendente ao telefone. Calcule três taxas de conclusão defensáveis e diga para que serve cada uma.
:::

::: solucao
**Bruta:** $11600/20000 = 58{,}0\%$. Serve para comparar com meses antigos calculados do mesmo jeito.

**De quem podia pedir:** o denominador tira testes e quem já tinha o cartão, $11600/18000 = 64{,}4\%$. Serve para julgar a jornada.

**Sem ajuda:** $10700/18000 = 59{,}4\%$. Serve para julgar a tela. A diferença entre as duas últimas, cinco pontos, é gente que quis e não conseguiu sozinha.

As 1.200 pessoas não somem do painel. Elas revelam outro defeito: o banco oferece um cartão a quem já tem. E trocar de taxa no meio do ano, sem recalcular o passado, criaria uma melhora de seis pontos que ninguém viveu.
:::

::: exercicio 2. Quanto custa um cartão a mais
A equipe pode comprar um destes ganhos, com as outras passagens iguais: 4 pontos na primeira por 90 mil reais, 3 pontos na segunda por 60 mil, ou 5 pontos na terceira por 150 mil. Calcule os cartões a mais em um mês de 20.000 aberturas e o custo por cartão. Depois suponha que as pessoas recuperadas na primeira tela sigam até o fim na **metade** da proporção das outras. O que muda?
:::

::: solucao
Pelo teorema, o ganho é $20000 \times C\,\Delta/r_i$, com $C = 0{,}58$.

| Passagem | Cartões a mais por mês | Custo dividido pelo ganho de um mês |
|---|---|---|
| Primeira | $20000 \times 0{,}58 \times 0{,}04/0{,}85 = 546$ | R\$ 165 |
| Segunda | $20000 \times 0{,}58 \times 0{,}03/0{,}853 = 408$ | R\$ 147 |
| Terceira | $20000 \times 0{,}58 \times 0{,}05/0{,}80 = 725$ | R\$ 207 |

A segunda é a mais barata por cartão. A terceira traz mais cartões. Se o ganho durar doze meses, as três se pagam depressa, e a pergunta deixa de ser o custo por cartão e vira **quantos cartões a equipe consegue trazer no trimestre**.

Com metade da proporção, a primeira traz 273, a 330 reais cada, e passa do segundo para o último lugar. O resultado depende de uma hipótese sobre pessoas que ainda não conhecemos. Um teste pequeno na primeira tela responde: siga os recuperados até o fim antes de investir os 90 mil.
:::

::: exercicio 3. A mediana que melhora sozinha
Sejam $n$ pessoas que começaram uma tarefa. Mostre que a mediana do tempo de quem terminou pode cair sem que ninguém termine mais rápido. Depois mostre que a medida $F(t)$, a fração de **todos** que terminou em até $t$ minutos, não sobe nessas condições.
:::

::: solucao
**Primeira parte.** Um exemplo já prova que pode. Cinco pessoas terminam em 2, 4, 6, 8 e 10 minutos: mediana 6. A tela nova faz as duas últimas desistirem e não muda o tempo das outras. Terminam 2, 4 e 6: mediana 4. Caiu, e ninguém ficou mais rápido.

**Segunda parte.** Chame de $T_i$ o tempo da pessoa $i$ na tela antiga, com $T_i = \infty$ se ela não termina, e de $T_i'$ o tempo na nova. "Ninguém termina mais rápido" quer dizer $T_i' \ge T_i$ para todo $i$. Se a pessoa $i$ tem $T_i' \le t$, então $T_i \le T_i' \le t$. Logo, o conjunto de quem termina até $t$ na tela nova está contido no conjunto da antiga. O tamanho não pode ser maior, e $F'(t) \le F(t)$ para todo $t$.

A desistência entra como tempo infinito. É essa escolha que torna a medida honesta. A mediana de todos, tratada do mesmo jeito, também serve, desde que mais da metade termine.

Em um teste real, as duas telas são vistas por pessoas diferentes. A prova vale para cada pessoa nas duas situações; com sorteio, a comparação dos grupos estima essa diferença, com margem de erro.
:::

::: exercicio 4. Quanto a pesquisa diz sobre quem calou
Uma fração $r$ das pessoas responde, e o NPS entre elas é $N$. Encontre o menor e o maior NPS possíveis para todos. Mostre que a distância entre eles não depende do número de respostas. Que valor de $r$ garante uma distância de no máximo 10 pontos?
:::

::: solucao
O NPS é uma média, então o de todos é $rN + (1-r)M$, em que $M$ é o de quem não respondeu. Como $-100 \le M \le 100$, o total fica entre $rN - 100(1-r)$ e $rN + 100(1-r)$. Os dois extremos são alcançáveis: todos detratores ou todos promotores.

A distância é $200(1-r)$. O número de respostas não aparece. Para $200(1-r) \le 10$, é preciso $r \ge 95\%$.

Quase nenhuma pesquisa chega lá. A saída é trocar a ignorância por uma hipótese **verificada**: sortear quem não respondeu, insistir com esse grupo pequeno e estimar $M$. Com $r = 8\%$, uma estimativa de $M$ com margem de 15 pontos já reduz a incerteza de 184 pontos para uns 28.
:::

## Um caso de qualificação
::: exercicio 5. O relatório de sucesso
O Banco Alameda, fictício, trocou em agosto o fornecedor da selfie e o texto do contrato. O relatório diz: "a nova jornada é um sucesso; levar para o empréstimo". Os fatos, todos inventados:

1. A conclusão em até 14 dias foi de 58,0% em julho para 60,4% em setembro, com 20 mil pessoas em cada mês, sem sorteio.
2. Em julho, metade das pessoas vinha de anúncio. Em setembro, 40%. Em julho, clientes concluíam em 70% e quem vinha de anúncio, em 46%. O relatório não traz setembro por origem.
3. A passagem da selfie subiu de 85,3% para 88,0%. Entre quem falha na primeira tentativa, 31% passam na segunda.
4. A mediana de tempo caiu de 7 para 5 minutos. A parte de todos que termina em até 10 minutos foi de 33,0% para 32,6%.
5. O NPS foi de 32, com mil respostas, para 41, com 380. A pergunta saiu do e-mail de uma semana depois e foi para a tela de "Parabéns".
6. Os cancelamentos em sete dias foram de 2,2% para 3,9% dos aceites.
7. O teste de uso teve oito pessoas, todas do banco. As oito terminaram.
8. Uma cliente cega reclamou que o botão da selfie não tem nome no leitor de tela. A resposta registrada foi "caso isolado".

Escreva um parecer de uma página: a jornada melhorou? Leva para o empréstimo? O que falta? Há mais de uma resposta defensável.
:::

::: solucao
**A conclusão não mostra melhora.** Com as taxas de julho e a mistura de setembro, o esperado seria $0{,}60 \times 70 + 0{,}40 \times 46 = 60{,}4\%$. É exatamente o observado. A mudança de público explica a subida inteira. Isso não prova que as telas não ajudaram: a origem pode ter mudado de qualidade também. Prova que este número não serve de evidência.

**A selfie traz uma boa notícia e um alarme.** A passagem subiu 2,7 pontos, mais que a margem, que é de uns 0,7. Só que ela também pode vir da mistura de públicos. O alarme é o 31%: quem falha uma vez falha de novo muito mais que a média. As falhas têm endereço. Falta saber de quem.

**O tempo caiu porque pessoas saíram da conta.** A medida sobre todos ficou parada: a diferença de 0,4 ponto cabe na margem, que é de uns 0,9.

**A nota não é comparável.** Mudou o momento, e isso já é suficiente para descartar a comparação. A pergunta foi para o instante do alívio. A margem da diferença também é grande, de 8 a 9 pontos, quase do tamanho da subida.

**O arrependimento é o achado mais firme.** São cerca de 255 cancelamentos em 11.600 aceites contra 471 em 12.080. A diferença de 1,7 ponto passa da margem, de uns 0,4. O contrato novo é suspeito, e o fornecedor da selfie, não: ele não muda a decisão de ficar. A mistura de públicos continua sendo uma explicação rival, porque quem vem de anúncio pode cancelar em outra proporção.

**O teste de oito e a reclamação.** Colegas sabem o que o banco quer dizer. A conformidade de acessibilidade vale para o processo completo, e uma etapa sem nome no botão reprova todas [@wcag22]. "Isolado" descreve quantas pessoas reclamaram, e não quantas foram barradas.

**Duas respostas defensáveis.** (a) *Não levar, e desmontar o pacote.* Consertar o botão nesta semana, ouvir vinte pessoas que cancelaram, refazer a tabela por origem e voltar ao contrato antigo enquanto isso. (b) *Manter a selfie nova e testar o contrato por sorteio.* Metade vê cada texto, com o critério escrito antes: o novo só fica se os cancelamentos em sete dias não subirem mais que meio ponto. A segunda aprende a causa e mantém gente exposta a um contrato suspeito por mais um mês; precisa de um limite para parar. Levar para o empréstimo agora não se defende. O dano de um crédito mal entendido é maior que o de um cartão.
:::

| Critério de correção | Peso | O que se espera |
|---|---|---|
| Composição | 25% | Refaz os 60,4% e separa "não prova" de "não ajudou" |
| Quem entra na conta | 20% | Vê o tempo só de quem terminou e o momento da nota |
| Arrependimento | 20% | Trata como o sinal mais forte e cita a explicação rival |
| Pessoas barradas | 20% | Liga a segunda tentativa, o botão sem nome e o teste com colegas |
| Decisão | 15% | Escolhe, escreve o critério de parada e pesa o dano maior no crédito |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Mostrar o custo na primeira tela reduz o arrependimento, e quanto isso custa em conclusão?

**Método.** Sorteio por pessoa entre a tela atual e a tela com o custo no começo. Três medidas, declaradas antes: aceite em 14 dias, cancelamento em 7 dias e acerto na pergunta "quanto você vai pagar se atrasar a primeira fatura?", feita a uma amostra dos dois grupos. A terceira é a mais importante, porque compreensão é o que a norma quer produzir.

**Tamanho.** Para detectar uma queda do cancelamento de 2,2% para 1,5%, com 80% de chance e 5% de erro, são cerca de 5.800 aceites por grupo. Com 58% de conclusão, isso pede umas 10 mil aberturas em cada um: um mês do Banco Alameda.

**Ameaças.** Quem aceita na tela nova é um grupo diferente de quem aceita na antiga, e comparar cancelamentos só entre aceites mistura seleção e efeito. Mostre também o número sobre **todas** as pessoas que abriram: aceitou e continuava com o cartão no oitavo dia. O banco parceiro pode gostar só da primeira medida. Combine por escrito a publicação das três.

# lembrar
## O que se discute de verdade
::: debate Um número só ou um painel?
**A favor de um número.** Sauro e Lewis encontraram, na análise dos componentes, um fator comum por trás das medidas de uso [@sauro2009, p. 1609]. Uma diretoria lembra de um número e discute sete. E um critério único impede escolher, depois do resultado, a medida que subiu.

**A favor do painel.** Hornbæk e Law acharam correlações baixas em 73 estudos [@hornbaek2007, p. 617]. De Haan e colegas viram que combinar medidas prevê melhor quem fica [@dehaan2015, p. 2-3 do arquivo].

**Quando cada um tem razão.** Para decidir um experimento, um critério principal, escrito antes, com duas ou três medidas que o vetam. Para entender uma jornada, o painel. Uma nota composta, somada com pesos, costuma juntar o pior dos dois: esconde as partes e não diz o que fazer quando cai.
:::

::: debate Menos atrito é sempre melhor?
**A favor.** A ajuda para preencher triplicou a inscrição no experimento de Finkelstein e Notowidigdo, de 6% para 18% [@finkelstein2019]. O fechamento de escritórios afastou gente com menos escolaridade [@deshpande2019]. Atrito tem vítimas, e elas não reclamam porque não entraram.

**Contra.** A manipulação leve também tira atrito, e levou a aceitação de 11,3% para 25,8% [@luguri2021, p. 21-22 do rascunho]. Uma pausa antes de assinar um crédito é um atrito que protege.

**O que separa os dois.** Pergunte a quem o passo serve. Fotografar de novo um documento que o banco já tem serve ao sistema do banco. Ler o custo antes de assinar serve à pessoa. Quando o passo existe contra a fraude, a conta muda e está em [aula:bancocanais].
:::

::: debate A satisfação merece lugar no painel?
**Contra.** Ela depende de quem responde, do momento e do humor. Vira meta com facilidade. A percepção, em geral, não acompanha a medida objetiva [@hornbaek2007, p. 617].

**A favor.** O registro não sabe o que a pessoa sentiu. Entre bancos, a proporção das duas notas mais altas foi a medida que melhor previu a permanência declarada [@dehaan2015, p. 10 do arquivo]. E o que as pessoas escrevem no campo aberto explica o que nenhuma contagem explica.

**Um acordo possível, proposta da aula.** Satisfação entra como pergunta, e não como prêmio. Mostre as três parcelas, a taxa de resposta e cinco comentários lidos na íntegra. Não pague bônus por ela.
:::

## Problemas em aberto, e como atacar cada um
::: aberto O esforço percebido muda o que a pessoa faz depois?
A revisão de Halling e Baekgaard pede estudos que liguem a experiência do esforço a resultados, porque encontrou poucos [@halling2023, p. 180, 187]. **Pergunta.** Quem sentiu mais esforço para contratar usa menos, cancela mais ou evita o próximo pedido? **Método.** Perguntar logo após a etapa a uma amostra sorteada e acompanhar o comportamento por seis meses. **Ameaça.** Quem tem menos tempo e menos dinheiro sente mais esforço **e** usa menos o banco, por outros motivos. É preciso comparar pessoas parecidas ou variar o esforço por sorteio.
:::

::: aberto Qual medida prevê a permanência que o banco observa?
O estudo mais amplo que lemos usou a permanência declarada pela própria pessoa, em empresas de um país europeu [@dehaan2015, p. 3, 11 do arquivo]. **Pergunta.** A mesma ordem de medidas aparece com o registro de contas, no Brasil? **Dado.** Respostas antigas ligadas à atividade de doze meses. **Ameaça.** No Brasil é comum ter contas em vários bancos. A conta aberta e vazia parece permanência. Defina "ficou" pelo uso.
:::

::: aberto A verificação por selfie falha igual com documentos brasileiros?
O estudo de Fatima e colegas mostra que sistemas à venda têm erros muito diferentes entre si [@fatima2024, p. 5]. **Pergunta.** Que taxa de recusa indevida há com o RG antigo, a carteira nova e celulares de entrada? **Método.** Voluntárias e voluntários com identidade conhecida, amostra equilibrada por idade e tom de pele, vários aparelhos. **Ameaça.** Quem se voluntaria tem mais prática com tecnologia. Recrute também em fila de agência e em unidade de saúde.
:::

::: aberto Quantas pessoas nem começam?
Nenhuma medida desta aula enxerga quem não abriu a oferta porque não podia, não confiava ou não sabia. O Verify mostrou o tamanho possível do ponto cego: quem saía antes de escolher a empresa ficava fora da conta [@nao2019, p. 16]. **Método.** Partir da base de clientes, e não do funil: sortear quem poderia pedir e não pediu, e entrevistar. **Ameaça.** Quem atende o telefone do banco já é uma parte diferente. Registre quantas tentativas cada entrevista exigiu e veja se as respostas mudam conforme fica mais difícil alcançar a pessoa.
:::

## O que fazer na segunda-feira
1. **Escreva as quatro escolhas** ao lado da sua taxa de conclusão: unidade, começo, janela e quem não podia terminar.
2. **Troque o tempo mediano** por "parte de todos que terminou em até X minutos". Deixe a mediana como detalhe.
3. **Abra o "erro" em quatro.** Falha do sistema, recusa da regra, engano que a tela permitiu, engano que ninguém viu.
4. **Acrescente a linha do arrependimento.** Cancelamentos em sete dias, por aceites.
5. **Cronometre a saída.** Contrate e cancele o seu próprio produto com um relógio na mão. Anote os dois tempos.
6. **Mostre a taxa de resposta junto da nota**, e as três parcelas do NPS.
7. **Ligue para cinco pessoas que pararam** na pior etapa. Pergunte o que elas estavam tentando decidir.
8. **Faça a jornada inteira com o leitor de tela ligado.** Leva vinte minutos e costuma encerrar a discussão sobre prioridade.

**Quando não usar este painel.** Em uma jornada com trinta pedidos por mês, as taxas oscilam demais: leia os trinta casos. Em uma jornada nova, que ainda muda toda semana, entreviste antes de medir. E quando a decisão é obrigação legal, como a acessibilidade, a taxa não autoriza a adiar.

## O que mudaria a conclusão desta aula
A aula sustenta que cada medida ouve uma parte da jornada e que a combinação evita erros caros. Três achados a enfraqueceriam. Se estudos com pessoas reais em canais de banco mostrassem correlações altas **dentro de cada pessoa**, uma medida barata substituiria as outras. Se comparações bem feitas mostrassem que equipes com um número só decidem tão bem quanto equipes com painel, a complicação não se pagaria; não encontramos esse estudo nesta busca. E se quem não responde e quem não começa se mostrassem iguais a quem participa, os silêncios da tabela perderiam importância. A evidência que reunimos aponta contra o terceiro, é mista no primeiro e falta no segundo.
