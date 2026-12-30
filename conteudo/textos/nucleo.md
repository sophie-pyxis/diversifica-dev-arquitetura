# ideia
## A palavra "customizar" esconde gestos com preços muito diferentes

A primeira passada separou três caminhos. Na sala, porém, quase ninguém usa essas três palavras. A palavra que aparece é **customizar**, e ela muda de sentido conforme quem fala.

- No vocabulário da SAP, *customizing* é o trabalho de escolher opções que o produto já traz. O próprio curso oficial fala do "objeto de customizing" que controla clientes e fornecedores [@saplearning2026]. Aqui, é o que chamamos de configurar.
- Em uma dissertação da USP sobre pequenas e médias empresas, *parametrizar* é que é escolher opções, e *customizar* é desenvolver programas extras que completam o pacote [@vieira2004, p. 38]. Aqui, é estender.
- Em boa parte da pesquisa internacional, *customization* inclui também reescrever o programa do fornecedor [@brehm2001]. Aqui, é mudar o núcleo.

Três pessoas podem sair da mesma reunião de acordo com "vamos customizar" e ter aprovado três contas diferentes. Por isso a primeira regra desta aula é de linguagem: **não aprove a palavra, aprove o gesto**. Diga o que será tocado e quem vai refazer.

Lars Brehm, Armin Heinzl e Lynne Markus mostraram em 2001 que a fronteira entre "software feito sob medida" e "software de prateleira" não descreve um ERP. Entre ligar uma opção e alterar o código existe uma coleção de caminhos intermediários, e cada um tem efeito próprio sobre o risco da implantação e sobre a dificuldade de atualizar [@brehm2001]. Minou Parhizkar, em tese defendida em Londres, resume essa coleção em sete itens [@parhizkar2016, p. 46]. A tabela usa os nomes dela, com exemplos da Sabiá e com a coluna da direita acrescentada por esta aula.

| Caminho | Na Distribuidora Sabiá | O que o fornecedor pode mudar sem quebrar você |
|---|---|---|
| Configuração | ligar o limite de crédito de Lívia | quase tudo, se a opção continuar existindo |
| Fluxo de trabalho | pôr mais uma aprovação na compra | o que está fora do desenho do fluxo |
| Peça de outro fornecedor | comprar pronto um módulo de rotas | o que a outra empresa se comprometeu a acompanhar |
| Ponto de saída | a regra de validade de Bento | tudo, menos o ponto e o que ele entrega |
| Programa novo na linguagem do ERP | um relatório de lotes escrito em casa | o que o relatório não lê |
| Interface | o mapa de Amaro | tudo, menos a interface |
| Alteração do código | a tela antiga de Zuleica | nada do trecho alterado |

Repare na quinta linha. Um programa novo não altera nada do fornecedor e mesmo assim pode depender de tudo, se ler as tabelas internas. É o caso que a parte "Quebre de propósito" contou. A lista de caminhos diz **com que ferramenta** a peça foi feita. O preço vem de outra pergunta: **em que ela se apoia**.

::: definicao Configurar, estender e mudar o núcleo, nesta aula
Chame de $K$ tudo o que o fornecedor escreve e mantém. Dentro de $K$ há um conjunto $P$ de coisas **publicadas**: opções, pontos de encaixe e interfaces que ele promete manter ou, quando mudar, avisar.

**Configurar** é escolher um valor dentro de uma opção de $P$. O que você guarda é um dado.

**Estender** é acrescentar uma peça $E$, escrita por você ou por outra empresa, em que tudo o que $E$ usa de $K$ está em $P$.

**Mudar o núcleo** é alterar $K$, ou acrescentar uma peça que se apoia em algo de $K$ que não está em $P$.
:::

A definição põe do mesmo lado a alteração do código e a peça que grava na tabela interna. As duas têm a mesma doença: dependem de algo que outra empresa pode trocar sem lhe dever explicação. A diferença é que a primeira aparece na lista da atualização, e a segunda não aparece em lugar nenhum. Em matéria de susto, a segunda é pior.

## O pacote nasceu com uma troca: você muda, ele mantém

Por que um fornecedor se importaria com o que você altera? Porque o negócio dele é manter **um** programa para muitos clientes. Ben Light descreveu a troca em 2001: para não perder o direito a manutenção e a evolução, a maior parte das organizações refaz os próprios processos conforme os que vêm no pacote, e ainda assim alguma customização costuma ser necessária [@light2001].

A frase tem duas metades, e cada lado de uma discussão costuma lembrar só de uma. Quem vende lembra a primeira: siga o padrão. Quem usa lembra a segunda: sempre falta alguma coisa. Os dois estudos de caso de Light não dão razão a nenhum dos extremos. As alterações trouxeram benefício de verdade, e o efeito na manutenção futura precisava ter sido pesado antes [@light2001].

## Falta para quem? Dois tipos de desencontro

A pesquisa chama de *misfit*, ou desencontro, a distância entre o que a organização precisa e o que o pacote faz. Duas ideias ajudam a examinar essa distância antes de gastar com ela.

**O desencontro pode ser real ou percebido.** Joost van Beijsterveld e Willem van Groenendaal acompanharam a implantação em quatro empresas pequenas e médias. Elas preferiam ajustar o sistema ao processo quando era preciso, e muitas vezes mudaram o sistema para resolver um desencontro que era só percebido [@beijsterveld2015]. É o caso de Zuleica: a tela parecia faltar, e o que faltava era achar os campos.

**O desencontro real pode vir de fora ou de dentro, e ser fundo ou raso.** Siew Kien Sia e Christina Soh classificaram mais de 400 desencontros em três implantações [@sia2007]. De um lado, perguntaram se a exigência era **imposta** (uma lei, um regulador) ou **voluntária** (um jeito de trabalhar que a casa escolheu). De outro, se ela tocava a estrutura **profunda** do pacote (o modo como ele representa o mundo) ou a **superfície** (uma tela, um relatório).

| | Superfície | Fundo |
|---|---|---|
| **Imposto de fora** | mais vezes, a organização se adaptou | a maioria virou customização |
| **Escolhido em casa** | quase sempre, a organização se adaptou | mais vezes, a organização se adaptou |

Só um dos quatro quadros terminou, na maioria dos casos, em mexer no pacote: o que é exigido por fora e bate no fundo. O resumo do estudo acrescenta que a quantidade de desencontros e a proporção desse tipo pareciam influenciar o sucesso do projeto [@sia2007]. São três lugares, e o resultado descreve o que foi feito, e não o que teria sido melhor fazer. Mesmo assim, a tabela dá uma boa primeira pergunta: *quem nos obriga a isto?*

```svg alt="Quadro de dois por dois. No alto, exigência imposta; embaixo, escolhida em casa. À esquerda, superfície; à direita, fundo. Só o quadro imposto e fundo está marcado como mexer no pacote" legenda="Ache primeiro a linha: quem exige? Depois a coluna: toca a tela ou o modo de representar o mundo? Só o quadro com a borda grossa terminou, na maioria dos casos do estudo, em customização."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="170" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">superfície</text><text x="320" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">fundo</text><text x="10" y="70" font-size="15" fill="#a9b7c6" text-anchor="start">imposto</text><text x="10" y="90" font-size="15" fill="#a9b7c6" text-anchor="start">de fora</text><text x="10" y="172" font-size="15" fill="#a9b7c6" text-anchor="start">escolhido</text><text x="10" y="192" font-size="15" fill="#a9b7c6" text-anchor="start">em casa</text><rect x="100" y="36" width="142" height="90" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="171" y="78" font-size="15" fill="#e6edf3" text-anchor="middle">mais vezes,</text><text x="171" y="99" font-size="15" fill="#e6edf3" text-anchor="middle">a casa se adapta</text><rect x="250" y="36" width="142" height="90" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="5"/><text x="321" y="78" font-size="15" fill="#f9c6de" text-anchor="middle">a maioria mexe</text><text x="321" y="99" font-size="15" fill="#f9c6de" text-anchor="middle">no pacote</text><rect x="100" y="138" width="142" height="90" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="171" y="180" font-size="15" fill="#e6edf3" text-anchor="middle">quase sempre,</text><text x="171" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">a casa se adapta</text><rect x="250" y="138" width="142" height="90" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="321" y="180" font-size="15" fill="#e6edf3" text-anchor="middle">mais vezes,</text><text x="321" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">a casa se adapta</text></svg>
```

## O que merece ser diferente

Falta a pergunta do negócio. Vlad Khononov, escrevendo sobre desenho de software, separa três tipos de atividade. A **central** é a que a empresa faz de modo diferente das concorrentes. A **genérica** é a que todo mundo faz do mesmo jeito; pode ser difícil, mas já existe solução testada, e fazer diferente não traz vantagem. A de **apoio** precisa existir, tem pouca complicação e também não distingue ninguém [@khononov2021, p. 4 a 7].

Aplicado ao ERP, o critério diz: aceite o padrão no genérico, e guarde a energia para o central. A leitura é desta aula, e tem duas armadilhas.

A primeira é que todo mundo acha que a sua parte é central. Marc Haines estudou cinco implantações grandes e encontrou o contrário do que o discurso promete: as customizações muitas vezes não tinham ligação com os objetivos estratégicos e, em alguns casos, iam contra eles [@haines2009].

A segunda é que padronizar também custa. Jeanne Ross, Peter Weill e David Robertson, que defendem processos padronizados, admitem que eles limitam a inovação local e que a passagem costuma arrancar sistemas e processos perfeitamente bons, às vezes melhores que o padrão. Eles acrescentam que isso pode ser politicamente difícil [@ross2006, p. 27]. Quando alguém disser que o padrão é sempre melhor, lembre que até quem vendeu a ideia escreveu essa ressalva.

## E quando você nem enxerga o núcleo?

Em boa parte dos produtos vendidos como serviço, a pergunta parece resolvida: o código do fornecedor não está ao alcance de ninguém. O cliente escolhe opções, usa pontos publicados e recebe atualizações em ritmo que não é dele. Alguém pode concluir que esta aula é sobre um problema antigo.

Só metade dele é. Sumiu a alteração do código. Continuou a dependência do que não foi prometido: a automação que lê a tela e procura um botão pela posição, a planilha que importa um arquivo sem formato declarado, o relatório que usa um campo interno que "sempre esteve ali". A definição desta aula põe essas três do lado de fora de $P$, e elas quebram do mesmo jeito.

E o ritmo ficou mais curto. Com uma atualização por ano, uma peça frágil assusta uma vez por ano. Com doze, a chance de ela ser atingida em algum momento do ano cresce muito: se cada atualização tem 5% de chance de tocar nela, em doze são $1 - 0{,}95^{12} \approx 46\%$. Quem compra um serviço deixa de poder mudar o núcleo e passa a precisar, mais do que antes, saber em que se apoia.

## De quem é a peça que você acrescentou?

A pergunta parece jurídica e chega cedo à engenharia, no dia em que a consultoria vai embora. A Lei 9.609, a lei brasileira do software, traz três pistas.

- O programa feito durante um contrato que tem isso por objeto pertence, salvo combinação em contrário, a quem contratou [@lei9609, art. 4º].
- Os direitos sobre uma **derivação autorizada** pelo titular pertencem, salvo combinação em contrário, à pessoa autorizada que a fez [@lei9609, art. 5º].
- Quem vende um programa deve, durante a validade técnica da versão, prestar os serviços para o funcionamento adequado, *consideradas as suas especificações* [@lei9609, art. 8º].

Leia as três como perguntas a fazer, e não como resposta. A licença do seu ERP autoriza alterar o programa? Se quem altera é a consultoria, quem fica com a alteração? E um trecho alterado ainda está dentro das especificações que o fornecedor deve sustentar? As três dependem do contrato, e quem responde é uma pessoa da área jurídica. O que cabe a você é não deixar a pergunta para depois: uma extensão bem separada é também uma peça que dá para nomear, entregar e transferir. Uma alteração espalhada por quarenta linhas do programa de outra empresa não é.

## Vizinhas que cuidam de um pedaço

- O que faz um núcleo ser pequeno, e como uma cerca protege uma peça da outra: [aula:microkernel].
- Se vale comprar, construir ou alugar o sistema inteiro: [aula:makebuy].
- Se o processo ou o sistema é que muda, na implantação: [aula:implantarerp].
- O que fazer quando a versão perde o suporte: [aula:trocaversao].
- As regras de um fornecedor específico, com as classes de A a D: [aula:saplimpo].

Esta aula fica com a decisão sobre **uma** solicitação, em um sistema que já está no ar, e com quem paga por ela depois.

# imagine
## O apartamento acerta na planta e esconde o vizinho

A analogia acerta no essencial: a reforma dos canos usa uma planta, e a parede derrubada fez a planta deixar de valer para você.

Ela engana em três pontos.

**No prédio, você vê a parede.** Quem visita o apartamento percebe o que mudou. Em um ERP, uma alteração feita há seis anos por alguém que já saiu pode não estar escrita em lugar nenhum. A atualização a encontra antes de você.

**No prédio, a conta chega para quem derrubou.** Na empresa, quem pede a alteração é uma área, quem altera é outra, e quem refaz é quem estiver de plantão no ano seguinte. Uma parte desta aula é só sobre isso.

**No prédio, a parede está parada.** O trecho alterado no núcleo continua recebendo correções do fornecedor em volta. É como se o prédio trocasse as paredes vizinhas todo ano, com você dentro.

Há também algo que a analogia sugere sem dizer. Às vezes a parede precisa cair: para passar uma maca, por exemplo. Ninguém diria que a regra "nunca derrube" vale mais do que a maca. O que o condomínio pede é projeto, autorização e nome de quem responde. É o desenho da exceção que você vai preencher em "Agora você".

# preveja
## "Configurar sai de graça"

A primeira passada pôs a configuração como o caminho mais barato, e ela costuma ser. Mas a previsão "se é opção, não custa" falha, e há medida disso em outro tipo de software.

Tianyin Xu e colegas examinaram como milhares de clientes de um sistema de armazenamento, e centenas de usuários de dois programas abertos, ajustavam as opções. Só de 6,1% a 16,7% das opções eram ajustadas pela maioria das pessoas. Até 54,1% quase nunca eram tocadas [@xu2015, p. 308]. E a abundância atrapalhava: de 17,3% a 48,5% dos chamados sobre configuração vinham de gente que não achava a opção certa ou o valor certo [@xu2015, p. 308 e 309].

O estudo é sobre bancos de dados, servidores e armazenamento, e não sobre ERP. A passagem de um para o outro é inferência desta aula. O mecanismo, porém, é o mesmo que Caetano conhece: a opção de Lívia ficou desligada por dois anos porque ninguém sabia que ela existia.

Duas consequências práticas:

- Uma opção ligada também precisa de dono, de motivo escrito e de teste. Ela não quebra na atualização, mas pode deixar de fazer sentido.
- "Configurável" não quer dizer "decidido". Deixar 40 opções em aberto para não escolher é só empurrar a escolha para quem vai usar.

## "É só desta vez"

A segunda previsão é a mais humana. Uma alteração pequena parece um fato isolado. Meg Fryling, da Universidade Estadual de Nova York em Albany, montou um modelo do que acontece depois. A aprovação de uma alteração muda a expectativa de quem pediu e de quem viu. A pressão por novas alterações cresce, e a disposição para mudar o processo diminui [@fryling2007, p. 10 e 11]. Ela chama isso de ladeira escorregadia.

O trabalho é um modelo de simulação feito por uma estudante de doutorado, com suposições declaradas, e não a medição de várias empresas. Mas a ideia combina com o que Sharif Gool e Lisa Seymour ouviram em uma petrolífera africana, anos depois da implantação: as pessoas estavam acostumadas com o que era feito sob medida, gostavam e continuavam pedindo, e a resistência aparecia quando se oferecia o padrão [@gool2018, p. 115].

A previsão melhor é, portanto, outra: *esta aprovação vai ensinar o quê a quem está olhando?*

## "Se ninguém reclamou, a alteração está em uso"

Na mesma petrolífera apareceu um motivo que a literatura ainda não tinha registrado: a falta de passagem de trabalho. Alguém pedia um programa, usava, mudava de cargo e não contava a quem chegava. A pessoa nova pedia outro, parecido, e o primeiro ficava dormindo dentro do sistema [@gool2018, p. 114].

::: exemplo Uma previsão para fazer agora
Escreva em um papel três alterações ou extensões do sistema que você conhece melhor. Ao lado de cada uma, anote sem consultar ninguém: quem pediu, quem usa hoje, quem cuidaria se quebrasse na segunda-feira.

Se você não tem um sistema por perto, use a Sabiá: havia três alterações no núcleo no ano passado, e ninguém disse na reunião para que elas servem. Quantas das três você apostaria que ainda são usadas?

Guarde o papel. A parte "Agora você" tem uma consulta que responde a essa pergunta com dados.
:::

# rodar
## A conta de Marina, com a dúvida dentro

Na reunião, Marina comparou 2 dias mais 6 por atualização com 5 dias mais 1. A conta supõe que **toda** atualização encosta no trecho alterado. Isso é raro. O fornecedor muda umas partes em um ano e outras no seguinte. O que acontece com a conclusão quando essa suposição cai?

::: teorema Quando estender passa a custar menos dias
Mudar o núcleo custa $a$ dias agora e $r$ dias em cada atualização que toca no trecho, o que acontece com chance $p$. Estender custa $b$ dias agora, com $b > a$, e $t$ dias de teste em toda atualização. Depois de $n$ atualizações, em média:

- se $p\,r \le t$, a extensão **nunca** alcança o núcleo em dias de trabalho;
- se $p\,r > t$, ela passa a custar menos quando $n$ ultrapassa

$$ n^* = \frac{b - a}{p\,r - t} $$
:::

::: demonstracao
O custo médio do núcleo é $a + n\,p\,r$, porque cada atualização custa $r$ com chance $p$ e zero no resto. O da extensão é $b + n\,t$. A diferença, núcleo menos extensão, é $(a - b) + n\,(p\,r - t)$. O primeiro termo é negativo, já que $b > a$. Se $p\,r - t \le 0$, a soma nunca fica positiva. Se $p\,r - t > 0$, ela cresce com $n$ e cruza o zero em $n = (b-a)/(p\,r-t)$.
:::

Com os números de Bento, $a = 2$, $b = 5$, $r = 6$ e $t = 1$. Se toda atualização toca no trecho, $n^* = 3/5$: a extensão ganha antes de terminar a primeira, como a primeira passada mostrou. Se a chance é de metade, $n^* = 1{,}5$. E existe um limite: com $p = 1/6$, as duas empatam por atualização, e a extensão não recupera os 3 dias nunca. Rode a conta.

```python rodar
def nucleo(n, p):
    return 2 + 6 * p * n


def extensao(n):
    return 5 + 1 * n


print("núcleo menos extensão, em dias")
print("chance    1ª      2ª      5ª atualização")
for p in (1.0, 0.5, 0.25, 1 / 6, 0.1):
    dif = [nucleo(n, p) - extensao(n) for n in (1, 2, 5)]
    print(f"{p:6.0%}", *(f"{d:+7.1f}" for d in dif))
```

Leia a linha de 25%. Depois de cinco atualizações, alterar o núcleo ainda sai meio dia mais barato. A tabela não favorece a resposta que a aula defendeu, e é bom que você veja isso aqui, e não em uma reunião, com alguém fazendo a pergunta que ninguém preparou.

Então por que a Sabiá estende? Porque dias de trabalho em média não são o que dói. Faltam três coisas.

**A chance não é conhecida.** Ninguém na Sabiá sabe se $p$ é 10% ou 100%, e o fornecedor não publica essa previsão. Quem altera o núcleo assina um contrato em que outra empresa escolhe $p$.

**O prazo não é uma média.** A atualização traz regra fiscal com data. Se há $F$ dias úteis entre a chegada da versão e a data legal, e uma pessoa só refaz as alterações, uma por vez, cabem no máximo $F/r$ alterações tocadas. Com 15 dias e 6 por alteração, cabem duas. A terceira não custa 6 dias a mais: custa a regra fiscal fora do prazo. Foi o que aconteceu no ano anterior, com três alterações e 18 dias.

**O teste não é opcional de um lado só.** O núcleo alterado também precisa de teste depois de refeito. Se os 6 dias de Caetano não incluem isso, a comparação já começou torta.

O resumo honesto é: em dias de trabalho, a resposta depende de $p$; em risco de prazo, a alteração perde quase sempre em uma equipe pequena. Ao apresentar, diga as duas coisas nessa ordem.

```svg alt="Uma régua de 15 dias úteis entre a chegada da versão e a data da regra fiscal. Três blocos de 6 dias, um por alteração; os dois primeiros cabem e o terceiro passa da data" legenda="Cada bloco é uma alteração a refazer, por uma pessoa só. A linha rosa é a data da lei. O terceiro bloco começa antes dela e termina depois."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="20" y="26" font-size="15" fill="#a9b7c6" text-anchor="start">versão chega</text><text x="297.5" y="26" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">data da lei</text><rect x="21.0" y="50" width="109.0" height="36" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="75.5" y="73" font-size="15" fill="#e6edf3" text-anchor="middle">alteração 1</text><rect x="132.0" y="94" width="109.0" height="36" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="186.5" y="117" font-size="15" fill="#e6edf3" text-anchor="middle">alteração 2</text><rect x="243.0" y="138" width="109.0" height="36" rx="8" fill="#3d2020" stroke="#fb8b8b" stroke-width="2"/><text x="234.6" y="161" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">alteração 3</text><path d="M297.5 34V190" stroke="#f472b6" stroke-width="4"/><path d="M20 196H380" stroke="#a9b7c6" stroke-width="2"/><path d="M20.0 191v10" stroke="#a9b7c6" stroke-width="2"/><text x="26" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><path d="M131.0 191v10" stroke="#a9b7c6" stroke-width="2"/><text x="131.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><path d="M242.0 191v10" stroke="#a9b7c6" stroke-width="2"/><text x="242.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><path d="M353.0 191v10" stroke="#a9b7c6" stroke-width="2"/><text x="353.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">18</text><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">dias úteis de uma pessoa</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M20 196H353.0"/></circle></svg>
```

## "Isto é temporário": com quanta certeza?

O melhor argumento a favor de mexer no núcleo é a duração curta. O depósito vai fechar em três meses; por que gastar 5 dias em vez de 2? A solução da primeira passada concordou e avisou que o depósito "que vai fechar" costuma continuar aberto. Dá para transformar o aviso em número.

Se o depósito fecha no prazo, o núcleo custa 2 dias e a extensão, 5. Se não fecha e vive cinco atualizações, custam 32 e 10. Chame de $q$ a chance de ele **não** fechar. As médias são

$$ \text{núcleo} = 2 + 30\,q \qquad \text{extensão} = 5 + 5\,q $$

e as duas empatam em $q = 3/25 = 12\%$. Alterar o núcleo por ser temporário só compensa, nesta conta, para quem tem mais de 88% de certeza do fim. Pouca gente tem essa certeza sobre qualquer coisa daqui a três meses.

A pergunta útil deixa de ser "é temporário?", a que todos respondem sim. Passa a ser: *das últimas dez coisas que chamamos de temporárias, quantas acabaram na data?* Se a sua casa não sabe responder, use a extensão. E se quiser usar o núcleo mesmo assim, ponha a retirada na agenda de alguém no mesmo dia da alteração.

## E se a empresa atualizar menos vezes?

Alguém sempre propõe: se cada atualização custa, pule algumas. A conta dá razão a essa pessoa em um ponto, e vale conhecê-lo antes de responder.

Suponha que a chance de uma versão tocar no trecho seja $p$, e que você junte $k$ versões em um salto só. O trecho precisa ser refeito uma vez se **alguma** delas tocou nele. A chance disso é $1-(1-p)^k$, que é menor que $k\,p$ sempre que $k$ passa de 1. Com $p = 50\%$ e três versões, refazer uma por uma custa em média $3 \times 0{,}5 \times 6 = 9$ dias. No salto, $0{,}875 \times 6 = 5{,}25$.

O desconto é real, e a conta deixou de fora o que ele compra. Três versões trazem mais mudanças naquilo que a sua alteração lê. O teste fica maior e menos explicável: quando algo falha, há três notas de versão para procurar a causa. E a regra fiscal do meio do caminho não espera o salto. [aula:sapmapa] calcula o ritmo de atualização que custa menos; aqui interessa só o recado de que **as alterações empurram a empresa para atualizar pouco**, e atualizar pouco torna cada alteração mais misteriosa.

Há ainda um custo que não é de quem programa. Huoy Min Khoo, Daniel Robey e Srinivasan Rao acompanharam a atualização de dois produtos em uma organização e separaram duas despesas essenciais: a de implantar e a do **aprendizado de quem usa**. Nem todo mundo saiu ganhando; o benefício dependia de a pessoa adotar de fato as funções novas [@khoo2011]. A tela que mudou de lugar também é trabalho.

## Quem pede ganha inteiro, quem mantém divide

Agora troque a pergunta. Em vez de "qual caminho é mais barato?", pergunte "por que a Sabiá tinha três alterações no núcleo, se todo mundo sabia que era ruim?".

Uma explicação dispensa má-fé. Quem pede recebe o benefício inteiro. O custo de refazer cai em uma equipe que atende a todas as áreas, e a parte de cada uma parece pequena. É o mesmo formato de um pasto compartilhado, e a conta cabe em poucas linhas. Suponha cinco áreas, cinco atualizações pela frente e uma alteração que será tocada em todas: 2 + 6 × 5 = 32 dias. Os benefícios abaixo, em dias poupados, são inventados.

```python rodar
AREAS = 5
CUSTO = 2 + 6 * 5
pedidos = {
    "código da rede": 12,
    "etiqueta em cor": 7,
    "tela antiga": 9,
    "bloqueio fiscal": 40,
    "resumo por rota": 8,
}


def soma(aceitos):
    return sum(pedidos[p] for p in aceitos) - CUSTO * len(aceitos)


parte = CUSTO / AREAS
cada_um = [p for p, v in pedidos.items() if v > parte]
juntos = [p for p, v in pedidos.items() if v > CUSTO]
print("custo:", CUSTO, "| parte de cada área:", parte)
print("quem pede aceita:", len(cada_um), "| saldo:", soma(cada_um))
print("a conta inteira aceita:", juntos, "| saldo:", soma(juntos))
```

Cada área, sozinha, faz a conta certa: 7 dias de benefício contra 6,4 de custo que ela sente. As cinco solicitações passam. A empresa inteira perde 84 dias. Com a conta inteira na mesa, só o bloqueio fiscal passaria.

A saída que esse formato sugere não é proibir. É fazer a pessoa que decide enxergar os 32 dias, e não os 6,4. Há mais de um jeito: cobrar da área, reservar horas, ou só exigir que quem pede assine a linha "e nas próximas atualizações". Cobrar tem efeitos próprios, bons e ruins, que [aula:showback] examina.

## A cena: "código da rede", para sexta-feira

A primeira solicitação da lista tem história. A cena é composta e fictícia.

Otávio dirige as vendas da Sabiá. Fechou com uma rede de 90 farmácias e prometeu que a remessa sairia com o código interno da rede impresso, a partir de sexta. Íris, da consultoria que dá suporte ao ERP, respondeu na mesma tarde: dois dias, alterando a impressão no núcleo. Hoje é segunda. Otávio traz a proposta já aprovada por ele e pede que Marina "só confirme".

Ninguém ali está sendo desonesto.

**Otávio** tem razão na pressa. O cliente é grande, e a promessa foi feita antes de alguém contar a ele que prometer sexta-feira escolhia o caminho.

**Íris** ofereceu o que o contrato dela permite: horas de programação. A Sabiá nunca pediu à consultoria que avisasse quando existisse uma opção pronta, e nunca pagou por isso. A pesquisa registra o padrão. Quem tem menos experiência no produto tem mais dificuldade de desaconselhar uma alteração, e parte das consultorias a incentiva porque ela rende horas; o estudo da petrolífera resume assim os achados de trabalhos anteriores, e observa que lá, onde o pessoal era interno e veterano, isso não apareceu [@gool2018, p. 113].

**Caetano** fica calado, e o silêncio dele tem duas camadas. Ele sabe que será ele quem vai refazer. E sabe também que as três alterações antigas são o motivo de ninguém conseguir trabalhar sem ele. Um núcleo limpo diminui o trabalho ruim e diminui, junto, uma parte da sua importância. Ele não diz isso a ninguém. Talvez nem a si mesmo.

**Marina** responde pela arquitetura e não manda em nenhum dos três. O que ela tem é uma conta e uma pergunta.

Ela pergunta a Otávio quanto vale o código impresso. Ele calcula com a equipe: sem ele, alguém etiqueta caixas à mão, e isso dá uns 12 dias de trabalho em cinco anos, fora a irritação do cliente. Marina escreve no quadro:

| | Custo em 5 atualizações | Vale 12. Sobra? | Pronto na sexta? |
|---|---|---|---|
| Alterar a impressão no núcleo | 32 dias | faltam 20 | sim |
| Peça no ponto de encaixe da remessa | 10 dias | sobram 2 | não: na segunda seguinte |
| Etiquetar à mão | 12 dias, espalhados | empata | sim |

A combinação que ela propõe usa duas linhas: etiquetar à mão a primeira semana e colocar a peça na segunda-feira. Otávio liga para a rede. A compradora ri: ninguém lá ia usar o código antes do mês que vem.

O final é bom demais para servir de lição, então fique com o preço. Três caixas da primeira semana saíram com a etiqueta errada. Otávio passou dois dias achando que a tecnologia o tinha exposto diante do cliente. E Marina gastou, nessa conversa, um crédito com ele de que vai precisar em outra.

O que muda a próxima reunião é outra coisa. Na semana seguinte, Marina procurou Íris e combinou uma linha nova nas propostas: *"existe opção ou ponto de encaixe que atenda? Se sim, por que não foi usado?"*. E procurou Caetano, sozinho, e pediu que ele escrevesse, das três alterações, a que ele teria menos pena de perder. Não perguntou se tinha medo de perder espaço. Ofereceu a ele a parte da conversa em que ele sabe mais do que todo mundo: que ordem seguir para desfazer.

::: exercicio Cinco frases para Otávio
Volte à segunda-feira. Escreva a mensagem de Marina a Otávio, antes da ligação para a rede, em até cinco frases. Dê um ponto para cada item:

1. A primeira frase reconhece o que ele quer conseguir, e não o que ele fez de errado.
2. Aparecem os dois custos, o de agora e o das próximas atualizações, com número.
3. Há uma alternativa que protege a data ou diz que data é possível.
4. Está claro quem decide, e que a decisão pode ser a que ele trouxe.
5. Ninguém é culpado: nem a consultoria, nem quem prometeu.
:::

::: solucao
Uma versão que recebe 5: "Otávio, quero que a rede receba a remessa com o código, e dá para começar na sexta. Alterando a impressão no núcleo, são 2 dias agora e uns 30 nas próximas cinco atualizações, para um ganho que vocês estimaram em 12. Com uma peça no ponto de encaixe são 10 no total, e fica pronta na segunda seguinte. Proponho etiquetar à mão na primeira semana; se a rede não aceitar, a decisão de alterar é sua, e registramos juntos a data em que a alteração sai. Pode perguntar a eles hoje se a impressão é indispensável já nesta sexta?"

Uma versão que recebe 2: "Não podemos alterar o núcleo, é política da arquitetura. A consultoria não deveria ter oferecido isso." Ela tem uma regra e um culpado. Não tem número, alternativa nem dono da decisão.
:::

**Um degrau acima.** Quem dirige a empresa leria a cena de outro jeito. Otávio é medido por contrato fechado. A consultoria, por hora vendida. Caetano, por chamado resolvido. Ninguém é medido por atualização feita no prazo, que é o que a empresa inteira precisa. Enquanto for assim, a próxima promessa para sexta-feira já está a caminho, e a culpa não será de quem a fizer. A petrolífera tratou disso por cima: a direção pôs metas de desempenho para o uso do padrão, e quem foi entrevistado conhecia a estratégia [@gool2018, p. 115]. Meta também se burla. Ainda assim, ela tira de Marina o papel de única pessoa que diz não.

# linhas
## Linha 1: o que uma atualização faz com o que você alterou

"Comparado e refeito à mão", diz a folha do caso. Por dentro, há três versões do mesmo programa: a **antiga** do fornecedor, a **sua**, feita a partir dela, e a **nova** do fornecedor. O trabalho é produzir uma quarta, que tenha a novidade e a sua mudança.

A documentação da SAP descreve esse trabalho em um produto real. Na atualização, os objetos padrão entregues de novo substituem os que estavam lá. O sistema lista os que você tinha modificado e foram entregues outra vez, e duas transações guiam o ajuste, uma para o dicionário de dados e outra para programas, telas e o resto. Se a sua mudança e a do fornecedor não se sobrepõem, a adoção pode ser automática. Se colidem, o ajuste é em parte manual [@sapajuste]. A página é de uma versão antiga da plataforma, e o seu fornecedor pode ter outro mecanismo. O desenho de três versões é comum a todos.

É tentador ler "adoção automática" como "resolvido". Vamos ver por que não é.

## Os textos se juntam sem conflito, e a regra muda de sentido

Suponha que Bento tivesse ganhado a sua regra dentro do núcleo: *recuse se faltam menos de 60 dias*. Na versão nova, o fornecedor mudou outra linha: passou a guardar o prazo de validade em semanas. As duas mudanças estão em linhas diferentes. O programa abaixo imita a junção por texto e depois põe três caixas para passar.

```python rodar
base = [
    "peso = remessa['peso']",
    "dias = remessa['dias']",
    "ok = True",
    "if peso > 30: ok = False",
]
nossa = base + ["if dias < 60: ok = False"]
nova = list(base)
nova[1] = "semanas = remessa['dias'] // 7; dias = semanas"


def juntar(base, a, b):
    junto = []
    for i, linha in enumerate(base):
        if a[i] != linha and b[i] != linha and a[i] != b[i]:
            raise ValueError(f"conflito na linha {i + 1}")
        junto.append(b[i] if a[i] == linha else a[i])
    return junto + a[len(base) :] + b[len(base) :]


def decide(programa, remessa):
    memoria = {"remessa": remessa}
    exec("\n".join(programa), memoria)
    return "aceita" if memoria["ok"] else "recusa"


pronto = juntar(base, nossa, nova)
print("conflitos de texto: 0")
for dias in (59, 60, 200):
    caixa = {"peso": 10, "dias": dias}
    print(dias, "dias | antes:", decide(nossa, caixa), "| depois:", decide(pronto, caixa))
```

Zero conflitos, e a remessa de remédio que vence em 200 dias foi recusada. Nenhuma ferramenta que olha só o texto poderia avisar. A linha de Bento continua igualzinha, e a palavra dentro dela passou a medir outra coisa.

```svg alt="Três versões: a antiga no alto; a sua, que para se dias for menor que 60; a nova, que guarda semanas em dias. Embaixo, as duas mudanças juntas, sem conflito" legenda="Siga as duas setas até a caixa de baixo. As linhas azul e amarela chegam inteiras. Leia as duas em sequência e veja o que 60 passou a contar."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><rect x="115" y="10" width="170" height="62" rx="8" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="34" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">versão antiga</text><text x="200" y="56" font-size="15" fill="#a9b7c6" text-anchor="middle">dias = dias</text><path d="M160 72L100 104M240 72L300 104" stroke="#a9b7c6" stroke-width="2.5"/><rect x="10" y="106" width="180" height="62" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="100" y="130" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">a sua</text><text x="100" y="152" font-size="15" fill="#e6edf3" text-anchor="middle">se dias &lt; 60, pare</text><rect x="210" y="106" width="180" height="62" rx="8" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="300" y="130" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">a nova</text><text x="300" y="152" font-size="15" fill="#e6edf3" text-anchor="middle">dias = semanas</text><path d="M100 168L160 200M300 168L240 200" stroke="#a9b7c6" stroke-width="2.5"/><rect x="60" y="202" width="280" height="82" rx="8" fill="#3d2020" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="226" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">juntas, sem conflito de texto</text><text x="200" y="248" font-size="15" fill="#facc15" text-anchor="middle">dias = semanas</text><text x="200" y="270" font-size="15" fill="#6aaeff" text-anchor="middle">se dias &lt; 60, pare</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M300 168L240 200"/></circle></svg>
```

Susan Horwitz, Jan Prins e Thomas Reps deram nome ao problema em 1989. Ferramentas que comparam texto não garantem nada sobre o comportamento do programa juntado. O que importa é se as mudanças **interferem**, isto é, se a diferença de comportamento de uma atrapalha a da outra. Saber isso com exatidão é impossível em geral; dá para calcular uma aproximação segura, que às vezes acusa interferência onde não há [@horwitz1989].

Há uma condição simples que garante a paz. Ela diz onde olhar.

::: teorema Quando duas mudanças não se atrapalham
Pense em dois passos de um programa, $A$ (o seu) e $B$ (o do fornecedor). Chame de $L_A$ o que $A$ lê e de $G_A$ o que $A$ grava, e o mesmo para $B$. Se

$$ G_A \cap (L_B \cup G_B) = \varnothing \quad \text{e} \quad G_B \cap (L_A \cup G_A) = \varnothing, $$

então cada passo produz exatamente o que produziria sozinho, e a ordem entre eles não importa.
:::

::: demonstracao
Comece em um estado qualquer $s$. O que $A$ grava depende só dos valores de $L_A$. Se $B$ roda antes, ele muda apenas o que está em $G_B$, e nada disso está em $L_A$. Portanto $A$ lê os mesmos valores que leria em $s$ e grava as mesmas coisas. Como $G_B$ não encosta em $G_A$, nada do que $A$ grava é sobrescrito nem estava sobrescrevendo. O argumento é o mesmo com os papéis trocados. Nas duas ordens, o estado final é $s$ com as gravações de $A$ em $G_A$ e as de $B$ em $G_B$.
:::

No programa das caixas, o fornecedor passou a gravar outra coisa em `dias`, e a regra de Bento lê `dias`. A condição falha, e falha em uma palavra que não aparece em nenhum aviso de conflito. A lição prática cabe em uma pergunta para fazer a cada alteração antiga: **o que ela lê?** Quase toda equipe sabe dizer o que a alteração faz. O que ela lê é o que a atualização pode mudar por baixo.

Encontrar isso por programa ainda é difícil. Léuson da Silva, Paulo Borba e colegas, da Universidade Federal de Pernambuco e de outras três, criaram uma ferramenta que gera testes automáticos para descobrir esse tipo de conflito. Na melhor combinação, ela achou 9 dos 28 que existiam na amostra [@dasilva2023, p. 2]. Deu poucos alarmes falsos, três em 57 casos sem conflito [@dasilva2023, p. 34]. Os autores concluem que ninguém deve depender só dela. São mudanças em projetos abertos em Java, e não em um ERP. A direção do recado é a que interessa: o teste que você escreveu porque conhece a regra vale mais do que o que a máquina inventou.

## Linha 2: a opção guarda a escolha, e não o motivo

Lívia ligou o limite de 10 mil. O valor atravessa a atualização sem ajuda. O que não atravessa é o porquê. Daqui a três anos, 10 mil pode ser um pedido comum, e metade das vendas ficará parada na fila de aprovação por causa de um número que ninguém lembra de ter escolhido.

Configuração envelhece por fora. O programa continua certo, e o mundo muda. O antídoto é barato: ao lado do valor, três anotações, com quem pediu, por que esse número e quando reler. Se o ERP não tem lugar para isso, uma folha compartilhada serve.

## Linha 3: um ponto publicado é uma promessa, e promessa tem letra miúda

O TOTVS Protheus mostra a forma mais nua de um encaixe. Em um lugar combinado, a rotina padrão pergunta se existe uma função com certo nome. Se existe, chama, entrega um pacote de parâmetros e usa a resposta para decidir como seguir [@totvsponto]. O contrato tem quatro cláusulas: o **nome**, o **momento**, o que **chega** e o que **volta**. Qualquer uma que mude quebra a sua peça.

A Microsoft publicou uma lista do que quebra quem estende os seus produtos de finanças e operações. Ela serve como relação das letras miúdas de qualquer fornecedor. Entre os itens estão: encurtar um campo de texto, diminuir as casas decimais, mudar o tipo de uma resposta, acrescentar um parâmetro, tornar um campo obsoleto. A lista avisa que não é completa e chega a incluir uma mudança que nenhum compilador vê: alterar a **responsabilidade** de um método [@msbreaking].

A outra metade do contrato é sua. A mesma documentação chama de *intrusiva* a extensão que pode impedir uma atualização, e admite que as ferramentas pegam só parte dos casos; o resto é responsabilidade de quem escreve [@msintrusiva]. Reescrito para a Sabiá, o que ela pede é:

- não dependa de detalhe interno, como a ordem em que as coisas são chamadas;
- responda só quando for com você, porque pode haver outra peça no mesmo ponto;
- não ponha no ponto algo que não combina com ele: em um ponto de *validar*, valide;
- não substitua o comportamento padrão sem necessidade;
- não deixe a peça pesar quando não está sendo usada.

E há uma cláusula em que os conselhos dos fornecedores precisam ser lidos com cuidado. O material público da TOTVS para quem escreve essas peças recomenda que, em caso de erro, a resposta padrão seja a que **não bloqueia** a rotina [@totvsponto]. É um bom conselho geral: uma etiqueta colorida não deve parar a expedição. Mas a peça de Bento existe para impedir que remédio perto de vencer chegue a alguém. Se ela falha e a remessa segue, o dano é de quem toma o remédio. A Sabiá escolheu parar, avisar Bento e aceitar a fila. **A resposta em caso de falha é decisão de quem responde pelo dano**, e não de quem escreve o código. Leve essa pergunta pronta para a área.

```svg alt="Duas faixas. Na de cima, a etiqueta colorida falha e a remessa segue. Na de baixo, a regra de validade falha e a remessa para, com aviso para Bento" legenda="Compare as duas faixas. A peça falhou nas duas. O que muda é o dano de seguir em frente, e por isso muda a resposta combinada."
<svg viewBox="0 0 400 210" font-family="system-ui"><rect width="400" height="210" fill="#0f1419"/><rect x="10" y="34" width="130" height="64" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="75" y="62" font-size="15" fill="#e6edf3" text-anchor="middle">etiqueta</text><text x="75" y="82" font-size="15" fill="#e6edf3" text-anchor="middle">colorida</text><path d="M140 66H200" stroke="#a9b7c6" stroke-width="3"/><circle cx="218" cy="66" r="18" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="218" y="72" font-size="20" fill="#facc15" text-anchor="middle" font-weight="700">!</text><path d="M236 66H262" stroke="#34d399" stroke-width="3"/><path d="M260 59l12 7-12 7z" fill="#34d399"/><rect x="276" y="34" width="114" height="64" rx="8" fill="#173a30" stroke="#34d399" stroke-width="3"/><text x="333" y="62" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">segue</text><text x="333" y="82" font-size="15" fill="#a9b7c6" text-anchor="middle">sem cor</text><rect x="10" y="132" width="130" height="64" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="75" y="160" font-size="15" fill="#e6edf3" text-anchor="middle">validade</text><text x="75" y="180" font-size="15" fill="#e6edf3" text-anchor="middle">de 60 dias</text><path d="M140 164H200" stroke="#a9b7c6" stroke-width="3"/><circle cx="218" cy="164" r="18" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="218" y="170" font-size="20" fill="#facc15" text-anchor="middle" font-weight="700">!</text><path d="M248 142v44" stroke="#fb8b8b" stroke-width="7"/><rect x="276" y="132" width="114" height="64" rx="8" fill="#3d2020" stroke="#fb8b8b" stroke-width="3"/><text x="333" y="160" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">para</text><text x="333" y="180" font-size="15" fill="#a9b7c6" text-anchor="middle">avisa Bento</text><text x="218" y="22" font-size="15" fill="#facc15" text-anchor="middle">a peça falha</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M140 66H200"/></circle></svg>
```

## Quando duas peças moram no mesmo ponto

Um ano depois da regra de Bento, a Sabiá pôs outra peça no mesmo lugar: ela troca o lote sugerido por um mais próximo da rota. Cada uma passou no seu teste. Juntas, dão um resultado que muda com a ordem. Se a validade é conferida primeiro e a troca vem depois, a remessa sai com um lote que ninguém conferiu.

O teorema das duas mudanças explica sem precisar de caso novo. A peça da rota **grava** o lote; a da validade **lê** o lote. A condição falha, e a ordem passa a importar. Três cuidados decorrem disso:

1. Para cada ponto, uma lista de quem mora nele, com o que cada peça lê e grava. Cabe em um cartão.
2. Se a ordem importa, ela é escrita e testada, e não herdada do nome do arquivo ou da data de instalação.
3. Uma peça que confere vem **depois** das que alteram. Se o produto não deixa escolher a ordem, junte as duas em uma só.

Há também a soma dos tempos. Dez peças de 200 milésimos de segundo no mesmo ponto acrescentam 2 segundos a cada remessa. Nenhuma delas é lenta, e a tela ficou lenta. É daí que vem o "umas dez" da primeira passada: um limite de bom senso, para obrigar a contar.

## Como saber se o ponto é mesmo publicado

"Está na documentação" nem sempre é suficiente, porque há documentação de coisas internas. A SAP mantém em um repositório aberto a lista das interfaces que liberou para extensões. A lista também traz objetos não liberados, com o nome do substituto quando existe, e alimenta uma verificação automática do código do cliente [@saplista]. A mesma página avisa que o conteúdo do projeto é oferecido como está, sem promessa de suporte.

A existência da lista ensina o critério para qualquer fornecedor. Um ponto é publicado quando você consegue responder sim a três perguntas: ele aparece em uma **lista** com esse fim? A lista diz o que acontece quando ele **sai**? Dá para **conferir** a sua peça contra ela, por máquina, antes de atualizar? Quando a resposta é "um consultor garantiu", trate como interno e escreva isso na ficha.

## Linha 4: ao lado, e o que muda de mãos

O mapa de Amaro mora fora. Ele não trava a nota quando cai, não atrasa a atualização e pode mudar toda semana. Em troca, passa a ter tudo o que o ERP dava de graça: acesso, cópia de segurança, quem atende de madrugada. E mostra o caminhão com o atraso da última consulta.

O critério da primeira passada continua valendo: se a função precisa **decidir** no meio de uma gravação, o lado de fora é ruim, porque a gravação passa a esperar a rede. Se ela só precisa **saber**, o lado de fora é bom. Os casos do meio, como avisar outro sistema quando a remessa é gravada, pedem um evento, e [aula:sapinterface] compara os meios em um produto.

## Linha 5: "igual ao antigo" é uma informação sobre a mudança

A solicitação de Zuleica foi a única que exigia mexer no núcleo, e a única que ninguém conseguiu ligar a uma venda perdida. Marcus Rothenberger e Mark Srite reuniram dados qualitativos de projetos de adoção e de consultores para saber por que algumas empresas customizavam muito, apesar de o conselho comum ser o contrário. O resumo aponta quatro causas: refazer função que o padrão já tinha, resistência à mudança com pouca aceitação do projeto, pouco peso dado às recomendações da equipe de implantação e falta de oposição dessa equipe às solicitações [@rothenberger2009].

A segunda causa costuma ser lida como defeito de quem usa. Leia como dado. "Quero a tela antiga" pode significar que a nova exige o dobro de cliques, que ninguém treinou a equipe ou que a pessoa era rápida e deixou de ser. Zuleica estava dizendo que não achava os campos. Esconder 14 deles resolveu, e só foi possível porque alguém perguntou. [aula:resistencia] trata do assunto inteiro.

A quarta causa é sobre quem está do outro lado da mesa. Não se opor também é uma escolha de projeto.

# quebre
## O dia em que um fornecedor trancou a porta

O que aconteceria se um fornecedor decidisse que ninguém mais pode alterar o núcleo? Não é preciso imaginar. A Microsoft fez isso com o ERP hoje chamado Dynamics 365, e contou o processo em páginas públicas.

O produto permitia *overlayering*: a empresa punha uma camada de código por cima do original, e o código de cima valia. Em termos desta aula, era mudar o núcleo com apoio oficial. O fornecedor trocou esse modelo por outro, só de extensões, em etapas [@msroteiro]:

1. Em novembro de 2016, fechou os modelos da plataforma, a parte mais funda.
2. Em seguida vieram os lacres. Um lacre *leve* produz um aviso ao compilar; um *forte* produz erro.
3. Na versão 8.0, todos os modelos do produto foram lacrados. Só a extensão compila.
4. Quem tinha código no modelo antigo ganhou suporte por três anos, a partir de novembro de 2017, na versão anterior. O código não segue para as versões novas enquanto não for refeito.

O motivo declarado é o desta aula: camadas exigem refazer, recompilar e testar tudo, dificultam até a correção pequena e desanimam os clientes de atualizar [@msroteiro].

Três detalhes valem mais do que a linha do tempo.

**O fornecedor admitiu que faltavam portas.** Algumas mudanças possíveis no modelo antigo não podem ser feitas por extensão. Para essas, o caminho é abrir um pedido por ponto de encaixe, explicando o cenário, o ponto que falta e o efeito no negócio. O pedido não sai como correção urgente, e a página avisa que nenhuma situação indica quando ele será atendido [@mspedidos]. O tempo da sua empresa passou a depender de uma fila de outra.

**A porta trancada mudou quem tem poder.** Antes, uma parceira com bons programadores fazia qualquer coisa. Depois, faz o que os pontos permitem, e quem cria pontos é o fornecedor. O cliente ganhou atualizações mais leves, e perdeu a última saída. As duas frases são verdadeiras.

**Quem conta a história é quem trancou.** As páginas trazem a promessa de custo menor de atualização. Não trazem a medida. Não encontramos nesta busca um estudo independente que comparasse o custo dos clientes antes e depois. Guarde o caso como prova de que dá para mover um ecossistema inteiro em poucos anos, e não como prova de quanto se economizou.

Para a Sabiá, o caso vira uma pergunta de contrato: *o nosso fornecedor pode fechar a porta que usamos? Com quanto aviso?*

## Um bilhão de dólares, e ninguém sabe quanto foi customização

[aula:makebuy] conta como a Força Aérea dos Estados Unidos comprou um pacote para trocar centenas de sistemas de logística, prometeu por escrito não modificá-lo e cancelou tudo em 2012, depois de gastar 1,1 bilhão de dólares. Aqui interessa um pedaço menor da mesma investigação do Senado: o que ela conseguiu, e não conseguiu, dizer sobre as alterações.

A relação que ela descreve é clara. Quando a contratada propunha o processo que vinha no pacote, o pessoal pedia para alterar o pacote [@senado2014, p. 3]. A liderança trocava tanto que ninguém sustentava a decisão de mudar o trabalho, e essa rotatividade contribuiu para um número grande de customizações caras [@senado2014, p. 27]. Repare na ordem da explicação: **falta de quem decida** vem antes de excesso de código.

O número, porém, não existe. Mesmo depois de vários pedidos, a Força Aérea não soube dizer quanto as customizações aumentaram o custo do programa [@senado2014, p. 28].

::: limite Um número que você verá citado errado
Na mesma página há "mais de 150 modificações", no valor de cerca de 527 milhões de dólares. É tentador escrever "150 alterações no software custaram meio bilhão". Leia a frase inteira: são modificações do **contrato**, e cobriam gestão, desenho e finanças do programa, entre outras coisas [@senado2014, p. 28]. A palavra é a mesma, e o objeto é outro.

O relatório também é um documento político: foi escrito por uma subcomissão que queria mudar a forma de comprar, com forte apoio no relato da empresa contratada sobre o cliente. O que ele mostra é uma associação plausível em **um** caso, e não a parcela do fracasso que cabe às alterações.
:::

Fica uma recomendação modesta, que teria mudado aquele relatório: conte. Uma lista com data, horas e motivo de cada alteração custa minutos por item. Sem ela, quem investigar o próximo problema da sua empresa também vai escrever "não souberam dizer".

## Por dentro de uma empresa que tenta parar

Gool e Seymour entrevistaram 11 pessoas de uma petrolífera com operação em vários países da África: gente que pedia alterações, consultoras e consultores internos, gerentes e técnicos. Tiveram acesso a 990 notas de mudança feitas entre 2012 e 2016 [@gool2018, p. 113]. A empresa usava o ERP havia mais de dez anos e tinha decidido diminuir as alterações, de olho em uma troca de versão.

O estudo separa o que aumentava e o que diminuía a programação sob medida. Vale ler as duas colunas procurando a sua casa.

| Empurrava para cima | Puxava para baixo |
|---|---|
| Treino que ensinava a tela, e não o processo de ponta a ponta | Consultoria interna experiente, que conhecia o padrão |
| Falta de passagem de trabalho entre quem saía e quem chegava | Aprovação de quem responde pelo processo, antes de começar |
| Gosto pelo que é feito sob medida | Apoio da direção, com meta |
| Leis diferentes em cada país | Retirada periódica do que ninguém usa |
| Setor que muda depressa, e um padrão que demora a acompanhar | |

Dois achados contrariam o que se costuma aconselhar. Envolver as áreas é remédio conhecido durante a implantação, porque ajuda a aceitar o padrão. Depois dela, naquela empresa, o envolvimento **aumentava** as solicitações: eram as próprias áreas que pediam [@gool2018, p. 115]. E a resistência que sobrou não vinha de medo nem de falta de informação. Vinha de gente experiente, que gostava do sistema e o sentia como seu [@gool2018, p. 114 e 115].

São 11 entrevistas, em uma empresa, e os autores avisam que quase ninguém entre os entrevistados distinguia alteração do código de outros tipos de customização [@gool2018, p. 113]. Isso é limite do estudo e, ao mesmo tempo, um retrato do problema que abre esta aula.

## Quatro empresas brasileiras, e um filtro que faltava

Verônica Vieira estudou, em 2004, a implantação de sistemas integrados em quatro empresas brasileiras pequenas e médias. As quatro fizeram alguma customização [@vieira2004, p. 146]. As histórias são diferentes.

Na empresa B, a consultoria e o custo pesaram: já que a casa estava mudando mesmo, preferiu-se conservar o modelo do sistema e ajustar o negócio. Na C, o fornecedor era pequeno e atencioso, e o dono viu o risco nisso. Para agradar, a empresa de software fazia alterações rápidas, sem análise. Ele temia terminar com um sistema remendado e queria um filtro do lado de dentro [@vieira2004, p. 146]. Na D, tentou-se repetir o sistema antigo, de 15 anos, feito para o negócio. Não deu. Parte da parametrização se perdeu e foi refeita [@vieira2004, p. 147].

O caso C é o que mais ensina, porque inverte o conselho comum. Queixa-se muito de fornecedor que não atende. Um fornecedor que atende **tudo** é um risco que quase não aparece nas listas. O filtro precisa ser da empresa, porque o outro lado ganha dizendo sim.

São quatro casos de mais de vinte anos atrás, antes da nuvem. Servem para reconhecer situações, e não para dizer com que frequência acontecem.

## Quanto custa cada caminho? O melhor número é uma opinião

Você já viu apresentações com um gráfico em que o custo sobe da configuração ao código alterado. De onde vêm esses números?

Parhizkar procurou e registrou que faltava pesquisa sobre o custo de cada caminho. Fez então o que era possível: convidou 100 especialistas de um grupo de uma rede profissional, recebeu 28 respostas aproveitáveis e ficou com 20, depois de descartar as que se contradiziam. Cada pessoa comparava os caminhos dois a dois, dizendo qual era mais caro [@parhizkar2016, p. 156 a 161]. O resultado é uma escala de custo **percebido**. A autora diz com clareza que ele precisa ser validado em alterações reais e com mais gente [@parhizkar2016, p. 164].

Taiwo Oseni e colegas revisaram a pesquisa sobre o que acontece com o ERP depois da implantação e encontraram até os nomes em desordem: manutenção, melhoria e atualização mudam de sentido conforme quem escreve [@oseni2017, p. 1]. Sem nomes comuns, somar estudos é difícil.

A consequência prática é libertadora: **o seu número de duas linhas vale mais do que o gráfico dos outros**. Horas gastas por alteração na última atualização, dividido por número de alterações. A Sabiá tem isso: 18 dias, três alterações.

## Quando mudar o núcleo é a escolha certa

Uma aula sobre não derrubar paredes deve a lista das vezes em que se derruba.

- **A exigência é de fora, toca o fundo e não há ponto.** É o quadro em que as organizações do estudo de Sia e Soh mais customizaram [@sia2007]. Na petrolífera, uma lei passou a exigir a moeda local e o câmbio impressos na nota de um país [@gool2018, p. 117]. Se a versão que traz isso não chega a tempo, a lei não espera.
- **A alteração morre antes da próxima atualização.** O depósito que fecha em três meses, com a data escrita.
- **O produto não será mais atualizado.** Em um sistema congelado, à espera da troca, o custo por atualização é zero. O perigo é o "congelado" durar oito anos.
- **É correção de defeito do próprio fornecedor**, com o número do chamado e a promessa de que a versão seguinte a traz.

Fora dessas, a pergunta volta para quem pede: *o que você perde se esperar pelo ponto de encaixe?*

## Quando o padrão faz mal

E há o erro oposto, que quase não aparece em material de fornecedor. O padrão de um ERP foi desenhado a partir de algum lugar. Na petrolífera, pesavam leis diferentes por país, línguas diferentes e um jeito de fazer negócio que o pacote não previa [@gool2018, p. 116 e 117].

Quem costuma perder com a padronização é quem está longe da mesa em que ela foi decidida: a filial, o turno da noite, a pessoa que atende o caso raro. A regra "sem customização" fica limpa no relatório, e o trabalho que o sistema não faz migra para planilhas, papéis e memória. O núcleo está intacto. A exceção continua existindo, sem registro e sem teste, nas costas de alguém.

Ana Maria Ponce defendeu na Universidade Federal de São Carlos uma tese sobre isso, com casos de programação da produção em empresas de setores diferentes. Pelo resumo, o sistema não dava conta da variação do trabalho real, e as pessoas regulavam a atividade com outras ferramentas [@ponce2012]. Repare no verbo. Elas não burlavam: faziam a produção andar.

Na Sabiá, isso tem nome e turno. A cena é fictícia, como as outras. Ticiana confere a expedição da noite. Na limpeza do núcleo, saiu uma das três alterações antigas, a que imprimia o número do lacre na folha de separação. No levantamento, a pergunta foi enviada por mensagem, às 10 da manhã, com prazo até as 18 horas. O turno dela começa às 22. O silêncio virou "ninguém usa".

Desde então, Ticiana copia à mão uns 40 lacres por noite. Contou ao encarregado, que disse para esperar o próximo projeto. Quando Marina passa pela expedição por outro motivo e vê o caderno, a primeira reação é defender o processo: a consulta foi feita, o prazo foi dado. A segunda é melhor.

- "Quanto tempo isso toma?"
- "Meia hora. Mais, quando chove e o papel molha."
- "E se um número sai errado?"
- "Aí a farmácia liga, e a culpa é da noite."

Meia hora por noite, em 250 noites, são 125 horas por ano. A alteração custava 6 dias por atualização, ou 48 horas. A limpeza tinha dado prejuízo, e o relatório a contava como ganho.

Há duas respostas razoáveis. **Religar a alteração** devolve a meia hora amanhã e reabre a porta que a empresa demorou um ano para fechar. **Fazer uma extensão que imprime o lacre** leva cinco dias, e até lá Ticiana continua copiando. Marina escolhe a segunda e faz algo sobre a primeira semana: a equipe do dia passa a imprimir os lacres antes de sair. O preço da escolha é visível, e quem paga por ele mais cinco noites não é quem escolheu. Por isso ela vai à expedição às 22 horas contar, em vez de mandar uma mensagem.

O que se corrige no método é pequeno: **uma consulta só vale para quem estava acordado para responder**. Antes de desligar, olhe o registro de uso por turno. Depois de desligar, volte em dez dias e procure papel.

**Um degrau acima.** Uma diretora receberia dois números, "três alterações retiradas" e "18 dias economizados", e os dois estariam certos. O caderno de Ticiana não aparece em nenhum painel porque ninguém pediu que aparecesse. Quem dirige pode mudar isso com um pedido fixo em toda limpeza: *traga uma pessoa que piorou de vida, e o que vamos fazer por ela*. Se a resposta for "ninguém", a pergunta ainda não chegou à noite.

Antes de comemorar uma solicitação recusada, pergunte onde o trabalho foi parar.

# agora
## Uma tarde para saber o que você tem

Antes de decidir a próxima, conte as antigas. A consulta abaixo usa cinco linhas inventadas, de uma transportadora vizinha da Sabiá. A coluna de usos vem do registro do sistema, quando ele existe, ou de uma pergunta a cada área.

```sql rodar
create table alteracao(nome text, lugar text, dona text,
  usos_12m int, sai_em date, teste boolean);
insert into alteracao values
 ('desconto por rota',  'núcleo',  null,    0,   null, false),
 ('texto da nota',      'núcleo',  'Nair', 310, '2027-06-30', true),
 ('etiqueta do frio',   'núcleo',  null,    96,  null, false),
 ('peso máximo',        'encaixe', 'Nair', 4200, null, true),
 ('mapa das rotas',     'ao lado', 'Ivo', 900, null, false);
select nome, lugar, case
    when usos_12m = 0 then 'desligar e observar'
    when dona is null then 'achar quem responde'
    when lugar = 'núcleo' and sai_em is null then 'marcar saída'
    when not teste then 'escrever o teste'
    else 'manter' end as proximo_passo
from alteracao
order by lugar = 'núcleo' desc, usos_12m, nome;
```

A ordem das regras é a decisão importante. O que ninguém usou em 12 meses sai da frente primeiro, porque escrever teste ou procurar dona para algo morto é trabalho jogado fora. "Desligar e observar" vem antes de apagar: algumas rotinas rodam uma vez por ano, no fechamento, e doze meses de registro podem não ter pegado a data. O que está em uso sem ninguém que responda vem em seguida. Só depois se discute saída e teste.

Guarde a lista com três colunas a mais: horas gastas na última atualização, o que cada uma **lê** e o motivo de ter nascido.

## A exceção em uma página, preenchida

| Campo | Exemplo da Sabiá |
|---|---|
| O que se quer que aconteça | A nota de um estado precisa trazer um texto novo a partir de 1º de março |
| Quem exige | Lei estadual. Conferida por Lívia com a contabilidade |
| Padrão, opção, ponto, ao lado | Procurados em 10 de janeiro. Não há ponto na impressão da nota |
| O que será alterado, e o que o trecho lê | Uma linha da rotina de impressão. Lê o estado e a data da nota |
| Custo agora e por atualização | 2 dias; até 6 dias se a rotina vier alterada |
| Quem paga as próximas | Financeiro, com aceite de Lívia por escrito |
| Quando sai | Na versão de setembro, em que o fornecedor prometeu o texto. Chamado aberto |
| Como sabemos que funciona | Três notas de teste: do estado, de outro estado, e do estado com data anterior |
| O que acontece se a data passar | Volta à reunião de arquitetura. Não se renova sozinha |

A linha que mais faz diferença é a sexta. Ela não pune ninguém. Ela põe a pessoa que recebe o benefício na mesma mesa que a conta.

## Como retirar uma alteração sem susto

1. **Descubra o que ela lê e o que grava.** Se ninguém sabe, leia o código com a pessoa mais antiga do lado.
2. **Pergunte por turno e por época do ano**, e confira no registro de uso. Fechamento anual, safra e feriado contam.
3. **Escreva três testes do que ela faz hoje**, inclusive o comportamento estranho. Alguém pode depender dele.
4. **Ofereça o caminho novo antes de fechar o velho**, e deixe os dois convivendo por um ciclo completo.
5. **Desligue sem apagar**, com data para religar em minutos.
6. **Volte ao lugar do trabalho** depois de alguns dias, e procure caderno, planilha e bilhete colado na tela.

## O que combinar com a consultoria

A proposta de Íris era a resposta natural ao contrato que existia. Mude o contrato, e a proposta muda. Quatro linhas costumam caber sem briga:

| Combinado | Por que ajuda | O que custa |
|---|---|---|
| Toda proposta diz que opção e que ponto foram procurados | O caminho barato aparece antes do caro | Mais meia hora por proposta, que alguém paga |
| Alteração no núcleo só com assinatura de quem mantém | Quem refaz é ouvido | A urgência vira conversa |
| A entrega inclui o que a peça lê, o que grava e os testes | A próxima pessoa não começa do zero | Preço maior por entrega |
| Existe uma remuneração por **evitar** código | A recomendação deixa de brigar com a receita | É difícil de medir, e dá para exagerar |

A última linha é a mais interessante e a mais frágil. Pagar por código evitado convida a inventar código que seria evitado. Um valor fixo por mês para aconselhar, separado das horas de programação, resolve parte do problema com menos conta.

## Exercícios

::: exercicio 1. Que caminho é este?
Classifique cada peça em configurar, estender ou mudar o núcleo, e diga em que ela se apoia:

a) um relatório novo, feito em casa, que lê por uma interface publicada;
b) um relatório novo, feito em casa, que lê três tabelas internas;
c) a mudança do texto de uma mensagem em uma tela de textos que o fornecedor oferece;
d) um gatilho criado no banco de dados do ERP, que preenche um campo quando a remessa é gravada.
:::

::: solucao
a) Estender: apoia-se em algo publicado. b) Pela definição desta aula, mudar o núcleo: nada foi alterado, mas a peça depende de algo que pode mudar sem aviso. c) Configurar. d) Mudar o núcleo. O gatilho não está no programa do fornecedor e muda o que ele grava, por um lugar que ele não previu. É também o mais difícil de achar, porque não aparece na lista de programas.
:::

::: exercicio 2. O ponto em que muda a resposta
Uma extensão custa 8 dias agora e 2 de teste por atualização. Alterar o núcleo custa 3 agora e 10 quando a atualização toca no trecho. A partir de que chance $p$ a extensão pode compensar? Se $p = 40\%$, depois de quantas atualizações ela passa à frente?
:::

::: solucao
Precisa de $p \times 10 > 2$, ou seja, $p > 20\%$. Com 40%, $n^* = (8-3)/(4-2) = 2{,}5$: na terceira atualização a extensão já custou menos. Conferindo: depois de três, núcleo $3 + 3 \times 4 = 15$, extensão $8 + 3 \times 2 = 14$. Se você respondeu "sempre compensa", releia a primeira parte do teorema.
:::

::: exercicio 3. O que ela lê?
Uma alteração antiga dá desconto de 2% quando `total > 1000`. A nota da nova versão diz: "o campo total passa a incluir o frete". A junção automática não acusou conflito. A alteração ainda está certa? Que três pedidos de teste mostrariam a resposta?
:::

::: solucao
O texto da alteração está intacto, e o sentido mudou: pedidos de 950 com frete de 80 passam a ganhar desconto. Pelo teorema das duas mudanças, o fornecedor grava em `total` e a alteração lê `total`. Os testes: total de produtos 950 com frete 80 (não deveria ganhar), 1.001 com frete zero (deveria) e 1.000 com frete zero (não deveria). O segundo e o terceiro protegem a fronteira; só o primeiro pega o defeito novo.
:::

::: exercicio 4. A frase do fornecedor
O fornecedor escreve: "A solução é 100% configurável e livre de customização". Reescreva em quatro perguntas que ele possa responder com sim, não, um número ou um documento.
:::

::: solucao
Exemplos: "Mostre em qual tela se faz a nossa regra de validade; quem de vocês fará isso na demonstração?"; "Quantas peças escritas sob medida existem no cliente que vocês vão nos indicar como referência?"; "Onde está a lista de pontos de extensão, e com quanto aviso um deles pode ser retirado?"; "Nas duas últimas atualizações desse cliente, quantos dias levou o teste?". Uma boa pergunta pode receber uma resposta ruim. "É possível customizar?" não pode.
:::

::: exercicio 5. Escolha a resposta à falha
Para cada peça, decida se, quando ela falhar, a rotina deve seguir ou parar, e quem na empresa toma essa decisão: (a) o cálculo de pontos de fidelidade na venda; (b) a verificação de que o motorista tem licença para carga perigosa; (c) o envio de aviso ao cliente por mensagem; (d) a conferência de limite de crédito.
:::

::: solucao
(a) Seguir e recalcular depois; decide quem cuida do programa de fidelidade. (b) Parar; decide quem responde pela segurança do transporte, e há lei no assunto. (c) Seguir; o aviso vai para uma fila. (d) Aqui há resposta dupla: parar protege o caixa, seguir protege a venda. Uma saída usada é seguir até certo valor e parar acima dele. Quem decide é o financeiro, com vendas ouvida, e a escolha fica escrita. Se você respondeu que quem decide é a equipe técnica em qualquer dos quatro, volte à parte sobre a linha 3.
:::

## Questão de qualificação: a filial que ficou diferente

::: exercicio 6. O frigorífico e as onze alterações
Uma rede fictícia de frigoríficos tem um ERP e onze alterações no núcleo. A direção quer "núcleo limpo em doze meses". Os dados:

- Sete alterações servem só à unidade do Norte, que responde por 12% da receita. Ela trabalha com pesagem em barco, sem rede por até dois dias.
- Três são iguais a algo que a versão atual já traz.
- Uma calcula o bônus do pessoal da produção e foi feita por Hélio, que se aposenta em cinco meses.
- A última atualização levou 40 dias: 22 nas alterações do Norte, 9 na do bônus, 3 nas três repetidas, 6 em testes gerais.
- O fornecedor promete um módulo sem conexão "no próximo ano".
- A gerente do Norte, Dalva, soube do plano por um slide.

Escreva uma recomendação de até uma página: ordem de ataque, o que fica, o que precisa ser verificado antes e como começa a conversa com Dalva.
:::

::: solucao
Não há uma resposta única. Uma boa recomendação costuma ter estes traços.

**Ordem.** As três repetidas saem primeiro, mesmo rendendo só 3 dias: têm risco baixo e mostram que o plano anda. O bônus vem em seguida, apesar de ser uma só, porque a data que manda é a de Hélio, e não a dos doze meses. Ele leva 9 dias por atualização e mexe com o pagamento das pessoas. O que ele sabe precisa ser escrito e testado enquanto ele está na casa, com o crédito dele registrado.

**O Norte não é uma exceção de gosto.** Pesar sem rede é condição do lugar. O pedido é imposto de fora e toca o fundo do sistema, e é o quadro em que mexer no pacote é mais frequente. Retirar as sete em doze meses, confiando em um módulo prometido, transfere o risco para 12% da receita e para quem pesa no barco. Uma saída defensável é tirar a pesagem para uma aplicação ao lado, que guarda e envia quando há rede. Outra é manter as sete, com dona e custo declarado, até ver o módulo funcionando no barco.

**O que verificar.** Se as sete do Norte são mesmo sete, ou uma necessidade só, feita em sete pedaços. Quanto dos 22 dias é refazer e quanto é testar. Se alguma outra unidade usa a do bônus.

**A meta.** "Onze a zero em doze meses" premia tirar o que sai depressa e esconder o que é difícil. "Atualização em 15 dias, com zero parada no Norte" mede o que interessa. Retirando as três e a do bônus, a próxima cairia de 40 para uns 28 dias, se o resto se repetir.

**Dalva.** Antes do documento, uma visita ou uma ligação. A primeira pergunta é como se trabalha quando a rede cai, e não o que ela acha do plano. E um reconhecimento: ela devia ter sabido antes do slide.

**Correção, de 0 a 10.** Dois pontos para a ordem justificada com data e risco; dois para tratar o Norte como necessidade real; dois para contas coerentes com os 40 dias; dois para uma meta que não se cumpre escondendo trabalho; dois para uma primeira conversa com Dalva que possa mudar o plano. Perde dois quem usa a promessa do fornecedor como data.
:::

## Uma pesquisa pequena que faz falta

**Pergunta.** Em empresas brasileiras que usam o mesmo ERP, quantas horas por atualização cada alteração consome, e quanto disso depende de a atualização ter tocado no trecho?

**Método.** De quatro a seis empresas do mesmo setor. Para cada alteração: idade, linhas, se foi tocada na última atualização, horas de ajuste e horas de teste, tiradas do registro de chamados e conferidas em entrevista. Compare as tocadas com as não tocadas, dentro da mesma empresa.

**Ameaças.** Quem registra horas com cuidado talvez também cuide melhor do código, e a amostra ficaria otimista. As horas de teste costumam ser divididas por igual entre as alterações, e isso apaga a diferença que se quer medir. Quem se oferece para participar pode ser quem já limpou o núcleo.

**O que você entregaria.** O valor de $p$, que nenhuma obra lida nesta aula informa.

# lembrar
## O que está firme e o que ainda é palpite

**Está demonstrado, com as suposições escritas:** a partir de que ponto estender custa menos dias, e em que condição duas mudanças não se atrapalham. São contas, e valem se as entradas valem.

**Foi observado em poucos casos:** que empresas customizam para resolver desencontros que eram percebidos, que muitas customizações não se ligam à estratégia, e que o exigido por fora e fundo é o que mais leva a mexer no pacote. São estudos cuidadosos, com três, quatro, cinco organizações cada um.

**É palavra de fornecedor:** quanto se economiza com um núcleo intacto. O mecanismo é convincente. A medida independente não apareceu nesta busca.

**É recomendação desta aula:** a ordem das quatro perguntas, o limite de umas dez extensões, a exceção com data. Vieram de juntar as peças, e devem ser trocadas se a sua experiência registrada disser outra coisa.

Até onde lemos: das 28 obras desta aula, nove foram lidas só no resumo, entre elas quase todas as clássicas sobre customização, que são pagas. Delas, usamos o que o resumo diz.

## Um debate que continua aberto

::: debate Padronizar sempre, ou customizar com critério?
**De um lado**, o conselho mais repetido desde os anos 1990: adapte a empresa ao pacote. A favor dele estão as atualizações, a experiência da Força Aérea e o interesse, legítimo e declarado, de quem mantém um produto para milhares de clientes.

**Do outro**, a pesquisa que olhou por dentro. Light encontrou benefício real em alterações [@light2001]. Sia e Soh mostram que certo tipo de exigência costuma terminar em customização [@sia2007]. Ross e colegas, no meio do caminho, defendem o padrão e reconhecem o que ele arranca [@ross2006, p. 27].

Os dois lados falam de coisas diferentes. O primeiro pensa no conjunto: mil exceções razoáveis fazem um sistema que ninguém atualiza. O segundo pensa em cada uma: esta, aqui, era necessária. A saída desta aula é decidir uma a uma, com a conta do conjunto à vista. Quem só olha uma aprova todas. Quem só olha o conjunto recusa a que salvaria a operação.
:::

## O que ainda não se sabe

::: aberto Que fração das alterações cada atualização toca
É o $p$ da nossa conta. Decide a resposta em dias, e não o achamos publicado. Um fornecedor poderia calculá-lo com os próprios dados. A pesquisa proposta na parte anterior tenta de fora.
:::

::: aberto Encontrar por máquina a mudança de sentido
A ferramenta da equipe de Pernambuco achou 9 de 28 conflitos, e os autores apontam as limitações das ferramentas que geram testes [@dasilva2023, p. 2 e 38]. Um ERP acrescenta uma dificuldade: a regra depende de dados e de configuração, e não só do código. O que mudaria esta aula seria uma ferramenta que, lendo a sua alteração, dissesse com pouco erro o que ela lê e se a versão nova mexeu nisso.
:::

::: aberto Quem ganhou quando a porta foi trancada
A mudança do modelo da Microsoft é quase um experimento natural: mesma família de produto, antes e depois. Comparar horas de atualização, preço das parceiras e número de planilhas em volta do sistema mostraria se o custo caiu ou se mudou de lugar. A ameaça à validade é grande, porque a mesma época trouxe a passagem para a nuvem.
:::

## Quando rever o que você aprendeu aqui

Mude de ideia sobre estender se a sua lista mostrar que as peças nos pontos de encaixe quebram tanto quanto as alterações. Acontece com fornecedor que muda ponto sem aviso.

Mude de ideia sobre o produto se as exceções legítimas não param de crescer. Vinte exceções bem escritas, com dona e data, são uma frase: este pacote foi feito para outra empresa. Aí a conversa é a de [aula:escolhererp].

## Leve com você

- Aprove o gesto, e não a palavra "customizar".
- O preço vem do que a peça **lê**, e não de onde ela mora.
- Quem ganha com a alteração assina a linha das próximas atualizações.
- A resposta à falha é de quem responde pelo dano.
- Toda exceção nasce com data para morrer, e alguém confere a data.
