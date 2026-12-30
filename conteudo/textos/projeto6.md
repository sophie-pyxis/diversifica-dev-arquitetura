# ideia
## A tela é uma função dos dados, e isso se prova
A primeira passada disse que a tela nasce do estado. Levada a sério, a frase é matemática: existe uma função que recebe o estado e devolve o que se vê. Mesmo estado, mesma tela. Nada mais entra na conta.

::: definicao Tela derivada
Seja $s$ o estado (fase, turma e filtro) e $f$ a função que desenha. A tela é derivada quando, em todo momento, o que se vê é exatamente $f(s)$. Tudo o que pode ser calculado a partir de $s$ fica fora de $s$.
:::

A segunda frase da definição é a que mais se desobedece. Guardar "quantos têm 3 faltas ou mais" parece inofensivo. O programa abaixo faz dos dois jeitos.

```js rodar
let turma = [{ nome: "Iara", faltas: 0 },
  { nome: "Davi", faltas: 4 }, { nome: "Bia", faltas: 3 }];
const emAtencao = (t) => t.filter((p) => p.faltas >= 3).length;

let guardada = emAtencao(turma);   // cópia feita uma vez
const marcar = (nome) => {
  turma = turma.map((p) =>
    p.nome === nome ? { ...p, faltas: p.faltas + 1 } : p);
};

for (let dia = 1; dia <= 3; dia++) marcar("Iara");
console.log("contagem guardada: ", guardada);
console.log("contagem calculada:", emAtencao(turma));
```

A guardada ficou em 2, e a tela diria que Iara vai bem. Ninguém escreveu uma linha errada. Faltou uma linha, em um lugar que ninguém lembrou.

::: teorema Uma tela derivada não discorda dos dados
Se toda mudança do programa altera só $s$ e depois redesenha com $f$, então, depois de qualquer sequência de mudanças, a tela é $f(s)$.
:::

::: demonstracao
Por indução no número de mudanças. No começo, a tela foi desenhada com $f$ a partir do estado inicial. Suponha que, depois de $k$ mudanças, a tela seja $f(s_k)$. A mudança seguinte produz $s_{k+1}$ e chama $f$, que substitui a tela por $f(s_{k+1})$. Nenhum pedaço da tela antiga sobra, porque o desenho substitui tudo.
:::

A última frase da prova é a hipótese que se quebra na prática. Substituir tudo apaga também o que a tela tinha e o estado não tinha: **onde estava o foco**, o ponto de rolagem, o texto pela metade em um campo. São pedaços de estado que moram no navegador. Quem usa mouse quase não percebe a perda. Quem usa teclado volta para o começo da página a cada clique.

## Três perguntas diferentes que parecem uma só
"Qual filtro é melhor, a caixa de marcar ou a etiqueta redonda?" Essa pergunta gasta horas de reunião porque junta três.

::: definicao Piso, medida e gosto
**Piso:** alguém fica impedido de usar? A resposta é sim ou não, e um caso já responde sim. **Medida:** as pessoas terminam a tarefa mais rápido, ou com menos erro? A resposta é um número, com incerteza. **Gosto:** qual combina mais com a identidade da escola? A resposta é uma escolha, e alguém tem de fazê-la.
:::

A ordem importa. O piso vem antes, e o que não passa por ele sai da mesa. Entre as opções que passam, mede-se o que vale o trabalho de medir. No que sobra, o gosto decide, e **é legítimo que decida**. O erro mais comum em uma equipe técnica é tratar o gosto do outro como capricho e o próprio como engenharia.

## Cinco pessoas, e uma delas não está na sala
A Escola Lume é fictícia, e as pessoas também.

| Quem | O que faz | O que protege nesta semana |
|---|---|---|
| **Renan** | constrói o painel; é o par de quem lê esta aula | entregar algo que não precise ser refeito |
| **Ítalo** | cuida do visual; levou três semanas na identidade nova | que o trabalho não vire um formulário cinza |
| **Dalva** | secretária; marca cerca de duzentas faltas por manhã, quase só com o teclado | terminar antes das nove |
| **Celeste** | dirige a escola; apresenta o painel ao conselho na quinta-feira | que o conselho confie na escola |
| **Samuel** | pai do Davi; usa leitor de tela no celular | saber das faltas do filho sem pedir a outra pessoa que leia |

Samuel não foi convidado para reunião nenhuma. Ninguém o excluiu de propósito. O nome dele apareceu porque Dalva comentou, no café: "O pai do Davi liga toda semana. Diz que o site não fala com ele."

Na terça-feira, Ítalo trocou a caixa de marcar por uma etiqueta clicável, feita com `<span>`. Renan disse que ela não funcionava com teclado. A resposta veio na frente de Celeste:

"Ninguém aqui usa leitor de tela. E a apresentação é na quinta."

As duas frases são verdadeiras. A primeira é verdadeira **por causa** de quem estava na sala. Guarde a cena: ela é o assunto desta aula tanto quanto o código. A sua pergunta não é "quem está certo?". É: o que Renan diz, a quem, com que prova, e o que ele aceita perder?

# imagine
## O quadro da secretaria acerta na pergunta e esconde o público
A imagem do quadro na porta acerta no principal: a mesma informação precisa chegar por caminhos diferentes. Ela engana em três pontos.

- **O quadro é visto por quem passa.** Um painel na web é visto por quem tem o endereço, em casa, no ônibus, em um projetor. O nome de uma criança ao lado da palavra "atenção" muda de sentido em cada um desses lugares.
- **O quadro é igual para todos.** A página é montada no aparelho de cada pessoa, com a letra, o contraste, o zoom e a voz que ela escolheu. Quem desenha propõe. Quem usa termina o desenho.
- **O quadro é alto demais, e todo mundo vê isso.** Uma barreira na tela não aparece para quem não esbarra nela. É por isso que ela dura.

# preveja
## Dois cliques e uma recusa
Dalva marca falta para Bia e, meio segundo depois, para Davi. A tela sobe as duas na hora, como "confirmando". O serviço aceita a de Davi e recusa a de Bia, que tinha atestado. Compare três jeitos de desfazer. Quantas faltas cada um mostra no fim?

```js rodar
const base = { Davi: 4, Bia: 3 };

// 1. guardar a tela de antes e voltar a ela
let tela = { ...base };
const antesDaBia = { ...tela };
tela.Bia += 1;
tela.Davi += 1;
tela = antesDaBia;                       // Bia foi recusada
console.log("voltar à foto:  ", tela);

// 2. tirar 1 do valor atual
tela = { ...base };
tela.Bia += 1;
tela.Davi += 1;
tela.Bia -= 1;                           // Bia foi recusada
console.log("tirar 1:        ", tela);

// 3. guardar os pendentes e calcular
let pendentes = ["Bia", "Davi"];
const mostrar = (b, p) => p.reduce(
  (t, nome) => ({ ...t, [nome]: t[nome] + 1 }), b);
pendentes = pendentes.filter((n) => n !== "Bia");
console.log("base + pendentes:", mostrar(base, pendentes));
```

Voltar à foto apagou a falta de Davi, que ninguém recusou. A foto era de um mundo em que o segundo clique ainda não existia. Os outros dois chegam ao mesmo lugar, e a parte seguinte mostra por que o terceiro é o mais seguro.

## O que quem sabe prevê sobre quem não sabe
Renan escreveu para Celeste: "O span não é focável, não tem role nem estado, então falha em teclado e em nome, função e valor." Para ele, a frase é óbvia. Celeste respondeu: "Isso atrasa a quinta?"

Prever o que o outro entende é difícil, e **saber mais piora a previsão**. Jonathan Tullis e Brennen Feder deram perguntas de conhecimentos gerais a participantes e pediram que estimassem quantas pessoas novatas acertariam cada uma. Conforme estudavam as respostas, as estimativas ficavam piores: para cima, e com menos capacidade de separar o difícil do acessível [@tullis2022]. São perguntas de almanaque, e não reuniões de projeto. O alerta serve do mesmo jeito: a sua sensação de "isto todo mundo sabe" vale menos a cada mês que você passa estudando.

E explicar o termo resolve? Só em parte. Em um experimento com 650 pessoas, Hillary Shulman e colegas compararam textos de ciência com e sem jargão. O jargão atrapalhou a leitura **mesmo quando a definição vinha junto**, e quem o leu se declarou menos interessado e menos capaz de entender o tema [@shulman2020]. "Acessível (isto é, operável por tecnologia assistiva)" continua sendo jargão, agora com um parêntese.

# rodar
## O que a tela otimista promete, em uma linha
A terceira versão da previsão guarda duas coisas separadas: a **base**, que o serviço confirmou, e os **pendentes**, que ele ainda não respondeu. A tela é a base com os pendentes aplicados por cima.

::: definicao Tela otimista
Seja $B$ a última base confirmada e $P$ a lista de operações enviadas e sem resposta. A tela mostra $V = B + \sum_{o \in P} o$. Quando o serviço aceita uma operação, ela sai de $P$ e entra em $B$, no mesmo passo. Quando recusa, ela sai de $P$.
:::

::: teorema A ordem das respostas não importa
Se cada operação soma um valor a uma pessoa, então, depois que todas as respostas chegam, em qualquer ordem, a tela é a base inicial mais as operações aceitas. Aceitar uma operação nunca muda o que se vê.
:::

::: demonstracao
Aceitar tira $o$ da soma e a acrescenta a $B$, então $V$ não muda. Recusar tira $o$ da soma, então $V$ perde exatamente $o$. Cada operação é respondida uma vez. No fim, $P$ está vazia, e de $B$ inicial até $V$ final só faltam as recusadas. Como a soma não depende da ordem, o resultado também não.
:::

O programa confere todas as ordens possíveis para três operações, com uma recusa.

```js rodar
const base = { Davi: 4, Bia: 3 };
const enviadas = [
  { id: "a", nome: "Bia", aceita: false },
  { id: "b", nome: "Davi", aceita: true },
  { id: "c", nome: "Bia", aceita: true },
];
const ordens = (l) => l.length < 2 ? [l] : l.flatMap((x, i) =>
  ordens([...l.slice(0, i), ...l.slice(i + 1)])
    .map((r) => [x, ...r]));
const soma = (t, o) => ({ ...t, [o.nome]: t[o.nome] + 1 });

const finais = new Set();
for (const ordem of ordens(enviadas)) {
  let b = base;
  let p = [...enviadas];
  for (const resposta of ordem) {
    p = p.filter((o) => o.id !== resposta.id);
    if (resposta.aceita) b = soma(b, resposta);
  }
  finais.add(JSON.stringify(p.reduce(soma, b)));
}
console.log(ordens(enviadas).length, "ordens, resultado:", ...finais);
```

```svg alt="A base, com Davi 4 e Bia 3, somada aos pendentes, Bia mais 1 e Davi mais 1, dá o que se vê: Davi 5 e Bia 4" legenda="A caixa tracejada é o que o serviço ainda não respondeu. Mover uma operação da direita para a esquerda não altera a soma."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><rect x="14" y="14" width="164" height="86" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="96" y="38" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">base</text><text x="96" y="62" font-size="15" text-anchor="middle" fill="#e6edf3">Davi 4</text><text x="96" y="84" font-size="15" text-anchor="middle" fill="#e6edf3">Bia 3</text><text x="200" y="64" font-size="26" text-anchor="middle" fill="#e6edf3" font-weight="700">+</text><rect x="222" y="14" width="164" height="86" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="304" y="38" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">pendentes</text><text x="304" y="62" font-size="15" text-anchor="middle" fill="#e6edf3">Bia +1</text><text x="304" y="84" font-size="15" text-anchor="middle" fill="#e6edf3">Davi +1</text><path d="M96 102V122H304V102M200 122V138" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M193 134l7 10 7-10z" fill="#a9b7c6"/><rect x="100" y="148" width="200" height="60" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="172" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">o que se vê</text><text x="200" y="196" font-size="15" text-anchor="middle" fill="#e6edf3">Davi 5, Bia 4</text><text x="14" y="238" font-size="16" text-anchor="start" fill="#34d399">aceita: passa para a base, nada muda</text><text x="14" y="262" font-size="16" text-anchor="start" fill="#fb8b8b">recusada: sai, e só ela some</text></svg>
```

O teorema tem uma hipótese escondida em "no mesmo passo". Suponha que a página busque a turma de novo enquanto uma falta espera resposta, e que a turma nova já venha com essa falta. Se a operação continuar em $P$, a tela conta duas vezes. A saída é dar um número a cada operação e pedir que o serviço devolva os números que já aplicou. O React resolve a parte da tela com a função `useOptimistic`: quando a base muda, ele roda de novo a sua função sobre a base nova, e, quando a ação termina com erro, mostra o valor confirmado [@reactotimista]. O número da operação continua sendo assunto seu. As aulas [aula:otimista] e [aula:revertertela] tratam das duas metades.

E há operações que **não** se somam. "Mudar o telefone para X" e "mudar o telefone para Y" dependem da ordem. Ali a tela otimista precisa de outra regra, como aceitar só a última versão. Escolher falta como operação que soma foi uma decisão de projeto. Se o serviço recebesse "faltas = 5", dois cliques em dois computadores da secretaria apagariam um ao outro.

## Quando a resposta velha chega por último
Dalva abre a turma A, muda de ideia e abre a turma B. As duas buscas saem. A de A demora mais e chega por último. Sem cuidado, a tela mostra a turma A com o título da B.

```js rodar
const espera = (ms, v) => new Promise((ok) =>
  setTimeout(() => ok(v), ms));
let semCuidado = "";
let comCuidado = "";
let pedido = 0;

async function abrir(turma, ms) {
  const meu = ++pedido;
  const dados = await espera(ms, `alunos da turma ${turma}`);
  semCuidado = dados;
  if (meu === pedido) comCuidado = dados;
}

await Promise.all([abrir("A", 60), abrir("B", 10)]);
console.log("título: turma B");
console.log("sem conferir o número:", semCuidado);
console.log("conferindo o número:  ", comCuidado);
```

Cada busca guarda o número com que nasceu e só escreve na tela se ainda for a mais nova. O defeito é raro na sua máquina, onde tudo responde depressa. Ele mora na internet lenta de quem está longe. Dalva marcaria falta em uma criança de outra turma, e a culpa cairia sobre ela.

## Avisar sem interromper
A frase com `role="status"` é o único canal pelo qual quem não vê a tela sabe que algo mudou longe do foco. A regra das diretrizes é que uma mensagem de situação possa ser percebida **sem receber o foco**, para que a pessoa saiba da mudança sem ter o trabalho interrompido [@wcagstatus].

Não é um detalhe. Na tese de André Freire, defendida na Universidade de York, 64 pessoas com barreiras para ler texto impresso usaram 16 sites, e foram registrados 3.012 problemas. Entre os mais complexos, para quem usa leitor de tela, estava não ser avisado de que uma mensagem de erro tinha aparecido em outro ponto da página [@freire2012, p. I e II].

Três regras de uso, para o painel:

- **Uma frase por acontecimento.** Se Dalva marcar vinte faltas em um minuto, vinte anúncios viram barulho. Junte: "20 faltas marcadas, 1 recusada: Bia".
- **A recusa diz o que fazer.** "Bia: falta recusada, há atestado" é melhor do que "erro 409".
- **A região existe antes da mensagem.** Ela nasce vazia, com a página, como na primeira passada.

# linhas
## O nome de uma pessoa não serve de chave
A solução da primeira passada procura o botão por `data-nome` e soma a falta em quem tem aquele nome. Matricule uma segunda Bia e veja.

```js rodar
const turma = [
  { id: 7, nome: "Bia", sala: "3A", faltas: 3 },
  { id: 9, nome: "Bia", sala: "3B", faltas: 0 },
];
const somar = (t, campo, valor) => t.map((p) =>
  p[campo] === valor ? { ...p, faltas: p.faltas + 1 } : p);
const ver = (t) =>
  t.map((p) => `${p.nome} (${p.sala}): ${p.faltas}`).join(" | ");

console.log("pelo nome:", ver(somar(turma, "nome", "Bia")));
console.log("pelo id:  ", ver(somar(turma, "id", 9)));
```

Pelo nome, as duas ganham falta. E o foco voltaria sempre para a primeira. Uma chave precisa ser **injetora**: pessoas diferentes, chaves diferentes. Nome é texto para gente ler. No painel de verdade, cada pessoa leva um `id` do serviço, e o `aria-label` ganha o que distingue as duas aos ouvidos: "Marcar falta de: Bia, 3B". O texto visível do botão continua inteiro dentro do nome falado, porque quem comanda a página pela voz diz o que lê [@wcagrotulo].

## Para onde vai o foco quando a linha some
Junte o filtro com a tela otimista. Dalva filtra "3 faltas ou mais" e marca falta para Iara, que estava com 2. Iara aparece na lista. O serviço recusa, o valor volta a 2, e a linha some **com o foco dentro dela**. Você pode conferir no navegador: depois de remover um elemento com foco, `document.activeElement` passa a ser o `body`. E o próximo Tab? Testamos em um navegador da família do Chrome, em 30 de dezembro de 2026. Quando só a linha some, ele segue para a linha de baixo. Quando a lista inteira é redesenhada, como faz a nossa `f`, ele recomeça do alto da página, e Dalva perde o lugar. Outros navegadores podem agir de outro modo: teste no que a escola usa.

A solução curta devolvia o foco ao botão de mesmo nome. Falta decidir o que fazer se ele não existir mais:

```js rodar
function proximoFoco(antes, depois, atual) {
  if (depois.includes(atual)) return atual;
  const i = antes.indexOf(atual);
  const abaixo = antes.slice(i + 1).find((x) => depois.includes(x));
  const acima = antes.slice(0, i).reverse()
    .find((x) => depois.includes(x));
  return abaixo ?? acima ?? "filtro";
}

const antes = ["Davi", "Iara", "Bia"];
console.log(proximoFoco(antes, ["Davi", "Iara", "Bia"], "Iara"));
console.log(proximoFoco(antes, ["Davi", "Bia"], "Iara"));
console.log(proximoFoco(antes, ["Davi"], "Iara"));
console.log(proximoFoco(antes, [], "Iara"));
```

A mesma pessoa, a de baixo, a de cima e, se a lista ficou vazia, o filtro. A função é pura e testada sem navegador. A regra é uma escolha: outra equipe poderia mandar o foco sempre para o título da lista. O que não pode é ninguém ter escolhido.

## O botão ligado: quando um conserto cria outro defeito
O conserto da primeira passada usa `aria-pressed` e um sinal de visto. Uma versão anterior desta aula punha o visto dentro do texto do botão, e estava errada. O guia de padrões do W3C diz que o nome de um botão de liga e desliga **não pode mudar** quando o estado muda: ou o nome fica igual e `aria-pressed` conta o estado, ou o nome muda e `aria-pressed` não é usado [@apgbotao]. Com os dois, a pessoa ouve "visto, só com faltas, pressionado", a mesma notícia duas vezes. Em textos como "ligar" e "desligar", ouviria o contrário da verdade. O visto agora fica em um elemento com `aria-hidden`: aparece para os olhos e não entra no nome.

Conto o engano porque ele é típico. Quem sabe um pouco de ARIA acrescenta atributo para garantir. A regra número um do guia de uso vai na direção oposta: se já existe um elemento de HTML com o papel e o comportamento de que você precisa, use-o [@usarariaw3c]. O levantamento da WebAIM em um milhão de páginas iniciais, em fevereiro de 2026, encontrou em média 59,1 erros detectáveis nas páginas com ARIA e 42 nas que não o usavam. A própria WebAIM avisa que isso não prova que ARIA causa os erros: as páginas com ele também são mais complexas [@webaim2026].

## Cor é conta
A cor nunca pode ser o único sinal de uma informação ou de um estado [@wcagcor]. E, quando ela carrega texto, há uma medida.

"Está legível" é gosto até alguém medir. O contraste entre duas cores é definido por uma fórmula, com a luminância $L$ de cada uma, de 0 a 1 [@wcag22]:
$$ C = \frac{L_1 + 0{,}05}{L_2 + 0{,}05}, \qquad L_1 \ge L_2. $$

Texto comum pede pelo menos 4,5. Texto grande e contornos de controles, pelo menos 3 [@wcag22, critérios 1.4.3 e 1.4.11].

```js rodar
const luz = (hex) => [1, 3, 5]
  .map((i) => parseInt(hex.slice(i, i + 2), 16) / 255)
  .map((c) => c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4)
  .reduce((s, c, i) => s + c * [0.2126, 0.7152, 0.0722][i], 0);
const contraste = (a, b) => {
  const [x, y] = [luz(a), luz(b)].sort((p, q) => q - p);
  return (x + 0.05) / (y + 0.05);
};
const casos = [
  ["texto escuro na etiqueta ligada", "#111111", "#1d4ed8"],
  ["texto branco na etiqueta ligada", "#ffffff", "#1d4ed8"],
  ["aviso laranja no branco", "#f59e0b", "#ffffff"],
  ["aviso vermelho escuro no branco", "#b91c1c", "#ffffff"],
];
for (const [nome, a, b] of casos) {
  const c = contraste(a, b);
  console.log(c.toFixed(1).padStart(4), c >= 4.5 ? "passa" : "falha", nome);
}
```

A etiqueta de Ítalo, com texto escuro, falhava ao ser ligada. Com texto branco, passa, e a cor da identidade continua lá. Foi este o primeiro pedaço da conversa que andou, porque a conta não era sobre ele.

## Dizer a mesma coisa a quem não é técnico
Voltemos à mensagem que Celeste não entendeu. Três pessoas, três versões do mesmo fato:

| Para quem | O que a pessoa decide | O que dizer |
|---|---|---|
| Celeste, que apresenta na quinta | a data e o risco | "O filtro novo só funciona com mouse. A Dalva não consegue usá-lo como trabalha hoje, e o pai do Davi também não. Trocar leva meio dia. A quinta está de pé, sem a animação." |
| Ítalo, que desenhou | a aparência | "Ele precisa ser um botão por dentro. Por fora, continua a sua etiqueta. Quero ver com você o visto e o contorno do foco, que hoje não existem no desenho." |
| Dalva, que usa | se confia | "Tab até o filtro, espaço para ligar. Pode tentar agora e me dizer onde trava?" |

O padrão, para reaproveitar: **quem é atingido, o que não consegue fazer, quanto custa resolver e o que acontece com a data**. Nenhuma sigla. A sigla vai para a tarefa, onde Renan vai precisar dela.

A pesquisa com quem programa mostra que nem os especialistas ganham com jargão. David Swallow, Helen Petrie e Christopher Power reescreveram as diretrizes de acessibilidade como perguntas concretas, do tipo "dá para fazer isto só com o teclado?". Em um teste com 32 pessoas que desenvolvem sites, quem usou as perguntas achou em média 17,8 problemas em 35 minutos. Quem usou as diretrizes originais achou 13,2 [@swallow2016, seção 5]. É uma página só, e o material era das próprias autoras e autores.

E mostrar vale mais do que contar? Um estudo pequeno comparou dois jeitos de levar resultados de teste a quem desenvolve. Assistir às pessoas usando o sistema deu uma compreensão rica e criou empatia. O relatório escrito ajudou a entender problemas específicos e a atacá-los com método [@hoegh2006]. Faça os dois, nessa ordem. Renan pediu cinco minutos a Celeste: "Marque uma falta para o Davi sem encostar no mouse." Ela tentou, parou no filtro e perguntou: "É assim para a Dalva todo dia?"

## Defender quem não está na sala, sem falar no lugar da pessoa
Aqui há uma armadilha. Celeste, depois do teclado, quis ir adiante: "Vamos todos usar o celular de olhos fechados, para sentir o que o Samuel sente." A intenção é boa. A evidência é ruim.

Michelle Nario-Redmond e colegas mediram o efeito desse tipo de simulação em dois experimentos, com 60 e 50 estudantes. A simpatia aumentou. Também aumentaram o constrangimento e a sensação de impotência, e as atitudes sobre conviver com pessoas com deficiência não melhoraram. No segundo experimento, os participantes sentiram mais pena e não ficaram mais dispostos a entrevistar estudantes com deficiência para um projeto de acessibilidade [@nario2017]. Cinco minutos de olhos fechados ensinam como é **começar**, e não como é a vida de quem usa leitor de tela há anos e ouve a página em uma velocidade que você não acompanha.

Cynthia Bennett e Daniela Rosner fazem a crítica mais funda: exercícios de empatia podem afastar as pessoas do processo em que se dizia incluí-las, porque quem desenha passa a se sentir autorizado a falar por elas [@bennett2019]. Até a pesquisa da área tropeça nisso. Em um levantamento de artigos sobre acessibilidade, 8% dos que tinham estudo com participantes puseram outra pessoa para responder no lugar de quem interessava [@mack2021, seção 4.3].

O teste do teclado com Celeste não é simulação. Dalva usa teclado e estava ao lado, e a pergunta era sobre a página, não sobre como alguém se sente.

::: definicao Defesa de quem está ausente
Defender quem não está na sala é fazer três coisas: dizer que a pessoa existe, com o fato que se sabe; impedir que a decisão se torne difícil de desfazer antes de ouvi-la; e trazê-la, ou alguém como ela, para dizer por si. Decidir o que ela quer não faz parte.
:::

Na prática, Renan fez assim. Pediu a Dalva o contato de Samuel e perguntou por mensagem se ele toparia uma conversa de meia hora, **paga**, com horário à escolha dele. Mandou o endereço antes. Durante a conversa, pediu que ele tentasse descobrir as faltas de Davi e ficou quieto.

Samuel achou em doze minutos o que o time não tinha visto em três semanas. O filtro consertado funcionava. O problema era outro: a lista dizia "Davi: 4 faltas (atenção)", e ele queria saber **quais dias**, para conferir com o atestado que tinha enviado. Nenhuma diretriz pedia isso. Era a informação que faltava para todos os pais.

O W3C recomenda envolver usuários cedo e combinar isso com a verificação das normas, porque uma coisa acha o que a outra não acha [@w3cusuarios]. Também pede cautela: a opinião de uma pessoa não vale por todas as que têm a mesma deficiência [@w3cprojetos]. Samuel não representa quem usa ampliação de tela, nem quem usa teclado por outro motivo, nem quem lê devagar.

## A decisão, com o preço escrito
| Opção | Ganha | Custa |
|---|---|---|
| manter a etiqueta `<span>` até depois da quinta | a apresentação que Ítalo ensaiou | Dalva fica sem filtro; "depois" raramente chega |
| voltar à caixa de marcar comum | funciona hoje, sem trabalho | três semanas de identidade visual ignoradas; Ítalo não volta a propor |
| **botão com a aparência da etiqueta** | funciona para todos os que sabemos; a identidade fica | meio dia de Renan e a animação, que sai da quinta |
| refazer tudo com um kit pronto | muita coisa resolvida de uma vez | duas semanas e uma aparência que não é da escola |

A escolha tem perdas de verdade. Ítalo perdeu a animação de que mais gostava, diante de um conselho que o avalia. Renan pediu que Celeste dissesse isso a ele, e ela disse: "O filtro que aparece amanhã é seu, e a animação volta em janeiro, com pausa." No registro ficou: "Etiqueta de Ítalo, versão com teclado. Problema achado por Dalva. Detalhe por dia pedido por um pai." O nome de Samuel não entrou, porque ele preferiu assim.

```svg alt="Quatro partes do filtro: cor e forma de Ítalo ficaram; foco e teclado entraram com o botão; ligado ou não tem visto e aria-pressed; a animação foi adiada" legenda="A primeira linha é o que Ítalo ganhou e a última, o que ele perdeu. As do meio são o piso."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#a9b7c6">o mesmo filtro, por dentro e por fora</text><rect x="14" y="42" width="372" height="38" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="28" y="67" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">cor e forma</text><text x="372" y="67" font-size="15" text-anchor="end" fill="#e6edf3">de Ítalo, ficou</text><rect x="14" y="88" width="372" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="28" y="113" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">foco e teclado</text><text x="372" y="113" font-size="15" text-anchor="end" fill="#e6edf3">do botão, entrou</text><rect x="14" y="134" width="372" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="28" y="159" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">ligado ou não</text><text x="372" y="159" font-size="15" text-anchor="end" fill="#e6edf3">visto e aria-pressed</text><rect x="14" y="180" width="372" height="38" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="28" y="205" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">animação</text><text x="372" y="205" font-size="15" text-anchor="end" fill="#e6edf3">adiada, com pausa</text></svg>
```

## Um degrau acima
Quem é **principal** percebe que Renan ganhou esta e que vai ter de ganhar a próxima, com outra pessoa, na mesma discussão. Ela tira o piso da mesa de reunião: um botão pronto e bonito na biblioteca da casa, feito **com** Ítalo, e uma verificação automática que recusa elemento clicável sem teclado. Quem discute o piso toda semana acaba cansando de defendê-lo.

Quem é **diretora** se pergunta quem escolheu o público. A frase "ninguém aqui usa leitor de tela" descreve a contratação e a lista de convites, e não os pais. As decisões dela são de orçamento e de porta: uma verba pequena e fixa para ouvir quem usa, uma cláusula de acessibilidade no contrato de fornecedores e um critério de pronto que nem ela pode dispensar na véspera de uma apresentação.

# quebre
## "Os usuários preferem": a frase que encerra reuniões sem prova
Ítalo tinha um argumento de verdade. Ele mostrou as duas versões a oito pessoas da escola, e seis preferiram a etiqueta. Renan cronometrou as mesmas oito marcando dez faltas com cada versão (números inventados). Sete foram mais rápidas com a versão que aceita teclado. Quem ganhou?

Primeiro, quanto disso pode ser acaso. Se não houvesse diferença nenhuma, cada pessoa penderia para um lado como uma moeda.

```js rodar
const escolher = (n, k) =>
  k === 0 ? 1 : escolher(n - 1, k - 1) * n / k;
const aoMenos = (k, n) => {
  let s = 0;
  for (let i = k; i <= n; i++) s += escolher(n, i);
  return s / 2 ** n;
};
const doisLados = (k, n) => 2 * aoMenos(k, n);

for (const [nome, k, n] of [
  ["6 de 8 preferem a etiqueta", 6, 8],
  ["7 de 8 mais rápidas no teclado", 7, 8],
  ["30 de 40, a mesma proporção de 6 em 8", 30, 40],
]) console.log(doisLados(k, n).toFixed(3), nome);
```

Com uma moeda honesta, um resultado tão desigual quanto 6 a 2, para qualquer lado, sai em 29% das vezes. Um 7 a 1, em 7%. Nenhum dos dois encerra a discussão. A proporção de 6 em 8 só vira prova forte com mais gente: 30 em 40 aconteceria por acaso em 0,2% das vezes.

Segundo, os dois resultados não se contradizem. **Preferir e render são coisas diferentes.** Erik Frøkjær, Morten Hertzum e Kasper Hornbæk mediram 87 pessoas em 20 tarefas de busca de informação. A ligação entre tempo gasto e qualidade da resposta foi desprezível. Eles lembram um levantamento mais antigo, com 113 casos de 57 estudos: a preferência acompanhava bem a eficiência, e mesmo assim em 25% dos casos as pessoas não preferiam o sistema em que rendiam mais [@frokjaer2000, p. 345 e 346]. Uma metanálise posterior, de 73 estudos, achou correlações baixas entre eficácia, eficiência e satisfação [@hornbaek2007, p. 617]. Preferência é um indício sobre o desempenho. Não o substitui.

E o bonito não é mais usável? Marc Hassenzahl e Andrew Monk reviram a ideia e concluíram que ela foi exagerada. Quando a pessoa conhece pouco o produto, beleza e usabilidade percebida andam juntas porque as duas passam por uma impressão geral de "isto é bom" [@hassenzahl2010]. A nota que se dá à facilidade depois de olhar a tela mede, em boa parte, se a pessoa gostou da tela.

Terceiro, e mais importante: **a pergunta do piso não é estatística.** "Dá para usar sem mouse?" se responde com uma pessoa e um teclado. Não importa se sete em oito preferem a etiqueta.

::: teorema Um caso derruba o piso, e nenhum número de casos o garante
"Toda pessoa consegue terminar a tarefa" é falsa se existe uma que não consegue. Uma pessoa impedida a derruba. Mil pessoas que conseguem não a provam, porque a próxima pode ser a que não consegue.
:::

::: demonstracao
A negação de "para toda pessoa, consegue" é "existe uma pessoa que não consegue". Um exemplo prova a existência. Já uma lista finita de sucessos é compatível com a afirmação e com a sua negação, se houver alguém fora da lista.
:::

O teorema protege dos dois lados. Dalva travada no filtro encerra a discussão do piso, e ninguém pode responder "é só uma pessoa". Samuel satisfeito não encerra: Renan não pode escrever "acessível" porque um pai conseguiu.

```svg alt="Três caixas, da mais larga para a mais estreita: piso, em que um caso decide; medida, se rende mais; gosto, se combina com a casa" legenda="Comece por cima. Uma opção que não passa pelo piso não chega às outras duas perguntas."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><rect x="14.0" y="12" width="372" height="64" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="36" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">1. piso: alguém fica impedido?</text><text x="200" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">um caso decide</text><path d="M200 78V86" stroke="#a9b7c6" stroke-width="2"/><path d="M193 83l7 9 7-9z" fill="#a9b7c6"/><rect x="50.0" y="94" width="300" height="64" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="118" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">2. medida</text><text x="200" y="142" font-size="15" text-anchor="middle" fill="#e6edf3">rende mais?</text><path d="M200 160V168" stroke="#a9b7c6" stroke-width="2"/><path d="M193 165l7 9 7-9z" fill="#a9b7c6"/><rect x="84.0" y="176" width="232" height="64" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="200" y="200" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">3. gosto</text><text x="200" y="224" font-size="15" text-anchor="middle" fill="#e6edf3">combina com a casa?</text></svg>
```

## Quantas pessoas chamar?
Se um problema atrapalha uma fração $p$ das pessoas, a chance de ele aparecer com $n$ pessoas é $1-(1-p)^n$. Com $p = 0{,}3$, cinco pessoas o mostram em 83% das vezes. Daí vem o conselho das "cinco pessoas".

A conta depende de um $p$ que ninguém conhece antes, e que muda de problema para problema. Laura Faulkner testou 60 pessoas e sorteou grupos entre elas. Alguns grupos de cinco acharam 99% dos problemas. Outros, só 55%. Com dez pessoas, o pior grupo achou 80%. Com vinte, 95% [@faulkner2003].

E há o $p$ que é quase zero **na sua amostra** e 1 para quem importa. Se 1 em 100 pais usa leitor de tela e o painel o bloqueia, oito pessoas escolhidas ao acaso deixam de mostrar o defeito em 92% das vezes, porque $0{,}99^8 \approx 0{,}92$. Convidar ao acaso é o jeito mais educado de não descobrir. É preciso convidar de propósito.

```svg alt="Três curvas: um problema que atrapalha 30% das pessoas quase sempre aparece com dez; um de 10% aparece em 88% das vezes com vinte; um de 1%, em 18%" legenda="A linha pontilhada, embaixo, é a do exemplo do texto, 1 pessoa em 100. Sortear mais gente quase não ajuda: convide de propósito."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#a9b7c6">chance de aparecer, se atrapalha:</text><path d="M50 40V210H380" stroke="#33465a" stroke-width="2" fill="none"/><path d="M50 210 L66 160 L82 126 L98 102 L114 85 L130 73 L146 64 L162 59 L178 55 L194 52 L210 50 L226 48 L242 47 L258 47 L274 46 L290 46 L306 46 L322 45 L338 45 L354 45 L370 45" stroke="#34d399" stroke-width="4" fill="none"/><path d="M50 210 L66 194 L82 179 L98 165 L114 153 L130 142 L146 133 L162 124 L178 116 L194 109 L210 103 L226 97 L242 92 L258 87 L274 83 L290 79 L306 76 L322 73 L338 70 L354 67 L370 65" stroke="#facc15" stroke-width="4" fill="none" stroke-dasharray="9 5"/><path d="M50 210 L66 208 L82 207 L98 205 L114 203 L130 202 L146 200 L162 199 L178 197 L194 196 L210 194 L226 193 L242 191 L258 190 L274 188 L290 187 L306 185 L322 184 L338 183 L354 181 L370 180" stroke="#fb8b8b" stroke-width="4" fill="none" stroke-dasharray="3 5"/><text x="140" y="92" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">30%</text><text x="262" y="122" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">10%</text><text x="262" y="168" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">1%</text><text x="130" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">5</text><text x="210" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">10</text><text x="370" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">20</text><text x="200" y="256" font-size="16" text-anchor="middle" fill="#a9b7c6">pessoas escolhidas ao acaso</text></svg>
```

## O que o verificador automático não vê
Renan rodou um verificador, que deu zero erros, e quis mostrar isso ao conselho. Vale saber o que o zero diz.

Christopher Power e colegas observaram 32 pessoas cegas em 16 sites e registraram 1.383 problemas. Só 50,4% deles estavam cobertos por algum critério das diretrizes da época. E houve sites que aplicaram a técnica recomendada sem que ela resolvesse o problema [@power2012]. A tese de Freire, com o mesmo número de sites e um grupo maior, não encontrou relação significativa entre a maioria das medidas de conformidade e os problemas vividos [@freire2012, p. II]. São estudos de 2012, com as diretrizes 1.0 e 2.0. As de hoje são outras, e o argumento continua: conformidade é uma **parte** da prova.

```svg alt="Faixa dividida ao meio: 50,4% dos problemas estavam previstos por um critério das diretrizes e 49,6% não" legenda="Dados de Power e colegas, 2012, com a versão 2.0 das diretrizes. Cumprir todas as regras deixa a metade da direita intocada."
<svg viewBox="0 0 400 168" font-family="system-ui"><rect width="400" height="168" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#a9b7c6">1.383 problemas vividos por 32 pessoas</text><rect x="14" y="44" width="187" height="60" fill="#34d399" fill-opacity=".3" stroke="#34d399" stroke-width="3"/><rect x="201" y="44" width="185" height="60" fill="#fb8b8b" fill-opacity=".15" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><text x="107.744" y="81" font-size="20" text-anchor="middle" fill="#34d399" font-weight="700">50,4%</text><text x="293.744" y="81" font-size="20" text-anchor="middle" fill="#fb8b8b" font-weight="700">49,6%</text><text x="14" y="130" font-size="15" text-anchor="start" fill="#34d399">previstos por um critério</text><text x="386" y="152" font-size="15" text-anchor="end" fill="#fb8b8b">fora de qualquer critério</text></svg>
```

O contrário também engana. Se metade dos problemas escapa às regras, a outra metade está nelas. O levantamento da WebAIM achou falhas detectáveis por máquina em 95,9% das páginas iniciais que examinou; a mais comum é texto com pouco contraste, em 83,9% [@webaim2026]. Rode o verificador sempre. Só não o apresente como a voz de Samuel.

## Quem decide de verdade, segundo quem ouviu as reuniões
Equipes que dizem projetar "com base no usuário" nem sempre argumentam assim. Erin Friess acompanhou reuniões de um grupo iniciante que conhecia bem o método e dizia praticá-lo. Na hora de defender uma decisão, os argumentos muitas vezes não citavam os dados colhidos. Apelavam ao julgamento de quem projetava [@friess2010]. É um estudo de caso, com um grupo só.

Isso não quer dizer que argumentar bem seja manipular. A linha que separa cabe em uma frase: use só a estratégia que você poderia contar à outra pessoa, depois, sem perder a confiança dela.

Em empresas com muito tráfego, há quem resolva por experimento. Ron Kohavi e colegas defendem ouvir quem usa, e não a opinião de quem ganha mais na sala. Eles também listam o que o experimento não faz: diz qual versão venceu, e não **por quê**; e a novidade distorce os primeiros dias, para os dois lados [@kohavi2009, seções 1 e 3]. Uma escola com 300 famílias não tem gente suficiente para medir diferenças pequenas. Fingir que tem é outra forma de gosto, com casas decimais.

## O telão da entrada: quando o pedido é da chefia
Na quarta-feira, Celeste pediu mais uma coisa: "Ponha no telão da entrada a lista de quem está em atenção. Vermelho, com nome. As famílias vão se mexer."

O interesse dela é bom. Falta demais faz a criança perder o ano, e o conselho cobra. Renan tem duas objeções, e elas são de naturezas diferentes.

**A técnica:** o número 3 não quer dizer o que o telão diria. Bia tem três faltas, todas com atestado. "Atenção" ao lado do nome dela conta, para a escola inteira, que algo vai mal em casa, e o que houve foi uma semana doente.

**A de pessoas:** quem está na lista não foi ouvido, tem nove anos e não pode discordar. A lei brasileira manda tratar dado pessoal de criança no melhor interesse dela e limitar o uso de qualquer dado ao mínimo necessário para a finalidade [@lgpd, arts. 6 e 14]. Se o motivo da falta aparecer, entra um dado de saúde, com proteção maior. Isto não é orientação jurídica: a escola precisa consultar quem responde por privacidade antes de publicar.

E funcionaria? Julie Marsh, Caitlin Farrell e Melanie Bertrand ouviram docentes e direções de seis escolas que mostravam dados a estudantes para motivá-los. Muitas vezes o arranjo podia desmotivar: dados expostos em público, comparação entre colegas, foco na posição e pouca orientação sobre como melhorar. A pressão por resultado, vinda de cima, empurrava para isso [@marsh2014]. O estudo é sobre notas, nos Estados Unidos, e relata práticas, sem medir o efeito delas. Serve de aviso, e não de prova.

Renan respondeu por escrito, em cinco frases: "Celeste, o que você quer é que as famílias ajam cedo, e o painel ajuda nisso. No telão eu não consigo separar falta com atestado, e a lista mostra crianças para quem passa na calçada. Proponho uma mensagem só para a família, no mesmo dia, com as datas, e no telão o número da escola: 'presença desta semana: 94%'. Fica pronto na segunda. Se você preferir o telão com nomes, preciso que a pessoa responsável por privacidade diga sim antes."

Repare na última frase. Ela não ameaça nem finge que a decisão é de Renan. Põe a decisão no lugar certo e diz o que ele precisa para seguir. Celeste ficou com o número da escola. Não gostou: perdeu a imagem que tinha imaginado para o conselho. Na semana seguinte, pediu a Renan que revisse outro cartaz.

## O que esses argumentos não alcançam
- **A lei ajuda a abrir a porta, e não a terminar a conversa.** A Lei Brasileira de Inclusão torna obrigatória a acessibilidade nos sites de empresas com sede ou representação no país e de órgãos de governo, conforme as melhores práticas internacionais [@lbi, art. 63]. Quem ouve só "é lei" faz o mínimo para não ser cobrado.
- **Dizer que é importante não é fazer.** Em 2018, 404 profissionais de todas as regiões do Brasil responderam a um questionário. A maioria nunca tinha feito um site acessível, e 33,2% não se preocupavam em considerar isso em projetos futuros [@antonelli2018]. A amostra se escolheu sozinha.
- **O motivo costuma ser falta de condição, e não de caráter.** Em 15 entrevistas e 365 questionários de 26 países, apareceram falta de recurso, de conhecimento, de prazo, de verba e de apoio da empresa [@bi2022, seção 3.1]. Ítalo não é inimigo da acessibilidade. Ninguém tinha posto isso no pedido que ele recebeu.
- **Necessidades podem se chocar.** Um anúncio a mais ajuda uma pessoa e cansa outra. Nenhum teorema resolve: ouça as duas e ofereça a escolha.

# agora
## Exercícios
::: exercicio 1. O que fica no estado?
Diga o que entra no estado e o que se calcula: (a) a turma; (b) "Mostrando 2 de 3"; (c) o filtro ligado; (d) a lista de faltas enviadas e sem resposta; (e) o total de faltas da turma; (f) qual botão tem o foco.
:::

::: solucao
Entram (a), (c) e (d). Calculam-se (b) e (e). O caso (f) é o interessante: o foco é estado, mas mora no navegador. Ou você o lê antes de redesenhar e o devolve depois, ou evita substituir o elemento. Quem copia o foco para dentro do próprio estado cria duas verdades, porque a pessoa muda o foco com Tab sem avisar o seu programa.
:::

::: exercicio 2. Quando o teorema falha
O serviço passou a responder "faltas agora = 5" em vez de "aceito". (a) Que hipótese do teorema das ordens cai? (b) Dê uma sequência com duas operações em que a tela final fica errada. (c) Conserte.
:::

::: solucao
(a) As operações deixam de ser somas: cada resposta **substitui** o valor. (b) Bia tem 3. Saem duas marcações. O serviço responde 4 e depois 5, e as respostas chegam trocadas: a tela fica em 4. (c) A resposta leva um número de versão, e a tela ignora a que for mais antiga do que a última aplicada. Também vale voltar a responder "operação `c` aceita", que é soma.
:::

::: exercicio 3. A moeda da reunião
Dez pessoas compararam duas telas, e oito preferiram a primeira. (a) Se não houvesse preferência, com que chance sairia algo tão desigual, para qualquer lado? (b) A pessoa que não conseguiu usar a primeira tela está entre as dez. O que a conta diz sobre ela?
:::

::: solucao
(a) $2 \cdot (45 + 10 + 1)/1024 \approx 0{,}109$, ou 11%. É pouco para afirmar uma preferência geral. (b) Nada. A conta trata de preferência média, e uma pessoa impedida é um caso de piso. O erro a evitar é responder "8 a 2".
:::

::: exercicio 4. Traduza sem jargão
Escreva para uma diretora que não é técnica, em até 45 palavras: "O contraste do estado disabled está em 2,1:1 e o modal não faz focus trap, então quebramos 1.4.3 e a ordem de foco no fluxo de matrícula."
:::

::: solucao
Uma versão: "Na matrícula, dois pontos travam famílias. Um botão está tão claro que muita gente não vai lê-lo no celular. E, com a janela de confirmação aberta, quem usa teclado se perde atrás dela. Consertar leva um dia. Recomendo adiar a abertura para terça."

Repare em um detalhe técnico: as diretrizes isentam controles **desativados** da regra de contraste [@wcag22, critério 1.4.3]. A frase original erra ao citar a regra. O problema de leitura pode ser real mesmo assim, e a tradução honesta fala do efeito, e não da infração.

| Critério | 0 | 1 | 2 |
|---|---|---|---|
| quem é atingido | "o usuário" | um grupo vago | pessoas e situação |
| efeito | sigla ou regra | "fica ruim" | o que a pessoa não consegue fazer |
| custo e prazo | não diz | "é rápido" | um número |
| decisão pedida | nenhuma | implícita | uma, com data |
| vocabulário | três ou mais termos técnicos | um ou dois | nenhum |

De 8 a 10 está pronta para enviar.
:::

::: exercicio 5. Resposta escrita: "ninguém aqui usa"
Você está no lugar de Renan, na terça-feira. Ítalo acabou de dizer, na frente de Celeste: "Ninguém aqui usa leitor de tela. E a apresentação é na quinta." Escreva o que você manda aos dois, depois da reunião, em até 110 palavras.
:::

::: solucao
Uma versão: "Ítalo, a etiqueta ficou mais clara do que a caixa, e quero que ela vá para a quinta. Falta uma coisa: hoje ela só liga com o mouse. A Dalva marca as faltas com o teclado, e o pai do Davi lê o site com a voz do celular. Troco por um botão por dentro, com a sua aparência por fora. Leva meio dia, e a animação fica para janeiro. Preciso de você em duas decisões, o contorno do foco e o sinal de ligado: às 14h? Celeste, a data não muda. Se até quarta ao meio-dia não estiver pronto, vamos com a caixa simples."

| Critério | 0 | 1 | 2 |
|---|---|---|---|
| reconhece o trabalho | não | elogio genérico | algo exato que ficou melhor |
| traz a pessoa ausente | "acessibilidade" | "usuários de leitor de tela" | alguém concreto, sem expor o que não precisa |
| preço | esconde | cita | diz o que se perde e quem perde |
| papel do outro | recebe ordem | é avisado | decide uma parte real |
| plano B | não há | vago | com hora e com o que acontece |

Zero na primeira ou na quarta linha pede reescrita: a mensagem pode ganhar o filtro e perder Ítalo. Perde pontos também quem corrige a frase dele na frente de Celeste com "existe gente assim no mundo, sabia?".
:::

::: exercicio 6. Resposta falada: convidar sem usar
Você liga para um pai que usa leitor de tela, para pedir ajuda com o painel. Grave o convite, em até 60 segundos.
:::

::: solucao
Uma versão: "Oi, Samuel, aqui é o Renan, faço o painel de faltas da escola. A Dalva me contou que o site não funciona bem para o senhor. Queria convidar o senhor para me mostrar onde ele trava. É meia hora, por telefone ou aqui, no horário que preferir, e a escola paga por esse tempo. Não é uma prova: quem está sendo testado é o site. O que o senhor disser vira conserto, e eu conto depois o que mudou e o que não deu para mudar. Pode dizer não, e as faltas do Davi continuam chegando por telefone. Posso mandar o endereço antes?"

*Critérios.* Diz por que ele, sem fazer dele um representante. Paga e diz que paga. Deixa claro quem é testado. Promete devolver o resultado, inclusive o que não será feito. Garante que recusar não custa nada ao filho. Perde pontos quem fala em "ajudar pessoas como você" e quem pede que ele ensine de graça como tudo funciona.
:::

::: exercicio 7. Qualificação: a fila do posto
Caso fictício. Um posto de saúde vai trocar o papel por um painel de chamada na sala de espera e uma página para acompanhar a vez pelo celular. **Leda**, da recepção, quer nome completo na tela, porque senha confunde pessoas idosas. **Otoniel**, do visual, propõe só cores: verde, amarelo e vermelho. **Vânia**, que coordena, tem de inaugurar em dez dias. Um teste com 12 pessoas que estavam na sala deu:

| Medida | Nome completo | Senha com cor |
|---|---|---|
| perceberam a própria vez em até 1 minuto | 11 de 12 | 8 de 12 |
| disseram preferir | 5 | 7 |
| pediram ajuda | 1 | 4 |

Uma das quatro que pediram ajuda disse que não distingue as cores. Ninguém do teste usava leitor de tela, e uma pessoa que faz tratamento ali escreveu, em uma caixa de sugestões: "não quero o meu nome na parede". O que você recomenda, com que prova, e o que diz a cada um?
:::

::: solucao
**Separe as três perguntas.** *Piso:* só cor já caiu, com uma pessoa. Nome completo na parede também cai, por outro piso: revela quem está em tratamento, e dado de saúde tem proteção maior na lei. A caixa de sugestões, com um bilhete, pesa mais do que a preferência de cinco. *Medida:* 11 contra 8 em 12 é uma diferença que pode ser acaso. As mesmas pessoas viram os dois? Em que ordem? A tabela não diz. *Gosto:* 7 a 5 não decide nada.

**Uma recomendação defensável.** Senha curta e grande, com número e palavra ("sala 2, agora"), cor só como reforço, som junto com a imagem e chamada pelo **primeiro nome em voz** por Leda quando a pessoa não responde em um minuto. Na página do celular, uma região de aviso anuncia a vez. Inaugurar em dez dias com isso, manter o papel por mais um mês e convidar, de propósito e com pagamento, uma pessoa que usa leitor de tela e outra com pouca intimidade com celular.

**Outra, também defensável.** Deixar cada pessoa escolher na recepção, entre senha e apelido. Respeita mais gente e custa tempo de Leda na hora de maior fila. Ela precisa concordar, porque é quem paga.

**O que dizer.** A Leda: "Você está certa sobre a senha confundir, e o teste mostrou: 4 em 12. Quero resolver a confusão sem pôr o nome na parede." A Otoniel: "As cores ficam. Falta quem não as distingue: me ajuda com a palavra e a forma?" A Vânia: "A data está de pé. Preciso de um mês com o papel ao lado e da resposta de quem cuida de privacidade até sexta."

**Perde pontos** quem decide por 11 contra 8 sem comentar o tamanho; quem ignora o bilhete por ser um só; quem trata Leda como atrasada; quem promete "acessível" sem ter ouvido ninguém que use leitor de tela; e quem não diz o que acontece com a pessoa que não tem celular.
:::

## Um estudo pequeno que cabe em dois meses
**Pergunta.** Ver cinco minutos de vídeo de uma pessoa travando em uma tela muda a prioridade que a equipe dá ao conserto, em comparação com ler a descrição do mesmo problema? **Método.** Escolha oito problemas reais. Cada participante recebe quatro em vídeo e quatro em texto, sorteados, e ordena os oito por urgência. **Dado.** A posição de cada problema na lista e o motivo escrito. **Tamanho.** Com 24 participantes, cada problema aparece doze vezes em cada forma: dá para ver diferença grande de posição, e não pequena. **Ameaças.** Vídeo bom vence texto ruim; peça a outra pessoa que confira se os dois dizem o mesmo. Prioridade declarada não é conserto feito, então volte depois de um mês e conte o que mudou. **Ética.** Quem aparece no vídeo decide quem pode vê-lo, por quanto tempo, e recebe pelo trabalho.

# lembrar
## O que ainda está em discussão
::: debate Convencer pelo negócio ou pelo direito?
Um lado diz: fale de alcance, de custo e de clientes, porque é o que a diretoria ouve. O outro responde que isso ensina a organização a perguntar "quantos são?", e a resposta para um grupo pequeno será sempre "não vale". Os dois têm razão em prazos diferentes. O argumento de negócio abre a porta na quinta-feira. O de direito é o que a mantém aberta quando a conta não fecha. Renan usou o primeiro com Celeste e pediu que o segundo ficasse escrito no critério de pronto.
:::

::: debate Quem projeta deve decidir com dado?
Friess mostra gente que diz usar dados e argumenta sem eles [@friess2010]. A saída não é proibir julgamento: a maior parte das decisões de uma tela nunca terá um teste próprio. A proposta da aula é declarar o tipo. "Isto é piso", "isto eu medi, com oito pessoas", "isto é gosto meu, e aceito outro". Uma equipe que diz a terceira frase em voz alta discute menos.
:::

::: aberto O que uma verificação automática ainda pode aprender a ver?
Os estudos de 2012 mediram diretrizes antigas e páginas que mudavam pouco depois de carregar. Hoje as telas redesenham o tempo todo, e o foco perdido, a contagem repetida e o aviso que não vem só aparecem **durante** o uso. Não encontramos, nesta busca, uma medida recente de quantos problemas vividos por pessoas em telas assim escapam das ferramentas. **Como investigar:** repetir o desenho de Power e colegas com aplicações atuais e, para cada problema, registrar se alguma ferramenta o apontaria. **Ameaça:** quem aceita participar de estudos costuma ter mais prática com a tecnologia do que a maioria.
:::

::: aberto Ouvir uma pessoa muda a equipe por quanto tempo?
Hoegh e colegas viram compreensão e empatia logo depois da observação [@hoegh2006]. Se isso dura três meses, e se sobrevive à troca de metade da equipe, não sabemos. **Como investigar:** acompanhar por um ano quantos problemas de piso entram na linha principal, em equipes que observam pessoas todo trimestre e em equipes que recebem só o relatório. **O que mudaria esta aula:** ver que o efeito some em semanas, e que só a verificação automática e o critério de pronto seguram o piso.
:::

## Para a segunda-feira
- Tire o mouse da mesa por dez minutos e faça a tarefa principal da sua tela.
- Remova do estado tudo o que dá para calcular.
- Troque nome por `id` em todo lugar que procura uma pessoa.
- Na próxima discussão sobre a tela, pergunte: "isto é piso, medida ou gosto?".
- Escreva o nome de alguém que usa o que você faz e que nunca foi a uma reunião. Pergunte se essa pessoa quer ser ouvida, e pague por isso.
- Agradeça por escrito a quem desenhou o que você teve de mudar, dizendo o que ficou.

## O que levar para uma entrevista
"Como você convence quem não liga para acessibilidade?" costuma ser um convite a um discurso. Conte uma cena: quem ficava de fora, o que você mostrou em cinco minutos, o que a outra pessoa perdeu com a mudança e como você cuidou disso. Se apertarem com "e se a chefia mandar lançar assim mesmo?", diga o que faria: registrar quem fica impedido, oferecer a versão simples para a mesma data, combinar o prazo do conserto por escrito e levar o risco a quem responde por ele. E diga também o que não faria: chamar de acessível o que você sabe que não é.
