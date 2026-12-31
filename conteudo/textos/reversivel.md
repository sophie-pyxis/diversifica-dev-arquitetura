# ideia
## "Dá para voltar?" são três perguntas, e cada uma tem uma resposta
A primeira passada mediu a volta em dias. É um bom começo, e esconde uma diferença que aparece no pior momento. Quando alguém pergunta "dá para voltar?", pode estar perguntando três coisas.

1. **O estado volta?** O sistema consegue ficar como estava, com os mesmos dados e o mesmo comportamento?
2. **O gasto volta?** O dinheiro e o trabalho já aplicados têm algum uso fora desta escolha?
3. **O mundo em volta volta?** As pessoas avisadas, cobradas, recusadas ou atendidas ficam como estavam?

As respostas são independentes. A equipe de avisos do Banco Alameda pode devolver o programa antigo ao ar em minutos: o estado volta. As três semanas de comparação de formatos não voltam, mesmo que o formato escolhido seja ótimo. E o cliente que recebeu um aviso de cobrança por engano já leu o aviso.

::: definicao Reversibilidade, nesta aula
Uma escolha é **reversível até a data $t$, ao custo $R(t)$, para o grupo $G$**, quando existe um procedimento conhecido e já ensaiado que, iniciado até $t$, leva o sistema a um estado que o grupo $G$ aceita como equivalente ao anterior, gastando no máximo $R(t)$.
:::

A definição é da aula. Ela tem quatro peças que a palavra solta deixa cair: um prazo, um preço, um teste feito antes e um grupo de pessoas que diz se o resultado serve. Tire qualquer uma e sobra uma frase tranquilizadora. "É reversível" quer dizer pouco. "É reversível até sexta, em 4 horas, ensaiado na terça, e quem usa não percebe" quer dizer muito.

Repare na palavra *equivalente*. Quase nada volta a ser idêntico. O que se combina, antes, é quais diferenças importam.

## De onde veio a porta de um lado só
A imagem que todo mundo cita está na carta que a Amazon mandou aos acionistas em 2016, sobre o ano de 2015. O texto separa dois tipos de decisão. As do tipo 1 têm consequência grande e são irreversíveis, ou quase: uma porta que, atravessada, não deixa voltar. Pedem método, consulta e calma. As do tipo 2 são portas de dois lados, que se reabrem, e devem ser tomadas depressa, por uma pessoa ou por um grupo pequeno [@bezos2016, p. 5].

O alvo da carta costuma se perder na citação. Ela descreve um defeito de empresas que crescem: passar a usar o processo pesado, do tipo 1, em quase tudo. O resultado seria lentidão, medo de risco sem reflexão e pouca experiência nova. O erro contrário, tratar porta de um lado como se fosse de dois, fica em uma nota de rodapé, com uma ressalva honesta: quem faz isso por hábito quebra antes de crescer, então há viés de sobrevivência no que a carta observa [@bezos2016, p. 5].

Três coisas a carta não oferece. Ela não diz como descobrir de que tipo é uma porta. Não diz o que fazer com uma porta que muda de tipo depois de aberta. E não traz dado nenhum que mostre que classificar melhora o resultado: é o relato de quem dirige uma empresa, dirigido a quem investe nela. A imagem é boa. Esta aula trata das três lacunas.

A arquitetura de software tinha chegado perto da ideia mais de dez anos antes. Martin Fowler conta que ouviu um economista italiano, Enrico Zaninotto, apontar a irreversibilidade como uma das grandes fontes de complexidade, e ler os métodos ágeis como um jeito de conter a complexidade **reduzindo o que é irreversível**, em vez de atacar as outras fontes. A conclusão de Fowler inverte o senso comum da profissão: uma das tarefas mais importantes de quem faz arquitetura é retirar arquitetura, achando modos de eliminar a irreversibilidade dos desenhos [@fowler2003, p. 3].

As duas ideias parecem a mesma e pedem trabalhos diferentes. A carta manda **classificar** a porta e ajustar o processo. Fowler manda **trocar** a porta. Quem só classifica aceita o custo de voltar como um dado da natureza. Quem troca pergunta o que o tornou tão alto. A diferença entre as duas atitudes é a diferença entre as opções da decisão que você viu na primeira passada: esperar três semanas ou guardar a versão do formato em cada registro.

## Entre os dois lados da porta há pelo menos cinco jeitos de voltar
A porta tem duas posições. A prática tem mais. Ordenadas da mais barata para a mais cara, estas são as formas de volta que uma equipe encontra.

| Forma | O que acontece | Exemplo no Banco Alameda | O que sobra depois |
|---|---|---|---|
| Chave | Os dois jeitos estão prontos; troca-se um pelo outro | O horário do envio é uma configuração | Nada, se ninguém gravou |
| Desfazer | Um passo inverso devolve o estado anterior | Ler `telefone` e gravar de novo como `fone` | O trabalho da conversão |
| Compensar | O fato fica, e outro fato o corrige | Mandar um segundo aviso, com desculpas | A memória de quem recebeu |
| Refazer adiante | Não se volta; conserta-se o novo | Corrigir a versão nova do programa | O jeito novo, para sempre |
| Indenizar | O dano fica, e alguém paga por ele | Devolver a multa cobrada por engano | O dano e a conta |

A terceira linha tem história longa nos bancos de dados. Hector Garcia-Molina e Kenneth Salem propuseram em 1987 quebrar transações demoradas em uma sequência de transações menores, com a garantia de que ou todas terminam, ou **transações de compensação** corrigem o que foi feito pela metade [@garcia1987]. Compensar não é desfazer: entre o fato e a correção, outras pessoas viram o fato. A aula [aula:saga] cuida desse desenho.

```svg alt="Cinco formas de voltar: chave e desfazer não deixam marca fora da equipe; compensar, refazer adiante e indenizar deixam marcas cada vez maiores" legenda="De cima para baixo, a barra mostra quanto fica no mundo depois da volta. O comprimento é ilustrativo. A linha tracejada marca o salto: abaixo dela, alguém de fora já foi alcançado."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="146" y="42" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">Chave</text><text x="160" y="42" font-size="15" text-anchor="start" fill="#a9b7c6">nada fica</text><text x="146" y="86" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">Desfazer</text><text x="160" y="86" font-size="15" text-anchor="start" fill="#a9b7c6">fica o trabalho</text><text x="146" y="152" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">Compensar</text><rect x="158" y="134" width="62" height="26" fill="#facc15" opacity=".75"/><text x="146" y="196" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">Refazer adiante</text><rect x="158" y="178" width="124" height="26" fill="#facc15" opacity=".75"/><text x="146" y="240" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">Indenizar</text><rect x="158" y="222" width="186" height="26" fill="#fb8b8b" opacity=".75"/><path d="M14 118H386" stroke="#e6edf3" stroke-width="2" stroke-dasharray="7 5"/><text x="386" y="112" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">o salto</text><text x="228" y="154" font-size="15" text-anchor="start" fill="#a9b7c6">alguém viu</text><text x="290" y="198" font-size="15" text-anchor="start" fill="#a9b7c6">o novo fica</text><text x="251" y="242" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">o dano fica</text></svg>
```

A coluna da direita é a que decide o rigor. As duas primeiras formas deixam o mundo quase como estava. As três últimas deixam marca. **O salto importante fica entre a segunda e a terceira linha**, e não entre "rápido" e "demorado". Uma conversão de 45 dias que devolve tudo é cara e limpa. Um aviso errado se compensa em dez minutos e deixa marca.

## A mesma ideia nasceu quatro vezes
Áreas que quase não se leem chegaram a definições próprias do irreversível. Juntas, elas cobrem as três perguntas do começo.

**Na economia, irreversível é o que não se revende.** Um investimento é irreversível quando o que se comprou vale pouco para qualquer outra pessoa. Andrew Abel, Avinash Dixit, Janice Eberly e Robert Pindyck mostraram que as duas liberdades de uma empresa têm efeitos opostos. Poder expandir depois diminui a vontade de investir agora, porque há o que ganhar esperando. Poder **desinvestir** depois aumenta a vontade de investir agora [@abel1996]. Na linguagem das opções, ter volta é ter uma opção de venda, e ela vale algo mesmo que nunca seja usada. A conta das opções está em [aula:opcoes]; aqui interessa a consequência: baratear a volta é um jeito de comprar coragem.

**Na computação, irreversível é o que apaga.** Rolf Landauer observou em 1961 que os computadores usam funções sem inversa única, em que não se consegue deduzir a entrada olhando a saída, e ligou essa irreversibilidade lógica a um gasto físico mínimo de calor [@landauer1961]. O calor não nos interessa. A definição, sim: é a mais limpa de todas, e a parte "Linha a linha" faz dela uma prova sobre bancos de dados.

**No direito, irreversível é o que a sentença final não conserta.** O Código de Processo Civil brasileiro permite ao juiz antecipar um pedido antes de ouvir todas as provas, e proíbe essa antecipação quando houver perigo de irreversibilidade dos efeitos da decisão [@cpc2015, art. 300, § 3º]. É a regra do rigor conforme a volta, escrita em lei, e ela tem um problema que ninguém da tecnologia costuma ver. Voltamos a ele.

**Na ecologia, irreversível é o que não renasce no tempo de quem decide.** A economia ambiental partiu daí para mostrar que, com incerteza, há valor em não fechar caminhos. A aula [aula:decisao] conta essa história e faz a conta de base. A parte "Quebre de propósito" traz o capítulo seguinte, em que o argumento deixa de valer.

## O preço da volta tem data
A folha da primeira passada dá um número por escolha. Falta uma coluna: **quando**. A mesma peça custa uma coisa antes do primeiro uso, outra um mês depois e outra no meio da temporada. Na prática da autora, a revisão de um desenho começa por esta pergunta: **"o que aqui fica caro depois do primeiro dia?"**.

Veja três peças de um sistema fictício, o agendamento de visitas de uma exposição itinerante. Os números são horas de trabalho para mudar de ideia, inventados para a aula.

| peça | antes do primeiro uso | depois de um mês | no meio da temporada |
|---|---|---|---|
| tela de agendamento | 3 | 3 | 4 |
| envio de avisos às escolas | 4 | 8 | 8 |
| código da visita, impresso no cartaz de cada escola | 2 | 48 | 184 |

Antes do primeiro dia, o código é a peça **mais barata** das três. Uma revisão que olhasse só essa coluna gastaria a manhã na tela. O que o encarece não é a tecnologia. É o papel colado na parede de gente que a equipe não conhece.

```svg alt="Barras em três datas. A tela custa 3, 3 e 4 horas para mudar. O código impresso custa 2, 48 e 184 horas" legenda="A altura é o número de horas para mudar de ideia. A azul quase não se mexe. A vermelha começa menor do que ela e cresce porque outras pessoas passaram a depender do código."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M20 222H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><g transform="translate(20 12) scale(1.2)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-6a1 1 0 0 1 1 -1" /><path d="M5 16h4a1 1 0 0 1 1 1v2a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-2a1 1 0 0 1 1 -1" /><path d="M15 12h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-6a1 1 0 0 1 1 -1" /><path d="M15 4h4a1 1 0 0 1 1 1v2a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-2a1 1 0 0 1 1 -1" /></g><text x="54" y="32" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">tela</text><g transform="translate(150 12) scale(1.2)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 21h-9a3 3 0 0 1 -3 -3v-1h10v2a2 2 0 0 0 4 0v-14a2 2 0 1 1 2 2h-2m2 -4h-11a3 3 0 0 0 -3 3v11" /><path d="M9 7l4 0" /><path d="M9 11l4 0" /></g><text x="186" y="32" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">código impresso</text><rect x="34" y="219.5" width="40" height="2.5" fill="#6aaeff"/><rect x="82" y="220.4" width="40" height="1.6" fill="#fb8b8b"/><text x="54" y="211.54" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">3 h</text><text x="102" y="212.36" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">2 h</text><text x="78" y="244" font-size="15" text-anchor="middle" fill="#e6edf3">antes do</text><text x="78" y="264" font-size="15" text-anchor="middle" fill="#e6edf3">primeiro uso</text><rect x="158" y="219.5" width="40" height="2.5" fill="#6aaeff"/><rect x="206" y="182.6" width="40" height="39.4" fill="#fb8b8b"/><text x="178" y="211.54" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">3 h</text><text x="226" y="174.64" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">48 h</text><text x="202" y="244" font-size="15" text-anchor="middle" fill="#e6edf3">depois de</text><text x="202" y="264" font-size="15" text-anchor="middle" fill="#e6edf3">um mês</text><rect x="282" y="218.7" width="40" height="3.3" fill="#6aaeff"/><rect x="330" y="71.1" width="40" height="150.9" fill="#fb8b8b"/><text x="302" y="210.72" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">4 h</text><text x="350" y="63.120000000000005" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">184 h</text><text x="326" y="244" font-size="15" text-anchor="middle" fill="#e6edf3">no meio da</text><text x="326" y="264" font-size="15" text-anchor="middle" fill="#e6edf3">temporada</text><path d="M102 190L210 150L314 60" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="5 6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" begin="0s" repeatCount="indefinite" path="M102 190L210 150L314 60"/></circle><text x="56" y="100" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">a volta encarece</text><text x="56" y="120" font-size="15" text-anchor="start" fill="#facc15">sem ninguém mexer</text></svg>
```

Daí sai a ordem da conversa: primeiro o que cresce mais depressa, e não o que custa mais hoje. A pergunta tem limite. Ela não autoriza resolver tudo cedo. Vale para o que **prende**: um nome que outros citam, um formato que outros gravam, um modelo de acesso, uma promessa impressa. O resto pode esperar por informação melhor.

## Vizinhas que dividem o assunto
**Cópia de segurança** é um material para voltar. Reversibilidade é a capacidade de usá-lo a tempo. Dá para ter cinco cópias e quase nenhuma volta, e um caso real espera por você adiante.

**Aprisionamento** é o custo de sair de um fornecedor, um tipo particular de volta em que há outra parte interessada em que você fique. Está em [aula:lockin].

**Gatilho de revisão** diz quando reabrir uma decisão. Reversibilidade diz quanto custa agir depois de reabrir. O gatilho mora em [aula:adrvivo].

**Decisão de arquitetura** é a escolha cujo custo de voltar passa do limite combinado. Como estimar esse custo, em quatro parcelas, é assunto de [aula:decisao]. Esta aula começa onde aquela termina: dado que voltar custa caro, o que fazer para que custe menos, até quando manter a volta aberta e em que ponto parar de fingir que ela existe.

# imagine
## O que o chapéu e a tatuagem mostram e o que escondem
**Onde acertam.** O cuidado acompanha o custo de desfazer, e não a importância que a escolha parece ter na hora. Quem prova dez chapéus em cinco minutos está usando a loja como laboratório.

**Onde enganam.** Os dois objetos têm tipo fixo. Um chapéu é sempre chapéu. As escolhas de um sistema mudam de tipo com o uso. O nome de um campo é chapéu na segunda-feira e, seis meses depois, está desenhado na pele de quatro sistemas que o leem.

**O que escondem.** O chapéu só volta para a prateleira porque a loja guardou o lugar dele e o seu antigo ficou no balcão. Alguém pagou por essa prateleira. Na história, a volta parece uma propriedade do chapéu. É uma propriedade da **loja**. Quem trabalha com sistemas constrói prateleiras, ou descobre no dia do problema que o chapéu antigo foi para o lixo.

E falta uma pessoa na cena. Quando a escolha é sua e o corpo é de outra pessoa, a pergunta "dá para voltar?" muda de dono. Um limite de crédito cortado por engano é chapéu para o banco, que o devolve com um clique. Para quem teve a compra do remédio recusada no caixa, não é.

# preveja
## Queremos poder voltar, e gostamos menos do que podemos devolver
A maioria das pessoas acredita que prefere uma escolha que possa desfazer. Daniel Gilbert e Jane Ebert testaram o que acontece depois. Em um dos estudos, estudantes de fotografia escolheram cópias para guardar. Uma parte podia trocar de ideia; a outra, não. Quem podia trocar gostou menos das fotos, embora os estudantes acreditassem que essa chance não faria diferença. Em outro estudo, a maioria quis ter a chance de mudar, mesmo que essa chance atrapalhasse o processo que faz a pessoa se satisfazer com o que escolheu [@gilbert2002].

Lottie Bullens e Frenk van Harreveld revisaram a pesquisa que veio depois. Pelo resumo da revisão, os estudos anteriores mostram de forma consistente menos satisfação e mais arrependimento em escolhas reversíveis, e o interesse passou a ser o porquê [@bullens2016]. Um estudo posterior ao de Gilbert e Ebert põe um limite no resultado. Quem costuma procurar a melhor opção possível ficou mais satisfeito com a escolha reversível de um pôster; quem se contenta com uma opção boa ficou mais satisfeito com a irreversível [@shiner2015].

O que isso ensina a uma equipe? Menos do que parece, e vale dizer o que não ensina. Os estudos medem satisfação com objetos pessoais, e não qualidade de decisão nem resultado de projeto. Ninguém deve tornar um sistema irreversível para que as pessoas gostem dele. O aproveitamento é outro, e é inferência desta aula: **uma escolha reversível continua ocupando a cabeça.** Se "dá para trocar depois" não vier com uma data e um critério, a discussão da primeira palavra do aviso volta na segunda, na quarta e na outra semana. A escolha barata de desfazer precisa de uma frase que a feche: "fica *Bom dia* até o dia 30, e só reabrimos se as respostas caírem".

## O defeito que demora a aparecer não respeita a sua janela
A previsão mais comum de quem publica uma versão nova é: "se der errado, a gente vai ver logo". Muitas vezes é verdade. A equipe que construiu o Gandalf, o sistema que vigia as publicações na infraestrutura da nuvem Azure, relata que a maior parte dos problemas catastróficos aparece até uma hora depois. O mesmo texto mostra o resto. Um defeito só foi percebido mais de 32 horas depois da publicação; em outro, as máquinas começaram a cair entre 24 e 72 horas depois. Por isso o sistema tem duas vigias: uma olha a hora ao redor da mudança e responde em minutos, a outra olha trinta dias [@li2020, p. 5, 6 e 11].

Do lado dos dados, a demora é maior. O livro de confiabilidade do Google registra que, na experiência da empresa, a maioria dos problemas de integridade e de contas invadidas é relatada ou detectada em até 60 dias, e usa esse número para escolher por quanto tempo guardar o que foi apagado [@sredados, primeira camada].

São relatos das próprias empresas, sobre os sistemas delas. Não copie os números. Copie a pergunta: **quando este tipo de erro costuma ser notado aqui, e a volta ainda existe nesse dia?** Um programa que cai é notado em minutos. Uma conta arredondada para o lado errado é notada no fechamento do mês. Uma permissão a mais é notada na auditoria do ano que vem. Se a cópia antiga some em uma semana, a volta cobre o primeiro caso e nenhum dos outros.

## Quase ninguém volta, e isso prova pouco
Na Meta, 5,4% das publicações falham, e a maioria das falhas é pega nas primeiras fases, com pouco ou nenhum efeito para quem usa. Depois que uma publicação termina, 0,92% são desfeitas ou remendadas à mão [@grubic2023, p. 3]. Quem lê esses números pode concluir que a volta quase não é usada e, portanto, que sai cara para o que entrega.

O próprio artigo dá a leitura inversa. As equipes aceitam publicar sem conferência humana **porque** existem testes, checagens de saúde e volta automática [@grubic2023, p. 12]. A volta rende mesmo parada. É o que Abel e colegas disseram do investimento: a liberdade de sair aumenta a vontade de entrar.

Os autores avisam ainda que 0,92% é um teto para os defeitos que escaparam, porque às vezes se volta por outros motivos [@grubic2023, p. 14]. E há o que o número não alcança: ele conta publicações de **programas**. Trocar o binário de um serviço que não guarda nada é a porta de dois lados mais pura que existe. Ninguém deve levar essa tranquilidade para a tabela de clientes.

## Ter uma volta e usá-la são duas habilidades
Outra previsão que falha: a de que a equipe vai voltar quando for a hora. A volta existe, está ensaiada, e ninguém a chama. Cada pessoa espera um sinal mais claro, o conserto parece estar a dez minutos de distância, e a janela se fecha enquanto todos tentam. Por que é difícil interromper algo que vai mal, e o que a pesquisa mostra e não mostra sobre isso, é assunto de [aula:matar].

Para a volta, a saída conhecida é retirar a escolha da hora ruim. Nas publicações da Azure, a ordem de parar pode sair do próprio sistema de vigilância, a qualquer momento dentro da janela, se o impacto passar do combinado [@li2020, p. 6]. Uma equipe pequena consegue o mesmo com uma frase escrita na véspera, que responde a quatro perguntas:

- **Qual número** manda voltar? "Mais de 20 avisos sem registro em 10 minutos."
- **Quem** pode mandar, sem pedir licença? A pessoa do plantão, sozinha.
- **Até que horas** se tenta consertar antes de voltar? Quinze minutos, contados por outra pessoa.
- **O que se faz** com o que foi gravado no meio? Os registros marcados com versão 2 vão para uma fila, e Lia os confere de manhã.

A quarta é a que mais falta. Sem ela, quem está de plantão hesita com razão: sabe apertar o botão e não sabe o que acontece com os dados. Os números do exemplo são inventados. O que importa é que sejam escolhidos por gente descansada.

::: exemplo Três previsões para testar antes da próxima mudança
**Quem diz "é só voltar"** pensa no programa. Pergunte o que terá sido gravado, enviado e lido até lá.

**Quem diz "temos cópia"** pensa no arquivo. Pergunte quando alguém restaurou um, quanto tempo levou e o que se perde entre a cópia e agora.

**Quem diz "não tem volta"** pensa em voltar ao mesmo lugar. Pergunte se existe um lugar equivalente, e quem precisa aceitá-lo.
:::

# rodar
## Até quando vale manter a volta aberta?
Na reunião, a equipe escolheu guardar a versão do formato em cada registro. Suponha que também decida manter uma cópia do histórico no formato antigo. Essa cópia custa trabalho todo dia: gravar nos dois, conferir, consertar diferenças. E protege de um erro que ninguém sabe se existe. Quando desligar?

Chame de $p$ a chance de haver um erro escondido no formato novo. Se existir, ele demora para aparecer, e a cada dia há a mesma chance $\lambda$ de alguém notá-lo; o tempo médio até notar é $1/\lambda$. Manter a cópia custa $c$ dias de trabalho por dia. Se o erro aparecer com a cópia viva, voltar sai barato. Se aparecer depois do desligamento, custa $\Delta$ dias **a mais**. Mantendo a cópia por $T$ dias, o custo esperado é

$$ C(T) = cT + p\,\Delta\, e^{-\lambda T}. $$

A primeira parcela cresce com a janela. A segunda cai, porque o erro tem mais tempo para se mostrar.

::: teorema A janela que menos custa
Seja $k = p\Delta\lambda/c$. Se $k \le 1$, o melhor é não manter a cópia. Se $k > 1$, a melhor janela é
$$ T^* = \frac{1}{\lambda}\,\ln\frac{p\,\Delta\,\lambda}{c}. $$
E, seja qual for a velocidade com que o erro aparece, nunca vale manter a cópia por mais de $p\Delta/(ec)$ dias, em que $e \approx 2{,}718$.
:::

::: demonstracao
A derivada é $C'(T) = c - p\Delta\lambda e^{-\lambda T}$, que cresce com $T$; logo $C$ é convexa. Se $k \le 1$, então $C'(0) = c - p\Delta\lambda \ge 0$, e $C$ não diminui em nenhum ponto: o mínimo está em $T = 0$. Se $k > 1$, a derivada começa negativa e se anula quando $e^{-\lambda T} = c/(p\Delta\lambda)$, o que dá $T^*$.

Para o teto, escreva $m = p\Delta/c$. Então $T^*(\lambda) = \ln(m\lambda)/\lambda$. Derivando em $\lambda$, o numerador é $1 - \ln(m\lambda)$, positivo antes de $m\lambda = e$ e negativo depois. O maior valor ocorre em $\lambda = e/m$ e vale $\ln(e)\cdot m/e = m/e = p\Delta/(ec)$.
:::

Agora ponha números. A equipe acha que há 20% de chance de erro escondido, que a volta sem a cópia custaria 45 dias a mais e que manter os dois formatos toma meio dia de trabalho por dia. São números inventados para a aula.

```python rodar
from math import e, exp, log

p, delta, c = 0.20, 45, 0.5


def janela(media):
    taxa = 1 / media
    k = p * delta * taxa / c
    dias = log(k) / taxa if k > 1 else 0
    custo = c * dias + p * delta * exp(-taxa * dias)
    return dias, custo


print("média até notar | manter por | custo esperado")
for media in (1, 3, 7, 10, 17, 30):
    dias, custo = janela(media)
    print(f"{media:>10} dias | {dias:>5.1f} dias | {custo:.1f}")
print("sem cópia nenhuma:", p * delta)
print("janela máxima:", round(p * delta / (c * e), 1), "dias")
```

Leia a coluna do meio de cima para baixo. Ela sobe, chega perto de 6,6 dias e depois **cai até zero**. Essa é a parte que contraria a intuição. Quando o erro aparece depressa, uma janela curta resolve. Quando aparece devagar demais, a cópia quase nunca está viva no dia em que faria falta, e mantê-la é pagar por um consolo. A janela longa só se justifica no meio do caminho.

A lição não é "desligue cedo". É mexer nos números certos. Uma conferência automática que compara os dois formatos todo dia aumenta $\lambda$: o erro que levaria 30 dias para ser notado passa a levar 3, e uma cópia inútil vira uma proteção que derruba o custo esperado de 9,0 para 4,2 dias. **Vigiar rende mais do que guardar.** Diminuir $c$, deixando a cópia por conta de um programa e não de uma pessoa, tem efeito parecido.

```svg alt="Curva da janela que menos custa: sobe até 6,6 dias quando o erro leva cerca de uma semana para ser notado e cai até zero quando leva 18 dias ou mais" legenda="Na horizontal, quanto o erro demora para ser notado. Na vertical, por quantos dias manter a cópia. O ponto amarelo é o teto. À direita da linha tracejada, manter a cópia custa mais do que protege."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M52 30V210H384" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M331 60V210" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><path d="M55.9 184.3L59.8 167.0L63.6 152.8L67.5 140.6L71.4 130.0L75.2 120.5L79.1 112.1L83.0 104.5L86.9 97.7L90.8 91.6L94.6 86.0L98.5 81.0L102.4 76.5L106.2 72.4L110.1 68.8L114.0 65.6L117.9 62.8L121.8 60.3L125.6 58.1L129.5 56.3L133.4 54.7L137.2 53.5L141.1 52.5L145.0 51.8L148.9 51.3L152.8 51.1L156.6 51.1L160.5 51.3L164.4 51.8L168.2 52.4L172.1 53.3L176.0 54.3L179.9 55.5L183.8 56.9L187.6 58.5L191.5 60.3L195.4 62.2L199.2 64.3L203.1 66.5L207.0 68.9L210.9 71.5L214.8 74.2L218.6 77.0L222.5 80.0L226.4 83.1L230.2 86.3L234.1 89.7L238.0 93.2L241.9 96.9L245.8 100.6L249.6 104.5L253.5 108.5L257.4 112.6L261.2 116.8L265.1 121.1L269.0 125.6L272.9 130.1L276.8 134.8L280.6 139.5L284.5 144.4L288.4 149.3L292.2 154.4L296.1 159.5L300.0 164.8L303.9 170.1L307.8 175.5L311.6 181.1L315.5 186.7L319.4 192.4L323.2 198.2L327.1 204.0L331.0 210.0L334.9 210.0L338.8 210.0L342.6 210.0L346.5 210.0L350.4 210.0L354.2 210.0L358.1 210.0L362.0 210.0L365.9 210.0L369.8 210.0L373.6 210.0L377.5 210.0" stroke="#6aaeff" stroke-width="4" fill="none"/><circle cx="154.6" cy="51.1" r="7" fill="#facc15"/><text x="154.3" y="37.12" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">teto: 6,6 dias</text><text x="326.35" y="52" font-size="15" text-anchor="middle" fill="#fb8b8b">daqui em diante,</text><text x="326.35" y="32" font-size="15" text-anchor="middle" fill="#fb8b8b"></text><text x="336" y="80" font-size="15" text-anchor="start" fill="#fb8b8b">não</text><text x="336" y="98" font-size="15" text-anchor="start" fill="#fb8b8b">guarde</text><text x="52" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="129.5" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="207" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="284.5" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="362" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="44" y="215" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="44" y="167" font-size="15" text-anchor="end" fill="#a9b7c6">2</text><text x="44" y="119" font-size="15" text-anchor="end" fill="#a9b7c6">4</text><text x="44" y="71" font-size="15" text-anchor="end" fill="#a9b7c6">6</text><text x="218" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">dias até alguém notar o erro</text><text x="8" y="18" font-size="15" text-anchor="start" fill="#a9b7c6">dias com a cópia</text></svg>
```

::: limite O que este modelo deixa de fora
A chance de notar o erro é igual todo dia. No fechamento do mês ela salta, e a janela precisa alcançar esse dia, mesmo que a fórmula diga menos. O modelo também conta trabalho da equipe, e não dano a clientes, que pode dominar tudo. E trata $\Delta$ como fixo, quando ele cresce com o que se grava. Com $\Delta$ crescendo, a decisão de não manter cópia precisa ser refeita, e não herdada.
:::

## Começar com poucos diminui o que não volta, e só isso
Mandar o programa novo para uma parte pequena das pessoas é a forma mais comum de baratear um erro. O manual de confiabilidade do Google faz a conta em uma linha: se a versão nova falha em 20% dos pedidos e recebe 5% do tráfego, a falha total é de 1% [@srecanario, seção sobre risco e orçamento de erro]. O estrago é proporcional à exposição.

Use as três perguntas da aula para ver o que a exposição pequena compra.

- **O estado:** voltam 5% dos registros, em vez de todos. Continua sendo preciso saber **quais** são. Sem uma marca em cada registro, a equipe tem um problema pequeno e impossível de localizar.
- **O gasto:** não muda. O trabalho de construir já foi feito.
- **O mundo:** 5% das pessoas sofrem o erro inteiro. Para cada uma delas, a exposição foi de 100%.

A terceira linha pede cuidado com a escolha dos primeiros. Se o grupo de teste for sempre a mesma agência, o mesmo bairro ou quem não tem gerente para reclamar, a organização barateou a volta dela às custas de quem tem menos voz. Sorteie, avise e tenha pronto o jeito de corrigir cada caso.

Há também um limite de aprendizado. Com 500 clientes, um erro que atinge 1 em cada 1.000 tem chance de não aparecer de $(1 - 0{,}001)^{500} \approx 0{,}61$. **O teste passa sem ver o erro em 6 de cada 10 vezes.** Com 3 mil clientes, a chance de não ver cai para 5%. O teste pequeno pega o defeito comum. O raro só aparece com o tempo ou com gente, e por isso a janela da volta continua valendo depois que o teste termina.

## A ordem dos passos decide quanto custa parar no meio
Quase nenhuma mudança é um passo. A troca do formato do histórico tem cinco. Se um deles falhar, os anteriores precisam ser desfeitos. Então a pergunta muda: em que ordem fazer, para que uma parada no meio custe o menos possível?

Cada passo $i$ tem uma chance $q_i$ de falhar e um custo $r_i$ para ser desfeito depois de concluído. Suponha que as falhas são independentes, que um passo que falha não deixa efeito e que a ordem é livre.

::: teorema Deixe para o fim o que é caro de desfazer e raro de falhar
O custo esperado de desfazer é o menor possível quando os passos seguem a ordem crescente de
$$ v_i = r_i \cdot \frac{1 - q_i}{q_i}. $$
:::

::: demonstracao
Compare duas ordens que diferem só em dois passos vizinhos, $a$ e $b$. O que vem antes e o que vem depois custa o mesmo nas duas: a chance de passar por ambos é $(1-q_a)(1-q_b)$ em qualquer ordem, e a soma dos custos de desfazê-los também não muda. Sobra a diferença entre os dois. Com $a$ primeiro, paga-se $r_a$ quando $a$ passa e $b$ falha: $(1-q_a)\,q_b\,r_a$. Com $b$ primeiro, paga-se $(1-q_b)\,q_a\,r_b$.

A primeira ordem é melhor ou igual quando $(1-q_a)\,q_b\,r_a \le (1-q_b)\,q_a\,r_b$. Dividindo por $q_a q_b$, isso é $v_a \le v_b$. Se uma ordem qualquer tem vizinhos fora da ordem crescente de $v$, trocá-los não aumenta o custo. Repetindo as trocas, chega-se à ordem crescente, que portanto é ótima.
:::

```python rodar
from itertools import permutations

# passo: (chance de falhar, dias para desfazer)
passos = {
    "apagar o campo antigo": (0.02, 200),
    "avisar as outras áreas": (0.05, 20),
    "converter os registros antigos": (0.10, 30),
    "gravar no formato novo": (0.20, 8),
    "ler os dois formatos": (0.10, 1),
}


def esperado(ordem):
    chega, a_desfazer, total = 1.0, 0, 0.0
    for nome in ordem:
        q, r = passos[nome]
        total += chega * q * a_desfazer
        chega *= 1 - q
        a_desfazer += r
    return total


todas = sorted(permutations(passos), key=esperado)
for nome in todas[0]:
    q, r = passos[nome]
    print(f"{r * (1 - q) / q:>7.0f}  {nome}")
print("melhor ordem:", round(esperado(todas[0]), 1), "dias")
print("pior ordem:  ", round(esperado(todas[-1]), 1), "dias")
```

O programa testou as 120 ordens. A melhor é a que a fórmula prevê, e é também a que a primeira passada recomendou por outro motivo: ler os dois formatos antes de gravar o novo. Apagar fica por último. A distância entre a melhor e a pior ordem é de 2,8 para 89,5 dias esperados, com **os mesmos cinco passos**. Os números são inventados; a forma da resposta, não.

Há um passo que costuma sair do lugar na vida real: avisar as outras áreas. Avisar cedo parece educado. Depois do aviso, outras equipes mudam os programas delas, e desfazer passa a exigir reuniões. A fórmula manda avisar tarde. O respeito manda avisar cedo. Saída: avise cedo a **intenção**, com data provável, e só declare o formato novo como definitivo no lugar que a conta indica.

A ordem nem sempre é livre. Não se converte registro antigo antes de existir quem o leia. Quando há dependência, a conta vale entre os passos que podem trocar de lugar. O caminho completo, com as fases que convivem no ar, está em [aula:expandir].

## Uma porta aberta pode ser fechada por quem vem depois
Cada escolha foi avaliada na sua linha. Elas se empilham. Se o formato mudou ($f$) e depois um relatório passou a usar o campo novo ($g$), a volta do formato exige antes a volta do relatório:

$$ (g \circ f)^{-1} = f^{-1} \circ g^{-1}. $$

Leia da direita para a esquerda: primeiro desfaz-se o último passo, depois o anterior, como quem tira os sapatos antes das meias. A consequência é dura. **Se $g$ não tem volta, $f$ também deixa de ter**, por mais simples que fosse na sua linha. A equipe classificou bem o formato no dia 1 e, no dia 40, uma equipe vizinha trancou a porta sem saber que ela existia.

Isso pede uma prática modesta: escreva a data em que a volta deixa de ser prometida, e onde outras pessoas a vejam. "Até 30 de março, este campo pode voltar ao nome antigo; não construa nada definitivo sobre ele." O aviso protege os dois lados. Quem depende sabe o risco. Quem mudou sabe até quando pode errar.

## Um caso inteiro: 221 escolas com o dia errado
O caso é composto e fictício, com números inventados. Começa três meses antes do problema, porque foi ali que a volta foi comprada.

**O pedido, em janeiro.** A Caravana do Céu leva uma exposição de astronomia a escolas, em dois caminhões. A diretora, Isaura, quer trocar o sistema de agendamento antes da temporada, que abre em 1º de abril. Ataíde é o principal. Belmira gerencia a equipe. Tibério escreve o programa. Ione fala com as escolas.

Ataíde leva a tabela das três peças e propõe gastar em duas delas:

- **Código da visita:** dois dias com seis escolas, para escolher um formato que caiba no cartaz e nunca precise mudar.
- **Envio de avisos:** uma **chave** que desliga o envio sem tirar o sistema do ar. Custa 8 horas.
- **Tela:** decidida em dez minutos, com a promessa de olhar de novo em maio.

Belmira não gosta: "são três dias, e a temporada tem data". Os dois refazem o plano na frente de Isaura, e o relatório mensal sai da primeira entrega. A diretora aceita e pede que isso fique escrito, com o nome dela. É ela quem vai ficar sem o relatório.

**O dia, 14 de abril.** Às 17h40, Tibério põe no ar uma versão que melhora o texto dos avisos.

```svg alt="Linha do tempo de uma tarde. 17h40, versão nova no ar. 17h52, uma escola liga. 18h00, a causa. 18h05, o envio é desligado, com 312 avisos já mandados. 10h05 do dia seguinte, versão corrigida. À esquerda, o que o sistema fazia; à direita, o que as pessoas sabiam" legenda="Leia de cima para baixo. À esquerda, o sistema; à direita, as pessoas. Entre 17h40 e 18h05 os avisos saem. Depois, o envio fica parado por 16 horas."
<svg viewBox="0 0 400 404" font-family="system-ui"><rect width="400" height="404" fill="#0f1419"/><rect x="193" y="66" width="14" height="180" fill="#6aaeff" opacity=".35"/><rect x="193" y="246" width="14" height="126" fill="#fb8b8b" opacity=".35"/><g transform="translate(84 8) scale(1.2)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="118" y="28" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">sistema</text><g transform="translate(256 8) scale(1.2)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="290" y="28" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">pessoas</text><path d="M200 48V396" fill="none" stroke="#a9b7c6" stroke-width="3"/><circle cx="200" cy="66" r="7" fill="#6aaeff"/><text x="216" y="71" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">17h40</text><text x="182" y="63" font-size="15" text-anchor="end" fill="#e6edf3">versão nova</text><text x="182" y="82" font-size="15" text-anchor="end" fill="#e6edf3">avisos saindo</text><circle cx="200" cy="126" r="7" fill="#f472b6"/><text x="184" y="131" font-size="15" text-anchor="end" fill="#f472b6" font-weight="700">17h52</text><text x="218" y="123" font-size="15" text-anchor="start" fill="#e6edf3">uma escola liga:</text><text x="218" y="142" font-size="15" text-anchor="start" fill="#e6edf3">o dia está errado</text><circle cx="200" cy="186" r="7" fill="#f472b6"/><text x="184" y="191" font-size="15" text-anchor="end" fill="#f472b6" font-weight="700">18h00</text><text x="218" y="183" font-size="15" text-anchor="start" fill="#e6edf3">a causa: cortou</text><text x="218" y="202" font-size="15" text-anchor="start" fill="#e6edf3">um algarismo</text><circle cx="200" cy="246" r="7" fill="#fb8b8b"/><text x="216" y="251" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">18h05</text><text x="182" y="243" font-size="15" text-anchor="end" fill="#e6edf3">envio desligado</text><text x="182" y="262" font-size="15" text-anchor="end" fill="#e6edf3">312 já saíram</text><circle cx="200" cy="306" r="7" fill="#facc15"/><text x="184" y="311" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">19h00</text><text x="218" y="303" font-size="15" text-anchor="start" fill="#e6edf3">cancelam uma visita:</text><text x="218" y="322" font-size="15" text-anchor="start" fill="#e6edf3">o aviso não sai</text><circle cx="200" cy="372" r="7" fill="#34d399"/><text x="216" y="377" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">10h05</text><text x="182" y="369" font-size="15" text-anchor="end" fill="#e6edf3">dia seguinte:</text><text x="182" y="388" font-size="15" text-anchor="end" fill="#e6edf3">versão ensaiada</text><circle class="pulso" r="4" fill="#ffffff"><animateMotion dur="7s" begin="0s" repeatCount="indefinite" path="M200 50V394"/></circle></svg>
```

Às 17h52, uma escola liga para Ione: o aviso diz dia 3, e a visita é no dia 13. Às 18h, Tibério entende. O texto novo corta o primeiro algarismo dos dias com dois. Os avisos saem a cada cinco segundos, mais ou menos, um por escola: 312 em 25 minutos.

Há três caminhos, e cada um piora algo:

| caminho | em quanto tempo | piora |
|---|---|---|
| pôr no ar a versão de ontem | 10 minutos, sem ensaio | não sabe ler os 9 agendamentos feitos desde as 17h40 |
| corrigir e passar pelo ensaio | 50 minutos | mais uns 600 avisos saem enquanto isso |
| desligar a chave do envio e corrigir com calma | 1 minuto | **todos** os avisos param, e não só os errados |

Tibério quer corrigir na hora: "é uma linha". Ataíde pergunta há quanto tempo ele está acordado. Belmira decide: "Desliga. A gente conserta amanhã, com o ensaio, e ninguém escreve para escola nenhuma hoje à noite." Às 18h05 o envio para.

Restava o que não volta. Dos 312 avisos, **221 tinham o dia errado**. Nenhum botão os recolhe. Na manhã seguinte, Ione escreve às 312, porque quem recebeu o certo também precisa saber que o dele está certo. O texto tem três linhas, começa pela data correta e traz um telefone.

**O que ninguém previu.** Às 19h, o segundo caminhão quebrou, e alguém cancelou a visita do dia seguinte. O cancelamento era um aviso. O envio estava desligado. Às 7h da manhã, 38 crianças de uma escola rural viajaram 70 quilômetros até um portão fechado.

**O que foi dito na sala.** A primeira frase de Tibério foi "a culpa é minha, era uma linha". A de Ataíde foi: "A chave é desenho meu. Eu escrevi o que ela parava e não escrevi o que mais ela parava." Isaura ligou ela mesma para a escola rural, antes da reunião. Foi a única coisa que a diretora fez no lugar de alguém, e era a que só ela podia fazer.

**O que ficou por escrito.** "O envio passa a ter duas chaves: lembretes e cancelamentos. Desligar a primeira não toca na segunda. Quem desliga qualquer uma avisa Ione, que telefona para as visitas das próximas 24 horas. Ensaiado em 22 de abril, com 40 avisos de teste. Aceito por Ione, pelas escolas."

**Quem ganhou.** Umas 440 escolas que receberiam o dia errado enquanto se corrigia às pressas. Elas nunca vão saber. **Quem perdeu.** As 38 crianças, e a professora que tinha convencido as famílias. Também Isaura, que em junho ainda não tinha o relatório que cedera. **O que as 8 horas de janeiro compraram** foi um minuto às 18h05. O que faltou não foi a volta. Foi a lista do que ela levava junto.

**Em uma frase:** a volta barata também tem uma coluna do que piora.

# linhas
## Por dentro, uma mudança de banco é uma função, e a volta é a inversa dela
A linha 3 da folha, "formato gravado no histórico: 45 dias", é a mais cara. Vale abri-la, porque o motivo dela serve para qualquer banco de dados.

Pense no conteúdo de uma tabela como um ponto. A mudança de formato leva cada conteúdo possível no formato antigo, $a$, a um conteúdo no formato novo, $f(a)$. Voltar é ter uma função $g$ que devolva $a$ a partir de $f(a)$. Quando ela existe?

::: teorema A volta existe se, e só se, nada se confundiu
Seja $f: A \to B$ a mudança de formato. Existe $g: B \to A$ com $g(f(a)) = a$ para todo $a$ se, e somente se, $f$ é **injetora**: conteúdos diferentes em $A$ continuam diferentes em $B$.
:::

::: demonstracao
Se $g$ existe e $f(a) = f(a')$, então $a = g(f(a)) = g(f(a')) = a'$; logo $f$ é injetora. No outro sentido, se $f$ é injetora, cada $b$ que veio de algum $a$ veio de um só. Defina $g(b)$ como esse $a$, e escolha um valor qualquer de $A$ para os $b$ que não vieram de ninguém. Então $g(f(a)) = a$ sempre.
:::

É a irreversibilidade lógica de Landauer aplicada a uma tabela [@landauer1961]. Trocar `fone` por `telefone` é injetor: nenhum registro se confunde com outro. Guardar só o DDD não é: milhões de números viram "11". Nenhuma ferramenta, por mais cara, devolve o que duas linhas iguais já não dizem.

Quando a mudança é descrita por regras entre dois esquemas, a própria ideia de inversa fica escorregadia, porque uma regra pode admitir vários resultados para a mesma entrada e várias entradas para o mesmo resultado. Ronald Fagin precisou dar uma definição formal de inversa para esse caso e mostrou como construí-la, quando existe, para uma família importante de regras [@fagin2007].

## Uma lei brasileira que mandou jogar fora os restos
Há um exemplo de $f$ não injetora que todo o país executou no mesmo dia. Em 1º de julho de 1994, saldos em cruzeiros reais viraram saldos em reais. A lei da conversão manda usar quatro casas decimais no quociente e, em todo pagamento e registro contábil, desprezar o que for menor que um centavo de real. As sobras das instituições financeiras deviam ir para o Tesouro Nacional, para programas contra a fome e a miséria [@lei9069, art. 12].

A lei deixa o valor da paridade para o Banco Central. Para a conta, use 2.750 cruzeiros reais por real, o que dá 27,50 por centavo, e considere só saldos inteiros em cruzeiros reais.

```sql rodar
with contas as (
  select range as antes from range(0, 27500)
), troca as (
  select antes, floor(antes / 27.5)::int as centavos
  from contas
)
select count(distinct antes) as valores_antes,
       count(distinct centavos) as valores_depois,
       min(antes) filter (where centavos = 4) as menor,
       max(antes) filter (where centavos = 4) as maior
from troca;
```

São 27.500 valores possíveis antes e 1.000 depois. Quem tem hoje 4 centavos podia ter qualquer valor de 110 a 137 cruzeiros reais. A partir do saldo novo, **a volta não existe**, e isso não é um defeito do sistema de nenhum banco. Está na regra. A lei fez o certo ao dizer, por escrito, para onde iam as sobras: já que a informação se perde, alguém precisa decidir quem fica com ela.

A conversão de moeda é rara. O mesmo desenho aparece toda semana em mudanças pequenas:

| Mudança | O que se confunde | O que guardar para poder voltar |
|---|---|---|
| Arredondar ou encurtar um número | Valores próximos | O resto, ou o valor original |
| Juntar cadastros repetidos | Quem era quem antes da junção | A lista de qual virou qual |
| Juntar dois campos em um | Onde um acabava e o outro começava | Os dois campos |
| Trocar sete situações por três | As que caíram na mesma | A situação antiga |
| Trocar vazio por um valor padrão | "Não sei" e "é zero" | Uma marca de "foi preenchido" |
| Apagar uma coluna | Tudo o que ela dizia | A coluna, em outro lugar |
| Trocar o texto por um código de mão única | O texto | Nada; aqui perder é o objetivo |

A última linha lembra que irreversível às vezes é o que se quer. Senhas são guardadas assim de propósito. Quem protege dados pessoais quer apagar sem volta, e a aula [aula:descarte] mostra como provar que apagou.

A segunda linha é a mais traiçoeira. Juntar dois cadastros parece limpeza. Se a junção errou e uniu duas pessoas de mesmo nome, os pedidos feitos depois pertencem a uma das duas, e ninguém sabe a qual. A quinta linha é assunto de [aula:null].

## Quanto custa, em espaço, comprar a volta de volta
Se o problema é a perda, a saída é guardar o que se perderia. Quanto espaço isso pede? Menos do que se imagina, e dá para saber exatamente.

::: teorema O tamanho do bilhete de volta
Seja $n$ o maior número de conteúdos antigos que caem no mesmo conteúdo novo. Então existe uma anotação $h(a)$, com $n$ valores possíveis, tal que o par $(f(a), h(a))$ permite voltar. Nenhuma anotação com menos de $n$ valores permite.
:::

::: demonstracao
Para cada $b$, numere de $0$ a no máximo $n-1$ os $a$ com $f(a) = b$, e chame de $h(a)$ o número de $a$. Se $(f(a), h(a)) = (f(a'), h(a'))$, os dois estão no mesmo grupo e têm o mesmo número, logo $a = a'$. O par é injetor, e o teorema anterior dá a volta.

Se $h$ tivesse menos de $n$ valores, tome um grupo com $n$ conteúdos. Dois deles receberiam a mesma anotação, porque há mais conteúdos do que valores. Eles teriam o mesmo par, e a volta não existiria.
:::

No caso da moeda, cada centavo recebe 27 ou 28 valores. A anotação precisa de 28 valores, que cabem em 5 bits, porque $2^4 = 16$ é pouco e $2^5 = 32$ dá. **Cinco bits por conta era o preço de poder voltar.**

```sql rodar
with troca as (
  select range as antes,
         floor(range / 27.5)::int as centavos
  from range(0, 27500)
), bilhete as (
  select *, antes - ceil(centavos * 27.5)::int as resto
  from troca
)
select min(resto) as menor_resto, max(resto) as maior_resto,
       count(*) filter (
         where ceil(centavos * 27.5)::int + resto <> antes
       ) as voltas_erradas
from bilhete;
```

Com o resto guardado, as 27.500 voltas dão certo. É o que a equipe do Banco Alameda faz quando grava a versão do formato em cada registro: um campo pequeno que diz por qual caminho aquele registro veio.

## A volta que funciona no dia 1 pode falhar no dia 2
O teorema da volta tem uma hipótese escondida: ele só fala de conteúdos que **vieram** do formato antigo. No minuto seguinte à mudança, alguém grava uma coisa nova. Se o formato novo permite dizer o que o antigo não sabia dizer, nasce um conteúdo sem par.

::: teorema A volta sob uso
Seja $U \subseteq B$ o conjunto de conteúdos que podem existir depois de um tempo de uso no formato novo. A volta sem perda e sem combinação extra existe se, e somente se, $f$ é injetora e $U \subseteq f(A)$.
:::

::: demonstracao
Se as duas condições valem, cada conteúdo em $U$ tem exatamente um antigo correspondente, e a inversa o encontra. Se $f$ não é injetora, o primeiro teorema já impede. Se existe $u \in U$ fora de $f(A)$, nenhum conteúdo antigo é transformado em $u$; qualquer $a$ que se escolha para representá-lo, ao ser levado de novo ao formato novo, dá $f(a) \ne u$. Algo do que $u$ dizia se perdeu.
:::

O exemplo mais comum é inocente. O campo de telefone aceitava um número e passa a aceitar vários. A mudança é injetora: quem tinha um continua com um. No primeiro cliente que cadastra dois, a volta deixa de existir sem uma escolha: qual dos dois fica?

Isso separa duas datas que quase todo plano mistura. A **data da troca** é quando o programa novo entra. A **data do primeiro registro sem par** é quando a volta passa a perder alguma coisa. Entre as duas, voltar é limpo. A segunda pode ser adiada de propósito: publique o formato que aceita vários telefones e mantenha a tela que só deixa cadastrar um, por duas semanas. A capacidade nova existe e ninguém a usa. Se o formato der problema, a volta está inteira.

```svg alt="Linha do tempo com três trechos: antes da troca, volta limpa; entre a troca e o primeiro registro sem par, volta limpa; depois dele, a volta perde dados, e a perda cresce" legenda="Leia da esquerda para a direita. A volta não acaba no dia da troca. Ela acaba no primeiro registro que o formato antigo não sabe dizer. O trecho do meio pode ser esticado de propósito."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><rect x="14" y="92" width="106" height="62" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="67" y="118" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">antes</text><text x="67" y="140" font-size="15" text-anchor="middle" fill="#e6edf3">volta limpa</text><rect x="120" y="92" width="130" height="62" fill="#3a3a1c" stroke="#facc15" stroke-width="2.5"/><text x="185" y="118" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">esticável</text><text x="185" y="140" font-size="15" text-anchor="middle" fill="#e6edf3">volta limpa</text><rect x="250" y="92" width="136" height="62" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="318" y="118" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">em uso</text><text x="318" y="140" font-size="15" text-anchor="middle" fill="#e6edf3">volta perde</text><path d="M120 60V92M250 60V92" stroke="#e6edf3" stroke-width="2.5"/><text x="120" y="48" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">troca</text><text x="262" y="48" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">1º registro sem par</text><path d="M250 220H386V180Z" fill="#fb8b8b" opacity=".6"/><path d="M14 220H386" stroke="#94a3b8" stroke-width="2"/><text x="14" y="208" font-size="15" text-anchor="start" fill="#a9b7c6">o que a volta perde</text><text x="132" y="242" font-size="15" text-anchor="middle" fill="#34d399">zero</text><text x="330" y="242" font-size="15" text-anchor="middle" fill="#fb8b8b">cresce</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M14 166H386"/></circle></svg>
```

O ponto em que os dados novos deixam de ir para o sistema antigo, em uma migração, é parente próximo desta segunda data. O planejamento dele está em [aula:corte], e as duas gravações que o adiam, em [aula:bidirecional].

## O banco que guarda o bilhete sozinho
Até onde isso pode ser automático? Kai Herrmann e colegas, da universidade técnica de Dresden, construíram um protótipo em que várias versões do esquema convivem no mesmo banco. A equipe escreve a mudança em uma linguagem própria, em que cada operação tem ida e volta. O que uma operação perderia vai para **tabelas auxiliares**, criadas pelo próprio sistema. O artigo demonstra que os dados gravados em uma versão são lidos sem perda na outra, também em sequências de mudanças e depois de novas gravações [@herrmann2017, p. 4, 7 e 8].

O ganho de escrita é grande. No exemplo dos autores, criar a segunda versão pediu 3 linhas na linguagem deles e 359 em SQL escrito à mão; mover os dados para ela pediu 1 linha contra 182 [@herrmann2017, p. 9]. O preço também está no artigo: ler e gravar pela versão que não está guardada fisicamente custa mais, e o custo cresce com o número de mudanças entre as duas [@herrmann2017, p. 3].

Duas ressalvas. É um protótipo de pesquisa, avaliado pelos autores, e não encontramos nesta busca um estudo do uso dele em empresa. E ele resolve a primeira das três perguntas da aula, a do estado. A tabela auxiliar não chama de volta um aviso enviado.

A lição que fica para quem não tem essa ferramenta é o princípio: **a volta se escreve junto com a ida**, no mesmo dia, pela mesma pessoa, enquanto ela ainda lembra o que cada campo queria dizer.

## Quatro trancas, e a perda é só a primeira
A injetividade explica quando a volta é impossível. Muitas voltas possíveis também não acontecem. Uma mudança de banco fica irreversível, na prática, por quatro caminhos.

**1. A informação se perdeu.** É o teorema. A ferramenta do banco ajuda pouco a perceber. No PostgreSQL, por exemplo, apagar uma coluna é rápido e não remove os dados do disco na hora: a coluna fica invisível, e o espaço é recuperado aos poucos [@pgalter, notas]. O comando parece leve, a tabela não encolhe, e do lado de quem consulta o dado já não existe. Não confunda o resto no disco com uma volta: ela não é prometida a ninguém.

**2. O formato novo já disse coisas novas.** É a volta sob uso. Ela não depende de erro nenhum. Depende de sucesso. Os bancos sabem voltar no tempo: o PostgreSQL restaura uma cópia e repete as gravações até o instante escolhido. O que veio depois desse instante fica de fora do banco restaurado. O manual compara o assunto a histórias de viagem no tempo e universos paralelos, e a comparação é técnica: cada recuperação abre uma **linha do tempo** nova, para não sobrescrever a antiga [@pgpitr, seção sobre linhas do tempo]. Voltar no tempo devolve o passado e deixa a semana de trabalho das pessoas em outro universo.

**3. O dado saiu de casa.** Um arquivo mandado ao parceiro, um relatório, uma planilha no computador de alguém. O banco volta; as cópias, não. A quantidade dessas cópias quase nunca está escrita.

**4. Voltar também para o serviço.** Uma mudança que reescreve a tabela inteira trava quem a usa, e a volta pode reescrevê-la outra vez. Willie Silva acompanhou o banco de um sistema de contabilidade brasileiro ao longo de 72 meses, com 1.499 operações de mudança. Em 64 desses meses houve alguma mudança, e em 63 deles havia ao menos uma operação capaz de bloquear o acesso aos dados [@silva2023esquema, p. 35 e 36]. Nos experimentos dele, as sugestões da indústria reduziram muito o tempo parado e, em bases muito grandes, não o suficiente para quem usa o sistema [@silva2023esquema, resumo].

A mesma dissertação traz um achado que vale guardar para a parte "Quebre de propósito". Ao tentar repetir o histórico de mudanças em uma cópia antiga, o autor descobriu que a ferramenta de controle de esquema não conseguia reproduzir todas. A empresa nunca tinha precisado fazer isso, e não sabia [@silva2023esquema, p. 69 e 70].

::: exemplo A folha do formato, relida com as quatro trancas
| Tranca | Pergunta | Resposta no Banco Alameda |
|---|---|---|
| Perda | Dois avisos diferentes ficam iguais? | Não, se a data continuar com a hora |
| Novidade | O formato novo diz algo que o antigo não diz? | Sim, o canal de envio; adiado por duas semanas |
| Cópias fora | Quem recebe o histórico? | O atendimento, por um arquivo diário |
| Parada | A volta trava a tabela? | Sim, por horas; será feita em lotes |

Três das quatro têm resposta que diminui a volta **sem mudar o formato escolhido**. O número 45 não era uma propriedade do formato. Era uma propriedade do plano.
:::

## Quatro comandos para quatro estragos
Às duas da manhã, a volta é um comando que alguém digita. Se há um só, com opções, a pessoa cansada escolhe a errada. Na prática da autora, cada estrago tem um **verbo próprio**, e cada verbo diz quando não é a resposta.

| verbo | o que faz | o que se perde | não é a resposta quando |
|---|---|---|---|
| repetir | roda de novo o que falhou | nada, se o passo aceita repetição | a falha volta sempre igual |
| desfazer | aplica o passo inverso | o que o jeito antigo não sabe dizer | já houve uso no formato novo |
| refazer | apaga o resultado e calcula outra vez | horas, e correções feitas à mão | a origem não guarda mais o passado |
| apagar | destrói a origem | tudo o que não tem cópia | alguém ainda pergunta "e se?" |

"Forçar" não entra na lista. É o nome que se dá quando ninguém quis dizer o que o comando faz.

```svg alt="Escada de quatro degraus que desce: repetir, desfazer, refazer e apagar. Um ponto desce os degraus. No último há um cadeado e a frase digite o nome" legenda="Cada degrau desce um pouco mais fundo na perda. Os três primeiros só pedem o comando. O último pede que a pessoa digite o nome do que vai sumir."
<svg viewBox="0 0 400 338" font-family="system-ui"><rect width="400" height="338" fill="#0f1419"/><rect x="14" y="20" width="372" height="58" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(24 34) scale(1.25)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="64" y="45" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">repetir</text><text x="64" y="66" font-size="15" text-anchor="start" fill="#e6edf3">perde nada</text><rect x="72" y="86" width="314" height="58" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(82 100) scale(1.25)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><text x="122" y="111" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">desfazer</text><text x="122" y="132" font-size="15" text-anchor="start" fill="#e6edf3">perde o que é novo</text><rect x="130" y="152" width="256" height="58" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><g transform="translate(140 166) scale(1.25)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4l-8 4l8 4l8 -4l-8 -4" /><path d="M4 12l8 4l8 -4" /><path d="M4 16l8 4l8 -4" /></g><text x="180" y="177" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">refazer</text><text x="180" y="198" font-size="15" text-anchor="start" fill="#e6edf3">perde horas</text><rect x="188" y="218" width="198" height="58" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(198 232) scale(1.25)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="238" y="243" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">apagar</text><text x="238" y="264" font-size="15" text-anchor="start" fill="#e6edf3">perde a origem</text><rect x="14" y="288" width="372" height="40" rx="9" fill="#2a1518" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(24 294) scale(1.1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 13a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v6a2 2 0 0 1 -2 2h-10a2 2 0 0 1 -2 -2v-6" /><path d="M11 16a1 1 0 1 0 2 0a1 1 0 0 0 -2 0" /><path d="M8 11v-4a4 4 0 1 1 8 0v4" /></g><text x="60" y="313" font-size="15" text-anchor="start" fill="#e6edf3">o último pede o nome do alvo, digitado</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="5s" begin="0s" repeatCount="indefinite" path="M360 34L360 100L360 166L360 232"/></circle></svg>
```

Duas travas completam a escada, e servem só para o fim dela.

**Primeiro o plano com o preço, depois a ordem.** O comando perigoso, chamado sozinho, não executa. Ele imprime os passos, a ordem, quantas linhas somem e quanto custa. Para rodar, a pessoa repete o comando com o número que alguém aprovou. O jeito preguiçoso de chamar passa a ser o jeito seguro, e a aprovação fala de um número, e não de uma ideia.

**O nome do alvo, digitado.** "Tem certeza?" recebe um sim automático. Digitar `agenda-ensaio` obriga a ler se está escrito `ensaio`.

A pesquisa explica por que reservar isso para poucos casos. Anthony Vance e colegas acompanharam, com ressonância e rastreio do olhar, pessoas que viam avisos de segurança ao longo de uma semana de trabalho. A atenção caiu muito ao longo da semana, com recuperação só parcial entre um dia e outro. Avisos que mudavam de aparência resistiram mais [@vance2017]. Lemos o resumo, e eram avisos de segurança, e não comandos de operação. A leitura para cá é da aula: **confirmação em tudo é confirmação em nada**. Se a sua equipe digita o nome do alvo dez vezes por dia, ela já não o lê.

O preço dos quatro verbos é real. Quem tem experiência digita mais, e são quatro textos para manter. Se dois verbos têm o mesmo efeito, junte-os.

## O que o direito já sabia sobre a porta que não volta
A regra das duas primeiras linhas do fim da folha, "até 2 dias, na hora; acima de 20, com comparação", tem uma prima no Código de Processo Civil. O juiz pode antecipar um resultado quando o direito parece provável e a demora é perigosa. Não pode quando houver perigo de irreversibilidade dos efeitos [@cpc2015, art. 300]. É a porta de um lado proibida para decisões tomadas com pouca informação.

Fabrício Pozatti dedicou uma dissertação na PUCRS a mostrar onde a regra falha. Há casos em que a satisfação imediata do direito é necessária **e** produz efeitos irreversíveis. Aplicar a proibição ao pé da letra sacrifica o direito provável para proteger o improvável. Ele defende que a regra pode ser superada no caso concreto, olhando o grau de probabilidade, os bens em jogo e o tamanho do prejuízo para **as duas partes** [@pozatti2017, resumo]. Leandro Pamplona, na mesma universidade e ainda sob o código anterior, discordava do remédio e não do problema: em vez de abrir exceções por proporcionalidade, propôs criar uma medida própria para casos urgentes e irreversíveis, com indenização se o juízo apressado estivesse errado [@pamplona2010, introdução e conclusão].

O sumário de Pamplona dá nome ao que falta na porta de um lado só: **irreversibilidade recíproca** [@pamplona2010, sumário, item 2.4.1]. Agir não tem volta, e não agir também não. A frase "é irreversível, então vamos com calma" supõe que esperar é reversível. Quando não é, a calma é uma das duas apostas, e não um lugar seguro.

O código oferece ainda duas ferramentas que servem fora do tribunal. A primeira é a **caução**: quem pede a medida pode ter de deixar uma garantia para cobrir o dano do outro, com dispensa para quem não pode pagar [@cpc2015, art. 300, § 1º]. A segunda é a responsabilidade: quem obteve a medida e perdeu no fim responde pelo prejuízo que ela causou [@cpc2015, art. 302]. Traduzindo para a reunião de quinta-feira: se a diretoria quer começar já com o formato incerto, a pergunta boa não é "é seguro?". É "quem reserva os 45 dias, e de qual orçamento eles saem se der errado?".

A comparação tem limite. Um processo tem duas partes, um juiz e regras de prova. Uma equipe costuma ser parte e juiz ao mesmo tempo, e o cliente prejudicado não está na sala. Isso é um motivo para levar a pergunta mais a sério, e não menos.

# quebre
## A volta que piorou: 45 minutos na Knight Capital
A mensagem da primeira passada, "tudo desfeito, bom fim de semana", estava errada e não machucou muito. Há um caso público em que desfazer foi o que mais machucou.

Em 1º de agosto de 2012, a corretora americana Knight Capital estreou um programa novo no seu sistema de envio de ordens. O relato abaixo é da autoridade do mercado de capitais dos Estados Unidos, na ordem que encerrou o processo. O programa foi copiado para sete dos oito servidores. No oitavo, ficou o antigo, com uma função abandonada havia anos e ainda capaz de rodar. A equipe tinha reaproveitado, para ligar a função nova, o mesmo sinal que antes ligava a função velha. As ordens que passavam pelo oitavo servidor acordaram o código esquecido, que passou a comprar e vender sem parar [@sec2013, p. 5 e 6].

A equipe procurou a causa com o sistema no ar. Em uma das tentativas, **desinstalou o programa novo dos sete servidores em que ele estava certo**. O sinal continuou chegando. Sem o programa novo, os sete passaram a fazer o que o oitavo fazia [@sec2013, p. 8]. Em cerca de 45 minutos foram 4 milhões de execuções, e a perda passou de 460 milhões de dólares [@sec2013, p. 2 e 6].

Compare com as definições desta aula. A volta do **programa** existia e foi executada com sucesso. O que não voltou foi o resto do estado: o sinal reaproveitado, que clientes já mandavam. A combinação "programa antigo com sinal novo" nunca tinha existido antes, e portanto não era uma volta. Era um terceiro estado, que ninguém tinha testado.

Fica uma regra que cabe em uma linha: **voltar leva a um lugar conhecido só quando tudo volta junto**. Para cada mudança, liste o que ela tocou além do programa: sinais, configurações, filas, formatos, tarefas agendadas. O que não estiver na lista de volta define o terceiro estado.

::: limite O que este caso não prova
O documento é um acordo com o regulador, que buscava falhas de controle. A empresa o aceitou sem admitir nem negar as conclusões [@sec2013, p. 1]. A decisão de desinstalar foi tomada sob pressão, com informação ruim. O caso mostra que uma volta pode piorar. Não mostra com que frequência isso acontece.
:::

## Quarenta e três segundos que custaram um dia: GitHub
Em 21 de outubro de 2018, uma manutenção de rotina cortou por 43 segundos a ligação entre dois centros de dados do GitHub nos Estados Unidos. O sistema que cuida dos bancos fez o que devia: elegeu novos servidores principais na costa oeste. A ligação voltou, e os programas começaram a gravar lá [@github2018].

Por que não voltar para o leste em seguida? Porque cada lado já tinha gravações que o outro não tinha. No leste, alguns segundos que não chegaram a ser copiados. No oeste, quase 40 minutos de trabalho de pessoas do mundo inteiro quando a equipe entendeu a situação. A empresa escreveu que essas gravações tiraram da mesa qualquer opção que não fosse seguir adiante. O serviço ficou degradado por 24 horas e 11 minutos [@github2018].

É o teorema da volta sob uso com relógio. No segundo 43, a volta era quase limpa. No minuto 40, tinha acabado. Ninguém tomou uma decisão nesse intervalo: **a porta se fechou pelo uso normal**. Um dos bancos mais movimentados tinha 954 gravações presas no lado errado [@github2018]. Pouco em volume, suficiente para impedir a volta.

Dois detalhes do relato merecem ser copiados. A equipe **escolheu** ficar mais tempo fora do ar para não perder dados, e disse isso com clareza: entre as três perguntas da aula, pôs o estado dos dados na frente do conforto de quem usava. E o tempo de restaurar as cópias era conhecido, porque o procedimento é testado todo dia; o que nunca tinham feito era reconstruir um conjunto inteiro a partir delas. Conhecer a peça não é o mesmo que conhecer a volta completa.

## Cinco caminhos de volta e só um aberto: GitLab
Em 31 de janeiro de 2017, durante um atendimento a um problema de carga, uma pessoa da equipe do GitLab.com apagou a pasta de dados de um banco pensando que estava no servidor secundário. Era o principal. Percebeu em um ou dois segundos. Já tinham ido cerca de 300 gigabytes [@gitlab2017].

O apagão é humano, e o relato da empresa trata a pessoa com respeito. O que interessa é o que veio depois. A tabela resume os caminhos de volta que o texto descreve [@gitlab2017].

| Caminho de volta | O que se acreditava | O que havia |
|---|---|---|
| Cópia lógica diária | Uma cópia por dia, guardada fora | O depósito vazio: a ferramenta era de versão incompatível e falhava |
| Aviso de falha da cópia | Um e-mail se algo desse errado | Os e-mails eram recusados na chegada |
| Imagem do disco na nuvem | Ligada em todos os servidores | Não ligada nos de banco, porque as outras cópias bastariam |
| Servidor secundário | Pronto para assumir | Já apagado, à espera de ser refeito |
| Imagem para o ambiente de teste | Serve para testes, e não para desastres | A única que funcionou, feita à mão 6 horas antes |

A volta aconteceu pelo caminho que ninguém tinha planejado, por sorte de calendário. Copiar os dados levou cerca de 18 horas, em discos lentos escolhidos para economizar. Perderam-se cerca de seis horas de gravações, com uma estimativa de 5 mil projetos, 5 mil comentários e 700 contas [@gitlab2017].

Observe a terceira linha. A imagem do disco ficou desligada **porque** se confiava nas outras cópias. Cada proteção baixou a guarda da seguinte. Quem conta mecanismos de volta conta a confiança, e não a volta. O livro do Google sobre confiabilidade fecha o capítulo sobre dados com a mesma lição: você só sabe que consegue recuperar um estado recente se de fato o recupera [@sredados, seção sobre testar a recuperação].

Os três casos cobrem três peças da definição. Na Knight faltou o **estado inteiro**. No GitHub acabou o **prazo**. No GitLab não existia o **ensaio**.

```svg alt="Três casos e a peça que faltou em cada um: Knight Capital, o estado inteiro; GitHub, o prazo; GitLab, o ensaio" legenda="Cada linha é um caso real. À esquerda, o que a equipe tinha. À direita, tracejada, a peça da definição que faltou."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="16" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">o que tinham</text><text x="384" y="28" font-size="15" text-anchor="end" fill="#a9b7c6">o que faltou</text><rect x="14" y="42" width="182" height="58" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="105" y="66" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Knight Capital</text><text x="105" y="88" font-size="15" text-anchor="middle" fill="#a9b7c6">o programa antigo</text><path d="M196 71H236" stroke="#fb8b8b" stroke-width="2.5"/><path d="M246 71l-11 -6v12z" fill="#fb8b8b"/><rect x="248" y="42" width="138" height="58" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="317" y="77" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">estado inteiro</text><rect x="14" y="116" width="182" height="58" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="105" y="140" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">GitHub</text><text x="105" y="162" font-size="15" text-anchor="middle" fill="#a9b7c6">o lado leste vivo</text><path d="M196 145H236" stroke="#facc15" stroke-width="2.5"/><path d="M246 145l-11 -6v12z" fill="#facc15"/><rect x="248" y="116" width="138" height="58" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="317" y="151" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">prazo</text><rect x="14" y="190" width="182" height="58" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="105" y="214" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">GitLab</text><text x="105" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">cinco caminhos</text><path d="M196 219H236" stroke="#c084fc" stroke-width="2.5"/><path d="M246 219l-11 -6v12z" fill="#c084fc"/><rect x="248" y="190" width="138" height="58" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="7 5"/><text x="317" y="225" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">ensaio</text></svg>
```

## Quando esperar também não tem volta
A regra "se é irreversível, espere e aprenda" tem um teorema por trás, e o teorema tem condições. Larry Epstein as formulou em 1980. Alistair e David Ulph examinaram o caso do aquecimento global e mostraram que nem o modelo mais simples do problema satisfaz as condições suficientes de Epstein. Não dá, portanto, para usar aquele resultado para dizer se a irreversibilidade recomenda agir mais ou menos agora [@ulph1997]. Eles propõem outra condição, e a lição para nós está na dúvida.

O motivo é o mesmo da irreversibilidade recíproca. Há duas coisas que não voltam. O dinheiro posto em uma obra não volta. O gás solto no ar também não. Cada uma puxa a prudência para um lado.

Traga para o banco. Trocar um sistema antigo é difícil de desfazer. Manter o sistema antigo por mais dois anos também é: as pessoas que o conhecem se aposentam, o fornecedor encerra o suporte, os contratos se renovam. Uma comparação honesta tem duas colunas.

| | Se agir e estiver errado | Se esperar e estiver errado |
|---|---|---|
| O que se perde para sempre | O formato antigo dos registros novos | O conhecimento de quem sai em junho |
| O que se perde e volta com trabalho | 45 dias | 3 semanas |
| Quem sente primeiro | O atendimento | A equipe que herda o sistema |

Quando só a primeira coluna está escrita, a reunião quase sempre decide esperar, e chama isso de prudência. **Peça a segunda coluna.** O custo de adiar tem aula própria, [aula:atrasocusto].

Um trabalho teórico recente leva o ponto a um lugar desconfortável. Nicholas Kirk estuda jogos em que o fracasso é definitivo e as pessoas reagem ao que ficam sabendo. Nesses modelos, informação mais precisa pode **aumentar** a chance de colapso, porque cada notícia ruim é capaz de disparar uma reação sem volta [@kirk2026, resumo]. É teoria, em versão preliminar, sobre crises como falências e corridas. Não é licença para esconder problema de ninguém. Serve para lembrar que "vamos anunciar a dúvida e ver o que acontece" também é um ato, e que uma corrida de clientes não se desfaz com um segundo aviso.

## Guardar para poder voltar tem um lado escuro
A prateleira do chapéu ocupa espaço, e às vezes ocupa a vida de alguém.

**Guardar pode ferir quem pediu para ser apagado.** O apagamento em duas etapas, em que o dado some da tela e só é destruído depois de um prazo, é uma das melhores proteções contra erro. O mesmo capítulo do Google que a recomenda lembra que o prazo depende da política da organização e das leis aplicáveis, e que manter por muito mais de 60 dias pode não se justificar [@sredados, primeira camada]. Quando a pessoa pede a eliminação dos dados dela, a volta que protege a empresa contraria o pedido. O prazo do apagamento é uma decisão sobre pessoas, e não um parâmetro técnico.

**Guardar custa atenção.** Cada chave que permite voltar é um caminho a mais no programa, e cada caminho precisa de teste. O código abandonado da Knight era exatamente isto: uma possibilidade antiga que ninguém tinha retirado. A volta sem data de término vira a próxima armadilha. O documento do regulador nota que o código velho ficou nos servidores desde 2003 [@sec2013, p. 12].

**Poder voltar também prende.** Avinash Dixit estudou empresas que podem entrar em um mercado e sair dele, pagando em cada passagem. Mesmo com custos pequenos, aparece uma faixa em que ninguém se mexe: quem está fora não entra, e quem está dentro não sai, embora a situação que motivou a posição já tenha passado [@dixit1989]. A inércia, então, nem sempre é preguiça. Pode ser a resposta sensata a um custo de ida e volta. A diferença se vê perguntando "se estivéssemos do outro lado, voltaríamos para cá?". Se a resposta for não dos dois lados, é a faixa. Se for não só daqui, é hora de sair.

## O provisório que nasce com a substituta
"Depois a gente troca" é a promessa de volta mais comum, e a menos cumprida. O remendo funciona, ninguém o ama, e em cinco anos ninguém sabe por que ele existe.

A prática da autora é escrever, no dia em que o provisório nasce, três coisas: **a substituta**, **o fato que a chama** e **a fronteira** que manterá a troca pequena. Na Caravana, as distâncias entre escolas eram digitadas à mão por Ione, porque o serviço de mapas da prefeitura ainda não cobria a zona rural. O registro diz: "Tabela digitada até o serviço cobrir a zona rural. O resto do sistema pergunta a distância em um lugar só, com o mesmo formato que o serviço usa. Quando ele cobrir, a tabela é apagada. Se não cobrir até março, a aposta é revista."

A última frase é a que falta em quase todo remendo. Um fato pode não acontecer nunca, e então o provisório precisa de uma data em que a pergunta volta. A fronteira também tem custo: é código escrito para uma troca que talvez não venha. Vale quando a substituta tem nome. Se ninguém sabe o que viria no lugar, não é provisório. É a solução, e merece ser tratada como tal.

Há uma pessoa dentro disso. Quem escreveu o remendo precisa concordar em aposentar a própria obra. Convide-a para conduzir a troca.

## "É reversível" como frase de poder
A classificação é feita por alguém, em uma sala, e muda quem decide. Pela carta de 2016, a porta de dois lados dispensa consulta ampla. Quem ganha o direito de chamar uma escolha de reversível ganha o direito de não consultar. Três sinais mostram que a palavra virou atalho.

**A volta é prometida por quem não vai pagá-la.** A diretoria diz "se der errado, voltamos". A volta serão quatro noites da equipe de plantão e três dias do atendimento pedindo desculpas. Regra possível: só quem executa a volta pode declará-la barata.

**A reversibilidade é a da empresa.** Um modelo de crédito pode ser desligado em um minuto. As pessoas recusadas durante o teste não sabem que houve um teste, não recebem a oferta de novo e talvez tenham tomado dinheiro mais caro em outro lugar. Para elas a decisão foi definitiva. Na definição desta aula, o grupo $G$ precisa estar escrito. Se $G$ é "o time de produto", a frase "é reversível" é verdadeira e pequena.

**A volta nunca vem.** "Depois a gente revê" é uma forma educada de encerrar a discordância. Uma escolha que foi declarada reversível e nunca teve data de revisão deve ser tratada como definitiva, com o rigor correspondente. A discordância de quem perdeu a votação merece isso, e a aula [aula:discordar] mostra como registrá-la.

### Voltar barato diminui o estudo, e não a lista de quem precisa saber
A carta de 2016 entrega a porta de dois lados a uma pessoa ou a um grupo pequeno. Ela não pergunta quantos times passam pela porta. O modelo em cinco níveis da autora, que está em [aula:adr], responde primeiro a isso: o alcance escolhe o nível, e a dificuldade de voltar sobe um. A facilidade de voltar **não desce nenhum**.

| | volta limpa e barata | volta cara, ou que deixa marca |
|---|---|---|
| um time | nível 1: o time decide hoje | nível 2: a liderança técnica entra, com teste |
| vários times | nível 3: decide-se depressa, com comentários e a arquitetura | nível 4: três opções, custo de três anos, a gerência assina junto |

A linha separa quem participa. A coluna separa quanto estudar. No Banco Alameda, o texto do aviso fica no primeiro quadro, e Bento escolhe a palavra. Suponha agora que o horário do envio passe a valer para todos os canais. Ainda volta em um dia, e o rigor continua leve. Só que quatro equipes se organizam em torno das nove da manhã, e chamar a escolha de reversível não as avisa.

O formato do histórico é o caso difícil. Dados e atendimento leem esses registros: vários times, nível 3. Quarenta e cinco dias para voltar: sobe ao 4. A gerência teria de assinar um formato de registro, e Lia achou demais. Noemi não discutiu a regra. Perguntou: "o que faria isto voltar a ser 3?". A resposta estava na mesa: guardar a versão em cada registro e ensaiar a volta. Com a volta mais curta, a assinatura da gerência deixou de ser necessária. **Quem barateia a volta ganha também uma aprovação a menos**, e por um motivo legítimo.

O caminho errado chega ao mesmo lugar sem trabalho: escrever "é reversível" e ficar no nível 3. Por isso o registro deve trazer a prova junto do nível: "volta em 6 dias, ensaiada em 12 de março". No [adr_hub](https://github.com/sophie-pyxis/adr_hub), projeto publicado da autora, o nível é um número que a pessoa escolhe, e nenhum campo pergunta pela volta. Acrescente a frase no contexto. Subir um degrau por causa da volta é regra de experiência; não encontramos estudo que a teste.

::: debate Classificar ou baratear?
**A favor de classificar.** É rápido, qualquer pessoa entende, e ataca um mal real: comitês para escolher a palavra de um aviso.

**A favor de baratear.** O tipo da porta não é um fato, é resultado de projeto. Quem classifica cedo congela o que poderia melhorar. É a posição de Fowler.

**A posição desta aula.** Classifique para distribuir atenção, e gaste a atenção em baratear. Uma escolha da faixa cara deve sair da reunião com uma pergunta respondida: o que a traria para a faixa do meio, e quanto isso custa? Se ninguém perguntou, a comparação de três opções comparou os destinos e esqueceu os caminhos.
:::

## Decidir a direção sem fechar a porta
"Reversível" costuma virar desculpa para não decidir. Há um estado intermediário e útil, que a autora usa na prática: a **direção**. Ela diz para onde se vai, o que falta provar e em que data se decide.

O atendimento do Banco Alameda quer ver o histórico de avisos enquanto fala com o cliente. Bento já fez, nas noites dele, uma tela própria, em que a pessoa consulta e anota. A ferramenta de relatórios do banco oferece um painel pronto, que só mostra.

| opção | ganha | perde |
|---|---|---|
| tela própria | anotar ao lado do aviso | alguém precisa mantê-la todo mês |
| painel pronto | fica no ar nesta semana | nenhuma anotação |
| as duas, cada uma com a sua conta | todos contentes hoje | dois totais para o mesmo dia, mais cedo ou mais tarde |

Rosa, do atendimento, precisa de algo já. Lia teme mais um programa sem dono. Bento defende a tela com argumentos técnicos, todos corretos, e há outro que ele não diz: foi ele quem fez.

Noemi propõe começar pelo painel, e põe uma peça no meio. O painel não lê a tabela em que o programa grava. Lê uma **lista publicada**, com nomes que não mudam: cliente, dia, canal, situação. A equipe pode refazer a conta por trás sem quebrar a tela, e trocar de tela sem refazer a conta. O manual do PostgreSQL recomenda usar bastante esse recurso, a visão, porque ela esconde detalhes da tabela que podem mudar atrás de uma interface estável [@pgviews]. A ideia mais geral está em [aula:ocultar].

A peça tem preço. É mais uma coisa para manter, e protege só o nome. Se "situação" passar a contar também os avisos agendados, a tela continua no ar e diz outra coisa. Mudança de **sentido** pede aviso a quem lê, mesmo com o nome igual.

Depois Noemi escreve o registro:

- **Hoje:** painel pronto, lendo a lista publicada.
- **Direção:** tela própria, se anotar durante a ligação fizer falta.
- **O que falta provar:** em quantas ligações a pessoa precisou anotar. Rosa conta por oito semanas.
- **Regra:** acima de 1 em cada 10, a tela entra no plano do trimestre. Abaixo, a tela é encerrada, com agradecimento.
- **Quem decide:** Lia, em 20 de maio.

### Quem escreve a regra de parar?
Itamar Simonson e Barry Staw compararam maneiras de fazer as pessoas largarem um caminho que vai mal. Fixar antes um **mínimo a atingir**, que muda o rumo se não for alcançado, ficou entre as mais eficazes [@simonson1992]. William Boulding e colegas testaram algo parecido com executivos e trazem um limite sério. Comprometer-se com uma regra **escrita pela própria pessoa** ajudou pouco. Ajudaram mais uma regra já determinada e a entrada de outra pessoa na hora de decidir. Nenhum recurso eliminou o apego [@boulding1997]. Lemos os dois resumos. As situações eram de investimento e de lançamento de produto, e não de telas.

Por isso, na regra acima, Rosa conta, Lia decide, e o número não sai da mão de Bento. Isso o protege também. Se a tela voltar, ninguém dirá que foi por insistência dele.

Falta a conversa que o registro não faz. Bento ouviu "por enquanto, não" e entendeu "perdi meu tempo". Noemi conta o que ficou do trabalho dele: a lista publicada usa os quatro nomes que ele escolheu, e o registro diz isso. Ela não promete que a tela volta. Uma **direção** usada para adoçar um não é mentira. Se já se sabe que a tela nunca virá, a palavra certa é "recusada".

::: exercicio Direção ou recusa?
Um colega propôs trocar a ferramenta de envio. A equipe disse "é a direção, mas agora não". Escreva o registro em cinco linhas. Depois diga que sinal mostraria que era uma recusa disfarçada.
:::
::: solucao
As cinco linhas são: o que vale hoje, a direção, o que falta provar e quem mede, a regra com número, quem decide e quando. Exemplo de regra: "se os avisos atrasarem mais de 30 minutos em três dias de um mês, testamos a troca com 500 clientes".

O disfarce aparece quando falta número, quando falta data ou quando ninguém recebeu a tarefa de medir.

**Correção, de 0 a 5.** Separa o que vale hoje da direção (1). Regra com número, escrita antes (1). Quem mede não é quem propôs (1). Data e nome de quem decide (1). Aponta um sinal de recusa disfarçada (1).
:::

**Um degrau acima.** Uma principal conta quantas direções a organização tem abertas e quantas passaram da data. Uma diretora sabe que cada "por enquanto" dela segura alguém: ou põe data, ou solta a pessoa.

## O que não encontramos
Procuramos estudos que comparassem equipes que classificam decisões por reversibilidade com equipes que não classificam, medindo prazo ou resultado. Não encontramos nesta busca, feita no Crossref, no arXiv e na biblioteca brasileira de teses. Os relatos de empresa sustentam que volta automática e liberação aos poucos andam junto com publicação frequente. A teoria econômica sustenta que poder sair muda a disposição de entrar. A lógica sustenta quando a volta existe. O elo entre "usar a imagem das duas portas" e "decidir melhor" continua sendo experiência de gente séria, e não resultado medido.

# agora
## A ficha da volta, preenchida
A resposta mais útil desta aula cabe em meia página e acompanha a mudança. Este é o modelo, com o caso do formato do histórico. Tudo é fictício.

| Campo | Preenchimento |
|---|---|
| Mudança | Histórico de avisos passa a gravar canal, data com hora e versão do formato |
| Equivalente quer dizer | Todo aviso continua achável por cliente e por dia; a ordem das colunas não importa |
| Quem aceita | Lia, por dados; Rosa, pelo atendimento |
| Passo de volta | Ler os dois formatos; gravar no antigo; converter os registros marcados com versão 2 |
| Ensaiado em | 12 de março, com cópia de 200 mil avisos; levou 3 h 10 min |
| Primeiro registro sem par | Primeiro aviso com dois canais; a tela só libera isso em 2 de abril |
| Janela | Até 2 de abril, volta sem perda. De 2 a 30 de abril, perde-se o segundo canal. Depois, só adiante |
| Quem vigia | Comparação diária dos dois formatos; divergência acima de 0 avisa o plantão |
| O que não volta | Avisos já enviados; o arquivo diário já entregue ao atendimento |
| Quem paga a volta | 6 dias da equipe de avisos, reservados no trimestre |
| Se passar da janela | Lia retira a cópia antiga e apaga esta ficha do painel em 5 de maio |

Três campos fazem o trabalho pesado. **"Equivalente quer dizer"** evita que a volta vire discussão. **"Ensaiado em"** separa plano de esperança. **"Se passar da janela"** impede que a prateleira vire depósito.

A ficha não serve para tudo. Para o texto do aviso, uma frase resolve: "volta em 1 dia, trocando a configuração". Exigir a ficha de uma escolha barata recria o mal que a carta de 2016 descreve.

## O cartão das seis da tarde
A ficha da volta, acima, se preenche com calma. Este cartão se lê com pressa. Ele existe porque a volta costuma ter **dois caminhos, e nenhum traz tudo**.

```svg alt="De um problema no ar saem dois caminhos. O longo é uma mudança nova que passa pelo ensaio, 50 minutos. O curto põe no ar a versão de ontem, 10 minutos, sem ensaio. Fora dos dois, uma caixa diz o que não volta: o aviso já mandado" legenda="O caminho de cima compra prova e paga em tempo. O de baixo compra tempo e paga em prova. A caixa tracejada fica fora dos dois: nenhum caminho passa por ela."
<svg viewBox="0 0 400 338" font-family="system-ui"><rect width="400" height="338" fill="#0f1419"/><rect x="12" y="104" width="84" height="66" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(38 108) scale(1.25)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="54" y="160" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">no ar</text><rect x="136" y="14" width="248" height="92" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(146 22) scale(1.2)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="184" y="42" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">mudança nova</text><text x="148" y="70" font-size="15" text-anchor="start" fill="#e6edf3">passa pelo ensaio</text><g transform="translate(146 78) scale(0.9)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="176" y="95" font-size="15" text-anchor="start" fill="#a9b7c6">50 minutos</text><rect x="136" y="168" width="248" height="92" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><g transform="translate(146 176) scale(1.2)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><text x="184" y="196" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">versão de ontem</text><text x="148" y="224" font-size="15" text-anchor="start" fill="#e6edf3">sem ensaio</text><g transform="translate(146 232) scale(0.9)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="176" y="249" font-size="15" text-anchor="start" fill="#a9b7c6">10 minutos</text><path d="M96 124H114V60H126" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M134 60l-9.600000000000001 -6v12z" fill="#6aaeff"/><path d="M96 150H114V214H126" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M134 214l-9.600000000000001 -6v12z" fill="#facc15"/><rect x="12" y="278" width="372" height="50" rx="9" fill="#14181f" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(24 288) scale(1.2)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v10a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-10" /><path d="M3 7l9 6l9 -6" /></g><text x="64" y="299" font-size="15" text-anchor="start" fill="#a9b7c6">não volta por nenhum dos dois:</text><text x="64" y="319" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">o aviso que já foi lido</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="5s" begin="0s" repeatCount="indefinite" path="M96 124H114V60H130"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.6s" begin="0s" repeatCount="indefinite" path="M96 150H114V214H130"/></circle></svg>
```

| campo | mudança nova, com ensaio | versão de ontem, direto |
|---|---|---|
| tempo | 50 minutos | 10 minutos |
| quem pode mandar | quem está de plantão | quem está de plantão, com uma segunda pessoa na linha |
| escolha este se | o estrago está parado | o estrago cresce a cada minuto |
| não escolha se | você está acordado há 15 horas | já existe dado que só a versão nova lê |
| antes de tudo | desligar lembretes (1 minuto) | desligar lembretes (1 minuto) |
| a chave **também** para | nada: cancelamentos têm a deles | o mesmo |
| o que não volta | avisos mandados; Ione escreve às escolas | o mesmo, e os agendamentos desde a troca |

A sexta linha não existia em 14 de abril. Para copiar:

| campo | mudança nova, com ensaio | versão anterior, direto |
|---|---|---|
| tempo, medido em ensaio de __/__ | | |
| quem pode mandar, sem pedir licença | | |
| escolha este se | | |
| não escolha se | | |
| antes de tudo | | |
| a chave **também** para | | |
| o que não volta, e quem cuida disso | | |

Se a volta é impossível, o cartão tem uma linha só: "não há volta depois de ____". Chamar isso de plano de volta seria pior do que não ter cartão.

## Três cargos às 18h
Naquela tarde, cada pessoa fez uma parte e quase fez a da outra. Compare com a sua casa.

**O principal** responde pelo desenho da volta, em janeiro. Às 18h, ele descreve os três caminhos e o que cada um piora. Ele **não** decide sozinho qual tomar, porque o estrago é nas escolas, e não no código. E não assume o teclado: quem conhece a versão é Tibério.

**A gerente** decide na hora, porque é dela a equipe que vai trabalhar à noite, e ela sabe quem está cansado. Ela **não** pede "só mais uma tentativa" para salvar a data, e não discute o desenho da chave às 18h. Isso é na quinta-feira.

**A diretora** pagou a volta três meses antes, quando abriu mão do relatório. Na crise, faz o telefonema que só ela pode fazer. Ela **não** entra na sala para perguntar quem foi. Se perguntar, o próximo erro será contado mais tarde.

Há um teste para a semana calma. Pergunte aos três, em separado: "se der errado hoje às 18h, quem manda voltar?". Três nomes diferentes são o defeito mais barato que você vai consertar neste mês.

## Trabalhar com IA: ela acha o que a mudança tocou, e não decide se dá para voltar
**O que ela prepara bem.** A lista do que uma mudança toca além do programa: sinais, filas, formatos, textos, tarefas agendadas. Depois de abril, a equipe passou a fazer uma pergunta fixa ao assistente: "se eu desligar isto, o que **mais** para?". Na primeira vez vieram cinco respostas. Duas eram verdadeiras, e uma delas ninguém conhecia. As outras três não existiam. Ela também rascunha o roteiro do ensaio e a mensagem às escolas.

**O que ela não sabe.** Uma máquina que dá nota de risco a cada mudança ajuda a distribuir atenção, e não a dispensar a volta. Rui Abreu e colegas testaram isso na Meta, com 181 mil mudanças e 305 incidentes graves. Olhando só os 5% de mudanças com maior nota, o melhor modelo de linguagem, treinado com o histórico de incidentes da casa, pegava 26,2% dos incidentes. Uma regressão comum pegava 18,7%. Os modelos sem esse treino ficaram **abaixo** da regressão [@abreu2025, p. 6 e 7]. Leia ao contrário: mesmo com o melhor, quase três em cada quatro incidentes vieram de mudanças fora daquele grupo. É uma empresa só, com um tamanho que a sua não tem [@abreu2025, p. 8].

A consequência cabe em uma regra: **nota baixa de risco não encurta o cartão**. A troca de texto de 14 de abril teria recebido uma nota baixa de qualquer pessoa.

**O que a pessoa decide e assina.** O que quer dizer "equivalente". Quem paga a volta. Se o grupo atingido aceita. E o comando do último degrau, que nenhum assistente digita.

**Como se confere.** Cada item da lista da máquina é aberto no lugar em que ela diz que está. O ensaio é executado, e não descrito. Peça a hora, a versão e a saída do comando; "a volta foi testada com sucesso" é uma frase, e não uma prova.

## A semana seguinte, em minutos
Escolha uma peça que vai mudar neste mês. São cerca de quatro horas e meia, por estimativa da aula.

| dia | o que fazer | minutos |
|---|---|---|
| segunda | listar as peças e o preço da volta em três datas | 45 |
| segunda | marcar a que cresce mais depressa, e com quem falar | 15 |
| terça | preencher o cartão das seis da tarde | 40 |
| terça | perguntar, a colegas e ao assistente, o que mais a chave para; conferir cada resposta | 30 |
| quarta | ensaiar um dos dois caminhos em uma cópia, com relógio | 90 |
| quinta | perguntar a três pessoas quem manda voltar | 20 |
| sexta | levar à gerência uma volta cara e o preço de barateá-la | 30 |

Com uma hora só, ensaie. O cartão que nunca foi ensaiado é um texto otimista.

::: exercicio A chave vale as 8 horas?
Uma chave que desliga o envio custa 8 horas. Sem ela, um erro no envio custa 60 horas de conserto e telefonemas. Com ela, 12. (1) Se a chance de um erro desses na temporada é de 1 em 4, vale a pena? (2) Abaixo de que chance deixa de valer? (3) Que custo do caso da Caravana essa conta não vê?
:::
::: solucao
(1) A chave poupa $60 - 12 = 48$ horas quando o erro acontece. Em média, $0{,}25 \times 48 = 12$ horas, contra 8 de custo. Vale.

(2) O empate está em $8/48 \approx 0{,}17$, uma chance em seis.

(3) Os dois lados que não cabem em horas da equipe. As escolas que não receberam o dia errado são um ganho que ninguém vê. E a própria chave causou um dano, o cancelamento que não saiu. A conta supõe que a proteção não machuca ninguém. Pergunte sempre o que mais ela para.

**Correção, de 0 a 5.** Conta certa (1). Ponto de empate (1). Nota o ganho invisível de quem foi poupado (1). Nota que a proteção também causou dano (2).
:::

**Um degrau acima.** Uma diretora não vê a chave no relatório do mês, porque a peça que evitou o problema não aparece em lugar nenhum. Se ela só elogiar quem apagou o incêndio, em um ano ninguém mais pedirá 8 horas em janeiro. Pergunte, uma vez por trimestre: "que volta vocês compraram, e o que eu cedi por ela?".

## Exercícios
::: exercicio 1. Qual das três voltas falta?
Para cada caso, diga se o estado, o gasto ou o mundo em volta não volta. (a) A prefeitura muda o nome de uma linha de ônibus e desiste em uma semana. (b) Um hospital envia por engano o resultado de um exame a outra pessoa. (c) Uma cooperativa compra 40 balanças que só falam com o sistema dela e troca de sistema.
:::

::: solucao
(a) O estado volta: o nome antigo é restaurado. Parte do mundo não: quem perdeu o ônibus na semana da mudança não recupera o dia. (b) O estado volta, porque o envio pode ser cancelado no sistema. O mundo não: a outra pessoa leu. Este é o caso mais grave, e nenhum trabalho técnico o alcança. (c) O gasto não volta: as balanças valem pouco para qualquer outro. É a irreversibilidade no sentido econômico, e o sistema pode ser desfeito sem problema.

Erro frequente: responder "volta" quando só o estado foi examinado.
:::

::: exercicio 2. Injetora ou não?
Um cadastro guarda nome completo em um campo. A equipe quer separar em "primeiro nome" e "resto", cortando no primeiro espaço. (a) A mudança é injetora? (b) E se, além de cortar, o programa retirar espaços repetidos? (c) Depois da mudança, alguém cadastra "Iracema", só com o primeiro nome. A volta continua existindo?
:::

::: solucao
(a) Sim, se o corte for no primeiro espaço e nada mais mudar: juntar os dois com um espaço devolve o original. Um nome sem espaço fica com "resto" vazio, e para voltar é preciso não acrescentar o espaço nesse caso. (b) Não. "Ana  Lima", com dois espaços, e "Ana Lima" viram o mesmo par. A perda parece inofensiva; decida se ela faz parte de "equivalente". (c) Sim. "Iracema" com resto vazio é o que "Iracema" teria virado; o conteúdo está em $f(A)$. Deixaria de existir se a tela nova permitisse, por exemplo, um primeiro nome com espaço dentro, como "Maria Clara". Na volta, "Maria Clara" e "Souza" virariam "Maria Clara Souza", que ao ser cortado de novo daria "Maria" e "Clara Souza".
:::

::: exercicio 3. A janela com dano a clientes
Use a fórmula da janela com $p = 0{,}05$, $c = 0{,}5$ dia por dia, e um erro que leva em média 10 dias para ser notado. (a) Com $\Delta = 45$ dias, vale manter a cópia? (b) A área de atendimento estima que um erro tardio custaria mais 155 dias de trabalho com clientes. O que muda?
:::

::: solucao
(a) $k = p\Delta\lambda/c = 0{,}05 \times 45 \times 0{,}1 / 0{,}5 = 0{,}45$. É menor que 1: pela conta, não vale manter a cópia. (b) Agora $\Delta = 200$ e $k = 0{,}05 \times 200 \times 0{,}1/0{,}5 = 2$. A janela é $10 \times \ln 2 \approx 6{,}9$ dias. O mesmo erro, com a mesma chance, passou a merecer uma semana de cópia porque alguém contou o trabalho de outra área. O número mais importante do exercício não estava com a equipe que fazia a conta.
:::

::: exercicio 4. A ordem que protege
Três passos podem ser feitos em qualquer ordem. X falha em 50% das vezes e custa 10 dias para desfazer. Y falha em 10% e custa 2. Z falha em 1% e custa 1. Em que ordem fazer? O resultado confirma o conselho "comece pelo mais barato de desfazer"?
:::

::: solucao
Calcule $v = r(1-q)/q$. Para X, $10 \times 0{,}5/0{,}5 = 10$. Para Y, $2 \times 0{,}9/0{,}1 = 18$. Para Z, $1 \times 0{,}99/0{,}01 = 99$. A ordem é X, Y, Z.

O conselho falha: X é o mais caro de desfazer e vem primeiro, porque é o que mais costuma falhar. Se ele falha logo no começo, nada mais precisa ser desfeito. O custo esperado dessa ordem é $0{,}5 \times 0{,}1 \times 10 + 0{,}5 \times 0{,}9 \times 0{,}01 \times 12 = 0{,}554$ dia. Na ordem contrária, Z, Y, X, é $0{,}99 \times 0{,}1 \times 1 + 0{,}99 \times 0{,}9 \times 0{,}5 \times 3 = 1{,}4355$ dia.
:::

::: exercicio 5. Prova: duas anotações valem o produto
Duas mudanças são feitas em sequência, $f$ e depois $g$. A maior confusão de $f$ é de $n$ para 1, e a de $g$ é de $m$ para 1. Mostre que uma anotação com $n \cdot m$ valores sempre é suficiente para voltar as duas. É sempre necessária?
:::

::: solucao
Pelo teorema do bilhete, existe $h_f$ com $n$ valores que torna $(f, h_f)$ injetora, e $h_g$ com $m$ valores que torna $(g, h_g)$ injetora. Guarde $(h_f(a), h_g(f(a)))$, que tem no máximo $n \cdot m$ valores. De $g(f(a))$ e $h_g(f(a))$ recupera-se $f(a)$. De $f(a)$ e $h_f(a)$ recupera-se $a$.

Não é sempre necessária. Tome $A = \{1, 2, 3\}$, com $f$ levando 1 e 2 a $x$ e 3 a $y$. Aqui $n = 2$. Seja $g$ a função que leva $x$ e $y$ a $z$; $m = 2$. O produto é 4, e a composta confunde 3 conteúdos, de modo que 3 valores resolvem. A igualdade só acontece quando algum grupo de $g$ é formado por $m$ conteúdos que, cada um, juntaram $n$ antigos.
:::

## Um caso de qualificação: o cadastro único da Rede Ipê
A Rede Ipê, fictícia, tem 31 clínicas populares e cinco cadastros de pacientes. A direção quer um só até setembro, porque um convênio público de 9 milhões de reais por ano exige identificação única. Você recebe quatro papéis.

1. **Da tecnologia.** "A junção é reversível. Temos cópia diária dos cinco bancos. Voltar leva uma noite."
2. **Da equipe de dados.** "Em amostra de 4 mil pares que o programa considerou a mesma pessoa, uma revisão humana discordou em 32. Esperamos juntar 210 mil pares."
3. **Da enfermagem.** "Alergia é lida do cadastro na hora da aplicação. Se juntar duas pessoas erradas, a alergia de uma some ou aparece na outra."
4. **Da assistência social.** "Cerca de 1.100 pacientes usam nome social, e três dos cinco cadastros não têm esse campo. O programa manda ficar com o nome do cadastro mais antigo."

A diretora pergunta: "É uma porta de dois lados?". Escreva a resposta em uma página, com a decisão que recomenda, o que tornaria a volta verdadeira, a janela e o que não volta.

::: solucao
**A resposta curta: hoje, não.** O papel 1 fala do estado e do dia da troca. No segundo dia, cada clínica grava consultas em cadastros já juntos. Voltar para a cópia da véspera apaga essas consultas; não voltar mantém as junções erradas. É a volta sob uso, com a tranca da novidade.

**O tamanho do erro.** 32 em 4.000 é 0,8%. Em 210 mil pares, são cerca de 1.680 junções erradas, se a amostra representar o todo. Uma resposta forte pergunta como a amostra foi tirada, porque nomes comuns e homônimos da mesma família podem ter taxa muito maior, e dá uma faixa: tratando a amostra como aleatória, o intervalo aproximado de 95% vai de 0,5% a 1,1%, ou de 1.100 a 2.300 junções.

**O que não volta.** Uma aplicação feita com a alergia errada. Esse dano não entra em conta de dias, e a conta da janela não pode ser usada para aceitá-lo. Ele precisa ser retirado do caminho por outro meio.

**O que tornaria a volta verdadeira.** (a) Não juntar: **ligar**. Um identificador novo aponta para os cadastros de origem, que continuam existindo. A ligação errada se desfaz cortando a ligação. (b) Gravar em cada consulta de qual cadastro de origem a pessoa veio. (c) Mostrar as alergias de todos os cadastros ligados, com a origem, e nunca escolher uma. O erro que sobra é mostrar alergia a mais. (d) Pedir confirmação à própria pessoa no próximo atendimento. (e) Ensaiar a separação de 200 pares antes da primeira clínica.

**O nome social.** A regra do cadastro mais antigo apaga o nome pelo qual a pessoa é chamada, em três dos cinco casos sem deixar marca. É perda de informação e é desrespeito, e o segundo não se compensa com pedido de desculpas no sistema. O campo entra antes de qualquer ligação, e o nome social prevalece no balcão.

**Decisão recomendada.** Cumprir a exigência do convênio com o identificador e as ligações até setembro, sem fundir registros. A fusão, se um dia for necessária, é outra decisão, para pares já confirmados pela pessoa. O preço é conviver com os cinco cadastros por mais tempo e pagar por essa convivência.

**Respostas defensáveis que divergem.** Alguém pode recomendar a fusão só dos pares com documento idêntico e revisão humana, aceitando prazo maior. Alguém pode adiar o convênio. As duas são aceitáveis se disserem quem paga e o que se perde. Atenção ao custo de esperar: sem o convênio há menos atendimento, e isso também não volta.

**Critérios de correção (10 pontos).** Distingue estado, gasto e mundo: 2. Percebe que a volta acaba com o uso, e não com a troca: 2. Faz a conta do erro e questiona a amostra: 2. Trata o dano clínico fora da média: 2. Propõe um desenho que barateia a volta, em vez de só pedir mais tempo: 1. Trata o nome social como requisito, e não como detalhe: 1. Perde 3 pontos quem responder "é reversível porque há cópia".
:::

## Para usar na segunda-feira: seis perguntas
1. Quando dizemos que volta, estamos falando do sistema, do dinheiro ou das pessoas?
2. Qual é o primeiro registro que o jeito antigo não saberá ler, e dá para adiá-lo?
3. Em que dia ensaiamos a volta, com quantos dados, e quanto demorou?
4. O que esta mudança tocou além do programa?
5. Até que data a volta está prometida, e quem depende de nós sabe disso?
6. Se não fizermos nada, o que deixa de voltar?

Se houver tempo para uma só, escolha a segunda. É a menos feita, e costuma render duas semanas de volta limpa por um dia de trabalho. Esse rendimento é estimativa da aula: meça o seu.

::: experimento Ensaie uma volta pequena
Escolha a última mudança de esquema da sua equipe. Em uma cópia, aplique a ida, grave dez registros pelo programa novo e tente a volta. Anote três números: quanto demorou, quantos registros mudaram e quantas pessoas você precisou chamar. Repita com uma mudança de seis meses atrás. Se a segunda falhar, você repetiu, em pequeno, o que a dissertação da UFRN encontrou em uma empresa real.
:::

## Uma pesquisa pequena e viável
**Pergunta.** As equipes acertam quando classificam uma mudança como reversível?

**Método.** Em um repositório com mudanças de esquema, escolha 60 delas por sorteio. Peça a três pessoas, em separado, que marquem cada uma como "volta sem perda", "volta com perda" ou "não volta". Depois execute ida, dez gravações novas e volta, em cópia, e compare o conteúdo.

**Medida.** A proporção de acertos por tipo de mudança, a concordância entre as três pessoas e o número de voltas que o próprio arquivo de mudança dizia existir e falharam.

**Ameaças.** Projetos abertos podem ter mudanças mais simples que as de uma empresa. As dez gravações escolhidas por você decidem se aparece um registro sem par; publique-as. Quem classifica sabendo que é um teste presta mais atenção que em um dia comum.

**O que daria para concluir.** Se a maioria dos erros estiver em "volta sem perda" que na verdade perde, a lista das sete mudanças que confundem, na parte "Linha a linha", vale como conferência obrigatória. Se os erros forem poucos e raros, a lista é peso morto, e esta aula deveria dizer isso.

# lembrar
## O que está firme e o que ainda se discute
**Provado, dentro das hipóteses.** A volta sem perda existe quando a mudança não confunde conteúdos e enquanto o uso não criou nada fora do formato antigo. O bilhete de volta tem um tamanho mínimo. A ordem dos passos tem uma regra ótima quando os passos são livres. A janela tem um teto.

**Relatado por quem opera.** Defeitos aparecem horas ou dias depois da publicação. Problemas de dados podem levar semanas. A volta que nunca foi ensaiada falha no dia em que se precisa dela. São relatos de grandes empresas de tecnologia e de reguladores. Escala, dinheiro e cultura mudam muito em uma equipe de seis pessoas.

**Medido em laboratório.** Pessoas querem poder voltar e, em vários estudos, gostam menos do que escolhem assim. Nenhum desses estudos mediu decisão de equipe.

**Opinião de especialista.** Que separar portas de um e de dois lados melhora as decisões de uma organização.

## Três discussões abertas
**A volta deveria ser automática no banco?** O protótipo de Dresden mostra que dá para dar ida e volta a uma família de mudanças, com prova [@herrmann2017]. Falta saber quanto disso sobrevive a uma base real, com programas que ninguém pode alterar. *Como investigar:* tome o histórico público de mudanças de dez sistemas abertos, conte quantas cabem nas operações com volta garantida e meça o custo de leitura das restantes. *Ameaça:* o histórico público mostra as mudanças que deram certo o bastante para ficar.

**O registro precisa voltar junto?** Quando um programa volta sozinho no meio da noite, o que fica escrito sobre o que aconteceu? Um trabalho de 2026 estuda esse encontro entre volta e trilha de auditoria. Eles descrevem dois desencontros: o registro diz que a publicação falhou e o programa novo continua no ar; ou o registro diz que se voltou e a volta quebrou no meio [@qin2026, p. 2]. A proposta é tratar a trilha como a verdade e fazer o sistema voltar a concordar com ela antes de escrever o fim da história. Nos testes dos autores, com falhas provocadas, esse desenho manteve registro e realidade de acordo em 600 de 600 tentativas; o desenho comparado, em 200 de 600 [@qin2026, p. 1]. É uma versão preliminar, em sistema próprio, e os autores deixam para depois a avaliação em frotas grandes. Para bancos, a pergunta é imediata: uma volta que some do registro é uma volta que a auditoria vai achar por conta própria.

**Quem decide que é reversível?** Não achamos, nesta busca, trabalho que observe quem ganha e quem perde quando uma escolha recebe esse rótulo. *Como investigar:* acompanhe por seis meses as decisões de três equipes, anote quem declarou a reversibilidade, quem executaria a volta e quem sofreria o erro, e veja quantas voltas prometidas aconteceram. *Ameaça:* a presença de quem pesquisa muda o cuidado das equipes.

## O que faria esta aula mudar de conselho
- Se estudos mostrassem que baratear a volta leva equipes a decidir pior, por excesso de confiança, a ênfase voltaria para a comparação antes da escolha. A hipótese é plausível, e a tabela do GitLab é um aviso nessa direção.
- Se os bancos comuns passassem a oferecer ida e volta com garantia, metade da parte "Linha a linha" viraria história.
- Se a lei mudar o prazo ou o modo de apagar dados pessoais, a conta da janela muda no mesmo dia.

## Se você guardar quatro frases
1. "Dá para voltar?" pergunta pelo sistema, pelo dinheiro e pelas pessoas; responda às três.
2. A volta não acaba no dia da troca, e sim no primeiro registro que o jeito antigo não sabe ler.
3. Vigiar rende mais do que guardar, e volta sem ensaio é esperança.
4. Não aceite o tipo da porta: pergunte quanto custa trocá-la.
