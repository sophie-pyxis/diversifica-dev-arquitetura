# ideia
## Três respostas que não são do mesmo tipo
É comum ver BIAN, DDD e C4 em uma tabela com três colunas, como se fossem três marcas do mesmo produto. São coisas de naturezas diferentes, e metade das confusões vem daí.

**O BIAN é um vocabulário com organização.** A versão 14, de fevereiro de 2026, traz 322 *Service Domains* [@bian14, p. 6]. A própria associação explica que o mapa em que eles aparecem é uma forma de arrumá-los, e que outros critérios levariam a outros desenhos com o mesmo conjunto [@bianmapa]. O vocabulário é a parte estável do acordo; a disposição na parede, não.

**O DDD traz uma regra de fronteira.** Um contexto delimitado diz onde um modelo vale. Evans pede que a fronteira seja marcada pela organização dos times, pelo uso em partes do programa e por coisas concretas, como o código e o esquema do banco [@evans2015, p. 2]. Não há lista pronta de contextos para consultar: cada empresa descobre os seus. Veja [aula:contexto2].

**O C4 é um jeito de desenhar.** Ele define quatro níveis de detalhe para mostrar a estrutura de um sistema. Seu autor diz que ele descreve programas, e não impõe processo, divisão de times nem forma de entregar [@c4faq]. O conteúdo do desenho vem de você.

| | BIAN | DDD | C4 |
|---|---|---|---|
| Natureza | vocabulário de referência | regra para traçar fronteiras | forma de desenhar |
| Quem mantém | uma associação do setor | cada time | cada time, com regras de um autor |
| Vem preenchido? | sim | não | não |
| Muda quando | sai uma versão | o negócio ou o time muda | o que roda muda |
| Erro típico | copiar como organograma | desenhar sem dono | misturar níveis |

## Uma ideia mais velha: descrever por visões
A necessidade de várias descrições do mesmo sistema é reconhecida há décadas. Em 1995, Philippe Kruchten propôs cinco visões, cada uma para um grupo de preocupações, com cenários que as costuram [@kruchten1995, p. 1-2]. Na mesma época, um grupo de Londres trabalhava com *ViewPoints*: cada participante mantém sua descrição, na notação que preferir, e a coordenação acontece por regras entre elas, sem um modelo central [@easterbrook1994, p. 1-2].

A norma ISO/IEC 42010, herdeira do padrão IEEE 1471, fixou três termos que ajudam aqui [@boucke2008, p. 68-69]:

::: definicao Preocupação, ponto de vista e visão
**Preocupação** é um interesse de alguém no sistema: custo, falha, prazo. **Ponto de vista** é o conjunto de convenções para construir e ler um tipo de descrição. **Visão** é o resultado de aplicar um ponto de vista a um sistema específico.
:::

Com esses termos, a tabela fica mais nítida. "Diagrama de containers" é um ponto de vista. "O diagrama de containers do Banco Alameda" é uma visão. O mapa de contextos do banco é outra visão. O BIAN não é nenhum dos dois: é uma fonte de nomes que pode alimentar uma visão, como "nossos sistemas por domínio do setor". Dizer "temos o BIAN" sem ter feito essa visão é ter um dicionário e nenhum texto.

## O que quer dizer "não se deduz"
A parte curta afirmou que uma lente não se deduz da outra. Dá para dizer isso com precisão, e a precisão rende uma ferramenta.

::: definicao Uma lente determina outra
Seja $P$ o conjunto das peças. Uma lente é uma função $f$ que dá a cada peça uma etiqueta. A lente $f$ **determina** a lente $g$ quando peças com a mesma etiqueta em $f$ têm sempre a mesma etiqueta em $g$:
$$ f(p) = f(q) \implies g(p) = g(q) \quad \text{para todo } p, q \in P $$
:::

No exemplo da aula, contexto não determina domínio: três peças em Pagamentos, dois domínios. O domínio até determina o contexto ali, porque só há um contexto. Isso é acidente de um exemplo pequeno, e a parte "Rodar" mostra a coincidência se desfazer com três peças a mais.

# imagine
Os três mapas do parque acertam no essencial: cada um serve a um trabalho, e nenhum está errado por omitir o que os outros mostram.

A analogia engana em um ponto. No parque, a árvore está no chão, e quem duvida do mapa vai até lá olhar. Em um banco, a "peça" comum aos mapas não é visível. Três pessoas podem dizer "serviço de pagamentos" e pensar em coisas diferentes, sem perceber. Antes dos mapas, é preciso uma lista de peças que todo mundo reconheça.

Susan Leigh Star e James Griesemer estudaram algo assim em um museu de zoologia, onde amadores, profissionais e administradores cooperavam com interesses distintos. Chamaram de **objetos de fronteira** as coisas que se adaptam a cada ponto de vista e continuam reconhecíveis em todos [@star1989]. O inventário de peças faz esse papel. É a árvore dos três mapas.

# preveja
## A previsão que custa caro: um para um para um
O palpite mais frequente é que um domínio vira um contexto, que vira um serviço. Ele é atraente porque transforma três decisões em uma. Quem o segue compra um desenho feito por outras pessoas, para outro fim, e o usa como planta do próprio sistema.

O próprio C4 mostra que nem o número de *caixas* é fixo. O guia oficial acompanha uma empresa que cresce. Enquanto um time só cuida de tudo, cada microsserviço aparece como um grupo de containers dentro de um sistema. Quando cada serviço passa a ter seu time, cada um é promovido a sistema de software, com desenho próprio [@c4micro]. **Nenhuma linha de código precisa mudar para isso.** Mudou quem responde, e o desenho acompanhou.

Kruchten já avisava que as visões se afastam com o tamanho: quanto maior o projeto, maior a distância entre a visão lógica e a de desenvolvimento, e também entre a de processos e a física [@kruchten1995, p. 12]. Em um exemplo de três peças, o um para um parece natural. É no sistema grande, onde mais se deseja o atalho, que ele menos vale.

## O palpite pelo nome
A parte "Quebre" conta de uma equipe que trocou uma etiqueta pela mais parecida. Quanto esse método erra? O programa usa uma medida comum de semelhança entre textos. Ele tenta achar, entre quatro nomes da versão 14, o sucessor de cinco nomes que saíram de uso. O sucessor certo é o anunciado nas notas da versão [@bian14, p. 10-11].

```python rodar
from difflib import SequenceMatcher

na_14 = ["Payment Confirmation", "Payment Settlement", "Payment Order Initiation", "Payment Rail"]
anunciado = {
    "Payment Order": "Payment Confirmation",
    "Payment Execution": "Payment Settlement",
    "Payment Instruction": "Payment Order Initiation",
    "Payment Initiation": "Payment Order Initiation",
    "ACH Operations": "Payment Rail",
}


def mais_parecido(nome):
    return max(na_14, key=lambda outro: SequenceMatcher(None, nome, outro).ratio())


for antigo, novo in anunciado.items():
    palpite = mais_parecido(antigo)
    print(f"{antigo:20} palpite: {palpite:25} {'certo' if palpite == novo else 'ERRADO'}")
```

Um acerto em cinco, com apenas quatro opções. E o acerto é o caso em que houve só uma troca de nome. Nas *mudanças de significado*, a semelhança do texto não ajudou nenhuma vez. São cinco casos escolhidos entre as mudanças de pagamentos, e não uma medida geral do método. A lição é mais estreita e mais útil: quando uma referência se reorganiza, nomes próximos podem marcar justamente as coisas que foram separadas.

# rodar
## Medir quanto uma lente diz sobre a outra
A definição de "determina" vira uma consulta. Para cada etiqueta de uma lente, conte quantas etiquetas diferentes aparecem na outra. Se alguma tem mais de uma, a pergunta "então qual é?" não tem resposta única. O inventário abaixo é fictício: as três peças da aula, mais três.

```sql rodar
create table pecas (peca text, dominio text, contexto text, time text);
insert into pecas values
  ('serviço de pagamentos', 'Payment Order',     'Pagamentos', 'Azul'),
  ('banco de pagamentos',   'Payment Order',     'Pagamentos', 'Azul'),
  ('executor',              'Payment Execution', 'Pagamentos', 'Azul'),
  ('tela do aplicativo',    'Payment Order',     'Canais',     'Verde'),
  ('tela do cadastro',      'Party Reference Data Directory', 'Canais',     'Verde'),
  ('cadastro',              'Party Reference Data Directory', 'Clientes',   'Verde');

with pares as (
  select 'peça' de, peca a, 'domínio' para, dominio b from pecas
  union all select 'domínio', dominio, 'contexto', contexto from pecas
  union all select 'contexto', contexto, 'domínio', dominio from pecas
  union all select 'contexto', contexto, 'time', time from pecas
  union all select 'time', time, 'contexto', contexto from pecas
), respostas as (
  select de, para, a, count(distinct b) quantas from pares group by all
)
select de, para, count(*) as etiquetas, count(*) filter (quantas > 1) as ambiguas
from respostas group by de, para order by ambiguas, de, para;
```

Leia de cima para baixo. Cada contexto tem um só time, e cada peça, um só domínio: zero ambiguidade. O time verde cuida de dois contextos, então saber o time não é suficiente para saber o modelo. Entre domínio e contexto, a dúvida vai nos dois sentidos. *Payment Order* aparece em Pagamentos e em Canais, porque a tela do aplicativo também trata de pedidos. E Canais usa dois domínios.

```svg alt="Três colunas de pontos ligados por linhas. À esquerda, três domínios; no centro, três contextos; à direita, dois times. As linhas entre domínio e contexto se cruzam. De contexto para time, cada contexto tem uma linha só" legenda="Siga as linhas. Da coluna do meio para a direita, cada ponto tem um caminho só. Da esquerda para o meio, alguns pontos têm dois, e é ali que falta uma decisão humana."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="70" y="28" font-size="16" fill="#c084fc" text-anchor="middle" font-weight="700">domínio</text><text x="248" y="28" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">contexto</text><text x="352" y="28" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">time</text><path d="M120 86L248 86" stroke="#facc15" stroke-width="2.5"/><path d="M120 86L248 156" stroke="#facc15" stroke-width="2.5"/><path d="M120 156L248 86" stroke="#a9b7c6" stroke-width="2.5"/><path d="M120 226L248 156" stroke="#facc15" stroke-width="2.5"/><path d="M120 226L248 226" stroke="#facc15" stroke-width="2.5"/><path d="M248 86L352 110" stroke="#a9b7c6" stroke-width="2.5"/><path d="M248 156L352 210" stroke="#a9b7c6" stroke-width="2.5"/><path d="M248 226L352 210" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="120" cy="86" r="8" fill="#c084fc"/><text x="106" y="82.0" font-size="15" fill="#e6edf3" text-anchor="end">Payment</text><text x="106" y="100.0" font-size="15" fill="#e6edf3" text-anchor="end">Order</text><circle cx="120" cy="156" r="8" fill="#c084fc"/><text x="106" y="152.0" font-size="15" fill="#e6edf3" text-anchor="end">Payment</text><text x="106" y="170.0" font-size="15" fill="#e6edf3" text-anchor="end">Execution</text><circle cx="120" cy="226" r="8" fill="#c084fc"/><text x="106" y="222.0" font-size="15" fill="#e6edf3" text-anchor="end">Party Ref.</text><text x="106" y="240.0" font-size="15" fill="#e6edf3" text-anchor="end">Data Dir.</text><circle cx="248" cy="86" r="8" fill="#34d399"/><text x="248" y="71" font-size="15" fill="#e6edf3" text-anchor="middle">Pagamentos</text><circle cx="248" cy="156" r="8" fill="#34d399"/><text x="256" y="144" font-size="15" fill="#e6edf3" text-anchor="start">Canais</text><circle cx="248" cy="226" r="8" fill="#34d399"/><text x="248" y="211" font-size="15" fill="#e6edf3" text-anchor="middle">Clientes</text><circle cx="352" cy="110" r="8" fill="#6aaeff"/><text x="352" y="137" font-size="15" fill="#e6edf3" text-anchor="middle">Azul</text><circle cx="352" cy="210" r="8" fill="#6aaeff"/><text x="352" y="237" font-size="15" fill="#e6edf3" text-anchor="middle">Verde</text><text x="200" y="272" font-size="15" fill="#facc15" text-anchor="middle">amarelo: um domínio, dois contextos</text></svg>
```

O resultado orienta o que guardar. **Onde a ambiguidade é zero, guarde uma informação e calcule a outra.** Anotar o time em cada peça seria repetir o que o contexto já diz, e a repetição um dia vai discordar. Onde há ambiguidade, a etiqueta precisa estar na peça, posta por alguém.

Ambiguidade zero no inventário de hoje também não é uma lei. "Cada contexto tem um só time" pode ser uma regra que o banco quer manter. "Cada domínio cai em um só contexto" seria coincidência. A consulta encontra o fato; decidir se ele é regra é trabalho de gente.

## Uma pergunta que só duas lentes respondem
Às 3h, o banco de pagamentos parou. O plantão sabe que peças dependem dele, porque o desenho de containers tem as setas. A diretoria pergunta outra coisa: que atividades do banco foram atingidas, e quem precisa ser chamado? Nenhuma lente sozinha responde. O caminho é seguir as setas do C4 e, no fim, ler as etiquetas das outras duas.

```sql rodar
create table pecas (peca text, dominio text, contexto text);
insert into pecas values
  ('banco de pagamentos',   'Payment Order',     'Pagamentos'),
  ('serviço de pagamentos', 'Payment Order',     'Pagamentos'),
  ('executor',              'Payment Execution', 'Pagamentos'),
  ('tela do aplicativo',    'Payment Order',     'Canais'),
  ('extrato',               'Current Account',   'Contas');
create table depende (peca text, de text);
insert into depende values
  ('serviço de pagamentos', 'banco de pagamentos'), ('executor', 'banco de pagamentos'),
  ('tela do aplicativo', 'serviço de pagamentos'), ('tela do aplicativo', 'extrato');

with recursive atingidas as (
  select 'banco de pagamentos' as peca
  union
  select d.peca from depende d join atingidas a on d.de = a.peca
)
select dominio, contexto, count(*) as pecas
from atingidas join pecas using (peca)
group by all order by dominio, contexto;
```

A consulta parte de uma peça e junta, volta por volta, quem depende das já atingidas. Dois domínios e dois contextos. O time de Canais não aparece como vizinho do banco de dados no desenho, e mesmo assim precisa ser avisado: a tela depende do serviço, que depende do banco. Contas fica de fora. A tela usa o extrato, mas o extrato não usa a tela, e a direção da seta decide.

É para isso que serve o trabalho de etiquetar. A resposta sai em segundos, e só está certa se as setas *e* as etiquetas estiverem certas. Um erro em qualquer lente vira erro na resposta, sem aviso.

## O calendário do vocabulário
Quanto trabalho traz uma versão nova do BIAN? Uma forma de estimar é comparar os nomes de arquivo do repositório público. Contamos em 26 de dezembro de 2026: a pasta da versão 13 tem 250 descrições de API, e 11 desses nomes não existem na pasta da 14 [@bianrepo]. Se um banco usa $k$ nomes escolhidos ao acaso, a chance de ter de rever ao menos um é $1 - (1 - 11/250)^k$.

```python rodar
sumiram, total = 11, 250
for usados in [1, 5, 10, 30]:
    alguma = 1 - (1 - sumiram / total) ** usados
    print(f"{usados:2} etiquetas: {alguma:.0%} de chance de rever ao menos uma")
```

"Ao acaso" é a hipótese frágil. As mudanças vieram juntas: **todos os cinco** nomes que começavam por *Payment* na versão 13 sumiram. Um banco que só etiquetou empréstimos não teve trabalho. Um que etiquetou pagamentos teve de rever tudo. A média esconde os dois.

Um cuidado com os números oficiais. As notas listam 18 domínios novos e 7 obsoletos, e o quadro de totais vai de 327 para 322 [@bian14, p. 6, 10]. As duas coisas não fecham por soma direta, e o documento não explica o critério do quadro. É por isso que a conta acima usa nomes de arquivo, que qualquer pessoa pode conferir.

Mudar não é defeito de uma referência. Tiago Volpato, em dissertação na USP, parte do problema contrário: muitas arquiteturas de referência *não* evoluem como deveriam e perdem a utilidade para o setor que descrevem. Ele propõe fatores para avaliar se uma delas se sustenta ao longo do tempo [@volpato2018]. Para quem usa, a conclusão é preparar-se: escolha uma referência que muda, e guarde os nomes dela de modo que a mudança custe pouco.

# linhas
## A relação entre visões é um objeto próprio
Se nenhuma lente se deduz de outra, a ligação entre elas precisa ser *escrita* em algum lugar. Nelis Boucké e colegas revisaram o que se publicou sobre isso e encontraram um campo fragmentado, em que cada grupo dava um nome diferente para coisas parecidas. Eles organizam as relações pelo uso [@boucke2008, p. 70-72]:

| Uso | Pergunta | No Banco Alameda |
|---|---|---|
| conferir | as visões se contradizem? | há peça no desenho que ninguém roda? |
| compor | o que vejo juntando duas? | que domínios caem se este banco de dados parar? |
| rastrear | de onde veio esta decisão? | por que há dois domínios neste contexto? |
| transformar | dá para gerar uma a partir da outra? | gerar o desenho a partir do inventário |

A recomendação central do artigo é tratar a relação com a mesma seriedade da visão [@boucke2008, p. 78]. Na prática, a coluna "domínio" de um inventário não é um detalhe do C4. É uma relação entre duas visões, com autora, data e justificativa.

## Nem toda etiqueta quer dizer "é igual a"
"Nosso contexto Pagamentos *é* Payment Order" pode significar pelo menos quatro coisas. Quem trabalha com vocabulários já enfrentou isso. A recomendação SKOS, do W3C, oferece relações para ligar conceitos de listas diferentes: correspondência **exata**, **próxima**, **mais ampla**, **mais restrita** e **relacionada** [@skos, seção 10].

A especificação traz um detalhe precioso. A correspondência próxima *não é transitiva*, para evitar que erros se acumulem quando se combinam listas; a exata é [@skos, seção 10]. Em palavras do banco: se o produto do fornecedor é próximo de *Current Account*, e *Current Account* é próximo do nosso contexto Contas, nada se conclui sobre o produto e o nosso contexto. Dois "quase" podem somar um "não".

```sql rodar
create table produto (nome_do_fornecedor text, relacao text, dominio text);
insert into produto values ('Motor de ordens',   'exata',   'Payment Order'),
                           ('Central de avisos', 'próxima', 'Payment Order'),
                           ('Cofre de contas',   'ampla',   'Current Account');
create table casa (dominio text, relacao text, contexto text);
insert into casa values ('Payment Order',   'exata',   'Pagamentos'),
                        ('Current Account', 'próxima', 'Contas');

select nome_do_fornecedor, contexto,
       case when p.relacao = 'exata' and c.relacao = 'exata' then 'pode usar'
            else 'uma pessoa confere' end as conclusao
from produto p join casa c using (dominio)
order by nome_do_fornecedor;
```

Só a cadeia feita de duas exatas passa sem conferência. As outras duas linhas não estão erradas. Estão pedindo uma pessoa. Um fornecedor que se diz aderente ao BIAN oferece a *primeira* metade da cadeia. A segunda é sua, e tem aula própria: [aula:contratobian].

```svg alt="Três caixas em linha: produto do fornecedor, domínio do BIAN e contexto do banco. Em cima, duas ligações exatas levam a uma ligação exata. Embaixo, duas ligações próximas levam a um ponto de interrogação" legenda="Compare os dois caminhos. Dois iguais dão um igual. Dois parecidos não dão nada que se possa afirmar sem olhar."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><rect x="10" y="48" width="96" height="44" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="58" y="75" font-size="15" fill="#e6edf3" text-anchor="middle">produto</text><rect x="152" y="48" width="96" height="44" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="75" font-size="15" fill="#e6edf3" text-anchor="middle">domínio</text><rect x="294" y="48" width="96" height="44" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="342" y="75" font-size="15" fill="#e6edf3" text-anchor="middle">contexto</text><path d="M106 70H152" stroke="#34d399" stroke-width="3"/><text x="129" y="42" font-size="15" fill="#34d399" text-anchor="middle">exata</text><path d="M248 70H294" stroke="#34d399" stroke-width="3"/><text x="271" y="42" font-size="15" fill="#34d399" text-anchor="middle">exata</text><path d="M58 94V110H342V94" fill="none" stroke="#34d399" stroke-width="2.5"/><rect x="140" y="99" width="120" height="24" fill="#0f1419"/><text x="200" y="116" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">é exata</text><rect x="10" y="174" width="96" height="44" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="58" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">produto</text><rect x="152" y="174" width="96" height="44" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">domínio</text><rect x="294" y="174" width="96" height="44" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="342" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">contexto</text><path d="M106 196H152" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><text x="129" y="168" font-size="15" fill="#facc15" text-anchor="middle">próxima</text><path d="M248 196H294" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><text x="271" y="168" font-size="15" fill="#facc15" text-anchor="middle">próxima</text><path d="M58 220V236H342V220" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><rect x="140" y="225" width="120" height="24" fill="#0f1419"/><text x="200" y="242" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">quem sabe?</text></svg>
```

## Etiquetar uma peça, do começo ao fim
Entre "procure o domínio certo" e uma etiqueta confiável há um método. Este é uma proposta da aula, montada a partir das fontes acima. O caso é o leitor de fraudes.

1. **Descreva com as palavras do time, em uma frase.** "Lê cada pagamento e marca os que parecem golpe." Ainda sem olhar a lista do setor, para que ela não dite a resposta.
2. **Separe até três candidatos.** Busque pelo que a peça *faz*, e não pelo nome dela. Um só candidato é sinal de busca curta.
3. **Leia as definições inteiras.** Anote, para cada candidato, o que ele inclui e a sua peça não faz, e o que a sua peça faz e ele não inclui. As duas listas vazias dão uma relação exata. Só a primeira com itens, mais ampla. As duas com itens, próxima ou relacionada.
4. **Escreva a escolha com relação, versão, data, autoria e motivo.** Uma linha de motivo já evita refazer a discussão.
5. **Peça a uma segunda pessoa que repita os passos 2 e 3 sem ver a sua resposta.** Se der diferente, a definição é ambígua ou a peça faz duas coisas. Os dois achados valem o tempo.

O registro cabe em poucas linhas. O exemplo abaixo é para leitura e não foi executado; os valores são fictícios.

```yaml
peca: servico-de-pagamentos
contexto: Pagamentos
setor:
  referencia: BIAN
  versao: "13"
  dominio: Payment Order
  relacao: exata
  por: Lia
  em: 2026-12-26
  motivo: recebe e valida pedidos; quem executa é outra peça
```

Quanto custa? Com 20 minutos por peça para a primeira pessoa e 10 para a segunda, 120 peças pedem 60 horas. Os números são inventados; meça as dez primeiras e refaça a conta. Se o total assustar, etiquete só o que a próxima decisão exige, como os sistemas de uma negociação com fornecedor.

## A etiqueta que chegou à diretoria antes de chegar ao time
O passo 5 do método, pedir a uma segunda pessoa, parece um luxo quando há prazo. Veja o que ele evita. A cena é composta e fictícia, com números inventados.

Uma cooperativa de crédito rural negocia com três fornecedores. Aurélio, arquiteto corporativo, tem duas semanas para dizer o que cada produto cobre. Ele etiqueta os 48 sistemas da casa com os domínios do setor. Está sozinho, e marca a relação como `exata` em todos, porque o campo era obrigatório.

A consulta funciona. Nove sistemas têm o mesmo domínio que um dos produtos. Na apresentação ao conselho, eles aparecem em uma coluna com o título "cobertos pelo produto". Um deles é o de renegociação de dívidas, que Dirce mantém com três pessoas. Ela descobre por uma foto da tela, mandada por um colega: "vocês vão acabar?".

### Duas listas que ninguém tinha escrito
Dirce poderia ter respondido na mesma moeda, com um texto sobre a ignorância da arquitetura. Ela pede uma hora e o passo 3.

O que a definição do domínio inclui e o sistema dela não faz: envio a cartório e venda de carteira (definição inventada para a cena). O que o sistema dela faz e o domínio não inclui: remarcar parcelas pela **colheita**. Em ano de seca, o vencimento segue a safra, e não o mês. Dos 3.900 contratos renegociados, 1.130 estão nessa regra.

As duas listas têm itens. Pela tabela do método, a relação não é exata; é próxima. E dois "quase" em sequência, do produto ao domínio e do domínio ao sistema, não autorizam a palavra "cobertos".

Dirce também precisou engolir uma parte. Boletos, cartas e lembretes são metade do código dela, e o produto faz os três melhor. Isso ela não tinha contado a ninguém.

### Por que os dois tinham pressa
Aurélio queria comparar fornecedores com a mesma régua. Sem uma lista comum, cada um descreve o próprio produto com as palavras que o favorecem, e a cooperativa já comprou mal assim. O trabalho dele protege todos os times, e nenhum deles o tinha procurado para agradecer.

Dirce queria não ser a última a saber. Ela trata de famílias em ano ruim, e viu essa parte do trabalho desaparecer dentro de uma etiqueta.

Beth Bechky estudou, em uma fábrica, engenheiros, técnicos e montadores em volta de dois objetos: os desenhos e as máquinas. Eles serviam para resolver problemas entre os grupos. Serviam também para outra coisa: ter autoridade sobre o desenho reforçava ou redistribuía **de quem era** cada tarefa, e quão legítimo parecia o trabalho de cada grupo [@bechky2003]. Lemos o resumo. A passagem de um desenho de engenharia para uma coluna de inventário é nossa, e ajuda a entender por que uma etiqueta errada doeu mais do que um erro de digitação. **Quem etiqueta descreve o sistema e, sem querer, diz quem é substituível.**

### Quem assina a relação
Deixar cada time etiquetar a si mesmo daria uma casa em que tudo é único e nada se compara. Deixar com Aurélio dá velocidade, e o que acabou de acontecer. Eles combinam o seguinte:

- toda etiqueta usada em decisão de compra tem duas assinaturas, a de quem cuida do vocabulário e a de quem cuida da peça;
- se as duas discordam, as duas versões aparecem, e a decisão espera por uma conversa com data;
- etiqueta com uma assinatura só pode ficar no inventário, e não pode ir para slide que decida algo.

Fazer isso com 48 sistemas tomaria 48 horas, contando meia hora de duas pessoas em cada um. Eles fazem com os nove da negociação, em 9 horas. O resultado: cinco exatas, três próximas e uma que era engano de nome.

A reunião com os fornecedores escorrega oito dias, e um desconto de 40 mil reais expira. Aurélio leva a conta ao conselho junto com a correção, e diz que o erro da coluna foi dele. Os outros 39 sistemas continuam com uma assinatura, e um dia alguém vai esquecer a regra e pôr um deles em um slide.

::: exercicio Reescreva o título da coluna
A coluna dizia "cobertos pelo produto". Você tem cinco relações exatas, três próximas e uma dúvida. Escreva o novo título e a nota de rodapé, em até quatro frases, para um conselho que lê a página em trinta segundos.
:::
::: solucao
Uma versão. Título: "O que o produto pode substituir: 5 sim, 3 em parte, 1 em estudo". Nota: "Em parte quer dizer que falta algo que usamos. Na renegociação de dívidas, falta o vencimento pela safra, que vale para 1.130 contratos em ano de seca. Cada linha foi conferida pela arquitetura e pelo time responsável, em 14 de maio. A versão apresentada em abril dizia 9 e estava errada."

**Correção, de 0 a 5.** O título já traz a divisão, sem depender da nota (1). "Em parte" vem com a consequência para uma pessoa associada, e não com o nome da relação (1). Diz quem conferiu e quando (1). Corrige em público o que foi público (1). Não usa a nota para defender nenhum dos lados (1).
:::

**Um degrau acima.** Uma principal cuida da coluna "relação" mais do que da coluna "domínio", porque é nela que um "quase" vira um "sim". Uma diretora repara no que a pergunta dela fez: pedir, em duas semanas, "uma lista do que o produto cobre" produz uma lista, com ou sem os times. O prazo escolheu quem seria ouvido antes de Aurélio abrir a planilha.

## Gerar o desenho ou desenhar o inventário
Se as visões precisam concordar, por que não atualizar uma a partir da outra, nos dois sentidos? Bancos de dados chamam isso de problema de atualização de visões. Nathan Foster e colegas o estudaram com um objeto que, por coincidência feliz, batizaram de *lens*: um par de funções. Uma, *get*, tira a visão da fonte. Outra, *put*, recebe a visão alterada **e a fonte antiga**, e devolve a fonte nova [@foster2007, p. 6].

Duas leis dizem quando o par se comporta bem. Se ninguém mexeu na visão, a fonte volta igual. E o que se alterou na visão aparece quando ela é tirada de novo:

$$ \text{put}(\text{get}(s), s) = s \qquad\qquad \text{get}(\text{put}(v, s)) = v $$

```python rodar
inventario = {
    "serviço": {"contexto": "Pagamentos", "dominio": "Payment Order", "le": []},
    "executor": {"contexto": "Pagamentos", "dominio": "Payment Execution", "le": ["banco"]},
    "banco": {"contexto": "Pagamentos", "dominio": "Payment Order", "le": []},
}


def ver(inventario):
    return {nome: peca["contexto"] for nome, peca in inventario.items()}


def devolver(desenho, inventario):
    vazia = {"dominio": "?", "le": []}
    return {n: {**inventario.get(n, vazia), "contexto": c} for n, c in desenho.items()}


print("sem mexer, volta igual:", devolver(ver(inventario), inventario) == inventario)
desenho = {**ver(inventario), "painel": "Plataforma"}
novo = devolver(desenho, inventario)
print("a mudança aparece:", ver(novo) == desenho)
print("o que o desenho não sabe:", novo["painel"])
print("sem o inventário antigo:", devolver(ver(inventario), {})["executor"])
```

As duas leis valem para o nosso par. As duas últimas linhas mostram o limite. O painel novo entrou sem domínio e sem ligações, porque o desenho não tem onde dizer isso. E, sem o inventário antigo, o executor perdeu tudo o que sabíamos dele.

::: teorema Quem esquece não reconstrói
Se uma visão *get* dá o mesmo resultado para duas fontes diferentes, então não existe função *put* que dependa só da visão e satisfaça a primeira lei.
:::

::: demonstracao
Suponha que exista $u$ com $u(\text{get}(s)) = s$ para toda fonte $s$. Tome $s_1 \ne s_2$ com $\text{get}(s_1) = \text{get}(s_2)$. Aplicando $u$ aos dois lados, $s_1 = u(\text{get}(s_1)) = u(\text{get}(s_2)) = s_2$. Contradição.
:::

O resultado é curto e decide uma discussão de equipe. Todo desenho útil esquece alguma coisa; é para isso que ele serve. Logo, **o desenho não pode ser a fonte da verdade sobre o que ele omite.** O caminho seguro vai do inventário para os desenhos. Quem prefere editar o desenho precisa de uma ferramenta que guarde o resto por trás.

## Regras que se conferem sozinhas
A revisão da norma discutida por Boucké previa regras de correspondência entre pontos de vista, com um exemplo que serve de molde: todo componente de programa executa em ao menos uma plataforma [@boucke2008, p. 77]. Yanja Dajsuren e colegas escreveram regras assim para a indústria automotiva, em uma ferramenta que as confere [@dajsuren2014, p. 1]. Para o banco, cinco regras cabem em uma consulta.

```sql rodar
create table pecas (peca text, contexto text, dominio text, versao text);
insert into pecas values
  ('serviço de pagamentos', 'Pagamentos', 'Payment Order', '13'),
  ('leitor de fraudes',     'Fraudes',    null,            null),
  ('robô antigo',           null,         null,            null),
  ('painel',                'Plataforma', 'não se aplica', null),
  ('extrato',               'Contas',     'Current Account', null);
create table roda (peca text);
insert into roda values ('serviço de pagamentos'), ('leitor de fraudes'), ('robô antigo'),
                        ('painel'), ('planilha da noite');

select 'sem contexto' as regra, peca from pecas where contexto is null
union all select 'domínio em branco', peca from pecas where dominio is null
union all select 'domínio sem versão', peca from pecas
  where dominio <> 'não se aplica' and versao is null
union all select 'desenhada e não roda', peca from pecas anti join roda using (peca)
union all select 'roda e não desenhada', peca from roda anti join pecas using (peca)
order by regra, peca;
```

Repare na diferença entre as duas últimas famílias de achados. Burak Uzun, em tese sobre conformidade entre arquitetura e código, usa dois nomes: **ausência**, quando o previsto não existe, e **divergência**, quando existe o que não foi previsto [@uzun2021, p. 15]. "Extrato" está no desenho e não roda: ausência. A "planilha da noite" roda e ninguém desenhou: divergência. A segunda costuma ser a mais perigosa, porque quem consulta só o desenho nunca vai perguntar por ela.

## Quanta contradição tolerar
As regras acima acham seis problemas. É preciso zerar a lista antes de seguir? Steve Easterbrook, Anthony Finkelstein, Jeff Kramer e Bashar Nuseibeh argumentaram que não. Manter tudo coerente o tempo todo é um peso desnecessário, e pode forçar decisões cedo demais. Eles propõem conferir relações uma a uma, em momentos escolhidos, e *administrar* o que não bate [@easterbrook1994, p. 1-2].

Administrar é diferente de ignorar. Uma contradição administrada tem registro, responsável e data. "Domínio em branco no leitor de fraudes, com Rui, até março" é aceitável. O mesmo campo em branco, sem ninguém, é uma dúvida que alguém vai ter de redescobrir. É a lógica de [aula:dividaregistro] aplicada a desenhos.

# quebre
## Cinco misturas e como reconhecê-las
- **Domínio como caixa do C4.** O desenho traz uma caixa "Party Reference Data Directory", e ninguém sabe dizer onde ela roda. Um domínio é uma capacidade, e não um programa.
- **Contexto como pasta.** Três times alteram o mesmo contexto "porque está no mesmo repositório". Sem quem decida o sentido das palavras, a fronteira é decorativa.
- **Mapa do setor como organograma.** Cria-se uma área por domínio. O mapa é um arranjo entre muitos possíveis, como a própria BIAN diz, e muda com as versões. O assunto continua em [aula:areabian].
- **Container como contexto.** O banco de dados e o serviço viram "dois contextos" por estarem em caixas separadas. No exemplo da aula, são duas peças do mesmo modelo.
- **Etiqueta sem versão.** "Payment Order" escrito em 2025 e lido em 2027 pode apontar para coisas diferentes. Sem a versão, não há como saber qual definição a pessoa leu.

## O desenho que quer ser tudo
Kruchten abriu seu artigo de 1995 com uma queixa que continua atual. Em muitos desenhos de arquitetura não se sabe se as caixas são programas em execução, pedaços de código, computadores ou agrupamentos lógicos, nem se as setas são dependências, chamadas ou dados. Em geral, um pouco de cada [@kruchten1995, p. 1]. Colocar domínio, contexto e container na mesma folha, com caixas iguais, recria o problema com nomes novos.

Um teste de um minuto: aponte para uma caixa e pergunte "se eu desligar isto, o que para?". Se a resposta for "isso não se desliga", ela é uma capacidade ou uma fronteira, e não uma peça. Uma lente pode aparecer *sobre* outra, como a moldura do contexto e a etiqueta roxa no desenho desta aula. O que não funciona é uma caixa cujo tipo ninguém sabe dizer.

## O que se mediu sobre C4 na prática
Robbert Jongeling e colegas acompanharam uma empresa de sistemas embarcados dois anos depois de adotar o C4. Responderam 48 de cerca de 150 pessoas de engenharia. Os ganhos mais citados foram a organização da documentação e a proximidade com o código [@jongeling2025, p. 1, 8, 11]. Três achados interessam a esta aula:

- Cerca de um terço nunca olha os desenhos de contexto e de containers. O uso se concentra nos níveis mais baixos [@jongeling2025, p. 10]. Os desenhos altos serviram à conversa com quem não programa [@jongeling2025, p. 7].
- A conferência entre desenho e código continuou manual, em revisões [@jongeling2025, p. 7].
- Uma pessoa relata que cada time interpreta o C4 de um jeito, com qualidade desigual [@jongeling2025, p. 13].

O último ponto se repete em outro lugar. Jānis Grabis e Jānis Kampars, da Universidade Técnica de Riga, analisaram os desenhos de três projetos e viram variações grandes. A organização de cada projeto influenciou a aparência deles, e os autores concluem que falta orientação sobre o método [@grabis2025, p. 6-7]. Dar a todos a mesma notação não garante que todos desenhem a mesma coisa.

::: limite Até onde vão esses estudos
O primeiro é um relato de uma empresa, em uma área para a qual o autor do C4 diz que o modelo talvez seja menos indicado [@c4faq]. Cerca de 30% responderam, e quem respondeu pode ter opinião mais forte do que quem não respondeu. O segundo analisa documentos, e não efeitos. Nenhum compara equipes com e sem C4.
:::

## O que se sabe sobre combinar visões
Antonio Cicchetti, Federico Ciccozzi e Alfonso Pierantonio partiram de mais de 8.600 registros e analisaram 40 estudos sobre modelagem com várias visões. Encontraram termos sem acordo, propostas sem avaliação em ambiente industrial e pouco apoio para manter a coerência de *significado* entre visões [@cicchetti2019]. A última lacuna é o nosso caso. Uma ferramenta confere que o campo "domínio" está preenchido. Ela não confere que está certo.

Do lado do BIAN, encontramos pouca pesquisa independente. Sabah Al-Fedaghi e Mousa Alsulaimi, por exemplo, discutem a notação e propõem outra forma de representar os processos [@alfedaghi2018]. Não encontramos, nesta busca, um estudo que meça se um banco que etiqueta sistemas com o BIAN integra ou troca fornecedores com menos esforço. A associação publica relatos de sucesso, e ela é parte interessada. Trate o benefício como hipótese razoável, a testar no seu caso.

A evidência mais próxima que achamos vem de um parente: arquiteturas de referência, que trazem peças prontas além de nomes. Silverio Martínez-Fernández e colegas ouviram 28 pessoas de nove projetos de uma consultoria, dois deles pelo menos em bancos. Para 82%, o custo de desenvolver caiu. Para 63%, a dificuldade foi a curva de aprendizado. E 22% citaram algo que lembra a nossa chave trocada: quando a referência ainda não oferece o que a aplicação precisa, o trabalho fica parado à espera dela [@martinez2017, p. 6-10]. São percepções, de uma empresa que vende esse serviço, e nenhuma economia foi medida ali. Transportar isso para um vocabulário, que não traz peça pronta nenhuma, exige cautela em dobro.

Há um relato próximo sobre DDD em empresa grande. Em dissertação na Universidade Técnica de Munique, Christina Schimpfle desenhou e experimentou, com três times de uma seguradora, um modo de usar DDD em uma organização ágil. Quem cuida da arquitetura mantém a visão do conjunto e modera as oficinas [@schimpfle2017, p. 123]. A ligação entre as visões, ali, é uma *pessoa*, e não um documento.

# agora
## Exercícios
::: exercicio Que lente responde
Para cada pergunta, diga a lente e o que ela não consegue dizer: (a) "se o banco de dados de clientes parar, o que mais para?"; (b) "quem aprova mudar o que chamamos de cliente ativo?"; (c) "este produto do fornecedor cobre o mesmo que o nosso sistema de garantias?".
:::
::: solucao
(a) C4, no nível de containers: as setas mostram quem depende do banco. Não diz que atividade do negócio é afetada; para isso, junte a etiqueta de domínio. (b) DDD: o time do contexto em que "cliente ativo" é definido. Não diz onde a regra está programada. (c) BIAN, como língua comum: ache o domínio dos dois lados e compare as definições. Não diz se o produto funciona bem, nem se cabe na sua fronteira.
:::

::: exercicio Guardar ou calcular
Um inventário tem as colunas peça, contexto, time e centro de custo. Cada contexto tem um time, e cada time tem um centro de custo. (a) Que colunas devem ficar na tabela de peças? (b) Um contexto passa a ser dividido por dois times. O que muda?
:::
::: solucao
(a) Só peça e contexto. O time é determinado pelo contexto, e o centro de custo, pelo time; cada um fica em sua tabela. Se fossem repetidos em cada peça, uma troca de time exigiria alterar muitas linhas, e uma esquecida criaria contradição.

(b) O contexto deixa de determinar o time, e a coluna time volta para a peça. Antes de mudar a tabela, questione o fato. Dois times em um contexto significam duas autoridades sobre o mesmo modelo. Talvez existam dois contextos, e a tabela esteja mostrando isso.
:::

::: exercicio Que relação é esta
Classifique como exata, próxima, mais ampla ou relacionada, do ponto de vista do domínio do setor em relação ao seu contexto: (a) o domínio cobre pagamentos de pessoas e de empresas, e seu contexto só trata de pessoas; (b) as definições coincidem, inclusive nas exceções; (c) o domínio trata de emitir cartões, e seu contexto, de contestar compras feitas com eles.
:::
::: solucao
(a) Mais ampla: tudo o que seu contexto faz está no domínio, que tem mais. (b) Exata. Registre a versão e quem comparou, porque é a única relação que se pode encadear. (c) Relacionada: há ligação, e nenhum contém o outro. Marcar (c) como "próxima" faria uma busca por emissão de cartões trazer o sistema errado.
:::

::: exercicio Determinar se encadeia
Prove que, se a lente $f$ determina $g$ e $g$ determina $h$, então $f$ determina $h$. Depois mostre com um exemplo que "$f$ não determina $g$ e $g$ não determina $h$" não permite concluir nada sobre $f$ e $h$.
:::
::: solucao
Sejam $p$ e $q$ com $f(p) = f(q)$. Como $f$ determina $g$, temos $g(p) = g(q)$. Como $g$ determina $h$, temos $h(p) = h(q)$. Logo $f$ determina $h$.

Para a segunda parte, tome quatro peças com $f = (1,1,2,2)$ e $g = (a,b,a,b)$. Então $f$ não determina $g$, e $g$ não determina $f$. Escolhendo $h = f$, a lente $g$ não determina $h$, e $f$ determina $h$. Escolhendo $h = (x,y,y,x)$, a lente $g$ não determina $h$, e $f$ também não. As duas hipóteses são as mesmas, com conclusões opostas.
:::

::: exercicio Quantas combinações existem (nível de qualificação)
Uma lente usa $a$ etiquetas e outra usa $b$, todas em uso. Seja $n$ o número de pares de etiquetas que aparecem juntos em alguma peça. (a) Prove que $\max(a, b) \le n \le ab$. (b) Prove que $n = a$ se e somente se a primeira lente determina a segunda. (c) Explique o que $n$ perto de $ab$ diz sobre a divisão dos sistemas.
:::
::: solucao
(a) Cada uma das $a$ etiquetas da primeira lente está em uso, logo aparece em ao menos um par, e pares com primeira etiqueta diferente são diferentes. Então $n \ge a$. Pelo mesmo motivo, $n \ge b$. E há no máximo $ab$ pares possíveis.

(b) Seja $n_i \ge 1$ o número de pares cuja primeira etiqueta é $i$. Então $n = \sum_{i=1}^{a} n_i$. Vale $n = a$ se e somente se todo $n_i = 1$, ou seja, se cada etiqueta da primeira lente aparece com uma só etiqueta da segunda. Essa é a definição de determinar.

(c) Quase toda combinação ocorre: quase todo contexto toca quase todo domínio. Isso pode indicar que os contextos foram divididos por outro critério, como tecnologia ou canal, ou que as etiquetas foram postas sem cuidado. O número não distingue os dois casos. Ele diz onde vale abrir uma conversa.
:::

## Um roteiro de pesquisa pequeno
**Pergunta.** Duas pessoas que etiquetam os mesmos sistemas, sem conversar, escolhem as mesmas etiquetas?

**Método.** Separe 20 peças. Peça a duas pessoas que conhecem os sistemas que anotem o contexto e o domínio do BIAN, com a relação (exata, próxima, mais ampla). Calcule a concordância descontando o acaso, com o coeficiente kappa. Depois junte as duas e registre o motivo de cada divergência.

**O que esperar.** Mais acordo em contexto do que em domínio, se os contextos forem usados no dia a dia. O contrário seria uma descoberta: a fronteira existe no papel e não na conversa.

**Ameaças.** Vinte peças dão uma estimativa grosseira. Duas pessoas do mesmo time compartilham os mesmos enganos. E quem etiquetou na primeira vez vai defender a etiqueta na segunda.

# lembrar
## O que ainda se discute
::: debate Um modelo central ou várias descrições
Uma tradição pede um repositório único, do qual todas as visões são tiradas. O grupo dos *ViewPoints* viu nisso um gargalo e preferiu descrições separadas, com regras entre elas [@easterbrook1994, p. 1]. O teorema desta aula dá um argumento para cada lado. Gerar desenhos de um inventário evita contradições. E nenhum inventário contém o que uma visão ainda não perguntou.

A posição que esta aula defende: um inventário **pequeno** e comum, com peça, contexto e as relações escritas, e liberdade no resto. Quanto mais campos obrigatórios, mais campos preenchidos sem pensar.
:::

::: debate Começar pelo setor ou pelo time
Quem começa pelo BIAN ganha uma lista pronta e o risco de desenhar um banco genérico. Quem começa pelos contextos ganha aderência ao que existe e o risco de inventar nomes que o mercado não reconhece. As duas ordens podem dar certo se a segunda lente puder *corrigir* a primeira. A combinação com o método TOGAF está em [aula:bianlimite].
:::

## Problemas em aberto
::: aberto Conferir significado
A revisão de Cicchetti e colegas aponta a falta de apoio à coerência de significado entre visões, e observa que a comunidade não parece tratar isso como prioridade [@cicchetti2019]. **Como investigar:** juntar etiquetas feitas por especialistas, com a justificativa, e medir quanto um classificador automático acerta usando as *definições*, e não os nomes. **Ameaça:** textos de definição do mesmo autor se parecem, e o acerto pode vir do estilo. **O que mudaria esta aula:** um método com acerto alto em mudanças de versão. O nosso teste com nomes acertou um em cinco.
:::

::: aberto O que o vocabulário do setor melhora
Falta medir o efeito da etiqueta. **Pergunta:** em trocas de fornecedor, projetos com domínios anotados gastam menos tempo para definir o escopo? **Método:** comparar projetos do mesmo banco, antes e depois da adoção. **Ameaça:** a adoção costuma vir junto com um time de arquitetura novo, e o efeito pode ser dele.
:::

::: aberto Desenhos que ninguém abre
No estudo de Jongeling, um terço das pessoas não olha os níveis altos [@jongeling2025, p. 10]. Isso é desperdício, ou os desenhos servem a outro público? **Como investigar:** registrar quem abre cada desenho e com que pergunta, durante três meses. **Ameaça:** saber que há registro muda o comportamento.
:::

## Três frases para levar
O setor dá nomes, o time dá fronteiras, o desenho mostra o que roda. A ligação entre eles é uma decisão escrita, com relação, versão e autoria. Todo desenho esquece algo, e por isso a fonte da verdade mora fora dele.
