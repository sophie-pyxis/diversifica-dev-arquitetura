# ideia
## Quem assina a ferramenta assina também as horas de leitura
Damiana gerencia o time de sistemas do Barro Bom, um laboratório fictício que analisa solo para agricultores. São oito pessoas. Em março, ela pediu verba para um assistente de inteligência artificial que escreve código. O pedido tinha preço, prazo e ganho esperado. Faltava uma linha, e ela só a escreveu em junho, depois de 61 laudos errados: **quem vai ler o que ele escrever, em que horas, e o que sai do plano para isso caber**.

Escrever ficou barato. Ler, entender e responder por uma mudança continua custando o tempo de uma pessoa. Quando a empresa compra a primeira parte e não compra a segunda, alguém paga a diferença. Costuma ser a pessoa mais cuidadosa do time, à noite.

::: definicao Leitura no plano, nesta aula
É a leitura de mudanças tratada como qualquer outro trabalho: tem **horas** reservadas no trimestre, **nome** de quem lê e de quem substitui, **classe** que diz quanta atenção cada mudança recebe, e **custo** que aparece ao lado do preço da ferramenta. Se falta um dos quatro, a leitura acontece por gentileza.
:::

A palavra "gerência" no título é literal. Quem lê não decide o próprio orçamento. Quem lidera a técnica pode organizar a fila, e não pode criar horas. Só quem responde pelo plano pode tirar um projeto para pôr leitura no lugar.

## O que esta aula acrescenta às vizinhas
A semana em que uma gerente percebe a fila, e as regras para baixá-la, está em [aula:semanagerencia]. O teto que impede a fila de crescer está em [aula:wip]. O raciocínio da etapa que manda nas outras é de [aula:restricao]. A revisão como lugar de ensinar é de [aula:tlrevisao], e o combinado do dia a dia com agentes, visto por quem lidera a técnica, é de [aula:tlagentes].

Aqui a pergunta vem antes de todas essas: **como a leitura entra no plano e no orçamento, para que a fila não precise nascer?** São decisões de trimestre, e não de terça-feira.

```svg alt="Três barras por ano: licenças, 24 mil reais; leitura reservada, 100 mil; leitura que já existia antes, 58 mil. Embaixo, o preço real da ferramenta, 66 mil" legenda="O preço real soma a licença e só a leitura a mais, que é a segunda barra menos a terceira. Valores inventados."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Barro Bom, por ano</text><g transform="translate(14 46) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2l0 -4" /><path d="M12 2v2" /><path d="M9 12v9" /><path d="M15 12v9" /><path d="M5 16l4 -2" /><path d="M15 14l4 2" /><path d="M9 18h6" /><path d="M10 8v.01" /><path d="M14 8v.01" /></g><text x="46" y="64" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Licenças do assistente</text><text x="388" y="64" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">R$ 24 mil</text><rect x="14" y="76" width="374" height="26" rx="6" fill="#151d27"/><rect x="14" y="76" width="82" height="26" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="3s" begin="-0s" repeatCount="indefinite" path="M18 89L89.6 89"/></circle><g transform="translate(14 124) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="46" y="142" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Leitura reservada</text><text x="388" y="142" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">R$ 100 mil</text><rect x="14" y="154" width="374" height="26" rx="6" fill="#151d27"/><rect x="14" y="154" width="341" height="26" rx="6" fill="#332c12" stroke="#facc15" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-1s" repeatCount="indefinite" path="M18 167L349.02 167"/></circle><g transform="translate(14 202) scale(1)" fill="none" stroke="#b9c5d2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="46" y="220" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Leitura que já existia</text><text x="388" y="220" font-size="16" text-anchor="end" fill="#b9c5d2" font-weight="700">R$ 58 mil</text><rect x="14" y="232" width="374" height="26" rx="6" fill="#151d27"/><rect x="14" y="232" width="198" height="26" rx="6" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><path d="M14 278H388" stroke="#475569" stroke-width="2" stroke-dasharray="4 5"/><text x="200" y="306" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">preço real da ferramenta: R$ 66 mil</text></svg>
```

**Em uma frase:** a licença é o preço de escrever; o preço da mudança inclui alguém que a leu.

# imagine
## A copiadora da escola
A imagem da parte curta acerta no essencial. A máquina nova multiplica as provas aplicadas e não corrige nenhuma. A pilha aparece na mesa de quem já corrigia, e ninguém na secretaria a vê.

Ela também mostra de onde vem a cegueira. A copiadora tem nota fiscal. A noite da professora não tem.

A imagem engana em dois pontos. **A prova errada volta para um aluno; a mudança errada vai para todos.** Um engano de leitura em um sistema se repete sozinho, na velocidade em que o sistema trabalha. E **a professora não pode pedir à copiadora que confira nada**. Um time pode: parte do que hoje ocupa leitura tem resposta certa, e um programa verifica melhor. A separação entre as duas partes é metade do trabalho desta aula.

# preveja
## Quatro previsões do dia da assinatura
### "A leitura se ajusta sozinha"
Ela se ajusta, sim: fica mais rasa. Kaia Newman e colegas ouviram 24 pessoas e receberam 2.590 respostas em uma grande empresa de software com acesso amplo a IA. Quatro em cada dez disseram sentir pressão para revisar mais depressa em metade das vezes ou mais. Quase metade recebia, com essa frequência, mudanças grandes demais [@newman2026, p. 9]. Uma das pessoas entrevistadas resumiu o plano da chefia: contam com o que a máquina escreve em quarenta minutos, e a leitura não entra em conta nenhuma [@newman2026, p. 10].

São relatos, de uma empresa só, que também vende essas ferramentas. Eles descrevem o que as pessoas sentem, e não quantos defeitos passaram.

### "A máquina revisa o que a máquina escreve"
Ajuda em cada mudança e não resolve o conjunto. Na mesma pesquisa, usar IA na revisão não veio junto com menos dificuldade para acompanhar o volume [@newman2026, p. 3]. Em projetos abertos, a chegada de um revisor automático foi seguida de cerca de 10% mais mudanças por pessoa que mantém o projeto e 14% mais comentários por mudança [@xu2026, p. 14-15]. O manuscrito compara quem já tinha o revisor com quem ainda não tinha. O freio ficou mais leve, e o carro passou a andar mais.

### "Quem lê bastante fica bom nisso"
Pode ficar também mais complacente. Haoran Yu e colegas seguiram 400 pessoas que revisaram dez ou mais mudanças feitas por agentes, em projetos abertos. Entre as primeiras e as últimas revisões de cada uma, a aprovação subiu de 27,9% para 42,4%, e os comentários no código caíram 22% [@yu2026, p. 1-2]. O próprio grupo avisa que o código dos agentes pode ter melhorado no período. Nesse caso, aprovar mais seria o certo.

A dúvida é exatamente a que uma gerente tem. Vendo só a taxa de aprovação, ela não distingue confiança merecida de cansaço. Mais adiante há uma medida que distingue.

### "Reservar mais horas do que a conta pede é desperdício"
Parece sobra. É o que mantém a fila curta. A parte "Linha a linha" traz os números, e eles surpreendem quem planeja com 100% de ocupação.

# rodar
## Do sim de março à linha de junho
O caso é inventado, e os números também. Vai da aprovação da verba até o fim do trimestre seguinte.

```svg alt="Linha do tempo: verba em 2 de março, mudanças de 10 para 22 em abril, aprovação às 22h40 em 27 de maio, telefonema em 9 de junho, relato com um nome em 10 de junho, leitura no plano em 15 de junho e resultado em 4 de setembro" legenda="Leia de cima para baixo. A causa está nas duas primeiras paradas; o nome só aparece na quinta."
<svg viewBox="0 0 400 440" font-family="system-ui"><rect width="400" height="440" fill="#0f1419"/><path d="M104 34V406" stroke="#475569" stroke-width="3"/><text x="88" y="39" font-size="15" text-anchor="end" fill="#b9c5d2">2 mar</text><circle cx="104" cy="34" r="8" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><g transform="translate(126 21) scale(1.08)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -8" /><path d="M3 10l18 0" /><path d="M7 15l.01 0" /><path d="M11 15l2 0" /></g><text x="164" y="31" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">A verba sai</text><text x="164" y="51" font-size="15" text-anchor="start" fill="#b9c5d2">sem linha para a leitura</text><text x="88" y="101" font-size="15" text-anchor="end" fill="#b9c5d2">abril</text><circle cx="104" cy="96" r="8" fill="#facc15" stroke="#0f1419" stroke-width="2"/><g transform="translate(126 83) scale(1.08)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2l-8 4l8 4l8 -4l-8 -4" /><path d="M4 10l8 4l8 -4" /><path d="M4 18l8 4l8 -4" /><path d="M4 14l8 4l8 -4" /></g><text x="164" y="93" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">10 viram 22 por semana</text><text x="164" y="113" font-size="15" text-anchor="start" fill="#b9c5d2">as horas de leitura não mudam</text><text x="88" y="163" font-size="15" text-anchor="end" fill="#b9c5d2">27 mai</text><circle cx="104" cy="158" r="8" fill="#f472b6" stroke="#0f1419" stroke-width="2"/><g transform="translate(126 145) scale(1.08)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="164" y="155" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">Aprovada às 22h40</text><text x="164" y="175" font-size="15" text-anchor="start" fill="#b9c5d2">quatro minutos, nove na fila</text><text x="88" y="225" font-size="15" text-anchor="end" fill="#b9c5d2">9 jun</text><circle cx="104" cy="220" r="8" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><g transform="translate(126 207) scale(1.08)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="164" y="217" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Seu Natalino liga</text><text x="164" y="237" font-size="15" text-anchor="start" fill="#b9c5d2">61 laudos com a dose errada</text><text x="88" y="287" font-size="15" text-anchor="end" fill="#b9c5d2">10 jun</text><circle cx="104" cy="282" r="8" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><g transform="translate(126 269) scale(1.08)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="164" y="279" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">O relato diz um nome</text><text x="164" y="299" font-size="15" text-anchor="start" fill="#b9c5d2">e não diz as horas</text><text x="88" y="349" font-size="15" text-anchor="end" fill="#b9c5d2">15 jun</text><circle cx="104" cy="344" r="8" fill="#34d399" stroke="#0f1419" stroke-width="2"/><g transform="translate(126 331) scale(1.08)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="164" y="341" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">A leitura entra no plano</text><text x="164" y="361" font-size="15" text-anchor="start" fill="#b9c5d2">19 horas, quatro nomes</text><text x="88" y="411" font-size="15" text-anchor="end" fill="#b9c5d2">4 set</text><circle cx="104" cy="406" r="8" fill="#34d399" stroke="#0f1419" stroke-width="2"/><g transform="translate(126 393) scale(1.08)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="164" y="403" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Doze semanas depois</text><text x="164" y="423" font-size="15" text-anchor="start" fill="#b9c5d2">nada aprovado depois das 19h</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="9s" begin="-0s" repeatCount="indefinite" path="M104 34L104 406"/></circle></svg>
```

**2 de março.** Ludmila, a diretora, aprova o assistente: oito licenças, R\$ 24 mil por ano. O pedido de Damiana promete "até 40% mais entregas". Ludmila repete o número aos sócios na mesma semana.

**Abril.** As mudanças vão de 10 para 22 por semana. A leitura continua com Epitácio, que escreveu o cálculo das recomendações e lê quase tudo, e com Zoraide, que ajuda quando dá. No plano do trimestre não há uma linha sobre isso. Damiana notou e pensou: "eles estão dando conta".

**27 de maio, 22h40.** Epitácio aprova uma mudança no laudo de áreas pequenas. Leva quatro minutos. Anota em um papel: "olhar melhor a unidade". Há outras nove esperando.

**9 de junho.** Seu Natalino, que planta verduras em menos de meio hectare, liga para perguntar se é isso mesmo. O laudo manda aplicar duas toneladas de calcário. O número era por hectare. A mudança o imprimiu como se fosse o total para a horta dele, duas vezes e meia a dose certa. Saíram 61 laudos assim, e 14 pessoas já tinham comprado.

**10 de junho.** Damiana escreve o relato para Ludmila. Uma frase diz: "a mudança foi revisada e aprovada por Epitácio". É verdade. Ela envia com cópia para o time.

**11 de junho.** Epitácio pede dez minutos. "Quero sair da revisão. Faço qualquer outra coisa. Só quero voltar a ter um trabalho que acaba."

### A noite em que ela fez a conta
Damiana abriu a proposta de março para se defender e encontrou o próprio erro. O ganho estava lá, com 40% em negrito. A leitura não aparecia nem como risco. Ela somou o que faltava.

Dez mudanças por semana, a 50 minutos cada, eram oito horas e vinte. Vinte e duas são dezoito horas e vinte. Epitácio tinha seis horas livres por semana, e Zoraide, quatro. **Faltavam mais de oito horas toda semana, desde abril.** Não era cansaço de uma pessoa. Era um buraco que ela tinha criado e que só ela podia ter visto.

### O que foi dito na sala
Na sexta, 12 de junho, ela leva três folhas a Ludmila. A primeira frase corrige o relato: "Eu escrevi que Epitácio aprovou. Faltou escrever que eu dei aos dois dez horas de leitura para um trabalho de dezoito."

"Então contratamos outra pessoa como ele", diz Ludmila.

"Leva uns seis meses para alguém ler essa parte sozinho. E eu preciso de horas na segunda-feira."

"Eu falei em 40% para os sócios."

"Entregamos mais, e 61 laudos foram parte disso. Posso lhe dar um número que se sustenta. Ele é menor."

Ludmila pergunta quanto custa. Damiana mostra a terceira folha: 19 horas por semana, R\$ 100 mil por ano, quatro vezes a licença. Silêncio. "Isso já estava acontecendo?", pergunta a diretora. "Uma parte, sim. À noite, sem nota fiscal."

### As opções, com o que cada uma piora
| Saída | O que resolve | O que piora |
|---|---|---|
| Devolver as licenças | A fila para de crescer | Perde-se o que funcionou; quem já usa por conta própria continua, escondido |
| Deixar o revisor automático aprovar as pequenas | Libera horas já | A mudança do calcário tinha onze linhas |
| Contratar uma leitora experiente | Resolve por anos | Seis meses até render, com horas de Epitácio para ensinar |
| Pôr leitura no plano: classes, horas, nomes, e tirar um projeto | Começa na segunda | O aplicativo dos técnicos de campo passa de agosto para outubro |

Escolheram a quarta e abriram a terceira para o ano seguinte. Ludmila ficou com a parte que só ela podia fazer: contar aos técnicos de campo que o aplicativo atrasaria, e por quê.

### O que ninguém previu
**A etiqueta virou negociação.** Cada mudança passou a ter uma classe, e a mais exigente demora mais. Na quinta semana, Zoraide notou três mudanças de dose marcadas como "tela". Ninguém mentiu: quem escreve tem pressa e enxerga o próprio trabalho como pequeno. Desde então, um programa propõe a classe pelo arquivo tocado, e quem lê pode subi-la. Quem escreve não pode descê-la.

**Quem mais escrevia aprendeu lendo.** Wendel, o campeão de entregas, recebeu quatro horas semanais de leitura e reclamou. Na terceira semana, disse: "não dá para ler o que eles mandam". Eram mudanças feitas como as dele. As suas encolheram sem que ninguém pedisse.

### O resultado, e quem pagou
Doze semanas depois, em 4 de setembro, chegavam 17 mudanças por semana, e não 22. Nenhuma aprovação tinha saído depois das 19h. Um erro tinha chegado a clientes, contra três nas doze semanas anteriores. Damiana mostrou esses números com uma ressalva escrita: três contra um pode ser acaso.

**Quem ganhou.** Agricultores com um laudo lido por duas pessoas. Epitácio, que voltou a ter fim de tarde. Kelly, que chegou há um ano e agora lê telas sozinha.

**Quem perdeu.** Os técnicos de campo, que esperaram dois meses. Wendel, que deixou de ser o primeiro da lista. Ludmila, que voltou aos sócios com um número menor. E Epitácio perdeu também algo de que gostava: ser a única pessoa que podia dizer sim.

**O sinal de que é hora de mudar.** Duas semanas seguidas com mais de 85% das horas de leitura ocupadas. É antes de a fila aparecer.

# linhas
## A folha de leitura do trimestre
Cabe em uma página e vai junto com o pedido de verba. A primeira metade diz o que chega. A segunda, quem lê.

| Classe | O que cai aqui | Por semana | Leitura | Horas |
|---|---|---|---|---|
| **A** | Dose, preço, acesso, dado de gente | 4 | Duas pessoas, em separado, 60 min cada | 8h |
| **B** | Telas, cadastros, relatórios internos | 10 | Uma pessoa, 35 min | 5h50 |
| **C** | Texto, cor, documento, teste acrescentado | 8 | Programa confere; uma pessoa lê 1 em cada 4, 15 min | 30 min |
| **Soma** | | 22 | | **14h20** |

Compare com a leitura igual para tudo: 22 vezes 50 minutos, ou 18h20. A folha gasta menos horas e põe **mais** atenção onde o erro machuca.

Agora os nomes. São 19 horas reservadas, para 14h20 de trabalho previsto.

| Quem lê | Horas por semana | Classes | Quem substitui |
|---|---|---|---|
| Epitácio | 6 | A e B | Zoraide |
| Zoraide | 5 | A e B | Epitácio |
| Kelly | 4 | B; A em dupla a partir da sétima semana | Wendel |
| Wendel | 4 | B e C | Kelly |

E a linha que torna a folha verdadeira: **o que sai do plano.** O aplicativo dos técnicos vai para outubro. Sem essa linha, as 19 horas são uma intenção somada a uma semana que já estava cheia.

## Três peneiras, e a gerência escolhe a malha
Na prática da autora, a conferência se divide de propósito. O **programa** fica com o que tem uma resposta: formato, teste que falta, unidade sem nome. O **agente** fica com leitura larga e paciente, como comparar cada arquivo com cada regra da casa. A **pessoa** fica com o que ninguém escreveu: devíamos fazer isto? Quem é afetado? O que seu Natalino vai entender?

```svg alt="Três peneiras empilhadas, cada uma mais estreita: programa, agente e pessoa. Embaixo, alguém responde" legenda="A malha abre de cima para baixo. O que tem resposta certa para na primeira; a pessoa recebe menos coisas e as mais difíceis."
<svg viewBox="0 0 400 440" font-family="system-ui"><rect width="400" height="440" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#b9c5d2">22 mudanças por semana</text><rect x="12.0" y="38" width="376" height="74" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><g transform="translate(24.0 61) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 8l-4 4l4 4" /><path d="M17 8l4 4l-4 4" /><path d="M14 4l-4 16" /></g><text x="64.0" y="62" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Programa</text><text x="64.0" y="83" font-size="15" text-anchor="start" fill="#e6edf3">o que tem uma resposta</text><text x="64.0" y="102" font-size="15" text-anchor="start" fill="#b9c5d2">formato, unidade, teste que falta</text><circle cx="26" cy="124" r="2" fill="#6aaeff"/><circle cx="36" cy="124" r="2" fill="#6aaeff"/><circle cx="46" cy="124" r="2" fill="#6aaeff"/><circle cx="56" cy="124" r="2" fill="#6aaeff"/><circle cx="66" cy="124" r="2" fill="#6aaeff"/><circle cx="76" cy="124" r="2" fill="#6aaeff"/><circle cx="86" cy="124" r="2" fill="#6aaeff"/><circle cx="96" cy="124" r="2" fill="#6aaeff"/><circle cx="106" cy="124" r="2" fill="#6aaeff"/><circle cx="116" cy="124" r="2" fill="#6aaeff"/><circle cx="126" cy="124" r="2" fill="#6aaeff"/><circle cx="136" cy="124" r="2" fill="#6aaeff"/><circle cx="146" cy="124" r="2" fill="#6aaeff"/><circle cx="156" cy="124" r="2" fill="#6aaeff"/><circle cx="166" cy="124" r="2" fill="#6aaeff"/><circle cx="176" cy="124" r="2" fill="#6aaeff"/><circle cx="186" cy="124" r="2" fill="#6aaeff"/><circle cx="196" cy="124" r="2" fill="#6aaeff"/><circle cx="206" cy="124" r="2" fill="#6aaeff"/><circle cx="216" cy="124" r="2" fill="#6aaeff"/><circle cx="226" cy="124" r="2" fill="#6aaeff"/><circle cx="236" cy="124" r="2" fill="#6aaeff"/><circle cx="246" cy="124" r="2" fill="#6aaeff"/><circle cx="256" cy="124" r="2" fill="#6aaeff"/><circle cx="266" cy="124" r="2" fill="#6aaeff"/><circle cx="276" cy="124" r="2" fill="#6aaeff"/><circle cx="286" cy="124" r="2" fill="#6aaeff"/><circle cx="296" cy="124" r="2" fill="#6aaeff"/><circle cx="306" cy="124" r="2" fill="#6aaeff"/><circle cx="316" cy="124" r="2" fill="#6aaeff"/><circle cx="326" cy="124" r="2" fill="#6aaeff"/><circle cx="336" cy="124" r="2" fill="#6aaeff"/><circle cx="346" cy="124" r="2" fill="#6aaeff"/><circle cx="356" cy="124" r="2" fill="#6aaeff"/><circle cx="366" cy="124" r="2" fill="#6aaeff"/><circle cx="376" cy="124" r="2" fill="#6aaeff"/><path d="M200 132L200 141" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 150L194 139L206 139z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.6s" begin="-0.0s" repeatCount="indefinite" path="M200 128L200 144"/></circle><rect x="50.0" y="152" width="300" height="74" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2.5"/><g transform="translate(62.0 175) scale(1.17)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2l0 -4" /><path d="M12 2v2" /><path d="M9 12v9" /><path d="M15 12v9" /><path d="M5 16l4 -2" /><path d="M15 14l4 2" /><path d="M9 18h6" /><path d="M10 8v.01" /><path d="M14 8v.01" /></g><text x="102.0" y="176" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">Agente</text><text x="102.0" y="197" font-size="15" text-anchor="start" fill="#e6edf3">leitura larga</text><text x="102.0" y="216" font-size="15" text-anchor="start" fill="#b9c5d2">cada arquivo, cada regra</text><circle cx="64" cy="238" r="3.5" fill="#c084fc"/><circle cx="82" cy="238" r="3.5" fill="#c084fc"/><circle cx="100" cy="238" r="3.5" fill="#c084fc"/><circle cx="118" cy="238" r="3.5" fill="#c084fc"/><circle cx="136" cy="238" r="3.5" fill="#c084fc"/><circle cx="154" cy="238" r="3.5" fill="#c084fc"/><circle cx="172" cy="238" r="3.5" fill="#c084fc"/><circle cx="190" cy="238" r="3.5" fill="#c084fc"/><circle cx="208" cy="238" r="3.5" fill="#c084fc"/><circle cx="226" cy="238" r="3.5" fill="#c084fc"/><circle cx="244" cy="238" r="3.5" fill="#c084fc"/><circle cx="262" cy="238" r="3.5" fill="#c084fc"/><circle cx="280" cy="238" r="3.5" fill="#c084fc"/><circle cx="298" cy="238" r="3.5" fill="#c084fc"/><circle cx="316" cy="238" r="3.5" fill="#c084fc"/><circle cx="334" cy="238" r="3.5" fill="#c084fc"/><path d="M200 246L200 255" fill="none" stroke="#b9c5d2" stroke-width="2.5"/><path d="M200 264L194 253L206 253z" fill="#b9c5d2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.6s" begin="-0.5s" repeatCount="indefinite" path="M200 242L200 258"/></circle><rect x="88.0" y="266" width="224" height="74" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><g transform="translate(100.0 289) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="140.0" y="290" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Pessoa</text><text x="140.0" y="311" font-size="15" text-anchor="start" fill="#e6edf3">o que falta</text><text x="140.0" y="330" font-size="15" text-anchor="start" fill="#b9c5d2">quem é afetado?</text><circle cx="102" cy="352" r="5" fill="#facc15"/><circle cx="132" cy="352" r="5" fill="#facc15"/><circle cx="162" cy="352" r="5" fill="#facc15"/><circle cx="192" cy="352" r="5" fill="#facc15"/><circle cx="222" cy="352" r="5" fill="#facc15"/><circle cx="252" cy="352" r="5" fill="#facc15"/><circle cx="282" cy="352" r="5" fill="#facc15"/><path d="M200 360L200 375" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M200 384L194 373L206 373z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.6s" begin="-0s" repeatCount="indefinite" path="M200 358L200 378"/></circle><rect x="100" y="384" width="200" height="42" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(110 393) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="144" y="411" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">alguém responde</text></svg>
```

**Por que funciona.** Gente que tenta ler tudo o que a máquina escreve lê mal tudo. **O preço** é manter as duas primeiras peneiras, que também quebram. **Quando não usar:** mudança curta em assunto delicado, leia inteira; e quem está aprendendo também lê inteira.

A ideia de dar atenção desigual foi testada onde o custo do erro é alto. No rastreamento de câncer de mama, o padrão no Reino Unido e na Suécia é que duas pessoas leiam cada exame. Um ensaio sueco sorteou mulheres entre esse padrão e um arranjo em que a IA indicava o risco, e o risco decidia se uma ou duas pessoas liam. Na análise com 80.033 participantes, a carga de leitura caiu 44,3%, e foram achados mais cânceres, cerca de 1 a mais por mil. Conhecemos o ensaio pelo relato de outro estudo, feito na Escócia, que avaliou 17 arranjos com 10.889 mulheres e estimou até 31% de carga a menos no arranjo principal [@devries2026, p. 484]. Parte dos arranjos escoceses foi simulada, e a equipe inclui gente da empresa que fez o programa.

O que atravessa para o laboratório de solo é modesto. Atenção desigual pode funcionar quando a **separação** é boa e foi medida. Nos hospitais, ela foi testada com dezenas de milhares de casos. A de Damiana é um palpite razoável, conferido por amostra. Por isso a classe C ainda tem uma leitura em cada quatro.

**Em uma frase:** a classe é uma aposta sobre dano, e aposta se confere.

## Por que 19 horas para 14 de trabalho
As mudanças não chegam em fila indiana. Vêm sete na segunda e nenhuma na quarta. Quem reserva exatamente as horas da conta terá fila sempre, porque a hora vazia da quarta não volta para atender a segunda.

O modelo mais simples de fila dá a medida. Se $\rho$ é a parte ocupada das horas, o número médio de mudanças paradas ou em leitura é [@adan2015, p. 32]

$$ E(L) = \frac{\rho}{1 - \rho} $$

| Parte das horas ocupada | Mudanças à espera ou em leitura, em média |
|---|---|
| 60% | 1,5 |
| 75% | 3 |
| 85% | 5,7 |
| 95% | 19 |

```svg alt="Curva que sobe devagar até 75% de ocupação e dispara depois de 85%: 1,5 mudança com 60%, 3 com 75%, 5,7 com 85% e 19 com 95%" legenda="Compare a distância entre 75% e 95% no eixo de baixo com a altura da curva. A faixa vermelha começa no alerta de Damiana."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">A fila cresce antes de as horas acabarem</text><path d="M30.0 236H384M30.0 236V44" stroke="#64748b" stroke-width="2" fill="none"/><rect x="240" y="44" width="60" height="192" fill="#332c12"/><rect x="300" y="44" width="84" height="192" fill="#3f2529"/><polyline points="30.0 229.3 36.0 229.1 42.0 228.8 48.0 228.5 54.0 228.1 60.0 227.8 66.0 227.5 72.0 227.1 78.0 226.8 84.0 226.4 90.0 226.0 96.0 225.6 102.0 225.2 108.0 224.7 114.0 224.3 120.0 223.8 126.0 223.3 132.0 222.7 138.0 222.2 144.0 221.6 150.0 221.0 156.0 220.4 162.0 219.7 168.0 219.0 174.0 218.2 180.0 217.4 186.0 216.6 192.0 215.7 198.0 214.8 204.0 213.7 210.0 212.7 216.0 211.5 222.0 210.3 228.0 209.0 234.0 207.5 240.0 206.0 246.0 204.3 252.0 202.5 258.0 200.5 264.0 198.4 270.0 196.0 276.0 193.4 282.0 190.4 288.0 187.2 294.0 183.5 300.0 179.3 306.0 174.6 312.0 169.1 318.0 162.7 324.0 155.1 330.0 146.0 336.0 134.9 342.0 121.0 348.0 103.1 354.0 79.3 360.0 46.0" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="150.0" cy="221.0" r="7" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="143.99999999999997" y="213.0" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">1,5</text><circle cx="240.0" cy="206.0" r="7" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="231.99999999999997" y="198" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">3</text><circle cx="300.0" cy="179.0" r="7" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="289.99999999999994" y="171.0" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">5,7</text><circle cx="360.0" cy="46.0" r="7" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="347.99999999999994" y="38" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">19</text><text x="149.99999999999997" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">60%</text><text x="239.99999999999997" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">75%</text><text x="359.99999999999994" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">95%</text><text x="299.99999999999994" y="256" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">85%</text><text x="200" y="282" font-size="15" text-anchor="middle" fill="#b9c5d2">parte das horas de leitura ocupada</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="6s" repeatCount="indefinite" path="M30.0 229.3L48.0 228.5L66.0 227.5L84.0 226.4L102.0 225.2L120.0 223.8L138.0 222.2L156.0 220.4L174.0 218.2L192.0 215.7L210.0 212.7L228.0 209.0L246.0 204.3L264.0 198.4L282.0 190.4L300.0 179.3L318.0 162.7L336.0 134.9L354.0 79.3"/></circle></svg>
```

De 75% para 95%, a ocupação sobe um pouco mais de um quarto, e a fila fica seis vezes maior. É por isso que o sinal de alerta de Damiana está em 85%: ali a curva começa a empinar.

O modelo supõe chegadas ao acaso, uma leitora de cada vez e durações muito variáveis. O time real é diferente, e a tabela serve como forma, não como previsão. O que ela sustenta é uma escolha: **a folga é parte do pedido, e precisa ser defendida em voz alta**. Uma diretora olhará para as quase cinco horas de sobra e perguntará por que não viram projeto. A resposta é esta tabela.

O que fazer na hora que sobra também se combina antes: transformar em programa a correção que se repetiu, ou sentar com Kelly. Nunca "adiantar" uma mudança nova.

## Formar quem lê é um investimento com conta
Epitácio era o único que conhecia as doses. Kelly levou seis semanas para ler telas sozinha. Cada semana custou quatro horas dela e duas dele: 36 horas no total, ou R\$ 3.960, a R\$ 110 por hora. Dali em diante, ela devolve quatro horas por semana. Em nove semanas, o time recuperou as horas.

Repare no que a conta omite: durante a formação, Epitácio lê **menos**. A fila piora antes de melhorar, e é nesse vale que muita chefia desiste. Diga a data do vale antes de entrar nele.

A pesquisa apoia a ideia de usar a própria leitura para espalhar conhecimento. Fahimeh Hajari e colegas simularam, com a história de projetos reais, um jeito de distribuir revisões: vão a quem conhece o assunto e está com pouca carga, exceto quando só uma pessoa conhece o arquivo, e então vão a outra. Os arquivos em risco de ficar sem ninguém que os conheça caíram 28%, e a concentração de carga, 12% [@hajari2023, p. 1]. É simulação, e o resultado de um time depende de a segunda pessoa ter horas. No Brasil, uma dissertação da Universidade Federal do Rio Grande do Sul combinou dados de repositório e entrevistas e concluiu que a organização dos times pesa de modo significativo na revisão, e não só o código [@santos2021]. Lemos o resumo.

## Duas leituras separadas dizem quanto escapou
A classe A pede duas pessoas **sem que uma veja os comentários da outra**. Isso custa oito horas por semana. Compra duas coisas: mais problemas achados e uma medida que nenhum painel dá.

Em um mês, nas mudanças da classe A, Epitácio achou 6 problemas, e Zoraide, 5. Três eram os mesmos. Zoraide achou 3 dos 6 de Epitácio, ou seja, metade do que se sabia que existia. Se ela acha metade de tudo, os 5 dela são metade do total. Então havia uns 10.

$$ \text{total estimado} = \frac{6 \times 5}{3} = 10 $$

Os dois juntos acharam $6 + 5 - 3 = 8$. **Uns dois passaram pelos dois.** Biólogos usam o mesmo raciocínio para contar peixes em um lago: marcam alguns, soltam, pescam de novo e veem quantos voltam marcados.

```svg alt="Dois círculos que se cruzam. Três problemas só de Epitácio, três dos dois, dois só de Zoraide e dois pontos tracejados do lado de fora, que ninguém viu" legenda="Quanto menor o cruzamento, maior a parte que ficou do lado de fora. Os dois pontos tracejados são estimados."
<svg viewBox="0 0 400 324" font-family="system-ui"><rect width="400" height="324" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">O que dois leitores acharam em um mês</text><rect x="10" y="38" width="380" height="206" rx="12" fill="#151d27" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 6"/><circle cx="152" cy="140" r="84" fill="#6aaeff" fill-opacity=".18" stroke="#6aaeff" stroke-width="2.5"/><circle cx="238" cy="140" r="76" fill="#f472b6" fill-opacity=".18" stroke="#f472b6" stroke-width="2.5"/><g transform="translate(112 68) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><g transform="translate(254 76) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><circle cx="98" cy="128" r="8" fill="#6aaeff"/><circle cx="120" cy="160" r="8" fill="#6aaeff"/><circle cx="98" cy="186" r="8" fill="#6aaeff"/><circle cx="192" cy="112" r="8" fill="#34d399"/><circle cx="204" cy="146" r="8" fill="#34d399"/><circle cx="188" cy="176" r="8" fill="#34d399"/><circle cx="284" cy="132" r="8" fill="#f472b6"/><circle cx="268" cy="172" r="8" fill="#f472b6"/><circle cx="346" cy="196" r="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="4 3"><animate attributeName="opacity" dur="3s" begin="-0s" repeatCount="indefinite" values="1;.35;1"/></circle><circle cx="352" cy="96" r="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="4 3"><animate attributeName="opacity" dur="3s" begin="-1.5s" repeatCount="indefinite" values="1;.35;1"/></circle><text x="20" y="62" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Epitácio: 6</text><text x="380" y="62" font-size="15" text-anchor="end" fill="#f472b6" font-weight="700">Zoraide: 5</text><rect x="14" y="258" width="90" height="54" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="59" y="279" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">3</text><text x="59" y="301" font-size="15" text-anchor="middle" fill="#e6edf3">só ele</text><rect x="108" y="258" width="90" height="54" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="153" y="279" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">3</text><text x="153" y="301" font-size="15" text-anchor="middle" fill="#e6edf3">os dois</text><rect x="202" y="258" width="90" height="54" rx="9" fill="#3a1f31" stroke="#f472b6" stroke-width="2"/><text x="247" y="279" font-size="18" text-anchor="middle" fill="#f472b6" font-weight="700">2</text><text x="247" y="301" font-size="15" text-anchor="middle" fill="#e6edf3">só ela</text><rect x="296" y="258" width="90" height="54" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="341" y="279" font-size="18" text-anchor="middle" fill="#fb8b8b" font-weight="700">2?</text><text x="341" y="301" font-size="15" text-anchor="middle" fill="#e6edf3">ninguém</text></svg>
```

::: limite O que essa conta não diz
Ela supõe que as duas leituras são independentes e que todo problema tem a mesma chance de ser achado. Problemas difíceis escapam dos dois, e o total verdadeiro costuma ser maior. Com números tão pequenos, 10 pode ser 9 ou 15. Use para o conjunto do mês, nunca por mudança nem por pessoa. No dia em que virar nota de alguém, os dois combinarão os achados no corredor, e a medida acaba.
:::

Aqui está a resposta à dúvida da parte "Preveja". Se a aprovação sobe e a sobreposição continua alta, a confiança pode ser merecida. Se a aprovação sobe e cada um passa a achar coisas que o outro nem viu, a atenção está rala.

## Uma lente por leitor
Na prática da autora, quem revisa recebe poucas perguntas, e não "veja se está tudo certo". Na classe A do Barro Bom, Epitácio lê com uma: **a conta está certa para o menor e o maior caso?** Zoraide lê com outra: **o que a pessoa que recebe vai entender?** O erro de maio passaria pela primeira pergunta e pararia na segunda.

**Por que funciona:** com muitas perguntas ao mesmo tempo, a primeira é bem feita, e as outras são folheadas. **O preço:** a sobreposição entre os dois diminui de propósito, e a conta da seção anterior perde força. Escolha: em um mês por trimestre, os dois leem com a mesma lente, para medir. **Quando não usar:** em mudança curta, cada leitor extra só acrescenta custo. O número de lentes é escolha da autora, sem estudo que o fixe.

## O preço em dinheiro, para quem decide em dinheiro
Na prática da autora, nada pago roda sem estimativa, e gasto que se repete tem dono, valor e jeito de parar. O erro comum é esquecer que **revisar também custa, em horas de gente**. A folha que Damiana levou em junho tinha quatro linhas, com a hora a R\$ 110:

- **a ferramenta:** R\$ 24.000 por ano;
- **a leitura reservada:** 19 horas por 48 semanas, R\$ 100.320;
- **a leitura que já existia antes da ferramenta,** com a mesma folga: 11 horas por semana, R\$ 58.080;
- **o que a ferramenta acrescentou:** R\$ 42.240 de leitura. O preço verdadeiro dela é R\$ 66.240, e não R\$ 24.000.

A terceira linha é a honesta. Sem ela, a gerente atribui à IA um custo que sempre existiu e perde a discussão quando alguém perceber. Com ela, a pergunta muda de "a IA é cara?" para "o que ela trouxe vale 66 mil?". Pode valer. Agora dá para discutir.

**Quando não usar esta conta:** para justificar um corte de pessoas. Hora de leitura não é sobra de outra coisa, e quem lê sabe quando está virando número.

## O que não conta na avaliação deixa de ser feito
Se a conversa anual fala de entregas, ler é o que cada um faz pelos outros às próprias custas. A ciência conhece bem esse arranjo. Balazs Aczel e colegas estimaram que, em 2020, pesquisadoras e pesquisadores gastaram mais de 100 milhões de horas revisando artigos dos outros, trabalho que quase nunca entra em custo algum [@aczel2021]. A conta usa seis horas por revisão, um número declarado por quem revisa, e o grupo avisa que é aproximada. Serve pelo retrato: um sistema inteiro apoiado em horas que ninguém lança.

Na empresa estudada por Newman, incentivo à revisão por parte da chefia foi lembrado por 16% das pessoas entre as duas ações mais úteis. Pôr mais gente ou mais horas, por 11%. Pedir que quem escreve releia antes de enviar ficou em primeiro, com 27% [@newman2026, p. 17]. São opiniões sobre utilidade, e não efeito medido, como o próprio texto diz [@newman2026, p. 20]. E a ordem importa para uma gerente: **a ação mais lembrada não custa verba nenhuma**. Damiana a adotou no mesmo dia. Mudança que o autor não consegue explicar volta sem leitura.

O que ela escreveu na expectativa de cada pessoa do time, para o semestre: "lê as horas combinadas, e quem recebeu a sua leitura diz que ela ajudou". Não escreveu quantidade. Contar leituras produz carimbos, e [aula:prodindividual] mostra por quê.

## Quatro sinais que chegam antes da fila
A fila é o último sinal. Antes dela há outros, e todos passam pela mesa da gerência.

- **O horário.** Aprovações depois das 19h, ou no domingo. Procure o horário da semana, e não o de uma pessoa.
- **O silêncio na mudança.** Aprovada sem nenhuma pergunta, três vezes seguidas, em assunto da classe A. Pode ser que esteja ótima. Leia uma.
- **A frase "estou dando conta".** Quem diz isso costuma estar no limite. Pergunte o que a pessoa deixou de fazer para dar conta.
- **O nome que se repete.** Se uma pessoa aparece em mais da metade das aprovações, as férias dela já são um risco do plano.

O primeiro tem outro lado. Leitura às 22h40 é trabalho às 22h40, mesmo sem ninguém ter pedido. Como isso se registra e se compensa depende do contrato e da função, e é conversa com o RH e o jurídico; a jornada e os seus limites estão em [aula:sustentavel]. À gerência cabe a parte de antes: não montar um plano que só fecha se alguém trabalhar à noite. Damiana escreveu na folha, embaixo das horas: "leitura não se faz depois das 19h; se não coube, a mudança espera, e eu aviso quem espera".

O preço apareceu na segunda semana. Uma correção de tela ficou dois dias parada, e um atendente reclamou com Ludmila. A regra só valeu a partir da resposta dela: "eu sei, e foi combinado".

## A folha em branco
| Classe | O que cai aqui | Por semana | Como se lê | Minutos | Horas |
|---|---|---|---|---|---|
| A | | | | | |
| B | | | | | |
| C | | | | | |

```
Horas de leitura previstas: ____. Reservadas: ____. Ocupação: ____% (até 75%).
Quem lê, e quantas horas: ____. Quem substitui: ____.
Quem está aprendendo a ler, o quê, e até quando: ____.
O que sai do plano para isto caber: ____. Quem avisa quem perde: ____.
Preço por ano. Ferramenta: ____. Leitura que já existia: ____. Leitura a mais: ____.
Quem diz a classe de uma mudança: ____. Quem pode subir: ____.
Sinal para rever antes da data: ____. Data: ____.
```

## Quem faz o quê, e o que ninguém faz pelo outro
| | Faz | Não faz pelo outro |
|---|---|---|
| **Quem escreve** | Relê, explica qualquer linha, manda um assunto por vez | Não escolhe quem o lê nem baixa a classe |
| **Quem lê** | Diz o que viu e o que não olhou; avisa quando as horas acabam | Não estica a noite para salvar a data |
| **Tech lead** | Escolhe a lente, ensina, transforma correção repetida em programa | Não inventa horas que o plano não tem |
| **Gerência** | Reserva, tira algo do plano, forma leitores, defende a folga | Não decide se a mudança está boa |
| **Diretoria** | Paga a leitura junto com a ferramenta; conta a quem perdeu | Não pede exceção direto a quem lê |

# quebre
## O nome certo na frase errada
Volte ao dia 10 de junho. "A mudança foi revisada e aprovada por Epitácio." Cada palavra é verdadeira, e a frase mente.

Ela põe a causa no último gesto. Quem lê conclui que alguém foi descuidado, e a solução parece ser trocar a pessoa, treiná-la ou cobrá-la. A frase inteira seria: "a mudança foi aprovada em quatro minutos, às 22h40, por alguém com seis horas de leitura e trabalho para mais do que o dobro".

**Os interesses, com generosidade.** Damiana tinha uma hora para escrever e queria mostrar que o processo existia. Não estava se escondendo, e o efeito foi o mesmo. Ludmila queria saber se podia confiar no próximo laudo. Epitácio leu o relato no celular, na fila do mercado, e entendeu que a casa tinha encontrado o culpado. O papel com "olhar melhor a unidade" ainda estava no bolso dele.

O que ela podia fazer no dia 11:

- **Explicar em particular que não quis dizer aquilo.** Acalma um pouco. O texto com o nome dele continua na caixa de oito pessoas.
- **Mandar uma correção seca.** "Onde se lê aprovado por, leia-se aprovado pelo time." Protege o nome e esconde a causa. Ninguém aprende que faltavam horas.
- **Corrigir com a causa e com o próprio nome.** "Meu relato de ontem disse quem aprovou e não disse em que condições. Desde abril havia mais que o dobro de leitura para as mesmas horas, e isso é decisão minha. Na sexta levo a Ludmila a proposta de horas." Custa a ela a imagem que o primeiro texto protegia.

Ela mandou a terceira, para as mesmas pessoas. Epitácio respondeu com uma palavra: "certo". Não voltou atrás no pedido naquele dia. Voltou duas semanas depois, quando viu o próprio nome na folha com seis horas ao lado, e não catorze.

::: exercicio Reescreva o relato
Uma mudança aprovada por Rosália, às 6h10 de um domingo, trocou o endereço de entrega de 40 pedidos. Ela revisa por três times. O diretor pede, em duas linhas, "o que aconteceu e quem aprovou". Escreva a resposta e a mensagem que você manda a Rosália **antes** dela.
:::
::: solucao
Ao diretor: "Quarenta pedidos foram para o endereço antigo por uma mudança aprovada no domingo, às 6h10, por alguém que revisa por três times. Os pedidos já foram corrigidos; na quarta eu trago quantas horas de leitura faltam e o que proponho tirar." A Rosália: "Vou contar ao diretor o que houve. Escrevi que faltam horas, e não o seu nome. Se ele perguntar, digo que foi você e digo o resto junto. Quer ler antes?"

**Correção, de 0 a 5.** Diz o efeito e o que já foi feito (1). Põe a condição junto do ato (1). Não esconde que houve aprovação, nem mente se perguntarem o nome (1). Fala com ela antes (1). Traz data e proposta que dependem da gerência (1). Zera quem responde só o nome.
:::

**Em uma frase:** quem assina o plano assina as condições em que alguém disse sim.

## Quatro jeitos de pôr a leitura no plano e continuar sem ler
**A linha sem subtração.** Dezenove horas entram, e nada sai. Na segunda semana, a leitura voltou para a noite, agora com autorização.

**A cota.** "Cada pessoa revisa cinco por semana." Todo mundo escolhe as cinco mais curtas, e a mudança da dose fica para sexta.

**A equipe de leitura.** Quem lê só lê. Parece eficiente. Em meses, quem escreve para de se importar, e quem lê para de conhecer o que mudou no campo. As horas precisam estar em muitas mãos, com desigualdade justa.

**A classe que só desce.** Toda exceção é para menos. Olhe a lista de classes trocadas no mês: se nenhuma subiu, a etiqueta está nas mãos de quem tem pressa.

## Quem fica do lado de fora da conta
Sebastian Baltes e colegas leram 1.154 mensagens em que profissionais discutem o excesso de material de baixa qualidade feito com IA. Descrevem a situação como a de um bem comum: o ganho é de quem envia, e o custo cai em quem revisa e em quem mantém [@baltes2026, p. 1-3]. São pessoas que procuraram um fórum para reclamar, e isso puxa o retrato para baixo. O mecanismo combina com o Barro Bom: Wendel recebia elogio por mudança enviada, e nenhuma linha do elogio dizia quem a leu.

Projetos abertos, sem chefia nem verba, tiveram de resolver isso com regras. Em 67 deles, Wenhao Yang e colegas encontraram, entre doze estratégias, limites para quantas mudanças uma pessoa pode ter abertas ao mesmo tempo. O texto nota o preço: a espera passa para quem contribui, sobretudo para quem está chegando [@yang2026, p. 1 e 9]. Vale para você. Quando a leitura é escassa, quem espera mais é quem tem menos nome no time. Olhe, uma vez por mês, **de quem** são as mudanças mais velhas da fila.

E há uma perda que não aparece em defeito nenhum. Em uma leitura de 76 textos de profissionais, a equipe de Theocharis Tavantzis registra a preocupação de que o time deixe de entender o próprio sistema, por trás de testes verdes. Uma das defesas citadas é não aceitar mudança que alguém não consiga explicar [@tavantzis2026, p. 1 e 7]. São textos de blog em sua maioria, sem medida. Para a gerência, a tradução é uma pergunta de plantão: se Epitácio estiver de férias, quem explica a dose?

## Quando não usar esta folha
- **Time de duas ou três pessoas** que conversam o dia inteiro. Uma frase no plano resolve: "metade da quarta é leitura".
- **Exploração com data para morrer.** Protótipo que não chega a ninguém não precisa de classe A.
- **Quando a fila já está grande.** Primeiro pare de aumentá-la; a folha evita a próxima.
- **Quando o problema é o desenho.** Se toda mudança toca a dose, o que falta é separar a dose do resto, e isso é conversa com quem lidera a técnica.

# agora
## As conversas, com as palavras
**Com quem quer sair da leitura.** Comece pela condição, e não pelo pedido. "Você está lendo catorze horas em seis. Eu devia ter visto em abril. Antes de decidir se você sai, quero mudar o tamanho disso. A partir de segunda são seis horas, com nome de outra pessoa ao lado do seu. Daqui a um mês eu pergunto de novo, e se a resposta for a mesma, você sai." Cumpra a última frase.

**Com quem escreve muito.** "O que você manda tem valor, e quatro horas da sua semana agora são de leitura. Não é castigo. Você é quem melhor sabe onde o assistente erra." Se a pessoa ouvir castigo, pergunte o que ela acha que perdeu. Costuma ser verdade.

**Com a diretoria, antes de pedir a ferramenta.** "Custa 24 mil de licença e perto de 42 mil de leitura. Se a leitura não couber, prefiro começar com três pessoas e não com oito." É a frase que faltou em março.

**Com a área que vai esperar.** "O aplicativo passa para outubro. Tiramos horas dele para ler com cuidado o que muda a dose. A decisão foi minha e de Ludmila. O que você precisa resolver até lá sem ele?"

## A IA prepara a folha, e você responde por ela
| Tarefa | O que o assistente faz | O que você confere |
|---|---|---|
| Contar o que chega | Soma mudanças por semana e por parte do sistema | Refaz uma semana à mão |
| Propor a classe | Olha os arquivos tocados e sugere A, B ou C | Lê vinte sugestões; anota quantas deviam subir |
| Medir minutos | Não consegue: só vê a hora do envio e da aprovação | Senta ao lado de quem lê, com cronômetro na mão da pessoa |
| Escrever o pedido de verba | Rascunha com os quatro valores | Cada número tem uma origem que você sabe dizer |
| Falar com Epitácio | Nada | Tudo |

A terceira linha engana muita gente. O tempo entre abrir e aprovar mistura espera com leitura. Uma mudança aprovada em dois dias pode ter tido três minutos de atenção.

## A semana seguinte, em minutos
| Dia | O que fazer | Minutos | O que fica |
|---|---|---|---|
| Segunda | Separar as mudanças do último mês em A, B e C | 40 | Três números por semana |
| Terça | Acompanhar uma leitura de cada classe | 60 | Os minutos, medidos |
| Quarta | Preencher a folha e calcular a ocupação | 30 | Horas que faltam, ou sobram |
| Quinta | Escolher o que sai do plano e falar com quem perde | 30 | Um nome avisado |
| Sexta | Levar a folha à chefia, com o preço inteiro | 20 | Um sim, um não ou uma data |

São três horas. Se só houver uma, faça a terça: sem os minutos medidos, a folha é enfeite.

## Meça o seu método contra o jeito simples
Classes, lentes e duas leituras são processo, e processo cresce porque cada peça parece prudente. Na prática da autora, a cada camada nova se compara o resultado com o jeito mais simples, e se tira o que não melhora nada.

Damiana combinou o teste antes de começar. Por um mês, metade das mudanças da classe B, sorteada, é lida como na folha; a outra metade, só com a pergunta "o que quebra?". No fim, compara minutos gastos e problemas achados depois. **O preço** é um mês com dois jeitos de trabalhar. **Quando não testar:** na classe A, onde o erro chega a seu Natalino. A comparação dela é pequena e não prova nada para outra casa. Serve para decidir se o time carrega mais essa regra.

## Exercícios
::: exercicio 1. A folha que falta
Um time recebe 6 mudanças da classe A por semana (duas leituras de 50 minutos), 12 da B (uma de 30) e 10 da C (uma em cada cinco, 10 minutos). Há 16 horas de leitura reservadas. a) Quantas horas a folha pede? b) Qual a ocupação? c) Quantas horas reservar para ficar em 75%?
:::
::: solucao
a) A: $6 \times 2 \times 50 = 600$ minutos. B: $12 \times 30 = 360$. C: $2 \times 10 = 20$. Total de 980 minutos, ou 16h20.

b) Passa de 100%: são 16h20 de trabalho para 16 horas. A fila cresce toda semana, devagar, e por isso ninguém percebe no primeiro mês.

c) $16{,}33 / 0{,}75 \approx 21{,}8$. Perto de 22 horas. São seis a mais, e a próxima frase precisa dizer de onde saem.
:::

::: exercicio 2. O que escapou
Em um mês, Ari achou 8 problemas e Benê achou 6, nas mesmas mudanças, sem ver os comentários um do outro. Dois eram os mesmos. a) Quantos havia, pela estimativa? b) Quantos escaparam dos dois? c) A chefia quer usar o resultado para mostrar que Ari é melhor. O que você responde?
:::
::: solucao
a) $8 \times 6 / 2 = 24$. b) Acharam $8 + 6 - 2 = 12$. Uns 12 escaparam, metade. A sobreposição pequena avisa que a atenção está rala ou que as lentes são muito diferentes; pergunte qual das duas antes de concluir.

c) Que oito contra seis não separa duas pessoas, e que a medida só existe enquanto eles não têm motivo para combinar respostas. O número é sobre as horas e a clareza das mudanças. Ofereça outra coisa: ler com os dois três dos problemas que só um achou.
:::

::: exercicio 3. Um pedido em quatro linhas
Escreva o parágrafo que faltou na proposta de março do Barro Bom. Ele precisa caber em quatro linhas e trazer horas, nomes, o que sai e o sinal para rever.
:::
::: solucao
Um exemplo: "Com o assistente, espero até o dobro de mudanças. Isso pede cerca de 19 horas semanais de leitura, contra 10 de hoje: Epitácio 6, Zoraide 5, Kelly e Wendel 4 cada. Para caber, o aplicativo de campo vai de agosto para outubro. Se a leitura passar de 85% das horas por duas semanas, reduzimos as licenças em uso até formar mais uma pessoa."

**Correção, de 0 a 5.** Um ponto para cada: horas com número; nomes; algo que sai; sinal com valor; e uma ação ligada ao sinal que você tem poder de tomar.
:::

## Um caso de qualificação: a Pesqueiro Azul
::: exercicio 4. Quatro pessoas querem quatro coisas
**O caso é fictício.** A Pesqueiro Azul vende gelo e insumos a pescadores em três portos. O time tem 12 pessoas. Em seis meses com assistente de IA:

- mudanças por semana foram de 15 para 40; em uso de verdade, de 13 para 19;
- 80% das leituras são de Moacir, que nunca se queixou;
- o tempo médio entre abrir e aprovar **caiu** de 26 para 9 horas;
- três falhas chegaram a pescadores, contra duas no semestre anterior;
- a licença vence em 40 dias, e o fornecedor oferece 30% de desconto por dois anos;
- o financeiro quer usar o ganho para não repor uma vaga aberta;
- a diretora quer apresentar o caso em um evento;
- Moacir pediu férias de 30 dias, a primeira vez em dois anos.

Escreva um parecer de até uma página: o que os números permitem dizer, o que você decide sobre a licença, a vaga, o evento e as férias, e o que faria você mudar de ideia.
:::
::: solucao Uma resposta defensável, comentada
**O que se pode dizer.** Escreve-se 2,7 vezes mais, e chega a quem usa 1,5 vez mais. As outras mudanças foram descartadas, refeitas ou esperam. O tempo menor até a aprovação não é boa notícia por si: com uma pessoa lendo 32 mudanças por semana, nove horas podem ser pressa. Três falhas contra duas não provam piora.

**As férias vêm primeiro.** São um direito, e são também o melhor diagnóstico possível: em 30 dias se saberá o que só Moacir sabe. Aprovar já. Até lá, ele lê metade e senta com duas pessoas na outra metade. A lei sobre férias é assunto do RH.

**A licença.** Renovar por um ano, sem o desconto de dois. A folha de leitura pode mostrar que o time só consegue usar bem parte das licenças, e dois anos prendem uma quantidade que ninguém mediu.

**A vaga.** Repor, com um perfil que inclua leitura. O ganho de escrita criou trabalho em outro lugar. Mostrar ao financeiro as horas de Moacir antes de qualquer argumento.

**O evento.** Ir no semestre que vem, com o caso inteiro. Hoje a diretora apresentaria 40 mudanças e alguém perguntaria quem as leu.

**Outra resposta defensável** aceita os dois anos se o contrato permitir reduzir licenças. **O que mudaria a opinião:** se uma amostra lida em dupla mostrasse sobreposição alta, a leitura de Moacir seria melhor do que o relógio sugere.

**Correção, de 0 a 5.** Separa escrito de em uso (1). Desconfia do tempo que caiu (1). Trata as férias como direito e como prova (1). Não usa três contra dois como tendência (1). Liga vaga e licença às horas de leitura (1). Zera quem recusa as férias.
:::

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Reservar horas de leitura no plano muda o que chega a quem usa, ou só muda o horário das aprovações?

**Método.** Doze times de uma mesma empresa. Metade, por sorteio, começa o trimestre com a folha; a outra metade começa no trimestre seguinte. **Dado:** hora de cada aprovação, defeitos relatados por clientes, sobreposição mensal entre duas leituras, uma pergunta curta sobre cansaço. **Ameaças:** com doze times, só um efeito grande aparece. Quem espera a vez copia a ideia. E a classe pode mudar o que se registra como defeito, então a contagem deve vir do atendimento, e não do time. Nenhum resultado por pessoa.

# lembrar
## O que está firme, o que é aposta e o que é da aula
**Bem descrito.** Em uma grande empresa e em projetos abertos, a escrita acelerou e a revisão virou o lugar do aperto. São questionários, entrevistas e registros públicos, em boa parte ainda sem revisão por pares.

**Demonstrável.** Fila cresce muito antes de as horas acabarem. Isso é conta, com as suposições ditas.

**Promissor, em outra área.** Dar atenção desigual conforme o risco funcionou no rastreamento de câncer de mama, com separação testada em muitos milhares de casos. Não encontramos nesta busca um ensaio assim com mudanças de código.

**Prática da autora.** As três peneiras, uma lente por leitor, a estimativa que inclui horas de revisão e o teste contra o jeito simples. **Da aula:** a folha, o teto de 75%, o alerta de 85% e todos os números do Barro Bom.

**Até onde lemos.** Das onze obras, uma ficou só no resumo, a dissertação gaúcha. Do ensaio sueco de mamografia conhecemos o relato de outra equipe, e não o artigo.

## O que ainda se discute
::: debate Uma pessoa precisa ler tudo?
**Sim.** Quem responde precisa ter visto. A pesquisa de Newman cita regras de projetos e entidades de segurança que exigem uma pessoa em toda mudança [@newman2026, p. 2].

**Não.** Há empresas que já montam software com pouca ou nenhuma leitura humana, também citadas ali [@newman2026, p. 2]. O argumento é que uma pessoa exausta lendo tudo protege menos do que parece.

**Onde a aula fica.** As duas posições falam de "toda mudança", e a decisão da gerência é por classe. Na A, duas pessoas, sempre. Na C, amostra. Se a amostra da C encontrar um problema por mês que chegaria a alguém, a C está larga demais. A posição é da aula, e um dado bem colhido pode derrubá-la.
:::

## Duas perguntas em aberto
::: aberto Quantas horas por dia alguém lê bem?
Não encontramos nesta busca uma medida para mudanças escritas por máquinas. O estudo com 400 pessoas mostra mudança ao longo dos meses, e não ao longo do dia [@yu2026]. Um caminho: sortear a ordem das mesmas mudanças, com problemas plantados, e ver em que posição eles deixam de ser achados. Ameaça: quem sabe que há problemas plantados lê melhor do que na vida.
:::

::: aberto O que o time perde quando ler vira o trabalho principal?
Na pesquisa de Newman, 62% disseram que a revisão parece menos uma ocasião de mentoria do que antes, e 56%, que ela cansa mais [@newman2026, p. 12]. Falta saber se quem está no começo da carreira aprende menos. Seria preciso seguir pessoas por anos, com ferramentas que mudam a cada mês.
:::

## Um degrau acima
Quem dirige costuma receber da gerência um número de adoção e um de entregas. Os dois sobem juntos, e os dois são de escrita. Ludmila mudou uma pergunta do próprio roteiro: em todo pedido de ferramenta que acelera alguém, "quem recebe o que vai sair mais rápido, e com que horas?". Serve para código, para laudos, para propostas comerciais.

Ela também reconheceu a sua parte. Ao repetir 40% aos sócios em março, tornou caro para Damiana dizer em abril que faltava leitura. O silêncio de dois meses não foi só da gerente. Um número anunciado por cima vira teto para as más notícias de baixo.

## O que faria esta aula mudar de conselho
Um estudo com sorteio em que times sem horas reservadas entregassem com os mesmos defeitos e o mesmo cansaço. Ou uma revisão automática que, em separado, achasse o que as duas pessoas da classe A acham. Refaça a pergunta a cada renovação de contrato.

## Leve isto
Antes de assinar a próxima ferramenta, escreva duas linhas: quem lê, e o que sai para isso caber. Se a segunda ficar em branco, você já sabe o horário em que a leitura vai acontecer.
