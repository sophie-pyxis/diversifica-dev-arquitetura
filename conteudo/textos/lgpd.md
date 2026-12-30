# ideia
## Um campo passa por quatro perguntas, e um "sim" não responde às outras
Na primeira passada você viu duas perguntas: para que serve o dado e se ele é mesmo necessário. A lei brasileira faz pelo menos quatro, e as equipes costumam misturá-las. A confusão mais cara é achar que a resposta de uma resolve as demais.

::: definicao As quatro perguntas de um campo
**Finalidade:** para que propósito legítimo, específico, explícito e informado à pessoa? **Adequação:** o uso combina com esse propósito e com o contexto em que o dado foi dado? **Necessidade:** é o mínimo pertinente, proporcional e não excessivo para esse propósito? **Base legal:** qual das hipóteses da lei autoriza o tratamento? As três primeiras são princípios do art. 6º, incisos I a III. A quarta está nos arts. 7º e 11 [@lgpd].
:::

**Tratamento** é a palavra da lei para qualquer operação com dado pessoal: coletar, guardar, consultar, transmitir, apagar (art. 5º, X) [@lgpd]. Guardar sem olhar já é tratar. Isso tem uma consequência para quem desenha sistemas: a coluna esquecida no banco continua exigindo resposta para as quatro perguntas, todos os dias.

Dá para escrever a regra de forma compacta. Chame de tratamento a combinação de um conjunto de campos $D$, um propósito $p$, as pessoas e sistemas que recebem $R$, um prazo $T$ e uma base $b$. O desenho passa quando todas as condições valem ao mesmo tempo:

$$ \text{passa}(D,p,R,T,b) = \text{finalidade}(p) \wedge \text{adequação}(D,p) \wedge \text{necessidade}(D,R,T,p) \wedge \text{base}(b,p) $$

O símbolo $\wedge$ quer dizer "e". Um único "não" reprova o conjunto. Esta notação é da aula, para organizar o raciocínio; a lei não traz fórmula, e cada termo depende de julgamento jurídico.

Repare que o propósito $p$ aparece em todos os termos. Quem não sabe dizer o propósito não consegue nem começar a avaliar o resto. Por isso a primeira passada começou escrevendo os usos no alto da folha.

| Pergunta | Onde está | Exemplo de falha na escola Compasso |
|---|---|---|
| Finalidade | art. 6º, I | Pedir renda "porque um dia pode ser útil" |
| Adequação | art. 6º, II | Usar o telefone da matrícula para vender instrumentos de uma loja parceira |
| Necessidade | art. 6º, III | Exigir o endereço completo para avisar uma mudança de horário |
| Base legal | arts. 7º e 11 | Guardar a religião sem nenhuma hipótese do art. 11 |

```svg alt="Um campo entra à esquerda e passa por quatro portas em sequência: finalidade, adequação, necessidade e base legal. Cada porta tem uma saída para baixo que leva a uma caixa com a palavra fora. Só o que passa pelas quatro chega à ficha" legenda="Siga o ponto amarelo da esquerda para a direita. Cada porta tem uma saída para baixo. Um não em qualquer uma delas tira o campo, mesmo que as outras três digam sim."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><g fill="#17202c" stroke-width="2.5"><rect x="12" y="24" width="84" height="104" rx="9" stroke="#6aaeff"/><rect x="110" y="24" width="84" height="104" rx="9" stroke="#facc15"/><rect x="208" y="24" width="84" height="104" rx="9" stroke="#34d399"/><rect x="306" y="24" width="84" height="104" rx="9" stroke="#c084fc"/></g><g fill="#e6edf3" font-size="15" font-weight="700" text-anchor="middle"><text x="54" y="52">finali-</text><text x="54" y="70">dade</text><text x="152" y="52">adequa-</text><text x="152" y="70">ção</text><text x="250" y="52">necessi-</text><text x="250" y="70">dade</text><text x="348" y="52">base</text><text x="348" y="70">legal</text></g><g fill="#a9b7c6" font-size="15" text-anchor="middle"><text x="54" y="112">para quê?</text><text x="152" y="112">combina?</text><text x="250" y="112">o mínimo?</text><text x="348" y="112">autoriza?</text></g><path d="M12 88H390" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="3 5"/><g stroke="#fb8b8b" stroke-width="2.5" fill="none"><path d="M54 130V176M152 130V176M250 130V176M348 130V176"/></g><g fill="#fb8b8b"><path d="M48 174h12l-6 10zM146 174h12l-6 10zM244 174h12l-6 10zM342 174h12l-6 10z"/></g><g fill="#fb8b8b" font-size="15"><text x="62" y="158">não</text><text x="160" y="158">não</text><text x="258" y="158">não</text><text x="356" y="158">não</text></g><rect x="12" y="188" width="378" height="42" rx="9" fill="#2a1719" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><text x="201" y="215" fill="#e6edf3" font-size="17" font-weight="700" text-anchor="middle">fora da ficha</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M12 88H390"/></circle></svg>
```

## A finalidade tem quatro adjetivos e uma proibição
O inciso I do art. 6º pede propósitos legítimos, específicos, explícitos e informados, e proíbe o tratamento posterior incompatível com eles [@lgpd]. A autoridade brasileira, a ANPD, detalha cada adjetivo em seu guia para o poder público. Legítima é a finalidade lícita e amparada em uma base legal. Específica é a que permite delimitar o alcance do tratamento e as garantias. Explícita é a expressa com clareza. Informada é a que chega à pessoa em linguagem fácil de entender [@anpdpp, p. 22-23].

O adjetivo que mais trabalha é **específico**. Ele funciona como um teste de engenharia: um propósito é específico quando, lendo a frase, duas pessoas da equipe chegam à mesma lista de campos. "Atender bem o aluno" não passa. "Avisar por mensagem quando a aula mudar de horário" passa, e já mostra que um único canal de contato resolve, seja telefone ou e-mail. Esse teste é uma sugestão da aula, não um critério da lei.

| Frase na ficha | O que ela permite concluir |
|---|---|
| "Para os fins da escola" | Nada. Qualquer campo caberia |
| "Para melhorar sua experiência" | Quase nada. Não diz qual experiência nem com que dado |
| "Para emitir o recibo da mensalidade" | Nome e CPF de quem paga, pelo prazo do documento |
| "Para avisar mudança de horário" | Um contato, enquanto durar a matrícula |

A segunda linha da tabela não é um exagero didático. Finck e Biega, uma jurista e uma cientista da computação, lembram que as autoridades europeias consideram pouco específicas expressões como melhorar a experiência do usuário ou fins comerciais. As mesmas autoras examinaram avisos de grandes plataformas e encontraram descrições dessa família [@finck2021]. A conclusão delas é dura: no caso das plataformas que estudaram, declarar a finalidade virou um rito que pouco limita o que se faz com os dados. O limite de verdade vem da combinação com a necessidade.

## A necessidade mede três coisas, e a quantidade é uma delas
Muita gente traduz necessidade como "peça poucos campos". O texto da lei é mais rico: mínimo necessário, com dados pertinentes, proporcionais e não excessivos (art. 6º, III) [@lgpd].

- **Pertinente** quer dizer que o dado tem relação com o propósito. Religião não tem relação com recibo.
- **Proporcional** compara o que se ganha com o peso sobre a pessoa. Uma impressão digital para entrar na sala de ensaio resolve o problema da porta, com um custo desmedido.
- **Não excessivo** olha o conjunto. Cada campo pode parecer razoável e a soma passar do ponto.

A ANPD acrescenta uma pergunta anterior: dá para atingir a finalidade sem tratar dado pessoal, ou por um meio menos gravoso? Se dá, o princípio desaconselha o próprio tratamento. E ele continua valendo depois da coleta, para o armazenamento e para cada processamento novo [@anpdpp, p. 25].

Existe um contraponto que surpreende. O direito europeu fala em dados *adequados, relevantes e limitados ao necessário* [@gdpr, art. 5(1)(c)]. Biega e colegas notam que "adequado" pode, em certos casos, pedir **mais** dado, e não menos, porque um conjunto pobre demais não cumpre bem o propósito [@biega2020]. A LGPD trata essa preocupação também por outro caminho: a qualidade dos dados, com exatidão, clareza e atualização, é um princípio à parte (art. 6º, V) [@lgpd]. Minimizar até o dado ficar errado também descumpre a lei.

## A base legal autoriza o caminho e não escolhe os campos
O art. 7º lista dez hipóteses em que o tratamento pode ocorrer. O consentimento é a primeira da lista, e é uma entre dez. Há também a obrigação legal, a execução de contrato, o legítimo interesse e outras. Para dado sensível a lista é a do art. 11, mais fechada [@lgpd].

O ponto que interessa aqui está no § 6º do art. 7º: mesmo quando o consentimento é dispensado, continuam valendo todos os princípios e direitos [@lgpd]. Em outras palavras, base legal e necessidade se somam. A escola pode ter um contrato perfeito com a família de Iara e, ainda assim, pedir campos demais.

::: debate O consentimento é a base mais protetora?
Uma parte do debate público trata o consentimento como a base "nobre" e as outras como atalhos. Felipe Gabriades de Souza, em dissertação de 2024 na FGV, chama essa ideia de mito. Ele defende que a pluralidade de bases é a principal inovação da LGPD e que o consentimento pode ser um mecanismo vazio, incapaz de dar o controle que promete. A escolha deveria seguir o contexto do tratamento [@souza2024].

Do outro lado, Veridiana Alimonti, em tese de 2021 na USP, reconhece o ceticismo diante da ideia de que cada pessoa controla os próprios dados, e mesmo assim sustenta que controle e autodeterminação informativa seguem relevantes, desde que coordenados com outros elementos de um tratamento leal [@alimonti2021].

As duas posições se encontram em um ponto prático: assinar não substitui o desenho. Elas divergem no peso que dão à vontade da pessoa quando o desenho já está correto.
:::

A escolha da base para cada finalidade é o assunto da aula "Finalidade e base legal", a próxima do mapa. Aqui a base entra só como a quarta porta.

## A lista de princípios é bem mais velha que a lei
A LGPD é de 2018, mas a ideia de limitar coleta e uso ao propósito circulava muito antes. Em 2002, quatro pesquisadores da IBM propuseram os **bancos de dados hipocráticos**, inspirados no juramento de sigilo da medicina. Eles partiram de práticas de informação justa que já tinham dado origem às diretrizes da OCDE, com princípios como limitação da coleta, especificação do propósito e limitação do uso, e chegaram a dez princípios para um banco de dados. Entre eles estão coletar o mínimo para o propósito, rodar só consultas compatíveis com ele e reter só enquanto for necessário [@agrawal2002, p. 3-4].

Vale parar nesse fato. Dezesseis anos antes da LGPD, a comunidade de bancos de dados já tinha descrito tabelas que ligam cada propósito e cada atributo a quem pode receber, por quanto tempo guardar e quem pode acessar [@agrawal2002, p. 4]. É, na essência, o mapa de campos da escola Compasso. O que mudou de lá para cá foi a obrigação.

No Brasil, dois marcos deram outro peso ao tema. Em abril de 2020, o Supremo Tribunal Federal julgou inconstitucional a Medida Provisória 954, que obrigava as empresas de telefonia a entregar dados de usuários ao IBGE. O voto da relatora, ministra Rosa Weber, apontou que a norma não delimitava o objeto, nem a finalidade específica, nem a necessidade dos dados. O relato está no guia da ANPD [@anpdpp, p. 47-48]. Em fevereiro de 2022, a Emenda Constitucional 115 pôs a proteção de dados pessoais entre os direitos fundamentais, no art. 5º, LXXIX [@ec115].

Note a ordem dos fatos. A decisão sobre o IBGE é de abril de 2020, antes de a parte principal da LGPD entrar em vigor. O tribunal já exigia finalidade e necessidade como condição para o Estado pedir dados.

## Cada teoria da privacidade desenha um sistema diferente
Por que limitar pelo propósito, e não pelo segredo, ou pela vontade? A resposta depende do que se entende por privacidade. Três famílias de resposta aparecem na literatura, e cada uma puxa o desenho para um lado.

| Teoria | O que protege | O que ela pede ao sistema | Onde falha sozinha |
|---|---|---|---|
| Controle | A decisão da pessoa sobre seus dados | Consentimento, painel de escolhas, acesso, revogação | A pessoa não consegue avaliar centenas de escolhas |
| Confidencialidade | O segredo diante de quem não deve ver | Criptografia, acesso restrito, pseudônimos | Protege bem um dado que nem deveria existir |
| Integridade contextual | O fluxo adequado ao contexto | Regras sobre quem passa o quê, a quem e em que condição | Exige saber quais são as normas do contexto |

A LGPD abriga as três. A **autodeterminação informativa** está entre os fundamentos do art. 2º; a segurança é um princípio do art. 6º; e a adequação manda olhar o contexto do tratamento [@lgpd]. Veale, Binns e Ausloos observaram que as equipes técnicas costumam ficar com a confidencialidade e esquecer o controle, e que essa preferência tem consequências [@veale2018]. Voltaremos a elas.

A teoria mais fértil para o desenho é a **integridade contextual**, de Helen Nissenbaum. A tese central: a privacidade é violada quando uma informação circula contra as normas do contexto em que foi dada. Há dois tipos de norma. As de adequação dizem que informação cabe naquele contexto. As de distribuição dizem como ela pode passar adiante [@nissenbaum2004, p. 138]. Contar uma doença à médica é esperado. A médica contar à vizinha rompe a norma, embora o dado seja o mesmo e continue verdadeiro.

Barth, Datta, Mitchell e a própria Nissenbaum deram forma lógica a essa ideia em 2006. Uma transmissão tem quem envia, quem recebe, de quem se fala, que tipo de informação e um **princípio de transmissão**, a condição sob a qual ela pode ocorrer. O consentimento é um princípio de transmissão entre muitos, importante e não único [@barth2006, p. 3]. Um fluxo é correto quando ao menos uma norma positiva o autoriza e nenhuma norma negativa é desrespeitada [@barth2006, p. 5]:

$$ \text{correto}(f) = \Big( \bigvee_{n \in N^{+}} n(f) \Big) \wedge \Big( \bigwedge_{n \in N^{-}} n(f) \Big) $$

O símbolo $\bigvee$ lê-se "ao menos uma", e $\bigwedge$, "todas". Compare com a regra das quatro portas. A base legal se parece com a norma positiva: alguma precisa autorizar. Os princípios se parecem com as normas negativas: nenhuma pode falhar. O paralelo é uma leitura desta aula, e ajuda a lembrar por que ter uma base não encerra a conversa.

```svg alt="Ao centro, uma seta leva o CPF de Lia, mãe de Iara, da secretaria da escola para o emissor de recibos. Cinco etiquetas nomeiam as partes do fluxo: quem envia, quem recebe, de quem se fala, que dado e em que condição. Embaixo, o mesmo CPF indo para uma loja de instrumentos aparece riscado" legenda="Leia as cinco partes do fluxo de cima. No fluxo de baixo só muda quem recebe, e isso já quebra a norma. O dado é o mesmo."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><g fill="#17202c" stroke-width="2.5"><rect x="12" y="62" width="112" height="54" rx="9" stroke="#6aaeff"/><rect x="276" y="62" width="112" height="54" rx="9" stroke="#34d399"/><rect x="12" y="210" width="112" height="54" rx="9" stroke="#6aaeff"/><rect x="276" y="210" width="112" height="54" rx="9" stroke="#fb8b8b" stroke-dasharray="6 4"/></g><g fill="#e6edf3" font-size="16" font-weight="700" text-anchor="middle"><text x="68" y="95">secretaria</text><text x="332" y="95">recibos</text><text x="68" y="243">secretaria</text><text x="332" y="243">loja</text></g><g stroke="#a9b7c6" stroke-width="2.5" fill="none"><path d="M126 89H266"/><path d="M126 237H266" stroke="#fb8b8b" stroke-dasharray="6 4"/></g><path d="M264 83l12 6-12 6z" fill="#a9b7c6"/><path d="M264 231l12 6-12 6z" fill="#fb8b8b"/><g font-size="15" text-anchor="middle"><text x="68" y="48" fill="#6aaeff">quem envia</text><text x="332" y="48" fill="#34d399">quem recebe</text><text x="200" y="78" fill="#facc15">CPF de Lia</text><text x="200" y="28" fill="#facc15">que dado, de quem</text><path d="M200 34V60" stroke="#facc15" stroke-width="1.5"/><text x="200" y="148" fill="#c084fc">condição: só para o recibo</text><path d="M200 134V96" stroke="#c084fc" stroke-width="1.5"/><text x="200" y="215" fill="#facc15">CPF de Lia</text></g><path d="M188 228l24 20M212 228l-24 20" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><text x="200" y="182" fill="#a9b7c6" font-size="15" text-anchor="middle">o mesmo dado, outro destino:</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M126 89H266"/></circle></svg>
```

A teoria já foi testada em um caso brasileiro difícil. Amaury Rodrigues, em dissertação de 2014 no IDP, usou a integridade contextual para examinar a divulgação dos salários de servidores públicos com o nome de cada um. Concluiu que a prática viola a privacidade em uma primeira análise, e que essa avaliação é superada porque a Lei de Acesso à Informação promove melhor o interesse público [@rodrigues2014]. O método serviu para tornar a troca visível, e a resposta final dependeu de um valor externo a ele.

::: limite A teoria do contexto favorece o que já existe
A própria Nissenbaum reconhece que sua proposta cria uma presunção a favor do que é costume: práticas estabelecidas são tomadas como expressão das normas, e a mudança precisa se justificar [@nissenbaum2004, p. 145]. Isso protege contra novidades invasivas. Também pode proteger um costume ruim. Se toda ficha de escola sempre pediu religião, o contexto parece normal. A exigência de um propósito específico, na lei, corrige esse ponto cego.
:::

## Brasil, Europa, Índia e China escrevem frases parecidas, e a diferença está no padrão de fábrica
Os princípios viajaram. O quadro compara o texto de quatro leis no que importa para esta aula, lidas em 26/12/2026.

| Tema | Brasil, LGPD | União Europeia, GDPR | Índia, lei de 2023 | China, PIPL |
|---|---|---|---|---|
| Finalidade | Legítima, específica, explícita, informada (art. 6º, I) | Determinada, explícita e legítima (art. 5(1)(b)) | Fim lícito, com aviso do propósito (seções 4 e 5) | Clara, razoável e com relação direta (art. 6) |
| Mínimo | Mínimo pertinente, proporcional, não excessivo (art. 6º, III) | Adequado, relevante e limitado (art. 5(1)(c)) | Consentimento limitado ao necessário (seção 6) | Menor alcance exigido pelo propósito (art. 6) |
| Prazo | Término e eliminação (arts. 15 e 16) | Limitação do armazenamento (art. 5(1)(e)) | Apagar quando o propósito acaba (seção 8) | Menor tempo necessário (art. 19) |
| Desenho | Sistemas estruturados para os princípios; segurança desde a concepção (arts. 49 e 46, § 2º) | Desde a concepção **e por padrão** (art. 25) | Sem artigo próprio nos trechos que li | Sem artigo próprio nos trechos que li |

Fontes do quadro: [@lgpd; @gdpr; @dpdp; @pipl]. A lei indiana traz um exemplo que cabe nesta aula: um aplicativo de consulta médica pede acesso à lista de contatos do celular, e a pessoa aceita. Como a lista não é necessária para a consulta, o consentimento vale só para o que é necessário [@dpdp, seção 6]. A assinatura não alarga a necessidade.

A União Europeia examinou a lei brasileira de perto. Na decisão de 2026 que reconhece o Brasil como país com proteção adequada, a Comissão Europeia afirma que o princípio da finalidade tem redação quase idêntica à europeia e que necessidade e qualidade são semelhantes às do GDPR [@adequacao2026, considerandos 59 e 62].

A diferença que mais afeta um projeto está na última linha do quadro. O art. 25 do GDPR exige que, **por padrão**, só sejam tratados os dados necessários para cada propósito, e diz onde isso se aplica: na quantidade coletada, na extensão do tratamento, no prazo e na acessibilidade [@gdpr, art. 25(2)]. A LGPD não tem essa expressão. O dever geral de "por padrão" entrou no Brasil por outra porta e para um público definido: a Lei 15.211/2025, o ECA Digital, pede que produtos digitais voltados a crianças e adolescentes, ou de acesso provável por eles, tragam de fábrica a configuração mais protetiva (art. 7º) [@ecadigital]. A lei passou a valer em 17 de março de 2026 [@ecadigital, art. 41-A].
# imagine
## A biblioteca acerta no custo de guardar e engana sobre quem está olhando
A analogia da biblioteca mostra bem uma coisa: cada campo a mais cria trabalho de guardar, explicar e jogar fora. Esse custo aparece até quando nada dá errado.

Ela engana em três pontos. O primeiro é o alcance. O caderno da biblioteca tem um lugar, e quem quer ler precisa ir até lá. Um campo digital se copia para a tela, para o registro de erros, para o relatório, para a cópia de segurança e para o parceiro, sem que ninguém sinta o peso do papel.

O segundo é a combinação. No caderno, seu nome e o título do livro ficam na mesma linha e dizem pouco. Em um sistema, o mesmo par se junta a outras fontes. O livro sobre uma doença, a farmácia da esquina e o horário do ônibus, lidos juntos, contam uma história que nenhum deles contava.

O terceiro é a posição de cada lado. Quem empresta o livro e quem o leva se veem no balcão, e uma pergunta estranha provoca outra pergunta. Diante de uma tela, a pessoa preenche ou desiste. Por isso a lei não deixa a defesa só por conta de quem preenche: ela põe o dever em quem pergunta.

A analogia esconde ainda um caso real. A lista de livros emprestados é, ela mesma, um dado delicado, porque revela interesses, crenças e medos. Uma biblioteca cuidadosa pensa também no prazo dessa lista. O livro voltou, o motivo acabou.

# preveja
## A intuição trata o campo como inocente e pede prova contra ele
Quem respondeu "nenhum campo sai", na previsão, seguiu um raciocínio comum: se já está na ficha, deve servir para algo. A lei inverte o ônus. O tratamento precisa de justificativa, e é o agente que demonstra as medidas adotadas (art. 6º, X) [@lgpd]. A ANPD aplica essa inversão a uma situação muito conhecida: recomenda que órgãos públicos verifiquem se cópias de documentos e dados de formulários-padrão são mesmo necessários, e não aceita coleta indistinta [@anpdpp, p. 25].

O guia dá um exemplo pequeno e certeiro. Uma prefeitura assina um contrato de merenda escolar, e o formulário pede de quem assina nome, profissão, CPF, RG, estado civil e endereço de casa. Depois o contrato vai para a internet. Estado civil e endereço provavelmente não identificam ninguém melhor, e o ideal é não coletar [@anpdpp, p. 25-26]. Quase todo formulário herdado tem um "estado civil" desses.

## Cinco previsões que falham, e a evidência contra cada uma
| Previsão comum | O que a evidência ou a lei mostra |
|---|---|
| "A pessoa aceitou, então posso" | Autorização genérica é nula, e o aceite depende muito do desenho da tela |
| "Eu já tenho o dado, então posso usar" | Uso posterior incompatível é vedado, mesmo com dado obtido corretamente |
| "Se não é sensível, não há risco" | O dano depende do uso; a Justiça brasileira ainda diverge sobre como prová-lo |
| "Tirei o nome, então é anônimo" | Poucos atributos comuns já isolam quase todo mundo |
| "Mais dado sempre melhora o resultado" | O ganho diminui, e às vezes some, muito antes do que se imagina |

A primeira previsão foi medida em campo. Utz e colegas testaram avisos de cookies com mais de 80 mil visitantes de um site alemão. Pequenas decisões de desenho mudaram muito as respostas. Quando a tela exigia uma ação para permitir, menos de 0,1% dos visitantes aceitou todos os propósitos [@utz2019]. Nouwens e colegas chegaram a um resultado na mesma direção com outro método: tirar o botão de recusa da primeira tela aumentou o consentimento em 22 a 23 pontos percentuais [@nouwens2020]. Se a cor e a posição do botão mudam a "vontade", o clique prova pouca coisa sobre a vontade.

Cuidado com o tamanho de cada prova. O primeiro estudo usou um único site de comércio em alemão, e os próprios autores avisam que o público pode não representar a população [@utz2019, p. 13]. O experimento do segundo teve 40 participantes [@nouwens2020]. Os dois concordam na direção; os números exatos não devem ser transportados para outra tela.

A última previsão também foi medida. Em sistemas de recomendação de filmes, Biega e colegas conseguiram esconder até 90% dos dados dos usuários com perda pequena no erro médio [@biega2020]. O detalhe importante vem depois: a média escondia pessoas para quem a recomendação piorou bastante. Guarde essa ressalva, porque ela volta na parte em que o desenho quebra.

## Quem escreve o sistema tem dúvidas diferentes de quem escreve a lei
Há poucos estudos com quem programa, e eles contam histórias parecidas. Canedo e colegas revisaram a literatura e ouviram profissionais de tecnologia de Brasília, com a ressalva de que a amostra é local e pequena [@canedo2020]. Franke e colegas ouviram 56 pessoas que desenvolvem software livre e mediram pedidos de alteração em repositórios públicos; 73% disseram que a lei europeia afeta o processo de desenvolvimento, e entre os desafios citados estão requisitos vagos e a gestão dos dados dos usuários [@franke2024]. Sukhi Gulati-Gilbert, em dissertação de 2023 no MIT, entrevistou dez especialistas em privacidade e achou dois obstáculos principais: incentivos desalinhados dentro da empresa e dificuldade de interpretar a regra [@gulati2023].

Nenhum desses três trabalhos permite dizer "a maioria dos programadores pensa assim". São amostras de voluntários, pequenas ou locais. O que se repete entre eles é útil como hipótese: a dificuldade está menos em apagar uma coluna e mais em decidir, com alguém que responda por isso, que ela pode ser apagada.
# rodar
## O mapa da Compasso, linha por linha
Antes de medir, veja o objeto inteiro. A equipe da escola terminou a conversa com uma tabela. As bases são **hipóteses da equipe**, que a pessoa encarregada e o jurídico precisam confirmar, e os prazos são inventados.

| Finalidade | Campos | Base em avaliação | Quem vê | Quando sai |
|---|---|---|---|---|
| Matricular e formar turmas | nome, nascimento | Execução de contrato (art. 7º, V), com o art. 14 para crianças | Secretaria e professora da turma | Fim da matrícula |
| Avisar mudança de horário | nome, telefone da pessoa responsável | Execução de contrato (art. 7º, V) | Secretaria | 90 dias depois da saída |
| Emitir recibo | nome e CPF de quem paga | Obrigação legal (art. 7º, II) | Financeiro | Prazo que o jurídico indicar |
| Convidar para o recital | nome, telefone | Legítimo interesse (art. 7º, IX), após o teste | Secretaria | Fim da matrícula, ou antes, se houver recusa |

Três coisas aparecem quando a tabela fica pronta. O telefone está em duas linhas, com bases e fins diferentes. Se a família disser que não quer convites, ele sai da quarta linha e continua na segunda. Um sistema que guarda "aceita contato: sim ou não" não consegue representar isso.

O CPF é de **quem paga**, e não de Iara. A ficha antiga pedia "CPF" sem dizer de quem, e muitas famílias escreviam o da criança. Uma palavra no rótulo do campo muda quantas crianças têm o documento circulando.

E "matricular" se dividiu em duas finalidades. Na primeira passada, nome, nascimento e telefone serviam a um uso só. Ao escrever o prazo, a equipe percebeu que o telefone precisava durar um pouco mais que o nascimento. Prazo diferente é um sinal confiável de que há duas finalidades escondidas em uma.

A LGPD manda controlador e operador manterem registro das operações de tratamento, em especial quando a base é o legítimo interesse (art. 37) [@lgpd]. Uma escola pequena pode ter direito a uma versão simplificada: o regulamento da ANPD para agentes de pequeno porte permite isso, com exceções para tratamento de alto risco, em que o uso de dados de crianças é um dos critérios considerados [@anpdres2, arts. 4º e 9º]. O mapa de campos adianta boa parte desse registro.

## O mapa de campos é uma relação, e o que sobra se conta
A equipe da Compasso resolveu o caso conversando. Com seis campos dá certo. Com seiscentos, em quarenta telas, a conversa precisa de um apoio que não esqueça. O mapa de campos dá esse apoio, porque tem uma estrutura precisa: é um conjunto de pares *finalidade e campo*.

Chame de $N(p)$ o conjunto de campos necessários para a finalidade $p$. Na versão curta do mapa, com os dois usos da primeira passada, $N(\text{matricular})$ tem nome, nascimento e telefone, e $N(\text{recibo})$ tem nome e CPF. A ficha enxuta é a união de todos:

$$ U = \bigcup_{p \in P} N(p) $$

Agora olhe para uma leitura, isto é, alguém ou algum programa que busca um conjunto $D$ de campos em nome de $p$. O **excesso** dessa leitura é o que veio e não precisava: $E = D \setminus N(p)$. A barra invertida quer dizer "tirando". Na tela de recibos da primeira passada, $D$ tinha quatro campos e o excesso eram dois.

A conta cabe em uma folha. De um lado, escreva os campos que a finalidade precisa. Do outro, os campos que a tela leu. Risque os que aparecem dos dois lados. O que sobrou no lado da tela é o excesso. Na escola, as duas telas leem os mesmos quatro campos: nome, nascimento, telefone e CPF.

| Tela | Finalidade | Campos lidos | Campos usados | Excesso | O que sobra |
|---|---|---|---|---|---|
| matrícula | matricular | 4 | 3 (nome, nascimento, telefone) | $4-3=1$ | CPF |
| recibo | emitir recibo | 4 | 2 (nome, CPF) | $4-2=2$ | nascimento, telefone |

Repare que a tela de matrícula também sobra: ela lê o CPF, que só serve ao recibo. Ninguém tinha notado, porque o CPF está legitimamente na ficha. Esse é o ponto do próximo resultado.

## Reduzir a ficha não resolve o acesso, e isso se demonstra
A equipe que cortou religião e renda fez a coisa certa e ficou tranquila cedo demais. O argumento abaixo mostra que a tranquilidade só se justifica em um caso raro.

::: teorema Ficha mínima com acesso total
Suponha que o sistema guarde exatamente a ficha enxuta $U$ e que toda leitura devolva $U$ inteiro, seja qual for a finalidade. Então nenhuma leitura tem excesso se, e somente se, todas as finalidades precisam dos mesmos campos.
:::

::: demonstracao
Uma leitura em nome de $p$ devolve $U$, e seu excesso é $U \setminus N(p)$.

*Se todas precisam dos mesmos campos*, então $N(p) = N$ para todo $p$. A união de conjuntos iguais é o próprio conjunto, logo $U = N$ e o excesso $N \setminus N$ é vazio.

*Se nenhuma leitura tem excesso*, então $U \setminus N(p)$ é vazio para todo $p$, ou seja, $U$ está contido em $N(p)$. Como $U$ é a união, $N(p)$ também está contido em $U$. Portanto $N(p) = U$ para todo $p$, e todas as finalidades precisam dos mesmos campos.
:::

A demonstração é elementar e a consequência é prática. No momento em que a escola tem duas finalidades diferentes, uma função que devolve "o cadastro" sempre entrega algo a mais para pelo menos uma delas. A minimização na entrada e a minimização no acesso são dois trabalhos. O segundo não vem de graça com o primeiro.

O modelo supõe duas coisas que a vida real contraria: que a lista $N(p)$ esteja correta e que exista uma lista só. A primeira depende de julgamento humano. A segunda é o assunto da seção seguinte.

## O "mínimo" pode não ser único, e escolher entre mínimos é decisão de projeto
Muitas finalidades aceitam mais de um campo. Para avisar da mudança de horário servem o telefone **ou** o e-mail. Para confirmar quem busca a criança, uma foto **ou** um telefone para ligar. Para enviar o recibo, o e-mail **ou** o endereço. Qual é a menor ficha que atende a tudo?

Comece por um campo só e veja a que ele serve. A finalidade que falta decide se é preciso outro.

| Campo | Avisar do horário | Confirmar quem busca | Enviar o recibo |
|---|---|---|---|
| telefone | serve | serve | falta |
| e-mail | serve | falta | serve |
| foto | falta | serve | falta |
| endereço | falta | falta | serve |

Nenhuma linha tem três "serve". Agora forme as seis duplas possíveis com os quatro campos.

| Dupla | O que falta | Atende a tudo? |
|---|---|---|
| telefone e e-mail | nada | sim |
| telefone e endereço | nada | sim |
| e-mail e foto | nada | sim |
| telefone e foto | enviar o recibo | não |
| e-mail e endereço | confirmar quem busca | não |
| foto e endereço | avisar do horário | não |

As duas tabelas olham todas as combinações, da menor para a maior, e param quando alguma atende. Um campo só não atende. Com dois, aparecem três fichas diferentes, todas do mesmo tamanho. Elas não têm o mesmo peso: uma pede a foto de quem busca a criança, outra pede o endereço da casa, e a terceira pede só telefone e e-mail. A lei fala em mínimo, e aqui há três mínimos. O desempate vem de *pertinente* e *proporcional*: fica a ficha que menos expõe.

Há um segundo aprendizado. Se cada área escolhesse sozinha, uma pediria telefone, outra foto, outra endereço, e a ficha teria três campos. Cada escolha isolada seria mínima, e o conjunto não. Alguém precisa olhar o todo.

Com três finalidades a conta cabe em uma folha. Ela cresce depressa.

::: teorema Achar a menor ficha é um problema difícil
Dada uma lista de finalidades, cada uma satisfeita por qualquer campo de um conjunto de alternativas, decidir se existe uma ficha com no máximo $k$ campos que atenda a todas é um problema NP-completo.
:::

::: demonstracao
Um problema está em NP quando uma resposta proposta pode ser conferida depressa. Aqui pode: dada uma ficha com no máximo $k$ campos, confere-se cada finalidade em uma passada.

Falta mostrar que ele é tão difícil quanto um problema que já se sabe completo. Karp provou em 1972 que a **cobertura de vértices** é completa: dado um grafo, existe um conjunto de no máximo $\ell$ vértices que toque todas as arestas? [@karp1972, p. 94].

Pegue um grafo qualquer. Crie um campo para cada vértice. Para cada aresta entre os vértices $u$ e $v$, crie uma finalidade satisfeita pelo campo $u$ ou pelo campo $v$. A transformação é imediata. Uma ficha com no máximo $k$ campos atende a todas as finalidades exatamente quando os vértices correspondentes tocam todas as arestas. Logo, quem resolvesse depressa o problema da ficha resolveria depressa a cobertura de vértices. O problema da ficha é, portanto, NP-completo.
:::

A redução é desta aula; o resultado sobre cobertura de vértices é de Karp. Não leia o teorema como desculpa. Fichas reais têm poucas dezenas de campos com alternativa, e um computador as examina sem esforço. O teorema avisa outra coisa: não se conhece um procedimento automático barato que garanta o mínimo em qualquer caso, e uma ferramenta que prometa "ficha mínima garantida" para um cadastro corporativo inteiro merece uma pergunta sobre o que ela supôs.

Ele também ignora o principal. Contar campos trata foto e e-mail como iguais. Dar um peso a cada campo melhora o modelo, e o peso é um julgamento que nenhuma prova fornece.

## O prazo também se calcula: o estoque é a entrada vezes a permanência
Necessidade tem uma dimensão de tempo. Imagine que saiam da escola, em média, $\lambda$ pessoas por ano, e que o telefone de cada uma fique guardado por $W$ anos depois da saída. Quando a situação se estabiliza, entram na lista de "telefones de quem já saiu" $\lambda$ por ano, e saem também $\lambda$ por ano. Em qualquer dia, estão lá todas as pessoas que saíram nos últimos $W$ anos, e nenhuma outra. O estoque é:

$$ L = \lambda W $$

Com 120 saídas por ano, número inventado, e prazo de 90 dias, são $120 \times 90/365 \approx 30$ telefones guardados sem uso corrente. Sem prazo, depois de dez anos são 1.200, e a lista só cresce. Um vazamento no décimo ano atinge quarenta vezes mais gente, e nenhuma dessas pessoas tem mais relação com a escola.

A conta é a mesma das filas de um supermercado, e explica por que o prazo é uma decisão de arquitetura. Você pode gastar muito protegendo 1.200 registros ou pode decidir ter 30. O Tribunal de Justiça da União Europeia disse algo parecido em linguagem jurídica: quanto mais longo o prazo, maior o impacto sobre a pessoa e mais exigente a justificativa [@schrems2024, § 53].

## Largura e profundidade: quando parar de coletar também tem conta
Até aqui minimizar foi cortar **campos**, a largura do cadastro. Existe a outra direção: a **profundidade**, quantas pessoas ou quantos registros se guardam. Ela pesa quando a finalidade é estatística, como estimar quantos alunos faltam às segundas ou treinar uma previsão. Shanmugam e colegas trabalham essa distinção e propõem parar de coletar quando o ganho de mais dados fica pequeno [@shanmugam2022, p. 3].

Um modelo simplificado mostra a ideia. Em muitos problemas o erro cai com o número de registros $n$ de um jeito parecido com uma potência, até encostar em um piso $c$:

$$ e(n) = a\,n^{-b} + c $$

O ganho trazido por mais um registro é, aproximadamente, a inclinação da curva com o sinal trocado: $a\,b\,n^{-(b+1)}$. Se a equipe decide que um ganho menor que $\tau$ não justifica mais uma pessoa na base, o ponto de parada sai de igualar as duas coisas:

$$ n^{*} = \left(\frac{a\,b}{\tau}\right)^{\frac{1}{b+1}} $$

Com $a=1$, $b=0{,}5$ e $\tau=0{,}00001$, valores inventados, $n^{*}$ fica perto de 1.357 registros. Multiplicar a base por dez depois disso baixaria a parte do erro que depende dos dados de 0,027 para 0,009. É um ganho real. A pergunta da necessidade é se ele justifica mais 12 mil pessoas na base para aquela finalidade.

O modelo ajuda a conversar e não decide nada sozinho. Quem escolhe $\tau$ está fazendo o julgamento de proporcionalidade com outro nome. E a curva erra: os mesmos autores mostram que um ajuste de uma potência só, ou de outras famílias usuais, falha em prever o ganho nas fases finais, e que muitas alternativas superestimam o retorno de mais dados [@shanmugam2022]. Uma equipe otimista com a curva coleta demais de boa-fé.

## Contar campos mede mal o risco
Até aqui o número de campos serviu de régua. Ela é prática e enganosa. Para esta aula, um sorteio feito em computador, uma única vez, criou 600 pessoas fictícias com seis atributos. Ele mediu quantas ficam **únicas**, isto é, sem ninguém igual, para cada combinação de campos. Quem fica única pode ser reencontrada por alguém que conheça aqueles atributos.

Cada atributo tem um número de respostas possíveis: instrumento, 12; bairro, 40; mês de nascimento, 12; ano de nascimento, 60; turno, 3; gosta de jazz, 2. A tabela mostra, para cada quantidade de campos, a escolha que menos expõe e a que mais expõe. Onde há empate, aparece uma delas.

| Campos | Escolha que menos expõe | Pessoas únicas | Escolha que mais expõe | Pessoas únicas |
|---|---|---|---|---|
| 1 | qualquer um | 0,0% | qualquer um | 0,0% |
| 2 | bairro, gosta de jazz | 0,0% | bairro, ano | 81,0% |
| 3 | instrumento, turno, gosta de jazz | 0,0% | bairro, mês, ano | 98,3% |
| 4 | instrumento, mês, turno, gosta de jazz | 48,8% | instrumento, bairro, mês, ano | 99,7% |
| 5 | todos menos bairro | 98,0% | todos menos gosta de jazz | 100,0% |
| 6 | todos | 100,0% | todos | 100,0% |

Leia a linha de 2 campos e depois a de 4. A pior dupla isola 81% das pessoas. O melhor quarteto isola 48,8%. Uma ficha com quatro campos bem escolhidos expõe menos que uma com dois mal escolhidos. Quem usa a contagem como meta pode cortar "turno" e "gosta de jazz", comemorar a redução e deixar intactos bairro e ano de nascimento, que fazem quase todo o trabalho de identificar.

Dá para conferir a ordem de grandeza no papel ou em uma planilha. Multiplique as respostas possíveis: bairro e ano formam $40\times60=2400$ combinações, e o melhor quarteto forma $12\times12\times3\times2=864$. Uma pessoa fica única quando nenhuma das outras 599 cai na combinação dela. Com sorteio uniforme, a chance é $(1-1/2400)^{599}\approx78\%$ no primeiro caso e $(1-1/864)^{599}\approx50\%$ no segundo. O sorteio deu 81,0% e 48,8%, perto do esperado. Neste sorteio, o que pesa é o número de combinações, e não o número de campos.

```svg alt="Seis barras verticais, uma para cada quantidade de campos, de 1 a 6. Cada barra vai do menor ao maior percentual de pessoas únicas: com 1 campo, zero; com 2, de 0 a 81; com 3, de 0 a 98; com 4, de 49 a 99,7; com 5, de 98 a 100; com 6, 100" legenda="Cada barra mostra a distância entre a melhor e a pior escolha com o mesmo número de campos. A barra alta no 2 e no 3 é o recado: ali, qual campo importa mais do que quantos."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><g stroke="#2b3a4a" stroke-width="1.5"><path d="M56 40H388M56 130H388M56 220H388"/></g><g fill="#a9b7c6" font-size="15" text-anchor="end"><text x="48" y="45">100%</text><text x="48" y="135">50%</text><text x="48" y="225">0%</text></g><g fill="#6aaeff"><rect x="70" y="217" width="34" height="4"/><rect x="124" y="74" width="34" height="146" rx="4"/><rect x="178" y="43" width="34" height="177" rx="4"/><rect x="232" y="41" width="34" height="91" rx="4"/><rect x="286" y="40" width="34" height="5"/><rect x="340" y="38" width="34" height="4"/></g><g fill="#e6edf3" font-size="16" font-weight="700" text-anchor="middle"><text x="87" y="244">1</text><text x="141" y="244">2</text><text x="195" y="244">3</text><text x="249" y="244">4</text><text x="303" y="244">5</text><text x="357" y="244">6</text></g><text x="222" y="268" fill="#a9b7c6" font-size="15" text-anchor="middle">quantidade de campos na ficha</text><text x="56" y="22" fill="#a9b7c6" font-size="15">pessoas únicas, da melhor à pior escolha</text><g stroke="#facc15" stroke-width="2.5" fill="none"><path d="M118 74H164M226 132H272"/></g><g fill="#facc15" font-size="15" font-weight="700"><text x="141" y="66" text-anchor="middle">81</text><text x="249" y="152" text-anchor="middle">49</text></g></svg>
```

O experimento tem limites claros. Os atributos foram sorteados de modo uniforme e independente, e a população real se concentra e se correlaciona. Os números, portanto, não valem para nenhuma escola. O padrão qualitativo, sim, aparece em estudos com dados reais. Rocher e colegas estimaram que 15 atributos demográficos bastariam para reidentificar corretamente 99,98% da população dos Estados Unidos em qualquer base [@rocher2019]. A aula "Anonimizar não é trocar o nome", daqui a três no mapa, trata desse ataque com cuidado.

Ganesh e colegas foram direto ao ponto que interessa à minimização. Eles reduziram bases de dados até o menor tamanho que ainda sustentava um modelo e, em seguida, tentaram reidentificar pessoas. Em um dos conjuntos, o risco continuou perto do máximo mesmo com cerca de 20% do tamanho original [@ganesh2025, p. 7]. A conclusão dos autores é que minimizar sem medir a privacidade não garante o ganho de privacidade que os regulamentos esperam.
# linhas
## Cada palavra do art. 6º vira uma decisão de projeto
Ler uma norma com proveito é perguntar, a cada palavra, o que mudaria no sistema se ela não estivesse ali. A aula "Ler uma norma como arquiteta" apresentou o método. Aqui ele se aplica aos três primeiros incisos do art. 6º [@lgpd].

| Palavra do texto | O que ela acrescenta | Decisão que ela pede |
|---|---|---|
| "propósitos" (plural) | Pode haver mais de um, cada um com sua conta | Uma linha no mapa por finalidade, sem misturar |
| "informados ao titular" | O propósito precisa existir antes da coleta | O texto da tela e o mapa saem da mesma fonte |
| "tratamento posterior" | A regra acompanha o dado depois da coleta | Todo reuso passa pela mesma porta da criação |
| "de acordo com o contexto" | O mesmo dado muda de sentido com a situação | Registrar de onde o dado veio, e não só o que é |
| "limitação do tratamento" | O limite é sobre o tratamento, e não só sobre a coleta | Limitar também leitura, cópia, prazo e envio |
| "de suas finalidades" | O mínimo é relativo a um propósito | Não existe "campo necessário" em abstrato |

A penúltima linha merece um segundo olhar. A lei diz *limitação do tratamento ao mínimo*. Como tratamento inclui acesso, transmissão e armazenamento, a necessidade incide em pelo menos quatro lugares: quanto se coleta, até onde se processa, por quanto tempo se guarda e quem alcança. O GDPR escreve essa lista em voz alta no art. 25(2) [@gdpr]. Na LGPD ela se deduz da definição de tratamento. O resultado prático é o mesmo.

```svg alt="Uma linha do tempo do dado com quatro tesouras. A primeira corta a quantidade na coleta, a segunda corta a extensão no uso, a terceira corta a acessibilidade no compartilhamento e a quarta corta o prazo na guarda" legenda="O mesmo princípio corta em quatro momentos. A equipe que só corta na coleta usou uma tesoura e deixou três na gaveta."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M20 132H372" stroke="#a9b7c6" stroke-width="3"/><path d="M370 125l14 7-14 7z" fill="#a9b7c6"/><g fill="#0f1419" stroke-width="3"><circle cx="62" cy="132" r="17" stroke="#6aaeff"/><circle cx="154" cy="132" r="17" stroke="#facc15"/><circle cx="246" cy="132" r="17" stroke="#34d399"/><circle cx="338" cy="132" r="17" stroke="#f472b6"/></g><g fill="#e6edf3" font-size="17" font-weight="700" text-anchor="middle"><text x="62" y="138">1</text><text x="154" y="138">2</text><text x="246" y="138">3</text><text x="338" y="138">4</text></g><g fill="#e6edf3" font-size="16" font-weight="700" text-anchor="middle"><text x="62" y="98">coletar</text><text x="154" y="98">usar</text><text x="246" y="98">mostrar</text><text x="338" y="98">guardar</text></g><g font-size="15" text-anchor="middle"><text x="62" y="180" fill="#6aaeff">quanto</text><text x="62" y="199" fill="#6aaeff">se pede</text><text x="154" y="180" fill="#facc15">até onde</text><text x="154" y="199" fill="#facc15">se processa</text><text x="246" y="180" fill="#34d399">quem</text><text x="246" y="199" fill="#34d399">alcança</text><text x="338" y="180" fill="#f472b6">por quanto</text><text x="338" y="199" fill="#f472b6">tempo</text></g><g stroke="#e6edf3" stroke-width="2.5" fill="none" stroke-linecap="round"><path d="M52 44l20 22M72 44l-20 22M144 44l20 22M164 44l-20 22M236 44l20 22M256 44l-20 22M328 44l20 22M348 44l-20 22"/><circle cx="50" cy="70" r="5"/><circle cx="74" cy="70" r="5"/><circle cx="142" cy="70" r="5"/><circle cx="166" cy="70" r="5"/><circle cx="234" cy="70" r="5"/><circle cx="258" cy="70" r="5"/><circle cx="326" cy="70" r="5"/><circle cx="350" cy="70" r="5"/></g><text x="200" y="240" fill="#a9b7c6" font-size="15" text-anchor="middle">um princípio, quatro cortes</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M20 132H372"/></circle></svg>
```

## O dever de desenhar bem está espalhado em três artigos
Costuma-se citar o art. 46, § 2º, como "o artigo da privacidade desde a concepção". Leia de novo: ele manda observar, da concepção à execução do produto, *as medidas de que trata o caput*. E o caput fala de medidas de segurança, contra acesso indevido, perda e tratamento inadequado ou ilícito [@lgpd]. Tomado sozinho, ele cobre a fechadura melhor do que cobre a decisão de ter ou não ter a porta.

O texto que alcança a finalidade e a necessidade é o do art. 49. Os sistemas usados para tratar dados pessoais *devem ser estruturados de forma a atender* aos requisitos de segurança, às boas práticas e **aos princípios gerais** da lei. Princípios gerais incluem os incisos I a III do art. 6º. O art. 50 completa com o programa de governança, descrito como algo que o controlador poderá implementar [@lgpd].

Lidos em conjunto, os artigos sustentam um dever de desenho que vai além da segurança. Essa é a leitura desta aula. Ela concorda com a direção da doutrina brasileira: Diego Machado, em tese de 2022 na UERJ, defende uma proteção jurídica desde a concepção para as tecnologias de perfilamento, com base no conjunto do ordenamento e na dimensão coletiva da proteção de dados [@machado2022].

A Europa escreveu um artigo só para isso, e nem por isso resolveu a dúvida. Lee Bygrave examinou o art. 25 e apontou falta de clareza sobre parâmetros e métodos, comunicação falha com quem faz engenharia e incentivos insuficientes para embutir a proteção [@bygrave2017]. O comitê europeu de autoridades tentou responder com orientações. Duas delas ajudam em uma discussão de orçamento: o custo de implementação é um fator para escolher **como** proteger, e não um motivo para deixar de proteger; e a medida só conta se produzir o efeito pretendido naquele tratamento [@edpb2020, p. 7 e 9].

Pense no que isso faz com uma reunião comum. "É caro demais filtrar os campos por uso" é uma razão para procurar um jeito mais barato de filtrar. Não encerra o assunto. A LGPD tem uma ideia vizinha no art. 44, III: para saber se um tratamento foi irregular, olham-se as técnicas disponíveis na época em que ele foi feito [@lgpd]. O que era aceitável por falta de meio deixa de ser quando o meio se torna comum.

## A lei cobra a demonstração, e a multa é uma parte da conta
O último princípio do art. 6º é o que dá força aos outros: o agente precisa demonstrar que adotou medidas eficazes e capazes de comprovar o cumprimento (inciso X) [@lgpd]. Cumprir em silêncio não atende.

As sanções da ANPD vão da advertência à multa de até 2% do faturamento no Brasil, com teto de 50 milhões de reais por infração. Passam por medidas que, para um sistema, pesam mais que dinheiro: bloqueio e **eliminação** dos dados ligados à infração, suspensão do banco de dados por até seis meses e proibição da atividade de tratamento (art. 52) [@lgpd]. Fora da esfera administrativa, quem causa dano responde por ele, e o juiz pode inverter o ônus da prova a favor da pessoa (art. 42, § 2º) [@lgpd].

Traga isso para o desenho. Imagine que a autoridade mande eliminar os dados coletados sem finalidade. Uma escola que misturou tudo em uma tabela larga, sem registrar a finalidade de cada campo, não sabe separar o que sai do que fica. Quem tem o mapa cumpre a ordem em uma tarde. A capacidade de obedecer a uma determinação parcial é uma propriedade da arquitetura, e quase nunca aparece na lista de requisitos.

## Usar de novo exige provar o parentesco entre os propósitos
Cedo ou tarde alguém pergunta: já que temos esses dados, podemos usá-los para outra coisa? A lei não proíbe todo reuso. Ela proíbe o *incompatível* (art. 6º, I). Para dados de acesso público e dados que a própria pessoa tornou manifestamente públicos, o art. 7º, § 7º, admite novas finalidades, com propósitos legítimos e específicos e com os direitos preservados. E, quando a base é o consentimento, mudar a finalidade para algo não compatível obriga a avisar antes, e a pessoa pode revogar (art. 9º, § 2º) [@lgpd].

Quem decide o que é compatível? O art. 6º(4) do GDPR oferece uma lista: a ligação entre os propósitos, o contexto da coleta, a natureza dos dados, as consequências para a pessoa e as salvaguardas [@gdpr]. A LGPD não traz uma lista equivalente. A ANPD, no guia do poder público, recomenda fatores muito próximos: contexto, conexão fática ou jurídica entre as finalidades, natureza dos dados, expectativas legítimas e impactos, e o interesse público envolvido [@anpdpp, p. 23-24].

Um julgamento europeu de 2022 mostra o método em ação, com um problema que toda equipe de tecnologia conhece. Um provedor húngaro de internet, a Digi, teve uma falha em um servidor. Para testar e corrigir erros, copiou para uma base de testes os dados de cerca de um terço dos clientes particulares. A base ficou lá por mais de um ano. Em setembro de 2019, um hacker ético avisou que tinha chegado aos dados de cerca de 322 mil pessoas, e a prova que ele mandou era uma linha dessa base [@digi2022, § 8 e § 9]. O tribunal separou duas perguntas. Copiar para testar e corrigir **podia** ser compatível com o contrato, porque havia ligação concreta entre consertar o cadastro e prestar o serviço, e isso não fugia do que o cliente esperaria. Guardar a cópia por mais tempo do que os testes exigiam **violava** a limitação do prazo [@digi2022, § 44 e § 62].

A lição para o desenho: compatibilidade e prazo se avaliam em separado. Um "pode copiar" não traz junto um "pode ficar". Os dados sintéticos, ensinados no nível 8, evitam a pergunta inteira quando o teste não precisa de pessoas reais.

Eleonora Dozza estudou o reuso no Brasil em dissertação de 2023 na UFRGS. Ela liga o uso secundário diretamente ao princípio da finalidade e, por causa dos riscos do reuso apoiado em legítimo interesse, propõe mudar o art. 38 da LGPD, que hoje deixa o relatório de impacto a pedido da autoridade [@dozza2023].

## Pesquisa e estatística têm uma porta própria, com fechadura
A Compasso recebe um pedido de uma universidade: usar os cadastros para estudar por que adolescentes abandonam a música. A finalidade é nova, e as famílias não foram avisadas. O reuso é possível?

A lei trata a pesquisa com cuidado especial. O art. 7º, IV, admite o tratamento para estudos por **órgão de pesquisa**, garantida a anonimização sempre que possível, e o art. 16, II, permite conservar dados para esse fim [@lgpd]. Órgão de pesquisa tem definição na própria lei: é entidade pública, ou privada sem fins lucrativos, com sede no país e com pesquisa em sua missão (art. 5º, XVIII) [@lgpd]. Uma empresa de análise de mercado contratada pela escola não vira órgão de pesquisa por fazer um estudo.

O guia da ANPD para fins acadêmicos lê esses artigos como um equilíbrio entre liberdade de pesquisa e proteção, em que a lei se afasta só em parte. E ele lembra que, sempre que houver necessidade de guardar os dados para o estudo, a conservação é legítima [@anpdacad, p. 9-13].

"Sempre que possível" é a parte que vira projeto. A universidade precisa dos nomes? Para estudar abandono, provavelmente não. Precisa da data de nascimento? A idade em anos deve resolver. Precisa do bairro? Só se a distância for uma hipótese do estudo. A escola pode entregar uma tabela com idade, instrumento, meses de permanência e o motivo da saída, e recusar o resto com a mesma pergunta que usou na ficha. A necessidade continua valendo dentro da porta da pesquisa.

O GDPR vai um passo além e declara que o tratamento posterior para pesquisa científica ou estatística não se considera incompatível com a finalidade inicial, com as salvaguardas devidas [@gdpr, art. 5(1)(b)]. A LGPD não tem essa presunção escrita. Finck e Biega apontam que, mesmo na Europa, o alcance dessa exceção em sistemas orientados por dados é incerto [@finck2021]. Chamar de "estatística" um painel de marketing não abre a porta.

## O legítimo interesse é uma conta com três parcelas, e a do meio é a necessidade
Quando a escola quer mandar às famílias o convite do recital de fim de ano, o contrato não prevê isso, e pedir consentimento para cada convite cansa todo mundo. O legítimo interesse (art. 7º, IX) é a base que costuma ser examinada nesses casos. Ele tem um limite embutido: só os dados estritamente necessários podem ser tratados (art. 10, § 1º) [@lgpd].

A ANPD propõe um teste em três fases, com um modelo que ela mesma chama de não vinculante [@anpdli, p. 32-33 e 45]:

1. **Finalidade.** Que benefício concreto existe, de quem, e em que situação real? Interesse vago ou especulativo não serve. Se há dado sensível, o teste para aqui, porque essa base não se aplica a ele.
2. **Necessidade.** Dá para chegar lá com menos dado ou de forma menos intrusiva?
3. **Balanceamento e salvaguardas.** A pessoa espera por isso, dado o contexto? Os direitos dela prevalecem? Que proteção reduz o impacto?

Observe a posição da segunda fase. Uma equipe pode achar um interesse excelente e um balanceamento favorável e reprovar no meio, por pedir mais do que o convite exige. O guia lembra ainda que a lei não pede impacto zero; pede que o impacto seja reduzido e pesado [@anpdli, p. 33].

## Com crianças, o melhor interesse vem antes da conveniência
Iara tem onze anos. O art. 14 manda tratar dados de crianças e adolescentes em seu melhor interesse e, no § 1º, fala em consentimento específico e destacado de um dos pais ou responsável para o tratamento de dados de crianças [@lgpd]. Por algum tempo discutiu-se se essa seria a única porta. Em 2023 a ANPD publicou um enunciado: o tratamento pode se apoiar nas hipóteses dos arts. 7º e 11, desde que o melhor interesse seja observado e prevaleça, avaliado caso a caso [@enunciado2023].

O § 4º do mesmo artigo é uma regra de necessidade feita para produtos: não se pode condicionar a participação da criança em jogos, aplicativos ou outras atividades ao fornecimento de informações além das estritamente necessárias [@lgpd]. Se a Compasso lançar um aplicativo de prática musical, "informe a escola em que você estuda para desbloquear a próxima música" esbarra aí.

O ECA Digital sobe a exigência para produtos de acesso provável por crianças. Além da configuração protetiva de fábrica, proíbe usar perfilamento para dirigir publicidade a elas (arts. 7º e 22) [@ecadigital]. O guia da ANPD de outubro de 2026 explica quando um produto se enquadra, e a localização da empresa não importa [@anpdforn, p. 7-8].

## Do princípio ao mecanismo há uma tradução em quatro colunas
Um princípio não roda em servidor nenhum. Para virar sistema, ele passa por uma estratégia de desenho, depois por um mecanismo e termina em uma evidência que alguém de fora consiga examinar.

Jaap-Henk Hoepman organizou a coluna do meio em oito estratégias tiradas da legislação: minimizar, esconder, separar, agregar, informar, dar controle, fazer cumprir e demonstrar [@hoepman2013]. O NIST, instituto de padrões dos Estados Unidos, preferiu três objetivos de engenharia: **previsibilidade**, para que ninguém se surpreenda com o que é feito do dado; **gerenciabilidade**, para alterar, apagar e revelar de forma seletiva; e **dissociabilidade**, para processar sem ligar a informação à pessoa além do que a operação exige [@nist8062, p. 28]. O primeiro objetivo é quase uma definição operacional de finalidade informada.

| Princípio | Estratégia | Mecanismo na Compasso | Evidência |
|---|---|---|---|
| Finalidade | Informar, demonstrar | Mapa de campos que também gera o texto da ficha | Mapa datado, com quem aprovou |
| Necessidade na coleta | Minimizar | Campo sem uso não entra | Lista de campos recusados e o motivo |
| Necessidade no acesso | Esconder, separar | Visão por finalidade | Registro de leituras com a finalidade declarada |
| Necessidade no prazo | Minimizar | Eliminação agendada por campo | Relatório do que foi apagado e do que falhou |
| Adequação | Fazer cumprir | Reuso passa pela mesma aprovação | Pedidos de reuso, aceitos e negados |

A última coluna costuma faltar. Pedro Barbosa construiu sua tese de 2018, na UFCG, em torno dela. Ele argumenta que os princípios de privacidade desde a concepção são vagos demais para guiar um projeto e propõe a **privacidade por evidência**: como a privacidade total é difícil de prover, documentam-se as mitigações como evidências que aumentam a confiança. O método foi usado em quatro aplicações, com sete, cinco, cinco e quatro evidências [@barbosa2018]. Quatro casos conduzidos com o próprio autor mostram que o método é viável. Não mostram que ele supera outro. A aula "Registro, relatório e incidente" monta as provas que a lei pede.

## Há quatro lugares para impor a finalidade, e cada um cobra um preço
O mapa diz o que cada uso pode ver. Alguma peça do sistema precisa fazer valer. A decisão de arquitetura é **onde**.

| Onde | Como funciona | Ganha | Custa |
|---|---|---|---|
| Na tela | A tela esconde o que não é do uso | Pronto em um dia | O dado já viajou. Não protege nada |
| No serviço | Quem pede declara o uso; o serviço filtra | Regra em um lugar, perto do negócio | Quem acessa o banco direto passa ao lado |
| No banco | Visões ou regras por finalidade | Vale para todos os programas | Exige que a finalidade chegue até o banco |
| Na mensagem | O intermediário só entrega a quem tem aquele uso | Alcança integrações e eventos | Processamento a cada mensagem |

A primeira linha é o erro da aula. As outras três são escolhas legítimas, e sistemas reais costumam combinar duas. O desenho dos bancos hipocráticos, de 2002, já ficava na terceira: tabelas de metadados ligam propósito, atributo, destinatários, prazo e pessoas autorizadas, e as consultas são conferidas contra elas [@agrawal2002, p. 4-5].

O preço foi medido em protótipos. Shastri e colegas adaptaram três bancos conhecidos para as exigências do GDPR, com registro de acessos, criptografia e expiração. Em cargas comuns, a lentidão ficou entre 2 e 5 vezes, puxada sobretudo por monitoramento e registro. Cada item pessoal passou a carregar até sete metadados, entre eles o propósito e o prazo [@shastri2020, p. 1065]. Wolf, Pallas e Tai puseram a finalidade no intermediário de mensagens. A vazão caiu de 13% a 44%, conforme o lugar do filtro e a estrutura usada para guardar as regras [@wolf2021, p. 9].

Leia os números com três cuidados. Os primeiros autores avisam que não tentaram otimizar os sistemas. Os segundos chamam o teste de preliminar, com até 250 clientes. E nenhum dos dois mede o ganho: o que deixou de vazar não aparece no gráfico de desempenho.

```svg alt="Quatro camadas empilhadas: tela, serviço, banco e mensagem. O pedido desce da tela com a etiqueta emitir recibo. Na tela, os quatro campos já chegaram e dois estão só escondidos. No serviço, no banco e na mensagem, um filtro deixa passar dois campos" legenda="Conte os pontos à direita de cada camada. Cheio é campo que chegou; vazado é campo barrado. Na tela os quatro chegaram, e dois ficaram apenas cobertos."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><g fill="#17202c" stroke-width="2.5"><rect x="14" y="16" width="372" height="56" rx="9" stroke="#fb8b8b" stroke-dasharray="6 4"/><rect x="14" y="84" width="372" height="56" rx="9" stroke="#34d399"/><rect x="14" y="152" width="372" height="56" rx="9" stroke="#34d399"/><rect x="14" y="220" width="372" height="56" rx="9" stroke="#34d399"/></g><g fill="#e6edf3" font-size="17" font-weight="700"><text x="30" y="40">na tela</text><text x="30" y="108">no serviço</text><text x="30" y="176">no banco</text><text x="30" y="244">na mensagem</text></g><g fill="#a9b7c6" font-size="15"><text x="30" y="62">esconde depois que chegou</text><text x="30" y="130">filtra pelo uso declarado</text><text x="30" y="198">visão por finalidade</text><text x="30" y="266">entrega só a quem tem o uso</text></g><g fill="#facc15"><circle cx="262" cy="44" r="10"/><circle cx="292" cy="44" r="10"/><circle cx="262" cy="112" r="10"/><circle cx="292" cy="112" r="10"/><circle cx="262" cy="180" r="10"/><circle cx="292" cy="180" r="10"/><circle cx="262" cy="248" r="10"/><circle cx="292" cy="248" r="10"/></g><g fill="#fb8b8b"><circle cx="322" cy="44" r="10"/><circle cx="352" cy="44" r="10"/></g><g stroke="#0f1419" stroke-width="3"><path d="M314 36l16 16M344 36l16 16"/></g><g fill="none" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="3 3"><circle cx="322" cy="112" r="10"/><circle cx="352" cy="112" r="10"/><circle cx="322" cy="180" r="10"/><circle cx="352" cy="180" r="10"/><circle cx="322" cy="248" r="10"/><circle cx="352" cy="248" r="10"/></g></svg>
```

Para a Compasso, com uma pessoa desenvolvedora em meio período, o serviço é a escolha sensata: uma função que recebe a finalidade e devolve os campos do mapa. O banco entra quando surgir um segundo programa que leia os mesmos dados sem passar por ela. Esse é o gatilho a escrever no registro da decisão.

O elo fraco é comum às três: a finalidade é **declarada** por quem pede. Um programa pode dizer "emitir recibo" e fazer outra coisa. A declaração deixa rastro e atribui responsabilidade. Verificar se ela era verdadeira é outra tarefa, a da próxima seção.

## Finalidade é uma intenção, e intenção não aparece no registro
Suponha que o registro de leituras esteja perfeito: quem, quando, quais campos, com que finalidade declarada. Ele prova que a finalidade foi respeitada?

Tschantz, Datta e Wing enfrentaram essa pergunta com matemática. Para eles, uma ação é *para* um propósito quando faz parte de um plano que uma pessoa racional seguiria para alcançá-lo. O auditor modela o ambiente, calcula os planos ótimos para aquele propósito e compara com o que foi registrado. Se nenhum plano ótimo contém a ação, a violação está demonstrada [@tschantz2011, p. 5].

O caminho inverso não fecha. Uma sequência compatível com o tratamento médico pode também ser compatível com a curiosidade. Os autores consideram a prova de conformidade praticamente impossível em situações não triviais, e acrescentam uma consolação: no pior caso, a pessoa agiu corretamente pelo motivo errado [@tschantz2011, p. 12].

Traduza para a escola. O registro mostra que alguém da secretaria abriu o recibo de Iara com a finalidade "emitir recibo". Se o recibo foi emitido, a ação combina com o propósito. Se nenhum recibo saiu naquela semana, há algo a perguntar. O registro **refuta** melhor do que confirma. Um painel que anuncia "100% dos acessos conforme a finalidade" mostra apenas que todos os acessos tinham uma finalidade escrita ao lado.
# quebre
## A tela de recibos tem parentes em processos reais
O erro da primeira passada, entregar o cadastro inteiro a quem precisava de dois campos, é pequeno e silencioso. Os casos desta parte mostram o mesmo defeito em escala maior, com o que a autoridade ou o tribunal disse. Em cada um, tente descobrir qual das quatro portas falhou antes de ler a análise.

## Caso 1: o CPF no balcão da farmácia e a finalidade que ninguém leu
Em maio de 2023 a ANPD abriu uma fiscalização sobre redes de farmácias e programas de fidelidade no Brasil. A nota técnica que concluiu essa etapa é de 2025 e examina a coleta de CPF, de histórico de compras e de biometria [@anpdfarmacia].

Três achados interessam ao desenho. Primeiro, **a finalidade**. A área de fiscalização encontrou indícios de que o histórico de compras servia para formar perfis e dirigir publicidade paga por outras empresas, e não achou essa finalidade descrita de forma inequívoca na política de privacidade [@anpdfarmacia, p. 17-18]. Segundo, **a necessidade**. A rede usava impressão digital para confirmar a identidade em um programa de benefícios. A nota lembra que compras com cartão se resolvem com senha e que existem alternativas menos arriscadas do que coletar um dado sensível [@anpdfarmacia, p. 13]. Terceiro, **o prazo**. A política prometia informar por quanto tempo os dados ficavam guardados e se limitava a dizer que era pelo tempo necessário. A empresa alegou sigilo. A área técnica respondeu que prazo de guarda não é segredo comercial [@anpdfarmacia, p. 14-15].

As consequências, publicadas em fevereiro de 2025: uma medida preventiva para oferecer alternativa à biometria e facilitar a informação sobre prazos, e a abertura de um processo sancionador sobre os perfis feitos com dados sensíveis. A própria autoridade explicou que medida preventiva não é sanção [@anpdnoticia2025]. Leia o caso com essa cautela. A nota registra indícios e a visão da fiscalização; não encontrei, até 26/12/2026, a decisão final do processo sancionador, e a aula não afirma que houve condenação.

Há um detalhe técnico valioso. A empresa de publicidade do grupo dizia não tratar dados pessoais, porque trabalhava com um código interno e números agregados. A nota responde que, mesmo se o resultado for anônimo, é preciso olhar toda a cadeia que veio antes: os dados foram recebidos de quem os coletou, e aquela passagem precisa de finalidade compatível e base válida [@anpdfarmacia, p. 19]. Anonimizar no fim não conserta uma coleta sem finalidade no começo.

## Caso 2: "senhor" ou "senhora" para comprar uma passagem de trem
Este é o caso mais próximo da ficha da Compasso, porque trata de **um** campo de formulário. A empresa francesa SNCF Connect exigia que quem comprasse passagem pela internet escolhesse "Senhor" ou "Senhora". A associação Mousse reclamou à autoridade francesa, e a questão chegou ao Tribunal de Justiça da União Europeia, que decidiu em 9 de janeiro de 2025 [@mousse2025].

A empresa tinha um argumento razoável: a forma de tratamento personaliza a comunicação com o cliente e respeita um costume. O tribunal o desmontou em três passos.

1. **Útil não é indispensável.** Para se apoiar no contrato, o dado precisa ser objetivamente indispensável para o objeto principal. Estar escrito no contrato, ou ajudar, não chega [@mousse2025, § 33 e § 34].
2. **Existe alternativa menos intrusiva.** A empresa podia usar saudações genéricas e inclusivas. O tribunal notou que um tratamento errado não atrapalhava a viagem, sinal de que o dado não era necessário [@mousse2025, § 40].
3. **Uma exceção não autoriza a regra.** A empresa alegou também os vagões reservados em trens noturnos e o apoio a pessoas com deficiência. O tribunal respondeu que isso justificaria pedir o dado a **quem** usa esses serviços, e não a todos os clientes [@mousse2025, § 42].

O terceiro passo é o mais útil em reunião. Quando alguém disser "mas em um caso precisamos disso", a resposta de desenho é pedir o dado naquele caso. Na Compasso, uma informação de saúde pode ser importante para uma viagem do coral. Ela se pede às famílias de quem vai viajar, na época da viagem, com prazo curto. Ela não entra na matrícula de todos.

Sobre o costume, o tribunal foi direto: a regra do legítimo interesse não prevê que práticas comuns e convenções sociais entrem na avaliação do que é necessário [@mousse2025, § 56]. "Todo formulário tem" não é um argumento. O caso é europeu e não obriga a ANPD nem a Justiça brasileira. O raciocínio se aplica a um texto muito parecido com o nosso.

## Caso 3: a rede social que juntava tudo, para sempre
Em outubro de 2024 o mesmo tribunal examinou o uso de dados pessoais por uma rede social para publicidade dirigida. Os dados vinham de dentro e de fora da plataforma. A resposta: o princípio da minimização impede que todos os dados obtidos sejam agregados e analisados para publicidade **sem limite de tempo** e **sem distinção de tipo** [@schrems2024, § 65].

As duas expressões em destaque dão um critério para qualquer repositório analítico. Um conjunto de dados que guarda tudo desde o início e mistura todos os tipos de dado em uma tabela larga tem, exatamente, essas duas características. Isso não quer dizer que todo repositório assim seja ilegal. Quer dizer que "é mais prático não separar" é uma explicação fraca, e que prazo e tipo precisam existir como atributos do dado, e não como intenção da equipe.

## Caso 4: publicações antigas para treinar uma inteligência artificial
Em 2 de julho de 2024 a ANPD suspendeu, por medida preventiva, uma mudança na política de privacidade da Meta no Brasil. A nova política permitia usar o que as pessoas publicam nas redes da empresa para treinar sistemas de inteligência artificial generativa. A autoridade fixou multa diária de R\$ 50 mil em caso de descumprimento [@anpdmeta1].

O raciocínio passa pelas portas desta aula. A empresa se apoiava no legítimo interesse, que não serve para dado sensível e exige olhar expectativa, finalidade e necessidade. As pessoas publicam para falar com amigos e com a comunidade. Em análise preliminar, elas não esperariam que tudo aquilo, inclusive o que foi escrito anos antes, treinasse sistemas que nem existiam. Havia ainda obstáculos excessivos para se opor e dados de crianças sem a salvaguarda devida [@anpdmeta1].

A história não terminou em proibição. Em 30 de agosto de 2024 a autoridade suspendeu a medida e aprovou um plano de conformidade: aviso por e-mail e no aplicativo, espera de 30 dias depois do início dos avisos, formulário simplificado de oposição, inclusive para quem não usa as redes, e o compromisso de não usar contas de menores de 18 anos até a decisão definitiva [@anpdmeta2]. Não confirmei o estado atual do processo em 26/12/2026.

Compare o antes e o depois. A finalidade era a mesma nos dois momentos. Mudaram a informação, o direito de sair e o alcance dos dados. O caso mostra que a compatibilidade de um uso novo se constrói em parte pelo desenho, e mostra também que ela foi construída **depois** da ordem, quando custa mais. Para a sua equipe, a pergunta útil é qual das quatro medidas do plano já estaria pronta se o projeto fosse apresentado hoje.

## No Brasil, os tribunais concordam sobre o princípio e divergem sobre o dano
O que acontece quando a finalidade é desrespeitada e a pessoa vai à Justiça? O Superior Tribunal de Justiça tem respostas diferentes conforme a turma e a situação. As notícias oficiais permitem acompanhar três delas.

| Decisão | Situação | Dano moral se presume? |
|---|---|---|
| Segunda Turma, AREsp 2.130.619, 2023 | Vazamento de dados comuns de cliente de energia | Não. É preciso provar o prejuízo |
| Terceira Turma, REsp 2.201.694, 2025 | Birô de crédito disponibilizou dados cadastrais a terceiros | Sim, por maioria |
| Quarta Turma, REsp 2.221.650, 2026 | Dados comuns no cadastro positivo | Não. É preciso provar abalo significativo |

Fontes: [@stj2023; @stj2025; @stj2026]. A diferença entre a primeira e a segunda linha pode ser explicada pelo fato: em uma houve vazamento, na outra uma disponibilização feita pela própria empresa, contra a lei do cadastro positivo. A segunda e a terceira estão mais próximas e chegam a respostas opostas. Turmas de um mesmo tribunal podem divergir até que um julgamento mais amplo unifique o entendimento. Não encontrei essa unificação nas páginas oficiais consultadas em 26/12/2026.

Para quem desenha, o recado não depende de quem vai prevalecer. Nas três decisões, saber **quais** dados saíram, **para quem** e **com que autorização** foi o centro da discussão. Uma escola que não registra leituras não consegue responder a nenhuma das três perguntas, seja para se defender, seja para reconhecer o erro.

## O consentimento falha de modo previsível, e no Brasil isso já foi medido
Os experimentos europeus da parte "Preveja" têm um par brasileiro. Júlia Azevedo, em dissertação de 2026 na FGV, analisou as normas e orientações da ANPD e depois classificou os avisos de cookies dos 500 sites mais acessados do Brasil. Encontrou uma assimetria relevante entre o que a regulação pede e o que o mercado faz [@azevedo2026].

Bruno Gonçalves chegou a algo parecido em outro terreno. Em dissertação de 2021 no UniCEUB, ele instalou 157 aplicativos, comparou as permissões pedidas com a função de cada um e leu as políticas de privacidade. Concluiu que, em regra, os aplicativos pedem permissões excessivas e informam pouco sobre o destino dos dados [@goncalves2021, p. 257-258]. A leitura foi feita por um único pesquisador, logo depois da entrada em vigor da lei, e o critério de excesso dependeu do julgamento dele. O retrato pode ter mudado.

Um dado do próprio estudo merece virar regra de projeto: a permissão se julga contra a **função** do aplicativo. É a necessidade de novo, com outro nome.

## Minimizar pode ferir outro princípio
Seria confortável se menos dado fosse sempre melhor. A literatura documenta três conflitos.

**Com a igualdade.** Jennifer King e colegas estudaram o governo dos Estados Unidos, que há quase cinquenta anos limita a coleta e o compartilhamento de dados entre órgãos. Quando se exigiu avaliar se programas públicos tratavam pior alguns grupos raciais, faltava o dado. Até 2022, relatam, o departamento de agricultura chegou a registrar raça por observação visual quando a informação não tinha sido coletada [@king2023]. Sem o dado, a discriminação existe e não aparece. Finck e Biega apontam a mesma tensão entre minimização e justiça no direito europeu [@finck2021]. A LGPD tem os dois lados em seu art. 6º: a necessidade no inciso III e a não discriminação no inciso IX [@lgpd].

A saída não é voltar a coletar tudo. É reconhecer que "verificar se tratamos grupos de forma desigual" pode ser uma finalidade própria, com base, acesso restrito, prazo e, sempre que possível, resposta voluntária e em separado. Ela disputa espaço com as outras finalidades às claras, em vez de entrar escondida como "pode ser útil".

**Com pessoas fora da média.** No estudo dos filmes, esconder a maior parte dos dados quase não mudou o erro médio, e piorou bastante o resultado de algumas pessoas. Os autores não conseguiram explicar essa variação pelas características usuais dos usuários [@biega2020]. Uma meta de minimização definida pela média pode transferir o custo para quem já é minoria no conjunto.

**Com os direitos da própria pessoa.** Veale, Binns e Ausloos descrevem como retirar identificadores pode impedir a pessoa de exercer acesso e eliminação. No exemplo que analisam, gravações do assistente de voz da Apple perdiam o identificador depois de seis meses e continuavam guardadas. O resultado era um dado que um adversário capaz ainda poderia ligar a alguém, e que a empresa dizia não conseguir localizar para atender o próprio titular [@veale2018, p. 8]. Os autores escrevem sobre o que a empresa informava em 2017; a prática pode ter mudado.

::: debate Minimizar é o alicerce ou um entre vários?
Gürses, Troncoso e Diaz, em 2011, defendem que a minimização é o ponto de partida necessário da privacidade desde a concepção. O argumento é de segurança: informação digital se copia sem esforço, e nenhuma promessa de bom comportamento desfaz esse risco [@gurses2011, p. 6].

Veale, Binns e Ausloos respondem, sete anos depois, que a ênfase em esconder e reduzir pode servir a quem controla os dados e enfraquecer quem deveria controlá-los [@veale2018].

Os dois grupos têm razão em condições diferentes. Quando o dado pode **não existir**, a posição de 2011 vence: ninguém precisa de direito de acesso a algo que nunca foi coletado. Quando o dado **vai existir** de todo modo, a de 2018 pesa mais: remover o identificador sem remover o dado reduz a proteção que a pessoa tem e pouco reduz o risco. Essa conciliação é da aula.
:::

## Pseudônimo não é uma saída, e o conceito está em disputa
Trocar o nome por um código é uma boa medida de segurança. A LGPD define a pseudonimização no art. 13, § 4º, e o dado continua sob a lei, porque a informação adicional que permite voltar à pessoa existe e está guardada com o controlador. O dado só sai do alcance da lei quando é anonimizado, e volta a ele se o processo puder ser revertido com esforços razoáveis (art. 12) [@lgpd].

E para **outra** empresa, que recebe os códigos sem a tabela? Em setembro de 2025, o Tribunal de Justiça da União Europeia respondeu que depende. Dados pseudonimizados não são, em todos os casos e para todas as pessoas, dados pessoais: se quem recebe não tem meios razoáveis de identificar, para ele a pessoa pode não ser identificável. Se tiver, por exemplo cruzando com outras bases, são [@srb2025, § 82 a 86].

A Comissão Europeia propôs levar uma versão dessa ideia para o texto do GDPR. O comitê e o supervisor europeus de proteção de dados se opuseram com força, em parecer de fevereiro de 2026: a mudança estreitaria o conceito de dado pessoal e iria muito além da decisão do tribunal [@omnibus2026, p. 4]. Não consegui confirmar em fonte oficial, em 26/12/2026, em que ponto está a tramitação. Se você trabalha com dados de europeus, verifique.

Para a Compasso, a consequência é modesta e clara. Mandar uma planilha com códigos a um parceiro não dispensa contrato, finalidade nem base. O art. 12 olha custo, tempo e tecnologia disponível, e nenhum dos três depende do otimismo de quem envia.

## Um modelo treinado não esquece porque alguém apagou a linha
O art. 16 manda eliminar os dados ao fim do tratamento, *no âmbito e nos limites técnicos das atividades* [@lgpd]. Se a escola usou as fichas para treinar um modelo que prevê desistência, o que significa eliminar?

Cooper e mais de trinta coautores responderam em um trabalho de 2025. Apagar algo de um modelo não é como apagar de um banco: não há como localizar e retirar com precisão um exemplo dos parâmetros. Dá para treinar outra vez sem ele, o que é caro. Suprimir a resposta indesejada é outra coisa, e não remove nada [@cooper2025, p. 2 e 5]. O texto foi escrito pensando em modelos generativos; o princípio geral sobre parâmetros é mais amplo, e a facilidade de retreinar varia muito com o tamanho do modelo.

A decisão de desenho, então, é anterior. Treinar com dado pessoal cria uma cópia difusa, com prazo próprio. Ela merece uma linha no mapa antes do treino, com a data em que o modelo será descartado ou refeito. A aula sobre dado pessoal em base vetorial, no nível 12, discute um caso vizinho.

## Medir conformidade no Brasil: números que parecem dizer mais do que dizem
A pesquisa oficial mais ampla é a do Cetic.br. A edição de 2025, publicada em agosto de 2026, ouviu 1.775 empresas no módulo de privacidade [@cetic2026].

```svg alt="Gráfico de barras horizontais com percentuais de empresas brasileiras em 2025: guardam dados de clientes, 69; realizaram reuniões sobre o tema, 40; guardam biometria, 31; têm política de privacidade, 28; nomearam encarregado, 14" legenda="Compare a primeira barra com as outras. A distância entre guardar dados e ter estrutura para cuidar deles é o achado. As barras vêm de perguntas diferentes, e uma empresa pode estar em várias."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><g font-size="15" fill="#e6edf3"><text x="14" y="28">guardam dados de clientes</text><text x="14" y="78">fizeram reuniões sobre o tema</text><text x="14" y="128">guardam biometria</text><text x="14" y="178">criaram política de privacidade</text><text x="14" y="228">nomearam encarregado</text></g><g><rect x="14" y="36" width="224" height="18" rx="4" fill="#6aaeff"/><rect x="14" y="86" width="130" height="18" rx="4" fill="#34d399"/><rect x="14" y="136" width="101" height="18" rx="4" fill="#6aaeff"/><rect x="14" y="186" width="91" height="18" rx="4" fill="#34d399"/><rect x="14" y="236" width="46" height="18" rx="4" fill="#34d399"/></g><g font-size="17" font-weight="700" fill="#facc15"><text x="248" y="51">69%</text><text x="154" y="101">40%</text><text x="125" y="151">31%</text><text x="115" y="201">28%</text><text x="70" y="251">14%</text></g><g font-size="15" fill="#a9b7c6"><text x="306" y="51">o que têm</text><text x="306" y="101">o que fazem</text><text x="306" y="151">o que têm</text><text x="306" y="201">o que fazem</text><text x="306" y="251">o que fazem</text></g></svg>
```

Quem respondeu foi, de preferência, a pessoa responsável por tecnologia, por telefone [@cetic2026]. Isso é uma declaração sobre a empresa, e não uma auditoria. Uma política criada pode estar desatualizada; uma biometria guardada pode ter base legal perfeita. A pesquisa mede presença de estrutura. Ela não mede se os campos são necessários.

Vilela, Peixoto e Santos perguntaram a quem trabalha com adequação. A pesquisa nacional teve 152 respostas, mais nove entrevistas. Quase todos, 93,4%, dizem que cumprir a LGPD deveria ser prioridade; o resumo informa que só três organizações, ou 8,8%, estavam em plena conformidade, e aponta resistência cultural, falta de conhecimento e dinheiro como barreiras [@vilela2026].

Pare nesse número. Três em 152 seriam 2%. Três correspondem a 8,8% quando a base é de 34. O percentual, portanto, foi calculado sobre um grupo menor, que o resumo não identifica; eu não tive acesso ao artigo completo para confirmar qual. A diferença entre "8,8% das organizações brasileiras" e "3 de umas 34 que responderam a essa pergunta" é a diferença entre uma estatística e uma pista. Sempre que um percentual vier acompanhado da contagem, faça a divisão.

::: limite O que esses estudos não permitem concluir
Nenhum deles mede **necessidade**. Todos medem documentos, cargos, telas ou opiniões. Uma organização pode ter encarregado, política e treinamento e pedir trinta campos sem uso. Outra pode não ter nada disso e pedir quatro campos certos. Não conheço um levantamento brasileiro que conte campos sem finalidade em sistemas reais, e a busca desta aula não encontrou nenhum. Isso não prova que ele não exista.
:::

## O efeito econômico da lei europeia: um número famoso e a crítica a ele
Um argumento frequente contra leis de proteção de dados é que elas matam inovação. Em 2022, um estudo associou o GDPR ao desaparecimento de cerca de um terço dos aplicativos da loja do Google. Konrad Kollnig e Reuben Binns, de Oxford, responderam em maio do mesmo ano com quatro objeções: faltava um grupo de comparação; a loja da Apple não teve queda parecida; a maior parte da receita dos aplicativos vem de fora da Europa; e o Google vinha removendo aplicativos de baixa qualidade desde o fim de 2017, fato que o estudo não considerou [@kollnig2022].

Os críticos não afirmam que o custo da lei é zero. Afirmam que aquele dado não permite separar a lei da faxina feita pela loja. O texto deles é uma resposta curta, sem revisão por pares, e reproduz a crítica de um dos lados; quem quiser formar juízo precisa ler o estudo original, que eles citam. A lição de método é geral: quando duas coisas mudam no mesmo mês, a data não diz qual delas causou o efeito.

## "Manda tudo, depois a gente vê": a necessidade entre duas áreas
O mapa da Compasso resolveu a ficha de uma escola. Dois anos depois, na história da aula, ela faz parte de uma rede com outras quatro. Régis, que chegou para planejar a rede, quer responder a uma pergunta aprovada pela direção: **por que os alunos saem no segundo semestre?** Os cadastros das escolas, somados aos controles de presença, têm 90 campos. Ele pede os 90.

Dalva, da secretaria da Compasso, responde que não manda nada sem saber para quê. Os dois ficam uma semana sem se falar. Os números são inventados.

### O que cada um protege
Régis já esperou dois meses por um campo que não tinha pedido, em outro emprego. "Pedir tudo" é o jeito dele de não depender da agenda de ninguém. Dalva recebe as famílias no balcão e será ela a explicar, se algo vazar. Protege também um lugar: hoje, quem quer saber de um aluno pergunta a ela. Uma cópia central tira isso, e ela diz "privacidade" quando quer dizer as duas coisas. A parte da privacidade continua certa.

M. Lynne Markus comparou, em 1983, três explicações para a resistência a um sistema de informação: o jeito da pessoa, o defeito do sistema e o encontro entre o sistema e a organização em que ele cai. Um estudo de caso favoreceu a terceira [@markus1983]. Lemos o resumo. É um caso, e a autora diz que a comparação está no começo. Ainda assim, a pergunta que ela sugere é melhor do que "por que Dalva é difícil?". É esta: **o que muda de mãos quando o dado muda de lugar?**

### Três maneiras de levar
| Caminho | Ganha | Perde |
|---|---|---|
| Tudo, com acesso restrito | Régis explora à vontade | 90 campos para descrever, proteger e apagar; quase nenhum com leitor |
| Tudo, menos o sensível | Parece prudente | O campo criado amanhã entra sozinho, e só os riscos já imaginados ficam de fora |
| Os campos que a pergunta usa, pelo nome | Cada campo tem um motivo e um dono | Régis precisa pedir de novo quando a pergunta mudar |

O terceiro é a prática da autora, e tem um parente antigo na segurança. Em 1975, Jerome Saltzer e Michael Schroeder recomendaram basear o acesso na permissão, e não na exclusão. O argumento é sobre o erro. Quando falha um mecanismo que dá permissão, alguém fica sem acesso e reclama logo. Quando falha um que exclui, o acesso indevido passa, e pode ninguém notar [@saltzer1975]. Eles falavam de proteção em computadores. A passagem para "quais campos copiar" é da aula, e a lista por nome tem uma cena só dela em [aula:menorpriv].

Régis e Dalva montam a lista juntos. Escola, turma, semestre de entrada, semestre de saída, faltas por mês, faixa de idade e mais cinco: **11 campos** de 90. Nome e telefone não entram. Em troca, Régis leva duas garantias por escrito. Um pedido de campo novo tem resposta em três dias úteis, sim ou não, com motivo. E uma segunda leva já tem data, em março, para o que a primeira análise mostrar que falta.

### O que um campo a mais não resolve
Um dos campos pedidos ficou de fora por outra razão. "Valor pago" existe no financeiro e na secretaria, com números diferentes, porque uma desconta a bolsa e a outra não. Ninguém tinha decidido qual vale. Copiar os dois levaria a disputa para dentro da análise, com aparência de dado. **Falta de definição não se conserta com carga.** Régis levou a pergunta à direção, que é quem pode responder.

Falta ainda uma diferença que confunde equipes boas. Meses depois, o financeiro pede um painel de custo por turma, e alguém sugere usar o código de aluno da análise, "já que está lá". Não. Para saber por que uma pessoa sai, é preciso seguir a mesma pessoa no tempo. Para saber o custo da turma, uma soma responde. A mesma rede pode ter duas regras, cada uma presa à sua finalidade.

O caminho escolhido cobra o seu preço. Uma análise só encontra o que cabe nos campos que alguém imaginou, e uma causa que ninguém suspeitou ficará invisível. Por isso a primeira conclusão de Régis deve dizer: "olhamos 11 campos". E, se três pedidos seguidos forem recusados, a direção olha se a regra protege as famílias ou o balcão.

::: exercicio O pedido que chegou de cima
A direção da rede manda: "integrem todos os cadastros até o fim do mês". Escreva a resposta de quem cuida da arquitetura, em até sete frases, e as três perguntas que faria a Dalva antes de enviá-la.
:::
::: solucao
Uma versão: "Conseguimos entregar no prazo a parte que responde à pergunta da evasão, com 11 campos. Integrar os 90 levaria mais tempo e deixaria a rede responsável por dados que ninguém vai ler. Recomendo começar pelos 11 e abrir a segunda leva em março. Quais outras decisões a direção quer tomar com os cadastros? Para cada uma, trazemos a lista em uma semana. A pessoa encarregada confirma a base legal antes da carga". A Dalva: que campo as pessoas preenchem errado ou de má vontade? Quem pergunta a você hoje, e o que essa pessoa perderia? O que você precisaria ver para confiar na cópia?

**Correção, de 0 a 5.** Entrega algo no prazo, em vez de só negar (1). Liga cada campo a uma decisão (1). Pede a finalidade a quem mandou (1). Chama a pessoa encarregada (1). Ouve quem perde influência antes de responder (1).
:::

**Um degrau acima.** Quem é principal percebe que o mapa de campos é também um mapa de poder: mostra quem hoje responde pelas perguntas dos outros. Uma diretora decide o que Dalva ganha com a mudança, e não só o que entrega. Se a secretaria passa a ser dona da definição de "aluno ativo" para as cinco escolas, a cópia central deixa de ser uma perda. Se ela só perde, vai atrasar cada carga com razões corretas.

## Automatizar a verificação encontra o que tem nome, e perde o que mudou de nome
Dá para pôr a regra do mapa de campos na esteira de publicação? Denisson Freitas tentou, em dissertação de 2026 na UFS. Ele derivou 17 requisitos da LGPD com apoio de modelos de linguagem e revisão humana, implementou 11 regras de análise de código e testou em uma aplicação feita para conter violações. A ferramenta achou todas [@freitas2026].

Cem por cento soa definitivo. O próprio autor explica por que não é: a análise olha nomes e padrões de texto. Se o campo se chamar `x1` em vez de `cpf`, o alerta não vem. As violações foram plantadas por quem escreveu as regras, em uma só linguagem de programação, e as 11 regras cobrem três dos 17 requisitos [@freitas2026, p. 115-116]. O resultado mostra que é possível detectar o óbvio cedo, o que já vale. Ele não mede quantas violações reais escapariam.

Sâmmara Ferrão enfrentou o problema pelo lado dos requisitos. Sua dissertação de 2022 na UnB propõe 129 requisitos de privacidade derivados da LGPD e da ISO/IEC 29100 e os aplica ao consentimento e aos termos de três bancos no Open Banking [@ferrao2022]. Três instituições de um setor muito regulado formam um teste de uso, e ela reconhece a população reduzida como ameaça à validade [@ferrao2022, p. 96].

Uma lista de 129 itens é uma ajuda e um risco. Gürses, Troncoso e Diaz avisaram cedo: reduzida a uma lista de conferência, a privacidade desde a concepção se torna elástica o bastante para carimbar qualquer sistema [@gurses2011, p. 21-22]. Uma lista confere se alguém respondeu "sim" à pergunta "a coleta é necessária?". Ela não confere se a resposta é verdadeira. Por isso o mapa da Compasso pede o nome de quem respondeu e a frase do porquê. A fronteira entre o que a máquina confere e o que pede julgamento é o tema da aula "Quanto da norma vira código".
# agora
## Exercícios, do balcão da escola à banca
Os casos são fictícios e os números, inventados. Resolva no papel antes de abrir a solução. Onde a resposta depende de interpretação jurídica, a solução diz qual é o raciocínio e quem confirma.

::: exercicio Qual porta falhou?
Para cada situação da Compasso, diga qual das quatro perguntas falha primeiro: finalidade, adequação, necessidade ou base legal.

1. A ficha pede a profissão da mãe e do pai, e ninguém sabe dizer por quê.
2. A secretaria usa os telefones da matrícula para divulgar a loja de um amigo da direção.
3. Para avisar feriados, a escola exige telefone, e-mail, endereço e o contato de um vizinho.
4. O professor de canto anota em planilha um problema de saúde de um aluno, para planejar os exercícios, sem que a família saiba.
:::

::: solucao
1. **Finalidade.** Não há propósito. As outras perguntas nem chegam a ser feitas.
2. **Adequação.** Existe um propósito, vender, mas ele não combina com o que foi informado nem com o contexto da matrícula. É um uso posterior incompatível.
3. **Necessidade.** O propósito é claro e legítimo. Um canal de contato resolve; os demais são excesso.
4. **Base legal**, e logo em seguida a transparência. O propósito é concreto e o dado pode ser pertinente. Trata-se, porém, de dado de saúde, sensível, que exige uma hipótese do art. 11 [@lgpd], e de alguém que pode ser criança. A família não foi informada. Quem confirma a hipótese é a pessoa encarregada com o jurídico.

O item 4 costuma dividir a turma, e é bom que divida. A boa intenção do professor é real e não substitui a base.
:::

::: exercicio Escreva a finalidade até ela limitar alguma coisa
Reescreva "para melhorar a gestão da escola" de modo que duas pessoas, lendo a frase, cheguem à mesma lista de campos.
:::

::: solucao
Primeiro, descubra que decisão está escondida ali. Suponha que a direção queira saber quais turmas têm vagas ociosas, para abrir ou fechar horários. Uma versão que limita: "contar, uma vez por semestre, quantas matrículas ativas existem por turma e horário, para decidir a abertura de novas turmas".

Dela sai uma lista: turma, horário e situação da matrícula. Nem o nome aparece. O exercício termina com uma surpresa frequente: quando a finalidade fica específica, ela se cumpre com números agregados, e o dado pessoal desaparece do pedido. É a pergunta anterior da ANPD, se há meio sem tratar dado pessoal [@anpdpp, p. 25].

Se a direção tinha três decisões em mente, são três finalidades e três linhas no mapa.
:::

::: exercicio Calcule o excesso de cada leitura
As finalidades precisam destes campos: *matricular* usa nome, nascimento e telefone; *emitir recibo* usa nome e CPF; *chamada* usa nome. O banco guarda nome, nascimento, telefone e CPF. Uma função devolve sempre os quatro. Na semana houve 40 leituras para matricular, 200 para recibo e 500 para chamada. Quantos valores foram entregues a mais? Que finalidade você corrige primeiro?
:::

::: solucao
O excesso por leitura é o que veio menos o necessário: matricular, $4-3=1$; recibo, $4-2=2$; chamada, $4-1=3$.

Multiplicando pelas leituras: $40\times1 + 200\times2 + 500\times3 = 40+400+1500 = 1940$ valores a mais em uma semana.

A chamada responde por $1500/1940 \approx 77\%$. É a finalidade mais humilde da escola e a maior fonte de exposição, porque é a mais frequente. Corrigir por ela rende mais. Se o CPF pesar mais que os outros campos no seu julgamento, repita a conta com pesos: o excesso de CPF ocorre em matricular e em chamada, e a chamada continua na frente.
:::

::: exercicio Quanto o prazo reduz o estoque?
Uma rede de escolas registra 500 saídas por ano. Hoje guarda o telefone por cinco anos depois da saída. A proposta é guardar por 90 dias. Qual é o estoque estável em cada caso e quantas vezes ele diminui? O que a conta deixa de fora?
:::

::: solucao
Com $L=\lambda W$: hoje, $500\times5=2500$. Na proposta, $500\times90/365\approx123$. O estoque cai cerca de 20 vezes, que é a razão entre os prazos, $1825/90\approx20{,}3$. O número de saídas não interfere na razão.

Ficam de fora as cópias de segurança, que têm prazo próprio; as cópias em planilhas, que ninguém mapeou; a variação ao longo do ano, já que as saídas se concentram em julho e dezembro; e o motivo, porque o prazo certo sai da finalidade, e não da vontade de reduzir o estoque.
:::

::: exercicio O vídeo do recital pode virar propaganda?
A Compasso filmou o recital de fim de ano para entregar o vídeo às famílias, e avisou isso. Meses depois, o marketing quer usar trechos em um anúncio pago. Aplique os fatores de compatibilidade e escreva sua recomendação em cinco linhas.
:::

::: solucao
**Ligação entre os propósitos:** fraca. Entregar uma lembrança e atrair clientes são coisas diferentes, embora partam do mesmo vídeo. **Contexto:** um evento para famílias, com expectativa de público restrito. **Natureza:** imagem e voz de crianças. **Consequências:** exposição ampla, difícil de desfazer depois que o anúncio circula. **Salvaguardas:** desfocar rostos ajuda, e talvez elimine o interesse do anúncio.

Os fatores apontam para incompatível. Recomendação: não reutilizar. Se o anúncio importa, produza outro material com essa finalidade desde o início, com a base definida, autorização específica e destacada das famílias envolvidas e o melhor interesse da criança avaliado, como pede o art. 14 [@lgpd]. Um vídeo de professores adultos tocando talvez cumpra o mesmo objetivo sem criança nenhuma, e essa é a pergunta da necessidade.

A resposta contrária é defensável em outro cenário: usar o mesmo vídeo para avaliar a acústica da sala e melhorar o próximo recital. Compare os cinco fatores e veja quais mudam.
:::

::: exercicio Mínimos separados, soma exagerada
Três áreas pedem um campo cada, e cada uma aceita alternativas: a secretaria aceita telefone ou e-mail; o financeiro aceita e-mail ou CPF; o coral aceita e-mail ou endereço. (a) Se cada área escolher sozinha, qual é o pior total de campos? (b) Qual é o menor total possível? (c) Construa uma família de casos em que a distância entre os dois cresce sem limite. (d) O menor total é sempre a melhor escolha para a privacidade?
:::

::: solucao
(a) Três: telefone, CPF e endereço. Cada escolha é mínima para a sua área.

(b) Um: o e-mail atende às três.

(c) Tome $n$ áreas, e faça a área $i$ aceitar o campo comum $c$ ou um campo só dela, $a_i$. Escolhendo separadas, elas podem ficar com $a_1,\dots,a_n$, que são $n$ campos. Juntas, ficam com $c$, um campo. A razão é $n$, e cresce tanto quanto você quiser.

(d) Não. Um campo único usado por todas as áreas vira uma chave que liga tudo. Quem tiver a lista da secretaria e a do financeiro pode cruzá-las pelo e-mail. Com campos diferentes, o cruzamento é mais difícil. Minimizar e separar são estratégias distintas na lista de Hoepman [@hoepman2013], e aqui elas disputam. Uma saída frequente é guardar o e-mail uma vez, em um lugar só, e dar a cada área um código próprio que não sirva nas outras.
:::

::: exercicio O repositório que junta tudo
A Compasso cresceu e quer um repositório analítico. A proposta é copiar todas as tabelas, todas as noites, e guardar para sempre, "porque armazenamento é barato". Reescreva a proposta em até seis decisões, usando os critérios do caso da rede social.
:::

::: solucao
Uma resposta possível:

1. **Partir das perguntas.** Listar as análises de verdade: ocupação das turmas, evasão, inadimplência. Cada uma é uma finalidade.
2. **Copiar por finalidade, e não por tabela.** Nenhuma das três precisa de nome, telefone ou CPF.
3. **Dar tipo ao dado.** Cada coluna carrega se é comum, sensível ou de criança, e a regra de acesso lê essa marca.
4. **Dar prazo ao dado.** Cada coluna carrega quando sai. A cópia da noite respeita o prazo da origem, porque uma cópia sem prazo desfaz a eliminação feita no cadastro.
5. **Agregar cedo.** Guardar contagens por turma e mês, e descartar o detalhe quando a contagem estiver conferida.
6. **Deixar uma porta para o inesperado.** Pergunta nova passa pela mesma aprovação, com resposta em prazo curto, para que ninguém crie um atalho.

A decisão 4 merece atenção especial, e o caso Digi mostra o resultado: a cópia feita para ajudar sobreviveu ao motivo [@digi2022]. "Armazenamento é barato" descreve o disco. O custo de guardar dado pessoal está em proteger, explicar, atender pedidos e responder por ele.
:::

::: exercicio O fluxo está certo ou errado?
Use as cinco partes da integridade contextual para analisar: a professora de Iara conta à mãe que a menina anda desanimada; a professora conta o mesmo, com nome, no grupo de mensagens das famílias; a professora comenta o caso, sem nome, com a coordenadora para pedir conselho.
:::

::: solucao
O dado é o mesmo nos três: uma observação sobre o ânimo de uma criança. Quem envia e de quem se fala também não mudam.

No primeiro fluxo, quem recebe é a responsável, e a condição é o cuidado com a filha. A norma do contexto escolar autoriza e até espera. No segundo, quem recebe são dezenas de famílias, e a condição que justificava a conversa desaparece. A norma é violada, ainda que ninguém tenha tido má intenção. No terceiro, quem recebe tem um papel ligado ao cuidado, e tirar o nome reduz a exposição. Em uma escola pequena, porém, a coordenadora talvez saiba de quem se trata, e a ausência do nome protege menos do que parece.

Note que a palavra "sensível" não resolveu nenhum dos três. O que decidiu foi quem recebe e em que condição.
:::

::: exercicio Questão de qualificação: o que se pode provar sobre a ficha mínima
Seja $\mathcal{P}$ um conjunto de finalidades. Cada finalidade é satisfeita por ao menos um campo de seu conjunto de alternativas. Seja $m(\mathcal{P})$ o menor número de campos de uma ficha que satisfaz todas. (a) Prove que $m$ é monótona: se $\mathcal{P}\subseteq\mathcal{Q}$, então $m(\mathcal{P})\le m(\mathcal{Q})$. (b) Prove que $m$ é subaditiva: $m(\mathcal{P}\cup\mathcal{Q})\le m(\mathcal{P})+m(\mathcal{Q})$. (c) Use (a) e (b) para avaliar duas políticas: "cada departamento minimiza a sua ficha" e "ao encerrar uma finalidade, revise a ficha inteira". (d) Aponte uma hipótese do modelo que, se falsa, torna a conclusão enganosa do ponto de vista jurídico.
:::

::: solucao
(a) Tome uma ficha ótima para $\mathcal{Q}$, com $m(\mathcal{Q})$ campos. Ela satisfaz toda finalidade de $\mathcal{Q}$, e portanto toda finalidade de $\mathcal{P}$, que está contido em $\mathcal{Q}$. Logo existe uma ficha com $m(\mathcal{Q})$ campos que satisfaz $\mathcal{P}$, e o mínimo $m(\mathcal{P})$ não pode ser maior.

(b) Tome uma ficha ótima $F$ para $\mathcal{P}$ e uma ótima $G$ para $\mathcal{Q}$. A união $F\cup G$ satisfaz as duas famílias, e tem no máximo $|F|+|G| = m(\mathcal{P})+m(\mathcal{Q})$ campos. O mínimo para $\mathcal{P}\cup\mathcal{Q}$ não passa disso.

(c) A subaditividade diz que minimizar por departamento dá um teto, e o exercício anterior mostra que esse teto pode ficar muito acima do mínimo conjunto. A primeira política é segura contra o descontrole e insuficiente como garantia de mínimo. A monotonicidade diz que retirar uma finalidade nunca aumenta o mínimo e pode diminuí-lo. A diminuição pode atingir um campo que outra finalidade usava *por conveniência*, já que havia alternativa. Por isso a revisão precisa ser da ficha inteira, e não só dos campos marcados com a finalidade encerrada.

(d) Há várias respostas boas. Uma: o modelo supõe que o valor de cada campo é igual, e a lei pede proporcionalidade; uma ficha com dois campos sensíveis pode ser pior que uma com quatro comuns. Outra: o modelo toma as finalidades como dadas e legítimas; uma finalidade ilícita com ficha mínima continua ilícita. Outra: o modelo trata só da coleta, e a necessidade alcança acesso e prazo.
:::

::: exercicio Leia o percentual com desconfiança
Um relatório diz: "8,8% das organizações estão em plena conformidade (3 organizações)". A pesquisa teve 152 respostas. O que você pergunta antes de citar o número?
:::

::: solucao
$3/152\approx2{,}0\%$ e $3/34\approx8{,}8\%$. O percentual usa uma base de 34, e não de 152. Pergunte: quem são os 34? Por que 118 não entraram? Várias pessoas da mesma organização responderam? "Plena conformidade" foi declarada ou verificada? Quem se ofereceu para responder tem mais ou menos interesse no assunto do que a média?

Com três casos, a incerteza é enorme: se fossem dois ou quatro, o percentual iria de 5,9% a 11,8%. O número serve para dizer "poucas", e não para dizer "8,8% do Brasil". A pesquisa original é citada na parte "Quebre" [@vilela2026].
:::

## Um roteiro de pesquisa que cabe em um semestre: quantos campos sem finalidade há em formulários públicos?
A parte "Quebre" mostrou uma lacuna: os levantamentos medem estrutura, e não necessidade. Este roteiro ataca um pedaço dela, sem coletar dado pessoal de ninguém.

1. **Pergunta.** Em formulários de matrícula ou inscrição publicados por escolas e cursos livres, que proporção dos campos obrigatórios não tem finalidade informada no próprio formulário ou no aviso de privacidade ligado a ele?
2. **Material.** Formulários em branco, abertos ao público. Não preencha, não envie, não crie conta. Registre data, endereço e cópia da tela.
3. **Amostra.** Defina antes a lista de onde sortear, por exemplo todas as escolas de música de um cadastro municipal aberto, e sorteie com semente fixa. Trinta formulários dão uma ideia da ordem de grandeza; a margem de erro de uma proporção perto de 50% fica em torno de 18 pontos para mais ou para menos.
4. **Medida.** Duas pessoas classificam cada campo, em separado, como *finalidade informada*, *finalidade evidente pelo contexto* ou *sem finalidade*. Escreva as regras antes e meça a concordância entre as duas. Discordância alta é um resultado: mostra que a finalidade não está clara.
5. **Análise.** Apresente a distribuição por formulário, e não só a média. Separe os dados sensíveis.
6. **Ameaças.** Formulário publicado pode diferir do usado no balcão. A finalidade pode ser informada por outro meio. Quem classifica conhece a lei e enxerga problemas que a família não enxerga, ou o contrário.
7. **O que mudaria a conclusão.** Se quase todo campo sem finalidade escrita for evidente pelo contexto, o problema é de transparência. Se não for, é de necessidade. São consertos diferentes.

Antes de publicar, retire o nome das escolas. O objetivo é medir uma prática, e não expor quem tem menos apoio para corrigi-la. Se a pesquisa ouvir pessoas, procure o comitê de ética da instituição.
# lembrar
## O debate de agora: a finalidade ainda limita alguma coisa quando o sistema aprende?
Os princípios desta aula nasceram para cadastros. Em um cadastro, cada campo tem um papel que se explica em uma frase. Um modelo que aprende com dados inverte a ordem: junta muito e descobre depois o que servia. Daí a pergunta que divide especialistas: finalidade e necessidade são peças de museu ou o freio que falta?

Finck e Biega, em 2021, rejeitam a ideia de que os princípios ficaram obsoletos. Para elas, sistemas orientados por dados poderiam usar muito menos do que usam. As dificuldades reais seriam outras: medir a lei, lidar com conflitos entre princípios, retirar dados de modelos treinados e, sobretudo, fiscalizar [@finck2021]. Do lado da política pública, a proposta europeia, em discussão desde 2025, para simplificar as leis digitais mexe justamente em pontos como o uso de legítimo interesse no desenvolvimento de inteligência artificial, e o comitê europeu de autoridades respondeu ponto a ponto [@omnibus2026].

O desacordo tem um componente que evidência resolve e outro que ela não resolve. Quanto dado um sistema precisa para funcionar é uma questão empírica. Quem deve arcar com a dúvida enquanto ninguém mediu é uma escolha política. Quando ouvir o debate, separe as duas.

## Cinco problemas em aberto e como começar a investigar cada um
::: aberto Como medir se um dado é necessário?
Finck e Biega listam a medida dos conceitos legais entre as questões computacionais em aberto [@finck2021]. **Tentativas:** ligar o mínimo ao desempenho e parar de coletar quando o ganho fica pequeno, como propõem Shanmugam e colegas, que ainda mostram que várias curvas usuais superestimam o retorno de mais dados [@shanmugam2022]; ou formular a minimização como otimização e medir a privacidade junto, como fazem Ganesh e colegas [@ganesh2025]. **Dado que falta:** casos com finalidade real, julgados por autoridade, para comparar a medida com a decisão. **Ameaça à validade:** o desempenho do sistema mede o interesse de quem coleta; tomá-lo como definição de necessidade decide a disputa antes do julgamento. **O que mudaria a conclusão:** um conjunto de decisões em que a régua técnica acerte o veredito fora do setor em que foi ajustada.
:::

::: aberto Que finalidade tem um modelo depois de pronto?
Cooper e colegas mostram um descompasso entre o que se espera da remoção de dados em modelos generativos e o que é viável [@cooper2025]. **Pergunta para a LGPD:** quando a finalidade do treino acaba, o art. 16 alcança o modelo? **Método:** combinar análise jurídica com experimento, treinando com e sem um grupo de pessoas e medindo se dá para perceber a presença dele. **Dado:** bases públicas ou sintéticas. **Ameaça:** não perceber a presença com um ataque não prova que nenhum ataque a perceberia. **O que mudaria a conclusão:** uma posição da ANPD sobre quando um modelo é, ele mesmo, dado pessoal. Não encontrei uma nos guias que li.
:::

::: aberto Como conciliar necessidade e não discriminação?
King e colegas documentam o preço de não ter o dado [@king2023]. **Pergunta brasileira:** que arranjo permite a uma escola, a um banco ou a uma prefeitura medir desigualdade por raça ou deficiência com o mínimo de exposição? **Método:** comparar coleta voluntária em separado, amostra, terceiro de confiança e estatística com ruído, medindo erro e risco. **Ameaça:** quem responde a uma pergunta voluntária difere de quem não responde. **O que mudaria a conclusão:** um arranjo em que o erro da medida de desigualdade fique aceitável sem ligar a resposta ao cadastro individual.
:::

::: aberto Dá para automatizar a passagem da lei ao requisito?
Cinara Carneiro e Renato Bulcão Neto, da UFG, testaram em 2026 o uso de modelos de linguagem para gerar histórias de usuário e cenários de teste a partir da LGPD, e relatam desempenho alto na avaliação que fizeram [@carneiro2026]. A revisão sistemática de Daniel Reis, dissertação de 2023 na UFRGS, aponta uma necessidade mais básica: integrar a privacidade a todas as fases do desenvolvimento e amadurecer a consciência das equipes [@reis2023]. **Pergunta:** requisitos gerados por máquina mudam o que é entregue, ou só o que é documentado? **Método:** experimento com equipes, com e sem apoio, julgando os campos do sistema final às cegas. **Ameaça:** estudantes no lugar de profissionais, tarefas curtas. **O que mudaria a conclusão:** diferença no sistema, e não no texto.
:::

::: aberto A LGPD reduziu o dado que circula?
A pesquisa do Cetic.br acompanha estruturas desde 2021, e Vilela, Peixoto e Santos registram barreiras e percepções [@cetic2026; @vilela2026]. Nenhuma responde se hoje se coleta menos. **Método possível:** arquivos históricos de formulários e de aplicativos, comparando antes e depois de agosto de 2020, com um grupo de comparação de países sem lei nova no período. **Ameaça:** a pandemia começou no mesmo ano e levou serviços inteiros para a internet. É o problema de Kollnig e Binns outra vez [@kollnig2022]. **O que mudaria a conclusão:** uma queda que apareça no Brasil, não apareça na comparação e resista a outras datas de corte.
:::

## O que esta aula defendeu, e o que a faria mudar de ideia
Três afirmações sustentaram o caminho. Elas têm graus de certeza diferentes, e vale guardá-los junto.

| Afirmação | Tipo de apoio | O que a derrubaria |
|---|---|---|
| Reduzir a ficha não garante acesso mínimo | Demonstração | Um erro na prova, ou finalidades com campos idênticos |
| Contar campos mede mal o risco | Experimento simulado e estudos publicados | Dados reais em que a contagem ordene bem o risco |
| O dever de desenhar para a finalidade decorre dos arts. 49 e 6º, e não só do 46, § 2º | Leitura jurídica desta aula | Uma interpretação contrária da ANPD ou dos tribunais |

A terceira linha é a mais frágil, e por isso foi marcada como leitura. Em um caso real, quem a confirma é uma pessoa habilitada, diante dos fatos.

Fica uma pergunta para levar à próxima reunião em que alguém propuser um campo novo. Ela cabe em uma linha e resume as quatro portas: *se apagássemos este dado amanhã, qual promessa feita a esta pessoa deixaríamos de cumprir?* Quando ninguém sabe completar a frase, o campo já respondeu.
