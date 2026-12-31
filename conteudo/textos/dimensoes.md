# ideia
## Cada pergunta precisa de uma testemunha diferente
A parte curta fez seis perguntas e deu uma conta a cada uma. Cinco contas leram a tabela. A sexta precisou de um telefonema. Essa diferença vale mais do que os nomes das dimensões.

Pergunte, para cada uma, **quem consegue desmentir o número**:

| Dimensão | O que pode desmentir | Onde está |
|---|---|---|
| Completude de uma coluna | a célula vazia | na linha |
| Validade | a regra | fora dos dados, escrita por alguém |
| Consistência | outro valor | na mesma linha ou em outra tabela |
| Unicidade | outra linha | na mesma tabela |
| Prazo | o relógio e quem espera o dado | fora |
| Completude da tabela inteira | a lista de quem deveria estar lá | fora |
| Exatidão | o mundo | fora |

```svg alt="Em cima, quatro testemunhas que moram nos dados ou na regra. Embaixo, três que moram fora: a lista de quem deveria estar, quem usa e o mundo" legenda="Leia cada caixa como quem pode desmentir a nota. As de cima cabem em uma consulta. As de baixo pedem outra pessoa."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><text x="200" y="24" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">dá para medir sem sair da sala</text><rect x="12" y="36" width="184" height="50" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" opacity="1"/><text x="104" y="57" fill="#e6edf3" font-size="15" text-anchor="middle">a linha</text><text x="104" y="77" fill="#34d399" font-size="15" text-anchor="middle">completude</text><rect x="204" y="36" width="184" height="50" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" opacity="1"/><text x="296" y="57" fill="#e6edf3" font-size="15" text-anchor="middle">a regra</text><text x="296" y="77" fill="#34d399" font-size="15" text-anchor="middle">validade</text><rect x="12" y="94" width="184" height="50" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" opacity="1"/><text x="104" y="115" fill="#e6edf3" font-size="15" text-anchor="middle">outra linha</text><text x="104" y="135" fill="#34d399" font-size="15" text-anchor="middle">unicidade</text><rect x="204" y="94" width="184" height="50" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" opacity="1"/><text x="296" y="115" fill="#e6edf3" font-size="15" text-anchor="middle">outra tabela</text><text x="296" y="135" fill="#34d399" font-size="15" text-anchor="middle">consistência</text><path d="M12 164H388" stroke="#a9b7c6" stroke-width="2" fill="none" stroke-dasharray="6 5"/><text x="200" y="190" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">é preciso chamar alguém</text><rect x="8" y="202" width="124" height="84" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" opacity="1"/><text x="70" y="226" fill="#e6edf3" font-size="15" text-anchor="middle">lista de quem</text><text x="70" y="246" fill="#e6edf3" font-size="15" text-anchor="middle">deveria estar</text><text x="70" y="274" fill="#facc15" font-size="15" text-anchor="middle">quem faltou</text><rect x="138" y="202" width="124" height="84" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" opacity="1"/><text x="200" y="226" fill="#e6edf3" font-size="15" text-anchor="middle">quem usa,</text><text x="200" y="246" fill="#e6edf3" font-size="15" text-anchor="middle">com o relógio</text><text x="200" y="274" fill="#facc15" font-size="15" text-anchor="middle">prazo</text><rect x="268" y="202" width="124" height="84" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" opacity="1"/><text x="330" y="226" fill="#e6edf3" font-size="15" text-anchor="middle">o mundo:</text><text x="330" y="246" fill="#e6edf3" font-size="15" text-anchor="middle">a pessoa real</text><text x="330" y="274" fill="#facc15" font-size="15" text-anchor="middle">exatidão</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M200 152V198"/></circle></svg>
```

Uma tabela sozinha responde à metade de cima. Para a metade de baixo, alguém precisa sair da sala. É por isso que os painéis costumam mostrar muito bem as primeiras e calar sobre as últimas.

## Dá para definir tudo com duas tabelas, uma delas imaginária
Razniewski e Nutt trabalham com uma ideia que vem de Motro e de Halevy: um banco só pode ser incompleto em relação a outro, que se supõe completo. Eles chamam os dois de banco disponível e banco **ideal**, e supõem que o disponível só tem coisas verdadeiras [@razniewski2011, p. 750]. O trabalho de Motro, de 1989, admite os dois defeitos: falta o que é verdade e sobra o que é falso [@motro1989].

::: definicao Completa, correta e válida
Seja $T$ a tabela que existe e $D$ a tabela ideal, com uma linha certa para cada coisa do mundo que interessa. Seja $R$ o conjunto de regras.
- **Completude** de $T$: a fração de $D$ que está em $T$.
- **Correção** de $T$: a fração de $T$ que está em $D$.
- **Validade** de $T$: a fração das linhas de $T$ que obedece a $R$.
:::

As duas primeiras olham a mesma interseção e dividem por coisas diferentes. Quem conhece classificadores reconhece a cobertura e a precisão. As duas dependem de $D$, que ninguém tem. A terceira só depende de $T$ e de $R$, que estão na sua máquina. **A validade é o que dá para medir sem sair da sala, e a correção é o que se queria saber.**

As regras, se forem boas, são verdadeiras em $D$. Então toda linha que quebra uma regra está errada. O contrário não vale, e a pessoa 7 da parte curta é a prova: obedece a tudo e está errada.

## Quatro defeitos tirados de um desenho, e uma discussão que continua
A lista de seis tem uma história de escolhas. Em 1996, Yair Wand e Richard Wang contaram as dimensões que apareciam na literatura. A exatidão liderava, com 25 citações, seguida de confiabilidade, prazo, relevância e completude [@wand1996, p. 92]. Eles reclamaram de que se usava a palavra "exato" sem definição, ou definida como "correto", o que não ajuda [@wand1996, p. 87].

A proposta foi partir de um desenho. O mundo tem estados. O sistema tem estados. Um bom sistema leva cada estado do mundo a um estado seu, e permite voltar. O que pode dar errado?

| O que falha na ligação | Exemplo deles, ou nosso | O dado fica |
|---|---|---|
| um estado do mundo não tem lugar no sistema | o cadastro só aceita endereço do próprio país | incompleto |
| dois estados do mundo caem no mesmo lugar | um campo de telefone, sem dizer se é da casa ou do trabalho | ambíguo |
| o sistema aceita um estado que não corresponde a nada | idade 250 (nosso) | sem sentido |
| a pessoa registra o estado errado | 52 no lugar de 25 (nosso) | incorreto |

Os dois primeiros exemplos são do artigo [@wand1996, p. 91]. Repare no que **não** está na lista. A consistência não aparece como dimensão própria: para eles, ela é o sintoma de um dos quatro defeitos [@wand1996, p. 93]. E a completude deles não fala em célula vazia. Fala de um formulário em que uma pessoa real não cabe. Guarde essa versão. Ela volta em "Quebre de propósito".

Quase trinta anos depois, Anders Haug contestou partes desse modelo e propôs três dimensões, exatidão, completude e concisão, ligadas a seis defeitos de valor [@haug2024]. Lemos o resumo. A disputa mostra que "as seis dimensões" são um acordo de trabalho, e não uma descoberta como a dos elementos químicos.

## A mesma palavra mede coisas diferentes em cada casa
Se a lista é um acordo, convém saber qual. Compare quatro fontes públicas:

| Palavra | Guia britânico, da DAMA UK [@govuk2021] | Prontuário eletrônico, revisão de 95 artigos [@weiskopf2013] | Ferramenta da Amazon [@schelter2018, p. 1782-1783] |
|---|---|---|---|
| Faixa de valores aceitos | validade | plausibilidade, em parte | **consistência** |
| Linha repetida | unicidade | não aparece como dimensão | **consistência** |
| Valor igual ao do mundo | exatidão | correção | exatidão semântica |
| Valor que existe na lista permitida | validade | plausibilidade, em parte | exatidão **sintática** |

Na ferramenta da Amazon, `isUnique` e `isInRange` são restrições de consistência. No guia britânico, seriam de unicidade e de validade. Na revisão dos prontuários, "validade" foi um dos nomes encontrados para plausibilidade, e "exatidão" aparece em mais de uma coluna da tabela de sinônimos.

No Brasil, Cláudia Lima e colegas leram 78 estudos sobre os sistemas de informação em saúde e adotaram nove dimensões. A mais avaliada não está entre as seis: **confiabilidade**, a concordância entre duas medições feitas em condições parecidas, com 43 de 128 avaliações. Consistência teve 3, e não-duplicidade, 4 [@lima2009, p. 2097-2099].

Veiga e colegas, no Brasil e fora dele, tiram daí uma regra para registros de espécies: não existe acordo sobre um bom conjunto de dimensões, e qualquer medida bem definida e útil para o uso pode ser uma. O que não pode faltar é o **contexto**: completude de quê, e de um registro ou do conjunto inteiro [@veigaplos2017, seção sobre dimensões].

A consequência é prática. Quando duas áreas disserem "a nossa consistência é 97%", peça as consultas antes de comparar. **O nome abre a conversa. A conta fecha.**

## O que fica com as aulas vizinhas
Ligar a qualidade a uma decisão, somar notas e pôr preço no atraso estão em [aula:metricadado]. Os alertas de idade, quantidade e formato, em [aula:frescor]. Juntar fichas da mesma pessoa escrita de dois jeitos, em [aula:mestreerp]. O que fazer quando a regra dispara, em [aula:gate]. Aqui a pergunta é anterior: **o que cada número consegue provar, e o que ele deixa passar?**

# imagine
## A caixa de mangas ensina a separar, e esconde três coisas
**Onde acerta.** Contar, comparar o peso e provar são gestos diferentes, com preços diferentes. Contar as mangas custa um minuto. Provar uma custa a manga.

**Onde engana.** Provar destrói a fruta, e por isso dona Célia prova só uma. Conferir um dado não o destrói. O que limita é outra coisa: o tempo da pessoa que atende o telefone, e a paciência dela com a terceira ligação do mês. A amostra pequena de uma tabela é escolha de custo, e pode crescer.

**O que esconde.** Primeiro, a nota fiscal também erra. Se o peso não bate, a balança pode estar certa e a nota errada, ou o contrário. Segundo, a manga verde é ótima para quem vai fazer picles e ruim para quem vai comer hoje: "boa" depende de quem compra. Terceiro, Célia sabe que pediu quarenta mangas. Muita tabela chega sem que ninguém saiba quantas linhas deveriam estar lá. Sem o pedido, contar não confere nada.

# preveja
## Quatro notas altas não dizem quantas linhas estão limpas
As notas da parte curta foram 80, 90, 90 e 90, sem contar a exatidão. Antes de rodar, arrisque: em quantas das dez linhas nenhuma regra falha?

```sql rodar
WITH leitores(linha, id, email, idade, retirou, devolveu) AS (
  VALUES (1, 1, 'ana@ex.org', 34, 1, 5),
         (2, 2, 'davi@ex.org', 250, 1, 4),
         (3, 3, NULL, 19, 2, 6), (4, 4, NULL, 61, 2, 7),
         (5, 5, 'iara@ex.org', 45, 3, 2),
         (6, 6, 'noa@ex.org', 28, 3, 8),
         (7, 7, 'rui@ex.org', 52, 4, 8),
         (8, 8, 'zilda@ex.org', 70, 4, 9),
         (9, 9, 'caio@ex.org', 12, 5, 9),
         (10, 9, 'caio@ex.org', 12, 5, 9)),
falhas AS (
  SELECT linha, id,
    (email IS NULL)::INT + (idade NOT BETWEEN 0 AND 120)::INT
    + (devolveu < retirou)::INT
    + (row_number() OVER (PARTITION BY id ORDER BY linha) > 1)::INT
      AS n
  FROM leitores)
SELECT count(*) AS linhas,
       count(*) FILTER (WHERE n = 0) AS sem_falha,
       list(id ORDER BY linha) FILTER (WHERE n = 0) AS quais
FROM falhas;
```

Cinco. As notas eram 80 e 90, e metade da tabela tem algum problema. Os defeitos caíram em linhas diferentes, então se somaram: 20 + 10 + 10 + 10 = 50. Se tivessem caído nas mesmas duas linhas, seriam oito limpas. As quatro notas são compatíveis com qualquer número entre cinco e oito, e quem lê o painel não sabe qual. O limite que explica os dois extremos está provado em [aula:metricadado], para prazos em série. Mostre as duas coisas: a nota de cada dimensão e a parte das linhas **sem nenhuma falha**.

E leia a lista de novo. A pessoa 7 está entre as limpas, com a idade errada.

## "Se passou em todas as regras, o que sobrou deve estar certo"
O 52 da pessoa 7 é um 25 com os algarismos trocados. Quantas trocas dessas a regra "entre 0 e 120" pega? Faça a conta: qualquer idade de 10 a 99, com os algarismos trocados, vira um número de 1 a 99. Está sempre na faixa. A regra pega **zero** por cento desse erro, e continuará pegando zero se você a rodar de hora em hora.

O problema não é a regra ser fraca. Ela faz bem outro trabalho. Cada regra tem um conjunto de erros que consegue ver, e a nota dela só fala desse conjunto. Os números de documento seguem outro caminho: carregam um algarismo a mais, calculado a partir dos outros, para que a troca de vizinhos quebre a conta. A prova está em [aula:nfe]. A lição é geral. **Para ver um erro, alguém precisa ter guardado informação a mais**: um algarismo, um segundo campo, uma segunda pessoa.

## "Cem por cento preenchida"
Um número de completude tem um denominador, e quase nunca o mostra. Em uma escola de música com 200 estudantes, a secretaria tem 180 fichas, e 171 trazem telefone.

| Denominador | Conta | Resultado |
|---|---|---|
| Fichas | 171 de 180 | 95% |
| Estudantes | 171 de 200 | 85,5% |
| Estudantes menores de idade, 120, com telefone de responsável em 90 | 90 de 120 | 75% |

O primeiro é o que o banco calcula sozinho. O terceiro é o que importa no dia em que uma criança passa mal. Os vinte que não têm ficha não aparecem em consulta nenhuma, porque **linha que não existe não fica vazia**.

# rodar
## Plante erros conhecidos e veja quem os encontra
Em uma tabela de verdade, ninguém sabe quantos erros existem, e por isso ninguém sabe quantos as regras perdem. Em uma tabela inventada, dá para saber. O programa cria seis mil fichas certas, planta seis tipos de erro e aplica quatro regras: campo preenchido, idade de 0 a 120, bairro que combina com o CEP e `id` sem repetição.

```python rodar
import random

random.seed(8)
bairros = {"57010": "Farol", "57020": "Poço", "57030": "Jaó"}


def plantar(n):
    tabela = []
    for i in range(n):
        cep = random.choice(list(bairros))
        idade = random.randint(18, 79)
        tipo = "sem erro"
        bairro = bairros[cep]
        s = random.random()
        if s < 0.02:
            tipo, idade = "campo vazio", None
        elif s < 0.04:
            tipo, idade = "tecla a mais", idade * 10
        elif s < 0.06:
            tipo = "bairro trocado"
            outros = [b for b in bairros.values() if b != bairro]
            bairro = random.choice(outros)
        elif s < 0.08 and idade % 11:
            tipo = "algarismos trocados"
            idade = idade % 10 * 10 + idade // 10
        elif s < 0.10:
            tipo = "pessoa que faltou"
        if tipo != "pessoa que faltou":
            tabela.append((i, idade, cep, bairro, tipo))
        if 0.10 <= s < 0.12:
            tabela.append((i, idade, cep, bairro, "linha repetida"))
    return tabela


def conferir(tabela):
    vistos, erros, achados = set(), {}, {}
    for i, idade, cep, bairro, tipo in tabela:
        alarme = idade is None or not 0 <= idade <= 120 or bairros[cep] != bairro or i in vistos
        vistos.add(i)
        erros[tipo] = erros.get(tipo, 0) + 1
        achados[tipo] = achados.get(tipo, 0) + alarme
    return len(vistos), erros, achados


pessoas, erros, achados = conferir(plantar(6000))
faltou = 6000 - pessoas
del erros["sem erro"]
for tipo in sorted(erros):
    a, b = erros[tipo], achados[tipo]
    print(f"{tipo:20} {a:4} erros, {b:4} achados")
print(f"{'pessoa que faltou':20} {faltou:4} erros,    0 achados")
```

```svg alt="Seis tipos de erro plantados. Quatro foram achados por inteiro: 134, 111, 125 e 122. Dois não foram achados: 112 algarismos trocados e 134 pessoas que faltaram" legenda="Cada barra é um tipo de erro. Verde cheio foi achado; vermelho tracejado passou por todas as regras. Não há barra pela metade."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="160" y="35" fill="#e6edf3" font-size="15" text-anchor="end">campo vazio</text><rect x="170" y="14" width="154" height="28" rx="4" fill="#34d399"/><text x="332.1" y="35" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">134</text><text x="160" y="72" fill="#e6edf3" font-size="15" text-anchor="end">tecla a mais</text><rect x="170" y="51" width="128" height="28" rx="4" fill="#34d399"/><text x="305.65" y="72" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">111</text><text x="160" y="109" fill="#e6edf3" font-size="15" text-anchor="end">bairro trocado</text><rect x="170" y="88" width="144" height="28" rx="4" fill="#34d399"/><text x="321.75" y="109" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">125</text><text x="160" y="146" fill="#e6edf3" font-size="15" text-anchor="end">linha repetida</text><rect x="170" y="125" width="140" height="28" rx="4" fill="#34d399"/><text x="318.29999999999995" y="146" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">122</text><text x="160" y="199" fill="#e6edf3" font-size="15" text-anchor="end">algarismos trocados</text><rect x="170" y="178" width="129" height="28" rx="4" fill="#2a1518" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="306.79999999999995" y="199" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">112</text><text x="160" y="236" fill="#e6edf3" font-size="15" text-anchor="end">pessoa que faltou</text><rect x="170" y="215" width="154" height="28" rx="4" fill="#2a1518" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="332.1" y="236" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">134</text><path d="M12 168H388" stroke="#a9b7c6" stroke-width="2" fill="none" stroke-dasharray="6 5"/><text x="110" y="268" fill="#34d399" font-size="15" text-anchor="middle">■ as regras veem</text><text x="290" y="268" fill="#fb8b8b" font-size="15" text-anchor="middle">□ ninguém vê</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M170 28H324"/></circle></svg>
```

As quatro regras acharam 492 de 738 erros, dois em cada três. O número final é inventado, porque nós escolhemos a mistura. O que não é inventado é o formato: **as regras acham tudo dos tipos que enxergam e nada dos outros.** Não existe meio-termo que melhore com mais servidores. Quem quer ver a troca de algarismos precisa de outra testemunha. Quem quer ver a pessoa que faltou precisa de uma lista vinda de fora.

O experimento é generoso. Os erros reais não vêm em caixas separadas, e as regras reais também acusam linhas certas.

## O mesmo teste, com dados de verdade
Abedjan e colegas fizeram essa conta em 2016, com cinco conjuntos de dados em que se conhecia o valor certo e um grupo de ferramentas de detecção. Juntaram tudo o que as ferramentas acusaram [@abedjan2016, p. 999 e 1002]:

| Conjunto de dados | Erros achados por todas as ferramentas juntas | Do que elas acusaram, quanto era erro |
|---|---|---|
| Fornecedores de uma universidade | 92% | 24% |
| Sistema interno de uma farmacêutica | 85% | 33% |
| Capturas de animais em pesquisa de campo | 57% | 13% |
| Referências bibliográficas | 85% | 47% |
| Endereços, com erros plantados | 99% | 39% |

Três leituras. A última linha tem erros artificiais, como os nossos, e é a mais fácil; os autores pedem que a pesquisa pare de usar defeitos sintéticos [@abedjan2016, p. 1000]. A do meio é a que mais se parece com a pessoa 7: ali, a maioria dos erros tinha valor válido, do domínio certo, e falso [@abedjan2016, p. 1000]. E a terceira coluna tem preço. Com 24%, três em cada quatro alarmes são tempo de alguém conferindo uma célula certa.

::: limite O que este estudo mede
São cinco conjuntos, escolhidos porque havia uma resposta certa, e ferramentas configuradas por quem pesquisa. O que restou sem achar foi examinado à mão. O número não vale para a sua tabela. A ordem de grandeza da surpresa, sim.
:::

O retrato das ferramentas à venda combina com isso. Ehrlinger e Wöß partiram de 667 programas e examinaram 13 a fundo. **Uma só** trazia uma medida de exatidão, e ela pedia que a pessoa apontasse uma tabela de referência. Nenhuma trazia medida pronta de consistência nem de prazo [@ehrlinger2022, p. 22-23]. Alguns fornecedores explicaram que medidas gerais assim não são viáveis e que os clientes não as pedem [@ehrlinger2022, p. 27].

## O jeito de digitar decide mais do que o jeito de conferir
Se a troca de algarismos é invisível depois, talvez o lugar de vê-la seja antes. Garza e colegas, em uma versão preliminar, reuniram 93 trabalhos sobre pesquisa clínica, publicados de 1978 a 2008, e juntaram as taxas de erro por método [@garza2023]:

```svg alt="Taxas de erro por método: digitar duas vezes 14, digitar uma vez 29, leitura óptica 74 e extrair do prontuário 657, a cada dez mil campos" legenda="Compare os comprimentos. As três primeiras copiam o que está escrito; a última exige interpretar. Faixas de 95%: 8 a 20, 24 a 35, 21 a 160 e 551 a 772."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="200" y="26" fill="#a9b7c6" font-size="15" text-anchor="middle">erros a cada 10 mil campos</text><text x="160" y="63" fill="#e6edf3" font-size="15" text-anchor="end">digitar duas vezes</text><rect x="170" y="42" width="4" height="28" rx="3" fill="#34d399"/><text x="182" y="63" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">14</text><text x="160" y="107" fill="#e6edf3" font-size="15" text-anchor="end">digitar uma vez</text><rect x="170" y="86" width="8" height="28" rx="3" fill="#6aaeff"/><text x="185.83" y="107" fill="#6aaeff" font-size="15" text-anchor="start" font-weight="700">29</text><text x="160" y="151" fill="#e6edf3" font-size="15" text-anchor="end">leitura óptica</text><rect x="170" y="130" width="20" height="28" rx="3" fill="#c084fc"/><text x="197.98" y="151" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">74</text><text x="160" y="195" fill="#e6edf3" font-size="15" text-anchor="end">extrair do prontuário</text><rect x="170" y="174" width="177" height="28" rx="3" fill="#fb8b8b"/><text x="355.39" y="195" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">657</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M170 188H347"/></circle></svg>
```

Digitar duas vezes e comparar deu metade do erro de digitar uma. A distância grande é outra: **ler um prontuário e escolher o que transcrever** errou 6,57% dos campos, mais de vinte vezes a digitação simples. Os autores avisam que quase todos os estudos observam um método só, sem comparação. A diferença entre barras pode vir de estudos diferentes, e não só dos métodos.

A leitura da aula é modesta. Quando o dado nasce de uma interpretação, "qual é o diagnóstico principal?", a segunda pessoa vale mais do que a décima regra. Quando nasce de uma cópia, evite a cópia.

## Quanto de cada dimensão, para qual uso
Os mínimos da parte curta foram escolhidos "pelo uso". Dá para ver que o uso muda até **quais** dimensões importam. Mohammed e colegas sujaram conjuntos de dados aos poucos e mediram 19 algoritmos de aprendizado de máquina. Repetir linhas teve efeito baixo nas três tarefas estudadas. Apagar valores e errar os atributos teve efeito alto. O efeito de errar a resposta de treino foi alto em classificação e em regressão, e baixo em agrupamento [@mohammed2022, p. 41 do arXiv].

Compare com a folha de pagamento:

| Defeito | Treinar um modelo | Pagar salários |
|---|---|---|
| Linha repetida | quase não muda o resultado | alguém recebe duas vezes |
| Um valor vazio em mil | o modelo costuma aguentar | uma pessoa fica sem salário |
| Data de ontem | tanto faz | tanto faz, menos no dia 5 |

A comparação é da aula. A mesma tabela, com as mesmas notas, serve a um uso e falha no outro. Por isso a nota não pertence à tabela. Pertence ao par **tabela e uso**. Os autores estudaram sujeira artificial, uma dimensão por vez. Eles mesmos recomendam manter a qualidade alta onde o erro machuca, ainda que a média do modelo não mude [@mohammed2022, p. 40 do arXiv].

# linhas
## Linha 1: completa para quê?
Uma célula vazia pode querer dizer quatro coisas: não se aplica, a pessoa não tem, a pessoa tem e não informou, ou ninguém perguntou. `count(email)` põe as quatro no mesmo saco. O artigo da ferramenta da Amazon dá o exemplo do tamanho do sapato em um catálogo de *notebooks*: ali o vazio está certo, e os autores só medem a completude onde o campo se aplica [@schelter2018, p. 1782].

O passo seguinte é ligar a falta à pergunta. Razniewski e Nutt contam o caso que motivou o trabalho deles: a província de Bolzano, na Itália, mantém um banco escolar que cada escola alimenta por conta própria e que está sempre incompleto. Dele saem as estatísticas para abrir e fechar turmas [@razniewski2011, p. 749]. Ninguém vai completar tudo. A pergunta útil é: **que parte precisa estar completa para que esta estatística esteja certa?**

::: experimento A mesma falta, duas perguntas
A biblioteca tem três ramais. O ramal Norte ainda não mandou as retiradas de março. Compare o que a tabela diz com o que aconteceu.
```sql rodar
WITH ideal(ramal, genero, retiradas) AS (
  VALUES ('Centro', 'poesia', 40), ('Centro', 'infantil', 90),
         ('Sul', 'poesia', 15), ('Sul', 'infantil', 60),
         ('Norte', 'infantil', 75)),
chegou AS (SELECT * FROM ideal WHERE ramal <> 'Norte')
SELECT 'poesia na rede' AS pergunta,
       (SELECT sum(retiradas) FROM chegou
        WHERE genero = 'poesia') AS tabela,
       (SELECT sum(retiradas) FROM ideal
        WHERE genero = 'poesia') AS mundo
UNION ALL
SELECT 'infantil na rede',
       (SELECT sum(retiradas) FROM chegou
        WHERE genero = 'infantil'),
       (SELECT sum(retiradas) FROM ideal
        WHERE genero = 'infantil')
ORDER BY pergunta;
```
:::

A poesia está certa, embora falte um ramal inteiro, porque o Norte não tem livros de poesia. O total infantil perdeu um terço. Quem sabe que o Norte não empresta poesia é a coordenadora do acervo, e não o banco. Escreva essa frase ao lado da tabela: "completa para Centro e Sul até março; no Norte, sem poesia". Os dois autores chamam declarações assim de **completude de tabela**, e estudam quando elas garantem a **completude da consulta** [@razniewski2011, p. 750-751]. Uma frase dessas vale mais do que "83% completa".

## Linha 2: três contas de unicidade para a mesma tabela
A pessoa 9 aparece duas vezes. A parte curta calculou 90%. Outra pessoa, honesta, calcularia outra coisa.

```sql rodar
WITH leitores(id) AS (
  VALUES (1), (2), (3), (4), (5), (6), (7), (8), (9), (9)),
por_id AS (SELECT id, count(*) AS n FROM leitores GROUP BY id)
SELECT round(100.0 * count(*) / sum(n), 1) AS ids_por_linha,
       round(100.0 * count(*) FILTER (WHERE n = 1) / sum(n), 1)
         AS linhas_sem_par,
       round(100.0 * count(*) FILTER (WHERE n = 1) / count(*), 1)
         AS ids_sem_par
FROM por_id;
```

São 90%, 80% e 88,9%. A primeira conta quantas linhas sobrariam depois da limpeza. A segunda, quantas linhas dá para usar sem olhar. A terceira, quantas pessoas não têm problema. Com um `id` repetido cem vezes, a primeira despenca e a terceira quase não se mexe. **Escreva a consulta ao lado da porcentagem**, porque a palavra não distingue as três.

As três têm o mesmo ponto cego: comparam `id`. Se Caio foi cadastrado de novo com outro número, todas dão 100%. Achar a mesma pessoa com dois códigos pede comparar nomes, datas e endereços, em pares. Com $n$ fichas há $n(n-1)/2$ pares: dez mil fichas dão quase 50 milhões. Mesmo que só um par em cada milhão coincida por acaso, são 50 coincidências falsas. Por isso a resposta honesta tem três valores, e não dois: é a mesma pessoa, não é, e **não dá para saber**. O método, e de onde vêm as três, estão em [aula:mestreerp].

Fica daqui um aviso sobre justiça. Harron e colegas lembram que a ligação entre fichas falha mais em alguns grupos do que em outros, e que as taxas podem ser menores em populações vulneráveis [@harron2017]. Quem muda de sobrenome ou tem o nome escrito de três jeitos aparece mais vezes, ou some. Uma unicidade de 99% pode esconder que o 1% tem endereço.

## Linhas 3 e 4: uma regra quebrada acusa um grupo, e não um culpado
A linha 5 diz que Iara devolveu antes de retirar. Qual das duas datas está errada? A regra não sabe.

::: teorema A regra localiza até o conjunto que ela compara
Seja uma regra que compara os campos $c_1, \dots, c_k$ de uma linha, e uma linha que a quebra. Então ao menos um dos $k$ valores está errado. Se cada campo, trocado sozinho, consegue fazer a regra passar, a regra não permite dizer qual deles é.
:::

::: demonstracao
A regra é verdadeira no mundo. Se todos os $k$ valores estivessem certos, a linha seria a do mundo e obedeceria. Logo, ao menos um está errado. Para a segunda parte, tome o campo $c_i$ e o valor que faz a regra passar. Existe um mundo compatível com a regra em que só $c_i$ está errado e os outros estão certos. Isso vale para cada $i$. Os $k$ mundos produzem a mesma linha gravada, e quem só vê a linha não os distingue.
:::

Três saídas honestas: pedir a quem registrou; trazer um terceiro campo, como a hora do sistema; ou responder só o que não depende da dúvida. A última tem uma teoria. Arenas, Bertossi e Chomicki, em 1999, chamaram de **resposta consistente** a que sai igual em todos os consertos possíveis do banco [@arenas1999]. Lemos o resumo. Veja a ideia em tamanho pequeno. A ficha de Rui tem dois bairros:

```sql rodar
WITH fichas(id, nome, bairro, cidade) AS (
  VALUES (7, 'Rui', 'Farol', 'Maceió'), (7, 'Rui', 'Poço', 'Maceió'),
         (8, 'Zilda', 'Poço', 'Maceió'))
SELECT id,
       CASE WHEN count(DISTINCT bairro) = 1 THEN min(bairro) END
         AS bairro_certo,
       CASE WHEN count(DISTINCT cidade) = 1 THEN min(cidade) END
         AS cidade_certa
FROM fichas GROUP BY id ORDER BY id;
```

Não sabemos o bairro de Rui, e sabemos a cidade. Os dois consertos possíveis concordam nela. Quem precisa contar leitores por cidade pode trabalhar hoje. Quem vai mandar uma carta, não. A alternativa comum, "fica com a última", escolhe um bairro sem avisar.

## As regras também podem estar erradas
Existem regras que valem só para uma parte dos dados. No exemplo de Fan e colegas, o código postal determina a rua, mas só para clientes do Reino Unido [@fan2008, p. 2]. Eles chamam isso de **dependência funcional condicional**, e contam que violações desse tipo apareciam em empresas de telecomunicação como serviço prestado e não cobrado, ou conserto atrasado [@fan2008, p. 3].

A novidade trouxe um risco. Com regras condicionais, um conjunto pode se contradizer, e então **nenhuma linha consegue obedecer a todas**. Decidir se um conjunto delas é contraditório é um problema NP-completo no caso geral [@fan2008, p. 8]. Em casos pequenos, teste todas as combinações:

```sql rodar
WITH possiveis AS (
  SELECT * FROM (VALUES ('estudante'), ('adulto')) AS p(tipo),
                (VALUES (0), (5)) AS t(taxa),
                (VALUES (true), (false)) AS r(tem_responsavel))
SELECT count(*) AS combinacoes,
       count(*) FILTER (
         WHERE (tipo <> 'estudante' OR taxa = 0)
           AND (tipo <> 'estudante' OR tem_responsavel)
           AND (NOT tem_responsavel OR taxa = 5)) AS passam,
       count(*) FILTER (
         WHERE tipo = 'estudante' AND taxa = 0
           AND tem_responsavel
           AND (NOT tem_responsavel OR taxa = 5)) AS estudantes_passam
FROM possiveis;
```

Três regras, cada uma razoável: estudante não paga taxa; estudante tem responsável; quem tem responsável paga 5. Nenhuma ficha de estudante passa. O painel vai mostrar a consistência caindo toda vez que alguém matricular um estudante, e a culpa parecerá do balcão. **Antes de rodar as regras nos dados, rode-as entre si.**

## Linha 5: a conta de prazo não tem teto
`date_diff` devolve dias, e não uma porcentagem. É uma virtude. Transformar dias em nota exige escolher quando o dado "vence", e essa escolha é de quem usa. O artigo de Wand e Wang separa três coisas que a palavra mistura: a rapidez com que o sistema registra a mudança, a rapidez com que o mundo muda e a hora em que alguém usa o dado. Só a primeira depende de quem desenha o sistema [@wand1996, p. 93]. A medida da primeira está em [aula:frescor].

Eles notam uma ligação que quase todo painel perde. Se duas partes do sistema são atualizadas em horas diferentes, cada uma pode estar certa e as duas juntas mostrarem um estado que nunca existiu [@wand1996, p. 92]. **Atraso desigual aparece como inconsistência.** Antes de abrir um chamado por dados que não combinam, compare a hora de cada um.

## Linhas 7 e 8: a amostra também tem um conferente que erra
Três acertos em quatro dão 75%. Já sabemos que quatro casos dizem pouco; a faixa em volta de uma proporção pequena está em [aula:metricadado]. Há outra dúvida, menos lembrada: **quem disse que o telefonema está certo?** A pessoa pode arredondar a idade, ou quem atendeu pode ser o irmão.

::: teorema O conferente imperfeito
A tabela está certa em uma fração $A$ dos casos. O conferente acerta uma fração $s$ das vezes, com $s > 1/2$, sem relação com o acerto da tabela. Seja $o$ a fração em que os dois concordam. Então
$$ \frac{o - (1 - s)}{2s - 1} \;\le\; A \;\le\; \frac{o}{s} $$
:::

::: demonstracao
Os dois concordam quando ambos acertam, o que acontece em $As$, ou quando ambos erram do mesmo jeito. A segunda parte vale $(1 - A)(1 - s)c$, em que $c$ está entre 0 e 1 e diz com que frequência dois erros coincidem. Logo $o = As + (1 - A)(1 - s)c$.

Com $c \ge 0$, $o \ge As$, e sai o limite de cima. Com $c \le 1$, $o \le As + (1 - A)(1 - s) = (1 - s) + A(2s - 1)$, e sai o de baixo, porque $2s - 1$ é positivo.
:::

```python rodar
def observada(exata, acerto):
    return exata * acerto


for exata in (0.98, 0.90):
    for acerto in (1.0, 0.95, 0.80):
        concorda = observada(exata, acerto)
        culpa = (1 - exata) / (1 - concorda)
        print(
            f"tabela {exata:.0%}, conferente {acerto:.0%}:",
            f"concordam {concorda:.1%};",
            f"tabela errada em {culpa:.0%} das diferenças",
        )
```

Uma tabela com 98% de acerto, conferida por alguém que acerta 95% das vezes, concorda em 93,1% dos casos. Se os erros dos dois nunca coincidem, só 29% das diferenças são erro da tabela. **As outras sete em cada dez são erro da conferência.** Quem "corrige" a tabela com o telefonema, sem uma terceira olhada, estraga mais do que conserta.

O fenômeno é velho conhecido da medicina. Rogan e Gladen mostraram, em 1978, que a fração de testes positivos é uma estimativa ruim da frequência de uma doença, e deram a correção [@rogan1978]. A regra prática: diferença não é erro. Diferença é um caso para alguém olhar de novo, com os dois valores na mão.

# quebre
## Melhorar uma nota pode estragar outra
O gestor que tirou a média, na parte curta, ainda deixou as notas à vista. Há um erro mais discreto: mexer nos dados para a nota subir. Três consertos comuns, aplicados às dez linhas da biblioteca:

| Conserto | Sobe | Cai, sem aparecer |
|---|---|---|
| Apagar as fichas sem e-mail | completude, de 80 para 100 | duas pessoas somem da biblioteca |
| Preencher com "nao@tem.org" | completude, para 100 | dois e-mails falsos entram como verdadeiros |
| Trocar a idade 250 por 25 | validade, para 100 | alguém inventou uma idade, talvez certa |

Nenhum trouxe informação nova. A completude subiu nos dois primeiros, e o que se sabe sobre os leitores diminuiu. O teste é uma pergunta só: **depois do conserto, sabemos mais do que antes sobre alguma pessoa?** Se não, o que melhorou foi o painel.

## O vazio que se veste de resposta
Ronald Pearson deu nome a isso em 2006: **ausência disfarçada**, quando um "não sei" é gravado como um valor válido. Ele diz que as consequências podem ser sérias, e que o primeiro passo para achar é admitir que pode existir [@pearson2006].

De onde vem? Muitas vezes, do formulário. Belgacem e colegas estudaram campos obrigatórios que deixaram de fazer sentido para parte das pessoas. Quem preenche não pode seguir sem escrever algo, e escreve "@" ou "n/a". Em uma plataforma pública de dados biomédicos, mais da metade de quem preencheu tinha posto valores sem sentido em campos obrigatórios [@belgacem2023, p. 2 do arXiv].

Hua e Pei trabalharam com o caso difícil, em que o disfarce é um valor comum, e propuseram um método que não depende de conhecer o assunto [@hua2007]. Lemos os resumos dos dois trabalhos anteriores ao de Belgacem. Para começar, conte os valores mais repetidos em uma coluna que deveria variar:

```sql rodar
WITH cadastro AS (
  SELECT i AS id,
         CASE WHEN i % 100 < 71 THEN '82 9' || (10000000 + i * 7919)
              WHEN i % 100 < 77 THEN '82 8' || (10000000 + i * 104)
              WHEN i % 100 < 90 THEN '82 33330000'
              WHEN i % 100 < 97 THEN '00 000000000'
              ELSE '82 999999999' END AS telefone
  FROM range(1, 8401) AS t(i))
SELECT telefone, count(*) AS fichas,
       round(100.0 * count(*) / 8400, 1) AS parte
FROM cadastro GROUP BY telefone
HAVING count(*) > 5 ORDER BY fichas DESC;
```

Três telefones, 23% das fichas. O primeiro da lista é um número de verdade. A próxima seção conta de quem.

## O telefone da biblioteca
A rede de bibliotecas de Vila Aroeira, as pessoas e os números são fictícios.

Nádia cuida do relatório de qualidade. Em março, 71% das 8.400 fichas tinham telefone, e os avisos de atraso não chegavam a muita gente. Ela pediu que o campo virasse obrigatório. Em junho, a completude era de 100%. Selma, a diretora, levou o número à secretaria de cultura.

Em julho, Nádia rodou a consulta acima. O campeão, com 1.092 fichas, era o telefone do próprio balcão do ramal Centro.

Ela foi até lá com a folha impressa. Onofre, que coordena o atendimento, nem negou: "Fui eu que mandei. A fila das cinco e meia vai até a porta. Chega uma senhora sem telefone, o sistema não deixa gravar, e ela sai sem o livro? Pus o nosso." Nádia respondeu que ele tinha estragado três meses de dados. Ele perguntou se alguém tinha avisado que o campo ia travar. Ninguém tinha.

**O que cada um protegia.** Onofre protegia o empréstimo, que é a razão de a biblioteca existir. Nádia queria avisar quem atrasa antes da multa, e quem mais paga multa é quem não recebe o aviso. Selma precisava de um resultado para defender a verba do ano. Os três queriam a mesma leitora com o livro na mão.

A medida obrigatória também não tinha sido inútil. Das 2.436 fichas antes vazias, 504 ganharam telefones de verdade, porque a pergunta passou a ser feita. **O campo rendeu seis pontos, e o painel mostrou vinte e nove.**

```svg alt="Três barras. Março: 71 reais e 29 vazios. Junho: 77 reais e 23 falsos. Setembro: 78 reais e 22 vazios explicados" legenda="A altura azul é o que serve para avisar alguém. De março a junho ela subiu seis pontos, e o painel, vinte e nove."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="78" y="20" fill="#facc15" font-size="15" text-anchor="middle">painel: 71%</text><rect x="36" y="79" width="84" height="121" fill="#6aaeff"/><rect x="36" y="30" width="84" height="49" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="78" y="140" fill="#0f1419" font-size="18" text-anchor="middle" font-weight="700">71</text><text x="78" y="60.65" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">29</text><text x="78" y="220" fill="#e6edf3" font-size="15" text-anchor="middle">março</text><text x="202" y="20" fill="#facc15" font-size="15" text-anchor="middle">painel: 100%</text><rect x="160" y="69" width="84" height="131" fill="#6aaeff"/><rect x="160" y="30" width="84" height="39" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="202" y="140" fill="#0f1419" font-size="18" text-anchor="middle" font-weight="700">77</text><text x="202" y="55.55" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">23</text><text x="202" y="220" fill="#e6edf3" font-size="15" text-anchor="middle">junho</text><text x="326" y="20" fill="#facc15" font-size="15" text-anchor="middle">painel: 78%</text><rect x="284" y="67" width="84" height="133" fill="#6aaeff"/><rect x="284" y="30" width="84" height="37" fill="#123a2e" stroke="#34d399" stroke-width="2"/><text x="326" y="140" fill="#0f1419" font-size="18" text-anchor="middle" font-weight="700">78</text><text x="326" y="54.7" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">22</text><text x="326" y="220" fill="#e6edf3" font-size="15" text-anchor="middle">setembro</text><text x="20" y="248" fill="#6aaeff" font-size="15" text-anchor="start">■ telefone real</text><text x="210" y="248" fill="#fb8b8b" font-size="15" text-anchor="start">■ número falso</text><text x="20" y="272" fill="#a9b7c6" font-size="15" text-anchor="start">□ vazio sem motivo</text><text x="210" y="272" fill="#34d399" font-size="15" text-anchor="start">■ vazio explicado</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M100 86C130 60 130 60 156 70"/></circle></svg>
```

Nádia levou três caminhos à reunião:

| Caminho | O que ganha | Quem paga |
|---|---|---|
| Recusar os números falsos conhecidos | O painel cai para a verdade em uma semana | O balcão, que vai achar outro número; a leitora sem telefone |
| Voltar a ser opcional | A fila anda | Quem atrasa e não é avisado; a pergunta deixa de ser feita |
| Quatro respostas aceitas: o número, "não tem", "não quer informar", "perguntar depois" | Cada vazio passa a dizer o que é | Selma, que precisa corrigir o 100% em público; dez segundos a mais por ficha nova |

Escolheram a terceira. Em setembro, 78% tinham número, 9% não tinham telefone, 5% não queriam informar e 8% estavam para perguntar. Para os 14% do meio, o aviso passou a sair em papel, com a devolução anterior.

O preço caiu sobre Selma. Ela escreveu à secretaria que o 100% de junho era, na verdade, 77%. A resposta veio seca, com cópia para mais gente do que o necessário. Onofre também cedeu: dois atendentes passaram a clicar em "perguntar depois" para tudo, e foi ele quem teve de conversar com os dois. E Nádia ouviu, na frente de todos, que a regra dela tinha criado o dado falso. Era verdade. Ela não tinha ido ao balcão antes de pedir a trava.

### O que a pesquisa mostra dos dois lados
Zaheri, Famelis e Syriani puseram 15 pessoas para preencher formulários com dados que não cabiam neles. Em 920 situações dessas, só 2,3% ficaram sem tentativa: **quase sempre alguém dá um jeito**. Alguns jeitos preservavam a informação, como explicar em um campo de comentário. Outros a perdiam: diante de "massa com carne" e de um menu que não a oferecia, houve quem marcasse "massa vegetariana" [@zaheri2025, p. 8 e 11]. Os participantes eram, em maioria, estudantes de pós-graduação, em um experimento, sem fila na porta.

Há o outro lado. Em um hospital, Avidan e Weissman criaram campos que só ficam obrigatórios quando a situação clínica os pede. Em um ano, 99,6% de 12.290 registros de anestesia saíram completos, e os valores combinavam com a idade do paciente em mais de 98% dos casos [@avidan2012]. Lemos o resumo, e os próprios autores avisam que não houve comparação com outro desenho. O resultado não absolve a trava de Nádia. Aponta o que faltou a ela: a obrigação precisava saber **para quem** a pergunta faz sentido.

Volte à versão de Wand e Wang: incompleto é o sistema em que uma situação real não tem lugar. Uma leitora sem telefone é uma situação real. O formulário de março tinha um campo a menos, e não uma resposta a menos.

::: exercicio O campo que ninguém pode pular
Um posto que empresta bicicletas exige o e-mail. Em 40 dias, a completude foi a 100%, e 31% dos e-mails são `x@x.com`. A chefia quer punir quem digitou. Escreva a mensagem a ela, em até oito frases, com uma proposta e o que ela vai perder.
:::

::: solucao
Uma versão: "Os 31% mostram um problema do formulário, e a equipe de balcão foi quem o contornou para não recusar gente. Antes de falar em punição, passei duas horas lá: quem não tem e-mail são sobretudo pessoas mais velhas e adolescentes. Proponho aceitar três respostas: o e-mail, 'não tem' e 'prefere não dar'. O aviso de devolução para os dois últimos sai por papel. O número de completude vai cair de 100% para perto de 70%, e o senhor vai precisar explicar a queda; escrevo a nota. Em troca, saberemos quantas pessoas o aviso por e-mail nunca vai alcançar. Peço que a equipe receba um pedido de ajuda para limpar os falsos, e não uma advertência. Em 30 dias mostro quanto cada resposta aparece."

**Correção, de 0 a 5.** Trata o valor falso como efeito do desenho, sem negar que é falso (1). Mostra que ouviu o balcão (1). Propõe um lugar para cada situação real (1). Diz que o número vai cair e quem terá de explicar (1). Troca punição por um pedido concreto e mede depois (1).
:::

**Um degrau acima.** Quem é especialista lê 100% como um pedido de investigação: que situação real deixou de caber aqui? Quem dirige olha para o que recompensou. Selma comemorou o 100% em uma semana e levou três meses para perguntar se os avisos tinham aumentado. A equipe entendeu o recado antes dela: o número era o trabalho. Uma diretora que pergunta primeiro "quantas pessoas receberam o aviso?" torna o telefone do balcão inútil para quem quiser agradar.

## Milhões de pessoas vivas com mais de cem anos
Um caso real mostra que nem sempre vale a pena consertar, e que gente séria discorda disso em público.

O cadastro da seguridade social dos Estados Unidos registra quem tem número, e a data da morte quando ela é informada. Em 2015, o órgão de auditoria achou cerca de 6,5 milhões de pessoas com 112 anos ou mais e sem data de morte. No mundo inteiro, conheciam-se 35 pessoas vivas com essa idade [@ssa2015, p. 1 do relatório]. Em 2023, com o corte em 100 anos, eram 18,9 milhões, contra 86 mil centenários estimados no país [@ssa2023, p. 1-2].

Leia pelas dimensões. Cada data de nascimento pode estar certa. O campo da morte aceita vazio, porque a maioria das pessoas está viva: a regra passa. A ausência só aparece quando se cruza a coluna com **o mundo**, onde ninguém vive 130 anos. Era uma falta de completude que se passava por validade.

Isso não quer dizer que o governo pagava aposentadoria a todos eles. A auditoria diz o contrário: 98% não recebiam nada do órgão nem tinham renda informada nos últimos 50 anos [@ssa2023, p. 4].

**A auditoria queria o conserto.** A lista de mortes que o órgão compartilha serve a bancos e a outros órgãos para barrar fraude, e deixava de fora mais de uma em cada dez pessoas mortas. Entre 2016 e 2020, 139.211 desses números foram usados para declarar cerca de 8,5 bilhões de dólares em renda [@ssa2023, p. 5-6].

**O órgão recusou.** Calculou entre 5,5 e 9,7 milhões de dólares, com pouco benefício para os programas dele. E apontou um risco: gravar mortes presumidas pode registrar uma informação errada e expor dados de gente viva [@ssa2023, p. 5 e 7]. Os auditores responderam que o risco é pequeno para quem nasceu no século XIX [@ssa2023, p. 7].

Os dois têm um argumento de dimensão. Para pagar benefícios, o cadastro serve. Para quem o usa como lista de mortos, falta um décimo. E quem pagaria o conserto é o dono que não precisa dele. **Quando dois usos divergem, "o dado está bom?" deixa de ser pergunta técnica: vira pergunta sobre quem paga pela qualidade de que o outro precisa.** A leitura é da aula. Lemos os relatórios da auditoria, que é uma das partes, e as razões do órgão como aparecem neles.

## Quem perde quando a nota manda
**Quem não cabe no campo.** A pessoa sem telefone, sem endereço fixo ou com um nome só. Ela vira erro de validação, e o erro parece ser dela.

**Quem digita.** Recebe a culpa do dado falso e a cobrança do campo cheio. São duas metas que se contradizem na mesma tela.

**Quem está nos grupos pequenos.** Uma exatidão de 98% na média pode ser de 80% em um bairro. Abra a nota por grupo antes de comemorar, com o cuidado de não expor ninguém: [aula:anonimo].

**Quem é dono do dado, por fim.** Pedir mais um campo para "melhorar a completude" tem um custo para quem entrega a informação. A pergunta "para que decisão?" vem antes. A leitura da lei está em [aula:lgpd].

# agora
## Uma manhã com uma tabela sua
Escolha uma tabela que alguém usa toda semana. Os tempos são sugestão da aula.

1. **Vinte minutos: a frase de quem usa.** "Uso isto para decidir ___, e o erro que mais me machuca é ___." Sem a frase, pare aqui.
2. **Trinta minutos: três consultas.** A dimensão que a frase pede, a parte das linhas sem nenhuma falha e os dez valores mais repetidos em cada coluna que deveria variar.
3. **Quarenta minutos: dez casos à mão.** Sorteie dez linhas e confira com quem as registrou. Anote também quando o erro for da conferência.
4. **Dez minutos: o que ficou de fora.** Escreva quem deveria estar na tabela e não está, e quem teria a lista.
5. **Dez minutos: a ficha.** Uma linha por dimensão, com a consulta, o denominador e o mínimo, assinados por quem usa.

O passo 3 costuma mudar a conversa. Dez casos não medem nada com precisão. Eles mostram **que tipo** de erro existe, e isso decide a próxima regra.

## Exercícios, do nome à prova
::: exercicio 1. Quem é a testemunha?
Diga a dimensão e o que seria preciso para desmentir cada frase: (a) "todas as notas têm CNPJ"; (b) "todo CNPJ tem 14 posições"; (c) "o CNPJ é o da empresa que vendeu"; (d) "todas as notas do mês estão aqui"; (e) "o total da nota é a soma dos itens".
:::

::: solucao
(a) Completude da coluna: uma célula vazia, na própria tabela. (b) Validade: a regra. (c) Exatidão: o documento, ou a empresa. (d) Completude da tabela: uma lista de fora, como a numeração do talão ou a contagem de quem emite. (e) Consistência: os itens, em outra tabela. Repare que (a), (b) e (e) você resolve hoje, sozinho. (c) e (d) pedem outra pessoa.
:::

::: exercicio 2. O pior caso de um painel verde
Quatro dimensões estão em 95%. (a) Entre que valores está a parte das linhas sem nenhuma falha? (b) Com dez mil linhas, quantas podem ter problema? (c) Que consulta acaba com a dúvida?
:::

::: solucao
(a) No melhor caso, as falhas caem nas mesmas linhas: 95%. No pior, nunca coincidem: 100 − 4 × 5 = 80%. (b) De 500 a 2.000. (c) A que marca cada linha com o número de regras quebradas e conta as que têm zero, como em "Preveja".
:::

::: exercicio 3. A média que aprova o desastre
Uma nota geral é a média de seis dimensões com pesos iguais, e o corte é 80. (a) Mostre que uma dimensão pode valer **zero** e a tabela ser aprovada. (b) Com pesos quaisquer $w_1, \dots, w_n$, positivos e que somam 1, ache a condição exata para que a dimensão $i$ possa ser zero sem reprovar, com corte $t$ entre 0 e 1. (c) Proponha uma regra que não tenha esse defeito.
:::

::: solucao
(a) Cinco notas 100 e uma 0 dão $500/6 \approx 83$. Aprovada. A dimensão zero pode ser a unicidade da chave.

(b) A maior média possível com a dimensão $i$ em zero põe todas as outras em 1, e vale $1 - w_i$. Logo, ela pode ser zero sem reprovar se, e somente se, $1 - w_i \ge t$, isto é, $w_i \le 1 - t$. Com corte de 0,8, toda dimensão com peso até 0,2 pode desaparecer.

(c) Um mínimo por dimensão, com "e" entre eles, como no conserto da parte curta. Quem precisa de um número só pode mostrar **quantos mínimos falharam**. Subir o peso não resolve: para que nenhuma possa sumir, cada peso teria de passar de $1 - t$, e com seis dimensões isso exigiria $6(1 - t) < 1$, ou um corte acima de 83%.
:::

::: exercicio 4. Conserte sem inventar
Uma tabela tem `nascimento` e `idade`, e em 40 fichas os dois não combinam. Um colega propõe recalcular a idade a partir do nascimento. (a) O que ele supõe? (b) Que terceira informação ajudaria? (c) Que pergunta dá para responder sem consertar?
:::

::: solucao
(a) Que o erro está sempre na idade. A regra só acusa o par. Pode ser que a data tenha sido digitada com o dia no lugar do mês, e a idade tenha sido dita em voz alta e esteja certa. (b) A data do cadastro, porque idade envelhece e nascimento não: uma idade certa em 2023 discorda de um cálculo feito hoje. Talvez não haja erro nenhum. (c) As que saem iguais nos dois consertos. Se as duas versões dizem "maior de 18", a pergunta "é maior de idade?" já tem resposta.

O conserto de fundo é não guardar a idade. Guarde o nascimento e calcule.
:::

::: exercicio 5. Quem errou, a tabela ou o telefone?
Em 400 conferências por telefone, 360 concordaram com a tabela. Uma repetição das ligações mostrou que o telefone acerta 94% das vezes. (a) Dê a faixa para a exatidão da tabela. (b) A chefia quer corrigir as 40 diferenças com o valor do telefone. O que você responde?
:::

::: solucao
(a) $o = 0{,}90$ e $s = 0{,}94$. O limite de baixo é $(0{,}90 - 0{,}06)/0{,}88 \approx 95{,}5\%$. O de cima, $0{,}90/0{,}94 \approx 95{,}7\%$. A tabela é bem melhor do que os 90% sugerem. Falta somar a incerteza de ter visto só 400 casos, que é maior do que essa faixa: cerca de três pontos para cada lado.

(b) Se a tabela erra em cerca de 4,5%, são uns 18 casos em 400. As outras 22 diferenças, mais ou menos, são do telefone. Trocar as 40 conserta 18 e estraga 22. Ligue de novo para as 40, com outra pessoa e com os dois valores na mão.
:::

## Um caso de qualificação: os poços do vale
::: exercicio 6. Mil e duzentos pontos no mapa
Um comitê fictício do vale do rio Pirá mantém um cadastro de 1.200 poços. Dois usos: **socorro na seca**, em que um caminhão vai até o poço, e **cobrança** pela água retirada, uma vez por ano. Fatos inventados:

1. As coordenadas estão preenchidas em 100% das fichas e caem todas dentro do vale.
2. 214 poços têm exatamente a mesma coordenada, a da sede do comitê.
3. A profundidade é válida em 96%, pela regra de 1 a 500. Um funcionário lembra que os formulários antigos usavam palmos.
4. Técnicos visitaram 60 poços e acharam 51 no lugar certo. Visitaram os que ficavam perto da estrada.
5. Uma associação de moradores diz que há uns 300 poços sem cadastro. Os donos têm medo da cobrança.
6. O comitê vai publicar um selo: "cadastro com 98% de qualidade", média de completude e validade.

Escreva um parecer de até duas páginas: o que cada número prova; o que serve a cada uso; o que fazer em 30 dias; o que dizer sobre o selo; e o que faria você mudar de ideia.
:::

::: solucao Uma resposta defensável, comentada
**O que os números provam.** Os 100% provam que a tela exigia um ponto. Os 214 são ausência disfarçada: 17,8% das fichas não têm lugar conhecido, e a completude honesta é de 82,2%. A profundidade de 96% não distingue 30 metros de 30 palmos, porque os dois cabem na faixa. Os 51 em 60 dão 85%, em poços fáceis de visitar. Para os distantes, provavelmente é pior, e ninguém mediu.

**Dois usos.** Para o socorro, um ponto errado manda o caminhão ao lugar errado: os 214 não servem, e os demais precisam de conferência. Para a cobrança anual, o que pesa é saber quem é o dono e quanto retira. A coordenada pode esperar.

**Os 300.** É a falta que nenhuma consulta mostra. A associação é a única testemunha, e a causa é a cobrança. Juntar os dois usos na mesma ficha afasta do socorro quem mais precisa dele. Uma resposta defensável é separar: um cadastro de emergência, com a promessa escrita de que não será usado para cobrar. A promessa precisa de quem possa cumpri-la, e o jurídico precisa dizer se pode.

**Trinta dias.** Marcar os 214 como "sem localização" hoje. Pedir à associação que indique os pontos, começando pelos poços que abastecem mais casas. Separar as fichas pela época do formulário e conferir dez de cada, para achar os palmos. Sortear 40 poços longe da estrada.

**O selo.** Não publicar. A média de duas dimensões que a tela garante não diz nada sobre o caminhão chegar. No lugar: "986 dos 1.200 poços têm localização registrada; em visita a 60, perto da estrada, 51 estavam certos; há poços fora do cadastro". São 986 porque 1.200 − 214 = 986.

**Mudaria de ideia** se as visitas distantes dessem resultado parecido, ou se o comitê não pudesse, por lei, separar os usos.

**Outra resposta que se sustenta:** suspender a cobrança por um ano e fazer um cadastro só. Resolve o medo e custa a receita. Precisa dizer quem a cobre.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Os 214 | Aceita os 100% | Recalcula 82,2% | Chama de ausência e explica a origem |
| Os 60 | Usa 85% para todos | Nota o viés da estrada | Propõe sorteio onde falta |
| Os 300 | Ignora | Cita | Liga a falta ao medo da cobrança |
| Os usos | Uma nota para tudo | Separa os dois | Mostra que um uso estraga o outro |
| O selo | Publica | Recusa | Escreve a frase que o substitui |

## Uma pesquisa que cabe em um semestre
**Pergunta.** Trocar "campo obrigatório" por "resposta obrigatória, com 'não tem' e 'não quer informar'" reduz valores falsos sem reduzir os verdadeiros?

**Método.** Uma organização com vários pontos de atendimento. Sorteie metade para a tela nova, por dez semanas. A outra metade continua com a trava.

**Dado.** Parte de valores repetidos em excesso; parte de contatos que funcionam, em uma amostra de cem por grupo; tempo por ficha; e entrevistas curtas com quem atende.

**Análise.** Compare pontos de atendimento, e não fichas, porque quem atende imprime o seu jeito a todas elas.

**Ameaças.** Os grupos conversam. "Não quer informar" pode virar o novo atalho. E a novidade da tela pode melhorar as primeiras semanas.

**Ética.** Ninguém deve perder o serviço por causa do sorteio. O resultado por pessoa que atende não vai para a chefia.

# lembrar
## O que é prova, o que foi medido e o que é acordo
| Afirmação | De que tipo é |
|---|---|
| Uma regra quebrada diz que há erro no grupo de campos, e não em qual | provado nesta aula |
| A faixa para a exatidão quando o conferente também erra | provado, se os erros dos dois não têm relação |
| Uma média aprova uma dimensão zerada se o peso dela for pequeno | provado no exercício 3 |
| Ferramentas juntas perdem parte dos erros reais, de 1% a 43% nos cinco casos | medido [@abedjan2016, p. 1002] |
| Interpretar um prontuário erra muito mais do que digitar | metanálise de estudos quase todos sem comparação [@garza2023] |
| Repetir linhas pesa pouco no treino de modelos | medido, com sujeira artificial [@mohammed2022, p. 41 do arXiv] |
| As dimensões são seis | acordo de trabalho; outras fontes usam três, cinco ou nove |

**Até onde lemos.** Das 25 obras desta aula, oito foram lidas só no resumo: Motro, Haug, Arenas e colegas, Rogan e Gladen, Pearson, Hua e Pei, Avidan e Weissman, e a tese de Veiga. O texto diz delas só o que o resumo diz. Das demais, lemos as partes indicadas na nota de cada uma.

::: debate As dimensões são do dado ou de quem usa?
**Do dado**, para Wand e Wang: dá para definir quatro defeitos sem saber o uso, e isso permite projetar um sistema antes de conhecer todos os usos [@wand1996, p. 88].

**De quem usa**, responde a tese de Allan Veiga, na USP, sobre registros de biodiversidade: a qualidade não pode ser avaliada sem estabelecer o que ela significa do ponto de vista de quem usa, e o trabalho formaliza essa declaração antes de qualquer medida [@veiga2017]. O artigo que saiu dela separa a **medida** do **critério** que diz se ela serve a um uso [@veigaplos2017, seção sobre critérios].

**O que os aproxima.** Wand e Wang partem de requisitos que já representam a intenção de quem usa [@wand1996, p. 89]. A diferença está em quando a conversa acontece. A posição da aula segue essa separação: o **defeito** pertence ao dado, e o **mínimo aceitável** pertence ao uso. Guarde os dois em colunas separadas.
:::

## Perguntas em aberto
::: aberto Dá para estimar a exatidão sem sair da sala?
Os autores do estudo das ferramentas terminam pedindo novos meios de achar os erros que uma pessoa percebe e os programas não [@abedjan2016, p. 994]. **Como investigar:** tabelas com valor certo conhecido, modelos de linguagem como detectores e a mesma contagem do que escapa. **Ameaça:** o modelo pode ter visto a tabela pública durante o treino. **O que mudaria esta aula:** um detector que achasse trocas válidas em dados que nunca viu.
:::

::: aberto Uma medida que as ferramentas e a pesquisa aceitem
Ehrlinger e Wöß encontraram medidas aceitas na pesquisa e quase ausentes nos produtos [@ehrlinger2022, p. 1 e 27]. Falta saber se o problema é a medida, difícil de usar, ou a demanda. **Como investigar:** acompanhar equipes que recebem a consulta pronta e contar que decisões mudam. **Ameaça:** equipes voluntárias já se importam com o assunto.
:::

::: aberto Quantos vazios estão disfarçados?
Os métodos que lemos acham valores suspeitos em tabelas conhecidas [@hua2007]. Não encontramos, nesta busca, uma estimativa de quanto isso acontece em cadastros de empresas. **Como investigar:** contar valores repetidos em excesso em colunas obrigatórias e em opcionais das mesmas tabelas. **Ameaça:** um telefone repetido pode ser de uma família.
:::

## O que faria esta aula mudar de conselho
- Um experimento em que a trava simples produzisse mais contatos verdadeiros do que as quatro respostas.
- Evidência de que uma nota única melhora decisões mais do que uma lista de mínimos.
- Conferência com o mundo tão barata que se pudesse fazer em todas as linhas.

## Para a segunda-feira
1. Qual é o valor mais repetido em cada campo obrigatório?
2. Que situação real não cabe neste formulário?
3. Qual é o denominador desta porcentagem?
4. Quem poderia me dizer que uma linha **válida** está errada?
5. Quem pagaria pelo conserto, e quem se beneficia dele?

A frase para guardar: a tabela consegue provar que está errada, e nunca consegue provar sozinha que está certa. Para isso existe gente, do lado de fora, com um telefone de verdade.
