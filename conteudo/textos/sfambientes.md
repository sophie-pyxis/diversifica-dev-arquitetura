# ideia
## Um ambiente de teste é uma afirmação sobre a produção
Quando a mudança passa no Partial Copy e alguém diz "está aprovada", há uma frase escondida: *o que aconteceu aqui vai acontecer lá*. Essa frase é uma previsão. Ela pode falhar, e o jeito de falhar depende do que ficou de fora da cópia.

::: definicao Ambiente de teste
É um sistema que imita a produção em algumas dimensões e não em outras. Um teste nele só sustenta conclusões sobre as dimensões imitadas.
:::

Quais dimensões? A tabela junta o que a ajuda e o guia dizem sobre cada tipo, lidos em 30/12/2026, com o que a aula acrescenta na última coluna.

| Ambiente | O que traz | O que nenhum teste ali mostra |
|---|---|---|
| Scratch org | nada, além do que você pôs; dura até 30 dias [@sfdx, p. 75] | o que existe na produção e ninguém escreveu |
| Developer e Developer Pro | configuração, sem registros; 200 MB e 1 GB de dados [@sfsandbox] | cadastro bagunçado |
| Partial Copy | configuração e amostra de até 10 mil registros por objeto, em 5 GB [@sfsandbox; @sfparcial] | volume, casos raros, ligações quebradas pela amostra |
| Full | tudo, com o espaço da produção [@sfsandbox] | a disputa com quem está atendendo e tudo o que mudou depois da cópia |

A última coluna nunca fica vazia, nem no Full. Por isso a pergunta útil não é "qual ambiente é parecido com a produção?". É "qual diferença faria este teste mentir?".

## Mais parecido não quer dizer melhor
A intuição diz que o ambiente mais fiel ensina mais. A medicina testou uma versão dessa ideia, porque bonecos de simulação muito realistas custam caro. Uma revisão de 2012 juntou 24 estudos que comparavam simuladores de alta e de baixa fidelidade no ensino de ausculta, de técnicas cirúrgicas e de reanimação. Os dois ajudavam, em relação a não treinar. Entre eles, a diferença média ficou de 1% a 2%, sem vantagem clara do caro em quase todos os estudos [@norman2012].

Aprender a operar não é o mesmo que achar defeito em software, e a transposição é da aula. O que ela ensina é a pergunta certa: fiel **em quê**? Para ouvir um sopro no coração, o que conta é o som, e não a pele do boneco. Para a data do reforço, o que conta é a idade do filhote, e não os outros 179.999 animais. Um Developer com cinco animais bem escolhidos é fiel na dimensão que importa para Caio. Um Full sem filhotes de três semanas não seria.

## Três versões da mesma verdade
A primeira passada disse que o repositório é a fonte da verdade. O guia usa essas palavras para os pacotes [@sfdx, p. 280]. Mas há três coisas para comparar, e confundi-las é a origem de quase toda surpresa de entrega.

- **A intenção**: o que está no repositório, com autora, data e motivo.
- **O que foi entregue**: a versão do pacote, um objeto que não muda depois de criado [@sfdx, p. 281].
- **O estado**: o que está na organização agora, incluindo o que alguém fez à mão.

Quando intenção e estado se afastam, o nome é **desvio**, ou *drift*. [aula:drift] trata dele em infraestrutura, com ferramentas que comparam sozinhas. Aqui o problema é o mesmo, com um agravante de gente: a plataforma foi feita para que pessoas mudem a configuração em telas, e elas têm bons motivos.

## O que fica com as vizinhas
Construir uma vez e levar o mesmo artefato é [aula:umafoto]. Testar a cada envio é [aula:ci]. Dado inventado, com método, é [aula:sintetico]. Quem pode ver o quê na cópia é [aula:sfacesso]. A ordem em que as automações rodam, que também muda de um ambiente para outro, é [aula:sfflow].

# imagine
## O que o ensaio ensina, e o que ele esconde
A sala vazia, o palco e o roteiro numerado acertam bastante. Faltam três coisas na comparação.

- **O público.** Nenhum ensaio tem mil pessoas tossindo. Na estreia, a produção estará atendendo clínicas enquanto a carga roda.
- **O ator que improvisou.** Se alguém mudou uma fala no palco, na quinta, e a direção não anotou, o roteiro continua com a antiga. Na sexta, ele volta a valer. Foi o telefone do Caio.
- **Quem está ensaiando ao mesmo tempo.** Só há um palco. Quando uma companhia manda desmontar o cenário para recomeçar, a outra pode ter deixado ali três semanas de trabalho. Essa é a cena da parte prática.

# preveja
## "A amostra é real, então mostra o que é real"
Lúcia achou 340 cadastros sem telefone entre 10 mil. Dá para levar esse número à produção: se a amostra é ao acaso, são cerca de 3,4%, ou uns 6 mil animais em 180 mil. Defeito comum aparece em amostra.

E o raro? Suponha que alguns animais da rede tenham duas famílias responsáveis, e que o aviso falhe com eles. Preveja: se há 10 casos entre os 180 mil, qual a chance de pelo menos um cair na amostra de 10 mil?

```python rodar
def chance_de_ver(casos, amostra, total):
    nenhum = 1.0
    for i in range(casos):
        nenhum *= (total - amostra - i) / (total - i)
    return 1 - nenhum


print("casos no total   chance de aparecer na amostra")
for casos in (1, 5, 10, 50, 100):
    c = chance_de_ver(casos, 10_000, 180_000)
    print(f"{casos:14} {100 * c:12.0f}%")

escondido = 0
while chance_de_ver(escondido + 1, 10_000, 180_000) < 0.95:
    escondido += 1
print("nada apareceu? ainda pode haver uns", escondido)
```

Menos da metade. Com um caso só, 6%. Com 100, é quase certo, e o 100% da tabela é arredondado. A última linha é a mais útil para a reunião: um teste limpo em 10 mil animais ainda é compatível com **uns 50 casos** escondidos na rede. James Hanley e Abby Lippman-Hand trataram em 1983, na medicina, dessa pergunta: se nada deu errado, está tudo certo? [@hanley1983]. A resposta é que zero em uma amostra é um limite, e não uma garantia.

A amostra serve para a dúvida "o que é comum?". Para "o que é raro e grave?", procure na produção por uma consulta, sem copiar nada, e leve os casos achados para o teste como dados inventados com a mesma forma.

## "Os registros copiados combinam entre si"
A ajuda da Salesforce conta como a amostra é feita: até 10 mil registros de cada objeto, ao acaso. Só relações do tipo mestre e detalhe, ou de busca **obrigatória**, são respeitadas. Nas de busca comum, o filho pode vir sem o pai [@sfparcial].

O programa imita o pior caso, em escala menor: 18 mil animais, 60 mil consultas, mil de cada um na cópia, sorteados sem olhar a ligação.

```python rodar
import random


def copiar(animais, consultas, teto):
    sorte = random.Random(2)
    dona = [sorte.randrange(animais) for _ in range(consultas)]
    levou_animais = set(sorte.sample(range(animais), teto))
    levou_consultas = sorte.sample(range(consultas), teto)
    com_animal = sum(dona[c] in levou_animais for c in levou_consultas)
    com_consulta = len({dona[c] for c in levou_consultas} & levou_animais)
    return com_animal, com_consulta


a, b = copiar(18_000, 60_000, 1_000)
print("consultas copiadas: 1000, com o animal junto:", a)
print("animais copiados: 1000, com alguma consulta:", b)
```

Quase todas as consultas copiadas apontam para um animal que não veio. Um relatório de "animais sem consulta há um ano" acusaria mais de 90% da rede, e o programa estaria certo. O defeito é da amostra. Antes de abrir um chamado por causa de um resultado estranho no Partial Copy, conte as ligações que faltam. Antes de criar o modelo da cópia, veja no seu cadastro quais relações são obrigatórias.

## "Copiar menos dado é sempre perder teste"
Muita gente defende o Full por medo de perder defeitos. Vale olhar o que se ganha. A dúvida de Caio, reforço em 21 dias, foi resolvida com cinco animais inventados, porque ele **escolheu** o caso. Dado real cobre o que ninguém imaginou. Dado escolhido cobre o que alguém pensou e que talvez não exista na cópia. São duas perguntas, e uma equipe que só tem dado real testa bem o passado.

# rodar
## A máscara que protege e a máscara que esconde o defeito
A decisão da primeira passada mandou trocar nomes e telefones no Partial Copy. O jeito de trocar decide o que o teste consegue achar.

Em 2010, uma equipe de pesquisa testou programas que dependem de banco de dados com dados protegidos por uma técnica popular, a k-anonimidade. Com $k = 7$, a cobertura dos testes caiu de mais de 70% para menos de 30% [@grechanik2010]. O artigo propõe proteger de forma seletiva, olhando o que o programa usa.

Em 2024, um grupo da Universidade de Milão-Bicocca fez uma pergunta parecida com 19 defeitos em 17 aplicativos de celular: dá para reproduzir a falha depois de anonimizar o dado que a causou? Apagar o texto inteiro deixou reproduzir entre 11% e 19%, conforme a configuração. Guardar um único sinal, a presença de caractere especial, melhorou bastante [@masserini2024, p. 6-8]. Um dos defeitos só acontecia com datas de 29 de fevereiro [@masserini2024, p. 8].

Os dois estudos apontam na mesma direção e medem coisas diferentes: cobertura em um, reprodução de uma falha conhecida no outro. Nenhum tratou de CRM. O que levar para a Patas do Vale é o princípio: **descubra que forma do dado causa o defeito e preserve a forma**.

O exemplo compara duas trocas em quatro cadastros inventados.

```sql rodar
CREATE TABLE pessoa (id INTEGER, nome VARCHAR, telefone VARCHAR);
INSERT INTO pessoa VALUES (1, 'Ana Prado', '11 5550-0101'),
  (2, 'Beto', NULL), (3, 'Cida Reis', '5550-0103'),
  (4, 'Ana Prado', '11 5550-0101');
CREATE TABLE historico (pessoa INTEGER, campo VARCHAR,
  antes VARCHAR);
INSERT INTO historico VALUES (1, 'telefone', '11 5550-0188'),
  (3, 'nome', 'Cida Prado');

CREATE TABLE segura AS SELECT id, 'Pessoa ' || id AS nome,
  '00 0000-' || lpad(id::VARCHAR, 4, '0') AS telefone FROM pessoa;
CREATE TABLE util AS SELECT id,
  'Pessoa ' || dense_rank() OVER (ORDER BY nome) AS nome,
  regexp_replace(telefone, '[0-9]', '0', 'g') AS telefone
  FROM pessoa;

SELECT * FROM (
  SELECT '1 original' AS copia,
    count(*) - count(telefone) AS vazios,
    count(*) FILTER (WHERE length(telefone) < 12) AS curtos,
    count(*) - count(DISTINCT nome) AS repetidos FROM pessoa
  UNION ALL SELECT '2 troca tudo', count(*) - count(telefone),
    count(*) FILTER (WHERE length(telefone) < 12),
    count(*) - count(DISTINCT nome) FROM segura
  UNION ALL SELECT '3 guarda a forma', count(*) - count(telefone),
    count(*) FILTER (WHERE length(telefone) < 12),
    count(*) - count(DISTINCT nome) FROM util
) ORDER BY copia;

SELECT campo, antes AS ainda_no_historico
FROM historico ORDER BY campo;
```

A troca completa deixou o cadastro arrumado: todo mundo com telefone, todos com o mesmo tamanho, nenhum nome repetido. O defeito de Lúcia sumiu junto. A segunda troca manteve o vazio, o telefone sem código de área e as duas "Ana Prado", sem mostrar quem são. Rode uma contagem assim antes e depois da máscara. Se os três números mudam, a máscara está testando por você.

```svg alt="Três versões dos mesmos três cadastros: na original há um telefone vazio e um nome repetido; na troca total os dois somem; na que guarda a forma, os dois permanecem com nomes trocados" legenda="Procure o amarelo: nome repetido e telefone vazio. Na coluna do meio não há nenhum, e o teste perde o que veio procurar."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="70" y="26" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">original</text><rect x="8" y="42" width="124" height="54" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="70" y="64" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Ana Prado</text><text x="70" y="85" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">5550-0101</text><rect x="8" y="104" width="124" height="54" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="70" y="126" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Beto</text><rect x="26" y="133" width="88" height="18" rx="3" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><rect x="8" y="166" width="124" height="54" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="70" y="188" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Ana Prado</text><text x="70" y="209" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">5550-0101</text><text x="200" y="26" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">troca tudo</text><rect x="138" y="42" width="124" height="54" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="64" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Pessoa 1</text><text x="200" y="85" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">0000-0001</text><rect x="138" y="104" width="124" height="54" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="126" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Pessoa 2</text><text x="200" y="147" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">0000-0002</text><rect x="138" y="166" width="124" height="54" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="188" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Pessoa 3</text><text x="200" y="209" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">0000-0003</text><text x="330" y="26" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">guarda a forma</text><rect x="268" y="42" width="124" height="54" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="330" y="64" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Pessoa 1</text><text x="330" y="85" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">0000-0000</text><rect x="268" y="104" width="124" height="54" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="330" y="126" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Pessoa 2</text><rect x="286" y="133" width="88" height="18" rx="3" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><rect x="268" y="166" width="124" height="54" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="330" y="188" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Pessoa 1</text><text x="330" y="209" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">0000-0000</text><text x="70" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">vazio e repetido</text><text x="200" y="250" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">defeito sumiu</text><text x="330" y="250" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">defeito ficou</text></svg>
```

Há um limite que não se resolve com capricho. Preservar a forma preserva informação. Um cadastro com quatro animais raros e um endereço de cidade pequena pode apontar uma família, com o nome trocado e tudo. Quem decide se o resultado ainda é dado pessoal é quem cuida de proteção de dados, com a ajuda de [aula:lgpd].

## O que a lei pergunta antes da máscara
A lei brasileira de proteção de dados não tem um artigo sobre ambiente de teste. Tem um princípio que chega antes dele. **Necessidade** é limitar o tratamento ao mínimo para a finalidade, com dados pertinentes, proporcionais e não excessivos [@lgpd2018, art. 6, III]. A lei também pede medidas de segurança desde a concepção do produto [@lgpd2018, art. 46, § 2º].

Leve o princípio para a reunião de segunda-feira. A finalidade é testar um aviso de vacina. A dúvida de Caio se responde com zero pessoas. A de Lúcia, com uma amostra em que conta a forma, e o nome não faz falta. A de Téo pede volume, e volume se obtém com registros inventados aos milhares. Nenhuma das três pede o nome de 95 mil pessoas. Isso muda o tom da conversa: a máscara deixa de ser o conserto de uma cópia exagerada, e a primeira pergunta passa a ser por que copiar.

Se a cópia real for mesmo necessária, escreva a razão, quem entra, até quando ela existe e quem a apaga. São quatro linhas. A avaliação jurídica é de quem responde por dados na empresa.

## A ordem importa, e o histórico lembra
A última linha do exemplo mostra o que muita rotina esquece. O nome foi trocado na tabela de pessoas, e o nome antigo continua no **histórico** de mudanças do campo. Na Salesforce, quem refaz um Full escolhe se leva o histórico: até 30 dias, em organizações na infraestrutura Hyperforce [@sfrefazer]. Comentários, anexos e registros de integração são outros lugares em que o original se esconde.

Uma ordem que funciona depois de cada cópia nova:

1. **Abra para poucas pessoas.** Para Partial Copy e Full, dá para indicar um grupo em vez de todos os usuários ativos [@sfrefazer]. Entra só quem vai mascarar.
2. **Desligue o que sai.** Avisos, integrações e tarefas agendadas. A cópia veio com a configuração da produção, e um aviso de vacina para famílias reais, saído de um ambiente de teste, é um incidente.
3. **Troque os dados, histórico incluído.** Há um gancho para rodar um programa depois de cada criação ou renovação, o `SandboxPostCopy` [@sfrefazer].
4. **Só então ligue captura e cópias para outros sistemas.** Ligadas antes, elas levariam os valores originais para mais um lugar.
5. **Procure o original.** Escolha cinco pessoas reais com autorização, ou plante cinco fictícias na produção, e busque os nomes em todos os objetos da cópia. O esperado é zero.
6. **Abra para o time.**

O passo 4 é prática da autora, e não resultado de estudo. A razão é de lógica: um registro de mudanças guarda o valor anterior, então mascarar depois de ligar a captura **publica** o que se queria esconder.

# linhas
## Linhas 2 a 4: o que "refazer" apaga
Refazer um sandbox atualiza a configuração a partir da origem. Se ele usa um modelo de cópia, refaz também os dados. O código da organização **muda** a cada vez, e o ambiente pode ir parar em outra instância [@sfrefazer]. Três consequências para a agenda:

- **O que foi feito lá e não está no repositório acaba.** A palavra "atualizar" engana quem não administra. Chame de "apagar e copiar de novo" nas mensagens ao time.
- **Quem se liga ao ambiente precisa ser reconfigurado.** Integrações que guardam o código da organização falham.
- **O prazo conta do pedido**, e não do dia em que a cópia ficou pronta [@sfrefazer]. E uma cópia nova que ninguém ativa em 30 dias é apagada [@sfrefazer].

Cinco dias parecem pouco. Ponha no calendário da campanha, que tem 15: dá para refazer no dia 0, no 5 e no 10. Com meio dia de máscara a cada vez, a terceira cópia deixa quatro dias e meio de teste. Cada pedido de "só mais uma cópia" gasta um terço da campanha.

## Linha 7: medir duas vezes antes de multiplicar
Téo mediu 10 mil animais em 4 minutos e multiplicou por 18. A conta supõe que dobrar o trabalho dobra o tempo. Dá para testar a suposição na própria amostra, com mais duas medidas. Os tempos são inventados.

```python rodar
import math

medidas = [(2_500, 0.9), (5_000, 1.9), (10_000, 4.0)]
(n1, t1), (n2, t2) = medidas[-2:]
expoente = math.log(t2 / t1) / math.log(n2 / n1)
total = 180_000
print("na mesma proporção:", round(t2 * total / n2), "min")
print("expoente medido:", round(expoente, 2))
previsto = t2 * (total / n2) ** expoente
print("com o expoente:", round(previsto), "min")
```

Dobrar de 5 para 10 mil levou um pouco mais que o dobro. Um expoente de 1,07 parece nada, e em 18 vezes o tamanho ele acrescenta 17 minutos. A carga de domingo levou 81, entre as duas contas. A segunda não é "a certa": extrapolar 18 vezes a partir de três pontos é frágil, e na produção há outras pessoas usando o sistema. O que se ganha é uma **faixa**, de 72 a 89, em vez de um número. Com uma janela de 120, a decisão é a mesma nas duas pontas. Se a janela fosse de 80, a faixa diria para comprar tempo de Full.

## Linha 1: a peça que ninguém sabe que mudou
As três peças do aviso viajaram juntas porque alguém escreveu a lista. Quem ajuda a escrever? Nos sandboxes Developer e Developer Pro, e nas scratch orgs, existe **rastreio de origem**, que aponta quais peças mudaram. Ele não existe em Partial Copy, em Full nem na produção [@sfdx, p. 223].

Releia a frase com a cena de Caio na cabeça. Nos lugares em que se conserta com pressa, a plataforma não anota a diferença para você. O que resta é baixar os metadados da organização e comparar com o repositório. O guia da versão 68.0 menciona uma habilidade para agentes de código que compara duas organizações e gera um relatório de desvio [@sfdx, p. 77]. Não a testamos. O que importa é que a comparação rode com hora marcada, e não quando alguém lembra.

## Um ambiente, várias mudanças: quando juntar ajuda
Com um Partial Copy só, as equipes entram juntas. Se o conjunto falha, ninguém sabe de quem é a culpa, e é preciso testar uma por uma. Vale a pena juntar? Depende de quanto defeito chega ali.

Suponha que cada mudança tem defeito com chance $q$, sem depender das outras. Com $k$ juntas, o conjunto passa com chance $(1-q)^k$. Se falha, são mais $k$ testes, um para cada mudança. O número esperado de testes **por mudança** é

$$ \frac{1}{k} + 1 - (1-q)^k $$

para $k \ge 2$, e 1 para uma mudança sozinha.

```python rodar
def testes_por_mudanca(juntas, defeito):
    limpo = (1 - defeito) ** juntas
    if juntas == 1:
        return 1
    return 1 / juntas + (1 - limpo)


print("juntas   sai limpo   testes por mudança")
for defeito in (0.1, 0.3):
    print(f"defeito em {defeito:.0%} das mudanças")
    for juntas in (1, 2, 4, 8):
        limpo = (1 - defeito) ** juntas
        t = testes_por_mudanca(juntas, defeito)
        print(f"{juntas:6} {limpo:10.0%} {t:14.2f}")
```

Com 10% de defeito, juntar quatro corta os testes quase pela metade. Com 30%, juntar não economiza nada, e o conjunto de oito sai limpo em 6% das vezes. A discussão "cada equipe na sua vez ou todo mundo junto?" tem, então, uma variável escondida: a qualidade do que chega. Testar antes, no Developer de cada um, é o que torna possível dividir o palco. O modelo ignora defeito que só existe na **combinação** de duas mudanças, que é o motivo mais forte para juntá-las ao menos uma vez antes da produção.

## Três lados, e não dois
Comparar produção e versão nova mostra diferenças, mas não diz **quem** mudou. Falta o terceiro lado: a última versão instalada.

::: teorema Quando instalar não apaga trabalho de ninguém
Para uma peça, seja $b$ o valor na última versão instalada, $n$ o da versão nova e $p$ o da produção. Instalar $n$ não desfaz uma mudança feita à mão se, e somente se, $p = b$ ou $p = n$.
:::

::: demonstracao
Houve mudança à mão quando $p \ne b$. Instalar grava $n$. A mudança se perde quando existia, $p \ne b$, e o valor gravado é outro, $n \ne p$. Negando as duas condições juntas: nada se perde quando $p = b$ ou $p = n$.
:::

```python rodar
base = {"telefone": "3300", "prazo": "365", "texto": "Olá"}
novo = {"telefone": "3300", "prazo": "21", "texto": "Oi", "canal": "SMS"}
producao = {"telefone": "3377", "prazo": "365", "texto": "Bom dia"}


def comparar(base, novo, producao):
    for peca in sorted({*base, *novo, *producao}):
        b, n = base.get(peca), novo.get(peca)
        p = producao.get(peca)
        if p == b or p == n:
            situacao = "pode instalar"
        elif n == b:
            situacao = f"apagaria {p}, feito à mão"
        else:
            situacao = f"briga: {p} na produção, {n} na versão"
        print(f"{peca:9} {situacao}")


comparar(base, novo, producao)
```

O telefone seria apagado, e a versão nova nem mexe nele: ela só repete o valor antigo. É o caso traiçoeiro, porque quem lê a lista de mudanças da 1.5 não vê o telefone. No texto há uma briga de verdade, e só uma pessoa decide. O teste de "produção igual à versão" acusaria quatro diferenças. Com três lados, duas são inofensivas.

```svg alt="Quatro peças comparadas em três colunas: última versão, nova e produção. Prazo e canal instalam; telefone teria o conserto apagado; texto pede uma decisão" legenda="Compare a primeira coluna com a terceira. Iguais: ninguém mexeu, pode instalar. Diferentes: alguém mexeu à mão, e a segunda coluna diz se o trabalho dela se perde."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="150" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">última</text><text x="234" y="26" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">nova</text><text x="328" y="26" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">produção</text><rect x="8" y="40" width="384" height="58" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="18" y="64" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">prazo</text><text x="150" y="64" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">365</text><text x="234" y="64" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">21</text><text x="328" y="64" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">365</text><text x="382" y="87" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">instala</text><rect x="8" y="106" width="384" height="58" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="18" y="130" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">canal</text><text x="150" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">não há</text><text x="234" y="130" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">SMS</text><text x="328" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">não há</text><text x="382" y="153" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">instala</text><rect x="8" y="172" width="384" height="58" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="18" y="196" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">telefone</text><text x="150" y="196" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">3300</text><text x="234" y="196" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">3300</text><text x="328" y="196" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">3377</text><text x="382" y="219" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">apagaria o conserto</text><rect x="8" y="238" width="384" height="58" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="18" y="262" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">texto</text><text x="150" y="262" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Olá</text><text x="234" y="262" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Oi</text><text x="328" y="262" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Bom dia</text><text x="382" y="285" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">alguém decide</text></svg>
```

# quebre
## Voltar atrás não é instalar a versão anterior
A resposta de entrevista da primeira passada já avisava. O guia é explícito: dá para instalar uma versão mais baixa de um pacote por cima de uma mais alta, mas isso **não é** reversão, e reversão não existe [@sfdx, p. 328]. O programa imita as regras de atualização do guia: peça com o mesmo nome é sobrescrita; peça removida sai; campo com dados de usuário fica, marcado como obsoleto [@sfdx, p. 327].

```python rodar
def instalar(org, antiga, nova, com_dado=()):
    depois = dict(org)
    for peca in antiga:
        if peca not in nova:
            if peca in com_dado:
                depois[peca] = "obsoleto, com dados"
            else:
                depois.pop(peca, None)
    depois.update(nova)
    return depois


v14 = {"flow": "aviso 1", "telefone": "3300"}
v15 = {"flow": "aviso 2", "telefone": "3300", "campo canal": "ativo"}
producao = dict(v14, telefone="3377")
print("antes da 1.5:  ", producao)
com_15 = instalar(producao, v14, v15)
print("com a 1.5:     ", com_15)
de_novo = instalar(com_15, v15, v14, {"campo canal"})
print("1.4 por cima:  ", de_novo)
```

Três coisas ficaram diferentes do começo. O telefone certo não voltou, porque não pertencia a versão nenhuma. O campo novo continua lá, com dados dentro. E o que o Flow já enviou não volta de jeito nenhum.

Planeje a saída antes da entrada, então:

- **separe ligar de instalar.** A peça chega desligada, e um registro de configuração a ativa. Desligar leva um minuto;
- **mude a estrutura em dois tempos**, como em [aula:expandir]: primeiro acrescenta, depois de provado remove;
- **escreva o que será feito com o que já saiu.** Quem liga para as famílias que receberam o aviso errado?

A instalação em si é mais segura do que a reversão. Na produção, a plataforma exige que uma falha em qualquer peça desfaça a operação inteira [@sfmeta, p. 47]. E uma validação feita contra a produção, com os testes aprovados, vale por 10 dias para uma entrega rápida, sem rodar os testes de novo [@sfmeta, p. 52]. Use com cuidado: em 10 dias, alguém pode ter mudado algo à mão.

## Quarenta e cinco minutos com a versão certa em sete lugares
O caso público mais citado sobre entrega incompleta é de uma corretora americana, em 2012, contado pelo regulador. O programa novo devia ir para oito servidores. Um ficou sem. Não havia segunda pessoa revisando, nem procedimento escrito que pedisse isso [@sec2013, p. 6]. No dia da estreia, o oitavo servidor usou um código antigo e enviou milhões de ordens em cerca de 45 minutos. A perda passou de 460 milhões de dólares [@sec2013, p. 2, 6].

O detalhe que interessa aqui é outro. Tentando parar o problema, a equipe **desinstalou** a versão nova dos sete servidores em que ela estava certa. Isso piorou tudo, porque os sete voltaram a ter o código defeituoso [@sec2013, p. 8]. Voltar atrás, com pressa e sem ensaio, espalhou a falha. [aula:reversivel] usa o mesmo caso para discutir decisões; aqui, ele responde a uma pergunta de rotina: já ensaiamos a volta, no Partial Copy, com alguém cronometrando?

Uma organização da Salesforce é uma só, e não oito servidores. A peça esquecida tem outro nome: a permissão que ficou fora da 1.3. Um estudo de 546 erros reais de configuração, em um produto comercial de armazenamento e quatro programas abertos, ajuda a saber onde olhar. Entre os erros de parâmetro, de 12,2% a 29,7% eram **incoerência entre valores**, cada um aceitável sozinho. E de 21,7% a 57,3% dos casos envolviam configuração de fora do sistema examinado [@yin2011]. Conferir peça por peça não acha nenhum dos dois tipos. O teste precisa passar pelo caminho inteiro, como a recepção passaria.

## Proibir a mão não acaba com a mão
A reação natural ao telefone do Caio é tirar de todo mundo o direito de mexer na produção. Antes disso, olhe por que se mexe. Aaron Weiss, Arjun Guha e Yuriy Brun descrevem o dilema em servidores: a linguagem de configuração dá controle, e o terminal é o jeito mais direto de descobrir e consertar o defeito. Usar os dois causa desvio. Usar só o primeiro faz abrir mão da ferramenta que resolve [@weiss2017, p. 1].

A proposta deles inverte a regra. A pessoa conserta à mão, e um programa **deduz** a correção que falta no texto da configuração. Em 42 cenários, a primeira sugestão era a certa em 76% das vezes [@weiss2017, p. 8-9]. Quem julgou a sugestão foi um dos autores, sobre defeitos que eles mesmos introduziram [@weiss2017, p. 9]. Não conhecemos algo equivalente para a Salesforce. O princípio serve sem ferramenta: **o conserto de emergência termina quando entra no repositório**, e quem o fez às 18h de sexta não deveria ser a única pessoa responsável por lembrar.

::: debate Uma comissão deveria aprovar cada mudança?
Muitas empresas respondem a um incidente com uma reunião de aprovação. O programa DORA, que pesquisa entrega de software por questionário, relata que aprovação externa e formal se associa a desempenho pior, e que **não achou** evidência de que ela reduza a taxa de falhas [@dora2026]. Sugere revisão por colegas durante o trabalho, com testes automáticos. São associações em respostas de quem se ofereceu, e o programa é de uma empresa que vende nuvem. Do outro lado, separar quem faz de quem aprova pode ser exigência de norma ou contrato, e a própria página mostra como cumpri-la com revisão registrada. Na Patas do Vale, com quatro pessoas, a pergunta prática é outra: quem, além de Caio, sabe olhar um Flow e dizer que está errado?
:::

## Passou nos testes, e daí?
A primeira passada trouxe o mínimo de 75% de cobertura e um estudo sobre cobertura. Falta o lado social. Uma equipe acompanhou por dentro uma empresa pequena de software e perguntou por que os testes de integração não seguiam o manual. A conclusão está no título: há "boas" razões organizacionais para testes "ruins". O rigor era decidido pela relação com clientes, pela data e pelo esforço disponível [@martin2007, p. 1]. O teste também servia de **demonstração** para vender [@martin2007, p. 3].

É uma empresa só, e observar não prova causa. Mas a ideia acende uma luz: um ambiente pode ter dois usos, testar e mostrar, e os dois pedem coisas opostas. Quem testa quer quebrar. Quem mostra precisa que nada quebre até sexta.

# agora
## "Alguém contra?"
Quarta-feira, 17h40. Caio escreve no grupo do projeto:

*"Pessoal, amanhã às 8h refaço o Partial para a última rodada da vacina. Alguém contra?"*

Lúcia manda um joinha. Téo manda outro. Marina está em consulta. Ninguém escreve mais nada.

Às 22h10, Marina recebe uma mensagem particular de Ravi, consultor que há três semanas constrói o agendamento de banho e tosa:

*"Marina, desculpa a hora. Tem três semanas minhas dentro do Partial. Não está no repositório. Eu ia pôr na sexta. Dá para segurar o Caio sem falar que fui eu?"*

**Pare aqui.** São dez horas até o botão. Você é Marina. Antes de responder, responda para si: o que Ravi está pedindo de fato? O que Caio precisa? E por que uma pergunta aberta no grupo não funcionou?

### O que está preso naquele ambiente
Faça as contas que os dois estão fazendo, cada um sozinho.

**Caio** tem a campanha em nove dias. Quer testar com cadastros recentes, porque a cópia atual tem dois meses. Se não refizer amanhã, perde dias que não voltam.

**Ravi** calcula quatro dias para refazer de memória, ou dois para extrair o que está lá. Extrair é chato: no Partial Copy não há rastreio de origem, então ninguém tem a lista do que ele mudou. É preciso baixar tudo e comparar com o repositório.

**O contrato** de Ravi diz: entrega semanal no repositório. Nos três relatórios de sexta, ele escreveu "no prazo".

Agora a parte que não está em mensagem nenhuma. Helena, que dirige a rede, assiste a uma demonstração toda sexta às 11h. Na primeira semana, Ravi montou a tela em um Developer, e ela pediu para ver "com os bichos de verdade". Foi o próprio Caio quem disse: "faz direto no Partial, é mais rápido". Desde então, o ambiente de aprovação virou palco. Ravi escondeu um atraso. Também seguiu um atalho que lhe ofereceram.

### A resposta das 22h25
Marina não promete segredo e não expõe ninguém no grupo:

*"Obrigada por avisar hoje, e não amanhã às 9h. Vou pedir ao Caio para segurar. Não vou inventar outro motivo, porque ele vai planejar em cima do que eu disser. Prefiro que você conte a ele, e eu entro na ligação às 7h30 se quiser. O que eu te garanto é que a conversa vai ser sobre salvar o trabalho e a data."*

Às 7h30, Caio ouve e fica bravo. Tem razão: ele perguntou. Ravi diz que viu a mensagem e não teve coragem de responder em público. Marina faz uma pergunta que muda o rumo: "Caio, quando você perguntou se alguém era contra, o que alguém teria de confessar para dizer que sim?".

### Três caminhos, e o que cada um custa
**Refazer às 8h, como avisado.** Caio não perde nada. A rede paga quatro dias de Ravi para refazer, e todo mundo aprende que quem avisa em cima da hora perde. Se o trabalho fosse de um dia, seria uma resposta justa.

**Adiar para depois da campanha.** Ravi extrai com calma. A vacina é aprovada com cadastros de dois meses atrás, e o defeito que só existe em ficha nova aparece com as famílias esperando.

**Adiar dois dias, com os dois extraindo juntos.** Caio conhece a produção e diz rápido o que não é de Ravi. A janela de teste da vacina cai de seis para quatro dias. É preciso escolher o que não será testado, e Lúcia escolhe: fica fora o relatório por clínica, que pode esperar.

Foram pelo terceiro. O preço real apareceu depois. Caio trabalhou dois dias no projeto de outra pessoa, e o relatório por clínica saiu com um erro de soma em maio. Ravi contou a Helena que os relatórios de sexta estavam errados. Ela perguntou se podia confiar no próximo. A pergunta doeu, e era justa.

### A regra nova, escrita pelos dois
1. Nada **mora** no Partial Copy. Quem precisa de um lugar para construir tem um Developer.
2. A data da próxima cópia fica no calendário, com cinco dias de antecedência.
3. O aviso muda de forma. Em vez de "alguém contra?", vai: *"No dia 14 apago o Partial. Até o dia 12, cada pessoa escreve aqui: nada meu, ou preciso de N dias."* Silêncio não vale como sim.
4. A demonstração de sexta usa a última versão do pacote, mesmo que tenha menos coisa.

A quarta regra custou uma sexta-feira sem novidade para mostrar. Foi a mais difícil de defender com Helena.

### O que a pesquisa ajuda a ver
Amy Edmondson definiu **segurança psicológica** como a crença, partilhada em um time, de que ali se pode correr risco nas relações: pedir ajuda, admitir erro, perguntar. Em 51 times de uma fábrica, ela apareceu associada ao comportamento de aprender [@edmondson1999, p. 350]. O artigo explica por que "alguém contra?" recebe joinhas: pedir ajuda ou admitir um erro pode fazer a pessoa parecer incompetente diante de quem decide sobre ela [@edmondson1999, p. 351]. Ravi é consultor, e o contrato dele se renova em julho.

O cuidado: são times de **uma** empresa industrial, medidos em um momento, e o estudo não trata de contratados de fora. Ele também não diz que segurança é ausência de cobrança. Ravi devia ter posto o trabalho no repositório.

**Um degrau acima.** Helena leria esta cena procurando o que ela mesma montou. Pediu para ver, toda sexta, "com os bichos de verdade". Era um pedido razoável, e ele decidiu, sem que ninguém percebesse, onde o trabalho seria construído. Mediu Ravi por aquilo que aparecia na tela, e recebeu tela. Quem dirige raramente escolhe ambiente de teste. Escolhe o que elogia às 11h de sexta. Se a primeira pergunta da demonstração fosse "qual versão é esta?", a segunda semana de Ravi já estaria no repositório.

::: exercicio O aviso que obriga uma resposta honesta
Escreva a mensagem de Caio, em até seis frases, para a próxima renovação. Quem lê inclui uma consultora nova, que não conhece ninguém.
:::

::: solucao
*Na terça, dia 14, às 8h, vou apagar o Partial Copy e copiar a produção de novo: o que estiver só nele acaba. Até domingo, dia 12, cada pessoa responde aqui com uma das duas frases: "nada meu lá" ou "preciso de N dias para tirar". Se for a segunda, eu ajudo a extrair; no mês passado levou dois dias. Se alguém não responder, eu telefono antes de apagar. Depois da cópia, o ambiente fica fechado por meio dia para trocar os dados pessoais. Quem não quiser escrever no grupo pode falar comigo direto.*

Um ponto por item, até cinco: diz que o conteúdo **some**, sem o verbo "atualizar"; dá data e prazo de resposta; pede resposta de todo mundo, para que ninguém se denuncie ao falar; trata "preciso de dias" como normal, com ajuda; diz o que acontece com o silêncio. Perde um ponto quem conta a história de Ravi como exemplo, mesmo sem o nome.
:::

## Exercícios
::: exercicio 1. O que o teste não disse
Complete: "passou em X, portanto Y; não sei Z". (a) O Flow acertou cinco casos em um Developer. (b) A carga de 10 mil terminou no Partial Copy. (c) O pacote instalou em uma scratch org.
:::

::: solucao
(a) A regra vale para os casos que alguém pensou; não sei que formas de cadastro existem. (b) O programa aguenta dados reais nessa escala; não sei o tempo com 180 mil nem com clínicas usando. (c) O pacote traz tudo de que precisa para existir em um lugar vazio; não sei se ele briga com o que já existe na produção. O item (c) pega o oposto do que os outros pegam, e por isso vale ter os três.
:::

::: exercicio 2. Quantos para ver um
A rede quer 95% de chance de que um defeito presente em 1 a cada 1.000 animais apareça na amostra. De que tamanho ela precisa ser? E se for 1 a cada 60 mil?
:::

::: solucao
A chance de não ver nenhum em $n$ sorteios é cerca de $(1 - f)^n$. Queremos $(1 - f)^n \le 0{,}05$, ou $n \ge \ln 0{,}05 / \ln(1 - f)$. Para $f = 0{,}001$, $n \approx 2.995$: o Partial Copy, com 10 mil, resolve com folga. Para 1 em 60 mil, são três animais na rede inteira, e a conta aproximada pediria quase 180 mil, isto é, a rede toda. O cálculo exato, sem reposição, dá cerca de 114 mil. Nos dois jeitos a conclusão é a mesma: não procure raridade por amostra. Faça uma consulta na produção.
:::

::: exercicio 3. Três lados na mão
Última versão instalada: `limite = 10`, `fila = A`, `tela = azul`. Versão nova: `limite = 10`, `fila = B`, `tela = verde`. Produção: `limite = 15`, `fila = A`, `tela = verde`. O que acontece com cada peça ao instalar?
:::

::: solucao
`limite`: alguém mudou à mão, e a versão nova apagaria. Descubra quem e por quê; se o 15 está certo, leve-o ao repositório antes. `fila`: ninguém mexeu na produção; instala. `tela`: foi mudada à mão para o mesmo valor da nova; instala sem perda, e vale perguntar como isso aconteceu, porque alguém recebeu a mudança antes da aprovação.
:::

::: exercicio 4. A máscara errada
Uma equipe trocou todos os CPFs da cópia por números sorteados de 11 dígitos. Cite dois defeitos que o teste deixou de achar e um que ele inventou.
:::

::: solucao
Deixou de achar: dois cadastros com o mesmo CPF, porque o sorteio os separou, e CPFs vazios ou com menos dígitos, que viraram completos. Inventou: o CPF tem dígitos verificadores, e números ao acaso quase nunca passam na validação, então telas que funcionam passam a recusar gravações. Conserto: a mesma entrada gera sempre a mesma saída, vazio continua vazio, e a saída respeita a validação. Guarde a chave da troca fora do ambiente, ou não a guarde.
:::

::: exercicio 5. O preço do Full
Um Full custa 48 mil por ano. A equipe calcula que, sem ele, há 5% de chance por ano de uma carga passar da janela, com prejuízo de 200 mil. Comprar? Que outra conta muda a resposta?
:::

::: solucao
Perda esperada sem o Full: $0{,}05 \times 200 = 10$ mil por ano. Mesmo que ele eliminasse o risco, custaria quase cinco vezes mais. A igualdade seria com 24% de chance. Três coisas mudam a conta. Rodar em lotes com hora de parar reduz o **prejuízo**, e quase de graça. O Full serve a outras dúvidas, como o relatório de sete anos. E ele acrescenta um risco que não entrou: mais uma cópia dos dados de 95 mil pessoas. Os números são inventados; o que vale é escrever as parcelas, para que alguém possa discordar de uma.
:::

## Questão de qualificação
::: exercicio 6. Quatro equipes e uma data que não se move
Uma rede fictícia de óticas junta duas empresas em 1º de agosto, por contrato. Faltam 60 dias. Quatro equipes mexem na mesma Salesforce: receitas, estoque, cobrança e uma consultoria que migra 900 mil clientes. A edição é Enterprise: 25 Developer, um Partial Copy, nenhum Full. As receitas médicas são dados de saúde. A migração foi testada com 20 mil registros. A equipe de cobrança corrige a produção à mão quase todo dia, com motivo. A diretoria quer uma aprovação semanal com todos na sala.

Escreva o plano de ambientes e de entrega em uma página. Diga o que compra, o que proíbe, quem paga o custo e o que faria adiar.
:::

::: solucao
Duas linhas são defensáveis.

**Comprar um Full.** 20 mil para 900 mil é multiplicar por 45, e a data não perdoa. O Full serve a dois ensaios completos, com 29 dias entre um pedido e outro: pedidos por volta do dia 5 e do dia 34. Custa dinheiro, máscara de dados de saúde e disciplina de quem entra.

**Não comprar e migrar em ondas.** Clientes inativos primeiro, na própria produção e semanas antes; ativos por loja. Cada onda mede a seguinte. Custa conviver com dois cadastros por um tempo e explicar isso ao balcão.

Nos dois casos: um Developer por equipe; o Partial Copy só para aprovar, com calendário; comparação de três lados antes de cada entrega; os consertos da cobrança voltam ao repositório no mesmo dia, com alguém escalado para isso.

Critério, de 0 a 10. **Dois** por mostrar que os 20 mil não sustentam a previsão, com uma faixa. **Dois** por fazer caber os prazos de refazer no calendário. **Dois** por tratar o dado de saúde antes da cópia, e por dizer que a licitude é decisão de quem cuida de proteção de dados. **Um** por não proibir a mão da cobrança sem oferecer caminho rápido. **Um** por responder à diretoria com algo melhor do que recusar a reunião: o que ela decide lá, e o que as equipes aprovam entre si. **Um** pela saída: o que se faz às 3h da manhã de 1º de agosto se a carga parar no meio. **Um** por um critério de adiamento com número e nome de quem decide. Perde dois quem afirma que voltar atrás é reinstalar a versão anterior.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quanto da configuração de uma organização foi mudado à mão desde a última entrega, e por que motivo?

**Método.** Em cinco empresas voluntárias, compare toda semana, por 12 semanas, a produção com a última versão entregue. Para cada diferença, uma conversa de cinco minutos com quem mudou: o que aconteceu, por que ali, o que seria preciso para ter ido pelo repositório.

**Medida.** Peças desviadas por semana, tempo até voltarem ao repositório e motivos, classificados por duas pessoas em separado.

**Ameaças.** Quem aceita participar pode já cuidar bem disso. Saber que alguém compara muda o comportamento. E a lista de quem mexeu pode virar punição: combine, antes, que os resultados saem por tipo de motivo, e não por pessoa.

# lembrar
## O que está firme e o que tem data
| Afirmação | Que apoio tem |
|---|---|
| amostra limpa não prova ausência | conta exata, com a hipótese de sorteio ao acaso |
| instalar só é seguro se a produção é igual à base ou à nova | prova |
| máscara forte derruba teste | dois estudos, em sistemas que não são CRM |
| prazos, tamanhos e quantidades por edição | ajuda da Salesforce, lida em 30/12/2026 |
| não existe reversão de pacote | guia da versão 68.0, Winter '27 |
| aprovação externa não reduz falhas | associação em questionários |
| pessoas escondem atraso quando falar custa caro | teoria com apoio em um estudo de 51 times; aplicar a consultores é leitura da aula |
| mascarar antes de ligar a captura | prática da autora, com argumento lógico |

Até onde lemos: das 17 obras desta aula, cinco foram lidas só no resumo ou pela ficha: a de 2010 sobre privacidade e testes, a de 1983 sobre zero casos, a revisão de 2012 sobre simuladores, o estudo de 2011 sobre erros de configuração e a dissertação da Unicamp.

## O debate: quanto processo cabe em quatro pessoas
::: debate Seguir a esteira completa ou só o que dói?
O guia da Salesforce descreve um caminho inteiro: projeto, repositório, ambientes descartáveis, pacotes, automação. Uma dissertação da Unicamp, de 2025, parte da dificuldade das organizações em saber em que nível estão e quais práticas priorizar. A autoria ajustou um instrumento de diagnóstico, aplicou-o em 13 organizações e recomendou práticas conforme o perfil de cada uma. Quem participou disse ter intenção de adotar 68,5% das recomendações [@araujo2025]. Intenção não é adoção, e o resumo não mede o que mudou depois. A ideia, porém, contraria o costume de copiar a esteira de uma empresa grande. Para a Patas do Vale, a ordem pode ser: repositório, comparação antes de instalar, calendário do Partial Copy, e só depois scratch orgs a cada envio. A equipe que começa pela automação costuma automatizar um caminho que ninguém percorre.
:::

## Perguntas em aberto
::: aberto Como medir a distância entre um ambiente e a produção?
Dizemos "parecido" sem unidade. Dá para contar peças diferentes, comparar a proporção de campos vazios, medir a idade da cópia. Falta saber qual dessas medidas prevê defeito que escapou. Uma empresa pode começar com um dado barato: para cada defeito achado na produção, anotar qual diferença do ambiente o escondeu.
:::

::: aberto Dá para proteger a pessoa e guardar o defeito?
Os estudos de 2010 e de 2024 mostram perda e saídas parciais [@grechanik2010; @masserini2024, p. 8]. Nenhum resolve o caso em que a própria raridade, o defeito, identifica alguém. É um problema de duas áreas, teste e privacidade, e as duas usam medidas diferentes.
:::

## O que faria esta aula mudar de conselho
Rastreio de origem em Partial Copy e Full; amostra que respeite todas as ligações; reversão de pacote de verdade; ou uma mudança nos prazos de renovação. Releia a ajuda antes de cada plano: prazos e quantidades pertencem à Salesforce e ao seu contrato.

## Cinco perguntas para a segunda-feira
1. O que existe hoje em um ambiente e em nenhum repositório?
2. Quando a produção foi comparada com a última versão entregue?
3. A nossa máscara preserva vazios, repetidos e formatos?
4. Quem pode apagar um ambiente, e como as outras pessoas ficam sabendo?
5. O que a direção vê toda semana, e onde isso obriga o time a trabalhar?
