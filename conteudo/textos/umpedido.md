# ideia
## Profundidade é uma pergunta sobre motivos, e não uma contagem
A primeira passada seguiu dois pedidos e terminou com uma conta que incomoda: três controles na lista, dois de verdade. Esta parte leva a frase a sério. O que faz de uma pilha de controles uma **defesa em profundidade**?

::: definicao Defesa em profundidade, nesta aula
Um conjunto de controles tem profundidade diante de uma ameaça quando valem três coisas:
1. **Sequência.** Para causar o dano, a ameaça precisa vencer mais de um deles.
2. **Motivos diferentes.** O que faz um falhar não faz, por si, o outro falhar.
3. **Aviso.** A derrota de um deles deixa um sinal que alguém lê a tempo.
:::

A definição é da aula. Repare nas palavras "diante de uma ameaça". Os mesmos nove controles podem ter profundidade contra uma enxurrada de pedidos e nenhuma contra uma senha roubada. Perguntar "temos defesa em profundidade?" sem dizer contra o quê não tem resposta.

O catálogo de controles do NIST pede algo próximo. No item sobre arquitetura, manda **alocar** controles a lugares e camadas e garantir que eles operem de modo coordenado e se reforcem. Explica o ganho com dois argumentos: quem ataca precisa de mais trabalho, e a chance de ser visto aumenta. E faz um aviso pouco citado: controles em camadas podem atrapalhar uns aos outros, com bloqueio do sistema e alarmes em cascata [@nist80053, p. 199-200].

O segundo argumento, o de ser visto, é o que mais some nas apresentações. Uma camada que recusa em silêncio dá trabalho. Uma camada que recusa e **avisa** dá tempo.

## A ideia veio de lugares onde errar custa caro
"Defesa em profundidade" é expressão militar, e a engenharia nuclear foi quem a transformou em método. O grupo internacional de segurança da Agência Internacional de Energia Atômica publicou em 1996 um relatório só sobre ela. Descreve **cinco níveis**: evitar o desvio, controlar o desvio, controlar o acidente previsto, limitar o acidente grave e proteger a população se tudo falhar [@insag10, p. 8-12].

Três frases daquele relatório valem para um serviço de biblioteca.

- **A independência entre os níveis é elemento-chave.** O objetivo é que uma falha em um nível, ou mesmo em mais de um, não se espalhe para os seguintes [@insag10, p. 5].
- **Ter vários níveis não autoriza operar sem um deles.** Um nível em manutenção não é coberto pelos outros por decreto [@insag10, p. 5].
- **O último nível não desculpa os primeiros.** A resposta ao acidente não pode servir de justificativa para um projeto fraco [@insag10, p. 11].

Traduzidos para a renovação de empréstimo, os cinco níveis mostram um buraco na lista de nove. A tradução é da aula.

| Nível | Na usina | Na Cais |
|---|---|---|
| 1. Evitar | Projeto com folga, bons materiais | Formato rígido, papel mínimo, código revisado |
| 2. Controlar o desvio | Instrumentos que corrigem | Limite de pedidos, identidade |
| 3. Controlar o previsto | Sistemas de segurança | Dono do empréstimo, pedido repetido, saída permitida |
| 4. Limitar o grave | Contenção | Registro lido por alguém; poder de desligar uma conta |
| 5. Proteger as pessoas | Plano de emergência | Avisar Hugo, desfazer a renovação, contar o que houve |

Os nove controles moram quase todos nos três primeiros níveis. O nono, o registro, só vira nível 4 quando alguém o lê e pode agir. O nível 5 não está na lista: não é um controle do pedido, é uma promessa a quem foi atingido. Quem responde por ele está em [aula:respostaseguranca].

## Redundância, diversidade e separação são três coisas
Bev Littlewood e Lorenzo Strigini, da City University de Londres, passaram décadas medindo por que sistemas com partes repetidas falham juntos. Em 2004 levaram as ferramentas para a segurança. O artigo começa limpando o vocabulário [@littlewood2004, p. 5-7 do manuscrito].

| Palavra | O que é | Exemplo na Cais | Contra o que ajuda |
|---|---|---|---|
| Redundância | Mais de um do mesmo | Duas cópias da borda | Queda de uma máquina |
| Separação | Partes que não dividem causas | Chave da borda guardada longe da chave do serviço | Uma perda que levaria as duas |
| Diversidade forçada | Partes feitas de modos diferentes | Borda confere o token, serviço consulta o dono na base | Um engano comum a quem fez as duas |
| Diversidade sob medida | Cada parte é forte onde a outra é fraca | Papel mínimo atrás de uma conferência de formato | As ameaças que mais passam pela primeira |

A quarta linha é a definição mais exigente de profundidade que encontramos: cada camada deveria ser **especialmente forte contra o que mais passa pelas anteriores** [@littlewood2004, p. 7 do manuscrito]. Ela muda a conversa na hora de comprar. A pergunta deixa de ser "este produto é bom?" e passa a ser "ele pega o que os outros deixam?".

Duas cópias da mesma tranca, diante de quem tem a chave, contam como uma. Os autores registram que essa é a objeção clássica contra redundância em segurança, e respondem com calma: depende da ameaça. Copiar servidores protege contra incêndio. Não protege contra um defeito que está em todas as cópias [@littlewood2004, p. 7-8 do manuscrito].

## Quem discorda, e por quê
**"Camada demais é o problema."** Charles Perrow sustentou que defesas em profundidade também produzem complexidade e opacidade, e quem lembra isso é o próprio criador do modelo do queijo suíço, ao contar a história do modelo [@reason2006, p. 4]. Mais peças, mais interações que ninguém previu.

**"Segurança é sair dos alicerces."** Uma corrente prefere eliminar a classe de defeito a empilhar proteção contra ela. Se o serviço só consegue ler empréstimos de quem pediu, a conferência do dono deixa de depender da memória de quem programa. É um bom argumento a favor da camada 1, e não contra as outras.

**"Profundidade vira desculpa."** Se há nove controles, cada equipe pode achar que o cuidado é dos outros oito. Isso foi estudado fora da computação, e a seção "Quebre de propósito" volta ao assunto com casos.

As três críticas têm razão em condições diferentes, e nenhuma manda ter um controle só. Elas mandam saber **o que cada um acrescenta**.

## O que fica nas aulas vizinhas
Achar as ameaças antes de escolher controles é [aula:ameaca]. Confidencialidade, integridade e disponibilidade são [aula:cia]. Reduzir uma permissão com prova de uso é [aula:menorpriv]. Verificar identidade e contexto a cada pedido é [aula:zerotrust], e o cuidado com chaves é [aula:cripto]. O que a borda deve e não deve decidir, o limite de pedidos e a escolha entre abrir e fechar quando um controle quebra estão em [aula:gateway]. A peça posta na frente de um sistema antigo é [aula:fachada], e a que recebe extensões de fora é [aula:microkernel]. A conta de duas cópias que caem juntas está em [aula:c4din]. Aqui o fio é um só: seguir um pedido e perguntar, a cada parada, *por que motivo esta falha, e quem mais falha pelo mesmo motivo?*

# imagine
## O hospital acerta na sequência e esconde quem vigia
A visita ao hospital mostra bem três coisas. As paradas vêm em ordem. Cada uma olha algo diferente. E a etiqueta emprestada vence todas as que só olham a etiqueta.

Ela engana em três pontos.

**A visitante anda devagar e é vista.** No hospital, quem tenta a porta errada cinco vezes chama atenção sem que ninguém tenha planejado isso. Um serviço recusa cinco mil tentativas por minuto e continua com a mesma cara. A vigilância que o prédio tem de graça precisa ser construída no sistema.

**As paradas foram postas pela mesma pessoa.** No prédio, portaria e enfermagem têm chefias diferentes. Em um sistema, é comum que a mesma equipe, a mesma biblioteca e a mesma credencial de administração sustentem as nove paradas. Por fora são nove. Por dentro, três ou quatro.

**Quem ataca pode voltar amanhã.** A visitante tem uma tarde. Quem quer entrar em um sistema pode tentar por meses, aprender com cada recusa e escolher a parada mais fraca. Isso muda a conta: a média do hospital inteiro deixa de interessar, e o que importa passa a ser a pior porta.

A imagem também esconde quem espera do lado de fora. A avó sem documento, a pessoa cujo nome mudou, quem não sabe ler a placa: cada parada as segura mais do que segura quem veio enganar, porque quem veio enganar se preparou.

# preveja
## "Nove controles protegem mais do que três"
Protegem se os motivos forem diferentes. A intuição conta camadas, porque camadas aparecem no desenho. Os motivos não aparecem.

John Knight e Nancy Leveson testaram em 1986 a versão mais otimista dessa ideia, com programas feitos por equipes separadas. As falhas coincidiram muito mais do que a independência permitiria [@knight1986]. O experimento e a lição para sistemas estão contados em [aula:bff]. O que importa aqui é o motivo mais fundo, que Littlewood e Strigini repetem: equipes separadas acham difíceis as **mesmas partes** do problema. Separar as pessoas não separa a dificuldade.

## "Se cada um falha 1 vez em 10, os três falham 1 vez em mil"
A conta só vale com independência, e quase ninguém diz isso em voz alta. Littlewood e Strigini são duros: afirmar independência de falhas é difícil de justificar e raramente, se alguma vez, está correto [@littlewood2004, p. 5 do manuscrito].

Antes de ler a próxima seção, arrisque um palpite. Três controles falham 1 vez em 10, 1 em 20 e 1 em 50. Você **não sabe nada** sobre a ligação entre eles. Qual é a maior afirmação de segurança que pode fazer com honestidade: 1 em 10.000, 1 em 500 ou 1 em 50?

## "Um controle que nunca barrou nada está sobrando"
Ele pode estar desligado, pode ser desnecessário ou pode estar atrás de outro que barra tudo antes. As três situações produzem o mesmo relatório, com zero. A parte curta sugeriu um pedido errado de propósito, e a sugestão resolve a dúvida: com os da frente ligados, o teste mede o conjunto; com eles desligados em um ambiente de ensaio, mede aquele controle.

O contrário também engana. O controle que barra mais costuma ser o primeiro da fila, e não o melhor. Ele recebe tudo. O último só recebe o que sobrou, e cada recusa dele é uma notícia: significa que os outros falharam.

## "A borda moderna já resolve"
O tipo de falha que o pedido B representa tem nome, autorização quebrada no nível do objeto, e lidera a lista de riscos de APIs da OWASP desde 2019. Um estudo de 2026 dá uma ideia de como ela aparece. Bandana Kaur, de uma empresa do ramo, partiu dos 200 relatos públicos mais votados de uma plataforma de recompensas, classificou 107 e confirmou a falha em 84 [@kaur2026, p. 1 e 4]. Em 35 deles, 41,7%, a pessoa **fazia** algo com o objeto de outra: apagar, aprovar, transferir. Em 31, 36,9%, chegava ao objeto trocando o identificador [@kaur2026, p. 10]. A diferença entre os dois grupos cabe na margem de erro, e a ordem se inverte quando cada empresa pesa igual. O que fica de pé é que agir sobre o objeto alheio é tão comum quanto alcançá-lo.

Renovar o livro de Hugo é do primeiro grupo. A autora avisa que essa família está sub-representada nas orientações a quem programa [@kaur2026, p. 1]. Leia com dois cuidados. É um texto ainda sem revisão por pares, com classificação ajudada por modelo de linguagem. E a amostra não é sorteio: são os relatos mais votados, de empresas que pagam por relatos, em que financeiras e saúde aparecem pouco [@kaur2026, p. 22].

Um número do mesmo estudo derruba outro atalho. Trocar o identificador `31` por um código comprido e sorteado dificulta adivinhar. Mesmo assim, 39,2% dos casos com formato conhecido usavam identificadores que não eram sequências: códigos, nomes de usuário, e-mails [@kaur2026, p. 22]. Esconder o número não confere o dono.

# rodar
## Quatro pedidos, nove paradas
A história da primeira passada tinha dois pedidos. Acrescente mais dois, da mesma tarde. No **pedido C**, alguém com a senha de Nara, em outro aparelho, renova os livros dela e lê o histórico. No **pedido D**, o campo "endereço para receber o comprovante" vem com o endereço de uma máquina interna da biblioteca. Os casos e os tempos são inventados.

| Parada | A: o próprio | B: o de Hugo | C: senha roubada | D: endereço interno |
|---|---|---|---|---|
| 1. Conexão | passa | passa | passa | passa |
| 2. Limite | passa | passa | passa | passa |
| 3. Identidade | passa | passa | **passa**: a senha está certa | passa |
| 4. Formato | passa | passa | passa | passa, se a regra só pede "um endereço" |
| 5. Dono | passa | **para**, 38 ms | passa: o dono é Nara | passa |
| 6. Repetido | passa | não chega | passa | passa |
| 7. Papel mínimo | grava | não chega | grava | grava |
| 8. Saída | passa | não chega | passa | **para**, 71 ms |
| 9. Registro | anota | anota a recusa | anota tudo como normal | anota a recusa |

Leia a coluna C de cima a baixo. Nove controles, nenhum defeito, e o pedido errado chega ao fim em 76 ms, com uma linha impecável no registro. A única pista é o aparelho novo, e ninguém a procurou. É para essa coluna que a pergunta "temos defesa em profundidade?" precisa ser feita, e nela a resposta da Cais é não.

A coluna D traz outra surpresa. O controle 8 funcionou, e funcionou **depois** da gravação. A renovação valeu e o comprovante não saiu. Nara verá um erro para algo que deu certo, e provavelmente vai tentar de novo. É aí que o controle 6, pensado para outro problema, a salva de uma renovação dupla. Um controle tardio precisa dizer o que acontece com o que já foi feito.

## O que se pode afirmar sem saber nada sobre a ligação
O desafio da parte curta usa três controles que falham 1 vez em 10, 1 em 20 e 1 em 50. Com independência, 1 pedido errado em 10.000 passa pelos três. E sem supor nada?

::: teorema A faixa honesta
Sejam $p_1, \dots, p_n$ as chances de cada controle deixar passar um pedido errado, e $P$ a chance de **todos** deixarem. Então
$$ \max\Big(0,\ \sum_{i=1}^{n} p_i - (n-1)\Big)\ \le\ P\ \le\ \min_i p_i $$
e os dois extremos podem acontecer.
:::

::: demonstracao
**Por cima.** Se todos deixam passar, o melhor deles deixou. Então $P$ não passa da chance do melhor. O limite é atingido quando as falhas se encaixam: sempre que o melhor falha, os outros falham também.

**Por baixo.** A chance de ao menos um barrar é no máximo a soma das chances de cada um barrar, $\sum_i (1-p_i) = n - \sum_i p_i$. Logo $P \ge 1 - n + \sum_i p_i$, e nenhuma chance é negativa. O limite zero é atingido quando as falhas se evitam, o que é possível se a soma dos $p_i$ é no máximo $n-1$ e os controles são bem escolhidos.
:::

Para o desafio, a faixa vai de zero a **1 em 50**. Quem não sabe nada sobre a ligação pode afirmar que os três juntos são tão bons quanto o melhor deles. Só isso. Todo o resto da promessa, de 1 em 50 até 1 em 10.000, vem de uma informação que a equipe precisa ter e mostrar.

| O que a equipe sabe | O que pode afirmar |
|---|---|
| Nada sobre a ligação | No máximo 1 em 50 |
| Os dois primeiros caem juntos, 1 vez em 10, como no desafio, e o terceiro não tem nada em comum com eles | 1 em 500 |
| Os três falham por motivos sem relação, e há teste que mostra isso | 1 em 10.000 |
| O terceiro é forte justamente no que passa pelos outros | Melhor que 1 em 10.000 |

A segunda linha esconde uma piora. Se o segundo controle continuasse falhando 1 vez em 20, o par passaria no máximo 1 vez em 20, pelo teorema, e o conjunto no máximo 1 em 1.000. O desafio supõe mais: ao dividir a credencial, o controle melhor passa a falhar tanto quanto o pior. A dependência não tirou só uma camada da conta. Tirou a melhor das duas.

A última linha surpreende quem aprendeu que independência é o ideal. Ela é só o meio do caminho.

O catálogo do NIST parece mais severo que o teorema. Diz que a suposição prudente é confiar em um conjunto tanto quanto na sua parte **menos** confiável, e que empilhar camadas não eleva essa confiança [@nist80053, p. 261]. O teorema diz que o conjunto vale ao menos a **melhor** parte. As duas frases respondem a perguntas diferentes, na leitura da aula. A do teorema supõe que cada controle, ao falhar, só deixa de barrar. A do NIST cobre a parte que, ao falhar, passa a trabalhar contra as outras: um filtro invadido que lê o tráfego, uma ferramenta de administração que desliga o resto. Antes de usar a faixa honesta, pergunte de cada controle: *se ele for tomado, só deixa de ajudar, ou começa a atrapalhar?*

## A ligação tem fórmula
Para ver de onde vem a diferença, é preciso parar de falar de "um pedido errado" e falar de **tipos** de pedido errado. Alguns são fáceis de pegar para qualquer controle. Outros são difíceis para todos.

::: teorema Duas camadas e a covariância
Seja $x$ um tipo de pedido errado, sorteado conforme a frequência com que aparece. Sejam $a(x)$ e $b(x)$ as chances de as camadas A e B deixarem $x$ passar, com falhas independentes **para cada $x$ fixo**. Então a chance de um pedido errado passar pelas duas é
$$ P = \bar a\,\bar b + \operatorname{cov}(a, b) $$
em que $\bar a$ e $\bar b$ são as médias de cada camada.
:::

::: demonstracao
Para $x$ fixo, a chance de passar pelas duas é $a(x)\,b(x)$. Sobre todos os tipos, é a média $E[a\,b]$. Pela definição de covariância, $\operatorname{cov}(a,b) = E[a\,b] - E[a]\,E[b]$. Isolando $E[a\,b]$, vem o resultado.
:::

A equação é usada há décadas para programas repetidos, e Littlewood e Strigini a levaram para detecção de ataques [@littlewood2004, p. 11-12 do manuscrito]. Ela diz três coisas.

**A mesma camada duas vezes é pior do que parece.** Se $b = a$, então $P = E[a^2]$, que nunca é menor que $\bar a^2$, porque a variância não é negativa. A igualdade só vale se todos os tipos forem igualmente difíceis. Isso acontece mesmo com cópias que falham por sorteios separados.

**Nem equipes separadas zeram a covariância.** Se o que é difícil para uma é difícil para a outra, ela é positiva.

**O ideal é a covariância negativa.** A camada B pega o que A deixa. É a diversidade sob medida escrita em uma fórmula.

## Os nove controles contra seis tipos de problema
O programa põe números inventados na lista da Cais. A tabela `passa` traz a chance de um tipo de problema passar por cada controle; o que não está escrito passa sempre. O registro ficou de fora porque não barra nada. No fim, compara a média verdadeira com a conta de multiplicar as médias.

```python rodar
from math import prod

parte = {
    "escuta": 0.1,
    "enxurrada": 0.3,
    "senha roubada": 0.2,
    "livro alheio": 0.2,
    "campo estranho": 0.1,
    "repetição": 0.1,
}
passa = {
    "conexão": {"escuta": 0.01},
    "limite": {"enxurrada": 0.05, "senha roubada": 0.9},
    "identidade": {"senha roubada": 0.6, "enxurrada": 0.5},
    "formato": {"campo estranho": 0.1},
    "dono": {"livro alheio": 0.02},
    "repetido": {"repetição": 0.05, "enxurrada": 0.8},
    "papel": {"campo estranho": 0.3, "senha roubada": 0.9},
    "saída": {"campo estranho": 0.5},
}


def passa_todos(ataque):
    return prod(c.get(ataque, 1) for c in passa.values())


def media(controle):
    return sum(parte[a] * controle.get(a, 1) for a in parte)


for ataque in parte:
    print(f"{ataque:15}{passa_todos(ataque):7.1%}")
verdade = sum(parte[a] * passa_todos(a) for a in parte)
ingenua = prod(media(c) for c in passa.values())
print(f"{'média real':15}{verdade:7.1%}")
print(f"{'multiplicando':15}{ingenua:7.1%}")
```

A multiplicação errou, e errou para o lado que ninguém espera: previu 25,8%, e a média real é 11,5%. O motivo é bom. Os controles da Cais são especialistas, cada um forte onde os outros não olham. A covariância trabalha a favor.

Agora veja a linha da senha roubada: **48,6%**. Quase metade passa. O conjunto tem uma média respeitável e uma porta aberta. A média não mente; ela responde a outra pergunta.

```svg alt="Barras com a chance de cada tipo de problema passar por todos os controles: escuta 1%, enxurrada 2%, senha roubada 49%, livro alheio 2%, campo estranho 1,5% e repetição 5%; uma linha marca a média de 11,5%" legenda="Cinco barras quase somem e uma domina. A linha tracejada é a média, o número que costuma ir para a reunião. Quem ataca olha a barra maior."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">passa por todos os controles</text><text x="140" y="61" font-size="15" text-anchor="end" fill="#e6edf3">escuta</text><rect x="150" y="45" width="3" height="22" rx="4" fill="#34d399"/><text x="388" y="62" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">1%</text><text x="140" y="97" font-size="15" text-anchor="end" fill="#e6edf3">enxurrada</text><rect x="150" y="81" width="7" height="22" rx="4" fill="#34d399"/><text x="388" y="98" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">2%</text><text x="140" y="133" font-size="15" text-anchor="end" fill="#e6edf3">senha roubada</text><rect x="150" y="117" width="165" height="22" rx="4" fill="#fb8b8b"/><text x="388" y="134" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">48,6%</text><text x="140" y="169" font-size="15" text-anchor="end" fill="#e6edf3">livro alheio</text><rect x="150" y="153" width="7" height="22" rx="4" fill="#34d399"/><text x="388" y="170" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">2%</text><text x="140" y="205" font-size="15" text-anchor="end" fill="#e6edf3">campo estranho</text><rect x="150" y="189" width="5" height="22" rx="4" fill="#34d399"/><text x="388" y="206" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">1,5%</text><text x="140" y="241" font-size="15" text-anchor="end" fill="#e6edf3">repetição</text><rect x="150" y="225" width="17" height="22" rx="4" fill="#34d399"/><text x="388" y="242" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">5%</text><path d="M189 38V262" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="189.1" y="282" font-size="15" text-anchor="middle" fill="#facc15">média 11,5%</text></svg>
```

::: teorema Quem escolhe não encontra a média
Se quem ataca pode escolher o tipo $x$, a chance de passar é $\max_x P(x)$, em que $P(x)$ é a chance de $x$ passar por todos os controles. Ela é sempre maior ou igual à média, e só é igual se todos os tipos que aparecem passam com a mesma chance.
:::

::: demonstracao
A média é uma soma de $P(x)$ com pesos que somam 1. Uma média com pesos nunca passa do maior valor. Se algum tipo com peso positivo tem $P(x)$ menor que o máximo, a média fica estritamente abaixo.
:::

Daí sai a regra para gastar o próximo real. Melhorar o formato de 1,5% para 0,1% muda a média em 0,14 ponto e não muda nada para quem escolhe. Melhorar a identidade de modo que a senha roubada passe pela metade das vezes de antes derruba a pior porta de 48,6% para 24,3%. **Comece sempre pela linha maior, e não pelo controle preferido.** A média serve para erros sem intenção, como o pedido repetido por um celular sem sinal. O máximo serve para quem quer entrar.

O modelo tem um limite que precisa ficar à vista. Quem ataca combina passos: rouba a senha, espera, muda o formato. Os tipos deixam de ser caixinhas separadas, e aí a modelagem de ameaças faz melhor que a tabela.

## A ordem dos controles também se calcula
A parte curta disse que recusar cedo custa menos. Cedo quanto?

::: teorema A melhor fila de controles
Cada controle $i$ custa $c_i$ e recusa uma fração $r_i > 0$ do que chega, de modo independente dos outros. O custo médio por pedido é o menor possível quando os controles ficam em ordem crescente de $c_i / r_i$.
:::

::: demonstracao
Considere dois controles vizinhos, $i$ e depois $j$. Para cada pedido que chega ao par, o custo é $c_i + (1-r_i)\,c_j$. Na ordem trocada, $c_j + (1-r_j)\,c_i$. A primeira é menor ou igual quando $r_j\,c_i \le r_i\,c_j$, isto é, $c_i/r_i \le c_j/r_j$. A fração que sai do par, $(1-r_i)(1-r_j)$, é a mesma nas duas ordens, então a troca não muda o custo do resto da fila. Uma fila fora de ordem tem dois vizinhos invertidos; trocá-los não aumenta o custo. Repetindo, chega-se à ordem crescente.
:::

O programa confere a regra contra as 24 filas possíveis de quatro controles, em um dia comum e no meio de uma enxurrada. As frações de recusa são inventadas; os custos são os da parte curta.

```python rodar
from itertools import permutations

custo = {"limite": 2, "identidade": 6, "formato": 3, "dono": 9}


def esperado(ordem, recusa):
    total, chega = 0, 1
    for nome in ordem:
        total += chega * custo[nome]
        chega *= 1 - recusa[nome]
    return total


dias = {
    "dia comum": {"limite": 0.01, "identidade": 0.04, "formato": 0.01, "dono": 0.02},
    "enxurrada": {"limite": 0.90, "identidade": 0.50, "formato": 0.30, "dono": 0.02},
}


def resumo(recusa):
    contas = {o: esperado(o, recusa) for o in permutations(custo)}
    razao = tuple(sorted(custo, key=lambda n: custo[n] / recusa[n]))
    melhor = min(contas, key=contas.get)
    return razao, contas[melhor], max(contas.values()), melhor


for dia, recusa in dias.items():
    razao, menor, maior, melhor = resumo(recusa)
    print(dia, "->", " > ".join(razao))
    print(
        f"  menor {menor:.1f} ms, maior {maior:.1f} ms,",
        "regra certa" if razao == melhor else "regra falhou",
    )
```

Em um dia comum, a melhor e a pior fila diferem em menos de meio milissegundo, porque quase tudo o que chega é legítimo e passa por todos. Quem discute a ordem para ganhar tempo no dia comum está otimizando a coisa errada. No dia da enxurrada, a mesma escolha vale quase seis vezes: 3 contra 17 ms por pedido. **A ordem é uma decisão para o dia ruim.**

Duas restrições não aparecem na conta. O dono do empréstimo só pode ser conferido depois da identidade. E a hipótese de recusas independentes falha quando dois controles recusam os mesmos pedidos. Babu e colegas trataram esse caso em bancos de dados, com um método que olha a recusa **condicionada** ao que já passou e fica a um fator constante do melhor [@babu2004, p. 1-3]. A tradução prática: meça a recusa de cada controle na posição em que ele está.

## Cada camada também pode parar quem tem razão
Até aqui o erro era deixar passar. O outro erro é barrar quem deveria entrar, e ele se acumula na direção contrária.

::: teorema O preço de exigir todos
Se um pedido legítimo precisa passar por $n$ controles, e cada um o recusa por engano com chance $f_i$, de modo independente, a chance de ele ser recusado é $1 - \prod_i (1 - f_i)$, que nunca é menor que a maior das $f_i$ e nunca passa da soma delas.
:::

::: demonstracao
O pedido passa quando passa por todos, com chance $\prod_i (1-f_i)$. Cada fator é no máximo 1, então o produto não passa do menor deles, $1 - \max_i f_i$, e a recusa é pelo menos $\max_i f_i$. Pelo outro lado, a chance de ao menos uma recusa acontecer é no máximo a soma das chances de cada uma.
:::

Com nove controles que erram 2 vezes em mil, são 1,8% dos pedidos legítimos recusados. Em 50 mil renovações por mês, 893 pedidos. Nenhuma equipe viu nada de errado no seu controle.

A mesma conta vale para queda. Se cada controle fica no ar 99,9% do tempo e o pedido depende de todos, o conjunto fica 99,1%: umas 79 horas fora por ano, contra 9 de um só. Profundidade contra intrusão e disponibilidade puxam para lados opostos sempre que o controle, ao cair, **fecha**. Quais deveriam fechar e quais deveriam abrir é a escolha discutida em [aula:gateway]. O que esta conta acrescenta é o orçamento: cada controle novo precisa trazer a sua taxa de recusa injusta e a sua disponibilidade, ou alguém as descobrirá pelo telefone.

## As três propostas de Marisa, lidas por ameaça
A decisão da primeira passada era ganhar 16 milissegundos. Com a tabela dos quatro pedidos na mão, as três propostas deixam de ser parecidas.

| Proposta | Objeto alheio | Senha roubada | Repetição | O que muda de lugar |
|---|---|---|---|---|
| Tirar o dono e o repetido | de 1 camada para 0 | igual | de 1 para 0 | O erro passa a ser descoberto por Hugo |
| Reaproveitar a conexão | igual | igual | igual | Uma conexão aberta por mais tempo guarda a identidade por mais tempo |
| Responder antes de gravar | igual | igual | igual, se a chave for conferida antes da resposta | A falha da gravação vira um aviso posterior |

A primeira cumpre a meta tirando as **únicas** camadas de duas linhas. As outras duas mexem no tempo e deixam as contagens como estavam, com um cuidado cada. A segunda pede um prazo máximo para a conexão. A terceira pede que os controles 1 a 6 venham antes do "recebido", senão a pessoa recebe a promessa de um pedido que será recusado.

A regra geral cabe em uma linha: **antes de tirar um controle por tempo, conte as camadas que sobram para cada ameaça que ele pegava**. Se a resposta for zero em alguma, a discussão não é de desempenho.

## Quanto vale a próxima camada
Uma camada nova vale o dano que evita **a mais**, e não o que ela barraria sozinha. Se $N$ é o número de tentativas por ano, $L$ o custo de cada uma que passa, $P$ a chance de passar hoje e $Q$ a chance com a camada nova, o valor anual é $N\,L\,(P - Q)$.

Para a Cais, com números inventados: 200 tentativas por ano com senha roubada, 500 com campo estranho, e R\$ 90 de trabalho para desfazer cada caso.

| Proposta | Antes | Depois | Casos evitados por ano | Valor por ano |
|---|---|---|---|---|
| Segunda prova em aparelho novo | 48,6% | 24,3% | 48,6 | R\$ 4.374 |
| Outro filtro de formato | 1,5% | 0,1% | 7 | R\$ 630 |

O filtro pode ser excelente. Ele chega tarde, onde sobrou pouco para pegar. A conta também mostra o que não sabe: R\$ 90 é o trabalho da biblioteca, e não o susto de quem teve o histórico de leitura visto. Quando o dano cai em outra pessoa, o $L$ da planilha é pequeno demais, e a decisão precisa de outra régua além do dinheiro.

## Tempo é o que o aviso compra
Falta o terceiro item da definição. Suponha que cada tentativa que falha seja notada, por alguém que age, com chance $d$. A chance de fazer $k$ tentativas sem ser notado é $(1-d)^k$, e o número médio de tentativas até ser notado é $1/d$.

| Chance de cada recusa ser notada | Tentativas até ser notado, em média | Chance de 20 passarem despercebidas |
|---|---|---|
| 0% (registro que ninguém lê) | nunca | 100% |
| 1% | 100 | 82% |
| 10% | 10 | 12% |
| 30% | 3,3 | 0,08% |

Entre a primeira e a segunda linha não há tecnologia nova. Há uma pessoa com tempo, um critério e permissão para agir. O registro que anota as recusas, a correção da parte curta, é a condição para sair da primeira linha. Não é a saída. O caso de Singapura, adiante, mostra o intervalo entre as duas coisas em dias.

# linhas
## Nove controles, nove motivos para falhar
A parte curta disse o que cada controle faz. A tabela diz o que cada um **não** vê e que coisa, ao quebrar, o derruba. A última coluna é a mais importante da aula: onde a mesma resposta aparece duas vezes, há menos camadas do que o desenho mostra.

| Controle | Pega | Não vê | Cai junto com |
|---|---|---|---|
| 1. Conexão cifrada | Quem escuta ou altera no caminho | Quem está em uma das pontas | Certificado, relógio, autoridade que o emitiu |
| 2. Limite de pedidos | Volume e pressa | Um pedido errado por dia | Contador compartilhado; ver [aula:gateway] |
| 3. Identidade | Quem não prova quem é | Quem prova com uma senha roubada | Emissor de tokens e a chave dele |
| 4. Formato | Campo torto, tamanho absurdo | Pedido bem escrito e errado | Biblioteca de leitura; contrato desatualizado |
| 5. Dono do empréstimo | O objeto de outra pessoa | O próprio dono enganado | A base que diz de quem é; a identidade do passo 3 |
| 6. Pedido repetido | A segunda via do mesmo pedido | Um pedido novo e indevido | A memória das chaves já vistas |
| 7. Papel mínimo | O alcance de quem passou | O mau uso dentro do permitido | A senha do serviço; quem administra o banco |
| 8. Saída permitida | Conversa com destino estranho | Vazamento por um destino da lista | A regra de rede; quem a edita |
| 9. Registro | Nada, sozinho | O que não foi escrito | O disco, o relógio, quem pode apagar |

O quinto controle depende do terceiro. Se a identidade está errada, o serviço confere com perfeição o dono errado. Isso não é defeito de projeto; é o limite dele. Contra uma senha roubada, os controles 3 e 5 contam como **um**.

## Três pares que se ajudam, e um que se atrapalha
**Conexão e repetição.** A versão 1.3 do TLS tem um modo em que o aparelho manda dados já na primeira mensagem, para ganhar uma ida e volta. A própria norma avisa que, para esses dados, não há garantia contra repetição entre conexões [@rfc8446, p. 18]. Quem captura a mensagem pode reenviá-la. Uma economia de tempo no controle 1 aumenta o trabalho do controle 6. Consulta de catálogo tolera isso. Renovação, só se a chave de repetição estiver funcionando.

**Repetição e formato.** O rascunho da IETF para o cabeçalho de idempotência, de novembro de 2026, prevê que o serviço guarde uma impressão digital do conteúdo junto com a chave. Se a mesma chave chega com outro conteúdo, o pedido falha, e a resposta antiga não é devolvida [@idempotencia2026, p. 4-5]. Sem isso, uma chave reaproveitada por engano devolve a Nara a resposta de outro pedido. Ainda é um rascunho e pode mudar.

**Saída e papel mínimo.** Um serviço enganado por um endereço dentro do pedido pode fazer, em nome próprio, uma chamada para onde não deveria. A OWASP recomenda lista de destinos permitidos quando eles são conhecidos, na aplicação **e** na rede [@owaspssrf]. As duas listas parecem repetição. Uma mora no código, outra na infraestrutura; quem edita uma não edita a outra. São motivos diferentes.

**Registro e todos os outros.** Este é o par que se atrapalha. Quanto mais o registro guarda, mais ele vira um alvo. A OWASP pede para registrar falhas de validação, de entrada e de permissão, e pede para deixar fora senhas, tokens e dado pessoal delicado [@owasplog]. Um controle feito para investigar vazamentos não pode ser o próximo vazamento. Como tratar o identificador de Nara dentro dele é assunto de [aula:protecao].

## A linha 5 pode ser escrita de três jeitos
"Confere de quem é o livro" parece uma instrução só. Os três jeitos abaixo passam no teste feliz, e só um resiste a uma tarde ruim.

**Buscar e comparar.** O serviço lê o empréstimo pelo número e compara o dono. Funciona enquanto **cada** função nova se lembrar de comparar. É a forma mais comum e a que mais falha por esquecimento.

**Buscar já com o dono.** A consulta pede "o empréstimo 31 **de Nara**". Se não existe, volta vazio, e a resposta é "não encontrado". Não há segundo passo para esquecer.

**Deixar o banco recusar.** Uma regra na própria base só mostra as linhas de quem está pedindo, qualquer que seja a consulta. É a camada que continua de pé quando o código erra.

A primeira sozinha é uma camada. A segunda com a terceira são duas, e com motivos diferentes: uma mora no código do serviço, a outra na configuração do banco. Um grupo de pesquisadores publicou em 2026 uma variação para sistemas antigos: interceptar a consulta na saída do programa e acrescentar a condição do dono. O diagnóstico deles coincide com o desta aula. A identidade é conferida nas camadas de cima, e a consulta final confia só no número [@idoracle2026, p. 1]. Lemos o resumo, que descreve o desenho; os resultados não foram examinados aqui.

## Camada fora do caminho não é camada
A lista de nove descreve **um** caminho, o do celular. A Cais tem outros. Uma rotina da madrugada renova empréstimos de quem está em viagem. O balcão usa um sistema antigo que fala direto com o banco. Uma parceira de escolas chama o serviço por dentro da rede. Para cada um, risque os controles que ele não visita.

| Caminho | Controles visitados | O que fica de pé contra o objeto errado |
|---|---|---|
| Celular | 1 a 9 | Dono, papel mínimo |
| Rotina da madrugada | 5 a 9 | Dono, se a rotina disser em nome de quem age |
| Balcão antigo | 7 | Papel mínimo, com a permissão do balcão inteiro |
| Parceira de escolas | 3 a 9, com a identidade da escola | Dono, se a escola informar a pessoa |

O balcão tem uma camada. Se alguém o alcança, os outros oito controles não existem. Um desenho honesto traz os quatro caminhos, e a profundidade do sistema é a do **pior** deles, pelo mesmo motivo do teorema de quem escolhe. Quando dois caminhos precisam da mesma proteção, ela deve morar no trecho que os dois atravessam. Para o dono do empréstimo, esse trecho é o banco.

## Quando um controle precisa ser desligado
Vai acontecer: uma atualização, um defeito, uma recusa em massa de gente legítima às seis da tarde. O relatório nuclear diz que a existência de várias camadas não justifica continuar operando sem uma delas [@insag10, p. 5]. Uma biblioteca não é um reator e pode aceitar mais risco. Mesmo assim, a regra vira cinco perguntas que cabem em uma mensagem.

1. Que ameaça fica com uma camada a menos? Quantas sobram para ela?
2. O que substitui o controle enquanto isso, mesmo que pior? Um limite mais baixo, uma revisão manual.
3. Quem está olhando os sinais que ele dava?
4. A que horas ele volta, e quem o religa se a pessoa que desligou for dormir?
5. Como se prova que voltou? Um pedido errado, mandado de propósito.

A quinta é a que se esquece. Um controle religado e mal configurado aparece verde no painel e não barra nada. É o mesmo zero de quem nunca barrou nada em um ano.

## A linha 9 é a única que não protege este pedido
Os oito primeiros agem antes do dano. O nono age para o **próximo** pedido. Por isso ele sempre perde a disputa por tempo e dinheiro: retire-o e nada piora hoje.

O NIST pede que a organização escolha os tipos de evento a registrar e **justifique** por que eles são suficientes para investigar depois [@nist80053, p. 66]. A palavra "justifique" evita os dois exageros. Registrar tudo enche o disco e esconde o sinal. Registrar só o sucesso foi o erro da parte curta.

Quatro perguntas testam o registro da Cais em dez minutos:

1. Nara tenta o livro de Hugo. A linha aparece? Diz quem, qual objeto e o motivo da recusa?
2. Alguém recebe um aviso se ela tentar vinte livros de vinte pessoas?
3. Essa pessoa pode fazer algo sem pedir licença a outra?
4. Quem administra o serviço consegue apagar a linha?

A terceira é a que mais reprova.

## O que a lei brasileira pede, em termos de camadas
A LGPD não fala em profundidade. Ela pede medidas de segurança, **técnicas e administrativas**, aptas a proteger os dados, e manda observá-las desde a concepção do serviço [@lgpd, art. 46]. Diz também que o tratamento é irregular quando não fornece a segurança que a pessoa pode esperar, considerados o modo, os riscos e as técnicas disponíveis na época [@lgpd, art. 44]. O texto é o atualizado pela Câmara, lido em 29 de dezembro de 2026.

Duas palavras do art. 46 ajudam a nossa lista. "Administrativas" quer dizer que a frase sobre quem age ao primeiro aviso é uma medida de segurança, tanto quanto o filtro. "Concepção" quer dizer que a conferência do dono não pode ser um conserto de depois.

A autoridade de Singapura, com outra lei, chegou perto da ideia de camadas ao explicar o que é um arranjo razoável. Diz que não adianta ter barreiras fortes na rede e uma senha de administração fácil de adivinhar, porque um único ponto de entrada é tudo de que alguém precisa. E completa que a cobertura não tem de ser perfeita, e sim razoável nas circunstâncias [@sgpdpc2019, item 52]. Em bancos brasileiros há regras próprias, e elas são assunto de [aula:cmn5274]. O enquadramento de um caso real é trabalho para o jurídico.

## Quantos testes sustentam uma frase forte
"Os três controles são independentes" é uma afirmação sobre o mundo, e se testa. Quantos pedidos errados é preciso mandar?

Se nenhum de $n$ pedidos de teste passa, a maior taxa ainda compatível com o resultado, com 95% de confiança, é $1 - 0{,}05^{1/n} \approx 3/n$. A conta e os cuidados estão em [aula:apetite]. Para sustentar 1 em 10.000 são precisos cerca de **30.000** pedidos errados sem nenhuma passagem. E eles precisam representar os que virão, o que nenhum teste garante.

| Pedidos errados de teste, nenhum passou | O que dá para afirmar |
|---|---|
| 50 | Menos de 6 em 100 |
| 300 | Menos de 1 em 100 |
| 30.000 | Menos de 1 em 10.000 |

Um teste de invasão com 50 tentativas é útil: acha portas abertas. Não prova que elas não existem. Quando alguém disser "1 em 10.000", pergunte de onde vieram os 30.000.

## Uma lista de verificação para contar camadas de verdade
O método é da aula e cabe em uma folha. Para cada controle, preencha seis colunas. Depois conte quantas respostas **diferentes** existem em cada uma.

| Coluna | Pergunta | Sinal de camada repetida |
|---|---|---|
| Segredo | Que credencial ou chave o sustenta? | A mesma em dois controles |
| Código | Que biblioteca ou produto decide? | A mesma versão, atualizada no mesmo dia |
| Dado | Que base ele consulta para decidir? | Os dois leem o mesmo cadastro |
| Pessoa | Quem pode mudá-lo ou desligá-lo? | Um administrador para todos |
| Lugar | Onde roda? | A mesma máquina, conta ou rede |
| Suposição | O que ele supõe que outro já fez? | "A borda já conferiu" |

A comissão nuclear dos Estados Unidos usa uma lista parecida desde os anos 1990. Separa seis tipos de diversidade: de pessoas, de projeto, de programa, de função, de sinal e de equipamento [@nureg6303, p. 3-5]. O mesmo guia define o objetivo da análise em uma frase que serve aqui: achar os pontos em que uma falha comum **não é compensada** nem por diversidade nem por profundidade [@nureg6303, p. iii].

Se o segredo é o mesmo em três linhas, elas contam como uma para quem roubar esse segredo, e como três para quem errar o formato. A resposta depende da ameaça, como a definição pedia desde o começo.

# quebre
## O registro no fim da fila, e a causa que ele revela
O erro da parte curta parece pequeno: o registro foi desenhado como a nona parada, e quem para na quinta não chega lá. Ele nasce de um hábito. A equipe desenhou o caminho do pedido **que dá certo**, e pôs cada controle nesse caminho. As recusas ficaram fora do desenho, e por isso ficaram fora do registro.

Os casos a seguir têm relatório oficial. Em cada um, a pergunta é a mesma da tabela de camadas: o que falhou, com quem dividia o motivo e quem viu.

## Singapura, 2018: a camada que segurou e o aviso que ninguém acionou
Entre 27 de junho e 4 de julho de 2018, alguém copiou dados de 1.495.364 pacientes da rede pública SingHealth, e a lista de remédios de 159 mil deles. A autoridade de proteção de dados do país publicou a decisão com os fatos admitidos pelas duas organizações responsáveis [@sgpdpc2019, item 19]. Vale ler como quem segue um pedido.

1. **Agosto de 2017.** Uma estação de trabalho é infectada, provavelmente por uma mensagem falsa [@sgpdpc2019, item 20].
2. **Até maio de 2018.** Duas contas esquecidas são tomadas. Uma era de administração, de reserva, com senha fácil de deduzir. A outra tinha poderes completos e ninguém a usava [@sgpdpc2019, item 21].
3. **Servidores que deveriam ter saído.** As contas abrem servidores antigos, com desligamento planejado desde a migração de junho de 2017, e ainda ligados à base [@sgpdpc2019, item 22].
4. **A base recusa.** Faltava a credencial do banco. De fim de maio a meados de junho, várias tentativas falham [@sgpdpc2019, item 23].
5. **11 a 13 de junho.** Uma administradora do banco percebe as tentativas. No dia 13 está claro para ela que alguém tenta entrar. Um grupo de conversa é criado [@sgpdpc2019, itens 24 e 25].
6. **26 de junho.** Uma falha no próprio aplicativo entrega a credencial do banco [@sgpdpc2019, item 26].
7. **27 de junho a 4 de julho.** Consultas em massa saem pela estação infectada. Param quando um analista, olhando um monitor de **desempenho**, estranha as consultas e, com colegas, as derruba [@sgpdpc2019, itens 27 e 29].
8. **9 de julho.** A direção fica sabendo [@sgpdpc2019, item 31].

```svg alt="Linha do tempo de junho e julho de 2018: dia 11, tentativas notadas; dia 13, suspeita clara; dia 26, credencial obtida; dia 27, começa a cópia; 4 de julho, consultas derrubadas; 9 de julho, direção avisada" legenda="A faixa amarela são os 14 dias entre a suspeita clara e o começo da cópia. A camada do banco segurou esse tempo. O tempo não foi usado."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">Singapura, 2018</text><path d="M110 52V302" stroke="#a9b7c6" stroke-width="3"/><rect x="103" y="96" width="14" height="116" fill="#facc15" fill-opacity="0.45"/><text x="94" y="61" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">11 jun</text><circle cx="110" cy="56" r="7" fill="#facc15"/><text x="128" y="61" font-size="15" text-anchor="start" fill="#e6edf3">tentativas notadas</text><text x="94" y="101" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">13 jun</text><circle cx="110" cy="96" r="7" fill="#facc15"/><text x="128" y="101" font-size="15" text-anchor="start" fill="#e6edf3">suspeita clara</text><text x="94" y="181" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">26 jun</text><circle cx="110" cy="176" r="7" fill="#fb8b8b"/><text x="128" y="181" font-size="15" text-anchor="start" fill="#e6edf3">credencial obtida</text><text x="94" y="217" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">27 jun</text><circle cx="110" cy="212" r="7" fill="#fb8b8b"/><text x="128" y="217" font-size="15" text-anchor="start" fill="#e6edf3">começa a cópia</text><text x="94" y="261" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">4 jul</text><circle cx="110" cy="256" r="7" fill="#34d399"/><text x="128" y="261" font-size="15" text-anchor="start" fill="#e6edf3">consultas derrubadas</text><text x="94" y="305" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">9 jul</text><circle cx="110" cy="300" r="7" fill="#6aaeff"/><text x="128" y="305" font-size="15" text-anchor="start" fill="#e6edf3">direção avisada</text><text x="128" y="140" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">14 dias de aviso</text></svg>
```

A credencial do banco, a nossa camada 7, **funcionou**. Segurou quem já tinha passado por todas as outras e produziu o sinal. Entre a suspeita clara e o começo da cópia passaram catorze dias. A decisão registra que os dois responsáveis pela resposta sabiam, que um deles esperou passivamente por notícias, que o outro esteve fora do país até 18 de junho sem deixar substituto, e que a equipe de incidentes nunca foi acionada formalmente [@sgpdpc2019, itens 28 e 30].

Nenhum controle técnico a mais teria a mesma força que uma frase escrita antes: *"três tentativas de entrar no banco com usuário inexistente acionam a equipe, e qualquer administradora pode fazer isso"*. A leitura é da aula.

Dois detalhes protegem contra a conclusão fácil. A autoridade aceitou que **não ter** um alarme para consultas em massa não era falta, porque a ferramenta era incomum no setor de saúde [@sgpdpc2019, item 118]. Razoável e suficiente são réguas diferentes. E a regra de troca de senha existia: foi empurrada para todos os servidores, menos para os que tinham uma opção que a recusava, entre eles os antigos [@sgpdpc2019, item 112]. A política estava em vigor em todo lugar, exceto onde importou.

A decisão multou a rede em 250 mil dólares de Singapura e a empresa de tecnologia em 750 mil [@sgpdpc2019, itens 136 e 137].

## Uma chave, muitas portas
Em 2023, um grupo entrou em caixas de correio de 22 organizações e mais de 500 pessoas, entre elas autoridades dos Estados Unidos [@carta2024, p. 2]. Não quebrou a identidade de cada uma. Usou uma chave de assinatura, criada pela Microsoft em 2016 e descrita na audiência como inativa, para **fabricar** crachás válidos [@audiencia2024, p. 35].

É a causa comum em estado puro. O controle 3 confere um crachá: quem emitiu, para quem e até quando. Tudo isso é verificado contra a assinatura. Quem tem a chave de assinar passa em todos os serviços que confiam nela, e o serviço do passo 5, ao perguntar "é o dono?", recebe um sim perfeito. Nenhuma das duas camadas falhou no que fazia. As duas confiavam na mesma coisa.

```svg alt="Uma chave que assina os crachás aponta para duas caixas, identidade e dono, que confiam nela e caem juntas; à parte, o registro de fora viu" legenda="Duas camadas penduradas na mesma chave contam como uma. A caixa verde não tem seta: por isso continuou de pé."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><rect x="110" y="14" width="180" height="50" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="36" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">Uma chave</text><text x="200" y="56" font-size="15" text-anchor="middle" fill="#e6edf3">assina os crachás</text><rect x="10" y="130" width="116" height="58" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="68" y="154" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Identidade</text><text x="68" y="176" font-size="15" text-anchor="middle" fill="#e6edf3">confia nela</text><rect x="142" y="130" width="116" height="58" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="154" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Dono</text><text x="200" y="176" font-size="15" text-anchor="middle" fill="#e6edf3">confia nela</text><rect x="274" y="130" width="116" height="58" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="332" y="154" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Registro</text><text x="332" y="176" font-size="15" text-anchor="middle" fill="#e6edf3">de fora</text><path d="M165 64L78 122M200 64V122" stroke="#fb8b8b" stroke-width="2.5"/><path d="M70 129l2 -13l11 8zM200 130l-7 -12h14z" fill="#fb8b8b"/><text x="134" y="216" font-size="15" text-anchor="middle" fill="#facc15">caem juntas</text><text x="332" y="216" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">viu</text></svg>
```

Na audiência de junho de 2024, o deputado que abriu os trabalhos pela minoria disse que ainda não se sabia como a chave foi obtida, e que as explicações sobre ela estar ativa em 2023 e servir para contas pessoais e corporativas não eram satisfatórias [@audiencia2024, p. 40]. A empresa declarou aceitar a responsabilidade e listou mudanças: guardar as chaves em equipamento próprio, trocá-las com frequência e de modo automático, e ter sinais de detecção em todo lugar que valida um crachá [@audiencia2024, p. 46-47].

Quem descobriu foi o Departamento de Estado, um **cliente** [@audiencia2024, p. 39]. Segundo uma pergunta da mesma audiência, ele pagava por um registro mais detalhado, que nem todos os clientes tinham ligado. O executivo respondeu que gostaria que a empresa tivesse sido mais rápida em oferecê-lo sem custo [@audiencia2024, p. 80-81].

Para a sua lista: a camada que pegou o problema era a nona, estava em **outra organização** e não dependia da chave. Foi a única com motivo diferente. O relatório técnico que baseou a audiência está no site da agência americana de segurança cibernética, que recusou nossa leitura automática. O que está aqui vem da ata oficial da Câmara e da carta de convocação, com o viés de um debate político.

## Uma biblioteca de verdade
A Cais é inventada. A Biblioteca Britânica não é, e publicou o próprio balanço depois do ataque de outubro de 2023. O que ela contou sobre comunicação e risco está em [aula:aposincidente] e [aula:riscoarq]. Aqui interessa a pilha.

**A segunda verificação cobria quase tudo.** Protegia correio, reuniões e documentos na nuvem. O acesso à rede interna ficou de fora em 2020, por praticidade, custo e efeito em outros projetos, e o risco foi anotado [@bl2024, p. 6]. Quem ataca não encontra a média de proteção. Encontra a porta que faltou.

**Um aviso real, investigado e encerrado.** Na madrugada de 26 de outubro o monitoramento bloqueou uma atividade suspeita. A equipe ampliou o bloqueio, procurou falhas, leu registros, não achou nada claro, trocou a senha e liberou a conta. Dois dias depois, 440 gigabytes saíram da rede [@bl2024, p. 5]. Ninguém ignorou o sinal, como em Singapura. A lição que a própria biblioteca tirou é pedir uma revisão profunda mesmo diante do menor indício [@bl2024, p. 17].

**Diversidade por acaso.** Um programa de defesa barrou a cifragem dos dados nos computadores de mesa e portáteis. Nos servidores havia outro, mais antigo, que não resistiu [@bl2024, p. 6-7]. O mesmo ataque, na mesma noite, teve dois resultados porque os controles eram diferentes. A diferença ali não foi planejada; foi idade.

## O que as contagens brasileiras mostram
O Tribunal de Contas da União examinou, em 2022, a maturidade de organizações federais em controles críticos. Quase nove em dez, 88,1%, tinham algum inventário de equipamentos, e só 44,3% **tratavam** os não autorizados que encontravam. Correção automática de sistemas operacionais existia em 77,2%. E 57% não tinham processo de gestão de vulnerabilidades [@tcu2022].

A distância entre 88 e 44 é a distância entre ter uma camada e a camada funcionar. São respostas das próprias organizações a uma fiscalização, resumidas em notícia oficial; o acórdão completo não foi lido aqui. O caso de uma empresa americana em que um certificado vencido cegou o monitoramento por meses está em [aula:catalogos], e o que o TCU viu nos órgãos federais ajuda a entender por que ele não é exótico.

## Quando mais uma camada piora
Scott Sagan, de Stanford, estudou por que aumentar a guarda de instalações nucleares poderia reduzir a segurança. Achou três caminhos, e os três chegam à Cais [@sagan2004, p. 937-942].

**A camada nova traz a sua falha.** Cada controle é também um programa a mais, com defeitos e com acesso. Ilir Gashi e colegas mostram o mesmo em sistemas embarcados: a redundância pode aumentar a superfície de ataque e, com ela, o risco total [@gashi2016, p. 1]. Um inspetor de tráfego que abre todas as conexões é uma camada e é o melhor lugar do prédio para quem quer ler tudo.

**Cada um conta com o outro.** Sagan descreve a derrubada de dois helicópteros americanos por caças do próprio país, no Iraque, em 1994. No avião de controle, dezenove pessoas sabiam dos helicópteros. O piloto anunciou pelo rádio que via dois, e nenhuma delas o avisou. Perguntado sobre quem era o responsável, o comandante da tripulação respondeu que eram todos [@sagan2004, p. 940]. Na Cais isso se chama "a borda já conferiu". A frase aparece quando a responsabilidade é dividida sem ser distribuída. O antídoto é um nome ao lado de cada controle.

**A proteção convida a acelerar.** Com mais freios, dirige-se mais rápido. Com nove controles, publica-se na sexta à noite. O ganho de segurança é gasto em pressa, e ninguém registra o gasto.

## Por que ninguém quer pagar pela segunda camada
O descuido que Sagan descreve não precisa de gente descuidada. Aparece também quando cada equipe faz a conta certa para si.

::: teorema A segunda camada que vale a pena e ninguém faz
Duas equipes sofrem, cada uma, um dano $v$ se um ataque passar. Cada uma pode construir uma camada, ao custo $c$. As camadas são independentes e deixam passar com chance $p$. Se
$$ v\,p(1-p) < c < 2v\,p(1-p) $$
construir as duas é melhor para o conjunto, e nenhuma equipe quer construir a segunda.
:::

::: demonstracao
Com uma camada, cada equipe perde em média $p\,v$. Com duas, $p^2 v$. A segunda camada poupa $p\,v - p^2 v = v\,p(1-p)$ a cada uma. Quem a constrói poupa isso e paga $c$, que é maior: não constrói. O conjunto poupa o dobro, $2v\,p(1-p)$, que é maior que $c$: deveria construir.
:::

Com $v = 100$, $p = 0{,}1$ e $c = 15$, a segunda camada poupa 9 a cada equipe e 18 às duas. Ninguém paga 15 para poupar 9.

Hal Varian estudou a versão geral, e a resposta depende de como os esforços se juntam [@varian2006, p. 1-3 do PDF].

- **Quando vale a soma dos esforços, ou só o maior**, quem mais ganha por real gasto faz tudo e os outros pegam carona. O resultado fica abaixo do que seria bom para todos.
- **Quando vale o menor esforço**, quem manda é a equipe para quem a proteção rende menos. Com mais equipes diferentes, o conjunto piora.

Na Cais, as camadas de um mesmo caminho lembram o primeiro caso. Os caminhos paralelos, celular, balcão e parceira, são o segundo: o pior decide. Vêm daí dois remédios diferentes. Para camadas, some o dano das duas equipes antes de decidir, e pague a segunda com dinheiro comum. Para caminhos, fixe um mínimo que todos cumprem, porque premiar o melhor não muda o pior. O artigo é teoria, sem dado de empresa, e a passagem para a biblioteca é da aula.

## Uma aprovação que nunca pôde ser não é camada
O décimo controle da Cais não aparece no caminho do pedido. É uma pessoa: quem aprova. Olavo, da segurança, assina toda ligação nova com os sistemas da biblioteca. Em dois anos, assinou todas. O motivo pode ser que todas fossem boas. Pode ser também que dizer não tenha ficado caro demais.

O caso novo chegou com pressa. A auditoria do estado quer acompanhar o pagamento das multas: data, valor e situação de cada um, uma vez por dia. O sistema de multas guarda também endereço, documento e um pedaço do número do cartão. Tainá, que recomendou o desenho, estudou quatro caminhos.

| Caminho | O que preocupa |
|---|---|
| Dar acesso ao sistema de multas e esconder colunas na saída | O dado já saiu quando a proteção começa |
| Um arquivo exportado por dia | Um programa novo, com permissão de ler tudo |
| Ler uma visão com as três colunas | A ferramenta de cópia que a Cais usa lê tabelas, e não visões |
| **Copiar as três colunas para um banco pequeno, ao lado, e ligar a auditoria só a ele** | Mais um banco e uma tarefa diária para vigiar |

Ela propôs o quarto. Falta de coluna nova, ali, é custo e também proteção: nada passa sem que alguém peça.

A parte que interessa a esta seção é outra. O primeiro rascunho terminava em "aguardamos a aprovação da Segurança até sexta, para não atrasar a auditoria". Leia como Olavo. Se ele disser não, o atraso é dele, diante da diretora Marisa e do estado. A frase não pressiona por mal; ela **põe todo o custo da recusa em uma pessoa só**.

A pesquisa mostra o quanto isso pesa. Roseanna Sommers e Vanessa Bohns pediram a 103 pessoas, em laboratório, que desbloqueassem o celular e o entregassem para uma revista. Cem entregaram. Outras, a quem se perguntou o que uma pessoa sensata faria, acharam em geral que ela recusaria [@sommers2019, p. 1962]. Quem pede não percebe o tamanho da pressão que faz.

O segundo experimento é o que mais ajuda quem escreve pedidos. As pesquisadoras avisaram às pessoas que elas tinham o direito de recusar. O aviso não reduziu de forma significativa a entrega nem fez as pessoas se sentirem mais livres [@sommers2019, p. 1962]. As participantes da primeira parte eram estudantes de graduação, e o pedido era sobre o próprio celular, e não um processo de aprovação. Mesmo com essa distância, a sugestão é clara: escrever "fique à vontade para recusar" no fim do e-mail **não resolve**. É preciso mexer no que acontece depois do não.

Foi o que Tainá fez. O pedido ganhou uma parte com título próprio.

::: exemplo Se a resposta for não
**O que sai do projeto:** os pagamentos. As outras duas entregas à auditoria seguem na mesma data.
**O que fica no lugar:** um total por agência e por mês, que a Cais já produz.
**Quem avisa a auditoria:** Tainá, com o motivo, no mesmo dia.
**O que faria a resposta mudar:** a parte do desenho que Olavo apontar, com nova data de até dez dias.
**Se a resposta for "sim, com condição":** a condição entra no desenho, com o nome de quem confere.
:::

Olavo aprovou com uma condição: a credencial da tarefa diária troca a cada trinta dias. E contou que, em dois anos, era o primeiro pedido em que o não tinha sido planejado. A frase que ele usou depois virou regra da casa: "Se eu não posso recusar, a minha assinatura é enfeite".

O custo existe. Escrever a alternativa levou um dia e enfraqueceu o argumento de urgência de Tainá: Marisa leu a página e perguntou se os pagamentos eram mesmo necessários agora. Era uma boa pergunta, e o projeto precisou respondê-la. Um plano que não aguenta ser lido junto com a própria alternativa já estava fraco.

::: exercicio Reescreva a última linha
Um pedido termina assim: "Precisamos do ok até amanhã, senão a entrega do trimestre fica comprometida". Reescreva o fim em até cinco linhas. O prazo é verdadeiro.
:::

::: solucao
"O prazo é amanhã às 17h, e ele é real: a entrega fecha no dia 30. Se a resposta for não, entregamos sem a parte de pagamentos, e eu explico o motivo à diretoria. Se você precisar de mais tempo, me diga hoje, e já aciono esse plano. Se for sim com condição, escreva a condição aqui embaixo."

**Critérios.** Mantém o prazo, sem fingir que não existe? Diz o que acontece com um não, e quem dá a notícia? Aceita "preciso de mais tempo" como resposta? O plano sem a aprovação é possível de verdade? Se ele foi inventado para parecer gentil, a pressão continua lá, e agora disfarçada.
:::

Quem é principal inclui a aprovação na contagem de camadas e pergunta de cada uma: quando foi a última recusa, e o que aconteceu com quem recusou? Quem dirige responde pela segunda metade da pergunta. A camada humana dura enquanto o não sair barato para quem o diz.

## Nove alarmes e uma pessoa de plantão
O NIST citou alarmes em cascata entre os efeitos indesejados das camadas. A conta mostra por quê. Suponha 50 mil pedidos por dia na Cais, dos quais 10 são ataques. Cada um dos nove controles dá alarme falso em 1 pedido legítimo a cada mil, e um ataque dispara ao menos um alarme em 90% das vezes. Os números são inventados.

- Alarmes verdadeiros por dia: $10 \times 0{,}9 = 9$.
- Alarmes falsos por dia: cerca de $50.000 \times 9 \times 0{,}001 = 450$.
- Chance de um alarme ser verdadeiro: $9/459 \approx 2\%$.

A pessoa de plantão aprende depressa. Depois de cinquenta alarmes falsos seguidos, ela olha o próximo com a atenção que cinquenta alarmes falsos ensinaram. O nome dessa conta é taxa-base, e o tratamento completo está em [aula:taxabase].

A saída não é ter menos controles. É separar **anotar** de **acordar alguém**. Os nove anotam tudo. Só acorda alguém uma combinação rara entre os legítimos: vinte recusas por dono na mesma sessão, uma credencial de serviço usada de um lugar novo, uma recusa no banco. Quanto mais fundo o controle, mais raro o alarme falso, porque os da frente já filtraram. Em Singapura, o sinal que valia ouro veio da camada mais funda.

## Às 2h40, Ícaro sabe a regra e não liga
A Cais escreveu a regra que a seção anterior pede: vinte recusas por dono na mesma sessão, e o plantão liga para Tainá. Esta é a madrugada de sábado, em um caso inventado.

- **2h40.** O painel mostra 22 recusas em uma sessão. Ícaro, no plantão, lê a regra e pega o telefone.
- **2h41.** Larga o telefone. Resolve olhar mais um pouco, para ter algo melhor a dizer.
- **3h05.** São 90. Ele escreve um resumo e apaga.
- **3h30.** São 140. Liga. Tainá suspende a sessão em dois minutos.

Nenhum livro foi renovado. Todas as recusas funcionaram. Ícaro perdeu 50 minutos, e **não aconteceu nada**. É por isso que o caso merece uma seção.

### O que houve em abril
Em abril, ele ligou às 3h. Eram 24 recusas, e era uma turma de escola usando a mesma conta para um trabalho. Tainá acordou, chamou a diretora Marisa, e a causa apareceu em meia hora. Na reunião de segunda, Marisa abriu com um sorriso: "Fomos salvas da quinta série". Todo mundo riu, inclusive Ícaro.

Marisa não quis repreender ninguém. Tinha dormido três horas e apresentado o orçamento ao estado às 8h. A frase foi o jeito dela de aliviar o cansaço. Ícaro entendeu outra coisa: da próxima vez, tenha certeza.

Bill Shearer e colegas encontraram a mesma distância entre saber e chamar em um lugar onde ela pesa mais. Em quatro hospitais de uma rede australiana, havia um critério escrito para chamar a equipe de emergência quando um paciente piorava. Em um dia, 23 de 570 prontuários cumpriam o critério. Em 10 deles, ninguém chamou. Nas semanas seguintes, as autoras e os autores entrevistaram 91 profissionais que tinham participado de casos assim: 69% reconheceram que o critério tinha sido atingido, e 76% estavam preocupados. Uma barreira frequente foi achar que **deveriam dar conta sozinhos**. Só uma pessoa se disse júnior demais para chamar [@shearer2012].

O estudo mostra também por que o hábito resiste. Dos 23 pacientes, só um teve um evento grave. Quem não chama costuma ter razão, e aprende com isso. São entrevistas em uma rede só, feitas depois de um desfecho ruim, e um hospital não é uma biblioteca. A semelhança que interessa está nas 2h41.

### Quanto custa uma ligação errada?
Ícaro acha que precisa de certeza. Faça a conta com ele. Uma ligação à toa ocupa três pessoas por meia hora: 1,5 hora de trabalho. Um ataque verdadeiro que corre 50 minutos a mais custa, digamos, 40 horas de conserto e de conversa com leitoras. Ligar compensa quando a chance de ser verdade passa de

$$ \frac{1{,}5}{40} = 3{,}75\% $$

Com vinte recusas na mesma sessão, a chance estimada pela equipe é de 1 em 8, ou 12,5%. Ligar está certo **e vai dar errado sete vezes em cada oito**. A regra só funciona se a casa aceitar as sete.

Tainá leva a conta a Marisa, com duas opções que parecem melhores. A primeira é deixar o programa ligar sozinho. Tira o peso de Ícaro e tira também o olhar dele, que em outras noites reconheceu um defeito em segundos. A segunda é pedir a opinião de um colega antes. É mais uma pessoa para ter vergonha junto.

Ficam com a regra, e mudam o que acontece depois dela. A primeira ligação vai só para Tainá. Ela responde com a mesma frase, seja o que for: "Obrigada, assumo daqui". Ninguém pergunta por que ligou. E o relatório do mês mostra as ligações com o número esperado ao lado: "5 ligações, nenhuma era ataque; esperávamos cerca de 7 à toa para cada verdadeira".

O preço ficou com Tainá: cinco noites interrompidas em um mês. A Cais passou a compensar as horas e pôs outra pessoa para dividir o telefone.

::: exercicio A manhã seguinte
Alguém do plantão ligou às 4h, seguindo a regra, e era alarme falso. Escreva as duas frases que você diria na reunião da manhã, na frente de todos, e a linha que acrescentaria à regra escrita.
:::
::: solucao
Na reunião: "O plantão ligou às 4h com 21 recusas, como a regra manda. Era uma conta partilhada, e a decisão de ligar foi certa com o que se sabia". Na regra: "Atingido o número, ligue. Não é preciso saber a causa. Quem atende assume, e a ligação não é avaliada pelo que se descobrir depois".

**Correção, de 0 a 5.** Julga a decisão pelo que se sabia na hora (1). Diz isso em público, e não só em particular (1). A regra dispensa a certeza (1). A responsabilidade passa a quem atende (1). Não faz piada nem elogio exagerado, que também marca quem ligou (1).
:::

**Um degrau acima.** Quem é principal acompanha dois números: quantas vezes o critério foi atingido e quantas ligações houve. A diferença entre eles é a camada que falta, e não aparece em desenho nenhum. Para uma diretora, a pergunta é mais curta: o que eu disse da última vez? Marisa pagou um sistema de avisos por um ano e, com uma frase de quatro segundos, ensinou o plantão a esperar.

## O mesmo fornecedor em três linhas
Comprar tudo do mesmo fabricante tem vantagens reais: uma tela, um contrato, uma equipe que conhece bem a ferramenta. O NIST registra o argumento contrário em um complemento do controle de arquitetura: exigir fornecedores **diferentes** em pontos escolhidos, porque produtos têm forças e fraquezas diferentes e são atualizados em momentos diferentes [@nist80053, p. 200].

O preço é a parte que o catálogo não faz por você. Cada produto novo pede gente que saiba configurá-lo, e um controle diverso e mal configurado perde para um repetido e bem cuidado. A regra que a aula propõe: diversifique **onde uma falha do fabricante tiraria a última camada de uma ameaça grave**, e padronize o resto. Para a Cais, o emissor de tokens é candidato. O filtro de formato, não.

::: debate O queijo suíço explica ou enfeita?
James Reason desenhou os acidentes como furos que se alinham em fatias sucessivas. Em 2006, ele, Erik Hollnagel e Jean Pariès revisaram o modelo para a agência europeia de controle aéreo. O balanço é equilibrado. Como imagem para **conversar**, é forte: mostra que ninguém causa um acidente sozinho. Como ferramenta de **análise**, é valiosa e incompleta [@reason2006, p. 17]. O relatório cita a crítica de Sidney Dekker: as camadas não são fixas nem independentes, podem se apoiar ou se corroer, e a figura não diz onde estão os furos, por que existem nem como se alinham [@reason2006, p. 12].

Para esta aula, a crítica é um programa de trabalho. A covariância diz como os furos se alinham. A tabela das seis colunas diz por quê.
:::

## O que já foi medido sobre camadas em segurança
Pouco, para uma ideia tão repetida. Três medidas ajudam a calibrar.

**Antivírus, em 2008.** Peter Bishop e colegas passaram 1.599 programas maliciosos por 32 produtos, ao longo de 178 dias. Nenhum pegou todos. Entre os 26 melhores, quase 25% dos pares e mais de 50% dos trios pegaram tudo [@bishop2011, p. 2 e 9 do PDF]. Diversidade funciona. Repare no outro lado: três em cada quatro pares **não** pegaram tudo, e em alguma data um mesmo programa enganou 14 produtos ao mesmo tempo. Os dados são antigos e de um tipo só de ameaça.

**Sistemas operacionais, de 1994 a 2011.** Miguel Garcia e colegas contaram falhas publicadas que atingiam mais de um sistema. Em várias combinações de famílias diferentes o número era baixo, e entre versões da mesma família, alto [@garcia2013, p. 12]. Os autores alertam que a base de dados tem lacunas. Trocar o fabricante compra mais do que trocar a versão. A dissertação de Caio Costa, na Universidade de Brasília, mostra o preço do outro lado: para que cópias de um serviço rodem em linguagens diferentes, é preciso resolver a comunicação entre elas e a forma de representar os dados [@costa2019, p. vi].

**Profundidade como medida.** Nathaniel Boggs dedicou a tese, em Columbia, a medir o conjunto e não as partes. Ligou todos os rastros de um mesmo ataque, do pacote na rede ao arquivo no disco, e contou o que cada camada pegava. Observou também que o esforço para vencer duas camadas pode ser **maior** que a soma dos esforços, quando elas se reforçam [@boggs2015]. Peter Mell e colegas, do NIST, buscaram outra medida, em um mapa dos caminhos de ataque, e provaram que calculá-la com exatidão é um problema intratável em geral [@mell2016]. Das duas obras lemos o resumo.

::: limite O que estes casos não provam
São incidentes que viraram relatório. Os ataques barrados pela segunda camada quase nunca são contados, e por isso a profundidade parece falhar mais do que falha. Os documentos oficiais têm autor: a decisão de Singapura parte de fatos admitidos, a biblioteca escreve sobre si mesma, a audiência é política. E nenhum caso permite dizer o que teria acontecido com uma camada a mais.
:::

# agora
## Quarenta e cinco minutos com um pedido na parede
Escolha um pedido que muda alguma coisa: renovar, pagar, trocar endereço. Chame quem cuida da borda, quem escreve o serviço, quem cuida do banco e quem recebe os alarmes.

1. **Desenhem o caminho** do pedido certo, com o tempo de cada parada, se souberem.
2. **Desenhem três pedidos errados**: objeto alheio, senha roubada, repetição.
3. **Marquem onde cada um para** e o que fica escrito quando para.
4. **Preencham as seis colunas**: segredo, código, dado, pessoa, lugar, suposição.
5. **Risquem as repetições.** Quantas camadas sobram para cada pedido errado?
6. **Achem a pior linha.** É nela que o próximo esforço vai.
7. **Escolham um controle** e combinem um teste, em ambiente de ensaio, com ele desligado.
8. **Escrevam a frase do aviso**: que sinal, quem recebe, o que pode fazer sem pedir licença.

A ficha da Cais, depois da reunião:

| Campo | Resposta |
|---|---|
| Pedido | Renovar empréstimo |
| Pior linha | Senha roubada: identidade e dono confiam na mesma prova |
| Camadas de verdade contra ela | Uma, mais o limite de renovações por dia |
| Mudança escolhida | Pedir segunda prova ao entrar em aparelho novo |
| Quem perde com a mudança | Leitora sem celular próprio; alternativa no balcão |
| Teste combinado | Desligar a conferência da borda no ensaio e repetir o pedido B |
| Frase do aviso | Cinco recusas por dono em dez minutos avisam o plantão, que pode suspender a sessão |
| Dono da ficha e revisão | Tainá; em 90 dias ou ao trocar o emissor de tokens |

A quinta linha é parte da segurança. Um controle que expulsa quem tem direito cria um atalho, e o atalho não passa por camada nenhuma.

## Exercícios
::: exercicio 1. Quantas camadas?
Um serviço tem: (1) borda que confere o token; (2) serviço que confere o **mesmo** token com a mesma biblioteca; (3) banco que só aceita a credencial do serviço; (4) alerta para mais de 100 recusas por hora. Quantas camadas existem contra (a) token vencido, (b) defeito na biblioteca de tokens, (c) credencial do serviço roubada por alguém de dentro?
:::

::: solucao
(a) Duas, borda e serviço, com uma ressalva: se o relógio das duas máquinas vem do mesmo lugar e está errado, é uma.

(b) Nenhuma antes do banco. As duas primeiras falham juntas. O banco aceita, porque o pedido chega com a credencial do serviço, que é legítima. O alerta não dispara: não houve recusa.

(c) Nenhuma. As camadas 1 e 2 não são visitadas, porque a pessoa fala direto com o banco. O alerta conta recusas do serviço. Uma quarta camada útil seria o banco só aceitar aquela credencial vinda do endereço do serviço, e avisar quando vier de outro.
:::

::: exercicio 2. A faixa honesta
Quatro controles deixam passar 20%, 10%, 10% e 5% dos pedidos errados. (a) Qual a chance de passar pelos quatro, se forem independentes? (b) E o máximo, sem saber nada? (c) O segundo e o terceiro usam o mesmo produto. Suponha que falhem sempre juntos e o resto seja independente. Quanto dá? (d) O fornecedor diz "são quatro camadas, 1 em 10.000". O que você responde?
:::

::: solucao
(a) $0{,}2 \times 0{,}1 \times 0{,}1 \times 0{,}05 = 0{,}0001$: 1 em 10.000.

(b) O menor deles: 5%, ou 1 em 20.

(c) $0{,}2 \times 0{,}1 \times 0{,}05 = 0{,}001$: 1 em 1.000.

(d) Que a conta está certa e a hipótese falta. Peça a lista do que o segundo e o terceiro dividem, e o teste que sustenta a independência. Até lá, a proposta vale 1 em 1.000 na melhor leitura e 1 em 20 na mais cautelosa.
:::

::: exercicio 3. Que par comprar?
Metade dos ataques é do tipo X e metade do tipo Y. O controle A deixa passar 10% de X e 50% de Y. O B deixa passar 20% de X e 40% de Y. O C deixa passar 60% de X e 10% de Y. (a) Ordene os três pela média. (b) Qual par é melhor? (c) E se quem ataca escolher o tipo?
:::

::: solucao
(a) A: 30%. B: 30%. C: 35%. O C é o pior sozinho.

(b) A com B: $(0{,}1 \times 0{,}2 + 0{,}5 \times 0{,}4)/2 = (0{,}02 + 0{,}20)/2 = 11\%$. A com C: $(0{,}06 + 0{,}05)/2 = 5{,}5\%$. B com C: $(0{,}12 + 0{,}04)/2 = 8\%$. O melhor par leva o pior produto. A soma dos dois melhores de um ranking não é a melhor dupla, como avisam Littlewood e Strigini [@littlewood2004, p. 11 do manuscrito].

(c) Conta o maior: A com B dá 20%, A com C dá 6%, B com C dá 12%. A com C continua na frente, e a distância cresce.
:::

::: exercicio 4. A ordem e a exceção
Três controles custam 1, 4 e 10 ms e recusam 5%, 40% e 50% do que chega em um dia ruim. (a) Em que ordem ficam? (b) O de 10 ms é o único que protege um dado delicado. Isso muda a ordem? (c) Prove que, se um controle nunca recusa nada, ele vai para o fim da fila.
:::

::: solucao
(a) As razões são $1/0{,}05 = 20$, $4/0{,}4 = 10$ e $10/0{,}5 = 20$. O de 4 ms vai primeiro; os outros dois empatam e podem ficar em qualquer ordem. O mais barato **não** é o primeiro.

(b) Não muda a ordem, porque todos os pedidos que passam enfrentam os três. Mudaria se alguém propusesse pular o último em nome do tempo.

(c) Com $r_i \to 0$, a razão $c_i/r_i$ cresce sem limite e supera a de qualquer controle que recusa algo. Diretamente: pôr esse controle antes de outro que recusa $r_j > 0$ faz todos os pedidos pagarem $c_i$; pondo depois, só a fração $1 - r_j$ paga. É por isso que o registro de **sucesso** fica no fim, enquanto o registro da **recusa** acompanha cada saída.
:::

::: exercicio 5. Prove que copiar não diversifica
Uma camada deixa passar o tipo $x$ com chance $a(x)$. Instalam-se duas cópias, que falham por sorteios independentes para cada $x$ fixo. (a) Mostre que a chance de passar pelas duas é $\bar a^2 + \operatorname{var}(a)$. (b) Uma camada deixa passar tudo do tipo raro, que é 1% dos casos, e nada do resto. O que a segunda cópia acrescenta? (c) E mil cópias?
:::

::: solucao
(a) É o teorema da covariância com $b = a$, e $\operatorname{cov}(a, a) = \operatorname{var}(a)$.

(b) $\bar a = 0{,}01$. $E[a^2] = 0{,}01 \times 1^2 = 0{,}01$. A chance é a mesma com uma e com duas. A conta independente prometeria 1 em 10.000, e o real é 1 em 100.

(c) $E[a^n] = 0{,}01$ para todo $n$. Nada. É o caso de um defeito presente em todas as cópias. Só uma camada com $a(x)$ menor **no tipo raro** ajuda.
:::

## Um caso de qualificação: a auditoria e o prazo
::: exercicio Decida com fatos que puxam para lados diferentes
A rede fictícia de farmácias populares Boa Hora tem um serviço que libera remédio com receita. Uma auditoria pediu "defesa em profundidade" e a direção quer comprar um terceiro filtro para a borda, por 380 mil por ano. Os fatos:

1. A borda tem dois filtros de fabricantes diferentes. Os dois compram a mesma lista de ataques conhecidos.
2. O serviço confere quem é a atendente e **não** confere se a receita é da pessoa atendida. Há um comentário no código: "validado na borda".
3. Em um ensaio, 40 pedidos errados foram mandados e nenhum passou. Todos tinham formato inválido.
4. O registro guarda só liberações. Recusas foram desligadas em 2024 para economizar disco.
5. A credencial do banco é a mesma nas 212 lojas, e trocá-la para todas exige uma noite.
6. O tempo médio de liberação é de 1,9 segundo. As lojas pedem no máximo 2.
7. Em lojas pequenas, duas pessoas dividem o mesmo usuário porque o segundo acesso é pago.
8. O contrato do filtro novo precisa ser assinado em 20 dias, ou perde o desconto.

Escreva uma recomendação de uma página: o que fazer em 20 dias, o que fazer em seis meses, o que dizer à auditoria e o que faria você comprar o filtro.
:::

::: solucao
**Não há resposta única.** Uma boa resposta conta camadas por ameaça, acha a pior linha e não troca uma pela outra.

**O que os fatos dizem.** O filtro novo entra onde já há mais camadas. Contra pedido malformado, a Boa Hora tem duas, com a mesma lista por trás (item 1), e o ensaio só testou esse tipo (item 3). Quarenta testes sem falha dizem "menos de 8 em 100", e só para formato. Contra receita de outra pessoa, há **zero**: a borda não tem como saber, e o serviço supõe que ela sabe (item 2). Contra credencial roubada, uma loja comprometida abre as 212 (item 5). E, se algo acontecer, ninguém verá (item 4).

**Vinte dias, sem comprar.** Conferir a receita no serviço, com a consulta já feita pela pessoa atendida, medindo o tempo: a folga é de 0,1 segundo (item 6). Religar o registro das recusas, sem dado de saúde, com aviso para repetição. Mandar 300 pedidos errados do tipo que falta, no ensaio.

**Seis meses.** Credencial por loja, com troca automática. Pagar o segundo acesso (item 7): usuário dividido destrói a camada da identidade e a do registro ao mesmo tempo, e provavelmente custa menos que o filtro.

**À auditoria.** Entregar a tabela das seis colunas por ameaça, e não a lista de produtos. Dizer que havia zero camadas contra receita alheia, desde quando, e que se verificará se houve uso.

**O que faria comprar o filtro.** Uma lista de ataques que os dois atuais deixam passar e o novo pega, medida no tráfego da rede. Ou uma exigência legal, conferida pelo jurídico. O desconto do item 8 não é argumento de segurança.

**Resposta rival, também boa.** Comprar **e** exigir no contrato a troca de um dos dois atuais, para pagar diversidade com o dinheiro da cópia. Vale se o dinheiro só puder ser gasto nisso.

**Resposta fraca.** "Comprar, porque mais uma camada não faz mal." Faz: consome a folga do item 6 e dá à direção a impressão de que o item 2 está resolvido.

**Como corrigir.** Dois pontos para contar camadas por ameaça. Dois para perceber que o ensaio testou um tipo só. Dois para ligar o usuário dividido a duas camadas perdidas. Dois para cuidar de quem espera pelo remédio, com o tempo medido. Dois para dizer o que mudaria a decisão.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em relatórios públicos de incidentes, quantas das camadas que falharam dividiam uma causa, e que tipo de causa?

**Método.** Reúna de 25 a 40 relatórios oficiais, de reguladores e das próprias organizações. Para cada controle citado, codifique as seis colunas desta aula. Conte camadas nominais e camadas de verdade. Duas pessoas codificam em separado, com a concordância informada.

**Análise.** Distribuição da razão entre camadas de verdade e nominais, e a coluna que mais se repete. A hipótese da aula é que **segredo** e **suposição** lideram. Ela pode estar errada.

**Ameaças à validade.** Só há relatório quando houve dano: os sucessos da segunda camada não aparecem. O autor do relatório escolhe o que contar. "Não citado" não é "não existia".

**Ética.** Use só o que é público, não nomeie pessoas e não publique detalhe técnico de uma falha que ainda possa estar aberta.

# lembrar
## O que está firme, o que é costume e o que é aposta
| Afirmação | Que tipo de apoio tem |
|---|---|
| Sem saber a ligação, só se afirma o melhor dos controles | Prova |
| A chance conjunta é o produto das médias mais a covariância | Prova, com falhas independentes para cada tipo fixo |
| Cópias da mesma camada não ajudam contra o que nenhuma pega | Prova e casos |
| Quem escolhe o ataque encontra a pior linha, e não a média | Prova; a hipótese de tipos separados é simplificação |
| Produtos diferentes pegam mais juntos | Medido em antivírus e em falhas publicadas de sistemas; dados de 2008 a 2011 |
| Mais camadas sempre protegem mais | Falso em geral: trazem falhas próprias e descuido |
| Nove é um bom número | Nenhum apoio; é o tamanho do exemplo |

## Problemas em aberto
::: aberto Medir a ligação entre camadas em produção
Littlewood e Strigini notaram que as funções que descrevem o que cada camada deixa passar são, na prática, impossíveis de conhecer por inteiro, e propuseram estimar por tipo de ataque [@littlewood2004, p. 12-13 do manuscrito]. **Como investigar:** em um ambiente de ensaio, desligar uma camada por vez e mandar o mesmo conjunto rotulado de pedidos errados. A diferença entre o que passa com e sem cada uma estima a contribuição dela. **Ameaça:** o conjunto rotulado traz o que já se conhece.
:::

::: aberto Quanto do esforço de quem ataca se multiplica
A tese de Boggs descreve pares de controles em que vencer os dois custa mais que a soma [@boggs2015]. Não encontramos nesta busca um estudo que diga com que frequência isso acontece em sistemas comuns. **Como investigar:** exercícios controlados com equipes voluntárias e tempo medido, com ordem de camadas sorteada. **Ameaça:** a equipe aprende de uma rodada para a outra.
:::

::: aberto O custo das camadas para quem tem direito
Os relatórios lidos contam quem entrou sem poder. Nenhum conta quem podia e não entrou. **Como investigar:** sortear recusas, procurar as pessoas pelo canal que elas escolheram e perguntar o que tentavam fazer. **Ameaça:** quem desistiu não responde, e o contato pode expor a pessoa. Peça aprovação ética.
:::

## Leve isto para a segunda-feira
1. Conte camadas **por ameaça**, e não por produto.
2. Procure o mesmo segredo, a mesma biblioteca e a mesma pessoa em duas linhas.
3. Diga a faixa honesta antes do número bonito.
4. Gaste na pior linha.
5. Apague do código a frase "validado na borda", ou prove-a no serviço.
6. Escreva quem pode agir com o primeiro aviso, sem pedir licença.
7. Desligue uma camada no ensaio e veja o que passa.
8. Ponha um nome ao lado de cada controle.

**O que mudaria esta aula.** Medidas de dependência entre controles em sistemas reais, e não só em antivírus. Relatórios que contem também o que a segunda camada barrou. Até lá, o pedido de Nara continua sendo o melhor instrumento: um só, do começo ao fim, com a mesma pergunta em cada parada. *Se esta falhar, qual é a próxima, e por que ela não falharia junto?*
