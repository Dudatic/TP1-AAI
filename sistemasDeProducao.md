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

este modelo teve uma melhoria minima relativamente ao modelo anterior, conseuingdo apenas uma vitoria também.


# Modelo 5 — Modelo 2 com escolha pelo valor em pontos

## Âmbito

Este modelo mantém o comportamento do Modelo 2, incluindo as regras de fuga aos fantasmas e a decisão de comida apenas nas interseções. A diferença é que, em vez de escolher o caminho com mais pellets, calcula os pontos de cada direção válida: cada pellet normal vale 1 ponto e cada super pellet vale 5 pontos, de acordo com a pontuação usada pelo projeto. Escolhe a direção com maior total. Em empate de pontos, prefere a direção que contém uma super pellet; se o empate continuar, usa a prioridade frente, direita, esquerda e trás. Dots e super pellets são contados até à primeira parede ou ao limite do mapa.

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
| 20 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ interseção ∧ argmax_valid(points_*) = front` | `front` | Na interseção, escolher a direção válida com mais pontos; em empate, preferir a que contém uma super pellet e depois usar frente, direita, esquerda, trás. |
| 21 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ interseção ∧ argmax_valid(points_*) = right` | `right` | Na interseção, escolher a direção válida com mais pontos, aplicando os desempates definidos na prioridade 20. |
| 22 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ interseção ∧ argmax_valid(points_*) = left` | `left` | Na interseção, escolher a direção válida com mais pontos, aplicando os desempates definidos na prioridade 20. |
| 23 | `¬ghost_front ∧ ¬ghost_right ∧ ¬ghost_behind ∧ ¬ghost_left ∧ interseção ∧ argmax_valid(points_*) = behind` | `behind` | Na interseção, escolher a direção válida com mais pontos, aplicando os desempates definidos na prioridade 20. |

## Resultados obtidos

Avg score: 198.08
Std deviation: 83.99067567295789
Won games: 0 / 100

Nos mesmos 100 seeds, este modelo obteve exatamente os mesmos resultados que o Modelo 2: média 198.08, desvio-padrão 83.99067567295789 e 0 vitórias. Assim, nesta experiência, a pontuação ponderada não trouxe uma melhoria mensurável nos resultados, embora os cenários controlados confirmem que o modelo escolhe a maior soma de pontos e prefere uma super pellet em caso de empate.

# Modelo 6 — deteção antecipada e fuga urgente a curta distância

## Âmbito

Este modelo parte do Modelo 4, mantendo a escolha por pontos, a preferência por super pellets em caso de empate e a procura de comida em saídas seguras. A perceção de fantasmas procura, na mesma linha ou coluna, até à primeira parede, sem limite fixo de casas, e regista a distância ao fantasma normal mais próximo em cada direção. Um fantasma a 4 ou mais casas serve como aviso para planear a rota, mas não ativa as regras de fuga urgente. Numa interseção, se houver um fantasma em frente ou se o corredor em frente terminar num beco sem saída antes da distância do fantasma mais próximo, o Pac-Man tenta virar numa saída lateral segura antes de chegar ao fim do corredor. As regras de fuga urgente só se ativam quando algum fantasma normal está a 3 casas ou menos. A distância ao próximo ponto de decisão do corredor é medida seguindo os caminhos até à primeira interseção ou beco sem saída.

## 1. Perceções

| ID | Perceção | Descrição |
|---|---|---|
| P1 | `distance_ghost_front` | Distância ao fantasma normal mais próximo à frente, até à primeira parede ou ao limite do mapa; `None` se nenhum for visível. |
| P2 | `distance_ghost_right` | Distância ao fantasma normal mais próximo à direita, relativamente ao rumo atual, até à primeira parede ou ao limite do mapa. |
| P3 | `distance_ghost_behind` | Distância ao fantasma normal mais próximo atrás, até à primeira parede ou ao limite do mapa. |
| P4 | `distance_ghost_left` | Distância ao fantasma normal mais próximo à esquerda, relativamente ao rumo atual, até à primeira parede ou ao limite do mapa. |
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
| P19 | `distance_to_next_decision_front` | Número de casas até à primeira interseção ou beco sem saída se o Pac-Man continuar em frente. |
| P20 | `front_corridor_ends_in_dead_end` | `True` se o caminho em frente chegar a um beco sem saída antes de outra interseção. |
| P21 | `saída_segura(d)` | A direção `d` é válida e não há fantasma normal visível nessa direção até à primeira parede ou ao limite do mapa. |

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
| 1 | `∃d[distance_ghost_d ≤ 3]` ∧ `interseção` ∧ `∃d[saída_segura(d) ∧ points_d > 0]` | `argmax_safe(points_*)` | Com um fantasma a 3 casas ou menos, escolher primeiro a saída segura com mais pontos; em empate, preferir uma super pellet e depois frente, direita, esquerda, trás. |
| 2 | `distance_ghost_front ≤ 3 ∧ wall_behind ∧ wall_right` | `left` | Fantasma próximo à frente; trás e direita bloqueados: escapar à esquerda. |
| 3 | `distance_ghost_front ≤ 3 ∧ wall_behind ∧ wall_left` | `right` | Fantasma próximo à frente; trás e esquerda bloqueadas: escapar à direita. |
| 4 | `distance_ghost_front ≤ 3 ∧ wall_behind` | `left` | Fantasma próximo à frente e saída atrás bloqueada: tentar escapar à esquerda. |
| 5 | `distance_ghost_front ≤ 3` | `behind` | Fantasma próximo à frente: fugir para trás. |
| 6 | `distance_ghost_behind ≤ 3 ∧ wall_front ∧ wall_right` | `left` | Fantasma próximo atrás; frente e direita bloqueadas: escapar à esquerda. |
| 7 | `distance_ghost_behind ≤ 3 ∧ wall_front ∧ wall_left` | `right` | Fantasma próximo atrás; frente e esquerda bloqueadas: escapar à direita. |
| 8 | `distance_ghost_behind ≤ 3 ∧ wall_front` | `left` | Fantasma próximo atrás e frente bloqueada: tentar escapar à esquerda. |
| 9 | `distance_ghost_behind ≤ 3` | `front` | Fantasma próximo atrás: fugir para a frente. |
| 10 | `distance_ghost_left ≤ 3 ∧ wall_right ∧ wall_behind` | `front` | Fantasma próximo à esquerda; direita e trás bloqueadas: escapar para a frente. |
| 11 | `distance_ghost_left ≤ 3 ∧ wall_right ∧ wall_front` | `behind` | Fantasma próximo à esquerda; direita e frente bloqueadas: escapar para trás. |
| 12 | `distance_ghost_left ≤ 3 ∧ wall_right` | `front` | Fantasma próximo à esquerda e direita bloqueada: tentar escapar para a frente. |
| 13 | `distance_ghost_left ≤ 3` | `right` | Fantasma próximo à esquerda: fugir para a direita. |
| 14 | `distance_ghost_right ≤ 3 ∧ wall_left ∧ wall_behind` | `front` | Fantasma próximo à direita; esquerda e trás bloqueadas: escapar para a frente. |
| 15 | `distance_ghost_right ≤ 3 ∧ wall_left ∧ wall_front` | `behind` | Fantasma próximo à direita; esquerda e frente bloqueadas: escapar para trás. |
| 16 | `distance_ghost_right ≤ 3 ∧ wall_left` | `front` | Fantasma próximo à direita e esquerda bloqueada: tentar escapar para a frente. |
| 17 | `distance_ghost_right ≤ 3` | `left` | Fantasma próximo à direita: fugir para a esquerda. |
| 18 | `∃d[distance_ghost_d ≤ 3]`, sem ação anterior válida | `escape_without_sensed_ghost` | Escolher uma saída legal sem fantasma normal visível; se todas estiverem ocupadas por um fantasma visível, usar frente, direita, esquerda, trás. |
| 19 | `∃d[distance_ghost_d > 3] ∧ interseção ∧ front válida ∧ (distance_ghost_front > 3 ∨ (front_corridor_ends_in_dead_end ∧ distance_to_next_decision_front ≤ nearest_ghost_distance)) ∧ ∃d∈{left,right}[saída_segura(d)]` | `argmax_safe_side(points_*)` | Em modo de aviso, antes da fuga urgente, virar para uma saída lateral segura se houver um fantasma em frente ou se o corredor em frente acabar antes da distância do fantasma mais próximo; em empate de pontos, preferir a super pellet. |
| 20 | `∃d[distance_ghost_d > 3] ∧ interseção ∧ ∃d[saída_segura(d)]` | `argmax_safe(points_*)` | Com fantasmas ainda a mais de 3 casas e sem condição para a viragem preventiva, escolher a saída segura com mais pontos; em empate, preferir a super pellet. |
| 21 | `∃d[distance_ghost_d > 3] ∧ interseção ∧ ¬∃d[saída_segura(d)]` | `argmax_farthest_ghost_distance(points_*)` | Se todas as saídas válidas tiverem um fantasma visível, escolher a direção que mantém o fantasma mais distante; em empate, usar a pontuação das pellets e os desempates da prioridade 20. |
| 22 | `¬∃d[distance_ghost_d ≤ 3] ∧ ¬interseção ∧ front válida` | `front` | Sem fuga urgente e fora de uma interseção, continuar em frente até haver uma oportunidade de virar. |
| 23 | `¬∃d[distance_ghost_d ≤ 3] ∧ ¬interseção ∧ front bloqueada` | `primeira direção válida em ordem front, right, left, behind` | Sem fuga urgente e com frente bloqueada, escolher a primeira saída válida nessa prioridade. |
| 24 | `¬∃d[distance_ghost_d] ∧ interseção ∧ argmax_valid(points_*) = front` | `front` | Sem fantasma visível, escolher a direção válida com mais pontos; em empate, preferir a super pellet e depois frente, direita, esquerda, trás. |
| 25 | `¬∃d[distance_ghost_d] ∧ interseção ∧ argmax_valid(points_*) = right` | `right` | Escolher a direção válida com mais pontos, aplicando os desempates da prioridade 24. |
| 26 | `¬∃d[distance_ghost_d] ∧ interseção ∧ argmax_valid(points_*) = left` | `left` | Escolher a direção válida com mais pontos, aplicando os desempates da prioridade 24. |
| 27 | `¬∃d[distance_ghost_d] ∧ interseção ∧ argmax_valid(points_*) = behind` | `behind` | Escolher a direção válida com mais pontos, aplicando os desempates da prioridade 24. |

## Resultados obtidos

Avg score: 195.72
Std deviation: 76.99104883036729
Won games: 1 / 100

este modelo continua com poucas vitorias, e quando não ganha por pouco continua com os problemas de ficar encurralado por dois fantasmas diferentes.

# Modelo 7 — classes de saída por fantasma visível nos quatro eixos (7A)

## Âmbito

Este modelo usa apenas perceções em linha reta nos quatro eixos absolutos: cima, direita, baixo e esquerda. Em cada eixo, observa até à primeira parede ou ao limite do mapa; não vê através de paredes, à volta de curvas ou depois de uma esquina. As perceções são apresentadas relativamente ao rumo do Pac-Man (`front`, `right`, `behind`, `left`), convertendo cada uma para o eixo absoluto correspondente.

O Pac-Man só reconhece uma interseção quando já está na respetiva casa, através das direções válidas imediatamente disponíveis. Uma posição é uma interseção quando tem pelo menos três saídas válidas. O modelo não procura interseções à frente nem prevê o que existe depois delas.

Cada saída válida recebe uma classe a partir da distância ao fantasma normal mais próximo visível no respetivo eixo: classe 0 quando não há fantasma visível, classe 1 quando está a 4 ou mais casas e classe 2 quando está a 3 casas ou menos. O modelo escolhe primeiro a classe numericamente mais baixa. Entre saídas sem fantasma visível, escolhe pela pontuação das pellets e pelos desempates dos modelos anteriores. Entre saídas com fantasmas visíveis, prefere a que mantém o fantasma mais distante e depois usa esses mesmos desempates. A ordem de desempate é determinística: frente, direita, esquerda, trás.

Fora de uma interseção e sem fantasma a 3 casas ou menos, mantém o rumo atual. Se a frente estiver bloqueada, escolhe a primeira direção válida pela ordem fixa. Esta é a variante **7A**, sem memória.

## 1. Perceções

| ID | Perceção | Descrição |
|---|---|---|
| P1 | `distance_ghost_front` | Distância ao fantasma normal mais próximo no eixo à frente, até à primeira parede ou ao limite do mapa; `None` se nenhum for visível. |
| P2 | `distance_ghost_right` | Distância ao fantasma normal mais próximo no eixo à direita, relativamente ao rumo atual, até à primeira parede. |
| P3 | `distance_ghost_behind` | Distância ao fantasma normal mais próximo no eixo atrás, até à primeira parede. |
| P4 | `distance_ghost_left` | Distância ao fantasma normal mais próximo no eixo à esquerda, relativamente ao rumo atual, até à primeira parede. |
| P5 | `wall_front` | A casa imediatamente à frente é parede ou está fora do mapa. |
| P6 | `wall_right` | A casa imediatamente à direita é parede ou está fora do mapa. |
| P7 | `wall_behind` | A casa imediatamente atrás é parede ou está fora do mapa. |
| P8 | `wall_left` | A casa imediatamente à esquerda é parede ou está fora do mapa. |
| P9 | `points_front` | Pontos das pellets à frente até à primeira parede: 1 por pellet normal e 5 por super pellet. |
| P10 | `points_right` | Pontos das pellets à direita até à primeira parede, com os mesmos valores. |
| P11 | `points_behind` | Pontos das pellets atrás até à primeira parede, com os mesmos valores. |
| P12 | `points_left` | Pontos das pellets à esquerda até à primeira parede, com os mesmos valores. |
| P13 | `has_super_pellet_front` | `True` se existir uma super pellet à frente antes da primeira parede. |
| P14 | `has_super_pellet_right` | `True` se existir uma super pellet à direita antes da primeira parede. |
| P15 | `has_super_pellet_behind` | `True` se existir uma super pellet atrás antes da primeira parede. |
| P16 | `has_super_pellet_left` | `True` se existir uma super pellet à esquerda antes da primeira parede. |
| P17 | `direção_atual` | Orientação atual do Pac-Man, usada para converter direções relativas nos quatro eixos absolutos. |
| P18 | `interseção` | `True` apenas quando a posição atual tem pelo menos três direções válidas. |
| P19 | `classe_saída(d)` | Para cada saída válida `d`: 0 se não há fantasma visível nesse eixo, 1 se a distância é pelo menos 4, 2 se a distância é 3 ou menos. |
| P20 | `urgente` | `True` se algum fantasma normal estiver visível a 3 casas ou menos num dos quatro eixos. |

## 2. Ações

| ID | Ação | Descrição |
|---|---|---|
| A1 | `front` | Continuar na direção atual, se possível. |
| A2 | `right` | Virar à direita relativamente à direção atual, se possível. |
| A3 | `behind` | Inverter a direção atual, se possível. |
| A4 | `left` | Virar à esquerda relativamente à direção atual, se possível. |

## 3. Sistema de produções

As regras consideram apenas saídas válidas da posição atual. `escolha_classe0(points_*)` escolhe a saída da classe indicada com mais pontos; em empate, prefere uma super pellet e depois segue frente, direita, esquerda, trás. `escolha_classe1(distance_ghost_*)` e `escolha_classe2(distance_ghost_*)` escolhem primeiro a saída com o fantasma mais distante; em empate, usam pontos, preferência por super pellet e a mesma ordem fixa.

| Prioridade | Condição | Ação | Descrição |
|---:|---|---|---|
| 1 | `urgente ∧ ∃d[classe_saída(d) = 0] ∧ escolha_classe0(points_*) = front` | `front` | Com perigo urgente, se a frente for a melhor saída sem fantasma visível, avançar. |
| 2 | `urgente ∧ ∃d[classe_saída(d) = 0] ∧ escolha_classe0(points_*) = right` | `right` | Com perigo urgente, virar à direita se essa for a melhor saída sem fantasma visível. |
| 3 | `urgente ∧ ∃d[classe_saída(d) = 0] ∧ escolha_classe0(points_*) = left` | `left` | Com perigo urgente, virar à esquerda se essa for a melhor saída sem fantasma visível. |
| 4 | `urgente ∧ ∃d[classe_saída(d) = 0] ∧ escolha_classe0(points_*) = behind` | `behind` | Com perigo urgente, inverter o rumo se essa for a melhor saída sem fantasma visível. |
| 5 | `urgente ∧ ¬∃d[classe_saída(d) = 0] ∧ ∃d[classe_saída(d) = 1] ∧ escolha_classe1(distance_ghost_*) = front` | `front` | Sem saída livre, escolher a frente se for a saída de classe 1 com o fantasma mais distante, aplicando os desempates definidos acima. |
| 6 | `urgente ∧ ¬∃d[classe_saída(d) = 0] ∧ ∃d[classe_saída(d) = 1] ∧ escolha_classe1(distance_ghost_*) = right` | `right` | Sem saída livre, virar à direita se for a saída de classe 1 com o fantasma mais distante, aplicando os desempates definidos acima. |
| 7 | `urgente ∧ ¬∃d[classe_saída(d) = 0] ∧ ∃d[classe_saída(d) = 1] ∧ escolha_classe1(distance_ghost_*) = left` | `left` | Sem saída livre, virar à esquerda se for a saída de classe 1 com o fantasma mais distante, aplicando os desempates definidos acima. |
| 8 | `urgente ∧ ¬∃d[classe_saída(d) = 0] ∧ ∃d[classe_saída(d) = 1] ∧ escolha_classe1(distance_ghost_*) = behind` | `behind` | Sem saída livre, inverter o rumo se for a saída de classe 1 com o fantasma mais distante, aplicando os desempates definidos acima. |
| 9 | `urgente ∧ ∀d[classe_saída(d) = 2] ∧ escolha_classe2(distance_ghost_*) = front` | `front` | Se todas as saídas válidas tiverem perigo urgente, avançar se a frente mantiver o fantasma mais distante; em empate, aplicar os desempates definidos acima. |
| 10 | `urgente ∧ ∀d[classe_saída(d) = 2] ∧ escolha_classe2(distance_ghost_*) = right` | `right` | Se todas as saídas válidas tiverem perigo urgente, virar à direita se essa saída mantiver o fantasma mais distante; em empate, aplicar os desempates definidos acima. |
| 11 | `urgente ∧ ∀d[classe_saída(d) = 2] ∧ escolha_classe2(distance_ghost_*) = left` | `left` | Se todas as saídas válidas tiverem perigo urgente, virar à esquerda se essa saída mantiver o fantasma mais distante; em empate, aplicar os desempates definidos acima. |
| 12 | `urgente ∧ ∀d[classe_saída(d) = 2] ∧ escolha_classe2(distance_ghost_*) = behind` | `behind` | Se todas as saídas válidas tiverem perigo urgente, inverter o rumo se essa saída mantiver o fantasma mais distante; em empate, aplicar os desempates definidos acima. |
| 13 | `¬urgente ∧ ¬interseção ∧ front válida` | `front` | Sem perigo urgente e fora de uma interseção, continuar em frente. |
| 14 | `¬urgente ∧ ¬interseção ∧ front bloqueada ∧ right válida` | `right` | Com a frente bloqueada, tentar primeiro virar à direita. |
| 15 | `¬urgente ∧ ¬interseção ∧ front bloqueada ∧ right bloqueada ∧ left válida` | `left` | Com frente e direita bloqueadas, tentar virar à esquerda. |
| 16 | `¬urgente ∧ ¬interseção ∧ front bloqueada ∧ right bloqueada ∧ left bloqueada ∧ behind válida` | `behind` | Inverter o rumo apenas quando as outras direções estiverem bloqueadas. |
| 17 | `¬urgente ∧ interseção ∧ ∃d[classe_saída(d) = 0] ∧ escolha_classe0(points_*) = front` | `front` | Na interseção, avançar se a frente for a melhor saída sem fantasma visível. |
| 18 | `¬urgente ∧ interseção ∧ ∃d[classe_saída(d) = 0] ∧ escolha_classe0(points_*) = right` | `right` | Na interseção, virar à direita se for a melhor saída sem fantasma visível. |
| 19 | `¬urgente ∧ interseção ∧ ∃d[classe_saída(d) = 0] ∧ escolha_classe0(points_*) = left` | `left` | Na interseção, virar à esquerda se for a melhor saída sem fantasma visível. |
| 20 | `¬urgente ∧ interseção ∧ ∃d[classe_saída(d) = 0] ∧ escolha_classe0(points_*) = behind` | `behind` | Na interseção, inverter o rumo se for a melhor saída sem fantasma visível. |
| 21 | `¬urgente ∧ interseção ∧ ¬∃d[classe_saída(d) = 0] ∧ escolha_classe1(distance_ghost_*) = front` | `front` | Sem saída livre, avançar se a frente for a saída com fantasma mais distante; em empate, aplicar os desempates definidos acima. |
| 22 | `¬urgente ∧ interseção ∧ ¬∃d[classe_saída(d) = 0] ∧ escolha_classe1(distance_ghost_*) = right` | `right` | Sem saída livre, virar à direita se essa for a saída com fantasma mais distante; em empate, aplicar os desempates definidos acima. |
| 23 | `¬urgente ∧ interseção ∧ ¬∃d[classe_saída(d) = 0] ∧ escolha_classe1(distance_ghost_*) = left` | `left` | Sem saída livre, virar à esquerda se essa for a saída com fantasma mais distante; em empate, aplicar os desempates definidos acima. |
| 24 | `¬urgente ∧ interseção ∧ ¬∃d[classe_saída(d) = 0] ∧ escolha_classe1(distance_ghost_*) = behind` | `behind` | Sem saída livre, inverter o rumo se essa for a saída com fantasma mais distante; em empate, aplicar os desempates definidos acima. |

## Resultados obtidos

Avg score: 198.19

Std deviation: 78.84601384978191

Won games: 8 / 100

## Melhorias a fazer

overall, este modelo obteve bastante bons resultados, mas acaba por pecar no facto de ficar preso, em cantos ou algo do genero e depois acaba só por ficar trapped. e perer mesmo muitas vezes fazendo scores mais altos do que game winner games.\n