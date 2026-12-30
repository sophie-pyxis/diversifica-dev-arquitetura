# ideia
## O nome do fluxo importa menos do que duas medidas
Acompanhe a Sol do Vale, uma cooperativa inventada que instala painéis solares e mede a energia de 1.200 casas. Trinta pessoas mexem no mesmo código, e umas vinte mudanças ficam prontas por dia. Todos os números dela são inventados.

::: definicao Duas medidas de um fluxo de ramos
**Idade da divergência:** quanto tempo a mudança mais velha está fora da linha principal.
**Linhas vivas:** quantas linhas de história recebem trabalho novo ao mesmo tempo.
No desenvolvimento em tronco, a idade fica em um dia ou menos, e há uma linha viva. No GitFlow, há duas linhas permanentes, e a idade segue o calendário das versões.
:::

Com as duas medidas, a discussão sai do gosto. Um time que "usa tronco" e tem ramos de nove dias não usa. Um time que "usa GitFlow" e publica a mesma versão todo dia carrega a segunda linha à toa.

Os autores concordam mais do que os nomes sugerem. Martin Fowler trata "desenvolvimento em tronco" quase como sinônimo de integração contínua e admite que o uso não é consistente [@fowlerbranch]. O DORA põe a diferença no **escopo**: um ramo de funcionalidade reúne várias pessoas por dias ou semanas, e o ramo do tronco costuma durar horas [@doratbd].

## O que o autor do GitFlow disse dez anos depois
Vincent Driessen publicou o modelo em 2010. Em 2020 acrescentou uma nota no alto da página. Para quem entrega continuamente, ele sugere um fluxo bem mais curto, em vez de forçar o GitFlow no time. Para quem tem versões numeradas ou mantém várias no mundo ao mesmo tempo, o modelo ainda pode servir. E pede que cada um olhe o próprio contexto [@driessen2010].

A pergunta útil é quantas versões **vivem** ao mesmo tempo, porque isso o time não escolhe sozinho.

| Situação | Linhas vivas necessárias | Fluxo que cabe |
|---|---|---|
| serviço que a própria equipe opera | uma | tronco, ramos de horas |
| programa instalado no medidor de cada casa, com dois modelos em uso | uma, mais uma por modelo mantido | tronco com ramo por versão |
| biblioteca que outras empresas usam em três versões | uma, mais três | tronco com ramos de versão |
| projeto aberto, com gente que ninguém conhece | uma, com cópias separadas | revisão antes de juntar, sem prazo de um dia |

## Quando o tronco fica disputado
Suponha que o time acertou: ramos curtos, uma linha. Agora vinte mudanças por dia querem entrar no mesmo lugar. Cada uma foi testada contra uma linha principal que **já mudou** quando chega a vez dela.

A resposta que se espalhou tem vários nomes: *merge queue* no GitHub, *merge train* no GitLab, *gating* no Zuul, *SubmitQueue* na Uber. É uma **fila de junção**. Em vez de testar a mudança como ela era, testa-se a linha principal como ela **vai ficar** [@ghqueue; @gltrain; @zuul].

Toda fila cria espera, e toda espera cria a pergunta que nenhuma ferramenta responde: quem passa na frente, e quem decide? O resto desta aula trata das duas coisas juntas, a conta e a política, porque uma sem a outra dá briga.

## Vizinhas
**O que acontece depois de juntar**, até o ar, é [aula:esteira]. **Mostrar a versão a poucas pessoas** é [aula:canario]. **Construir uma vez e levar o mesmo pacote** é [aula:umafoto]. **Levar a mesma versão de um ambiente a outro**, sem criar um ramo para cada um, é [aula:promoverinfra]. **Fazer o ambiente seguir o repositório** é [aula:gitops]. **Que evidência uma norma pede** está em [aula:mudanca]. **Trocar uma peça grande sem ramo longo** é [aula:branchabs]. **Achar por que um teste oscila** é [aula:instavel]. **A lei que liga fila, ritmo e tempo** está em [aula:little].

# imagine
## A colcha com uma máquina de costura só
Na primeira passada, cada pessoa prende um quadrado por dia. Ponha agora trinta pessoas e uma única máquina. Forma-se uma fila ao lado dela.

Quem está em quarto lugar já pode cortar o seu quadrado para caber **na colcha com os três da frente**. Se o segundo vier torto, o terceiro e o quarto precisam cortar de novo. Quem fura a fila não ganha só um lugar: obriga todo mundo a refazer as medidas. Guarde essa imagem. É a fila de junção inteira.

## Onde ela engana
**Um quadrado torto se vê.** Duas mudanças que não combinam podem passar sem ruído: os arquivos são diferentes, e o Git não acusa nada.

**A máquina de costura é uma.** Testes podem rodar em vinte máquinas ao mesmo tempo. Isso muda a conta de quem fura a fila de um jeito que quase ninguém espera, como você verá em "Veja rodar".

# preveja
## Dois verdes não somam verde
Cada mudança, sozinha, passa nos testes. Chame de $r$ a chance de um **par** qualquer não combinar. Com $n$ mudanças feitas em paralelo, há $n(n-1)/2$ pares. Se os pares forem independentes, a chance de ao menos um desencontro é $1 - (1-r)^{n(n-1)/2}$.

Com $r$ de meio por cento, um número inventado:

| Mudanças em paralelo | Pares | Chance de algum desencontro |
|---|---|---|
| 2 | 1 | 0,5% |
| 5 | 10 | 5% |
| 10 | 45 | 20% |
| 20 | 190 | 61% |

A maioria das pessoas prevê que o dobro de mudanças dá o dobro de problema. Dá cerca de quatro vezes, enquanto a chance é pequena. É o mesmo quadrado da primeira passada, agora com gente no lugar de dias.

E o que costuma não combinar? A tese de Luciana Gomes, na Universidade Federal de Campina Grande, analisou mais de 507 mil junções de 530 projetos Java. Cerca de 43% dos cenários com conflito no Git podiam estar ligados a refatorações, como renomear, mover classe e extrair método [@gomes2026]. É associação, em uma linguagem. Serve de aviso: **melhorar** o código de todos é o que mais esbarra no trabalho de todos, e por isso pede junção rápida e aviso.

## A fila não cresce em linha reta
A Sol do Vale recebe 2,5 mudanças por hora, e cada teste dura 18 minutos. A máquina fica ocupada 75% do tempo. Quanto se espera na fila? E se o movimento subir 20%, para 90% de ocupação?

A resposta intuitiva é "uns 20% a mais". A conta, que vem adiante, dá **27 minutos** no primeiro caso e **81** no segundo. O triplo. Uma fila perto do limite transforma um dia um pouco mais cheio em uma tarde perdida, e o time procura um culpado para o que é aritmética.

# rodar
## A fila recusa o que os ramos aprovaram
Rosa trocou o nome de uma função. Caetano escreveu uma conta nova que usa o nome antigo. Zuleica mexeu em um texto de ajuda. O programa testa cada ramo sozinho e depois imita a fila: cria um ramo de ensaio com a linha principal mais a próxima mudança, testa a soma e só então avança.

```shell rodar
git init -q -b principal sol && cd sol
grava() { git add . && git commit -q -m "$1"; }
testar() {
  for f in *.sh; do bash "$f" 2>/dev/null || return 1; done
}
echo 'preco() { echo 2; }' > lib
echo '. ./lib; preco > /dev/null' > uso.sh; grava "base"
git switch -q -c rosa
echo 'tarifa() { echo 2; }' > lib
echo '. ./lib; tarifa > /dev/null' > uso.sh; grava "troca o nome"
git switch -q -c caetano principal
echo '. ./lib; preco > /dev/null' > conta.sh; grava "conta nova"
git switch -q -c zuleica principal
echo 'texto novo' > ajuda.txt; grava "ajuda"
for r in rosa caetano zuleica; do
  git switch -q "$r"; testar && echo "$r sozinho: verde"
done
for r in rosa caetano zuleica; do
  git switch -q -C ensaio principal
  git merge -q -m "junta $r" "$r"
  if testar; then
    git switch -q principal; git merge -q --ff-only ensaio
    echo "$r na fila: entrou"
  else echo "$r na fila: saiu, a soma quebrou"; fi
done
```

Três verdes viram dois. Repare em **quem** foi recusado: Caetano, que não fez nada de errado. Se a ordem fosse outra, a recusada seria Rosa. A fila decide quem conserta pela **ordem de chegada**, e não pela culpa. A mensagem automática precisa dizer isso, ou alguém vai ler "você quebrou".

O avanço com `--ff-only` garante que a linha principal recebe exatamente o que foi testado, e não uma junção nova feita na hora.

## Testar em paralelo, apostando que vai dar certo
Uma de cada vez é seguro e lento. As ferramentas fazem uma aposta. Enquanto A é testada, já testam A+B, A+B+C e assim por diante. Se todas passam, entram juntas. Se B falha, ela sai, e os testes de quem vinha atrás são refeitos sem ela [@gltrain; @zuul].

```svg alt="Cinco testes em paralelo. A está quase no fim, U começa agora. Cada um inclui as mudanças anteriores. O salto de U descarta 34 minutos de teste" legenda="U é a urgente. Sem saltar, ela já termina em 18 minutos se ninguém à frente falhar. Saltando, também: 18."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="20" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">cada teste já inclui quem está à frente</text><rect x="14" y="40" width="22" height="26" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="25" y="59" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">A</text><rect x="150" y="40" width="234" height="26" rx="4" fill="#17202c" stroke="#334155" stroke-width="2"/><rect x="150" y="40" width="195" height="26" rx="4" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><text x="376" y="59" font-size="15" text-anchor="end" fill="#e6edf3">faltam 3</text><rect x="14" y="78" width="22" height="26" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="25" y="97" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">A</text><rect x="39" y="78" width="22" height="26" rx="4" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="50" y="97" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">B</text><rect x="150" y="78" width="234" height="26" rx="4" fill="#17202c" stroke="#334155" stroke-width="2"/><rect x="150" y="78" width="143" height="26" rx="4" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2"/><text x="376" y="97" font-size="15" text-anchor="end" fill="#e6edf3">faltam 7</text><rect x="14" y="116" width="22" height="26" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="25" y="135" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">A</text><rect x="39" y="116" width="22" height="26" rx="4" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="50" y="135" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">B</text><rect x="64" y="116" width="22" height="26" rx="4" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="75" y="135" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">C</text><rect x="150" y="116" width="234" height="26" rx="4" fill="#17202c" stroke="#334155" stroke-width="2"/><rect x="150" y="116" width="78" height="26" rx="4" fill="#c084fc" fill-opacity=".35" stroke="#c084fc" stroke-width="2"/><text x="376" y="135" font-size="15" text-anchor="end" fill="#e6edf3">faltam 12</text><rect x="14" y="154" width="22" height="26" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="25" y="173" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">A</text><rect x="39" y="154" width="22" height="26" rx="4" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="50" y="173" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">B</text><rect x="64" y="154" width="22" height="26" rx="4" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="75" y="173" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">C</text><rect x="89" y="154" width="22" height="26" rx="4" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="100" y="173" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">D</text><rect x="150" y="154" width="234" height="26" rx="4" fill="#17202c" stroke="#334155" stroke-width="2"/><rect x="150" y="154" width="26" height="26" rx="4" fill="#f472b6" fill-opacity=".35" stroke="#f472b6" stroke-width="2"/><text x="376" y="173" font-size="15" text-anchor="end" fill="#e6edf3">faltam 16</text><rect x="14" y="192" width="22" height="26" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="25" y="211" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">A</text><rect x="39" y="192" width="22" height="26" rx="4" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="50" y="211" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">B</text><rect x="64" y="192" width="22" height="26" rx="4" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="75" y="211" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">C</text><rect x="89" y="192" width="22" height="26" rx="4" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="100" y="211" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">D</text><rect x="114" y="192" width="22" height="26" rx="4" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="125" y="211" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">U</text><rect x="150" y="192" width="234" height="26" rx="4" fill="#17202c" stroke="#334155" stroke-width="2"/><text x="376" y="211" font-size="15" text-anchor="end" fill="#e6edf3">faltam 18</text><text x="200" y="252" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">saltar joga fora 15 + 11 + 6 + 2 = 34</text><text x="200" y="274" font-size="15" text-anchor="middle" fill="#e6edf3">minutos de teste já feitos</text></svg>
```

Agora chega U, uma mudança urgente. O botão de passar na frente existe. No GitHub, a documentação avisa que ele provoca a reconstrução de **todas** as que estão em andamento, e que o uso frequente reduz a velocidade da fila [@ghqueue].

Quanto U ganha? Suponha máquinas de sobra e 5% de chance de falha em cada mudança.

```python rodar
from itertools import product

TESTE = 18
FALHA = 0.05


def medias(ja_rodou, salta):
    """fim médio da urgente e soma dos fins de quem já estava"""
    urgente = soma = 0.0
    for falhas in product((False, True), repeat=len(ja_rodou)):
        chance = 1.0
        inicio = [0 if salta else -feito for feito in ja_rodou]
        fim, reinicio = 0, 0
        for i, falhou in enumerate(falhas):
            chance *= FALHA if falhou else 1 - FALHA
        for i, falhou in enumerate(falhas):
            fim = max(fim, inicio[i] + TESTE)
            soma += chance * fim
            if falhou:
                reinicio = fim
                inicio = [fim] * len(inicio)
        urgente += chance * (TESTE if salta else reinicio + TESTE)
    return urgente, soma


rodando = [15, 11, 6, 2]
espera = medias(rodando, salta=False)
pula = medias(rodando, salta=True)
print(f"fim da urgente: {espera[0]:.1f} sem saltar,", f"{pula[0]:.1f} saltando")
print(f"ela ganha {espera[0] - pula[0]:.1f} minutos")
print(f"os outros perdem {pula[1] - espera[1]:.1f}, somados")
```

O resultado surpreende quem gosta do botão. U ganha **2 minutos**, em média. As outras quatro perdem **36**, somados. Sem saltar, U já estava sendo testada desde o primeiro instante. O salto só a livra do risco de alguém à frente falhar.

A conta muda se a fila for **em série**, com uma máquina. Aí U esperaria o fim de A e mais três testes: 57 minutos, mais 18 do próprio teste. Passando logo depois de A, seriam 21. Antes de discutir quem merece passar, pergunte qual das duas filas você tem.

# linhas
## Por que a fila mantém a linha principal verde
::: teorema Verde por construção
Suponha que os testes sejam determinísticos: o mesmo código dá sempre o mesmo resultado. Se a linha principal começa verde, e só avança para uma versão que foi testada **exatamente como ficou** e passou, então ela está verde em todos os pontos da sua história.
:::
::: demonstracao
Por indução no número de avanços. No começo, verde por hipótese. Suponha verde na versão $n$. O avanço leva à versão $n+1$, que é, byte a byte, a que foi testada e passou. Como o teste é determinístico, ela é verde.
:::

A prova é curta, e as hipóteses carregam o peso. São três lugares onde a garantia se rompe na vida real.

**"Exatamente como ficou."** Se a ferramenta testa uma soma e grava outra, o teorema não diz nada. Foi o que houve em 23 de abril de 2026 no GitHub: com um dos métodos de junção e mais de uma mudança no grupo, a fila gravou resultados errados e desfez mudanças já juntadas. Foram 658 repositórios e 2.092 pedidos [@ghincidente]. A linha principal ficou errada **com todos os testes verdes**.

**"Determinísticos."** Um teste que oscila derruba uma mudança inocente ou deixa passar uma culpada. O dano maior vem depois. Nas entrevistas de Sarra Habchi e colegas com 14 profissionais, a oscilação leva gente a desconsiderar o vermelho, inclusive o verdadeiro [@habchi2022, p. 6].

**"Verde."** Quer dizer que o que foi testado passou. O que ninguém testa continua sem garantia.

## Onde o tempo vai
Modele a fila em série. Mudanças chegam ao acaso, $\lambda$ por hora. O teste dura sempre $S$. A ocupação é $\rho = \lambda S$. A espera média na fila é
$$ W = \frac{\rho}{1-\rho}\cdot\frac{S}{2} $$

::: demonstracao
Quem chega espera duas coisas: o resto do teste em andamento e os testes de quem já está na fila.
Com probabilidade $\rho$ a máquina está ocupada, e o resto, visto por quem chega ao acaso, vale em média $S/2$. Então o primeiro termo é $W_0 = \rho S/2$.
Pela lei de Little, há em média $\lambda W$ mudanças esperando, e cada uma pede $S$. O segundo termo é $\lambda W S = \rho W$.
Logo $W = W_0 + \rho W$, e $W = W_0/(1-\rho)$.
:::

Com $S = 18$ minutos e $\rho = 0{,}75$, a espera é $6{,}75/0{,}25 = 27$ minutos. Com $\rho = 0{,}9$, é $8{,}1/0{,}1 = 81$. O denominador faz o estrago.

Agora corte o teste pela metade, para 9 minutos, com o mesmo movimento. A ocupação cai para 0,375, e a espera vai de 27 para **2,7** minutos. Dez vezes menos fila com metade do teste. O dinheiro gasto em acelerar testes rende mais do que qualquer regra de prioridade. [aula:paraleloci] mostra como, e o que se paga por isso.

## Quem passa na frente cobra dos outros
Com uma classe urgente, a espera de cada grupo muda. Alan Cobham deduziu em 1954 as fórmulas para filas com prioridade, com chegadas ao acaso [@cobham1954]. Aqui, quem é urgente passa à frente dos comuns, sem interromper o teste em curso. Seja $\rho_1$ a ocupação das urgentes:
$$ W_{\text{urgente}} = \frac{W_0}{1-\rho_1} \qquad\qquad W_{\text{comum}} = \frac{W_0}{(1-\rho_1)(1-\rho)} $$

A primeira sai do mesmo raciocínio, contando só urgentes. A segunda acrescenta as urgentes que chegam **enquanto** a comum espera.

```python rodar
TESTE = 18
OCUPACAO = 0.75
RESTO = OCUPACAO * TESTE / 2

print("urgentes  espera urgente  espera comum  média")
for fatia in (0.1, 0.4, 0.8):
    urgente = RESTO / (1 - fatia * OCUPACAO)
    comum = urgente / (1 - OCUPACAO)
    media = fatia * urgente + (1 - fatia) * comum
    print(f"{fatia:7.0%}{urgente:15.1f}{comum:15.1f}{media:8.1f}")
```

Leia a última coluna: **27 em todas as linhas**. Não é coincidência.

::: teorema A espera não some, muda de dono
Em uma fila com uma máquina que nunca fica parada havendo trabalho, em que a ordem não depende da duração de cada teste e nenhum teste é jogado fora, a soma $\sum_p \rho_p W_p$ é a mesma para qualquer regra de prioridade.
:::
::: demonstracao
Olhe o trabalho total guardado no sistema: o resto do teste em curso mais os testes de quem espera. Ele sobe quando alguém chega e desce um minuto por minuto. A ordem de atendimento não entra nisso. Logo, a média dele é igual em todas as regras.
Essa média é $W_0 + \sum_p \lambda_p W_p S_p = W_0 + \sum_p \rho_p W_p$, pela lei de Little em cada classe. $W_0$ não depende da ordem. Então a soma também não.
:::

O resultado é a *lei de conservação* de Leonard Kleinrock, de 1965 [@kleinrock1965]. Traduzido para uma reunião: **toda prioridade é uma transferência**. Alguém pagou. Ela pode ser justa, e às vezes é urgente mesmo. Só não é grátis.

Na fila que aposta em paralelo é pior. Ali o salto **joga trabalho fora**, a hipótese do teorema cai, e a soma aumenta. Os 36 minutos perdidos para ganhar 2 são isso.

```svg alt="Duas curvas de espera conforme cresce a fatia de urgentes. A de quem espera a vez sobe de 27 para perto de 100 minutos; a dos urgentes sobe de 7 para 27, a espera da fila comum" legenda="A linha pontilhada é a fila sem privilégio: 27 minutos. Quando todos se declaram urgentes, a curva verde chega nela, e o privilégio acabou."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><path d="M52 26V222H356" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M52 174H356" stroke="#26323f"/><text x="46" y="179.5" font-size="15" text-anchor="end" fill="#a9b7c6">25</text><path d="M52 127H356" stroke="#26323f"/><text x="46" y="132.0" font-size="15" text-anchor="end" fill="#a9b7c6">50</text><path d="M52 80H356" stroke="#26323f"/><text x="46" y="84.5" font-size="15" text-anchor="end" fill="#a9b7c6">75</text><path d="M52 32H356" stroke="#26323f"/><text x="46" y="37.0" font-size="15" text-anchor="end" fill="#a9b7c6">100</text><text x="52.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="202.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text><text x="352.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><polyline points="52.0,170.7 64.0,169.1 76.0,167.4 88.0,165.6 100.0,163.7 112.0,161.6 124.0,159.4 136.0,157.1 148.0,154.5 160.0,151.7 172.0,148.7 184.0,145.4 196.0,141.8 208.0,137.9 220.0,133.6 232.0,128.7 244.0,123.3 256.0,117.3 268.0,110.5 280.0,102.7 292.0,93.7 304.0,83.4 316.0,71.1 328.0,56.5 340.0,38.8" fill="none" stroke="#fb8b8b" stroke-width="3"/><polyline points="52.0,209.2 64.0,208.8 76.0,208.4 88.0,207.9 100.0,207.4 112.0,206.9 124.0,206.4 136.0,205.8 148.0,205.1 160.0,204.4 172.0,203.7 184.0,202.9 196.0,202.0 208.0,201.0 220.0,199.9 232.0,198.7 244.0,197.3 256.0,195.8 268.0,194.1 280.0,192.2 292.0,189.9 304.0,187.3 316.0,184.3 328.0,180.6 340.0,176.2 352.0,170.7" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="8 5"/><path d="M52 170.7H356" stroke="#facc15" stroke-width="2" stroke-dasharray="2 5"/><text x="150" y="120" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">quem espera a vez</text><text x="150" y="190" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">quem se diz urgente</text><text x="70" y="18" font-size="15" text-anchor="start" fill="#e6edf3">espera, em minutos</text><text x="204" y="264" font-size="15" text-anchor="middle" fill="#e6edf3">fatia que se declara urgente</text></svg>
```

## Se dizer "urgente" é de graça, todos dizem
::: teorema A corrida pela etiqueta
Se cada pessoa escolhe a própria classe, sem custo, declarar-se urgente é sempre melhor para ela, façam os outros o que fizerem. E, se todas fazem isso, a espera volta a ser a da fila sem privilégio.
:::
::: demonstracao
Para qualquer $\rho_1$, a razão $W_{\text{comum}}/W_{\text{urgente}}$ vale $1/(1-\rho)$, maior que 1. Uma pessoa sozinha quase não altera $\rho_1$, então ganha ao se declarar urgente. Se todas o fazem, $\rho_1 = \rho$ e $W_{\text{urgente}} = W_0/(1-\rho) = W$.
:::

Com saltos que descartam testes, o fim é pior que o começo: todos urgentes, e a fila mais lenta do que se ninguém fosse. Ninguém precisa ser egoísta para isso acontecer. Cada um só precisa achar que o seu caso é o que importa. A etiqueta precisa de um **critério** e de um **custo**, e é aí que a matemática entrega o assunto à política.

## Quantas apostas fazer ao mesmo tempo
Cada teste em paralelo custa máquina, e parte deles será refeita. Pense em rodadas de $w$ apostas, com chance $p$ de cada mudança falhar.

::: teorema Rendimento de uma rodada
O número médio de mudanças decididas em uma rodada de $w$ apostas é $\dfrac{1-(1-p)^w}{p}$.
:::
::: demonstracao
A mudança da posição $i$ é decidida se nenhuma das $i-1$ da frente falhou, o que tem chance $(1-p)^{i-1}$. Some de $i=1$ até $w$: é uma soma geométrica, com o valor do enunciado.
:::

| Falha por mudança | Apostas | Decididas por rodada | Testes pagos por decidida |
|---|---|---|---|
| 5% | 5 | 4,5 | 1,1 |
| 5% | 20 | 12,8 | 1,6 |
| 20% | 5 | 3,4 | 1,5 |
| 20% | 20 | 4,9 | 4,0 |

Com 20% de falha, quadruplicar as máquinas quase não muda a vazão: o teto é $1/p = 5$ por rodada. Por isso o Zuul ajusta a janela sozinho, com a ideia do controle de fluxo da internet: começa em vinte, soma um a cada sucesso e corta pela metade a cada falha [@zuul].

A Uber enfrentou o mesmo muro. Em 2025, a sua equipe relatou que de 40% a 65% dos testes eram abortados antes do fim. Passou a estimar a chance de cada aposta ser útil e a rodar só as prováveis. O uso de recursos da esteira caiu cerca de 53%, e o percentil 95 da espera, 37% [@juloori2025, p. 1]. É a empresa medindo o próprio produto, antes e depois, em 21 semanas [@juloori2025, p. 8].

## Juntar várias em um teste só
Outra saída é o lote: testar $k$ mudanças juntas. Se passa, um teste serviu para $k$. Se falha, testa-se uma por uma. A ideia de examinar em grupo é de Robert Dorfman, de 1943, para achar poucos casos em uma população grande [@dorfman1943]. O custo médio por mudança é
$$ c(k) = \frac{1}{k} + 1 - (1-p)^k $$

```python rodar
def melhor(falha):
    def custo(k):
        return 1 / k + 1 - (1 - falha) ** k

    k = min(range(2, 60), key=custo)
    return k, custo(k)


for falha in (0.01, 0.05, 0.10, 0.20, 0.31):
    k, testes = melhor(falha)
    veredito = "compensa" if testes < 1 else "não compensa"
    print(f"falha {falha:.0%}: lote de {k}, {testes:.2f} teste por mudança, {veredito}")
```

::: teorema Quando o lote deixa de valer
Existe algum tamanho de lote, com duas mudanças ou mais, que economiza testes se, e só se, $p < 1 - 3^{-1/3} \approx 30{,}7\%$.
:::
::: demonstracao
Economizar é $c(k) < 1$, ou $(1-p)^k > 1/k$, ou $1-p > k^{-1/k}$. Existe tal $k$ se $1-p$ for maior que o menor valor de $k^{-1/k}$, ou seja, um sobre o maior valor de $k^{1/k}$. A função $\ln k / k$ cresce até $k = e$ e depois decresce, então o máximo entre inteiros está em 2 ou 3. Como $3^2 > 2^3$, vale $3^{1/3} > 2^{1/2}$. O melhor é 3.
:::

Na prática, o ganho é grande e frágil. Armin Najafi, Peter Rigby e Weiyi Shang simularam lotes com nove meses de dados de três sistemas da Ericsson. A economia foi de 72% das execuções. Quando entraram na conta os testes que oscilam, caiu para 42% [@najafi2019]. Emad Fallahzadeh, Amir Bavand e Rigby mediram o outro lado, com dados da Ericsson e do Chrome: lotes de quatro mantiveram o tempo médio de resposta com até 72% menos máquinas [@fallahzadeh2023, p. 1].

O lote cobra em outro lugar. Se a junção dispara a publicação, o lote de teste vira lote de **liberação**, com todos os suspeitos juntos. A documentação do GitHub separa os dois limites por esse motivo [@ghqueue].

## Passar na frente sem cobrar de ninguém
Existe um caso em que o salto é de graça. Suponha uma mudança grande $G$, que demora, e uma pequena $P$ atrás dela. Teste $P$ sobre a linha principal, e também sobre a linha principal com $G$. Se os dois resultados são iguais, a decisão sobre $P$ não depende de $G$, e $P$ pode entrar já. A Uber chama isso de desviar das mudanças grandes e escreve a condição como uma comutação: o estado final é o mesmo nas duas ordens [@juloori2025, p. 4].

É a diferença entre um privilégio e uma regra. O privilégio olha para **quem** pede. A regra olha para o que muda, e vale para qualquer pessoa.

## O que custa a chave que esconde o inacabado
O tronco pede para juntar antes de terminar, e a chave de liberação esconde a parte incompleta. Cada chave dobra os caminhos possíveis: com cinco chaves independentes, são 32 combinações, e ninguém testa todas.

Rezvan Mahdavi-Hezaveh, Jacob Dremann e Laurie Williams reuniram 17 práticas a partir de 99 textos de profissionais, 10 artigos e um questionário em 38 empresas [@mahdavi2021, p. 1]. Entre elas está registrar a dona de cada chave, a situação e a data de criação [@mahdavi2021, p. 15]. O caso que abre o artigo mostra o motivo: em 2012, uma corretora reaproveitou sem querer uma chave antiga e religou um código parado havia oito anos. Levou 45 minutos para conseguir desligar, e perdeu perto de 400 milhões de dólares [@mahdavi2021, p. 2].

A regra da Sol do Vale cabe em uma linha: chave sem dona e sem data de saída não passa na fila.

# quebre
## O custo de cada espera, em pessoa-minutos
"A fila está lenta" não ajuda ninguém a decidir. Transforme cada espera em tempo de gente **parada**, que é diferente de tempo de relógio. Quem espera a fila e já começou outra coisa quase não perde nada. Quem puxou uma linha principal quebrada perde tudo.

Um dia na Sol do Vale, com vinte mudanças e números inventados:

| Espera | A conta | Pessoa-minutos por dia |
|---|---|---|
| revisão | 20 mudanças × 2 trocas de assunto × 10 min | 400 |
| teste no próprio ramo | 20 × 18 min × metade das pessoas olha a tela | 180 |
| fila em série | 20 × (27 + 18) min × 1 em 4 depende dela para seguir | 225 |
| linha principal vermelha, sem fila | 1 vez × 40 min × 12 pessoas que a puxaram | 480 |
| ramo longo | 2 junções difíceis por semana × 3 h × 2 pessoas ÷ 5 dias | 144 |

```svg alt="Barras: linha vermelha 480, revisão 400, fila em série 225, teste do ramo 180 e ramo longo 144 pessoa-minutos por dia" legenda="A primeira barra some quando a terceira aparece. Depois disso, a maior espera é a da revisão, e não a da fila."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">pessoa-minutos por dia, números inventados</text><text x="14" y="60" font-size="15" text-anchor="start" fill="#e6edf3">linha vermelha</text><rect x="126" y="40" width="200" height="28" rx="4" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2.5"/><text x="334.0" y="60" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">480</text><text x="134" y="60" font-size="15" text-anchor="start" fill="#e6edf3">sem fila</text><text x="14" y="100" font-size="15" text-anchor="start" fill="#e6edf3">revisão</text><rect x="126" y="80" width="167" height="28" rx="4" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2.5"/><text x="300.66666666666663" y="100" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">400</text><text x="14" y="140" font-size="15" text-anchor="start" fill="#e6edf3">fila em série</text><rect x="126" y="120" width="94" height="28" rx="4" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2.5"/><text x="227.75" y="140" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">225</text><text x="134" y="140" font-size="15" text-anchor="start" fill="#e6edf3">com fila</text><text x="14" y="180" font-size="15" text-anchor="start" fill="#e6edf3">teste do ramo</text><rect x="126" y="160" width="75" height="28" rx="4" fill="#c084fc" fill-opacity=".35" stroke="#c084fc" stroke-width="2.5"/><text x="209.0" y="180" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">180</text><text x="14" y="220" font-size="15" text-anchor="start" fill="#e6edf3">ramo longo</text><rect x="126" y="200" width="60" height="28" rx="4" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2.5"/><text x="194.0" y="220" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">144</text></svg>
```

Leia três coisas. **A fila se paga:** tira 480 e põe 225. **Ela não é o maior gasto:** depois que ela existe, a revisão passa a ser. **Os multiplicadores mandam:** "metade", "1 em 4" e "12 pessoas" são os números a medir na sua equipe, e são eles que ninguém anota.

A pesquisa aponta para o mesmo lugar. Gunnar Kudrjavets e colegas estudaram meio milhão de revisões. No Phabricator, entre 29% e 63% do tempo de vida de uma mudança era espera **depois de aprovada** e antes de juntar [@kudrjavets2022b, p. 6]. Junção automática resolve boa parte disso. Já a mediana até a aprovação foi de 42 horas no Gerrit e de 16 no Phabricator [@kudrjavets2022b, p. 5]. São horas de gente, e nenhuma fila as encurta.

Outro resultado do mesmo grupo contraria um conselho comum. Em 845.316 pedidos de 100 projetos do GitHub, o tamanho da mudança e o tempo até juntar tiveram correlação fraca, de 0,26 [@kudrjavets2022a, p. 7]. Os autores concluem que mudança pequena não junta mais depressa. Isso não derruba o tronco: mudança pequena esbarra menos e se desfaz melhor. Derruba uma promessa. Se a revisão demora dois dias por falta de combinado, cortar a mudança ao meio dá duas esperas de dois dias.

## O que se sabe sobre ramos e qualidade
Christian Bird e Thomas Zimmermann simularam, com dados do Windows, a retirada de ramos caros e pouco úteis. Cada mudança chegaria 8,9 dias antes, com só 0,04 conflito a mais em média [@bird2012]. Com Emad Shihab, os dois compararam componentes do Windows Vista e do Windows 7. Ramos **desalinhados da estrutura da organização** estavam associados a mais falhas depois do lançamento [@shihab2012].

O segundo achado interessa a quem desenha times. O problema não era só haver ramos. Era o ramo cortar ao meio um grupo de pessoas que precisava conversar.

O DORA associou melhor desempenho a três hábitos: três ramos ativos ou menos, junção diária e nenhum congelamento [@doratbd]. São questionários de 2016 e 2017. Nenhum desses estudos sorteou times para um fluxo ou para o outro. Times bons podem conseguir usar o tronco *porque* já têm testes rápidos.

## Segunda-feira, 14h: três pessoas querem o próximo lugar
A fila da Sol do Vale tem quatro mudanças em teste. Chegam dois pedidos ao mesmo tempo.

**Áureo**, do produto, tem uma demonstração às 16h. Pediu a Caetano um ajuste na cor de um gráfico. **Caetano**, que está ali há nove anos, tem permissão de administrador: "Deixa que eu passo, é rapidinho." **Zuleica**, do faturamento, descobriu uma leitura errada em 1.200 contas. O fechamento é às 18h.

Na terceira posição está a mudança de **Rosa**, que entrou há três meses. É a terceira vez no dia que ela recomeça porque alguém passou. Ela não disse nada. Acha que é assim que funciona. **Noêmia**, que mantém o repositório, viu e está cansada de ser a polícia da fila.

**Os interesses, com generosidade.** Caetano já salvou madrugadas passando na frente, e aprendeu que rapidez é cuidado. Áureo tem um contrato que paga parte da folha. Zuleica vai atender os telefonemas se as contas saírem erradas. Rosa quer entregar algo na semana em que o contrato de experiência será conversado. Noêmia quer que a regra exista sem que ela precise ser a regra.

**Primeiro, a conta.** A fila é em paralelo, com máquinas de sobra. As duas mudanças entram no fim e ficam prontas perto das 14h20. Nenhuma precisa passar. O salto daria dois minutos a cada uma e faria Rosa recomeçar pela quarta vez. Metade das brigas de fila acaba quando alguém mostra a hora prevista de chegada na tela.

**Agora suponha a fila em série.** A espera prevista é de 57 minutos, mais 18 de teste. A primeira fica pronta às 15h15 e a segunda, às 15h33. Ainda dá para as duas. **Importante** e **urgente** se separaram:

::: definicao Folga
Folga é o prazo menos a hora prevista de chegada, sem privilégio. Uma mudança é urgente quando a folga é negativa. As contas erradas são o assunto mais importante da tarde, e têm mais de duas horas de folga.
:::

O critério é da aula, e vem de uma ideia comum em escalonamento. Ele tem uma virtude política: não pergunta quem é a pessoa, nem quanto o trabalho dela vale.

## Quem decide
| Quem decide | O que ganha | O que se perde |
|---|---|---|
| quem tem a permissão | rapidez | o poder de administrador vira direito de passagem; ninguém fica sabendo |
| quem mantém o repositório | conhecimento do código | uma pessoa vira polícia todos os dias, e a porta para quando ela folga |
| a chefia | autoridade para o conflito | sobe tudo; quem grita mais alto ganha |
| regra automática pela folga | igual para todos | prazo inventado para furar; caso novo que a regra não previu |
| **guarda da fila**, em rodízio, com regra escrita | alguém julga o caso raro; o custo se divide | julgamentos um pouco diferentes a cada semana; toma tempo de quem está no turno |

A Sol do Vale ficou com a regra da folga para o caso comum e a guarda em rodízio para a exceção. **Quem pede não decide**, mesmo que seja a guarda da semana: nesse caso, decide a suplente. O tempo de guarda conta como trabalho, e a pessoa pega menos tarefas naquela semana. Sem isso, o rodízio recai sempre sobre quem não sabe dizer não.

A perda é real. Caetano perdeu um atalho que ele usava bem, na maior parte das vezes. Noêmia foi falar com ele antes de publicar a regra, em particular: "Você passou na frente catorze vezes no mês. Em cinco havia gente sem energia, e foi certo. Nas outras nove não havia prazo. Quero que as cinco continuem possíveis para qualquer pessoa, e não só para quem tem a sua permissão. O que falta nesta regra?" Ele apontou um caso que ninguém tinha visto: o conserto da própria máquina de testes. Entrou no texto, com o nome dele no registro.

Ao time, os números foram por **motivo**, e nunca por pessoa. Com Rosa, a conversa foi outra: "Três recomeços no dia não são o normal. Da próxima, fale com a guarda no segundo." Dizer isso a quem chegou é trabalho de quem está há mais tempo.

## A política em uma página
Este é o texto que a cooperativa publicou, ao lado do botão. Copie a forma e troque os critérios.

1. **Regra geral.** Entra por ordem de chegada. A tela mostra a hora prevista de cada uma.
2. **Passa na frente** o que tem folga negativa por um destes motivos: pessoas sem energia ou em risco; dado exposto agora; prazo de lei ou de contrato; conserto da própria fila.
3. **Não passa** por ser pequeno, por causa de demonstração ou pelo cargo de quem pede.
4. **Quem decide** é a guarda da semana. Na ausência, a suplente. Quem pede não decide.
5. **Como pedir.** Uma mensagem no canal: "Peço passagem: motivo, prazo, hora prevista sem passar."
6. **Quem passa avisa** as pessoas que foram empurradas. Ninguém é empurrada duas vezes no mesmo dia sem a guarda falar com ela.
7. **Passar na frente não é pular o teste.** Pular só com duas pessoas de acordo e a máquina de testes fora do ar. O teste roda no mesmo dia.
8. **Limite.** Mais de 1 pedido aceito em cada 10 junções, por duas semanas, abre uma conversa sobre capacidade, e não sobre disciplina.
9. **Prazo da regra.** Revista a cada três meses, com o registro na mão.

O número do item 8 sai da tabela: com 10% de urgentes, quem espera a vez passa de 27 para 29 minutos, e quase ninguém nota. Com 40%, passa para 39. O item 7 tem apoio na documentação do GitLab, que oferece o salto sem refazer testes e avisa do risco: a mudança que pulou não foi verificada junto com as outras da fila, e a soma pode quebrar [@gltrain].

## Justiça de fila, segundo quem estuda filas
Richard Larson, em um artigo que ele mesmo chama de especulativo, defende que a atitude de quem espera pode depender mais de outras coisas do que da duração. A primeira é a **injustiça social**, que ele define como a violação da ordem de chegada. A informação sobre a demora também pesa [@larson1987]. Rosa não estava irritada com 18 minutos. O que doía era recomeçar sem que ninguém dissesse por quê.

Gad Allon e Eran Hanany perguntaram o contrário: por que, em alguns lugares, furar a fila com uma boa desculpa é aceito? Eles tratam a fila como um jogo sem gerente. Se as pessoas se encontram uma vez só, a única norma que se sustenta é a ordem de chegada [@allon2012, p. 494]. Se elas se reencontram, ceder a vez a quem tem urgência pode virar norma estável, desde que dê para descobrir depois se a urgência era verdadeira [@allon2012, p. 494]. Quanto mais paciência com o futuro, mais fácil sustentá-la [@allon2012, p. 503].

É teoria, com clientes de banco como exemplo. Mas ela diz o que um time tem de fornecer: reencontro e **memória**. A leitura da aula: cinco pessoas que se veem todo dia talvez não precisem de nove itens. Trinta precisam do registro, porque ninguém lembra sozinho quem disse "é rapidinho" e o que veio depois.

E há quem escolha abertamente o outro lado. Ao desenhar a sua fila, a equipe do GitHub escreveu que a vazão do sistema deveria prevalecer sobre a justiça com uma mudança individual [@ghfila]. É uma posição política defensável, escrita em um documento de engenharia. O erro seria tomá-la sem notar que se tomou.

**Um degrau acima.** Quem é principal ou diretora lê os pedidos de passagem como sintoma. Nove passagens sem prazo em um mês dizem que promessas são feitas sem olhar a fila, ou que o teste está lento demais. A decisão desse nível é pagar os testes de 9 minutos, que levam a espera de 27 para 2,7. A melhor política de fila é quase não ter fila.

# agora
::: exercicio Que fluxo, e por quê
Diga quantas linhas vivas cada caso pede e que fluxo você proporia: (a) um site com uma versão no ar e testes de 6 minutos; (b) um aplicativo para tratores, com três versões em campo e atualização uma vez por safra; (c) um serviço com uma versão no ar e testes de 50 minutos que oscilam.
:::
::: solucao
(a) Uma. Tronco, com ramos de até um dia. (b) Uma linha de desenvolvimento e uma por versão mantida; o conserto nasce no tronco e é copiado para as versões. (c) Uma, e ainda não é hora de discutir fluxo. Com 50 minutos, cabem menos de dez junções por dia em série, e a oscilação derruba inocentes. Conserte e acelere os testes primeiro.
:::

::: exercicio Antes de comprar máquinas
Chegam 3 mudanças por hora. O teste dura 15 minutos, em série. (a) Qual é a ocupação e a espera na fila? (b) Se a chegada subir para 3,6 por hora? (c) Compare duas propostas para o caso (b): teste de 10 minutos, ou uma classe urgente para 20% das mudanças.
:::
::: solucao
(a) $\rho = 0{,}75$ e $W = 3 \times 7{,}5 = 22{,}5$ minutos. (b) $\rho = 0{,}9$ e $W = 9 \times 7{,}5 = 67{,}5$ minutos. (c) Com 10 minutos, $\rho = 0{,}6$ e $W = 1{,}5 \times 5 = 7{,}5$ minutos, para todas. Com a classe urgente, $W_0 = 6{,}75$ e $\rho_1 = 0{,}18$: as urgentes esperam 8,2 minutos, as comuns, 82,3. A média continua em 67,5. A primeira proposta reduz a espera; a segunda a redistribui.
:::

::: exercicio Um lote por dia
A chance de cada mudança falhar é 5%. Alguém propõe testar as vinte do dia em um lote só, à noite, e refazer uma por uma se falhar. (a) Quantos testes por mudança, em média? (b) O que a conta não mostra?
:::
::: solucao
(a) $1/20 + 1 - 0{,}95^{20} = 0{,}05 + 0{,}64 = 0{,}69$ teste por mudança. O lote de 5 daria 0,43. O maior lote é pior até pela conta dele. (b) O retorno chega no dia seguinte, quando a memória esfriou. E em 64% das noites o lote falha, a refação começa, e o resultado sai ainda mais tarde. Há ainda desencontros que só aparecem na soma: cada uma passa sozinha, e o lote falha de novo.
:::

::: exercicio Ache a hipótese que falta
"Usamos fila de junção, então a nossa linha principal nunca fica vermelha." Dê três situações em que fica.
:::
::: solucao
Um teste oscila e passou por sorte. A ferramenta gravou algo diferente do que testou. Alguém com permissão juntou por fora da fila. Uma quarta: algo de fora do repositório mudou, como um serviço externo ou uma dependência sem versão fixa, e o mesmo código passou a falhar. *Critério:* cada resposta precisa dizer qual hipótese do teorema caiu.
:::

::: exercicio Responda ao Áureo
São 14h, a fila é em série e a hora prevista é 15h15. A demonstração é às 16h. Ele escreve: "Preciso que passe na frente. Fala com o Caetano, ele resolve." Você é a guarda da semana. Escreva até 80 palavras.
:::
::: solucao
Uma versão possível: "Áureo, sem passar na frente a sua mudança fica pronta às 15h15, 45 minutos antes da demonstração. Por isso ela segue na vez dela. Se a previsão passar de 15h40, eu aviso você na hora e a gente decide de novo. Vale abrir a demonstração em uma cópia já com a cor nova, como garantia? Posso ajudar a montar às 14h30."
*Critérios:* começa pela hora, e não pela regra; diz não ao salto e sim à necessidade; traz um limite que reabre a decisão; não cita Caetano nem o atalho. Perde pontos quem responde só "a política não permite".
:::

::: exercicio Desenhe a regra para o seu time
Escreva os itens 2, 4, 7 e 8 da política para um time seu, real ou imaginado, em até 150 palavras. Depois passe a regra para alguém que costuma pedir passagem e pergunte o que falta.
:::
::: solucao
*Critérios de correção.* O item 2 tem motivos que duas pessoas aplicariam do mesmo jeito. O item 4 diz quem decide quando a pessoa falta, e o que acontece quando ela mesma pede. O item 7 separa passar na frente de pular o teste. O item 8 tem um número, e o número leva a rever capacidade. Um ponto extra para quem mudou o texto depois da conversa e registrou de quem veio a ideia.
:::

## Um estudo pequeno
**Pergunta.** Na sua fila, quantos minutos cada passagem à frente ganhou, e quantos custou aos outros?

**Método.** Exporte um trimestre: hora de entrada, de cada recomeço, de saída e o motivo da passagem. Para cada uma, compare a saída real das outras com a que teriam sem o salto, refazendo a fila em um programa como o desta aula.

**Ameaças.** A reconstrução supõe que os testes durariam o mesmo. Motivos escritos depois do fato tendem a parecer mais urgentes. Publique por motivo, nunca por pessoa.

# lembrar
## Discussões que continuam
::: debate A fila ajuda o tronco ou esconde o problema dele?
Fowler descreve a técnica de testar antes de juntar e comenta que um time que funciona bem raramente vê a linha principal vermelha; quando vê, aprende com isso [@fowlerci]. Quem opera repositórios com centenas de pessoas responde que "raramente" vezes centenas é todo dia. Os dois têm razão em tamanhos diferentes. Com dez pessoas e testes de seis minutos, a fila pode ser burocracia. Com trinta, a conta da linha vermelha decide.
:::

::: debate Vazão ou justiça?
Desviar das mudanças grandes, juntar as de baixo risco, abortar testes pouco prováveis: tudo isso melhora a média. E tudo isso pode empurrar sempre as mesmas pessoas, as que mexem no núcleo e têm mudanças lentas. Uma média melhor com o percentil 95 de um grupo piorando é uma escolha. Meça os dois antes de comemorar.
:::

::: aberto Prever o risco de cada mudança
Pesquisas recentes estimam a chance de falha para montar lotes e escolher apostas. Em um estudo de 2026 com dados do Firefox, a melhor combinação reduziu em 32,4% as execuções de testes de desempenho [@sayedsalehi2026, p. 1]. Fica em aberto o efeito sobre pessoas. Se o modelo aprende que mudanças de quem chegou falham mais, elas esperam mais, e o time ensina a novata a não tentar. *Como investigar:* comparar a espera por tempo de casa antes e depois do modelo, com o risco real controlado. *Ameaça:* quem chegou também recebe tarefas diferentes.
:::

::: aberto Uma fila cheia de mudanças escritas por programas
Em abril de 2026, o GitHub atribuiu a sua corrida por capacidade ao salto do desenvolvimento com agentes desde o fim de 2025 e disse estar investindo na fila de junção [@ghincidente]. Se a chegada cresce e o teste não encolhe, a fórmula da espera diz o que acontece. O que não se sabe é qual regra de prioridade serve quando metade da fila não tem uma pessoa esperando do outro lado.
:::

## Para a segunda-feira
1. Meça duas idades: a do ramo mais velho e a mediana. Escreva-as na parede.
2. Descubra se a sua fila é em série ou em paralelo. Pouca gente sabe.
3. Ponha a hora prevista de chegada na tela, antes de escrever qualquer regra.
4. Pergunte quem passou na frente no último mês e por quê. Se ninguém souber, o registro é o primeiro conserto.
5. Pergunte a quem chegou há menos tempo o que ela faz quando a mudança dela recomeça.

## O que levar para uma entrevista
"Tronco ou GitFlow?" costuma ser um convite a repetir uma preferência. Responda com a pergunta das versões vivas. Depois mostre que o ritmo tem um limite físico, a fila, e que a espera explode perto da ocupação cheia. Se apertarem com "e o que é urgente?", diga que prioridade é transferência, que o critério é a folga, e que quem pede não decide. Feche com o que faria você mudar de ideia.
