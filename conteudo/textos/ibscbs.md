# ideia
## Uma regra fiscal responde a duas perguntas de "quando"
A primeira passada terminou com duas datas: desde quando a regra vale e desde quando você sabia dela. Vistas de perto, as duas datas formam um plano. Em um eixo fica o dia do fato, por exemplo a entrega de um saco de cimento. No outro fica o dia em que alguém fez a conta. A mesma entrega recebe respostas diferentes conforme o dia em que se pergunta, e nenhuma delas precisa estar errada.

A área de bancos de dados estuda isso há décadas e deu nome aos eixos. O **tempo de validade** diz quando algo é verdade no mundo. O **tempo de transação** diz quando o banco ficou sabendo. Uma tabela com os dois é **bitemporal**. Krishna Kulkarni e Jan-Eike Michels, da IBM, mostram a versão que entrou no padrão SQL em 2011. O exemplo deles é o de uma funcionária que muda de nome ao casar: o casamento tem uma data, e a mudança no cadastro tem outra [@kulkarni2012, p. 41].

::: definicao Registro bitemporal de um tributo
Para um tributo, chame de $H$ o conjunto de versões guardadas. Cada versão é um par $(k, P_k)$: $k$ é o instante em que ela foi registrada, e $P_k$ é a lista de períodos com modo e percentual. Para um instante $s$, seja $k^*(s)$ o maior $k \le s$. A resposta para um fato do dia $d$, com o que se sabia até $s$, é

$$ R(d, s) = P_{k^*(s)}(d) $$
:::

A definição escolhe guardar a **lista inteira** a cada mudança, e não a linha que mudou. Ocupa um pouco mais de espaço e poupa um trabalho ingrato: o de saber quais linhas conviviam em certo dia. Uma decisão que mexe em janeiro, fevereiro e março vira uma versão nova, completa, com uma fonte só.

```svg alt="Plano com o dia do fato na horizontal e o dia em que se sabe na vertical. Embaixo, faixa sem taxa; no meio, cobrar 10,4% o ano todo; em cima, janeiro e fevereiro em destaque e de março em diante cobrar" legenda="Escolha uma coluna, por exemplo 20 de janeiro, e suba. O fato é o mesmo. A resposta passa de cobrar sem taxa para cobrar 10,4% e depois para só destacar. A subida é o que se perde quando alguém atualiza a regra por cima. Desenho sem escala."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="12" y="22" text-anchor="start" font-size="15" fill="#a9b7c6">dia em que se sabe</text><text x="12" y="76" text-anchor="start" font-size="15" fill="#34d399" font-weight="700">21 dez</text><text x="12" y="154" text-anchor="start" font-size="15" fill="#6aaeff" font-weight="700">11 dez</text><text x="12" y="232" text-anchor="start" font-size="15" fill="#a9b7c6" font-weight="700">jan 2025</text><rect x="92" y="36" width="126" height="70" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 4"/><text x="173" y="66" text-anchor="middle" font-size="15" fill="#e6edf3">destacar</text><text x="173" y="88" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">10,4%</text><rect x="222" y="36" width="166" height="70" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="305" y="66" text-anchor="middle" font-size="15" fill="#e6edf3">cobrar</text><text x="305" y="88" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">10,4%</text><rect x="92" y="114" width="296" height="70" rx="6" fill="#1d4468" stroke="#6aaeff" stroke-width="2.5"/><text x="290" y="144" text-anchor="middle" font-size="15" fill="#e6edf3">cobrar</text><text x="290" y="166" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">10,4%</text><rect x="92" y="192" width="296" height="70" rx="6" fill="#2a3139" stroke="#a9b7c6" stroke-width="2.5"/><text x="290" y="222" text-anchor="middle" font-size="15" fill="#e6edf3">cobrar</text><text x="290" y="244" text-anchor="middle" font-size="15" fill="#e6edf3">taxa a fixar</text><path d="M124 268V44" stroke="#facc15" stroke-width="2" stroke-dasharray="4 4"/><text x="124" y="286" text-anchor="middle" font-size="15" fill="#facc15">20 jan</text><text x="222" y="286" text-anchor="middle" font-size="15" fill="#a9b7c6">1º mar</text><text x="384" y="286" text-anchor="end" font-size="15" fill="#a9b7c6">dez 2027</text><text x="240" y="314" text-anchor="middle" font-size="15" fill="#a9b7c6">dia do fato</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M124 262V44"/></circle></svg>
```

## A mesma entrega teve três respostas em quatro semanas
O caso da CBS de 2027 é um exemplo raro, porque as mudanças chegaram todas perto do prazo. Tudo o que segue foi lido em 30 de dezembro de 2026.

- **16 de janeiro de 2025.** A Lei Complementar 214 diz que a CBS de 2027 terá a alíquota fixada para a União, menos 0,1 ponto [@lc214, art. 347]. O número ainda não existe. Ele depende de cálculo do Tribunal de Contas da União e de resolução do Senado [@lc214, art. 349].
- **11 de dezembro de 2026.** Sai no Diário Oficial a resolução do Senado que fixa 10,5% [@res61]. Com a redução, 10,4%. O cálculo do Tribunal de Contas dava 11,3468% [@conjur2026].
- **18 de dezembro.** O plenário do STF, por 7 votos a 3, nega o adiamento e mantém 1º de janeiro [@conjur2026].
- **21 de dezembro.** O relator homologa um acordo entre o governo e as confederações de empresas. A cobrança passa para 1º de março. No mesmo dia, o julgamento que confirmaria a homologação vai para uma sessão presencial sem data [@agenciabrasil2026].
- **24 de dezembro.** A Receita Federal e o Comitê Gestor do IBS publicam a orientação: até 28 de fevereiro, PIS e Cofins continuam, e os tributos novos aparecem na nota como teste [@comunicado2026].

Entre a decisão do dia 18 e a do dia 21 há três dias, um deles sábado e outro domingo. Quem tratou a primeira como o fim da história acertou por um fim de semana.

Repare também no que **não** mudou. A alíquota continuou em 10,4%. Mudou o modo: o que seria cobrado passou a ser mostrado. Um sistema que só tivesse a coluna do percentual não teria onde escrever a novidade.

## A lei tem mais relógios do que a tabela
"Desde quando vale" ainda esconde pelo menos três datas. A lei é **publicada** em um dia, **entra em vigor** em outro e **produz efeitos** em um terceiro, às vezes diferente para cada artigo. A Lei Complementar 214 faz isso de uma vez: entra em vigor na publicação e distribui os efeitos em grupos, de 2025 a 2033 [@lc214, art. 544].

A lógica chegou à mesma conclusão por outro caminho. Guido Governatori e Antonino Rotolo propõem duas linhas do tempo: uma interna a cada versão do sistema jurídico, e outra que acompanha como o próprio sistema muda [@governatori2009]. Eles precisaram das duas para separar dois gestos que a conversa mistura:

- **revogar** é tirar a norma dali em diante;
- **anular** é tratá-la como se não tivesse produzido certos efeitos, com alcance sobre o passado.

Com uma data só, os dois gestos ficam iguais na tabela. Com duas, a diferença aparece: revogar muda a resposta para fatos futuros; anular muda a resposta para fatos antigos, vista de hoje, e preserva a que se dava ontem. Lemos o resumo desse artigo, e não as provas.

Para o ERP, uma linha de regra precisa então de quatro datas, e cada uma tem um dono:

| Data | Pergunta | Quem fixa |
|---|---|---|
| Publicação | Quando o texto saiu? | O diário oficial, o tribunal |
| Início e fim da vigência | A que fatos ela se aplica? | A norma, lida por quem responde pelo fiscal |
| Registro | Quando entrou no sistema? | O relógio da máquina, e ninguém mais |
| Aprovação | Quando passou a ser usada nas contas? | Quem aprova a mudança |

A terceira parece burocracia. A seção "Linha a linha" prova que, sem ela, a promessa de explicar o passado é falsa.

## A própria lei manda olhar para trás
Guardar a história é uma exigência do cálculo, e não um gosto de quem desenha bancos. O Código Tributário Nacional, de 1966, diz que o lançamento, o ato de apurar formalmente o tributo, se refere à data do fato gerador e segue a lei que valia naquele dia, ainda que ela tenha sido modificada ou revogada depois [@ctn, art. 144]. Quem fiscalizar em 2030 uma venda de 2027 vai perguntar pela regra de 2027.

A lei nova repete a ideia em casos do balcão:

| Situação | Data que escolhe a alíquota | Onde está |
|---|---|---|
| Venda comum | a do fornecimento | [@lc214, art. 10] |
| Compra pela administração pública direta, em certos casos | a do pagamento | [@lc214, art. 10, § 2º] |
| Pagamento antes da entrega | a da emissão da nota do pagamento ou a do pagamento, a que vier primeiro, e um acerto na entrega | [@lc214, art. 10, § 4º] |
| Devolução ou cancelamento | a da operação original | [@lc214, art. 17] |

A última linha derruba a ideia de apagar a regra vencida. Em abril alguém devolve uma torneira comprada em outra época. O sistema precisa da alíquota da compra, e não da de abril.

Existem exceções em que a lei nova alcança o passado, como a que deixa de tratar um ato como infração, se ele ainda não foi julgado de vez [@ctn, art. 106]. Decidir se um caso cabe ali é trabalho de quem responde pelo fiscal. O papel do sistema é conseguir calcular com qualquer das duas leis e dizer qual usou.

## Vizinhos que parecem a mesma coisa
- **Dimensão que muda com o tempo**, de [aula:scd]: guarda como a loja ou a cliente era em cada época. Em geral tem um eixo só, e responde bem a relatórios. Falha quando a pergunta é "o que sabíamos naquele dia".
- **Controle de versão do código**, com `git`: guarda quando o texto mudou, e não a que fatos a regra se aplica. Se a data está dentro do programa, o histórico existe e não responde a uma consulta.
- **Trilha de auditoria**: diz quem mudou o quê. Ajuda na investigação e não calcula.
- **Congelamento de mudanças**: protege o programa em uma época ruim. A lei não participa do acordo.

A nota eletrônica e a escrituração usam estas regras e têm aulas próprias: [aula:nfe] e [aula:sped]. Aqui o assunto é o que fica por trás delas: a regra, o tempo e a convivência de dois sistemas de tributos.

# imagine
## O que os cartazes ensinam e o que eles escondem
**Onde acertam.** Os cartazes separam a data do horário e a data do aviso. E ninguém arranca o antigo. Quem reclama do ônibus perdido na véspera consegue provar o que estava na parede.

**Onde enganam.** Na parada, o cartaz errado custa uma espera, e o próximo ônibus resolve. Em tributo, a conta feita com o cartaz errado segue viagem: entra na nota, no preço, no crédito do comprador e na escrituração. Corrigir a parede não corrige o que já saiu dela.

**O que escondem.** A parede não conta quem cola. A empresa de ônibus manda no horário e manda no aviso. Na Casa do Prumo, ninguém manda na lei, e várias pessoas podem mexer na tabela. A pergunta que falta no desenho é: quem tem a cola, quem confere o cartaz e quem explica ao passageiro?

Há ainda um passageiro que nem lê o cartaz. Lia trabalha no caixa da loja 9. Em janeiro, a nota mostra uma linha de CBS que o cliente não paga. "Então por que está aqui?" A resposta certa leva vinte segundos, com fila. O desenho do sistema decide se ela terá essa resposta impressa, na tela, ou nenhuma.

# preveja
## Três previsões que falham com gente experiente
**"Se a lei mudou, o texto da lei mudou."** É razoável, e falso neste caso. Em 30 de dezembro de 2026, o texto da Lei Complementar 214 no portal da Câmara traz as mudanças feitas por outra lei em janeiro. E continua dizendo que as normas antigas ficam revogadas a partir de 1º de janeiro de 2027 [@lc214, art. 542], e que a passagem de um sistema para o outro tem como divisa a virada do ano [@lc214, art. 408]. O adiamento veio de uma decisão judicial. Quem lê só a lei, inteira e atualizada, chega à data errada.

**"Então a Constituição, essa, não se mexe."** Mexeu-se em dezembro. O artigo que organiza a passagem em 2027 traz redação da Emenda Constitucional 143, de 2026 [@adct, art. 126]. Uma tabela preenchida em novembro com a citação do artigo já aponta para um texto que não é mais aquele. Por isso a linha guarda a fonte **e a data em que ela foi lida**.

**"O texto oficial na internet está em dia."** Max Prior e colegas, da Universidade Técnica de Munique, mediram isso na Alemanha. Eles ligaram 1.776 alterações, em quatro leis federais, às cópias datadas do portal que publica o texto já consolidado. Em pelo menos 578, ou 32,5%, o portal ainda mostrava o texto antigo depois de a mudança valer. Na lei do imposto de renda foram 52,5%. O atraso mediano ficou entre 3 e 7 dias [@prior2026, p. 6].

O estudo tem limites que os autores contam: são quatro leis de um país, e o portal avisa que não é a fonte com força oficial. Não dá para levar o número ao Brasil. Dá para levar a pergunta: quando você diz "li na lei", leu o diário, a consolidação ou o resumo de alguém? O trabalho saiu em dezembro de 2026, sem revisão por pares que tenhamos encontrado.

::: limite O que isso faz com um assistente de IA
Um assistente que consulta o texto consolidado e responde "a CBS é cobrada desde 1º de janeiro" leu direito uma fonte incompleta. Peça sempre a data da versão e o tipo do ato. Prior e colegas também testaram modelos de linguagem para aplicar as alterações ao texto: o arranjo principal acertou exatamente 56,4% das unidades, e a conclusão deles é que a revisão humana continua necessária [@prior2026, p. 7-8].
:::

## O erro mais caro é prever uma linha só
Mostre a uma equipe a pergunta "qual é a alíquota de fevereiro?". A maioria procura **um** número. A pergunta certa devolve uma lista: PIS e Cofins cobrados, CBS destacada, IBS destacado, ICMS cobrado ou ISS, conforme o caso. O defeito começa na assinatura da função: quem escreve `aliquota(dia)` já prometeu que a resposta é um número.

Outra previsão ruim é a de que a palavra "improrrogável" encerra o assunto. A orientação de 24 de dezembro usa esse termo para 1º de março, e a mesma nota diz que o acordo ainda será submetido ao plenário [@comunicado2026]. As duas frases são verdadeiras ao mesmo tempo: uma conta a intenção de quem assinou, e a outra, a situação do ato. O sistema guarda a segunda.

# rodar
## A grade: três dias de fato, três dias de conhecimento
O programa abaixo põe a definição para funcionar. Cada versão guarda a lista completa de períodos da CBS, a fonte e o dia em que a Casa do Prumo a registrou. Os percentuais estão em décimos de ponto (104 é 10,4%) para não depender de número com vírgula. As fontes são as reais, lidas em 30 de dezembro de 2026. O dia do registro segue a publicação ou a decisão, para a conta ficar curta.

```python rodar
versoes = {
    "2025-01-16": (
        "Lei Complementar 214",
        [
            ("2026-01-01", "2026-12-31", "destacar", 9),
            ("2027-01-01", "2027-12-31", "cobrar", None),
        ],
    ),
    "2026-12-11": (
        "Resolução 61 do Senado",
        [
            ("2026-01-01", "2026-12-31", "destacar", 9),
            ("2027-01-01", "2027-12-31", "cobrar", 104),
        ],
    ),
    "2026-12-21": (
        "acordo homologado no STF",
        [
            ("2026-01-01", "2026-12-31", "destacar", 9),
            ("2027-01-01", "2027-02-28", "destacar", 104),
            ("2027-03-01", "2027-12-31", "cobrar", 104),
        ],
    ),
}


def regra(fato, sabendo_ate):
    conhecidas = [k for k in versoes if k <= sabendo_ate]
    if not conhecidas:
        return "nenhuma versão conhecida"
    fonte, periodos = versoes[max(conhecidas)]
    for inicio, fim, modo, decimos in periodos:
        if inicio <= fato <= fim:
            if decimos is None:
                return f"{modo}, taxa ainda não fixada"
            return f"{modo} {decimos / 10:.1f}%"
    return "sem regra para o dia"


for sabendo in ["2026-11-30", "2026-12-15", "2026-12-27"]:
    print("sabendo até", sabendo)
    for fato in ["2026-12-30", "2027-01-20", "2027-03-05"]:
        print("   fato em", fato, "->", regra(fato, sabendo))
```

Leia a coluna do meio de cada bloco: a entrega de 20 de janeiro. Em novembro, o sistema sabe que haverá cobrança e admite que não tem a taxa. **"Taxa ainda não fixada" é uma resposta**, e bem melhor que zero. Zero entraria em uma proposta comercial sem fazer barulho.

O fato de 30 de dezembro de 2026 responde igual nos três blocos. Ótimo sinal: uma versão nova não deveria mexer em período que ela não discute. Vale virar teste automático: antes de aprovar uma versão, compare a resposta antiga e a nova para uma lista de datas, e mostre à pessoa **só o que mudou**. No caso do acordo, a lista teria uma frase: "de 1º de janeiro a 28 de fevereiro de 2027, de cobrar para destacar". É essa frase que alguém assina.

## Dois motores, uma venda, e uma ligação que ninguém desenhou
O desenho da primeira passada põe o sistema antigo e o novo lendo a mesma venda e gravando resultados separados. É um bom começo. Falta uma ligação, e ela está hoje em disputa.

O IBS e a CBS são calculados **por fora**: o imposto se soma ao preço e não entra na própria base. Até o fim de 2032, a base deles também deixa de fora o ICMS, o ISS, o PIS e a Cofins [@lc214, art. 12, § 2º]. O ICMS é calculado **por dentro**: ele faz parte da própria base. E a pergunta inversa ficou sem resposta expressa na lei: o IBS e a CBS entram na base do ICMS?

- A Fazenda de São Paulo respondeu que sim, **quando forem efetivamente exigíveis** [@sp40123].
- O Espírito Santo respondeu que sim, a partir de 2027, e deu um exemplo com números [@es770].
- Elba Oliveira, em dissertação na Universidade Federal do Ceará, sustenta que a inclusão contraria a não cumulatividade plena prometida pela reforma [@oliveira2026, p. 158].
- Há decisões judiciais nos dois sentidos, e um projeto de lei no Congresso para excluir. Não sabemos como termina.

O programa refaz o exemplo do Espírito Santo, com mercadoria de 200 reais e ICMS de 17%, e muda uma coisa por vez.

```python rodar
from decimal import Decimal as D, ROUND_HALF_UP


def centavos(x):
    return x.quantize(D("0.01"), ROUND_HALF_UP)


def nota(mercadoria, cbs, ibs, icms, inclui):
    novos = centavos(mercadoria * cbs) + centavos(mercadoria * ibs)
    dentro = mercadoria + (novos if inclui else 0)
    base = centavos(dentro / (1 - icms))
    return novos, base, centavos(base * icms)


casos = [
    ("parecer do ES, 11,2%, incluindo", "0.112", True),
    ("Senado, 10,4%, incluindo", "0.104", True),
    ("Senado, 10,4%, sem incluir", "0.104", False),
]
for nome, cbs, inclui in casos:
    novos, base, imposto = nota(D("200"), D(cbs), D("0.001"), D("0.17"), inclui)
    print(nome)
    print(
        "   IBS e CBS:",
        novos,
        "| base do ICMS:",
        base,
        "| ICMS:",
        imposto,
    )
```

O primeiro caso bate com o parecer: base de 268,19 e ICMS de 45,59. O parecer é de 23 de novembro e usa 11,3% de referência, o número que o Tribunal de Contas havia proposto, menos 0,1 ponto. A resolução de dezembro fixou outra taxa. O exemplo oficial envelheceu em 18 dias, sem que ninguém tenha errado: ele era a resposta certa para o que se sabia em novembro.

Agora compare o segundo e o terceiro: 45,27 contra 40,96. São **4,31 reais** de diferença de ICMS em uma venda de 200, por causa de uma interpretação. E o modo volta à cena. Em janeiro e fevereiro a CBS é destacada, e não cobrada. Pela frase de São Paulo, ela ainda não é exigível, e a conta seria a do terceiro caso. Essa leitura é da aula; confirme com quem responde pelo fiscal. Para o desenho, a consequência é firme: **o motor do sistema antigo precisa ler o modo do sistema novo**. "Resultados separados" não quer dizer cálculos sem ligação.

```svg alt="Uma venda alimenta dois motores. O novo produz CBS e IBS com um modo, cobrar ou destacar. Uma seta amarela leva esse resultado ao motor antigo, que calcula o ICMS. Os dois gravam em lugares separados" legenda="Siga a venda para os dois lados. A seta amarela do meio é a ligação que falta em muito desenho: o ICMS pode depender do resultado novo e do modo dele. A posição de cada Estado decide se a seta vale."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="130" y="12" width="140" height="42" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2.5"/><text x="200" y="39" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">uma venda</text><path d="M160 54L96 92M240 54L304 92" stroke="#94a3b8" stroke-width="2.5"/><rect x="12" y="96" width="156" height="66" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="90" y="122" text-anchor="middle" font-size="15" fill="#34d399" font-weight="700">motor novo</text><text x="90" y="146" text-anchor="middle" font-size="15" fill="#e6edf3">CBS e IBS</text><rect x="232" y="96" width="156" height="66" rx="8" fill="#1d4468" stroke="#6aaeff" stroke-width="2.5"/><text x="310" y="122" text-anchor="middle" font-size="15" fill="#6aaeff" font-weight="700">motor antigo</text><text x="310" y="146" text-anchor="middle" font-size="15" fill="#e6edf3">ICMS, PIS, Cofins</text><path d="M168 129H220" stroke="#facc15" stroke-width="3"/><path d="M218 122l14 7-14 7z" fill="#facc15"/><path d="M200 135V182" stroke="#facc15" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="84" y="182" width="232" height="50" rx="6" fill="#332c12" stroke="#facc15" stroke-width="1.5"/><text x="200" y="202" text-anchor="middle" font-size="15" fill="#facc15">valor + modo:</text><text x="200" y="222" text-anchor="middle" font-size="15" fill="#e6edf3">cobrar ou destacar</text><path d="M40 162V252M360 162V252" stroke="#94a3b8" stroke-width="2.5"/><rect x="12" y="254" width="156" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="90" y="278" text-anchor="middle" font-size="15" fill="#e6edf3">resultado novo</text><rect x="232" y="254" width="156" height="38" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="310" y="278" text-anchor="middle" font-size="15" fill="#e6edf3">resultado antigo</text><text x="200" y="318" text-anchor="middle" font-size="15" fill="#a9b7c6">dois resultados, uma dependência</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.2s" repeatCount="indefinite" path="M170 129H222"/></circle></svg>
```

E isso muda a tabela. A regra do ICMS deixa de ter só data: passa a ter **o Estado, a posição seguida e o documento que a sustenta**. Uma empresa com decisão judicial própria calcula de um jeito, e a vizinha de rua, sem decisão, de outro. Se a decisão cair, a linha dessa empresa ganha uma versão nova, e as outras não.

## Quantos sistemas são "dois sistemas"?
A expressão sugere um antigo, um novo e um dia de troca. A Constituição e a lei descrevem outra coisa. A tabela resume a situação lida em 30 de dezembro de 2026, para CBS, IBS, PIS, Cofins, ICMS e ISS. Ficaram fora o IPI, o Imposto Seletivo, os regimes especiais e o Simples Nacional.

| Época | O que se cobra | O que aparece como teste | Fonte |
|---|---|---|---|
| 2026 | PIS, Cofins, ICMS, ISS | CBS 0,9% e IBS 0,1%, sem recolher para quem cumpre as obrigações | [@lc214, art. 343, 346 e 348] |
| Janeiro e fevereiro de 2027 | os mesmos | CBS 10,4% e IBS 0,1% | [@comunicado2026] |
| Março a dezembro de 2027 | CBS 10,4%, IBS 0,1%, ICMS, ISS | nada | [@comunicado2026; @res61] |
| 2028 | CBS a fixar, IBS 0,1%, ICMS, ISS | nada | [@adct, art. 127 e 130] |
| 2029 | CBS e IBS a fixar; ICMS e ISS a 9/10 | nada | [@adct, art. 128] |
| 2030 | idem, a 8/10 | nada | [@adct, art. 128] |
| 2031 | idem, a 7/10 | nada | [@adct, art. 128] |
| 2032 | idem, a 6/10 | nada | [@adct, art. 128] |
| 2033 em diante | CBS e IBS | nada | [@adct, art. 129] |

São **nove épocas e oito viradas**. De 2029 a 2032 a reforma troca de proporção todo ano, e em cada ano as taxas de referência são fixadas de novo [@adct, art. 130]. Quem construir um projeto para março de 2027 e desmontar a equipe em abril vai recontratá-la em 2028.

A conta de teste cresce com isso. Para cada época, três operações mínimas: uma venda comum, uma devolução de venda feita na época anterior e um pagamento adiantado com entrega na época seguinte. São 27 combinações antes de falar em produto, município ou regime da empresa; menos duas que caem fora das pontas do quadro. Ninguém testa isso na mão em um fim de semana de dezembro.

## A virada tem hora, e o país tem mais de uma
"De 28 de fevereiro para 1º de março" parece um instante. Para um sistema, são várias perguntas.

**Meia-noite de onde?** O Brasil tem mais de um fuso. Uma entrega registrada às 23h30 no Acre acontece quando o servidor, em horário de Brasília, já marca 1h30 do dia seguinte. Se o programa usar o relógio do servidor, essa venda muda de época. Guarde o instante com o fuso e calcule a data no local do fato. Qual local e qual data valem para a norma é pergunta para o fiscal, por escrito.

**Que fato?** O pedido entrou dia 26, a nota saiu dia 27, o caminhão entregou dia 1º. Três datas na mesma venda, e só uma escolhe a regra. O caminho de um documento ao outro é de [aula:pontaponta]. Aqui interessa que a função receba a data com nome, `data_do_fornecimento`, e nunca `data`.

**O que já estava no meio?** Devoluções, notas em contingência e pagamentos adiantados atravessam a linha. Eles merecem uma fila própria na primeira semana, com alguém olhando.

A preparação cabe em uma noite de ensaio. Rode as vendas reais da última semana com a data trocada, em ambiente de teste, e compare com o resultado de hoje, linha a linha. É a execução paralela de [aula:sombra]. Diferenças esperadas ganham um motivo escrito. Diferença sem motivo impede a virada.

Prepare também o que não depende de você. No cronograma oficial, atualizado em 24 de dezembro, a nota de serviços das plataformas digitais é obrigatória a partir de 1º de março, e a situação do leiaute aparecia, no dia 30, como **não publicado** [@cronograma2026]. Quem depende desse documento tem data e não tem formato. O máximo a fazer é deixar pronto o que vem antes dele, marcar quem vai olhar a página toda semana e contar isso à diretoria agora.

## O terceiro participante recebe o dinheiro
Até aqui houve dois sistemas de cálculo. A reforma põe um terceiro na conversa: o prestador do serviço de pagamento. No **split payment**, o banco ou a credenciadora separa o tributo no momento em que o dinheiro muda de mãos e repassa só o restante a quem vendeu [@lc214, art. 31]. Antes de liberar o valor, consulta quanto do débito já foi quitado [@lc214, art. 32].

Para o desenho, isso muda três coisas:

- **O valor do tributo vira contrato entre sistemas.** Um erro de 10 centavos na nota deixa de ser assunto interno: outra empresa vai separar esse valor.
- **A venda parcelada carrega a regra por meses.** A separação é proporcional, em cada parcela [@lc214, art. 34]. A parcela de setembro precisa achar a versão usada em março.
- **O caixa encolhe antes do fim do mês.** Quem usava o dinheiro do tributo até a data do recolhimento perde esse fôlego. O aviso é para a tesouraria, e cabe à arquitetura fazê-lo cedo.

Em 24 de dezembro, a orientação oficial dizia que o split payment ainda não estava totalmente disponível nas instituições financeiras [@comunicado2026]. É mais uma linha de vigência, desta vez sem data de início. Deixe o espaço na tabela e não prometa o dia.

## Quanto aviso a lei promete? Esse número é um requisito
Uma equipe de sistemas costuma receber a data e pedir mais prazo. Vale ler antes quanto aviso a própria norma garante, porque é nesse tempo que a casa precisa caber.

Para a taxa de referência, a lei desenha um calendário. O Tribunal de Contas manda o cálculo ao Senado até 15 de setembro, e o Senado fixa até 31 de outubro do ano anterior. A regra que dá 90 dias entre a norma e a cobrança fica afastada aqui [@lc214, art. 349, § 1º]. Pelo calendário, seriam dois meses de aviso. Em 2026, a resolução saiu em 11 de dezembro: **21 dias**. O ministro que votou pelo adiamento usou esse intervalo como argumento, e a maioria entendeu que a exigência de fixar no ano anterior protegia o contribuinte o suficiente [@conjur2026].

A lei previu até o atraso. Se o Senado passar de 22 de dezembro, vale a taxa calculada pelo Tribunal de Contas. A do Senado, quando vier, só começa no segundo mês seguinte [@lc214, art. 349, § 2º]. Leia isso como desenho de sistema: a norma tem um **plano reserva com data própria**. Em novembro de 2026, a tabela da Casa do Prumo deveria guardar dois futuros. Um com a taxa do Senado, sem número. Outro com 11,3468% menos 0,1 ponto, marcado como reserva, que entraria sozinho no dia 23 de dezembro.

Daí saem três requisitos que nenhuma reunião escreveu:

- trocar taxa e modo em **menos de 21 dias**, contados com festas e férias; no caso do dia 21, em horas;
- aceitar versão com estado "reserva", que não entra em conta e aparece para quem planeja;
- avisar uma pessoa quando uma data prevista em lei passar sem o ato esperado. Em 1º de novembro, o silêncio do Senado já era notícia.

O tempo de aviso também mede justiça. Vinte e um dias bastam para uma rede com equipe fiscal e contrato de suporte. Para o fornecedor de areia, com um contador dividido entre sessenta clientes, é quase nenhum.

## Preparar para qual futuro? Uma conta de espera
Depois do dia 21, a Casa do Prumo tinha três caminhos. Preparar o ERP **só para março**. **Esperar** o plenário. Ou construir a **chave na tabela**, que aceita qualquer data. E três futuros: março se confirma; o plenário marca uma data nova; ou o acordo cai e a cobrança volta a contar de janeiro.

Os custos abaixo são inventados, em milhares de reais, e somam trabalho, correção de notas e atraso. As chances também são: cada linha é a crença de uma pessoa da mesa.

```python rodar
custos = {
    "só março": {"março": 60, "nova data": 150, "volta": 210},
    "esperar": {"março": 190, "nova data": 70, "volta": 230},
    "chave na tabela": {
        "março": 85,
        "nova data": 90,
        "volta": 95,
    },
}


def esperado(plano, chances):
    return sum(custos[plano][f] * p for f, p in chances.items()) / 100


for chances in [
    {"março": 90, "nova data": 8, "volta": 2},
    {"março": 70, "nova data": 25, "volta": 5},
    {"março": 30, "nova data": 65, "volta": 5},
    {"março": 5, "nova data": 95, "volta": 0},
]:
    contas = {p: esperado(p, chances) for p in custos}
    melhor = min(contas, key=contas.get)
    print(list(chances.values()), contas, "->", melhor)

futuros = ["março", "nova data", "volta"]
menor = {f: min(c[f] for c in custos.values()) for f in futuros}
for plano, c in custos.items():
    print(
        "maior arrependimento,",
        plano,
        ":",
        max(c[f] - menor[f] for f in futuros),
    )
```

Com 90% de certeza em março, a chave é desperdício, e a pessoa que diz "faz logo o simples" tem razão. Com 95% de certeza em data nova, esperar ganha. No meio, a chave vence. O interessante é o tamanho do meio. Supondo que a volta a janeiro tenha chance zero e chamando de $q$ a chance de data nova, a chave ganha de "só março" quando

$$ 85 + 5q < 60 + 90q \iff q > \frac{25}{85} \approx 0{,}29 $$

e ganha de "esperar" quando $85 + 5q < 190 - 120q$, ou seja, $q < 0{,}84$. A briga da reunião muda de forma: em vez de "vai mudar ou não vai?", vira "você acha que a chance de mudar passa de três em dez?". Duas pessoas podem discordar da chance e concordar com o plano.

As três últimas linhas dispensam as chances. O **maior arrependimento** é quanto cada plano perde, no pior futuro, para quem teria adivinhado. A chave perde no máximo 25. As outras duas passam de 100. Quem não aceita apostar em tribunal pode decidir por aí, sabendo que paga um seguro.

### O que a economia diz sobre esperar
Ben Bernanke mostrou em 1983 por que esperar pode ser sensato: se o investimento não pode ser desfeito e a informação ainda vai chegar, investe-se já só quando o custo do atraso supera o valor do que se vai aprender [@bernanke1983]. Kevin Hassett e Gilbert Metcalf acharam um limite importante. Quando a incerteza da política fiscal vem em **saltos**, e não em oscilação contínua, mais incerteza pode até antecipar o investimento [@hassett1999]. Uma data marcada por tribunal parece mais um salto que uma oscilação. Lemos os resumos dos dois trabalhos. Eles tratam de investir em capital, e não de ajustar um ERP: a ponte é da aula.

O que a conta não mostra é quem paga cada coluna. Se o custo da espera cai na loja, em notas corrigidas uma a uma, e o custo da chave cai no orçamento da tecnologia, a planilha soma os dois e a reunião não. Escreva o nome da área ao lado de cada número.

# linhas
## Por que ninguém pode voltar a data do registro
A promessa da aula é forte: qualquer cálculo antigo pode ser explicado. Ela depende de uma condição, e dá para provar os dois lados.

::: teorema Acrescentar no fim preserva o passado
Seja $H$ um conjunto de versões e $H'$ o conjunto obtido ao juntar versões registradas em instantes maiores que $s$. Então, para todo dia $d$, a resposta $R(d, s)$ é a mesma em $H$ e em $H'$.
:::

::: demonstracao
A resposta usa a versão de maior instante entre as que têm $k \le s$. As versões novas têm $k > s$, e nenhuma entra nessa seleção. O conjunto de candidatas é o mesmo nos dois casos, logo o maior instante é o mesmo, a versão escolhida é a mesma, e a resposta para $d$ também.
:::

::: teorema Sem essa condição, a promessa cai
Se for permitido juntar uma versão com instante $k \le s$ depois que a resposta $R(d, s)$ foi dada, existe um caso em que a resposta muda.
:::

::: demonstracao
Um exemplo é suficiente. Tome $H$ com uma versão, registrada em 11 de dezembro, que manda cobrar de 1º de janeiro em diante. Para $d$ = 20 de janeiro e $s$ = 22 de dezembro, a resposta é "cobra". Junte agora uma versão com instante 21 de dezembro que manda cobrar desde 1º de março. O maior instante até 22 de dezembro passa a ser 21, e a resposta vira "não cobra".
:::

O programa roda o contraexemplo, com uma alternativa honesta ao lado.

```python rodar
def responde(linhas, fato, sabendo):
    vistas = [l for l in linhas if l["registro"] <= sabendo]
    ultima = max(vistas, key=lambda l: l["registro"])
    return "cobra" if fato >= ultima["cobra_desde"] else "não cobra"


linhas = [{"registro": "2026-12-11", "cobra_desde": "2027-01-01"}]
pergunta = ("2027-01-20", "2026-12-22")
print("resposta dada em 22/12:", responde(linhas, *pergunta))

honesta = linhas + [{"registro": "2026-12-28", "cobra_desde": "2027-03-01"}]
print("com a data real do registro:", responde(honesta, *pergunta))

retro = linhas + [{"registro": "2026-12-21", "cobra_desde": "2027-03-01"}]
print("com a data voltada para 21/12:", responde(retro, *pergunta))
```

A terceira linha é a mais perigosa. Alguém de boa-fé digitou no dia 28 uma regra decidida no dia 21 e escreveu "21" no campo, porque "foi quando mudou". Agora o sistema jura que, no dia 22, a loja já sabia. Se a proposta do dia 22 saiu com CBS, o registro diz que a loja cobrou sabendo que não devia.

A saída é separar os campos. A data da decisão vai em `publicada_em`, digitada por gente. O instante do registro vem do relógio do banco, e nenhum usuário escreve nele. O padrão SQL de 2011 trata assim o tempo de transação: o sistema preenche as colunas, e o usuário não as altera [@kulkarni2012, p. 39 e 41].

::: limite O que o teorema não garante
Ele garante a **mesma resposta**. Não garante que ela estivesse certa, nem que a conta usasse só a tabela. Se o programa, o preço ou o cadastro do produto mudaram, reproduzir o número pede também a versão deles. Guarde com a venda: a versão da regra, a versão do programa e os valores de entrada.
:::

## Buraco e sobreposição: a prova da verificação
O desafio da primeira passada comparava pares vizinhos e avisava de um limite. Aqui está a versão completa. Ordene os períodos de um tributo pelo início: $[a_1, b_1], \dots, [a_n, b_n]$, em dias, com as pontas incluídas. Chame de $M_i = \max(b_1, \dots, b_i)$ o **maior fim visto até ali**.

::: teorema Uma passada acha tudo
1. Não há dia descoberto entre $a_1$ e $M_n$ se, e somente se, $a_{i+1} \le M_i + 1$ para todo $i$ de 1 a $n-1$.
2. Nenhum dia tem duas regras se, e somente se, $a_{i+1} > M_i$ para todo $i$ de 1 a $n-1$.
:::

::: demonstracao
**(1)** Se $a_{i+1} > M_i + 1$ para algum $i$, o dia $M_i + 1$ está descoberto: os períodos até $i$ terminam antes dele, e os seguintes começam em $a_{i+1}$ ou depois. Para a volta, suponha a condição válida e mostre por indução que os $i$ primeiros períodos cobrem todos os dias de $a_1$ a $M_i$. Para $i = 1$ é imediato. Se vale para $i$, o período seguinte começa no máximo em $M_i + 1$ e vai até $b_{i+1}$; a união cobre de $a_1$ a $\max(M_i, b_{i+1}) = M_{i+1}$.

**(2)** Se $a_{i+1} \le M_i$, algum período $j \le i$ termina em $M_i$ e começa em $a_j \le a_{i+1}$. O dia $a_{i+1}$ está nos dois. Ao contrário, se dois períodos $j < m$ dividem um dia $x$, então $a_m \le x \le b_j \le M_{m-1}$, e a condição falha em $i = m - 1$.
:::

O custo é o de ordenar, $O(n \log n)$, mais uma passada. Em SQL, o maior fim visto até ali é uma função de janela.

```sql rodar
with p(caso, inicio, fim) as (
  values ('certa', date '2027-01-01', date '2027-02-28'),
         ('certa', date '2027-03-01', date '2027-12-31'),
         ('longa', date '2027-01-01', date '2027-12-31'),
         ('longa', date '2027-02-01', date '2027-02-28'),
         ('longa', date '2027-04-01', date '2027-12-31')
), v as (
  select *, max(fim) over (partition by caso order by inicio, fim
    rows between unbounded preceding and 1 preceding) as maior_fim
  from p
)
select caso, inicio, fim, maior_fim,
  case when maior_fim is null then 'primeira'
       when inicio > maior_fim + 1 then 'buraco'
       when inicio <= maior_fim then 'sobreposta'
       else 'emenda' end as situacao
from v order by caso, inicio;
```

Olhe a tabela "longa". O período do ano inteiro engole os outros dois. Quem compara só vizinhos vê fevereiro terminar no dia 28, abril começar no dia 1º, e acusa um buraco em março que não existe. O maior fim continua em 31 de dezembro e evita o alarme falso.

```svg alt="Três faixas empilhadas: a primeira cobre o ano inteiro, a segunda só fevereiro, a terceira de abril a dezembro. Uma linha tracejada amarela marca o maior fim visto, sempre no fim do ano. Março aparece coberto pela primeira faixa" legenda="Compare a segunda faixa com a terceira: entre elas parece faltar março. Suba os olhos: a primeira faixa cobre tudo. A linha amarela guarda o maior fim, e é com ela que se compara o próximo início."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="14" y="24" text-anchor="start" font-size="15" fill="#a9b7c6">jan</text><text x="91.5" y="24" text-anchor="middle" font-size="15" fill="#facc15">mar</text><text x="386" y="24" text-anchor="end" font-size="15" fill="#a9b7c6">dez</text><rect x="76" y="34" width="31" height="166" fill="#facc15" opacity="0.13"/><rect x="14" y="42" width="372" height="38" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="214.0" y="67" text-anchor="middle" font-size="15" fill="#e6edf3">o ano inteiro</text><rect x="45" y="98" width="31" height="38" rx="6" fill="#1d4468" stroke="#6aaeff" stroke-width="2.5"/><rect x="107" y="154" width="279" height="38" rx="6" fill="#2a2140" stroke="#c084fc" stroke-width="2.5"/><text x="246.5" y="179" text-anchor="middle" font-size="15" fill="#e6edf3">abril a dezembro</text><text x="115" y="123" text-anchor="start" font-size="15" fill="#6aaeff">só fevereiro</text><path d="M386 36V206" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><text x="386" y="226" text-anchor="end" font-size="15" fill="#facc15">maior fim visto até ali</text><text x="200" y="250" text-anchor="middle" font-size="15" fill="#a9b7c6">março está coberto pela primeira faixa</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M386 42V200"/></circle></svg>
```

O banco pode recusar a sobreposição antes de qualquer programa. O PostgreSQL 18 aceita uma chave em que a última coluna é um período que não pode se sobrepor, com `WITHOUT OVERLAPS` [@postgres18]. O trecho a seguir é para leitura e não foi executado nesta página. Para usar texto e número na chave, a documentação manda instalar a extensão `btree_gist`.

```sql
CREATE TABLE periodo_da_regra (
  versao   integer,
  tributo  text,
  vale     daterange,
  modo     text NOT NULL,
  decimos  integer,
  PRIMARY KEY (versao, tributo, vale WITHOUT OVERLAPS)
);
```

A coluna `versao` precisa estar na chave. Sem ela, o banco recusaria a versão de 21 de dezembro, porque os períodos dela se sobrepõem aos da versão do dia 11. E isso é exatamente o que se quer guardar. Repare no que a chave não faz: ela impede dois donos para o mesmo dia e **não avisa de buraco**. A verificação anterior continua necessária.

## As pontas do período e o mês que não tem dia 31
A coluna `fim` guarda 28 de fevereiro, incluído. Outra convenção guarda 1º de março, excluído. As duas funcionam, e misturá-las custa um dia de tributo. O padrão SQL trabalha com início incluído e fim excluído [@kulkarni2012, p. 35]. Pessoas do fiscal leem melhor "até 28 de fevereiro". Uma saída é guardar no formato do banco e mostrar no formato da lei, com o teste das duas pontas escrito ao lado.

Prazo em meses é pior. Raphaël Monat, Aymeric Fromherz e Denis Merigoux somaram dois anos a 29 de fevereiro de 2004 com ferramentas comuns. A biblioteca de datas do Java respondeu 28 de fevereiro de 2006. O programa `date`, do Coreutils, respondeu 1º de março [@monat2024, p. 2]. Nenhuma avisou que havia dúvida. Eles também provam que somar um dia e depois um mês pode dar resultado diferente de somar um mês e depois um dia [@monat2024, p. 9].

A posição deles serve de regra de desenho: decidir para que lado arredondar uma data é uma regra jurídica, e precisa de fonte [@monat2024, p. 21]. A ferramenta que eles construíram para, em vez de escolher calada. No ERP, "vence em três meses" pede a pergunta: três meses contados como, segundo qual artigo?

## O centavo: por linha ou no total?
Multiplique cada item por 10,4%, arredonde e some. Agora some os itens, multiplique uma vez e arredonde. Os dois caminhos são defensáveis e podem discordar.

```python rodar
from decimal import Decimal as D, ROUND_HALF_UP


def centavos(x):
    return x.quantize(D("0.01"), ROUND_HALF_UP)


def compara(preco, quantas, taxa=D("0.104")):
    por_linha = sum(centavos(preco * taxa) for _ in range(quantas))
    no_total = centavos(preco * quantas * taxa)
    return por_linha, no_total


for preco in ["1.20", "1.40", "2.50"]:
    linha, total = compara(D(preco), 100)
    print(f"100 itens de {preco}: por linha {linha}, no total {total}, diferença {linha - total}")
```

::: teorema Quanto pode chegar a diferença
Com $n$ linhas e arredondamento ao centavo mais próximo, a diferença entre somar os arredondados e arredondar a soma é de no máximo $(n+1)/2$ centavo.
:::

::: demonstracao
Cada arredondamento erra no máximo meio centavo. A soma das $n$ linhas arredondadas está a no máximo $n/2$ centavo da soma exata. O arredondamento do total está a no máximo meio centavo dela. Pela desigualdade triangular, a distância entre os dois é de no máximo $n/2 + 1/2$.
:::

Com 100 linhas, o teto é de 50,5 centavos, e o primeiro caso chegou a 48. A diferença não some com número mais preciso: ela vem da ordem das operações. A regra de qual ordem usar está na documentação do formato da nota, que muda de versão. Só em dezembro de 2026, nove notas técnicas da NF-e e da NFC-e tiveram versão nova publicada, segundo a lista do portal lida no dia 30. Trate a forma de arredondar como mais uma regra com vigência e fonte. O básico de dinheiro em programa está em [aula:dinheiro].

## Quando a linha não dá conta: exceções, reduções e linguagens para a lei
A tabela da aula cabe em cinco linhas porque deixou de fora o que dá trabalho: reduções por produto, regimes por atividade, exceções da exceção. A lei é escrita assim, com uma regra geral e casos que a afastam, às vezes muitos artigos depois.

Merigoux, Nicolas Chataing e Jonathan Protzenko criaram a linguagem **Catala** para acompanhar essa forma: cada trecho do programa fica ao lado do trecho da lei, com regra geral e exceção como peças da linguagem. Ao traduzir um benefício familiar francês, encontraram um defeito no cálculo oficial [@merigoux2021, seções 1 e 2].

A mesma equipe abriu o sistema que calcula o imposto de renda da França. A linguagem interna é de 1990. A versão de 2018 tinha 92 mil linhas em 48 arquivos. Como ela não dava conta de um caso que cruza anos diferentes, um acréscimo de 1995 em linguagem C cresceu até 35 mil linhas, que nunca foram publicadas [@merigoux2021m, seções 1 e 2]. Entender como o sistema tratava campos vazios levou mais de um ano.

O caso traz duas lições para a Casa do Prumo. A primeira: uma linguagem de regras envelhece, e **o que atravessa o tempo foi justamente o que não coube nela**. A segunda: o conserto dependeu de um conjunto de casos de teste montado à mão, ano após ano, por juristas [@merigoux2021m, seção 5]. Quem tem os exemplos conferidos consegue trocar de motor. Quem só tem o motor fica preso a ele.

| Forma | Serve quando | Deixa de servir quando |
|---|---|---|
| Tabela com vigência | mudam datas, taxas e modos | cada produto pede uma exceção |
| Tabela mais funções com nome | há poucas formas de calcular | as funções passam de algumas dezenas |
| Motor ou serviço do fornecedor | outra empresa mantém as regras | você não consegue ver a fonte de uma resposta |
| Linguagem para a lei | a regra é grande, pública e disputada | não há jurista disposto a ler junto |

A tabela é inferência da aula, e não resultado de estudo. Em qualquer linha, exija a mesma coisa: dado um cálculo antigo, dizer a regra, a fonte e a data em que se soube.

# quebre
## Quem assina a linha?
A proposta que ninguém consegue explicar nasceu de um clique: alguém trocou a data por cima. Antes do clique houve uma conversa, e ela explica por que o clique pareceu a saída. As pessoas e as mensagens são fictícias. As datas públicas são reais.

**Segunda-feira, 21 de dezembro, 22h10.** Nair, do fiscal, escreve no grupo: "O relator homologou o acordo. Cobrança só em março. Preciso da linha nova amanhã cedo, a loja abre às 8h com proposta para janeiro."

**22h24.** Tobias, que cuida do ERP: "Estamos em congelamento até 5 de janeiro. Sexta o tribunal decidiu o contrário por 7 a 3. Mudo quando houver documento definitivo."

**22h31.** Nair: "Vale desde hoje."

**22h40.** Tobias: "Então manda assinado por você."

**22h41.** Nair visualizou e não respondeu.

**Terça, 7h15.** Ivone, da consultoria: "O projeto está pronto para virar em 1º de janeiro, como contratado. Mudança de escopo a gente orça."

**7h50.** Celso, diretor financeiro: "Gente, eu disse ao conselho que entraríamos em janeiro. Resolvam entre vocês."

**8h02.** Uma pessoa com acesso à tabela muda a data por cima da antiga. Funciona. Ninguém escreve no grupo quem foi.

### O silêncio das 22h41
É tentador ler medo em Nair, teimosia em Tobias e esperteza em Ivone. Comece pela explicação mais simples: cada um guardava um risco verdadeiro, e nenhum risco tinha dono combinado.

- **Nair sabe a regra e não controla o futuro dela.** Assinar "vale desde hoje" é verdade. O pedido de Tobias soa como "se cair, a culpa é sua". A decisão é provisória, e ela sabe.
- **Tobias responde pelo sistema no pior período do ano.** No ano passado, uma alteração pequena parou as lojas por uma manhã, e ninguém lembrou de quem pediu. O congelamento é a única proteção que ele conseguiu.
- **Ivone tem contrato com data.** Refazer sem combinar preço é trabalho de graça da equipe dela. Dizer isso às 7h15, com a loja abrindo, foi mau momento e boa informação.
- **Celso prometeu uma data que não era dele.** O "resolvam" passa adiante um problema que tem o nome dele.
- **A pessoa das 8h02 resolveu.** Sem ela, a loja abriria cobrando errado. O preço foi deixar a casa sem história e com uma mudança anônima.

Garry Gray e Susan Silbey dão uma lente para isso. Eles juntaram três estudos longos: uma fábrica, motoristas de caminhão e laboratórios de universidades, com centenas de entrevistas. A mesma autoridade aparece como **aliada**, **ameaça** ou **obstáculo**, conforme a posição de quem fala: quanto sabe do assunto, quanta autonomia tem e com que frequência lida com o fiscal [@gray2014, p. 96, 110 e 114]. Dentro da mesma organização as leituras variam. Quem trata disso todo dia tende a ver uma aliada. Quem tem autoridade própria e quase nunca encontra o fiscal tende a ver um obstáculo.

O estudo é sobre segurança do trabalho na América do Norte, e não sobre tributo no Brasil; a transposição é da aula. Ela ajuda a ouvir a conversa. Nair leu o comunicado como orientação de quem conhece. Tobias viu uma força de fora que muda de ideia de sexta para segunda. Lia, no caixa, vai ver uma linha na nota que ela tem de defender sem ter escolhido. Os três falam da mesma norma.

### Três assinaturas no lugar de uma
O pedido "manda assinado por você" junta três afirmações diferentes em uma pessoa só. Separe:

1. **"Li a fonte, e ela diz isto."** Nair pode assinar sem medo. É o ofício dela, e a afirmação continua verdadeira se o tribunal mudar em fevereiro.
2. **"A tabela diz o mesmo que a folha, e as contas de exemplo passaram."** Quem aprova assina, depois de ver a frase com o que mudou. Dalva, analista do fiscal que não escreveu a linha, serve. Tobias também.
3. **"Seguimos uma decisão provisória, e a empresa aceita o risco de ela cair."** Essa não cabe a nenhuma das duas. É de Celso, com o conselho avisado.

```svg alt="Três cartões. Nair assina que leu a fonte. Dalva assina que a tabela confere. Celso assina que a empresa aceita o risco. Uma seta aponta que se a decisão cair só o terceiro cartão é reaberto" legenda="Cada cartão tem uma frase e um nome. Se o plenário mudar tudo, os dois primeiros continuam verdadeiros. O terceiro volta à mesa, e é de quem tem autoridade para aceitar risco."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="12" y="12" width="376" height="68" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="28" y="39" text-anchor="start" font-size="16" fill="#34d399" font-weight="700">Nair</text><text x="28" y="63" text-anchor="start" font-size="15" fill="#e6edf3">Li a fonte, e ela diz isto.</text><path d="M322 56q8-22 14 0t14-4t18-2" fill="none" stroke="#34d399" stroke-width="2.5"/><rect x="12" y="92" width="376" height="68" rx="8" fill="#1d4468" stroke="#6aaeff" stroke-width="2.5"/><text x="28" y="119" text-anchor="start" font-size="16" fill="#6aaeff" font-weight="700">Dalva</text><text x="28" y="143" text-anchor="start" font-size="15" fill="#e6edf3">A tabela confere com a folha.</text><path d="M322 136q8-22 14 0t14-4t18-2" fill="none" stroke="#6aaeff" stroke-width="2.5"/><rect x="12" y="172" width="376" height="68" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="28" y="199" text-anchor="start" font-size="16" fill="#facc15" font-weight="700">Celso</text><text x="28" y="223" text-anchor="start" font-size="15" fill="#e6edf3">Aceitamos o risco de cair.</text><path d="M322 216q8-22 14 0t14-4t18-2" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M200 292V252" stroke="#fb8b8b" stroke-width="3"/><path d="M193 254l7-13 7 13z" fill="#fb8b8b"/><text x="200" y="314" text-anchor="middle" font-size="15" fill="#fb8b8b">se a decisão cair, só este reabre</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M200 294V250"/></circle></svg>
```

O congelamento também muda de forma. Tobias tem razão em não querer programa novo em dezembro. A linha da tabela é outro tipo de mudança: passa por um teste curto, tem volta em minutos e não troca código. Chame de **faixa de dados fiscais**, aberta durante o congelamento, com duas assinaturas e uma lista de verificação. Se a mudança pedir fórmula nova, ela sai da faixa e entra na fila comum.

**O preço dessa saída.** Ela ocupa Celso à noite, e ele preferia não ter essa folha. Custa plantão do fiscal em dezembro, com folga e pagamento combinados. Abre uma exceção no congelamento, e toda exceção atrai pedidos que não são fiscais. E deixa Ivone com uma conversa difícil: a data do contrato mudou por força maior ou por escolha? Isso se lê no contrato, com quem é da área jurídica.

A saída oposta também é defensável. Uma empresa com duas lojas e dez propostas por mês pode parar as propostas de janeiro por dois dias, esperar a orientação do dia 24 e corrigir à mão. Sai mais barato que montar faixa, plantão e três assinaturas.

### O que a mudança anônima merece
Alguém vai propor caçar o autor do clique das 8h02. Antes disso, pergunte o que a pessoa teria de fazer para agir certo naquela hora. A resposta foi: falar com quatro pessoas, e a única com poder para aceitar o risco escreveu "resolvam entre vocês". A regra a consertar é essa. Peça que a pessoa conte o que viu, retire o acesso direto de **todo mundo** e crie o caminho curto no mesmo dia. Tirar o acesso sem criar o caminho repete a manhã de terça em março.

**Um degrau acima.** Quem é principal escuta "manda assinado" e enxerga uma decisão sem dono, e não uma briga de colegas. Leva a Celso a terceira frase já escrita, com o custo de cada lado, e pede uma resposta até as 8h. Quem é diretora olha para as 7h50. Celso levou ao conselho uma data que dependia do tribunal, e depois devolveu o embaraço para duas pessoas sem poder para aceitar o risco. A correção começa pela próxima ida dele ao conselho: "a data é do poder público; o que eu prometo é o tempo que levamos para mudar". Uma casa em que o fiscal só pode acertar em silêncio foi desenhada assim por alguém com cargo.

## O registro que explica também acusa
Tobias tem outro motivo para não gostar da coluna nova, e demora a dizê-lo. "Se o sistema mostra que a regra foi lida no dia 22 e usada no dia 24, o fiscal vai perguntar pelos dois dias." Ele tem razão. A mesma coluna que salva uma conta honesta expõe um atraso.

Gray e Silbey contam um caso parecido, estudado por Katherine Kellogg em dois hospitais. Uma norma limitou as horas de trabalho de residentes. A direção dos dois evitou, de início, registrar as horas, com receio de produzir prova contra si [@gray2014, p. 133-134]. Sem registro, sobrava uma obediência de fachada.

A diferença entre os hospitais apareceu depois. Em um deles, pessoas de níveis diferentes conversavam em espaços comuns, como o refeitório, e chegaram a uma leitura partilhada da regra. As horas caíram ali. No outro, a hierarquia ficou intacta, e a fachada também [@gray2014, p. 134]. São dois hospitais, e a conclusão não vira lei. Ela aponta onde procurar: o obstáculo raramente é a falta de campo na tabela.

Para a Casa do Prumo, há três caminhos, todos com preço. Não registrar protege por um tempo e deixa a empresa sem defesa quando a pergunta vier. Registrar e usar cada atraso contra quem digitou garante que o próximo atraso será escondido. Registrar e combinar por escrito que o intervalo serve para consertar o caminho pede que a direção aguente ver os próprios números. O terceiro exige uma cautela: o que o registro significa diante do fisco é assunto da advogada, **antes** de ligar a coluna, e não depois. Ninguém deve apagar nem alterar registro para melhorar a aparência. Se alguém pedir isso, o canal é o jurídico ou o de integridade.

## Pôr uma pessoa do direito na equipe ajuda menos do que parece
A receita comum é juntar quem conhece a lei com quem programa. Nel Escher e colegas, da Universidade de Michigan, testaram a receita. Deram a 15 equipes o mesmo trecho da lei de falências dos Estados Unidos para virar programa. Nove equipes tinham só gente de computação; seis juntavam uma pessoa da computação e uma do direito.

- Das nove, **oito** fizeram um programa com a estrutura errada.
- Das seis mistas, **cinco** também erraram [@escher2024, p. 18-19].
- Quem errou não percebeu. Dos 19 participantes de computação, 15 aceitariam que o tribunal usasse o programa para decidir casos. Entre os seis do direito, nenhum [@escher2024, p. 24].

O que aconteceu nas equipes mistas é a parte útil. A pessoa do direito entendia o texto, explicava em voz alta e entregava um esquema com lacunas. A da computação seguia o papel, inclusive contra a correção falada. O papel virou a lei [@escher2024, p. 19-20]. Em um grupo, a explicação durou menos de um minuto. Em outro, passou de vinte, com exemplos inventados e discutidos, e ali quem programou recusou soltar o programa como juiz [@escher2024, p. 25].

São 25 pessoas, estudantes em boa parte, com cinco horas no máximo e um assunto só. Não prove com isso que mistura não serve. Leve três cuidados para a tabela fiscal: escreva casos de exemplo junto com quem conhece a norma; trate correção falada como mudança do papel, na hora; e pergunte a quem programou "o que este programa **não** sabe decidir?".

## O adiamento também cobra
Dois meses a mais parecem um presente. O caso do Reino Unido mostra a conta. O programa que tornaria digitais três impostos de empresas e autônomos foi anunciado em 2015 para estar pronto em 2020. Em dezembro de 2022, a parte da declaração anual foi adiada pela quarta vez. O custo estimado chegou a 1,3 bilhão de libras, alta de 400% em termos reais desde 2016 [@nao2023, p. 9].

O órgão de auditoria do Parlamento registrou o efeito sobre quem fazia os programas. Em agosto de 2021, algumas empresas de software tinham pouca vontade de desenvolver para o piloto: haviam perdido a confiança em que valia investir, porque o calendário da obrigação não era claro. O piloto esperava 15.500 contribuintes e terminou com 15 [@nao2023, p. 33]. A conclusão é que os adiamentos repetidos minaram a credibilidade do programa e aumentaram o custo [@nao2023, p. 13].

Há também o outro lado, no mesmo relatório: adiar foi, em 2017, um passo sensato, porque a tarefa era maior do que se pensava [@nao2023, p. 7]. O primeiro prazo é que não era realista. Adiamento bem usado compra teste. Adiamento sem plano compra descrença, e da próxima vez ninguém se prepara para "1º de março" por achar que haverá outro.

É um caso, contado por um órgão que avalia o governo, em outro país e com outro imposto. Não serve de previsão para a CBS. Serve de pergunta para a próxima reunião: **o que vamos ter pronto em 28 de fevereiro que não teríamos em 31 de dezembro?** Se a resposta for "os mesmos relatórios de andamento", os dois meses já foram gastos.

## Quem paga a mudança que ninguém votou
Aldo Bertolucci e Diogo Nascimento perguntaram a companhias abertas brasileiras quanto custa cumprir a lei tributária, sem contar o tributo. Na média das 25 que responderam, 0,32% da receita bruta. Entre as menores do grupo, até 100 milhões de reais por ano, 1,66%. E, se a legislação parasse de mudar, as empresas estimaram economizar 16,35% desse custo [@bertolucci2002].

Os autores avisam que a amostra é pequena e não vale para o país, e os dados são de 1999, antes da nota eletrônica. O padrão, porém, aparece em pesquisas de outros países que eles citam: o peso cai sobre os menores. A leitura para a arquitetura é da aula. A Casa do Prumo tem Nair, Tobias e consultoria. O fornecedor de areia dela tem um contador que atende sessenta clientes. Se a Casa exigir dele, em janeiro, uma nota perfeita com os campos novos, vai empurrar o custo para quem menos consegue pagar. Dá para mandar um exemplo preenchido, aceitar correção por dois meses e dizer com quem falar.

## Outros defeitos que passam no teste
**Somar o que é teste.** O comprador recebe uma nota de fevereiro com 104 reais de CBS destacada e lança o crédito. Não houve cobrança. O modo precisa viajar com o valor até a contabilidade.

**Compensar o que não se compensa.** Crédito de CBS não paga IBS, nem o contrário [@lc214, art. 47, § 1º]. Uma coluna única chamada "tributos novos" apaga a diferença.

**Fixar o município da loja.** A alíquota do IBS é a do destino da operação: o Estado e o município, somados [@lc214, art. 15]. Em 2027 a taxa é igual em todo lugar, e o defeito dorme. Acorda em 2029.

**Guardar "10,4%" no contrato.** Uma proposta com o número impresso promete uma taxa que a empresa não controla. "Tributos conforme a regra vigente na entrega" e a data da conta dizem mais.

**Corrigir a proposta antiga em silêncio.** Um exercício em "Agora você" mostra o preço.

## Quando esta estrutura é exagero
Um escritório com um serviço, uma cidade e um regime vive bem com o sistema do fornecedor e uma pasta com as normas lidas, cada uma com data. Duas datas em toda tabela do ERP também atrapalham: o telefone do cliente raramente precisa disso. Use onde a pergunta "o que sabíamos naquele dia?" tem consequência em dinheiro, em direito ou em confiança. E, se a sua tabela tiver mais de uma centena de linhas escritas à mão, pare: talvez a regra já peça outra forma, das que a seção "Linha a linha" compara.

# agora
## Para a segunda-feira: a ficha de uma linha
Antes de pedir um motor de regras, preencha uma ficha por mudança. O exemplo é a de 21 de dezembro, na Casa do Prumo. As fontes são reais, e as pessoas, fictícias.

| Campo | Preenchido |
|---|---|
| O que muda, em uma frase | CBS de 1º de janeiro a 28 de fevereiro de 2027: de cobrar para destacar |
| O que **não** muda | a taxa de 10,4%; a regra de 2026; a de março em diante |
| Tipo do ato e fonte | acordo homologado por decisão do relator, sujeito ao plenário; orientação conjunta de 24 de dezembro |
| Data do ato e data da leitura | 21 de dezembro; lido no dia 30 |
| Registro | preenchido pelo relógio do banco |
| Contas de exemplo | venda em 28 de fevereiro, venda em 1º de março, devolução em março de venda de fevereiro |
| Quem leu, quem conferiu, quem aceitou o risco | Nair; Dalva; Celso |
| O que faria a linha mudar | julgamento no plenário; lei nova; ato conjunto novo |
| Quem precisa saber hoje | caixas, vendas, contabilidade, fornecedores sem equipe fiscal |

Comece pelo segundo campo. "O que não muda" é o que o teste compara, e é onde aparecem os estragos. O último campo é o que mais fica em branco. Para Lia, no caixa, ele vira um cartão de duas linhas: "Este valor é um teste da reforma. Ele não entra no que o senhor ou a senhora paga até 28 de fevereiro."

A ficha não substitui parecer. Ela registra quem decidiu, com que fonte, e deixa a decisão fiscal com quem responde por ela.

## Quatro números para acompanhar a virada
Uma tela com quatro medidas diz mais que um relatório de andamento.

| Medida | Como contar | Para que serve |
|---|---|---|
| Tempo de regra | do ato publicado até a versão em uso | mostra se a casa cabe no aviso que a lei dá |
| Vendas sem versão | vendas do dia cuja regra usada não foi gravada | qualquer valor acima de zero é defeito |
| Diferenças sem motivo | linhas em que o ensaio e o cálculo atual divergem sem explicação escrita | trava ou libera a virada |
| Perguntas abertas | dúvidas jurídicas sem resposta, com dono e idade | impede que uma dúvida vire regra calada |

A primeira pede cuidado com o uso. Se virar meta individual, alguém voltará a data do registro para melhorar o número, e o teorema da seção "Linha a linha" cai junto. Meça o caminho, publique a mediana e o pior caso, e não ponha nome de pessoa na tela.

## Exercícios
::: exercicio Que data escolhe?
A Casa do Prumo tem quatro casos em março de 2027. (a) Entrega de cimento em 3 de março, com proposta de 15 de dezembro. (b) Devolução, em 8 de março, de uma porta entregue em 20 de fevereiro. (c) Conferência, em 10 de março, de uma nota de dezembro de 2026. (d) Uma cliente pagou metade em 25 de fevereiro, para receber em 12 de março. Para cada um, diga a data do fato que escolhe a regra, e o que você perguntaria a Nair.
:::

::: solucao
(a) 3 de março: o fornecimento. A proposta é uma promessa de preço, e não o fato gerador. A pergunta é comercial: quem absorve a diferença, se a proposta não falou de tributo?

(b) A da operação original, 20 de fevereiro [@lc214, art. 17]. Naquele dia a CBS era destacada, sem cobrança. Não há CBS a devolver em dinheiro. Pergunte como o documento de devolução deve mostrar isso.

(c) A data da nota, em 2026. A regra de dezembro precisa estar na tabela em março [@ctn, art. 144].

(d) É o caso difícil. A lei prevê antecipação no pagamento, com a alíquota da emissão da nota do pagamento ou do próprio pagamento, a que vier antes, e acerto na entrega com a alíquota do dia da entrega [@lc214, art. 10, § 4º]. No dia 25 de fevereiro os tributos novos ainda não incidiam, pela orientação de dezembro. Em 12 de março, incidem. Não achamos na orientação uma resposta para o pagamento que cruza essa data. Esta é a pergunta a levar por escrito, **antes** de março. Quem inventou uma resposta aqui perdeu o ponto.
:::

::: exercicio O acerto da entrega
Em um caso com taxas **inventadas**, a alíquota é 10,4% até dezembro de 2028 e 11,8% em 2029. A cliente paga 4 mil em novembro de 2028 e 6 mil em janeiro de 2029. A entrega é em fevereiro de 2029. Calcule as antecipações, o valor definitivo e a diferença. Depois diga o que o sistema precisa ter guardado em novembro.
:::

::: solucao
```python rodar
def antecipacao(parcelas, entrega, taxas):
    def taxa(dia):
        return next(t for ini, fim, t in taxas if ini <= dia <= fim)

    adiantado = sum(v * taxa(dia) for dia, v in parcelas) / 1000
    definitivo = sum(v for _, v in parcelas) * taxa(entrega) / 1000
    return adiantado, definitivo, definitivo - adiantado


taxas = [
    ("2028-01-01", "2028-12-31", 104),
    ("2029-01-01", "2029-12-31", 118),
]
parcelas = [("2028-11-10", 4000), ("2029-01-10", 6000)]
print(antecipacao(parcelas, "2029-02-05", taxas))
```

As antecipações somam 416 + 708 = 1.124. O definitivo é 10 mil a 11,8%, ou 1.180. Faltam 56, que entram como débito. Se a taxa tivesse caído, a diferença seria a favor da empresa, e a lei manda seguir a regra do pagamento a maior [@lc214, art. 10, § 4º].

Em novembro, o sistema precisa ter guardado o valor pago, a data, a alíquota usada, a versão da regra e a ligação com a venda. Sem a ligação, a entrega de fevereiro cobra 1.180 de novo.
:::

::: exercicio De onde vieram os 4,31?
No programa do ICMS, a diferença entre incluir e não incluir foi de 4,31 reais. Chame de $V$ o valor da mercadoria, de $c$ a soma das taxas novas e de $t$ a taxa do ICMS por dentro. Encontre a fórmula da diferença sem arredondar, calcule para $V = 200$, $c = 0{,}105$ e $t = 0{,}17$, e explique por que o resultado não é igual.
:::

::: solucao
Incluindo, a base é $V(1+c)/(1-t)$. Sem incluir, $V/(1-t)$. A diferença de ICMS é

$$ \Delta = V c \cdot \frac{t}{1-t} $$

Com os números, $21 \times 0{,}17 / 0{,}83 \approx 4{,}301$, ou 4,30. O programa deu 4,31 porque arredondou a base ao centavo e depois o imposto, em cada um dos dois casos. São dois arredondamentos de cada lado, e os erros se somaram.

A fórmula ensina mais que o centavo. A diferença cresce com $c$. Em 2027, $c$ é 10,5%. Ela vai mudar em cada ano em que as taxas de referência mudarem, enquanto o ICMS encolhe.
:::

::: exercicio Duas versões no mesmo segundo
Dois analistas registram versões do mesmo tributo no mesmo instante $k$. Mostre que a definição de $R(d, s)$ deixa de dar uma resposta única. Proponha uma regra que conserte e diga por que "a última que chegou" pede cuidado.
:::

::: solucao
A definição escolhe a versão de maior instante $\le s$. Se duas têm o mesmo $k$ e ele é o maior, as duas são candidatas. Se $P$ e $P'$ diferem em algum dia $d$, a fórmula aponta duas respostas para $d$.

Conserto: numerar as versões de cada tributo com um inteiro que só cresce, dado pelo banco dentro da transação, e escolher a de maior número entre as registradas até $s$. O teorema da primeira seção continua valendo, com o número no papel do instante.

"A última que chegou" pede cuidado porque a segunda pessoa talvez tenha partido da versão anterior, sem ver a da colega. O número desempata a conta e esconde a perda. Peça que cada versão diga **qual versão ela substitui**, e recuse a que aponta para uma já substituída. É a mesma ideia de duas pessoas que mudaram a mesma linha em um arquivo.
:::

::: exercicio As 320 propostas
Entre 12 e 21 de dezembro, a Casa do Prumo mandou 320 propostas para entrega em janeiro, com valor médio de 1.850 reais e CBS de 10,4% somada ao preço. Pela regra registrada no dia 22, essa CBS não será cobrada em janeiro. Vendas propõe ficar quieta: "se alguém reclamar, a gente refaz". Calcule o valor envolvido e escreva a mensagem aos clientes, em até seis frases.
:::

::: solucao
O valor é $320 \times 1.850 \times 0{,}104 = 61.568$ reais.

Uma versão: "Em 15 de dezembro enviamos uma proposta com 192,40 reais de CBS, a contribuição nova. No dia 21, a cobrança foi adiada para 1º de março. Para entregas até 28 de fevereiro, esse valor sai da proposta; a nova está anexada. Uma decisão do STF ainda pode mudar a data. Se mudar antes da sua entrega, avisamos antes de cobrar qualquer diferença. Dúvidas: Rui, no telefone da loja."

**Correção, de 0 a 5.** Diz o que muda no bolso da pessoa, com valor (1). Não culpa a lei nem o sistema pela proposta antiga, que estava certa no dia (1). Conta a incerteza sem assustar (1). Promete algo que a empresa controla (1). Manda a proposta refeita, em vez de esperar reclamação (1).

O silêncio tem defesa: refazer 320 propostas custa horas em semana de festas, e muita gente nem fecharia a compra. O preço é que só recebe o dinheiro de volta quem sabe reclamar. E 61.568 reais somados à margem por um erro que a casa conhece deixam de ser erro. Uma saída do meio é corrigir em lote, começar pelas entregas mais próximas e avisar as outras por mensagem curta.
:::

## Uma questão de qualificação: a Rede Ipê em 26 de dezembro
A Rede Ipê, fictícia, vende material elétrico em três Estados. Em 26 de dezembro de 2026, você recebe este quadro:

- o ERP tem uma tabela de alíquotas com data de início, sem fim, sem versão e sem fonte;
- no Estado A, a Fazenda manda incluir IBS e CBS na base do ICMS a partir da cobrança efetiva; no Estado B, não há resposta publicada; no Estado C, uma filial tem decisão judicial provisória que dispensa a inclusão;
- o fornecedor promete uma atualização "completa" para 15 de fevereiro, com teste de duas semanas;
- a diretora comercial quer tabela de preços para o ano inteiro, impressa, até 5 de janeiro;
- o fiscal tem duas pessoas, e uma sai de licença em fevereiro;
- a compra de uma prefeitura, com entrega em abril, será paga em 60 dias.

Escreva, em até duas páginas: o que fica pronto até 31 de janeiro e o que fica para depois; o que você recusa; as perguntas que não pode responder e a quem elas vão; e o que faria você mudar de plano.

::: solucao Uma resposta defensável
**Primeiro, parar a perda de história.** Nesta semana, copiar a tabela atual como versão 1, com o instante do registro e a anotação "fonte desconhecida". Daí em diante, só versão nova. Isso cabe em dias, mesmo com o produto do fornecedor em aberto.

**Até 31 de janeiro.** Colunas de fim, modo, fonte, Estado e posição seguida. A verificação de buraco e sobreposição. Vinte contas de exemplo assinadas pelo fiscal: venda, devolução e adiantamento nas viradas de fevereiro para março, em cada Estado, e uma da filial com decisão. As vinte são também o teste do que o fornecedor entregar.

**O que fica para depois.** Vigências de 2029, sem taxa: a tabela aceita "ainda não fixada". O projeto registra a data em que alguém volta ao assunto.

**O que recuso.** A tabela de preços do ano inteiro com tributo embutido. Ofereço preço sem os tributos novos e uma consulta por data de entrega. O custo é real: vendas perde uma folha simples, e representantes de rua vão precisar de sinal de celular. Uma folha impressa válida até 28 de fevereiro é um meio-termo honesto.

**As perguntas que não respondo.** Ao fiscal e à advogada: o que fazer no Estado B sem posição publicada; se a decisão da filial alcança as outras; o que acontece com as notas emitidas se ela cair; que regra especial segue a venda para a prefeitura e em que data nasce o tributo. Ao fornecedor: se a atualização guarda versão e fonte, e o que acontece com as minhas linhas.

**As pessoas.** Duas pessoas no fiscal, com uma saindo em fevereiro, é o maior risco do quadro, e não aparece em nenhum item técnico. Peço à diretoria uma terceira pessoa por três meses, ou que tire outra entrega das duas. A licença não se discute.

**O que me faria mudar.** O plenário decide; o fornecedor mostra, com as minhas vinte contas, que já faz tudo; ou o Estado B publica posição.

**Critérios, de 0 a 10.** Interrompe a perda de história antes de construir (2). Distingue o que é data, o que é modo e o que é interpretação por Estado (2). Usa contas de exemplo como critério de aceite do fornecedor (1). Declara as perguntas jurídicas e o destino delas (2). Recusa com alternativa e com o custo dito (1). Trata a falta de gente como risco do projeto (1). Diz o que mudaria o plano (1). Perde dois pontos quem afirmar uma resposta para o Estado B ou para a prefeitura sem fonte.
:::

Outra resposta boa espera o fornecedor e gasta janeiro só com as contas de exemplo e a coleta de fontes. Ela aposta na data de 15 de fevereiro, com duas semanas de folga. Defenda-a dizendo o que faria no dia 16 se o pacote não viesse.

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quanto tempo passa entre a mudança de uma norma tributária federal e o aparecimento dela no texto consolidado oficial, no Brasil?

**Método.** Repetir a parte de medida do estudo alemão [@prior2026]. Escolher duas leis muito alteradas. Listar as alterações de um período pelo diário oficial, com a data de início de efeito. Guardar uma cópia datada do texto consolidado por dia e registrar o primeiro dia em que cada alteração aparece.

**O acréscimo brasileiro.** Marcar as mudanças que vieram de decisão judicial, que talvez não apareçam nunca no texto da lei, e ver se o portal traz algum aviso.

**Dado.** Público. Respeite as regras de acesso do portal e a carga sobre ele: uma leitura por dia resolve.

**Ameaças à validade.** Medir de um único portal; perder alterações que nunca foram incorporadas; confundir a data da página com a data em que ela ficou visível; e escolher leis agitadas, que atrasam mais que a média.

**O que cada resultado mudaria.** Se o atraso for de horas, a consolidação serve de fonte de partida para o ERP. Se for de dias, a linha da tabela precisa citar o diário. Se as decisões judiciais não aparecerem, a tabela precisa de uma segunda lista de vigilância, com dono.

# lembrar
## O que está firme, o que foi medido e o que é escolha
| Afirmação | Que tipo de coisa é |
|---|---|
| Com registro que só cresce, a resposta antiga não muda | provado nesta aula |
| O maior fim visto até ali acha todo buraco e toda sobreposição | provado nesta aula |
| O lançamento segue a lei da data do fato gerador | texto de lei [@ctn, art. 144] |
| A devolução usa a alíquota da operação original | texto de lei [@lc214, art. 17] |
| A cobrança começa em 1º de março de 2027 | decisão provisória e orientação, lidas em 30/12/2026 |
| IBS e CBS entram na base do ICMS | posição de alguns Estados, em disputa |
| O texto consolidado pode atrasar | medido em quatro leis alemãs [@prior2026] |
| Juntar direito e computação não garante programa certo | experimento pequeno, com 15 equipes [@escher2024] |
| Três assinaturas, faixa de dados fiscais, ficha | proposta da aula, sem estudo que a compare |

**Até onde lemos.** Das 24 obras e normas citadas aqui, três foram lidas só no resumo, e isso está dito em cada uma. As leis foram lidas nos artigos citados, e não por inteiro.

## O que envelhece, e quando reler
Esta aula tem prazo de validade, como as regras de que ela fala.

- **Antes de 1º de março de 2027:** veja se o plenário do STF julgou o acordo, e se saiu ato novo da Receita Federal e do Comitê Gestor.
- **Toda semana, até março:** a versão das notas técnicas do documento que você emite, no portal de cada um.
- **No fim de cada ano:** a resolução do Senado com a taxa de referência do ano seguinte [@adct, art. 130].
- **Antes de 2029:** as taxas do IBS por Estado e município, e a posição do seu Estado sobre a base do ICMS.

Nenhuma decisão fiscal deve sair desta página. Ela ensina a construir um sistema que aguenta a mudança. O que é devido, em cada caso, é com a contadora, o advogado ou o fiscal da sua empresa, que responde por isso.

## O que continua em disputa
**Tabela, linguagem ou fornecedor?** A equipe do Catala defende que a lei e o programa sejam escritos lado a lado, por jurista e programador [@merigoux2021]. Escher e colegas olham equipes trabalhando e pedem mais ceticismo: a tradução depende das pessoas e das disciplinas, e o erro é parte estrutural do trabalho [@escher2024, p. 26]. Eles não se contradizem por inteiro. O Catala oferece um papel comum, e o experimento mostra o que acontece quando o papel comum é ruim. Falta o teste que compararia as duas coisas com o mesmo trecho de lei; não o encontramos nesta busca.

**Quem interpreta quando o texto cala?** O caso do ICMS mostra que o programa não consegue ficar neutro. Incluir é seguir a Fazenda. Excluir é seguir uma tese. "Perguntar a cada nota" é parar a loja. Toda opção é uma posição jurídica, e o sistema deve mostrar qual está usando, e por ordem de quem.

**Adiar ajuda?** A economia tem argumentos para os dois lados, e o relatório britânico também. Um estudo brasileiro sobre o que as empresas fizeram com os dois meses seria valioso, e ainda não pode existir.

## Perguntas em aberto, e como investigar
1. **Quanto da mudança fiscal cabe em dado?** Pegue doze meses de mudanças em um ERP e classifique cada uma: data, taxa, modo, fórmula, formato do arquivo. Ameaça: quem classifica conhece o sistema e tende a ver dado onde houve programa. Use duas pessoas e meça a concordância.
2. **A assinatura dividida reduz mudança anônima?** Compare filiais antes e depois. Ameaça: a atenção extra durante o estudo muda o comportamento.
3. **Quem paga o erro de janeiro?** Siga notas corrigidas por tamanho de fornecedor. Ameaça: os menores corrigem por telefone, e nada fica registrado.

## O que faria esta aula mudar de conselho
- Se os fornecedores de ERP passarem a entregar versão, fonte e instante do registro por padrão, a tabela própria perde o motivo.
- Se o poder público publicar as regras em formato que o computador lê, com data e versão, a digitação de Nair vira conferência.
- Se a maior parte das suas mudanças for de fórmula, a tabela com vigência resolve a parte pequena do problema, e um motor passa a valer o preço.
- Se um estudo mostrar que a segunda assinatura vira carimbo, tire a assinatura e aumente os testes.

## Cinco perguntas para levar
1. Que regra o sistema usou nesta nota, de que fonte, e desde quando sabíamos dela?
2. Se a data mudar hoje à noite, quem lê, quem confere e quem aceita o risco?
3. O modo, cobrar ou destacar, chega até a contabilidade?
4. Qual das nossas regras segue uma posição em disputa, e quem escolheu?
5. Quem fora da sala vai explicar esta linha a um cliente, e já recebeu a explicação?

**Um degrau acima, para fechar.** Quem é principal troca a promessa "estaremos prontos em março" por uma que depende da casa: "levamos quatro horas entre a decisão publicada e a regra em uso, com duas pessoas". Quem é diretora pergunta por que essas quatro horas eram quatro dias, e olha para a própria agenda. Em dezembro, a resposta que faltava era a da diretoria.
