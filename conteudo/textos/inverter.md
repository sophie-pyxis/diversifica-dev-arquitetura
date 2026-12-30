# ideia
## Uma definição que dá para conferir no código
"Depender do contrato" parece conselho de atitude. Para virar algo que se confere, é preciso separar duas relações que a conversa do dia a dia mistura.

A primeira é a **chamada**: durante a execução, um pedaço do programa pede algo a outro. A segunda é a **dependência no código-fonte**: para ler, verificar, compilar ou publicar um arquivo, é preciso ter o outro. A cozinha chama o mercado nas duas versões da aula. Só a segunda relação mudou.

::: definicao Inversão de uma dependência
Seja $D$ o conjunto dos pares $(a, b)$ em que o módulo $a$ depende do módulo $b$ no código-fonte. Seja $r$ um módulo com uma regra e $d$ um módulo com um detalhe que $r$ chama durante a execução. A dependência de $r$ em relação a $d$ está **invertida** quando existe um contrato $k$ tal que:

1. $(r, d) \notin D$: a regra não conhece o detalhe;
2. $r$ usa $k$, e $d$ cumpre $k$;
3. $k$ pertence a $r$: é publicado com a regra, escrito no vocabulário dela, e quem cuida da regra decide quando ele muda.
:::

As condições 1 e 2 cabem em uma ferramenta que lê `import`. A condição 3 fala de propriedade, e propriedade é uma relação entre pessoas e arquivos. É ela que separa a inversão de um uso comum de interface, e é a que mais some quando o princípio é resumido.

Há um teste curto para a condição 3. Imagine que o contrato precise de um campo novo. **Quem pode aprovar essa mudança sem pedir licença a ninguém?** Se a resposta for "a equipe do mercado", a cozinha ainda depende do mercado, com ou sem `Protocol`.

## O texto de 1996 não diz de quem é o contrato
O princípio ganhou nome em um artigo de Robert C. Martin para a revista *The C++ Report*. Ele traz duas frases: módulos de alto nível não devem depender dos de baixo nível, e os dois devem depender de abstrações; abstrações não devem depender de detalhes, e detalhes devem depender de abstrações [@martin1996, p. 6]. O exemplo central é um programa que copia caracteres do teclado para a impressora. A parte que sabe copiar é a que valeria reaproveitar, e é a que fica presa aos dois aparelhos [@martin1996, p. 4].

A palavra "inversão" tem um ponto de comparação histórico. Martin explica que os métodos estruturados da época produziam hierarquias em que o alto nível dependia do baixo, porque o objetivo era justamente descrever quem chama quem [@martin1996, p. 6]. Invertida é a seta *em relação àquele costume*. Para quem nunca aprendeu a projetar de cima para baixo, o nome soa estranho, e com razão.

Leia de novo as duas frases. Nenhuma diz em que pacote a abstração mora. Na figura das camadas, o artigo descreve cada camada inferior como representada por uma classe abstrata [@martin1996, p. 7], o que permite entender que a interface acompanha quem fornece. A regra de propriedade, que esta aula põe no centro, é uma leitura posterior. Ela aparece de forma explícita na orientação oficial da linguagem Go: a interface costuma ficar no pacote que usa os valores, e não no que os implementa [@gowiki]. Quando alguém disser "seguimos a inversão de dependência", vale perguntar qual das duas leituras está em jogo.

## Quatro definições em circulação
O mesmo nome cobre ideias diferentes em textos sérios. A tabela junta quatro que lemos para esta aula.

| Fonte | O que chama de inversão | O que fica de fora |
|---|---|---|
| Martin, 1996 | alto e baixo nível dependem de abstrações | quem é dono da abstração |
| Schuchert, 2013 | depender de abstrações do nível do problema, com exemplos em que injetar não resolve | uma medida |
| Stevenson, 2019 | trata como sinônimo de "programe para uma interface" | o lado em que a interface mora |
| Cabral e outros, 2024 | o módulo menos estável depende do mais estável | o que fazer quando a regra muda mais que o detalhe |

As definições discordam em casos concretos. Pense em uma regra de preço que muda toda semana e em uma biblioteca de datas que não muda há dez anos. Pela leitura da estabilidade [@cabral2024, p. 2], a regra pode depender direto da biblioteca, e está tudo certo. O próprio Martin, dois anos antes do artigo do princípio, definia dependência boa como aquela que aponta para algo muito estável [@martin1994, p. 4]. Pela leitura literal de Martin, faltaria uma abstração. Pela leitura de Stevenson, que apresenta o princípio e "programe para uma interface" sob o mesmo título [@stevenson2019, p. 16], qualquer interface resolveria. A leitura de Schuchert evita o exagero por outro caminho. Ele lembra que o acesso a bancos de dados em Java já se faz por interfaces, e que mesmo assim o sistema continua preso ao banco, porque transações e comandos preparados vazam para o domínio. Usar uma abstração, conclui, não é suficiente: ela precisa estar no nível do problema [@schuchert2013].

Esta aula fica com a definição do quadro porque ela é a única das cinco que diz o que conferir e com quem falar. É uma escolha de ensino, não um fato da literatura.

## O parente mais antigo: a relação "usa"
Dezessete anos antes do nome, David Parnas já tratava a direção das dependências como o ponto crítico do projeto de um sistema que precisa crescer e encolher. Ele define uma relação: A *usa* B quando a correção de A pode depender de existir uma versão correta de B [@parnas1979, p. 268]. E insiste que usar é diferente de chamar. Um programa pode chamar outro sem usá-lo, se a sua tarefa era só fazer a chamada. Pode usar sem chamar, como todo programa que supõe que o tratamento de interrupções funciona.

Ponha as duas ideias lado a lado e aparece um limite da inversão. Esta comparação é da aula, não de Parnas. Depois de invertida, a cozinha não conhece mais o mercado no código. Mas o almoço só sai se *algum* fornecedor correto existir. No sentido de Parnas, a cozinha continua usando um fornecedor. O que mudou é o alvo: antes ela precisava *deste* mercado; agora precisa de *algo que cumpra o contrato*. **A inversão troca a dependência de uma implementação pela dependência de uma especificação.** Ela não produz independência. Se o contrato for vago, a dependência continua lá, só que invisível.

Parnas também deu quatro condições para permitir que A use B: A fica mais simples por usar B; B não fica muito mais complexo por não poder usar A; existe um subconjunto útil do sistema com B e sem A; e não existe subconjunto útil com A e sem B [@parnas1979, p. 269]. A última é uma ótima pergunta de revisão. Existe um produto útil com a regra e sem este banco de dados específico? Se existe, a regra não deveria apontar para ele.

## Quatro vizinhos que recebem o mesmo nome
Schuchert separa três deles com uma frase útil: injeção trata das ligações, inversão de controle trata da direção das chamadas, e inversão de dependência trata da forma do objeto de que o código depende [@schuchert2013].

**Injeção de dependência.** É a técnica de receber o objeto pronto em vez de criá-lo. Fowler propôs esse nome em 2004 porque o anterior era amplo demais [@fowler2004]. Injetar responde "quem cria?". Inverter responde "quem escreve o contrato?". Uma classe que recebe um `ClienteDoMercado` pelo construtor tem injeção e nenhuma inversão.

**Inversão de controle.** É a característica dos frameworks: o código de fora chama o seu. Fowler observa que dizer que um contêiner é especial por ter inversão de controle é como dizer que um carro é especial por ter rodas [@fowler2004]. Trata de quem comanda a execução, e não de quem conhece quem.

**Localizador de serviços.** A classe pede o fornecedor a um registro central. A dependência do detalhe some, e aparece outra, do registro. Fowler compara os dois caminhos e considera a escolha entre eles menos importante do que separar a configuração do uso [@fowler2004].

**Adaptador.** É a peça que traduz entre o contrato e um detalhe que não pode ser alterado. Martin já mostrava essa peça para o caso de uma biblioteca de terceiros [@martin1996, p. 11]. O adaptador é o que torna a inversão possível quando o outro lado não vai mudar por sua causa. Quando usar padrões como esse é o tema da aula [aula:padroes].

## Por que a direção importava antes de haver um nome
Em uma linguagem compilada, a seta no código-fonte tem um efeito físico: decide o que precisa existir para que um arquivo seja compilado. Luca Cardelli lembra que os módulos nasceram dessa necessidade, dividir programas grandes em pedaços compiláveis, e que as interfaces surgiram para diminuir as dependências de compilação [@cardelli1997, p. 1].

Ele descreve o ideal como uma história em dias. No primeiro, a biblioteca publica só a interface. No terceiro, quem usa compila o próprio módulo contra ela, sem que exista implementação alguma. No quarto, a biblioteca é escrita. No quinto, as partes são ligadas. No sétimo, uma versão nova da biblioteca entra sem recompilar quem usa [@cardelli1997, p. 1-2]. A cozinha invertida é o terceiro dia: ela está pronta e verificada antes de existir mercado.

O modelo formal do artigo ajuda a pensar. Um fragmento de programa é verificado em um ambiente $E$, que diz os tipos do que falta, e isso se escreve $E \vdash a : A$: com as suposições $E$, o fragmento $a$ tem o tipo $A$. **O contrato é o $E$ da regra.** Ligar é substituir cada suposição por um fragmento que tem aquele tipo, e o artigo prova que módulos compilados em separado e compatíveis podem ser ligados com segurança [@cardelli1997, p. 9]. A prova tem uma ressalva que volta no último exercício: a ligação ainda pode falhar se houver dependência em ciclo [@cardelli1997, p. 10].

Python não tem etapa de ligação. Quem faz esse papel é o ponto de partida do programa, onde os objetos concretos são criados e entregues. Por isso a raiz de composição não é um detalhe de estilo: é o lugar em que o $E$ de cada regra é preenchido. A diferença é que ninguém confere o tipo ali, a menos que você rode um verificador.

## Contrato por nome ou por forma
Em Java ou C#, uma classe precisa declarar que cumpre a interface. O detalhe importa o contrato, e a seta invertida aparece no `import`. Chama-se tipagem **nominal**: vale o nome declarado.

O `Protocol` do Python é **estrutural**: vale ter os métodos certos. A proposta que o criou diz com clareza que a declaração explícita é possível e não é necessária para a verificação de tipos [@pep544]. Isso muda a figura. Um mercado escrito há anos, por quem nunca ouviu falar da sua cozinha, pode cumprir o contrato sem saber.

| | Nominal | Estrutural |
|---|---|---|
| Quem importa o contrato | o detalhe | ninguém é obrigado |
| Biblioteca de terceiros cumpre sem adaptador | não | sim, se a forma coincidir |
| Cumprir por acidente | impossível | possível |
| Descobrir quem cumpre | busca pelo nome | precisa do verificador |

A terceira linha merece atenção. Uma classe `Cartorio` com um método `entregar(item, quilos)` seria aceita como fornecedora de tomate. Forma igual não garante sentido igual. O tipo nominal é uma pequena promessa assinada: quem escreveu a classe declarou a intenção. O estrutural dispensa a assinatura e ganha alcance. Nenhum dos dois verifica o *comportamento*, e esse é o assunto da aula [aula:substituir].

# imagine
O papel da cozinha acerta no essencial: quem escreve é quem precisa, e em palavras de quem precisa. Acerta também em um detalhe que passa rápido. O papel diz "até as 7 horas". Um contrato de verdade traz prazo, unidade e o que fazer na falta, e não só o nome do produto.

Ela engana em dois pontos. No primeiro, um papel não obriga ninguém. O sítio pode ler "10 quilos" e mandar 8. Em código também: o `Protocol` confere o formato do pedido, e a entrega errada passa. No segundo, a analogia supõe que a cozinha tem força para impor seu papel. Uma escola pequena diante do único atacadista da cidade recebe a tabela do atacadista e se vira com ela. Em software isso acontece todo dia com o banco, o meio de pagamento ou a API do governo. Eles não vão adotar o seu contrato. Nesse caso alguém da *sua* equipe faz o papel de tradutor, e esse tradutor é o adaptador.

A imagem esconde ainda um custo. Se cinco cozinhas escrevem cinco papéis diferentes, o sítio passa a ler cinco papéis. A propriedade do lado de quem usa protege quem usa e distribui o trabalho para quem fornece. A parte "Veja rodar" conta quanto.

# preveja
## Três palpites que fazem sentido e falham
Não encontramos nesta busca um estudo que tenha medido como as pessoas preveem o efeito de inverter uma dependência. O que segue são palpites que os textos e os erros documentados sugerem, e o motivo de cada um falhar.

**"Quem chama depende."** É o palpite mais natural, porque durante anos foi verdade: para chamar uma função era preciso importá-la. Um objeto recebido por parâmetro quebra essa ligação. A cozinha chama `entregar` sem saber em que arquivo o método está. Se você confundir as duas setas, vai concluir que a inversão não mudou nada, já que a chamada continua igual.

**"Criei a interface, então inverti."** A interface pode ter nascido copiando a classe que já existia: mesmos nomes, mesmos códigos, mesmos erros. Stevenson encontrou, em sistemas Java, 733 interfaces com uma só implementação, 40% do total em 11 sistemas [@stevenson2019, p. 140]. O número não diz que elas são ruins. Diz que ter interface é comum e, sozinho, não revela a direção de nada.

**"O Python vai conferir."** Em execução, a anotação `fornecedor: Fornecedor` não é verificada. E a verificação que você pode pedir confere menos do que parece. Preveja a saída antes de ler.

```python rodar
from typing import Protocol, runtime_checkable


@runtime_checkable
class Fornecedor(Protocol):
    def entregar(self, item: str, quilos: int) -> str: ...


class Caminhao:
    def entregar(self, rua, numero, bairro):
        return f"deixei em {rua}, {numero}"


caminhao = Caminhao()
print("isinstance diz:", isinstance(caminhao, Fornecedor))
try:
    caminhao.entregar("tomate", 10)
except TypeError as erro:
    print("a chamada diz:", erro)
```

As duas linhas falam do mesmo objeto. A documentação avisa que `runtime_checkable` olha a presença dos métodos, e não a assinatura nem os tipos [@pythontyping]. O caminhão tem um método chamado `entregar`, e para `isinstance` isso é tudo. Quem usa essa checagem como porteiro deixa passar quem tem o crachá certo e não sabe fazer o trabalho.

## Um método para prever a direção
Quando estiver em dúvida, faça três perguntas, nesta ordem:

1. **Se eu apagar o arquivo do detalhe, o arquivo da regra ainda carrega?** Se não, a dependência existe, mesmo que haja uma interface no caminho.
2. **As palavras do contrato existiriam se o detalhe nunca tivesse sido inventado?** `entregar(item, quilos)` existiria. `enviar_xml(codigo_barras, filial)` não.
3. **Quando o contrato mudar, quem abre a mudança?** A resposta diz de quem ele é.

A primeira pergunta é mecânica, e o desafio da aula já a transformou em programa. A segunda e a terceira pedem conversa.

# rodar
## Até onde a regra enxerga
Uma dependência raramente vem sozinha. O almoço importa o mercado, que importa a rede e a nota fiscal, que importa o certificado digital. Martin já apontava isso nas camadas: a dependência é transitiva [@martin1996, p. 7]. O que interessa medir é o **alcance** de um módulo, isto é, tudo o que se encontra seguindo as setas a partir dele.

```python rodar
def alcance(setas, inicio):
    vistos, fila = set(), [inicio]
    while fila:
        atual = fila.pop()
        for alvo in setas.get(atual, []):
            if alvo not in vistos:
                vistos.add(alvo)
                fila.append(alvo)
    return vistos


antes = {
    "almoco": ["mercado", "cardapio"],
    "mercado": ["rede", "nota_fiscal"],
    "nota_fiscal": ["rede", "certificado"],
    "cardapio": ["planilha"],
}
um_corte = {
    **antes,
    "almoco": ["fornecedor", "cardapio"],
    "mercado": ["fornecedor", "rede", "nota_fiscal"],
}
atalho = {**um_corte, "cardapio": ["planilha", "mercado"]}

for nome, setas in [("antes", antes), ("invertida", um_corte), ("com atalho", atalho)]:
    chega = sorted(alcance(setas, "almoco"))
    print(f"{nome}: {len(chega)} módulos -> {', '.join(chega)}")
```

```svg alt="Em cima, o almoço aponta para o mercado, que aponta para a rede e a nota fiscal. Embaixo, o almoço e o mercado apontam para o fornecedor, e o mercado fica do outro lado, tracejado" legenda="Siga as setas a partir do almoço. Em cima você chega a tudo o que é vermelho. Embaixo você para no contrato. O mercado continua existindo, mas não há caminho até ele."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Antes</text><rect x="12" y="38" width="86" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="55.0" y="60.5" font-size="15" fill="#e6edf3" text-anchor="middle">almoço</text><path d="M98.0 55.0L121.0 55.0" stroke="#fb8b8b" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#fb8b8b" transform="translate(121.0 55.0) rotate(0.0)"/><rect x="130" y="38" width="92" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" /><text x="176.0" y="60.5" font-size="15" fill="#e6edf3" text-anchor="middle">mercado</text><path d="M222.0 55.0L245.0 55.0" stroke="#fb8b8b" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#fb8b8b" transform="translate(245.0 55.0) rotate(0.0)"/><rect x="254" y="38" width="78" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" /><text x="293.0" y="60.5" font-size="15" fill="#e6edf3" text-anchor="middle">rede</text><path d="M206.0 72.0L246.1 93.7" stroke="#fb8b8b" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#fb8b8b" transform="translate(246.1 93.7) rotate(28.4)"/><rect x="254" y="84" width="134" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" /><text x="321.0" y="106.5" font-size="15" fill="#e6edf3" text-anchor="middle">nota fiscal</text><path d="M55.0 72.0L55.0 89.0" stroke="#6aaeff" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#6aaeff" transform="translate(55.0 89.0) rotate(90.0)"/><rect x="12" y="98" width="86" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="55.0" y="120.5" font-size="15" fill="#e6edf3" text-anchor="middle">cardápio</text><path d="M8 148H392" stroke="#a9b7c6" stroke-width="1.5"/><text x="12" y="174" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Depois</text><rect x="12" y="188" width="86" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="55.0" y="210.5" font-size="15" fill="#e6edf3" text-anchor="middle">almoço</text><path d="M98.0 205.0L121.0 205.0" stroke="#34d399" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#34d399" transform="translate(121.0 205.0) rotate(0.0)"/><rect x="130" y="188" width="104" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="182.0" y="210.5" font-size="15" fill="#e6edf3" text-anchor="middle">fornecedor</text><path d="M300.0 234.0L244.4 213.2" stroke="#34d399" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#34d399" transform="translate(244.4 213.2) rotate(-159.4)"/><rect x="286" y="234" width="102" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="337.0" y="256.5" font-size="15" fill="#e6edf3" text-anchor="middle">mercado</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M300 234L236 210"/></circle><path d="M55.0 222.0L55.0 239.0" stroke="#6aaeff" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#6aaeff" transform="translate(55.0 239.0) rotate(90.0)"/><rect x="12" y="248" width="86" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="55.0" y="270.5" font-size="15" fill="#e6edf3" text-anchor="middle">cardápio</text></svg>
```

O desenho mostra um recorte do primeiro e do segundo caso. Antes, ler o almoço com todas as suas dependências exigia passar por seis módulos, entre eles o certificado digital. Uma cozinheira que mexe no cardápio pode ser barrada por um certificado vencido. Depois de uma inversão, sobram três.

O terceiro caso é o que costuma aparecer meses mais tarde. Alguém precisou do preço do tomate na hora de montar o cardápio e importou o mercado ali. Uma linha, e o alcance passou a sete, **pior do que no começo**, porque agora existem o contrato *e* o caminho antigo. A proposição abaixo diz por quê.

::: teorema O corte só vale se for o único caminho
Seja $D$ o conjunto de dependências, sem ciclos. Troque $(r, d)$ por $(r, k)$ e $(d, k)$, em que $k$ é um módulo novo que não depende de ninguém. Seja $S$ o conjunto dos outros módulos, além de $d$, de que $r$ depende diretamente. Então $d$ continua no alcance de $r$ se, e somente se, algum $x \in S$ alcança $d$.
:::

::: demonstracao
O alcance de $r$ é formado pelos caminhos que saem de $r$. O primeiro passo de cada caminho vai para $k$ ou para um $x \in S$. De $k$ não sai seta, então nenhum caminho que comece por $k$ chega a $d$, que é diferente de $k$. Logo, se $d$ está no alcance de $r$, o caminho começa por algum $x \in S$, e esse $x$ alcança $d$ no grafo novo.

As únicas setas novas são $(r, k)$ e $(d, k)$, e nenhuma aparece no meio de um caminho que termina em $d$, porque $k$ não tem saída. O caminho de $x$ até $d$ também não passa por $(r, d)$, a seta retirada: para isso $x$ teria de alcançar $r$, e com $r$ dependendo de $x$ haveria um ciclo em $D$. Portanto "alcançar $d$" quer dizer o mesmo antes e depois da troca. A volta é imediata: se $x$ alcança $d$, então $r$ alcança $d$ passando por $x$.
:::

A consequência prática é dura. **Inverter uma seta não protege a regra. Inverter o último caminho protege.** Por isso o ganho de uma inversão aparece em degrau: quase nada até o penúltimo caminho, tudo no último. Uma equipe que mede o esforço no meio do trabalho vai concluir que não adiantou.

## O alcance tem relação com defeito e com esforço?
A melhor evidência que lemos vem de uma tese de doutorado do MIT. Daniel Sturtevant estudou um sistema comercial grande, com versões de 9.937 a 13.941 arquivos em C++ ao longo de oito lançamentos [@sturtevant2013, p. 95]. Para cada arquivo ele calculou o alcance nos dois sentidos: quantos outros ele atinge e quantos o atingem. Com isso separou quatro grupos. **Periféricos** têm pouco dos dois. **Utilitários** são muito usados e usam pouco. Os de **controle** usam muito e são pouco usados. Os do **núcleo** têm muito dos dois, em geral dentro de grandes ciclos [@sturtevant2013, p. 80].

Comparados aos periféricos, e com outras características controladas no modelo, os utilitários tiveram 48% mais defeitos corrigidos, os de controle 2,4 vezes e os do núcleo 3,4 vezes [@sturtevant2013, p. 112]. O nosso `almoco` de antes, que alcança muita coisa e é pouco alcançado, tem o perfil de um arquivo de controle. A inversão o empurra para a periferia.

Três cuidados antes de usar esses números em uma reunião. É uma empresa só, e o autor discute os limites de generalizar [@sturtevant2013, p. 153]. É um estudo observacional: arquivos centrais podem ter mais defeitos porque fazem o trabalho mais difícil. E ele mediu posição na rede, não o efeito de *mudar* a posição. A tese sustenta "arquivos com muito alcance custam mais caro". Não sustenta "inverta esta seta e os defeitos cairão 2,4 vezes".

## Quantas traduções alguém vai escrever
O alcance olha para um módulo. Agora olhe para o conjunto: $n$ regras e $m$ detalhes que fazem a mesma coisa com nomes diferentes.

```svg alt="À esquerda, três regras ligadas a três detalhes por nove linhas. À direita, as mesmas seis bolas ligadas por um contrato no meio, com seis linhas" legenda="Conte as linhas. Sem contrato, cada regra conhece cada detalhe. Com um contrato comum, cada lado conhece só o meio. O ganho some quando as regras querem coisas diferentes do contrato."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><text x="95" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Sem contrato</text><text x="300" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Contrato comum</text><path d="M40 52L150 52" stroke="#fb8b8b" stroke-width="2"/><path d="M40 52L150 102" stroke="#fb8b8b" stroke-width="2"/><path d="M40 52L150 152" stroke="#fb8b8b" stroke-width="2"/><path d="M232 52L296 102" stroke="#6aaeff" stroke-width="2"/><path d="M304 102L368 52" stroke="#34d399" stroke-width="2"/><path d="M40 102L150 52" stroke="#fb8b8b" stroke-width="2"/><path d="M40 102L150 102" stroke="#fb8b8b" stroke-width="2"/><path d="M40 102L150 152" stroke="#fb8b8b" stroke-width="2"/><path d="M232 102L296 102" stroke="#6aaeff" stroke-width="2"/><path d="M304 102L368 102" stroke="#34d399" stroke-width="2"/><path d="M40 152L150 52" stroke="#fb8b8b" stroke-width="2"/><path d="M40 152L150 102" stroke="#fb8b8b" stroke-width="2"/><path d="M40 152L150 152" stroke="#fb8b8b" stroke-width="2"/><path d="M232 152L296 102" stroke="#6aaeff" stroke-width="2"/><path d="M304 102L368 152" stroke="#34d399" stroke-width="2"/><circle cx="40" cy="52" r="12" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><circle cx="150" cy="52" r="12" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><circle cx="232" cy="52" r="12" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><circle cx="368" cy="52" r="12" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><circle cx="40" cy="102" r="12" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><circle cx="150" cy="102" r="12" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><circle cx="232" cy="102" r="12" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><circle cx="368" cy="102" r="12" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><circle cx="40" cy="152" r="12" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><circle cx="150" cy="152" r="12" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><circle cx="232" cy="152" r="12" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><circle cx="368" cy="152" r="12" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><rect x="284" y="86" width="32" height="32" rx="6" fill="#facc15"/><text x="95" y="194" font-size="15" fill="#fb8b8b" text-anchor="middle">9 traduções</text><text x="300" y="194" font-size="15" fill="#34d399" text-anchor="middle">3 + 3 ligações</text><text x="40" y="220" font-size="15" fill="#6aaeff" text-anchor="middle">regras</text><text x="150" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">detalhes</text><text x="232" y="220" font-size="15" fill="#6aaeff" text-anchor="middle">regras</text><text x="364" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">detalhes</text><text x="300" y="220" font-size="15" fill="#facc15" text-anchor="middle">contrato</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M232 52L300 102L368 152"/></circle></svg>
```

Sem contrato, cada regra pode precisar conhecer cada detalhe: até $n \cdot m$ traduções. Com um contrato comum, cada detalhe é adaptado uma vez, e o total é $m$ adaptadores mais $n$ usos. É o argumento clássico a favor da abstração, e ele tem uma suposição escondida: **todas as regras querem a mesma coisa**.

Se cada regra é dona do seu contrato, como manda a definição desta aula, o que acontece com a conta? Depende de quanto os vocabulários se parecem:

| Situação | Contratos | Adaptadores | Quem sofre quando uma regra muda |
|---|---|---|---|
| Sem contrato | 0 | até $n \cdot m$ trechos espalhados | a própria regra, em vários lugares |
| Um contrato comum | 1 | $m$ | todas as outras regras |
| Um por regra, formas iguais | $n$ | $m$, se a linguagem for estrutural | só ela |
| Um por regra, formas diferentes | $n$ | até $n \cdot m$, pequenos e em um lugar só | só ela |

A última linha tem a mesma quantidade da primeira. A diferença é onde o código está. Nela, as traduções ficam em arquivos com um único assunto, e a regra não vê nenhuma. Em troca, alguém mantém mais arquivos. É por isso que o contrato comum volta a ser tentador quando $n$ cresce, e com ele volta o acoplamento entre regras que não têm nada a ver uma com a outra. Não existe opção sem custo aqui. Existe escolher quem paga.

## Quando o contrato se paga
Todo contrato custa duas vezes. Custa na criação. E custa a cada leitura, porque quem investiga um problema chega à linha `fornecedor.entregar(...)` e precisa de mais um passo para descobrir quem está do outro lado. O modelo abaixo é da aula, linear e deliberadamente pobre. Serve para organizar a conversa, não para prever o futuro.

Sejam $K$ as horas para criar o contrato e a adaptação; $\lambda$ quantas vezes por ano o detalhe muda de um jeito que atingiria a regra; $s$ as horas poupadas em cada uma; $n$ as rodadas de teste por ano e $\delta$ as horas poupadas em cada; $\ell$ as leituras por ano que passam pelo contrato e $\rho$ o desvio de cada uma. O contrato se paga em

$$ T^{*} = \frac{K}{\lambda s + n \delta - \ell \rho} $$

anos, se o denominador for positivo. Se for zero ou negativo, ele nunca se paga.

```python rodar
def equilibrio(criar, trocas, poupa, testes, ganho, leituras, desvio):
    por_ano = trocas * poupa + testes * ganho - leituras * desvio
    return criar / por_ano if por_ano > 0 else None


casos = {
    "banco externo": dict(
        criar=6, trocas=1, poupa=10, testes=200, ganho=0.05, leituras=60, desvio=0.05
    ),
    "e-mail": dict(criar=4, trocas=0.5, poupa=6, testes=100, ganho=0.02, leituras=30, desvio=0.05),
    "imposto": dict(criar=4, trocas=0.1, poupa=8, testes=200, ganho=0, leituras=50, desvio=0.05),
}
for nome, caso in casos.items():
    anos = equilibrio(**caso)
    print(f"{nome}: " + (f"paga-se em {anos * 12:.1f} meses" if anos else "nunca se paga"))
```

```svg alt="Três retas de saldo de horas ao longo de 36 meses. A do banco externo sobe rápido, a do e-mail cruza o zero depois de um ano e a do imposto só desce" legenda="A linha tracejada é o zero. Todo contrato começa devendo. O do banco paga cedo, o do e-mail passa de um ano, e o do imposto se afasta do zero para sempre. Números inventados para a aula."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><path d="M52 36V214H382" stroke="#a9b7c6" stroke-width="1.5" fill="none"/><path d="M52 172.0H382" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M52.0 188.2L372.0 50.5" stroke="#6aaeff" stroke-width="3.5"/><text x="190" y="62" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">banco externo</text><path d="M52.0 182.8L372.0 154.4" stroke="#facc15" stroke-width="3.5"/><text x="250" y="146" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">e-mail</text><path d="M52.0 182.8L372.0 196.6" stroke="#fb8b8b" stroke-width="3.5"/><text x="250" y="208" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">imposto</text><text x="52.0" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="158.66666666666669" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><text x="265.33333333333337" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">24</text><text x="372.0" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">36</text><text x="217" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">meses</text><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">saldo em horas</text><text x="44" y="177.0" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="44" y="69.0" font-size="15" fill="#a9b7c6" text-anchor="end">40</text></svg>
```

Os números foram inventados, e o que importa é a forma. Três lições saem dela. A primeira: no caso do banco externo, metade do ganho vem dos testes, 10 horas por ano, e metade das mudanças do banco, outras 10. Quem defende a inversão só com "um dia podemos trocar de banco" deixa metade da conta de fora, e justamente a metade que começa a render na primeira semana. A segunda: o caso do imposto não melhora com o tempo. Esperar não salva um contrato que cobra mais por leitura do que devolve. A terceira: isolando $\lambda$, dá para dizer a partir de quantas mudanças por ano vale a pena:

$$ \lambda > \frac{\ell \rho - n \delta}{s} $$

No caso do imposto, isso dá $2{,}5 / 8 \approx 0{,}31$ mudança por ano, uma a cada três anos e pouco. Se a sua lei muda mais do que isso, refaça a conta.

O modelo ignora o valor da incerteza. Um contrato também é uma opção: dá o direito de trocar depois, se for bom, sem a obrigação. Sullivan e colegas aplicaram técnicas de opções reais a projetos de software usando os exemplos do próprio Parnas, e relatam resultados coerentes com as conclusões dele [@sullivan2001]. Lemos só o resumo desse trabalho. O que ele muda no raciocínio é a direção de um erro: quanto mais incerto o futuro, mais o modelo linear subestima o contrato.

# linhas
## O que o `Protocol` confere, linha por linha
A linha 3 da previsão declara `class Fornecedor(Protocol)`, e a linha 4 dá a forma da operação. Quem lê essas duas linhas com rigor é um verificador de tipos, antes da execução. A regra geral está na especificação: uma classe cumpre um protocolo quando define todos os atributos e métodos dele com tipos compatíveis [@typingspec].

"Compatíveis" tem um sentido preciso. Os parâmetros podem ser *mais* aceitos do que o pedido, e o retorno pode ser *mais* específico. O programa abaixo entrega ao mypy três classes e uma regra que chama o método com os nomes dos parâmetros.

```python rodar
from pathlib import Path
from mypy import api

programa = """
from typing import Protocol

class Fornecedor(Protocol):
    def entregar(self, item: str, quilos: int) -> str: ...

class Certo:
    def entregar(self, item: str, quilos: float, urgente: bool = False) -> str:
        return item

class OutroNome:
    def entregar(self, produto: str, quilos: int) -> str:
        return produto

class SoItem:
    def entregar(self, item: str) -> str:
        return item

def almoco(fornecedor: Fornecedor) -> str:
    return fornecedor.entregar(item="tomate", quilos=10)

almoco(Certo())
almoco(OutroNome())
almoco(SoItem())
"""
Path("cozinha.py").write_text(programa)
texto, _, _ = api.run(["--no-error-summary", "--hide-error-context", "cozinha.py"])
for linha in texto.splitlines():
    if "error" in linha:
        print("mypy:", linha)

try:
    exec(programa)
except TypeError as erro:
    print("Python:", erro)
```

Leia os dois resultados juntos. O mypy recusou `SoItem`, que não aceita quilos. Aceitou `Certo`, que recebe `float` onde se pedia `int` e tem um parâmetro a mais com valor padrão: quem segue o contrato nunca vai notar. E aceitou `OutroNome`, cujo parâmetro se chama `produto`. Só que a regra chamou `entregar(item=...)`, e o Python parou ali. **O nome do parâmetro faz parte do contrato quando alguém o usa na chamada, e este verificador não avisou.** O resultado vale para a versão do mypy usada na aula; outro verificador pode se comportar de outro jeito.

Há duas defesas. Uma barra na assinatura, `def entregar(self, item: str, quilos: int, /) -> str`, proíbe a chamada por nome e tira os nomes do contrato. Um asterisco, `def entregar(self, *, item: str, quilos: int) -> str`, faz o contrário e obriga os nomes. As duas dizem em voz alta o que a versão da aula deixou implícito.

## A inversão em quatro passos que não quebram nada
A parte "Quebre de propósito" mostra a cozinha presa e a cozinha solta. Entre uma e outra há um caminho em que o programa funciona o tempo todo:

1. **Extraia o contrato de baixo para cima.** Olhe quais métodos do mercado a cozinha *chama*, e só eles. Escreva o `Protocol` com esses, no arquivo da cozinha. Nada mudou na execução.
2. **Abra a porta de entrada.** Aceite o fornecedor no construtor com um valor padrão: `def __init__(self, fornecedor=None)`, e crie o mercado dentro se vier vazio. Quem já usava a classe não percebe. A dependência continua lá.
3. **Troque o vocabulário.** Renomeie as operações do contrato para as palavras da cozinha. Agora o mercado não cumpre mais a forma, e nasce um adaptador ao lado dele.
4. **Retire o padrão.** Leve a criação do mercado para o ponto de partida do programa, a raiz de composição. Apague o `import`. É aqui, e só aqui, que a seta vira.

Os passos 1 e 2 são os que aparecem em muitos exemplos. Parar no 2 tem nome na literatura. Yang, Tempero e Melton separam a injeção pura da injeção com valor padrão, porque a segunda ainda obriga a levar a implementação junto na hora de compilar ou reaproveitar a classe [@melton2016, p. 221]. O catálogo de Laigner e colegas registra um antipadrão parecido, descrito antes por Seemann: o construtor que cria a dependência padrão para facilitar o teste [@laigner2022, p. 5]. Como degrau de uma refatoração, o passo 2 é ótimo. Como ponto de chegada, ele dá a aparência de inversão e mantém o alcance intacto.

## A falha também é parte do contrato
A linha 4 promete um `str`. E quando não há tomate? O contrato da aula não diz, e a cozinha descobre do pior jeito.

```python rodar
class SemEntrega(Exception):
    """Parte do contrato da cozinha: quem fornece não conseguiu entregar."""


class RedeDoMercado:
    def pedir(self, codigo, caixas):
        raise ConnectionError("porta 443 recusada")


class MercadoVazando:
    def __init__(self, rede):
        self.rede = rede

    def entregar(self, item, quilos):
        return self.rede.pedir("TOM-20", quilos / 20)


class MercadoTraduzindo(MercadoVazando):
    def entregar(self, item, quilos):
        try:
            return super().entregar(item, quilos)
        except ConnectionError as causa:
            raise SemEntrega(f"{quilos} kg de {item}") from causa


def almoco(fornecedor):
    try:
        return "almoço com " + fornecedor.entregar("tomate", 10)
    except SemEntrega as falta:
        return f"almoço com sopa, porque faltou: {falta}"


for tipo in [MercadoVazando, MercadoTraduzindo]:
    try:
        print(tipo.__name__, "->", almoco(tipo(RedeDoMercado())))
    except Exception as erro:
        print(tipo.__name__, "-> derrubou a regra com", type(erro).__name__)
```

No primeiro caso, a exceção da rede atravessou o contrato e chegou à regra. A cozinha tem duas saídas ruins: cair, ou escrever `except ConnectionError`. A segunda parece inofensiva e refaz a dependência. Uma regra que trata `ConnectionError` sabe que existe uma rede. Se amanhã o fornecedor for um arquivo, o erro será outro, e o tratamento deixará de funcionar sem que nada acuse.

No segundo caso, o adaptador traduziu a falha para uma palavra da cozinha, `SemEntrega`, e guardou a causa original com `from causa`, para quem for investigar. A regra decidiu o que fazer: sopa. Repare que `SemEntrega` está definida *junto do contrato*. Exceção que a regra precisa tratar é da regra.

Outros termos merecem o mesmo cuidado e costumam ficar de fora: quanto tempo a operação pode levar, se é seguro repeti-la, o que acontece se ela for chamada duas vezes ao mesmo tempo, e o que "entregue" quer dizer. Nenhum cabe na assinatura. Todos cabem em um texto de três linhas abaixo do `def`, e em testes.

## Onde o contrato deve morar
```svg alt="Três linhas. Na primeira, o contrato está na moldura do mercado e a seta sai da cozinha. Na segunda, está na moldura da cozinha e a seta sai do mercado. Na terceira, está sozinho no meio, com setas dos dois lados" legenda="A moldura tracejada diz com quem o contrato é publicado. Os três desenhos usam a mesma interface. Só o segundo inverte a dependência."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">1. Com quem fornece</text><rect x="12" y="34" width="86" height="48" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="55" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">cozinha</text><rect x="188" y="34" width="200" height="48" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><rect x="196" y="41" width="88" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="240.0" y="63.5" font-size="15" fill="#e6edf3" text-anchor="middle">contrato</text><text x="336" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">mercado</text><path d="M98.0 58.0L186.0 58.0" stroke="#fb8b8b" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#fb8b8b" transform="translate(186.0 58.0) rotate(0.0)"/><text x="12" y="102" font-size="15" fill="#a9b7c6" text-anchor="start">A regra importa o pacote do mercado.</text><text x="12" y="130" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">2. Com quem usa</text><rect x="12" y="140" width="190" height="48" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 5"/><text x="56" y="169" font-size="15" fill="#e6edf3" text-anchor="middle">cozinha</text><rect x="104" y="147" width="90" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="149.0" y="169.5" font-size="15" fill="#e6edf3" text-anchor="middle">contrato</text><rect x="302" y="140" width="86" height="48" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2" /><text x="345" y="169" font-size="15" fill="#e6edf3" text-anchor="middle">mercado</text><path d="M302.0 164.0L204.0 164.0" stroke="#34d399" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#34d399" transform="translate(204.0 164.0) rotate(180.0)"/><text x="12" y="208" font-size="15" fill="#a9b7c6" text-anchor="start">A regra não importa ninguém.</text><text x="12" y="236" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">3. Em pacote próprio</text><rect x="12" y="246" width="86" height="48" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="55" y="275" font-size="15" fill="#e6edf3" text-anchor="middle">cozinha</text><rect x="155" y="253" width="90" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="200.0" y="275.5" font-size="15" fill="#e6edf3" text-anchor="middle">contrato</text><rect x="302" y="246" width="86" height="48" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2" /><text x="345" y="275" font-size="15" fill="#e6edf3" text-anchor="middle">mercado</text><path d="M98.0 270.0L145.0 270.0" stroke="#c084fc" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#c084fc" transform="translate(145.0 270.0) rotate(0.0)"/><path d="M302.0 270.0L255.0 270.0" stroke="#c084fc" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#c084fc" transform="translate(255.0 270.0) rotate(180.0)"/><text x="12" y="314" font-size="15" fill="#a9b7c6" text-anchor="start">Os dois dependem de um terceiro.</text></svg>
```

O desenho reúne as três posições possíveis. A primeira é a mais comum em bibliotecas: o fornecedor publica a interface e a implementação. Ela serve bem quando o fornecedor é o centro da relação e tem muitos clientes desconhecidos. A segunda é a da aula. A terceira, um pacote só com contratos, aparece quando nenhum dos lados pode depender do outro.

O pacote separado evita um problema técnico. Se o contrato mora dentro do módulo da regra, e a regra já alcançava o detalhe por outro caminho, a seta nova fecha um **ciclo**. O último exercício prova isso. Em troca, o pacote comum tende a virar o lugar onde todo mundo coloca coisas, e a perder o dono.

Ian Robinson levou a ideia da segunda posição para serviços que conversam pela rede. Cada consumidor publica o que de fato usa, e o provedor junta essas expectativas para saber o que pode mudar sem quebrar ninguém [@robinson2006]. O contrato do provedor deixa de ser uma suposição e passa a ser a soma do que os consumidores declararam. É a mesma pergunta desta aula, "quem escreve?", em outra escala.

## Quem escreve o contrato deixa de depender, e o outro lado percebe
Inverter uma seta mexe com arquivos e com poder. Quem fornece perde a prerrogativa de dizer como se pede. Nada disso aparece no `import`, e aparece bastante na reunião. A operadora de telefonia desta cena e tudo o que acontece nela são ficção.

A equipe de mensagens, com quatro pessoas, envia avisos para nove equipes. Firmino a coordena. A interface é dele: modelo da mensagem, número do aparelho, fila e prioridade. Abigail cuida da cobrança. Em novembro, a equipe de Firmino mudou o sentido de "prioridade 2", e 1.300 lembretes de conta saíram às 22h40. Quem atendeu as reclamações foi a equipe dela.

Abigail quer escrever o próprio contrato, `avisar(cliente, assunto, ate_quando)`, e pede que Firmino o cumpra. A definição desta aula está do lado dela. A resposta vem seca: "se eu aceitar o seu papel, amanhã são nove papéis. Somos quatro".

### Os dois lados da mesma seta
A recusa parece apego. Faça a conta que a aula já fez: nove contratos de formas diferentes são nove traduções. Se todas ficarem com quem fornece, Firmino passa a manter o vocabulário de equipes que ele nem conhece, e o plantão continua sendo dele.

Do lado de Abigail, a dependência tem hora marcada. Qualquer mudança no vocabulário de Firmino pode virar uma noite de reclamações, e ela só fica sabendo depois.

Richard Emerson propôs, em 1962, uma teoria curta que ajuda a ler a cena: poder e dependência formam **uma relação recíproca**, e quando ela está desequilibrada surgem movimentos para reequilibrar [@emerson1962]. Escrever o próprio contrato é um desses movimentos. Abigail o apresentou como higiene de código. Firmino o recebeu como o que também era.

Tiziana Casciaro e Mikołaj Piskorski separaram duas coisas que andavam misturadas nessa teoria: o **desequilíbrio** de poder e a **dependência mútua**. Em fusões entre empresas americanas de setores diferentes, de 1985 a 2000, a dependência mútua favorecia o acordo, e o desequilíbrio o atrapalhava [@casciaro2005]. Lemos os resumos dos dois trabalhos. Fusão não é integração entre equipes, e a passagem de uma para a outra é um palpite desta aula. O palpite diz por onde começar a conversa: pelo que cada um precisa do outro.

### O que Firmino precisa de Abigail
Ela para de repetir o princípio e pergunta. A cobrança responde por 40% das mensagens. Quando alguém reclama, é a equipe dela que sabe dizer se o texto estava errado ou se saiu na hora errada, e Firmino hoje descobre isso por uma planilha semanal. Ele também precisa de algo: saber **antes** de publicar se vai quebrar alguém.

| Quem mantém a tradução | O que Firmino perde | O que Abigail perde |
|---|---|---|
| Firmino, uma por equipe | tempo de quatro pessoas, para sempre | nada, até a fila dele travar |
| Ninguém, como hoje | confiança a cada mudança | noites |
| Abigail, com testes que ele roda antes de publicar | a liberdade de mudar sem ver quem quebra | dois dias agora, e a manutenção depois |

A terceira linha mantém a inversão. O contrato é da cobrança, no vocabulário dela, e o adaptador também. O que atravessa a fronteira é um conjunto de testes: "prioridade 2 chega até as 20h". Firmino os roda antes de publicar.

Falta combinar o que significa um teste vermelho. Para Abigail, "não publique". Para Firmino, isso daria a cada uma das nove equipes um veto. Eles fecham em outro ponto: teste vermelho obriga a avisar com cinco dias úteis, e não impede a mudança. Firmino cede a surpresa. Abigail cede o veto, e terá de reagir em cinco dias quando acontecer.

::: exercicio Proponha a inversão a quem fornece
Escreva a proposta de Abigail a Firmino, em até sete frases. Ele é mais requisitado do que você e tem motivo para dizer não.
:::
::: solucao
Uma versão: "Firmino, em novembro a prioridade 2 mudou de sentido e 1.300 lembretes saíram às 22h40. Não quero que a sua equipe mantenha o meu vocabulário: a tradução fica comigo. O que eu peço é que vocês rodem seis testes nossos antes de publicar, coisa de um minuto. Se um falhar, você muda assim mesmo e me avisa com cinco dias. Em troca, mando no mesmo dia as reclamações de horário, que hoje chegam a você na sexta. Se as outras oito equipes quiserem o mesmo, a regra serve para todas ou vira peso para vocês? Se virar, prefiro mudar a proposta agora."

**Correção, de 0 a 5.** Assume o trabalho que a inversão cria (1). Pede algo pequeno, com o tamanho dito (1). Define o que acontece quando o teste falha, sem tomar o direito de decidir do outro (1). Oferece algo de que ele precisa, sem lembrar que é a maior cliente como ameaça (1). Pensa nas outras oito equipes (1). "Pelo princípio de inversão, o contrato é meu" vale zero: está certo e não convence quem fica com a conta.
:::

**Um degrau acima.** Uma principal desenha a seta e escreve ao lado quem ganha autonomia e quem ganha trabalho. O diretor Solano mede Firmino por mensagens enviadas e Abigail por contas recebidas. O aviso das 22h40 contou como sucesso no painel de um e como prejuízo no do outro. Com quatro pessoas para nove equipes, "não" era a única defesa que ele tinha deixado a Firmino.

## O menor contrato que serve é o que aceita mais gente
A regra de propriedade parece uma questão de costume. Parte dela pode ser demonstrada. Simplifique o contrato a um conjunto de operações $K$. Cada regra $r$ usa um conjunto $U_r$, e cada fornecedor $f$ oferece um conjunto $O_f$.

::: teorema O contrato mínimo
Um contrato $K$ atende a todas as regras de um conjunto $R$ se, e somente se, contém $\bigcup_{r \in R} U_r$. Entre todos os contratos que atendem a $R$, essa união é o que admite o maior número de fornecedores.
:::

::: demonstracao
A regra $r$ só pode chamar o que está no contrato, então precisa de $U_r \subseteq K$. Valer para todo $r \in R$ é o mesmo que $K$ conter a união. O fornecedor $f$ cumpre $K$ quando $K \subseteq O_f$. Se $K_0$ é a união e $K$ é outro contrato que atende a $R$, então $K_0 \subseteq K$, e todo fornecedor com $K \subseteq O_f$ tem também $K_0 \subseteq O_f$. Logo, quem cumpre $K$ cumpre $K_0$, e $K_0$ admite pelo menos os mesmos.
:::

```python rodar
usos = {"almoço": {"entregar"}, "merenda": {"entregar", "cancelar"}}
oferta = {
    "sítio": {"entregar"},
    "cooperativa": {"entregar", "cancelar"},
    "mercado": {"entregar", "cancelar", "emitir_nota"},
}


def situacao(contrato):
    regras = [r for r, usa in usos.items() if usa <= contrato]
    servem = [f for f, tem in oferta.items() if contrato <= tem]
    return regras, servem


versoes = {
    "mínimo do almoço": usos["almoço"],
    "união dos usos": usos["almoço"] | usos["merenda"],
    "tudo o que o mercado tem": oferta["mercado"],
}
for nome, contrato in versoes.items():
    regras, servem = situacao(contrato)
    print(f"{nome}: atende {regras}; servem {servem}")
```

O fornecedor que publica a interface tende a publicar $O_f$, tudo o que sabe fazer. Quem usa tende a escrever $U_r$. O teorema diz o preço da primeira escolha: o contrato que copia o mercado só aceita o mercado. O sítio serviria perfeitamente ao almoço e fica de fora por não emitir nota.

O segundo resultado é sobre mudança, e sai da mesma conta. **Acrescentar uma operação ao contrato não quebra nenhuma regra e pode quebrar fornecedores. Retirar uma operação não quebra fornecedor nenhum e pode quebrar regras.** Quem é dono do contrato deveria ser quem sente a mudança que mais vai fazer. Em um sistema em que as regras evoluem, esse lado é o da regra.

A parte dos fornecedores é um problema real de quem publica interfaces. O Java 8 permitiu que uma interface traga implementação padrão justamente para que ela possa crescer sem quebrar quem já a implementa. Khatchadourian e Masuhara propuseram essa mudança, por meio de alterações automáticas, a 19 projetos abertos, e nem sempre ela foi aceita [@khatchadourian2018, p. 1]. O modelo de conjuntos ignora tipos de parâmetros, exceções e comportamento. Dividir um contrato que cresceu demais é o tema da aula [aula:interfacepequena], e mudá-lo com gente usando é o da aula [aula:paralela].

## Quando o contrato é uma função
Se $U_r$ tem uma operação só, uma classe com um método é cerimônia. Em Python, a função já é o contrato.

```python rodar
from collections.abc import Callable
from functools import partial

Entregar = Callable[[str, int], str]


def almoco(entregar: Entregar) -> str:
    return "almoço com " + entregar("tomate", 10)


def do_sitio(item, quilos):
    return f"{quilos} kg de {item} do sítio"


def do_mercado(filial, item, quilos):
    return f"{quilos} kg de {item} da filial {filial}"


print(almoco(do_sitio))
print(almoco(partial(do_mercado, "Centro")))
```

`Entregar` dá nome ao que a cozinha precisa e mora com ela: as três condições da definição continuam valendo. `partial` faz o papel do adaptador, fixando a filial que só interessa ao mercado. Quando aparecer a segunda operação que precisa andar junto com a primeira, como cancelar *aquela* entrega, o `Protocol` volta a compensar, porque passa a existir um estado comum às duas.

## A métrica de estabilidade, e o que ela diz da cozinha
Martin propôs medir a estabilidade de um pacote com duas contagens: $C_a$, quantos de fora dependem dele, e $C_e$, de quantos de fora ele depende. A instabilidade é $I = C_e / (C_a + C_e)$, de 0, muito estável, a 1, muito instável [@martin1994, p. 6].

```python rodar
def medir(setas, pacote):
    saem = len(setas.get(pacote, []))
    chegam = sum(pacote in alvos for alvos in setas.values())
    return saem / (saem + chegam)


antes = {"almoco": ["mercado"], "mercado": []}
depois = {
    "almoco": [],
    "mercado": ["almoco"],
    "sitio": ["almoco"],
    "principal": ["almoco", "mercado", "sitio"],
}
for nome, setas in [("antes", antes), ("depois", depois)]:
    print(nome, {p: round(medir(setas, p), 2) for p in setas})
```

Antes, o almoço tinha instabilidade 1: ninguém depende dele, e ele depende de alguém. Depois, 0. "Estável" aqui não quer dizer "não muda". Quer dizer **caro de mudar**, porque há gente pendurada. A inversão deu à regra liberdade em relação ao detalhe e cobrou por isso: alterar o contrato agora mexe com o sítio e com o mercado.

O mesmo artigo sugere que pacotes estáveis sejam abstratos e que os instáveis sejam concretos [@martin1994, p. 6]. O autor apresenta a proposta com base na própria experiência, sem um estudo que relacione a distância dessa linha ideal com defeitos ou custo. Use a métrica para achar o pacote estranho e abrir a conversa. Como meta de equipe, ela tem um defeito previsível: dá para melhorar o número criando interfaces que ninguém pediu.

# quebre
## O que já foi medido, e o que cada medida permite dizer
O princípio tem trinta anos e é citado como verdade estabelecida. A base empírica é menor do que a confiança com que ele é ensinado. Estes são os estudos que lemos.

| Estudo | O que observou | O que encontrou | O que não permite dizer |
|---|---|---|---|
| Yang e outros, 2008 | 34 aplicações Java abertas | 5 sem nenhuma classe com injeção e 5 com uma só | se usar mais teria sido melhor |
| Sun e Kim, 2022 | 21 projetos Java | nenhuma diferença significativa de manutenibilidade | que a injeção não ajuda |
| Laigner e outros, 2022 | 6 projetos Java e entrevistas | antipadrões de injeção frequentes | quanto cada um custa |
| Cabral e outros, 2024 | 100 cientistas de dados | código com SOLID percebido como mais compreensível | tempo, acerto ou efeito isolado da inversão |
| Stevenson, 2019 | 102 profissionais e 11 sistemas | 83% consideram importante programar para interfaces | que o uso real segue a opinião |

Vale percorrer três deles com calma.

**O uso real é menor do que a fama.** Yang, Tempero e Melton procuraram, por análise do programa compilado, classes que recebem suas dependências de fora. Em 34 aplicações, 5 não tinham nenhuma e outras 5 tinham uma só. A que mais tinha, o Hibernate, somava 84 classes. A conclusão deles é que a injeção não estava sendo amplamente aplicada [@yang2008; @melton2016, p. 229]. Os autores avisam que a forma do código não revela a intenção: alguns casos contados podem ser acidente, ou efeito colateral de um padrão de projeto. São também projetos anteriores a 2008, e o costume mudou desde então.

**O experimento é sobre percepção.** Cabral e colegas pegaram código industrial de aprendizado de máquina, que emite alertas de odor em refinarias, e o reescreveram segundo os cinco princípios SOLID. Um grupo de 48 pessoas viu a versão reescrita, e outro de 52 viu a original [@cabral2024, p. 4]. Somando os três locais, todas as perguntas favoreceram a versão reescrita, com nível de significância de 0,1 [@cabral2024, p. 7]. É um dos poucos experimentos controlados sobre o assunto que encontramos, feito em parte no Brasil, com profissionais do Serpro entre os participantes. O que ele mede é o quanto a pessoa *achou* o código compreensível e o quanto *concordou* com frases como "o controlador tem baixo acoplamento". Ninguém mediu tempo, erros ou uma mudança feita de fato. A inversão foi avaliada junto com a substituição de Liskov, em um mesmo bloco de perguntas. E na PUC-Rio, isoladamente, as três perguntas sobre substituir e desacoplar não chegaram a diferença significativa [@cabral2024, p. 9].

**A opinião é forte e vem com ressalva.** Dos 102 respondentes de Stevenson, 83% consideraram importante programar para uma interface, e as razões mais citadas foram depender de abstrações, isolar partes e testar. Os mesmos respondentes alertaram contra o exagero [@stevenson2019, p. 87]. Quando ele olhou o código de 11 sistemas, a variação foi enorme, a ponto de concluir que não pode haver uma proporção ideal de interfaces [@stevenson2019, p. 142].

::: limite O que falta
Entre as obras que lemos, nenhuma mediu diretamente o efeito de inverter uma dependência, no sentido da definição desta aula, sobre o esforço de uma mudança posterior. Verhaeghe e colegas foram na direção certa ao comparar, em 126 projetos Java, interfaces com mudanças feitas em conjunto [@verhaeghe2019], mas só tivemos acesso ao resumo, que descreve a pergunta e não o resultado.
:::

## Uma métrica que não podia dar outro resultado
O trabalho de Sun e Kim merece uma leitura crítica, porque ensina a desconfiar de números sobre projeto de código. Eles partem de uma medida conhecida, o CBO, que conta a quantas classes cada classe está ligada. Observam, com razão, que o CBO não distingue uma dependência recebida de uma criada com `new`. Propõem então o DCBO, em que a dependência recebida pesa metade, e a definem como o CBO menos a quantidade de parâmetros injetados [@sun2022, p. 3].

Em projetos artificiais, o DCBO cai conforme a injeção aumenta, e a manutenibilidade calculada a partir dele melhora de forma significativa. Com o CBO comum, não [@sun2022, p. 5]. Parece um achado. Agora escreva a definição em outra ordem. Se $p$ é a proporção de injeção, calculada por eles como o dobro dos parâmetros injetados dividido pelo CBO, então

$$ \mathrm{DCBO} = \mathrm{CBO} - \frac{p \cdot \mathrm{CBO}}{2} = \mathrm{CBO}\left(1 - \frac{p}{2}\right) $$

O DCBO *é* o CBO com um desconto proporcional à injeção. Confira contra os números que o próprio artigo publica para projetos reais [@sun2022, p. 6].

```python rodar
publicado = {
    "argouml": (0.12, 9.89, 9.30),
    "poi": (0.17, 7.65, 6.99),
    "ant": (0.26, 8.52, 7.40),
    "tomcat": (0.36, 5.20, 4.26),
    "colt": (0.48, 6.75, 5.13),
    "xerces": (0.50, 5.36, 4.02),
}
for projeto, (di, cbo, dcbo) in publicado.items():
    pela_formula = cbo * (1 - di / 2)
    print(f"{projeto:8} publicado {dcbo:.2f}  pela fórmula {pela_formula:.2f}")
```

Os seis valores batem, com um centésimo de diferença em dois deles, que é arredondamento da proporção publicada. Logo, "mais injeção reduz o DCBO" não é descoberta sobre software. É consequência da definição, e valeria para qualquer programa, bom ou ruim. O nome para isso é **circularidade**: a hipótese foi embutida no instrumento.

Os autores são honestos no ponto que importa. Nos 21 projetos reais, nenhuma das duas versões da medida encontrou diferença significativa: $p = 0{,}2253$ com a métrica nova e $p = 0{,}9999$ com a antiga [@sun2022, p. 6]. Eles atribuem isso à faixa estreita de injeção nos projetos e ao corte arbitrário entre "com" e "sem". São explicações plausíveis. A outra explicação, que não haja efeito nesse tipo de medida, cabe igualmente nos dados. A observação sobre a circularidade é da aula, não dos autores.

Leve a pergunta para qualquer painel de qualidade: **que código teria de existir para esta métrica contrariar o que queremos provar?** Se não houver nenhum, ela não mede. Ela repete.

## Antipadrões que mantêm a aparência
Rodrigo Laigner estudou o assunto no mestrado, na PUC-Rio [@laigner2020], e depois com colegas em versão ampliada. O catálogo tem 12 antipadrões de injeção em Java, procurados por uma ferramenta em quatro projetos abertos e dois fechados e submetidos à opinião de profissionais. Pelo menos nove apareceram com frequência [@laigner2022, p. 1]. Três conversam diretamente com esta aula:

- **Injeção de classe concreta.** A classe recebe a dependência de fora, mas o tipo declarado é o concreto. É injeção sem inversão, com todas as letras.
- **Chamada ao contêiner.** Em vez de receber o que precisa, a classe pede ao contêiner. A dependência do mercado virou dependência da ferramenta.
- **Janela aberta.** O objeto injetado é repassado para outros métodos ou outras classes, e em pouco tempo ninguém sabe quem depende dele.

O estudo é de Java, com um contêiner de injeção no meio. Em Python, uma versão do segundo caso é um módulo global com um dicionário de serviços. O sintoma é idêntico: a assinatura da função não conta do que ela precisa, e a pessoa descobre rodando.

Há ainda o custo da mágica. Contêineres costumam resolver as ligações por reflexão, durante a execução, e isso atrapalha recursos do editor como achar quem chama e renomear com segurança [@sun2022, p. 3]. Ligar as peças à mão, em uma função `principal`, tem mais linhas e nenhuma surpresa.

## O dublê que concorda com tudo
A inversão abre a porta para o teste com dublê. Por essa porta também entra um problema. `FornecedorDeTeste`, no conserto da aula, sempre entrega, na hora, o que foi pedido. O mercado real atrasa, manda caixa incompleta e às vezes não responde. Os testes ficam verdes em um mundo que não existe.

O estudo de Spadini e colegas sobre quatro sistemas Java mostra que serviços web e bancos de dados são as dependências mais trocadas por dublês [@spadini2017, p. 6], ou seja, exatamente os detalhes desta aula. Entre as dificuldades relatadas está manter o comportamento do dublê igual ao do original [@spadini2017, p. 1]. O tema ganhou urgência com os agentes que escrevem código: em repositórios de 2025, 36% dos commits de teste feitos por agentes acrescentavam dublês, contra 26% dos demais [@hora2026, p. 2]. Os autores não medem se esses testes são piores. Eles chamam atenção para o risco.

A resposta é uma só bateria de testes do contrato, rodada contra o dublê e contra o adaptador real. É o assunto da aula [aula:substituir].

## Quando não inverter
**Quando o detalhe é mais estável do que a regra.** `math`, `datetime`, a lista da linguagem. Um contrato na frente deles só acrescenta leitura.

**Quando o contrato precisaria esconder uma diferença que importa.** Um fornecedor local responde em microssegundos e um remoto pode não responder. Se o contrato trata os dois como iguais, a regra vai chamá-lo mil vezes dentro de um laço, porque nada avisou que cada chamada atravessa a rede. Ponha no contrato uma operação que receba a lista inteira.

**Quando o contrato vira o mínimo que todos sabem fazer.** Para caber em qualquer banco de dados, ele perde transação, consulta por intervalo e tudo o que motivou a escolha daquele banco. Você paga por um recurso e se proíbe de usá-lo.

**Quando ainda não há segundo caso, nem teste que precise dele.** O contrato desenhado a partir de um único exemplo copia o exemplo. A aula [aula:abstracao] trata desse ponto.

**Quando a equipe não pode mudar o contrato.** Se quem cuida da regra não tem autoridade sobre a interface, a inversão existe só no diagrama.

# agora
## Exercícios, do primeiro ao de qualificação
::: exercicio Injetar, inverter, os dois ou nenhum
Classifique cada caso. (a) `Relatorio` cria um `ConexaoPostgres` no construtor. (b) `Relatorio` recebe um `ConexaoPostgres` pronto. (c) `Relatorio` recebe um `Leitor`, interface publicada no pacote do Postgres, com o método `executar_sql(texto)`. (d) `Relatorio` recebe uma `FonteDeVendas`, definida junto do relatório, com o método `vendas_do_mes(mes)`. (e) `Relatorio` chama `servicos["vendas"]`, um dicionário global.
:::
::: solucao
(a) Nenhum. (b) Injeção: recebe pronto, mas conhece o tipo concreto. (c) Injeção com interface e sem inversão. O pacote do Postgres é dono do contrato, e `executar_sql` é vocabulário do detalhe. Se os dados vierem de um arquivo, o contrato não serve. (d) Os dois. (e) Localizador de serviços: não há dependência do detalhe no código, e a dependência do dicionário fica escondida da assinatura.

O caso (c) é o que mais engana em revisão, porque tem interface, tem injeção e tem teste com dublê. Só falha na pergunta sobre as palavras.
:::

::: exercicio Um fornecedor que vende por caixa
A central vende tomate em caixas fechadas de 4 quilos, com `comprar(codigo, caixas)`. A cozinha quer `entregar(item, quilos)` e aceita receber até menos de 4 quilos a mais, nunca a menos. Escreva o adaptador e mostre que ele cumpre o combinado para 4, 10 e 12 quilos. Onde essa regra de arredondamento deveria estar escrita?
:::
::: solucao
```python rodar
import math


class CentralDeCaixas:
    def comprar(self, codigo, caixas):
        return {"codigo": codigo, "quilos": caixas * 4}


class AdaptadorDaCentral:
    codigos = {"tomate": "TOM-4"}

    def __init__(self, central):
        self.central = central

    def entregar(self, item, quilos):
        caixas = math.ceil(quilos / 4)
        nota = self.central.comprar(self.codigos[item], caixas)
        return nota["quilos"]


fornecedor = AdaptadorDaCentral(CentralDeCaixas())
for quilos in [4, 10, 12]:
    recebido = fornecedor.entregar("tomate", quilos)
    cumpre = quilos <= recebido < quilos + 4
    print(f"pediu {quilos}, recebeu {recebido}: {cumpre}")
```

A regra "nunca a menos, e no máximo uma caixa a mais" pertence ao contrato, porque é a cozinha que sabe o que fazer com sobra. O modo de chegar lá, `math.ceil`, pertence ao adaptador. Se a tolerância ficar só dentro do adaptador, o próximo fornecedor vai arredondar para baixo sem que ninguém perceba.
:::

::: exercicio Uma regra de arquitetura que falha sozinha
Escreva um verificador que receba um projeto, com nome e código de cada arquivo, e uma lista de pares proibidos entre pacotes, e aponte arquivo e linha de cada violação. Ele deve achar também um `import` escondido dentro de uma função. O que ele não consegue ver?
:::
::: solucao
```python rodar
import ast

projeto = {
    "regra.almoco": "from regra.contratos import Fornecedor",
    "regra.contratos": "from typing import Protocol",
    "regra.cardapio": "def montar():\n    from detalhe.planilha import ler",
    "detalhe.mercado": "import socket",
    "detalhe.planilha": "import csv",
    "principal": "import regra.almoco, detalhe.mercado",
}
proibido = [("regra", "detalhe"), ("detalhe", "principal")]


def imports(codigo):
    for no in ast.walk(ast.parse(codigo)):
        if isinstance(no, ast.ImportFrom) and no.module:
            yield no.module, no.lineno
        elif isinstance(no, ast.Import):
            for apelido in no.names:
                yield apelido.name, no.lineno


def violacoes(projeto):
    for arquivo, codigo in projeto.items():
        for alvo, linha in imports(codigo):
            par = arquivo.split(".")[0], alvo.split(".")[0]
            if par in proibido:
                yield f"{arquivo}, linha {linha}: importa {alvo}"


print("\n".join(violacoes(projeto)))
```

`ast.walk` percorre a árvore inteira, e por isso acha o `import` dentro de `montar`. O verificador não vê `importlib.import_module(nome)`, nem um nome montado em tempo de execução, nem a dependência que passa por um arquivo de configuração ou uma tabela do banco. A linguagem de restrições de Terra e Valente, criada no Brasil para Java, declara o mesmo limite: não alcança dependências criadas por reflexão [@terra2009, p. 1076].

Vale a pena assim mesmo. Aplicando essa linguagem a um sistema real de cerca de 240 mil linhas e mais de 2.300 classes, eles encontraram 194 classes que violavam a arquitetura planejada [@terra2009, p. 1074]. Regra que só existe no diagrama se desfaz em silêncio.
:::

::: exercicio A partir de quantas mudanças
Uma regra de frete usa uma tabela de preços de uma transportadora. Criar contrato e adaptador custa 5 horas. Cada mudança de formato da transportadora custaria 4 horas na regra. O contrato poupa 0,02 hora em cada uma das 150 rodadas de teste por ano. Há 100 leituras por ano, com desvio de 0,05 hora. Quantas mudanças de formato por ano fazem o contrato se pagar em até 2 anos?
:::
::: solucao
Os testes poupam $150 \cdot 0{,}02 = 3$ horas por ano, e as leituras cobram $100 \cdot 0{,}05 = 5$. Para pagar 5 horas em 2 anos, o saldo anual precisa ser de pelo menos $2{,}5$. Então $4\lambda + 3 - 5 \ge 2{,}5$, o que dá $\lambda \ge 1{,}125$. São necessárias pouco mais de uma mudança por ano. Com exatamente uma, o saldo anual é 2 e o contrato leva 2 anos e meio.

A conta é sensível ao desvio de leitura, o número que menos gente mede. Com 0,03 hora em vez de 0,05, o limite cai para $0{,}625$. Antes de discutir o futuro da transportadora, melhore o nome do contrato.
:::

::: exercicio Quando inverter cria um ciclo
Este caberia em uma prova de qualificação. Seja $D$ um grafo de dependências sem ciclos com $(r, d) \in D$. Considere duas formas de inverter. Na forma A, o contrato mora dentro de $r$: retira-se $(r, d)$ e acrescenta-se $(d, r)$. Na forma B, o contrato é um módulo novo $k$, sem dependências: retira-se $(r, d)$ e acrescentam-se $(r, k)$ e $(d, k)$. Determine exatamente quando cada forma produz um ciclo e prove.
:::
::: solucao
**Forma B nunca cria ciclo.** Um ciclo no grafo novo teria de usar uma seta nova, porque $D$ sem $(r, d)$ não tem ciclos. As setas novas chegam a $k$, e de $k$ não sai nenhuma. Nenhum ciclo passa por um vértice sem saída.

**Forma A cria ciclo se, e somente se, existe em $D$ um caminho de $r$ a $d$ diferente da seta direta.** Suponha que o caminho exista. Ele não usa $(r, d)$: se usasse, ou voltaria a $r$, formando um ciclo em $D$, ou começaria por essa seta e continuaria de $d$ até $d$, outro ciclo. Logo ele sobrevive à retirada, e com $(d, r)$ se fecha em um ciclo. Na outra direção, suponha um ciclo no grafo novo. Ele usa $(d, r)$, pelo argumento da forma B. O restante do ciclo é um caminho de $r$ a $d$ feito de setas de $D$ sem $(r, d)$, e portanto diferente da seta direta. $\square$

O programa confere a equivalência em todos os grafos sem ciclos de quatro módulos, com os vértices em uma ordem fixa, que contêm a seta de $r$ a $d$.

```python rodar
from itertools import combinations, product

nos = "rabd"
pares = list(combinations(nos, 2))


def chega(setas, de, para):
    vistos, fila = {de}, [de]
    while fila:
        x = fila.pop()
        for a, b in setas:
            if a == x and b not in vistos:
                vistos.add(b)
                fila.append(b)
    return para in vistos


def tem_ciclo(setas):
    return any(chega(setas, b, a) for a, b in setas)


def conferir():
    total = cria = 0
    for escolha in product([0, 1], repeat=len(pares)):
        setas = {p for p, usa in zip(pares, escolha) if usa}
        if ("r", "d") not in setas:
            continue
        total += 1
        resto = setas - {("r", "d")}
        juntos = resto | {("d", "r")}
        separado = resto | {("d", "k"), ("r", "k")}
        assert tem_ciclo(juntos) == chega(resto, "r", "d")
        assert not tem_ciclo(separado)
        cria += tem_ciclo(juntos)
    return total, cria


total, cria = conferir()
print(f"grafos com a seta r -> d: {total}")
print(f"forma A cria ciclo em {cria}; forma B, em nenhum")
```

Em quase metade dos casos, a forma mais ensinada cria um ciclo. Em um grafo tão pequeno a fração não representa projetos reais, mas o motivo é geral: um segundo caminho é o que falta para fechar a volta. Por isso, antes de colocar o contrato junto da regra, calcule o alcance. Se o detalhe ainda aparecer sem a seta direta, elimine o outro caminho primeiro, ou use um módulo separado.
:::

## Um roteiro de pesquisa pequeno
**Pergunta.** Em projetos Python abertos, o contrato mora com quem usa ou com quem fornece?

**Método.** Escolha 30 projetos com critério escrito antes, por exemplo tamanho e atividade no último ano. Com `ast`, localize classes que herdam de `Protocol` ou de `ABC`. Para cada uma, conte em que pacote ela está, em que pacotes aparece como anotação de parâmetro e em que pacotes há classes que a cumprem. Classifique como "de quem usa", "de quem fornece" ou "separado".

**O que se mede.** A proporção de cada posição e, em uma amostra de 50 contratos, quem fez as cinco últimas alterações.

**Ameaças à validade.** Cumprimento estrutural é invisível para uma busca por nome, então os fornecedores serão subcontados; use um verificador de tipos na amostra para estimar quanto. Pacote é uma aproximação grosseira de equipe. Projetos abertos populares são, em boa parte, bibliotecas, e bibliotecas têm motivo para publicar a interface do lado de quem fornece.

**O que já seria um resultado.** Se quase todos os contratos estiverem com quem fornece, a prática diverge do que esta aula recomenda, e a pergunta seguinte é se isso custa algo.

# lembrar
## Onde pessoas sérias discordam
::: debate O contrato fica com quem usa ou com quem fornece?
**Com quem usa.** É a orientação da linguagem Go, que ainda recomenda não criar interfaces do lado de quem implementa só para facilitar dublês, e devolver tipos concretos para que métodos novos possam ser acrescentados sem quebrar ninguém [@gowiki]. Robinson chega a um lugar parecido nos serviços [@robinson2006].

**Com quem fornece.** É o caminho das bibliotecas com muitos clientes desconhecidos. Quem publica um padrão de acesso a bancos de dados não pode esperar que cada cliente escreva o seu, e o contrato único permite que terceiros forneçam implementações compatíveis.

**Quando cada lado tem razão.** Se quem usa é conhecido e poucos, o contrato de quem usa é menor e mais honesto. Se quem usa é desconhecido e muitos, o contrato de quem fornece vira um padrão, e a regra de cada cliente ainda pode ter o seu, menor, com um adaptador no meio. As duas posições convivem no mesmo sistema. O conflito aparece quando alguém aplica a segunda dentro de um único produto, com um único cliente, e chama isso de inversão.
:::

::: debate Mais interfaces deixam o código melhor?
Stevenson encontrou autores que recomendam escrever pelo menos 80% do código em termos de interfaces, e a formulação de que nenhuma dependência deveria apontar para uma classe concreta [@stevenson2019, p. 16]. Os dados dele, com variação muito grande entre sistemas, levaram à posição contrária: não há proporção ideal, e mais vale olhar as dependências concretas que sobraram do que contar as abstratas [@stevenson2019, p. 142]. A posição desta aula segue a segunda. Pergunte de cada dependência concreta se ela atrapalha alguém, em vez de perseguir um percentual.
:::

## Onde a inversão aparece depois desta aula
A mesma ideia muda de nome conforme a escala. Quando toda a aplicação fala com o mundo por contratos próprios, temos [aula:hexagonal]. Quando a regra de direção vale para camadas inteiras, temos [aula:limpa]. E a escolha do que esconder atrás do contrato, que esta aula tomou como dada, é a decisão discutida em [aula:ocultar]. Quem entende a seta entre dois arquivos já entende as três.

## O que ainda está em aberto
| Pergunta | Como investigar | Dado | Ameaça principal |
|---|---|---|---|
| Inverter reduz o esforço da próxima mudança? | experimento com tarefa real de troca de fornecedor, medindo tempo e erros | duas versões do mesmo código | a tarefa escolhida favorece a versão invertida |
| O benefício percebido vira acerto? | repetir o desenho de Cabral com perguntas de resposta verificável | material aberto do estudo | participantes que reconhecem o princípio |
| De quantas mudanças vem o ganho? | histórico de projetos antes e depois de criar o contrato | commits que tocam regra e detalhe juntos | quem cria contrato também muda outras coisas |
| Dublês gerados por agentes divergem mais do real? | rodar os mesmos testes contra o dublê e contra o serviço | repositórios com os dois | serviços reais que não podem ser chamados |

A segunda linha atende a um pedido explícito dos autores, que chamam por replicações com participantes, objetos e tarefas mais variados [@cabral2024, p. 10]. A quarta parte de um estudo que descreve a frequência dos dublês e deixa a qualidade como implicação a examinar [@hora2026]. As duas primeiras perguntas parecem a mesma e não são: uma mede o que a pessoa faz; a outra, o que ela entende.

**O que mudaria a conclusão desta aula.** Um experimento com tarefas de mudança em que a versão invertida não economizasse tempo nem reduzisse erros, com pessoas experientes e em mais de um sistema, enfraqueceria a recomendação para quase tudo, menos para o teste sem rede, que é uma consequência lógica e não uma média estatística. Um resultado que mostrasse ganho igual com o contrato do lado de quem fornece derrubaria a parte da propriedade, que hoje se apoia em argumento e experiência.

## O que levar para a próxima revisão
Quatro perguntas, em um minuto, diante de qualquer interface nova:

1. Que palavras há nela que só existem por causa deste fornecedor?
2. Quem aprova uma mudança nela?
3. Existe outro caminho da regra até o detalhe?
4. O que ela diz sobre falha?

Se as respostas forem "nenhuma", "quem cuida da regra", "não" e "está escrito", a dependência foi invertida. Se faltar uma, a interface ainda pode ser útil, e o nome certo para ela é outro.
