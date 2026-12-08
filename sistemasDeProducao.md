# Sistema de produção — Pac-Man reativo (versão 1)

## Âmbito

Este primeiro modelo visa ser um modelo basico que apenas foge dos fantasmas na direção oposta aos mesmos. As direções são relativas ao rumo do Pac-Man. Para este teste, quando é necessário desempatar ou escolher uma saída alternativa, a prioridade é frente, esquerda, direita e trás.

## 1. Perceções

| ID | Perceção | Descrição |
|---|---|---|
| P1 | `ghost_front` | Fantasma normal visível até 4 casas à frente, sem parede entre ele e Pac-Man. |
| P2 | `ghost_right` | Fantasma normal visível até 4 casas à direita de Pac-Man, relativamente ao rumo atual. |
| P3 | `ghost_behind` | Fantasma normal visível até 4 casas atrás, sem parede entre ele e Pac-Man. |
| P4 | `ghost_left` | Fantasma normal visível até 4 casas à esquerda de Pac-Man, relativamente ao rumo atual. |
| P5 | `wall_front` | A casa imediatamente à frente é parede ou está fora do mapa. |
| P6 | `wall_right` | A casa imediatamente à direita é parede ou está fora do mapa. |
| P7 | `wall_behind` | A casa imediatamente atrás é parede ou está fora do mapa. |
| P8 | `wall_left` | A casa imediatamente à esquerda é parede ou está fora do mapa. |
| P9 | `direção_atual` | Orientação atual do Pac-Man, usada para determinar frente, direita, trás e esquerda. |


## 2. Ações

| ID | Ação | Descrição |
|---|---|---|
| A1 | `front` | Continuar na direção atual, se possível. |
| A2 | `right` | Virar à direita relativamente à direção atual, se possível. |
| A3 | `behind` | Inverter a direção atual, se possível. |
| A4 | `left` | Virar à esquerda relativamente à direção atual, se possível. |


## 3. Sistema de produções

| Prioridade | Condição | Ação | Descrição |
|---:|---|---|---|
| 1 | `ghost_front ∧ wall_behind ∧ wall_right` | `left` | Fantasma à frente; trás e direita bloqueados: escapar à esquerda. |
| 2 | `ghost_front ∧ wall_behind ∧ wall_left` | `right` | Fantasma à frente; trás e esquerda bloqueados: escapar à direita. |
| 3 | `ghost_front ∧ wall_behind` | `left` | Fantasma à frente e saída atrás bloqueada: tentar escapar à esquerda. |
| 4 | `ghost_front` | `behind` | Fantasma à frente: fugir para trás. |
| 5 | `ghost_behind ∧ wall_front ∧ wall_right` | `left` | Fantasma atrás; frente e direita bloqueadas: escapar à esquerda. |
| 6 | `ghost_behind ∧ wall_front ∧ wall_left` | `right` | Fantasma atrás; frente e esquerda bloqueadas: escapar à direita. |
| 7 | `ghost_behind ∧ wall_front` | `left` | Fantasma atrás e frente bloqueada: tentar escapar à esquerda. |
| 8 | `ghost_behind` | `front` | Fantasma atrás: fugir para a frente. |
| 9 | `ghost_left ∧ wall_right ∧ wall_behind` | `front` | Fantasma à esquerda; direita e trás bloqueadas: escapar para a frente. |
| 10 | `ghost_left ∧ wall_right ∧ wall_front` | `behind` | Fantasma à esquerda; direita e frente bloqueadas: escapar para trás. |
| 11 | `ghost_left ∧ wall_right` | `front` | Fantasma à esquerda e direita bloqueada: tentar escapar para a frente. |
| 12 | `ghost_left` | `right` | Fantasma à esquerda: fugir para a direita. |
| 13 | `ghost_right ∧ wall_left ∧ wall_behind` | `front` | Fantasma à direita; esquerda e trás bloqueadas: escapar para a frente. |
| 14 | `ghost_right ∧ wall_left ∧ wall_front` | `behind` | Fantasma à direita; esquerda e frente bloqueadas: escapar para trás. |
| 15 | `ghost_right ∧ wall_left` | `front` | Fantasma à direita e esquerda bloqueada: tentar escapar para a frente. |
| 16 | `ghost_right` | `left` | Fantasma à direita: fugir para a esquerda. |
| 17 | `ghost_front ∨ ghost_right ∨ ghost_behind ∨ ghost_left`, sem ação anterior válida | `escape_without_sensed_ghost` | Escolher, pela prioridade frente, esquerda, direita, trás, uma saída legal sem fantasma normal visível; se todas tiverem um fantasma visível, escolher a primeira saída legal nessa prioridade. |
| 18 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ direção_atual válida` | `front` | Sem fantasma visível e com caminho livre: continuar em frente. |
| 19 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ direção_atual bloqueada` | `primeira direção válida em ordem front, left, right, behind` | Se o caminho estiver bloqueado, tentar primeiro uma viragem à esquerda ou à direita; inverter o rumo apenas se não houver alternativa. |


## Resultados obtidos

Avg score: 90.72
Std deviation: 31.83114198391255
Won games: 0 / 100

Este modelo por ser bastante basico, ao só fugir dos fastasmas, o que faz com que o modelo não obtenha os melhores resultados.
Estes valores correspondem à implementação anterior, com direções absolutas, e devem ser medidos novamente para esta versão relativa.

# Modelo 2 — fugir dos fantasmas e procurar pellets

## Âmbito

Este modelo escolhe o caminho com mais pellets nas interseções e continua a fugir dos fantasmas normais. Entre interseções, mantém o rumo atual. Dots e power pellets contam igualmente, cada um como uma unidade. As direções são relativas ao rumo do Pac-Man. Quando é necessário desempatar ou escolher uma saída alternativa, a prioridade é frente, direita, esquerda e trás, para evitar inversões desnecessárias.

## 1. Perceções


| ID | Perceção | Descrição |
|---|---|---|
| P1 | `ghost_front` | Fantasma normal visível até 4 casas à frente, sem parede entre ele e Pac-Man. |
| P2 | `ghost_right` | Fantasma normal visível até 4 casas à direita, relativamente ao rumo atual. |
| P3 | `ghost_behind` | Fantasma normal visível até 4 casas atrás, sem parede entre ele e Pac-Man. |
| P4 | `ghost_left` | Fantasma normal visível até 4 casas à esquerda, relativamente ao rumo atual. |
| P5 | `wall_front` | A casa imediatamente à frente é parede ou está fora do mapa. |
| P6 | `wall_right` | A casa imediatamente à direita é parede ou está fora do mapa. |
| P7 | `wall_behind` | A casa imediatamente atrás é parede ou está fora do mapa. |
| P8 | `wall_left` | A casa imediatamente à esquerda é parede ou está fora do mapa. |
| P9 | `count_pellets_front` | Número de dots e power pellets à frente até à primeira parede ou ao limite do mapa; ambos contam como uma unidade. |
| P10 | `count_pellets_right` | Número de dots e power pellets à direita até à primeira parede ou ao limite do mapa. |
| P11 | `count_pellets_behind` | Número de dots e power pellets atrás até à primeira parede ou ao limite do mapa. |
| P12 | `count_pellets_left` | Número de dots e power pellets à esquerda até à primeira parede ou ao limite do mapa. |
| P13 | `direção_atual` | Orientação atual do Pac-Man, usada para determinar frente, direita, trás e esquerda. |
| P14 | `interseção` | `True` quando existem pelo menos três direções válidas a partir da posição atual. |

## 2. Ações

| ID | Ação | Descrição |
|---|---|---|
| A1 | `front` | Continuar na direção atual, se possível. |
| A2 | `right` | Virar à direita relativamente à direção atual, se possível. |
| A3 | `behind` | Inverter a direção atual, se possível. |
| A4 | `left` | Virar à esquerda relativamente à direção atual, se possível. |

## 3. Sistema de produções

| Prioridade | Condição | Ação | Descrição |
|---:|---|---|---|
| 1 | `ghost_front ∧ wall_behind ∧ wall_right` | `left` | Fantasma à frente; trás e direita bloqueados: escapar à esquerda. |
| 2 | `ghost_front ∧ wall_behind ∧ wall_left` | `right` | Fantasma à frente; trás e esquerda bloqueadas: escapar à direita. |
| 3 | `ghost_front ∧ wall_behind` | `left` | Fantasma à frente e saída atrás bloqueada: tentar escapar à esquerda. |
| 4 | `ghost_front` | `behind` | Fantasma à frente: fugir para trás. |
| 5 | `ghost_behind ∧ wall_front ∧ wall_right` | `left` | Fantasma atrás; frente e direita bloqueadas: escapar à esquerda. |
| 6 | `ghost_behind ∧ wall_front ∧ wall_left` | `right` | Fantasma atrás; frente e esquerda bloqueadas: escapar à direita. |
| 7 | `ghost_behind ∧ wall_front` | `left` | Fantasma atrás e frente bloqueada: tentar escapar à esquerda. |
| 8 | `ghost_behind` | `front` | Fantasma atrás: fugir para a frente. |
| 9 | `ghost_left ∧ wall_right ∧ wall_behind` | `front` | Fantasma à esquerda; direita e trás bloqueadas: escapar para a frente. |
| 10 | `ghost_left ∧ wall_right ∧ wall_front` | `behind` | Fantasma à esquerda; direita e frente bloqueadas: escapar para trás. |
| 11 | `ghost_left ∧ wall_right` | `front` | Fantasma à esquerda e direita bloqueada: tentar escapar para a frente. |
| 12 | `ghost_left` | `right` | Fantasma à esquerda: fugir para a direita. |
| 13 | `ghost_right ∧ wall_left ∧ wall_behind` | `front` | Fantasma à direita; esquerda e trás bloqueadas: escapar para a frente. |
| 14 | `ghost_right ∧ wall_left ∧ wall_front` | `behind` | Fantasma à direita; esquerda e frente bloqueadas: escapar para trás. |
| 15 | `ghost_right ∧ wall_left` | `front` | Fantasma à direita e esquerda bloqueada: tentar escapar para a frente. |
| 16 | `ghost_right` | `left` | Fantasma à direita: fugir para a esquerda. |
| 17 | `ghost_front ∨ ghost_right ∨ ghost_behind ∨ ghost_left`, sem ação anterior válida | `escape_without_sensed_ghost` | Escolher, pela prioridade frente, direita, esquerda, trás, uma saída legal sem fantasma normal visível; se todas tiverem um fantasma visível, escolher a primeira saída legal nessa prioridade. |
| 18 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ ¬interseção ∧ front válida` | `front` | Fora de uma interseção, continuar em frente. |
| 19 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ ¬interseção ∧ front bloqueada` | `primeira direção válida em ordem front, right, left, behind` | Fora de uma interseção e com frente bloqueada, tentar primeiro uma viragem à direita ou à esquerda; inverter o rumo apenas se não houver alternativa. |
| 20 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ interseção ∧ argmax_valid(count_pellets_*) = front` | `front` | Na interseção, escolher a direção válida com mais pellets; em empate, prioridade frente, direita, esquerda, trás. |
| 21 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ interseção ∧ argmax_valid(count_pellets_*) = right` | `right` | Na interseção, escolher a direção válida com mais pellets. |
| 22 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ interseção ∧ argmax_valid(count_pellets_*) = behind` | `behind` | Na interseção, escolher a direção válida com mais pellets. |
| 23 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ interseção ∧ argmax_valid(count_pellets_*) = left` | `left` | Na interseção, escolher a direção válida com mais pellets. |

## Resultados obtidos

Avg score: 198.08
Std deviation: 83.99067567295789
Won games: 0 / 100

Este modelo já obteve resultados bastante altos, sendo projudicado por runs com fim muito cedo, no proximo modelo, visto que este falhou um pouco em nao ganhar uma vez que acabava muitas vezes em loop no canto direita, ou nao comia por estar a fugir dos fantasmas quando ele está a fugir e vê comida segue esse caminho se for possivel.

# Modelo 3 — procurar pellets em caminhos seguros durante perseguições

## Âmbito

Este modelo parte do Modelo 2: procura o caminho com mais pellets nas interseções, mantendo os dots e power pellets com o mesmo valor, e continua a fugir dos fantasmas normais. Quando deteta fantasmas numa interseção, verifica primeiro se existe uma saída legal com pellets e sem fantasma normal visível nessa direção. Se existir, escolhe a saída segura com mais pellets; se não existir, aplica as regras de fuga do Modelo 2. Considera-se uma saída segura quando a perceção correspondente não deteta um fantasma normal até 4 casas, sem parede entre ele e o Pac-Man. Entre interseções, mantém o comportamento do Modelo 2.

## 1. Perceções

| ID | Perceção | Descrição |
|---|---|---|
| P1 | `ghost_front` | Fantasma normal visível até 4 casas à frente, sem parede entre ele e Pac-Man. |
| P2 | `ghost_right` | Fantasma normal visível até 4 casas à direita de Pac-Man, relativamente ao rumo atual. |
| P3 | `ghost_behind` | Fantasma normal visível até 4 casas atrás, sem parede entre ele e Pac-Man. |
| P4 | `ghost_left` | Fantasma normal visível até 4 casas à esquerda de Pac-Man, relativamente ao rumo atual. |
| P5 | `wall_front` | A casa imediatamente à frente é parede ou está fora do mapa. |
| P6 | `wall_right` | A casa imediatamente à direita é parede ou está fora do mapa. |
| P7 | `wall_behind` | A casa imediatamente atrás é parede ou está fora do mapa. |
| P8 | `wall_left` | A casa imediatamente à esquerda é parede ou está fora do mapa. |
| P9 | `count_pellets_front` | Número de dots e power pellets à frente até à primeira parede ou ao limite do mapa; ambos contam como uma unidade. |
| P10 | `count_pellets_right` | Número de dots e power pellets à direita até à primeira parede ou ao limite do mapa. |
| P11 | `count_pellets_behind` | Número de dots e power pellets atrás até à primeira parede ou ao limite do mapa. |
| P12 | `count_pellets_left` | Número de dots e power pellets à esquerda até à primeira parede ou ao limite do mapa. |
| P13 | `direção_atual` | Orientação atual do Pac-Man, usada para determinar frente, direita, trás e esquerda. |
| P14 | `interseção` | `True` quando existem pelo menos três direções válidas a partir da posição atual. |
| P15 | `saída_segura(d)` | A direção `d` é válida e a perceção de fantasma nessa direção é falsa. |

## 2. Ações

| ID | Ação | Descrição |
|---|---|---|
| A1 | `front` | Continuar na direção atual, se possível. |
| A2 | `right` | Virar à direita relativamente à direção atual, se possível. |
| A3 | `behind` | Inverter a direção atual, se possível. |
| A4 | `left` | Virar à esquerda relativamente à direção atual, se possível. |

## 3. Sistema de produções

| Prioridade | Condição | Ação | Descrição |
|---:|---|---|---|
| 1 | `ghost_front ∨ ghost_right ∨ ghost_behind ∨ ghost_left` ∧ `interseção` ∧ `∃d[saída_segura(d) ∧ count_pellets_d > 0]` | `argmax_safe(count_pellets_*)` | Durante uma perseguição, escolher entre as saídas seguras com pellets a que tiver mais; em empate, prioridade frente, direita, esquerda, trás. |
| 2 | `ghost_front ∧ wall_behind ∧ wall_right` | `left` | Fantasma à frente; trás e direita bloqueados: escapar à esquerda. |
| 3 | `ghost_front ∧ wall_behind ∧ wall_left` | `right` | Fantasma à frente; trás e esquerda bloqueadas: escapar à direita. |
| 4 | `ghost_front ∧ wall_behind` | `left` | Fantasma à frente e saída atrás bloqueada: tentar escapar à esquerda. |
| 5 | `ghost_front` | `behind` | Fantasma à frente: fugir para trás. |
| 6 | `ghost_behind ∧ wall_front ∧ wall_right` | `left` | Fantasma atrás; frente e direita bloqueadas: escapar à esquerda. |
| 7 | `ghost_behind ∧ wall_front ∧ wall_left` | `right` | Fantasma atrás; frente e esquerda bloqueadas: escapar à direita. |
| 8 | `ghost_behind ∧ wall_front` | `left` | Fantasma atrás e frente bloqueada: tentar escapar à esquerda. |
| 9 | `ghost_behind` | `front` | Fantasma atrás: fugir para a frente. |
| 10 | `ghost_left ∧ wall_right ∧ wall_behind` | `front` | Fantasma à esquerda; direita e trás bloqueadas: escapar para a frente. |
| 11 | `ghost_left ∧ wall_right ∧ wall_front` | `behind` | Fantasma à esquerda; direita e frente bloqueadas: escapar para trás. |
| 12 | `ghost_left ∧ wall_right` | `front` | Fantasma à esquerda e direita bloqueada: tentar escapar para a frente. |
| 13 | `ghost_left` | `right` | Fantasma à esquerda: fugir para a direita. |
| 14 | `ghost_right ∧ wall_left ∧ wall_behind` | `front` | Fantasma à direita; esquerda e trás bloqueadas: escapar para a frente. |
| 15 | `ghost_right ∧ wall_left ∧ wall_front` | `behind` | Fantasma à direita; esquerda e frente bloqueadas: escapar para trás. |
| 16 | `ghost_right ∧ wall_left` | `front` | Fantasma à direita e esquerda bloqueada: tentar escapar para a frente. |
| 17 | `ghost_right` | `left` | Fantasma à direita: fugir para a esquerda. |
| 18 | `ghost_front ∨ ghost_right ∨ ghost_behind ∨ ghost_left`, sem ação anterior válida | `escape_without_sensed_ghost` | Escolher, pela prioridade frente, direita, esquerda, trás, uma saída legal sem fantasma normal visível; se todas tiverem um fantasma visível, escolher a primeira saída legal nessa prioridade. |
| 19 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ ¬interseção ∧ front válida` | `front` | Sem fantasma visível e fora de uma interseção, continuar em frente. |
| 20 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ ¬interseção ∧ front bloqueada` | `primeira direção válida em ordem front, right, left, behind` | Sem fantasma visível, fora de uma interseção e com frente bloqueada, tentar primeiro uma viragem; inverter o rumo apenas se não houver alternativa. |
| 21 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ interseção ∧ argmax_valid(count_pellets_*) = front` | `front` | Sem fantasma visível, escolher na interseção a direção válida com mais pellets; em empate, prioridade frente, direita, esquerda, trás. |
| 22 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ interseção ∧ argmax_valid(count_pellets_*) = right` | `right` | Sem fantasma visível, escolher a direção válida com mais pellets. |
| 23 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ interseção ∧ argmax_valid(count_pellets_*) = left` | `left` | Sem fantasma visível, escolher a direção válida com mais pellets. |
| 24 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ interseção ∧ argmax_valid(count_pellets_*) = behind` | `behind` | Sem fantasma visível, escolher a direção válida com mais pellets. |

## Resultados obtidos

Avg score: 187.09
Std deviation: 76.28631528655713
Won games: 1 / 100

Neste modelo o avg score baixou um pouco , mas no geral houve melhores resultados e o que prova isso é o facto de termos obtido uma vitoria.

# Modelo 4 — escolher caminhos pelo valor em pontos das pellets

## Âmbito

Este modelo parte do Modelo 3: nas interseções, procura pellets em saídas seguras mesmo quando deteta fantasmas. Em vez de escolher a saída com mais pellets, calcula os pontos de cada saída: cada pellet normal vale 1 ponto e cada super pellet vale 5 pontos, de acordo com a pontuação usada pelo projeto. Escolhe a saída com maior total de pontos. Em empate de pontos, dá prioridade à saída que contém uma super pellet; se o empate continuar, usa a prioridade frente, direita, esquerda e trás. Uma saída é considerada segura quando é válida e a perceção correspondente não deteta um fantasma normal até 4 casas, sem parede entre ele e o Pac-Man. Sem fantasmas visíveis, aplica a mesma escolha por pontos nas interseções; entre interseções, mantém o rumo atual, salvo quando as regras de fuga se aplicam.

## 1. Perceções

| ID | Perceção | Descrição |
|---|---|---|
| P1 | `ghost_front` | Fantasma normal visível até 4 casas à frente, sem parede entre ele e Pac-Man. |
| P2 | `ghost_right` | Fantasma normal visível até 4 casas à direita de Pac-Man, relativamente ao rumo atual. |
| P3 | `ghost_behind` | Fantasma normal visível até 4 casas atrás, sem parede entre ele e Pac-Man. |
| P4 | `ghost_left` | Fantasma normal visível até 4 casas à esquerda de Pac-Man, relativamente ao rumo atual. |
| P5 | `wall_front` | A casa imediatamente à frente é parede ou está fora do mapa. |
| P6 | `wall_right` | A casa imediatamente à direita é parede ou está fora do mapa. |
| P7 | `wall_behind` | A casa imediatamente atrás é parede ou está fora do mapa. |
| P8 | `wall_left` | A casa imediatamente à esquerda é parede ou está fora do mapa. |
| P9 | `points_front` | Pontos das pellets à frente até à primeira parede ou ao limite do mapa: 1 por pellet normal e 5 por super pellet. |
| P10 | `points_right` | Pontos das pellets à direita até à primeira parede ou ao limite do mapa, com os mesmos valores. |
| P11 | `points_behind` | Pontos das pellets atrás até à primeira parede ou ao limite do mapa, com os mesmos valores. |
| P12 | `points_left` | Pontos das pellets à esquerda até à primeira parede ou ao limite do mapa, com os mesmos valores. |
| P13 | `has_super_pellet_front` | `True` se existir uma super pellet à frente antes da primeira parede ou do limite do mapa. |
| P14 | `has_super_pellet_right` | `True` se existir uma super pellet à direita antes da primeira parede ou do limite do mapa. |
| P15 | `has_super_pellet_behind` | `True` se existir uma super pellet atrás antes da primeira parede ou do limite do mapa. |
| P16 | `has_super_pellet_left` | `True` se existir uma super pellet à esquerda antes da primeira parede ou do limite do mapa. |
| P17 | `direção_atual` | Orientação atual do Pac-Man, usada para determinar frente, direita, trás e esquerda. |
| P18 | `interseção` | `True` quando existem pelo menos três direções válidas a partir da posição atual. |
| P19 | `saída_segura(d)` | A direção `d` é válida e a perceção de fantasma nessa direção é falsa. |

## 2. Ações

| ID | Ação | Descrição |
|---|---|---|
| A1 | `front` | Continuar na direção atual, se possível. |
| A2 | `right` | Virar à direita relativamente à direção atual, se possível. |
| A3 | `behind` | Inverter a direção atual, se possível. |
| A4 | `left` | Virar à esquerda relativamente à direção atual, se possível. |

## 3. Sistema de produções

| Prioridade | Condição | Ação | Descrição |
|---:|---|---|---|
| 1 | `ghost_front ∨ ghost_right ∨ ghost_behind ∨ ghost_left` ∧ `interseção` ∧ `∃d[saída_segura(d) ∧ points_d > 0]` | `argmax_safe(points_*)` | Durante uma perseguição, escolher a saída segura com mais pontos; se houver empate, preferir uma saída com super pellet e depois usar frente, direita, esquerda, trás. |
| 2 | `ghost_front ∧ wall_behind ∧ wall_right` | `left` | Fantasma à frente; trás e direita bloqueados: escapar à esquerda. |
| 3 | `ghost_front ∧ wall_behind ∧ wall_left` | `right` | Fantasma à frente; trás e esquerda bloqueadas: escapar à direita. |
| 4 | `ghost_front ∧ wall_behind` | `left` | Fantasma à frente e saída atrás bloqueada: tentar escapar à esquerda. |
| 5 | `ghost_front` | `behind` | Fantasma à frente: fugir para trás. |
| 6 | `ghost_behind ∧ wall_front ∧ wall_right` | `left` | Fantasma atrás; frente e direita bloqueadas: escapar à esquerda. |
| 7 | `ghost_behind ∧ wall_front ∧ wall_left` | `right` | Fantasma atrás; frente e esquerda bloqueadas: escapar à direita. |
| 8 | `ghost_behind ∧ wall_front` | `left` | Fantasma atrás e frente bloqueada: tentar escapar à esquerda. |
| 9 | `ghost_behind` | `front` | Fantasma atrás: fugir para a frente. |
| 10 | `ghost_left ∧ wall_right ∧ wall_behind` | `front` | Fantasma à esquerda; direita e trás bloqueadas: escapar para a frente. |
| 11 | `ghost_left ∧ wall_right ∧ wall_front` | `behind` | Fantasma à esquerda; direita e frente bloqueadas: escapar para trás. |
| 12 | `ghost_left ∧ wall_right` | `front` | Fantasma à esquerda e direita bloqueada: tentar escapar para a frente. |
| 13 | `ghost_left` | `right` | Fantasma à esquerda: fugir para a direita. |
| 14 | `ghost_right ∧ wall_left ∧ wall_behind` | `front` | Fantasma à direita; esquerda e trás bloqueadas: escapar para a frente. |
| 15 | `ghost_right ∧ wall_left ∧ wall_front` | `behind` | Fantasma à direita; esquerda e frente bloqueadas: escapar para trás. |
| 16 | `ghost_right ∧ wall_left` | `front` | Fantasma à direita e esquerda bloqueada: tentar escapar para a frente. |
| 17 | `ghost_right` | `left` | Fantasma à direita: fugir para a esquerda. |
| 18 | `ghost_front ∨ ghost_right ∨ ghost_behind ∨ ghost_left`, sem ação anterior válida | `escape_without_sensed_ghost` | Escolher, pela prioridade frente, direita, esquerda, trás, uma saída legal sem fantasma normal visível; se todas tiverem um fantasma visível, escolher a primeira saída legal nessa prioridade. |
| 19 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ ¬interseção ∧ front válida` | `front` | Sem fantasma visível e fora de uma interseção, continuar em frente. |
| 20 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ ¬interseção ∧ front bloqueada` | `primeira direção válida em ordem front, right, left, behind` | Sem fantasma visível, fora de uma interseção e com frente bloqueada, tentar primeiro uma viragem; inverter o rumo apenas se não houver alternativa. |
| 21 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ interseção ∧ argmax_valid(points_*) = front` | `front` | Na interseção, escolher a direção válida com mais pontos; em empate, preferir a que contém uma super pellet e depois usar frente, direita, esquerda, trás. |
| 22 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ interseção ∧ argmax_valid(points_*) = right` | `right` | Na interseção, escolher a direção válida com mais pontos, aplicando os desempates definidos na prioridade 21. |
| 23 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ interseção ∧ argmax_valid(points_*) = left` | `left` | Na interseção, escolher a direção válida com mais pontos, aplicando os desempates definidos na prioridade 21. |
| 24 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ interseção ∧ argmax_valid(points_*) = behind` | `behind` | Na interseção, escolher a direção válida com mais pontos, aplicando os desempates definidos na prioridade 21. |

## Resultados obtidos

Avg score: 187.27
Std deviation: 76.14418625213615
Won games: 1 / 100

[Escrever aqui a análise dos resultados do Modelo 4 e as melhorias a fazer depois de executar e avaliar as simulações.]
