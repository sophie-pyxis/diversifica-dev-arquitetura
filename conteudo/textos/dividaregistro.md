# ideia
## Três respostas e uma propriedade do conjunto
Um desvio registrado é uma frase com três lacunas preenchidas: por quê, de quem, até quando. O que dá força à prática, porém, não é cada registro. É uma propriedade do conjunto.

::: definicao Registro íntegro
Sejam $F$ os lugares que hoje violam a regra e $D$ os lugares com desvio registrado. O registro está **íntegro** em uma data quando valem três condições:

1. **cobertura**: $F \subseteq D$, toda violação está explicada;
2. **sem sobras**: $D \subseteq F$, todo registro corresponde a uma violação que ainda existe;
3. **validade**: nenhum registro em $D$ passou do prazo.
:::

O programa principal da aula confere a primeira e a terceira. A segunda aparece no conserto da parte "Quebre de propósito". Sem ela, o registro só cresce, e um arquivo que ninguém consegue ler deixa de explicar o que quer que seja. Quando as três valem, a lista *é* a resposta para "onde este projeto foge das próprias regras?". Poucas equipes conseguem responder isso.

```svg alt="Dois círculos que se cruzam: à esquerda, o que viola a regra sem registro, que faz o teste falhar; no meio, o desvio explicado, cuja data se confere; à direita, o registro que sobrou e deve ser apagado" legenda="Três regiões, três ações. O registro está íntegro quando as duas pontas estão vazias e nenhuma data do meio venceu."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><circle cx="158" cy="124" r="93" fill="#43262a" fill-opacity=".75" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="242" cy="124" r="93" fill="#1f3a5f" fill-opacity=".6" stroke="#6aaeff" stroke-width="2.5"/><text x="110" y="20" font-size="15" text-anchor="middle" fill="#fb8b8b">viola a regra</text><text x="290" y="20" font-size="15" text-anchor="middle" fill="#6aaeff">tem registro</text><g font-size="15" text-anchor="middle" fill="#e6edf3"><text x="104" y="112">sem</text><text x="104" y="132">registro</text><text x="200" y="112">desvio</text><text x="200" y="132">explicado</text><text x="294" y="122">sobra</text></g><text x="104" y="152" font-size="15" text-anchor="middle" fill="#fb8b8b">falha</text><text x="200" y="152" font-size="15" text-anchor="middle" fill="#facc15">confira a data</text><text x="294" y="142" font-size="15" text-anchor="middle" fill="#6aaeff">apague</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">registro íntegro: só a parte do meio existe</text></svg>
```

## Duas espécies com o mesmo nome
A palavra "desvio" junta coisas que pedem tratamentos opostos.

A primeira espécie é **temporária**. A regra é boa para este caso, e hoje não dá para cumpri-la. O fornecedor muda em março. O desvio tem de acabar, e a data é a parte principal.

A segunda é **permanente**. A regra é boa em geral e errada para este caso. Um exemplo publicado: em um programa de controle de motor, a forma exigida por uma regra fazia o compilador gerar código lento demais, e não havia outro compilador viável. O desvio vale enquanto o produto existir.

As diretrizes MISRA, usadas em programas de veículos e outros sistemas críticos, foram feitas com a segunda espécie em mente. O registro pede a regra violada, as circunstâncias em que a violação é aceitável, a razão, o contexto e os cuidados exigidos [@misra2020, p. 12]. O exemplo citado vem do apêndice do documento, com quem propôs, quem aprovou e as datas das assinaturas [@misra2020, p. 26-28]. Nas partes que lemos não há campo para prazo. Não é descuido: a justificativa é técnica e não vence com o calendário.

| | Temporário | Permanente |
|---|---|---|
| a regra está | certa para o caso | errada para o caso |
| o registro responde | quando acaba? | em que condições vale? |
| o perigo | nunca acabar | servir de desculpa a casos parecidos |
| o teste confere | a data | o alcance |

Tratar uma pela outra dá errado dos dois lados. Um desvio permanente com prazo vira uma renovação vazia a cada noventa dias. Um temporário sem prazo vira permanente em silêncio. A pergunta que separa os dois é: *se nada mudar lá fora, a regra deveria valer aqui?*

## O que a norma de segurança pede
O catálogo de controles do NIST, agência de padrões dos Estados Unidos, trata do assunto em dois lugares. Um manda **identificar, documentar e aprovar** todo desvio das configurações estabelecidas [@nist2020, p. 103]. Outro manda manter um plano de ação com marcos para corrigir as fraquezas encontradas, e atualizá-lo com a frequência que a organização definir [@nist2020, p. 88]. São os dois lados da definição acima: a lista das exceções e o caminho de volta.

## Vizinhos
**Dívida técnica** é o custo; o desvio é o papel em que se aceita pagá-lo por um tempo. A conta está em [aula:divida].

**Registro de decisão** muda a regra ou cria uma. O desvio deixa a regra de pé e abre uma porta com hora para fechar. Quando a porta não fecha, o caminho é uma decisão nova, assunto de [aula:adr] e [aula:adrvivo].

**Comentário no código** explica a quem já está lendo aquela linha. Não avisa ninguém.

# imagine
A placa do andaime acerta em ficar no lugar, à vista de quem passa. Um registro guardado em um sistema que ninguém abre seria uma placa na gaveta da prefeitura.

Ela esconde o fiscal. A data só vale porque alguém volta. Se o fiscal parar de passar, a placa vencida vira decoração, e as pessoas aprendem que placas vencidas não significam nada. No programa, o fiscal é o teste.

E ela esconde quem assina. Na rua, quem quer o andaime não é quem autoriza. Em um projeto, muitas vezes é a mesma pessoa, com a mesma pressa. A parte "Quebre de propósito" mostra o que isso já custou.

# preveja
## "Depois a gente volta" é uma previsão, e dá para conferir
Quem escreve "temporário" em um comentário está prevendo. Vários estudos mediram o acerto, e à primeira vista eles brigam.

::: debate A dívida admitida em comentários é paga?
**Pouco.** Aniket Potdar e Emad Shihab, em quatro projetos, acharam que só de 26,3% a 63,5% dela foi removida [@potdar2014].

**Quase toda.** Everton Maldonado e colegas, em cinco projetos e com um classificador no lugar de uma lista de expressões, acharam de 40,5% a 90,6%, com mediana de 76,7% [@maldonado2017, p. 5-6].

**Removida não quer dizer paga.** Rungroj Maipradit e colegas releram, um a um, uma amostra dessas remoções. Em 58% delas, o problema descrito não tinha sido resolvido: o comentário saiu, muitas vezes junto com o código em volta [@maipradit2019, p. 9]. Fiorella Zampetti e colegas já tinham achado de 20% a 50% de remoções acidentais, quando se apaga a classe ou o método inteiro [@zampetti2018].
:::

Os dois primeiros contam comentários que sumiram. O terceiro e o quarto perguntam por que sumiram. Se três quartos somem e mais da metade das remoções não conserta, a parte *paga* fica perto de um terço. Esta última conta é da aula. Ela mistura amostras parecidas, mas não iguais, e serve como ordem de grandeza.

A consequência prática está no teste. Contar registros que desapareceram não mede sucesso. Quando um desvio sair da lista, a pergunta é se a **violação** saiu também, e é isso que a condição de cobertura confere: se o arquivo continua fora da regra e o registro sumiu, o teste falha.

## Escrever bem ajuda na velocidade, e menos do que se espera no resultado
Haoye Wang e colegas leram 2.863 comentários do tipo "a fazer" em projetos Java conhecidos e julgaram 46,7% de baixa qualidade: vagos, sem informação ou inúteis para quem lê [@wang2024todo, p. 1]. Os claros foram resolvidos em 99 dias, em média, contra 235 dos ruins. Mas a *proporção* resolvida quase não mudou, 15,7% contra 13,2%, uma diferença sem significância estatística [@wang2024todo, p. 20-21].

Um bom motivo, então, ajuda quem for consertar. Não faz ninguém ir consertar. É um argumento a favor do prazo: o texto serve à pessoa que chegou, e a data é o que a traz.

## Calar um aviso raramente é corrigir um engano da ferramenta
Muita gente supõe que quem silencia um aviso de análise estática está lidando com um alarme falso. Georgios Liargkovas e colegas classificaram à mão amostras de silenciamentos em projetos Java. Alarmes falsos foram 4% a 5%. De 27% a 34% eram problemas reais, deixados para depois [@liargkovas2023, p. 7]. O maior grupo, acima de 60%, foi de avisos que não pediam ação naquele contexto, como em código de teste.

As três situações pedem registros diferentes. O alarme falso pede conserto da ferramenta. O contexto errado pede ajuste da regra, uma vez só. O problema adiado pede motivo, dono e data. Uma linha que diz "ignorar" não conta qual das três era.

# rodar
## Quantos desvios uma equipe carrega
Suponha que apareçam $\lambda$ desvios novos por mês. Cada um dura até o prazo de $T$ meses. No vencimento, uma parte $r$ é renovada por mais $T$, e o resto é consertado. Quantos ficam abertos ao mesmo tempo?

O número de períodos que um desvio atravessa é, em média, $1 + r + r^2 + \dots = 1/(1-r)$, então ele vive $T/(1-r)$ meses. A lei de Little, de [aula:little], diz que a quantidade aberta é a taxa de chegada vezes o tempo de permanência:

$$ L = \frac{\lambda\,T}{1-r} $$

```python rodar
def abertos(meses, novos, prazo, renova):
    turmas, serie = {}, []
    for mes in range(meses + 1):
        vencem = turmas.pop(mes, 0) if prazo else 0
        entram = novos + vencem * renova
        fim = mes + prazo if prazo else "nunca"
        turmas[fim] = turmas.get(fim, 0) + entram
        serie.append(sum(turmas.values()))
    return serie


print("mês   sem prazo   prazo 3, metade renova   prazo 3, 9 em 10 renovam")
sem = abertos(48, novos=2, prazo=None, renova=0)
metade = abertos(48, novos=2, prazo=3, renova=0.5)
quase = abertos(48, novos=2, prazo=3, renova=0.9)
for mes in [3, 12, 24, 48]:
    print(f"{mes:3} {sem[mes]:10.0f} {metade[mes]:20.1f} {quase[mes]:23.1f}")
```

Com 2 por mês, prazo de 3 e metade renovada, a lista para em 12. Sem prazo, ela nunca para: dois por mês, para sempre. A última coluna é a mais instrutiva. Com 9 em cada 10 renovados, o limite é 60, e nos primeiros dois anos a curva é difícil de distinguir da que não tem prazo.

```svg alt="Gráfico de linhas ao longo de 48 meses: sem prazo a pilha chega a 98; com 9 em 10 renovados chega a 49 e ainda sobe; com metade renovada estabiliza em 12" legenda="Desvios abertos ao mesmo tempo, com os números do programa. A linha cheia não tem prazo. As outras duas têm o mesmo prazo de três meses, e só muda a parte renovada."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M50 26V206H384" fill="none" stroke="#94a3b8" stroke-width="2.5"/><polyline points="50.0,202.5 56.8,199.0 63.6,195.5 70.4,192.0 77.2,188.5 84.0,185.0 90.8,181.5 97.6,178.0 104.4,174.5 111.2,171.0 118.0,167.5 124.8,164.0 131.6,160.5 138.4,157.0 145.2,153.5 152.0,150.0 158.8,146.5 165.6,143.0 172.4,139.5 179.2,136.0 186.0,132.5 192.8,129.0 199.6,125.5 206.4,122.0 213.2,118.5 220.0,115.0 226.8,111.5 233.6,108.0 240.4,104.5 247.2,101.0 254.0,97.5 260.8,94.0 267.6,90.5 274.4,87.0 281.2,83.5 288.0,80.0 294.8,76.5 301.6,73.0 308.4,69.5 315.2,66.0 322.0,62.5 328.8,59.0 335.6,55.5 342.4,52.0 349.2,48.5 356.0,45.0 362.8,41.5 369.6,38.0 376.4,34.5" fill="none" stroke="#fb8b8b" stroke-width="3"/><polyline points="50.0,202.5 56.8,199.0 63.6,195.5 70.4,192.3 77.2,189.2 84.0,186.1 90.8,183.2 97.6,180.4 104.4,177.5 111.2,175.0 118.0,172.4 124.8,169.9 131.6,167.6 138.4,165.3 145.2,163.0 152.0,160.9 158.8,158.9 165.6,156.8 172.4,154.9 179.2,153.1 186.0,151.2 192.8,149.5 199.6,147.9 206.4,146.2 213.2,144.7 220.0,143.2 226.8,141.7 233.6,140.3 240.4,139.0 247.2,137.6 254.0,136.4 260.8,135.2 267.6,134.0 274.4,132.9 281.2,131.8 288.0,130.7 294.8,129.7 301.6,128.7 308.4,127.7 315.2,126.8 322.0,125.9 328.8,125.0 335.6,124.2 342.4,123.4 349.2,122.6 356.0,121.9 362.8,121.2 369.6,120.5 376.4,119.8" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="3 5"/><polyline points="50.0,202.5 56.8,199.0 63.6,195.5 70.4,193.8 77.2,192.0 84.0,190.2 90.8,189.4 97.6,188.5 104.4,187.6 111.2,187.2 118.0,186.8 124.8,186.3 131.6,186.1 138.4,185.9 145.2,185.7 152.0,185.5 158.8,185.4 165.6,185.3 172.4,185.3 179.2,185.2 186.0,185.2 192.8,185.1 199.6,185.1 206.4,185.1 213.2,185.1 220.0,185.1 226.8,185.0 233.6,185.0 240.4,185.0 247.2,185.0 254.0,185.0 260.8,185.0 267.6,185.0 274.4,185.0 281.2,185.0 288.0,185.0 294.8,185.0 301.6,185.0 308.4,185.0 315.2,185.0 322.0,185.0 328.8,185.0 335.6,185.0 342.4,185.0 349.2,185.0 356.0,185.0 362.8,185.0 369.6,185.0 376.4,185.0" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="9 5"/><g font-size="15" fill="#e6edf3" text-anchor="end"><text x="42" y="190">12</text><text x="42" y="40">98</text><text x="42" y="125">49</text></g><text x="376" y="225" font-size="15" text-anchor="middle" fill="#e6edf3">48</text><text x="216" y="246" font-size="15" text-anchor="middle" fill="#94a3b8">meses</text><text x="274" y="66" font-size="15" text-anchor="end" fill="#fb8b8b">sem prazo</text><text x="376" y="154" font-size="15" text-anchor="end" fill="#facc15">9 em 10 renovam</text><text x="376" y="201" font-size="15" text-anchor="end" fill="#34d399">metade renova: para em 12</text></svg>
```

A fórmula ordena os esforços. Cortar o prazo pela metade corta a lista pela metade, *se* a parte renovada não mudar. Com menos tempo para consertar, ela tende a subir. Baixar a renovação de 90% para 80% também corta a lista pela metade, e corta junto o número de vencimentos por mês, que é $\lambda/(1-r)$. **O que controla a pilha é o que acontece no vencimento**, e não o tamanho do prazo.

## De onde sai um prazo de noventa dias
O limite de 90 dias do desafio parece costume. Dá para derivar um número parecido.

Prazo curto custa revisões. Prazo longo custa desvios que continuam abertos depois de o motivo ter acabado, sem ninguém notar. Seja $R$ o custo de uma revisão, $h$ o atrito por mês de um desvio sem motivo, e $m$ o tempo médio até o motivo desaparecer. Começando com um motivo vivo, o tempo médio à toa em um prazo $T$ é $T - m(1 - e^{-T/m})$. Quando $T$ é pequeno diante de $m$, isso vale cerca de $T^2/(2m)$, e o custo por mês fica

$$ \frac{R}{T} + \frac{h\,T}{2m} \quad\Rightarrow\quad T^* \approx \sqrt{\frac{2\,R\,m}{h}} $$

É a mesma forma do intervalo de limpeza de [aula:divida]: um custo que se dilui contra outro que cresce. Com números inventados, meio dia por revisão e um dia por mês de atrito:

```python rodar
from math import exp, sqrt


def custo_por_mes(prazo, revisar, atrito, some_em):
    a_toa = prazo - some_em * (1 - exp(-prazo / some_em))
    return (revisar + atrito * a_toa) / prazo


def melhor_prazo(some_em):
    prazos = [p / 10 for p in range(5, 241)]
    return min(prazos, key=lambda p: custo_por_mes(p, revisar, atrito, some_em))


revisar, atrito = 0.5, 1
print("motivo some em  melhor prazo  conta")
for some_em in [3, 12, 48]:
    melhor = melhor_prazo(some_em)
    conta = sqrt(2 * revisar * some_em / atrito)
    print(f"{some_em:7} meses {melhor:9.1f} meses {conta:6.1f}")
```

Para motivos que duram um ano, sai um prazo de três a quatro meses. O número importa menos que a raiz quadrada. Um motivo que dura quatro vezes mais pede um prazo só duas vezes maior. Um prazo único de 90 dias para tudo é um compromisso aceitável, e é curto demais para um motivo que dura anos. Se o seu dura, volte à pergunta da parte "A ideia": talvez seja um desvio permanente.

## Com quantos começar: a catraca
Uma regra nova chega a um projeto antigo e acha 40 violações. Escrever 40 motivos em uma tarde produz 40 motivos ruins. Uma saída conhecida é congelar o número e só deixar que ele desça.

```python rodar
def conferir(contagem, limite):
    if contagem > limite:
        return f"{contagem}: falha, o limite era {limite}", limite
    if contagem < limite:
        return f"{contagem}: passa, o limite desce para {contagem}", contagem
    return f"{contagem}: passa", limite


limite = 40
for contagem in [40, 38, 39, 38, 31, 33]:
    recado, limite = conferir(contagem, limite)
    print(recado)
```

A catraca garante uma coisa por construção: a sequência de limites nunca sobe. Se cada pessoa que mexe em um arquivo antigo o conserta, o número cai sem projeto especial.

Ela tem um ponto cego, perto do que se vê na terceira linha. Quem consertou dois e criou um novo teria passado, porque só o total é olhado. O novo entrou sem explicação. Por isso a catraca serve para o estoque *antigo*, e o registro com motivo, dono e data serve para o que nasce a partir de hoje. As duas listas ficam separadas.

## O dia em que o teste falha sozinho
Um teste que depende da data tem um custo que a aula já nomeou: ele pode falhar em um dia sem mudança. Há dois efeitos piores. Uma correção urgente fica presa por um prazo que não tem nada a ver com ela. E quem voltar a uma versão antiga do código não consegue mais aprová-la, porque para ela todos os prazos já venceram.

Uma divisão resolve os dois. No caminho de cada mudança, confira **cobertura e sobras**, que dependem só do código. Em uma tarefa diária, confira a **validade**, que depende do relógio, e faça-a abrir uma pendência para o dono. O prazo continua com dentes se a pendência impedir a próxima versão *planejada*, e não o conserto de uma falha às três da manhã. A função da aula já permite isso, porque recebe a data de fora.

# linhas
## O alcance do registro é parte da promessa
A linha 4 registra `importar.py`, um arquivo. Seria mais curto registrar a pasta. O que se perde?

```python rodar
from fnmatch import fnmatch


def sem_registro(fora, registros):
    return [a for a in fora if not any(fnmatch(a, r) for r in registros)]


janeiro = ["legado/importar.py", "legado/exportar.py"]
junho = ["legado/importar.py", "legado/cobrar.py", "legado/avisar.py"]
largo = ["legado/*"]
justo = ["legado/importar.py", "legado/exportar.py"]

for nome, registros in [("largo", largo), ("justo", justo)]:
    print(nome, "janeiro:", sem_registro(janeiro, registros))
    print(nome, "junho:  ", sem_registro(junho, registros))
print("sobrando em junho:", [r for r in justo if r not in junho])
```

Com o registro largo, janeiro e junho parecem iguais. Entre um e outro nasceram duas violações novas, e o teste não disse nada: o motivo escrito para dois arquivos passou a cobrir outros dois, que ninguém avaliou. O registro justo acusa os novos e ainda mostra o que sobrou.

::: teorema Um registro por lugar não esconde violação nova
Suponha que cada registro nomeie um único lugar, e que o teste falhe quando $F \not\subseteq D$. Se em um instante o teste passa e depois surge uma violação em um lugar que não estava em $F$ nem em $D$, o teste falha até que alguém a registre ou a conserte.
:::

::: demonstracao
Seja $x$ o lugar novo. Depois da mudança, $x \in F$. Como cada registro nomeia um lugar só, e nenhum nomeia $x$, temos $x \notin D$. Logo $F \not\subseteq D$, e o teste falha. A situação só muda se $x$ sair de $F$, que é o conserto, ou entrar em $D$, que é o registro.
:::

A hipótese do lugar único é a que se abandona primeiro, por cansaço. Nas amostras de Liargkovas e colegas, o alcance mais comum das exclusões feitas em arquivo de configuração era uma classe inteira [@liargkovas2023, p. 6]. A MISRA aceita um registro para muitos lugares, com uma exigência: uma lista ou uma marca única que permita achar *cada* ocorrência [@misra2020, p. 12]. O motivo pode ser um só. O alcance tem de ser enumerável.

O teorema também tem um limite que vale dizer. "Lugar" no programa é um arquivo. Uma segunda violação dentro de `importar.py` passa sem aviso. Quanto menor o lugar, mais o registro protege, e mais ele quebra quando o código muda de linha.

## Esperar uma data ou esperar um fato?
O fornecedor da aula muda em março. E se mudar em fevereiro? Um desvio que espera algo tem dois fins possíveis, e a data é o menos informativo.

Maipradit e colegas procuraram comentários desse tipo, "remover quando tal coisa existir". Foram 5% da amostra. Eles mostraram que a condição pode ser reconhecida automaticamente em boa parte dos casos, o que permitiria avisar quando o conserto já é possível [@maipradit2019, p. 3 e 9]. Se o próprio registro guarda a condição de modo que um programa a entenda, nem é preciso adivinhar.

```python rodar
from datetime import date


def versao(texto):
    return tuple(int(parte) for parte in texto.split("."))


def situacao(desvio, hoje, instaladas):
    peca, minima = desvio["espera"]
    if versao(instaladas[peca]) >= versao(minima):
        return "pronto para consertar"
    return "venceu" if hoje > desvio["ate"] else "aguardando"


desvio = {"espera": ("leitor-xml", "2.10"), "ate": date(2027, 3, 31)}
momentos = [
    (date(2027, 1, 15), "2.9"),
    (date(2027, 2, 10), "2.10"),
    (date(2027, 4, 1), "2.9"),
]
for hoje, instalada in momentos:
    print(hoje, instalada, "->", situacao(desvio, hoje, {"leitor-xml": instalada}))
```

A versão 2.10 chegou em fevereiro, e o registro avisou com sete semanas de folga. Se ela não chegar, a data ainda cobra. A regra é **a condição ou o prazo, o que vier primeiro**. Só a condição não serve: o que se espera pode nunca acontecer, e então ninguém é chamado.

Repare na função `versao`. Comparar os textos `"2.10"` e `"2.9"` daria a ordem errada, porque texto se compara letra a letra. É um erro clássico, e aqui ele esconderia para sempre que a espera acabou.

## Quem pede não é quem aprova
O campo `dono` diz quem responde pelo desvio. Falta dizer quem o aceitou. A MISRA exige o consentimento de uma autoridade técnica designada e lista o que não vale como razão. A primeira da lista é a conveniência de quem programa [@misra2020, p. 13]. No exemplo do apêndice, quem propõe e quem aprova são pessoas diferentes, com um mês entre as assinaturas [@misra2020, p. 26].

A mesma norma separa as regras em três classes. As *obrigatórias* não aceitam desvio nenhum. As *exigidas* aceitam, com registro. As *aconselháveis* podem ser violadas sem registro, desde que a violação seja identificada [@misra2020, p. 15]. Essa classificação poupa muita discussão. Um projeto que decide, com calma, quais regras nunca têm exceção não precisa decidir isso na véspera de uma entrega.

## "Assina por mim": o desvio pedido por quem manda
A regra das duas assinaturas funciona bem entre colegas. Ela é testada de verdade quando quem pede é o chefe de quem escreveria o registro. A cena é composta e fictícia, com números inventados.

Um jornal tem uma regra: nenhum número de votação chega à primeira página sem passar pelo serviço de conferência, que compara com a fonte oficial e leva 40 segundos. Na quinta-feira antes da eleição, Heitor, o editor executivo, para na mesa de Samira, que lidera a equipe. "No domingo eu quero caminho direto. Na última, o concorrente deu dois minutos antes." Samira responde que isso é um desvio e precisa de registro. Ele já está saindo: "escreve qualquer coisa e assina por mim".

### O que está em jogo para cada um
Heitor responde pela audiência da noite, e os anúncios de domingo já foram vendidos. Ele viu a equipe perder uma corrida por causa de 40 segundos que ninguém lhe explicou.

Samira pensa no erro. Um número trocado na primeira página, em noite de eleição, vira imagem que circula por anos. E ela sabe quem estará com o dedo no botão: Lauro, o editor de plantão, que não foi consultado.

Lauro é o único que vai trabalhar **dentro** do desvio. Se der certo, foi agilidade do jornal. Se der errado, foi ele.

### Quem fura a regra pelo bem da empresa costuma pagar sozinho
Elizabeth Morrison estudou as quebras de regra feitas para ajudar: trabalhar com mais eficiência, socorrer um colega, atender bem um cliente. Em um experimento com cenários, elas foram mais prováveis com autonomia, com colegas que faziam o mesmo e em pessoas mais dispostas ao risco [@morrison2006]. Jason Dahling e colegas mediram como essas pessoas são avaliadas. Quem mais quebrava regras com boa intenção recebia notas de desempenho **piores**, tanto da chefia quanto dos pares [@dahling2010]. Lemos os dois resumos. É uma associação, e o caminho pode ser outro: talvez quem trabalha pior quebre mais regras.

Mesmo com essa dúvida, a direção interessa a Lauro. A intenção de ajudar não garantiu boa nota. Um registro com o nome de quem decidiu protege quem executa. Ele também protege Heitor, porque diz o que ele autorizou, e que não foi mais do que isso.

| Resposta de Samira | Ganha | Perde |
|---|---|---|
| "Não pode, é a regra" | a regra intacta até domingo | a conversa: Heitor pede a outra pessoa, que faz |
| Fazer e não contar | a paz de quinta | Lauro, se algo falhar, e a regra na segunda-feira |
| Registrar um desvio estreito, com o nome dele | um limite que se pode conferir | a sexta dela, e um pouco da boa vontade do chefe |

Ela escreve cinco linhas e leva a ele. **Onde:** só o quadro de apuração, e não o resto da página. **Quando:** domingo, das 17h à meia-noite, e o caminho se fecha sozinho. **Por quê:** o concorrente publicou dois minutos antes. **Cuidado:** uma segunda pessoa lê cada número com Lauro, e o quadro traz o aviso "em conferência". **Quem aceita o risco:** Heitor.

Ele lê e reclama do aviso, que "parece insegurança". Samira oferece uma troca: sem o aviso, ficam os 40 segundos. Heitor pensa, mantém o aviso e assina. A palavra "qualquer coisa" some da conversa quando há uma linha com o nome dele.

No domingo saem 46 atualizações, e uma delas está errada por três minutos. Na segunda, Heitor quer deixar o caminho aberto: "funcionou". A próxima parte mostra essa mesma leitura em uma escala incomparavelmente maior. Samira não renova. Ela mostra onde foram os 40 segundos: 28 eram uma espera fixa, escrita anos antes para uma fonte lenta que nem existe mais. Sem ela, a conferência leva 12. A regra continua, e o motivo para furá-la quase some.

O custo não some. Foram sete horas de duas pessoas, uma sexta perdida e um número errado no ar. E Samira engole uma verdade incômoda: a equipe dela conhecia a demora e nunca a mediu, até alguém importante querer passar por fora.

::: exercicio Responda ao "assina por mim"
Seu chefe pede uma exceção no corredor e diz para você assinar no lugar dele. Escreva a mensagem que manda em seguida, em até cinco frases.
:::
::: solucao
Uma versão: "Heitor, dá para abrir o caminho no domingo, das 17h à meia-noite, só no quadro de apuração. O risco é um número errado no ar sem conferência, e quem estará no botão é o Lauro. Escrevi o registro em cinco linhas, e o aceite precisa ser seu, porque eu não posso assumir isso no seu lugar. Se preferir não assinar, mantemos os 40 segundos, e eu procuro onde reduzi-los. Consegue responder até as 15h, para dar tempo de testar?"

**Correção, de 0 a 5.** Diz o que é possível, com lugar e hora para acabar (1). Nomeia o risco e quem estará exposto (1). Devolve a assinatura sem acusar (2). Oferece uma saída se a resposta for não (1). Perde ponto quem ameaça com o registro. Se o pedido for ilegal ou esconder um erro, o caminho é o canal formal da empresa, e não um desvio bem escrito.
:::

**Um degrau acima.** Uma principal lê todo pedido de atalho vindo de cima como uma medida que faltava: a regra custa caro para alguém, e ninguém tinha contado quanto. Uma diretora se lembra de ter elogiado, no ano anterior, quem "resolveu sem burocracia" na noite do vazamento de um documento. O elogio foi público. A equipe entendeu qual regra valia de fato.

# quebre
## Três mil exceções com assinatura
A lista de nomes sem data parece um descuido de equipe pequena. Uma das organizações de engenharia mais conhecidas do mundo chegou ao mesmo lugar por outro caminho.

Em 2003, o ônibus espacial Columbia se desfez na volta à Terra, e as sete pessoas a bordo morreram. A comissão que investigou o acidente olhou, entre muitas outras coisas, o sistema de exceções. Havia 3.233 dispensas para componentes cuja falha levaria à perda da nave e da tripulação. Mais de 36% delas **não eram revistas havia dez anos** [@caib2003, p. 189].

Cada uma tinha passado por um processo. Tinha motivo e assinatura. Faltava alguém voltar.

## Como o desvio vira o normal
O relatório usa um conceito da socióloga Diane Vaughan, a **normalização do desvio**. O projeto não previa que a espuma do tanque se soltasse. Quando aconteceu e nada de grave se seguiu, a análise concluiu que dava para tolerar. Essa primeira decisão virou precedente. Os episódios seguintes deixaram de ser sinal de perigo e passaram a ser prova de que estava tudo dentro do esperado, e o limite do aceitável foi se alargando [@caib2003, p. 196]. O mesmo desenho tinha aparecido antes da perda da Challenger, em 1986, com outra peça.

O mecanismo não precisa de má-fé. John Banja descreveu em hospitais as frases que o sustentam: a regra é boba e atrasa; eu não sabia dela; estou quebrando a regra pelo bem do paciente; ela não se aplica a mim; ninguém tem coragem de falar [@banja2010]. Ele conta de enfermeiras que trocavam senhas entre si para não interromper a colega que deveria testemunhar um descarte. Cada troca era razoável. Juntas, elas acabaram com o controle.

::: limite O que se pode levar disso para um projeto de software
Um ônibus espacial não é um arquivo com `print`. A comparação não diz que exceções pequenas levam a desastres. Ela mostra um mecanismo: **a ausência de consequência é lida como prova de segurança**. Um registro interrompe essa leitura em um ponto só, o vencimento, ao obrigar alguém a responder de novo por que aquilo é aceitável. Que isso reduza acidentes em software é uma inferência da aula, e não um resultado medido.
:::

## O teste passa, e o processo está quebrado
Os defeitos a seguir convivem com um painel verde.

**A renovação automática.** O prazo vence, alguém muda 2027 para 2028 e segue. O motivo é o mesmo texto. Uma regra que ajuda: renovar exige um motivo *novo*, ou uma frase dizendo por que o antigo ainda vale. Conte as renovações no próprio registro.

**Quem aprova tem pressa.** No programa do ônibus espacial, a mesma direção respondia por prazo, custo, segurança e pelas dispensas dos requisitos. A comissão viu nisso uma falha de equilíbrio e recomendou uma autoridade técnica independente, a única com poder de conceder dispensas [@caib2003, p. 192-193]. Em um time de seis pessoas não há como criar um órgão. Dá para pedir que a segunda assinatura seja de alguém que não ganha nada com a entrega.

**O dono saiu.** "Falar com Noemi" não ajuda se ela mudou de empresa. Registre um papel ou um time ao lado do nome, e faça o teste recusar donos que não estão mais na lista de pessoas.

**O registro mora longe.** Laerte Xavier, em tese na UFMG, procurou ligações entre comentários de dívida no código e pendências abertas sobre dívida, em projetos que usavam os dois. Só 0,36% dos comentários citavam uma pendência [@xavier2022, p. 66]. Os dois sistemas correm separados. Se o registro ficar fora do projeto, a linha do código precisa trazer o número dele.

**Não havia processo.** Giulia Oliveira, em dissertação na UNESP, ouviu 18 pessoas de uma startup brasileira. Para 61%, a solução temporária era discutida com o time. Mesmo assim, 39% registravam a dívida raramente, e o motivo mais citado para não registrar foi a falta de um processo claro [@oliveira2026, p. 70-71]. A conversa existia. O papel, não. O grupo é pequeno e de uma empresa só, e o retrato é reconhecível.

## Quando registrar atrapalha
Um registro custa atenção de quem escreve, de quem aprova e de quem renova. Há três sinais de que a regra, e não o time, é o problema.

O primeiro é a *concentração*. Se metade dos desvios é da mesma regra, eles estão votando contra ela. Liargkovas e colegas viram algo assim nos avisos silenciados: poucos tipos concentram a maioria dos silenciamentos, e eles sugerem começar por melhorar esses [@liargkovas2023, p. 8].

O segundo é o *motivo repetido*. Quando o mesmo caso aparece pela quinta vez, escreva-o uma vez. A MISRA chama isso de permissão de desvio: um caso de uso aprovado de antemão, com requisitos, que os registros seguintes citam [@misra2020, p. 12-13]. O esforço de julgar é feito uma vez, com calma.

O terceiro é o *silêncio*. Um projeto com regras exigentes e nenhum desvio pode ser exemplar. Pode também ser um lugar onde se aprendeu a não contar. Pergunte antes de comemorar.

# agora
## Exercícios
::: exercicio Revise este registro
"Arquivo: `relatorios/*`. Motivo: legado. Dono: time. Até: 31/12/2099." Aponte os quatro defeitos e reescreva, inventando os fatos que faltam.
:::
::: solucao
O alcance é uma pasta, e vai cobrir arquivos que ainda não existem. "Legado" descreve a idade, e não o que impede de cumprir a regra. "Time" não diz qual nem quem. A data é uma forma educada de dizer nunca.

Uma versão melhor: "Arquivo: `relatorios/fechamento.py`. Motivo: a contadora lê a saída na tela até o novo painel entrar no ar. Dono: Ravi, time Financeiro. Aprovou: Lúcia, plataforma. Espera: painel versão 1.0. Até: 30/04/2027."
:::

::: exercicio Que tamanho terá a lista
Uma equipe cria 3 desvios por mês, com prazo de 2 meses, e renova 40%. Quantos ficam abertos? Ela quer no máximo 6. Compare duas mudanças: encurtar o prazo e renovar menos.
:::
::: solucao
$L = 3 \times 2 / (1 - 0{,}4) = 10$.

Encurtando o prazo com a mesma renovação: $3T/0{,}6 \le 6$ dá $T \le 1{,}2$ mês. Os vencimentos por mês são $\lambda/(1-r) = 5$, com qualquer prazo, porque cada desvio passa por $1/(1-r)$ vencimentos.

Renovando menos com o mesmo prazo: $6/(1-r) \le 6$ dá $r = 0$, ou seja, nenhuma renovação. É pedir demais. O caminho realista junta os dois, ou ataca $\lambda$: com 2 novos por mês, prazo de 2 e renovação de 30%, a lista fica em 5,7.
:::

::: exercicio Um teste que não atrapalha a madrugada
Divida as três condições do registro íntegro em dois testes: um que roda em toda mudança e outro que roda uma vez por dia. Justifique pela entrada de que cada condição depende. O que acontece ao rodar cada teste em uma versão de dois anos atrás?
:::
::: solucao
Cobertura e sobras dependem só do código e do registro, que estão na mesma versão. Vão no primeiro teste. Rodado em uma versão antiga, ele dá o mesmo resultado que deu na época.

A validade depende também do relógio. Vai no segundo, que olha só a versão atual. Rodado em uma versão antiga com a data de hoje, acusaria tudo como vencido, sem utilidade nenhuma. Rodado com a data daquela versão, responde uma pergunta boa: os prazos estavam em dia quando ela foi publicada?
:::

::: exercicio Temporário ou permanente
Classifique e diga o que o registro deve conter: (a) um módulo usa um algoritmo de resumo fraco para nomear arquivos temporários, e a regra proíbe esse algoritmo; (b) um serviço aceita uma versão antiga de criptografia porque um parceiro só troca o equipamento em agosto; (c) testes usam dados fixos no código, e a regra manda ler de configuração.
:::
::: solucao
(a) Permanente: a regra protege segredos, e ali não há segredo. O registro diz a condição, "só para nomes, nunca para senhas ou assinaturas", e o alcance, a função exata. (b) Temporário: motivo, dono, controle que reduz o risco enquanto isso, data em agosto. (c) Nenhum dos dois. A regra não foi escrita para testes. Mude o alcance dela uma vez, em vez de registrar cem desvios.
:::

::: exercicio Quantas renovações bastam? (nível de qualificação)
Você acredita que 10% das regras do projeto estão erradas para o caso em que são contestadas. Se a regra está errada, o desvio é renovado com probabilidade 0,9 a cada vencimento; se está certa, com probabilidade 0,3. Depois de $k$ renovações seguidas, qual é a probabilidade de a regra estar errada? A partir de que $k$ ela passa de metade? Generalize e discuta a hipótese mais frágil.
:::
::: solucao
Pela regra de Bayes, as chances a favor de "errada" começam em $0{,}1/0{,}9 = 1/9$ e, a cada renovação, são multiplicadas por $0{,}9/0{,}3 = 3$. Depois de $k$ renovações, valem $3^k/9 = 3^{k-2}$. A probabilidade é
$$ \Pr[\text{errada} \mid k] = \frac{3^{k-2}}{1 + 3^{k-2}} $$

Para $k = 0, 1, 2, 3$: 10%, 25%, 50%, 75%. Com duas renovações, a dúvida está empatada. Na terceira, o mais provável é que o problema seja a regra.

Em geral, se as chances iniciais são $c$ para 1 e a razão entre as duas probabilidades de renovar é $\rho$, passa-se da metade quando $c\,\rho^k > 1$, isto é, $k > -\ln c / \ln \rho$. Aqui $c = 1/9$ e $\rho = 3$, e a conta dá $k > 2$.

A hipótese frágil é a independência. Se todas as renovações foram feitas pela mesma pessoa apressada, a terceira não traz informação nova, e a conta exagera. O remédio é mudar quem avalia, e não aumentar $k$. Fica uma regra prática: **na terceira renovação, leve a regra à reunião, e não o desvio**. $\blacksquare$
:::

## Um roteiro de pesquisa que cabe em um semestre
**Pergunta.** Pôr uma data em um comentário de pendência aumenta a chance de ele ser *resolvido*, e não só removido?

**Dado.** Em projetos abertos com histórico longo, separe comentários de pendência com data ou condição explícita e comentários parecidos sem elas, do mesmo projeto e período.

**Método.** Siga cada um até sair ou até o fim do histórico, tratando os que ainda estão lá como observação incompleta, e não como fracasso. Para os que saíram, leia a mudança e classifique em resolvido ou apagado, com duas pessoas e medida de concordância. A distinção é a que Maipradit e colegas mostraram ser necessária.

**Ameaças.** Quem escreve datas já é mais cuidadoso. Comparar comentários da mesma pessoa reduz isso. Comentário com data é raro, e pode faltar amostra.

# lembrar
## Permitir com registro ou proibir de vez?
::: debate Dois modos de proteger uma regra
**Poucas dispensas.** A comissão do Columbia comparou a agência com o programa de segurança de submarinos da marinha americana. Lá, os requisitos são claros, alcançáveis e quase não admitem dispensa. Na agência, eram claros também, e mais facilmente dispensados [@caib2003, p. 183]. A lição é que uma regra com muitas portas deixa de ser uma parede.

**Dispensas bem-feitas.** A MISRA parte de que violações às vezes são inevitáveis, e que declarar conformidade só tem sentido quando elas passam por um processo claro [@misra2020, p. 12]. Quem proíbe tudo recebe violações escondidas.

As duas cabem juntas. *Alcançáveis* é a palavra que as une. Uma regra que dá para cumprir pode ser rígida. Uma que não dá vai ser furada, com ou sem papel. A classificação em obrigatórias, exigidas e aconselháveis põe cada regra em um dos regimes antes da pressão.
:::

## O que ainda está em aberto
::: aberto O registro muda o desfecho?
**Pergunta.** Equipes que registram exceções com prazo consertam mais do que as que só comentam? Há sinais a favor. Na tese de Xavier, dois times de uma empresa pública que passaram a documentar e planejar a dívida fecharam uma parte relevante dela [@xavier2022, p. 96-98]. São dois times, sem comparação. Não encontramos nesta busca um experimento que isole o efeito do *prazo*.

**Como investigar.** Sortear, entre times de uma organização, quais registros recebem data e quais recebem só motivo e dono. **Ameaça.** Os times conversam. **Mudaria a conclusão** achar que o motivo e o dono, sozinhos, dão o mesmo resultado.
:::

::: aberto Desvios admitidos por quem não escreveu o código
**Pergunta.** O que muda quando o trecho fora da regra veio de um assistente de código? Abdullah Al Mujahid e Mia Imran acharam 81 comentários, entre 6.540 que citavam essas ferramentas, em que a pessoa admitia uma pendência no código gerado: teste adiado, adaptação incompleta, compreensão limitada [@mujahid2026]. O número é pequeno e só alcança quem confessa.

**Como investigar.** Pedir motivo e dono também para esses trechos e comparar o tempo até o conserto. **Ameaça.** A origem do código nem sempre é declarada. A lacuna `dono` ganha peso: alguém precisa responder por algo que ninguém ali escreveu.
:::

::: aberto Quando muitos desvios pequenos somam um risco grande
**Pergunta.** Como avaliar o conjunto? Cada desvio é aprovado sozinho. A comissão do Columbia apontou que os episódios foram examinados um a um, o que os fazia parecer fracos [@caib2003, p. 196]. Dois desvios inofensivos podem se combinar.

**Como investigar.** Rever de tempos em tempos a lista inteira por componente, e não por data, e anotar os pares que se somam. **Ameaça.** O julgamento sobre combinações é de especialista, e difícil de repetir. É um problema antigo da engenharia de segurança, e não só de software.
:::

## O que levar daqui
Um desvio aceito é uma dívida com recibo. O recibo serve a três pessoas: a quem revisa hoje, a quem vai consertar e a quem, um dia, vai perguntar por que o projeto é assim.

O teste garante o que é mecânico: que nada fique sem registro, que nada sobre, que a data chame alguém. O que é humano fica com vocês: um motivo que convença, uma segunda assinatura sem pressa e a coragem de mudar a regra quando a mesma porta é aberta pela terceira vez.
