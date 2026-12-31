# ideia
## A máquina não vê a norma: ela vê um resto dela
*Textos oficiais lidos em 30 de dezembro de 2026, para estudo. Nada aqui é orientação jurídica nem de auditoria. Confirme alcance, redação e prazo com quem responde por isso na sua organização.*

A primeira passada deu duas perguntas: a máquina consegue ver o fato? A resposta é uma só? Elas funcionam em uma reunião. Falta dizer **por que** funcionam, o que fazer quando a resposta é "mais ou menos", e o que responder a quem pergunta "então, quantos por cento?".

Comece por um caso pequeno. A norma pede a revisão "periódica e tempestiva" das permissões de acesso [@cmn4893, art. 3º, § 9º, II]. O Banco Jequitibá decidiu que isso quer dizer 90 dias. A regra de Bento lê duas coisas: a data da última revisão e se há uma assinatura. Data de ontem, assinatura presente, luz verde.

Só que a chefe assinou 214 permissões em quatro minutos, sem abrir nenhuma. A regra viu data e assinatura. A norma pedia uma **revisão**. A distância entre as duas coisas não é defeito do programa. Ela existe em quase toda regra automática, e dá para descrevê-la com precisão.

::: definicao Traço, nesta aula
O que a máquina consegue ler sobre uma situação: uma data, uma região, uma lista, uma assinatura. Duas situações com o mesmo traço são **iguais para a regra**, mesmo que uma cumpra a norma e a outra não.
:::

## Duas cercas em volta de uma verdade
Se a revisão tem mais de 90 dias, o combinado da casa foi quebrado, sem discussão. Ter data recente é uma condição **necessária**: sem ela, não cumpre. E ter data recente garante que alguém revisou? Não. A condição não é **suficiente**.

Isso dá duas cercas. A de fora separa o que com certeza descumpre. A de dentro, quando existe, separa o que com certeza cumpre. No meio fica a dúvida.

```svg alt="Retângulo vermelho, descumpre; dentro dele, uma área amarela, não sei; no centro, uma área verde, cumpre; um contorno tracejado, a verdade, passa pelo meio da área amarela" legenda="A regra só responde com certeza no vermelho e no verde. O contorno tracejado é a norma: ele corta a área amarela, e a máquina não o vê."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">A regra vê duas cercas, e não a verdade</text><rect x="14" y="42" width="372" height="196" rx="14" fill="#fb8b8b" fill-opacity="0.14" stroke="#fb8b8b" stroke-width="2.5"/><rect x="62" y="74" width="276" height="154" rx="70" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><rect x="96" y="96" width="196" height="110" rx="52" fill="none" stroke="#e6edf3" stroke-width="2" stroke-dasharray="6 5"/><rect x="124" y="122" width="136" height="58" rx="28" fill="#34d399" fill-opacity="0.3" stroke="#34d399" stroke-width="2.5"/><text x="200" y="64" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">descumpre</text><text x="200" y="91" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">não sei</text><text x="192" y="156" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">cumpre</text><text x="192" y="114" font-size="15" fill="#e6edf3" text-anchor="middle">verdade</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="6s" repeatCount="indefinite" path="M34 214 C120 236 300 238 330 200 C330 150 300 150 250 150"/></circle><text x="200" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">tracejado: a norma, que a regra não vê</text></svg>
```

::: teorema A regra que nunca mente
Junte todas as situações em grupos com o mesmo traço. Uma regra que só lê o traço e nunca dá um veredito errado precisa responder assim:
**1.** "cumpre", só nos grupos em que toda situação cumpre;
**2.** "descumpre", só nos grupos em que nenhuma cumpre;
**3.** "não sei", em todo grupo misturado.
Logo, uma regra com duas respostas e sem erro só existe quando **não há grupo misturado**, isto é, quando o traço determina a resposta.
:::

::: demonstracao
A regra só recebe o traço. Então ela dá a mesma resposta a todas as situações de um grupo. Em um grupo misturado, há uma situação que cumpre e outra que não cumpre. Responder "cumpre" erra na segunda. Responder "descumpre" erra na primeira. Resta uma resposta que não afirma nada. Nos outros grupos, a resposta única da linha 1 ou da linha 2 acerta em todas as situações, e "não sei" seria excesso de cautela. Sem grupo misturado, a terceira resposta nunca é usada. Com um grupo misturado, qualquer regra de duas respostas erra em alguém.
:::

As duas perguntas da primeira passada são as duas metades do teorema. "A máquina vê o fato?" pergunta pelo traço. "A resposta é única?" pergunta se existe grupo misturado.

O raciocínio dá também os dois únicos jeitos de encolher a dúvida, e eles são muito diferentes:

- **Ver melhor.** Acrescentar ao traço o tempo gasto em cada permissão, ou quantas foram retiradas. O grupo misturado se divide.
- **Decidir antes.** Alguém com autoridade escreve: "para nós, revisão é assinatura em até 90 dias". O grupo deixa de ser misturado porque a **pergunta mudou**.

O segundo é legítimo e comum. O perigo é fazê-lo sem perceber, dentro de um programa, e continuar chamando o resultado de "a norma".

## Núcleo e penumbra: o direito chegou antes
O teórico inglês Herbert Hart descreveu algo muito parecido com palavras. Toda regra tem um núcleo de sentido assentado, em que a aplicação não gera dúvida. Tem também uma penumbra de casos discutíveis, em que as palavras nem se aplicam com clareza nem estão claramente fora. O exemplo dele é a placa que proíbe veículos no parque [@baratella2020, p. 30]. Um carro, sim. Um patinete? Lemos a ideia na dissertação de Angelo Baratella, na PUC do Paraná, e não no livro de Hart.

A tradução é tentadora: a máquina fica com o núcleo, a pessoa com a penumbra. Ela ajuda e engana em um ponto. Os dois desenhos medem coisas diferentes. A penumbra de Hart vem das **palavras**. O nosso "não sei" vem do **traço**. "Prazo de dez dias" tem pouca penumbra e vira um grande "não sei" se ninguém registra a data do contrato. "Dado sensível" tem muita penumbra e pode ser decidido por máquina no dia em que a casa etiqueta cada campo.

Por isso a pergunta "esta norma é clara?" não substitui "o que a máquina consegue ler?". Você precisa das duas.

## Uma briga de quarenta anos
Em 1986, um grupo do Imperial College anunciou ter posto parte da lei britânica de nacionalidade em um programa. No mesmo ano, Philip Leith publicou uma resposta com um título pouco diplomático, sobre erros fundamentais na programação lógica do direito. Para ele, a equipe tinha uma visão confusa do processo jurídico [@leith1986]. Lemos o resumo.

A discussão voltou com outro nome, **regras como código**: publicar a lei também em forma que um programa execute. A crítica de Leith reaparece quase igual. Quem codifica não copia a lei. Escolhe uma leitura e a congela. [aula:regula60] e [aula:ibscbs] mostram linguagens feitas para isso, em textos que já são cálculos. Aqui a pergunta é a do meio: normas de segurança e de risco, em que um artigo manda fazer uma lista e o seguinte manda agir com prudência.

Uma terceira tradição chegou pela porta dos fundos. Equipes de infraestrutura passaram a escrever em arquivos o que um sistema pode ou não pode ter, e a barrar mudanças que violem o arquivo. Chamam isso de **política como código**. Ruben Opdebeeck e colegas examinaram 10.560 desses arquivos em 499 projetos abertos e acharam 12 categorias de assunto, com infraestrutura e segurança à frente [@opdebeeck2026]. O arquivo diz o que é proibido. Quando a regra vem de uma norma, falta dizer mais duas coisas: **qual leitura** do texto ele executa e **quem** a aprovou. Essa exigência é da aula, e não do estudo.

## O que fica com as vizinhas
Achar o dever em um artigo é assunto de [aula:norma]. Provar que um controle aconteceu, e quanto vale um "não achei nada", de [aula:controleevidencia]. Os controles novos da 5.274 estão em [aula:cmn5274]. Quando barrar e quando avisar, com a conta dos avisos, em [aula:fitness] e [aula:tiposfitness]. A escolha entre regra e critério, em [aula:principios].

Aqui ficam quatro perguntas. Quanto de uma norma vira código, e por que essa resposta tem tantos números? O que acontece com o sentido no caminho? Quando a automação cumpre a regra e estraga o motivo? E quem ganha poder quando o número mora em um programa?

# imagine
## O que a piscina ainda esconde
**A catraca não sabe por que existe.** Ela confere a carteirinha. O motivo era evitar afogamento: para ter a carteirinha, a pessoa fazia um exame de natação. O clube parou de pedir o exame em março. A catraca continua funcionando, e ninguém percebeu, porque ela nunca verificou o exame. Verificava o cartão.

**A catraca muda quem entra.** O avô que esqueceu o cartão volta para casa. O menino magro passa por baixo. As pessoas se ajustam ao que é conferido, e o ajuste não vai sempre na direção que o clube queria.

**Quem regula a catraca manda na piscina.** O técnico da manutenção pode mudar o horário de abertura girando um parafuso. Ele nunca foi eleito para a diretoria do clube e não tem intenção de mandar em nada.

**A salva-vidas também erra.** Ela se cansa, conversa, favorece quem conhece. A comparação justa não é entre uma catraca e uma salva-vidas perfeita. É entre os erros de uma e os da outra, e entre quem consegue reclamar de cada erro.

# preveja
## Cinquenta e dois programas para um limite de velocidade
Não existe regra que pareça mais pronta para a máquina do que um limite de velocidade. O fato é um número. A placa é outro. Preveja: se 52 pessoas programarem, cada uma sozinha, a contagem de infrações da **mesma** viagem, com os mesmos dados, os resultados ficam parecidos?

Lisa Shay e colegas fizeram o teste. Um carro com sensor registrou a velocidade em um trajeto de uma hora. O número de multas foi de **nenhuma** até **uma por leitura** acima do limite. Um dos grupos recebeu uma especificação revisada por alguém do direito, e a diferença diminuiu sem sumir [@shay2016]. Lemos o resumo do capítulo, e não o texto completo.

Faça a sua versão. O programa abaixo tem uma viagem inventada, de 60 segundos, e sete leituras defensáveis de "passou do limite".

```svg alt="Linha da velocidade ao longo de 60 segundos, com quatro trechos acima do limite tracejado de 80: um curto e baixo, um longo e alto, um médio e um pico de um segundo" legenda="O que está em vermelho passou de 80. Conte as infrações antes de rodar o programa e anote a sua regra."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Uma viagem de 60 segundos, limite de 80</text><rect x="82" y="137.6" width="17.4" height="10.4" rx="4" fill="#fb8b8b" fill-opacity="0.35"/><rect x="140" y="90.8" width="69.6" height="57.2" rx="4" fill="#fb8b8b" fill-opacity="0.35"/><rect x="221.2" y="106.4" width="52.2" height="41.6" rx="4" fill="#fb8b8b" fill-opacity="0.35"/><rect x="319.8" y="70" width="5.8" height="78" rx="4" fill="#fb8b8b" fill-opacity="0.35"/><path d="M24 158.4L82 158.4L82 137.6L99.4 137.6L99.4 153.2L140 153.2L140 90.8L209.6 90.8L209.6 148L221.2 148L221.2 106.4L273.4 106.4L273.4 163.6L319.8 163.6L319.8 70L325.6 70L325.6 168.8L372 168.8" fill="none" stroke="#6aaeff" stroke-width="3" stroke-linecap="round" /><path d="M24 148H372" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-dasharray="6 5"/><path d="M24 200H372" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" /><text x="26" y="142" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">80</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="6s" repeatCount="indefinite" path="M24 158.4L82 158.4L82 137.6L99.4 137.6L99.4 153.2L140 153.2L140 90.8L209.6 90.8L209.6 148L221.2 148L221.2 106.4L273.4 106.4L273.4 163.6L319.8 163.6L319.8 70L325.6 70L325.6 168.8L372 168.8"/></circle><text x="200" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">tempo, uma leitura por segundo</text><text x="200" y="248" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">quantas infrações você conta?</text></svg>
```

```python rodar
from itertools import groupby

LIMITE = 80
# um trecho de 60 segundos, uma leitura por segundo
fala = [(10, 78), (3, 82), (7, 79), (12, 91), (2, 80), (9, 88), (8, 77), (1, 95), (8, 76)]
leituras = [v for dura, v in fala for _ in range(dura)]


def trechos(folga=0, minimo=1):
    acima = groupby(leituras, lambda v: v > LIMITE + folga)
    tamanhos = [len(list(g)) for passou, g in acima if passou]
    return sum(t >= minimo for t in tamanhos)


casos = [
    ("cada segundo acima", sum(v > LIMITE for v in leituras)),
    ("cada trecho seguido", trechos()),
    ("trecho de 5 s ou mais", trechos(minimo=5)),
    ("trecho com folga de 10", trechos(folga=10)),
    ("as duas coisas", trechos(folga=10, minimo=5)),
    ("uma por viagem", int(max(leituras) > LIMITE)),
    ("média da viagem", int(sum(leituras) / 60 > LIMITE + 5)),
]
for nome, multas in casos:
    print(f"{nome:<24}{multas:>3}")
```

De 25 a zero, com a mesma viagem. Nenhuma linha está errada. Cada uma respondeu a uma pergunta que o texto não fez: o que é **uma** infração? Existe folga? Quanto tempo conta?

O artigo tinha uma penumbra que ninguém via, porque o número 80 chamava toda a atenção. Vale para "dez dias após a contratação" e para "acesso de fora da rede". O número está lá. A **unidade** de contar, não.

## "Quem é do direito vai codificar igual"
Os 52 eram programadores. Preveja o que acontece com três pessoas experientes em codificar leis, diante dos mesmos artigos.

Alice Witt e colegas fizeram isso com trechos da lei australiana de direitos autorais. Elias Horner e coautores, entre eles Guido Governatori, que assina os dois trabalhos, resumem os números. Trabalhando em separado, os codificadores deram os mesmos nomes às coisas em 0% a 10% dos casos. **Nenhuma** regra saiu idêntica, e só 3% diziam o mesmo com outras palavras. Depois de combinarem um vocabulário comum, a concordância exata subiu para 30% a 56% nos termos e 10% a 30% nas regras. Contando as equivalentes, as regras chegaram a 26% a 53% [@horner2025, p. 25-26].

| | Sozinhos | Com vocabulário combinado |
|---|---|---|
| Termos idênticos | 0% a 10% | 30% a 56% |
| Regras idênticas | 0% | 10% a 30% |
| Regras com o mesmo sentido | cerca de 3% | 26% a 53% |

Leia a tabela por dois lados. Combinar as palavras **antes** foi o que mais ajudou, e custa uma reunião. E, mesmo com ela, no melhor caso quase metade das regras ainda dizia coisas diferentes. O artigo original conclui que a validação técnica melhora a semelhança e não dispensa a avaliação jurídica [@witt2023]. Dele lemos o resumo.

São três pessoas e uma lei. O número não se transporta. A ordem de trabalho, sim: primeiro o glossário, depois a regra.

## "Na dúvida, o programa será mais generoso"
Há quem tema que automatizar afrouxe a norma. Preveja o que quinze equipes fizeram com uma expressão aberta, "dificuldade indevida", ao transformar em programa um trecho da lei americana de falências.

O experimento de Nel Escher e colegas aparece em [aula:ibscbs] pelo lado dos erros de estrutura. Aqui interessa a palavra aberta. Das nove equipes só de computação, **nenhuma** percebeu que a expressão era ambígua. Seis a repetiram para a pessoa usuária responder. As seis equipes mistas perceberam, e **cinco** a resolveram trocando o critério dos tribunais por algo mais nítido e **mais duro** [@escher2024, p. 21-23]. "Padrão mínimo de vida", por exemplo, virou a linha oficial de pobreza. Muitos tribunais já tinham perdoado dívidas de quem estava acima dela.

O motivo é honesto. Pessoas do direito achavam que o computador trabalha melhor com linhas claras, e escolheram a leitura que cabia nele. A ferramenta escolheu a interpretação.

Guarde a pergunta para a próxima regra que você ler: *este limite está aqui porque alguém o decidiu, ou porque era o que dava para programar?* Os autores tratam a inclinação para o lado mais duro como algo a investigar, e não como lei geral [@escher2024, p. 28].

## "A pessoa erra menos que a máquina"
O INSS nega pedidos de benefício de dois modos: por análise de servidores e por processamento automático. O Tribunal de Contas da União examinou negativas dos dois. Preveja qual errou mais.

Entre as negativas **manuais** de 2023, 13,20% tinham desconformidade. Entre as **automáticas** de janeiro a maio de 2024, 10,94%. As duas acima do que o tribunal considera aceitável [@tcu2025]. Lemos a notícia oficial, e não o acórdão.

Não conclua que a máquina é melhor. Os períodos são outros, e os pedidos que chegam a cada fila também. Conclua que "deixe com uma pessoa" não é sinônimo de seguro. O relator apontou uma causa para o erro humano: a produtividade era contada por número de processos, e negar é o caminho mais rápido [@tcu2025]. Uma pessoa com meta errada também é uma máquina.

O caso volta em "Quebre de propósito", com o relatório de dentro. Ali a diferença entre os dois erros fica clara.

# rodar
## O exame que quase todo painel pinta de verde
Volte à revisão de acessos. A regra de Bento lê o prazo e a assinatura. Oito casos inventados foram apurados depois, um a um, por Odete. O programa junta os casos com o mesmo traço e responde como manda o teorema.

```python rodar
from collections import defaultdict

# o que a máquina vê (dias, assinatura) e a verdade
# que uma pessoa apurou depois: a revisão foi de verdade?
casos = [
    (30, True, True),
    (45, True, True),
    (45, True, False),
    (80, True, True),
    (80, True, False),
    (95, True, False),
    (120, True, False),
    (20, False, False),
]
vistos = defaultdict(set)
for dias, assinada, cumpre in casos:
    vistos[dias <= 90, assinada].add(cumpre)
nomes = {(True,): "CUMPRE", (False,): "DESCUMPRE"}
for (no_prazo, assinada), respostas in vistos.items():
    veredito = nomes.get(tuple(respostas), "NÃO SEI")
    print(f"no prazo={no_prazo!s:<5} assinada={assinada!s:<5}", veredito)
```

Repare na primeira linha. Prazo em dia e assinatura presente: é o caso mais comum da casa, e a resposta honesta é **não sei**. O painel de Bento mostrava "cumpre".

Isso não torna a regra inútil. Ela acerta sempre que diz "descumpre", e esse é um serviço de verdade. O erro está no nome da outra luz. Troque "cumpre" por **"não derrubada"**. Uma frase como "dos 1.200 acessos, 1.143 não foram derrubados, e 57 descumprem" diz o que a máquina sabe. O que fazer com os 1.143 é uma decisão: sortear 30 para Odete abrir por mês, por exemplo. O tamanho dessa amostra está em [aula:respostaseguranca].

A metade honesta da regra tem uma propriedade boa: um alarme dela não precisa de debate. Para barrar, use a cerca de fora. Para **liberar** sem ninguém olhar, você precisa da de dentro, que é muito mais rara.

## Um percentual, quatro respostas
"Quanto da norma já virou código?" O conselho quer um número. Vamos produzir quatro, todos verdadeiros.

Escolhemos 20 ordens da Resolução 4.893: as 18 dos parágrafos 8º, 9º, 11 e 12 do artigo 3º, que detalham vulnerabilidades, acesso, rede e certificados, e dois prazos, o de levar o relatório anual até 31 de março e o de comunicar a contratação em até dez dias [@cmn4893, art. 3º, §§ 8º, 9º, 11 e 12, art. 8º, § 2º, II, e art. 15, § 2º]. Para cada uma, perguntamos que cerca um programa consegue ter.

| Modo | O que a máquina consegue | Ordens |
|---|---|---|
| **Decide** | As duas cercas, se a lista de origem está completa | 3 |
| **Derruba** | Só a de fora: mostra que falhou, não que cumpriu | 13 |
| **Só acha** | Diz se existe um documento ou uma ferramenta | 4 |

A classificação é nossa, feita por uma pessoa só, e a parte "Linha a linha" mostra uma por uma. Outra pessoa mudaria algumas. O volume de exames abaixo é inventado.

```sql rodar
create table ordem(modo text, quantas int, exames int);
-- modo da máquina, ordens da norma, exames por mês
insert into ordem values
  ('decide',   3, 4100),
  ('derruba', 13,  880),
  ('só acha', 4,   20);
select modo, quantas,
  round(100.0 * quantas / sum(quantas) over ()) as pct_ordens,
  round(100.0 * exames / sum(exames) over ()) as pct_exames
from ordem order by exames desc;
```

```svg alt="Quatro barras para a mesma lista: 15% decide só, 80% ajuda, 100% tem algum arquivo e 82% dos exames do mês" legenda="As três primeiras barras contam ordens. A última conta exames, com volumes inventados. Nenhuma é falsa."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Quanto da norma virou código?</text><text x="14" y="60" font-size="15" fill="#e6edf3" text-anchor="start">ordens que a máquina decide só</text><rect x="14" y="66" width="310" height="22" rx="4" fill="#24303f" /><rect x="14" y="66" width="46.5" height="22" rx="4" fill="#6aaeff" /><text x="332" y="83" font-size="17" fill="#6aaeff" text-anchor="start" font-weight="700">15%</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="2.4s" repeatCount="indefinite" path="M14 77H60.5"/></circle><text x="14" y="112" font-size="15" fill="#e6edf3" text-anchor="start">ordens em que ela ajuda</text><rect x="14" y="118" width="310" height="22" rx="4" fill="#24303f" /><rect x="14" y="118" width="248" height="22" rx="4" fill="#34d399" /><text x="332" y="135" font-size="17" fill="#34d399" text-anchor="start" font-weight="700">80%</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="2.8s" repeatCount="indefinite" path="M14 129H262"/></circle><text x="14" y="164" font-size="15" fill="#e6edf3" text-anchor="start">ordens com algum arquivo achado</text><rect x="14" y="170" width="310" height="22" rx="4" fill="#24303f" /><rect x="14" y="170" width="310" height="22" rx="4" fill="#a9b7c6" /><text x="332" y="187" font-size="17" fill="#a9b7c6" text-anchor="start" font-weight="700">100%</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="3.2s" repeatCount="indefinite" path="M14 181H324"/></circle><text x="14" y="216" font-size="15" fill="#e6edf3" text-anchor="start">exames do mês que ela decide</text><rect x="14" y="222" width="310" height="22" rx="4" fill="#24303f" /><rect x="14" y="222" width="254.2" height="22" rx="4" fill="#f472b6" /><text x="332" y="239" font-size="17" fill="#f472b6" text-anchor="start" font-weight="700">82%</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="3.6s" repeatCount="indefinite" path="M14 233H268.2"/></circle><text x="200" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">a mesma lista de 20 ordens</text></svg>
```

- **15%** das ordens a máquina decide sozinha.
- **80%** ela decide ou derruba.
- **100%** têm algum arquivo que um programa encontra.
- **82%** dos exames do mês são de ordens que ela decide.

Alguém escolhe um desses para o slide. Quem quer orçamento para pessoas escolhe 15%. Quem vende ferramenta escolhe 100%. Nenhum dos dois mente.

::: teorema Todo percentual cabe
Seja uma lista com ao menos uma ordem automatizada e uma não automatizada. Dando pesos positivos às ordens, a fração automatizada pode ser **qualquer** número entre 0 e 1, sem os extremos.
:::

::: demonstracao
Dê peso total $x$ às automatizadas, dividido igualmente entre elas, e peso total $1-x$ às outras, dividido do mesmo modo. Com $0 < x < 1$, todos os pesos são positivos, e a fração automatizada é $x$.
:::

A prova tem duas linhas e uma consequência grande. Um percentual de automação sem a **unidade**, o **modo** e o **peso** não informa nada. Com os três, informa bastante: "das 20 ordens deste trecho, contadas uma a uma, a máquina decide 3 e derruba 13".

## O mesmo quadro em uma lista que o mundo usa
Nossa conta tem 20 ordens e uma pessoa classificando. Existe algo maior e público?

Existe. O CIS, organização que publica recomendações de configuração segura, tem uma lista para Kubernetes, sistema que distribui programas entre máquinas. A ferramenta aberta kube-bench transcreve a lista e marca cada recomendação como automatizada ou manual. Contamos o arquivo da versão mais nova que ela traz, a 2.0 [@kubebench].

São **131** recomendações: 65 automatizadas e 66 manuais. Metade. E das 66 manuais, 38 trazem um comando de exame mesmo assim. O programa mostra algo, e uma pessoa conclui.

```svg alt="Barras por família: servidor com 47 automáticas, 12 com comando e 1 de pessoa; máquinas, 12 e 13; etcd, 6 e 1; controle, 1 e 4; permissões, 11 e 23" legenda="Azul, o programa conclui. Amarelo, o programa mostra e a pessoa conclui. Roxo, só a pessoa. Na última barra não há azul."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Quem confere cada família de regras</text><text x="130" y="71" font-size="15" fill="#e6edf3" text-anchor="end">servidor</text><rect x="138" y="54" width="169.2" height="24" rx="4" fill="#6aaeff" /><text x="222.6" y="71" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">47</text><rect x="307.2" y="54" width="43.2" height="24" rx="4" fill="#facc15" /><text x="328.8" y="71" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">12</text><rect x="350.4" y="54" width="3.6" height="24" rx="4" fill="#c084fc" /><text x="362" y="71" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">60</text><text x="130" y="107" font-size="15" fill="#e6edf3" text-anchor="end">máquinas</text><rect x="138" y="90" width="43.2" height="24" rx="4" fill="#6aaeff" /><text x="159.6" y="107" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">12</text><rect x="181.2" y="90" width="46.8" height="24" rx="4" fill="#facc15" /><text x="204.6" y="107" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">13</text><text x="236" y="107" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">25</text><text x="130" y="143" font-size="15" fill="#e6edf3" text-anchor="end">etcd</text><rect x="138" y="126" width="21.6" height="24" rx="4" fill="#6aaeff" /><text x="148.8" y="143" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">6</text><rect x="159.6" y="126" width="3.6" height="24" rx="4" fill="#facc15" /><text x="171.2" y="143" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">7</text><text x="130" y="179" font-size="15" fill="#e6edf3" text-anchor="end">controle</text><rect x="138" y="162" width="3.6" height="24" rx="4" fill="#facc15" /><rect x="141.6" y="162" width="14.4" height="24" rx="4" fill="#c084fc" /><text x="164" y="179" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">5</text><text x="130" y="215" font-size="15" fill="#e6edf3" text-anchor="end">permissões</text><rect x="138" y="198" width="39.6" height="24" rx="4" fill="#facc15" /><text x="157.8" y="215" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">11</text><rect x="177.6" y="198" width="82.8" height="24" rx="4" fill="#c084fc" /><text x="219" y="215" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">23</text><text x="268.4" y="215" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">34</text><rect x="14" y="240" width="14" height="14" rx="4" fill="#6aaeff" /><text x="34" y="252" font-size="15" fill="#6aaeff" text-anchor="start">programa</text><rect x="134" y="240" width="14" height="14" rx="4" fill="#facc15" /><text x="154" y="252" font-size="15" fill="#facc15" text-anchor="start">comando ajuda</text><rect x="276" y="240" width="14" height="14" rx="4" fill="#c084fc" /><text x="296" y="252" font-size="15" fill="#c084fc" text-anchor="start">pessoa</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M138 48H354"/></circle><text x="200" y="276" font-size="15" fill="#a9b7c6" text-anchor="middle">131 recomendações, contadas no arquivo</text></svg>
```

Olhe a última barra. As 34 recomendações sobre permissões e políticas são **todas** manuais. O texto delas explica: "minimizar o acesso", "usar o papel de administrador só onde for necessário". A máquina lista quem tem o papel. Não sabe quem precisa.

Não é um defeito de quem escreveu a ferramenta. É a mesma fronteira do teorema, em um texto que nasceu técnico e foi escrito para ser conferido. Uma norma feita por um conselho, com outras preocupações, dificilmente vai se sair melhor. Essa última frase é inferência nossa.

A dissertação de Raiff Silva, na Universidade Federal de Campina Grande, mostra o desenho por outro ângulo. Ele separou recomendações de segurança em três níveis, das que se medem de forma automática às que pedem ação da organização, e viu quantas condições as evidências coletadas satisfaziam: **90%** no primeiro nível, **58%** no segundo e **20%** no terceiro [@silva2024, p. 50, 105]. Nossa leitura: a queda não é preguiça de automatizar. É a parte do trabalho que não deixa traço em um servidor.

## Vinte exames verdes e uma dúvida
Uma regra tem três respostas. E um painel com vinte regras? Precisa de um modo de juntar as respostas sem perder a terceira.

O lógico Stephen Kleene publicou em 1938 uma tabela para isso, pensada para cálculos que podem não terminar. Além de verdadeiro e falso, há um valor para o indefinido [@marcos2026, seções iniciais]. Para "todas as regras cumprem?", ela diz: uma falha decide que não; sem falha, uma dúvida deixa a pergunta aberta; só com vinte "sim" a resposta é "sim". Em números, com falha 0, dúvida 1 e sim 2, o painel é o **menor** dos valores.

```python rodar
CUMPRE, NAO_SEI, DESCUMPRE = 2, 1, 0
NOME = {2: "CUMPRE", 1: "NÃO SEI", 0: "DESCUMPRE"}


def exame(discos, esperados):
    if any(d == "sem cifra" for d in discos):
        return DESCUMPRE
    return CUMPRE if len(discos) >= esperados else NAO_SEI


def painel(respostas):
    return min(respostas, default=NAO_SEI)


print("all([]) do Python:", all([]))
print("lista vazia:", NOME[exame([], 2)])
print("um ruim em lista curta:", NOME[exame(["sem cifra"], 2)])
print("19 verdes e uma dúvida:", NOME[painel([2] * 19 + [1])])
print("18 verdes, dúvida, falha:", NOME[painel([2] * 18 + [1, 0])])
for n in (1, 5, 20):
    print(f"{n:>2} exames, 2% de dúvida cada:", f"{1 - 0.98**n:.0%} dos dias com dúvida")
```

A primeira linha é a armadilha da parte "Quebre de propósito". Em Python, "todos os itens de uma lista vazia passam" é verdade. A linguagem do Open Policy Agent, muito usada para política como código, faz o mesmo e avisa no manual: se o conjunto está vazio, a frase com `every` é verdadeira [@opa2026]. As duas seguem a lógica clássica. Quem precisa dizer que esperava dois discos é você.

A terceira linha de saída é menos óbvia. Uma lista incompleta com um disco ruim já responde "descumpre". Para derrubar, a lista não precisa estar inteira. Para aprovar, precisa.

As três últimas são o preço do número único. Com 2% de dúvida por exame, e exames independentes, um painel de vinte regras amanhece sem resposta em **um dia a cada três**. É tentador tratar a dúvida como verde. O conserto é outro: mostrar três contagens lado a lado, cumpre, descumpre e não sei, e pôr um nome ao lado da terceira.

## Rode a regra no passado antes de ligá-la
Existe um ensaio barato que quase ninguém faz: aplicar a regra nova aos pedidos do mês passado, sem bloquear ninguém, e olhar **quem** teria parado.

Uma cooperativa fictícia quer parar cadastros com endereço incompleto. A regra é "sem número da casa, ou CEP que não confere". Foram dez mil pedidos no mês.

```sql rodar
create table pedido(zona text, numero text, cep_ok boolean);
insert into pedido select 'cidade', 'sim', true
  from range(9600);
insert into pedido select 'cidade', 'sim', false
  from range(60);
insert into pedido select 'rural', 'não', true
  from range(140);
insert into pedido select 'rural', 'sim', true
  from range(200);
select zona, count(*) as pedidos,
  count(*) filter (numero = 'não' or not cep_ok) as parados,
  round(100.0 * count(*) filter (numero = 'não' or not cep_ok)
        / count(*), 1) as pct
from pedido group by all order by zona;
```

No total, param 200 em 10 mil: **2%**. Parece prudente, e é o número que iria para a ata. Por zona, param 0,6% na cidade e **41%** no campo, onde muitas casas não têm número.

A regra vê o fato, e a resposta é única. As duas perguntas da primeira passada foram respondidas com "sim". Faltava a terceira: **o traço quer dizer a mesma coisa para todo mundo?** "Sem número" é descuido na cidade e é o endereço de verdade na zona rural.

Três cuidados tornam o ensaio útil. Divida o resultado por grupo antes de olhar o total. Leia dez casos barrados, com nome e história, e não só a contagem. E convide para a leitura alguém que atende esse grupo, porque a coluna que importa pode nem existir na sua tabela. A mesma ideia, aplicada a modelos, está em [aula:shadow].

## A regra também envelhece, e isso muda a fila
"Agora você" calculou em quantos meses uma regra se paga: construção dividida pelo ganho do mês. A conta supunha que nada muda. Normas mudam, e as decisões da casa mudam mais.

::: teorema O ganho que sobra
Uma regra custa $B$ horas para construir e poupa $g$ horas por mês. A cada mês, com chance $p$, algo muda e obriga a reler e refazer, ao custo de $R$ horas. Em média, o ganho do mês é $g - pR$. Se ele é positivo, a regra se paga em cerca de $B/(g - pR)$ meses. Se $p \ge g/R$, ela **nunca** se paga.
:::

::: demonstracao
O gasto médio com mudança em um mês é $p \cdot R + (1-p)\cdot 0 = pR$. O saldo médio do mês é $g - pR$, e o de $m$ meses é $m(g - pR) - B$. Ele chega a zero em $m = B/(g-pR)$ quando $g > pR$, e não chega se $g \le pR$, que é o mesmo que $p \ge g/R$. São médias: um ano azarado pode ter três mudanças.
:::

```python rodar
def meses(construir, ganho, chance, refazer):
    liquido = ganho - chance * refazer
    return construir / liquido if liquido > 0 else None


regras = [
    ("regiões", 40, 8, 1 / 24, 12),
    ("acessos", 120, 20, 1 / 6, 60),
    ("acessos, 1 a cada 3 meses", 120, 20, 1 / 3, 60),
]
for nome, b, g, p, r in regras:
    m = meses(b, g, p, r)
    texto = f"{m:.1f} meses" if m else "nunca se paga"
    print(f"{nome:<27} sem mudança {b / g:.0f} meses, com mudança {texto}")
print("chance que zera o ganho de acessos:", f"{20 / 60:.0%}")
```

Os números continuam inventados, e a ordem das prioridades mudou. A regra de regiões quase não sente, porque a lista de países muda pouco. A de acessos dobra o prazo se a casa mexe no critério a cada seis meses. Se mexe a cada três, a automação vira um emprego.

Então, antes de "quanto tempo leva para construir?", pergunte **"quantas vezes isto mudou nos últimos dois anos?"**. O registro de versões da política responde. E sobra uma saída que a conta sugere: tirar do programa o que muda muito. Se o "90" mora em uma tabela, e não no código, $R$ cai de 60 horas para uma conversa e uma linha.

O que esta conta não vê é o risco. Uma regra que não se paga em horas pode valer pelo dano que evita. Diga isso em voz alta, com o dano ao lado, em vez de inflar o ganho.

# linhas
## As vinte ordens, uma por uma
Esta é a classificação que gerou os 15%, 80% e 100%. O texto é parafraseado; confira no original [@cmn4893, art. 3º, §§ 8º, 9º, 11 e 12].

| Ordem | Traço que derruba | Modo |
|---|---|---|
| § 8º, I. Testes periódicos em sistemas | Último teste mais velho que o prazo da casa | Derruba |
| § 8º, II. Varreduras por aparelhos indevidos | Idem | Derruba |
| § 8º, III. Análises periódicas de recursos | Idem | Derruba |
| § 8º, IV. Testes de intrusão | Mais de um ano sem teste | Derruba |
| § 8º, V. Correção tempestiva | Falha aberta além do prazo da casa | Derruba |
| § 9º, I. Limitar o acesso à rede | Aparelho sem cadastro com sessão ativa | Derruba |
| § 9º, II. Revisão periódica e tempestiva | Permissão sem revisão no prazo | Derruba |
| § 9º, III. Vários fatores no acesso de fora | Entrada externa sem segundo fator | Decide |
| § 11, I. Segmentar a rede | Caminho aberto entre escritório e produção | Derruba |
| § 11, II. Regras de firewall e monitoramento | Porta exposta fora da lista | Derruba |
| § 11, III. Critérios para conexões externas | Documento ausente | Só acha |
| § 11, IV. Medidas contra conexões indevidas | Medida ausente | Só acha |
| § 11, V. Processos para eventos atípicos | Ferramenta ausente | Só acha |
| § 11, VI. Só aparelhos autorizados | Aparelho sem autorização na rede | Derruba |
| § 12, I. Monitorar o uso de certificados | Certificado sem registro de uso | Derruba |
| § 12, II. Procedimentos de guarda | Documento ausente | Só acha |
| § 12, III. Evitar o compartilhamento de chaves | A mesma chave em dois lugares | Derruba |
| § 12, IV. Validar certificados revogados | Certificado revogado que foi aceito | Derruba |
| Art. 8º, § 2º, II. Relatório até 31 de março | Data da apresentação | Decide |
| Art. 15, § 2º. Comunicar em dez dias | Data do contrato e da comunicação | Decide |

Três observações sobre a tabela, em ordem de importância.

**O "decide" tem letra miúda.** O prazo de dez dias só é decidível depois que uma pessoa disse que o serviço é **relevante**, palavra que [aula:cmn4893] estuda. A máquina decide a segunda metade de uma pergunta cuja primeira metade não é dela. E o § 9º, III, depende de uma lista completa de entradas externas.

**Quase toda "derruba" pede antes uma decisão da casa.** O número de dias, a lista de portas, o cadastro de aparelhos. A norma não os traz. A exceção parcial é o teste de intrusão, para o qual outro artigo fixa o mínimo de uma vez por ano [@cmn4893, art. 22-A, I].

**As "só acha" são as que mais enganam.** "Existe um documento chamado critérios-de-conexao.pdf" é um fato, e um programa o confere em um segundo. Se ele entra no painel com a mesma cor das outras, o painel passa a medir a existência de arquivos.

## Cada adjetivo da norma esconde uma assinatura
Pegue a segunda linha do § 9º: revisão periódica e **tempestiva**. Um guia do NIST, o instituto de padrões dos Estados Unidos, tem um jeito limpo de abrir frases assim. Uma exigência do catálogo dele manda desativar contas temporárias depois de um prazo definido pela organização. O roteiro de avaliação a divide em duas afirmações separadas: **o prazo foi definido**; e **as contas são desativadas depois do prazo** [@nist8011, p. 42].

A primeira é uma decisão de pessoas, com data e nome. A segunda é uma comparação. Quem junta as duas em uma regra só esconde a decisão dentro da comparação.

| Palavra do texto | Decisão que falta | Quem assina | Depois disso, a máquina compara |
|---|---|---|---|
| Periódico | De quanto em quanto tempo | Área dona e conformidade | Data do último com o prazo |
| Tempestivo | Quantos dias, por gravidade | Área dona e risco | Idade da falha com o prazo |
| Adequado | Em relação a quê | Jurídico, com a área | Quase nada: só o que virou lista |
| Indevido | O que é devido | Área dona | O que apareceu com o que está na lista |
| Relevante | Critérios e quem aplica | Quem a política nomear | Se há classificação, e com que data |

O mesmo guia tem uma nota que vale um cartaz. Quando avaliar algo de forma automática não é eficiente, usam-se teste manual, exame ou entrevista [@nist8011, p. 42]. E o catálogo de avaliação do NIST trata os três métodos, **examinar, entrevistar e testar**, como partes do mesmo ofício, e não como etapas a superar [@nist80053a, seção 2.4.2]. A entrevista não é a automação que ainda não ficou pronta.

## Uma exigência tem seis peças, e a regra costuma perder duas
Immanuel Kunz e colegas, de um instituto de pesquisa alemão, propõem desmontar cada exigência em seis peças antes de escrever qualquer verificação: quem deve, a ação, o recurso sobre o qual ela age, os meios, o alcance e o propósito [@kunz2026, p. 5]. Nem toda exigência traz as seis. Aplicamos ao § 9º, III, que pede vários fatores de autenticação para entrar na rede da instituição a partir de fora.

| Peça | No texto | Na regra de Bento |
|---|---|---|
| Quem | A instituição | O Jequitibá |
| Ação | Implementar | Exigir |
| Recurso | O acesso à rede corporativa | As entradas da lista de rede |
| Meios | Múltiplos fatores | Segundo fator ligado |
| Alcance | A partir de ambientes externos | **Só a rede privada virtual** |
| Propósito | Não está dito neste inciso | **Em branco** |

A tradução perdeu coisas nas duas últimas linhas. O alcance encolheu: o portal do fornecedor que conserta os caixas também é entrada de fora, e não estava na lista. E o propósito ficou vazio. Sem ele, ninguém percebe que um segundo fator enviado para o **mesmo** computador invadido atende à regra e não ajuda.

O método pede para escrever o que falta, em vez de preencher com o que parece óbvio. Os próprios autores dizem que não esperam traduzir toda exigência por completo. O alvo deles é reduzir o peso sobre a conferência manual, inclusive guardando no mesmo lugar as provas que uma pessoa produz [@kunz2026, p. 9].

## Quarenta e cinco minutos com Karina
Karina tem quatro horas por semana. Pedir que ela "valide a regra" gasta uma dessas horas e devolve um "parece bom". O estudo de Witt sugere uma ordem melhor, porque o vocabulário comum foi o que mais aproximou os codificadores. O roteiro abaixo é da aula.

**Dez minutos, as palavras.** Três ou quatro termos, um por linha. "Revisão: alguém que conhece o trabalho olha cada permissão." "Terceirizado: quem não está na folha, inclusive estagiária da escola." Quem programa usa esses nomes no arquivo.

**Vinte e cinco minutos, os casos.** Bento leva oito situações **sem** a resposta. Karina responde em voz alta, e alguém anota.

| Situação | Karina responde |
|---|---|
| Revisada há 89 dias | Cumpre |
| Revisada há 91 dias, e a revisora estava de licença | Descumpre; a licença explica, e não muda |
| 214 aprovadas em quatro minutos | Não sei; quero ver |
| Revisada ontem por quem já saiu da empresa | Descumpre |
| Permissão criada hoje, nunca revisada | Cumpre até o dia 90 |
| Lista de pessoal não chegou | Não sei |
| Robô de carga, sem pessoa atrás | "Quem é a dona do robô?" |
| Permissão de um diretor, revisada por ele mesmo | Descumpre |

**Dez minutos, o que surpreendeu.** O robô ninguém tinha previsto. A última linha criou uma ordem que não estava em nenhum documento: ninguém revisa a si mesmo.

A tabela é a parte que Karina assina. Ela não leu uma linha de programa. E os oito casos rodam com a regra, todos os dias, como ensaio. Se um dia a resposta mudar, alguém mexeu na leitura.

## Quatro camadas, e quem pode mexer em cada uma
```svg alt="Quatro caixas empilhadas: texto, do regulador; leitura, do jurídico; número, da área dona e da conformidade; código, da equipe" legenda="Leia de cima para baixo. Cada camada tem outra pessoa que assina. A mudança de Igor, em Quebre de propósito, foi na terceira caixa, pela porta da quarta."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Quatro camadas, quatro assinaturas</text><rect x="14" y="44" width="172" height="40" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="100" y="70" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">texto</text><text x="214" y="70" font-size="15" fill="#e6edf3" text-anchor="start">o regulador</text><path d="M100 84V94" fill="none" stroke="#a9b7c6" stroke-width="3" stroke-linecap="round" /><rect x="14" y="96" width="172" height="40" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="100" y="122" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">leitura</text><text x="214" y="122" font-size="15" fill="#e6edf3" text-anchor="start">jurídico</text><path d="M100 136V146" fill="none" stroke="#a9b7c6" stroke-width="3" stroke-linecap="round" /><rect x="14" y="148" width="172" height="40" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="100" y="174" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">número</text><text x="214" y="174" font-size="15" fill="#e6edf3" text-anchor="start">área dona e conformidade</text><path d="M100 188V198" fill="none" stroke="#a9b7c6" stroke-width="3" stroke-linecap="round" /><rect x="14" y="200" width="172" height="40" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="100" y="226" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">código</text><text x="214" y="226" font-size="15" fill="#e6edf3" text-anchor="start">a equipe</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M100 44V240"/></circle><text x="200" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">mudou o número? não é mudança de código</text></svg>
```

Uma regra automática que vem de norma tem quatro camadas, e cada uma muda por um motivo próprio.

1. **Texto.** O artigo, com a data da redação. Só o regulador muda.
2. **Leitura.** "Entendemos que revisão periódica exige olhar cada permissão, e não aprovar em bloco." Muda quando o jurídico muda de opinião, ou quando chega uma orientação.
3. **Número.** 90 dias; as regiões A e B; dois fatores. Muda quando a casa aceita mais ou menos risco.
4. **Código.** Como a comparação é feita. Muda quando o sistema muda.

Quando as quatro moram no mesmo arquivo, quem pode mudar a última pode mudar as três de cima, e a tela mostra tudo com a mesma cara: uma linha diferente. A separação não pede ferramenta nova. O número vai para um arquivo próprio, e a ferramenta que guarda o código passa a exigir, naquele arquivo, a aprovação de uma pessoa de fora da equipe.

O estudo dos 499 projetos mostra que esse cuidado faz diferença. Entre as mudanças em arquivos de política, a mais comum foi arrumar a casa sem mudar o efeito, com 30,9%. Depois vieram **apertar** a regra, com 21,2%, consertar defeito, 17,4%, e **afrouxar**, 16,3% [@opdebeeck2026, p. 9]. Um mesmo registro podia ter mais de um motivo. Apertar e afrouxar, juntos, chegam perto de uma em cada três mudanças. Todas mexeram no que é permitido. Em metade dos projetos, um quarto ou menos dos desenvolvedores tocava nesses arquivos.

São projetos abertos, sem um regulador atrás. Servem para mostrar a frequência com que uma mudança de regra chega vestida de mudança de código.

## A ficha de uma regra, preenchida
::: exemplo Regra 7 do Jequitibá: revisão de acessos
**Texto.** Resolução CMN 4.893, art. 3º, § 9º, II, incluído pela 5.274, de 18 de dezembro de 2025. Lido em 30 de dezembro de 2026.
**Leitura.** Cada permissão é olhada por quem conhece o trabalho da pessoa. Aprovar em bloco não é revisão. Oito casos respondidos por Karina, 12 de março de 2026.
**Número.** 90 dias. Terceirizados, que o texto destaca, são revisados primeiro. Área de acessos e Lauro, 20 de março de 2026.
**Traço.** Data da última revisão; quem revisou; quantas permissões no mesmo minuto.
**Modo.** Derruba. Não decide.
**Descumpre.** Passou do prazo, ou sem revisora.
**Não sei.** Mais de 20 permissões aprovadas no mesmo minuto; lista de pessoal com mais de um dia; menos de 1.000 permissões na lista, porque o normal é perto de 1.200.
**Não derrubada.** Todo o resto. Sorteio de 30 por mês para Odete.
**Casos de ensaio.** Um que deve cair, um que deve passar, um que deve dar dúvida, e a lista vazia.
**Exceção.** Só com nome, motivo e último dia. Hoje: 2.
**Volta a ser lida em** 20 de março de 2027, ou no dia em que o artigo mudar.
:::

Os nomes e números são inventados. O campo que mais incomoda é **modo**. Escrever "derruba, não decide" impede que alguém, seis meses depois, some a regra ao lado das que decidem.

O campo que mais trabalha é **casos de ensaio**. Em um experimento em que quatorze pessoas codificaram trechos de lei italiana, escrever os casos para testar levou o mesmo tempo por caractere que codificar a própria norma, e os autores não esperavam isso [@cristani2025, p. 7]. Codificar tomou em média duas horas por página, de 54 minutos a quase quatro horas [@cristani2025, p. 8]. Quem orça só a regra orçou a metade menor.

O mesmo experimento serve de aviso contra este. Os autores concluem que codificar leis é um processo confiável, com 6% de erro [@cristani2025, p. 8]. Eles mediram o acerto contra casos de ensaio montados no próprio estudo. Witt e colegas mediram uma pessoa contra outra, e o quadro foi muito pior. As duas coisas podem ser verdade: cada um codifica bem **a leitura que fez**.

## A regra também é um controle, e responde à norma
Uma regra automática não fica acima da resolução. Ela é um dos mecanismos de acompanhamento que o artigo 21 manda instituir, e por isso herda três obrigações do texto.

**Alguém a testa.** Os mecanismos passam por testes periódicos da auditoria interna, quando aplicável [@cmn4893, art. 21, § 2º]. "Quem testa a regra?" é uma pergunta que a auditoria pode fazer amanhã. Os casos de ensaio são metade da resposta.

**Ela deixa registro.** Os dados e registros desses mecanismos ficam à disposição do Banco Central por cinco anos [@cmn4893, art. 23, VIII]. De quando se conta o prazo é uma dúvida que [aula:controleevidencia] discute. Para uma regra, guardar o resultado não resolve sozinho: em 2029, alguém vai ver "não derrubada" em maio de 2027 e perguntar **com que número**. Guarde a versão da regra junto com a resposta.

**Ela corrige.** O mesmo artigo pede identificar e corrigir deficiências. Uma regra vermelha há cem dias, com todo mundo acostumado, mostra que a primeira metade funciona.

A leitura de que uma regra automática é um desses mecanismos é da aula. Parece natural, e ainda assim cabe a Karina confirmá-la.

## Seis respostas, e não duas
A prática da autora em revisões de desenho usa mais luzes do que o semáforo. Não é pesquisa; é experiência. Junto com as três da primeira passada, ficam seis:

| Resposta | O que quer dizer | Quem age |
|---|---|---|
| **Cumpre** | As duas cercas confirmam | Ninguém |
| **Descumpre** | A cerca de fora caiu | A área dona, no prazo |
| **Não sei** | O traço é insuficiente, ou não chegou | Quem cuida da origem do dado |
| **Espera algo de fora** | O nosso lado está pronto, e falta outra equipe ou empresa | Quem cobra, com data |
| **Desvia com registro** | Não cumpre, alguém aceitou, há fim | Quem assinou |
| **A regra precisa mudar** | O caso é legítimo, e a regra não o previa | Quem assina a leitura |

A quarta protege contra um "cumpre" otimista. A quinta é uma exceção com dono, assunto de [aula:alcada]. A sexta é a mais valiosa e a menos usada: ela diz que o defeito está do nosso lado. Sem um lugar para ela, a equipe usa a quinta para sempre, e a regra errada ganha cem exceções certas.

# quebre
## A regra perfeita, os caminhões e o que ela não olhava
Se existe uma regra feita para a máquina, é a das horas de direção. Motoristas de caminhão nos Estados Unidos têm um limite de horas de trabalho, para não dirigir com sono. Por décadas, o controle foi um diário de papel. Garry Gray e Susan Silbey ouviram motoristas que o descreveram sem rodeios: mentir no diário era comum, e a empresa sabia [@gray2014, p. 120].

Em dezembro de 2017 entrou em vigor a obrigação de um aparelho eletrônico, difícil de enganar [@walton2020]. O fato ficou visível. A resposta é única. As duas perguntas da primeira passada recebem "sim".

Alex Scott, Andrew Balthrop e Jason Miller compararam empresas pequenas, que foram obrigadas a mudar, com grandes que já usavam o aparelho. Usaram milhões de inspeções de estrada. A regra foi mais cumprida. E as empresas pequenas mais afetadas parecem ter passado a dirigir de modo mais perigoso. O número de acidentes delas **não caiu** em relação às grandes, e pode ter subido [@scott2020]. Lemos o resumo do artigo.

O texto de divulgação da universidade de um dos autores traz as proporções. Nas empresas de um caminhão só, 43% menos infrações de horas e 26% mais infrações por direção perigosa, como excesso de velocidade [@walton2020].

```svg alt="Barra verde para baixo, menos 43% de infrações de horas; barra vermelha para cima, mais 26% de infrações por direção perigosa; um caminhão passa por cima" legenda="Para baixo é menos, para cima é mais. As duas barras são do mesmo grupo de empresas, antes e depois da obrigação do aparelho."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">O vigiado melhorou, e o vizinho piorou</text><path d="M20 140H380" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" /><rect x="70" y="140" width="80" height="86" rx="4" fill="#34d399" /><text x="110" y="190" font-size="19" fill="#0f1419" text-anchor="middle" font-weight="700">-43%</text><rect x="250" y="88" width="80" height="52" rx="4" fill="#fb8b8b" /><text x="290" y="121" font-size="19" fill="#0f1419" text-anchor="middle" font-weight="700">+26%</text><text x="110" y="130" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">vigiado</text><text x="290" y="78" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">não vigiado</text><text x="110" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">horas de trabalho</text><text x="290" y="164" font-size="15" fill="#e6edf3" text-anchor="middle">direção perigosa</text><g class="move"><animateTransform attributeName="transform" type="translate" values="-10 0;250 0;-10 0" dur="7s" repeatCount="indefinite"/><rect x="20" y="44" width="40" height="22" rx="4" fill="#6aaeff" /><rect x="62" y="50" width="16" height="16" rx="4" fill="#facc15" /><circle cx="32" cy="69" r="5" fill="#a9b7c6"/><circle cx="66" cy="69" r="5" fill="#a9b7c6"/></g><text x="200" y="274" font-size="15" fill="#a9b7c6" text-anchor="middle">infrações, empresas de um caminhão, EUA</text></svg>
```

A explicação dos autores vem da criminologia: o desvio se **desloca** para onde ninguém olha. O dia ficou com hora de acabar, e a entrega continuou com hora de chegar. Sobrou acelerar.

::: limite O que este caso não prova
É um país, um setor e pouco mais de um ano e meio de dados. O efeito aparece em empresas pequenas. Estar menos cansado pode ter salvado pessoas que a conta não separa. E os autores falam com cautela: as empresas "parecem" ter mudado, e o número de acidentes "pode" ter subido.
:::

A lição não é "não automatize". É outra. O **motivo** da norma era chegar vivo. A regra media horas. Enquanto o diário mentia, a distância entre as duas coisas ficou escondida. O aparelho a mostrou. Antes de ligar uma regra que vai ser cumprida de verdade, faça duas perguntas à área: *o que vai ficar mais difícil para você? E para onde isso vai?*

## Seiscentos e vinte e três cenários, e nenhum papel que os explicasse
Entre janeiro e junho de 2025, a rotina automática do INSS concluiu 543.419 pedidos de seis tipos de benefício. Negou 280.231 [@inss2026, p. 12]. A auditoria interna do próprio instituto foi ver como ela decidia, em um relatório datado de 6 de janeiro de 2026.

A primeira descoberta é sobre documentos. A rotina funciona por "cenários", combinações de respostas e dados que levam a uma decisão. Havia 623 cadastrados, 536 ativos. A auditoria pediu a descrição deles. A área respondeu que **não tinha** um relatório com a especificação de todos [@inss2026, p. 14]. O sistema mostrava a sigla e o nome de cada um [@inss2026, p. 15]. Um tipo de benefício vinha sendo negado e concedido por máquina sem aparecer na portaria que regula a automação.

Traduza para as quatro camadas. O texto existia. O código existia. A leitura e o número, no meio, moravam só dentro do programa.

A segunda descoberta é sobre o traço. Para pensão por morte, a rotina usava respostas a perguntas de um formulário. Uma delas: "trata-se de filho emancipado?". Emancipar é tornar alguém menor de idade responsável por si, em certas condições legais, e há idade mínima. Alguém respondeu "sim" para uma criança de **1 ano** [@inss2026, p. 21]. O pedido foi processado. A data de nascimento estava no mesmo cadastro.

Em outro caso, o formulário perguntou a um representante qual era a relação **dele** com a pessoa falecida e se **ele** tinha deficiência. Ele respondeu a verdade sobre si. O benefício era para um menino de 11 anos, filho do falecido, e foi negado [@inss2026, p. 21]. Em um terceiro, a pessoa marcou que não tinha documentos da união estável e anexou os documentos, no campo com esse nome. A rotina leu a marcação e não abriu o anexo [@inss2026, p. 18-19].

Dos 261 pedidos negados que a equipe examinou, em **110**, 42%, a negativa se apoiou em informação que não batia com os anexos ou com a base do governo [@inss2026, p. 26]. Quinze foram revertidos com um novo pedido. Todas as reversões foram feitas **por pessoas** [@inss2026, p. 26].

Agora a comparação que ficou no ar em "Preveja". A automação errava em proporção parecida com a das pessoas, segundo o tribunal. O erro, porém, era de outra espécie. Um servidor cansado erra aqui e ali. Uma regra mal escrita erra **em todos os casos iguais**, no mesmo dia, e com a mesma confiança.

### O que o painel media
A automação tinha uma meta: 55% dos pedidos concluídos por máquina até dezembro. E um único indicador, o percentual concluído de forma automática [@inss2026, p. 52-53]. Ele não separava concessão de negativa. Não contava quantas pessoas voltavam com o mesmo pedido, o que aconteceu com 78 das 261 [@inss2026, p. 26].

É o "percentual de automação" da parte "Veja acontecer", com centenas de milhares de pedidos atrás. Ele subia do mesmo jeito quando a decisão era boa e quando era ruim.

::: limite Como ler esta auditoria
O relatório é do próprio INSS, e isso pesa a favor dele: a casa publicou o próprio defeito. A amostra foi tirada de pedidos **negados** e de seis tipos de benefício. Não vale para toda a automação do instituto, nem diz quantas negativas estavam erradas no fim. O tribunal voltou ao assunto em junho de 2026 e mandou ajustar o fluxo, para que a pessoa seja avisada de pendências que poderiam aumentar o valor do benefício [@tcu2026]. Lemos o relatório nas partes citadas, e a notícia do tribunal.
:::

O conserto recomendado cabe em qualquer empresa: mapear e documentar **todos** os cenários, atualizar a norma interna, mandar para uma pessoa os casos em que os dados se contradizem, e medir reversão e repetição ao lado da velocidade [@inss2026, p. 55-57].

## Quando deu certo, e por quê
Seria desonesto parar nas falhas. Martin Kellogg e colegas puseram verificadores automáticos no lugar de parte da auditoria de código em uma grande empresa de nuvem. Um dos exames era: toda chave de criptografia tem ao menos 256 bits?

Sete equipes de serviços centrais passaram a rodar o exame a cada mudança. Os auditores **externos** aceitaram o resultado como prova [@kellogg2020, p. 2, 8]. Em 1.426 execuções, houve três alarmes, resolvidos depressa. E apareceu algo que ninguém procurava: quatro serviços vinham entregando prova **incompleta** nas auditorias manuais. As equipes não tinham percebido que certos trechos também criavam chaves [@kellogg2020, p. 9].

O que esse caso tem que faltou aos outros?

- **As duas cercas.** O verificador foi construído para nunca deixar passar uma falha. Quando não consegue provar, reprova. Os autores dizem que auditores preferem exame manual a uma ferramenta que pode perder um defeito [@kellogg2020, p. 8].
- **A lista completa.** Ele lê todo o código, e não uma amostra escolhida pela equipe.
- **Uma pergunta estreita.** "Ao menos 256 bits" já era um número. A norma por trás diz "criptografia forte". Alguém fez a tradução antes.
- **Trabalho que some.** Substituiu uma tarefa que as equipes odiavam.

Agora o tamanho do ganho. Uma pessoa desenvolvedora estimou a economia em **duas horas a cada seis meses**, por equipe e por controle [@kellogg2020, p. 9]. É pouco para um slide. O ganho maior foi outro: parar de confiar que a equipe se lembrou de tudo.

Os autores vão além e apostam que todo exame hoje feito por leitura de código pode ser automatizado [@kellogg2020, p. 10]. Repare no que a frase inclui. Ela fala de exames **já** escritos para serem conferidos por alguém que não conhece o sistema. A tradução difícil aconteceu antes de eles chegarem. Três dos quatro autores eram da empresa, e o primeiro fez parte do trabalho como estagiário dela [@kellogg2020, p. 1]. Isso não invalida os números e merece ser dito.

## O programa que escreve a regra, e a prova que ele mesmo corrige
Modelos de linguagem já escrevem regras a partir de frases. Vatsal Gupta e Darshan Sreenivasamurthy deram 485 frases de controle de acesso a uma ferramenta assim. Ela descartou as ambíguas e ficou com 389. Dessas, 95% viraram um arquivo que o programa aceita [@gupta2026, p. 4].

"Aceita" quer dizer que não tem erro de escrita. O sentido foi medido com testes, e os testes foram gerados pela própria ferramenta. Nos casos que deviam **liberar**, 82% passaram; nos que deviam barrar, 99%. Os autores apontam o risco: pretendem separar quem escreve a regra de quem escreve o teste, para que os dois não errem juntos [@gupta2026, p. 4].

Dois números merecem uma segunda leitura. As frases ambíguas saíram antes da conta: 96 de 485. São as que dariam trabalho a Karina. E uma regra que barra tudo passa em 100% dos testes de barrar.

Horner e colegas mediram modelos contra uma codificação feita por especialistas, de um código de proteção ao consumidor. Acharam resultados próximos aos de especialistas, quando bem guiados. E acharam um defeito que as instruções não resolveram: a frase que remete a **outro** parágrafo. O modelo inventava um nome para a cláusula citada e não o ligava à cláusula de verdade. A regra ficava lá, correta na forma, sem nunca disparar [@horner2025, p. 26]. Uma regra que nunca dispara é verde todos os dias.

Uma saída razoável: o modelo escreve o rascunho e propõe os casos difíceis. Uma pessoa que **não** viu o rascunho escreve o que cada caso deveria responder. É a separação que Gupta e Sreenivasamurthy ainda planejam. A eficácia dela nesse uso é uma aposta nossa.

## De 90 para 120, às 18h40 de uma terça
Igor, da equipe de Bento, recebe uma mensagem de Rui, gerente de cobrança. A cena, os nomes e os números são inventados.

**Rui:** "Na sexta, 31 terceirizados da campanha perdem o acesso. A revisão deles venceu. A Selma, que revisa, está de férias. A campanha vai até o dia 20. Dá para segurar?"

Igor abre o arquivo da regra. Há um `90`. Ele escreve `120`, com a descrição "ajuste de limite". Um colega aprova em quatro minutos. O painel fica verde. Rui manda um coração.

Cinco semanas depois, Karina lê a lista de mudanças para outra coisa e para naquela linha. Ela tinha assinado 90 dias.

### Ninguém fez nada escondido
**Rui** tinha 31 pessoas prestes a parar, contratadas por dia, e uma meta que não era dele. Pediu ajuda a quem sempre ajudou. Não sabia que "90" era uma decisão do jurídico. Achava que era uma configuração.

**Igor** seguiu o processo que lhe deram. A ferramenta pedia uma aprovação, e ele a teve. Ninguém nunca disse que aquele número era de outra natureza. Resolver em dez minutos é o que a equipe elogia nele.

**Bento** é cobrado por duas curvas: regras no ar e alarmes em aberto. As duas melhoraram na terça.

**Karina** tem quatro horas por semana para a tecnologia. Uma pergunta para ela volta, em média, em nove dias. Rui tinha três.

**Lauro** vai ter de explicar, no relatório anual, por que a casa cumpriu 120 dias dizendo 90.

E há os que não estão na conversa: os clientes cujos dados aqueles 31 acessos alcançam, e Selma, que voltou das férias responsável por uma revisão que o sistema diz estar em dia.

Um detalhe complica o caso, de propósito. O texto da norma diz "periódica e tempestiva". **Não diz 90.** Cento e vinte dias poderia até ser defensável, com motivo. O que se quebrou foi a decisão da casa, e o direito de quem a assinou saber.

### Quem escreve o número escreve a política
Mark Bovens e Stavros Zouridis descreveram essa passagem em órgãos públicos há mais de vinte anos. Quando o sistema decide, o poder de escolher sai do balcão e vai para quem desenha o sistema. Eles perguntam quem controla o poder dessas pessoas [@bovens2002]. Danielle Citron foi mais dura: ao pôr regras em programas, quem programa inevitavelmente as altera, de um modo que o público e os tribunais não conseguem revisar [@citron2008]. Dos dois, lemos o resumo. Tratam do Estado. A transposição para um banco é nossa.

Uma suspeita comum é que a equipe técnica sempre afrouxa. O estudo dos projetos abertos vai no sentido contrário: as mudanças de efeito apertaram mais do que afrouxaram [@opdebeeck2026, p. 9]. Igor não é um padrão. O risco é que a mudança seja **invisível** para os dois lados.

E por que Rui não foi a Karina? Gray e Silbey observaram fábricas, caminhões e laboratórios. Quem conversa com frequência com quem cuida da regra tende a vê-lo como **aliado**. Quem tem autonomia e quase nunca o encontra tende a vê-lo como **obstáculo** [@gray2014, p. 122, 127]. Ruthanne Huising comparou dois grupos que cuidavam de regras de segurança em laboratórios. Um ia à bancada toda semana e fazia também o trabalho chato, como lidar com o lixo contaminado. O outro terceirizou essa parte e aparecia na inspeção anual. O primeiro conseguiu que os cientistas cumprissem por vontade própria. O segundo acumulou queixas e perdeu a função [@huising2014]. Lemos o resumo. É um estudo de observação, com dois grupos. Ele sugere que a autoridade de Karina se constrói na quarta-feira comum, e não no parecer.

### Três saídas, e o preço de cada uma
**Voltar a 90 hoje e abrir um caso.** É limpo no papel. Os 31 param, no meio da campanha. Igor vira o exemplo, e a próxima pessoa que mexer em um número vai escrever uma descrição ainda mais vaga.

**Aceitar 120 e assinar depois.** Ninguém para. A casa ensina que o caminho é mudar primeiro. E Karina passa a assinar o que já aconteceu, que é o contrário de decidir.

**Separar o número e dar uma saída rápida a ele.** Os 31 viram uma exceção com nome, motivo e fim no dia 20. O número volta a 90 e vai para um arquivo que só muda com a aprovação de Karina ou de Lauro. Em troca, os dois prometem resposta em **um dia útil** para pedidos com prazo.

A terceira é a que escolhemos, e ela é cara. A promessa de um dia come uma das quatro horas semanais de Karina. Duas regras novas vão esperar mais um mês. E Lauro precisa escrever no relatório que, por cinco semanas, o combinado foi descumprido. A tentação de dizer "foi só um ajuste" vai aparecer. O canal, se alguém pedir para apagar a linha do histórico, é o de integridade.

::: exercicio O comentário na mudança
É terça, 18h44. Você foi chamada para aprovar a mudança de Igor: `90` por `120`, "ajuste de limite". Escreva o comentário, em até 90 palavras. Ele será lido por Igor hoje e pela auditoria um dia. Não use as palavras "errado" nem "proibido".
:::

::: solucao
Uma versão: "Igor, este número é uma decisão assinada pela Karina e pelo Lauro em 20 de março, por causa do art. 3º, § 9º, II. Não posso aprovar por eles. O problema do Rui é real e tem prazo. Proponho uma exceção para os 31, até o dia 20, com o nome de quem responde. Já escrevi à Karina com os três fatos e pedi resposta até amanhã às 15h. Se ela não puder, falo com o Lauro. Topa montar a lista comigo agora?"

**Correção, de 0 a 5.** Um ponto para cada: diz de quem é a decisão; reconhece a necessidade de Rui; oferece um caminho que cabe no prazo; assume um passo próprio, com hora; pode ser lido pela auditoria sem expor Igor. Tire um ponto se o comentário der aula sobre governança.
:::

**Um degrau acima.** Quem é principal não corrige a linha. Corrige o fato de uma decisão do jurídico e um tamanho de letra morarem no mesmo tipo de arquivo, com a mesma porta. Procura os outros números assim, e são catorze. Uma diretora olha para dois números que ela mesma produziu: a meta de "regras no ar", que Bento recebeu em janeiro, e as quatro horas de Karina, que ela aprovou no orçamento. Com uma fila de nove dias, ela já tinha escolhido quem escreveria a política. Só não tinha contado a ninguém.

## Quem paga quando a regra é automática
**Quem está na borda.** A criança cujo formulário foi preenchido por outra pessoa. O cliente com dois sobrenomes. A regra foi escrita para o meio, e a borda não tem para quem ligar.

**Quem precisa contestar.** Uma decisão de uma pessoa tem nome. Uma decisão de um cenário tem uma sigla. Se a decisão automática atinge alguém e usa dados pessoais, a lei brasileira prevê pedido de revisão, assunto de [aula:titular].

**Quem tinha o trabalho antes.** A revisora que conferia à mão sabia por que três permissões eram estranhas. Quando a regra a substitui, esse saber sai pela porta. Peça que ela escreva os casos de ensaio, com o nome dela na ficha.

**Quem fica com o "não sei".** As dúvidas não somem. Elas se juntam em uma fila, no colo de alguém. Se são 60 por dia, a pessoa aprende a dizer "cumpre".

## Quando não automatizar
- **O texto acabou de mudar**, e ninguém sabe ainda como será lido. Escreva a leitura primeiro.
- **O traço vem de quem é avaliado**, e a pessoa ganha se ele for bonito. O número vai melhorar, e o resto não se sabe. Kunz e colegas, que defendem métricas de conformidade, avisam que elas perdem o valor quando viram meta [@kunz2026, p. 12].
- **O que está em jogo é grande, raro e sem volta.** Encerrar a conta de alguém. Declarar crise. A máquina traz os fatos.
- **Acontece três vezes por ano.** Duas pessoas e uma lista custam menos.
- **Ninguém vai cuidar do "não sei".** Sem dono para a terceira resposta, você terá uma regra de duas respostas que às vezes mente.

# agora
## Na segunda-feira: uma regra em uma hora
Escolha uma regra automática que já existe e que alguém diz vir de uma norma. Não escolha a mais importante. Escolha a que mais aparece no relatório.

1. **Dez minutos: ache o texto.** Artigo, parágrafo e data da redação. Se ninguém souber, escreva "origem desconhecida". É um achado.
2. **Dez minutos: ache o número.** Quem escolheu? Onde está assinado?
3. **Quinze minutos: teste as cercas.** Invente uma situação que passa na regra e descumpre a norma. Invente outra que cai na regra e cumpre. Se achou a primeira, a luz verde passa a se chamar "não derrubada".
4. **Dez minutos: esvazie a lista.** Em uma cópia de ensaio, rode a regra sem nenhum dado. O que ela responde?
5. **Dez minutos: olhe as últimas cinco mudanças.** Alguma mexeu no que é permitido? Quem aprovou?
6. **Cinco minutos: escreva a ficha**, com os campos que faltam em branco. Um campo vazio visível vale mais do que uma ficha inventada.

## Exercícios
::: exercicio 1. Básico: decide, derruba ou só acha?
Classifique e diga o que mudaria o modo. **(a)** "O diretor responsável deve ter sido designado." **(b)** "O contrato deve indicar os países onde os dados podem ficar." **(c)** "Os recursos de gestão devem ser adequados ao monitoramento do serviço."
:::

::: solucao
**(a) Decide**, se existe um registro oficial de designações. A resposta é sim ou não. Que ele exerça a função é outra pergunta. A norma ainda pede que não haja conflito de interesses [@cmn4893, art. 7º, parágrafo único], e isso volta para pessoas.

**(b) Derruba**, na maioria das casas. Um programa que procura nomes de países no contrato acha a ausência. Se achar "Irlanda", não sabe se é o local dos dados ou o endereço do tribunal. Vira **decide** quando o local passa a ser um campo preenchido por quem leu a cláusula. A leitura continua humana, e foi feita uma vez.

**(c) Só acha.** "Adequado" depende do serviço. Muda para **derruba** se a casa escrever um mínimo, como "alerta de indisponibilidade em até cinco minutos". Quem escreveu o mínimo responde por ele.
:::

::: exercicio 2. Intermediário: o percentual do slide
Uma área tem 40 ordens. A máquina decide 4, derruba 16, só acha 12, e em 8 não faz nada. As 4 que decide respondem por 9.500 dos 10.000 exames do mês. O slide do diretor diz: "95% da conformidade automatizada". Reescreva em até duas linhas, sem perder a boa notícia.
:::

::: solucao
As contas: 4 de 40 são 10%; 4 mais 16, 50%; com as 12, 80%; por exames, 95%.

Uma versão: "Das 40 ordens, a máquina decide 4 e aponta falhas em outras 16. Essas 4 cobrem 95% dos exames do mês, o que devolveu X horas à equipe. As outras 20 dependem de pessoas, e aqui está quem são."

A boa notícia é real: o volume saiu das costas de alguém. O erro do slide é a palavra **conformidade** ao lado de um peso de **exames**. Quem escreve "95%" e é perguntado pelos outros 5% vai descobrir, na frente do conselho, que eles são 36 ordens.
:::

::: exercicio 3. Intermediário: quanto a regra pode mudar
Uma regra custa 80 horas para construir e poupa 10 por mês. Cada mudança no critério custa 25 horas. **(a)** Com que chance mensal de mudança ela nunca se paga? **(b)** Se muda em média a cada cinco meses, em quanto tempo se paga? **(c)** Guardar o número em uma tabela custa mais 15 horas agora e baixa cada mudança para 5 horas. Vale?
:::

::: solucao
**(a)** $p \ge g/R = 10/25 = 40\%$ ao mês.

**(b)** $p = 1/5$. O saldo é $10 - 0{,}2 \times 25 = 5$ horas por mês. São $80/5 = 16$ meses. Sem mudança, seriam 8.

**(c)** O saldo sobe para $10 - 0{,}2 \times 5 = 9$. São $95/9 \approx 10{,}6$ meses. Vale: gasta-se 15 horas e a regra se paga cinco meses antes. Vale também por um motivo fora da conta: o número passa a ter uma porta própria, e a terça-feira de Igor não se repete.
:::

::: exercicio 4. Avançado: prove
Duas ordens, A e B. Para cada uma, uma regra responde "cumpre", "descumpre" ou "não sei", e **nunca** dá veredito errado. O painel junta as duas pelo menor valor. **(a)** Prove que o painel também nunca dá veredito errado sobre "A e B cumprem". **(b)** Mostre com um exemplo que ele pode responder "não sei" quando a resposta certa está ao alcance de uma regra que lesse os dois traços juntos.
:::

::: solucao
**(a)** Se o painel diz "cumpre", o menor valor é o maior possível, e as duas regras disseram "cumpre". Como não erram, A e B cumprem. Se o painel diz "descumpre", ao menos uma disse "descumpre". Ela não erra, então aquela ordem não cumpre, e "A e B" é falso. Se o painel diz "não sei", não afirma nada.

**(b)** Ordem A: "a mudança foi aprovada por Ana". Ordem B: "quem escreveu a mudança não a aprovou". A máquina sabe que Ana escreveu a mudança, e a assinatura da aprovação está ilegível. A é "não sei". B é "não sei". O painel responde "não sei".

Agora leia as duas juntas. Se Ana aprovou, B falha, porque foi ela quem escreveu. Se outra pessoa aprovou, A falha. Nos dois casos, "A e B" é falso, e uma regra única responderia "descumpre" sem precisar da assinatura.

O painel é **seguro**, e não é completo. Juntar respostas perde a relação entre as perguntas. Quando duas dúvidas aparecem sempre juntas, vale escrever uma regra só para o par.
:::

::: exercicio 5. Avançado: o motivo fugiu
Um hospital tem a regra: "paciente da emergência deve ser visto por alguém da equipe em até 15 minutos". Um sensor de crachá passa a medir. O cumprimento vai de 71% para 96% em dois meses. Que três medidas você pediria antes de comemorar, e o que cada uma mostraria?
:::

::: solucao
**O que acontece depois dos 15 minutos.** O tempo até o primeiro cuidado de verdade. Se não caiu, a equipe passou a "ver" o paciente da porta.

**O vizinho.** O tempo de quem já está internado, ou as saídas sem alta. É o caso dos caminhões: o esforço pode ter vindo de algum lugar.

**A cerca.** Sortear 20 crachás e perguntar o que houve naquele minuto. Mostra o tamanho do grupo misturado.

Uma quarta seria perguntar à enfermagem o que ficou mais difícil. É a mais barata, e costuma ser a primeira a responder. Se as três medidas forem boas, comemore: a regra funcionou.
:::

## Caso de qualificação: o conselho quer cem por cento
A Cooperativa Mandacaru, fictícia, tem 300 mil pessoas cooperadas. Você é a principal arquiteta. Faltam 40 minutos para a reunião do conselho. Na pasta há cinco papéis:

1. A proposta da diretora Nair: **100% dos controles de acesso e rede automatizados até junho**, com um painel único. Bônus da área atrelado ao número.
2. Uma planilha: 60 regras no ar, 52 verdes, 5 vermelhas, 3 sem dado há mais de duas semanas. As 3 aparecem em verde.
3. Um e-mail do advogado, de novembro: "li 11 das 60. As outras eu não vi".
4. Uma nota da auditoria: em uma amostra de 25 permissões "em dia", 6 tinham sido aprovadas em bloco.
5. Um bilhete da central: a regra que bloqueia conta por "endereço divergente" parou **140 cooperadas** de um assentamento rural em uma semana. As casas não têm número. A resposta padrão é "aguarde a análise".

::: exercicio O que você diz ao conselho, e o que faz antes de entrar?
Escreva **(a)** o que faz nos 40 minutos; **(b)** a sua fala, em até 150 palavras; **(c)** a contraproposta à meta de Nair; **(d)** o que você não sabe.
:::

::: solucao Solução comentada
**(a) Nos 40 minutos.** Primeiro, as 140 cooperadas: peça que o bloqueio vire aviso para quem mora em área sem numeração, com uma pessoa liberando hoje. É o único item em que esperar a reunião machuca alguém. Segundo, ligue para Nair antes de entrar. Ela não pode ouvir isto pela primeira vez na frente do conselho. Terceiro, mude as três regras sem dado para "não sei".

**(b) A fala.** "Temos 60 regras no ar. Cinco apontam falhas, com dono e data. Três estão sem resposta, e até hoje cedo o painel as mostrava como boas; corrigimos. Das 52 que não acusam falha, o jurídico leu a tradução de no máximo 11. A auditoria mostrou que, em revisão de acesso, 'em dia' às vezes quer dizer 'assinado em bloco'. E uma regra bloqueou 140 cooperadas porque a casa delas não tem número. Já estão sendo liberadas, por pessoas. O programa vale a pena, e vai continuar. Peço que a meta mude. Automatizar tudo nos levaria a transformar julgamento em um número qualquer, e a próxima lista de 140 seria maior."

**(c) A contraproposta.** Três números no lugar de um: regras com leitura assinada (hoje, 11 de 60); regras com caso de ensaio que falha de propósito; dias que um "não sei" espera por alguém. Sem bônus sobre percentual automatizado. E um pedido com preço: mais oito horas semanais de jurídico até junho.

**(d) O que não sei.** Se as 11 leituras são de regras ainda iguais. Se 6 em 25 vale para todas as permissões: com 25 casos, a proporção verdadeira pode estar perto de 10% ou de 45%. Se há outros grupos como o do assentamento. E por que Nair quer 100%: pode haver uma exigência que eu não conheço.

**Critérios, de 0 a 10.** Agir pelas 140 antes da reunião: 2. Avisar Nair antes: 1. Chamar as três de "não sei": 1. Separar "sem falha" de "cumpre": 2. Contraproposta com ao menos um número ligado a leitura ou a dúvida: 2. Declarar o que não sabe, com o limite da amostra: 1. Manter o apoio ao programa: 1. Perde 2 quem usa os papéis para derrubar Nair, e 2 quem omite as cooperadas para poupar tempo.

Uma resposta diferente e defensável: aceitar os 100%, desde que "automatizada" signifique "com modo declarado", inclusive o modo "pessoa decide". O risco é o conselho ouvir só o número.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Ver o modo da regra ("decide", "derruba", "só acha") muda o que uma pessoa conclui de um painel verde?

**Método.** Um experimento com 80 pessoas que leem relatórios de controle. Todas recebem o mesmo painel, com 20 regras. Metade vê "cumpre". Metade vê "não derrubada", com o modo ao lado. Perguntas: "qual a chance de haver uma permissão irregular?", "você pediria uma amostra?". Sorteio de quem vê o quê, e hipóteses registradas antes.

**Dado.** A chance estimada, o pedido de amostra e o tempo de leitura.

**O que ameaça a resposta.** A palavra "não derrubada" é estranha e pode chamar atenção só por isso; inclua um terceiro grupo com outra palavra estranha e sem o modo. Um painel de papel não tem chefe nem prazo. E 80 pessoas detectam só uma diferença grande.

**Se der nada.** Também serve. Mostraria que mudar o rótulo é pouco, e que o caminho é não juntar as regras em um número só.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Em que se apoia |
|---|---|
| A 4.893 pede mecanismos de acompanhamento, com testes, e não diz quanto deles é automático | Texto oficial, em 30 de dezembro de 2026 |
| Uma regra que só lê o traço precisa de um "não sei" quando há grupo misturado | Provado aqui |
| Um percentual de automação sem unidade, modo e peso não informa | Provado aqui |
| Pessoas competentes codificam o mesmo texto de modos diferentes | Dois estudos pequenos, um de limite de velocidade e um de direitos autorais |
| Quinze, oitenta e cem por cento nas 20 ordens | Classificação da aula, por uma pessoa só |
| Metade da lista de Kubernetes é marcada como manual | Contagem da aula em um arquivo público, versão 2.0 |
| Cumprir mais uma regra pode deslocar o desvio | Um estudo grande, em um setor, com linguagem cautelosa |
| Uma rotina automática sem cenários documentados nega pedidos por dado contraditório | Auditoria do próprio órgão, em amostra de negativas |
| Exame estreito, com as duas cercas, pode substituir parte da auditoria | Um caso em uma empresa, contado por autores ligados a ela |
| Separar quem escreve a regra de quem escreve o caso de ensaio ajuda | Aposta da aula, a testar |

**Até onde lemos.** Das 28 obras desta aula, 7 foram lidas só no resumo: Bovens e Zouridis, Citron, Huising, Leith, Scott e colegas, Shay e colegas, e Witt e colegas. Os números de Witt vêm de outro artigo, com um autor em comum. O livro de Hart entra por uma dissertação. A resolução, as duas notícias do tribunal e o texto da universidade foram lidos inteiros. As outras, em parte, nas páginas que cada referência indica.

## O que está em disputa
::: debate O regulador deveria publicar a norma já em código?
**A favor.** Cada banco traduz o mesmo artigo sozinho, e cada um erra a seu modo. Uma versão oficial pouparia o trabalho repetido e deixaria a penumbra à vista, porque quem codifica é obrigado a perguntar.

**Contra.** A crítica de Leith continua de pé: o programa fixa uma leitura, e o direito vive de poder discuti-la [@leith1986]. Horner e colegas lembram que a leitura autêntica cabe aos tribunais, e que em muitos casos não existe gabarito [@horner2025, p. 25]. Um código oficial com defeito erraria em todos os bancos no mesmo dia.

**A posição desta aula.** O pedido mais útil é menor: que o regulador publique **casos**. "Nesta situação, cumpre; nesta, não." Casos servem a quem lê e a quem programa, e não congelam o texto.
:::

::: debate A máquina deve poder barrar?
**Sim.** Quem só avisa ensina a ignorar. O caso da empresa de nuvem barrava a mudança, e as equipes aceitaram [@kellogg2020, p. 8].

**Com cautela.** Ali a regra tinha as duas cercas e uma pergunta estreita. As 140 cooperadas do caso fictício e a criança do caso real foram barradas por regras que só pareciam ter.

**A posição desta aula.** Barrar mudança de **sistema** com a cerca de fora é razoável: quem é barrado é da casa e tem a quem perguntar. Barrar uma **pessoa** que depende do serviço pede mais: um caminho humano, no mesmo dia, e a lista de quem foi barrado lida toda semana.
:::

::: debate O jurídico precisa ler código?
**Sim, um pouco.** Se a regra é a leitura, quem assina a leitura precisa conferi-la.

**Não.** Ler código é outro ofício. [aula:regula60] conta um teste em que cinco de sete estudantes de direito não viram um sinal invertido.

**A posição desta aula.** O jurídico lê **casos de ensaio**. "Aprovada há 89 dias por quem já saiu da empresa: o que deve responder?" É a língua dele, e o programa pode executá-la.
:::

## Problemas em aberto, e como investigar cada um
Em 2024, Florian Angermeir e colegas procuraram revisões da literatura sobre conformidade contínua de segurança. De 110 resultados, sobraram três, e uma busca pelas referências trouxe mais uma. Eles concluem que o tema é pouco pesquisado, e entre os obstáculos aparecem a liderança insuficiente e a dependência entre times, ao lado dos técnicos [@angermeir2024, p. 3-4, 6]. Há espaço para trabalho novo.

| Pergunta | Método possível | O que ameaça a resposta |
|---|---|---|
| Quanto de uma norma brasileira de risco cada modo alcança? | Cinco pessoas classificam as mesmas ordens, sem conversar; medir a concordância | O treino uniformiza as respostas |
| A tradução para código puxa sempre para o lado mais duro? | Repetir o experimento de Escher com uma palavra que beneficie a empresa, e não a pessoa | Uma palavra não representa as outras |
| Métricas derivadas do texto chegam ao mesmo resultado de uma auditoria tradicional? | Aplicar as duas ao mesmo sistema; Kunz e colegas pedem essa comparação [@kunz2026, p. 12] | Auditores que sabem da métrica |
| Um número com porta própria muda quem decide? | Comparar mudanças antes e depois da separação, na mesma empresa | Quem adota já era cuidadoso |
| O desvio se desloca em regras de segurança digital, como nas estradas? | Medir o vizinho não vigiado antes e depois de cada regra nova | Achar o vizinho certo |

## Uma folha para levar
1. **Que traço a regra lê?** Duas situações diferentes podem ter o mesmo. E ele quer dizer o mesmo para todo mundo?
2. **Modo:** decide, derruba, só acha ou pessoa.
3. **Verde quer dizer o quê?** Se for "não derrubada", escreva assim.
4. **De quem é o número?** Ele mora em um lugar com porta própria?
5. **Caso ruim de propósito, e lista vazia.** Rodam junto com a regra?
6. **Quem recebe o "não sei"**, e em quantos dias?
7. **Para onde vai o esforço** de quem foi vigiado?
8. **Quem foi barrado** por engano consegue falar com alguém hoje?

## O que faria esta aula mudar
- Uma orientação do Banco Central sobre controles automáticos, ou uma lista oficial de casos para a 4.893. Consulte o texto antes de usar as 20 ordens: a redação é a de 30 de dezembro de 2026.
- Uma classificação das mesmas ordens por cinco pessoas que discordasse muito da nossa. Os 15% e os 80% cairiam, e a pergunta ficaria melhor.
- Um estudo que comparasse, no mesmo sistema, exame automático e auditoria tradicional, com o que cada um deixou passar.
- Uma nova leitura dos dados dos caminhões. Um trabalho de 2026 volta ao tema, e dele só vimos o título.
