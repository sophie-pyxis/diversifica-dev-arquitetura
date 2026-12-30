# ideia
## Duas são técnicas, a terceira é um resultado
A primeira passada pôs mascarar, tokenizar e anonimizar lado a lado, como três ferramentas da mesma gaveta. Isso ajuda a começar e atrapalha logo depois. Mascarar e tokenizar são coisas que se **fazem** com um valor. Anonimizar é uma coisa que se **consegue**, ou não, com um conjunto de dados inteiro. Ninguém "aplica anonimização" como quem aplica um filtro. Aplica-se um tratamento e depois se verifica se o resultado é anônimo.

::: definicao Máscara, token e anonimato, nesta aula
Seja $x$ um valor que aponta para uma pessoa, como um número de inscrição.
- Uma **máscara** é uma função $m$ que apaga parte de $x$. O que sobra é o conjunto $m^{-1}(y)$ de todos os valores que dariam a mesma máscara $y$. O original continua guardado em algum lugar.
- Um **token** é um código $t(x)$ que substitui $x$. Existe uma informação separada, uma tabela ou uma chave, com a qual alguém volta de $t(x)$ para $x$ ou confere se um $x$ dado corresponde a $t(x)$.
- Um conjunto publicado é **anônimo para alguém** quando essa pessoa, com o que tem e com o que poderia razoavelmente obter, não consegue ligar nenhuma informação dele a um indivíduo.
:::

A definição é da aula. Repare que só a terceira cita um observador. A máscara e o token são os mesmos para todo mundo. O anonimato muda conforme quem olha, e muda com o tempo, porque o que se pode "razoavelmente obter" cresce a cada base nova que alguém publica.

Dela sai a pergunta que organiza o resto: **qual é o caminho de volta, quem pode percorrê-lo e quanto custa?**

| | Mascarar | Tokenizar | Anonimizar |
|---|---|---|---|
| O que muda | O que se vê do valor | O valor inteiro, trocado por um código | O conjunto: linhas somem, viram faixas ou viram totais |
| Caminho de volta | O original, que continua na base | A tabela ou a chave, guardada à parte | Não deveria existir; é o que se testa |
| O que ainda se pode ligar | A mesma pessoa em listas com a mesma máscara | A mesma pessoa em bases com o mesmo token | Pelo que sobrou nas outras colunas |
| Contra o que protege bem | Olhar de quem atende, foto da tela, papel na mesa | Cópia roubada da base de análise | Publicação para qualquer pessoa |
| Contra o que não protege | Quem lê a base ou a API | Quem tem a chave; quem reconhece a linha pelas outras colunas | Uma base futura; um grupo em que todos têm a mesma resposta |

## A lei brasileira olha para o resultado, e o resultado tem data
A LGPD chama de **dado anonimizado** o que se refere a alguém que não possa ser identificado, considerando os meios técnicos razoáveis e disponíveis **na ocasião** do tratamento [@lgpd, art. 5º, III]. Chama de **anonimização** o uso desses meios para que o dado perca a possibilidade de associação, direta ou indireta, a um indivíduo [@lgpd, art. 5º, XI]. O texto lido é o atualizado pela Câmara dos Deputados, em 29 de dezembro de 2026.

O art. 12 tira o dado anonimizado do alcance da lei, com duas portas de volta. A primeira é o processo **ter sido revertido** com meios próprios. A segunda é ele **poder ser revertido** com esforços razoáveis. O parágrafo 1º manda medir o razoável por fatores objetivos, como custo e tempo, de acordo com as tecnologias disponíveis [@lgpd, art. 12].

A **pseudonimização** aparece mais adiante, no artigo sobre estudos em saúde pública: o dado perde a possibilidade de associação, senão pelo uso de informação adicional mantida separadamente pelo controlador, em ambiente controlado e seguro [@lgpd, art. 13, § 4º]. É a descrição quase literal de um cofre de tokens. A lei não diz que o dado pseudonimizado escapa dela.

Três consequências para quem desenha:

1. "Anônimo" não é um atributo da coluna. É uma afirmação sobre um conjunto, em uma data, diante de certos meios. Quem afirma precisa mostrar a conta.
2. Quem guarda a tabela de tokens tem, por definição, meio próprio de voltar. Para essa organização, a base tokenizada é dado pessoal.
3. A máscara nem aparece na lei com esse nome. O estudo preliminar da ANPD a lista, ao lado da tokenização, entre as técnicas de **pseudonimização** [@anpdestudo2024, p. 22].

Fernanda Potiguara Carvalho, em dissertação na UnB, comparou o que a lei exige com os limites conhecidos da técnica. A conclusão é que a LGPD considerou poucos deles, e que faltam conceitos, procedimentos e parâmetros mais objetivos [@carvalho2021, p. 3]. Você verá a seguir o que a autoridade já publicou para preencher essa falta, e o que ainda não publicou.

## As mesmas palavras mudam de sentido na próxima sala
Boa parte das brigas sobre o assunto é de vocabulário. Vale chegar à reunião com esta tabela.

| Quem fala | Palavra | O que quer dizer |
|---|---|---|
| LGPD | Anonimização | O resultado: perder a associação com meios razoáveis [@lgpd, art. 5º, XI] |
| Guia da CGU e da ANPD, novembro de 2026 | Descaracterização | Termo guarda-chuva para anonimizar ou pseudonimizar; também o nome da máscara no CPF [@guiatransp2026, p. 47] |
| Setor de cartões | Tokenização | Trocar o número do cartão por um substituto; recuperar o número a partir do token não pode ser viável [@pci2011, p. 6] |
| Leis estaduais dos Estados Unidos | De-identification | Papel parecido com o da anonimização europeia, com definição que varia por estado [@gadotti2024] |
| Ciência da computação | De-identification | Uma família de técnicas que mantém uma linha por pessoa [@gadotti2024] |

A última diferença custa caro. Um fornecedor estrangeiro que promete dados *de-identified* pode estar dizendo "tirei os campos da lista" e não "ninguém chega à pessoa". Peça a definição, e não o adjetivo.

## Quatro vizinhos que pegam o nome emprestado
**Cifrar.** O dado cifrado volta inteiro para quem tem a chave. Protege o arquivo parado e o arquivo em trânsito. Quando o programa abre o dado para trabalhar, a proteção acabou naquele ponto. Cifrar o disco inteiro não impede ninguém com acesso à base de ler nomes.

**Apagar.** Quem elimina o registro resolve o caminho de volta naquele lugar. Faltam as cópias de segurança, os arquivos exportados e o parceiro que recebeu o dado no ano passado. Apagar o original também não torna anônima a base derivada que ficou: ela é julgada pelo que contém.

**Tarjar.** O guia da CGU e da ANPD descreve o tarjamento como ocultação **permanente**, que impede ver e recuperar [@guiatransp2026, p. 40]. A palavra importante é recuperar. Um retângulo preto desenhado por cima do texto de um arquivo digital pode deixar o texto embaixo, à espera de um copiar e colar. Teste a tarja selecionando o que ela cobre.

**Agregar.** Trocar linhas por totais elimina o registro individual, e é o caminho mais seguro dos quatro para publicar. Mesmo assim, uma soma de uma pessoa é o valor dela, e a diferença entre duas somas pode ser também. Os dois casos têm programa em [aula:trilhas].

Os quatro são úteis. O erro é usar um deles e escrever outro no relatório.

## Três épocas, três ideias de proteção
**Tirar o nome.** Até os anos 1990, a prática era remover os identificadores diretos. Andrea Gadotti e colegas lembram que o ataque contra isso é mais velho do que parece: ligar registros de duas bases foi proposto em 1959, e ficou famoso em 1997, quando Latanya Sweeney cruzou dados de um plano de saúde com uma lista de eleitores comprada e achou o prontuário do governador de Massachusetts [@gadotti2024].

**Esconder a pessoa em um grupo.** A resposta de Sweeney, com Pierangela Samarati, foi exigir que cada linha publicada fosse igual a pelo menos outras $k-1$ nas colunas que alguém de fora poderia conhecer [@samarati1998]. Nasceu o k-anonimato.

**Limitar o que a resposta revela.** Em 2006, Cynthia Dwork e colegas abandonaram a ideia de descrever a tabela publicada e passaram a descrever o **processo** que publica. A privacidade diferencial exige que a resposta seja quase tão provável com os seus dados quanto sem eles [@dwork2014, p. 17].

As duas primeiras perguntam "como a tabela ficou?". A terceira pergunta "o que muda se você sair?". A seção "Veja rodar" prova o que cada uma garante. A seção "Quebre de propósito" mostra onde cada uma falhou de verdade.

## O observador não precisa ser um estranho
O caso da corrida tem quatro observadores, e a proteção certa muda em cada um.

- **Yara**, que atende no balcão, precisa confirmar que fala com a pessoa certa. A máscara serve.
- **Otto**, que analisa as inscrições, precisa contar pessoas sem saber quem são. O token serve.
- **Nilza**, jornalista, quer saber a idade de quem corre. Um total serve.
- **A vizinha de Flora** conhece Flora. Contra ela, nem máscara nem token fazem nada, porque ela não usa o documento: usa o que viu na rua.

A quarta é a que costuma faltar na ata. O Comitê Europeu para a Proteção de Dados, em orientações postas em consulta em julho de 2026, faz dessa pergunta o ponto de partida: para quais entidades o dado deveria ser anônimo? E dá um exemplo que serve para qualquer página pública. Se o texto vai para a imprensa, o teste precisa considerar jornalistas investigativos, com habilidade acima da média [@edpb2026, p. 6-7]. É uma versão para consulta pública e vale para a Europa. Como roteiro de perguntas, atravessa o oceano bem. O que o tribunal europeu decidiu sobre quem recebe códigos sem a tabela está em [aula:lgpd].

## Por que quem publica tende a prometer demais
A escolha da técnica tem uma economia torta. O ganho de publicar mais detalhe fica com quem publica: elogio, artigo, parceria. O custo de uma pessoa reconhecida cai nela, meses depois, e raramente volta a quem decidiu, porque é difícil provar de que arquivo veio a informação. A economia chama isso de **externalidade**: um custo que não aparece na conta de quem o causa. A leitura é da aula.

Dela saem três previsões que você pode conferir no seu trabalho. A palavra "anonimizado" vai aparecer sem conta ao lado. O teste, quando existir, será feito por quem quer publicar. E a técnica escolhida será a que preserva mais detalhe entre as que têm nome respeitável. O comitê europeu chega perto do mesmo ponto pelo lado das palavras: quem trata dados não deveria usar "anônimo" ou "despersonalizado" se as pessoas ainda podem ser identificadas [@edpb2026, p. 15].

O remédio também é econômico: pôr o custo de volta em quem decide. Uma assinatura embaixo da frase do risco, uma segunda pessoa que tenta quebrar o arquivo e uma data de revisão fazem isso sem gastar com ferramenta.

## O que fica nas aulas vizinhas
Finalidade, necessidade e base legal estão em [aula:lgpd]. Os papéis de controlador e operador, em [aula:lgpdpapeis]. O filtro de linha e a máscara de coluna dentro do banco são assunto de [aula:mascara]. Guardar, trocar e perder a chave pertence a [aula:cripto]. O teste completo de volta à pessoa, com roteiro e registro, é a aula [aula:anonimo]. As medidas *k* e *l* de uma planilha foram apresentadas em [aula:hackathon], e o ruído em uma pesquisa de clima com cinco pessoas, em [aula:metricaspessoas]. Aqui o trabalho é escolher a técnica e escrever, em uma frase honesta, o risco que sobra.

# imagine
## As três fotos acertam no essencial e enganam em três pontos
A comparação com as fotos da oficina acerta o que mais importa: borrar, numerar e contar são operações diferentes, e a pergunta é o que ainda aponta para alguém. Ela engana em três lugares.

**A foto é uma só; o dado se repete.** O rosto borrado aparece em um cartaz. A máscara do número de inscrição aparece em todas as listas do ano. Duas listas com a mesma máscara podem ser postas lado a lado, e o que uma esconde a outra completa.

**A gaveta parece longe.** Na oficina, a lista de números fica em um móvel. Em um sistema, a tabela de tokens costuma morar no mesmo servidor, com o mesmo administrador e a mesma cópia de segurança da base que ela deveria proteger. Se quem leva a base leva também a gaveta, o token foi trabalho à toa.

**"Quarenta pessoas, metade iniciante" é um total sozinho.** Ninguém publica um total só. Publica-se o de maio e o de junho, por turma, por bairro, com a soma. Cada total parece inofensivo, e juntos eles formam um sistema de equações. A seção "Veja rodar" mostra uma publicação dupla em que cada parte cumpre a regra e o conjunto entrega a pessoa.

O que a imagem esconde de todo é **quem decide**. As pessoas fotografadas não escolheram a legenda. Quem escolhe a técnica está decidindo um risco em nome de quem vai carregá-lo.

# preveja
## "Sem nome, ninguém sabe quem é"
A previsão mais comum foi medida muitas vezes, e o resultado aponta sempre para o mesmo lado. Com poucas colunas banais, quase todo mundo fica sozinho.

| O que se conhece de fora | Quem fica único ou é reconhecido | Fonte |
|---|---|---|
| Data de nascimento, gênero e código postal de cinco dígitos | 87% da população dos Estados Unidos, provavelmente | [@sweeney2002, p. 2] |
| Quatro pontos de lugar e hora | 95% das pessoas em uma base de 1,5 milhão | [@demontjoye2013] |
| Quinze características demográficas | 99,98% das pessoas nos Estados Unidos, por um modelo | [@rocher2019] |
| Dia e mês de nascimento e código da escola | 30,92% dos estudantes no Censo Escolar brasileiro de 2018 | [@alvim2022, p. 389] |
| O mesmo, mais o ano de nascimento | 81,13% dos mesmos estudantes | [@alvim2022, p. 389] |

A segunda linha tem um detalhe que desfaz outra intuição. Os autores deixaram os dados mais grosseiros, no espaço e no tempo, para ver se as pessoas se misturavam. A unicidade cai devagar, aproximadamente com a potência 1/10 da resolução [@demontjoye2013]. Para reduzir a unicidade à metade seria preciso uma resolução cerca de mil vezes pior, porque $2^{10} = 1024$. Arredondar um pouco conforta quem publica e quase não muda quem é publicado.

## "Escondi quatro dígitos, então são dez mil possibilidades"
Essa parece aritmética, e não opinião. Só que números de documento costumam trazer **dígitos verificadores**, calculados a partir dos outros. No CPF, os dois últimos são desse tipo [@nery2021]. Quem esconde um dígito verificador não escondeu nada: ele se recalcula. A seção "Veja rodar" faz essa conta com um número inventado.

## "Com dez pessoas no grupo, está protegido"
A regra do grupo mínimo é boa contra uma pergunta, "qual destas linhas é a dela?", e muda contra outra, "o que ela respondeu?". Se as dez responderam igual, a segunda pergunta tem resposta certa sem que ninguém ache linha nenhuma. A parte curta já avisou. O que surpreende é o tamanho mínimo do estrago quando há **duas** publicações, cada uma com o seu grupo bem formado. Guarde o seu palpite: se maio deixa três respostas possíveis para uma pessoa, e junho deixa três, quantas sobram para quem lê os dois?

## "Com ruído, então não dá para confiar no número nem descobrir nada"
A privacidade diferencial sofre com o erro oposto: as pessoas imaginam demais ou de menos. Rachel Cummings, Gabriel Kaptchuk e Elissa Redmiles fizeram pesquisas com 2.424 pessoas, recrutadas em uma plataforma de tarefas pagas, mostrando descrições da técnica parecidas com as que empresas usam. As descrições formam expectativas de modo desordenado, e às vezes enganoso [@cummings2021, p. 1]. As expectativas ficaram mal alinhadas com as duas formas da técnica, a que confia em quem coleta e a que não confia, o que os autores leem como falta de um modelo mental coerente da coleta [@cummings2021, p. 15].

Escrever "protegemos seus dados com privacidade diferencial" na página da corrida, portanto, informa pouco. Uma frase útil diz contra quem e contra quê: "a tabela pública não permite saber se você participou; a nossa equipe continua vendo a sua ficha".

## "Aqui dentro não tem problema"
A última previsão ingênua é sobre lugar: o risco estaria na internet, e não na empresa. Só que é dentro da empresa que moram os meios próprios. A base de teste copiada da produção, o arquivo que Otto exportou para uma planilha, o registro de erros que grava o número inteiro quando algo falha: nenhum passou pela página pública, e todos têm mais gente olhando do que a equipe imagina.

E quem está dentro conhece as pessoas. Um token esconde o número de uma colega. Não esconde que só uma pessoa da equipe corre a prova de madrugada. O observador mais bem informado de todos costuma ter crachá.

## O erro de quem já conhece o assunto
Quem estudou os ataques famosos tende a prever que **toda** base cai. Os dados não dizem isso. Khaled El Emam e colegas revisaram os ataques publicados até 2010 e acharam só 14 que de fato reidentificaram pessoas. Em média, cerca de um quarto dos registros, mas com intervalo de 5% a 48%. Só 2 dos 14 atacaram dados preparados segundo algum padrão existente, e o único deles em saúde teve sucesso em 0,013% dos casos [@elemam2011].

Antes de comemorar, veja o rodapé. Em 2015 a revista publicou uma correção: faltava declarar que todos os autores prestavam consultoria em desidentificação e que o primeiro fundou uma empresa do ramo [@elemam2015]. Isso não torna falsos os números. Muda o cuidado com que se lê a conclusão. E a revisão para em 2010, antes dos dados de localização e dos modelos atuais.

As duas previsões extremas, "nada cai" e "tudo cai", dispensam a pessoa de fazer a conta. Vamos fazê-la.

# rodar
## Ficar sozinho é o normal, e isso se calcula
O programa da primeira passada achou uma pessoa sozinha em seis. Foi azar? A pergunta tem resposta exata.

::: teorema Quantas pessoas ficam sozinhas
Suponha $n$ pessoas distribuídas de modo independente entre $m$ combinações de colunas, e seja $p_j$ a chance da combinação $j$. A fração esperada de pessoas sozinhas na própria combinação é
$$ S = \sum_{j=1}^{m} p_j\,(1-p_j)^{n-1} $$
Se as combinações são igualmente prováveis, $S = (1 - 1/m)^{n-1} \approx e^{-n/m}$.
:::

::: demonstracao
Escolha uma pessoa. Ela cai na combinação $j$ com chance $p_j$. As outras $n-1$ não caem em $j$ com chance $(1-p_j)^{n-1}$, porque são independentes dela e entre si. Somando em $j$, vem a chance de essa pessoa ficar sozinha. A fração esperada é a média dessa chance entre as $n$ pessoas, que é a mesma para todas. No caso uniforme, $p_j = 1/m$ e a soma tem $m$ parcelas iguais.
:::

A fórmula tem uma leitura curta: o que decide é a razão entre **pessoas** e **combinações possíveis**. Cada coluna nova multiplica as combinações. As pessoas não se multiplicam junto. Com 5.000 inscritos, dez faixas de idade, três gêneros e cem começos de CEP há 3.000 combinações, e $e^{-5000/3000}$ dá 19% de pessoas sozinhas. Troque a faixa pelo ano de nascimento, com umas 60 opções, e são 18.000 combinações: 76%.

A hipótese de igualdade é otimista e pessimista ao mesmo tempo. Em dados reais, a maioria se amontoa nas combinações comuns e fica mais protegida que a média. Quem é raro fica sozinho quase sempre. A média esconde justamente a pessoa que a regra deveria proteger.

## Atrás da máscara cabem menos números do que parece
Pela mesma conta dá para medir uma máscara. O número de inscrição da corrida é inventado: oito dígitos e um verificador. A máscara esconde os três primeiros e o verificador. O programa conta quantos números completos cabem atrás dela, e depois quantas pessoas de uma lista ficam sozinhas com a máscara que têm.

```python rodar
import random
from collections import Counter


def digito(base):
    soma = sum(p * int(d) for p, d in enumerate(base, 2))
    return str(soma % 11 % 10)


def inscricao(sorte):
    base = f"{sorte.randrange(10**8):08d}"
    return base + digito(base)


def mascarar(numero):
    return "***" + numero[3:8] + "*"


def candidatos(mascara):
    bases = [f"{i:03d}{mascara[3:8]}" for i in range(1000)]
    return {b + digito(b) for b in bases}


def sozinhas(pessoas):
    sorte = random.Random(5)
    lista = {inscricao(sorte) for _ in range(pessoas)}
    grupos = Counter(mascarar(n) for n in lista)
    return sum(g == 1 for g in grupos.values()) / len(lista)


print("parecem:", 10**4, "números")
print("são:", len(candidatos("***41702*")), "números")
for pessoas in (200, 5_000, 50_000):
    print(f"lista de {pessoas}: {sozinhas(pessoas):.0%} sozinhas atrás da máscara")
```

Dois resultados, duas lições.

**Escondi quatro, contam três.** O verificador é função dos outros. Esconder uma informação que se calcula não esconde nada.

::: teorema O tamanho do esconderijo
Seja um número com $a$ dígitos livres e $v$ verificadores, calculados dos livres. Uma máscara que esconde $h$ dígitos livres e quaisquer verificadores tem exatamente $10^h$ números válidos atrás de si. Se ela esconde dígitos livres e deixa verificadores à vista, tem no máximo $10^h$, e cada verificador visível pode reduzir esse total.
:::

::: demonstracao
Cada escolha dos $h$ dígitos livres escondidos completa os $a$ dígitos livres e determina todos os verificadores. Escolhas diferentes dão números diferentes. Logo há $10^h$ candidatos. Um verificador visível acrescenta uma condição, e só sobram as escolhas que a cumprem.
:::

O CPF tem nove dígitos e dois verificadores calculados deles [@nery2021]. O formato usado pelo Poder Executivo federal, com os três primeiros e os dois últimos escondidos [@guiatransp2026, p. 47], esconde cinco posições e tem **mil** números atrás, e não cem mil.

**A mesma máscara protege ou aponta, conforme a lista.** Com 200 pessoas, todas ficam sozinhas. Com 50 mil, ainda são 61%. A conta do teorema confere: os cinco dígitos visíveis formam 100 mil combinações, e $e^{-50000/100000} = 0{,}61$. Em uma lista pequena, a máscara é um nome novo. Ela não diz quem é a pessoa, mas permite dizer "é a mesma da outra lista".

Isso condena a máscara do CPF? Não, e vale entender por quê. O guia publicado pela Controladoria-Geral da União e pela ANPD em novembro de 2026 diz para que ela serve: aparece **ao lado do nome completo**, para separar homônimos, e esconde dígitos para evitar que o número seja usado em fraude. Publica-se o mínimo necessário para a transparência [@guiatransp2026, p. 47]. A pessoa está identificada de propósito. A máscara protege o **número**, e não a identidade. Virou erro quando alguém tirou o nome, deixou a máscara e chamou a planilha de anônima.

```svg alt="Barras com a parte das pessoas que fica sozinha atrás da mesma máscara: 100% em uma lista de 200, 95% em uma de 5 mil e 61% em uma de 50 mil" legenda="A máscara é a mesma nas três listas. O que muda é a quantidade de gente com quem se confundir. Barra comprida quer dizer pouca proteção."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="200" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">sozinhas atrás da máscara</text><text x="14" y="62" font-size="15" text-anchor="start" fill="#e6edf3">lista de 200</text><rect x="14" y="68" width="320" height="18" rx="4" fill="#17202c"/><rect x="14" y="68" width="320.0" height="18" rx="4" fill="#fb8b8b"/><text x="388" y="83" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">100%</text><text x="14" y="118" font-size="15" text-anchor="start" fill="#e6edf3">lista de 5 mil</text><rect x="14" y="124" width="320" height="18" rx="4" fill="#17202c"/><rect x="14" y="124" width="304.0" height="18" rx="4" fill="#facc15"/><text x="388" y="139" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">95%</text><text x="14" y="174" font-size="15" text-anchor="start" fill="#e6edf3">lista de 50 mil</text><rect x="14" y="180" width="320" height="18" rx="4" fill="#17202c"/><rect x="14" y="180" width="195.20000000000002" height="18" rx="4" fill="#34d399"/><text x="388" y="195" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">61%</text></svg>
```

## O token fixo guarda o desenho, mesmo sem guardar o nome
Um token pode ser feito de vários jeitos, e a escolha define o que ele deixa escapar.

| Jeito | Como nasce | A mesma pessoa tem sempre o mesmo código? | Quem consegue voltar |
|---|---|---|---|
| Tabela | Um sorteio, anotado em uma tabela | Sim, se a tabela reaproveita | Quem lê a tabela |
| Função com chave | Resumo calculado com uma chave secreta | Sim | Quem tem a chave e uma lista de candidatos |
| Cifra que mantém o formato | Cifra o número em outro número do mesmo tamanho | Sim, com a mesma chave e o mesmo ajuste | Quem tem a chave |
| Sorteio por linha | Um código novo a cada linha, sem anotar | Não | Ninguém, pelo código |

Os três primeiros são **determinísticos**: mesma entrada, mesmo código. É o que permite contar inscrições por pessoa sem ver a pessoa. E é o que o próximo programa examina. A chave é sorteada na hora e não aparece em lugar nenhum.

```python rodar
import hashlib
import hmac
import secrets
from collections import Counter

bairros = ["Porto"] * 9 + ["Serra"] * 5 + ["Várzea"] * 3 + ["Ilha"] * 1


def token_fixo(valor, chave):
    return hmac.new(chave, valor.encode(), hashlib.sha256).hexdigest()[:8]


def ensaio():
    chave = secrets.token_bytes(32)
    fixos = [token_fixo(b, chave) for b in bairros]
    soltos = [secrets.token_hex(4) for b in bairros]
    return fixos, soltos


fixos, soltos = ensaio()
print("bairros:", sorted(Counter(bairros).values()))
print("token fixo:", sorted(Counter(fixos).values()))
print("token por linha:", len(set(soltos)), "diferentes")
```

::: teorema O histograma atravessa o token
Se $t$ é determinístico e não troca dois valores pelo mesmo código, a lista das contagens de $t(x_1), \dots, t(x_n)$ é igual à lista das contagens de $x_1, \dots, x_n$. Se as contagens reais são conhecidas e todas diferentes, cada código fica associado a um único valor.
:::

::: demonstracao
Como $t$ não junta valores, $t(x_i) = t(x_j)$ exatamente quando $x_i = x_j$. Então $t$ leva cada grupo de linhas iguais em um grupo do mesmo tamanho. As contagens coincidem. Se são todas diferentes, o código que aparece $c$ vezes só pode ser o do valor que aparece $c$ vezes.
:::

A chave não vazou, ninguém quebrou a criptografia, e o bairro com uma inscrição continua sendo o bairro com uma inscrição. O teorema vale para qualquer cifra determinística, por melhor que ela seja. A lição é de projeto: **tokenize o identificador, e não as colunas de poucos valores**. Bairro, faixa de idade e modalidade pedem agrupamento. E, quando ninguém precisa reencontrar a pessoa, prefira o código por linha, ou nenhum código.

## O que o k-anonimato garante, com todas as condições escritas
::: definicao k-anonimato
Escolha as colunas que alguém de fora poderia conhecer: os **quase-identificadores**. A tabela é k-anônima quando toda combinação de valores nessas colunas aparece em pelo menos $k$ linhas [@sweeney2002, p. 8].
:::

::: teorema A promessa do k
Suponha que quem ataca (1) sabe que a pessoa está na tabela, (2) conhece dela só os quase-identificadores escolhidos, e (3) não tem motivo para preferir uma linha a outra dentro do grupo. Em uma tabela k-anônima, a chance de ela apontar a linha certa é no máximo $1/k$.
:::

::: demonstracao
Pelas hipóteses (1) e (2), tudo o que se conclui é que a linha pertence ao grupo com aquela combinação. Pela definição, o grupo tem $g \ge k$ linhas. Pela hipótese (3), cada uma é igualmente provável, e a chance de acertar é $1/g \le 1/k$.
:::

O teorema é verdadeiro, e as três condições são o lugar onde ele quebra. A segunda depende de quem publicou ter adivinhado o que o mundo sabe. A terceira cai com qualquer informação a mais. E a conclusão fala da **linha**, e não do que está nela. A tabela pode ser perfeita e revelar tudo:

::: teorema Duas tabelas boas, uma pessoa exposta
Para qualquer $k \ge 2$ existem duas tabelas, cada uma k-anônima e com $k$ respostas diferentes em cada grupo, que juntas revelam com certeza a resposta de uma pessoa presente nas duas.
:::

::: demonstracao
Seja $r$ a resposta da pessoa. Na primeira tabela, ponha-a em um grupo com as respostas $r, a_2, \dots, a_k$. Na segunda, em um grupo com $r, b_2, \dots, b_k$, em que nenhum $b_i$ é igual a algum $a_j$. Cada grupo tem $k$ linhas e $k$ respostas diferentes. Quem conhece os quase-identificadores sabe em que grupo ela está em cada tabela. A resposta pertence aos dois conjuntos, e a interseção é $\{r\}$.
:::

O programa faz isso com $k = 3$. Uma corredora de 55 anos respondeu, em maio e em junho, a que horas treina. As duas tabelas usam faixas diferentes, e os dados são inventados.

```python rodar
maio = {
    ("40 a 59", "04"): {"tarde", "noite", "manhã"},
    ("60 ou mais", "04"): {"manhã", "tarde", "noite"},
}
junho = {
    ("50 a 69", "041"): {"noite", "madrugada", "almoço"},
    ("70 ou mais", "041"): {"manhã", "tarde", "almoço"},
}


def opcoes(tabela, grupo):
    return tabela[grupo]


em_maio = opcoes(maio, ("40 a 59", "04"))
em_junho = opcoes(junho, ("50 a 69", "041"))
print("só maio:", len(em_maio), "horários possíveis")
print("só junho:", len(em_junho), "horários possíveis")
print("as duas:", em_maio & em_junho)
```

Era a pergunta que ficou no ar. Três opções em maio, três em junho, uma sobrou. Srivatsava Ganta e colegas deram ao problema o nome de **ataque de composição** e o mediram em duas bases de censo. Com $k = 5$ nas duas publicações, cerca de 12% das pessoas de uma base e 60% das da outra tiveram o valor delicado revelado por completo [@ganta2008, p. 5]. O risco cai quando $k$ cresce, e a propriedade não some: juntar duas tabelas k-anônimas não dá uma tabela k-anônima.

```svg alt="Dois círculos que se cruzam. No de maio, tarde e manhã; no de junho, madrugada e almoço; na parte comum, apenas noite" legenda="Cada círculo é uma tabela que cumpre a regra. A parte comum é o que sabe quem leu as duas. Pergunte sempre o que já foi publicado antes."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><circle cx="145" cy="130" r="98" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="255" cy="130" r="98" fill="#17202c" fill-opacity="0.6" stroke="#c084fc" stroke-width="2.5"/><text x="110" y="24" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">maio</text><text x="290" y="24" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">junho</text><text x="97" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">tarde</text><text x="97" y="148" font-size="15" text-anchor="middle" fill="#e6edf3">manhã</text><text x="304" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">madrugada</text><text x="304" y="148" font-size="15" text-anchor="middle" fill="#e6edf3">almoço</text><text x="200" y="136" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">noite</text><text x="200" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">3 opções em cada uma, 1 nas duas</text></svg>
```

## O que a privacidade diferencial garante
A segunda época promete algo sobre a tabela. A terceira promete algo sobre o **processo**.

::: definicao Privacidade diferencial
Um processo aleatório $M$ é $\varepsilon$-diferencialmente privado se, para quaisquer duas bases $D$ e $D'$ que diferem nos dados de uma pessoa, e para qualquer conjunto $R$ de respostas,
$$ \Pr[M(D) \in R] \le e^{\varepsilon}\,\Pr[M(D') \in R] $$
O número $\varepsilon$, lido "épsilon", mede quanto a resposta pode mudar por causa de uma pessoa. Menor protege mais [@dwork2014, p. 17].
:::

Para uma contagem, uma pessoa muda o resultado em no máximo 1. Somar um ruído de Laplace com escala $1/\varepsilon$ cumpre a definição [@dwork2014, p. 32]. A prova cabe em uma linha: a densidade em $z$ é proporcional a $e^{-\varepsilon|z - c|}$, e trocar a contagem $c$ por $c \pm 1$ muda o expoente em no máximo $\varepsilon$.

O que isso significa para a pessoa? Significa um teto para a **mudança de opinião** de quem lê.

::: teorema Quanto alguém pode aprender sobre você
Suponha que alguém já conheça todas as linhas da base, menos a sua, e dê chance $q$ a um fato que só afeta a sua linha. Depois de ver qualquer resposta de $M$, as chances a favor desse fato, $q/(1-q)$, são multiplicadas por no máximo $e^{\varepsilon}$.
:::

::: demonstracao
Fixe as outras linhas. O fato ser verdadeiro ou falso dá duas bases $D$ e $D'$ que diferem em você. Pela regra de Bayes, as chances depois são as chances antes vezes $\Pr[M(D) = z]/\Pr[M(D') = z]$, com densidades no lugar de probabilidades quando $z$ é contínuo. Pela definição, a razão é no máximo $e^{\varepsilon}$. O valor das outras linhas não entrou na conta: o limite é o mesmo, quaisquer que sejam elas.
:::

Quem **não** conhece as outras linhas tem o mesmo limite quando elas são independentes do fato. Quando não são, a garantia enfraquece, e a segunda frase da próxima seção trata disso.

A tabela aplica o teorema a alguém que antes dava 10% de chance ao fato.

| $\varepsilon$ | No máximo, depois | Acerto máximo em um "sim ou não" que era 50% |
|---|---|---|
| 0,1 | 11% | 52% |
| 1 | 23% | 73% |
| $\ln 3 \approx 1{,}1$ | 25% | 75% |
| 5 | 94% | 99% |
| 10 | 99,96% | quase 100% |

Dwork e Smith argumentam que a escolha de $\varepsilon$ é uma questão social, mas que valores seguros não deveriam passar de $\ln 3$, como relata a revisão de Gadotti e colegas [@gadotti2024]. As últimas linhas mostram o outro lado: com $\varepsilon = 10$ o teorema continua verdadeiro e não promete quase nada.

O programa põe a promessa à prova. Alguém sabe que 40 pessoas responderam "sim", fora você, e tenta adivinhar a sua resposta pela contagem publicada. Sem ruído, acertaria sempre.

```python rodar
import math
import random


def laplace(sorte, escala):
    lado = 1 if sorte.random() < 0.5 else -1
    return lado * sorte.expovariate(1 / escala)


def acertos(eps, vezes, rodadas=4000):
    sorte = random.Random(11)
    certos = 0
    for _ in range(rodadas):
        resposta = sorte.randrange(2)
        contagem = 40 + resposta
        vistas = [contagem + laplace(sorte, 1 / eps) for _ in range(vezes)]
        palpite = sum(vistas) / vezes > 40.5
        certos += palpite == resposta
    return certos / rodadas


for eps, vezes in ((0.1, 1), (1, 1), (1, 10), (5, 1)):
    gasto = eps * vezes
    teto = 1 / (1 + math.exp(-gasto))
    print(f"eps {eps} x {vezes:2}: acerta {acertos(eps, vezes):.0%}, teto {teto:.0%}")
```

Compare a segunda e a terceira linhas. Com a mesma proteção por consulta, dez publicações levam o acerto de 69% a 88%, porque a média apaga o ruído. O teto sobe junto: as perdas se **somam**, e dez vezes 1 é 10. É a composição, a propriedade que faltava ao k-anonimato. Aqui ela existe, e tem preço: há um orçamento, e ele acaba.

```svg alt="Barras com o acerto máximo em uma pergunta de sim ou não: 52% com épsilon 0,1; 73% com 1; 75% com 1,1; 99% com 5; 50% é o acerto no cara ou coroa" legenda="A linha tracejada é o cara ou coroa. A distância até ela é o máximo que a publicação pode entregar sobre uma pessoa. Repare onde a barra encosta no fim."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">acerto máximo, por épsilon</text><text x="52" y="64" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">0,1</text><rect x="64" y="47" width="135.20000000000002" height="24" rx="4" fill="#34d399"/><text x="388" y="65" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">52%</text><text x="52" y="106" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">1</text><rect x="64" y="89" width="189.8" height="24" rx="4" fill="#facc15"/><text x="388" y="107" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">73%</text><text x="52" y="148" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">1,1</text><rect x="64" y="131" width="195.0" height="24" rx="4" fill="#facc15"/><text x="388" y="149" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">75%</text><text x="52" y="190" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">5</text><rect x="64" y="173" width="257.40000000000003" height="24" rx="4" fill="#fb8b8b"/><text x="388" y="191" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">99%</text><path d="M194 38V212" stroke="#e6edf3" stroke-width="2" stroke-dasharray="6 5"/><text x="194" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">50%: cara ou coroa</text></svg>
```

## O que a privacidade diferencial não garante
Cinco frases que ninguém deveria prometer em nome dela.

1. **"Nada será descoberto sobre você."** Se o estudo mostra que quem mora na serra treina cedo, quem sabe que você mora na serra aprende algo sobre você, tendo você participado ou não. O NIST resume: ela não impede inferências sobre um indivíduo, e sim as que dependem dos dados dele [@nist226, p. 10].
2. **"Vale para qualquer base."** Daniel Kifer e Ashwin Machanavajjhala mostram que o efeito de uma pessoa pode aparecer nas linhas de **outras**, como em uma rede de amigos ou quando já se publicaram totais exatos. Aí o ruído calibrado para uma linha protege menos do que parece [@kifer2011, p. 1-2]. Seis pessoas da mesma família na corrida são um caso.
3. **"É por pessoa."** Só se a conta foi feita por pessoa. Se a unidade é o treino, quem treina cem vezes pode ter uma perda total de até $100\,\varepsilon$. O NIST recomenda uma unidade ao menos do tamanho de uma pessoa [@nist226, p. 23].
4. **"O dado está protegido."** A resposta está. A base original continua inteira, com quem a guarda. A pirâmide do NIST põe controle de acesso e segurança na camada de baixo, da qual todas as outras dependem [@nist226, p. 4-5].
5. **"Usamos privacidade diferencial, então está bom."** Sem o valor de $\varepsilon$ e a unidade, a frase não diz nada. O NIST não recomenda um número, reconhece que a escolha é pesquisa em aberto e pede que o valor seja publicado [@nist226, p. 14].

# linhas
## A linha 12 do programa decide sem perguntar
`Counter(sem_nome)` conta combinações de idade e CEP. Quem escolheu essas duas colunas? A linha 11, que ninguém costuma revisar. Ela é a lista de **quase-identificadores**, e escolhê-la é afirmar algo sobre o mundo: "isto alguém de fora pode saber; o resto, não".

A afirmação envelhece. O tempo de chegada não estava na lista, porque a organização o considerava dado interno. No domingo, o placar da corrida mostrou os tempos ao vivo. Uma coluna que era segredo virou quase-identificador sem que nenhuma linha do código mudasse.

Gadotti e colegas põem essa fragilidade em primeiro lugar entre os limites do método: é muito difícil saber o que está ao alcance de quem ataca, e uma única coluna a mais costuma derrubar a proteção [@gadotti2024]. A defesa prática é inverter o ônus. Trate **toda** coluna como quase-identificador e escreva o motivo de cada exceção.

## O art. 12 lido como lista de provas
Cada expressão do artigo pede um papel na pasta do projeto. A tradução é da aula, e o enquadramento do seu caso é trabalho para o jurídico.

| No texto da lei | Pergunta para a equipe | Prova que se guarda |
|---|---|---|
| "for revertido" | Alguém já voltou à pessoa, mesmo por acidente? | Registro de incidentes e de testes |
| "meios próprios" | O que **nós** temos que permitiria voltar? | Lista de bases internas, tabelas de tokens, cópias de segurança |
| "esforços razoáveis" | Que caminho alguém tentaria primeiro? | O teste escrito, com quem tentou, por quanto tempo e com o quê |
| "custo e tempo" | Quanto custaria, em horas e em dinheiro? | A conta, com data |
| "tecnologias disponíveis" | O que mudou desde a última conta? | A data da próxima revisão |

A segunda linha é a mais esquecida. Apagar o nome da base de análise e manter a base de origem com o mesmo número de inscrição deixa o meio próprio intacto. Para a organização, nada foi anonimizado.

A última linha impede o carimbo eterno. O comitê europeu usa a mesma lógica: a chance de reidentificar tende a crescer com o tempo, e dado que deixou de ser anônimo volta a ser pessoal, com todas as obrigações [@edpb2026, p. 14].

Um engano comum é trocar a técnica por uma cláusula: "o parceiro se compromete a não reidentificar". O comitê aceita o contrato como complemento, e avisa que a proibição contratual não vale como proibição legal. Pode ser revista ou ignorada pelas partes [@edpb2026, p. 14]. No Brasil a frase não é norma, e o raciocínio é bom do mesmo jeito.

## O parágrafo que quase ninguém lê
O § 2º do art. 12 diz que também podem ser considerados pessoais os dados usados para formar o **perfil comportamental** de uma pessoa, se identificada [@lgpd, art. 12, § 2º]. Ele fala de um uso, e não de um formato.

Pense na loja de tênis que patrocina a corrida. Ela recebe só totais: corredoras de 30 a 39 anos da serra compram de um certo modelo. Nada ali é de ninguém. A loja então aplica o padrão a uma cliente identificada e decide que oferta ela verá. Os totais continuam anônimos. O perfil dela, não. A distinção europeia vai no mesmo sentido: o que se infere sobre uma pessoa conhecida é dado pessoal, e isso não torna pessoal o conjunto de onde veio o padrão, desde que ele valha para a população em geral [@edpb2026, p. 21-23].

Para o desenho, a consequência é registrar **o que será feito com o resultado**, e não só como ele foi produzido. O enquadramento de um caso real pede a pessoa encarregada e o jurídico.

## O que a ANPD já escreveu, e o que ainda está na fila
A lei deixou para a autoridade a tarefa de dispor sobre padrões e técnicas [@lgpd, art. 12, § 3º]. Em 29 de dezembro de 2026, o quadro era este.

- **Estudo preliminar, em consulta desde janeiro de 2024.** Diz com todas as letras que anonimizar não reduz a zero a probabilidade de reidentificação, e que a forma de fazer influencia essa probabilidade [@anpdestudo2024, p. 8]. Propõe um processo em etapas: definir o risco aceitável, aplicar as técnicas, medir o risco que ficou e comparar [@anpdestudo2024, p. 19-20].
- **Nenhum limite numérico.** O estudo recusa uma medida única para todos os casos e deixa a cargo de quem trata o dado definir o risco aceitável. Dado sensível ou financeiro pode baixar esse limite [@anpdestudo2024, p. 19].
- **A ação regulatória continua aberta.** A página da agenda a mostra "em andamento" [@anpdagenda2026]. Não encontramos versão final do guia.
- **Um guia vizinho saiu.** O de transparência, com a CGU, de novembro de 2026, tem o formato da máscara do CPF e um quadro que separa anonimizar, pseudonimizar, tarjar e agregar [@guiatransp2026, p. 40 e 47].

Para quem precisa decidir hoje, a falta de número não é falta de critério. Você escolhe o limite **antes** de medir, escreve por quê e mostra a medida. Escolher depois de ver o resultado é outra coisa.

## Três perguntas europeias, aplicadas às três técnicas
O texto do comitê europeu propõe três critérios. O conjunto não isola o registro de ninguém. Não se liga a registros da mesma pessoa em outra base. E não permite inferência específica e relevante sobre alguém. Se passa nos três, pode ser considerado anônimo. Se falha em um, a análise continua [@edpb2026, p. 18-21]. A tabela aplica os critérios à corrida e é leitura da aula.

| Publicação | Isola alguém? | Liga a outra base? | Permite inferir algo de alguém? |
|---|---|---|---|
| Linhas com o número mascarado | Sim, em lista pequena | Sim, pela máscara e pelas outras colunas | Sim |
| Linhas com token fixo | Sim: o código é um nome | Sim, com quem recebeu o mesmo código | Sim |
| Linhas em grupos de 10 | Não, nas colunas escolhidas | Talvez, pelas colunas fora da lista | Sim, se o grupo respondeu igual |
| Totais com mínimo de 10 | Não | Pouco | Talvez, por subtração entre tabelas |
| Totais com ruído e orçamento | Não | Pouco | Pouco, e o quanto está escrito em $\varepsilon$ |

O caso do grupo homogêneo tem um exemplo no próprio texto: duas pessoas iguais em tudo, com a mesma doença, passam no primeiro critério e falham nos seguintes [@edpb2026, p. 20].

## Por dentro do cofre de tokens
Um cofre tem quatro peças, e a segurança mora na separação entre elas: quem **pede** um token, quem **gera**, onde a correspondência é **guardada** e quem pode pedir o caminho de **volta**.

```svg alt="A inscrição chega com o número, o cofre devolve o token e a base de análise guarda só o token; a volta passa por uma porta à parte, com motivo e registro; a chave fica fora das duas bases" legenda="A seta verde é usada o dia inteiro. A tracejada é rara, pede motivo e deixa registro. Se um mesmo roubo alcança as duas caixas de baixo, o token não protegeu."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><rect x="10" y="14" width="150" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="85" y="38" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Inscrição</text><text x="85" y="59" font-size="15" text-anchor="middle" fill="#e6edf3">tem o número</text><rect x="240" y="14" width="150" height="56" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="315" y="38" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">Chave</text><text x="315" y="59" font-size="15" text-anchor="middle" fill="#e6edf3">fora das bases</text><rect x="10" y="150" width="150" height="76" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="85" y="176" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Análise</text><text x="85" y="198" font-size="15" text-anchor="middle" fill="#e6edf3">só o token</text><text x="85" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">e as respostas</text><rect x="240" y="150" width="150" height="76" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="315" y="176" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Cofre</text><text x="315" y="198" font-size="15" text-anchor="middle" fill="#e6edf3">número e token</text><text x="315" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">com registro</text><path d="M85 70V140" stroke="#34d399" stroke-width="3"/><path d="M85 150l-7 -12h14z" fill="#34d399"/><text x="96" y="112" font-size="15" text-anchor="start" fill="#34d399">troca</text><path d="M315 70V140" stroke="#c084fc" stroke-width="2.5"/><path d="M315 150l-7 -12h14z" fill="#c084fc"/><path d="M160 188H230" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M240 188l-12 -7v14z" fill="#fb8b8b"/><text x="200" y="252" font-size="15" text-anchor="middle" fill="#fb8b8b">volta: motivo, licença e registro</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M85 70V140"/></circle></svg>
```

O guia do setor de cartões, de 2011, traz três cuidados que valem para qualquer número de documento.

- **Chave de token é chave de verdade.** Se o token é calculado com uma chave, perdê-la compromete todos os tokens já feitos e os futuros. Ela não pode estar ao alcance de nenhum sistema fora do cofre [@pci2011, p. 7].
- **Resumo e máscara juntos se entregam.** Quem tem o resumo de um número e também a versão truncada dele reconstrói o original com esforço quase trivial [@pci2011, p. 6]. A máscara deixa poucos candidatos, e o resumo confirma qual é.
- **Voltar é uma operação à parte.** Criar um token e desfazê-lo pedem permissões diferentes.

O segundo cuidado é a união de dois teoremas desta aula. A máscara deixa $10^h$ candidatos. Um resumo sem chave deixa testar cada um.

::: teorema Resumo sem chave não esconde número curto
Se um identificador tem $N$ valores possíveis e o código publicado é um resumo público dele, sem segredo, quem testa todos os valores acha o original com no máximo $N$ cálculos, e em média $(N+1)/2$ se os valores são igualmente prováveis.
:::

::: demonstracao
O resumo é uma função conhecida. Calcule-o para cada um dos $N$ valores e compare. O original está entre eles, e por isso a busca termina em no máximo $N$ passos. Se ele é igualmente provável em cada posição, a posição média é $(1 + 2 + \dots + N)/N = (N+1)/2$.
:::

Com quatro dígitos são 10 mil cálculos. Com nove, 1 bilhão. A um ritmo hipotético de 10 milhões por segundo, menos de dois minutos. Nenhuma função de resumo resolve isso, por mais moderna: o problema está no tamanho de $N$, e não na função. O que resolve é o **segredo**. Com uma chave de 256 bits, quem não a tem não consegue nem fazer o primeiro teste.

Sandra Díaz-Santiago, Lil María Rodríguez-Henríquez e Debrup Chakraborty, do Cinvestav, no México, deram ao assunto definições formais. Observaram que o mercado adotava a tokenização sem um estudo criptográfico, e propuseram três noções de segurança, conforme o que quem ataca consegue ver [@diazsantiago2014, p. 393-394]. A pergunta delas serve para o fornecedor: *seguro contra quem? Contra quem vê só os tokens, ou também contra quem viu alguns números com os seus tokens?*

## Quando o token precisa ter a cara do número
Sistemas antigos às vezes recusam um código com letras. A saída é cifrar o número em outro número do mesmo tamanho. O NIST padronizou dois métodos em 2016. Depois disso pesquisadores acharam fraquezas, e o rascunho de 2025 **retirou** um deles, o FF3. Para o que ficou, transformou em exigência o que era conselho: o conjunto de valores possíveis precisa ter pelo menos 1 milhão de elementos [@nist38g, p. 1 e 11]. É um rascunho público; confira a versão em vigor antes de escolher.

Uma corrida com números de quatro dígitos tem só 10 mil valores e não cumpre. Um código postal de cinco dígitos, também não. Quando o valor é curto, use a tabela com sorteio.

## As emendas do k-anonimato, e o que cada uma fecha
O k-anonimato protege a linha e esquece a resposta. As emendas tentam consertar isso.

| Emenda | Exige | Fecha | Deixa aberto |
|---|---|---|---|
| l-diversidade | Pelo menos $l$ respostas bem representadas em cada grupo [@machanavajjhala2006] | Grupo em que todos responderam igual | Respostas diferentes e parecidas; grupo muito diferente da população |
| t-proximidade | A distribuição de respostas de cada grupo perto da distribuição geral [@li2007] | Saltos de opinião causados pelo grupo | Boa parte da utilidade; duas publicações |
| Privacidade diferencial | Resposta quase igual com e sem a pessoa [@dwork2014] | Composição, com conta | Precisão em grupos pequenos; escolha de $\varepsilon$ |

Ninghui Li e colegas dão o exemplo que derruba a primeira emenda. Em uma população com 1% de respostas "positivo", um grupo com metade de cada cumpre a diversidade e multiplica por cinquenta a suspeita sobre quem está nele [@li2007, p. 108]. Contar respostas diferentes é pouco. É preciso perguntar o que o leitor passou a achar.

Aloni Cohen foi além, em 2022. Os métodos baseados em grupos dividem uma crença: se **toda** coluna for tratada como quase-identificador, há proteção. Ele provou que não, para uma classe grande de métodos usados na prática. Quando o programa generaliza o **mínimo** necessário e segue uma hierarquia, o próprio fato de ter parado ali conta o que havia antes [@cohen2022, p. 1-2]. O cuidado com a utilidade vira pista.

Para quem está no balcão, a consequência cabe em uma frase: *o grupo mínimo é um bom piso para tabelas de totais, e um mau certificado para linhas de pessoas.*

## Antes da técnica, escolha a porta
Metade das discussões sobre técnica some quando alguém pergunta por onde o dado vai sair. O guia do NIST para órgãos públicos dos Estados Unidos descreve quatro portas [@nist188, p. 33].

| Porta | O que acontece | Dá para recolher? | O que pede da técnica |
|---|---|---|---|
| Publicar e esquecer | Vai para a internet | Não | O máximo: totais, ruído, orçamento |
| Acordo de uso | Vai para quem assinou regras | Em parte, se a pessoa cumprir | Linhas sem identificador, em grupos, e o contrato como apoio |
| Sintético com conferência | Vai um dado gerado; a conta final roda no original | O gerado, não; o original nunca saiu | Exame do gerador e revisão do resultado |
| Sala controlada | Ninguém leva nada; a pergunta entra e o resultado sai | Sim: fecha-se a porta | Token por projeto e revisão do que sai |

O mesmo guia lembra que publicações repetidas precisam ser vistas à luz das anteriores, e apresenta cinco perguntas usadas no Reino Unido, uma para cada parte do acesso: projeto, pessoas, dado, ambiente e resultado [@nist188, p. 34]. O valor delas está em serem **independentes**. Dado bem tratado em ambiente ruim reprova, e ninguém compensa um "não" com quatro "sim".

Na corrida, a porta muda a resposta. Nilza publica no jornal, e a porta é a primeira: só totais. Uma pesquisadora que estuda horários de treino pode entrar pela quarta e ver linhas com token, em uma sala, por duas semanas. A técnica dela é mais fraca, e o risco pode ser menor.

## Antes da porta, pergunte se o dado precisa viajar
As quatro portas supõem que algo vai sair. Falta a pergunta anterior: **quais colunas precisam deixar a sala?** A empresa que mede os tempos da corrida precisa do número de peito, da onda de largada e da categoria. A base de inscrições guarda também documento, telefone de emergência, forma de pagamento e um campo livre em que algumas pessoas contaram de uma cirurgia.

Wagner, da cronometragem, pediu a base inteira: "Manda tudo, a gente apaga o que não usar". Ele não estava sendo descuidado. No evento anterior faltou uma coluna, e a equipe dele passou a madrugada de sábado recortando planilhas. Quem já pagou por uma falta pede sobra.

Mirela, que cuida da base, tinha três respostas possíveis.

| Resposta | O que acontece com o dado | O que custa |
|---|---|---|
| Mandar tudo e esconder lá | Já saiu quando a proteção começa | Nada hoje. Depois, confiar em cada pessoa do outro lado |
| Mandar tudo com máscara | Sai mascarado, e o campo livre escapa da regra | Uma regra por coluna, inclusive as que ninguém vai usar |
| **Reduzir antes de copiar** | Só três colunas saem | Uma tabela a mais, uma tarefa diária, e coluna nova só com pedido |

A terceira cria, ao lado da base, uma cópia pequena com as colunas aprovadas, e dá acesso **somente a essa cópia**. A credencial de Wagner nem existe na base de origem. Nenhuma técnica desta aula precisa funcionar para proteger o que não foi copiado.

O setor de cartões conhece bem essa economia. O guia do conselho que mantém o padrão explica como separar os sistemas que tocam o dado do cartão reduz o que precisa ser avaliado, o custo e o risco, este por concentrar o dado em menos lugares e mais controlados [@pciescopo2017, p. 7]. O guia trata de redes, e o mesmo princípio vale aqui: cada sistema que não recebe o dado deixa de ser um problema.

Dito assim, parece resolvido. Na mesa, costuma dar errado por um motivo humano. Awanthika Senarath e Nalin Arachchilage pediram a 24 pessoas que desenvolvem software um projeto com o mínimo de dados. Dezenove disseram ter dificuldade em limitar a coleta, porque naquele momento não conheciam todo o potencial dos dados. E a maioria das que tentaram acabou limitando o armazenamento, e não a coleta nem o compartilhamento [@senarath2018, p. 3]. É um estudo pequeno, com um sistema de saúde imaginário. Ele descreve bem a sala de Mirela: **guardar menos parece prudência, e pedir menos parece risco.**

Mirela não respondeu com uma aula sobre a lei. Perguntou: "Que coluna faltou da outra vez?". Era a onda de largada. Ela pôs essa coluna na lista antes que ele pedisse e ofereceu o que Wagner queria de fato, que era não passar outra madrugada: um arquivo de ensaio, com inscrições inventadas, dez dias antes da prova. Se faltasse algo, haveria tempo.

O preço ficou visível na semana seguinte. A organização decidiu, de última hora, premiar por equipe, e a coluna não estava na cópia. Foi preciso pedir, aprovar e refazer: um dia inteiro. Mirela contou esse dia no relatório final, junto com o que deixou de sair. Uma proteção que esconde o próprio custo perde a próxima discussão.

::: exercicio "A gente apaga"
Um parceiro escreve: "É mais rápido mandar a base completa. Temos contrato de sigilo e apagamos no fim". Responda em até cinco linhas.
:::

::: solucao
"O contrato ajuda, e vamos mantê-lo. Mesmo assim, prefiro que vocês não precisem apagar nada: mando três colunas, número, onda e categoria. Na sexta vocês recebem um arquivo de ensaio com dados inventados. Se faltar uma coluna para a medição, me digam qual e para quê até terça, e respondo no mesmo dia. Assim a semana da prova não depende de planilha recortada."

**Critérios.** Reconhece o que o contrato faz sem trocá-lo pela redução? Nomeia as colunas? Resolve o medo do outro lado, que é a falta? Dá prazo dos dois lados? Uma resposta que só diz "por segurança, não podemos" deixa o parceiro sem caminho e o ensina a pedir a outra pessoa.
:::

Quem é principal transforma a cópia reduzida em modelo pronto, para que o próximo parceiro a receba em um dia: a opção segura precisa ser também a mais rápida. Quem dirige pergunta quantas bases completas já estão com parceiros antigos, e quem confirmou que foram apagadas.

## A frase que o objetivo desta aula pede
Escolher a técnica é meia tarefa. A outra metade é dizer o que sobra, sem adjetivo. A aula propõe uma frase com cinco lacunas:

*Depois de **[técnica]**, **[quem]** ainda consegue **[o quê]**, usando **[que meio]**, até **[data ou evento que obriga a rever]**.*

Preenchida para a corrida:

| Uso | Risco que sobra, em uma frase |
|---|---|
| Tela do balcão, com máscara | Quem consulta a base ou a API ainda vê o número inteiro, com a senha de trabalho, até que a API também corte o campo |
| Base de análise, com token | Otto ainda reconhece pessoas raras pelas outras colunas; quem tem a chave do cofre volta a qualquer uma; rever a cada coluna nova |
| Parceiro de saúde, com token próprio | O parceiro ainda reconhece quem ele já atende, pela data e pelo bairro; rever se ele trouxer outra base |
| Página pública, com totais de 10 ou mais | Quem comparar com a tabela do ano passado pode achar quem entrou, por subtração; rever antes de cada publicação |
| Página pública, com ruído e $\varepsilon = 1$ por ano | Quem ler tudo o que for publicado no ano leva uma suspeita de 10% a no máximo 23% sobre um fato que só está na linha da pessoa; rever quando o orçamento acabar |

Só a última traz um número que se prova. As outras trazem um caminho que se testa. As cinco são melhores que "os dados são anonimizados", porque cada uma pode ser contestada por alguém que conhece o caso.

## Quanto custa o ruído, e quando ele não vale a pena
Para uma contagem com ruído de Laplace de escala $1/\varepsilon$, o erro passa de $t$ com chance $e^{-\varepsilon t}$. Resolvendo para 5%, o erro fica abaixo de $\ln(20)/\varepsilon \approx 3/\varepsilon$ em 95% das vezes.

| $\varepsilon$ | Erro em 95% das vezes | Em um grupo de 20 | Em um grupo de 2.000 |
|---|---|---|---|
| 0,1 | até 30 | 150%: inútil | 1,5% |
| 0,5 | até 6 | 30% | 0,3% |
| 1 | até 3 | 15% | 0,15% |

O ruído é o mesmo em qualquer tamanho de grupo, e por isso pesa muito nos pequenos e quase nada nos grandes. Vem daí uma divisão honesta de trabalho. Para totais grandes, o ruído é barato e protege com prova. Para grupos pequenos, ele destrói a informação, e a escolha real fica entre não publicar, juntar períodos ou abrir uma sala controlada. A conta para médias de equipes pequenas está em [aula:metricaspessoas].

Há também a versão sem confiança em quem coleta: o ruído entra no aparelho da pessoa, antes do envio [@gadotti2024]. Protege até contra a organização. Custa muito mais precisão, porque cada resposta carrega o seu próprio ruído, e só compensa com muita gente.

# quebre
## O programa com o resumo tem dois defeitos, e o conserto cura um e meio
A parte curta trocou o SHA-256 puro por um resumo com chave, uma por setor. As bases deixaram de se ligar. Repare no que continua de pé: a equipe de saúde ainda reencontra a ficha, e por isso o dado ainda é pessoal. Continua também o desenho das contagens, pelo teorema do histograma. Se a base de compras tem uma única "camiseta GG", o código dela aponta para uma pessoa só, com chave ou sem chave.

A mesma falha aparece em casos reais, e a ordem dos próximos vai do mais famoso ao mais próximo de você.

## A máscara que só existe na tela
O defeito mais comum desta aula não precisa de matemática. O aplicativo mostra `***.456.789-**`, e a resposta que chegou do servidor traz o número inteiro. A tela é que o corta. Quem abre as ferramentas do navegador, lê o registro de rede ou guarda a resposta em um arquivo tem tudo.

Para achar esse defeito, siga o valor, e não a tela. Escolha um cadastro **inventado**, com um número fácil de procurar, e busque esse número em cinco lugares: na resposta da API, no registro de erros, no arquivo exportado, na fila de mensagens e na cópia usada em testes. Onde ele aparece inteiro, a máscara não chegou. A regra que sai daí é curta: **corte o campo no ponto em que ele deixa de ser necessário**, o mais perto possível da base. O filtro dentro do próprio banco está em [aula:mascara].

Há uma variação mais discreta. Duas telas da mesma organização usam máscaras diferentes: uma esconde o começo, outra esconde o fim. Cada uma cumpre a regra da casa. Quem tem as duas lado a lado lê o número completo. É a composição de novo, sem nenhum total envolvido, e a correção é de governança: **uma máscara só por tipo de dado**, em toda a organização.

## O caso que fundou a área era menos certo do que se conta
A história do governador de Massachusetts é contada como prova de que três colunas bastam. Luc Rocher, Julien Hendrickx e Yves-Alexandre de Montjoye voltaram a ela em 2019, com um modelo treinado em uma amostra de 5% do censo. Pela data de nascimento, gênero e código postal, a chance de ele ser único era de **58%**, e a de a identificação estar correta, 77% [@rocher2019].

As duas metades dessa frase importam. A identificação famosa tinha uma chance em quatro de estar errada, e isso não consola ninguém: 77% já permite constranger, negar um emprego ou alimentar um boato. E, com mais colunas, a incerteza some. O mesmo artigo estima 99,98% com quinze [@rocher2019].

O estudo derruba também uma defesa muito usada: "publicamos só uma amostra, então ninguém tem certeza de que a linha é dela". A certeza pode ser **calculada** a partir da própria amostra.

## Peritos, regra seguida, e mesmo assim
A plataforma de cursos edX reuniu 597.692 pessoas inscritas em 17 cursos de Harvard e do MIT. Uma em cada cinco foi retirada por inteiro, e o arquivo publicado ficou com 476.532 [@cohen2022, p. 11]. Profissionais de estatística prepararam o arquivo com $k = 5$, para cumprir a lei educacional dos Estados Unidos. Cohen o examinou [@cohen2022, p. 8-9].

- Pelas colunas reunidas que a própria equipe admitia serem potencialmente públicas, 33.925 estudantes, ou 7,1% dos publicados, eram **únicos**. Parte dessa unicidade é duvidosa, porque muita gente deixou campos em branco. Contando só quem é único sem ambiguidade, são 9.125, ou 1,9% [@cohen2022, p. 10]. A equipe tinha testado subconjuntos de colunas, um por vez.
- Mesmo no subconjunto principal, 245 pessoas eram únicas. O autor suspeita da ordem das operações: depois de agrupar por essas colunas, linhas foram apagadas para cumprir outra regra, e a primeira deixou de valer.
- Cruzando com páginas públicas de uma rede profissional, ele reconheceu três pessoas.

A segunda falha merece um quadro na parede. **O k-anonimato não sobrevive a uma limpeza posterior.** Você testa na terça, alguém remove duplicatas na quarta, e o arquivo publicado na quinta não é o que foi testado. O teste tem de rodar sobre o arquivo final, no último passo, sempre. A privacidade diferencial tem a propriedade oposta: nada que se faça depois com a resposta, sem voltar à base, piora a garantia [@dwork2014, p. 19].

## Cinquenta milhões de estudantes brasileiros
O censo educacional do Inep trazia uma linha por estudante, com cerca de 90 atributos e sem nome. Mário Alvim e Gabriel Nunes, da UFMG, com três colegas na Austrália, foram chamados pelo próprio instituto para medir o risco. Os números da parte "Preveja" vêm daí: em 2018, três informações banais isolavam 30,92% dos estudantes, e quatro isolavam 81,13%, cerca de 39,1 milhões de pessoas [@alvim2022, p. 389].

Três achados valem para qualquer base.

**O código que não muda soma os anos.** As bases de anos seguidos usavam o mesmo código por estudante. Partindo de uma edição em que ninguém era reconhecível com certeza, e juntando mais três anos com três colunas inocentes, 36,31% passavam a ser [@alvim2022, p. 390]. É o ataque de composição, em escala nacional, facilitado por um token fixo.

**Quem está nas pontas paga primeiro.** Dezenas de estudantes eram únicos só pelo código da escola. A maioria dessas escolas fica em áreas rurais, indígenas ou quilombolas [@alvim2022, p. 390]. Uma média nacional esconderia isso.

**Saber a coluna é pior que achar a linha.** A parte de estudantes sobre quem se deduzia uma informação delicada passava muito da parte reconhecida, porque grupos inteiros tinham a mesma resposta [@alvim2022, p. 389].

A dissertação de Nunes, que deu origem ao artigo, concluiu que os métodos do instituto eram insuficientes e comparou alternativas com privacidade diferencial, medindo o que se perde de utilidade em cada uma [@nunes2021]. O que aconteceu depois, com as bases fora do ar, a crítica da Controladoria e uma decisão judicial, está em [aula:podados]. O conflito é real dos dois lados. Aqueles dados sustentavam pesquisa sobre desigualdade, e as crianças neles não foram consultadas.

## Gosto também identifica, e um pouco de ruído não salva
Em 2006, um serviço de filmes publicou notas dadas por 500 mil assinantes, sem nome, para um concurso. Arvind Narayanan e Vitaly Shmatikov mostraram que oito notas, das quais duas podiam estar completamente erradas, com datas que podiam errar em duas semanas, bastavam para isolar 99% dos registros [@narayanan2006, p. 12].

O caso ensina duas coisas que a corrida não mostra. A primeira: não há "colunas de identificação" ali. Cada filme é uma coluna, e são milhares. Ninguém consegue separar as que o mundo conhece das que não conhece. A segunda: o ataque tolera erro. "Mexemos um pouco nos valores" não protege quando o conjunto dos valores já é único. Esse ruído é diferente do da privacidade diferencial, que é calibrado para esconder **uma pessoa inteira**, e não um valor.

Listas de compra, trajetos, páginas visitadas e históricos de treino são desse tipo. No Brasil, a dissertação de Eduardo Duarte Neto, na Universidade Federal do Ceará, tratou de pedidos de localização. Ele escreveu primeiro um ataque, que identificou com alta taxa a posição verdadeira em pedidos já protegidos por métodos anteriores, e só então propôs o seu [@duarteneto2019]. É a ordem certa: quem propõe uma proteção sem tentar derrubá-la está dando opinião.

## Dado sintético não é passe livre
"Então geramos pessoas de mentira, parecidas com as de verdade." A ideia é boa para testar sistemas. Como proteção, precisa de exame. Theresa Stadler, Bristena Oprisanu e Carmela Troncoso avaliaram vários geradores e concluíram que o dado sintético ou não impede a inferência, ou não conserva a utilidade. E, ao contrário dos métodos antigos, não dá para prever qual dos dois vai acontecer [@stadler2022, p. 1]. Quem é fora do padrão continua vulnerável, porque o modelo aprende a presença dela.

A revisão de Gadotti e colegas confirma o alerta e o tempera: o ataque desse estudo funciona mal contra pessoas comuns, e trabalhos posteriores mostraram vazamento também fora dos extremos [@gadotti2024].

## O perigo de testar no laboratório e concluir para o mundo
Um teste interno com 100 pessoas acertou 99%. Quanto acertaria com 10 mil? Rocher, Hendrickx e de Montjoye propuseram em 2025 uma lei para essa extrapolação. No exemplo deles, uma técnica que acerta 99% entre 100 pessoas e 80% entre mil acertaria perto de 21% entre 10 mil [@rocher2025]. O erro corre nos dois sentidos. Um teste pequeno pode assustar demais. E quem comemora "só 21%" esquece que são 2.100 pessoas em 10 mil.

## O que acontece com quem fica de fora
Suprimir grupos pequenos protege e apaga. Na tabela da corrida, a pessoa de 72 anos some. Uma vez, é cuidado. Em toda tabela, todo ano, a organização passa a planejar uma corrida em que não há ninguém com mais de setenta, porque é o que os dados mostram. O mesmo acontece com a aldeia, com o bairro novo, com a modalidade recém-criada.

Não há técnica que resolva. Há escolhas que ajudam: juntar períodos em vez de apagar; publicar a contagem de quem ficou fora, sem dizer onde; e perguntar ao grupo o que ele prefere. Ser contado também é um interesse da pessoa.

::: debate Formalistas e pragmáticos
Gadotti e colegas usam os nomes de Rubinstein e Hartzog para os dois lados [@gadotti2024]. Os **formalistas** querem garantia que não dependa do contexto: se a proteção supõe que ninguém tem a outra base, ela é aposta. Os **pragmáticos** respondem que o risco depende de quem recebe, de contrato, de acesso e de motivo, e que exigir garantia total mata usos valiosos.

Os primeiros têm razão quando o dado vai para a internet: ali não há contexto a controlar, nem volta. Os segundos têm razão quando dez pesquisadoras identificadas acessam o dado em uma sala controlada. A pergunta que separa os casos é da aula: **se amanhã eu descobrir que errei, consigo recolher?** Quando a resposta é não, use a régua dos formalistas.
:::

::: limite O que estes casos não provam
São casos que viraram artigo, e isso favorece os que deram certo para quem atacou. Os estudos de unicidade medem quem **poderia** ser achado, e não quem foi. Poucos medem dano. E quase todos os números vêm dos Estados Unidos e da Europa; o censo brasileiro é uma exceção valiosa e fala de uma base só.
:::

# agora
## Quarenta e cinco minutos com um arquivo que vai sair
Escolha um arquivo que a sua organização publica, envia a um parceiro ou copia para teste. Chame quem o produz, quem o recebe e alguém que não participou de nenhuma das duas coisas. Não use o arquivo real na mesa: use a **lista de colunas** e dez linhas inventadas.

1. **Escrevam a porta.** Internet, parceiro, sala controlada ou equipe interna.
2. **Listem os observadores.** Pelo menos quatro, e um deles conhece a pessoa.
3. **Marquem cada coluna**: identifica sozinha, identifica junto, delicada, inofensiva. Para "inofensiva", escrevam o motivo.
4. **Procurem o verificador e o token fixo.** Algum código escondido se recalcula? Algum código se repete entre arquivos?
5. **Listem o que já saiu antes** com as mesmas pessoas.
6. **Escolham a técnica por uso**, e não por arquivo.
7. **Escrevam a frase do risco que sobra** e a data de revisão.
8. **Peçam a quem não participou** que diga como tentaria. Só dizer, sem tentar em gente de verdade.

A ficha preenchida para a corrida fictícia:

| Campo | Resposta |
|---|---|
| Arquivo e dono | Inscrições por faixa de idade; equipe da corrida |
| Porta | Página pública |
| Observadores | Imprensa; parceiro de saúde; vizinhança; quem tem a lista do ano passado |
| Colunas que saem | Faixa larga de idade e total |
| Colunas que ficam | Número, CEP, tempo, equipe, horário de treino |
| Técnica e ajuste | Total com mínimo de 10; o que faltar é avisado sem dizer onde |
| Já publicado | Total geral de 2025; placar ao vivo com tempos |
| Risco que sobra | Quem comparar com 2025 pode achar quem entrou em uma faixa pequena |
| Quem tentou quebrar | Uma pessoa do financeiro, por uma hora, com as duas tabelas |
| Rever em | Antes da próxima publicação, ou se o placar mudar |

## A pessoa do financeiro voltou com um nome
A corrida tem um segundo arquivo para publicar, com o horário de treino por equipe e faixa de idade. A prefeitura vai usá-lo para decidir que ruas iluminar primeiro. Otto preparou tudo em três semanas, testou o grupo mínimo de 10 e passou. A publicação está anunciada para sexta.

Seguindo o oitavo passo, Mirela pede a Bruna, do financeiro, que diga como tentaria. Era só dizer. Para explicar melhor, Bruna abre o arquivo ao lado de duas páginas que já estavam no ar. Em 40 minutos, sem procurar ninguém, chega a uma só pessoa. E **a conhece**: é uma colega do mesmo corredor. Uma das colunas conta sobre ela algo que Bruna não deveria saber.

Na quinta, às 16h, ela diz a Otto que o arquivo não pode sair. Ele pergunta: "Quem você achou?".

### A prova do defeito é também um vazamento
A pergunta de Otto é razoável. Sem poder conferir, ele teria de jogar fora três semanas porque alguém disse "confie em mim". E o arquivo tem uma boa causa: há gente treinando no escuro.

Bruna está em posição pior do que parece. É nova, é de outra área e vai aparecer como a pessoa que atrasou a iluminação. Se disser o nome, prova tudo em cinco segundos e expõe a colega pela segunda vez. Se não disser, pode parecer exagero.

E Otto? Ele testou o próprio trabalho e concluiu que estava bom. Há uma pesquisa que ajuda a ler isso sem chamá-lo de desonesto. Don Moore, Lloyd Tanlu e Max Bazerman deram cinco casos contábeis ambíguos a 139 auditores profissionais. Os que se imaginavam contratados pela empresa examinada aprovaram as contas em 29% das vezes; os que se imaginavam a serviço de um investidor, em 21% [@moore2010, p. 39]. Em outro experimento, com pessoas comuns em papéis sorteados, a inclinação continuou nas estimativas **privadas**, que rendiam dinheiro a quem acertasse. As pessoas notavam alguma influência do papel e subestimavam o tamanho dela [@moore2010, p. 42-43].

Os casos eram hipotéticos, a diferença entre os auditores é modesta, e a segunda medida daquele estudo, o valor que eles próprios davam às contas, não chegou a se separar do acaso. A leitura para a corrida é da aula: Otto procurou as combinações que ele já imaginava. A falta mora nas que ele não imaginou. **Pedir que alguém seja imparcial com o próprio arquivo é pedir uma coisa que talvez a pessoa não consiga, mesmo querendo.**

### Mostrar o caminho, e não a chegada
Mirela propõe uma terceira saída, entre o nome e o silêncio. Bruna escreve o **caminho**: que arquivos usou, que colunas cruzou, quantos passos deu e quantas pessoas sobraram no fim. Uma. Nada sobre quem é, nem sobre o que a coluna dizia.

Mirela já tem acesso à base, pelo trabalho dela. Refaz o caminho sozinha e responde a Otto com uma palavra: "Chega". Ele não precisa do nome para acreditar, porque agora a prova é de alguém que podia ver.

O arquivo não sai na sexta. Sai duas semanas depois, com três regiões grandes no lugar das equipes. O preço é real: a tabela nova mostra que a região norte treina no escuro, e já não mostra **em que rua**. A prefeitura pediu uma visita ao local, que levará um mês.

Falta a colega. Contar a ela no corredor seria aliviar a própria consciência e passar o peso adiante. Guardar para sempre também não serve. Mirela leva o fato, sem o conteúdo, à pessoa encarregada de proteção de dados, a quem cabe orientar se é preciso avisar e como. Bruna apaga as anotações, e o registro diz que apagou. A folha da reunião ganha uma frase que faltava: testar em dado de gente de verdade pede autorização e o roteiro de [aula:anonimo].

::: exercicio Um relato que não vaza
Você foi autorizada a testar um arquivo e chegou a uma pessoa. Escreva o registro que vai para a equipe, em até cinco linhas. Diga o que ficou de fora e para quem vai o que ficou.
:::
::: solucao
"Teste de 10 de setembro, 40 minutos, sem ferramenta especial. Usei o arquivo novo e duas páginas públicas nossas. Cruzando três colunas em dois passos, cheguei a um registro único, e a coluna restante traz informação delicada. Pedi a Mirela que repetisse o caminho, e ela confirmou. Recomendo não publicar neste formato."

Ficam de fora o nome, a combinação exata de valores e o conteúdo da coluna. As colunas usadas vão para Mirela, em separado. A decisão de avisar a pessoa vai para quem é encarregado da proteção de dados.

**Correção, de 0 a 5.** Diz meios, tempo e número de passos (1). Não traz pista de quem é (1). Outra pessoa, com acesso legítimo, confirmou (1). Traz uma recomendação (1). Dá destino ao que ficou de fora, inclusive às anotações (1).
:::

**Um degrau acima.** Quem é principal escreve, antes do teste, o que acontece se ele der certo: quem confirma, quem decide, quem fala com a pessoa atingida. E escolhe para tentar alguém que não ganhe nada com a publicação. Uma diretora olha a data. O anúncio saiu antes do teste, e assim a hora de Bruna só tinha uma resposta bem-vinda. Foi esse calendário, e não Otto, que pôs uma pessoa nova na posição de estragar a festa.

## Exercícios
::: exercicio 1. Qual técnica para qual uso?
Uma cooperativa fictícia de coleta tem cinco usos para o cadastro de famílias. Diga a técnica e o risco que sobra: (a) motorista confirma o endereço no celular; (b) equipe calcula quantas famílias faltam a três coletas seguidas; (c) prefeitura recebe o total por bairro; (d) empresa contratada testa um sistema novo; (e) universidade estuda o efeito da distância na adesão.
:::

::: solucao
(a) Máscara no que ele não precisa, como telefone e documento. Sobra: quem perde o celular desbloqueado expõe a rota do dia.

(b) Token fixo, com chave só desse uso. Sobra: famílias únicas pelo bairro e pelo padrão de faltas; quem tem a chave volta a todas.

(c) Total com mínimo por bairro. Sobra: subtração entre meses, e bairro em que todas faltaram.

(d) Dado inventado, sem partir do real. Sobra: pouco sobre pessoas, e o teste pode não pegar um defeito que só o dado real provoca. Copiar a base "sem os nomes" é a resposta que mais aparece e a pior: a porta é a menos controlada das cinco.

(e) Sala controlada, com token por projeto e distância em faixas. Sobra: quem pesquisa pode reconhecer alguém; o acordo e a revisão do que sai cobrem uma parte. Se a universidade não aceita a sala, a pergunta talvez caiba em uma tabela pronta.
:::

::: exercicio 2. Quantas pessoas sozinhas?
Um arquivo tem 12.000 pessoas. As colunas são mês de nascimento (12), gênero (3) e bairro (50). (a) Quantas pessoas ficam sozinhas, em média, se as combinações forem igualmente prováveis? (b) E trocando o mês pelo dia do ano (365)? (c) Por que o número real de sozinhas em (a) deve ser maior que zero em um arquivo de verdade?
:::

::: solucao
(a) $m = 12 \times 3 \times 50 = 1.800$. $S \approx e^{-12000/1800} = e^{-6{,}67} \approx 0{,}13\%$, umas 15 pessoas.

(b) $m = 365 \times 150 = 54.750$. $S \approx e^{-12000/54750} = e^{-0{,}219} \approx 80\%$, umas 9.600 pessoas. Uma coluna mudou.

(c) Porque as combinações não são igualmente prováveis. Um bairro com 20 pessoas tem 36 combinações de mês e gênero só para elas, e boa parte fica sozinha. A média uniforme esconde o bairro pequeno.
:::

::: exercicio 3. A máscara e o resumo
Um sistema publica, para cada pessoa, a máscara `***41702*` do número de inscrição e o resumo SHA-256 do número inteiro, "que é irreversível". O número tem oito dígitos livres e um verificador. (a) Quantos resumos é preciso calcular para achar o original? (b) Qual das duas informações deveria sair? (c) E se o resumo tivesse uma chave secreta?
:::

::: solucao
(a) No máximo 1.000: a máscara deixa três dígitos livres escondidos, e o verificador se calcula. Em média, 500,5.

(b) Depende do uso, e nunca as duas. Para conferir no balcão, a máscara. Para ligar registros por dentro, um token com chave, que não precisa ser publicado. O resumo sem chave não serve a nenhum dos dois.

(c) Quem não tem a chave não consegue testar candidatos. O resumo ainda funciona como nome fixo: a mesma pessoa em dois arquivos continua ligada. Chaves diferentes por arquivo desfazem a ligação.
:::

::: exercicio 4. Prove o preço do orçamento
Um painel responde a contagens, cada uma com ruído de Laplace e $\varepsilon = 0{,}2$. (a) Quanto se gasta em 15 consultas? (b) Alguém dava 50% de chance a um fato sobre uma pessoa. Quanto pode dar, no máximo, depois das 15? (c) A equipe propõe responder de novo com o **mesmo** ruído quando a pergunta se repete. Isso muda (a)?
:::

::: solucao
(a) As perdas se somam: $15 \times 0{,}2 = 3$.

(b) As chances, que eram 1 para 1, viram no máximo $e^3 \approx 20$ para 1, ou 95%. O painel que parecia prudente por consulta não é prudente por mês.

(c) Sim. A mesma resposta, guardada e repetida, é processamento de algo já publicado e não gasta nada. Só perguntas novas gastam. O cuidado é reconhecer perguntas que são iguais e estão escritas de outro jeito.
:::

::: exercicio 5. Construa o contraexemplo
Mostre que uma tabela pode ser k-anônima com $k = 5$, ter 5 respostas diferentes em cada grupo e ainda assim elevar muito a suspeita sobre alguém. Depois diga que emenda pegaria o caso.
:::

::: solucao
Tome uma população em que 1% responde "devo mais de um ano de anuidade". Publique um grupo de 10 pessoas com seis respostas dessas e quatro outras respostas distintas, uma de cada. O grupo tem 10 linhas, logo passa em $k = 5$, e tem 5 respostas diferentes. Quem sabe que alguém está nele passa de 1% para 60% de suspeita.

A t-proximidade pega, porque compara a distribuição do grupo com a da população. A l-diversidade que só conta valores diferentes não pega. As versões mais exigentes da l-diversidade, que pedem valores bem representados, também reclamariam aqui, já que uma resposta domina.
:::

## Um caso de qualificação: a base que todo mundo quer
::: exercicio Decida com fatos que puxam para lados diferentes
A rede de bibliotecas fictícia Vale Aberto tem 380 mil empréstimos de 42 mil pessoas em cinco anos. Uma fundação oferece recursos para publicar a base "anonimizada", em linhas, para pesquisa sobre leitura. Os fatos:

1. A fundação exige acesso aberto, sem cadastro.
2. O arquivo proposto tem código fixo por pessoa, faixa de idade, bairro, título e semana do empréstimo.
3. Um teste interno achou grupo mínimo de 8 em faixa de idade e bairro. Título e semana não entraram no teste.
4. Uma pesquisadora mostrou que políticas de acervo de dois bairros melhoraram com dados parecidos.
5. Oito bairros têm menos de 60 leitores ativos. Três deles são os de menor renda.
6. O acervo tem títulos sobre saúde, religião e direitos.
7. A equipe técnica tem duas pessoas e nenhuma experiência com privacidade diferencial.
8. A direção já anunciou a publicação para março.

Escreva uma recomendação de uma página, com a técnica por público, a frase do risco que sobra, o que muda no anúncio e o que faria você mudar de ideia.
:::

::: solucao
**Não há resposta única.** Uma boa resposta mostra a conta, escolhe portas diferentes para públicos diferentes e diz quem perde.

**O que os fatos dizem.** O teste do item 3 responde à pergunta errada. Com código fixo, título e semana, cada pessoa vira uma lista de leituras, do mesmo tipo das notas de filmes: umas poucas leituras conhecidas isolam a linha, e o resto vem junto. O item 6 torna grave o que se descobre. O item 1 fecha a volta. Publicar as linhas em acesso aberto não se sustenta, com qualquer $k$ testado só em idade e bairro.

**Uma recomendação defensável.**
- *Página aberta:* totais por título e trimestre, por região e não por bairro, com mínimo de 20 pessoas, e sem cruzar título com faixa de idade. Bairros pequenos aparecem somados, com aviso.
- *Pesquisa:* sala controlada ou máquina da rede, com código novo por projeto, semana trocada por mês e assuntos delicados agrupados em uma classe só.
- *Março:* anuncia-se a página de totais e a chamada para projetos. A palavra "anonimizada" sai do texto.

**A frase do risco.** "Depois de agregar, quem comparar trimestres ainda pode deduzir que uma obra rara foi levada por alguém de uma região pequena, até revermos as células com menos de 20 a cada edição."

**Resposta rival, também boa.** Recusar o dinheiro e publicar só a página. É mais barata para uma equipe de dois e perde o item 4. Vale se a sala controlada não tiver quem a opere.

**Resposta fraca.** "Usar privacidade diferencial", sem dizer unidade, orçamento nem quem implementa, contra o item 7. Outra fraca: retirar só o código fixo. Bairro, faixa, título e semana ainda isolam muita gente.

**Como corrigir.** Dois pontos para quem percebe que o teste deixou colunas de fora. Dois para portas diferentes por público. Dois para a frase do risco com observador e data. Dois para o efeito nos bairros pequenos, inclusive o de sumirem da estatística. Dois para o que mudaria a decisão: a fundação aceitar cadastro, ou um ensaio de reidentificação em dado inventado com a mesma forma.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** As páginas de dados abertos de prefeituras brasileiras que usam a palavra "anonimizado" descrevem alguma medida que a sustente?

**Por que importa.** O estudo da ANPD pede que o risco seja definido e medido. Não encontramos levantamento que diga com que frequência isso aparece em páginas públicas.

**Método.** Sorteie 60 municípios, por região e tamanho. Leia **só a documentação** das bases, nunca as linhas, e codifique: há menção à técnica, ao grupo mínimo, à data do teste, a publicações anteriores, a um contato? Duas pessoas codificam em separado, e a concordância é informada.

**Análise.** Proporção em cada item, com intervalo de confiança. Com 60 municípios, a margem fica perto de 13 pontos para mais ou para menos no pior caso.

**Ameaças à validade.** A documentação pode omitir um teste que foi feito. Municípios sem portal ficam fora e são os menores. A palavra muda: procure também "pseudonimizado", "descaracterizado" e "sem identificação".

**Ética.** Não baixe as bases e não tente reconhecer ninguém. Se a leitura da documentação mostrar um risco evidente, avise o órgão em particular antes de publicar qualquer coisa.

# lembrar
## O que está firme, o que é costume e o que é aposta
| Afirmação | Que tipo de apoio tem |
|---|---|
| Tirar o nome não anonimiza | Medido em muitas bases, inclusive a dos estudantes brasileiros |
| Atrás de uma máscara com $h$ dígitos livres escondidos cabem no máximo $10^h$ números | Prova |
| Token determinístico conserva as contagens | Prova |
| Juntar duas tabelas k-anônimas pode revelar uma pessoa | Prova e medida |
| A privacidade diferencial limita o que se aprende por causa da sua linha, e as perdas se somam | Prova, dentro das hipóteses |
| $\varepsilon$ até 1 é razoável | Opinião informada; o NIST a cita e não a adota como regra |
| Grupo mínimo de 5 ou 10 | Costume; nenhum estudo que lemos fixa um valor |
| Reidentificação acontece muito na prática | Aberto: os casos publicados são poucos e escolhidos |

## Problemas em aberto
::: aberto Que valor de $\varepsilon$ escolher, e quem escolhe
O NIST trata a escolha como pesquisa em andamento e não recomenda um número [@nist226, p. 14]. **Pergunta:** pessoas informadas sobre o que cada valor permite escolhem valores parecidos com os de quem publica? **Método:** descrever o risco em chances, como na tabela desta aula, e pedir a escolha a grupos sorteados com descrições diferentes. **Ameaça:** a pesquisa de Cummings e colegas mostra que a descrição molda a expectativa [@cummings2021]. O instrumento faz parte do resultado.
:::

::: aberto Testar sistemas que respondem a perguntas livres
A revisão de Gadotti e colegas considera um problema aberto barrar ataques quando o sistema responde a consultas, e registra que as buscas automáticas de falhas ainda aceitam só uma linguagem limitada de perguntas [@gadotti2024]. **Como investigar:** montar um painel com dados inventados, pôr uma resposta secreta e medir quantas perguntas um buscador automático leva para achá-la, com e sem orçamento. **Ameaça:** dado inventado costuma ser mais regular que o real, e isso favorece quem defende.
:::

::: aberto Proteger sem apagar os grupos pequenos
O estudo dos censos brasileiros achou estudantes únicos sobretudo em escolas rurais, indígenas e quilombolas [@alvim2022, p. 390]. Não encontramos nesta busca avaliação de como esses grupos preferem aparecer nas estatísticas. **Como investigar:** oficinas com as comunidades, com três versões da mesma tabela: suprimida, somada a vizinhos e com ruído. **Ameaça:** quem aceita ir à oficina já confia em quem a organiza.
:::

## Leve isto para a segunda-feira
1. Troque "anonimizado" por uma frase com quem, o quê, com que meio e até quando.
2. Procure códigos escondidos que se recalculam: dígitos verificadores, resumos sem chave.
3. Dê uma chave por finalidade, e tire a tabela de tokens do mesmo servidor e da mesma cópia de segurança.
4. Rode o teste no arquivo final, depois da última limpeza.
5. Antes de publicar, ponha a versão anterior ao lado.
6. Pergunte se dá para recolher. Se não dá, publique totais.
7. Diga quem ficou fora da tabela, sem dizer onde.

**O que mudaria esta aula.** O guia definitivo da ANPD, que pode fixar padrões e nomes. A versão final das orientações europeias. Um estudo que contasse danos reais, e não só possibilidades. Até lá, a regra da primeira passada continua boa: teste a combinação que sobrou. Agora você sabe também perguntar *sobrou para quem*, e escrever a resposta com um número ou com um caminho.
