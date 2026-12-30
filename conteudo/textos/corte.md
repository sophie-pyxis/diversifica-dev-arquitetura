# ideia
## O corte é uma decisão com hora marcada, e a volta tem mais de uma data de validade
A primeira passada separou a rota dos dados. Há uma segunda separação a fazer, entre três palavras que o plano costuma usar como se fossem uma.

::: definicao Corte, volta e ponto sem retorno, nesta aula
O **corte** é o intervalo em que a responsabilidade por um serviço passa do sistema antigo para o novo. Começa na primeira ação que o cliente poderia notar e termina quando alguém com nome declara que o novo está no comando.

A **volta** é um procedimento ensaiado que, iniciado até certo instante, devolve o serviço ao antigo com as perdas que foram combinadas antes.

O **ponto sem retorno** é o último instante em que a volta ainda cumpre o combinado. Depois dele, voltar pode continuar possível, e deixa de ser o que foi prometido.
:::

A definição de volta usa a palavra *combinadas*. Quase nenhuma volta é de graça. O que se decide antes é quanto se aceita perder, quanto tempo ela pode levar e quem aceita isso em nome de quem usa.

O ponto sem retorno, dito assim, no singular, engana. Um corte costuma ter **três**.

| Qual | O que acaba | Quando chega | Quem o vigia |
|---|---|---|---|
| Do relógio | O tempo da madrugada: voltar não termina antes de abrir | Horas depois de começar | Quem conduz o corte |
| Dos dados | O antigo deixa de ter tudo o que o novo gravou | Dias ou semanas depois | Quem cuida do espelho |
| Do mundo | Contratos encerrados, pessoas em outro emprego, equipamento desligado | Meses depois | Quem assina |

O primeiro cai na madrugada do corte e quase nunca está escrito no plano. O segundo é o assunto da primeira passada, e a aula [aula:reversivel] prova quando ele chega: no primeiro registro que o sistema antigo não sabe representar. O terceiro costuma ser tratado como limpeza. Demitir a última pessoa que sabia operar o antigo fecha a volta com mais firmeza do que apagar um banco.

```svg alt="Linha do tempo com três marcos. O do relógio chega na madrugada do corte, o dos dados depois de dias, o do mundo depois de meses. Uma barra verde, a volta, vai estreitando a cada marco" legenda="A barra verde é o que ainda se pode desfazer. Ela encolhe em degraus. Em um bom plano, cada degrau tem data, critério e o nome de quem o autoriza."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">o que ainda se pode desfazer</text><path d="M14 44H110V62H222V82H330V102H386V122H14Z" fill="#173a30" stroke="#34d399" stroke-width="2"/><path d="M110 40V150" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><text x="110" y="170" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">relógio</text><text x="110" y="190" font-size="15" text-anchor="middle" fill="#a9b7c6">horas</text><path d="M222 40V150" stroke="#6aaeff" stroke-width="3" stroke-dasharray="6 5"/><text x="222" y="170" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">dados</text><text x="222" y="190" font-size="15" text-anchor="middle" fill="#a9b7c6">dias</text><path d="M330 40V150" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><text x="330" y="170" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">mundo</text><text x="330" y="190" font-size="15" text-anchor="middle" fill="#a9b7c6">meses</text><text x="22" y="112" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">volta</text><path d="M14 142H386" stroke="#64748b" stroke-width="2"/><text x="14" y="170" font-size="15" text-anchor="start" fill="#e6edf3">corte</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M14 142H386"/></circle><text x="200" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">três fins, três datas, três nomes</text></svg>
```

## A expressão veio de quem voava sobre o mar
Quem voa para uma ilha precisa saber até onde pode ir e ainda voltar com o combustível que tem. O ponto se calcula com três números: $E$, o tempo total de voo que o combustível permite, $v_i$, a velocidade na ida, e $v_v$, a velocidade na volta. Ida e volta cobrem a mesma distância. Se a pessoa voa por um tempo $t$ e volta, gasta $t + t\,v_i/v_v$. Igualando a $E$:

$$ t^{*} = \frac{E \cdot v_v}{v_i + v_v} $$

James Albright, piloto e autor de um site técnico de aviação, prefere outro nome para a mesma conta: **ponto de retorno seguro** [@albright2014]. A troca de nome muda a pergunta. "Ponto sem retorno" parece uma parede que chega. "Retorno seguro" lembra que alguém prometeu uma volta com reserva para esperar e pousar, e que a promessa tem um limite.

O corte de um sistema tem a mesma conta, com tempo no lugar de combustível.

::: teorema O último instante para decidir
Seja $W$ a duração da janela, $d$ o tempo para perceber e decidir, $r_0$ a parte fixa da volta e $\rho \ge 0$ quantos minutos de volta cada minuto de avanço acrescenta. Se a volta iniciada depois de $t$ minutos de avanço leva $r_0 + \rho t$, ela termina dentro da janela se, e somente se,

$$ t \le t^{*} = \frac{W - d - r_0}{1 + \rho}. $$
:::

::: demonstracao
O tempo total é $t + d + r_0 + \rho t$. Ele cabe em $W$ quando $(1+\rho)\,t \le W - d - r_0$. Como $1 + \rho$ é positivo, dividir preserva o sentido da desigualdade.
:::

Com $d = r_0 = 0$ e $\rho = v_i/v_v$, a expressão vira a do avião: $W/(1 + v_i/v_v) = W v_v/(v_i + v_v)$. A pessoa que conduz o corte e a que voa sobre o mar vigiam o mesmo número.

O teorema supõe que a volta cresce em linha reta. Há passos que dão um salto: apagar uma tabela, mudar o endereço que o parceiro usa. Para esses, a conta se faz passo a passo, como na parte "Veja rodar".

## De onde vem o "ir ou não ir"
A pergunta em voz alta, feita a cada responsável antes de uma ação sem volta, ficou conhecida nos lançamentos espaciais. O manual de engenharia de sistemas da NASA trata a verificação, a operação ensaiada e os treinos como trabalho que serve para dar, a quem decide, informação para a decisão de ir ou não ir [@nasa2016, p. 33]. O mesmo manual sugere que o registro de uma decisão tenha um campo próprio para a **discordância**: quem discordou, por quê, e o que se fez com isso [@nasa2016, p. 201].

Os dois detalhes juntos dizem o que essa reunião é. Ela não testa o sistema; isso já foi feito. Ela reúne o que se sabe, pergunta o que não se sabe e obriga alguém a responder em nome próprio. O que acontece quando a pergunta se inverte, e quem tem dúvida precisa **provar** que não se deve ir, é a história da véspera do lançamento da Challenger, contada em [aula:quemdecide].

## Vizinhos que se confundem com o corte
| Nome | O que é | A diferença que importa |
|---|---|---|
| Publicação | Pôr uma versão no ar | O dono dos dados é o mesmo antes e depois |
| Liberação aos poucos | Mais gente usa a versão nova a cada dia | Diminui quem sofre; não cria a volta dos dados |
| Troca de chave | Mudar a rota | É um passo do corte, e o mais rápido |
| Passagem de mando | Trocar quem grava | É o coração técnico do corte; a prova está em [aula:fonteverdade] |
| Desligamento | Retirar o antigo | Vem depois, e fecha o terceiro ponto sem retorno |
| Recuperação de desastre | Voltar a funcionar após uma perda | Não escolhe a hora; o corte escolhe |

Escolher se o corte será por domínio, por grupo ou por percentual é assunto de [aula:coorte]. Esta aula vale para cada um dos cortes que essa escolha produzir. Um programa com doze ondas tem doze cortes, e a volta da décima segunda não é a mesma da primeira.

::: limite O que esta aula leu
Os casos daqui vêm de relatórios oficiais de governos e reguladores, de uma fundação de segurança aérea e de imprensa especializada, quando o número só estava ali. Eles descrevem organizações grandes e serviços públicos. As contas são da aula, com números inventados onde estiver dito.
:::

# imagine
## O que o barco mostra e o que esconde
**Onde acerta.** A corda é o espelho, e a volta depende dela, não do motor. Quem olha só para o barco acha que ele pode voltar porque ainda está perto do cais.

**Onde engana.** Na história, a corda está presa ou está solta. A corda de um sistema **estica**. No primeiro dia, a volta leva dez minutos. No décimo quinto, há duzentas mil consultas na fila, um campo novo sem lugar no antigo e uma recepcionista que já esqueceu a tela velha. A corda continua amarrada e já não puxa.

**O que esconde.** O barco leva gente, e a gente não segura a corda. Quem decide soltá-la fica na margem. Na Rede Aroeira, quem descobre que a consulta sumiu é uma pessoa que tomou dois ônibus para chegar. Por isso o combinado sobre o que se aceita perder precisa ser lido por alguém que atende o balcão, e não só por quem escreve o plano.

# preveja
## Quase todo mundo pousa, mesmo com o critério mandando subir
A previsão mais comum antes de um corte é: "se os critérios não forem atendidos, a gente para". A aviação tem o maior experimento natural sobre essa frase. A política das empresas manda desistir do pouso e subir de novo quando a aproximação está fora dos limites. A Flight Safety Foundation, em relatório de 2017, estima que isso aconteça em cerca de **3%** das aproximações que deveriam ser abandonadas [@fsf2017, p. 3]. As outras 97% seguem até o chão.

São pessoas treinadas, com critério escrito, instrumentos à vista e a própria vida a bordo. O relatório ouviu 2.340 pilotos de vários continentes e comparou quem subiu com quem insistiu [@fsf2017, p. 8 e 9]. Três achados viajam bem para uma sala de corte.

- **O critério parece irreal.** Quem continuou tendia a achar os limites da empresa pouco realistas [@fsf2017, p. 4 e 16]. Critério que ninguém respeita no treino não será respeitado às 4h.
- **Alguém precisa dizer em voz alta.** Entre os que subiram, 56% se lembravam de alguém sugerindo a manobra. Entre os que insistiram, 13% [@fsf2017, p. 16].
- **A direção não olhava.** A gestão das empresas estava, em geral, distante do descumprimento e pouco ciente do efeito dele [@fsf2017, p. 4].

O mesmo relatório impede uma leitura ingênua. Subir de novo também tem risco: as tripulações contam que uma em cada dez dessas manobras teve um desfecho potencialmente perigoso [@fsf2017, p. 4]. **Desistir é uma operação, e não a ausência de uma.** Quem nunca a treinou vai fazê-la pela primeira vez no pior dia.

::: limite O que a comparação não prova
As respostas são lembranças, dadas por quem aceitou participar. Um piloto tem segundos, e uma equipe de corte tem minutos ou horas. O número de 3% é uma estimativa do setor, reunida pela própria fundação. Não encontramos, nesta busca, uma taxa equivalente para cortes de sistema.
:::

## O ensaio que quase deu errado ensina a coisa errada
Segunda previsão: "no ensaio deu certo, então estamos prontos". Falta perguntar *como* deu certo. Robin Dillon e Catherine Tinsley pediram a estudantes e a pessoas da NASA e de empresas contratadas que avaliassem quem gerenciava um projeto fictício. A missão terminava em sucesso, em fracasso, ou em sucesso por sorte. As notas do sucesso por sorte foram parecidas com as do sucesso. Em outros estudos do mesmo artigo, saber de um quase acidente levou as pessoas a escolher a opção **mais** arriscada depois, porque sentiam menos risco [@dillon2008].

Em um ensaio de corte, a sorte tem esta cara: "a carga terminou às 5h40, e a janela fechava às 6h". O relatório vai dizer "concluído dentro da janela". A frase honesta é "sobraram 20 minutos, e a única causa foi a rede estar vazia". Depois de cada ensaio, faça uma pergunta a mais: **o que precisaria ter sido só um pouco diferente para isso falhar?**

## E a intuição contrária também erra
Há quem preveja que todo corte de um dia só machuca. Onde isso foi medido com cuidado, em 17 hospitais dos Estados Unidos que ligaram o prontuário eletrônico em uma data única, a equipe esperava piora e não a encontrou na média [@barnett2016]. A aula [aula:bigbang] lê esse estudo por inteiro, com o intervalo e os limites dele. Para esta aula, interessa um aviso dos próprios autores: a comparação de dois hospitais quaisquer dos dezessete poderia levar a conclusões opostas. A média não se mexeu, e os casos variaram.

Um corte de um dia pode dar certo. O que muda de um para o outro está na preparação, e é ela que o resto desta aula examina.

::: exemplo Três previsões para escrever antes do próximo corte
1. A que horas vamos perceber o primeiro defeito sério, e quem vai perceber?
2. Quantos minutos vão passar entre alguém dizer "tem algo errado" e alguém dizer "volta"?
3. Qual passo vai demorar mais que o previsto?

Guarde em envelope fechado e abra na semana seguinte. Se errar muito a segunda, o problema não está no sistema.
:::

# rodar
## O relógio da volta anda mais rápido que o do corte
O desafio da primeira passada somou quatro tempos: perceber, decidir, copiar, trocar. Falta pôr essa soma dentro de uma janela. A Rede Aroeira, com números inventados, tem dez horas, das 20h de sábado às 6h de domingo. Decidir leva 20 minutos. Voltar leva 60 minutos fixos, mais meio minuto por minuto já avançado, porque é preciso desfazer o que foi feito.

```python rodar
janela = 600
decidir = 20
fixo = 60
por_minuto = 0.5

print("feito  voltar  total  cabe?")
for feito in range(0, 541, 90):
    voltar = fixo + por_minuto * feito
    total = feito + decidir + voltar
    cabe = "sim" if total <= janela else "não"
    print(f"{feito:5} {voltar:7.0f} {total:6.0f}  {cabe}")

ultimo = (janela - decidir - fixo) / (1 + por_minuto)
print("Último minuto para começar a decidir:", round(ultimo))
```

A janela tem 600 minutos, e o último instante para começar a decidir é o minuto **347**, à 1h47. O corte pode estar indo bem e só ter passado um pouco da metade. A partir dali, a madrugada continua, e a volta prometida não cabe mais nela.

Esse número muda a conversa. Sem ele, às 3h alguém pergunta "ainda dá para voltar?", e a sala discute. Com ele, a pergunta foi respondida na semana anterior. À 1h30, a condutora do corte pergunta a cada responsável: "até a 1h47 podemos voltar. Você quer continuar?".

```svg alt="Gráfico com o tempo de avanço na horizontal. A linha do tempo total com volta sobe e cruza a linha horizontal da janela, 600 minutos, no minuto 347" legenda="Até o ponto amarelo, voltar termina antes das 6h. Depois dele, a linha passa do teto. O corte ainda está no meio quando a volta acaba. Números inventados, os mesmos do programa."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><path d="M50 220H386M50 220V34" stroke="#64748b" stroke-width="2"/><path d="M50 100.0H386" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="8 6"/><text x="56" y="92.0" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">janela: 600 min</text><path d="M50.0 204.0L262.1 100.0" stroke="#34d399" stroke-width="4"/><path d="M262.1 100.0L380.0 42.0" stroke="#94a3b8" stroke-width="4"/><path d="M262.1 100.0V220" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><circle cx="262.1" cy="100.0" r="8" fill="#facc15"/><text x="262.05555555555554" y="240" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">347</text><text x="50" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="386" y="240" font-size="15" text-anchor="end" fill="#a9b7c6">540</text><text x="218" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">minutos de avanço</text><text x="56" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">total, se voltar (min)</text><text x="145.66666666666669" y="194.0" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">volta cabe</text><text x="386" y="84.0" font-size="15" text-anchor="end" fill="#94a3b8" font-weight="700">não cabe</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M50.0 204.0L262.1 100.0"/></circle></svg>
```

Três maneiras de empurrar o minuto 347 para a frente, da mais barata para a mais cara:

1. **Encurtar a decisão.** De 20 para 5 minutos, o limite vai para 1h56. Custa combinar antes quem decide.
2. **Diminuir o que cresce.** Se os passos difíceis de desfazer ficam para o fim, $\rho$ é pequeno no começo. A prova da melhor ordem está em [aula:reversivel].
3. **Tirar trabalho da madrugada.** Copiar o histórico nos dias anteriores, com o antigo no ar. A janela fica para o que só se pode fazer parado.

### Quando não existe madrugada
Nem todo serviço dorme. Stefan Strobl descreve o sistema central de voos de um aeroporto europeu. Havia uma folga de duas a três horas por noite. Passar de **uma hora** parado já fecharia uma das duas pistas, e quatro horas fechariam o aeroporto [@strobl2019, p. 55]. A janela que vale ali não é a da folga. É a do primeiro dano, uma hora.

Refaça a conta com $W = 60$. Se perceber e decidir levam 10 minutos, e a volta leva 15 fixos mais meio por minuto de avanço, $t^{*} = (60 - 10 - 15)/1{,}5$, pouco mais de **23 minutos**. Os tempos de volta são inventados; a hora é do caso. Um corte que caiba em 23 minutos não pode copiar nada de grande nem conferir linha por linha. Tudo isso tem de acontecer antes, com os dois sistemas no ar. É o que a equipe do aeroporto fez, movendo funções aos poucos, e a história está em [aula:dualrun].

A conta serve, então, para uma decisão que vem meses antes da noite: **que tamanho de corte esta operação aguenta?** Se o último minuto der negativo, o corte não cabe, e nenhuma habilidade da equipe muda isso. Corte menor, ou volta mais rápida.

## Três ensaios não dizem o que parecem dizer
"Ensaiamos três vezes, e o pior tempo foi 4h10. A janela tem 5 horas. Estamos seguros." Quanto essa frase vale?

::: teorema A próxima vez pode ser a pior
Se os tempos de $n$ ensaios e o do corte real vêm do mesmo processo, sem ordem privilegiada e sem empates, a chance de o corte real demorar **mais que o pior ensaio** é $\dfrac{1}{n+1}$.
:::

::: demonstracao
São $n+1$ tempos. Como nenhuma ordem é privilegiada, cada um deles tem a mesma chance de ser o maior. O corte real é um dos $n+1$. Logo, a chance de ser ele o maior é $1/(n+1)$.
:::

A prova não supõe nenhuma curva para os tempos. Só pede que o dia do corte seja "mais um dia como os ensaios". Essa hipótese é generosa. No dia real há mais gente olhando, mais cansaço e o volume verdadeiro. O número do teorema é, portanto, um piso otimista.

```python rodar
import random
from itertools import permutations


def passa_do_pior(ensaios):
    ordens = list(permutations(range(ensaios + 1)))
    pior = sum(o[-1] == max(o) for o in ordens)
    return pior, len(ordens)


def com_folga(ensaios, folga, vezes=6000):
    random.seed(7)
    fora = 0
    for _ in range(vezes):
        t = [random.lognormvariate(0, 0.2) for _ in range(ensaios + 1)]
        fora += t[-1] > max(t[:-1]) * folga
    return fora / vezes


for n in (1, 2, 3, 5):
    pior, total = passa_do_pior(n)
    print(
        f"{n} ensaios: passa do pior em {pior}/{total}"
        f" = {pior / total:.0%};"
        f" com folga de 25%, {com_folga(n, 1.25):.0%}"
    )
print("sem falha em n ensaios, a chance real pode ser até:")
for n in (1, 3, 5, 10, 30):
    print(f"  {n:2} ensaios: {1 - 0.05 ** (1 / n):.0%}")
```

Com três ensaios, há **uma chance em quatro** de passar do pior tempo visto. Somar 25% de folga ao pior ajuda muito: no modelo do programa, que supõe variação de uns 20% de um dia para o outro, a chance cai para 6%. O modelo é inventado, e a sua variação pode ser outra. A lição fica: a folga compra mais que um quarto ensaio.

O segundo bloco responde a outra frase comum: "ensaiamos a volta três vezes e nunca falhou". Zero falha em três tentativas é compatível, com 95% de confiança, com uma chance real de falha de até **63%**. Em dez, até 26%. Em trinta, até 10%. James Hanley tratou dessa pergunta para a medicina, em um artigo de 1983 cujo título pergunta se está tudo bem quando nada dá errado [@hanley1983]. O texto não abriu para esta aula; a conta acima é direta. Se a chance de falha é $p$, a de ver zero em $n$ é $(1-p)^n$, e o limite é o $p$ que deixa essa chance em 5%.

Ninguém vai ensaiar um corte trinta vezes. A conclusão certa não é "ensaie trinta". É não usar a contagem de ensaios como prova de segurança. Eles servem para **achar defeitos** e medir tempos. A segurança vem de poder voltar, e a volta também precisa ser ensaiada.

## A fila do espelho nem sempre esvazia
A primeira passada dividiu 3.600 gravações por 8 por segundo e achou 7,5 minutos. A conta supõe que ninguém grava enquanto a fila esvazia. Se o serviço continua no ar, chegam gravações novas.

Com fila $B$, cópia de $\mu$ por segundo e chegada de $\lambda$ por segundo, a fila zera em $B/(\mu - \lambda)$, se $\mu > \lambda$. Se chegam 6 por segundo e saem 8, os 7,5 minutos viram $3.600/2 = 1.800$ segundos, **meia hora**. Se chegam 8, a fila nunca zera, e a volta sem parar as gravações não existe.

Daí sai uma medida para o painel do espelho. O tamanho da fila engana. O número útil é o **tempo para esvaziar** no horário de pico, porque é ele que entra na conta da volta. Marque um alarme quando passar da metade do que a volta permite. O modelo de fila mais completo está em [aula:littleproc].

## Um roteiro que se lê às quatro da manhã
O roteiro do corte é um documento para gente cansada. O exemplo é fictício e mostra um trecho.

| Hora | Passo | Quem | Pronto quando | Voltar daqui custa |
|---|---|---|---|---|
| Sáb. 19h30 | Chamada: todos na linha, contatos testados | Iara | Lista completa | Nada |
| 20h00 | Fechar o agendamento no antigo | Caio | Tela mostra "volte às 6h"; zero gravação por 5 min | 10 min |
| 20h15 | Escoar a fila e conferir totais por clínica | Bia | 40 totais iguais | 15 min |
| 21h00 | **Portão 1**: abrir o novo para a equipe | Iara | Três respostas "vou" | 20 min |
| 21h15 | 30 consultas de teste, de ponta a ponta | Lúcia, recepção | 30 na tela e na impressora | 30 min |
| 23h00 | Ligar o espelho de volta e conferir | Bia | Consulta do novo aparece no antigo | 45 min |
| 1h30 | **Portão 2**: última chance dentro da janela | Iara, com Rosa | Critérios da folha; decisão escrita | 1h47 é o limite |
| 5h00 | Abrir para uma clínica | Caio | 20 consultas reais sem reclamação | Volta com espelho |
| 6h00 | Abrir para todas | Caio | Rosa declara | Volta com espelho |

Cinco cuidados tornam essa tabela útil.

- **"Pronto quando" descreve algo que se vê.** "Migração concluída" não serve. "40 totais iguais" serve.
- **Cada linha tem uma pessoa, e não uma equipe.** E uma reserva, com telefone, em outra coluna.
- **A última coluna é a que falta em quase todo plano.** Preenchê-la obriga a pensar na volta passo a passo.
- **A recepção está no roteiro.** Lúcia testa o que nenhum teste automático vê: se a etiqueta sai legível.
- **O espelho é ligado antes do portão 2.** Assim, a volta depois das 6h já está de pé quando alguém decide que ela existe.

# linhas
## O critério se escreve com a cabeça fria, e o corte acontece com a cabeça quente
A figura dos estados mostra quando existe seta de volta. Falta dizer o que faz alguém tomar uma seta ou outra. Uma folha de critérios boa tem quatro tipos de linha, e a confusão entre eles é a causa de muita reunião longa.

| Tipo | Exemplo da Rede Aroeira | Quem responde | Se falhar |
|---|---|---|---|
| Barreira | Totais das 40 clínicas iguais | Um número | Não vai, sem discussão |
| Medida com faixa | Volta ensaiada em até 45 min; aceitável até 60 | Um número e um limite | Vai com ressalva escrita |
| Juízo | A recepção se sente pronta | Uma pessoa nomeada | A pessoa explica; a condutora decide |
| Contexto | Sem feriado, sem campanha de vacina, equipe descansada | Quem conduz | Adia |

A primeira linha não admite conversa, e por isso precisa ser curta. A terceira incomoda quem gosta de números. Ela está ali porque a recepção sabe coisas que nenhum indicador mede, e porque transformar esse saber em uma nota de 1 a 5 o destrói.

## Cem critérios protegem menos que dez
A tentação, depois de um susto, é aumentar a lista. Há um preço que se calcula. Suponha que cada item tenha uma chance pequena de acusar problema onde não há: um teste instável, um número medido na hora errada.

```python rodar
def para_sem_motivo(itens, erro):
    return 1 - (1 - erro) ** itens


for itens in (5, 10, 20, 40):
    print(
        f"{itens} itens, 2% de alarme falso em cada:"
        f" a lista para à toa em"
        f" {para_sem_motivo(itens, 0.02):.0%} dos dias"
    )
```

Com 2% de alarme falso em cada item, uma lista de quarenta barreiras independentes para o corte à toa em **55%** das madrugadas. Ninguém aguenta isso por muito tempo. O que as equipes fazem é previsível: criam a categoria "vermelho, mas pode ir". A partir desse dia, a lista inteira perde a força, e o item que era sério passa junto com os outros. Os alarmes reais não são independentes, e a conta exata muda. A direção não muda.

A regra da aula: **poucas barreiras, cada uma ligada a um dano que alguém sabe descrever**. Se ninguém consegue completar a frase "se isto falhar, então fulana...", o item é informação, e não barreira.

O contrário também é um erro conhecido. A inspetoria do departamento de transportes dos Estados Unidos criticou um programa que usava como marco de avanço uma etapa em que o sistema só estava pronto para um uso muito limitado. O marco era cumprido, e a direção ganhava uma falsa sensação de maturidade [@oig2012, p. 12]. A história completa vem na parte "Quebre de propósito".

A medicina viveu esse debate com outra lista. Em Ontário, no Canadá, uma política levou os hospitais a adotar a lista de verificação de cirurgia segura. David Urbach e colegas compararam três meses antes e três depois, em 101 hospitais e mais de 200 mil procedimentos. O risco ajustado de morte foi de 0,71% para 0,65%, uma diferença que o acaso explicaria, e as complicações quase não mudaram [@urbach2014]. O achado não diz que listas são inúteis; outros estudos encontraram ganho. Diz que **adotar** a lista e **usar** a lista são coisas diferentes. Uma folha de corte preenchida na véspera, por uma pessoa, em nome de todas, é adoção.

## Quando vale adiar: uma conta em uma linha
Seja $p$ a chance de um defeito sério, $q$ a chance de a volta funcionar, $V$ o custo de voltar, $L$ o custo de falhar sem volta e $A$ o custo de adiar. Se adiar elimina o defeito, ir agora compensa quando

$$ p\,\bigl(q\,V + (1-q)\,L\bigr) < A. $$

Com números inventados, em milhares de reais: adiar custa 30, voltar custa 40, e falhar sem volta custa 900.

| A volta funciona em | Custo esperado de um defeito | Ir compensa se a chance de defeito for menor que |
|---|---|---|
| 90% das vezes | $0{,}9 \times 40 + 0{,}1 \times 900 = 126$ | 24% |
| 50% das vezes | $0{,}5 \times 40 + 0{,}5 \times 900 = 470$ | 6% |

A mesma equipe, com o mesmo sistema, pode aceitar um risco quase **quatro vezes maior** quando a volta foi ensaiada. O ensaio da volta não é um cuidado de fim de lista. Ele compra liberdade para avançar.

A conta tem três limites. Adiar raramente elimina o defeito: compare o risco de hoje com o de daqui a um mês, e não com zero. $L$ não cabe em reais quando inclui a saúde de alguém; nesse caso, trate como barreira, e não como parcela. E ninguém conhece $p$. Use a fórmula ao contrário: "para irmos com volta de 50%, precisamos acreditar que a chance de defeito é menor que 6%. Alguém aqui assina isso?".

## A pergunta certa é "você quer ir?", e não "alguém é contra?"
O silêncio decide muitas reuniões. A forma da pergunta muda quem carrega o peso.

- **"Alguém vê problema?"** Quem tem dúvida precisa interromper, provar e atrasar os outros. O padrão é ir.
- **"Você está pronta? Diga o que viu."** Cada pessoa precisa afirmar. O padrão é não ir.

A segunda forma tem custo: leva mais tempo e cria chance de bloqueio. Em troca, ela distingue "concordo" de "não me perguntaram". Um roteiro para os portões, com quatro regras:

1. A condutora chama cada pessoa pelo nome, em ordem fixa, e **quem tem menos poder fala primeiro**.
2. A resposta é "vou", "não vou" ou "vou com ressalva", seguida de uma frase com o que a pessoa **viu**.
3. Um "não vou" de quem responde por uma barreira para o corte. Não se pede que prove. Pede-se que diga o que o faria mudar de ideia.
4. A decisão, a hora e as ressalvas são lidas em voz alta e escritas.

Quem decide no fim? O Banco da Inglaterra oferece um exemplo recente. Na troca do sistema que liquida os grandes pagamentos do país, um conselho executivo aprovava os lançamentos com critérios de prontidão definidos, conferidos de forma independente. A decisão final foi delegada à pessoa responsável pelo programa e à direção técnica, para ficar com quem conhecia o estado real [@nao2025, p. 26]. São duas camadas: o conselho aprova as **regras** com semanas de antecedência, e quem está perto dos fatos as **aplica**. Um conselho acordado às 3h para interpretar um gráfico faz mal as duas coisas.

## O nome na decisão, visto pela lei
"Quem decide?" é também uma pergunta jurídica, e o medo da resposta faz gente boa se calar no portão 2. Conhecer a regra ajuda. No Brasil, para agentes públicos, a Lei de Introdução às Normas do Direito Brasileiro diz que a pessoa responde pessoalmente por decisões e opiniões técnicas em caso de **dolo ou erro grosseiro** [@lindb, art. 28]. E manda que se considerem, ao julgar a gestão, os obstáculos e as dificuldades reais de quem geriu [@lindb, art. 22]. Nas companhias, a Lei das S.A. permite ao juiz excluir a responsabilidade de quem administrou de boa-fé e no interesse da empresa [@lei6404, art. 159, § 6º].

Nenhuma das duas perdoa descuido. As duas dão valor ao que se sabia **na hora**. Daí a importância prática do registro do portão: que números estavam na mesa, quem disse o quê, que ressalva foi aceita e até que horas a volta existia. Escrito às 1h40, ele mostra uma decisão. Escrito na segunda-feira, mostra uma defesa.

O registro serve também a quem discordou. Uma pessoa que disse "não vou", com motivo, e foi vencida, precisa ter isso escrito, e não por vingança: na próxima vez, a equipe vai querer saber quem enxergou primeiro. A forma do registro está em [aula:adr]. Esta aula não é orientação jurídica; se há risco para pessoas ou contratos, chame quem advoga antes do corte, e não depois.

## O ensaio tem quatro tamanhos
A receita federal da Nova Zelândia trocou os seus sistemas em etapas, e publicou como preparava cada corte. Havia três ensaios formais: uma leitura do roteiro no papel, uma passagem completa em horário de trabalho, que podia levar até duas semanas, e uma execução técnica inteira, em tempo real [@ird2026]. Na etapa com os dados mais complexos, fizeram ainda seis ensaios menores, até que a conferência dos dados ficasse correta.

| Ensaio | O que ele acha | O que ele não acha |
|---|---|---|
| Leitura em voz alta | Passo sem dono, ordem impossível, telefone errado | Tempo |
| Passagem devagar | Comando que falha, permissão que falta | Cansaço, volume |
| Tempo real, com volume verdadeiro | Duração, gargalo | Reação de quem usa |
| **Volta**, a partir do ponto mais avançado | Se a promessa é verdadeira | O defeito que só o uso revela |

A quarta linha é acréscimo da aula, e a mais cortada quando o prazo aperta. Ensaie a volta do **pior** ponto, o do minuto 347, e não do começo. E ensaie com a versão que será instalada. Um banco britânico tinha testado a volta com uma versão um pouco diferente da que pôs no ar, e foi a volta que derrubou o serviço por dias; o caso está em [aula:riscooper].

Dois números do relato neozelandês ajudam a calibrar expectativas. A duração da parada só foi conhecida com certeza **depois do terceiro ensaio**. E as janelas variaram de 2 a 7 dias, encaixadas em feriados, com no máximo 3 dias úteis de portas fechadas [@ird2026]. A equipe precisou escolher entre anunciar a data cedo, com risco de mudar, e esconder a dúvida. Anunciou, e teve de corrigir uma vez. O texto é da própria instituição, que tinha interesse em mostrar sucesso. Vale como descrição do método.

## Ensaiar com gente acha o que o papel não mostra
A área que mais mediu ensaios de estreia não é a de sistemas. É a de hospitais novos. Antes de receber o primeiro paciente, equipes simulam atendimentos no prédio vazio e anotam tudo o que poderia ferir alguém.

Em um hospital de 349 leitos em Riade, na Arábia Saudita, Tarek Hazwani e colegas fizeram isso em três fases, ao longo de 14 meses, com a terceira dedicada a testar de novo o que tinha sido consertado. Contaram **136 ameaças**, 97 delas de alto risco, e relatam que mais de 76% foram reduzidas pelo trabalho [@hazwani2024]. Eram coisas como elevador com defeito, aparelho de comunicação mudo, equipamento que faltava e equipe que não conhecia o procedimento. Em uma unidade de terapia intensiva para recém-nascidos nos Estados Unidos, 111 profissionais participaram de simulações, e das conversas depois delas saíram **305 ameaças**. Um ano após a mudança, 29 continuavam sem solução [@dadiz2020].

Três coisas atravessam para um corte de sistema.

- **O achado vem da conversa depois.** Os dois estudos tiram as ameaças da reunião em que as pessoas contam o que viveram. Um ensaio que termina em "deu certo, podem ir dormir" joga fora metade do valor.
- **A segunda passada é parte do método.** Consertar e não testar de novo é supor. A terceira fase de Riade achou menos ameaças, e não achou zero.
- **Nem tudo se resolve.** Os 9% que sobraram um ano depois precisam de dono. Um corte que espera a lista zerar não acontece. Um que esconde a sobra repete o "vermelho, mas pode ir".

Leia os números com cuidado. Nenhum dos dois tem grupo de comparação: não se sabe o que teria acontecido sem ensaio. O primeiro foi escrito por quem conduziu o programa, e as parcelas por fase que o texto traz não somam o total. Do segundo, lemos o resumo. Eles provam que ensaiar com gente **acha** muito. Não medem quantos danos evitou.

## Cinco cadeiras, e ninguém senta em duas
O roteiro neozelandês previa um centro de controle, para onde subia qualquer tarefa que saísse do plano e pudesse afetar a estreia [@ird2026]. A Rede Aroeira é pequena e não tem um centro. Tem cinco cadeiras.

| Cadeira | O que faz | O que não faz |
|---|---|---|
| Condução | Chama os portões, decide o que é dela, leva o resto a quem decide | Não digita comandos |
| Mãos | Executa o passo e diz "feito" com a prova | Não decide mudar a ordem |
| Relógio | Avisa os prazos, conta os 30 minutos da causa | Não conserta |
| Registro | Escreve hora, fato e decisão | Não resume de memória no fim |
| Voz | Fala com clínicas, direção e público | Não promete horário que o relógio não deu |

A separação que mais rende é entre **mãos** e **relógio**. Quem está perto do conserto acredita que falta pouco, e tem razões honestas para acreditar. Alguém precisa ter como único trabalho não acreditar.

A que mais se esquece é a **voz**. Se ela não existe, a direção telefona para quem está com as mãos no teclado. Cada ligação custa dez minutos, e o último minuto não espera.

Com três pessoas, junte registro e relógio, e deixe a voz com alguém fora da sala. Com duas, o corte precisa ser menor. Se só há uma pessoa capaz de fazer tudo, o risco não está na madrugada: ele está em [aula:pessoachave].

## Desistir no meio também se projeta
Existe um desenho em que cancelar uma mudança de lugar é barato por construção. Nguyen Tran, Marcos Aguilera e Mahesh Balakrishnan, da Microsoft, propuseram mover dados entre centros de dados por **camadas**, como folhas transparentes empilhadas. Para mudar um dado de lugar, põe-se uma folha nova por cima; as gravações caem nela, e a cópia do que está embaixo corre em paralelo. Para desistir, retira-se a folha e desce-se para a de baixo só o que as pessoas gravaram, e não o que a própria migração copiou [@tran2011, seção 4].

A ideia que se leva para qualquer corte está na última frase: **marque o que nasceu depois do corte**. Uma coluna com "gravado pelo novo, a partir de tal hora" transforma a volta em copiar um conjunto pequeno e conhecido. Sem a marca, a volta começa por uma investigação.

```svg alt="Duas folhas empilhadas. A de baixo é o antigo, com registros cinza. A de cima é o novo, com dois registros amarelos gravados por pessoas. Uma seta desce só os amarelos" legenda="Desistir é retirar a folha de cima e descer só o que é amarelo. Quem não marcou a origem de cada gravação precisa comparar tudo com tudo. Desenho da aula, a partir da ideia de Tran e colegas."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M60 36H340L380 102H20Z" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="30" y="28" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">folha nova, por cima</text><path d="M60 170H340L380 236H20Z" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><text x="30" y="162" font-size="16" text-anchor="start" fill="#94a3b8" font-weight="700">folha antiga, embaixo</text><rect x="72" y="54" width="34" height="24" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="118" y="54" width="34" height="24" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="164" y="54" width="34" height="24" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="210" y="54" width="34" height="24" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="262" y="54" width="34" height="24" rx="3" fill="#facc15"/><rect x="306" y="54" width="34" height="24" rx="3" fill="#facc15"/><rect x="72" y="190" width="34" height="24" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="118" y="190" width="34" height="24" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="164" y="190" width="34" height="24" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="210" y="190" width="34" height="24" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/><path d="M301 84V178M293 168L301 180L309 168" fill="none" stroke="#facc15" stroke-width="3"/><text x="290" y="134" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">desce só o amarelo</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M301 84V178"/></circle><rect x="24" y="254" width="18" height="16" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/><text x="48" y="267" font-size="15" text-anchor="start" fill="#a9b7c6">copiado</text><rect x="136" y="254" width="18" height="16" rx="3" fill="#facc15"/><text x="160" y="267" font-size="15" text-anchor="start" fill="#a9b7c6">gravado por pessoas</text></svg>
```

## Quanto silêncio é suficiente para soltar a corda
A Rede Aroeira escolheu trinta dias de espelho. De onde sai um número desses? Duas contas ajudam.

**A do silêncio.** Se defeitos sérios aparecem a uma taxa constante $\theta$ por dia, a chance de passar $T$ dias sem ver nenhum é $e^{-\theta T}$. Com $T$ dias de silêncio, a maior taxa compatível, com 95% de confiança, é aquela em que $e^{-\theta T} = 0{,}05$, ou seja, $\theta = 3{,}0/T$. Trinta dias quietos ainda são compatíveis com um defeito sério a cada **dez dias**. O número assusta e é honesto: silêncio curto prova pouco. É mais uma razão para procurar defeitos, comparando totais, em vez de esperar que eles se apresentem.

**A do calendário.** A conta anterior supõe que todo dia é igual. Muitos defeitos moram em dias marcados: o fechamento do mês, o primeiro feriado, a virada do ano, o dia em que a clínica renova o convênio. Nenhuma quantidade de terças-feiras revela um defeito de fim de mês. A janela da volta precisa conter **pelo menos uma ocorrência** de cada evento que importa, ou a equipe precisa simulá-lo.

Junte as duas em uma lista curta, com três colunas: o evento, a próxima data em que acontece e se ele será vivido ou simulado antes de soltar a corda. Se a virada do ano está a oito meses, ninguém vai manter o espelho até lá. Simule, e escreva que foi simulado. A pesquisa brasileira ajuda pouco nesta conta, e uma dissertação da Universidade Católica de Brasília explica parte do motivo. João Batista de Freitas estudou a estabilização de um sistema de gestão na Caixa Econômica Federal **depois** da implantação, e o resumo observa que os estudos quase sempre olham para a fase de implantar, muito mais do que para o que vem a seguir [@freitas2019]. O período em que a corda é solta é justamente o menos estudado.

O valor em dinheiro de cada dia a mais, e a duração que menos custa, estão em [aula:reversivel] e [aula:dualrun].

## Voltar ou seguir em frente
Depois do ponto sem retorno do relógio, sobra o outro caminho: consertar no novo. A escolha aparece também antes dele, porque nem todo defeito merece uma volta. Quatro perguntas, na ordem:

1. **O dado está sendo estragado agora?** Se sim, pare as gravações primeiro. Decidir vem depois.
2. **Alguém entende o defeito e o conserto?** Se a causa é desconhecida, consertar em frente é adivinhar.
3. **Qual dos dois caminhos foi ensaiado?** Prefira o ensaiado, ainda que pareça mais longo.
4. **Quem é ferido durante cada um?** Vinte minutos de porta fechada podem ser melhores que quatro horas de tela errada.

A documentação da Microsoft para migrações para a nuvem pede que falhas críticas depois do corte acionem os procedimentos de recuperação **aprovados**, e que o ambiente de origem continue disponível durante o período de volta combinado [@azurecaf]. A palavra importante é *aprovados*. O que se decide às 4h é qual dos planos usar, e não qual plano inventar.

Um prazo ajuda contra a esperança. Combine antes: "se em 30 minutos não houver causa conhecida e conserto testado, voltamos". O prazo é da equipe, e o relógio é de alguém que **não** está consertando. Quem está com as mãos no problema sempre acha que faltam cinco minutos.

# quebre
## O sistema que voltou, e voltou, e por isso chegou: controle de tráfego aéreo dos Estados Unidos
O erro da primeira passada foi prometer uma volta que não existia. O caso a seguir mostra uma volta que existia, foi usada mais de uma vez e custou caro.

A agência de aviação dos Estados Unidos, a FAA, precisava trocar o sistema que mostra aos controladores as aeronaves em grande altitude. O antigo, chamado HOST, tinha hardware de quatro décadas [@oig2012, p. 3]. O novo, ERAM, devia estar em uso nos centros de todo o país até dezembro de 2010.

O corte de cada centro era uma escada. O novo entrava por 4 a 8 horas, de madrugada, em dias de semana. Depois, por 48 horas em fins de semana. Depois, por períodos maiores. O último degrau tinha um nome, **operação contínua**, e uma definição que serve de modelo: sem intenção de voltar ao sistema antigo [@oig2012, p. 8]. É um ponto sem retorno declarado, por centro, com critério.

A volta foi usada. Entre outubro e dezembro de 2010, os dois centros pioneiros tiveram falhas críticas, e Seattle voltou ao antigo enquanto esperava uma correção de emergência. Em 21 de novembro de 2011, Salt Lake City sofreu outra falha e recorreu ao sistema antigo por várias horas [@oig2012, p. 7]. Ninguém precisou inventar um caminho com aviões no ar.

A mesma tabela mostra o outro lado. Uma equipe independente concluiu que o sistema não estava pronto para o país e listou 17 perigos a resolver. A agência declarou, apesar do aviso, que estava pronto para avançar, e em seguida precisou adiar de novo [@oig2012, p. 7]. O relatório descreve gerentes que não levavam más notícias à direção, e pessoas nos centros pressionadas a manter o cronograma [@oig2012, p. 13].

| O que a volta comprou | O que ela custou |
|---|---|
| Falhas críticas sem ficar sem sistema | O antigo por pelo menos mais quatro anos: de 2010 para 2014 ou depois |
| Descobrir defeitos com tráfego real, à noite | Cerca de 1,4 milhão de dólares por mês para manter o antigo |
| Parar a expansão quando os pioneiros falharam | Falta de técnicos e de instrutores que ainda conhecessem o antigo |

Os números da segunda coluna estão na página 10 do relatório [@oig2012, p. 10]. A última linha é o terceiro ponto sem retorno chegando sozinho: as pessoas que sabiam operar a volta estavam se aposentando.

::: limite O que este caso permite dizer
O documento é de uma inspetoria, que critica o programa, e traz em anexo a resposta da agência, que discorda de parte do tom e aponta avanços. O relatório é de 2012 e não conta o fim da história. A frase "a volta evitou um desastre" é interpretação da aula. O relatório registra as falhas e as voltas; não diz o que teria acontecido sem elas.
:::

## Rio Verde: o critério era 93%, e o corte foi feito com 85%
O Brasil fez um corte que alcançou a sala de quase todo mundo: desligar a TV analógica. Desligado o sinal, a faixa vai para outro uso. Em 2014, uma portaria escreveu o critério de ir ou não ir. O desligamento de um município só poderia acontecer quando pelo menos **93%** dos domicílios que recebem TV aberta estivessem aptos a receber o sinal digital, medidos por entidade especializada [@portaria481, art. 1º e 2º].

É um critério exemplar. Tem um número, uma população definida e alguém de fora medindo. A cidade goiana de Rio Verde foi o piloto, com data em 30 de novembro de 2015. Os números abaixo são da imprensa do setor, que acompanhou as reuniões.

| Quando | Aptos | O que aconteceu |
|---|---|---|
| Fim de novembro de 2015 | 62% | Três dias antes da data, o critério não foi atingido [@teletime2015] |
| Na mesma reunião | 69% | Passou-se a contar como apto quem tinha TV de tela plana [@teletime2015] |
| Janeiro de 2016 | | Nova portaria mantém os 93% e deixa o grupo gestor recomendar outra coisa [@teletime2016] |
| 29 de fevereiro | 85% | O grupo recomenda desligar, por unanimidade [@teletime2016a] |
| 1º de março | | Sinal desligado; homologação publicada em 1º de abril [@portaria1329] |
| Início de abril | 94% | Um mês depois, acima da meta [@teletime2016b] |

A leitura apressada é que o critério foi atropelado. A leitura oposta é apressada também: deu certo, logo o critério era exagerado. As duas pulam o que interessa.

**A régua mudou no mesmo dia em que reprovou.** Contar a TV de tela plana pode ser uma correção justa, porque muitas já recebiam o sinal digital. O defeito é o momento. Uma medida corrigida depois do resultado perde a força de medida, mesmo quando a correção está certa. O mesmo problema, em um hospital australiano, aparece em [aula:dod].

**A exceção tinha regra.** O grupo não ignorou o critério às escondidas. Uma norma lhe deu poder para recomendar outra coisa, a decisão foi unânime entre partes com interesses opostos, e o motivo foi dito: a adesão tinha parado de crescer [@teletime2016a]. É muito diferente de "vermelho, mas pode ir". Se o seu critério puder ser dispensado, escreva **antes** quem dispensa, com que maioria e com que justificativa pública.

**A própria demora atrapalhou.** Perguntados depois por que tinham esperado, 19% dos moradores apontaram a incerteza sobre se o desligamento aconteceria mesmo, quase tantos quanto os 21% que falaram em falta de dinheiro [@teletime2016b]. Uma data que já mudou convence menos. Aqui, a certeza do corte fazia parte do que o tornava possível: 93% talvez não chegasse nunca sem a data.

**Quem ficou nos 15%.** A média esconde gente. A Portaria de 2014 mandava distribuir conversores às famílias do Bolsa Família [@portaria481, art. 2º], e a distribuição continuou depois do corte. Entre os moradores que avaliaram mal a mudança, 30% citaram a perda do sinal [@teletime2016b]. Para eles, não houve transição, houve apagão. O critério de 93% já aceitava 7% de casas no escuro. Vale perguntar, no seu corte, **quem está na parte que o critério deixa de fora**, e se são sempre as mesmas pessoas.

```svg alt="Barras com a porcentagem de casas aptas: 62 e 69 em novembro, 85 em fevereiro, 94 em abril. Uma linha tracejada em 93. O desligamento fica entre 85 e 94" legenda="A linha tracejada é o critério de 2014. As duas primeiras barras são do mesmo mês, com réguas diferentes. O corte aconteceu entre a terceira e a quarta. Dados do TELETIME."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M30 216H390" stroke="#64748b" stroke-width="2"/><rect x="40" y="110.60000000000001" width="56" height="105.39999999999999" rx="3" fill="#1b3350" stroke="#6aaeff" stroke-width="2"/><text x="68" y="134.60000000000002" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">62%</text><text x="68" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">nov.</text><rect x="130" y="98.7" width="56" height="117.3" rx="3" fill="#1b3350" stroke="#6aaeff" stroke-width="2"/><text x="158" y="122.7" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">69%</text><text x="158" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">nov.</text><rect x="220" y="71.5" width="56" height="144.5" rx="3" fill="#1b3350" stroke="#6aaeff" stroke-width="2"/><text x="248" y="95.5" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">85%</text><text x="248" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">29/2</text><rect x="310" y="56.20000000000002" width="56" height="159.79999999999998" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="338" y="80.20000000000002" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">94%</text><text x="338" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">abril</text><path d="M30 57.9H390" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="8 6"/><text x="34" y="49.900000000000006" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">critério: 93%</text><path d="M293 74V216" stroke="#facc15" stroke-width="3"/><text x="293" y="40" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">sinal desligado, 1º/3</text><text x="68" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">régua 1</text><text x="158" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">régua 2</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M30 216H390"/></circle></svg>
```

## O "não vou" que saiu caro e foi dito mesmo assim
Adiar costuma ser contado como fracasso. O Banco da Inglaterra adiou quatro vezes a troca do sistema de liquidação e o auditor do país examinou o que cada adiamento comprou. O último é o que mais ensina. Em outubro de 2024, com o sistema principal avançado, os testes mostraram que a **solução de recuperação** não dava conta de todos os cenários e que o monitoramento respondia mal. O lançamento foi de outubro de 2024 para abril de 2025, e o orçamento aprovado subiu de 434,4 para 440,4 milhões de libras [@nao2025, p. 30].

Releia: o que segurou o lançamento foi a volta, e não a ida. A folha de critérios valia para o caminho de emergência tanto quanto para o caminho normal. Entre os critérios estava também a confirmação de que havia plano para desligar o antigo, e os contratos do antigo foram mantidos depois do lançamento, para o caso de serem necessários [@nao2025, p. 43]. O sistema novo entrou em abril de 2025. O programa inteiro, visto como alternativa à troca de uma vez, está em [aula:bigbang].

O adiamento teve quem perdesse. Usuários disseram ao auditor que o aviso da última mudança de data devia ter vindo antes, e que a comunicação olhava mais para os bancos grandes [@nao2025, p. 42].

## O corte dos outros atropela o seu
Um dos quatro adiamentos não nasceu em Londres. Em 20 de outubro de 2022, um mês antes da data, o Banco Central Europeu adiou o próprio sistema de grandes pagamentos, de 21 de novembro de 2022 para 20 de março de 2023. A maioria dos usuários estaria pronta; outros não teriam terminado os testes, em parte porque o ambiente de testes ficou indisponível e o programa teve defeitos no início [@bce2022]. A nova data europeia bateu na que os britânicos tinham escolhido para mudar o formato das mensagens, e eles adiaram também, porque os mesmos bancos teriam mudanças demais ao mesmo tempo [@nao2025, p. 30].

Duas lições práticas. O seu calendário depende de cortes que não são seus: pergunte aos parceiros, por escrito, que mudanças eles têm nas oito semanas em volta da sua data. E um "não vou" responsável custa a terceiros. Diga-o o mais cedo possível, com o motivo, porque alguém do outro lado vai refazer um plano por causa dele.

O Pix usou o recurso oposto, começar pequeno em data pública. O Banco Central fixou por norma uma fase de operação **restrita**, a partir de 3 de novembro de 2020, com regras próprias de horário, de funções e de oferta, e a operação plena em 16 de novembro. O diretório de chaves tinha começado em 5 de outubro [@voto217, item 8]. Três datas, três tamanhos, todas anunciadas em agosto. Era um serviço novo, sem antigo a que voltar, e por isso diminuir o tamanho do começo era a proteção que restava.

## O ponto sem retorno que ninguém anunciou
Stefan Strobl acompanhou a troca do sistema de uma universidade europeia. O início do ano letivo era a única data possível, e um atraso traria risco alto de cancelamento [@strobl2019, p. 74]. O lançamento deu certo. Ele observa que, **politicamente**, aquele dia foi o ponto sem retorno: encerrar o projeto em silêncio deixou de ser opção [@strobl2019, p. 77]. Em seguida, a atenção da direção foi embora, e o desligamento do antigo se arrastou.

Strobl também aponta o que faltou. Um mecanismo para dar um passo atrás em caso de problema grave teria diminuído um dos maiores riscos da troca de uma vez, o de chegar ao ponto sem retorno. E acrescenta o risco dessa proteção: o provisório virar permanente [@strobl2019, p. 78].

O caso acrescenta um item à lista da primeira parte. Além do relógio, dos dados e do mundo, existe o ponto sem retorno da **vergonha**. Depois que a diretora corta a fita, voltar significa desmentir a festa. O espelho pode estar perfeito, e ninguém o usa. Marque a comemoração para depois do fim da janela de volta. É uma providência barata, e muda o que as pessoas conseguem dizer às 3h.

## O roteiro mudou às duas da manhã
Um defeito de projeto comum não aparece em relatório nenhum, porque a equipe se orgulha dele. Às 2h, um passo falha. Alguém muito competente sugere um atalho que não estava no roteiro. Funciona. A partir daí, a volta ensaiada parte de um estado em que o sistema **não está mais**.

A volta foi testada para o caminho escrito. Cada desvio que toca dados ou configuração cria um estado novo, e a volta dele é uma suposição. É o "terceiro estado" que derrubou uma corretora americana em 45 minutos, no caso contado em [aula:reversivel].

Não se trata de proibir a inteligência das pessoas às 2h. Trata-se de cobrar dela uma pergunta: **"depois deste atalho, qual passo da volta deixa de valer?"**. Se ninguém souber, o desvio tem o preço de encerrar a volta, e quem autoriza é quem autorizaria o ponto sem retorno, e não quem teve a ideia. Escreva o desvio no registro com a mesma forma das outras linhas: hora, passo, quem, o que mudou, como se desfaz.

A versão tranquila do mesmo erro acontece dias antes. Com o corte marcado, alguém aproveita para incluir uma melhoria pequena. O ensaio foi feito sem ela. Congele o conteúdo do corte no dia do último ensaio completo. O que entrar depois pede um ensaio novo, por menor que seja.

## Quem fica do lado de fora da porta
O corte tem uma parte que não aparece no roteiro técnico: gente esperando. A receita neozelandesa fechou o atendimento por telefone, o balcão e o portal durante cada parada. Precisou mudar datas de pagamento de benefícios e avisar empresas que não conseguiriam entregar declarações naqueles dias [@ird2026]. Quem recebe benefício vive com data marcada. Um dia de diferença é uma conta atrasada.

Três perguntas para fazer antes de aprovar a janela, todas da aula:

- **Quem não pode esperar até as 6h?** Na Rede Aroeira, uma pessoa que passa mal às 4h e quer saber se a clínica abre. Ela precisa de um número de telefone atendido por gente, com uma lista impressa das consultas de domingo.
- **Quem não vai receber o aviso?** Um aviso no aplicativo alcança quem usa o aplicativo. Cartaz, rádio local e a agente de saúde alcançam os outros.
- **O que a tela diz durante a parada?** "Sistema indisponível" informa a máquina. "Voltamos às 6h de domingo. Sua consulta está guardada. Urgência: ligue para..." informa a pessoa.

E um combinado para depois: se o corte prejudicar alguém, a rede conserta sem exigir que a pessoa prove. O comprovante dela vale mais que a tela. Como falar com o público quando dá errado é assunto de [aula:incpolitico].

## Quando preparar a volta é a escolha errada
Três situações pedem outra coisa.

- **A volta custa mais que o defeito.** Trocar o sistema de reserva de salas não merece trinta dias de espelho. Exporte uma lista e siga.
- **Voltar é proibido ou perigoso.** Se o antigo tem uma falha de segurança explorada, a volta devolve o perigo. O plano é parar com segurança e consertar em frente.
- **A volta vira desculpa.** "Podemos voltar" às vezes autoriza cortar cedo demais. O ERAM teve volta, e a equipe independente avisou que não estava pronto. A rede embaixo do trapézio não ensina ninguém a voar.

## A decisão das três da manhã é tomada por gente acordada desde as sete
O roteiro costuma escalar as melhores pessoas para a noite inteira. Ann Williamson e Anne-Marie Feyer mediram o que isso faz. Trinta e nove pessoas, a maioria do setor de transporte, fizeram testes de rapidez e precisão durante 28 horas sem dormir e, em outra ocasião, depois de doses medidas de álcool. Entre 17 e 19 horas acordadas, o desempenho em alguns testes foi igual ou pior que o de quem tinha **0,05%** de álcool no sangue. Em alguns deles, a resposta ficou até 50% mais lenta [@williamson2000].

Faça a conta da Rede Aroeira. Quem acordou às 7h de sábado chega à 1h30 de domingo, a hora do portão 2, com 18 horas e meia de pé. A decisão mais importante da noite cai na faixa medida. O estudo testou reação e atenção em laboratório, e não julgamento em equipe, e levar o resultado para uma sala de corte é inferência da aula. Ainda assim, ninguém marcaria o portão 2 para depois do segundo copo.

O que muda no plano:

- **Quem decide chega descansado.** A condutora do portão 2 pode dormir à tarde e entrar às 23h, com outra pessoa conduzindo o começo.
- **O que dá para decidir antes se decide antes.** Critério escrito na terça-feira é um presente para o cérebro de domingo.
- **Dois pares de olhos em comando que apaga.** Uma pessoa lê em voz alta, outra confirma.
- **Ninguém volta dirigindo.** Pague o transporte. É a parte mais barata do corte.

E há um custo que não entra na planilha. Cortes acontecem à noite, em feriados, com pessoas que têm filhos pequenos, outro emprego ou uma vida. Se os cortes caem sempre sobre as mesmas pessoas, a qualidade da decisão das 3h piora, e a equipe encolhe. Ponha no roteiro a troca de turno, o descanso do dia seguinte e o nome de quem **não** vai estar.

## 2h40: trocar as mãos no meio do corte
A seção anterior manda chegar descansado. Esta conta o que fazer quando já é tarde para isso. A empresa Travessias do Canal, as pessoas e os números são fictícios.

**23h30.** Começa a troca do sistema de bilhetes de três terminais de balsa. A primeira balsa sai às 5h30, cheia de gente que limpa e abre os prédios do outro lado. São 52 passos e seis horas de janela. Pela conta do início desta aula, com 10 minutos para decidir, 50 de volta fixa e um quarto de minuto de volta por minuto de avanço, o último instante para voltar é **3h30**.

**2h35.** Quarenta passos feitos. Durval, que está com as mãos no teclado, lê o passo 41 em voz alta e digita o 42. Geni, do registro, percebe e avisa. Nada se estragou. Odila, que conduz, pergunta a que horas ele acordou. Às cinco da manhã de ontem. Ninguém tinha tirado Durval do expediente normal, e ele está de pé há mais de 21 horas e meia.

"Eu termino. Escrevi esse roteiro. Trocar agora é que é perigoso", diz ele.

**2h37.** Odila tem quatro caminhos. Faz a conta de cada um na folha, supondo recomeçar às 2h40.

| Caminho | Quando acaba | O que pesa contra |
|---|---|---|
| Durval segue sozinho | 3h20, com 10 minutos de sobra | O próximo passo trocado pode ser um que apaga |
| Geni assume, com 25 minutos de passagem | 3h55; o limite, com a pausa, vai para 3h35 | Passa do ponto em que ainda dá para voltar |
| Geni digita, Durval lê e confirma | 3h28, com 2 minutos de sobra | Qualquer tropeço estoura o limite |
| Voltar já | Antigo no ar às 4h28 | Perde a noite; a próxima janela é daqui a quatro semanas |

Durval tem razão em um ponto que irrita: a troca completa é a única que ultrapassa o limite. E está errado em outro. Quem está cansado há tanto tempo não é bom juiz do próprio cansaço. Isso não é defeito dele, e por isso não deveria depender dele.

Geni também tem medo, e o diz: "ensaiei isso duas vezes. Se eu errar, vão dizer que era para ter deixado o Durval".

**2h40.** Odila escolhe o terceiro caminho, com uma linha escrita antes de recomeçar: às 3h15, se não estivermos no passo 48, voltamos. Ela lê a linha em voz alta e acrescenta: "a troca de mãos é decisão minha, está no registro com o meu nome".

**3h15.** Estão no passo 45. Os cinco passos foram feitos sem erro e levaram sete minutos cada, em vez de quatro. Odila chama a volta. Durval pede mais dez minutos. Ela aponta a linha.

**5h11.** O sistema antigo está no ar. Às 5h30 a balsa sai, e ninguém na fila sabe o que houve. A equipe perdeu quatro semanas. Durval perdeu a noite que tinha preparado durante meses. Seguir teria dado certo? Talvez. Não há como saber, e Odila escreve isso no registro também.

### Dois estudos que parecem discordar
**Passar o trabalho com roteiro ajuda.** Nove hospitais treinaram residentes para passar o plantão com uma sequência fixa, falada e escrita. Os erros médicos caíram de 24,5 para 18,8 a cada 100 internações, sem alongar a conversa [@starmer2014]. É uma comparação de antes e depois.

**Trocar menos vezes também não fez mal.** Em 117 programas de cirurgia dos Estados Unidos, um sorteio dividiu quem seguia limites rígidos de turno e quem podia ficar mais tempo. Morte ou complicação grave ocorreu em 9,1% dos pacientes no grupo flexível e em 9,0% no outro. No grupo flexível, menos residentes contaram ter saído no meio de uma cirurgia: 7,0%, contra 13,2% [@bilimoria2016].

Juntos, eles desmontam as duas certezas daquela madrugada. "Trocar é perigoso" ignora que a passagem se treina. "Cansado, troca sempre" ignora que sair no meio tem custo. O segundo estudo não absolve Durval: compara regras de escala com supervisão, e não alguém com quase 22 horas de pé digitando comandos. Lemos os dois resumos, e a ponte para um corte é nossa. O que ela sugere é modesto: **a hora da troca de mãos se escolhe no plano, em um passo parado, e ensaia-se como os outros passos.**

::: exercicio Escreva a passagem
O próximo corte tem 52 passos, começa às 23h30 e troca de mãos à 1h30, no passo 26. Escreva a passagem de Durval para Geni, em até seis linhas, para ser lida em voz alta. Depois, diga em uma frase o que Odila faz se Geni não se sentir pronta.
:::
::: solucao
Uma versão: "Feitos do 1 ao 25, conferidos por mim e pelo registro. O passo 26 não começou. Saiu do roteiro: o 19 foi repetido, e a volta dele continua igual. Fique de olho no 31, que apaga a tabela de tarifas; pare antes e peça a segunda leitura. Se precisar voltar daqui, comece pela página 4. Agora me diga você o que vai fazer primeiro." Se Geni não estiver pronta, Odila adia a troca até o próximo passo parado e conta esses minutos contra o limite; não discute a coragem dela.

**Correção, de 0 a 5.** Diz onde parou e quem conferiu (1). Conta o que saiu do roteiro e o efeito na volta (1). Aponta o passo perigoso que vem (1). Faz a outra pessoa repetir com as palavras dela (1). Trata o "não estou pronta" como informação, com efeito no relógio (1). "Está tudo certo, é só seguir" vale zero.
:::

**Um degrau acima.** Quem é principal procura no roteiro a linha "troca de mãos" e, se não a encontra, devolve o plano. A diretora da operação aprovou janela, orçamento e espelho. Não perguntou quem cobriria o expediente de Durval na véspera. O gerente dele tinha pedido um substituto, e o pedido voltou com "aguentem só esta semana". O corte começou a falhar ali, às cinco da manhã, com a assinatura dela.

# agora
## A folha do corte, preenchida
Uma página, escrita na semana anterior e lida em voz alta no início. O exemplo é da Rede Aroeira, com números inventados.

| Campo | Preenchimento |
|---|---|
| O que muda de mão | Agendamento das 40 clínicas |
| Janela | Sábado, 20h, a domingo, 6h |
| Quem conduz, e quem substitui | Iara; Caio |
| Quem autoriza passar do portão 2 | Iara, ouvida Rosa, da direção das clínicas |
| Barreiras | 40 totais iguais; espelho de volta lendo uma consulta nova; volta ensaiada em até 45 min |
| Medidas com faixa | 30 consultas de teste, no máximo 1 com defeito leve |
| Juízo | Lúcia, da recepção: "eu abriria com isto" |
| Último minuto do relógio | 1h47 |
| O que se aceita perder na volta | Nenhuma consulta; o campo "acompanhante", que o antigo não tem, vai para uma lista impressa |
| Prazo para achar a causa | 30 minutos, contados por Davi, que não conserta nada |
| Se ninguém decidir até 1h47 | Volta |
| Fim do espelho | 30 dias depois da última clínica, com um fechamento de mês dentro |
| Quem autoriza soltar a corda | Rosa, por escrito |
| Quem descansa na segunda | Iara, Bia e Caio |

Três linhas costumam faltar. **"Se ninguém decidir"** transforma o cansaço em um resultado conhecido. **"O que se aceita perder"** obriga a olhar o campo que não tem par. **"Quem descansa"** é a linha que diz se a organização acredita no que escreveu.

## Portão 2, à 1h30
O diálogo é fictício. Repare em quem fala primeiro e no que cada pessoa afirma.

**Iara:** É 1h30. Até a 1h47 podemos voltar e abrir às 6h com o antigo. Vou chamar um por um. Digam se vão e o que viram. Lúcia?

**Lúcia, recepção:** Vou com ressalva. Fiz as trinta. Em duas, o nome comprido cortou na etiqueta. Dá para atender. Eu quero saber quem vai atender o telefone se uma mãe não achar o filho na lista.

**Iara:** Duas é mais que a nossa faixa, que era uma. Bia?

**Bia, dados:** Não vou. Os totais batem em 39 clínicas. A de Ribeirinha tem 412 no antigo e 409 no novo. Não sei quais são as três.

**Caio, sistemas:** São três em nove mil. A gente acha amanhã.

**Iara:** Total igual é barreira. Bia, o que faria você mudar?

**Bia:** Os três nomes. Se forem consultas canceladas, eu vou.

**Iara:** Você tem doze minutos. Davi, avise à 1h42. Se não houver nome, voltamos.

À 1h40, Bia encontra as três: consultas marcadas às 19h59, no minuto do fechamento, que ficaram na fila. São pessoas de verdade, com horário na segunda-feira. O escoamento tinha sido declarado pronto cedo demais.

**Iara:** Copie as três e refaça o total das 40. Se fechar até a 1h46, seguimos. Lúcia, a etiqueta fica como ressalva, com o seu nome e o da Rosa. O telefone é meu.

O número pequeno era o importante. "Três em nove mil" era verdade, e eram três pessoas. A regra escrita na semana anterior deu à Bia o direito de não ceder, e deu à Iara uma pergunta melhor do que "você tem certeza?".

## O aviso para quem usa, escrito antes
Três textos ficam prontos na semana anterior, porque às 3h ninguém escreve bem. São da Rede Aroeira, fictícia.

**Antes (cartaz, aplicativo e rádio, na segunda-feira).** "De sábado, dia 14, às 20h, até domingo, às 6h, não será possível marcar consulta. As consultas marcadas continuam valendo. Leve o seu comprovante na semana que vem. Urgência: ligue 0800, atendimento por pessoas a noite toda."

**Se voltarmos (domingo, 6h).** "A mudança do nosso sistema foi adiada. As consultas marcadas continuam valendo, e nada muda para você. Avisaremos a nova data com uma semana de antecedência."

**Se der certo, com defeito (domingo, 6h).** "Já é possível marcar consultas. Nomes compridos podem sair cortados na etiqueta até quarta-feira. O atendimento não muda."

O segundo é o mais importante e o menos escrito. Ter o texto da volta pronto **torna a volta mais fácil de escolher**: uma vergonha a menos entre a sala e a decisão certa.

## Exercícios
::: exercicio 1. O último minuto
A janela é de 6 horas. Perceber e decidir levam 30 minutos. A volta tem 45 minutos fixos e cresce 1 minuto por minuto de avanço. (a) Qual é o último instante? (b) A equipe corta a parte que cresce pela metade. Quanto ganha? (c) E se, em vez disso, cortar a decisão para 10 minutos?
:::

::: solucao
(a) $(360 - 30 - 45)/(1+1) = 142{,}5$ min. (b) Com $\rho = 0{,}5$: $285/1{,}5 = 190$ min; ganha 47,5. (c) $(360-10-45)/2 = 152{,}5$ min; ganha 10. Diminuir o que cresce rende mais, e custa trabalho técnico semanas antes. Cortar a decisão custa uma conversa.
:::

::: exercicio 2. Quatro frases para reescrever
Troque cada uma por uma frase que possa ser conferida: (a) "Temos plano de volta." (b) "Os testes foram bem." (c) "O sistema ficará indisponível por algumas horas." (d) "Todos aprovaram."
:::

::: solucao
Exemplos: (a) "Até a 1h47, voltamos em no máximo 4 horas e 13 minutos; ensaiado em 12 de março, a partir do passo 7." (b) "Das 30 consultas de teste, 28 saíram certas; as duas com defeito cortam o nome na etiqueta." (c) "De sábado, 20h, a domingo, 6h, não dá para marcar consulta. As marcadas estão guardadas." (d) "Lúcia, Bia e Caio disseram 'vou'; Bia retirou um 'não' à 1h44, depois de achar as três consultas."

O tempo em (a) vem da conta: à 1h47 já passaram 347 minutos, e restam 253, ou 4 h 13 min, para decidir e voltar.
:::

::: exercicio 3. Quantos ensaios?
(a) Você fez quatro ensaios. Qual é a chance de o corte real passar do pior tempo, na hipótese do teorema? (b) A direção quer essa chance em 5%. Quantos ensaios seriam? (c) O que você propõe no lugar?
:::

::: solucao
(a) $1/5$, ou 20%. (b) $1/(n+1) \le 0{,}05$ pede $n \ge 19$. (c) Folga sobre o pior tempo, um corte menor ou uma volta mais rápida. Uma resposta melhor ainda questiona a hipótese: o dia real não é um dia como os ensaios, e a chance verdadeira deve ser maior.
:::

::: exercicio 4. A régua que mudou
No seu corte, a barreira é "95% das filiais treinadas". Na véspera, são 88%. A área de treinamento propõe contar quem assistiu ao vídeo, o que leva o número a 96%. (a) O que há de legítimo na proposta? (b) O que você faz?
:::

::: solucao
(a) O vídeo pode ser um treino suficiente, e a medida original pode ter sido mal escrita. (b) Trate como duas decisões. Primeiro, o resultado pela régua combinada: 88%, barreira não cumprida. Depois, a dispensa: quem pode concedê-la, com que justificativa e com que proteção para os 12%, como uma pessoa experiente em cada filial na primeira semana. A nova régua vale a partir do próximo corte. Trocar o número em silêncio ensina a equipe que toda barreira é negociável na véspera.
:::

::: exercicio 5. Prova: a volta ensaiada compra risco
Na conta "ir compensa se $p(qV + (1-q)L) < A$", suponha $L > V > 0$. (a) Mostre que o maior $p$ aceitável cresce com $q$. (b) Mostre que, quando $L$ é muito maior que $V$ e $A$, dividir por dois a chance de a volta falhar quase dobra o risco aceitável. (c) O que essa conclusão não autoriza?
:::

::: solucao
(a) O limite é $p^{*} = A/(qV + (1-q)L) = A/(L - q(L-V))$. Como $L - V > 0$, o denominador diminui quando $q$ aumenta, e $p^{*}$ cresce. (b) Escreva $f = 1-q$. O denominador é $V + f(L-V)$. Se $fL$ é muito maior que $V$, ele vale cerca de $fL$, e $p^{*} \approx A/(fL)$. Trocar $f$ por $f/2$ dobra $p^{*}$, aproximadamente. A aproximação falha quando $f$ é tão pequeno que $V$ domina. (c) Não autoriza pôr em $L$ um preço para dano a pessoas, nem tratar $q$ como conhecido depois de dois ensaios.
:::

## Um caso de qualificação: a noite da Cooperativa Serra Azul
A Cooperativa Serra Azul, fictícia, paga 6.200 produtores de leite todo dia 10. Vai trocar o sistema de pagamentos na madrugada de 3 para 4 de abril, das 22h às 5h. Você conduz. À 0h40, tem estes fatos.

1. A carga terminou com 50 minutos de atraso. O roteiro dizia que o último instante para voltar é 1h15.
2. Os totais batem em reais. Batem também em número de produtores. Em 11 cadastros, a conta bancária é diferente nos dois sistemas.
3. A volta foi ensaiada uma vez, em 40 minutos, com um décimo do volume.
4. A gerente financeira, que tem poder de decisão, está em um voo até as 3h. O substituto diz: "por mim, segue".
5. A responsável pelo sistema antigo se aposenta dia 15. Não há outra pessoa que o opere.
6. A próxima janela possível é a de 1º para 2 de maio.

Você vai, volta ou faz outra coisa? Escreva a decisão, a hora, o motivo e o que diz a cada pessoa.

::: solucao
**O que os fatos dizem, um a um.** Os 50 minutos de atraso já mudaram a conta: se o limite de 1h15 foi calculado com o ritmo do plano, ele precisa ser refeito agora, e deve ser mais cedo. O total em reais não enxerga 11 contas trocadas, porque o dinheiro sai igual e chega ao lugar errado. Um ensaio com um décimo do volume mede a parte fixa da volta, e pouco da que cresce; 40 minutos é um piso. "Por mim, segue" não é uma resposta: ele não disse o que viu.

**O relógio do mundo.** O fato 5 é o mais grave e o menos urgente às 0h40. Voltar hoje sem resolver a aposentadoria empurra o corte para maio **sem ninguém que opere o antigo**. A volta de hoje pode ser a última. Quem não menciona isso perde a parte principal do caso.

**Resposta defensável A: voltar.** À 0h50, com registro. As 11 contas são barreira: pagar a pessoa errada é o dano que o sistema existe para evitar. Amanhã, contratar a responsável por mais três meses, ou pôr outra pessoa ao lado dela até o dia 15. Ensaiar a volta com volume inteiro antes de maio.

**Resposta defensável B: seguir com uma cerca.** O pagamento é no dia 10, e há seis dias entre o corte e o dano. Abrir o sistema novo para cadastro, **bloquear pagamentos** até que as 11 contas sejam conferidas por telefone, uma a uma, e manter o antigo pronto para pagar no dia 10. O ponto sem retorno dos dados passa a ser o primeiro pagamento, e não esta madrugada. A resposta exige dizer quem liga, até quando, e o que acontece se três não atenderem.

**Resposta fraca.** Seguir porque "são só 11 em 6.200". Ou voltar "por segurança", sem notar que a pessoa que sabe voltar vai embora.

**O que dizer.** Ao substituto: "Preciso que você diga se aceita, em seu nome, bloquear os pagamentos até sexta". À gerente, por mensagem para ler ao pousar: decisão, hora, motivo, o que falta. Aos produtores, nada nesta noite; aos 11, um telefonema de gente, sem pedir senha nem código.

**Critérios de correção (10 pontos).** Refaz o limite com o atraso: 2. Vê que o total esconde as contas trocadas: 2. Desconfia do ensaio pequeno: 1. Trata a aposentadoria como ponto sem retorno: 2. Separa o corte do primeiro pagamento, ou explica por que não: 2. Escreve a decisão com hora e nome: 1. Perde 2 pontos quem decidir pela gerente sem registrar que ela não foi ouvida.
:::

## Uma hora para começar, na segunda-feira
1. Pegue o plano do próximo corte e procure a frase sobre a volta. Pergunte: até que horas?
2. Faça a conta do último minuto com os tempos que você tem, mesmo ruins.
3. Pergunte à equipe quem decide se a pessoa que decide não atender.
4. Leia a lista de critérios e marque os que ninguém consegue ligar a um dano. Tire-os da lista de barreiras.
5. Marque o ensaio da volta a partir do ponto mais avançado. Se não couber no calendário, você acabou de achar o que dizer à direção.

## Uma pesquisa pequena e viável
**Pergunta.** Critérios de corte mudam na última semana, e em que direção?

**Método.** Reúna as folhas de critérios de 20 cortes de uma ou mais organizações, com o histórico de versões. Duas pessoas classificam, em separado, cada mudança feita nos sete dias anteriores: mais exigente, menos exigente ou neutra. Anote também se o resultado medido já era conhecido quando o critério mudou.

**Medida.** A proporção de mudanças menos exigentes entre as feitas **depois** de conhecido o resultado, comparada com as feitas antes.

**Ameaças.** Quem guarda o histórico de versões provavelmente é mais cuidadoso, e a amostra fica otimista. Muitas mudanças acontecem na conversa, e não no documento: entreviste duas pessoas por corte. Vinte casos permitem descrever, e não concluir sobre o país.

**O que daria para concluir.** Se as mudanças para menos se concentram depois do resultado, congelar os critérios uma semana antes, com regra de dispensa, tem fundamento. Se não, Rio Verde é um caso, e não um padrão.

# lembrar
## O que está firme e o que é aposta
**Provado, dentro das hipóteses.** Há um último instante para decidir voltar, e ele chega antes do fim da janela. Depois de $n$ ensaios, a chance de passar do pior é $1/(n+1)$, se o dia real for como os ensaios. Aumentar a chance de a volta funcionar aumenta o risco que vale a pena aceitar.

**Medido, em outro campo.** Pilotos desistem do pouso em cerca de 3% das vezes em que deviam. Um quase acidente é avaliado como sucesso. Em 17 hospitais, a média dos desfechos não piorou depois de um corte de um dia. Levar qualquer um dos três para sistemas é analogia, e não medida.

**Documentado em casos.** A volta usada em produção no controle de tráfego aéreo. O adiamento por causa do caminho de emergência em Londres. O critério dispensado com regra em Rio Verde.

**Opinião da aula.** Poucas barreiras, voz primeiro para quem tem menos poder, festa só depois do fim da volta.

## Três discussões abertas
**Preparar a volta deixa as equipes mais ousadas do que deviam?** A conta diz que a volta autoriza mais risco. O estudo dos quase acidentes sugere que sentir menos risco leva a escolhas piores. As duas coisas podem ser verdade ao mesmo tempo. *Como investigar:* compare, em uma mesma organização, a taxa de defeitos em cortes com e sem volta ensaiada, separando por tamanho. *Ameaça:* os cortes com volta ensaiada costumam ser os mais difíceis, e a comparação simples culpa a volta.

**A volta deve ser automática?** Programas já desfazem publicações sozinhos quando um indicador piora; os exemplos estão em [aula:reversivel]. No corte de um sistema com dados, a volta automática pode começar no meio de um escoamento. *Como investigar:* em ambiente de teste, injete defeitos em instantes sorteados do roteiro e compare volta automática e humana em tempo e em registros perdidos. *Ameaça:* defeitos injetados são mais claros que os reais.

**Dá para dispensar o corte?** Bancos distribuídos movem pedaços sem parar o serviço. O Zephyr, já citado na primeira passada, fez isso com poucas operações falhas [@elmore2011]. Nesses trabalhos, origem e destino falam a mesma língua. Em Londrina, Rafael Herrera construiu uma peça intermediária para levar um sistema legado a uma infraestrutura nova, e o resumo da dissertação relata que a operação não foi interrompida [@herrera2024]. Ali mudou o lugar em que o sistema roda, e não o sistema. Entre um sistema de trinta anos e um novo, sempre sobra um instante em que alguém diz "agora". O que a pesquisa pode encolher é a duração desse instante. Quem responde por ele continua sendo uma pessoa.

## O que faria esta aula mudar de conselho
- Um estudo com muitos cortes que mostrasse que a volta quase nunca é usada, mesmo quando devia. Nesse caso, o dinheiro do espelho renderia mais em detectar cedo.
- Evidência de que critérios escritos antes são dispensados na maioria das vezes, por pressão. O esforço iria para quem tem poder de dizer não, e menos para a folha.
- Um dado que mostrasse defeitos de fim de mês e de fim de ano como a maior parte do dano. A janela de volta passaria a ser contada em ciclos, e não em dias.

## Se você guardar quatro frases
1. A volta acaba três vezes: no relógio, nos dados e nas pessoas. Ponha data nas três.
2. Calcule o último minuto antes de começar, e escreva o que acontece se ninguém decidir.
3. Um critério só protege se você aceita obedecer a ele quando dói.
4. Pergunte "você vai, e o que viu?" a cada pessoa, a começar por quem tem menos poder.
