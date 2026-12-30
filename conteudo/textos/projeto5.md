# ideia
## O que outra pessoa pode confiar que o seu comando fará
A primeira passada terminou com um comando que funciona. A palavra importante do título desta aula é a outra: **publicado**. Publicar é prometer. A partir do momento em que alguém escreve o seu comando dentro de um script, cada detalhe visível vira uma promessa que essa pessoa passou a usar, às vezes sem você saber.

::: definicao Contrato de um comando
O contrato é tudo o que quem chama pode observar e usar: o nome, as opções e os seus valores padrão, o que sai na saída normal, o que sai na saída de erros, o código de saída e o que muda no disco. O que não está no contrato pode mudar sem aviso. O que está nele só muda com uma versão nova e um aviso.
:::

A norma de versões mais usada diz o mesmo com outras palavras. Quem a adota precisa declarar uma interface pública, e uma mudança incompatível nessa interface aumenta o primeiro número da versão [@semver]. Trocar o significado de um código de saída não altera nenhum nome nem quebra nenhum teste de importação. Mesmo assim é uma mudança incompatível, e das piores: quem dependia do número continua rodando, com a resposta errada.

## Zero, um e dois formam uma escada
O comando `repetidos` responde a uma pergunta com três saídas possíveis: conferi e está limpo, conferi e há repetidos, não consegui conferir. O que acontece quando ele recebe três arquivos em vez de um? É preciso juntar três respostas em um número só.

| Regra para juntar | Sábado limpo, domingo com repetidos | O defeito |
|---|---|---|
| fica o último código | depende da ordem | um arquivo limpo no fim esconde os outros |
| soma os códigos | 1 | dois arquivos com repetidos somam 2, que quer dizer "não consegui conferir" |
| fica o **maior** | 1 | nenhum destes dois |

```python rodar
from itertools import permutations

codigos = [1, 2, 0]  # sábado, crianças, domingo


def juntar(lista):
    return max(lista, default=0)


print("fica o último:", codigos[-1])
print("soma de dois arquivos com repetidos:", 1 + 1)
print("fica o maior:", juntar(codigos))
print("em qualquer ordem:", {juntar(ordem) for ordem in permutations(codigos)})
print("nenhum arquivo:", juntar([]))
```

::: teorema O maior código respeita a ordem de gravidade
Se 0, 1 e 2 estão em ordem crescente de gravidade, então o maior deles (a) não depende da ordem dos arquivos, (b) não depende de como eles foram divididos em grupos e (c) é 0 se, e somente se, todos os arquivos foram lidos e estão limpos.
:::

::: demonstracao
O máximo de dois números não muda se eles trocam de lugar, e $\max(\max(a,b),c)=\max(a,\max(b,c))$, porque os dois lados são o maior dos três. Daí saem (a) e (b). Para (c): se todos são 0, o máximo é 0. Se algum é maior que 0, o máximo é pelo menos esse valor, e portanto não é 0.
:::

O item (b) vale mais do que parece. Ele autoriza conferir dez arquivos em dez máquinas e juntar as respostas depois. O item (c) é o que o CI precisa saber.

```svg alt="Três arquivos com códigos 1, 2 e 0 descem para uma caixa que guarda o maior, 2, com a frase não consegui conferir tudo" legenda="Troque os arquivos de lugar: o resultado é o mesmo. O texto na tela precisa dizer qual arquivo falhou, porque o número não diz."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><rect x="20" y="14" width="112" height="60" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="76" y="37" font-size="16" text-anchor="middle" fill="#e6edf3">sábado</text><text x="76" y="63" font-size="20" text-anchor="middle" fill="#facc15" font-weight="700">1</text><path d="M76 76V100" stroke="#a9b7c6" stroke-width="2"/><rect x="144" y="14" width="112" height="60" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="37" font-size="16" text-anchor="middle" fill="#e6edf3">crianças</text><text x="200" y="63" font-size="20" text-anchor="middle" fill="#fb8b8b" font-weight="700">2</text><path d="M200 76V100" stroke="#a9b7c6" stroke-width="2"/><rect x="268" y="14" width="112" height="60" rx="8" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="324" y="37" font-size="16" text-anchor="middle" fill="#e6edf3">domingo</text><text x="324" y="63" font-size="20" text-anchor="middle" fill="#34d399" font-weight="700">0</text><path d="M324 76V100" stroke="#a9b7c6" stroke-width="2"/><path d="M76 100H324M200 100V116" stroke="#a9b7c6" stroke-width="2"/><path d="M193 112l7 10 7-10z" fill="#a9b7c6"/><rect x="100" y="126" width="200" height="56" rx="8" fill="#3a1d22" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="149" font-size="16" text-anchor="middle" fill="#e6edf3">fica o maior</text><text x="200" y="173" font-size="20" text-anchor="middle" fill="#fb8b8b" font-weight="700">2</text><text x="200" y="208" font-size="16" text-anchor="middle" fill="#a9b7c6">não consegui conferir tudo</text></svg>
```

A escada tem um custo que convém dizer: com o maior código, um arquivo ilegível esconde que outro tem repetidos. O número perde essa informação, e por isso o texto na tela precisa trazê-la, arquivo por arquivo.

## "Ana Reis" e "ana reis" são a mesma inscrição?
O coração do programa decide quando duas inscrições são iguais. A primeira passada resolveu tirando espaços e igualando as letras. Esse truque tem um nome e uma garantia.

::: definicao Chave
Uma chave é uma função que transforma cada nome em um texto padronizado. Dois nomes são "iguais para o comando" quando as chaves são idênticas.
:::

Comparar por chave sempre divide a lista em grupos sem sobreposição. Todo nome é igual a si mesmo; se A é igual a B, B é igual a A; se A é igual a B e B é igual a C, os três têm a mesma chave. Em matemática, isso é uma **relação de equivalência**. A propriedade que costuma faltar às alternativas é a última, a transitividade. Veja o que acontece com uma regra que parece mais esperta, a de aceitar uma letra de diferença:

```python rodar
def parecidos(a, b):
    trocas = sum(x != y for x, y in zip(a, b))
    return len(a) == len(b) and trocas <= 1


nomes = ["lia", "lea", "leo"]
print("lia e lea:", parecidos("lia", "lea"))
print("lea e leo:", parecidos("lea", "leo"))
print("lia e leo:", parecidos("lia", "leo"))
```

Lia parece Lea, Lea parece Leo, e Lia não parece Leo. Quantas pessoas há nessa lista? A regra não responde. O resultado passa a depender de quem foi comparado primeiro, e um programa que muda de resposta com a ordem da lista não serve para barrar inscrição. "Parecido" ajuda a **sugerir** pares para alguém olhar. Para **decidir** sozinho, o comando precisa de uma chave.

## Cinco pessoas em volta de trinta linhas
O grupo de corrida Passo Junto é fictício, e as pessoas também.

| Quem | O que faz | O que protege nesta semana |
|---|---|---|
| **Tainá** | entrou no projeto há dois meses; escreveu o comando e pediu a revisão | terminar a primeira entrega dela |
| **Osvaldo** | mantém o repositório há seis anos; revisa à noite, depois do trabalho | que ninguém precise acordá-lo no dia da prova |
| **Mirela** | escreveu a limpeza de nomes, em um ramo que ficou parado | que o trabalho dela não suma |
| **Bira** | manda imprimir os números de peito com um script | que o script não pare na sexta-feira |
| **Samira** | coordena a corrida | ter a lista na quinta-feira |

Na terça-feira à noite, Osvaldo deixou o primeiro comentário na mudança de Tainá:

"Achar repetidos é o que este comando foi feito para fazer. Se ele fez o trabalho, o código é 0. Não aprovo com 1."

Tainá leu no ônibus. Ela tinha escolhido 1 de propósito, tinha testado e tinha escrito o motivo no README. A primeira vontade foi responder na hora: "Está no README." A segunda foi trocar para 0 e acabar logo com isso.

Guarde essa cena. A pergunta técnica dela é boa de verdade, porque há programas famosos dos dois lados. E as duas primeiras vontades de Tainá são as duas maneiras mais comuns de perder uma boa discussão: responder para vencer e ceder para acabar.

Receber crítica do próprio trabalho é assunto de [aula:projeto3], discordar e depois sustentar a decisão, em [aula:discordar], e um conflito que já virou pessoal, em [aula:conflitotime]. Aqui o assunto é a revisão como relação: duas pessoas que vão se encontrar de novo no próximo pedido, e no seguinte.

::: definicao Revisão como relação
Uma revisão produz duas coisas ao mesmo tempo: uma decisão sobre o código e uma lembrança de como foi decidir com aquela pessoa. A segunda entra na sala antes da primeira em todos os pedidos que vierem depois.
:::

# imagine
## A caixa ajuda até a hora em que alguém muda o que há nela
O kit de primeiros socorros acerta em que o projeto é usado por alguém nervoso, longe de quem o montou. Ele esconde três coisas.

- **O kit não tem dependentes.** Trocar a marca do curativo não quebra a casa de ninguém. Trocar o código de saída quebra o script de Bira.
- **O kit tem um dono.** No projeto, quem escreve, quem aprova, quem mantém e quem usa são pessoas diferentes, com pressas diferentes.
- **Na caixa não aparece quem a encheu.** No Git, aparece. O histórico guarda nomes, e uma escolha de botão na hora de juntar pode apagar alguns deles.

Uma segunda imagem cobre o que falta: um livro de receitas de um restaurante, escrito por várias mãos. A receita precisa funcionar na sexta à noite, e quem a mudou assina ao lado. Se alguém passar a limpo e assinar sozinha, a comida continua boa e uma pessoa deixa de escrever no livro.

# preveja
## Quatro previsões sobre a mesma linha
O comando devolve 1 quando acha repetidos. Bira vai usá-lo dentro de um script. Antes de rodar, diga o que acontece em cada caso: (1) o comando sozinho; (2) dentro de um script com `set -e`, que manda parar no primeiro comando que falhar; (3) com a saída passando por `tee`, que mostra na tela e grava em um arquivo; (4) igual ao 3, com `pipefail` ligado.

O programa abaixo é uma imitação curta de `repetidos`, escrita em shell só para caber aqui.

```shell rodar
printf 'ana reis\nlia souza\nana reis\n' > lista.txt
cat > repetidos <<'FIM'
[ -r "$1" ] || { echo "não li $1" >&2; exit 2; }
achados=$(sort "$1" | uniq -d)
echo "${achados:-nenhum repetido}"
[ -z "$achados" ]
FIM
echo "1. sozinho"
bash repetidos lista.txt; echo "   código $?"
echo "2. com set -e"
bash -c 'set -e
bash repetidos lista.txt
echo "imprimi os números"'; echo "   código $?"
echo "3. com tee"
bash repetidos lista.txt | tee copia.txt; echo "   código $?"
echo "4. com tee e pipefail"
bash -c 'set -o pipefail
bash repetidos lista.txt | tee copia.txt'; echo "   código $?"
```

O caso 2 para antes de imprimir, e é o que Bira quer nesta sexta. O caso 3 é o que assusta: **a mesma lista com repetidos virou 0**. O número de uma sequência de comandos ligados por `|` é, por costume, o do último, e o `tee` fez o trabalho dele. A opção `pipefail` faz a sequência levar em conta todos, e entrou na edição de 2024 da norma POSIX [@posixshell, seção 2.9.2]. Um código de saída perfeito pode ser perdido por quem o chama. O README precisa de um exemplo com `|`, e não só da tabela de números.

## O que as pessoas preveem sobre o próprio texto
A outra previsão desta aula é sobre comentários. Você escreve "por que não usou `Counter`?" com curiosidade sincera. Quanto disso chega?

Justin Kruger e colegas fizeram cinco experimentos com mensagens por e-mail. As pessoas acreditavam transmitir o tom, como sarcasmo ou graça, melhor do que de fato transmitiam. A explicação proposta é que quem escreve "ouve" a própria voz ao reler, e não consegue apagar essa voz para imaginar a leitura do outro [@kruger2005]. Os experimentos são sobre e-mail, e não sobre revisão de código. A ponte é da aula, e a condição é a mesma: texto curto, sem rosto e sem entonação.

Raymond Friedman e Steven Currall foram além, em um artigo de teoria: propuseram que a própria estrutura do e-mail favorece a escalada de uma disputa, e que conhecer bem a outra pessoa atenua isso [@friedman2003]. São proposições para testar, e não resultados.

## O que se prevê sobre quem atrasa
Pergunte em um time por que as mudanças demoram, e muita gente dirá: "porque ninguém revisa". Uma equipe da Microsoft leu à mão 200 mudanças paradas havia pelo menos 14 dias, para descobrir quem precisava dar o próximo passo. Em 70, era quem revisa. Nas outras 130, era **quem tinha escrito a mudança** [@maddila2023, tabela 3].

É uma amostra de repositórios de uma empresa, só com mudanças muito atrasadas. Ela não prova que o seu time funciona assim. Prova que a resposta de costume merece ser conferida antes de virar cobrança. Osvaldo comentou na terça. Se Tainá responder na sexta, os três dias são dela, mesmo que a sensação seja a de que Osvaldo a está segurando.

# rodar
## O caminho de `repetidos` digitado até o número devolvido
Quando alguém instala o pacote e digita `repetidos inscricoes.txt`, nenhum arquivo com esse nome foi escrito por você. O instalador o criou. A linha `repetidos = "repetidos:main"` do `pyproject.toml` é um **ponto de entrada** do grupo `console_scripts`, e o instalador gera para ele um pequeno programa que chama a função [@entrypoints]. Na prática, esse programa importa `main` e entrega o que ela devolve a `sys.exit`.

A passagem por `sys.exit` tem regras próprias. Preveja a coluna da direita antes de rodar:

```python rodar
import subprocess
import sys


def codigo(devolvido):
    programa = f"import sys; sys.exit({devolvido})"
    r = subprocess.run([sys.executable, "-c", programa], capture_output=True)
    return r.returncode


for devolvido in ("None", "True", "'acabou'", "3", "256"):
    print(f"main devolve {devolvido:>8}: código {codigo(devolvido)}")
```

| O que `main` devolve | O que o sistema recebe | O defeito que isso esconde |
|---|---|---|
| nada (`None`) | 0 | esquecer o `return` vira "está limpo" |
| `True` | 1 | "deu certo" vira falha, porque `True` vale 1 |
| um texto | 1, e o texto vai para a saída de erros | "li o arquivo" vira falha |
| 256 | 0 | **contar repetidos no código de saída** |

A última linha merece uma pausa. Alguém propõe devolver a quantidade de repetidos, porque "assim o número diz mais". Funciona com 3. Com 256 repetidos, o sistema guarda só o resto da divisão por 256, e uma lista cheia de problemas sai como limpa. A documentação do Python avisa que a maioria dos sistemas pede valores de 0 a 127 e que fora disso o resultado não é definido [@pysys]. Quantidade vai no texto. O código de saída diz qual das situações aconteceu.

## Dois caminhos de saída, para dois leitores
O resultado sai pela saída normal, e o log, pela saída de erros. A separação permite escrever `repetidos inscricoes.txt > nomes.txt` e ter no arquivo só nomes, enquanto o log continua na tela.

A escolha do que entra no log também é uma escolha sobre pessoas. A solução da aula registra `linhas=4 repetidos=1`, e nunca "ana reis". Log costuma ser guardado por mais tempo, em mais lugares e com mais leitores do que o resultado. Quem se inscreveu em uma corrida não autorizou que o nome dela ficasse em um servidor de CI por um ano. A aula [aula:logseguro] mostra como liberar campos por lista.

## O que muda quando a lista cresce
A primeira versão chama `count` para cada nome. Com $n$ nomes e nenhum repetido, são $n$ buscas de $n$ comparações, ou $n^2$. Com 800 inscritas, 640 mil comparações: ninguém percebe. Com 100 mil, dez bilhões. A versão da solução usa `Counter`, que passa uma vez pela lista e guarda a contagem em um dicionário. O trabalho médio cresce junto com $n$, mais a ordenação dos poucos nomes achados.

Mas a lentidão não é o que mais importa entre as coisas que crescem com o quadrado. Mais importante é o número de **pares de pessoas diferentes com o mesmo nome**.

```python rodar
IGUAIS = 1 / 50_000  # chance de duas pessoas terem o
#                       mesmo nome; número inventado


def pares(n):
    return n * (n - 1) // 2


for n in (80, 400, 800, 1600):
    esperado = pares(n) * IGUAIS
    print(f"{n:>5} inscritas: {pares(n):>8} pares, {esperado:5.2f} de homônimas")
```

::: teorema Dobrar a corrida quadruplica os falsos avisos
Se cada par de inscrições de pessoas diferentes tem a mesma chance $q$ de trazer nomes iguais, o número esperado de pares de homônimas entre $n$ inscrições é $q\,n(n-1)/2$.
:::

::: demonstracao
Há $n(n-1)/2$ pares. Associe a cada um o valor 1 se os nomes coincidem e 0 se não. O valor esperado de cada um é $q$. O esperado da soma é a soma dos esperados, **mesmo que os pares não sejam independentes**, e dá $q\,n(n-1)/2$. Ao dobrar $n$, o produto $n(n-1)$ fica um pouco mais de quatro vezes maior.
:::

```svg alt="Quatro barras: 80 inscrições, 0,1 par esperado; 400, 1,6; 800, 6,4; 1.600, 25,6" legenda="Nos dois últimos passos, a corrida dobra e os pares quadruplicam. O primeiro, de 80 para 400, é de cinco vezes. A chance de 1 em 50 mil é inventada."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#a9b7c6">pares esperados de homônimas</text><path d="M40 210H385" stroke="#33465a" stroke-width="2"/><rect x="56" y="207" width="52" height="3" rx="3" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2.5"/><text x="82" y="197" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">0,1</text><text x="82" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">80</text><rect x="140" y="201" width="52" height="9" rx="3" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2.5"/><text x="166" y="191.04" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">1,6</text><text x="166" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">400</text><rect x="224" y="174" width="52" height="36" rx="3" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2.5"/><text x="250" y="164.216" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">6,4</text><text x="250" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">800</text><rect x="308" y="67" width="52" height="143" rx="3" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2.5"/><text x="334" y="56.75200000000001" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">25,6</text><text x="334" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">1.600</text><text x="200" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">inscrições</text></svg>
```

A chance de 1 em 50 mil é inventada, e supor que é igual para todos os pares também é: nomes comuns se repetem muito mais. O formato da curva, esse não depende do número. Uma corrida de bairro com 80 pessoas quase nunca verá o problema. A mesma corrida, dois anos depois, com 1.600, verá dezenas por edição.

Isso muda o que o comando pode prometer. **Nome igual é motivo para olhar, e não prova de que alguém se inscreveu duas vezes.** Se Bira ligar o comando a uma exclusão automática, a segunda Ana Reis chega no domingo com a família, de tênis, e o nome dela não está na lista. Ninguém ali vai culpar uma função. O README precisa dizer com todas as letras: "aponta inscrições para conferir; não apague sem falar com a pessoa".

# linhas
## Linha 4: iguais para quem?
A linha 4 usa `strip().lower()`. Ela trata "Ana" e " ana " como a mesma pessoa. Há dois casos que ela erra em silêncio, um para cada lado.

```python rodar
import unicodedata as u


def chave(nome):
    return u.normalize("NFC", " ".join(nome.split()).casefold())


def sem_acento(nome):
    letras = u.normalize("NFD", chave(nome))
    return "".join(c for c in letras if not u.combining(c))


a, b = "José Lima", "Jose\u0301 Lima"
print(a, "|", b, "| tamanhos", len(a), len(b))
print("lower iguala?", a.lower() == b.lower())
print("chave iguala?", chave(a) == chave(b))
print(
    "João e Joao: chave",
    chave("João") == chave("Joao"),
    "| sem acento",
    sem_acento("João") == sem_acento("Joao"),
)
print("Lais e Laís: sem acento", sem_acento("Lais") == sem_acento("Laís"))
```

**Primeiro erro: deixar de achar.** Os dois "José" são idênticos na tela e diferentes na memória. Em um, o "é" é um caractere só. No outro, é um "e" seguido de um acento separado, forma que aparece em alguns sistemas e formulários. A norma do Unicode chama as duas de canonicamente equivalentes: representam o mesmo texto e deveriam aparecer e se comportar do mesmo jeito. A forma normalizada NFC junta as duas [@uax15, seções 1.1 e 1.2]. O `casefold` também vai além do `lower`: a documentação do Python o descreve como mais agressivo, feito para apagar toda diferença entre maiúsculas e minúsculas [@pystr].

**Segundo erro: achar demais.** Tirar o acento junta "João" e "Joao", o que costuma ser a mesma pessoa em dois formulários. Também junta "Lais" e "Laís", que podem ser duas.

O guia do W3C sobre nomes lembra que pessoas no Brasil podem ter três ou quatro sobrenomes, em ordem que varia, e que formulários erram ao supor um modelo único [@w3cnomes]. Nenhuma chave conserta isso. O que se escolhe é **qual erro sai mais caro**.

| Se o comando... | quem paga | quanto custa desfazer |
|---|---|---|
| deixa passar uma repetida | Bira, com um número de peito a mais | alguns centavos |
| junta duas pessoas diferentes, e alguém olha | quem confere, com um telefonema | dois minutos |
| junta duas pessoas diferentes, e o script apaga | uma delas, no dia da prova | não se desfaz |

O time ficou com a chave que mantém os acentos, por padrão. Tirar o acento virou uma ideia registrada para depois. O critério não é técnico, embora a implementação seja: entre dois erros, a ferramenta deve preferir o que a pessoa atingida consegue ver e corrigir.

## A conversa sobre o código 1, comentário por comentário
Volte ao comentário de Osvaldo: "Se ele fez o trabalho, o código é 0. Não aprovo com 1." Em [aula:revisar], um comentário se classifica em defeito, risco ou gosto. O dele parece gosto. Não é, e descobrir isso levou uma pergunta.

Tainá esperou o ônibus chegar e escreveu:

"Osvaldo, quero entender o que o 1 quebra para você. Você pensou em algum script em particular? Do meu lado: escolhi 1 porque o Bira quer que a impressão pare quando houver repetido. Se eu devolver 0, o script dele precisa ler o texto da tela."

Ele respondeu na noite seguinte: "Pensei no relatório das segundas. Ele roda dez comandos com `set -e`. No dia em que alguém puser o seu ali, a primeira lista com repetido derruba os outros nove. Já passei uma madrugada nisso, com outro comando."

Agora há um **risco**, com cenário. E há dois interesses legítimos: Bira precisa que o script **pare**; Osvaldo precisa que o relatório **não pare**. O mesmo número não atende aos dois.

Tainá foi ver como outros programas resolveram. Os dois lados têm precedente:

| Programa | Achou o que procurava | Não achou | Erro |
|---|---|---|---|
| `grep` | 0 | 1 | maior que 1 [@posixgrep] |
| `git diff`, sem opção | 0 | 0 | outro número |
| `git diff --exit-code` | 1, se há diferença | 0 | outro número [@gitdiff] |

O Git é o caso mais instrutivo. O comportamento comum não acusa a diferença no código, e uma **opção** muda isso para quem quer automatizar. O que Osvaldo pedia e o que Tainá tinha feito são o mesmo desenho, com o padrão trocado.

## A decisão, com o preço escrito
| Opção | Ganha | Custa |
|---|---|---|
| sempre 0 | nenhum script para por engano | Bira precisa interpretar texto; um script distraído segue com a lista suja |
| 1 quando há repetidos | parar é o comportamento natural | todo script que junta vários comandos precisa tratar o 1 |
| 0 por padrão, opção para devolver 1 | não surpreende ninguém que já usa | quem esquecer a opção não é protegido |
| **1 por padrão, `--so-listar` devolve 0** | quem esquecer a opção para, e não segue | uma opção a mais para testar, explicar e manter por anos |

Ficou a última. Quem esquecer a opção vai ver uma parada barulhenta, em vez de uma impressão errada e silenciosa. O preço é real, e a maior parte dele é de Osvaldo: a opção vai ser mantida por ele muito depois de Tainá mudar de projeto. Por isso o registro da decisão tem o nome dele no argumento que a mudou:

"Código 1 quando há repetidos. **Objeção de Osvaldo:** derruba o relatório das segundas, que usa `set -e`. **Resposta:** `--so-listar` devolve 0 sempre que a leitura terminou; o relatório usa essa opção, e há um teste para isso. **O que perdemos:** mais uma opção no contrato. **Revemos se:** dois ou mais scripts precisarem da opção, sinal de que o padrão está trocado."

```svg alt="Bira precisa que o script pare e Osvaldo precisa que o relatório não pare; um número só não atende aos dois; a saída tem código 1 por padrão e uma opção que devolve 0" legenda="De cima para baixo: os interesses, o impasse e a decisão. O impasse some quando se pergunta para que cada um quer o número."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><rect x="10" y="12" width="182" height="72" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="101.0" y="34" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">Bira</text><text x="101.0" y="55" font-size="15" text-anchor="middle" fill="#e6edf3">o script precisa</text><text x="101.0" y="74" font-size="15" text-anchor="middle" fill="#e6edf3">parar</text><rect x="208" y="12" width="182" height="72" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="299.0" y="34" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">Osvaldo</text><text x="299.0" y="55" font-size="15" text-anchor="middle" fill="#e6edf3">o relatório não</text><text x="299.0" y="74" font-size="15" text-anchor="middle" fill="#e6edf3">pode parar</text><path d="M101 86V112M299 86V112M101 112H299M200 112V126" stroke="#a9b7c6" stroke-width="2" fill="none"/><text x="200" y="146" font-size="16" text-anchor="middle" fill="#a9b7c6">um número só não atende aos dois</text><path d="M200 154V168M101 168H299M101 168V182M299 168V182" stroke="#a9b7c6" stroke-width="2" fill="none"/><rect x="10" y="184" width="182" height="54" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="101.0" y="206" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">código 1</text><text x="101.0" y="227" font-size="15" text-anchor="middle" fill="#e6edf3">por padrão</text><rect x="208" y="184" width="182" height="54" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="299.0" y="206" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">--so-listar</text><text x="299.0" y="227" font-size="15" text-anchor="middle" fill="#e6edf3">devolve 0</text></svg>
```

Osvaldo não conseguiu o que pediu. Conseguiu que o motivo dele fosse resolvido. A comunidade que escreve as normas da internet tem um texto sobre essa diferença. Uma objeção técnica precisa ser **tratada**, o que não obriga a **acatá-la**. E contar votos não substitui a resposta: a maioria pode estar de acordo e ainda dever uma explicação a quem discorda [@resnick2014, seções 3 e 6]. O mesmo texto critica quem cede por cansaço, porque a objeção continua lá, sem resposta [@resnick2014, seção 2]. É o que teria acontecido se Tainá tivesse trocado para 0 "e acabado logo com isso".

## Como discordar por escrito de alguém que você vai reencontrar
A conversa de Tainá e Osvaldo pode ser desmontada em cinco movimentos. O modelo é da aula, montado sobre as fontes citadas.

1. **Diga o que o outro protege, com as palavras dele.** "Você está evitando que o relatório das segundas caia." Se você não consegue escrever essa frase, ainda não é hora de discordar. É hora de perguntar.
2. **Ponha o fato onde ele pode ser conferido.** Um comando que a pessoa roda vale mais do que três parágrafos. O guia de revisão do Google diz que fato técnico e dado pesam mais do que opinião e preferência, e que, se quem escreveu mostra que há vários caminhos igualmente bons, a preferência dessa pessoa prevalece [@googlecr].
3. **Traga uma opção que custe algo a você.** Tainá ofereceu escrever a opção nova e o teste do relatório. Proposta que só o outro paga é ordem com educação.
4. **Diga o que faria você mudar de ideia.** "Se houver mais de um script nessa situação, eu troco o padrão."
5. **Combine quando e quem decide.** "Se até quinta às 12h não fecharmos, a Samira escolhe entre as duas, porque a corrida é dela." Discussão sem prazo é decidida por quem tem o botão de aprovar.

Uma pergunta do mesmo texto das normas da internet serve de atalho. Em vez de "todo mundo concorda?", pergunte: "alguém **não consegue conviver** com isto? Por quê?" [@resnick2014, seção 2]. A primeira pergunta colhe preferências. A segunda colhe defeitos.

E há um limite de rodadas. No estudo do Google que veremos a seguir, a revisão mediana teve 3 lotes de comentários, e a décima parte mais longa, 9 ou mais [@egelman2020, seção 2.3]. Uma regra de bolso da aula: na terceira volta sobre o **mesmo** ponto, troque de canal. Dez minutos de conversa, e depois um resumo escrito no pedido, para quem não estava. O resumo não é opcional: sem ele, a decisão some, e a próxima pessoa reabre a discussão.

## Quem assina quando os commits viram um só
A mudança foi aprovada na quarta. Osvaldo apertou o botão de sempre, que junta todos os commits do ramo em um. Veja o que acontece com os nomes:

```shell rodar
git init -q corrida && cd corrida
echo "def repetidos(): pass" > repetidos.py
git add . && git commit -q -m "começa o projeto"
git switch -q -c comando
echo "# limpa nomes" >> repetidos.py
git commit -q -a --author="Mirela <mirela@example.com>" -m "limpa nomes"
echo "# lê argumentos" >> repetidos.py
git commit -q -a --author="Tainá <taina@example.com>" -m "cria o comando"
echo "no ramo:"
git log --format='  %an: %s' main..comando
git switch -q main
git merge -q --squash comando > /dev/null
git commit -q -m "repetidos vira um comando"
echo "na linha principal:"
git log -1 --format='  %an: %s'
echo "quem o blame aponta, linha a linha:"
git blame --line-porcelain repetidos.py | sed -n 's/^author /  /p'
```

O arquivo final é idêntico. As duas autoras sumiram, e a linha principal diz que Ana escreveu tudo. Ana é o nome de quem apertou o botão nesta simulação. O manual do Git explica por quê: `--squash` prepara o resultado da junção e **não** registra que houve junção, e o commit seguinte é um commit comum, de quem o faz [@gitmerge]. A documentação do GitHub lista isso entre as desvantagens: perde-se a informação de quem escreveu os commits juntados [@ghjuntar].

```svg alt="No ramo há um commit de Mirela e um de Tainá; na linha principal fica um só, com o nome de quem apertou o botão; a linha Co-authored-by devolve o nome de Mirela" legenda="Siga a seta. O código chega inteiro e os nomes, não. A linha verde é escrita à mão na mensagem do commit."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#a9b7c6">ramo</text><circle cx="130" cy="50" r="17" fill="#c084fc" fill-opacity=".3" stroke="#c084fc" stroke-width="3"/><text x="130" y="90" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">Mirela</text><circle cx="260" cy="50" r="17" fill="#facc15" fill-opacity=".3" stroke="#facc15" stroke-width="3"/><text x="260" y="90" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">Tainá</text><path d="M147 50H243M260 98V120" stroke="#a9b7c6" stroke-width="2"/><path d="M253 116l7 10 7-10z" fill="#a9b7c6"/><text x="246" y="116" font-size="15" text-anchor="end" fill="#a9b7c6">juntar em um só</text><text x="14" y="150" font-size="16" text-anchor="start" fill="#a9b7c6">principal</text><path d="M100 176H380" stroke="#a9b7c6" stroke-width="2"/><circle cx="130" cy="176" r="12" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><circle cx="260" cy="176" r="17" fill="#6aaeff" fill-opacity=".3" stroke="#6aaeff" stroke-width="3"/><text x="260" y="216" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">só quem apertou o botão</text><text x="200" y="246" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">+ Co-authored-by: Mirela</text></svg>
```

Osvaldo não quis tirar nada de ninguém. Ele quer uma linha principal com uma história legível, e tem razão: ninguém precisa ler "conserta vírgula" daqui a dois anos. O conserto não é proibir o botão. É escrever os nomes na mensagem, em linhas que os programas reconhecem:

```shell rodar
git init -q corrida && cd corrida
echo "def repetidos(): pass" > repetidos.py && git add .
git commit -q --author="Tainá <taina@example.com>" -m "Transforma repetidos em comando

O script de impressão precisa parar quando há repetidos.

Co-authored-by: Mirela <mirela@example.com>
Reviewed-by: Osvaldo <osvaldo@example.com>"
git shortlog -s --group=author --group=trailer:co-authored-by HEAD
echo "revisou: $(git log -1 --format='%(trailers:key=Reviewed-by,valueonly)')"
```

A linha `Co-authored-by` é um costume que o GitHub entende e soma ao perfil da pessoa, desde que o endereço seja o da conta dela [@ghcoautoria]. A linha `Reviewed-by` dá nome ao trabalho que quase nunca aparece. Escrevê-las leva um minuto. Pergunte antes qual endereço a pessoa quer usar, porque ele fica público para sempre.

Há um segundo apagador, mais discreto. Uma formatação automática do projeto inteiro faz o `git blame` apontar quem rodou a ferramenta. O Git aceita uma lista de commits a ignorar, e a versão atual do manual cita o arquivo `.git-blame-ignore-revs`, na raiz do projeto, lido por padrão [@gitblame]. O nome do comando, aliás, engana: ele serve melhor para achar **a quem perguntar** do que a quem culpar.

## Crédito é memória, e a memória é torta
Mirela viu a mudança na linha principal e não disse nada. Na quinta, perguntou a Tainá, em particular: "Aquela limpeza não era a minha?" Tainá respondeu que sim, e achava que todo mundo sabia. Ninguém sabia.

Antes de procurar um culpado, olhe o que se sabe sobre memória de grupo. Juliana Schroeder, Eugene Caruso e Nicholas Epley mostraram que, quando cada pessoa estima a própria parte em um trabalho, a soma costuma passar de 100%. O excesso cresce com o tamanho do grupo. Ele diminuiu bastante quando as pessoas pensaram **primeiro** na contribuição dos outros [@schroeder2014]. Cada uma se lembra do que fez, e não viu o que as outras fizeram.

O remédio sai do próprio resultado: antes de escrever a mensagem do commit, liste o que as **outras** fizeram.

E código não é a única contribuição. Jean-Gabriel Young e colegas compararam milhares de projetos que anotam contribuições de todo tipo com o que o GitHub mostra sozinho. O registro feito pela comunidade torna visíveis trabalhos como ter a ideia e achar o defeito. Também tem buracos: há projetos em que gente com commits não aparece na lista feita à mão [@young2021, seções IV e V]. Nenhum dos dois sistemas dá conta sozinho.

John Meluso e colegas perguntaram a 142 pessoas de projetos abertos. Elas disseram receber crédito por cerca de metade das tarefas, e que duas em cada três não são plenamente visíveis [@meluso2025, seção 4]. As participantes vieram de um convite em rede social, e o número é percepção, não medida. A ciência tenta outra saída: listar **papéis** (quem desenhou, quem programou, quem analisou) no lugar de uma fila de nomes [@holcombe2019].

Para o `repetidos`, três linhas no README resolvem: "Comando: Tainá. Limpeza de nomes: Mirela. Desenho dos códigos de saída: discussão com Osvaldo no pedido 31."

## Um degrau acima
Quem é **principal** nota que as cinco pessoas agiram bem e que mesmo assim um nome sumiu. Ela não pede mais atenção: muda o modelo de mensagem da junção para já trazer a lista de coautoria, e escreve uma vez, para todos os comandos da casa, o que cada código de saída quer dizer. A próxima dupla não precisa ter essa conversa de novo.

Quem é **diretora** olha para Osvaldo. Seis anos, uma pessoa só, revisão à noite, depois do trabalho. O rigor dele é o que sobra de um serviço sem hora nem substituto. A pergunta dela não é "por que ele é tão duro?", e sim "por que a organização depende da noite dele?". A decisão que cabe a ela é dar horas de expediente à revisão e uma segunda pessoa com poder de aprovar. Nesta lista, só ela consegue fazer isso.

# quebre
## Dois pedidos verdes, e a sexta-feira vermelha
Na sexta às 15h, três mudanças querem entrar na linha principal, e a impressão dos números é às 17h.

- **Tainá**, pedido 31: cria o comando, com a opção `--minimo`. Verde.
- **Osvaldo**, pedido 32: padroniza os nomes das opções nos comandos da casa. Verde. Ele renomeou `--minimo` para `--vezes`.
- **Bira**, pedido 33: o script de impressão, que chama `repetidos --minimo 2`. Verde.

Cada um foi testado contra a linha principal de ontem. Juntos, quebram, e o Git não acusa conflito, porque ninguém mexeu nas mesmas linhas. A aula [aula:trunk] mostra por que testes separados não garantem a soma e o que uma fila de junção resolve. O que interessa aqui é a pergunta que a ferramenta não faz: **quem refaz o trabalho?**

Quem entra primeiro não refaz nada. Quem entra por último refaz por todos. Osvaldo tem permissão de administrador e costuma entrar primeiro, sem perceber que isso é um privilégio: ele revisa à noite, quando ninguém mais está ali, e já junta o que é dele. Tainá, que depende da aprovação dele, está sempre no fim.

Dá para medir. Suponha que, por dia, entrem $\lambda$ mudanças na linha principal, e que cada uma tenha chance $p$ de obrigar você a refazer algo. Se o seu pedido espera $d$ dias, o número esperado de vezes em que você refaz é $\lambda p d$. Com quatro mudanças por dia e $p = 0{,}1$, números inventados:

| Espera | Vezes que se refaz, em média | Chance de refazer ao menos uma vez |
|---|---|---|
| 1 dia | 0,4 | 33% |
| 3 dias | 1,2 | 70% |
| 5 dias | 2,0 | 86% |

A última coluna é $1 - e^{-\lambda p d}$, e supõe que as mudanças chegam e atrapalham de forma independente. A conta diz uma coisa que a queixa "ninguém revisa" não diz: **a espera produz trabalho, e ele cai em quem esperou**. Quem revisa devagar não vê esse custo, porque ele aparece na tarde de outra pessoa.

```svg alt="Curva que sobe com os dias de espera: 33% com um dia, 70% com três e 86% com cinco" legenda="Quem espera é quem refaz. Quatro junções por dia e 10% de chance de cada uma atrapalhar, números inventados."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#a9b7c6">chance de refazer ao menos uma vez</text><path d="M50 40V210H376" stroke="#33465a" stroke-width="2" fill="none"/><path d="M50 210 L56 203 L62 197 L69 191 L75 185 L81 179 L87 174 L93 168 L100 163 L106 159 L112 154 L118 149 L124 145 L131 141 L137 137 L143 133 L149 130 L155 126 L162 123 L168 120 L174 116 L180 113 L186 111 L193 108 L199 105 L205 103 L211 100 L217 98 L224 95 L230 93 L236 91 L242 89 L248 87 L255 85 L261 84 L267 82 L273 80 L279 79 L286 77 L292 76 L298 74 L304 73 L310 72 L317 70 L323 69 L329 68 L335 67 L341 66 L348 65 L354 64 L360 63" stroke="#fb8b8b" stroke-width="4" fill="none"/><circle cx="112" cy="154" r="6" fill="#fb8b8b"/><text x="124" y="167.95440782605868" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">33%</text><text x="112" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">1</text><circle cx="236" cy="91" r="6" fill="#fb8b8b"/><text x="246" y="111.20301602507433" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">70%</text><text x="236" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">3</text><circle cx="360" cy="63" r="6" fill="#fb8b8b"/><text x="356" y="51.00699815022415" font-size="17" text-anchor="end" fill="#e6edf3" font-weight="700">86%</text><text x="360" y="232" font-size="16" text-anchor="middle" fill="#e6edf3">5</text><text x="200" y="256" font-size="16" text-anchor="middle" fill="#a9b7c6">dias de espera pela revisão</text></svg>
```

Naquela sexta, a melhor ordem foi a que ninguém tinha pedido: Tainá, Bira e, na segunda, Osvaldo. O pedido dele não tinha prazo, e o dos outros dois tinha. O custo é honesto: Osvaldo refaz a renomeação na segunda, agora com dois arquivos a mais, e mantém o nome antigo funcionando por uma versão, porque `--minimo` já está no contrato. Samira pediu isso a ele em uma frase: "Você consegue esperar até segunda? Os números saem às 17h, e a sua mudança é a única sem data." Ele conseguia. Ninguém tinha perguntado.

## Quando a revisão machuca: o que foi medido
Carolyn Egelman e colegas, no Google, estudaram revisões em que quem escreveu sentiu barreira: aprovação retida sem necessidade, exigências demais, conflito pessoal. Responderam 1.317 pessoas. Três números ajudam a pôr a cena no lugar.

**É raro por revisão.** Em mudanças comuns, sem sinal de alerta, 2% das autoras e autores relataram conflito pessoal [@egelman2020, seção 3.1].

**É comum por pessoa.** Ao mesmo tempo, 26% disseram ter uma experiência ruim com revisão pelo menos uma vez por mês. As autoras do estudo avisam que essa pergunta era aberta: a maior parte deve ser demora, e não conflito [@egelman2020, seção 3.1].

**Dá para acender um alerta, e não para julgar.** Revisões muito longas, no tempo de quem revisa, no tempo de quem escreve e no número de rodadas, trouxeram algum desses sentimentos em 49% dos casos, contra 7% nas outras [@egelman2020, tabela 3]. O alerta pega quase todos os casos ruins, entre 87% e 100%. E erra muito para o outro lado: de cada 100 alertas para um dado sentimento, só entre 6 e 11 acertam [@egelman2020, tabela 4].

```svg alt="Cem círculos: dez cheios, com conflito, e noventa vazios, sem conflito" legenda="Cada círculo é uma revisão apontada pelo alerta. Precisão de 0,10, da tabela 4 de Egelman e colegas, 2020. Serve para oferecer ajuda, e não para avaliar alguém."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#a9b7c6">100 alertas de conflito pessoal</text><circle cx="56.0" cy="52" r="6" fill="#fb8b8b"/><circle cx="71.2" cy="52" r="6" fill="#fb8b8b"/><circle cx="86.4" cy="52" r="6" fill="#fb8b8b"/><circle cx="101.6" cy="52" r="6" fill="#fb8b8b"/><circle cx="116.8" cy="52" r="6" fill="#fb8b8b"/><circle cx="132.0" cy="52" r="6" fill="#fb8b8b"/><circle cx="147.2" cy="52" r="6" fill="#fb8b8b"/><circle cx="162.4" cy="52" r="6" fill="#fb8b8b"/><circle cx="177.6" cy="52" r="6" fill="#fb8b8b"/><circle cx="192.8" cy="52" r="6" fill="#fb8b8b"/><circle cx="208.0" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="223.2" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="238.4" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="253.6" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="268.8" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="284.0" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="299.2" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="314.4" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="329.6" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="344.8" cy="52" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="56.0" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="71.2" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="86.4" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="101.6" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="116.8" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="132.0" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="147.2" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="162.4" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="177.6" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="192.8" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="208.0" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="223.2" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="238.4" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="253.6" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="268.8" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="284.0" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="299.2" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="314.4" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="329.6" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="344.8" cy="76" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="56.0" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="71.2" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="86.4" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="101.6" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="116.8" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="132.0" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="147.2" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="162.4" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="177.6" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="192.8" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="208.0" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="223.2" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="238.4" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="253.6" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="268.8" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="284.0" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="299.2" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="314.4" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="329.6" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="344.8" cy="100" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="56.0" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="71.2" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="86.4" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="101.6" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="116.8" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="132.0" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="147.2" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="162.4" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="177.6" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="192.8" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="208.0" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="223.2" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="238.4" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="253.6" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="268.8" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="284.0" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="299.2" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="314.4" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="329.6" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="344.8" cy="124" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="56.0" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="71.2" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="86.4" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="101.6" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="116.8" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="132.0" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="147.2" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="162.4" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="177.6" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="192.8" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="208.0" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="223.2" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="238.4" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="253.6" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="268.8" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="284.0" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="299.2" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="314.4" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="329.6" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><circle cx="344.8" cy="148" r="6" fill="none" stroke="#64748b" stroke-width="2"/><text x="56" y="184" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">● 10 com conflito</text><text x="56" y="208" font-size="16" text-anchor="start" fill="#a9b7c6" font-weight="700">○ 90 sem conflito</text></svg>
```

Leia o desenho como quem recebe esse painel na mesa. Usado para oferecer ajuda ("esta revisão está longa, querem conversar?"), um alerta que erra nove em dez vezes custa pouco. Usado para dar nota a quem revisa, acusa nove inocentes para cada caso real. O mesmo número serve a uma coisa e não à outra. As próprias autoras propõem o primeiro uso.

O estudo é de uma empresa só, e elas pedem replicação antes de generalizar.

## Discordância de ideias não é sempre boa nem sempre ruim
Um conselho repetido diz que conflito sobre a tarefa melhora o resultado, e que só o conflito pessoal estraga. As metanálises complicam a frase.

Em 2003, De Dreu e Weingart acharam associação negativa e forte com o desempenho para **os dois** tipos [@dedreu2003]. Em 2012, de Wit, Greer e Jehn juntaram 116 estudos, com 8.880 grupos. O conflito de relação continuou associado a resultados piores. O de tarefa, não: a ligação forte e negativa desapareceu, e ficava mais favorável nos estudos em que os dois tipos andavam pouco juntos [@dewit2012].

A leitura da aula: discutir o código 1 fez bem ao `repetidos` **porque** a discussão não virou "Osvaldo é teimoso" nem "Tainá não sabe de scripts". A separação entre os dois conflitos não acontece sozinha. É ela que os cinco movimentos da parte anterior tentam proteger. São correlações entre grupos, e não prova de causa.

Nas entrevistas de Pavlína Wurzel Gonçalves e colegas, com 22 pessoas que revisam código, quase todas já tinham vivido conflito em revisão, e muitas o tratavam como normal. Entre os efeitos ruins estavam desistir de participar e perder a confiança no processo. Entre os bons, código melhor, padrões novos e soluções que ninguém tinha trazido [@goncalves2022, seções 4.1 e 4.3]. O mesmo processo dá os dois resultados.

## O que quem tem poder não vê
Isabella Ferreira e colegas leram 1.545 e-mails de mudanças recusadas no núcleo do Linux. Procuraram uma ligação entre grosseria e tema, pessoa ou presença de discussão, e não acharam: qualquer assunto podia ser tratado com civilidade ou sem ela. O que veio depois da grosseria foi, com mais frequência, o silêncio. A pessoa atingida parava de responder [@ferreira2021, p. 2 e 3 do manuscrito].

O silêncio é o problema prático. Quem foi ríspido vê uma discussão encerrada e conclui que convenceu. O dado que faltou, "ela foi embora", não aparece em lugar nenhum. Em um questionário com 93 profissionais, mais da metade havia recebido crítica negativa vaga no último ano, e quase um quarto, crítica sem consideração [@gunawardena2022].

Esconder o nome de quem escreveu resolve? O Google testou em 5.217 revisões, com 300 pessoas. Quem revisava adivinhava a autoria com frequência. O peso da hierarquia diminuiu, e a conversa direta entre os dois ficou mais difícil [@murphyhill2022]. É uma troca: menos peso do cargo, menos contato. Em um projeto de cinco pessoas, a adivinhação é quase certa.

## Falta de atenção também tem endereço
Antes de concluir que Osvaldo "não leu direito", veja onde estava o defeito. Enrico Fregnan e colegas puseram dois erros em arquivos diferentes e trocaram a ordem deles para 106 participantes. Um dos erros foi achado por 34 de 56 pessoas quando o arquivo vinha primeiro, e por 18 de 50 quando vinha por último. O outro erro não mudou com a posição [@fregnan2022, seção 5]. As ferramentas costumam mostrar os arquivos em ordem alfabética.

Você decide o que é lido com a cabeça descansada. Abra o seu pedido com uma frase: "comece por `repetidos.py`, na função `main`; o resto é teste e texto".

E comentário dos outros atrapalha? Em um experimento com 85 pessoas, ver um comentário já escrito não desviou quem revisava de outros defeitos. Ajudou a achar mais um do mesmo tipo, quando era um tipo que se costuma esquecer [@spadini2020]. Ler o que já foi dito antes de comentar poupa quem escreveu e não estreita o seu olhar, ao menos naquela tarefa curta.

## Quando a conversa não é mais sobre código
Tudo aqui supõe duas pessoas de boa-fé. Se um pedido fica parado por motivos que nunca são ditos, se a exigência muda a cada rodada, se o tom só é ríspido com uma pessoa, junte três exemplos com data e leve a quem coordena, falando do efeito: "este pedido esperou onze dias; os outros, dois". Comece pela explicação mais simples, que costuma ser carga de trabalho.

Humilhação, ameaça ou comentário sobre quem você é não se resolvem com técnica de revisão. Guarde as mensagens e use o canal que a organização tem para isso. A aula [aula:assedio] explica os caminhos.

# agora
## Exercícios
::: exercicio 1. Que número é este?
Diga o código de saída de cada situação e quem lê a mensagem: (a) o arquivo existe e está vazio; (b) a opção é `--minimo dois`; (c) há repetidos, e a pessoa usou `--so-listar`; (d) um de dois arquivos não abriu, e o outro está limpo; (e) um de dois arquivos não abriu, e o outro tem repetidos.
:::

::: solucao
(a) 0. Ninguém se repete em uma lista vazia. Vale imprimir "0 linhas", porque uma lista vazia na quinta-feira costuma ser um arquivo trocado. (b) 2. Quem responde é o próprio `argparse`, na saída de erros. (c) 0, porque a leitura terminou e foi isso que a opção pediu. (d) 2: não dá para dizer que está limpo. (e) 2, pela regra do maior, e a tela precisa mostrar os repetidos do arquivo que abriu. Quem respondeu 1 em (e) fez uma escolha defensável, desde que esteja escrita no README: o que não serve é depender da ordem.
:::

::: exercicio 2. A regra do "conta e soma"
Alguém propõe somar os códigos dos arquivos. (a) Com quantos arquivos com repetidos, e nenhum erro de leitura, o resultado é lido como "não consegui conferir"? (b) Existe uma quantidade em que a soma chega ao sistema como 0? (c) Que propriedade do teorema a soma mantém e qual ela perde?
:::

::: solucao
(a) Com dois. (b) Sim, com 256 arquivos com repetidos, porque o sistema guarda o resto da divisão por 256. (c) A soma não depende da ordem nem dos grupos, então mantém (a) e (b) do teorema. Ela perde (c), por causa do limite do sistema, e perde o **significado** dos números antes disso: 1 + 1 não é "duas vezes repetido", é outra categoria.
:::

::: exercicio 3. Homônimas na corrida grande
Suponha que a chance de duas pessoas terem a mesma chave seja 1 em 50 mil com acentos e 1 em 30 mil sem acentos (números inventados). Para 1.200 inscritas: (a) quantos pares de homônimas se esperam em cada caso? (b) Cada par leva dois minutos de telefone. Quanto tempo a mais custa tirar os acentos? (c) O que falta saber para decidir?
:::

::: solucao
(a) São $1200 \cdot 1199 / 2 = 719.400$ pares. Com acentos, 14,4; sem acentos, 24,0. (b) Perto de 9,6 pares a mais, ou 19 minutos. (c) Falta o outro lado da balança: quantas inscrições **de verdade** repetidas só aparecem sem os acentos. Peça a lista do ano passado e conte. Se forem trinta, 19 minutos de telefone são baratos. Se for uma, não.
:::

::: exercicio 4. Reescreva quatro comentários
Reescreva cada um em até 35 palavras, sem perder a exigência quando ela existir. Diga a gravidade: defeito, risco ou gosto.
(a) "Isso aqui está errado."
(b) "Quem usa `count` dentro de laço em 2026?"
(c) "Prefiro `nomes_limpos`. Mude em todos."
(d) "De novo sem teste. Já falei disso."
:::

::: solucao
Versões possíveis:

(a) "**Defeito.** Com arquivo ausente, `main` devolve 0: rodei `repetidos nada.txt; echo $?`. O CI vai aprovar uma lista que ninguém leu. Pode devolver 2?"
(b) "**Risco.** `count` no laço faz perto de $n^2$ comparações. Com 80 inscritas, tanto faz. Você imagina alguém usando com 100 mil? Se sim, `Counter` resolve."
(c) "**Gosto**, pode ignorar: eu leria mais rápido `nomes_limpos` do que `limpos`."
(d) "**Defeito** pelo nosso combinado: falta o teste do arquivo vazio. É a segunda vez neste mês. Algo no caminho está atrapalhando? Posso mostrar o que uso, em dez minutos."

| Critério | 0 | 1 | 2 |
|---|---|---|---|
| prova | nenhuma | descreve | dá para rodar ou apontar a regra |
| gravidade | ausente | sugerida | dita, e combina com o conteúdo |
| alvo | a pessoa | misturado | o código e o efeito |
| saída | nenhuma | ordem | pergunta ou caminho que o outro pode recusar com motivo |

De 6 a 8 em cada um, está bom. Em (c), quem manteve "mude em todos" confundiu gosto com regra. Em (d), quem apagou a repetição para ser gentil perdeu a informação principal.
:::

::: exercicio 5. Resposta escrita: discorde de quem aprova
Você propôs que `repetidos` não apague nada, só aponte. A pessoa que mantém o projeto escreveu: "Não faz sentido. Quem usa quer a lista limpa pronta. Coloca um `--apagar` e seguimos." Você acha que apagar é perigoso por causa das homônimas. Escreva a resposta em até 120 palavras.
:::

::: solucao
Uma resposta possível: "Você quer que o Bira não precise limpar a lista à mão, e concordo que hoje isso toma tempo dele. O que me preocupa: com 800 inscritas, a nossa conta dá uns seis pares de homônimas. Com `--apagar`, uma delas chega no domingo sem número. Proponho `--gravar limpa.txt`, que escreve uma lista nova, deixa a original como está e põe os casos duvidosos em um arquivo à parte. Eu escrevo e testo até quarta. Mudo de ideia se tivermos um dado que separe as pessoas, como a data de nascimento. Se até quinta às 12h não fecharmos, a Samira escolhe entre as duas?"

| Critério | 0 | 1 | 2 |
|---|---|---|---|
| diz o que o outro protege | não diz | diz de forma vaga | diz de um jeito que a pessoa assinaria |
| mostra o risco | "é perigoso" | conta o caso | conta o caso com número ou exemplo |
| propõe algo | só recusa | propõe trabalho para o outro | propõe e assume a sua parte |
| diz o que a faria mudar | não | "se me convencerem" | um dado que se pode obter |
| encerra | fica em aberto | tem prazo | tem prazo e quem decide |

De 8 a 10, a conversa anda. Zero na primeira linha pede reescrita, seja qual for a soma.
:::

::: exercicio 6. Resposta falada: o nome que faltou
Você juntou a mudança e só depois percebeu que o nome de Mirela não ficou no histórico. A linha principal já foi publicada, e reescrevê-la atrapalharia todo mundo. Fale com ela, em até 60 segundos.
:::

::: solucao
Uma versão que funciona: "Mirela, a limpeza de nomes do `repetidos` é sua, e o histórico não diz isso. Fui eu que juntei tudo em um commit só e não pus a coautoria. Não dá para reescrever a linha principal sem atrapalhar as outras pessoas. O que eu já fiz foi pôr o seu nome no README e na nota da versão 0.1.0. Hoje mudo o modelo da mensagem, para não acontecer com mais ninguém. Você prefere que eu conte isso no grupo, ou fica bom assim?"

*Critérios.* Diz o fato e o autor do erro na primeira frase. Não explica a ferramenta antes de reconhecer o trabalho. Traz algo já feito, e não só promessa. Diz com honestidade o que não será consertado. Deixa com ela a escolha sobre tornar público. Perde pontos quem começa por "o Git fez isso" e quem pede que ela diga que não tem problema.
:::

::: exercicio 7. Qualificação: a revisora que "atrasa todo mundo"
Caso fictício. Uma biblioteca comunitária mantém um sistema com seis pessoas. **Zoraide** revisa quase tudo. Há uma proposta de tirar dela a aprovação obrigatória. Os dados de um trimestre:

| Medida | Zoraide | As outras três que revisam |
|---|---|---|
| pedidos revisados | 96 | 24, somando as três |
| tempo mediano até o primeiro comentário | 26 h | 7 h |
| rodadas por pedido, mediana | 4 | 2 |
| defeitos achados depois da junção | 3 em 96 | 4 em 24 |
| pedidos que mexem no módulo de empréstimo | 71 | 2 |

**Hermes**, que coordena, mostra as duas linhas do meio. **Iracema**, recém-chegada, conta que teve um pedido com sete rodadas e que quase desistiu. **Davi**, do atendimento, lembra que o último erro no empréstimo fez a biblioteca cobrar multa de quem não devia. Zoraide diz: "Se quiserem aprovar sem mim, aprovem." O que você recomenda, com que contas, e em que ordem fala com as pessoas?
:::

::: solucao
**O que os números sustentam.** A taxa de defeito é de 3,1% para Zoraide e 16,7% para as outras. A diferença parece grande. São 3 e 4 casos: um a mais ou a menos muda muito o retrato. E a comparação favorece as outras, porque Zoraide fica com o módulo mais difícil, em 71 de 96 pedidos.

**O que eles não sustentam.** Não dá para dizer que ela é lenta. Ela tem 96 pedidos em um trimestre, 80% do total, e uma pessoa com quatro vezes mais pedidos do que três colegas juntas demora mais, mesmo trabalhando do mesmo jeito. Também não dá para dizer que as rodadas a mais evitam defeitos: módulo difícil gera as duas coisas.

**Uma recomendação defensável.** Manter a aprovação dela no empréstimo, por seis semanas, e abrir o resto para qualquer uma das quatro. Os 25 pedidos fora do empréstimo saem da fila dela. Iracema revisa o empréstimo **junto** com Zoraide, em um pedido por semana, para que haja uma segunda pessoa capaz. Na terceira rodada sobre o mesmo ponto, conversa ao vivo. Rever com os mesmos cinco números, mais um: defeitos no empréstimo.

**Outra, também defensável.** Tirar a obrigatoriedade de tudo e exigir testes no empréstimo. Ganha velocidade e tira Zoraide do gargalo de uma vez. Arrisca a multa errada, que cai em gente de fora da sala. Só serve se os testes existirem antes da mudança, e alguém precisa verificar isso.

**A ordem das conversas.** Zoraide primeiro, em particular, antes de qualquer tabela no grupo. "Você revisou 96 de 120" é um reconhecimento e um pedido de ajuda, e a frase dela soa mais a cansaço do que a ameaça. Depois Iracema, para ler com ela as sete rodadas e separar defeito de gosto. Hermes, por último, já com uma proposta que ele possa levar.

**Perde pontos** quem compara 26 h com 7 h sem olhar a carga; quem trata 3 em 96 contra 4 em 24 como prova; quem responde à frase de Zoraide ao pé da letra; quem não dá nenhuma palavra a Iracema; e quem não diz quem paga se a aposta der errado.
:::

## Um estudo pequeno que cabe em um mês
**Pergunta.** Uma frase dizendo por onde começar a leitura muda o que a revisão acha? **Método.** Prepare uma mudança com três arquivos parecidos e um defeito em cada um. Sorteie as pessoas em dois grupos: um recebe só a mudança, o outro recebe "comece por `repetidos.py`, na função `main`". Todas têm 20 minutos. **Dado.** Qual defeito cada pessoa achou, e em que ordem abriu os arquivos. **Tamanho.** Com 30 pessoas por grupo, só aparece com segurança uma diferença grande, da ordem da que Fregnan e colegas viram em um dos dois defeitos. Diga isso antes de começar. **Ameaças.** Quem sabe que está em um estudo lê com mais cuidado; o defeito do primeiro arquivo pode ser mais visível, então troque os defeitos de lugar em metade dos casos. **Ética.** Ninguém recebe nota, e os nomes não são guardados junto com os resultados.

# lembrar
## O que ainda está em discussão
::: debate Quem escreveu decide, ou quem mantém decide?
O guia do Google resolve o empate a favor de quem escreveu, se houver vários caminhos igualmente bons e isso for mostrado [@googlecr]. O argumento contrário é o de Osvaldo: quem escreve fica semanas, quem mantém fica anos, e "igualmente bom" costuma ser medido no dia da junção. As duas regras servem a situações diferentes. Dentro de uma função, quem escreveu. No contrato do comando, que alguém vai sustentar, o custo de manter entra na conta e precisa ser dito por quem o paga. O que não serve é descobrir a regra no meio da briga.
:::

::: debate Pesquisar pessoas em revisão de código vale a pena?
Deepika Badampudi, Michael Unterkalmsteiner e Ricardo Britto mapearam 244 estudos sobre revisão e perguntaram a profissionais o que importava. A opinião foi positiva para pesquisa sobre qualidade do produto e **negativa** para pesquisa sobre fatores humanos [@badampudi2023, resumo]. Vale levar a sério: talvez as perguntas estudadas não ajudem quem está no meio do trabalho. Também vale desconfiar: quem respondeu foi quem ficou na profissão. A opinião de quem saiu depois de uma revisão ruim não está nessa conta. Esta segunda leitura é da aula.
:::

::: aberto Juntar commits apaga crédito em que medida?
A documentação das ferramentas admite a perda de autoria, e sabemos que o registro automático deixa contribuições de fora. Não encontramos, nesta busca, um estudo que diga quantas pessoas somem do histórico por causa da junção em um commit só, nem se isso muda convites, promoções ou permanência. **Como investigar:** em projetos abertos que juntam assim, comparar os autores dos commits do pedido com os nomes na linha principal, antes e depois de um modelo de mensagem com coautoria. **Ameaça:** projetos que adotam o modelo já podiam cuidar melhor de crédito.
:::

::: aberto Mais gente na revisão ajuda ou atrasa?
Na dissertação de Eduardo Santos, na Universidade Federal do Rio Grande do Sul, revisões que envolviam mais times e mais cidades recebiam em geral mais contribuições de quem revisava, e demoravam mais para terminar [@santos2021, resumo]. As duas coisas são verdade ao mesmo tempo. No Google, a mediana é de uma pessoa revisando, com mudanças de 24 linhas [@sadowski2018, seção 5]. Falta saber quando a segunda opinião paga a espera que ela causa, e para quem.
:::

## Para a segunda-feira
- Escreva a tabela dos códigos de saída antes do código. Mostre a uma pessoa que vai usar o comando em um script e pergunte o que ela espera.
- Rode o seu comando com `| cat; echo $?` e veja o número sumir.
- Antes de responder a um comentário duro, faça uma pergunta sobre o cenário: "em que script isso quebraria?".
- Na terceira rodada sobre o mesmo ponto, converse, e escreva o resumo.
- Antes de juntar, liste o que as outras pessoas fizeram. Depois escreva a mensagem.
- Pergunte a quem tem menos permissão quantas vezes ela refez o trabalho neste mês por causa da espera.

## O que levar para uma entrevista
"Conte uma discordância técnica" é uma pergunta sobre método. Diga o que a outra pessoa protegia, o fato que mudou a conversa, o que você cedeu, o que ficou registrado e o que faria a decisão ser revista. Se apertarem com "e quem tinha razão?", responda como Tainá: "ele, sobre o relatório; eu, sobre a impressão; e a opção existe porque as duas coisas eram verdade".
