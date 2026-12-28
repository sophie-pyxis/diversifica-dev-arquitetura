# ideia
## Um sistema fora do ar para; um dado errado continua trabalhando
Quando o site da cooperativa cai, todo mundo percebe, porque a tela não abre. Quando os quilos entram como litros, a tela abre. O painel atualiza na hora certa, a previsão roda, o pedido de ração sai. **Nada parou, e esse é o problema.**

A revisão depois de um incidente em geral, sem caça a culpados, já tem as suas aulas: [aula:posmortem] conduz a análise e [aula:aposincidente] conta o que houve a quem não estava lá. Esta aula trata do que muda quando a falha é um número. São quatro diferenças, e cada uma tira do lugar um hábito da revisão comum.

| | Serviço parado | Número errado |
|---|---|---|
| Quem avisa | A própria falha | Alguém que estranha, às vezes meses depois |
| Quando termina | Quando o serviço volta | Quando a última decisão tomada com ele foi revista |
| Quem foi atingido | Quem tentou usar naquela hora | Quem usou, copiou ou recebeu de quem copiou |
| O que se conserta | O serviço | O valor, o processo **e** o que foi feito com o valor |

A segunda linha é a que mais custa. Para a tabela de Breno, o incidente acaba na sexta às dez da manhã, com os quilos corrigidos. Para Ivone, ele acaba quando a segunda entrega de ração for ajustada. Para os animais, quando a ração chegar.

::: definicao Incidente de dado, nesta aula
Um valor que foi publicado como confiável, não era, e **pôde ser usado** nesse intervalo. Ele se encerra quando três dívidas estão pagas: com quem decidiu, com o registro e com o processo.
:::

A definição é da aula. A expressão "pôde ser usado" está ali de propósito. Um erro apanhado antes de sair é um quase erro: merece uma linha no caderno e um elogio a quem conferiu.

## Três dívidas, com três credores
**Com quem decidiu.** Ivone comprou a menos. Ela precisa saber a tempo de fazer algo, e em palavras que sirvam para o trabalho dela.

**Com o registro.** Alguém, em junho, vai comparar março com fevereiro. O valor errado, o valor certo e a hora da troca precisam estar guardados, ou essa pessoa descobrirá uma queda que não existiu.

**Com o processo.** O campo se chamava "volume", sem unidade. Enquanto se chamar assim, o erro volta com outra pessoa no teclado.

As três costumam ser pagas em ordem inversa de importância para quem sofreu. O valor é trocado primeiro, porque é o que Breno sabe fazer. O processo vem depois, porque há reunião marcada. Quem decidiu fica por último, ou fica sem saber.

```svg alt="Uma linha do tempo com cinco momentos: entrou, perceberam, avisaram, corrigiram, reviram a decisão. Uma chave cobre até corrigiram, com o nome fim para a tabela; outra cobre tudo, com o nome fim para quem usou" legenda="Compare o comprimento das duas chaves. A maioria das revisões mede a de cima. A última bolinha só aparece se alguém perguntar a quem usou."
<svg viewBox="0 0 400 204" font-family="system-ui"><rect width="400" height="204" fill="#0f1419"/><path d="M36 104H280" stroke="#6aaeff" stroke-width="4"/><path d="M280 104H358" stroke="#facc15" stroke-width="4" stroke-dasharray="7 5"/><circle cx="36" cy="104" r="9" fill="#0f1419" stroke="#fb8b8b" stroke-width="3.5"/><circle cx="120" cy="104" r="9" fill="#0f1419" stroke="#6aaeff" stroke-width="3.5"/><circle cx="200" cy="104" r="9" fill="#0f1419" stroke="#6aaeff" stroke-width="3.5"/><circle cx="280" cy="104" r="9" fill="#0f1419" stroke="#6aaeff" stroke-width="3.5"/><circle cx="358" cy="104" r="9" fill="#0f1419" stroke="#facc15" stroke-width="3.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M36 104H358"/></circle><text x="30" y="84" font-size="15" text-anchor="start" fill="#fb8b8b">entrou</text><text x="120" y="138" font-size="15" text-anchor="middle" fill="#e6edf3">perceberam</text><text x="200" y="84" font-size="15" text-anchor="middle" fill="#e6edf3">avisaram</text><text x="280" y="138" font-size="15" text-anchor="middle" fill="#e6edf3">corrigiram</text><text x="392" y="70" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">reviram</text><text x="392" y="88" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">a decisão</text><path d="M36 40V30H280V40" fill="none" stroke="#6aaeff" stroke-width="2"/><text x="158" y="22" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">fim para a tabela</text><path d="M36 156V168H358V156" fill="none" stroke="#facc15" stroke-width="2"/><text x="197" y="190" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">fim para quem usou</text></svg>
```

## Cinco jeitos de um dado estar errado, e quem costuma perceber cada um
"O número está errado" cobre defeitos que se comportam de modos distintos. Vale nomeá-los na primeira meia hora, porque o tipo diz quem foi atingido e que conferência procurar. Os casos reais da tabela são contados na parte "Quebre de propósito".

| Defeito | Como ele aparece | Caso real | Quem costuma perceber |
|---|---|---|---|
| **Valor** trocado | Tudo no lugar, com a unidade ou a conta errada | A sonda de Marte | Quem compara com outra medida |
| **Ausência** | Linhas que não entraram; o total parece um pouco baixo | O câmbio do Banco Central | Quem conta o que deveria ter chegado |
| **Tempo** | Valor certo, de outra data | As notas de crédito da Equifax | Quem conhece um caso particular |
| **População** | Conta certa, sobre o grupo errado | A pesquisa do IBGE | Quem conhece o assunto e estranha o resultado |
| **Aprendizado** | A tabela já foi corrigida, e o modelo não | Os anúncios da Unity | Quem mede o resultado, semanas depois |

O segundo é o mais traiçoeiro. Um valor absurdo chama atenção. Uma linha que falta não chama, porque não há nada para olhar. Se a sua lista de conferências só examina o que chegou, ela é cega a todos os casos em que o problema foi o que **não** chegou.

## Avisar quem recebeu já é lei, em um caso
A ideia de seguir o número até quem o recebeu não é gentileza inventada por quem gosta de processo. Quando o dado é de uma pessoa, a Lei Geral de Proteção de Dados a transforma em obrigação.

A lei garante ao titular dados exatos e atualizados, conforme a necessidade do uso [@lgpd, art. 6º, V]. Dá a ele o direito de pedir a correção do que está incompleto, inexato ou velho [@lgpd, art. 18, III]. E então vem o parágrafo que interessa aqui: quem corrigiu **deve informar, de imediato, aqueles com quem compartilhou o dado**, para que repitam a correção, salvo quando isso for comprovadamente impossível ou exigir esforço desproporcional [@lgpd, art. 18, § 6º].

Repare na engenharia escondida na frase. Só consegue cumpri-la quem sabe com quem compartilhou. A folha de ligações da cooperativa deixa de ser capricho e vira condição para obedecer à lei. O alcance exato em um caso concreto é assunto para quem cuida do jurídico e para o encarregado de dados.

As estatísticas públicas chegaram ao mesmo lugar pela confiança, e não pelo direito individual. O código britânico pede que os usuários sejam avisados prontamente dos erros, e que a correção explique **tamanho, natureza, causa e impacto** [@ons2025carta]. São quatro palavras que cabem em um cartão. A parte "Linha a linha" as usa para escrever o aviso.

## A comida resolveu a mesma dificuldade com uma regra de um passo
A analogia da padaria tem uma lei por trás. No Brasil, a Resolução 655 da Anvisa, de 2022, trata do recolhimento de alimentos. Vale lê-la com o volume diário na cabeça, porque três ideias dela servem quase sem tradução.

**Cada um conhece o vizinho.** Nenhuma empresa precisa saber o caminho inteiro. Cada uma guarda quem lhe entregou e a quem entregou, com contato, lote e data [@rdc655, art. 6º e 7º]. Seguindo de vizinho em vizinho, chega-se ao fim. Para dados: cada tabela sabe de quem lê e quem a lê. O desenho completo é montado no dia, com pedaços que alguém mantém.

**O plano e a mensagem existem antes.** Toda empresa precisa ter um plano de recolhimento, com os responsáveis e com o **modelo da mensagem de alerta** já escrito [@rdc655, art. 4º]. Ninguém redige bem com o telefone tocando.

**Primeiro se segura, depois se investiga.** O recolhimento implica suspender de imediato a venda do lote, em todas as empresas da cadeia [@rdc655, art. 10]. A tarja no painel é isso: ela para o uso enquanto a causa é procurada.

A regra traz também um limite que ajuda a pensar. Ela trata de **lotes**. Quando um lote é ruim, retira-se o lote, e não a marca inteira. Um dado sem lote, em que não se sabe quais linhas vieram de qual carga, obriga a desconfiar de tudo.

## Os vizinhos
| Pergunta | Onde está |
|---|---|
| Dois números discordam, e nenhum está errado? | [aula:conflitonumero] |
| Os dados chegam no prazo e inteiros? | [aula:metricadado] |
| O que escrever na primeira hora? | [aula:primeirahora] |
| A causa já conhecida virou um registro com dono? | [aula:itil] |
| Como desenhar um processo em que o erro não cabe? | [aula:poka] |
| Por que Breno quase consertou calado? | [aula:mamensageiro] |
| Vazou dado pessoal? | [aula:lgpdregistro] |

Aqui ficam quatro trabalhos: achar quem usou, avisar de um jeito que mude o que a pessoa faz, guardar os dois valores, e perguntar o que deixou o número parecer certo.

# imagine
## O pão entregue ensina quase tudo, menos o que acontece com quem comeu
**Onde acerta.** Fazer outra fornada não alcança a escola. A padaria precisa de uma lista de entregas, e a lista precisa existir **antes** do dia ruim. A terceira parte, os dois potes iguais, também está certa: quem trocou o sal foi enganado pela prateleira.

**Onde engana.** Pão tem fim. A escola serviu, acabou. Um número é copiado sem se gastar. A escola pode mandá-lo a outras dez, que nunca ouviram falar da padaria. E o gosto do açúcar avisa na primeira mordida. O litro no lugar do quilo tem o mesmo gosto.

**O que esconde.** A história termina no telefonema. Falta o que a merendeira faz com a notícia. Ela pode jogar o pão fora, se ainda não serviu. Se já serviu, "o pão estava errado" só a deixa preocupada. A pergunta que o padeiro deveria fazer é outra: "o que você já fez com ele, e em que posso ajudar?".

# preveja
## Prevemos que a correção alcança quem usou o erro
"Já corrigimos na origem" soa como fim de assunto. Existe um lugar onde se pode medir, há décadas, o que acontece com um resultado depois de declarado errado: os artigos científicos retratados. A retratação é pública, permanente e feita para ser vista.

Tzu-Kun Hsiao e Jodi Schneider analisaram 7.813 artigos retratados da área biomédica e o que se escreveu ao citá-los. Em 13.252 citações feitas **depois** da retratação, só 722, ou 5,4%, mencionavam que o artigo tinha sido retirado. O modo de citar quase não mudou [@hsiao2021]. Um caso acompanhado por onze anos mostra o detalhe: 96% das citações posteriores não diziam nada sobre a retratação, e as autoras encontraram 23 possíveis passagens do erro para uma **segunda geração** de artigos, que citavam quem o citou [@schneider2020].

É a compra de ração em outra roupa. Quem está no segundo passo não tem como desconfiar, porque nunca viu o primeiro.

## Prevemos que um aviso direto resolve
Talvez faltasse avisar cada pessoa. Alison Avenell e colegas testaram isso por sorteio. Vinte e sete ensaios clínicos tinham sido retratados. Oitenta e oito revisões e guias de tratamento os usavam como prova, e, em metade, a conclusão provavelmente mudaria sem eles. O grupo escreveu aos autores de 86, com até três mensagens, variando quem recebia [@avenell2022].

| Um ano depois | Resultado |
|---|---|
| Responderam | 44 de 86, ou 51% |
| Escrever a três autores, e não a um | Mais respostas: 62% contra 40% |
| Publicaram alguma correção | 9 |
| O tamanho do provável estrago influenciou a resposta ou a ação? | Não |

As porcentagens da segunda linha vêm do resumo apresentado pelo mesmo grupo em congresso [@avenell2022congresso]. A última linha é a mais dura. Seria de esperar que quem tem mais a corrigir se mexesse mais. Não foi o que ocorreu. As autoras e os autores concluem que o aviso por mensagem é insuficiente, e pedem que o trabalho afetado fique **marcado**, à vista de quem o abrir, até alguém resolver [@avenell2022].

::: limite O que uma revista científica não tem em comum com uma cooperativa
Corrigir um artigo exige reabrir um trabalho antigo e admitir o problema em público, sem patrão que peça. Na empresa, a decisão é recente e a pessoa atende o telefone. O número de 9 em 86 não se transporta. A lição que levamos, e é inferência desta aula, tem duas partes: resposta não é ação, e o aviso precisa morar **no dado**, além de sair por mensagem.
:::

## Prevemos que admitir destrói a confiança
Breno queria consertar calado. O medo dele tem estudos dos dois lados.

**A favor de admitir.** Marlene Altenmüller e colegas mostraram a pessoas leigas um pesquisador falando de um achado antigo seu. Quando ele reconhecia fraquezas e prometia mudar o método, a confiança não caiu. Quem perdeu confiança foi a versão que **não duvidava de nada**, em comparação com um grupo que não ouviu nada sobre o assunto [@altenmuller2021]. E prometer uma mudança concreta ajudou.

**Contra a ilusão de que não custa.** Sarah Kreps e Douglas Kriner disseram a parte de seus participantes, em 2020, que uma previsão de mortes por covid tinha **dobrado** em relação à do mês anterior. O apoio à ciência em geral caiu cerca de um décimo de desvio-padrão. Dar logo de início uma faixa larga também custou, e um pouco mais [@kreps2020].

**Um caso em que esconder funcionou, no curto prazo.** Rebecca Files, Edward Swanson e Senyo Tse compararam empresas que precisaram refazer balanços. As que puseram a notícia no título do comunicado perderam 8,3% de valor em três dias. As que a deixaram no fim, perto das notas, 1,5%. E foram menos processadas [@files2009].

Os três resultados convivem. Corrigir tem um preço pequeno e imediato. Esconder pode poupar esse preço por alguns dias. O estudo dos balanços não mede o que acontece quando alguém descobre, e o caso da cooperativa tem um agravante: Ivone trabalha no corredor ao lado e vai receber menos ração do que precisa.

## Prevemos que erro pequeno custa pouco
Um erro de dez vezes no leite seria visto antes do café. O de 3% viveu pouco mais de três dias. O tamanho do erro age duas vezes: aumenta o estrago por dia e aumenta a chance de alguém notar.

::: teorema O erro pequeno não custa menos que um piso
Suponha que um erro de tamanho $x$ cause um estrago $x$ por dia e que, a cada dia, alguém o perceba com probabilidade $1 - e^{-x/a}$, em que $a$ mede o quanto as pessoas são difíceis de espantar. O estrago total médio é $\dfrac{x}{1 - e^{-x/a}}$, e ele é sempre maior que $a$, por menor que seja $x$.
:::

::: demonstracao
O número médio de dias até alguém perceber é o inverso da probabilidade diária. Multiplicado pelo estrago por dia, dá a fórmula. Para todo $u > 0$ vale $1 - e^{-u} < u$. Com $u = x/a$, o denominador é menor que $x/a$, e a fração é maior que $x \div (x/a) = a$.
:::

Quando $x$ encolhe, o estrago total não vai a zero. Ele se aproxima de $a$, porque o erro minúsculo vive muito. O modelo foi reduzido ao mínimo de propósito, e a forma da curva de espanto é suposição nossa. A direção tem apoio nos casos adiante: o erro que sobreviveu quinze meses mexia em 2% do total. **A pergunta "por que ninguém viu?" costuma ter a resposta "porque era pequeno", e não "porque foram desatentos".**

## Prevemos que o número certo apaga o errado
Quem planejou a semana com 9.800 quilos continua com 9.800 na cabeça. Nathan Walter e Riva Tukachinsky juntaram 32 estudos, com 6.527 pessoas, sobre informações falsas desmentidas. Em média, um resto da influência permanece, e ele é pequeno. A correção funciona melhor quando vem **de quem deu a informação errada**, quando é coerente e quando demora pouco. Funciona pior se o erro foi repetido muitas vezes [@walter2019].

Três instruções saem daí. Breno assina o aviso, e não "a área de dados". O aviso explica por que o valor antigo parecia plausível, para que a história nova feche. E cada dia de painel no ar é uma repetição a mais.

# rodar
## Quem foi atingido é uma pergunta de caminho
A folha de ligações da primeira passada é um desenho de pontos e setas. Uma seta de $A$ para $B$ quer dizer "$B$ usa $A$". Procurar quem precisa de aviso é andar pelas setas até não haver aonde ir.

::: teorema Quem está fora dos caminhos está a salvo, desde que o desenho esteja completo
Suponha que cada saída seja calculada somente a partir das entradas desenhadas. Se não existe caminho da tabela errada até uma saída $S$, então $S$ tem o mesmo valor que teria sem o erro.
:::

::: demonstracao
Ordene as saídas de modo que cada uma venha depois das suas entradas; isso é possível porque o desenho não tem ciclos. Considere as que não são alcançadas pelo erro, nessa ordem. A primeira não tem entrada alcançada, porque, se tivesse, haveria um caminho até ela. Suas entradas são, portanto, iguais nos dois mundos, com e sem erro, e o resultado também. Suponha que valha para todas as anteriores. As entradas da próxima não alcançada são não alcançadas também, logo iguais nos dois mundos, e ela sai igual.
:::

É isso que autoriza deixar a folha de pagamento em paz. E o teorema avisa onde está o perigo: **desde que o desenho esteja completo**. O programa mostra o que muda quando se acrescenta à folha o que as pessoas contam ao telefone.

```python rodar
def quem_foi_atingido(origem, ligacoes):
    vistos, fila = set(), [origem]
    while fila:
        ponto = fila.pop(0)
        for destino in ligacoes.get(ponto, []):
            if destino not in vistos:
                vistos.add(destino)
                fila.append(destino)
    return sorted(vistos)


folha = {
    "volume diário": ["painel de rotas", "previsão"],
    "previsão": ["compra de ração"],
}
contado = {
    "painel de rotas": ["planilha da Zuleide"],
    "planilha da Zuleide": ["conta do transportador"],
    "volume diário": ["mensagem ao conselho"],
}
todas = {p: folha.get(p, []) + contado.get(p, []) for p in {**folha, **contado}}

oficial = quem_foi_atingido("volume diário", folha)
completa = quem_foi_atingido("volume diário", todas)
print("pela folha:", len(oficial))
print("perguntando às pessoas:", len(completa))
for nome in completa:
    if nome not in oficial:
        print("  faltava:", nome)
```

Metade dos atingidos não estava na folha. Um deles, a conta do transportador, sai da cooperativa: é dinheiro pago a outra empresa, calculado por uma planilha que copiou o painel. Os nomes são inventados. O padrão deve lhe parecer familiar.

```svg alt="Rede de seis usos a partir do volume diário. Setas cheias levam ao painel, à previsão e à compra de ração. Setas tracejadas levam à planilha, à conta do transportador e à mensagem ao conselho" legenda="Setas cheias estão na folha. Tracejadas só aparecem quando alguém pergunta para quem o número foi passado. Metade da rede é tracejada."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><rect x="130" y="12" width="140" height="38" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="200.0" y="37" font-size="15" text-anchor="middle" fill="#e6edf3">volume diário</text><path d="M160 50V70H76V84" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M76 94l-6 -10h12z" fill="#6aaeff"/><path d="M200 50V84" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M200 94l-6 -10h12z" fill="#6aaeff"/><path d="M240 50V70H326V84" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M326 94l-6 -10h12z" fill="#facc15"/><rect x="10" y="94" width="132" height="38" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="76.0" y="119" font-size="15" text-anchor="middle" fill="#e6edf3">painel de rotas</text><rect x="152" y="94" width="96" height="38" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200.0" y="119" font-size="15" text-anchor="middle" fill="#e6edf3">previsão</text><rect x="260" y="94" width="132" height="38" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="326.0" y="119" font-size="15" text-anchor="middle" fill="#e6edf3">conselho</text><path d="M76 132V156" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M76 166l-6 -10h12z" fill="#facc15"/><path d="M200 132V156" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M200 166l-6 -10h12z" fill="#6aaeff"/><rect x="16" y="166" width="120" height="38" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="76.0" y="191" font-size="15" text-anchor="middle" fill="#e6edf3">planilha</text><rect x="146" y="166" width="136" height="38" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="214.0" y="191" font-size="15" text-anchor="middle" fill="#e6edf3">compra de ração</text><path d="M76 204V228" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M76 238l-6 -10h12z" fill="#facc15"/><rect x="10" y="238" width="132" height="38" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="76.0" y="263" font-size="15" text-anchor="middle" fill="#e6edf3">transportador</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M160 50V70H76V238"/></circle><path d="M176 250H216" stroke="#6aaeff" stroke-width="3"/><text x="226" y="255" font-size="15" text-anchor="start" fill="#6aaeff">na folha</text><path d="M176 274H216" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><text x="226" y="279" font-size="15" text-anchor="start" fill="#facc15">só perguntando</text></svg>
```

## Estar no caminho não quer dizer ter decidido errado
O teorema dá uma direção só. Quem está fora está a salvo. Quem está dentro **pode** ter sido atingido. O erro da cooperativa é de uma espécie bem-comportada: todos os valores saíram divididos por 1,03. Isso permite dizer, antes de telefonar, quais decisões continuam boas.

::: teorema Um erro que multiplica tudo pelo mesmo número preserva a ordem e as partes
Sejam $x_1, \dots, x_n$ os valores corretos, positivos, e $c\,x_1, \dots, c\,x_n$ os publicados, com $c > 0$. Então a ordem do maior para o menor é a mesma, e a parte de cada um no total também. Uma comparação com um limite fixo $T$ só pode mudar de lado se o valor correto estiver entre $T$ e $T/c$.
:::

::: demonstracao
Se $x_i > x_j$, então $c x_i > c x_j$, porque $c$ é positivo: a ordem fica. A parte de cada um é $c x_i / \sum_k c x_k = x_i / \sum_k x_k$: o $c$ se cancela. Quanto ao limite, no caso $c < 1$, a conclusão muda quando $x_i > T$ e $c x_i \le T$, isto é, quando $T < x_i \le T/c$. Para $c > 1$, o intervalo se inverte: $T/c < x_i \le T$. Fora dele, os dois lados concordam.
:::

Agora a lista de telefonemas ganha prioridade. Os números são inventados.

| Quem usou, e para quê | O que o erro fez | Precisa agir? |
|---|---|---|
| Zuleide: qual fazenda visitar primeiro | Nada, a ordem é a mesma | Não; avisar por escrito |
| Conselho: cada rota representa que parte do total | Nada, as partes são as mesmas | Não; corrigir a mensagem |
| Rotas: cabe no caminhão de 10.000 kg? | 9.800 publicados são 10.094 de verdade | **Sim, hoje**: o caminhão sai acima do limite |
| Ivone: 1 kg de ração para cada 3 kg de leite | 2.000 kg pedidos por dia, quando eram 2.060 | **Sim, antes da segunda entrega** |
| Transportador: pagamento por quilo | Recebeu 3% a menos | **Sim, com dinheiro** |

O caso mais perigoso é o do caminhão, e ele fica em cima de um limite. Três por cento é um erro que ninguém vê em um gráfico. Entre 9.709 e 10.000 quilos publicados, ele troca "não cabe" por "cabe".

Há uma quarta comparação, que engana quem olha para trás: **antes contra depois**. Até domingo, os números estavam certos. Na segunda, passaram a sair divididos por 1,03. O gráfico mostra uma queda de 2,9% no dia 2 de março, sem que uma vaca tenha mudado de hábito. Alguém pode já ter explicado essa queda com o calor.

```svg alt="Gráfico de linha do leite por dia. A linha certa, tracejada, segue reta. A linha publicada acompanha até domingo, desce um degrau na segunda-feira e volta a subir na sexta" legenda="O degrau nasceu na carga, e não na fazenda. Se a correção apagar o histórico, a linha volta a ser reta e ninguém saberá por que março teve uma reunião sobre o calor. Desenho ilustrativo."
<svg viewBox="0 0 400 206" font-family="system-ui"><rect width="400" height="206" fill="#0f1419"/><path d="M40 24V170H384" fill="none" stroke="#64748b" stroke-width="2"/><path d="M44 70H376" stroke="#34d399" stroke-width="3" stroke-dasharray="8 5"/><path d="M44 74H160V122H296V74H376" fill="none" stroke="#fb8b8b" stroke-width="4"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M44 74H160V122H296V74H376"/></circle><text x="228" y="58" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">o leite de verdade</text><text x="228" y="146" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">o que foi publicado</text><text x="228" y="112" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">−2,9%</text><text x="100" y="192" font-size="15" text-anchor="middle" fill="#a9b7c6">domingo</text><text x="180" y="192" font-size="15" text-anchor="middle" fill="#a9b7c6">segunda</text><text x="300" y="192" font-size="15" text-anchor="middle" fill="#a9b7c6">sexta</text></svg>
```

Quantos dos que estão no caminho costumam precisar rever alguma coisa? Um caso medido dá uma ideia. Avenell e colegas examinaram 68 publicações, entre revisões, guias e ensaios, que citavam doze estudos depois retratados. Refeitas sem eles, 13 provavelmente mudariam de conclusão, 8 ficavam em dúvida e as outras 47 seguiam de pé. Dois anos depois, só **uma** das 68 parecia ter sido reavaliada [@avenell2019]. É outro mundo, e a proporção não vale para uma cooperativa. As duas metades da notícia, sim: a maioria dos atingidos não precisa mudar nada, e descobrir quem precisa é um trabalho que ninguém faz por conta própria.

## Avisar agora ou esperar a certeza?
A primeira passada pergunta quando avisar, sem o valor correto na mão. Há uma conta para isso, e ela explica por que a resposta certa muda de pessoa para pessoa.

Chame de $p$ a chance de o número estar mesmo errado. Esperar a confirmação leva um tempo, e nesse intervalo a pessoa tomará $n$ decisões, cada uma com prejuízo $L$ se o número estiver errado. Avisar à toa custa $C$: trabalho parado, um pouco de crédito gasto. Avisar em duas etapas custa $D$, o trabalho da segunda mensagem.

::: teorema A partir de que dúvida vale avisar
Avisar já custa menos, em média, do que esperar quando
$$ p > \frac{C + D}{nL + C} $$
:::

::: demonstracao
Esperar custa, em média, $p\,nL$: com chance $p$ o número está errado e as $n$ decisões saem ruins. Avisar custa $D$ sempre, e mais $C$ quando o alarme era falso, o que acontece com chance $1-p$. Avisar é melhor se $D + (1-p)C < p\,nL$. Junte os termos com $p$: $C + D < p\,(nL + C)$. Divida por $nL + C$, que é positivo.
:::

Ponha números inventados. Um alarme falso custa R\$ 600 e a segunda mensagem, R\$ 200.

- **Ivone** fará uma compra no intervalo, com prejuízo de R\$ 4.000. O limiar é $800/4600$, cerca de 17%. Com uma suspeita fraca, já vale ligar.
- **O painel de rotas** alimenta duas saídas até a confirmação, com R\$ 300 cada. O limiar é $800/1200$, cerca de 67%. É melhor ter quase certeza.

A mesma suspeita, às dez da manhã, pede um telefonema para Ivone e mais uma hora de conferência antes de assustar as rotas. Foi a segunda opção da decisão da primeira passada. **A pergunta "quando avisar?" não tem uma resposta por incidente. Tem uma por decisão.**

E, se houver um limite de segurança em jogo, como o peso do caminhão, o prejuízo $L$ deixa de ser dinheiro. Avise.

## Quanto tempo um erro vive depende do ritmo da conferência
O exercício da primeira passada mostrou que 76 das 100 horas passaram antes de alguém perceber. Uma conferência automática encurta esse trecho. Quanto?

::: teorema A vida média de um erro sob conferência regular
Suponha que a conferência rode a cada $T$ horas, que o erro entre em um momento qualquer do intervalo, com a mesma chance para todos, e que cada rodada o apanhe com probabilidade $d$, de forma independente. O tempo médio até ser percebido é
$$ T\left(\frac{1}{d} - \frac{1}{2}\right) $$
:::

::: demonstracao
Do momento em que o erro entra até a primeira rodada passa, em média, meio intervalo: $T/2$. A primeira rodada que o apanha é a de número $k$ com probabilidade $(1-d)^{k-1}d$, e a média de $k$ é $1/d$. Depois da primeira, faltam em média $1/d - 1$ rodadas, cada uma de $T$ horas. A soma é $T/2 + T(1/d - 1) = T(1/d - 1/2)$.
:::

| Conferência | A cada | Apanha | Vida média do erro |
|---|---|---|---|
| Uma pessoa atenta, uma vez por semana | 168 h | Sempre | 84 h |
| Regra fraca, todo dia | 24 h | Metade das vezes | 36 h |
| Regra boa, todo dia | 24 h | Sempre | 12 h |
| Regra fraca, a cada hora | 1 h | Metade das vezes | 1,5 h |

A última linha surpreende. Rodar com frequência compensa uma regra medíocre, **se as falhas forem mesmo independentes**. No caso do leite, não são. Uma regra que não olha a unidade deixa passar o mesmo erro a cada hora, para sempre. Aí $d$ é zero, e nenhuma frequência ajuda. Antes de rodar mais vezes, pergunte se a regra consegue ver aquele defeito.

E existe uma conferência de outra espécie: a que roda **antes** de publicar. Ela não encurta a vida do erro. Impede que ele comece a ser usado.

## A quinta-feira de novo, com o que foi dito a cada um
**10h05.** Zuleide mostra os números iguais. Breno confere um dia antigo: em fevereiro, os quilos eram maiores. Suspeita forte.

**10h20.** Antes de procurar a causa, ele põe uma tarja no painel: "quilos de 2 a 5 de março em verificação; não use para carga nem pagamento". Leva cinco minutos e avisa também quem não está em lista nenhuma.

**10h30.** Liga para Ivone. Não diz "houve um problema na tabela de volume". Diz: "o leite previsto pode estar uns 3% abaixo do real; a sua compra saiu menor. A segunda entrega ainda dá para mudar?".

**11h.** Pergunta a Zuleide, a Ivone e ao conselho: "para quem você passou esse número?". Aparecem a planilha e o transportador.

**15h.** Aviso geral, com o que se sabe. Às 17h, prometido, sai o seguinte, mesmo sem novidade.

**Sexta, 10h.** Valores corrigidos, com os antigos guardados. A tarja muda de texto e fica mais uma semana.

**Sexta, 16h.** Breno pergunta a cada um dos seis: "o que você mudou?". Quatro mudaram algo. Um não precisava. O transportador ainda não respondeu. A lista continua aberta.

Este último passo não existe na primeira passada, e é o que a pesquisa das retratações mais recomenda. Sem ele, o aviso conta como enviado e ninguém sabe se serviu.

# linhas
## As setas que a folha de ligações não mostra
Zuleide lê a folha linha por linha e descobre três saídas. O exercício funciona porque a folha existe. Ela costuma ser feita de um de dois jeitos, e a tese de Natacha Brasileiro, da Universidade Federal de Pernambuco, dá nome à diferença. A proveniência **prospectiva** descreve as etapas que devem ser seguidas para gerar um dado. A **retrospectiva** registra as etapas que foram de fato executadas [@brasileiro2025, p. 31].

Para um incidente, as duas têm serventia própria. A prospectiva responde "quem deveria ler isto?" e envelhece quando ninguém a atualiza. A retrospectiva responde "quem leu entre 2 e 5 de março?" e só existe se alguém ligou o registro antes. A segunda é a que você vai querer às dez da manhã.

Nenhuma das duas enxerga o que saiu do sistema.

| Seta invisível | Exemplo | Como descobrir |
|---|---|---|
| A cópia em planilha | A folha de Zuleide | Perguntar; olhar quem baixou o arquivo |
| A imagem | Foto do painel no grupo | Pôr no painel a hora e a versão, para que a foto as carregue |
| A fala | "Estamos em 9.800 por dia", em uma reunião | Procurar atas e apresentações do período |
| A regra que nasceu do número | "Rotas acima de 9.700 vão em dois caminhões" | Perguntar que limites foram ajustados na semana |
| Outra empresa | O transportador, o banco, a secretaria | Lista de compartilhamentos, com contato |
| O modelo treinado | A previsão aprendeu com quatro dias errados | Saber que dias entraram em cada treino |

A pergunta que mais rende é curta e se faz a cada pessoa atingida: **"para quem você passou?"**. Ela percorre as setas que nenhum programa registra. Pare quando duas rodadas seguidas não trouxerem nome novo.

A última linha da tabela merece atenção. Trocar o valor na tabela não ensina o modelo a esquecer. Ele precisa ser treinado de novo sem os dias ruins, e isso custa. A parte "Quebre de propósito" traz um caso em que custou mais de cem milhões de dólares.

## O aviso, frase por frase
O código britânico pede tamanho, natureza, causa e impacto [@ons2025carta]. A primeira passada acrescenta duas coisas que servem a quem está com o trabalho na mão: o que fazer e quando volta a haver notícia. Este é o aviso das 15h, completo. O caso é fictício.

::: exemplo Aviso 1, quinta-feira, 5 de março, 15h
**Para:** quem usa o volume diário, o painel de rotas ou a previsão de demanda. Se você repassou estes números, por favor, repasse também este aviso.

**O que fazer agora.** Não use os quilos de 2 a 5 de março para carga de caminhão, compra ou pagamento. Para a carga de hoje, multiplique por 1,03. Rankings e porcentagens de cada rota continuam valendo.

**O que está errado.** Os litros foram gravados na coluna de quilos. Os quilos publicados estão cerca de 3% abaixo do real.

**O que não foi atingido.** Os dias até 1º de março, a contagem de entregas e a folha de pagamento.

**O que ainda não sabemos.** Se a previsão de sexta usará os dias errados. Respondo até as 17h.

**Por que parecia certo.** O valor era plausível, a carga terminou no horário e nenhuma conferência comparava as duas medidas.

**Próxima notícia:** hoje, às 17h, mesmo que não haja novidade.

Breno, volume diário. Ramal 214.
:::

Quatro escolhas ali são discutíveis, e vale saber por que foram feitas.

**O que fazer vem primeiro.** Quem lê no celular, no pátio, lê duas linhas.

**Há uma conta provisória.** "Multiplique por 1,03" permite trabalhar já. Só é honesto porque o erro é uniforme. Se fosse irregular, a frase seria "pare".

**Diz o que não foi atingido.** Sem isso, todos param tudo, e no próximo aviso ninguém para nada.

**Explica por que parecia certo.** É a frase que a pesquisa sobre desmentidos sustenta, a correção que fecha a história [@walter2019], e a que mais ensina os colegas a desconfiar da próxima vez.

O aviso final, na sexta, ganha uma linha que quase sempre falta: **"se você decidiu algo com o número antigo, esta é a diferença para a sua decisão"**, com o caso das rotas, da ração e do transportador, um a um.

## Guardar os dois valores, com a hora de cada um
Breno podia apagar 9.800 e escrever 10.094. A tabela ficaria certa e a história, errada. Em junho, ninguém conseguiria responder à pergunta mais comum depois de um incidente: **o que Ivone via quando decidiu?**

Guarde duas datas para cada valor: o dia a que ele se refere e a hora em que foi gravado. Uma correção é uma linha nova, e não uma borracha.

```sql rodar
create table volume (
  dia date, quilos integer,
  gravado_em timestamp, motivo text
);
insert into volume values
  ('2026-03-02', 9800, '2026-03-02 06:00', 'carga do dia'),
  ('2026-03-03', 9500, '2026-03-03 06:00', 'carga do dia'),
  ('2026-03-02', 10094, '2026-03-06 10:00', 'litros viraram quilos'),
  ('2026-03-03', 9785, '2026-03-06 10:00', 'litros viraram quilos');

select dia,
  arg_max(quilos, gravado_em)
    filter (gravado_em <= '2026-03-04 12:00') as ivone_viu,
  arg_max(quilos, gravado_em) as vale_hoje
from volume
group by dia
order by dia;
```

A consulta pega, para cada dia, o último valor gravado até a quarta-feira ao meio-dia, e o último de todos. As duas colunas lado a lado protegem Ivone. A compra dela era correta para o que estava na tela. Sem essa prova, a revisão de junho concluiria que ela errou a conta.

Quando refazer o passado e quando só avisar daqui para a frente, e o que a norma contábil diz sobre isso, está em [aula:conflitonumero].

## Uma conferência só vale pelo que ela consegue recusar
A revisão da cooperativa criou uma regra: a carga para se os quilos não passarem dos litros. Ela teria apanhado este erro. Que outros apanharia?

O leite tem uma propriedade medida. A norma brasileira para leite cru refrigerado exige densidade relativa, a 15 graus, entre 1,028 e 1,034 [@in76, art. 5º]. Como a referência é a água à mesma temperatura, isso dá de 1,027 a 1,033 quilo por litro. A cooperativa pode então comparar duas conferências.

| O que entrou por engano | Quilos por litro | "Quilos maiores que litros" | "Entre 1,02 e 1,04" |
|---|---|---|---|
| Litros como quilos | 1,00 | Barra | Barra |
| Conversão feita duas vezes | 1,06 | **Deixa passar** | Barra |
| Vírgula no lugar errado | 10,3 | **Deixa passar** | Barra |
| Litros e quilos trocados de coluna | 0,97 | Barra | Barra |
| Dia repetido nas duas colunas | 1,03 | Deixa passar | **Deixa passar** |
| Leite com água acrescentada | Perto de 1,02 | Deixa passar | Depende |

A segunda conferência custa o mesmo e apanha mais, porque usa **o que se sabe do mundo**, e não só do último erro. A quinta linha mostra o limite das duas: um dia carregado em dobro mantém a razão perfeita. Para ele, a conferência é outra, contar entregas.

A faixa ficou um pouco mais larga que a da norma de propósito. Balança arredonda, temperatura varia. Uma conferência que toca todo dia por motivo nenhum é desligada em um mês. A sexta linha mostra o preço dessa folga, e o exame de laboratório existe por isso.

::: experimento Teste a conferência, e não só o dado
(1) Copie um dia bom. (2) Estrague a cópia de cinco maneiras: troque a unidade, duplique linhas, apague uma fazenda, mova a vírgula, atrase um dia. (3) Rode as conferências sobre cada cópia. (4) Marque as que passaram. Cada estrago que passa em silêncio é um incidente que você ainda não teve. Faça na cópia, nunca no dado de verdade.
:::

## A reunião de cinquenta minutos, com quem usou na sala
A revisão da cooperativa acontece em até cinco dias. Este é um roteiro proposto pela aula. O encontro em si segue as regras de qualquer revisão sem culpa; o que muda é quem está presente e o que ocupa os primeiros minutos.

| Minutos | O que se faz | Quem conduz a fala |
|---|---|---|
| 0 a 5 | Lê-se a folha do incidente em silêncio. Cada um corrige o que está errado sobre si | Todos |
| 5 a 20 | **O que cada um fez com o número.** Ivone, Zuleide e quem fala com o transportador contam, em ordem de estrago | Quem usou |
| 20 a 30 | O caminho do erro: onde entrou, por onde passou, que conferências ele atravessou e por que cada uma o aceitou | Breno |
| 30 a 40 | Onde mais isto pode existir? | Quem conhece as outras tabelas |
| 40 a 48 | No máximo três ações: uma que barra, uma na origem, uma que melhora a folha de ligações | O grupo |
| 48 a 50 | O que ainda falta para encerrar, e quem liga | Quem conduz |

Os quinze minutos de quem usou vêm **antes** da causa por um motivo prático. Contada primeiro, a história técnica toma a hora inteira, porque é interessante para quem a entende. E as decisões que ainda podem ser desfeitas perdem valor a cada minuto.

Se só puder convidar uma pessoa de fora da equipe de dados, convide a que foi atingida sem ter aberto a tabela. Ivone pergunta o que ninguém da área pergunta: "como eu poderia ter sabido?". A resposta honesta costuma ser "não poderia", e ela vira ação.

## Oito perguntas que só a falha de dado pede
Leve à sala as perguntas habituais, sobre o que permitiu e o que muda. E acrescente estas. O encontro muda quando Ivone está presente, porque metade das respostas é dela.

1. Quem usou o valor entre a entrada e o aviso, e para quê?
2. Que decisões já foram tomadas, e quais ainda podem ser desfeitas?
3. Para quem o número saiu, fora da nossa vista?
4. Alguém estranhou antes? O que fez com o estranhamento?
5. Que conferência deveria ter recusado o valor, e por que o deixou passar?
6. O mesmo defeito existe em outro campo, outra tabela, outro mês?
7. Que explicação já demos ao número errado, e precisa ser retirada?
8. Como saberemos que o último usuário recebeu e agiu?

A sexta evita a segunda notícia ruim. Se "volume" não tinha unidade, talvez "peso" e "distância" também não tenham. A sétima é a mais esquecida: se a queda de segunda virou "efeito do calor" em uma apresentação, alguém precisa retirar a frase.

# quebre
## Uma sonda perdida pela mesma troca, com o aviso guardado na caixa de mensagens
Em setembro de 1999, a sonda Mars Climate Orbiter passou perto demais de Marte e se perdeu. A comissão da NASA apontou a causa: um programa em terra gravava o impulso dos propulsores em libras-força-segundo, e quem calculava a trajetória lia o arquivo como se fosse em newtons-segundo. O efeito das manobras era subestimado 4,45 vezes [@nasa1999, p. 6, 16].

É o leite da cooperativa em escala de planeta. Os detalhes que quase nunca acompanham a anedota são os que interessam à sua revisão.

**A unidade estava escrita.** O documento que descrevia o arquivo exigia unidades métricas. Ele não foi seguido, e ninguém testou o programa de ponta a ponta contra ele [@nasa1999, p. 16-17, 24]. "O campo passa a dizer a unidade" é uma boa ação e, sozinha, é a que já existia ali.

**O estranhamento apareceu cinco meses antes.** Em abril, uma semana depois de começar a usar os arquivos, a equipe de navegação notou que alguma coisa subestimava as manobras [@nasa1999, p. 18]. Faltou quem ligasse os pontos.

**A dúvida circulou por mensagem.** Havia um procedimento formal para registrar anomalias. A equipe confiou no correio eletrônico, e o problema escorregou pelas frestas [@nasa1999, p. 22]. Uma dúvida sem registro não tem dono, prazo nem resposta.

**Havia outra fonte para comparar.** A própria sonda calculava o valor certo e o mandava à Terra. A equipe só soube disso muito depois do lançamento [@nasa1999, p. 22].

Leve os quatro para a mesa de Breno. A unidade está no nome **e** em uma conferência? Quem estranha tem onde anotar? O que já temos que mede a mesma coisa por outro caminho? No caso do leite, é a balança do caminhão na chegada.

## Um sinal trocado durou um dia, e a manchete já tinha saído
Em 18 de setembro de 2014, uma quinta-feira, o IBGE divulgou a pesquisa nacional por domicílios de 2013. A desigualdade de renda tinha subido, a primeira interrupção de uma queda que vinha desde 2001. No dia seguinte, o instituto voltou atrás. Ela tinha caído [@bbc2014].

| Índice de Gini | 2012 | 2013, divulgado | 2013, corrigido |
|---|---|---|---|
| Renda do trabalho | 0,496 | 0,498 | 0,495 |
| Todas as rendas | 0,504 | 0,505 | 0,501 |

A causa era pequena no papel. Em sete estados, o peso da amostra usou a população de **todas** as regiões metropolitanas, em vez da região da capital. Como nelas a renda é maior, a média e a desigualdade subiram. O erro mudou o Gini em três ou quatro milésimos. O suficiente para trocar "caiu" por "subiu" [@bbc2014].

```svg alt="Uma régua do índice de Gini de todas as rendas. No centro, 0,504 em 2012. À direita, 0,505, o publicado para 2013, do lado subiu. À esquerda, 0,501, o corrigido, do lado caiu" legenda="A linha do meio é o ano anterior. O erro foi de quatro milésimos, e a frase mudou porque o ponto atravessou a linha."
<svg viewBox="0 0 400 190" font-family="system-ui"><rect width="400" height="190" fill="#0f1419"/><rect x="20" y="40" width="200" height="104" fill="#12302a"/><rect x="220" y="40" width="160" height="104" fill="#3a1d22"/><path d="M220 30V150" stroke="#e6edf3" stroke-width="3"/><path d="M20 110H380" stroke="#64748b" stroke-width="2"/><text x="110" y="64" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">caiu</text><text x="300" y="64" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">subiu</text><circle cx="70" cy="110" r="9" fill="#34d399"/><circle cx="270" cy="110" r="9" fill="#fb8b8b"/><text x="70" y="92" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0,501</text><text x="274" y="92" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">0,505</text><text x="70" y="136" font-size="15" text-anchor="middle" fill="#e6edf3">corrigido</text><text x="282" y="136" font-size="15" text-anchor="middle" fill="#e6edf3">publicado</text><text x="220" y="22" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">2012: 0,504</text><text x="200" y="176" font-size="15" text-anchor="middle" fill="#e6edf3">Quatro milésimos trocaram a frase.</text></svg>
```

É o teorema da parte anterior em carne e osso. O perigo não depende do tamanho do erro. Depende da **distância até o limite em que a frase muda**. Aqui, o limite era zero.

O que o instituto fez bem: um dia entre a divulgação e a correção, desculpas em público, a causa em uma frase que um jornal consegue reproduzir, os valores antigos e novos lado a lado. O que veio depois mostra outra face. O governo, a poucas semanas de uma eleição, anunciou duas comissões, uma delas para apurar "responsabilidades funcionais" [@bbc2014]. Em novembro, a sindicância concluiu que o erro foi **acidental**, no manuseio de planilhas de população, e foi arquivada, com a recomendação de aprimorar o processo [@ebc2014].

Dois meses de investigação para responder "quem foi?" terminaram na pergunta que Zuleide fez no primeiro dia. A apuração pública tinha motivos próprios, porque havia suspeita de interferência em ano eleitoral. Em uma cooperativa, comece pela segunda pergunta e economize os dois meses.

## Três semanas de notas erradas, e a carta que saiu no verão
Em 17 de março de 2022, uma mudança de programa na Equifax, que calcula notas de crédito nos Estados Unidos, passou a usar uma **data fixa** no lugar da data do dia. Atributos como "já atrasou o cartão em 60 dias" saíram errados. O defeito foi resolvido em 8 de abril. Mais de 600 mil pessoas tiveram a nota rebaixada em pelo menos 10 pontos [@cfpb2025, p. 36, 38].

Quem comprava a nota eram bancos e seguradoras. Quem pagava a diferença era outra pessoa, que não sabia de nada. O órgão regulador concluiu que milhares podem ter recebido condições piores de crédito, e que elas não tinham como evitar nem o erro **nem o modo e a velocidade com que a empresa reagiu** [@cfpb2025, p. 36, 39].

A linha do tempo, com as fontes abertas:

| Momento | Quando | Desde a entrada |
|---|---|---|
| O erro entra | 17 de março | |
| Começa a investigação | 22 de março | 5 dias |
| Resolvido na origem | 8 de abril | 22 dias |
| Aviso a bancos e seguradoras | "Verão de 2022" no hemisfério norte, de junho a setembro | Mais de dois meses |
| Acordos com o estado e com o regulador federal | Janeiro de 2025 | Quase três anos |

As datas da investigação e da solução vêm do termo assinado com o estado de Nova York [@nyag2025termo, p. 2]; a do aviso, do comunicado da procuradoria [@nyag2025]. O comunicado traz também a parte que merece ser copiada: a empresa se ofereceu para reembolsar os bancos que corrigissem os juros de seus clientes, e dezenas o fizeram [@nyag2025]. **Reparar a decisão, e não só o dado.**

E há uma frase discreta no termo. Um número **desconhecido** de pessoas foi atingido por consultas que não entraram na conta da empresa [@nyag2025termo, p. 2]. Três anos depois, a folha de ligações ainda estava incompleta.

## Quinze meses de erro que ninguém sentiu
Em janeiro de 2023, o Banco Central do Brasil corrigiu a estatística de câmbio contratado. Códigos de operação que passaram a valer em outubro de 2021 não tinham entrado todos na rotina que soma as importações. O ano de 2022 passou de uma entrada líquida de US\$ 9,6 bilhões para uma **saída** de US\$ 3,2 bilhões [@neofeed2023]. O chefe da área pediu desculpas e contou que a causa foi levantada e os procedimentos, revistos [@suno2023].

De novo, o sinal trocou. E, desta vez, ninguém percebeu por mais de um ano. Um economista ouvido pela imprensa deu uma razão: a falha representava cerca de 2% do comércio exterior do ano [@neofeed2023]. O total bruto parecia normal. O saldo, que é a diferença entre dois números grandes, estava errado em mais de 100%.

Isso rende uma conferência geral. **Quando o que se publica é uma diferença, confira a diferença, e não as parcelas.** Um erro de 2% nas parcelas pode ser maior que o saldo inteiro.

O caso traz ainda um silêncio que merece atenção. A reportagem diz que não houve prejuízo para empresas nem para o banco, porque o defeito era só na estatística [@neofeed2023]. O que nenhuma das fontes lidas informa é quem usou o número nesses quinze meses, e para quê. "Ninguém reclamou" responde a outra pergunta.

A causa também se repete nesta aula. Uma lista de códigos mudou de um lado, e o programa do outro lado continuou com a lista velha. O dado novo não deu erro. Ele **não apareceu**.

## Segurar a publicação também é uma decisão
Quase tudo até aqui tratou de números que já tinham saído. Em 2025, o escritório de estatísticas britânico, o ONS, viveu os dois lados em poucas semanas, com o mesmo produto.

**O erro que já estava na rua.** As importações de bens vinham de outro órgão, o da alfândega. Uma mudança técnica feita por engano deixou de fora os registros de um código de procedimento, desde janeiro de 2023. A diferença apareceu quando os dados anuais foram comparados com os mensais. Os valores corrigidos chegaram em 22 de janeiro. O aviso público saiu em 13 de fevereiro. A correção, em 28 de março [@ons2025carta].

**O erro apanhado na porta.** Nos serviços, um salto estranho nos números levou a equipe a olhar o sistema. Respostas de algumas empresas tinham ficado de fora. O erro foi confirmado em 12 de março, **dois dias antes** da publicação marcada. No dia 13, o escritório avisou, com o tamanho provável do problema, e adiou o boletim [@ons2025carta].

Compare as esperas. No primeiro caso, passaram três semanas entre receber o dado certo e avisar, porque o instituto quis calcular antes o efeito. No segundo, um dia. A primeira passada desta aula faria uma pergunta aos dois: que decisões foram tomadas nesse intervalo? A carta não diz.

O adiamento tem um custo que aparece na hora, porque há gente esperando o boletim, e um benefício que ninguém vê. Por isso, a permissão para segurar precisa existir **antes**. Escreva quem pode adiar, com que sinal, e que a pessoa não precisará se justificar se o sinal for falso.

E repare na causa do primeiro. Um código deixou de entrar na soma. É o mesmo defeito do Banco Central do Brasil, em outro país, com outros sistemas, com cerca de dois anos de distância. Contar códigos na entrada e na saída é uma ação que serve para os dois.

## O dado ruim que o modelo já tinha aprendido
Em maio de 2022, a Unity, que vende tecnologia de jogos e anúncios, contou aos investidores que perderia cerca de US\$ 110 milhões no ano. Um dos dois motivos foi ter ingerido dados ruins de um grande cliente, o que tirou o valor de parte do treino de seus modelos [@unity2022, p. 2].

A recuperação foi descrita em três etapas que não se atropelam: reconstruir os dados, treinar de novo, e só então a receita voltar, conforme os clientes retornam. A empresa calculou o peso do problema em cerca de 60% no segundo trimestre, 30% no terceiro e 10% no quarto [@unity2022, p. 2, 8]. É a palavra da própria empresa, em uma conversa com quem investe nela, e outra falha técnica entra na mesma conta.

A lição para a sua revisão é de calendário. "Corrigido na sexta às dez" vale para tabelas. Tudo que **aprendeu** com a tabela tem um segundo relógio, mais lento. Pergunte por ele no primeiro dia.

## Avisaram o mundo inteiro, e o erro continuou
Programas de planilha transformam nomes de genes em datas. SEPT1 vira 1º de setembro. Em 2016, um estudo contou o problema em cerca de um quinto dos artigos de genômica com listas desse tipo. Cinco anos depois, Mandhri Abeysooriya e colegas foram ver o efeito do alerta. Nenhuma queda. Com uma busca mais ampla e mais sensível, acharam o erro em 30,9% de 11.117 artigos [@abeysooriya2021].

Os dois percentuais não se comparam em linha reta, e o estudo avisa: mudaram a amostra e o detector. A comparação ano a ano, dentro do mesmo estudo, é a que mostra a ausência de melhora.

O que mudou alguma coisa foi de outra natureza. O comitê que batiza os genes **trocou os nomes**: SEPT1 passou a se chamar SEPTIN1, e nenhuma planilha o confunde [@abeysooriya2021]. Os autores acham que ainda não é suficiente, porque os erros da planilha continuam silenciosos e difíceis de auditar.

Ponha ao lado das três ações da cooperativa. "Reforçar o cuidado com unidades" é o artigo de 2016. "O campo passa a se chamar volume_litros" é SEPTIN1. E a conferência na carga é o que pega o erro que ninguém batizou ainda.

## O conserto foi posto no lugar mais perto, e não no lugar certo
Lilia Tang e colegas estudaram 120 falhas que nascem **entre** dois sistemas, cada um correto do seu ponto de vista. Metade delas, 61, estava na troca de dados. E, dessas, 50 vinham de desacordo sobre a descrição do dado: nome, tipo, esquema, propriedade especial [@tang2023, p. 5-6 do arquivo]. Litro ou quilo é um desacordo desses.

O achado mais útil está nos consertos. Em 46 dos 115 casos corrigidos, 40%, a solução foi acrescentar uma verificação ou tratar a exceção, sem reparar a conversa entre os dois lados. As autoras e os autores observam que isso evita aquele caso e deixa o mesmo defeito à espera de outro sistema [@tang2023, p. 10-11 do arquivo].

São programas de código aberto, e não empresas de leite. O retrato, porém, serve de espelho. A conferência "quilos maiores que litros" é uma verificação do lado de quem recebe. É boa e deve ficar. A pergunta que falta é ao lado de quem envia: **por que o coletor de leite manda um número sem dizer a unidade, e para quem mais ele manda?**

::: debate Conserto rápido ou conserto na origem?
**Rápido.** O erro para hoje. Quem envia pode ser outra área, outra empresa, um equipamento antigo. Uma verificação boa vale mais que uma promessa de reforma.

**Na origem.** Cada consumidor terá de criar a própria verificação, e o que chegar amanhã não saberá que precisa dela.

**Onde fica a aula.** Os dois, com nomes e datas diferentes na ata. A verificação entra nesta semana, com Breno. A mudança na origem tem dono do outro lado, e data. Se a segunda ação for escrita como "conversar com o fornecedor", ela já morreu.
:::

## O que um caso só não prova
Uma revisão de dado termina com uma história convincente: o campo não tinha unidade, por isso o erro. Toda história convincente sobre um caso merece uma suspeita.

Harald Foidl e colegas examinaram 600 problemas em 11 projetos públicos de tratamento de dados. Tipos de dado incorretos apareceram como a causa mais comum, com 33% [@foidl2024]. São projetos de programação, em que as pessoas relatam o que quebra. Um litro gravado como quilo não quebra nada, e não é provável que apareça ali. A frequência das causas **que se percebem** não é a das causas que existem.

Uma metanálise com 46 amostras encontrou melhora de desempenho, de 20% a 25% em média, em equipes que fazem revisões bem conduzidas [@tannenbaum2012]. O estudo junta equipes médicas e de outras áreas, em trabalho real e em simulação. Não trata de quem revisa números publicados. Não encontramos, nesta busca, um estudo que meça se revisões de incidentes de dado reduzem incidentes de dado. A razão para fazê-las é boa. A prova ainda não existe, e dizer isso custa pouco.

## Quem paga pelo número errado
**Quem não sabe que existe um número.** O tomador de crédito americano e o dono do caminhão não estão em nenhuma lista de usuários. Pergunte sempre: atrás de cada pessoa que leu, há alguém sobre quem se decidiu?

**Quem achou.** Zuleide parou o trabalho dela para mostrar o erro de outro. Se a revisão terminar com três tarefas para Breno e nenhum agradecimento a ela, o próximo estranhamento fica guardado.

**Quem corrigiu.** Breno trabalhou na sexta para refazer tudo. Se a semana seguinte vier com as mesmas tarefas de antes e mais três, a revisão virou castigo com outro nome. Tire algo da lista.

**Quem vem de fora da área.** "Você deveria ter conferido", dito a Ivone, joga sobre quem usa o trabalho de quem publica. Quem usa pode estranhar. Não pode refazer a conta de tudo o que lê.

## Quando a revisão completa é demais
- **O erro foi apanhado antes de sair.** Anote o quase erro e que conferência funcionou.
- **Ninguém usou, e você verificou.** Corrija, guarde os dois valores e escreva uma linha.
- **É uma revisão esperada.** Números preliminares mudam por projeto. Isso se anuncia antes, com calendário, e não é incidente.
- **Os dois números estão certos.** Definições diferentes pedem conciliação, e não pós-mortem.
- **O valor é de uma pessoa, e foi ela quem pediu a correção.** Corrija e avise quem recebeu, no prazo da lei. A revisão só entra se o caso mostrar que há outros iguais.

# agora
## Exercícios, da folha de ligações à demonstração
::: exercicio 1. Quem recebe a ligação?
Uma rede de creches fictícia descobre que a tabela de matrículas contou em dobro as crianças que mudaram de turma. Diga, para cada uso, se o erro pode mudar a decisão. (a) Compra de fraldas, por total de crianças. (b) Lista de aniversariantes, com nomes sem repetição. (c) Parte de cada unidade no total da rede. (d) Aviso ao conselho tutelar sobre faltas, por criança. (e) Teto de 20 crianças por sala.
:::

::: solucao
(a) Pode: o total está inflado. (b) Não, porque a repetição é removida antes do uso; confira a regra que remove. (c) Pode. O erro **não** é uniforme: unidades com mais mudanças de turma incharam mais. O teorema das partes não se aplica, porque supõe o mesmo fator para todos. (d) Talvez, e é o caso mais delicado: uma criança repetida pode aparecer presente em uma linha e ausente na outra. Verifique à mão antes de qualquer contato com a família. (e) Pode, nas salas próximas de 20. Ligue primeiro para (d) e (e), porque há pessoas no fim da seta.
:::

::: exercicio 2. A faixa do perigo
Um sensor publicou temperaturas de um refrigerador de vacinas 0,8 grau **abaixo** da real, durante seis dias. O limite de cima é 8 graus. (a) Que valores publicados precisam ser revistos? (b) Mostre que, para um erro que soma uma constante, a ordem entre os dias se preserva e a parte de cada um no total, não. (c) O que muda se o erro for "até 0,8"?
:::

::: solucao
(a) O real é o publicado mais 0,8. O problema aparece quando o real passa de 8 e o publicado não: publicado maior que 7,2 e até 8. Publicado acima de 8 já tinha disparado o alarme. Se houver limite de baixo, o erro ali é para o lado seguro, mas pode ter causado alarmes falsos.

(b) Com $y_i = x_i + a$, se $x_i > x_j$, então $y_i > y_j$: a ordem fica. A parte de cada um passa a ser $(x_i + a)/(\sum_k x_k + na)$. Tome $x = (1, 3)$ e $a = 1$: a parte do primeiro era $1/4$ e virou $2/6 = 1/3$. Um contraexemplo é suficiente.

(c) O erro deixa de ser igual em todos os dias, e nem a ordem se garante. Revise tudo o que foi publicado acima de 7,2, como antes, e trate a sequência de dias como desconhecida. Não use o valor "corrigido": use a faixa. A decisão sobre as vacinas é de quem responde tecnicamente por elas.
:::

::: exercicio 3. O limiar de cada um
Use a fórmula da aula, com alarme falso custando R\$ 500 e segunda mensagem R\$ 100. (a) Uma pessoa vai assinar um contrato no intervalo, com prejuízo de R\$ 9.500 se o número estiver errado. (b) Um relatório mensal será lido por alguém que nada decide antes do fim do mês. (c) O que acontece com o limiar quando $nL$ cresce sem fim? E quando $nL$ é menor que $D$?
:::

::: solucao
(a) $(500 + 100)/(9500 + 500) = 0{,}06$. Com 6% de suspeita já vale avisar. (b) $n = 0$: o limiar é $600/500 = 1{,}2$, maior que 1. Nenhuma certeza justifica duas mensagens; espere e mande uma. (c) Quando $nL$ cresce, o limiar tende a zero: qualquer dúvida serve. Quando $nL < D$, temos $(C + D)/(nL + C) > 1$, e nunca vale avisar em duas etapas. O modelo ignora o que a pessoa sentiria ao descobrir que você já sabia. Se isso pesa, e costuma pesar, some um valor a $L$ e refaça.
:::

::: exercicio 4. O saldo e as parcelas
Entradas e saídas valem 300 e 290, em bilhões. O saldo é 10. (a) As saídas foram subestimadas em 4%. Qual é o saldo publicado e o erro relativo do saldo? (b) Mostre que, se só as saídas $S$ têm erro relativo $\varepsilon$, o erro relativo do saldo $E - S$ é $\varepsilon S/(E - S)$, em módulo. (c) Que conferência você proporia?
:::

::: solucao
(a) Saídas publicadas: $290 \times 0{,}96 = 278{,}4$. Saldo publicado: 21,6. O erro é de 11,6 sobre 10, ou 116%. (b) O saldo publicado é $E - S(1 - \varepsilon) = (E - S) + \varepsilon S$. O erro absoluto é $\varepsilon S$, e o relativo, $\varepsilon S/(E-S)$. Com $290/10 = 29$, cada 1% de erro nas saídas vira 29% no saldo.

(c) Três que se completam: contar quantos códigos de operação existem no cadastro e quantos entraram na soma; comparar as saídas com outra fonte, como o registro das alfândegas; e pôr um alerta na variação do **saldo**, e não só na das parcelas. A primeira teria apanhado um código novo no primeiro dia.
:::

::: exercicio 5. Reescreva o aviso
Uma empresa de ônibus fictícia enviou: "Prezados, identificamos uma inconsistência pontual nos dados de lotação, já em tratamento pela equipe técnica. Agradecemos a compreensão." Fatos: de 3 a 9 de agosto, a catraca da linha 12 contou cada passageiro duas vezes; a central tirou dois ônibus da linha 30 para reforçar a 12; as outras linhas estão certas; a correção sai amanhã às 9h. Escreva até 90 palavras.
:::

::: solucao
"**Não decidam reforço de frota com os dados da linha 12 de 3 a 9 de agosto.** A catraca contou cada passageiro duas vezes: a lotação real é cerca da metade.

As outras linhas estão certas. Dois ônibus foram tirados da linha 30 por causa desse número. **Central: dá para devolvê-los hoje?** Quem repassou a lotação da 12, por favor, repasse este aviso.

Os números corrigidos saem amanhã, às 9h. Os antigos ficam guardados. Respondo até as 18h. Nilo, dados de operação, ramal 40."

O original não diz linha, período nem o que fazer. E esconde o único fato que ainda causa dano: a linha 30 está com menos ônibus **agora**.
:::

## Um caso de qualificação: a nota das escolas
::: exercicio 6. O bônus já foi pago
A secretaria de educação de uma cidade fictícia publica todo ano um índice por escola. Em 10 de abril, uma professora nota que a nota da sua escola não bate com a planilha que ela guardou. Fatos na mesa:

- O índice de 62 escolas usou a frequência do ano **anterior** em 17 delas. A troca de sistema, em janeiro, manteve o código antigo nessas escolas.
- O índice saiu em 20 de março. No dia 28, 20 escolas receberam bônus. Refazendo a conta, 4 delas não teriam direito, e 4 outras teriam.
- Um jornal publicou o ranking. Uma das 17 apareceu como "a pior da cidade" e perdeu 9 matrículas na semana. No cálculo novo, ela é a 38ª.
- Um pesquisador da universidade baixou a tabela em 2 de abril.
- A equipe de dados tem duas pessoas. Uma está de férias. A outra pediu para "corrigir no sistema e avisar no próximo ano".
- A secretária quer saber o nome de quem fez a troca de janeiro. Uma vereadora pede explicações até sexta.
- Ninguém sabe ainda se os índices de 2024 e 2025 têm o mesmo defeito.

Escreva: (1) quem é avisado, em que ordem e com que frase; (2) o que fazer com o bônus; (3) a resposta à secretária; (4) as perguntas da revisão e no máximo três ações; (5) o que faria você mudar de decisão.
:::

::: solucao Uma resposta defensável, comentada
**(1) Avisos.** Primeiro, uma tarja no índice publicado, em minutos: "17 escolas com frequência de outro ano; não use para comparar". Ela alcança quem não está em lista. Depois, no mesmo dia e por telefone, a escola chamada de pior: há dano acontecendo, e a frase é "o número estava errado, a correção será pública hoje, e queremos ajudar a escrever às famílias". Em seguida, as outras 16, as 8 do bônus, o jornal, com pedido de correção no mesmo espaço, e o pesquisador. Por fim, o aviso geral, com a lista das 17, os dois valores de cada uma e o que ainda não se sabe sobre 2024 e 2025. A vereadora recebe o mesmo texto, antes de sexta.

**(2) O bônus.** Pagar as 4 que tinham direito é uma dívida da secretaria. Tomar de volta das outras 4 é outra conversa: elas receberam de boa-fé, por erro de quem paga. A decisão é jurídica e deve ser pedida como tal, com uma recomendação: pagar as que faltam já, não descontar enquanto não houver parecer. Diga o preço em voz alta: 24 bônus em vez de 20.

**(3) À secretária.** "A troca foi feita em janeiro, e o sistema aceitou um código antigo em 17 escolas sem reclamar. Eu posso dizer hoje que conferência faltou e quando ela entra. O nome não muda nenhuma das duas respostas." Se houver sinal de má-fé, o caminho é outro, separado, e não passa por esta revisão.

**(4) Revisão.** Convide a professora que percebeu, uma das 17 diretoras e quem paga o bônus. Perguntas centrais: que comparação simples mostraria frequência idêntica à do ano anterior? Quem mais usa o código antigo? Que explicações já demos às notas erradas? Ações: (a) a publicação para se alguma escola repetir a frequência do ano anterior, até 30 de abril; (b) conferir 2024 e 2025, com resultado público até 15 de maio, seja qual for; (c) entre calcular e pagar, cada escola tem cinco dias para contestar o próprio número. A terceira dá um lugar oficial à planilha da professora.

**(5) O que mudaria.** Se os anos anteriores tiverem o mesmo defeito, o aviso muda de tamanho, e o índice deve ser suspenso até a revisão terminar. Se a diferença das 17 fosse mínima e nenhuma decisão mudasse, uma nota seria suficiente. Se a frequência nova também tiver problemas, publicar "corrigido" hoje criaria o segundo incidente.

**Outra resposta se sustenta:** retirar o índice do ar inteiro, e não só marcá-lo. Protege mais e custa mais: as 45 escolas certas perdem o número, e a retirada sem explicação alimenta boato. É preferível se a equipe não conseguir garantir que são só 17.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Ordem dos avisos | Todos juntos, no fim | Escolas antes do jornal | Tarja primeiro; depois, onde o dano está correndo |
| A escola "pior" | Não aparece | Recebe a notícia | Recebe ajuda com as famílias e correção no mesmo jornal |
| Bônus | Troca as 4 pelas 4 | Paga as que faltam | Separa dívida de devolução e pede parecer |
| Alcance | Só as 17 | Cita 2024 e 2025 | Dá data para o resultado e diz que ainda não sabe |
| Processo | "Mais atenção na migração" | Uma conferência | Conferência, contestação e outros usos do código antigo |

## A folha de um incidente de dado, para copiar
Uma tela, preenchida enquanto acontece. O que não couber provavelmente não será lido.

| Campo | Exemplo |
|---|---|
| Dado e período | Volume diário, de 2 a 5 de março de 2026 |
| Natureza e tamanho | Litros gravados como quilos; 3% a menos, igual em todos |
| Entrou, perceberam, avisaram, corrigiram | 2/3 6h; 5/3 10h; 5/3 15h; 6/3 10h |
| Quem percebeu, e como | Zuleide, quilos iguais a litros |
| Quem usou, para quê, precisa agir | Seis linhas, uma por uso, com nome |
| Decisões revistas | Segunda entrega de ração; carga da rota 4 |
| Onde estão os dois valores | Tabela volume, com hora de gravação |
| Explicação retirada | "Queda pelo calor", na apresentação do dia 4 |
| Que conferência faltou | Razão entre quilos e litros, de 1,02 a 1,04 |
| Mesmo defeito em outro lugar | Conferir "peso" e "distância", até 13 de março |
| Encerrado quando | O transportador confirmar o acerto |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Uma tarja no próprio painel faz mais gente parar de usar um número errado do que uma mensagem?

**Método.** Em uma organização que aceite, monte uma simulação anunciada: durante um mês, alguns painéis de teste conterão um erro conhecido, e todos sabem que isso pode acontecer. Sorteie, para cada pessoa, o modo de aviso: só mensagem, só tarja, ou as duas. Peça a todas a mesma tarefa, que depende do número.

**Dado.** Quem usou o valor corrigido na tarefa, e quanto tempo levou. Pergunte também a quem cada pessoa repassou o número.

**Análise.** Compare as proporções com intervalo de confiança. Para distinguir 50% de 70%, com 80% de chance de enxergar, são necessárias cerca de 91 pessoas por grupo.

**Ameaças à validade.** Quem sabe que há erros plantados lê com mais atenção que o normal, o que pode encolher a diferença. Um painel de teste não mexe com dinheiro. Pessoas do mesmo setor conversam.

**Ética.** Nunca plante erro em dado real. Não registre quem errou para uso da chefia, e conte os resultados a quem participou.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Situação |
|---|---|
| Quem está fora de todos os caminhos não foi atingido, se o desenho estiver completo | Provado nesta aula |
| Um erro que multiplica tudo por igual preserva ordem e partes | Provado nesta aula |
| O momento de avisar depende da decisão de cada pessoa | Consequência de um modelo simples, com valores que você estima |
| Um resultado declarado errado continua sendo usado | Medido em milhares de artigos biomédicos |
| Avisar por mensagem leva à correção | Um sorteio: 9 correções em 86; em ciência, e não em empresas |
| Admitir o erro preserva a confiança | Há estudo a favor; mudança de previsão custou um pouco em outro |
| A conferência pela densidade apanha mais que a comparação simples | Mostrado na tabela, para cinco erros escolhidos por nós |
| Revisar incidentes de dado reduz incidentes de dado | Não encontramos quem tenha medido |

## O que está em disputa hoje
::: debate De quem é o dever de levar a correção adiante?
**De quem publica.** Só ele sabe que errou e o que mudou. A lei brasileira de dados pessoais vai por aqui, com exceção para esforço desproporcional [@lgpd, art. 18, § 6º].

**De quem usa.** Quem copiou para uma planilha criou uma cópia que ninguém mais enxerga. Quem publica não pode perseguir cada uma.

**Onde fica a aula.** O dever é de quem publica até onde a vista alcança, e a tarja no dado cobre parte do resto. Quem copia assume outra obrigação, menor: guardar de onde veio e quando. Uma cópia com data e origem consegue ser corrigida. A sem nada, não.
:::

::: debate Corrigir em público ou só para os atingidos?
**Só aos atingidos.** Um aviso geral assusta quem não tem nada a fazer e ensina a ignorar o próximo.

**Em público.** A lista de atingidos está sempre incompleta. As pessoas certas talvez sejam as que você não conhece.

**Onde cada um tem razão.** Os dois canais fazem trabalhos distintos. O telefonema muda a decisão de Ivone. A tarja encontra quem não está na lista. Deixe de lado o e-mail para todos, que não faz bem nenhum dos dois.
:::

::: debate Uma máquina pode achar quem foi atingido?
**O que ela faz bem.** Percorrer ligações registradas em segundos, ler a consulta por trás de cada painel, procurar o valor 9.800 em mil documentos, rascunhar um aviso para cada uso.

**O que ela não alcança.** O que foi dito em voz alta, a regra que alguém ajustou de cabeça, a empresa do outro lado. E ela preenche lacunas com o provável, que é o pior defeito possível em uma lista de quem precisa ser avisado.

**A posição da aula.** Peça a ela a primeira lista, com a prova de cada seta. Depois telefone.
:::

## Perguntas abertas, e como investigar cada uma
::: aberto Que forma de aviso faz a correção acontecer?
**Por que está aberta:** Avenell e colegas mostram que a mensagem direta não é suficiente e propõem marcar as publicações afetadas e mudar os sistemas de referência. É uma proposta, ainda sem teste ali [@avenell2022].
**Método:** o projeto da seção "Agora você", ou a comparação de períodos antes e depois de uma empresa adotar a tarja.
**Dado:** decisões revistas, e não mensagens abertas.
**Ameaça:** quem adota a tarja costuma mudar outras coisas junto.
**O que mudaria:** se a tarja não ajudar, o esforço deve ir para o telefonema e para o bloqueio do dado.
:::

::: aberto Quanto da rede de uso fica fora da folha?
**Por que está aberta:** no acordo de Nova York, o número de pessoas atingidas por um tipo de consulta continuava desconhecido quase três anos depois [@nyag2025termo, p. 2]. Os estudos sobre proveniência que lemos tratam do que o sistema registra; o de Brasileiro, por exemplo, é sobre etapas de aprendizado de máquina [@brasileiro2025].
**Método:** escolha dez tabelas, faça a folha automática e, em paralelo, entreviste os usuários até não surgir nome novo.
**Dado:** a parte de usos que só a entrevista revelou, por tipo de seta.
**Ameaça:** as pessoas esquecem usos antigos e escondem os proibidos.
**O que mudaria:** se a falta for pequena, os telefonemas podem ser poupados nos casos leves.
:::

::: aberto Dizer que o número pode mudar protege quando ele muda?
**Por que está aberta:** no experimento de Kreps e Kriner, tanto a mudança brusca quanto a faixa larga reduziram um pouco o apoio à ciência [@kreps2020]. Eles não testaram a sequência que interessa aqui: avisar da incerteza **e depois** corrigir.
**Método:** dois grupos leem o mesmo painel, um com "sujeito a revisão até sexta". Na segunda etapa, ambos recebem a correção.
**Dado:** confiança e uso do número seguinte.
**Ameaça:** a frase, repetida em todo painel, vira papel de parede.
**O que mudaria:** se não proteger, retire-a e gaste o espaço com a data da próxima conferência.
:::

## O que faria esta aula mudar de conselho
Se um bom estudo mostrasse que avisos com dúvida confessada levam a decisões piores do que esperar pela certeza, o limiar da aula precisaria subir. Se marcar o dado no próprio painel não mudasse o uso, a primeira ação das dez e vinte seria outra. E se equipes que guardam os dois valores não fizessem menos confusão meses depois, a segunda hora de gravação seria um custo sem retorno.

## Leve isto para a segunda-feira
Escolha **um** número que alguém usa para gastar dinheiro. Antes de qualquer incidente, faça cinco coisas.

1. **Desenhe as setas** e ligue para três pessoas: "para quem você passa este número?".
2. **Escreva uma conferência** com algo que você sabe do mundo: uma faixa física, uma soma que tem de fechar, um total que não pode cair pela metade de um dia para o outro.
3. **Veja se dá para saber** que valor aparecia na tela na terça-feira passada. Se não dá, comece a guardar a hora de gravação.
4. **Deixe a tarja pronta**, com o texto em branco e o nome de quem pode ligá-la sem pedir licença.
5. **Combine a frase** com a direção: "quando alguém achar um erro, a primeira pergunta será 'quem usou?'".

Volte à padaria. Os potes já têm etiqueta. O que falta pendurar na parede é o caderno de entregas, aberto, com uma coluna a mais: **o que cada um fez com o pão**.
