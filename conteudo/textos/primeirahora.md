# ideia
## Quatro frases que parecem iguais e envelhecem em ritmos diferentes
Na primeira passada, Vera separou o que foi conferido do que era palpite. A folha dela permite separar mais. Olhe de novo as frases que circularam na rodoviária entre 9h e 9h20: "o site parou", "é o banco de dados", "tudo volta às 10h", "damos notícia às 9h50". As quatro são afirmativas. As quatro cabem em uma mensagem. E cada uma pode falhar de um jeito próprio.

::: definicao Quatro tipos de frase em uma crise
**Fato conferido:** alguém olhou e viu. Pode mudar depois, mas era verdade na hora marcada ao lado.

**Hipótese:** uma explicação que ainda não foi testada. Já é verdadeira ou falsa agora; só falta descobrir.

**Previsão:** uma afirmação sobre o que ainda vai acontecer. Hoje ninguém pode saber, nem investigando melhor.

**Compromisso:** algo que quem fala tem poder de cumprir. Se falhar, a falha é de quem prometeu.
:::

A divisão é desta aula, montada sobre uma distinção antiga. Quem estuda incerteza chama de **epistêmica** a que vem de não sabermos algo que já é de um jeito, e a separa da incerteza sobre o futuro, que nenhuma investigação elimina. Anne Marthe van der Bles e colegas, em um estudo sobre confiança que voltará adiante, observam que a segunda é aceita com naturalidade em previsões, enquanto a primeira costuma ser escondida [@vanderbles2020]. "É o banco de dados" tem incerteza do primeiro tipo. "Volta às 10h" tem a do segundo. Tratar as duas do mesmo modo é o começo de quase todo comunicado ruim.

O quarto tipo é o que salva a primeira hora. A equipe não controla a causa, não controla a duração e controla inteiramente a hora em que vai falar de novo. Por isso a mensagem de Vera termina em um compromisso, e não em uma previsão.

| Frase | Tipo | O que a derruba | Quem responde por ela |
|---|---|---|---|
| O site parou às 9h | Fato conferido | Um erro de conferência | Quem olhou |
| É o banco de dados | Hipótese | Um teste | Quem investiga |
| Volta às 10h | Previsão | O tempo | Ninguém consegue responder |
| Próxima notícia às 9h50 | Compromisso | Esquecimento | Quem escreve |

## Uma notícia vale pelo que alguém faz com ela
Elza queria a causa na mensagem. Vera respondeu que a causa não ajudava ninguém a viajar. A resposta parece bom senso. É também um resultado de teoria da decisão, e vale escrevê-lo, porque ele diz quando Vera teria razão e quando não teria.

Imagine uma passageira. Ela pode esperar o site, ir ao guichê ou desistir da viagem. Chame de $A$ o conjunto dessas ações. A causa da parada é desconhecida: chame de $\theta$. O resultado de cada ação, para ela, é $u(a, \theta)$.

::: teorema Informação que não muda a escolha não tem valor para a escolha
Se existe uma ação $a^*$ que é a melhor para todo valor possível de $\theta$, então conhecer $\theta$ antes de escolher não aumenta o resultado esperado.
:::

::: demonstracao
Quem não conhece $\theta$ escolhe uma ação só e obtém $\max_a \mathbb{E}[u(a,\theta)]$. Quem conhece escolhe depois de saber e obtém $\mathbb{E}[\max_a u(a,\theta)]$. O segundo nunca é menor que o primeiro. Por hipótese, $\max_a u(a,\theta) = u(a^*,\theta)$ para todo $\theta$. Então o segundo vale $\mathbb{E}[u(a^*,\theta)]$, que é o que a pessoa sem a informação já conseguia escolhendo $a^*$. A diferença é zero.
:::

Para a passageira, ir ao guichê é a melhor saída se a falha for no banco de dados, no pagamento ou na rede. A causa vale zero para a decisão dela. "O guichê vende normalmente" vale muito, porque muda a ação. O mesmo teorema mostra as exceções. Se a causa for um roubo de senhas, a pessoa precisa trocar a dela. Se a água da torneira parou por contaminação, ferver, esperar e comprar deixam de ser equivalentes. **Quando a causa muda o que a pessoa deve fazer, ela entra na mensagem mesmo sem confirmação, com a dúvida dita ao lado.**

Há um limite que a conta não enxerga. Pessoas querem saber por que, ainda que a resposta não mude nada. Querem respeito, e não só instrução. O teorema mede o valor para a escolha, e a curiosidade e a dignidade ficam de fora dele. Elas têm hora: o relato de depois, que é assunto de [aula:aposincidente].

## Três tradições, três finalidades para a mesma mensagem
Quem procura ensino sobre comunicação de crise encontra três famílias de textos que raramente se citam.

**A da reputação.** Nasceu nas relações públicas e pergunta como a organização sai da crise. O manual do centro de controle de doenças dos Estados Unidos, o CDC, resume a finalidade desse tipo de comunicação em dois verbos: explicar e persuadir [@cerc2018, p. 4-5].

**A da proteção.** Vem da saúde pública e da defesa civil e pergunta como as pessoas atravessam o perigo. O mesmo manual a descreve como dar informação para que cada pessoa decida, em prazo curto e com dados incompletos. Seus dois primeiros princípios são falar cedo e falar certo. A explicação do segundo merece atenção: a informação correta inclui o que se sabe, **o que não se sabe** e o que está sendo feito para descobrir [@cerc2018, p. 3-4]. É a tradição do modelo de Reynolds e Seeger, citado na aula.

**A da espera.** Vem da pesquisa sobre filas e serviços e pergunta quanto custa esperar sem saber. Aqui o público é quem está na plataforma do ônibus, e as medidas são minutos e satisfação.

As três dão conselhos parecidos em dia calmo e se separam sob pressão. Diante de uma hipótese feia e ainda incerta, a primeira pergunta "isso nos prejudica?", a segunda pergunta "alguém se machuca se calarmos?" e a terceira pergunta "a pessoa espera ou vai embora?". A rodoviária usa a terceira quase o tempo todo. No minuto em que houver perigo, a segunda manda. A aula recomenda usar a primeira só para conferir o tom, e nunca para decidir o que esconder.

```svg alt="Quatro cartões empilhados: fato conferido, hipótese, previsão e compromisso. Só o primeiro e o último têm seta para a mensagem ao público" legenda="Leia as setas. O fato e o compromisso saem inteiros. A hipótese fica com a equipe. A previsão só sai em faixa, com a base ao lado."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="14" y="16" width="196" height="54" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="112" y="39" font-size="16" font-weight="700" text-anchor="middle" fill="#e6edf3">fato conferido</text><text x="112" y="59" font-size="15" text-anchor="middle" fill="#b9c5d2">o site parou</text><rect x="14" y="84" width="196" height="54" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="112" y="107" font-size="16" font-weight="700" text-anchor="middle" fill="#e6edf3">hipótese</text><text x="112" y="127" font-size="15" text-anchor="middle" fill="#b9c5d2">é o banco de dados</text><rect x="14" y="152" width="196" height="54" rx="10" fill="#2a2140" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="3 4"/><text x="112" y="175" font-size="16" font-weight="700" text-anchor="middle" fill="#e6edf3">previsão</text><text x="112" y="195" font-size="15" text-anchor="middle" fill="#b9c5d2">volta às 10h</text><rect x="14" y="220" width="196" height="54" rx="10" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="112" y="243" font-size="16" font-weight="700" text-anchor="middle" fill="#e6edf3">compromisso</text><text x="112" y="263" font-size="15" text-anchor="middle" fill="#b9c5d2">notícia às 9h50</text><rect x="296" y="16" width="92" height="258" rx="12" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="342" y="140" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">mensagem</text><text x="342" y="160" font-size="15" text-anchor="middle" fill="#e6edf3">ao público</text><path d="M210 43H284" stroke="#34d399" stroke-width="3"/><path d="M296 43l-12 -6v12z" fill="#34d399"/><path d="M210 247H284" stroke="#facc15" stroke-width="3"/><path d="M296 247l-12 -6v12z" fill="#facc15"/><path d="M210 179H284" stroke="#c084fc" stroke-width="3" stroke-dasharray="6 5"/><path d="M296 179l-12 -6v12z" fill="#c084fc"/><text x="250" y="170" font-size="15" text-anchor="middle" fill="#c084fc">em faixa</text><path d="M210 111H246" stroke="#fb8b8b" stroke-width="3"/><path d="M246 98V124" stroke="#fb8b8b" stroke-width="4"/><text x="272" y="116" font-size="15" text-anchor="middle" fill="#fb8b8b">fica</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M210 43H286"/></circle></svg>
```

## Os vizinhos que pedem outra conversa
| Conversa | Pergunta central | Onde está no curso |
|---|---|---|
| A primeira hora | O que dá para dizer agora, sem saber a causa? | Esta aula |
| Papéis no incidente | Quem comanda, quem mexe, quem fala? | [aula:incidente] |
| Quatro públicos, um fato | Como a mesma verdade serve a leitores diferentes? | [aula:incpolitico] |
| O relato depois | Como contar o que houve sem procurar culpado? | [aula:aposincidente] |
| Incidente e problema | O serviço voltou ou a causa acabou? | [aula:itil] |
| Palavras de probabilidade | Quanto é "provável"? | [aula:probabilidade] |

A confusão mais frequente é com a terceira linha. Decidir **para quem** escrever pressupõe que alguém já decidiu **o que** pode ser dito. A primeira hora cuida disso.

# imagine
## O elevador ensina a falar e esconde quem não ouve
**Onde acerta.** A segunda voz não consertou nada e mudou a experiência de quem estava preso. Ela deu um lugar ("terceiro andar"), uma garantia conferível ("há ar e luz"), uma dúvida honesta e uma hora. São os quatro elementos da mensagem de Vera.

**Onde engana.** No elevador, todos ouvem a mesma voz ao mesmo tempo e ninguém tem para onde ir. Na rodoviária, a pessoa pode agir, e por isso o que ainda funciona vale mais do que a calma. Uma mensagem que só acalma quem poderia ter ido ao guichê faz mal.

**O que esconde.** O alto-falante do elevador alcança quem está dentro. Em uma crise de verdade, uma parte do público não recebe a mensagem: está sem internet, não lê aquela língua, não tem conta no serviço, não enxerga a tela. O silêncio que essas pessoas ouvem é igual ao da primeira voz. A seção "Quebre de propósito" mostra um caso em que os clientes mais atingidos eram justamente os que a empresa não conseguia avisar.

# preveja
## Dizer "não sabemos" derruba a confiança? Depende de como se diz
O medo de Elza é comum: admitir dúvida soa fraco. O medo pode ser testado, e foi. Van der Bles, van der Linden, Freeman e Spiegelhalter fizeram cinco experimentos, com 5.780 pessoas ao todo. Um deles rodou dentro do site de notícias da BBC, com leitores sorteados para ver um número sozinho, o número com a palavra "estimado" ou o número com uma faixa. Mostrar a faixa fez as pessoas perceberem mais incerteza. A confiança no número e em quem o produziu caiu pouco ou nada [@vanderbles2020].

John Kerr e colegas repetiram a ideia na pandemia, em 12 países, com 10.519 pessoas, e depois com mais 2.309 no Reino Unido. Encontraram uma diferença que importa para quem escreve comunicado. A **faixa numérica** quase não mexeu na confiança. Uma **frase vaga**, que avisa que existe incerteza sem dizer quanta, diminuiu a confiança no número. No segundo estudo, a queda diante da mensagem sem dúvida nenhuma foi de 0,25 desvio-padrão, um efeito pequeno. Sobre a confiança na fonte, os dois estudos não apontam na mesma direção, e a equipe evita concluir [@kerr2023].

Leia isso contra a mensagem das 9h20. "Ainda não sabemos a causa nem a hora da volta" é uma frase vaga. Ela é honesta, e a pesquisa sugere que dá para fazer melhor. Compare:

- **Vaga:** "Ainda não sabemos a hora da volta."
- **Com tamanho:** "Ainda não sabemos a hora da volta. Paradas parecidas já duraram de vinte minutos a cinco horas."

A segunda diz mais, custa uma linha e exige que alguém tenha guardado as paradas anteriores. A seção "Veja acontecer" mostra a conta.

::: limite O que esses estudos não testaram
Os textos eram estatísticas públicas, como desemprego e internações, lidas em casa por quem não estava preso em uma fila. Ninguém mediu aqui uma empresa falando de um serviço parado. A transferência para a rodoviária é uma aposta desta aula, apoiada em um resultado que apareceu em muitos países.
:::

## O preço da certeza chega depois
A mensagem confiante parece ganhar no primeiro minuto. Eleonore Batteux e colegas quiseram ver o segundo. Em novembro de 2020, 328 moradores do Reino Unido leram o anúncio de uma vacina imaginária. Um grupo sorteado ouviu "60% eficaz", com firmeza. O outro ouviu "entre 50% e 70%", com a explicação de que os dados ainda não permitiam mais. Logo depois do anúncio, os dois grupos confiavam igual em quem falou. Uma semana depois, na história, saía um estudo melhor: 40% [@batteux2022].

A confiança caiu nos dois grupos. Caiu mais em quem tinha ouvido a certeza. A distância entre eles, que era nula, passou a 0,34 desvio-padrão. Repare que 40% ficava fora também da faixa prometida ao segundo grupo. A dúvida dita protegeu mesmo quando a faixa errou.

Charlotte Dries e colegas chegaram a um resultado compatível com 800 pessoas e outra história de vacina: comunicar incerteza amorteceu a perda de confiança quando a evidência mudou, e explicar a razão da incerteza não pareceu prejudicar [@dries2024]. Deste estudo lemos só o resumo.

Traduzindo com cuidado para as 9h03: o rascunho de Nilo, "o problema é no banco de dados, tudo volta às 10h", provavelmente seria recebido tão bem quanto o de Vera. A diferença apareceria às 9h40 e às 10h.

## A dúvida viaja mais devagar
Existe um custo, e ele também foi medido. Olga Stavrova e colegas analisaram mais de 2 milhões de mensagens sobre achados científicos em uma rede social e viram que as mais incertas eram compartilhadas menos. Um experimento com textos controlados repetiu o padrão [@stavrova2024]. São notícias de ciência, e não avisos de serviço.

A consequência prática é incômoda. O palpite firme de um passageiro ("caiu o banco de dados, vai o dia inteiro") corre mais que a nota cuidadosa da empresa. Quem escreve com honestidade precisa compensar com o que o boato não tem: hora marcada, um lugar fixo onde olhar e uma instrução útil.

## Quem conserta erra a duração, e quase sempre para o mesmo lado
"Em uns dez minutos eu sei", disse Nilo. Foram dezoito. Roger Buehler, Dale Griffin e Michael Ross mediram o padrão em 1994. As pessoas subestimaram o tempo das próprias tarefas, e não o das tarefas alheias. Ao estimar, elas imaginavam o plano dando certo e deixavam de lado as vezes anteriores em que não deu. Quando o experimento obrigou a ligar a previsão à experiência passada, o otimismo sumiu [@buehler1994].

Três regras saem daí, e a tradução é da aula. Pergunte a duração a quem **não** está consertando. Pergunte pelas últimas vezes, e não pelo plano. E use a estimativa de Nilo para decidir quando voltar a falar com Nilo, nunca como promessa ao público. O assunto tem aula própria, [aula:faixa].

## Interromper quem conserta custa, e não onde se imagina
A primeira passada diz que Nilo perde o fio a cada pergunta. O laboratório conta uma história menos óbvia. Gloria Mark, Daniela Gudith e Ulrich Klocke puseram 48 pessoas, a maioria estudantes, para responder e-mails em um escritório simulado, com e sem interrupções. Quem foi interrompido terminou **antes**: cerca de 20,5 minutos contra 22,8, descontado o tempo das interrupções, sem mais erros. Escreveu menos e relatou mais estresse, mais frustração e mais esforço [@mark2008, p. 2-3].

O resultado não absolve a interrupção. Responder e-mail é uma tarefa curta, com fim visível. Procurar um defeito exige manter na cabeça uma cadeia de suspeitas, e o estudo não mediu isso. O que ele derruba é a versão ingênua do argumento. **Separar quem fala de quem conserta não se justifica por alguns minutos ganhos. Justifica-se porque a pessoa sob pressão corta caminho.** Numa investigação, cortar caminho é escrever o palpite como causa.

## Corrigir não devolve a página em branco
Última previsão que falha: "se a hipótese estiver errada, a gente corrige". Nathan Walter e Rebecca Tukachinsky reuniram 32 estudos, com 6.527 pessoas, sobre informação que foi desmentida. A correção funciona, e não apaga tudo. O efeito residual médio é pequeno. Ele cresce em três situações: a informação errada veio de fonte confiável, foi repetida várias vezes ou demorou a ser corrigida. Diminui quando a correção é coerente e vem da **própria fonte** do erro [@walter2019]. Lemos o resumo desta metanálise; o texto dos autores não abriu para nós.

As três situações descrevem bem um comunicado oficial: a fonte é confiável, a frase é repetida por todos os canais, e a correção espera a próxima reunião. A mesma síntese dá o roteiro do conserto. Quem errou corrige, cedo, com uma explicação que ocupe o lugar da anterior.

# rodar
## Quanto falta? Pergunte às paradas passadas
Vera não sabe quando o site volta. Ela pode, porém, abrir um caderno. Suponha que a rodoviária tenha anotado a duração das últimas onze paradas, em minutos. Os números são inventados:

12, 18, 25, 31, 40, 55, 70, 95, 130, 190, 310.

São 9h20, e esta parada já dura 20 minutos. As duas que terminaram antes disso não servem mais de comparação: a de hoje já passou delas. Restam nove. Agora a promessa das 10h pode ser examinada. Voltar às 10h é durar no máximo 60 minutos. Das nove, quatro duraram isso ou menos. **A frase "tudo volta às 10h" teria dado errado em 5 de 9 paradas parecidas.** Nilo não estava mentindo. Ele estava descrevendo o melhor lado de uma moeda.

O programa refaz a conta em três momentos. "Metade em" é a duração total que a metade das paradas restantes não passou. "Falta" desconta o que já foi. A última coluna é o menor total que cobre pelo menos oito em cada dez.

```python rodar
passadas = [12, 18, 25, 31, 40, 55, 70, 95, 130, 190, 310]


def previsao(ja_durou):
    restam = [d for d in passadas if d > ja_durou]
    n = len(restam)
    meio = restam[(n - 1) // 2]
    alto = next(d for k, d in enumerate(restam, 1) if k / n >= 0.8)
    return n, meio, meio - ja_durou, alto


print("parada  casos  metade em  falta  8 em 10 em")
for t in (0, 20, 60):
    n, meio, falta, alto = previsao(t)
    print(f"{t:>4}  {n:>6}  {meio:>8}  {falta:>6}  {alto:>9}")
```

Leia a linha do meio como Vera leria. Das paradas que chegaram a 20 minutos, metade acabou até os 70, isto é, até 10h10. Oito em cada dez acabaram até os 190, ou 12h10. Isso cabe em uma frase: "em paradas parecidas, metade voltou até 10h10; algumas passaram do meio-dia". Não é promessa. É a experiência da casa, com o tamanho da dúvida à mostra.

::: limite Onze casos são poucos
Com onze paradas, trocar uma muda a tabela. E "parecidas" é um julgamento: uma falha do fornecedor e uma obra na rua não são sorteios do mesmo saco. Use a conta para recusar promessas sem base e para dar ordem de grandeza. Não a use para prometer.
:::

## Quanto mais demora, mais ainda deve demorar
Compare a coluna "falta". Aos 20 minutos de parada, a metade das restantes ainda levaria até 50 minutos. Aos 60, até 70. A espera já cumprida **não** encurtou a que falta. Alongou.

A intuição reclama, porque aprendeu com outro tipo de espera. Um bolo que está no forno há 30 minutos está mais perto de sair. Uma busca por defeito que já dura uma hora acaba de provar que o defeito não é dos comuns. Os consertos rápidos já teriam funcionado.

Para dizer isso com precisão, use a **taxa de fim** $h(t)$: a chance, por minuto, de a parada acabar agora, dado que ela chegou até o minuto $t$.

::: teorema Se a taxa de fim diminui, a espera restante cresce
Seja $T > 0$ a duração, com taxa de fim $h$ contínua. Se $h$ não aumenta com o tempo, então, para todo $s > 0$, a chance de a parada durar mais $s$ minutos, $\Pr[T > t + s \mid T > t]$, não diminui quando $t$ cresce.
:::

::: demonstracao
Pela definição da taxa, $\Pr[T > t] = \exp\left(-\int_0^{t} h(x)\,dx\right)$. Dividindo os dois casos,
$$ \Pr[T > t + s \mid T > t] = \exp\left(-\int_0^{s} h(t + x)\,dx\right) $$
Se $t' > t$, então $h(t' + x) \le h(t + x)$ para todo $x$, porque $h$ não aumenta. A integral com $t'$ é menor ou igual, e o sinal negativo inverte a comparação: a probabilidade com $t'$ é maior ou igual.
:::

O teorema é condicional. Falta saber se paradas de sistemas se comportam assim. Štěpán Davidovič, engenheiro do Google, reuniu durações publicadas nas páginas de situação de três empresas de internet, com 798, 350 e 2.186 incidentes, e as comparou com dados internos da própria empresa. Em todas, a maioria acaba depressa e uns poucos se arrastam muito. O desenho lembra uma distribuição lognormal, e ele avisa que não testou se é a melhor descrição [@davidovic2021, p. 5-6]. Em uma lognormal, a taxa de fim sobe no começo e depois cai para sempre. Então a regra da coluna "falta" vale **depois** de um certo ponto, e não no primeiro minuto. A nossa tabela mostra os dois trechos: de 0 para 20 minutos, a metade restante caiu de 55 para 50; de 20 para 60, subiu para 70.

A aula [aula:riscooper] leva o mesmo efeito para a parada de um banco. Para quem escreve, a consequência é direta. Se às 9h20 você disse "deve levar uma hora" e às 10h20 repete "deve levar uma hora", talvez esteja certa nas duas vezes. E o público terá todo o direito de achar que você não sabe o que diz. Por isso a faixa precisa sair acompanhada de uma explicação na primeira vez: "se passar das 10h10, é provável que seja das demoradas".

```svg alt="Duas linhas do tempo. Às 9h20, metade das paradas parecidas acaba em 50 minutos. Às 10h00, metade das que ainda seguem acaba em 70 minutos" legenda="As barras cheias são o tempo já passado. As claras são o que falta até a metade das paradas parecidas acabar. A segunda começou mais tarde e ainda é mais comprida."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="16" y="30" font-size="16" font-weight="700" fill="#e6edf3">às 9h20</text><rect x="16" y="42" width="54" height="34" fill="#6aaeff"/><rect x="70" y="42" width="135" height="34" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="43" y="64" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">20</text><text x="137" y="64" font-size="15" text-anchor="middle" fill="#e6edf3">faltam até 50</text><text x="214" y="64" font-size="15" fill="#a9b7c6">10h10</text><text x="16" y="114" font-size="16" font-weight="700" fill="#e6edf3">às 10h00, se ainda parado</text><rect x="16" y="126" width="162" height="34" fill="#facc15"/><rect x="178" y="126" width="189" height="34" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="97" y="148" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">60</text><text x="272" y="148" font-size="15" text-anchor="middle" fill="#e6edf3">faltam até 70</text><text x="367" y="182" font-size="15" text-anchor="end" fill="#a9b7c6">11h10</text><path d="M16 200H384" stroke="#475569" stroke-width="2"/><text x="200" y="230" font-size="15" text-anchor="middle" fill="#e6edf3">esperar mais não aproximou o fim</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="3.4s" repeatCount="indefinite" path="M16 200H384"/></circle></svg>
```

## Se for preciso dizer uma hora, que hora dizer?
Às vezes a hora é inevitável. O fiscal precisa decidir se segura o ônibus das 11h. Dizer cedo demais tem um custo: a pessoa volta e encontra o site parado. Dizer tarde demais tem outro: ela desistiu de uma compra que já podia fazer. Suponha que cada minuto de atraso em relação ao prometido custe $c_a$ e cada minuto de folga desnecessária custe $c_f$.

::: teorema A hora de menor custo é um quantil
Seja $T$ a duração, com distribuição contínua $F$. A promessa $p$ que minimiza o custo esperado $c_a\,\mathbb{E}[(T-p)^+] + c_f\,\mathbb{E}[(p-T)^+]$ satisfaz
$$ F(p) = \frac{c_a}{c_a + c_f} $$
:::

::: demonstracao
Aumente $p$ em um minuto muito pequeno. Se a parada ainda não acabou, o que tem chance $1 - F(p)$, o atraso encolhe e se economiza $c_a$. Se já acabou, o que tem chance $F(p)$, a folga cresce e se gasta $c_f$. A derivada do custo é, portanto, $c_f F(p) - c_a (1 - F(p))$. Ela começa negativa, porque $F$ começa em zero, e cresce com $p$, porque $F$ não diminui. O mínimo está onde ela se anula: $F(p)(c_a + c_f) = c_a$.
:::

É o mesmo cálculo de quem decide quantos jornais comprar para revender. Se atrasar dói igual a sobrar, diga a metade: 10h10. Se atrasar dói quatro vezes mais, $4/(4+1) = 0{,}8$, e a hora é 12h10. **Uma equipe que promete o tempo mais provável está dizendo, sem perceber, que quebrar a promessa não custa mais do que ser prudente.** Quase nenhum público concorda.

O teorema resolve o número e deixa aberta a forma. Beidi Hu, Celia Gaertig e Berkeley Dietvorst compararam as duas em oito experimentos com 5.323 pessoas, usando aplicativos de entrega e de trânsito. Uma faixa agradou mais do que um ponto, e agradou mais até do que um ponto prudente, colocado no fim da faixa [@hu2025]. Há um limite: segundo a revista da universidade em que dois dos três trabalham, quem viu "de 15 a 75 minutos" não gostou. A faixa larga demais deixa de informar [@walton2025].

Falta escolher o lado da faixa que merece mais palavras. Evgeny Kagan, Kyle Hyndman e Andrew Davis deram a 319 pessoas a chance de descobrir uma parte da distribuição de uma espera: o lado curto, o meio ou o lado longo. O lado longo foi preferido ao meio por 78% e ao lado curto por 68% [@kagan2026, p. 25]. É um trabalho de 2026, ainda sem publicação em revista. Ele combina com o que se ouve em qualquer balcão. A pergunta de quem tem um compromisso é "até que horas isso pode ir?". Responda a essa primeiro.

## De quanto em quanto tempo falar
A rodoviária combinou 30 minutos. Por que não 10, ou 60? Falar custa a atenção de alguém. Calar custa a de todos os que esperam, e custa mais a cada minuto, porque a última notícia envelhece.

Um modelo pequeno mostra a troca. Cada mensagem ocupa $K$ minutos de quem escreve. Há $N$ pessoas esperando. Entre uma notícia e outra, a procura por informação cresce em linha reta com o tempo desde a última: no minuto $x$ depois dela, as $N$ pessoas consomem $c N x$ minutos de atendimento por minuto. Com intervalo $\tau$, o custo médio por minuto é

$$ C(\tau) = \frac{K}{\tau} + \frac{c N \tau}{2} $$

::: teorema O intervalo ótimo cai com a raiz do público
O custo $C(\tau)$ é mínimo em $\tau^* = \sqrt{2K/(cN)}$. Usar $r\,\tau^*$ em vez de $\tau^*$ multiplica o custo por $(r + 1/r)/2$.
:::

::: demonstracao
Para números positivos, a soma $K/\tau + cN\tau/2$ tem produto constante, $KcN/2$. Uma soma de dois positivos com produto fixo é mínima quando eles são iguais: $K/\tau = cN\tau/2$, o que dá $\tau^*$. Nesse ponto cada parcela vale $C(\tau^*)/2$. Com $\tau = r\tau^*$, a primeira fica dividida por $r$ e a segunda, multiplicada por $r$. A soma é $C(\tau^*)\,(1/r + r)/2$.
:::

Com seis minutos por mensagem, 40 pessoas esperando e $c = 1/3000$, valores inventados, o ótimo sai em 30 minutos. Duas leituras interessam mais do que o número.

**A curva é rasa perto do fundo.** Falar a cada 20 ou a cada 45 minutos custa 8% a mais do que a cada 30. Discutir se devem ser 25 ou 35 é perda de tempo. Falar a cada 90 custa 67% a mais. O erro caro é o do silêncio longo.

**O público entra pela raiz.** Com quatro vezes mais gente esperando, o intervalo ótimo cai à metade, 15 minutos, e não a um quarto. Quem combina a cadência em dia calmo pode combinar duas: a comum e a de feriado.

O modelo supõe que toda mensagem diga alguma coisa. Se ela não disser, $K$ continua sendo pago e o relógio da dúvida não volta a zero. Um caso real disso aparece adiante.

## O que se mediu na plataforma do ônibus
A tradição da espera tem um bom estudo de campo sobre avisar. Kari Watkins, em tese de doutorado na Universidade de Washington, pôs duplas de pesquisadores em 14 pontos de ônibus de Seattle. Um observava e marcava a hora em que cada pessoa chegava; o outro perguntava há quanto tempo ela achava que esperava. Foram 655 entrevistas aproveitáveis. Quem não consultava a previsão em tempo real achava que tinha esperado mais do que esperou. Quem consultava, não. A espera típica declarada era de 7,5 minutos contra 9,9 [@watkins2011, p. 3, 49-50].

Uma parte do ganho nem é psicológica: quem sabe a hora do ônibus sai de casa mais tarde e espera menos de verdade. Também é preciso desconfiar da comparação. Ninguém sorteou quem usava o aplicativo, e quem usa aplicativo de ônibus pode ser diferente em muitas outras coisas.

Michael Hui e David Tse acharam, em laboratório, que o efeito da informação depende do tamanho da espera. Em esperas curtas, avisar não fez diferença. Em esperas médias, dizer a duração ajudou mais do que dizer a posição na fila. Em esperas longas, a ordem se inverteu [@hui1996]. Conhecemos este estudo pelo resumo. Se o padrão valer fora do laboratório, há uma tradução possível: quando a parada fica longa, mostrar **em que passo** a equipe está pode ajudar mais do que repetir uma hora que já mudou três vezes.

::: experimento Monte a sua tabela de paradas em uma tarde
(1) Liste as últimas vinte interrupções que o público sentiu, com início e fim. (2) Ordene as durações. (3) Para 20, 60 e 120 minutos já passados, conte quantas seguiam e em quanto tempo a metade delas acabou. (4) Pergunte a três pessoas da equipe técnica, sem mostrar a tabela, quanto acham que dura uma parada que já passou de uma hora. (5) Compare. Se as respostas ficarem abaixo da tabela, você já sabe de onde virá a próxima promessa quebrada. A conta exige só papel. Não use o resultado para avaliar quem respondeu.
:::

# linhas
## A folha de Vera, com as colunas que faltavam
A folha da previsão tinha a frase e o nome de quem conferiu. Para durar mais de uma hora, ela precisa de mais duas colunas: **quando** foi conferido e **o que faria a frase cair**. A primeira existe porque fato envelhece. A segunda, porque obriga a pensar no teste antes de se apaixonar pela explicação.

| Frase | Tipo | Conferido por | Às | O que a derrubaria | Sai para fora? |
|---|---|---|---|---|---|
| O site não vende | Fato | Vera, tentou comprar | 9h15 | Uma compra que passe | Sim |
| O guichê vende | Fato | Vera, foi até lá | 9h16 | Fila parada | Sim |
| Passagens compradas valem | Fato | Fiscal do embarque | 9h17 | Um passageiro barrado | Sim |
| É o banco de dados | Hipótese | Ninguém | | Consulta direta ao banco | Não |
| Volta até 10h10 em metade dos casos | Previsão | Caderno de paradas | 9h18 | O relógio | Em faixa, se perguntarem |
| Notícia às 9h50 | Compromisso | Vera | 9h20 | Vera esquecer | Sim |

A linha que mais protege é a segunda. "O guichê vende" era verdade às 9h16. Se a mensagem mandar quarenta pessoas para lá, às 9h35 pode deixar de ser. Um fato que a própria mensagem altera precisa ser conferido de novo antes da mensagem seguinte.

## O caminho de uma hipótese até o público
A primeira passada diz que a hipótese continua "na lista de alguém, sem sumir e sem ir ao público". Isso é uma máquina de estados pequena, e vale desenhá-la, porque as crises falham nas setas e não nas caixas.

```svg alt="Hipótese aberta leva a em teste. De lá, uma seta vai para confirmada e outra para derrubada. Confirmada só vai ao público se muda o que a pessoa faz; derrubada fica anotada com a hora" legenda="Leia de cima para baixo. A pergunta da direita decide se uma causa confirmada interessa ao público. A hipótese derrubada não some: ela evita que alguém a repita."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><rect x="120" y="12" width="160" height="42" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="200" y="38" font-size="15" text-anchor="middle" fill="#e6edf3">hipótese aberta</text><path d="M200 54V84" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 94l-6 -12h12z" fill="#94a3b8"/><text x="212" y="78" font-size="15" fill="#a9b7c6">dono e teste</text><rect x="120" y="96" width="160" height="42" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">em teste</text><path d="M160 138L92 178" stroke="#fb8b8b" stroke-width="2.5"/><path d="M82 184l7 -11l6 10z" fill="#fb8b8b"/><path d="M240 138L308 178" stroke="#34d399" stroke-width="2.5"/><path d="M318 184l-13 -1l6 -10z" fill="#34d399"/><rect x="10" y="188" width="150" height="42" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="85" y="214" font-size="15" text-anchor="middle" fill="#e6edf3">derrubada, 9h40</text><rect x="240" y="188" width="150" height="42" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="315" y="214" font-size="15" text-anchor="middle" fill="#e6edf3">confirmada</text><path d="M315 230V262" stroke="#facc15" stroke-width="2.5"/><path d="M315 272l-6 -12h12z" fill="#facc15"/><rect x="190" y="274" width="200" height="38" rx="10" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="290" y="298" font-size="15" text-anchor="middle" fill="#e6edf3">muda o que se faz?</text><text x="85" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">fica na folha,</text><text x="85" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">com a hora</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M200 54V96V138L318 184"/></circle></svg>
```

A seta mais esquecida é a da esquerda. Às 9h40, o palpite do banco de dados caiu. Se ninguém registrar, às 11h alguém do turno seguinte o recupera, com a mesma convicção.

De onde vem tanta convicção? "Já foi isso duas vezes", disse Nilo. É assim que a experiência trabalha. Alexandre Cerqueira entrevistou 20 oficiais do Corpo de Bombeiros do Espírito Santo, para uma tese de doutorado sobre intuição em desastres naturais. Eles contam que decidem com informação incompleta, dispersa e nem sempre verdadeira, e que quem viveu mais casos lê melhor a cena. Contam também o risco: usar a intuição sem experiência suficiente, em situação de informação desencontrada, pode criar perigo [@cerqueira2020, p. 85, 117-118]. A tese ainda registra a queda oposta, apoiada em outros autores: carregar para o caso novo uma suposição do caso antigo, apesar de sinais contrários [@cerqueira2020, p. 71].

A pergunta de Vera, "você viu ou acha?", não desrespeita a experiência de Nilo. Ela pede que a experiência diga o próprio nome. O palpite dele serve muito para escolher **por onde começar a procurar**. Serve pouco para dizer a quarenta pessoas o que aconteceu.

## Sete linhas e a função de cada uma
A mensagem das 9h20 tem cinco frases curtas. Abaixo está uma versão para quando a parada é maior, com o motivo de cada linha. O texto é fictício.

| Linha | Exemplo | Por que está aí |
|---|---|---|
| 1. Hora | "Atualizado às 9h20" | Sem ela, ninguém sabe se o que lê ainda vale |
| 2. O que se sente | "Não é possível comprar pelo site ou pelo aplicativo desde as 9h" | Usa a palavra do público, e não a da equipe |
| 3. O que funciona | "O guichê vende normalmente" | Muda a escolha de quem lê |
| 4. O que fazer | "Quem viaja até o meio-dia deve vir ao guichê" | Tira de cada pessoa a tarefa de deduzir |
| 5. O que está garantido | "Passagens já compradas valem" | Responde antes à pergunta que encheria o telefone |
| 6. O que não se sabe | "Ainda não sabemos a causa. Em paradas parecidas, metade voltou até 10h10; algumas passaram do meio-dia" | Dá tamanho à dúvida |
| 7. Próxima notícia | "Às 9h50, aqui mesmo" | É o compromisso, com hora e lugar |

O pedido de desculpas não aparece na lista de propósito. Se houver espaço, uma frase curta de reconhecimento cabe logo depois da linha 2: "sabemos que há gente com viagem marcada para agora". O que se evita é gastar a primeira linha com o sentimento da empresa. O manual do CDC põe a empatia entre os seus seis princípios, ao lado de dar às pessoas algo útil para fazer, e diz que agir devolve alguma sensação de controle [@cerc2018, p. 3].

Quanto escrever? Michele Wood e colegas compararam alertas curtos e longos para celular, em um estudo sobre perigos iminentes. Os mais longos reduziram a vontade de sair procurando confirmação antes de agir [@wood2017]. Conhecemos o estudo pelo resumo. A mensagem precisa ser completa o bastante para que a pessoa não precise de uma segunda fonte. Brevidade que manda todo mundo ao telefone não economizou nada.

## O que três reguladores decidiram escrever em norma
Em alguns setores a cadência e o conteúdo deixaram de ser cortesia. Comparar as regras ensina, porque cada uma responde a uma falha diferente. Lemos as três em 28 de dezembro de 2026.

**Aviação no Brasil.** A Resolução nº 400 da Anac trata do dever de informar o passageiro sobre atraso e cancelamento. O artigo 20 ganhou redação nova em 23 de setembro de 2026. A empresa deve avisar assim que souber e manter a informação atualizada enquanto durar o problema. O aviso traz, no mínimo, a situação e a previsão de partida **quando conhecida**, as alternativas e como obter assistência. Pelos canais digitais, deve mostrar a data e a hora da última atualização. O motivo é devido por escrito a quem o pedir [@anac400, art. 20]. Repare na ordem: a alternativa vem no pacote mínimo, e a causa vem a pedido.

**Energia elétrica no Brasil.** A Resolução Normativa nº 1.137, de 2025, obrigou as distribuidoras a avisar quem ficou sem luz. A agência explica o gatilho: ou quando se conhecem a causa, a área e o tempo previsto, ou, se isso não acontecer, **uma hora** depois de reconhecida a interrupção. O aviso vai a todos os atingidos, tenham reclamado ou não, por mensagem de texto e por aplicativo [@aneel2026, itens 5.1 a 5.3]. A segunda metade do gatilho é a primeira hora transformada em regra. Ignorar a causa deixou de ser motivo para calar.

**Telecomunicações na Austrália.** Em 8 de novembro de 2023, uma grande operadora parou, com efeito sobre emergências, serviços públicos e empresas. O governo concluiu que os incentivos de mercado, entre eles o de manter boa relação com os clientes, não tinham sido suficientes para que as empresas informassem durante as falhas [@acma2024, p. 1, 18]. A norma que nasceu daí vale para falhas grandes: em regra, 100 mil serviços ou mais, por mais de 60 minutos. Exige a área atingida, a previsão de conserto e a previsão da **próxima atualização**. Mudança relevante se avisa assim que possível. Sem mudança, há um mínimo: a cada seis horas no primeiro dia e uma vez por dia depois. E o texto da atualização sem novidade está previsto: uma declaração de que nada relevante mudou [@norma2024, seções 5, 13, 14].

| Regra | O que dispara | Se a causa for desconhecida | O que fazer sem novidade |
|---|---|---|---|
| Anac, art. 20 | Conhecer a ocorrência | Informar mesmo assim | Manter atualizado, com data e hora |
| Aneel, item 105 | Causa conhecida, ou uma hora | Uma hora é o limite | A explicação lida não define |
| Austrália, seção 14 | Falha grande | Informar mesmo assim | Dizer que nada mudou, a cada 6 horas |

O piso australiano de seis horas seria ridículo na rodoviária, e isso é uma lição sobre normas: elas fixam o mínimo tolerável, para o pior caso, em um setor. Copiar o mínimo da norma como meta é um erro comum. E nada nesta seção é parecer jurídico. Prazos para autoridades, dados pessoais e contratos pedem quem responde por isso na sua organização, desde o primeiro minuto.

## Quanto vale avisar? Um governo tentou pôr na conta
A norma australiana veio com uma análise de custo e benefício, e ela mostra até onde os números chegam. A agência estimou o benefício anual multiplicando quatro coisas: pessoas atingidas, minutos poupados por pessoa bem informada, valor do minuto e falhas grandes por ano. O valor da hora foi metade do salário mediano, 26,61 dólares australianos [@acma2024, p. 43-44].

| Entrada | Cenário baixo | Cenário alto |
|---|---|---|
| Pessoas atingidas | 2,1 milhões | 20,4 milhões |
| Tempo poupado por pessoa | 6 minutos | 20 minutos |
| Falhas grandes por ano | 0,5 | 0,3 |
| Benefício por ano, em dólares australianos | 2,8 milhões | 54,3 milhões |

O maior valor é 19 vezes o menor. Para a norma se pagar em dez anos, o benefício precisaria passar de cerca de 18 milhões por ano [@acma2024, p. 45]. Se todos os valores da faixa fossem igualmente prováveis, a chance disso seria de 71%; a última conta é nossa, com os números deles.

O documento é franco sobre a peça mais frágil: os minutos poupados variam muito e não são fáceis de estimar, e por isso foram escolhidos valores que a agência considera conservadores. É o coração da questão, e **ninguém o mediu**. Mesmo assim a conta serve. Ela mostra que o benefício não está na reputação da operadora, e sim no tempo de quem esperava, e que esse tempo cresce com o número de pessoas, enquanto o custo de escrever a mensagem quase não cresce. Refaça-a na sua escala: quarenta pessoas que poupam dez minutos cada uma são quase sete horas de vida, compradas com seis minutos de Vera.

## A notícia sem novidade tem três trabalhos
A terceira pergunta da primeira passada mandava enviar a mensagem mesmo sem notícia nova. O que escrever nela? Compare duas versões para as 10h20.

- "Seguimos trabalhando para resolver. Pedimos desculpas pelo transtorno."
- "10h20. O site continua sem vender. Descartamos o banco de dados e a rede; estamos testando o serviço que confirma pagamentos. O guichê está com 25 minutos de fila. Próxima notícia: 10h50."

A segunda também não traz solução. Ela faz três coisas. **Renova os fatos**, com hora nova: o guichê ainda vende, e agora se sabe a fila. **Mostra movimento**, dizendo o que foi eliminado, o que ajuda na espera longa. E **renova o compromisso**. Se nenhuma das três for possível, talvez ninguém esteja investigando, e essa é a notícia que falta.

Dizer o que foi descartado parece contrariar a regra de não publicar hipóteses. A diferença está no estado: "não é a rede" é um fato conferido. Cuidado só com falha de segurança, em que contar o que você já descartou pode ajudar quem está do outro lado.

## Como retirar uma frase errada
Suponha que o palpite tenha saído às 9h05, por engano, e caído às 9h40. A pesquisa sobre desmentidos sugere um roteiro. A montagem é da aula.

1. **Na hora, no mesmo lugar e com o mesmo alcance.** Quem leu a frase errada precisa cruzar com a certa.
2. **Pela mesma voz.** A correção que vem da própria fonte funciona melhor [@walter2019].
3. **O certo primeiro.** "A falha está na confirmação de pagamentos. Às 9h05 dissemos que era o banco de dados; estava errado."
4. **Sem deixar buraco.** Se a causa verdadeira ainda é desconhecida, diga o que ocupa o lugar dela: "o banco de dados foi examinado e está bem; seguimos procurando".
5. **Com a consequência.** "Quem adiou a viagem por causa daquela mensagem pode remarcar sem custo."

Apagar a mensagem antiga em silêncio é a pior saída. Quem a viu guarda a versão errada, e quem percebe que sumiu passa a desconfiar das outras.

# quebre
## Trinta e oito minutos para dizer "foi engano"
Sábado, 13 de janeiro de 2018, Havaí. Às 8h07, celulares, rádios e televisões avisaram que um míssil balístico vinha em direção ao estado e que aquilo não era um exercício. Era. O relatório da agência federal de comunicações dos Estados Unidos, a FCC, reconstruiu o que veio depois, minuto a minuto [@fcc2018, p. 11-14].

| Hora | O que aconteceu | Quem já sabia |
|---|---|---|
| 8h07 | O alerta falso sai | Ninguém fora da sala |
| 8h09 | O governador é avisado de que era falso | A chefia do estado |
| 8h12 | A agência cancela novas retransmissões, sem avisar o público | A agência |
| 8h13 a 8h26 | As linhas telefônicas congestionam; condados, rádios e tevês são avisados | Parte da imprensa |
| 8h20 | Primeira mensagem em rede social: não há míssil | Quem seguia a conta |
| 8h27 | A equipe se reúne para decidir como corrigir pelo canal oficial | |
| 8h45 | A correção chega aos celulares | Todos |

A verdade estava na mão da agência em dois minutos. Levou 13 para aparecer na internet e 38 para chegar pelo mesmo caminho que o erro. Não faltou tecnologia: segundo as operadoras, as mensagens saíram em segundos quando foram enviadas [@fcc2018, p. 19]. Faltou o que o relatório descreve em uma linha: a agência nunca tinha imaginado emitir um alerta falso e não tinha procedimento para corrigir um. A lista de passos do exercício não incluía avisar a pessoa responsável pela informação ao público [@fcc2018, p. 18].

O que se passou do outro lado também foi estudado. Pesquisadores do CDC leram 14.530 mensagens públicas daquela manhã, em dois períodos de 38 minutos, antes e depois da correção. Antes, muita gente tentava **confirmar** o alerta. Depois surgiram temas novos: não saber o que fazer, desconfiar da autoridade e reclamar da **demora em corrigir** [@murthy2019]. Outro grupo mediu, em 1,2 milhão de mensagens de 14.830 pessoas, que a ansiedade expressa subiu 3,4% a cada 15 minutos enquanto o alerta não era desmentido, e seguiu alta por pelo menos uma semana [@jones2020, resumo].

O caso não é sobre quem apertou o botão. O próprio relatório lista a tela, o roteiro do exercício, a falta de supervisão e a confirmação que uma pessoa sozinha podia dar. Isso é assunto da próxima aula. Para a primeira hora, ficam três perguntas que cabem em uma folha: **se nós mesmos errarmos o aviso, por onde sai a correção, quem pode mandá-la sem reunião, e o texto já está escrito?**

## A fonte de fora soube antes
Segunda-feira, 28 de agosto de 2023, feriado no Reino Unido. Às 8h32, um plano de voo com uma combinação rara de pontos derrubou o sistema que processa planos de voo e, vinte segundos depois, o seu reserva. O controle aéreo passou à digitação manual e, mais tarde, limitou o tráfego. Mais de 700 mil passageiros foram afetados. Um painel independente, nomeado pelo regulador, examinou a comunicação como tema próprio [@caa2024, p. 4, 8-10].

O anexo com a cronologia permite pôr os relógios lado a lado [@caa2024, p. 59-61]:

- 8h32, o sistema para.
- 9h23, um gestor avisa as salas de controle para se prepararem.
- 9h28, sai uma mensagem ao grupo interno de incidentes.
- 10h43, o controle aéreo comunica a autoridade europeia de tráfego.
- 10h45, aeroportos regionais descobrem o problema **pelo noticiário**.
- 11h02, a assessoria de imprensa é acionada.
- 11h47, primeira chamada conjunta com companhias e aeroportos.

São três horas e quinze entre o fato e a primeira conversa. O painel ouviu críticas consistentes em quatro pontos: a demora do primeiro aviso, a falta de atualizações regulares, o canal inadequado e o encerramento cedo demais. E tirou uma conclusão que a ideia de "notícia vale pelo que se faz com ela" prevê: sem informação, companhias e aeroportos decidiram pior, e o impacto sobre passageiros foi maior do que precisava [@caa2024, p. 19].

A defesa também merece ser ouvida. O controle aéreo argumentou que avisos preventivos poderiam causar mais confusão do que evitariam. As companhias responderam que preferiam o aviso mesmo que o problema se resolvesse sem consequência. O painel ficou com elas e recomendou aviso mais cedo e atualizações frequentes, de preferência **em horários combinados antes** [@caa2024, p. 20]. É a regra da rodoviária, escrita por uma comissão que teve cerca de sete meses para pensar.

A mesma cronologia mostra um defeito mais discreto. Leia o que cada um ouviu no fim da manhã e no começo da tarde [@caa2024, p. 61-64]:

| Hora | Quem ouviu | O que ouviu ou publicou |
|---|---|---|
| 11h40 | Um aeroporto | A falha foi identificada |
| 12h12 | Uma companhia publica | Não há indicação de solução |
| 13h26 | Interno | Planos de teste processados com sucesso |
| 13h45 | Uma companhia | O problema não foi resolvido |
| 14h02 | Outra companhia | Uma solução pode ter sido encontrada |
| 14h11 | Uma companhia publica | Não há solução no momento |
| 14h15 | Um aeroporto | A falha foi achada e resolvida |

Em quatro minutos, "não há solução" e "está resolvida" circularam juntas. É possível que cada frase fosse verdadeira para quem a disse. "Identificada" às 11h40 convive mal com o fato de que o especialista do sistema só foi chamado às 11h53 e o fabricante às 12h39 [@caa2024, p. 61-62]. O relatório não comenta essa contradição; a leitura é desta aula. O remédio conhecido são palavras de estado com definição combinada: *em investigação*, *causa confirmada*, *conserto em teste*, *serviço voltou*, *consequências encerradas*. Cinco palavras, e uma pessoa só autorizada a trocar de uma para outra.

## Cumprir o horário e não dizer nada
Aqui a pesquisa cobra uma conta desta própria aula. O regulador britânico encomendou entrevistas com 42 passageiros daquele dia. Um deles ficou cinco horas sentado dentro do avião. Recebia notícia **a cada 30 minutos**. A notícia era que se aguardavam mais informações [@transportfocus2024, p. 20].

A cadência foi perfeita e quase inútil. No fim das cinco horas, a tripulação tinha estourado o limite de trabalho, e o voo não saiu. Outra pessoa, em outro aeroporto, resumiu o que faltou: se soubesse, não teria feito o check-in ainda e teria ficado do lado de fora [@transportfocus2024, p. 12]. Ela não pedia a causa. Pedia o dado que mudava a sua escolha.

O compromisso com a hora é condição necessária, e não suficiente. Um comunicado sem nenhuma frase nova, sem descarte e sem alternativa, repetido três vezes, ensina o público a não ler o quarto. Se a terceira atualização seguida não trouxer nada, a pergunta deixa de ser "o que escrevo?" e passa a ser "quem precisa decidir alguma coisa por estas pessoas?".

::: limite O que 42 entrevistas permitem dizer
A pesquisa é qualitativa, feita cerca de cinco meses depois, com gente escolhida por ter tido voo atrasado ou cancelado. Ela mostra **como** a falta de informação prejudica. Não diz com que frequência. O painel tentou fazer uma pesquisa com amostra grande e não conseguiu: as companhias não quiseram colaborar com os contatos [@caa2024, p. 7].
:::

## O canal caiu junto
Em 5 de abril de 2022, um roteiro de manutenção da Atlassian apagou os sites de 775 clientes, que levaram até 14 dias para voltar. A empresa publicou o próprio relato [@atlassian2022]. A causa era conhecida em poucas horas. Por esse critério, foi uma crise bem comportada.

A comunicação falhou por um motivo que nenhum modelo de mensagem resolve. Junto com os sites, foram apagados os **contatos** dos administradores. E o formulário de suporte exigia o endereço de um site que já não existia. Os clientes mais atingidos eram os que não podiam ser avisados nem conseguiam reclamar. A primeira atualização na página de situação saiu às 9h03, uma hora e vinte e cinco depois do início. A primeira mensagem ampla ao público, 41 horas depois da falha.

O relato responde à pergunta "por que não falamos em público antes?" sem rodeio: a empresa deu prioridade ao contato direto e admite que deveria ter falado amplamente muito mais cedo. Sobre a previsão, diz que, em vez de esperar o quadro completo, deveria ter sido transparente sobre o que sabia e o que não sabia, e que mesmo uma estimativa aproximada teria ajudado os clientes a se organizar [@atlassian2022]. Quem conta é a parte interessada, depois do fato. Ainda assim, é raro uma empresa escrever isso contra si mesma.

Teste o seu caso com uma pergunta: **a lista de contatos, a página de avisos e o login de quem escreve dependem do sistema que pode cair?**

## A coincidência que virou explicação
Em 18 de novembro de 2025, parte da rede da Cloudflare começou a devolver erros. O sistema caía e voltava em ciclos de minutos, o que não parecia falha interna. No mesmo momento, a página de situação da empresa, hospedada fora da rede dela, também saiu do ar. A equipe suspeitou de um ataque enorme. A queda da página era coincidência. A causa era um arquivo de configuração que tinha dobrado de tamanho depois de uma mudança em um banco de dados [@cloudflare2025].

Pense em Nilo com aqueles dados. Dois sinais independentes, a mesma hora, um histórico recente de ataques. A hipótese era **boa**, e estava errada. A empresa a contou no relato do mesmo dia, já como hipótese derrubada, com a afirmação clara de que não houve ataque. Se ela tivesse saído às 11h40 como causa, clientes poderiam ter acionado planos de defesa contra um inimigo que não existia. O relato não diz se isso chegou a ser cogitado; o exercício é da aula.

A lição não é desconfiar de hipóteses ruins. É que nenhuma quantidade de plausibilidade transforma a segunda linha da folha na primeira.

## Calar também comunica
Quem espera a causa imagina estar em silêncio neutro. Donald Ferrin, Peter Kim e colegas testaram a reticência, isto é, responder pedindo que se aguarde sem admitir nem negar, contra o pedido de desculpas e a negação, depois de uma quebra de confiança. Em dois experimentos, com participantes de dois países, ela saiu perdendo. Diante de uma acusação de desonestidade, não afasta a culpa. Diante de uma falha de competência, não sinaliza que algo vai mudar. Junta o ponto fraco das outras duas [@ferrin2007, resumo]. São situações entre pessoas e acusações de falta, e não paradas de serviço.

Note a diferença entre reticência e dúvida honesta. "Não vamos comentar" retém algo que se sabe. "Ainda não sabemos, e às 9h50 dizemos o que soubermos" não retém nada.

O silêncio também tem memória longa. Clésio Teixeira e Sónia Sebastião aplicaram um questionário a 1.741 moradores de regiões atingidas pelos rompimentos de barragens de Mariana e de Brumadinho. A maioria se informava pela televisão. Os canais das empresas quase não eram usados, e as pessoas diziam não confiar na informação delas [@teixeira2023, p. 374-379]. O estudo é um retrato, anos depois, e a responsabilidade pelas mortes pesa mais do que qualquer comunicado. O que se pode tirar é modesto. **O canal em que ninguém confia não passa a ser lido na hora da crise.** A primeira hora começa nos meses calmos.

Uma dissertação do Instituto de Pesquisas Energéticas e Nucleares, em São Paulo, chega ao mesmo ponto por entrevistas com jornalistas e com profissionais de comunicação, dois deles com atuação em Brumadinho. Recomenda comitê permanente, simulação e porta-voz definido **antes** [@santos2020, resumo, p. 117-118].

## A polidez pode esvaziar a frase
Há um jeito de não dizer que passa por educação. Anely Ribeiro, em tese de doutorado na Universidade Federal do Paraná, examinou com a teoria linguística da polidez as falas de organizações e autoridades na imprensa depois de um acidente aéreo de 2007 em São Paulo. No primeiro dia, um comunicado dizia que "neste momento" não era possível determinar a extensão dos danos. Ela classifica a fala como vaga e impessoal e a interpreta como sinal de falta de informação e de preparo. Também registra, no mesmo comunicado, um telefone para as famílias e a promessa de avisar qualquer dado relevante [@ribeiro2010, p. 180-190].

É análise de discurso: mostra o que as frases fazem, e não mede o que o público sentiu. Ela deixa um critério útil para revisar um rascunho. **A frase vaga e a frase honesta sobre a dúvida usam as mesmas palavras. O que as separa é haver, na linha seguinte, um telefone, uma hora ou uma ação.**

## Quem a cadência não alcança
No caso do controle aéreo, os aeroportos e as companhias **menores** receberam a informação depois dos grandes [@caa2024, p. 19]. Entre os passageiros, quem não tinha recebido aviso direto soube por parentes ou pelas redes [@transportfocus2024, p. 30]. A desigualdade não precisa de má vontade. Ela segue a lista de contatos.

Três perguntas para fazer em dia calmo. Quem usa o serviço e não está em nenhuma lista? A mensagem faz sentido lida em voz alta por um leitor de tela, ou a informação está em uma imagem? Quem trabalha na ponta, no guichê e na portaria, recebe a notícia **antes** do público, ou vai descobri-la pela boca de quem está com raiva?

A última é a mais esquecida e a mais injusta. Naquele dia, passageiros contaram que funcionários davam informação errada ou contraditória [@transportfocus2024, p. 28]. É provável que eles também não soubessem.

## Quando este método não serve
- **Há perigo para alguém.** Avise na hora, com a instrução de proteção, mesmo com informação incompleta. A cadência vem depois.
- **O público é uma pessoa.** Telefone. Um comunicado para quem está sozinho em um elevador é uma ofensa.
- **Falar aumenta o dano.** Em uma invasão em curso, o que sai para fora é decidido com segurança e jurídico. Diga que há uma restrição, em vez de fingir que não há crise. A aula [aula:crisecyber] cuida disso.
- **A parada é menor do que a mensagem.** Uma falha de três minutos às três da manhã não precisa de sete linhas. Combine o limiar antes.
- **Ninguém está consertando.** Atualizações regulares sobre um problema sem dono são teatro. Primeiro arrume o dono.

# agora
## Exercícios, da folha à banca
::: exercicio 1. Que tipo de frase é esta?
Uma clínica ficou sem agenda eletrônica. Classifique como fato, hipótese, previsão ou compromisso, e diga o que sai para o público: (a) "A agenda não abre desde as 7h40, conferi em duas salas"; (b) "Deve ser a atualização de ontem"; (c) "Antes do almoço volta"; (d) "Quem tem consulta hoje será atendido, a coordenação confirmou"; (e) "Ligamos para cada paciente de amanhã até as 18h"; (f) "O sistema de exames está normal", dito por quem não abriu o sistema.
:::

::: solucao
(a) Fato, sai com a hora. (b) Hipótese, fica com a equipe. (c) Previsão sem base; só sairia como faixa, com as paradas anteriores ao lado. (d) Um fato sobre uma decisão já tomada, com quem confirmou; é a linha mais útil para quem está na sala de espera. (e) Compromisso, desde que alguém tenha contado os pacientes e as pessoas disponíveis para ligar. Compromisso sem conta é previsão disfarçada. (f) **Hipótese**, apesar do tom. O verbo está no presente, e ninguém olhou. É o item que mais engana, porque a frase negativa ("não há problema em X") raramente é tratada como algo a conferir.
:::

::: exercicio 2. O caderno da oficina
Uma oficina de bicicletas anotou as últimas dez falhas da máquina de cartão, em minutos: 5, 8, 10, 15, 20, 30, 45, 60, 120, 240. A máquina parou há 15 minutos. (a) Qual a chance, pelo caderno, de voltar nos próximos 15? (b) Qual a hora que cobre a metade dos casos restantes? (c) A dona perde muito mais quando promete cedo demais: três vezes mais que quando promete tarde. Que total de minutos ela deve dizer?
:::

::: solucao
Só contam as falhas que passaram de 15 minutos: 20, 30, 45, 60, 120, 240. São seis. (a) Voltar em mais 15 é durar até 30: duas em seis, 33%. (b) Metade são três: até 45 minutos no total, ou 30 a mais. (c) $3/(3+1) = 0{,}75$. O menor total que cobre pelo menos 75% é 120 minutos, que cobre cinco de seis (83%); 60 cobre quatro de seis (67%) e fica abaixo. Resposta: "em até duas horas desde a parada". Com seis casos, a diferença entre 60 e 120 é uma falha só. A dona faria bem em dizer "costuma levar menos de uma hora; já levou quatro" e aceitar dinheiro ou Pix enquanto isso.
:::

::: exercicio 3. Quem paga a cadência?
No modelo do texto, uma equipe tem $K = 8$ minutos por mensagem, $N = 100$ pessoas esperando e $c = 1/4000$. Ache o intervalo ótimo. A diretora quer uma mensagem a cada 10 minutos "para mostrar empenho". Quanto isso custa a mais? E o que o modelo deixa de fora que poderia dar razão a ela?
:::

::: solucao
$\tau^* = \sqrt{2 \times 8 \times 4000 / 100} = \sqrt{640} \approx 25{,}3$ minutos. Com 10 minutos, $r = 10/25{,}3 \approx 0{,}395$, e o fator é $(0{,}395 + 1/0{,}395)/2 \approx 1{,}46$: 46% a mais.

O modelo supõe que o serviço de informar é o único benefício. Ela teria razão se os primeiros minutos fossem diferentes: no começo, os fatos mudam depressa e cada mensagem substitui uma informação velha. Também teria se houvesse perigo. Não teria se o motivo for só parecer ocupada. Uma boa resposta propõe intervalos curtos na primeira meia hora e o intervalo combinado depois.
:::

::: exercicio 4. Quando a causa entra
Use o teorema da informação que não muda a escolha. Uma padaria descobre às 6h que o pão da madrugada saiu com gosto estranho. As causas possíveis são sal em excesso, farinha velha ou resíduo de produto de limpeza. Ela já vendeu 80 pães. A causa deve entrar no aviso aos clientes antes de ser confirmada?
:::

::: solucao
Sim, a possibilidade grave deve entrar. As ações do cliente são comer, jogar fora ou procurar atendimento. Com sal ou farinha velha, jogar fora resolve. Com produto de limpeza, quem já comeu e passou mal precisa procurar um serviço de saúde e **dizer o que comeu**. A melhor ação muda com a causa, então a hipótese do teorema falha e a informação tem valor.

O aviso: "Não coma o pão comprado hoje entre 5h e 6h. Ainda não sabemos a causa, e não descartamos contato com produto de limpeza. Se você comeu e sente algo diferente, procure atendimento e leve o pão. Próxima notícia às 7h." A dúvida está dita, e a instrução é a mais segura para todas as causas. Quem confirma e o que comunicar à vigilância sanitária é assunto para quem responde por isso.
:::

::: exercicio 5. Demonstre que a memória do relógio não existe em um caso
Suponha que a taxa de fim seja constante, $h(t) = \lambda$. Mostre que o tempo já passado não muda a previsão do que falta. Depois diga por que essa é a suposição escondida em quem repete "deve levar mais uma hora" a manhã inteira.
:::

::: solucao
Com $h$ constante, $\Pr[T > t] = e^{-\lambda t}$. Então
$$ \Pr[T > t + s \mid T > t] = \frac{e^{-\lambda (t+s)}}{e^{-\lambda t}} = e^{-\lambda s} $$
O lado direito não contém $t$. O que falta tem sempre a mesma distribuição, com média $1/\lambda$. Quem diz "mais uma hora" às 9h, às 10h e às 11h age como se a parada fosse assim, sem memória. Pode ser verdade em um processo em que tudo depende de um evento externo que chega ao acaso. Nas paradas examinadas por Davidovič, o formato sugere outra coisa: depois de certo ponto, a taxa cai, e o que falta cresce. A repetição honesta seria "mais uma hora e meia".
:::

::: exercicio 6. Reescreva o comunicado
Às 14h, uma universidade publicou: "Informamos que, devido a uma instabilidade momentânea em nossos servidores, alguns usuários podem estar enfrentando dificuldades. Nossa equipe já está trabalhando e o serviço será normalizado em breve. Agradecemos a compreensão." O prazo de matrícula termina às 18h. Ninguém consegue entrar desde as 13h10. A secretaria decidiu, às 13h50, prorrogar até o meio-dia seguinte. Ache cinco defeitos e reescreva.
:::

::: solucao
(1) Não há hora. (2) "Instabilidade momentânea" é uma hipótese e uma previsão em duas palavras. (3) "Alguns usuários podem" contradiz o fato conferido: ninguém entra. (4) "Em breve" não é compromisso. (5) A única informação que muda a vida de quem lê, a prorrogação, ficou de fora.

"**14h. O prazo de matrícula foi prorrogado até amanhã, ao meio-dia.** O portal está fora do ar para todos desde as 13h10. Quem não terminou não perde a vaga e não precisa vir à secretaria. Ainda não sabemos a causa. Próxima notícia: 14h45, nesta página e na portaria dos três prédios." O aviso começa pela decisão, porque é ela que tira a pessoa da frente da tela.
:::

## Um caso de qualificação: a água da cidade
::: exercicio 7. Trinta minutos, três pressões
Você responde pela comunicação de uma companhia de água fictícia. São **6h30** de uma quarta-feira. Fatos na folha:

- 6h05: o sensor de cloro da estação Norte caiu a zero. Conferido pela operadora do turno, que viu o painel.
- 6h12: o químico de plantão acha que é defeito do sensor; aconteceu em março e em junho. Pediu uma medição manual. Resultado previsto para **7h10**.
- A estação Norte atende 60 mil pessoas, um hospital e onze escolas. As escolas abrem às 7h.
- Às 6h20, um morador publicou uma foto de água amarelada. Ninguém sabe a rua. Já tem 900 compartilhamentos.
- O diretor escreve: "Não solte nada até termos o laudo. Alarme falso nos custou caro em junho."
- A diretora do hospital pergunta, por telefone, se pode usar a água na hemodiálise das 7h.
- O histórico do sensor: em 14 quedas a zero nos últimos três anos, 12 foram defeito e 2 foram falta real de cloro.

Escreva: (1) a decisão das 6h30 e o que sai para cada destinatário; (2) o argumento, com números, contra ou a favor do diretor; (3) o que acontece às 7h10 em cada resultado; (4) o que muda na regra da casa depois.
:::

::: solucao Uma resposta defensável, comentada
**(1) Decisão.** Separar por gravidade e por possibilidade de agir. O hospital recebe um telefonema **agora**: "o sensor marca zero; não sabemos se é defeito; o resultado manual sai às 7h10; acione a sua reserva e a equipe que cuida da água da hemodiálise". Quem decide sobre os pacientes é a equipe clínica, e ela só decide bem se souber agora. As escolas recebem mensagem antes das 7h: usar água engarrafada ou da reserva até nova notícia às 7h15. O público recebe às 6h40: "O sensor de cloro da estação Norte falhou às 6h05. Estamos conferindo se é o aparelho ou a água. Até as 7h15, por precaução, beba água fervida ou engarrafada nos bairros listados. Banho e limpeza podem continuar. Próxima notícia: 7h15." A foto é respondida com um pedido: rua e hora. As orientações de uso da água precisam ser as que a área de saúde aprovou antes; aqui são ilustrativas.

**(2) O argumento.** O químico provavelmente está certo: 12 em 14 quedas, 86%, foram defeito. O diretor usa esse número para calar. O número correto para a decisão é o outro: 2 em 14, cerca de 14%. A comparação é entre dois erros. Avisar à toa custa água fervida por 35 minutos para 60 mil pessoas e um pouco de confiança. Calar quando é real expõe 60 mil pessoas, com um hospital no meio. Se $D$ é o dano de calar e $A$ o custo de avisar à toa, avisar compensa quando $0{,}14\,D > 0{,}86\,A$, ou seja, quando o dano for mais de seis vezes o custo do aviso ($12/2 = 6$). Quem defender o silêncio precisa sustentar que não é. E a preocupação com o alarme falso é legítima: ela se responde com a **dúvida dita**, e não com o silêncio. Com 14 casos, a taxa real pode ser bem diferente; isso reforça o cuidado.

**(3) Às 7h10.** *Defeito:* "7h15. A medição manual mostrou cloro normal. A água está própria para beber. O sensor será trocado hoje." Mesmos canais, mesma voz, sem apagar a anterior. O hospital recebe primeiro. *Falta real:* a instrução continua, ganha área e prazo de reavaliação, e entram as autoridades. A mensagem das 6h40 não precisa ser desmentida em nenhum dos dois casos. É esse o teste de um bom texto da primeira hora. *Atraso no resultado:* a notícia das 7h15 sai mesmo assim.

**(4) Depois.** Combinar com o hospital uma linha direta e uma regra sem consulta: sensor em zero, aviso em cinco minutos. Escrever o texto antes. Consertar o sensor que falha: 12 alarmes falsos ensinaram um químico competente a desconfiar do aparelho, e a próxima queda pode ser a verdadeira.

**Outra resposta se sustenta:** avisar às 6h30 só o hospital e as escolas, e o público às 7h15, já com o resultado. O argumento é que 35 minutos de fervura para 60 mil pessoas, repetidos a cada alarme falso, gastam a obediência de que se precisará no dia real. É uma posição séria se o texto disser o que faria se a foto da água amarela ganhasse uma rua antes das 7h10.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Destinatários | Um texto para todos | Hospital antes do público | Ordena por gravidade e por poder de agir |
| Números | "Quase sempre é defeito" | Usa os 14% | Compara os dois erros e diz o que os 14 casos não garantem |
| Dúvida | Esconde ou dramatiza | Diz que não sabe | Dá hora, instrução reversível e o que mudaria |
| Correção | Não prevista | Texto para um resultado | Texto que não precisa ser desmentido em nenhum |
| Pessoas | O diretor é o vilão | Reconhece o medo dele | Transforma o alarme de junho em mudança de regra |

## Para segunda-feira: uma folha, feita em dia calmo
O que segue cabe em quarenta minutos com três pessoas: quem conserta, quem atende e quem decide.

1. **Limiar.** Quantos minutos e quantas pessoas pedem a primeira mensagem?
2. **Voz.** Quem escreve, quem substitui e o que essa pessoa publica **sem pedir licença**?
3. **Cadência.** De quanto em quanto tempo, e quem liga o alarme?
4. **Lugar.** Onde a notícia fica, e o lugar sobrevive à queda do sistema?
5. **Estados.** As cinco palavras combinadas e quem troca de uma para outra.
6. **Correção.** Se o próprio aviso estiver errado, por onde e por quem sai o conserto?
7. **Ausentes.** Quem não recebe nada por nenhum desses canais?

O peso da evidência por trás de cada item é desigual. Separar quem fala e combinar horários têm apoio em investigações oficiais e em prática repetida, sem experimento. Dizer a dúvida com tamanho tem experimentos bons, em outro assunto. As cinco palavras são proposta desta aula.

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Atualizações de incidente que dizem o que foi descartado reduzem a procura por atendimento, em comparação com as que só dizem "seguimos trabalhando"?

**Método.** Estudo com páginas de situação públicas. Reúna os textos de incidentes de 10 a 20 serviços que publicam histórico. Duas pessoas classificam cada atualização, sem conversar: traz fato novo, descarte, alternativa, previsão, compromisso com hora, nenhuma dessas. Meça a concordância entre elas. Se uma organização parceira aceitar, cruze com o volume de chamados por minuto.

**Análise.** Para cada incidente, compare os 15 minutos seguintes a cada atualização com os 15 anteriores, dentro do mesmo incidente. Assim, incidentes grandes e pequenos não se misturam.

**Ameaças à validade.** A equipe pode publicar mais detalhe justamente quando o fim está perto, e aí os chamados cairiam de qualquer modo. Compare atualizações do mesmo momento relativo do incidente. Quem publica histórico talvez comunique melhor que a média. E chamado não é confusão: há quem desista sem ligar.

**Ética.** Textos públicos podem ser analisados. Dados de atendimento só agregados, sem nomes nem conteúdo das conversas.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Situação |
|---|---|
| Informação que não muda a escolha não melhora a escolha | Provado nesta aula |
| Se a taxa de fim cai, o que falta cresce | Provado; que ela caia em paradas de sistemas é sugerido por dados de quatro empresas |
| A hora de menor custo é um quantil, e não o tempo mais provável | Provado, se os dois custos são proporcionais ao erro |
| Uma faixa numérica quase não abala a confiança | Medido com milhares de pessoas, sobre estatísticas públicas |
| Dizer a dúvida protege quando a notícia muda | Medido em dois experimentos sobre vacinas |
| A correção não apaga tudo | Medido em metanálise, com efeito residual pequeno |
| Cadência combinada reduz o dano de uma parada | Recomendado por investigação oficial; nesta busca não encontramos experimento |
| Interromper faz quem conserta demorar mais | Não apareceu no estudo lido; apareceu mais estresse |

As duas últimas linhas são as mais citadas em treinamentos e as menos demonstradas. Continue fazendo as duas coisas. Só não diga que a ciência provou.

## O que está em disputa hoje
::: debate Falar cedo ou falar certo?
**Falar cedo.** O manual do CDC põe "seja a primeira voz" antes de "esteja certo", porque a primeira fonte costuma virar a preferida [@cerc2018, p. 3]. O painel do controle aéreo ficou do lado de quem pedia aviso mesmo com risco de alarme desnecessário [@caa2024, p. 20].

**Falar certo.** O Havaí é o argumento contrário. Um aviso rápido e errado custou 38 minutos de medo e, medido nas redes, dias de ansiedade.

**Onde cada um tem razão.** Os dois lados brigam porque tratam a mensagem como um bloco. Separada em tipos, a briga encolhe: fatos conferidos saem cedo, compromissos também, hipóteses esperam. Sobra um conflito verdadeiro, quando a hipótese é grave e não há tempo de conferir. Nesse caso, a dúvida sai junto, e a instrução precisa ser a mais segura para todas as causas possíveis.
:::

::: debate Prometer uma hora vaga é mentir com educação?
Gad Allon, Achal Bassamboo e Itai Gurvich modelaram uma empresa que só diz "alta demanda" ou "baixa demanda", sem que ninguém possa conferir. O modelo mostra que mesmo essa fala solta pode ajudar os dois lados, em certas condições, porque a empresa também perde quando mente demais [@allon2011, resumo]. Qiuping Yu, com dois deles, olhou dados de uma central de atendimento e concluiu que anúncios muito detalhados talvez não sejam necessários [@yu2017, resumo].

**Contra**, há o sentido comum de quem espera e a preferência medida por conhecer o pior caso [@kagan2026, p. 25]. As duas coisas cabem juntas: poucas palavras são suficientes se forem confiáveis e se falarem do lado longo. "Pode passar do meio-dia" tem quatro palavras.
:::

::: debate Uma máquina deveria escrever a primeira mensagem?
Um modelo de linguagem transforma a folha de Vera em sete linhas em segundos, em três idiomas. Também transforma uma hipótese em afirmação fluente sem avisar. O risco é exatamente o que esta aula tenta evitar: apagar a diferença entre as quatro frases. Um uso prudente, que é proposta da aula: a máquina recebe **só** as linhas marcadas "sai para fora", e uma pessoa confere a hora e cada fato antes de publicar. Não encontramos, nesta busca, estudo que compare comunicados de incidente escritos com e sem essa ajuda.
:::

## Perguntas abertas, e como investigar cada uma
::: aberto O que acontece se a faixa também errar?
Kerr e colegas perguntam se admitir a incerteza ainda protege quem fala quando o valor verdadeiro cai **fora** da faixa anunciada [@kerr2023]. Batteux e colegas têm uma pista favorável, com um caso só. **Como investigar:** experimento com avisos de serviço, três larguras de faixa e o fim dentro ou fora dela. **Dado:** confiança na próxima mensagem e escolha entre esperar e sair. **Ameaça:** em laboratório ninguém perde o ônibus. **O que mudaria a conclusão:** se a faixa furada custar tanto quanto a hora furada, a prudência seria dizer só o lado longo.
:::

::: aberto A forma da espera longa muda o que devemos dizer?
Kagan e colegas mostram que duas esperas com a mesma média e a mesma variação são sentidas de modos diferentes, conforme o pior caso seja raro e distante ou provável e próximo, e lembram que a decisão de revelar essa forma ainda é delicada para quem presta o serviço [@kagan2026, p. 4, 27]. **Como investigar:** repetir com pessoas que já estão esperando, e não escolhendo antes. **Ameaça:** quem já espera investiu tempo e pode avaliar de outro jeito.
:::

::: aberto Como as pessoas reagem a uma emergência nas redes?
Os pesquisadores do CDC terminam pedindo mais estudos sobre a reação humana a emergências na era das redes, para que as mensagens protejam vidas [@murthy2019]. **Como investigar no Brasil:** comparar perguntas feitas em redes nas horas de interrupções de energia antes e depois da regra de aviso em uma hora. **Dado:** proporção de mensagens que perguntam se é geral, quando volta e onde ligar. **Ameaça:** clima e tamanho das falhas mudam de um ano para o outro, e quem está sem luz também fica sem bateria.
:::

## O que faria esta aula mudar de conselho
Se um experimento em serviço real mostrasse que atualizações sem novidade aumentam a procura em vez de reduzi-la, a cadência fixa perderia o lugar para "fale quando houver algo". Se a duração das paradas se revelasse previsível nos primeiros dez minutos, dar hora deixaria de ser imprudência. E se o público passasse a tratar toda dúvida como fraqueza, medido em ação e não em opinião, a franqueza continuaria sendo o certo a fazer, com outro argumento: o de que as pessoas têm direito de saber o que não se sabe.

## Leve isto para segunda-feira
- **Quando alguém disser "é tal coisa":** "você viu ou acha? Que teste derruba?".
- **Quando pedirem a hora da volta:** "quanto duraram as últimas que chegaram até aqui?".
- **Quando quiserem esperar a causa:** "a causa muda o que a pessoa deve fazer?".
- **Quando a atualização vier vazia:** "o que descartamos, o que ainda funciona e a que horas voltamos?".
- **Quando tudo estiver calmo:** "se o nosso aviso estiver errado, por onde sai a correção?".

A última é a única que não dá para responder na hora.
