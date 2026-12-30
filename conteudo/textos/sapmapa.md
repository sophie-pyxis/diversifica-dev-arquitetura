# ideia
## Um nome de fornecedor é um endereço incompleto
Raoni perguntou "qual SAP?" e pareceu brincadeira. Ele fez a pergunta mais séria da reunião. "SAP" é o nome de uma empresa. Debaixo dele cabem produtos de gerações diferentes, vendidos com contratos diferentes e operados por gente diferente.

A segurança da informação teve o mesmo problema antes e o resolveu por escrito. Para saber se uma falha publicada atinge a sua casa, você precisa dizer **exatamente** qual programa tem. O instituto de padrões dos Estados Unidos publicou uma gramática para isso. Um nome completo tem onze atributos: tipo, fabricante, produto, versão, atualização, edição, idioma, edição de mercado, sistema de destino, máquina de destino e um campo livre [@cpe2011, p. 9]. A edição de mercado ficou separada da versão, porque descreve outra coisa: para que tipo de cliente o produto foi ajustado [@cpe2011, p. 13].

Leia a frase de Zuleide com essa gramática. Fabricante: SAP. Os outros dez campos: em branco.

O detalhe mais útil da norma cabe em duas palavras. Um campo sem valor pode querer dizer **qualquer um** ou **não se aplica**, e a gramática proíbe confundir os dois [@cpe2011, p. 10]. O ECC da matriz não tem edição pública nem privada: ali, "não se aplica" é uma resposta. A versão do S/4HANA de Sobral existe, e ninguém a escreveu: ali, o branco é uma dívida. Nas fichas de arquitetura, os dois costumam aparecer como a mesma célula vazia.

::: definicao Sistema SAP identificado
Um sistema SAP está **identificado para desenho** quando estão escritos seis fatos: o **produto** (ECC, S/4HANA), a **edição** (pública, privada, instalação própria), a **versão** (o ano, ou o pacote no ECC), **quem instala** a próxima, a **data** dela e o **fim da manutenção** daquela versão.

Cada fato responde a uma pergunta de desenho. O que posso mudar? Quem muda sem me perguntar? Quando preciso testar? Até quando alguém conserta?

A definição é desta aula. A norma de nomes cobre os três primeiros fatos. Os outros três vêm do contrato e do calendário.
:::

## O mesmo sistema tem um nome no contrato, outro no folheto e outro na tela
Ofélia leu "RISE" e achou que a empresa tinha comprado um quarto sistema. Ela leu certo. O papel é que mistura três vocabulários.

```svg alt="Três linhas de nomes: no contrato GROW e RISE; no folheto SAP Cloud ERP e SAP Cloud ERP Private; no desenho S/4HANA edição pública e S/4HANA edição privada" legenda="Desça por uma coluna. O mesmo sistema troca de nome duas vezes antes de chegar ao diagrama. Tradução publicada pela SAP, lida em dezembro de 2026."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="8" y="50" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">contrato</text><rect x="104" y="16" width="138" height="56" rx="6" fill="#2a1f3d" stroke="#c084fc" stroke-width="2"/><text x="173" y="49" font-size="15" fill="#e6edf3" text-anchor="middle">GROW with SAP</text><path d="M173 74V90" stroke="#94a3b8" stroke-width="2.5"/><path d="M173 96l-6-9h12z" fill="#94a3b8"/><rect x="254" y="16" width="138" height="56" rx="6" fill="#2a1f3d" stroke="#c084fc" stroke-width="2"/><text x="323" y="49" font-size="15" fill="#e6edf3" text-anchor="middle">RISE with SAP</text><path d="M323 74V90" stroke="#94a3b8" stroke-width="2.5"/><path d="M323 96l-6-9h12z" fill="#94a3b8"/><text x="8" y="132" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">folheto</text><rect x="104" y="98" width="138" height="56" rx="6" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="173" y="131" font-size="15" fill="#e6edf3" text-anchor="middle">SAP Cloud ERP</text><path d="M173 156V172" stroke="#94a3b8" stroke-width="2.5"/><path d="M173 178l-6-9h12z" fill="#94a3b8"/><rect x="254" y="98" width="138" height="56" rx="6" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="323" y="122" font-size="15" fill="#e6edf3" text-anchor="middle">SAP Cloud</text><text x="323" y="142" font-size="15" fill="#e6edf3" text-anchor="middle">ERP Private</text><path d="M323 156V172" stroke="#94a3b8" stroke-width="2.5"/><path d="M323 178l-6-9h12z" fill="#94a3b8"/><text x="8" y="214" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">desenho</text><rect x="104" y="180" width="138" height="56" rx="6" fill="#14302a" stroke="#34d399" stroke-width="2"/><text x="173" y="204" font-size="15" fill="#e6edf3" text-anchor="middle">S/4HANA</text><text x="173" y="224" font-size="15" fill="#e6edf3" text-anchor="middle">edição pública</text><rect x="254" y="180" width="138" height="56" rx="6" fill="#14302a" stroke="#34d399" stroke-width="2"/><text x="323" y="204" font-size="15" fill="#e6edf3" text-anchor="middle">S/4HANA</text><text x="323" y="224" font-size="15" fill="#e6edf3" text-anchor="middle">edição privada</text><text x="200" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">só a linha de baixo diz quem marca a data</text></svg>
```

O material de treinamento da própria SAP traz a tradução em uma tabela [@sapcamadas]. **GROW with SAP** é o pacote de venda que leva ao *SAP Cloud ERP*, nome de divulgação da edição pública. **RISE with SAP** é o pacote que leva ao *SAP Cloud ERP Private*, a edição privada. O mesmo material avisa que *SAP Cloud ERP*, sem mais nada, também serve de guarda-chuva para as duas. Então o nome mais novo é também o mais ambíguo.

Há uma segunda armadilha, que a tabela não mostra. Documentos da SAP de 2026 citam ainda um **SAP ERP, private edition**: o ECC, da geração anterior, rodando em nuvem privada [@sap2031; @sapcompat, lâmina 5]. "Fomos para a nuvem privada" não prova que a empresa saiu do ECC. Pergunte.

Por que um fornecedor troca tanto de nome? Não encontramos estudo sobre este caso, e a resposta mais simples é que nomes de venda servem à venda. O que interessa ao desenho é a regra: **pacote e marca vão para a coluna do contrato; na caixa do diagrama entra o nome técnico**.

## A edição diz quem decide o que o contrato não previu
A parte curta explica a edição pelo calendário. Há uma explicação mais funda, e ela vem da economia dos contratos.

Nenhum contrato prevê tudo. Oliver Hart e Sanford Grossman perguntaram quem decide sobre o que ficou de fora. Deram a isso o nome de **direito residual de controle** e propuseram que ser dono de uma coisa é ter esse direito: decidir sobre o uso dela em tudo o que o contrato não disse [@hart2016, p. 373].

Aplique às três casas. A leitura é da aula; Hart não falava de ERP.

| Surgiu algo que ninguém previu | Edição pública | Edição privada | Instalação própria |
|---|---|---|---|
| Um campo muda de lugar na versão nova | a SAP decide e avisa | a empresa vê antes de marcar o dia | a empresa decide se instala |
| A fábrica precisa parar a atualização em plena safra | a data não é dela | ela remarca, dentro do prazo | ela não marca |
| O sistema fica dez anos sem atualizar | não acontece | sai do contrato | é permitido, e o risco é dela |

A pergunta "qual edição?" quer dizer, então: **quem fica com a palavra final quando acontecer o que não está escrito?** Hart acrescenta um ponto que muda a conversa de compra. Controle é como qualquer outro bem: às vezes o melhor é uma parte ter todo ele, e às vezes é dividir [@hart2016, p. 373]. Ficar com a decisão custa caro a quem não tem gente para exercê-la. Uma empresa que "manda no próprio sistema" e nunca o atualiza ficou com o direito e abriu mão do uso.

## Por que a edição pública não tem botão de adiar
Marisol disse que não recebe um botão de adiar para o ano que vem. Isso parece má vontade. É arquitetura.

O material da SAP explica que os nomes técnicos separam dois arranjos: muitos clientes no mesmo ambiente, ou um cliente por ambiente [@sapcamadas]. O primeiro se chama **multilocação**. Uma equipe de pesquisa da universidade de Delft ajudou um fabricante holandês de sistemas de gestão a passar um produto de um arranjo para o outro, e descreveu o que muda. Quem fornece implanta **uma** instância, em vez de centenas ou milhares. Em troca, o cliente deixa de ter um ramo próprio do programa: o que é diferente precisa caber em configuração [@bezemer2010, p. 1 e 2 do artigo].

Junte as duas frases. Se a instância é uma só, a versão também é. Um botão de adiar para a Jurema obrigaria o fornecedor a manter duas, e o segundo cliente pediria a terceira. A data única e o limite para mexer no padrão são **a mesma decisão**, vista de dois lados. Quem negocia "queremos a pública, mas com a nossa data" está pedindo outro produto.

Isso também mostra de onde vem o preço menor. A economia nasce justamente do que incomoda.

## Existem três relógios, e o do produto é o mais enganador
A régua da parte curta mostra o compromisso da SAP com o S/4HANA até o fim de 2040. Leia de novo o que foi prometido. O anúncio de 2022 explica: até 2040, haverá **ao menos uma versão** do S/4HANA em manutenção [@sapritmo2022]. A promessa é da linha. Cada versão tem o seu próprio fim.

```svg alt="Barras de manutenção padrão: ECC com pacotes 0 a 5 e S/4HANA 2020 até o fim de 2025; S/4HANA 2021 até o fim de 2026; ECC com pacotes 6 a 8 e S/4HANA 2022 até o fim de 2027; S/4HANA 2023 até o fim de 2030; S/4HANA 2025 até o fim de 2032" legenda="Cada barra termina em 31 de dezembro, encostada na marca do ano seguinte. As vermelhas já acabaram na data da linha amarela. Duas delas são do produto novo."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><path d="M152 34V262" stroke="#334155" stroke-width="1.5"/><text x="152" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">2026</text><path d="M220 34V262" stroke="#334155" stroke-width="1.5"/><text x="220" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">2028</text><path d="M288 34V262" stroke="#334155" stroke-width="1.5"/><text x="288" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">2030</text><path d="M356 34V262" stroke="#334155" stroke-width="1.5"/><text x="356" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">2032</text><text x="110" y="57" font-size="15" fill="#e6edf3" text-anchor="end">ECC, pac. 0 a 5</text><rect x="118" y="42" width="34" height="20" rx="6" fill="#fb8b8b"/><text x="110" y="88" font-size="15" fill="#e6edf3" text-anchor="end">ECC, pac. 6 a 8</text><rect x="118" y="73" width="102" height="20" rx="6" fill="#6aaeff"/><text x="110" y="119" font-size="15" fill="#e6edf3" text-anchor="end">S/4HANA 2020</text><rect x="118" y="104" width="34" height="20" rx="6" fill="#fb8b8b"/><text x="110" y="150" font-size="15" fill="#e6edf3" text-anchor="end">S/4HANA 2021</text><rect x="118" y="135" width="68" height="20" rx="6" fill="#fb8b8b"/><text x="110" y="181" font-size="15" fill="#e6edf3" text-anchor="end">S/4HANA 2022</text><rect x="118" y="166" width="102" height="20" rx="6" fill="#6aaeff"/><text x="110" y="212" font-size="15" fill="#e6edf3" text-anchor="end">S/4HANA 2023</text><rect x="118" y="197" width="204" height="20" rx="6" fill="#34d399"/><text x="110" y="243" font-size="15" fill="#e6edf3" text-anchor="end">S/4HANA 2025</text><rect x="145.2" y="228" width="244.8" height="20" rx="6" fill="#34d399"/><path d="M187.0 30V262" stroke="#facc15" stroke-width="3"/><text x="187.02" y="22" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">10 de janeiro de 2027</text></svg>
```

Os três relógios são estes.

**O da linha.** É o que vai para a apresentação da diretoria. Diz que a escolha não é um beco.

**O da versão.** Até a versão 2022, eram cinco anos de manutenção padrão. A partir da 2023, são sete [@sapritmo2022]. É o relógio que decide se um erro grave recebe conserto.

**O do direito de uso.** É o menos conhecido. Algumas funções do ECC foram levadas ao S/4HANA dentro de *pacotes de compatibilidade*, por tempo limitado. Quando esse prazo acaba, expira o **direito de usar**, e não só a manutenção [@sapcompat, lâmina 3]. Na apresentação de fevereiro de 2026, o prazo era 31 de maio de 2026 para a maior parte dessas funções em instalação própria, com exceções até 2030, e o fim de 2030 nos contratos de nuvem [@sapcompat, lâminas 6 e 7]. Uma empresa pode estar no produto novo, em versão mantida, usando uma função que já não tem licença para usar.

Repare no que isso faz com a frase "estamos no S/4HANA, então estamos bem". Ela responde ao primeiro relógio e cala sobre os outros dois.

## Três tradições respondem à mesma pergunta de jeitos diferentes
"O que é este sistema?" tem três respostas sérias, e cada uma vê o que as outras perdem.

**A da identificação** pergunta o nome completo. Vem da segurança e da gestão de licenças. Ganha em precisão: duas pessoas que preenchem os mesmos campos falam da mesma coisa. Perde o poder: a norma de nomes proíbe até guardar nela dados de uma instalação particular [@cpe2011, p. 13], e é na instalação que a vida acontece.

**A da economia dos contratos** pergunta quem decide no silêncio do papel. Explica por que duas empresas com o mesmo programa vivem situações opostas. Perde a história: supõe partes que sabem o que assinaram.

**A dos estudos sociais da tecnologia** pergunta o que as pessoas em volta acreditam que dá para fazer. Cadili e Whitley trabalham aqui, e a parte "Preveja" conta o caso deles. Explica por que o mesmo produto parece rígido em um lugar e flexível em outro. Perde a medida: a crença de que algo muda não faz a SAP mudar a data.

A ficha desta aula junta as três: nome, controle e vizinhança. Se você só puder levar uma pergunta para a primeira reunião, leve a segunda. **Quem decide o dia da próxima versão** costuma revelar as outras duas.

## O que fica com as aulas vizinhas
[aula:trocaversao] compara as saídas quando o suporte acaba. [aula:nucleo] trata de configurar, estender ou mudar. [aula:saplimpo] dá nota às extensões. [aula:lockin] discute o aprisionamento ao fornecedor. Esta aula fica com o passo que vem antes de todas: **saber diante de qual sistema você está, e provar**.

# imagine
## O que a rede de descanso mostra e o que ela esconde
A analogia acerta no essencial. O gancho é igual, e o que muda é quem pode furar a parede e quando ela será refeita. Ela também acerta em um ponto que passa despercebido: a dona da casa própria tem a maior liberdade e ninguém para avisar do telhado.

Ela engana em três lugares.

**No hotel, a reforma melhora o quarto.** No sistema, a versão nova pode melhorar o conjunto e piorar justamente o seu canto. A etiqueta de Zuleide não ganha nada quando o campo muda de lugar.

**Na casa alugada, há uma parede por vez.** No sistema, as paredes se tocam. Um furo na expedição pode aparecer no faturamento, porque as áreas usam os mesmos registros. [aula:erpcrm] mostra quais.

**Quem mora em um lugar não mora nos outros dois.** A Jurema mora nos três ao mesmo tempo, e isso é comum. Em janeiro de 2026, a associação de usuários de língua alemã perguntou aos seus membros quais ERPs da SAP eles usam. Deu 56% em S/4HANA próprio, 54% em ECC ou gerações anteriores, 17% na edição privada e 5% na pública [@dsag2026].

Some: 132%. As respostas se sobrepõem, porque a mesma empresa marca mais de uma. Se todas usam ao menos uma das quatro, a média é de **1,32 sistema por empresa que respondeu**. É uma associação de clientes, com 2026 mais comparável a 2024 do que a 2025, porque a forma de coletar mudou [@dsag2026]. Ela não representa o Brasil. Serve para derrubar a ideia de que "qual SAP a empresa tem?" pede uma resposta só.

A analogia deixa de fora a pessoa que trabalha no hotel. Alguém recebe o aviso da reforma, muda os hóspedes de quarto e confere os ganchos um a um. Na Jurema, essa pessoa é Marisol, e ela volta nesta aula com uma conta na mão.

# preveja
## Doze versões assustam mais do que três. Deveriam?
Quase todo mundo olha para o doze e pensa: quatro vezes mais versões, quatro vezes mais risco. A conta merece um pouco de calma.

Suponha que a cada semestre a SAP mude o produto e que a mudança de um semestre tenha chance $q$ de quebrar a etiqueta. Suponha que um semestre não influencie o outro. Em seis anos há doze semestres de mudança, **nos três lugares**. A edição pública entrega a mudança em doze parcelas. A privada junta quatro semestres em cada uma das três.

A chance de a etiqueta quebrar ao menos uma vez em seis anos é a mesma:

$$ 1-(1-q)^{12} = 1-\left[(1-q)^{4}\right]^{3} $$

Com $q = 5\%$, dá 46% nos dois casos. **A frequência não muda o tanto de mudança; muda o tamanho de cada mordida.** O que as doze versões cobram a mais é trabalho com data: doze vezes alguém precisa separar os dias, montar o teste e olhar o resultado.

A conta depende de uma hipótese forte: que a edição privada receba, no fim, as mesmas mudanças que a pública. Ela falha de dois jeitos. As duas têm conteúdos diferentes, e a pública tem menos portas para o tipo de alteração que costuma quebrar. E quatro semestres de mudança juntos podem se atrapalhar entre si. A parte "Veja acontecer" põe número nesse segundo efeito.

## O primeiro palpite sobre o que vai vencer costuma estar errado
Faça o teste com colegas. É 10 de janeiro de 2027. Qual destes sistemas já está **fora** da manutenção padrão: um ECC 6.0 com pacote de melhorias 8 ou um S/4HANA 2021?

O palpite natural é "o ECC, claro, é o antigo". O programa abaixo aplica as regras anunciadas pela SAP. Para o ECC, a manutenção dos pacotes 6 a 8 vai até o fim de 2027, e a dos pacotes 0 a 5 parou no fim de 2025 [@sapcompat, lâmina 5]. Para o S/4HANA, são cinco anos até a versão 2022 e sete a partir da 2023 [@sapritmo2022].

```python rodar
from datetime import date

HOJE = date(2027, 1, 10)


def fim(ano):
    # regra anunciada em 2022: 5 anos antes da 2023, 7 depois
    return ano + (7 if ano >= 2023 else 5)


fichas = [("ECC 6.0, pacotes 0 a 5", 2025), ("ECC 6.0, pacotes 6 a 8", 2027)]
for ano in (2020, 2021, 2022, 2023, 2025):
    fichas.append((f"S/4HANA {ano}", fim(ano)))

print("Em 10/01/2027, manutenção padrão:")
for nome, ano in fichas:
    dias = (date(ano, 12, 31) - HOJE).days
    if dias < 0:
        texto = f"acabou há {-dias} dias"
    else:
        texto = f"faltam {dias} dias"
    print(f"{nome:<23} fim de {ano}  {texto}")
```

O produto antigo ainda tem um ano pela frente. O "novo", na versão 2021, acabou há dez dias. A versão 2020 acabou junto com o ECC de pacote baixo.

O motivo do palpite errado é conhecido de quem estuda julgamento: respondemos à pergunta mais fácil. "Qual é o mais velho?" tem resposta imediata. "Qual está sem manutenção?" exige ir buscar a versão. A palavra "antigo" descreve a geração do produto; a manutenção corre por versão. Dizer que esse é o mecanismo aqui é leitura da aula. Não encontramos estudo que o tenha medido com sistemas de gestão.

## A resposta "depende da edição" chega cedo demais
Existe um erro oposto, de quem já aprendeu a lição. A pessoa decora: pública é rígida, privada é flexível. E para de perguntar.

Sarah Cadili e Edgar Whitley acompanharam uma decisão assim por dentro. O departamento central de contabilidade de uma multinacional, com o nome trocado para Petrolco, precisava adotar o SAP hospedado em outra unidade do grupo. Havia duas candidatas, uma nos Estados Unidos e outra na Europa. **O produto era o mesmo.** A equipe do projeto via a instalação americana como rígida e a europeia como aberta [@cadili2005, p. 180 a 183].

Por quê? A americana atendia muitas unidades havia anos, e mexer nela incomodava todo mundo. A europeia ainda nem tinha entrado em operação. Os autores notam que as duas cumpriam a maior parte dos requisitos, segundo a liderança técnica do projeto, e que a equipe estava igualmente longe da configuração de ambas [@cadili2005, p. 182]. A diferença de flexibilidade vinha da **rede de gente em volta**: quantas unidades já dependiam daquele arranjo e quanto espaço para negociar cada uma oferecia.

É um caso só, na fase inicial, e a decisão ainda não tinha sido tomada quando o artigo foi escrito. Ele não prova que edição não importa. Sugere que a edição diz o que é permitido, e a vizinhança diz o que é possível. Na ficha de um sistema, vale uma linha a mais: *quem mais depende deste ambiente, e quem precisa concordar com uma mudança nele*.

# rodar
## Cada frase de corredor elimina alguns sistemas, e nenhuma elimina todos
Volte ao começo da conversa. Zuleide diz "SAP", Tadeu diz "a máquina é nossa", Marisol diz "chega em agosto". Raoni escuta como quem joga um jogo de adivinhação: a cada pista, risca o que não combina.

O programa faz o mesmo com cinco arranjos possíveis. Ele simplifica: cada arranjo tem três marcas no máximo. Uma frase só deixa vivos os arranjos que têm todas as marcas dela.

```python rodar
sistemas = {
    "ECC em casa": {"ecc", "casa"},
    "ECC, nuvem privada": {"ecc", "nuvem"},
    "S/4HANA em casa": {"s4", "casa"},
    "S/4HANA, privada": {"s4", "nuvem"},
    "S/4HANA, pública": {"s4", "nuvem", "agosto"},
}
frases = [
    ("A gente usa SAP", set()),
    ("É S/4HANA", {"s4"}),
    ("O servidor fica na sala", {"casa"}),
    ("É S/4HANA e fica na nuvem", {"s4", "nuvem"}),
    ("Em agosto a SAP instala a nova", {"agosto"}),
]


def cabem(pistas):
    return [n for n, tem in sistemas.items() if pistas <= tem]


for frase, pistas in frases:
    restam = cabem(pistas)
    print(f"{frase}: {len(restam)} de 5")
    if len(restam) < 3:
        print("   ", " ou ".join(restam))
```

"A gente usa SAP" não elimina nada. É por isso que a frase soa verdadeira e não ajuda. "É S/4HANA" deixa três. O mês de agosto deixa um, e ele chegou pela boca de quem **vive** o calendário, e não de quem assinou o contrato.

```svg alt="Quatro frases em sequência deixam cinco, três, dois e um arranjo possível" legenda="Leia de cima para baixo. A primeira frase não apaga nenhum quadrado, e é ela que abre esta história."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="14" y="32" font-size="16" fill="#e6edf3" text-anchor="start">"A gente usa SAP"</text><rect x="236" y="16" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="268" y="16" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="300" y="16" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="332" y="16" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="364" y="16" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M24 40v14" stroke="#94a3b8" stroke-width="2.5"/><path d="M24 60l-6-8h12z" fill="#94a3b8"/><text x="14" y="84" font-size="16" fill="#e6edf3" text-anchor="start">"É S/4HANA"</text><rect x="236" y="68" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="268" y="68" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="300" y="68" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="332" y="68" width="26" height="26" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="364" y="68" width="26" height="26" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><path d="M24 92v14" stroke="#94a3b8" stroke-width="2.5"/><path d="M24 112l-6-8h12z" fill="#94a3b8"/><text x="14" y="136" font-size="16" fill="#e6edf3" text-anchor="start">"e fica na nuvem"</text><rect x="236" y="120" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="268" y="120" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="300" y="120" width="26" height="26" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="332" y="120" width="26" height="26" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="364" y="120" width="26" height="26" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><path d="M24 144v14" stroke="#94a3b8" stroke-width="2.5"/><path d="M24 164l-6-8h12z" fill="#94a3b8"/><text x="14" y="188" font-size="16" fill="#e6edf3" text-anchor="start">"a nova chega em agosto"</text><rect x="236" y="172" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="268" y="172" width="26" height="26" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="300" y="172" width="26" height="26" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="332" y="172" width="26" height="26" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="364" y="172" width="26" height="26" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="200" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">quadrados cheios: arranjos ainda possíveis</text></svg>
```

Existe um limite inferior para esse jogo. Cada pergunta de sim ou não divide os candidatos em dois grupos. Com cinco candidatos, duas perguntas distinguem no máximo quatro. São precisas **três**. O exercício 5 pede a prova e uma boa sequência.

Só que o jogo real tem uma regra a mais: as pessoas podem estar erradas. Quem ouviu "nuvem" em uma apresentação pode repetir a palavra para um ECC hospedado fora. Por isso a ficha pede duas coisas diferentes: a **pista**, que veio de uma pessoa, e a **prova**, que veio do contrato ou da tela de versão do próprio sistema. Pista serve para começar o desenho. Prova serve para aprovar.

## Atualizar sempre ou de vez em quando: uma curva com fundo
A segunda pergunta da conversa é a de Tadeu: "então não é melhor juntar tudo e testar uma vez só?". Às vezes é. Dá para dizer quando.

Chame de $T$ o número de semestres entre duas atualizações. Cada atualização tem uma parte **fixa**, de $F$ dias: reservar gente, copiar dados, montar o ambiente, escrever o relatório. E tem uma parte que cresce com o tanto de mudança acumulada, $a\,T^k$. O expoente $k$ é a pergunta importante. Se $k = 1$, dois semestres juntos dão o dobro do trabalho de um. Se $k > 1$, dão mais que o dobro, porque as mudanças se atrapalham: quando a etiqueta falha, há mais suspeitos.

O custo por semestre é

$$ C(T) = \frac{F + a\,T^{k}}{T} $$

Com $F = 6$ e $a = 2$, uma versão por semestre custa os 8 dias da parte curta. O programa compara três ritmos: o da pública, um salto a cada dois anos e o limite de sete anos da edição privada. O resultado está em dias de teste por ano, com números inventados.

```python rodar
FIXO = 6  # dias gastos em qualquer atualização
MUDANCA = 2  # dias por um semestre de mudança acumulada


def por_ano(semestres, k):
    salto = FIXO + MUDANCA * semestres**k
    return 2 * salto / semestres


print("k     público  privado  no limite  menor custo")
for k in (1.0, 1.2, 1.5, 2.0):
    v = [por_ano(s, k) for s in (1, 4, 14)]
    if k > 1:
        melhor = (FIXO / (MUDANCA * (k - 1))) ** (1 / k)
        onde = f"{melhor / 2:.1f} anos"
    else:
        onde = "nunca: adiar"
    print(f"{k:<6}{v[0]:>6.1f}{v[1]:>9.1f}{v[2]:>11.1f}  {onde}")
```

```svg alt="Três curvas de custo por ano conforme o intervalo entre atualizações: com k igual a 1 a curva só desce; com 1,5 desce até cerca de um ano e oito meses e sobe devagar; com 2 desce até perto de um ano e sobe depressa" legenda="Siga cada linha da esquerda para a direita e ache o ponto mais baixo. Se a mudança acumulada se atrapalha, esperar deixa de ser de graça. Números inventados."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M44 214H384M44 214V24" stroke="#64748b" stroke-width="2" fill="none"/><text x="38" y="173" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><path d="M44 168.0H384" stroke="#1f2937" stroke-width="1"/><text x="38" y="127" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><path d="M44 122.0H384" stroke="#1f2937" stroke-width="1"/><text x="38" y="81" font-size="15" fill="#a9b7c6" text-anchor="end">30</text><path d="M44 76.0H384" stroke="#1f2937" stroke-width="1"/><text x="38" y="35" font-size="15" fill="#a9b7c6" text-anchor="end">40</text><path d="M44 30.0H384" stroke="#1f2937" stroke-width="1"/><text x="92" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="140" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="188" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="236" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="284" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="332" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="380" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">7</text><path d="M68.0 140.4 L72.8 149.6 L77.6 156.2 L82.4 161.1 L87.2 164.9 L92.0 168.0 L96.8 170.5 L101.6 172.6 L106.4 174.4 L111.2 175.9 L116.0 177.2 L120.8 178.3 L125.6 179.4 L130.4 180.3 L135.2 181.1 L140.0 181.8 L144.8 182.5 L149.6 183.1 L154.4 183.6 L159.2 184.1 L164.0 184.6 L168.8 185.0 L173.6 185.4 L178.4 185.7 L183.2 186.1 L188.0 186.4 L192.8 186.7 L197.6 187.0 L202.4 187.2 L207.2 187.5 L212.0 187.7 L216.8 187.9 L221.6 188.1 L226.4 188.3 L231.2 188.5 L236.0 188.7 L240.8 188.9 L245.6 189.0 L250.4 189.2 L255.2 189.3 L260.0 189.5 L264.8 189.6 L269.6 189.7 L274.4 189.8 L279.2 190.0 L284.0 190.1 L288.8 190.2 L293.6 190.3 L298.4 190.4 L303.2 190.5 L308.0 190.6 L312.8 190.7 L317.6 190.8 L322.4 190.8 L327.2 190.9 L332.0 191.0 L336.8 191.1 L341.6 191.1 L346.4 191.2 L351.2 191.3 L356.0 191.4 L360.8 191.4 L365.6 191.5 L370.4 191.5 L375.2 191.6 L380.0 191.7" fill="none" stroke="#6aaeff" stroke-width="3.5"/><text x="330" y="184" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">k = 1</text><path d="M68.0 140.4 L72.8 147.8 L77.6 152.8 L82.4 156.2 L87.2 158.6 L92.0 160.4 L96.8 161.6 L101.6 162.5 L106.4 163.1 L111.2 163.5 L116.0 163.7 L120.8 163.8 L125.6 163.8 L130.4 163.8 L135.2 163.6 L140.0 163.4 L144.8 163.1 L149.6 162.9 L154.4 162.5 L159.2 162.2 L164.0 161.8 L168.8 161.4 L173.6 161.0 L178.4 160.6 L183.2 160.2 L188.0 159.7 L192.8 159.3 L197.6 158.8 L202.4 158.4 L207.2 157.9 L212.0 157.4 L216.8 157.0 L221.6 156.5 L226.4 156.0 L231.2 155.5 L236.0 155.1 L240.8 154.6 L245.6 154.1 L250.4 153.6 L255.2 153.1 L260.0 152.7 L264.8 152.2 L269.6 151.7 L274.4 151.2 L279.2 150.8 L284.0 150.3 L288.8 149.8 L293.6 149.4 L298.4 148.9 L303.2 148.4 L308.0 148.0 L312.8 147.5 L317.6 147.0 L322.4 146.6 L327.2 146.1 L332.0 145.7 L336.8 145.2 L341.6 144.8 L346.4 144.3 L351.2 143.9 L356.0 143.4 L360.8 143.0 L365.6 142.5 L370.4 142.1 L375.2 141.6 L380.0 141.2" fill="none" stroke="#facc15" stroke-width="3.5" stroke-dasharray="9 5"/><text x="330" y="122" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">k = 1,5</text><path d="M68.0 140.4 L72.8 145.9 L77.6 148.8 L82.4 150.1 L87.2 150.2 L92.0 149.6 L96.8 148.4 L101.6 146.8 L106.4 144.9 L111.2 142.8 L116.0 140.4 L120.8 137.9 L125.6 135.2 L130.4 132.4 L135.2 129.6 L140.0 126.6 L144.8 123.6 L149.6 120.5 L154.4 117.4 L159.2 114.2 L164.0 111.0 L168.8 107.7 L173.6 104.4 L178.4 101.1 L183.2 97.8 L188.0 94.4 L192.8 91.0 L197.6 87.6 L202.4 84.2 L207.2 80.8 L212.0 77.3 L216.8 73.9 L221.6 70.4 L226.4 66.9 L231.2 63.4 L236.0 59.9 L240.8 56.4 L245.6 52.9 L250.4 49.3 L255.2 45.8 L260.0 42.3 L264.8 38.7 L269.6 35.2 L274.4 31.6 L279.2 28.0" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="3 4"/><text x="206" y="42" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">k = 2</text><text x="52" y="20" font-size="15" fill="#a9b7c6" text-anchor="start">dias de teste por ano</text><text x="214" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">anos entre duas atualizações</text></svg>
```

Leia as linhas de cima para baixo. Com $k = 1$, adiar sempre compensa, e a edição pública parece um castigo. Com $k = 1{,}5$, o melhor é saltar a cada ano e oito meses, e esperar sete anos custa tanto quanto seguir a pública. Com $k = 2$, os sete anos custam **57 dias por ano**, e o melhor ritmo fica perto de um ano.

**A discussão entre "sempre em dia" e "quando der" é uma discussão sobre $k$**, e quase ninguém diz qual é o seu. Tadeu fala como se $k$ fosse 1. O material do fornecedor fala como se fosse bem maior. Nenhum dos dois mediu.

E dá para medir em casa. Anote, em cada atualização, quantos semestres ela juntou e quantos dias tomou, separando a parte fixa. Com quatro ou cinco registros já se vê se a curva entorta. Não encontramos estudo que publique esse expoente para sistemas de gestão. A forma da função é da aula, e os 4 dias por ano da parte curta usam a hipótese mais otimista, a de que o tamanho da mudança não pesa nada ($a = 0$, com $F = 8$).

## O calendário da edição pública, visto de dentro
O material de treinamento da SAP descreve o que acontece em cada fevereiro e agosto [@saplancar]. Seis semanas antes, chega um aviso por e-mail. Primeiro muda o **sistema de teste**. Três semanas depois, mudam o de desenvolvimento e o de produção.

Então a janela de Marisol não tem seis meses. Tem **três semanas**.

Três detalhes do mesmo material mudam o desenho da etiqueta. As melhorias de funções que a empresa já usa chegam sozinhas; processos inteiramente novos só entram se ela ligar. Muitas funções, uma vez ativadas, **não podem ser desligadas**. E uma extensão feita na versão anterior pode não ser aceita por um sistema já atualizado, enquanto os ambientes estão em versões diferentes.

O código da versão carrega a data. 2708, por exemplo, quer dizer agosto de 2027 [@saplancar]. Um contrato, um aviso ou uma tela que traga "2702" já responde a duas perguntas da ficha.

### A conta que Marisol levou para a reunião
"Dezesseis dias por ano" parece pouco para uma empresa inteira. Marisol pediu dois minutos e escreveu no quadro.

Dos 8 dias de cada versão, 5 são da expedição de Santiago, 2 da informática e 1 da arquitetura. A expedição tem quatro pessoas. Em fevereiro, duas estão de férias. Sobram duas pessoas por 15 dias úteis, **30 dias de gente**. Os 5 dias de teste tomam **17%** disso, bem na hora em que há menos mãos para embalar.

"No relatório de vocês, a edição pública custa 16 dias por ano. Na minha doca, custa um sexto de fevereiro. É o mesmo número."

Raoni tinha apresentado a média da empresa. A média estava certa e apagava duas coisas: **de quem** eram os dias e **quando** caíam. O caso é inventado; a conta você refaz com a sua equipe.

O que mudou depois? A matriz passou a mandar uma pessoa por três dias em cada janela, e a lista de testes caiu de 20 para 12 etiquetas. O preço disso é real: a pessoa da matriz perde seis dias por ano no próprio trabalho, e algumas combinações deixam de ser testadas. Marisol escreveu quais.

### Quais doze?
As vinte antigas tinham sido escolhidas por hábito: as que mais saem. Isso testa muito o comum e pouco o encontro de duas coisas raras.

O instituto de padrões dos Estados Unidos estudou o que dispara falhas em programas. Em um conjunto de falhas de um sistema da NASA, 67% apareciam com **um** valor errado sozinho, e 93% com no máximo **dois** juntos [@nist2010, p. 5]. Daí uma regra prática: garanta que todo **par** de valores apareça em algum teste.

A etiqueta da Jurema depende de quatro coisas. O programa monta a lista mais curta que consegue, uma etiqueta por vez, escolhendo sempre a que cobre mais pares ainda não vistos.

```python rodar
from itertools import combinations, product

fatores = {
    "rolo": ["algodão", "lona", "malha"],
    "impressora": ["velha", "nova"],
    "destino": ["Chile", "exportação"],
    "lote": ["curto", "longo"],
}


def pares(caso):
    return set(combinations(enumerate(caso), 2))


todos = list(product(*fatores.values()))
falta = set().union(*(pares(c) for c in todos))
print(len(todos), "etiquetas possíveis,", len(falta), "pares")

escolhidas = []
while falta:
    melhor = max(todos, key=lambda c: len(pares(c) & falta))
    escolhidas.append(melhor)
    falta -= pares(melhor)
    print(" + ".join(melhor), "| faltam", len(falta))
```

**Seis etiquetas cobrem todos os pares de vinte e quatro combinações.** Menos que seis é impossível: há três tipos de rolo e duas impressoras, e cada um dos seis encontros pede uma etiqueta própria. Marisol ficou com essas seis e mais as seis que saem todo dia.

O limite está na própria fonte: sobraram 7% das falhas, que pediam três ou mais condições juntas. E a técnica só enxerga os fatores que alguém lembrou de listar. Quem embala lembra de um quinto, a umidade do papel, que a arquitetura nunca escreveria.

# linhas
## Linha 1: dentro do nome ECC há um número que decide tudo
"SAP ECC, instalado em 2009" esconde uma informação de um dígito. O ECC 6.0 recebeu **pacotes de melhorias**, numerados até 8; o zero quer dizer nenhum. Pela régua que a SAP publicou em 2026, os pacotes 0 a 5 perderam a manutenção padrão no fim de 2025. Os pacotes 6 a 8 vão até o fim de 2027 e podem comprar manutenção estendida até o fim de 2030 [@sapcompat, lâmina 5].

A manutenção estendida custa, segundo o anúncio de 2020, **dois pontos percentuais** a mais sobre a base de manutenção. Quem não a contrata cai em uma manutenção específica, que trata de problemas já conhecidos, pelo mesmo preço de antes [@sapnews2020].

Em outubro de 2026, a SAP acrescentou um fato que muita ficha não registra: o **banco de dados embaixo**. Para o ECC sobre banco de terceiros, os acordos de suporte e revenda terminam no fim de 2030. Depois disso, as ferramentas para converter esse sistema para o S/4HANA deixam de estar disponíveis, e o caminho apoiado passa a ser a implantação nova [@sap2031]. Uma linha a mais na ficha, "banco: qual?", separa quem ainda tem duas saídas de quem terá uma.

A comparação das saídas é assunto de [aula:trocaversao]. Aqui interessa o efeito sobre a leitura: a matriz da Jurema ainda não está identificada. Faltam o pacote e o banco.

## Linha 2: "a SAP instala" é uma frase sobre quem carrega o teste
Na edição pública, o trabalho de instalar saiu da empresa. O de **conferir** ficou. A economia dos contratos ajuda a ver a troca: a empresa entregou o direito de escolher a data e recebeu de volta a obrigação de estar pronta nela.

A troca pode ser ótima. A empresa que não tem equipe para operar um ERP ganha uma operação profissional. O erro está em registrar o ganho e esquecer a obrigação. Na ficha, a linha "quem instala: a SAP" pede sempre a companheira: **"quem confere: nome, e quantos dias"**.

## Linha 3: o prazo de sete anos não vale para todas
Aqui a parte curta simplifica. Os sete anos valem para as versões a partir da 2023. O S/4HANA de Sobral foi instalado há alguns anos. Raoni pede a versão, e Tadeu lê na tela: **2021**.

Volte à saída do programa em "Preveja". A manutenção padrão da versão 2021 acabou em 31 de dezembro de 2026. A conversa acontece em 10 de janeiro.

O contrato da edição privada pede que a empresa fique dentro da manutenção padrão [@sapcamadas]. Sobral saiu dela há dez dias. Enquanto a sala inteira se preocupava com o ECC da matriz, o sistema moderno era o que estava em falta. O que isso significa na prática depende do contrato, e é conversa para hoje, com a operadora e com o jurídico.

Ninguém escondeu nada. A data estava em uma apresentação pública. Faltava uma célula na ficha.

O que Raoni faz nas primeiras horas? Primeiro, **confirma**: pede a imagem da tela de versão, porque Tadeu pode ter lido o sistema de teste. Segundo, **mede o dano real**: há algum chamado grave aberto? Há alguma mudança de lei prevista para os próximos meses que dependa de correção do fornecedor? Sem nenhum dos dois, a urgência é de contrato, e não de operação. Terceiro, **conta a quem dirige no mesmo dia**, com o que falta saber. Quarto, **suspende mudanças próprias** em Sobral até haver data, para não aumentar o trabalho da atualização que vem.

Ele não faz duas coisas que dão vontade: não corre para instalar a versão nova em um fim de semana, e não espera a resposta da operadora para avisar.

```python rodar
CAMPOS = [
    "produto",
    "edição",
    "versão",
    "banco",
    "quem instala",
    "próxima data",
    "fim da manutenção",
    "dona",
]
NA = "não se aplica"

fichas = {
    "Matriz": {"produto": "ECC 6.0", "edição": NA, "quem instala": "a empresa", "próxima data": NA},
    "Sobral": {
        "produto": "S/4HANA",
        "edição": "privada",
        "versão": "2021",
        "banco": "HANA",
        "quem instala": "a operadora, no dia combinado",
        "próxima data": "2028",
        "dona": "Tadeu",
        "fim da manutenção": "2026",
    },
}

for lugar, ficha in fichas.items():
    faltam = [c for c in CAMPOS if c not in ficha]
    print(f"{lugar}: {len(ficha)} de {len(CAMPOS)} campos")
    for campo in faltam:
        print("   perguntar:", campo)
    fim = ficha.get("fim da manutenção", "")
    data = ficha.get("próxima data", "")
    if fim.isdigit() and data.isdigit() and data > fim:
        print(f"   conflito: atualiza em {data}, vence em {fim}")
```

O programa faz duas coisas que uma planilha bonita não faz. Separa campo **vazio** de campo que **não se aplica**, como a norma de nomes recomenda. E cruza dois campos preenchidos: uma atualização marcada para 2028 em uma versão mantida até 2026 é uma contradição, mesmo com a ficha completa. **Ficha cheia não é ficha certa.**

## Linha 4: do pedido à necessidade, e da necessidade a três desenhos
"Mudar o programa padrão" veio da matriz, porque ali sempre foi assim. O pedido carregava a história de um sistema para dentro dos outros dois.

A necessidade cabe em uma linha: *todo rolo sai com destino, lote e peso legíveis*. Ela serve para as três casas. O desenho, não.

| | Matriz, ECC | Sobral, privada | Chile, pública |
|---|---|---|---|
| Caminho provável | extensão nos pontos previstos; alteração do padrão só com motivo escrito | extensão separada do padrão | extensão permitida na nuvem, lendo a entrega por interface publicada |
| Quem testa | expedição da matriz | expedição de Sobral | expedição de Santiago e uma pessoa da matriz |
| Quando | a cada pacote instalado | a cada versão, e antes de sair da manutenção | nas três semanas de fevereiro e de agosto |
| O que envelhece primeiro | o próprio sistema | a versão | a extensão |

A última linha é a que Raoni põe na frente. Um desenho que não diz **o que nele envelhece primeiro** ainda não terminou.

## Por que existe um ritmo ótimo: a demonstração
Em "Veja acontecer", a coluna "menor custo" saiu de uma fórmula. Vale ver de onde ela vem, porque a conclusão é mais forte que os números.

::: teorema O melhor intervalo entre atualizações
Seja $C(T) = \frac{F}{T} + a\,T^{k-1}$, com $F > 0$, $a > 0$ e $T > 0$. Se $k > 1$, existe um único intervalo de menor custo, e ele é
$$ T^{*} = \left(\frac{F}{a\,(k-1)}\right)^{1/k} $$
Se $k \le 1$, não existe: adiar sempre reduz o custo por semestre.
:::

::: demonstracao
A derivada é $C'(T) = -\frac{F}{T^2} + a(k-1)T^{k-2} = \frac{a(k-1)T^{k} - F}{T^2}$. O sinal dela depende só do numerador.

Se $k > 1$, o numerador começa em $-F$, perto de zero, e cresce sem parar. Ele troca de sinal uma única vez, quando $T^k = \frac{F}{a(k-1)}$. Antes desse ponto o custo cai; depois, sobe. Logo há um mínimo, e só um.

Se $k \le 1$, então $a(k-1)T^k \le 0$, e o numerador é sempre negativo. O custo cai para todo $T$.
:::

Três consequências saem da fórmula sem conta nenhuma.

**Baratear a parte fixa faz atualizar mais vezes.** Se um teste automático corta $F$, o $T^{*}$ diminui. Uma equipe que automatiza e mantém o mesmo calendário deixou parte do ganho na mesa.

**Quanto mais mudanças próprias, mais curto deve ser o intervalo.** Alteração no padrão aumenta $a$ e provavelmente $k$. Quem mais mexeu no sistema é quem menos pode adiar, e costuma ser quem mais adia.

**A curva é rasa perto do fundo.** Com $k = 1{,}5$, o melhor intervalo é de 3,3 semestres e custa cerca de 10,9 dias por ano; com 4 semestres, 11,0. Errar um pouco o ritmo custa quase nada. Isso é boa notícia: a data da atualização pode ser escolhida pela safra, pelo fechamento e pelas férias.

O modelo ignora o prazo do contrato, que empurra o intervalo para baixo. E ignora uma coisa mais séria, que merece relógio próprio.

## O conserto de segurança tem outro relógio
Versão grande e conserto de segurança costumam ser tratados com a mesma palavra, "atualizar". São decisões diferentes. Na primeira, esperar custa trabalho acumulado. Na segunda, esperar deixa uma porta aberta que todo mundo já sabe onde fica.

Steve Beattie e colegas puseram os dois medos no mesmo gráfico. Aplicar cedo demais expõe a um conserto com defeito. Aplicar tarde demais expõe ao ataque. Eles levantaram 136 registros de falhas de 1999 a 2001. Tirando 24 que não eram consertos, sobraram 112, e **20 foram corrigidos de novo ou retirados**, 18%. O risco de o conserto ser ruim caía depressa até certos pontos, e os autores sugeriram dois bons momentos: 10 e 30 dias depois do lançamento [@beattie2002, p. 237 e 241].

Os dados têm um quarto de século. Quem ataca ficou mais rápido, e os consertos mudaram. Não copie os números. Copie a pergunta: *para este conserto, qual medo cresce mais depressa esta semana?*

A consequência para a ficha é uma linha que separa os dois: **quem instala conserto de segurança, e em quantos dias?** Na edição pública, a resposta é a SAP. Na instalação própria, é a empresa, sozinha. A que "manda no próprio sistema" costuma ter esse campo em branco.

## No Brasil, a versão vendida precisa trazer a própria validade
A lei brasileira do software tem um dispositivo que pouca gente de tecnologia conhece. O contrato de licença ou o documento fiscal deve trazer o **prazo de validade técnica da versão** vendida. Durante esse prazo, quem vendeu fica obrigado a prestar serviços técnicos para o funcionamento adequado do programa [@lei9609, arts. 7º e 8º].

O Tribunal de Contas da União usou esses artigos em uma auditoria sobre grandes fabricantes de software, SAP entre eles. O relatório liga a validade técnica ao dever de corrigir erros e observa que **nem sempre está claro o que é uma versão**: há correções, pacotes e novidades que não mudam o número principal [@tcu2569, parágrafos 304 a 311]. É a mesma dúvida da nossa ficha, dita por auditores.

A decisão que saiu dele mandou orientar os órgãos federais a não assinar contrato que remeta a **regra externa ao contrato** [@tcu2569, item 9.1.1.1.1.1]. Para quem monta ficha, é um conselho ótimo: prazo que mora em uma página do fornecedor pode mudar sem a sua assinatura.

O trabalho é de 2018, trata de compras públicas e de contratos de licença. Assinatura de nuvem tem outro desenho, e o alcance da lei em um contrato particular é pergunta para o jurídico. A pergunta que a pessoa de arquitetura leva cabe em uma linha: *qual é a validade técnica da versão que estamos comprando, e em que página do contrato ela está?*

# quebre
## O robô dependia de uma posição, e ninguém prometeu a posição
O robô da etiqueta lia a tela de entrega. Em fevereiro, um campo mudou de lugar, e 140 rolos saíram sem destino. O conserto da parte curta troca a tela por uma interface publicada. Por que isso ajuda, se a interface também pode mudar?

A diferença está em **quem prometeu o quê**. O nome de um campo em uma interface publicada faz parte de um contrato: existe documentação, e a mudança é anunciada. A posição de um campo na tela não faz parte de contrato nenhum. Quem a usa construiu sobre um acaso.

O contrato também se rompe, e isso já foi contado. José Laerte Xavier analisou 317 bibliotecas da linguagem Java, na Universidade Federal de Minas Gerais. De 501.645 mudanças em interfaces, 140.460 quebravam a compatibilidade: **28%**. Na biblioteca mediana, 14,8% [@xavier2017, p. 54 do PDF]. O efeito sobre quem usa foi bem menor: na mediana, 2,5% dos clientes de um tipo alterado eram atingidos, mas em um quarto dos casos passava de 13% [@xavier2017, p. 60 do PDF].

Aline Brito e colegas foram perguntar o motivo. Acompanharam 400 bibliotecas por 116 dias e ouviram os responsáveis por 59 quebras confirmadas, em 19 projetos. As razões mais comuns foram criar função nova, deixar a interface mais simples e facilitar a manutenção [@brito2018, p. 1 e 8]. Quem quebra a sua etiqueta provavelmente está melhorando alguma coisa.

São bibliotecas abertas, e não um ERP comercial, que tem outros incentivos e outra política. O que atravessa é a forma do risco: a maioria não sente nada, e uma minoria sente muito. A etiqueta precisa saber em qual grupo está **antes** de fevereiro.

Quem já tem robôs não precisa jogá-los fora amanhã. Petr Průcha partiu da queixa das empresas com a manutenção deles e mostrou, em 12 processos, que a **variação do tempo de execução** acompanha de perto a taxa de sucesso, com correlação de −0,91 [@prucha2023, p. 1]. É um estudo pequeno e uma pré-publicação. Ainda assim, dá uma vigília barata: robô que começou a demorar de forma irregular merece um olhar antes de falhar. Enquanto a interface não chega, meça isso e não deixe o robô imprimir campo vazio.

## "Em dezembro, a SAP nos desliga"
A diretoria da Jurema vai discutir o futuro da matriz. A consultoria Aroeira, também fictícia, preparou a primeira lâmina. Fundo vermelho, contagem regressiva, uma frase: *"Em 31 de dezembro de 2027, a SAP desliga o seu sistema"*.

Raoni sabe que está errado. O sistema continuará ligando no dia 1º de janeiro. O que acaba é a manutenção padrão, com a estendida à venda até 2030.

Nara, da Aroeira, não é ingênua. Ela já viu três diretorias adiarem o assunto até virar emergência. "Com a frase certa eu ganho quinze minutos de atenção. Com a frase completa, eu ganho um *vamos ver no segundo semestre*." Ela também tem um interesse, e o diz sem que ninguém pergunte: se o projeto sair, a Aroeira é candidata.

Tadeu detestou a lâmina por outro motivo. Dezessete anos de trabalho dele viraram uma bomba-relógio em vermelho. Ele guarda uma lista com 212 alterações que fez no sistema e ainda não a mostrou a ninguém. "Vão olhar para ela como prova de culpa", ele pensa.

**A pesquisa dá razão a Nara, e é por isso que o caso é difícil.** Huoy Min Khoo, Cecil Chua e Daniel Robey estudaram como uma organização conseguiu que as pessoas participassem de uma atualização de SAP que lhes traria pouco benefício. O enquadramento que mais motivou foi o negativo, o que apresentava **alguém de fora como ameaça**. E houve um efeito lateral: falar assim reforçou a posição do próprio grupo de informática [@khoo2011]. Em um trabalho anterior sobre o mesmo tema, a mensagem que funcionava era a de sobrevivência: participar para que a organização continue operando [@khoo2009].

É um estudo de caso, do qual só lemos o resumo. Ele diz o que move; não diz o que acontece na segunda vez que a ameaça não se cumpre.

Raoni tem três respostas possíveis.

**Deixar passar.** A lâmina funciona, e a reunião anda. Em 2028, com o sistema ligado, alguém lembrará a frase. A próxima data, que pode ser verdadeira, valerá menos. E Tadeu terá entendido que a lista dele é munição.

**Corrigir na reunião, diante de todos.** A verdade aparece, e Nara perde a autoridade no primeiro minuto. A diretoria sai lembrando da briga. O trabalho dela, que é bom, vai junto.

**Ligar para Nara antes e oferecer uma frase melhor.** Raoni propõe: *"O sistema não para em 2027. Para o conserto de erro grave, a menos que paguemos mais. E em 2030 perdemos uma das duas saídas."* É assustador o suficiente, e cada palavra tem fonte.

A terceira é a que ele escolhe. Ela custa: ele passa a noite conferindo documento e abre mão de ser visto corrigindo a consultoria. E a frase é mais comprida, então Nara tem razão em temer que alguém boceje.

Falta Tadeu. Raoni não pede a lista. Pergunta: "que três alterações suas a empresa sentiria falta no primeiro dia?". Tadeu responde sem abrir o arquivo. Na semana seguinte, ele traz as 212, já com uma coluna nova: *quem usa*. Em 74 delas, a coluna ficou vazia.

::: exercicio Troque o medo por três fatos
Uma colega vai mandar esta mensagem para 60 pessoas da fábrica de Sobral: "Se vocês não testarem até sexta, a SAP cancela nosso contrato". O que se sabe: a versão saiu da manutenção padrão há dez dias; o contrato pede que a empresa fique dentro dela; a operadora ainda não respondeu. Escreva a mensagem que você mandaria no lugar, em até cinco frases.
:::
::: solucao
Uma versão possível: "Nossa versão do sistema passou do prazo de manutenção em 31 de dezembro. O contrato pede que a gente se atualize, e estamos combinando a data com a operadora. Para poder marcar, preciso saber se as telas de vocês funcionam na versão nova. São 40 minutos por pessoa, até sexta, das 14h às 16h, com alguém ao lado. Se sexta for impossível no seu turno, responda com outro horário até quarta."

**Correção, de 0 a 5.** Não afirma cancelamento, porque ninguém sabe (2). Diz o motivo verdadeiro com data (1). Diz quanto tempo custa e oferece saída a quem não pode (1). Pede uma ação única e clara (1). Tire um ponto se a mensagem culpar alguém pela data perdida.
:::

**Um degrau acima.** Uma principal repara que a lâmina vermelha só existiu porque a verdade, dita em 2024, não abriu espaço em agenda nenhuma. Uma diretora faz a pergunta que dói: *o que eu fiz com o último aviso que chegou em tom calmo?* Se só o susto é ouvido, a casa ensinou todo mundo a assustar.

## Quem não estava na sala quando a edição foi escolhida
Volte à Petrolco, a empresa do estudo de Cadili e Whitley. Entre as três equipes da contabilidade, uma digitava e processava: a que mais usaria o sistema. Ela quase não foi ouvida. Uma pessoa dessa equipe disse aos pesquisadores que só sabia que o SAP seria implantado, e que quem estava no projeto nem pensava no que eles faziam [@cadili2005, p. 179].

O gerente do projeto tinha a sua razão: é difícil decidir enquanto se tenta pôr todo mundo a par [@cadili2005, p. 180]. As duas frases são verdadeiras ao mesmo tempo.

O detalhe que muda a leitura aparece no apêndice. Uma das opções de hospedagem trazia a possibilidade de o trabalho daquela equipe **ser levado para fora** [@cadili2005, p. 189]. Os autores a registram como impacto provável. Não encontramos no artigo a informação de que alguém tenha contado isso às pessoas.

Então "a escolha da edição é técnica" era falso por um motivo concreto. Junto com o calendário e o limite de mudança, a caixa trazia o emprego de alguém.

O que faz uma pessoa de arquitetura que descobre isso no meio da análise? Calar é confortável, e deixa uma equipe inteira sem tempo de se preparar. Contar por conta própria no corredor fere a confiança e pode espalhar algo que ainda nem foi decidido. O caminho do meio exige coragem de quem o segue: levar a quem dirige uma linha escrita, *"esta opção pode levar embora o trabalho da equipe que processa; quem conta a ela, e até quando?"*, e pedir que a resposta entre na mesma ata que a escolha. Se a opção for vedada por contrato ou acordo coletivo, o assunto é do jurídico e da área de pessoas.

**Um degrau acima.** Quem dirige costuma ouvir "impacto em pessoas: a avaliar". Uma diretora devolve o papel com uma pergunta: *quantas, quem, e por que eu soube disso na página 189?*

## Um caso real: a data que não era de pedra
O Ministério da Defesa da Austrália começou a trocar centenas de aplicações por um único S/4HANA. O escritório nacional de auditoria examinou a primeira fase, orçada em 364 milhões de dólares australianos [@anao2021, parágrafos 3 e 4].

O cronograma era chamado de "agressivo" até pelos revisores. O motivo declarado era um sistema de logística antigo, que se acreditava **não ter como ser mantido depois do fim de 2020** [@anao2021, parágrafo 2.19]. Uma revisão independente de 2018 encontrou problemas sérios e avisou que o programa estava sendo moldado pela pressa de trocar uma peça só [@anao2021, parágrafo 2.20].

Em 2019, com os líderes e a integradora à mesa, procuraram opções. Acharam uma forma de manter o sistema antigo por mais tempo. A primeira operação passou do fim de 2020 para meados de 2022, e depois para o fim de 2022. A demora também tinha preço: manter o antigo custaria cerca de 11,6 milhões por ano [@anao2021, parágrafos 2.22 e 2.23].

**A data que organizou o programa inteiro era uma crença, e só foi testada depois que o plano nasceu em volta dela.** O relatório não diz que alguém mentiu, nem que a troca era desnecessária. No conjunto, avaliou a administração da fase como em grande parte eficaz.

Outro achado do mesmo relatório conversa com Nara e Raoni. A integradora participava do comitê que decidia mudanças no próprio contrato, e a auditoria chamou isso de conflito de interesses de fato [@anao2021, parágrafo 29]. Quem vende a solução pode, e deve, informar o prazo. **Conferir o prazo é trabalho da casa.**

A lição para a ficha é uma coluna a mais ao lado de cada data: *quem disse, em que documento, e o que aconteceria no dia seguinte*.

## Quem ganha com mais versões?
Existe uma suspeita que aparece no café e raramente na ata: o fornecedor lança versão porque vive disso. A economia levou a suspeita a sério.

Glenn Ellison e Drew Fudenberg mostraram dois motivos pelos quais um monopolista de software pode lançar **mais atualizações do que seria bom para a sociedade**. Isso ocorre quando a versão nova lê a antiga, e a antiga não lê a nova. Quem atualiza empobrece a rede de quem ficou [@ellison2000]. Jiří Střelický e Krešimir Žigić estudaram o preço de atualização, aquele desconto para quem já tem a versão anterior. No modelo deles, o desconto **não baixa o preço para nenhum grupo** de usuários [@strelicky2013, p. 46].

São modelos matemáticos, com um único fornecedor e cliente sem alternativa, e o de Ellison e Fudenberg foi lido só no resumo. Nenhum dos dois trata de assinatura de nuvem, em que a versão nova vem no preço. Eles sustentam uma frase modesta: *o interesse do fornecedor no ritmo existe e pode divergir do seu*. Não sustentam que a versão de agosto seja inútil.

Do outro lado também há números. Na pesquisa de 2026 da associação de usuários de língua alemã, quase metade de quem ainda investe no ECC planeja trocar até o fim de 2030, já pagando a manutenção estendida, e 37% até o fim de 2027. O presidente da associação atribui a demora à complexidade, à falta de gente e a orçamentos curtos [@dsag2026]. Atraso não é teimosia.

## Atualizar é um projeto, mesmo quando se chama "técnico"
Um engano caro mora no adjetivo. "É uma atualização **técnica**" costuma querer dizer "não precisa de vocês".

Onivaldo Valentim acompanhou a troca de versão do R/3 para o ECC 6.0 em uma empresa brasileira de bebidas. O projeto deu certo. Mesmo assim, a empresa passou **uma semana** sem conversar com um dos sistemas legados, que precisou trocar o próprio banco de dados para voltar a funcionar [@valentim2010, p. 86]. A conclusão do autor: as dificuldades de atualizar são as mesmas de implantar, ou equivalentes [@valentim2010, p. 94].

A tabela mais reveladora dele compara quem patrocina e quem usa. Para os patrocinadores, a mudança nos processos de negócio mereceu nota 8,3 de importância. Para os usuários-chave, **6,1**, a menor das sete. Foi o item com maior divergência entre os grupos [@valentim2010, p. 83]. Uma leitura possível, que é da aula: quem decidiu via uma transformação, e quem trabalhava via as mesmas telas com botões trocados. É uma empresa só, e o autor avisa que não generaliza.

Christian Barth e Stefan Koch entrevistaram executivos, consultores e gerentes de projetos recentes de atualização. Listaram 14 fatores de sucesso, com muitas semelhanças com a implantação e algumas diferenças; entre os mais importantes estão a composição do time e ter vários ambientes [@barth2019]. Khoo e Robey, em outro estudo, olharam a decisão de atualizar SAP e Windows em uma grande empresa. Ela saiu do encontro entre a necessidade do negócio, a política de risco, a dependência do fornecedor e a **gente disponível**, que pode adiar tudo [@khoo2007].

Os três trabalhos voltam sempre às pessoas. A ficha da parte curta tem uma linha para a dona. Ela precisa também de uma linha para as horas dela.

## Quando a ficha atrapalha
**Quando vira catálogo.** Uma ficha por sistema, com 60 campos, em uma ferramenta que ninguém abre. Os seis fatos desta aula cabem em um cartão-postal. Mais campos exigem uma pergunta que alguém faz de verdade.

**Quando vira arma.** A ficha de Sobral mostrou uma versão vencida. Se a primeira pergunta for "de quem é a culpa?", a próxima ficha chegará preenchida com otimismo.

**Quando congela.** Todos os prazos daqui foram lidos no fim de dezembro de 2026. O fornecedor mudou o ritmo em 2022, e acrescentou condições em 2026. Uma ficha sem **data de leitura** é um boato bem formatado.

**Quando dá uma falsa sensação de escolha.** Saber que Sobral está fora do prazo não cria gente para atualizar. A ficha abre a conversa sobre dinheiro e férias. Quem a tem com a diretoria é outra história, a de [aula:capacidade].

# agora
## Para a segunda-feira: um cartão por sistema
Reserve uma hora. Chame quem opera, quem paga e quem usa. Leve um cartão por sistema, e não uma planilha.

1. **Dez minutos.** Escreva o que as pessoas dizem, com as palavras delas. "Fechamos o RISE." "A tela muda em agosto." São pistas.
2. **Quinze minutos.** Preencha os seis fatos: produto, edição, versão, quem instala, próxima data, fim da manutenção. No ECC, ponha também o pacote e o banco. Onde não souber, escreva **perguntar**. Onde não existir, escreva **não se aplica**.
3. **Quinze minutos.** Ao lado de cada fato, a prova: tela do sistema, página do contrato, documento do fornecedor. E a data em que alguém leu.
4. **Dez minutos.** Procure contradição entre dois campos preenchidos. Atualização depois do vencimento? Sistema de nuvem em que "a empresa" instala?
5. **Dez minutos.** Escreva duas pessoas: quem confere o teste e quem mais depende deste ambiente. Some os dias de cada uma.

Um cartão da Jurema, depois da conversa:

| Fato | Chile | Prova |
|---|---|---|
| Produto | S/4HANA | tela do sistema, lida em 11/01/2027 |
| Edição | pública; no contrato, GROW | proposta, página 3 |
| Versão | 2608; a próxima é 2702 | calendário recebido |
| Quem instala | a SAP | contrato |
| Próxima data | teste em fevereiro; produção três semanas depois | calendário recebido |
| Fim da manutenção | não se aplica: a versão é trocada pela seguinte | material da SAP |
| Quem confere | Marisol e uma pessoa da matriz, 5 e 3 dias | combinado em ata |
| Quem mais depende | a loja da internet lê as entregas | **perguntar** o volume |

## Cinco perguntas por escrito a quem vende
O melhor momento para saber o ritmo é antes da assinatura. Por escrito, porque a resposta falada muda com a pessoa. Raoni mandou isto à operadora de Sobral:

*"Bom dia. Para fechar a ficha do nosso sistema, preciso de cinco respostas, e aceito 'não sei' com um prazo. (1) Qual é o nome técnico e a versão do que está instalado hoje? (2) Até que dia essa versão tem correção de erro grave, e em que cláusula ou documento isso está? (3) Usamos alguma função com direito de uso por tempo limitado? (4) Para marcar a próxima versão, com quantos dias de antecedência preciso avisar, e quem mais divide a agenda comigo? (5) O que acontece, concretamente, no dia seguinte ao vencimento? Se a regra estiver em uma página de vocês, mande a versão em arquivo: a página pode mudar."*

Repare em três escolhas. A primeira pergunta é humilde, porque quem não sabe o nome do próprio sistema precisa dizer isso a alguém. A quinta pede consequência, e não data. E a última frase transforma um endereço em prova, que é o que o tribunal de contas pediu de outro jeito.

Quem recebe esse texto também ganha. A pessoa da operadora passa a ter algo que pode levar ao chefe dela para conseguir a resposta.

## Exercícios
Empresas, pessoas e números são fictícios. Escreva antes de abrir a solução.

::: exercicio 1. Básico: em que coluna entra?
Ponha cada termo na coluna certa: pacote de venda, marca, produto técnico, versão ou operação. (a) RISE with SAP; (b) S/4HANA Cloud Public Edition; (c) 2708; (d) SAP Cloud ERP; (e) "o servidor fica em Osasco"; (f) pacote de melhorias 7.
:::
::: solucao
(a) pacote de venda. (b) produto técnico, já com a edição. (c) versão: agosto de 2027, na edição pública. (d) marca, e ambígua: sozinha, pode cobrir a pública e a privada. (e) operação. (f) versão, no mundo do ECC 6.0.

Se você pôs (d) em produto técnico, volte à tabela de nomes. No diagrama, essa palavra deixaria o leitor sem saber quem marca a data.
:::

::: exercicio 2. Básico: qual cartão vai para o topo da pilha?
É 10 de janeiro de 2027. Há quatro sistemas: um S/4HANA 2022 próprio; um S/4HANA 2023 na edição privada; um ECC 6.0 com pacote 5; um S/4HANA público, versão 2608. Ordene pela urgência da conversa sobre manutenção e diga o que falta perguntar.
:::
::: solucao
**Primeiro, o ECC com pacote 5.** A manutenção padrão dele parou no fim de 2025. Falta saber o banco embaixo, porque isso decide se a conversão ainda será possível depois de 2030.

**Segundo, o S/4HANA 2022.** Cinco anos: fim de 2027. É próprio, então ninguém vai obrigar. Falta saber se usa função de compatibilidade, cujo direito de uso tem prazo separado.

**Terceiro, o público.** Não tem fim de manutenção a vigiar, e tem um **teste em fevereiro**. Se a pergunta fosse "o que exige trabalho no próximo mês?", ele seria o primeiro.

**Quarto, o 2023 privado**, até o fim de 2030.

A ordem muda com a pergunta. Uma lista única de urgência esconde isso.
:::

::: exercicio 3. Intermediário: o ritmo da sua casa
Uma empresa mede três atualizações e estima $F = 10$ dias fixos, $a = 1$ e $k = 2$, com $T$ em semestres. (a) Qual é o melhor intervalo? (b) Quanto custa por ano, comparado com atualizar a cada semestre e a cada quatro anos? (c) Um teste automático reduz $F$ para 2,5. O que muda, e o que a empresa perde se não mudar o calendário?
:::
::: solucao
(a) $T^{*} = \sqrt{10/1} = 3{,}16$ semestres, perto de um ano e sete meses.

(b) O custo por ano é $2(F + aT^2)/T$. No melhor intervalo, $2 \times 20 / 3{,}16 = 12{,}6$ dias. Com $T = 1$, 22 dias. Com $T = 8$, $2 \times 74/8 = 18{,}5$ dias.

(c) $T^{*} = \sqrt{2{,}5} = 1{,}58$ semestre, metade de antes. O custo no novo ponto é $2 \times 5/1{,}58 = 6{,}3$ dias por ano. Se a empresa mantiver o calendário antigo, paga $2 \times (2{,}5 + 10)/3{,}16 = 7{,}9$. Ela já ganhou quase cinco dias por ano e deixa mais um dia e meio na mesa.

A ameaça à conta: três medidas não bastam para confiar em $k$. Com dados assim, apresente a faixa, e não a vírgula.
:::

::: exercicio 4. Intermediário, falado: a diretora pergunta "estamos em dia?"
Você tem 40 segundos no elevador. A matriz é ECC com pacote 8. Sobral é S/4HANA 2021, edição privada, vencida há dez dias. O Chile está em dia. Grave a sua resposta. Depois, ouça e confira.
:::
::: solucao
Uma versão possível: "Em dois de três, sim. O Chile está em dia, e a matriz tem manutenção até o fim deste ano. Sobral passou do prazo em 31 de dezembro: continua funcionando, e um erro grave pode ficar sem conserto. Falo com a operadora hoje. Até sexta eu lhe trago a data possível e o que ela custa. Preciso de uma coisa sua: que ninguém marque inauguração em Sobral antes disso."

**Correção, de 0 a 5.** Responde sim ou não na primeira frase (1). Conta a má notícia sem dramatizar e sem esconder (1). Diz o que pode acontecer em linguagem de quem dirige (1). Promete uma data própria (1). Pede uma decisão que só ela pode tomar (1). Perde um ponto quem explicar a diferença entre as edições no elevador.
:::

::: exercicio 5. Avançado: três perguntas são o mínimo
Há cinco arranjos possíveis: ECC em casa, ECC em nuvem privada, S/4HANA em casa, S/4HANA privada e S/4HANA pública. (a) Prove que duas perguntas de sim ou não não identificam qualquer um deles com certeza. (b) Dê uma sequência de três que identifica. (c) Que sequência você usaria com uma pessoa do financeiro?
:::
::: solucao
(a) Duas perguntas de sim ou não têm no máximo quatro combinações de resposta. Com cinco arranjos, pelo menos dois caem na mesma combinação. Quem ouve as duas respostas não sabe qual dos dois é.

(b) "É ECC?" Se sim, "fica na nuvem?" encerra. Se não, "fica na nuvem?" separa o S/4HANA em casa; e, para os dois que restam, "a SAP escolhe o dia da versão nova?". No pior caso, três.

(c) A pessoa do financeiro não vê versão nem servidor. Ela vê papel: "o que está escrito na última fatura?", "é licença comprada ou assinatura mensal?", "quem assina o aditivo quando a versão muda?". São perguntas abertas, que podem valer mais do que um bit. A prova de (a) vale para sim ou não. **Escolha a pergunta pelo que a pessoa consegue enxergar.**
:::

::: exercicio 6. Avançado: mantido e sem licença
Uma empresa opera um S/4HANA 2023 próprio e descobre que ainda usa uma função trazida do ECC em um pacote de compatibilidade. É janeiro de 2027. Pela apresentação que você leu, o direito de uso da maior parte dessas funções em instalação própria ia até 31 de maio de 2026. O time responde: "a versão tem manutenção até 2030, então está tudo certo". Escreva a resposta, com o que você sabe, o que não sabe e quem precisa entrar.
:::
::: solucao
**Sei:** a manutenção da versão e o direito de usar uma função são prazos diferentes. O documento diz que, no segundo, expira o uso, e não só o conserto.

**Não sei:** se esta função está entre as exceções, como as de transporte, atendimento e produção em processo, que têm prazo maior sob condições; se a empresa negociou outra data; se o uso é real ou só uma tela que alguém abriu. O próprio documento indica um relatório para verificar o uso.

**Quem entra:** quem opera, para rodar a verificação; a área de contratos e o jurídico, para dizer o que foi assinado; a dona do processo, porque a função pode ser o jeito de despachar todo dia.

**O que não escrever:** "estamos irregulares". Uma apresentação do fornecedor traz a regra geral, e o contrato é que vale para a casa. Uma resposta que acusa antes de verificar fecha a boca de quem tem a informação.
:::

::: exercicio 7. Avançado, escrito: a pergunta que Tadeu quase não fez
Depois da reunião, Tadeu manda uma mensagem a Raoni: "Vi que a fábrica nova vai para a pública e que lá não se mexe no programa. Só para eu me organizar: o que sobra para mim?". Raoni não decide o futuro de Tadeu e não conhece os planos da diretoria. Ele acha que o conhecimento de Tadeu será muito necessário por dois anos, e não sabe depois. Escreva a resposta em até seis frases e diga o que Raoni deve fazer além de responder.
:::
::: solucao
Uma versão possível: "Obrigado por perguntar direto. Eu não decido isso e não ouvi nada sobre o seu cargo, nem bom nem ruim. O que eu consigo ver: nos próximos dois anos, a matriz continua no ECC, e você é a única pessoa que sabe por que cada alteração existe. Depois disso, não sei. Na pública, alguém precisa conhecer os processos e desenhar extensões, e isso se aprende; quer que eu peça a sua entrada no projeto do Chile? Vou levar a sua pergunta à Lívia, que pode responder, com o seu nome se você deixar."

Além de responder, Raoni precisa **levar a pergunta a quem decide** e voltar com uma resposta ou com uma data. E precisa olhar para o próprio plano: se a transição depende de Tadeu por dois anos, isso é um risco escrito, com um segundo nome aprendendo, e não um favor.

**Correção, de 0 a 5.** Não promete o que não pode (2). Diz o que sabe e o que não sabe, sem consolo vazio (1). Oferece um passo concreto (1). Encaminha a quem decide e pede licença para usar o nome (1). Perde dois pontos quem responder só "fica tranquilo".

**Um degrau acima.** Uma diretora sabe que a conversa sobre o cargo começa no dia em que o diagrama aparece na parede, e não no dia em que ela a marca. Se o desenho aposenta um sistema, a folha do que acontece com quem cuida dele sai na mesma semana.
:::

## Uma questão de qualificação: a compra da Fiação Umbu
A Jurema vai comprar a Fiação Umbu. A visita dura um dia. Você volta com estas anotações:

- O gerente de informática diz: "Estamos na nuvem, tudo atualizado".
- A proposta comercial, de 2024, traz "SAP Cloud ERP Private".
- Uma fatura de 2025 cobra "manutenção estendida".
- A tela de um usuário mostra um menu que Tadeu reconhece como ECC.
- A chefe da produção conta que "em agosto nada muda, aqui é em setembro, quando a fiação para".
- O contrato principal está com o escritório de advocacia e chega em dez dias. A diretoria quer o parecer em cinco.

Escreva, em até uma página: que sistemas a Umbu pode ter; que afirmação você já descarta; o que põe no parecer de cinco dias; e o que muda no preço ou no prazo da compra em cada hipótese.

::: solucao
**Não existe uma resposta única.** Duas leituras se defendem. *Hipótese A:* há um sistema, o ECC em nuvem privada; a proposta de 2024 foi feita e não executada, ou o nome cobre um caminho ainda em andamento. *Hipótese B:* há dois, com o S/4HANA privado em implantação e o ECC ainda em uso na produção. A fatura de manutenção estendida pesa a favor de haver ECC, e também pode se referir a uma versão antiga do S/4HANA, porque a SAP ofereceu manutenção estendida para algumas delas até 2025.

**O que já se descarta:** "tudo atualizado", no sentido de sistema na versão corrente. Quem paga manutenção estendida está depois da padrão. E a edição pública: a parada em setembro é marcada pela fábrica, e não pela SAP.

**O parecer de cinco dias** traz as duas hipóteses, com a pista de cada uma, e três pedidos objetivos que não dependem do contrato: uma imagem da tela de versão, o nome do banco de dados e a lista de quem recebe os avisos da operadora. Diz também o que o parecer **não** cobre.

**No negócio:** em A, a compradora herda uma troca de sistema com data; o preço ou uma reserva precisam refletir isso. Em B, herda um projeto no meio, com dois custos ao mesmo tempo e uma equipe cansada. Em ambas, vale condicionar o fechamento à leitura do contrato.

**Critérios, de 0 a 10.** Mantém mais de uma hipótese viva, com pista para cada uma (3). Descarta com motivo, e só o que dá para descartar (2). Faz pedidos que se respondem em um dia (2). Liga cada hipótese a preço, prazo ou condição (2). Trata o gerente como quem descreveu o mundo dele, e não como quem mentiu (1). Perde dois pontos quem escolher uma hipótese e apresentar como fato.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** O esforço de atualizar um sistema de gestão cresce mais do que proporcionalmente ao tempo desde a última atualização?

**Método.** Reúna registros de 20 a 30 atualizações em empresas diferentes. Para cada uma, anote os semestres desde a anterior, os dias de trabalho por área, o número de alterações próprias e a edição. Ajuste $\ln(\text{dias} - F)$ contra $\ln T$; a inclinação estima $k$. Entreviste três empresas em que o resultado fugiu da curva.

**Dado.** Folhas de projeto e chamados. Peça os números, e não os nomes das pessoas.

**Ameaças.** Quem adiou muito pode ter um sistema mais complicado desde o começo, e a demora seria sintoma e não causa. Dias declarados costumam esquecer o trabalho de quem usa. E as empresas que desistiram da atualização não estarão na amostra.

**Por que vale.** O modelo desta aula inteira depende de um número que ninguém nos mostrou.

# lembrar
## O que está firme e o que é aposta
**Documentado pelo fornecedor**, com data de leitura de dezembro de 2026: as três formas de ter o S/4HANA e o ritmo de cada uma; cinco anos de manutenção até a versão 2022 e sete a partir da 2023; as datas do ECC por pacote; a diferença entre manutenção e direito de uso. Documento de fornecedor diz qual é a regra. Ele não diz como ela funciona na sua casa.

**Demonstrado aqui:** seis etiquetas são o mínimo para cobrir todos os pares; a exposição total não depende da frequência, sob a hipótese de mudanças independentes; existe um único ritmo ótimo quando $k > 1$; duas perguntas não identificam cinco arranjos.

**Medido em estudos, com limite:** interfaces publicadas também quebram, com 28% das mudanças em bibliotecas Java; uma empresa brasileira encontrou na atualização as mesmas dificuldades da implantação; um enquadramento de ameaça motivou usuários em um caso.

**Leitura da aula:** a edição vista como direito residual de controle; o motivo do palpite errado sobre o "antigo"; o conselho de não usar o susto.

**Até onde lemos.** Das 26 obras desta aula, cinco foram lidas só no resumo: as três de Khoo e colegas, a de Barth e Koch e a de Ellison e Fudenberg. As demais, inteiras ou em parte; a lista de fontes diz que páginas.

## O que está em disputa hoje
**Atualização obrigatória é cuidado ou imposição?** Quem defende a edição pública lembra que sistema desatualizado acumula falhas e que pouca gente atualiza por vontade própria. Quem resiste lembra que a data cai na safra de alguém. As duas partes têm razão sobre fatos diferentes. A decisão muda conforme o seu $k$, o tamanho da sua equipe e o preço de parar.

**O fornecedor pode ser a única fonte sobre o próprio prazo?** Quase tudo o que se sabe sobre datas vem dele. A associação de usuários publica pesquisa própria e negocia, e um tribunal de contas já questionou cláusulas e cobranças. São contrapesos parciais. Uma arquiteta que só lê o material de quem vende conhece metade da mesa.

**Nome técnico ou nome de mercado?** Há quem ache pedante corrigir "SAP Cloud ERP" em um diagrama. O argumento a favor é prático: o mesmo nome cobre dois donos de calendário. O argumento contra também: a diretoria comprou aquele nome, e um desenho que não o cita parece falar de outra coisa. Escreva os dois, o técnico na caixa e o comercial na legenda.

## Perguntas em aberto, e como investigar
**Quanto custa, de verdade, uma atualização da edição pública para quem usa?** Não encontramos medida independente. Um diário de trabalho em cinco empresas, por dois ciclos, já ensinaria muito. A ameaça: quem aceita ser observado costuma ser quem está organizado.

**O susto cansa?** O estudo de Khoo e colegas viu uma atualização. Seria preciso acompanhar a mesma organização por três ou quatro, contando quantas vezes o prazo anunciado mudou e quanta gente apareceu no teste seguinte.

**A flexibilidade percebida vem do contrato ou da vizinhança?** Cadili e Whitley levantaram a questão com um caso. Um estudo comparando empresas com a mesma edição e números diferentes de dependentes poderia separar as duas coisas.

## O que faria esta aula mudar
Um anúncio novo de prazo mudaria os números, e a ficha com data de leitura existe para isso. Uma medida séria de $k$ perto de 1 daria razão a Tadeu, e o conselho passaria a ser juntar mais. E um estudo mostrando que o enquadramento de ameaça não cobra preço depois enfraqueceria a escolha de Raoni.

## Cinco perguntas para levar
1. Qual é o nome técnico, e em que documento ele está?
2. Quem decide o dia da próxima versão, e quem confere?
3. Até quando **esta versão** tem conserto, e até quando posso **usar** cada função?
4. Quem disse essa data, e o que acontece no dia seguinte a ela?
5. Os dias de teste são de quem, e em que mês caem?

Volte à rede de descanso. Antes de comprar o gancho, pergunte de quem é a parede.
