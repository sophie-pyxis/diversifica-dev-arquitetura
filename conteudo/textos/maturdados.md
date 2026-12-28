# ideia
## Uma nota de maturidade faz três afirmações de uma vez
"Estamos no nível 3 em dados" parece uma medida. É um pacote com três afirmações, e cada uma precisa de uma prova diferente.

1. **Existe algo que se mede.** Duas pessoas de fora, com a mesma evidência, chegariam ao mesmo 3.
2. **Os níveis têm ordem.** Quem está no 3 passou pelo 1 e pelo 2, e o 4 é o próximo passo.
3. **Subir compensa.** Organizações no nível 4 decidem melhor, erram menos ou gastam menos *por causa* disso.

A primeira é uma pergunta de medida. A segunda é uma teoria sobre como organizações mudam. A terceira é uma afirmação de causa. Um modelo pode acertar a primeira e errar as outras duas. Quem vende o modelo costuma provar a primeira, quando prova, e deixar as outras implícitas na forma de escada.

::: definicao Sinal e nota
**Sinal** é uma afirmação estreita que uma pessoa de fora confere em minutos, com um registro que já existe: "a última decisão da dona deste dado tem ata nos últimos 90 dias". **Nota** é um rótulo em ordem que resume vários sinais ou opiniões. O sinal pode ser falso. A nota, além disso, pode ser vaga.
:::

De onde veio a escada, quem a criticou nos anos 1980 e o que aconteceu quando ela chegou ao software está contado em [aula:crawl]. O problema de fazer conta com níveis está em [aula:ajuste14]. Aqui a pergunta é outra: diante de um diagnóstico de **dados**, o que você pode acreditar, e o que olhar no lugar.

## O que a pesquisa sustenta e o que é costume de mercado
A tabela adianta as conclusões da aula. Cada linha é defendida em alguma parte adiante.

| Afirmação comum | O que achamos | Situação |
|---|---|---|
| "São cinco níveis" | Tradição herdada da qualidade industrial. Há modelos de quatro, cinco e seis, e nenhum estudo que lemos testou o número | costume |
| "Primeiro governança, depois qualidade, depois análise" | A ordem pode ser testada com dados. Quem testou em software e em sistemas de análise precisou *estimar* a ordem, em vez de supor | costume, até ser testada no seu caso |
| "O modelo foi validado" | Em geral, quer dizer que especialistas o acharam bom | costume |
| "A autoavaliação mostra onde estamos" | Ordena razoavelmente quem está à frente em um tema e erra ao dizer em que tema a organização é forte | sustentado em parte |
| "Quem é mais maduro tem melhor resultado" | Há associação em alguns estudos e nenhuma em outros. Quase tudo é retrato de um momento só | em aberto |
| "Práticas de gestão conferidas por gente de fora andam com desempenho" | Muitos países, quase duas décadas, um experimento | sustentado |
| "O nível 5 é a meta" | Nenhum estudo que lemos sustenta | costume |

A penúltima linha é a base desta aula. O que tem apoio é olhar **práticas** concretas, com **alguém de fora** dando a nota. É quase a descrição do trabalho de Dirce.

## Por que há tantos modelos, e por que se parecem
A oferta é grande. Quando o governo britânico quis um modelo de maturidade em dados, começou por mapear os existentes nos setores público, privado e social. Achou o terreno "vasto e muito povoado", concluiu que nenhum servia por inteiro e adaptou um que havia sido feito para organizações sociais [@govmaking2022]. No Brasil, cada nova dissertação sobre o tema costuma terminar em mais um modelo. Magno Correia, na Universidade Católica de Brasília, partiu dos modelos disponíveis para propor dimensões e estágios unificados, validados com um grupo de especialistas [@correia2022, p. 7]. Luis Cardoso, na UnB, leu 22 estudos e propôs outro, de seis níveis [@cardoso2025, p. v].

Os modelos se parecem porque descendem uns dos outros. Em geral trazem estratégia, papéis, qualidade, arquitetura, pessoas e uso. A semelhança dá uma falsa impressão de consenso científico: cinco modelos que concordam podem ter um avô comum, o problema da fonte única tratado em [aula:conflitonumero].

Antony Pradervand, em um artigo de 2026 sobre pequenas e médias empresas, lista os efeitos disso. Os modelos conhecidos supõem governança de empresa grande, papéis formais e documentação extensa, e o uso de pontos e índices produz o que ele chama de falsa precisão [@sme2026, p. 2]. A proposta dele é tirar a nota: descrever em palavras o que existe em cada tema. É um trabalho de método, sem teste de resultado, e o autor diz isso.

Pesquisadores de cinco países que comparam avaliações de maturidade digital em hospitais chegam perto da mesma queixa. O trabalho costuma se apoiar em autorrelato, custa caro e tem pouca participação acadêmica. Falta validação independente, e há pouca evidência sobre como as dimensões se relacionam, de modo que a avaliação não sustenta recomendações [@cresswell2025]. É um ponto de vista de especialistas, e não um experimento.

## Por que se sobe uma escada que ninguém testou
Se a base é fraca, por que tantas organizações adotam esses modelos? A sociologia das organizações tem uma resposta que não chama ninguém de ingênuo.

John Meyer e Brian Rowan propuseram, em 1977, que muitas estruturas formais existem porque a sociedade espera vê-las. Adotá-las traz legitimidade e recursos. Para que a estrutura exibida não atrapalhe o trabalho, as duas se separam, e no lugar da inspeção fica uma regra de confiança e boa-fé [@meyer1977]. Lida ao lado do caso da cooperativa, essa ideia explica um detalhe: antes de Dirce, ninguém tinha pedido para ver. Pedir soa como desconfiança.

Paul DiMaggio e Walter Powell descreveram, em 1983, três forças que deixam organizações parecidas: a pressão de quem tem poder sobre elas, a imitação quando há incerteza e a formação comum dos profissionais. Nenhuma das três garante mais eficiência [@dimaggio1983]. As três são visíveis em dados. A lei cobra. Ninguém sabe ao certo o que funciona, e copia-se a empresa admirada. E as pessoas da área leram o mesmo guia. De ambos lemos os resumos, e a aplicação a dados é desta aula.

A teoria não diz que o modelo é inútil. Ela diz que a **adoção** de um modelo não é evidência a favor dele. "Todo o setor usa" descreve o setor.

## Um perfil, e não uma altura
Pense em uma pessoa que nada bem, corre mal e cozinha muito bem. Perguntar a altura média dela em "competência" não ajuda a escolher o jantar nem a prova.

O mesmo vale para dados, e há uma demonstração curta. Suponha cinco práticas, cada uma presente ou ausente, e uma nota igual ao número de práticas presentes.

::: teorema Quando a nota conta a história inteira
Se as práticas formam uma escada, isto é, se ninguém tem a prática $k$ sem ter todas as anteriores, a nota determina o perfil. Se qualquer combinação é possível, uma nota $s$ em $n$ práticas é compatível com $\binom{n}{s}$ perfis, e só as notas $0$ e $n$ determinam o perfil.
:::

::: demonstracao
Com escada, quem tem nota $s$ tem exatamente as $s$ primeiras práticas: se faltasse alguma delas e houvesse uma posterior, a regra seria quebrada. Sem escada, escolher um perfil de nota $s$ é escolher quais $s$ das $n$ práticas estão presentes, e há $\binom{n}{s}$ maneiras. Esse número vale 1 somente para $s = 0$ e $s = n$.
:::

Com cinco práticas, a nota 3 cabe em 10 perfis. Com os cinco sinais da cooperativa, de 0 a 3 cada um, a média 2 cabe em **101** combinações diferentes. Várias têm um zero no acesso a dado pessoal, como o relatório tranquilo da parte "Quebre de propósito".

A nota só vale como resumo se a escada existir. E a escada é uma hipótese sobre o mundo, que se testa. A parte "Linha a linha" faz esse teste.

```svg alt="Duas unidades com média 2,0. A Norte tem 2 nos cinco sinais. A Sul tem 3, 3, 2, 0 e 2" legenda="Compare as linhas e depois a última. As médias são iguais, e só uma das unidades não tem ninguém cuidando do acesso. Um número só não separa as duas."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="236" y="26" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">Norte</text><text x="336" y="26" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">Sul</text><text x="16" y="57" font-size="15" text-anchor="start" fill="#e6edf3">donos</text><circle cx="196" cy="52" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="228" cy="52" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="260" cy="52" r="10" fill="none" stroke="#475569" stroke-width="2.5"/><circle cx="296" cy="52" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><circle cx="328" cy="52" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><circle cx="360" cy="52" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><text x="16" y="91" font-size="15" text-anchor="start" fill="#e6edf3">definições</text><circle cx="196" cy="86" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="228" cy="86" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="260" cy="86" r="10" fill="none" stroke="#475569" stroke-width="2.5"/><circle cx="296" cy="86" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><circle cx="328" cy="86" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><circle cx="360" cy="86" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><text x="16" y="125" font-size="15" text-anchor="start" fill="#e6edf3">erros</text><circle cx="196" cy="120" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="228" cy="120" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="260" cy="120" r="10" fill="none" stroke="#475569" stroke-width="2.5"/><circle cx="296" cy="120" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><circle cx="328" cy="120" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><circle cx="360" cy="120" r="10" fill="none" stroke="#475569" stroke-width="2.5"/><text x="16" y="159" font-size="15" text-anchor="start" fill="#e6edf3">acesso</text><circle cx="196" cy="154" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="228" cy="154" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="260" cy="154" r="10" fill="none" stroke="#475569" stroke-width="2.5"/><circle cx="296" cy="154" r="10" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="328" cy="154" r="10" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="360" cy="154" r="10" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="16" y="193" font-size="15" text-anchor="start" fill="#e6edf3">uso</text><circle cx="196" cy="188" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="228" cy="188" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="260" cy="188" r="10" fill="none" stroke="#475569" stroke-width="2.5"/><circle cx="296" cy="188" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><circle cx="328" cy="188" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><circle cx="360" cy="188" r="10" fill="none" stroke="#475569" stroke-width="2.5"/><text x="16" y="236" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="700">média</text><text x="228" y="236" font-size="19" text-anchor="middle" fill="#6aaeff" font-weight="700">2,0</text><text x="328" y="236" font-size="19" text-anchor="middle" fill="#c084fc" font-weight="700">2,0</text></svg>
```

## O que fica com as aulas vizinhas
**Cultura de dados** pergunta quais regras ninguém escreveu; está em [aula:cultura]. **Diagnóstico** junta dores, decisões e linha de base para começar um programa; está em [aula:diagnostico]. **O guia da DAMA** organiza os temas da área; está em [aula:dmbok]. Esta aula cuida da pergunta de Dirce: *como saber em que pé está uma prática sem pedir que a área se elogie*.

# imagine
## O freio responde melhor do que o dono, e a bicicleta esconde o uso
A imagem acerta no gesto. Apertar o freio não acusa ninguém, leva segundos e aponta o conserto. Um bom sinal tem as três qualidades.

Ela engana em três pontos.

**A bicicleta fica parada para o exame.** Uma área de dados percebe que vai ser olhada. Se a visita tem dia marcado, o freio é regulado na véspera. A parte "Veja acontecer" traz um estudo sobre isso em hospitais.

**Freio, corrente e pneu são de todos.** Toda bicicleta precisa dos três. Um laboratório de cinco pessoas não precisa de um comitê com ata mensal. O sinal certo depende do que a organização faz, e copiar a lista de outra é copiar a bicicleta errada.

**O exame não diz aonde se vai.** Uma bicicleta impecável pode passar o ano na garagem. Práticas em ordem não provam que alguém decide melhor. Esse elo, do sinal ao resultado, é o mais fraco de todos os modelos, e a aula volta a ele com números.

# preveja
## Onde a autoavaliação acerta e onde ela erra
A primeira passada mostrou três áreas que se deram notas altas demais. A pesquisa conta uma história com mais nuances, e vale a pena acertá-la, porque "as pessoas se superestimam" virou frase feita.

David Dunning, Chip Heath e Jerry Suls revisaram estudos sobre como as pessoas avaliam a si mesmas. A relação entre a nota que alguém se dá e o desempenho real vai de fraca a moderada, e em média as pessoas se colocam acima do que os dados mostram [@dunning2004]. São indivíduos, em saúde, escola e trabalho. Áreas de empresa são outra coisa.

Em 2026, saiu um dado direto sobre organizações. A associação dos governos locais da Inglaterra e o ministério da Educação perguntaram a 110 dos 151 conselhos locais pela maturidade em dados dos serviços para crianças. Cada um se deu uma nota de 1 a 5 em cinco temas. Os pesquisadores calcularam outra nota, a partir das respostas a perguntas concretas do mesmo questionário [@lga2026, p. 9, 47].

**Dentro de um tema, as pessoas se colocam na ordem certa.** Em estratégia e governança, o quinto mais fraco pela nota calculada se deu 2,8, e o quinto mais forte, 3,6, com subida regular entre eles [@lga2026, p. 51]. Quem está atrás sabe que está atrás.

**Entre temas, o retrato saiu invertido.** Estratégia e governança foi onde os conselhos se deram a maior nota, e foi o tema mais fraco na nota calculada: 67% do possível. Pessoas, habilidades e cultura foi onde se deram uma das menores, e foi o mais forte: 83% [@lga2026, p. 48-52].

```svg alt="Duas linhas que se cruzam. Estratégia vai de 3,2 na nota própria a 67% na calculada. Pessoas e cultura vai de 2,7 a 83%" legenda="À esquerda, a média da nota que os conselhos se deram, de 1 a 5. À direita, a porcentagem calculada pelas respostas. As linhas se cruzam: o tema mais bem avaliado foi o mais fraco. Dados de 110 conselhos ingleses, em 2025."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="100" y="28" font-size="17" text-anchor="middle" fill="#a9b7c6" font-weight="700">nota própria</text><text x="300" y="28" font-size="17" text-anchor="middle" fill="#a9b7c6" font-weight="700">nota calculada</text><path d="M100 48V216M300 48V216" stroke="#334155" stroke-width="2"/><path d="M100 81L300 190" stroke="#facc15" stroke-width="4"/><circle cx="100" cy="81" r="7" fill="#facc15"/><circle cx="300" cy="190" r="7" fill="#facc15"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M100 81L300 190"/></circle><path d="M100 189L300 80" stroke="#34d399" stroke-width="4"/><circle cx="100" cy="189" r="7" fill="#34d399"/><circle cx="300" cy="80" r="7" fill="#34d399"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M100 189L300 80"/></circle><text x="88" y="87.42857142857136" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">3,2</text><text x="88" y="194.57142857142856" font-size="17" text-anchor="end" fill="#34d399" font-weight="700">2,7</text><text x="312" y="195.54545454545456" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">67%</text><text x="312" y="86.45454545454547" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">83%</text><text x="24" y="244" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">estratégia e governança</text><text x="376" y="244" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">pessoas, cultura</text></svg>
```

**Os melhores não se acham os melhores.** Só uma nota 5 apareceu, em um tema, de um conselho. Dois que fizeram 100% dos pontos em pessoas e cultura se deram 4 [@lga2026, p. 51].

::: limite O que esta comparação não prova
A nota calculada também nasce das respostas da própria pessoa, e os autores avisam isso [@lga2026, p. 47]. Ela troca "quanto você se dá?" por "você tem isto?", e não por "me mostre". E 67% e 83% dependem dos pontos que os pesquisadores deram a cada resposta. Outra tabela de pontos poderia mudar a ordem dos temas.
:::

Para a cooperativa, a consequência é prática. A nota declarada de Otília serve para saber se ela está à frente da área vizinha no **mesmo** assunto. Não serve para decidir se o dinheiro vai para donos ou para correção de erros. É justamente a decisão que a diretoria queria tomar.

### Por que justamente a estratégia?
O que faz alguém errar mais em um tema do que em outro? O levantamento não testou, e três explicações combinam com ele.

**A estratégia tem um documento.** Quem lembra do plano aprovado em reunião se dá uma nota boa. A nota calculada perguntou outra coisa: acordos de troca de dados que servem, barreiras, regras para inteligência artificial [@lga2026, p. 92]. Um documento existe em um dia; um acordo que funciona leva anos.

**Pessoas e cultura não têm documento.** Sem um papel para apontar, quem responde lembra do que falta: a vaga aberta, o colega que não usa a ferramenta.

**Quem responde é da direção.** O questionário foi enviado a chefias da área de dados. Estratégia é o trabalho delas, e habilidade é o trabalho dos outros.

As três levam à mesma cautela. A nota que alguém se dá diz bastante sobre o que essa pessoa consegue ver de onde está.

## Quatro em dez é um número muito largo
A segunda previsão comum é tratar 40% como a verdade sobre a área. Dirce sorteou dez casos. Se o sorteio foi honesto, a proporção real pode estar em uma faixa grande.

| Resultado | Faixa de 95% para a proporção real |
|---|---|
| 4 em 10 | de 12% a 74% |
| 5 em 10 | de 19% a 81% |
| 2 em 8 | de 3% a 65% |
| 0 em 6 | de 0% a 46% |

São intervalos exatos, pelo método de Clopper e Pearson, calculados para esta aula. Leia a última linha com atenção. Zero em seis é o resultado mais eloquente da visita, e ainda é compatível com uma área que registra a data em 4 de cada 10 erros.

A tabela não derruba o trabalho de Dirce. Ela diz o que ele permite. "Aqui falta registro" fica de pé: em seis tentativas, ninguém achou um. "Esta área é nota 1 e aquela é nota 0" não fica.

## Achar registro em uma área é mais comum do que parece
A terceira previsão é sobre o melhor caso. Otília mostrou primeiro uma decisão ótima. Quanto isso informa?

Suponha uma área em que só 10% dos dados têm decisão recente. Com vinte dados na lista, a chance de existir pelo menos um bom exemplo é $1 - 0{,}9^{20} \approx 88\%$. Quase toda área, mesmo fraca, tem uma Helena para mostrar. O melhor caso informa que a prática é *possível* ali. Não informa que ela é *comum*.

Por isso a frase de Dirce é "me mostra o **último**", e não "me mostra **um**". O último não foi escolhido. É um sorteio que não precisa de urna.

# rodar
## O que o sorteio faz com a régua
A régua da cooperativa transforma porcentagem em nota. Junte isso com a amostra pequena e aparece um efeito que surpreende: a nota balança mesmo quando nada muda. O programa calcula a chance de cada nota para uma área cuja proporção real conhecemos.

```python rodar
from math import comb


def nota(k, n):
    p = k / n
    return 0 if p < 0.25 else 1 if p <= 0.5 else 2 if p <= 0.8 else 3


def chances(verdade, n):
    c = [0, 0, 0, 0]
    for k in range(n + 1):
        p = comb(n, k) * verdade**k * (1 - verdade) ** (n - k)
        c[nota(k, n)] += p
    return [round(100 * x) for x in c]


print("com prova  casos  nota 0, 1, 2, 3 (em %)")
for verdade, n in [(0.45, 10), (0.45, 40), (0.75, 10), (0.75, 40)]:
    print(f"{verdade:.0%}        {n}     ", chances(verdade, n))
```

Uma área com 45% dos casos em ordem deveria ter nota 1. Com dez casos, ela recebe nota 1 em 64% das visitas, nota 2 em 26% e nota 0 em 10%. Uma visita em cada três erra a nota, sem erro de ninguém. Com quarenta casos, o acerto sobe para 78%. Continua longe da certeza, porque 45% está perto da borda de 50%.

```svg alt="Dois gráficos de barras com as notas possíveis de uma área com 45% dos casos em ordem. Com 10 casos: 10%, 64%, 26%. Com 40 casos: 0%, 78%, 21%" legenda="Em verde, a nota certa. Em vermelho, as erradas. Com dez casos, uma visita em cada três erra a nota sem que ninguém tenha errado. Quarenta casos ajudam e não resolvem."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="106" y="26" font-size="17" text-anchor="middle" fill="#a9b7c6" font-weight="700">10 casos</text><path d="M32 190H182" stroke="#475569" stroke-width="2"/><rect x="40" y="173" width="28" height="17" fill="#fb8b8b"/><text x="54" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0</text><text x="54" y="167.0" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">10%</text><rect x="76" y="81" width="28" height="109" fill="#34d399"/><text x="90" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">1</text><text x="90" y="75.2" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">64%</text><rect x="112" y="146" width="28" height="44" fill="#fb8b8b"/><text x="126" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">2</text><text x="126" y="139.8" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">26%</text><rect x="148" y="190" width="28" height="0" fill="#fb8b8b"/><text x="162" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">3</text><text x="296" y="26" font-size="17" text-anchor="middle" fill="#a9b7c6" font-weight="700">40 casos</text><path d="M222 190H372" stroke="#475569" stroke-width="2"/><rect x="230" y="190" width="28" height="0" fill="#fb8b8b"/><text x="244" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0</text><rect x="266" y="57" width="28" height="133" fill="#34d399"/><text x="280" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">1</text><text x="280" y="51.400000000000006" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">78%</text><rect x="302" y="154" width="28" height="36" fill="#fb8b8b"/><text x="316" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">2</text><text x="316" y="148.3" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">21%</text><rect x="338" y="190" width="28" height="0" fill="#fb8b8b"/><text x="352" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">3</text><text x="200" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">nota que a visita daria</text></svg>
```

A lição vale para qualquer régua com degraus. **Perto da borda, a nota é um sorteio.** Publique a contagem, "4 em 10", e deixe a nota como apoio.

## Quando a prova existe e ninguém acha
Há um erro que a régua não conta. Alguns dos seis casos sem ata de Otília podem ter ata em uma pasta que ninguém lembrou. O registro existe e a busca falha. O erro vai sempre para o mesmo lado: a nota sai mais baixa do que a prática.

Dá para corrigir a conta. Seja $p$ a proporção real de casos com registro e $s$ a chance de achar um registro que existe. A visita observa, em média, $p \times s$. Se de cada dez registros existentes a busca encontra oito, os 40% de Otília correspondem a $0{,}40/0{,}80 = 50\%$.

Como saber $s$? Com casos plantados. Antes da visita, peça a alguém da área cinco decisões que ela *sabe* que têm ata, misture-as na lista e veja quantas a busca encontra. Se achou 4 em 5, a busca perde uma parte, e você tem um número para isso, embora com faixa larga.

A correção não apaga o problema. Um registro que existe e não se acha em dez minutos também não ajudará quem precisar dele em uma emergência. São dois defeitos diferentes, com consertos diferentes: em um falta a prática, no outro falta o lugar.

## A segunda rodada, com os olhos abertos
Três meses depois, a área de Otília passou de 4 para 5 em 10. A primeira passada recomendou cautela. Dá para dizer quanta.

Suponha que nada tenha mudado e que a proporção real seja 40% nas duas visitas. A chance de a segunda rodada sair **maior** do que a primeira, por puro sorteio, é de 41%. Quase meio a meio. Para distinguir com segurança razoável uma subida real de 40% para 50%, seriam necessários cerca de 385 casos em cada rodada, pela conta usual de 5% de falso alarme e 80% de chance de enxergar.

Nenhuma área tem 385 decisões por trimestre. A conclusão prática não é sortear mais. É mudar o que se espera de uma amostra pequena:

- ela **acha buracos** muito bem: 0 em 6 é suficiente para agir;
- ela **mede avanço** muito mal: 4 para 5 não diz nada;
- ela melhora se as rodadas se somam: quatro trimestres seguidos subindo dizem mais do que um salto.

Quando a lista é pequena, há uma saída melhor. Se a área tem 12 dados com dono, olhe os 12. Sem sorteio, não há erro de sorteio.

## Um questionário que se contradiz, e o que se aprende com isso
O Brasil tem um caso grande e público. O governo federal publicou um Modelo de Maturidade de Dados, com trinta temas e cinco níveis descritos em palavras. O serviço oficial pede que o órgão descreva as evidências de cada nível [@mmdgov2026]. Em 2026, os trinta temas entraram no autodiagnóstico anual dos órgãos de tecnologia do Executivo, respondido por 238 unidades [@sisp2026, p. 1].

O relatório publica as contagens. Com elas, fizemos uma verificação que não exige visitar ninguém: comparar a nota declarada com perguntas de sim ou não do **mesmo** questionário.

::: teorema Quantos se contradizem, no mínimo
Se $a$ respondentes afirmam $A$, e $b$ afirmam $B$, pelo menos $a - b$ afirmam $A$ sem afirmar $B$.
:::

::: demonstracao
Os que afirmam $A$ dividem-se em dois grupos: os que também afirmam $B$, que são no máximo $b$, e os que não afirmam. O segundo grupo tem, portanto, pelo menos $a - b$ pessoas.
:::

**Primeira verificação.** No tema de princípios e políticas, 74 órgãos marcaram nível 3 ou mais, cuja descrição começa por "estão formalizados" [@sisp2026, p. 75]. Em outra página, à pergunta sobre política interna de governança de dados, 37 disseram que ela existe e foi publicada, e 5, que foi instituída e falta publicar [@sisp2026, p. 68]. São 42. Logo, **pelo menos 32 dos 74** se deram um nível que fala em formalização sem ter a política instituída.

**Segunda verificação.** Em decisão baseada em dados, 122 marcaram nível 3 ou mais: decisões frequentemente baseadas em dados, com indicadores bem definidos [@sisp2026, p. 103]. Na medição da qualidade dos dados, só 20 chegaram ao nível 3 [@sisp2026, p. 111]. **Pelo menos 102 dos 122** dizem decidir com dados cuja qualidade medem, no máximo, de vez em quando.

::: debate Contradição ou outra leitura?
**A favor de contradição.** São os mesmos órgãos, o mesmo formulário, o mesmo período. A afirmação ampla sobe, e a pergunta estreita desce.

**A favor de outra leitura.** "Princípios e políticas de dados" pode incluir a política de privacidade ou a de dados abertos, que existem em outro documento. E é possível decidir com dados sem medir a qualidade deles: é arriscado, e não é impossível.

**O que muda para você.** Nos dois casos, a pergunta estreita ensina mais. Ela diz o que falta fazer. O nível 3 abre uma conversa sobre o que cada um entendeu por "formalizado". As contas são desta aula, a partir das tabelas publicadas. O relatório não as traz.
:::

E o erro também vai para baixo. No mesmo questionário, 61 órgãos declararam ter um colegiado formal de governança de dados, com atas e reuniões [@sisp2026, p. 67]. No tema de estrutura, só 16 se deram nível 4 ou 5, onde a estrutura está formalmente estabelecida [@sisp2026, p. 73]. Pelo menos 45 têm o comitê e não se deram o nível. Pode ser modéstia, pode ser que o comitê exista no papel. A pergunta sobre a última ata resolveria.

### Por que os órgãos fazem, e o que os impede
O mesmo relatório traz duas respostas que nenhum nível mostraria. Perguntados sobre o que mais influenciou o desenvolvimento da governança de dados, 40% apontaram a LGPD, e 16%, uma necessidade interna [@sisp2026, p. 67]. A maior barreira, para 42%, é falta de pessoal ou equipe insuficiente. Só 6% apontaram falta de apoio da alta administração [@sisp2026, p. 71].

Leia as duas juntas com a palavra "maturidade" na cabeça. Uma obrigação legal puxa o assunto, e faltam pessoas para cumpri-la. Chamar isso de estágio inicial sugere que o tempo e o esforço resolvem. "Faltam duas pessoas" sugere uma contratação. A segunda frase é mais útil, e nenhum modelo de cinco níveis a produz.

Repare também em quem responde. São unidades de tecnologia, em sua maioria. A pergunta sobre apoio da direção vai para um relatório que a direção pode ler.

## O mesmo modelo, duas aplicações, duas alturas
Ainda em 2026, Igor Silva defendeu na UnB uma dissertação que aplicou o mesmo modelo às secretarias de segurança pública. Responderam 26 das 27 unidades da federação. A média foi 3,0, e 33% das respostas estavam nos níveis 4 e 5 [@silva2026, p. 26-29]. Nos órgãos federais, pelas nossas contas sobre as tabelas, a média foi 2,1, e os níveis 4 e 5 somaram 7%.

As secretarias de segurança estão um nível à frente dos órgãos federais? Não dá para saber. O próprio autor avisa que a autoavaliação não exigiu documentos e está sujeita ao desejo de parecer bem [@silva2026, p. 26]. Mudaram as pessoas que responderam, a relação com quem perguntou e o que elas achavam que seria feito com a resposta. A diferença de quase um ponto é do tamanho que os modelos chamam de "um nível de maturidade", e pode ser inteira de medição.

Um terceiro caso completa a cena. No Ceará, cem executivos de tecnologia responderam a um questionário internacional sobre maturidade analítica, em pesquisa de Mariangela Bezerra na UFC. **Nenhuma** empresa ficou no estágio inicial, e 36% ficaram nos dois mais altos [@bezerra2024, p. 72]. São perguntas diferentes, setores diferentes, uma amostra ligada a um grupo de executivos. A comparação com os órgãos federais não diz quem é melhor. Diz que a palavra "maduro" muda de lugar com o formulário.

## Ser observado muda o que se vê
Dirce pode avisar que vem na quinta-feira ou aparecer. A escolha tem consequência medida, em um lugar onde a medida é séria.

Michael Barnett, Andrew Olenski e Anupam Jena estudaram inspeções de credenciamento em hospitais dos Estados Unidos. As visitas não são anunciadas, duram uma semana e são tensas. Eles compararam pacientes internados na semana da inspeção com os das três semanas antes e depois, no mesmo hospital. Foram 1,7 milhão de internações. A mortalidade em 30 dias foi de 7,03% na semana da visita e de 7,21% nas outras. Ajustada, a diferença é de 0,12 ponto percentual, com intervalo de 0,01 a 0,22 [@barnett2017].

A diferença é pequena e some quando os inspetores vão embora. Duas leituras convivem, e as duas servem aqui. Ser observado melhora o trabalho *enquanto dura*. E o que se vê durante a visita **não é a rotina**. O estudo é observacional, sem achar o mecanismo, e o intervalo encosta no zero.

Para sinais de dados, há uma vantagem sobre o hospital: o passado já está gravado. Peça registros de **antes** do aviso. "As decisões entre março e maio" não se arrumam na véspera, a não ser falsificando data, o que é outro assunto.

## Sortear quem é visitado também muda o comportamento
O Brasil fez isso em escala. Um programa federal de combate à corrupção escolhia por sorteio os municípios em que auditaria o uso de recursos da União. Eric Avis, Claudio Ferraz e Frederico Finan estimaram que ter sido auditado antes reduziu a corrupção futura em 8% [@avis2018]. O sorteio é o que torna o número confiável: os municípios visitados não foram escolhidos por suspeita.

Corrupção não é falta de glossário, e a cooperativa não é uma controladoria. O que se transporta é o desenho. O sorteio protege quem confere da acusação de perseguição. E a possibilidade de ser sorteado trabalha entre as visitas, sem custar nada.

# linhas
## Linhas 1 a 3: o que conta como prova
"Prova" parece óbvio até o primeiro caso difícil. Uma ata sem data vale? Um texto que ninguém abriu em dois anos? O guia britânico para conduzir uma avaliação de maturidade em dados traz duas regras que resolvem boa parte das dúvidas.

A primeira: a existência de um documento **não é, em si, prova** de um nível, e talvez seja preciso perguntar o que ele representa [@govguia2026]. A segunda: na dúvida, **fique com o nível de baixo**. Se a organização não cumpre todos os critérios de um nível, escolhe-se o anterior [@govguia2026].

Juntando as duas com o caso da cooperativa, dá para ordenar as provas da mais fraca à mais forte. A ordem é proposta desta aula.

| Força | Prova | O que ela mostra | Como engana |
|---|---|---|---|
| 0 | "Todo mundo sabe" | uma opinião | sai de férias com a pessoa |
| 1 | Existe um documento | alguém escreveu | pode nunca ter sido lido |
| 2 | O documento tem data e dona | alguém responde por ele | a data pode ser da cópia |
| 3 | Houve um uso recente | a prática aconteceu uma vez | pode ser o melhor caso |
| 4 | O uso aparece em casos sorteados | a prática é comum | a amostra pode ser pequena |
| 5 | O uso mudou uma decisão | a prática serve | é raro, e difícil de achar |

A régua de Dirce trabalha na força 4 para donos e na força 2 para definições. Por isso as duas notas 1 não querem dizer a mesma coisa. Ter uma definição escrita e datada é bem menos do que ter decidido algo.

::: exemplo Cinco sinais que cabem em um dia
| Tema | Peça isto | Conta quando | Não conta |
|---|---|---|---|
| Donos | A última decisão de dez dados sorteados | há registro de 90 dias para cá | nome em uma lista |
| Definições | O texto de oito medidas do painel principal | tem data, dona e a regra de cálculo | "está no sistema" |
| Erros | Os seis últimos erros relatados | há hora do aviso e hora do conserto | "foi rápido" |
| Acesso | Cinco pessoas que saíram ou mudaram de área | o acesso delas foi retirado, com data | a política de acesso |
| Uso | As cinco últimas reuniões da direção | a ata cita um número e uma escolha | o painel existe |

Os dois últimos completam os três da cooperativa e são sugestão nossa. O de uso está desenvolvido em [aula:cincodecisoes].
:::

### Como desmontar um nível em sinais
Os níveis publicados costumam juntar várias afirmações em um parágrafo. Leia a descrição do nível 3 do modelo federal para decisão com dados, em paráfrase: as decisões começam a se basear com frequência em dados, usam ferramentas e análises descritivas, e os indicadores são bem definidos e acompanhados com regularidade [@sisp2026, p. 103].

São pelo menos quatro afirmações. Uma organização pode ter duas e ficar sem saber o que marcar. Duas pessoas honestas darão notas diferentes, porque cada uma escolheu a metade que lhe pareceu mais importante. O conserto leva dez minutos:

| Pedaço do nível | Sinal que o confere |
|---|---|
| decisões com frequência baseadas em dados | nas 5 últimas atas da direção, quantas citam um número antes da escolha? |
| uso de ferramentas e análises | o painel citado foi aberto no último mês por alguém de fora da equipe? |
| indicadores bem definidos | dos indicadores citados, quantos têm regra escrita, com data? |
| acompanhados com regularidade | há medição nos últimos três períodos, sem buraco? |

Quem precisa responder ao modelo oficial ganha com isso: os sinais viram a evidência que o serviço pede. Quem não precisa pode ficar só com a coluna da direita.

### Cinco nãos seguidos bastam
Conferir dez casos quando os cinco primeiros falharam é gastar a paciência da área. Existe uma regra de parada fácil de guardar e de justificar.

Suponha que a prática seja comum, presente em pelo menos metade dos casos. A chance de cinco casos sorteados falharem todos é no máximo $0{,}5^5 = 3{,}1\%$. Se isso aconteceu, a hipótese "é comum aqui" ficou difícil de defender, e você pode parar. Para derrubar "está em pelo menos 80%", dois nãos seguidos já dão $0{,}2^2 = 4\%$.

| Você quer descartar que a prática esteja em pelo menos | Nãos seguidos |
|---|---|
| 80% dos casos | 2 |
| 70% | 3 |
| 50% | 5 |
| 30% | 9 |

A tabela usa a mesma conta, $(1-p)^k \le 5\%$. Ela serve para achar buraco, e não para provar que está tudo bem. No outro sentido o preço é maior: para afirmar que a prática está em pelo menos 90% dos casos, seriam necessários 29 acertos seguidos, porque $0{,}9^{29} \approx 4{,}7\%$. Confirmar excelência custa muito mais do que encontrar falta. É um bom motivo para gastar as visitas procurando faltas.

## Linha 4: quem confere muda a nota
Duas pessoas treinadas, com a mesma evidência, discordam com frequência. O estudo que mediu isso em avaliações de processo está em [aula:crawl]. O remédio que melhor funciona vem de fora da área de dados.

A Pesquisa Mundial de Gestão mede práticas de gestão em milhares de organizações de mais de trinta países. Os autores contam como tentam escapar do autoelogio [@scur2021, p. 2-3]:

- a pergunta é **aberta** ("como vocês acompanham a produção?"), para não sugerir a resposta boa;
- quem dá a nota é a **entrevistadora**, por uma régua com descrições, e não a pessoa entrevistada;
- a pessoa entrevistada não sabe que recebe notas, e a entrevistadora não sabe como a organização vai;
- uma parte das entrevistas recebe **duas notas**, de duas pessoas, para calibrar.

A nota resultante anda junto com produtividade, lucro e crescimento em muitos países. E há um experimento: fábricas têxteis indianas, algumas com apoio para adotar as práticas, outras só medidas. As que receberam apoio ficaram mais produtivas, em um tamanho parecido com o das comparações. Anos depois, cerca de metade das práticas adotadas continuava em uso [@scur2021, p. 8].

Esse é o melhor apoio que encontramos para a ideia por trás dos sinais: **práticas concretas, nota dada por outra pessoa**. Repare também no que ele não diz. São práticas de gestão, como acompanhar metas e resolver problemas na linha, e não práticas de dados. O apoio inclui consultoria intensa. E uma entrevista sai por 300 a 500 dólares.

O truque de não avisar que há nota não serve dentro de uma empresa. Dirce trabalha com essas pessoas. Conte que há uma régua, mostre a régua e deixe claro o que será feito com ela.

## A ordem dos degraus se testa com uma tabela
Todo modelo em estágios afirma uma ordem. "Primeiro donos, depois definições, depois painel, depois qualidade, depois previsão." Se a ordem existe, quem tem a terceira prática tem as duas primeiras. O teste pede uma lista de organizações e a contagem das exceções.

```python rodar
areas = {
    "crédito": "11000",
    "cobrança": "10100",
    "agências": "11100",
    "canais": "01100",
    "risco": "10110",
    "dados": "11110",
    "compras": "00100",
    "pessoas": "11010",
}


def quebras(perfil):
    faltou, total = 0, 0
    for tem in perfil:
        if tem == "1":
            total += faltou
        else:
            faltou += 1
    return total


for nome, perfil in areas.items():
    print(f"{nome:9}", perfil, "nota", perfil.count("1"), "| degraus pulados:", quebras(perfil))
certas = sum(quebras(p) == 0 for p in areas.values())
print("seguem a escada:", certas, "de", len(areas))
```

As oito áreas são inventadas. Só três seguem a escada. Quatro têm nota 2 ou menos por caminhos diferentes. "Compras" tem painel sem dono e sem definição, o que qualquer pessoa que já trabalhou com planilhas reconhece. Para essa empresa, "suba um degrau" é um conselho sem sentido: a área está no degrau 3 e não esteve no 1.

Quem estuda medição faz uma versão refinada disso, com o modelo de Rasch. Ele estima, a partir das respostas, quão **difícil** é cada prática, e permite que uma organização tenha uma prática difícil sem ter uma fácil, com probabilidade menor. Sasa Dekleva e David Drehmer aplicaram a ideia às práticas do modelo de maturidade de software e viram que as respostas se ajustavam a uma escala desse tipo [@dekleva1997]. Em 2011, pesquisadores da Suíça propuseram usar o mesmo método para *construir* modelos, com um exemplo em inteligência de negócios, porque os existentes careciam de base sólida ou eram montados de modo arbitrário [@lahrmann2011]. Lemos os resumos.

A diferença de atitude é grande. No costume, um grupo de especialistas escreve os níveis e depois mede as empresas. Com Rasch, medem-se as empresas, e a ordem sai dos dados. Mesmo assim, uma ordem de **dificuldade** não é uma ordem de **causa**. Se quase todos têm painel e poucos medem qualidade, medir qualidade é mais raro. Daí não sai que se deve começar pelo painel.

### O que é raro e o que é comum nos órgãos federais
Com as tabelas públicas de 2026, dá para ver a ordem de dificuldade no governo federal. A lista mostra a parcela dos 238 órgãos que se deu nível 3 ou mais. As contas são nossas [@sisp2026, p. 73-112].

| Tema | Nível 3 ou mais |
|---|---|
| Política de dados abertos | 58% |
| Alta gestão promove a cultura de dados | 53% |
| Decisões baseadas em dados | 51% |
| Documentação dos dados | 44% |
| Estrutura de governança | 36% |
| Princípios e políticas | 31% |
| Glossário de termos | 21% |
| Gestão da qualidade | 17% |
| Medição da qualidade | 8% |

```svg alt="Seis barras: chefia promove 53%, decide com dados 51%, documenta 44%, políticas 31%, glossário 21%, mede qualidade 8%" legenda="Leia de cima para baixo. Em amarelo, afirmações difíceis de desmentir. Em vermelho, as que um documento ou uma medição resolveria. Respostas declaradas de 238 órgãos federais em 2026; as contas são desta aula."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="150" y="40" font-size="15" text-anchor="end" fill="#e6edf3">chefia promove</text><rect x="160" y="22" width="180" height="25" rx="4" fill="#facc15"/><text x="348.2" y="40" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">53%</text><text x="150" y="74" font-size="15" text-anchor="end" fill="#e6edf3">decide com dados</text><rect x="160" y="56" width="173" height="25" rx="4" fill="#facc15"/><text x="341.4" y="74" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">51%</text><text x="150" y="108" font-size="15" text-anchor="end" fill="#e6edf3">documenta dados</text><rect x="160" y="90" width="150" height="25" rx="4" fill="#6aaeff"/><text x="317.6" y="108" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">44%</text><text x="150" y="142" font-size="15" text-anchor="end" fill="#e6edf3">tem políticas</text><rect x="160" y="124" width="105" height="25" rx="4" fill="#6aaeff"/><text x="273.4" y="142" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">31%</text><text x="150" y="176" font-size="15" text-anchor="end" fill="#e6edf3">tem glossário</text><rect x="160" y="158" width="71" height="25" rx="4" fill="#fb8b8b"/><text x="239.39999999999998" y="176" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">21%</text><text x="150" y="210" font-size="15" text-anchor="end" fill="#e6edf3">mede qualidade</text><rect x="160" y="192" width="27" height="25" rx="4" fill="#fb8b8b"/><text x="195.2" y="210" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">8%</text><text x="200" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">órgãos no nível 3 ou acima</text></svg>
```

A sequência é o contrário da que os modelos costumam ensinar. Declarar decisões com dados é comum. Ter glossário e medir qualidade, que seriam a base, é raro. Há três explicações, e os dados não escolhem entre elas: os órgãos construíram o telhado antes da parede; o tema do alto é mais fácil de **declarar**, porque nenhum documento o desmente; ou a base não é tão necessária quanto se diz para as decisões que eles tomam.

A segunda explicação ganha um empurrão do caso inglês, em que a estratégia também foi a mais bem avaliada pela própria pessoa e a mais fraca na conta. O padrão, em dois países, sugere uma regra de leitura: **desconfie mais do tema em que é mais difícil alguém ser desmentido**. A regra é inferência desta aula.

## A nota prevê resultado? Os hospitais respondem de três modos
A terceira afirmação do pacote, a de que subir compensa, pode ser testada quando existe uma medida de resultado que não vem da mesma pessoa. A saúde tem as duas coisas: notas de maturidade digital e indicadores de hospital. Não é maturidade em dados, e é o parente mais próximo com bons estudos.

| Estudo | Quem deu a nota | O que achou |
|---|---|---|
| Inglaterra, 136 organizações, nota de 2016 | o próprio hospital | sem relação clara com mortalidade, reinternação ou complicações; relação com cuidado sem dano e com **mais** internações longas [@martin2019] |
| Estados Unidos, 1.026 hospitais, 2019 | questionário, com validação externa nos níveis altos | chance 3,25 vezes maior de nota melhor em segurança, comparando níveis 6 e 7 com nível 0 [@snowdon2024] |
| Inglaterra, 111 organizações, 2024/25 | o próprio hospital | associação modesta com eficiência, que depende das escolhas do modelo [@ercole2026] |

Três estudos, três respostas. Vale entender por que divergem.

**O que se compara.** O estudo americano compara o topo com a base e deixa o meio de fora, porque quase não havia hospitais nos níveis 1 a 5. Diferença entre extremos é maior do que diferença entre vizinhos. Ela não diz que passar do 2 para o 3 ajuda.

**Quem está no topo.** Hospital com dinheiro e boa gestão compra sistema e cuida bem. Os três são retratos de um momento. Nenhum acompanha o mesmo hospital subindo.

**Quem está por perto.** Entre os autores do estudo americano há pessoas ligadas à entidade que mantém o modelo e à que dá a nota de segurança. O artigo declara não haver conflito de interesses. Vale a informação, ao lado do resultado.

::: exemplo Uma correlação que se fabrica sozinha
O estudo inglês mais recente faz uma confissão útil. A correlação entre maturidade digital e eficiência era de 0,57. Parecia forte. Só que a própria maturidade havia entrado no modelo que **estimava** a eficiência. Quando a eficiência foi estimada sem ela, a correlação caiu para perto de 0,2 [@ercole2026, p. 1].

O erro que ele evitou é comum em relatórios de empresa. "As áreas mais maduras têm dados melhores" não informa nada se a qualidade dos dados é um dos itens da nota de maturidade. Antes de acreditar em uma relação, pergunte se os dois lados foram medidos separadamente.
:::

A mesma armadilha aparece no levantamento dos conselhos ingleses. Ele conclui que ter uma estratégia de dados e enfrentar menos barreiras ao compartilhamento são o que distingue os mais maduros: 80% do quinto superior têm estratégia, contra 13% do inferior [@lga2026, p. 53-54]. Só que as duas perguntas **fazem parte** da nota que definiu os quintos [@lga2026, p. 92]. Uma parte da diferença estava garantida antes de qualquer resposta. O achado pode ser verdadeiro, e essa tabela não o prova.

Em sistemas de análise de dados, o parente mais direto, David Raber, Felix Wortmann e Robert Winter avaliaram 92 organizações com 25 itens. A maioria ficou no nível 3, e as mais maduras relataram benefícios de negócio significativamente maiores [@raber2013]. Lemos o resumo. A palavra a sublinhar é *relataram*: se a mesma pessoa informa a maturidade e o benefício, quem é otimista em uma tende a ser otimista no outro.

Há ainda outro caminho, que troca o nível por uma prática precisa. Erik Brynjolfsson e Kristina McElheran usaram dados do censo dos Estados Unidos sobre fábricas para seguir uma coisa só: decidir com apoio de dados. Entre 2005 e 2010, a parcela que o fazia passou de 11% para 30%. Ela era maior em fábricas grandes, com tecnologia e pessoas mais escolarizadas, e os autores a descrevem como prática que *tende* a elevar a produtividade, com base em um estudo paralelo [@brynjolfsson2016]. Lemos o resumo. A pergunta deles tem resposta de sim ou não, e por isso dá para acompanhar uma amostra grande de fábricas. Uma nota geral de maturidade não permitiria.

## Pequenas organizações pedem outra lista
Khaled El Emam e Andreas Birk testaram a promessa central dos modelos de processo: capacidade maior, projeto melhor. Usaram avaliações feitas em vários países durante os testes da norma ISO/IEC 15504, com 32 a 45 projetos por processo avaliado. Em organizações com mais de 50 pessoas de tecnologia, a capacidade em projetar o software se associou a cinco das seis medidas de desempenho. Nas de até 50 pessoas, só a uma, cumprir prazos [@elemam2000, p. 2-3, 30].

Os autores não escolhem entre duas explicações: a medida pode não servir para organizações pequenas, ou a capacidade pode importar menos nelas. E deixam um alerta que vale para o campo inteiro: com tantos interesses em avaliar processos, relatos que não mostram eficácia podem acabar engavetados [@elemam2000, p. 54].

Uma cooperativa com quarenta pessoas de tecnologia está no lado fraco dessa evidência. Mais um motivo para cinco sinais em vez de oitenta perguntas.

## Escolher o próximo passo sem escada
Se a escada não está garantida, de onde vem o próximo passo? A resposta de [aula:crawl] é a **decisão parada**: suba a prática que destrava uma escolha. Os sinais acrescentam uma segunda regra, para quando nenhuma decisão está gritando.

Para cada sinal fraco, responda em uma linha: *o que de pior acontece se ele continuar fraco por um ano, e quanto custa mudá-lo?* Na cooperativa:

| Sinal | O pior em um ano | Custo do conserto |
|---|---|---|
| Acesso a dado pessoal, 0 | vazamento sem saber quem entrou | registrar acessos: semanas |
| Datas de erro, 0 | ninguém percebe que o conserto piorou | um campo no registro: horas |
| Definições, 1 | seis medidas saem com uma pessoa | uma tarde por medida |
| Donos, 1 | decisões param sem responsável | conversas com seis pessoas |

O campo de data vai primeiro porque custa horas e torna os outros visíveis. O acesso começa no mesmo dia, porque o dano é de outra ordem e atinge quem não escolheu correr o risco: os associados. Nenhuma das duas decisões precisou de um nível geral.

# quebre
## O zero escondido é um caso de um problema maior
A média de 2,25 apagou um zero. A primeira passada consertou o texto: o mais fraco primeiro, todas as notas à vista. Falta dizer por que a média falha ali e não falha sempre.

A média supõe **troca**: um ponto a mais em treino compensa um a menos em acesso. Entre donos e definições, a troca é discutível. Entre treino e acesso a dado pessoal, é falsa. Nenhuma quantidade de curso protege um associado cujo cadastro está aberto. Quando existe um item sem troca, ele sai da média e vira **condição**: ou está em ordem, ou o relatório começa por ele.

Trocar a média pela pior nota também não resolve tudo, e o teste disso está em [aula:crawl]. A regra que fica é mais modesta. Antes de resumir, pergunte de cada par de sinais: *um compensa o outro?* Se a resposta for não para algum par, não resuma.

## "Validado" quase sempre quer dizer "aprovado por colegas"
A palavra aparece na capa de muitos modelos, e carrega sentidos muito diferentes.

| O que se fez | O que ficou provado |
|---|---|
| Especialistas leram e gostaram | o modelo faz sentido para quem já pensa assim |
| Os itens variam juntos | as respostas são coerentes entre si |
| Dois avaliadores chegam à mesma nota | a régua é clara |
| A nota acompanha um resultado medido à parte | a nota informa algo sobre o mundo |
| Quem subiu de nível melhorou, e quem não subiu, não | subir talvez cause a melhora |

A maioria para na primeira linha ou na segunda. Um exemplo brasileiro mostra isso com transparência. Para validar o seu modelo de governança de dados, Luis Cardoso ouviu 46 profissionais da área. Todos concordaram que ele ajuda a definir estratégias de melhoria, e 97,8%, que é útil para diagnóstico [@cardoso2025, p. 56]. É um resultado honesto sobre **aceitação**. Nenhuma organização foi avaliada para ver se a nota prevê alguma coisa. Uma unanimidade dessas também avisa que a pergunta era de concordar.

A segunda linha engana mais, porque vem com estatística. O coeficiente alfa mede se os itens variam juntos. Na dissertação sobre segurança pública, o alfa das respostas aos trinta temas foi 0,66, e subiu para 0,96 quando elas foram agrupadas por estado e dimensão [@silva2026, p. 28-29]. O autor levanta duas hipóteses para o valor alto: as dimensões dependem umas das outras, ou existe um efeito da instituição que puxa todas as notas. Acrescentamos uma terceira: quando uma pessoa ou um grupo pequeno responde por tudo, o otimismo dela é comum a todas as respostas. Agrupar as mesmas respostas não cria informação nova.

Ele tira daí a conclusão que importa, e ela combina com esta aula: usar o modelo como **perfil**, e não como índice único [@silva2026, p. 29].

## A escada em que ninguém pisa no meio
Um modelo conhecido de maturidade de prontuário eletrônico em hospitais, o EMRAM, tem níveis de 0 a 7. No estudo americano, quase não havia hospitais do 1 ao 5. Os autores explicam: o hospital se avalia, tira 0 e só volta a responder quando chega ao 6 ou ao 7 [@snowdon2024]. Só nesses dois níveis há uma equipe que vai conferir no local.

Pense no que a escada virou. Os degraus existem no papel. Na prática, há "ainda não" e "tenho o selo". Quem lê "a maior parte está no nível 0" imagina hospitais parados. Muitos podem estar no caminho e sem motivo para responder.

A pergunta para qualquer modelo: **quem ganha o quê ao responder em cada nível?** Se só o topo dá prêmio, o meio some. Se o nível baixo dá verba, o baixo incha. A nota mede a prática misturada com o motivo de responder.

## O nível alto que não faz nada
Práticas podem estar todas presentes e não servir. Uma empresa fictícia de transporte tem comitê de dados mensal, glossário com 600 termos e donos nomeados para tudo. Os sinais de força 1, 2 e 3 dão positivo. Dirce faz mais duas perguntas. "Que decisão do comitê mudou alguma coisa?" Em doze atas, aprovação de ata anterior e apresentação de andamento. "Quem abriu o glossário este mês?" Três pessoas, todas da equipe que o escreve.

É o risco de qualquer lista, inclusive a desta aula. Quem sabe que será perguntado por atas produz atas. Os cinco sinais melhoram isso em parte, porque pedem uso em casos sorteados, e não resolvem de vez. O conserto é a troca prevista na decisão da aula: um sinal que ficou no máximo por três rodadas sai, e entra outro que ainda ensina algo. Por que a medida se estraga quando vira alvo é assunto de [aula:goodhart].

## A régua que muda no meio do caminho
Comparar a organização com ela mesma, ano a ano, é o conselho mais sensato sobre maturidade, inclusive nesta aula. Ele tem uma condição que costuma falhar: a régua precisa ser a mesma.

Os modelos são revisados, e com razão. O serviço inglês de saúde trocou as perguntas do seu questionário entre uma edição e outra, e o autor de um dos estudos citados escreve que o instrumento mudou demais para montar uma série comparável [@ercole2026, p. 4, 12]. Um gráfico de maturidade em três anos, com três versões do formulário, mostra também a história do formulário.

Com sinais, o cuidado é menor e continua necessário. Escreva a regra e guarde. Se mudar o que conta como prova, refaça a contagem anterior pela regra nova, ou comece outra linha no gráfico. E mantenha pelo menos um sinal intocado de uma rodada para outra, como ponto de apoio.

## O sinal que só vê o que deixa rastro
A segunda falha é do próprio método, e ele merece a crítica que faz aos outros. O sinal procura registro. O que não deixa registro some.

**O conhecimento que funciona sem papel.** Raí sabe as oito definições e responde a quem pergunta. Para a cooperativa, isso é um risco. Também é uma competência, e o zero no papel não a descreve.

**A equipe pequena que conversa.** Quatro pessoas na mesma sala resolvem um erro em dez minutos e não anotam. Exigir registro de tudo pode gastar mais do que o erro. O sinal justo ali é um só: *se essa pessoa faltar por um mês, o que para?*

**O trabalho de cuidado.** Explicar um número a quem tem medo dele, avisar com jeito que um relatório está errado. Nada disso aparece na ata, e muito do uso de dados depende disso.

::: limite Onde o sinal perde para o questionário
Um questionário bem feito alcança todas as áreas em uma semana, cobre temas que ninguém pensou em conferir e serve de convite para falar do assunto. O sinal é caro por tema e cego fora da lista. Quando a dúvida é "do que não estamos falando?", comece perguntando. Quando é "podemos confiar nesta resposta?", confira.
:::

## Comparar organizações pede um cuidado que quase ninguém toma
O relatório que diz "a sua empresa está abaixo do setor" move dinheiro. Além do problema de quem responde, tratado em [aula:crawl], há o do que se faz com a lista.

Na pesquisa sobre segurança pública, o autor havia combinado com o ministério que não identificaria os estados. Ele explica por quê: uma lista convidaria a comparações superficiais, que estigmatizam gestões e ignoram diferenças antigas de orçamento [@silva2026, p. 26-27]. O leitor perde uma informação que seria de interesse público. Os estados ganham um motivo para responder a verdade.

Não há resposta certa para os dois lados. Existe uma pergunta que ajuda: *a pessoa que lê a lista pode mudar alguma coisa com ela?* O cidadão que vota, talvez. A diretoria que compara a área de Otília com a de Raí, dificilmente: os trabalhos são diferentes, e cada nota traz uma faixa de sessenta pontos.

## Quem perde com a nota
**A área honesta.** Bete disse "não sei quanto demoro" e ficou com a pior nota. Se a consequência for cobrança, a próxima Bete responderá outra coisa. A primeira verba da cooperativa foi para ela, e isso vale mais do que qualquer discurso sobre transparência.

**Quem tem menos gente.** Registrar custa tempo. A área com duas pessoas aparece "imatura" ao lado da que tem quinze. Escreva o tamanho da equipe ao lado de cada sinal.

**Quem está no dado.** Associados não são ouvidos em nenhum modelo que lemos. O sinal de acesso é o único dos cinco que fala deles. Se só houver tempo para um sinal, é este.

**Quem responde.** Um formulário de trinta temas com cinco níveis cada um pede dias de alguém que já tinha trabalho. Some essas horas ao custo do diagnóstico antes de dizer que ele é gratuito.

# agora
## A visita de um dia, do convite ao mural
O roteiro serve para uma empresa de tamanho médio. Troque os temas à vontade e mantenha a ordem.

**Uma semana antes.** Escreva a régua e mande para as áreas. Diga quem confere, o que será pedido, o que será feito com o resultado e o que **não** será feito: não entra em avaliação de pessoas, não vira lista de classificação. Consiga essa promessa por escrito de quem poderia quebrá-la.

**Na véspera.** Peça as listas completas: todos os dados com dono, todas as medidas do painel, todos os erros do trimestre. Sorteie você, na frente de alguém da área. Uma planilha com números ao acaso serve.

**No dia.** Uma hora por tema. Comece por "me mostra o último". Escreva o que viu, com o endereço do registro. Se não acharem em dez minutos, anote "não achado" e siga. Não discuta a nota na hora.

**No fim do dia.** Leia as anotações com a área. Pergunte: "o que eu não vi e deveria ter visto?". Corrija o que for fato. O que for opinião entra como comentário da área, com o nome dela.

**Na semana seguinte.** Uma página por área: contagem, o que falta, o próximo passo, quem faz e quando se confere de novo. Nenhuma nota geral.

O custo é de cerca de um dia por área e meio dia de quem confere para escrever. Se passar disso, há temas demais.

## Perguntas que não entregam a resposta
O jeito de perguntar decide o que se ouve. A técnica da entrevista aberta, usada na pesquisa de gestão citada na parte "Linha a linha", se traduz bem para dados.

| Pergunta fechada | O que ela provoca | Pergunta aberta | O que escutar |
|---|---|---|---|
| "Vocês têm dono para os dados?" | "temos" | "Quando chega uma dúvida sobre este campo, o que acontece?" | um nome, ou uma volta pela empresa |
| "As definições estão documentadas?" | "estão" | "Onde eu descubro como este número é calculado?" | alguém abre um lugar, ou chama o Raí |
| "Os erros são corrigidos rápido?" | "são" | "Me conta do último erro, do aviso até o fim" | datas, ou "deixa eu lembrar" |
| "A direção usa os dados?" | "usa" | "Qual foi a última vez que um número mudou uma escolha?" | uma história, ou silêncio |
| "Quem sai perde o acesso?" | "perde" | "Quem foi a última pessoa a sair, e quando o acesso dela caiu?" | um registro |

As respostas da segunda coluna são quase todas verdadeiras para quem responde. A quarta coluna mostra a diferença entre ter a prática e ter a ideia da prática. Depois de cada pergunta aberta vem a frase de Dirce: "pode me mostrar?".

Deixe o silêncio trabalhar. Quem ouve "deixa eu lembrar" e espera costuma receber a resposta mais útil do dia.

## Uma página de resultado, preenchida
Este é o texto que a área de Bete recebeu. Os números são inventados.

| Campo | Texto |
|---|---|
| Tema | Correção de erros |
| O que olhamos | Os 6 erros relatados em agosto e setembro, todos |
| O que achamos | Hora do aviso: 0 de 6. Hora do conserto: 0 de 6. Causa anotada: 4 de 6 |
| O que isso quer dizer | Não dá para saber quanto tempo a correção leva. Não quer dizer que seja lenta |
| O que não olhamos | Erros que ninguém relatou |
| Comentário da área | "A causa a gente sempre anota, porque ajuda na próxima vez" |
| Próximo passo | Dois campos no registro, a partir de segunda-feira. Quem: Bete |
| Quando conferimos | Em 30 dias, os erros abertos desde então |

A quarta linha é a mais importante e a que mais falta nos relatórios. Ela separa o que foi visto do que alguém pode imaginar. A quinta diz o tamanho do escuro.

### O que dizer à diretoria em um minuto
A diretoria pediu uma nota geral. Uma fala possível, com os números da primeira passada:

"Olhamos 24 casos em três temas, e seis tinham registro. O mais urgente é a data dos erros: não havia nenhuma, e por isso ninguém sabe se estamos melhorando. O conserto custa um campo e começa segunda-feira. Donos e definições têm falhas que levam mais tempo, e trazemos um plano no mês que vem. Não demos uma nota geral porque ela esconderia o primeiro item."

A fala responde ao que uma diretoria costuma perguntar: qual é o tamanho do problema, o que vem primeiro, quanto custa, quando saberemos. Se alguém insistir na nota, ofereça a contagem: "um tema sem nenhum registro e dois com menos da metade".

## Sete perguntas para quem quer lhe vender uma avaliação
Uma avaliação externa pode valer o preço: olhar de fora, vocabulário comum, exigência de um regulador. Pergunte antes de assinar.

1. **Quem dá a nota, e com que evidência?** Se a resposta é "a sua equipe preenche", você está comprando um questionário.
2. **Dois avaliadores já deram nota ao mesmo caso?** Peça o quanto concordaram.
3. **De onde saiu a ordem dos níveis?** "Da nossa experiência" é uma resposta honesta. Trate como experiência.
4. **Que resultado foi medido fora do modelo?** Satisfação de quem contratou não conta.
5. **Quem está na média do setor?** Quantas organizações, de que tamanho, em que ano, e quem as convidou.
6. **Que nível você recomendaria para nós não alcançar?** Quem só sabe recomendar o de cima está vendendo a escada.
7. **O que fica conosco quando vocês saírem?** A régua, as listas e o jeito de repetir, de preferência.

A sexta é a melhor da lista. Uma pessoa que conhece o assunto responde com facilidade, e a resposta mostra se ela entendeu o que a sua empresa faz.

## Quando não usar sinais
**Quando a exigência é de fora.** Regulador ou contrato que pede um modelo específico: cumpra. Use os sinais para responder com verdade.

**Quando o problema já é conhecido.** Se todos sabem que o cadastro está duplicado, conserte. Um diagnóstico a mais é adiamento.

**Quando a direção não vai liberar nada.** Mostrar a uma área o que falta, sem tempo nem pessoa para resolver, gasta confiança. Combine antes uma reserva, mesmo pequena, para o primeiro conserto.

## Exercícios, da ficha à demonstração
::: exercicio 1. Sinal ou enfeite?
Classifique pela força da prova, de 0 a 5, e reescreva o mais fraco. (a) "Temos um catálogo de dados." (b) "Das 12 medidas da diretoria, 9 têm definição com data e dona." (c) "Em 8 incidentes sorteados, 5 tinham a hora do aviso." (d) "A equipe valoriza a qualidade."
:::
::: solucao
(d) é força 0, uma opinião. (a) é força 1, existe algo. (b) é força 2, com a vantagem de ter olhado as 12, sem sorteio. (c) é força 4, uso em casos sorteados. Reescrita possível de (d): "nos últimos 90 dias, 3 correções foram pedidas por quem não é da equipe de dados". Ela troca um sentimento por algo que se confere.
:::

::: exercicio 2. A faixa da outra área
Em outra visita, 9 de 10 casos tinham prova. A régua dá 3. Qual é a chance de a mesma área receber 2 na próxima rodada, se a proporção real for 90%?
:::
::: solucao
Nota 3 exige mais de 80%, ou seja, 9 ou 10 casos. A chance de 9 é $10 \times 0{,}9^9 \times 0{,}1 = 38{,}7\%$, e a de 10 é $0{,}9^{10} = 34{,}9\%$. Somam 73,6%. A chance de receber 2 ou menos é 26,4%. Uma área excelente "cai" de nível em uma rodada de cada quatro, sem ter mudado. Se a diretoria reage a cada queda, vai cobrar explicação do acaso.
:::

::: exercicio 3. A contradição mínima
Em um questionário com 150 áreas, 90 dizem que "os incidentes são analisados e geram melhorias". Em outra pergunta, 55 dizem registrar incidentes. Quantas, no mínimo, analisam o que não registram? E no máximo? O que você perguntaria a elas?
:::
::: solucao
No mínimo, $90 - 55 = 35$. No máximo, 90, se nenhuma das que registram afirmar que analisa. Para saber o número exato, é preciso cruzar as respostas de cada área, o que o relatório de totais não permite. Pergunta útil: "pode me mostrar a última análise?". Algumas mostrarão uma análise feita sobre um caso contado de memória, o que é melhor do que nada e pior do que parece.
:::

::: exercicio 4. A escada por acaso
Cinco práticas são independentes, e cada área tem cada uma com probabilidade 1/2. Que fração das áreas parecerá seguir a escada em uma ordem fixa? O que isso diz sobre encontrar 3 em 8?
:::
::: solucao
Há $2^5 = 32$ perfis igualmente prováveis. Os que seguem a escada são 00000, 10000, 11000, 11100, 11110 e 11111: seis. A fração é $6/32 = 18{,}75\%$. Em 8 áreas, espera-se 1,5 por acaso. A chance de 3 ou mais é de cerca de 18%. Encontrar 3 em 8 é um pouco mais do que o acaso daria e não serve de prova de que existe uma ordem. Quem defende um modelo em estágios deveria apresentar essa conta.
:::

::: exercicio 5. Misturar maturidade e resultado
Uma consultoria calcula a nota de maturidade como a média de três itens: donos, definições e qualidade dos dados. Depois mostra que a nota se correlaciona com a qualidade dos dados. Suponha os três itens independentes e com a mesma variância. Que correlação aparece sem nenhuma relação real?
:::
::: solucao
Sejam $X$, $Y$ e $Z$ os itens, com variância $\sigma^2$, e $N = (X+Y+Z)/3$. Então $\mathrm{Cov}(N, Z) = \sigma^2/3$ e $\mathrm{Var}(N) = 3\sigma^2/9 = \sigma^2/3$. A correlação é
$$ \frac{\sigma^2/3}{\sqrt{\sigma^2/3}\,\sqrt{\sigma^2}} = \frac{1}{\sqrt{3}} \approx 0{,}58 $$
Uma correlação de 0,58 nasce da construção da nota. É quase o valor que o estudo dos hospitais ingleses encontrou antes de separar as medidas, embora ali o caminho da mistura seja outro. O teste honesto tira a qualidade da nota e refaz a conta.
:::

## Um caso de qualificação: o selo e o orçamento
::: exercicio A rede de escolas técnicas
Uma rede fictícia com 14 escolas quer decidir onde investir uma verba de dados que dá para 4 escolas. A mantenedora tem três informações:

- um questionário de maturidade respondido pelas diretoras. Média da rede: 2,6 em 5. As escolas A, B e C têm as maiores notas, perto de 4; as escolas K, L e M, as menores, perto de 1,5;
- uma visita de um dia a seis escolas sorteadas: A, D, F, K, L e N. Em cada uma, sortearam-se 10 alunos e verificou-se se a frequência no sistema batia com o diário da professora. Resultado: A, 5 em 10; D, 9; F, 7; K, 8; L, 3; N, 8;
- uma consultoria que oferece o selo "nível 4" em 18 meses por um valor igual à verba inteira.

A frequência define o repasse de um programa de merenda. A diretora de K escreveu no questionário: "não confio nos nossos números". A mantenedora propõe investir nas quatro notas mais baixas. O que você recomenda?
:::
::: solucao
**O que os dados permitem.** O questionário e a visita discordam justamente nos extremos. A, com nota alta, acertou 5 em 10. K, com nota baixa, acertou 8. As faixas são largas: 5 em 10 vai de 19% a 81%, e 8 em 10, de 44% a 97%. Não dá para dizer que K é melhor que A. Dá para dizer que o questionário **não serve** para escolher entre elas. L é a única em que as duas fontes concordam.

**O que a frase de K significa.** Quem confere com rigor conhece os próprios erros. A nota baixa pode ser sinal de cuidado. Investir "nas mais baixas" premiaria L com razão e trataria K como atrasada. Deixar A de fora por ter nota alta esconderia um problema que afeta comida.

**Uma recomendação defensável.** Separar a decisão em duas. Primeiro, o que não pode esperar: conferir a frequência nas 14 escolas, porque ela decide a merenda. Usar o mesmo sinal, com mais alunos: 30 por escola dão uma faixa de cerca de 18 pontos para cada lado. Custa dias, e não a verba. Segundo, a verba: L já entra. As outras três vagas esperam o resultado, com um critério escrito antes, por exemplo, as escolas com mais alunos afetados por erro de frequência, e não as de pior porcentagem.

**A outra resposta defensável.** Investir já em L e K, porque pediram ajuda, e usar as duas como lugar de aprendizado. A favor: quem admite o problema costuma aproveitar o apoio. Contra: K acertou 8 em 10, e o dinheiro pode render mais em outra escola. Quem escolhe isso precisa dizer que está apostando na disposição, e não na necessidade.

**O selo.** Recusar agora. Dezoito meses e a verba inteira compram uma nota, e a pergunta da frequência fica sem resposta. Se um financiador exigir o selo, a conta muda.

**Critérios de correção.** Nota alta para quem nota que as fontes discordam nos extremos, trata as faixas, liga a frequência à merenda e separa o urgente do investimento. Nota média para quem escolhe as piores da visita e esquece as oito escolas que ninguém visitou. Nota baixa para quem tira a média do questionário com a visita ou compra o selo para "elevar a rede".
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** A distância entre a nota declarada e a prova é maior em temas que ninguém consegue desmentir?

**Método.** Em dez organizações, peça a nota de cinco temas a quem responde por eles. Na semana seguinte, confira os mesmos temas com registros sorteados. Antes de tudo, dois juízes classificam cada tema pela facilidade de ser desmentido. Compare a distância nos temas fáceis e nos difíceis, dentro de cada organização.

**Dado.** Cinquenta pares de nota e contagem, e as duas classificações dos juízes.

**Ameaças.** A régua que transforma contagem em nota é sua, e outra régua daria outra distância: publique as contagens. Organizações que aceitam a visita são mais abertas do que as outras. E a pessoa que se deu a nota pode arrumar os registros durante a semana: peça só o que é anterior ao convite.

# lembrar
## O que está firme e o que é aposta
**Demonstrado.** Sem uma escada verdadeira, a nota não revela o perfil. Perto da borda da régua, a nota de uma amostra pequena é um sorteio. Duas afirmações de um mesmo questionário impõem um número mínimo de contradições. Uma nota se correlaciona com qualquer coisa que faça parte dela.

**Medido, com limites conhecidos.** Autoavaliações ordenam organizações dentro de um tema e trocam a ordem entre temas, no caso inglês. Práticas de gestão com nota dada por gente de fora andam com desempenho, e um experimento apoia a causa. Capacidade de processo se liga a desempenho em organizações maiores, e pouco nas menores.

**Em disputa.** Se maturidade digital melhora resultado de hospital. Três estudos, três respostas, todos retratos de um momento.

**Aposta desta aula.** Que cinco sinais conferidos em um dia ajudam mais a escolher o próximo passo do que oitenta perguntas. Não encontramos, nesta busca, um estudo que tenha comparado os dois caminhos em dados. A aposta se apoia em pedaços: o valor da nota externa, a fraqueza da comparação entre temas e o custo menor.

## Debates que continuam
::: debate A nota faz mal ou a nota é usada mal?
**Em defesa da nota.** Uma diretoria com trinta assuntos não lê perfis. O número abre a porta, garante verba e cria uma data para voltar ao tema. Sem ele, dados ficam fora da pauta.

**Contra.** O número que abre a porta decide o que entra por ela. Vira meta, e a organização passa a produzir nível em vez de prática.

**O que separaria as duas posições.** Acompanhar organizações que receberam só o perfil e outras que receberam perfil e nota, e ver em qual grupo os consertos aconteceram. Até lá, uma saída barata é dar à diretoria um número **de sinais em ordem**, como "3 de 5", com o nome dos dois que faltam.
:::

::: debate Um modelo nacional ajuda?
**A favor.** O modelo federal brasileiro dá vocabulário comum a 238 órgãos, é público, é gratuito e pede evidência. Sem ele, nenhuma das contas desta aula seria possível.

**Contra.** Trinta temas iguais para uma universidade e para uma agência reguladora supõem uma necessidade igual. Oito em cada dez órgãos se deram nível 1 em dados geoespaciais [@sisp2026, p. 94]. Muitos talvez não tenham nenhum mapa para governar, e o formulário não distingue "não faz" de "não precisa".

**Uma melhoria pequena.** Acrescentar a cada tema a opção "não se aplica, porque". A segunda metade da frase é a que informa.
:::

## Perguntas em aberto
::: aberto Subir de nível melhora alguma coisa em dados?
Os estudos que lemos comparam organizações diferentes no mesmo momento. **Como investigar:** o autodiagnóstico federal é anual. Com os mesmos órgãos por três ou quatro anos, dá para ver se quem subiu em qualidade de dados passou a ter menos correções em bases públicas, medidas de fora. **Dado:** respostas por órgão, que o relatório de totais não traz, e o histórico das bases abertas. **Ameaça:** quem sobe pode estar melhorando em tudo ao mesmo tempo. E o instrumento muda de um ano para o outro, problema que impediu o estudo inglês de montar uma série [@ercole2026, p. 12].
:::

::: aberto Existe uma ordem de adoção em dados?
O método de Rasch permite testar. **Como investigar:** aplicar às respostas por órgão nos trinta temas e verificar se a ordem de dificuldade é a mesma em universidades, institutos e ministérios. **Mudaria a conclusão desta aula** encontrar a mesma ordem em todos os grupos, com poucas exceções: a escada passaria de costume a achado, ao menos como descrição. **Ameaça:** responder tudo no mesmo tom produz uma ordem aparente.
:::

::: aberto Quanto a promessa de não punir muda a resposta?
A dissertação sobre segurança pública prometeu sigilo e obteve notas mais altas do que o autodiagnóstico federal. A diferença pode vir de muitas causas. **Como investigar:** em uma organização grande, sorteie metade das áreas para receber o convite com a promessa escrita e metade com o convite habitual, e compare as notas com a prova. **Ameaça:** as áreas conversam entre si. **Ética:** as duas versões precisam ser verdadeiras.
:::

## Leve isto para a segunda-feira
Escolha uma prática de dados que a sua área diz ter. Uma só.

- Escreva o sinal em uma frase que comece com "a última vez que".
- Sorteie cinco casos, ou olhe todos, se forem poucos.
- Conte quantos têm registro. Escreva "x de 5", sem porcentagem.
- Se a contagem foi zero, você achou por onde começar.
- Se foi cinco, escolha um sinal mais difícil: o uso mudou alguma decisão?

Depois responda, com sinceridade, que nota você teria dado antes de olhar. A distância entre as duas é a parte da aula que ninguém pode ensinar no seu lugar.
