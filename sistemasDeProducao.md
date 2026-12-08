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

overall, este modelo obteve bastante bons resultados, mas acaba por pecar no facto de ficar preso, em cantos ou algo do genero e depois acaba só por ficar trapped. e perer mesmo muitas vezes fazendo scores mais altos do que game winner games.

# Modelo 8 — Modelo 7A com alternância após três viragens à direita

## Âmbito

Este modelo parte do Modelo 7A e mantém as suas regras de perceção dos fantasmas e escolha de saídas com base nas pellets e no perigo visível. Acrescenta uma memória de três bits para reduzir ciclos de viragens à direita quando não há comida visível.

Quando o Modelo 7A escolhe virar à direita e não há pellets visíveis nos quatro eixos, o contador aumenta uma unidade. Ao chegar a `11` (três viragens à direita), o bit de desvio fica ativo. O Pac-Man mantém o comportamento do Modelo 7A até encontrar uma interseção onde possa virar à esquerda, desde que não haja comida nem fantasmas normais visíveis. Nessa oportunidade, vira à esquerda e limpa o bit.

A comida continua a ter prioridade: se uma pellet ficar visível, o contador é reposto a `00` e o Modelo 7A decide o movimento para a comida. Se o bit de desvio já estiver ativo, permanece ativo enquanto o Pac-Man segue a comida. O bit também permanece ativo quando ainda não existe uma oportunidade segura de virar à esquerda. Se o próprio Modelo 7A escolher virar à esquerda numa interseção, essa viragem satisfaz o desvio e limpa o bit.

A fuga a fantasmas mantém a prioridade do Modelo 7A. O desvio não força uma saída à esquerda quando há um fantasma normal visível; nesses casos o Modelo 7A escolhe a ação. A interseção só é reconhecida na casa atual, quando existem pelo menos três saídas válidas. A perceção continua limitada aos quatro raios até à primeira parede: não vê através de paredes, depois de curvas ou interseções futuras.

## 1. Perce??es

| ID | Perce??o | Descri??o |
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
| P21 | `pellet_visível` | `True` se existir uma pellet normal ou super pellet em qualquer um dos quatro eixos, antes da primeira parede. |
| P22 | `fantasma_normal_visível` | `True` se existir um fantasma normal em qualquer um dos quatro eixos, antes da primeira parede. |
| P23 | `ação_base_7A` | A ação que o Modelo 7A escolheria na posição atual, com as mesmas perceções de fantasmas, pellets e saídas válidas. |
| P24 | `contador_direita` | Valor dos dois bits inferiores da memória: número de viragens à direita acumuladas sem comida visível, de `00` a `11`. |
| P25 | `desvio_pendente` | Valor do bit superior da memória: `1` quando já foram acumuladas três viragens à direita e ainda falta executar uma viragem à esquerda. |

A visibilidade de pellets e fantasmas usa apenas os quatro eixos absolutos at? ? primeira parede, convertidos para as dire??es relativas ao rumo atual do Pac-Man.

## 1.1 Memória (3 bits)

O bit superior guarda o desvio pendente. Os dois bits inferiores contam viragens à direita:

| Bits | Significado |
|---|---|
| `000` | Contador em `00`; nenhum desvio pendente. |
| `001` | Uma viragem à direita acumulada; nenhum desvio pendente. |
| `010` | Duas viragens à direita acumuladas; nenhum desvio pendente. |
| `011` | O contador chegou a três; na mesma atualização, o bit superior também passa a `1`, produzindo `111`. |
| `100` | Desvio pendente ativo e contador reposto para `00` depois de aparecer comida. |
| `111` | Desvio pendente ativo; o contador fica em `11` até aparecer comida ou o desvio ser executado. |
| `101` e `110` | Estados não produzidos pelas regras deste modelo. |

O contador só aumenta quando não há comida visível e o Modelo 7A escolhe a ação relativa `right`. Quando uma pellet fica visível, os dois bits inferiores voltam a `00`, sem limpar um desvio já pendente. Se o contador chegar a `11`, o bit superior passa a `1` na mesma atualização. Enquanto o desvio estiver pendente, não se contam novas viragens à direita. Depois de executar a viragem à esquerda, os três bits voltam a `000`.

## 2. Ações

O modelo mantém as ações A1–A4 do Modelo 7A:

| ID | Ação | Descrição |
|---|---|---|
| A1 | `front` | Continuar na direção atual, se possível. |
| A2 | `right` | Virar à direita relativamente à direção atual, se possível. |
| A3 | `behind` | Inverter a direção atual, se possível. |
| A4 | `left` | Virar à esquerda relativamente à direção atual, se possível. |
| A5 | `atualizar_memória` | Atualizar o contador e o bit de desvio sem alterar a ação escolhida pelo Modelo 7A. |

## 3. Sistema de produções

Fase 1 — Ação base: primeiro aplicam-se as regras completas do Modelo 7A para determinar a ação base. A urgência continua a significar um fantasma normal a 3 casas ou menos; a interseção só é reconhecida na posição atual, com pelo menos três saídas válidas.

A ação base é escolhida pelas regras completas do Modelo 7A abaixo. As linhas da tabela produzem a ação base que será depois avaliada pelas regras dos três bits.

As regras consideram apenas saídas válidas da posição atual. `escolha_classe0(points_*)` escolhe a saída da classe indicada com mais pontos; em empate, prefere uma super pellet e depois segue frente, direita, esquerda, trás. `escolha_classe1(distance_ghost_*)` e `escolha_classe2(distance_ghost_*)` escolhem primeiro a saída com o fantasma mais distante; em empate, usam pontos, preferência por super pellet e a mesma ordem fixa.

| Prioridade | Condição | Ação base | Descrição |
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

Fase 2 — Memória: depois de determinada a ação base, aplicam-se as regras seguintes. Pellet_visível é verdadeira se existir comida em qualquer dos quatro raios até à primeira parede. Fantasma_normal_visível é verdadeiro se algum dos quatro sensores do modelo base detetar um fantasma normal. Interseção é verdadeira apenas na posição atual, com pelo menos três saídas válidas. O bit superior representa desvio_pendente; os dois bits inferiores representam contador. As prioridades desta tabela começam depois da ação base estar determinada.

| Prioridade | Condição | Ação final e atualização da memória | Descrição |
|---:|---|---|---|
| 1 | `nenhuma saída válida` | `não mover; manter memória` | A política base não escolhe ação sem saídas legais; os bits mantêm o estado atual. |
| 2 | `desvio_pendente ∧ interseção ∧ ação_base_7A = left` | `left; contador ← 00; desvio_pendente ← 0` | A ação base já escolheu esquerda na interseção; considerar o desvio cumprido, mesmo que a escolha resulte de comida ou fantasmas. |
| 3 | `desvio_pendente ∧ ¬pellet_visível ∧ ¬fantasma_normal_visível ∧ interseção ∧ left válida ∧ ação_base_7A ≠ left` | `left; contador ← 00; desvio_pendente ← 0` | Sem comida nem fantasma normal visíveis, forçar esquerda na interseção e limpar o desvio pendente. |
| 4 | `desvio_pendente ∧ pellet_visível ∧ ação_base_7A = front` | `front; contador ← 00; manter desvio_pendente = 1` | A comida mantém prioridade; avançar segundo a ação base e manter o desvio pendente. |
| 5 | `desvio_pendente ∧ pellet_visível ∧ ação_base_7A = right` | `right; contador ← 00; manter desvio_pendente = 1` | A comida mantém prioridade; virar à direita segundo a ação base e manter o desvio pendente. |
| 6 | `desvio_pendente ∧ pellet_visível ∧ ação_base_7A = behind` | `behind; contador ← 00; manter desvio_pendente = 1` | A comida mantém prioridade; inverter o rumo segundo a ação base e manter o desvio pendente. |
| 7 | `desvio_pendente ∧ pellet_visível ∧ ação_base_7A = left ∧ ¬interseção` | `left; contador ← 00; manter desvio_pendente = 1` | A comida mantém prioridade; virar à esquerda fora de uma interseção segundo a ação base e manter o desvio pendente. |
| 8 | `desvio_pendente ∧ ¬pellet_visível ∧ (fantasma_normal_visível ∨ ¬interseção ∨ ¬left válida) ∧ ação_base_7A = front` | `front; manter contador e desvio_pendente = 1` | Ainda não há uma oportunidade segura; continuar em frente pela ação base e manter a memória. |
| 9 | `desvio_pendente ∧ ¬pellet_visível ∧ (fantasma_normal_visível ∨ ¬interseção ∨ ¬left válida) ∧ ação_base_7A = right` | `right; manter contador e desvio_pendente = 1` | Ainda não há uma oportunidade segura; virar à direita pela ação base e manter a memória. |
| 10 | `desvio_pendente ∧ ¬pellet_visível ∧ (fantasma_normal_visível ∨ ¬interseção ∨ ¬left válida) ∧ ação_base_7A = behind` | `behind; manter contador e desvio_pendente = 1` | Ainda não há uma oportunidade segura; inverter o rumo pela ação base e manter a memória. |
| 11 | `desvio_pendente ∧ ¬pellet_visível ∧ (fantasma_normal_visível ∨ ¬interseção ∨ ¬left válida) ∧ ação_base_7A = left ∧ ¬interseção` | `left; manter contador e desvio_pendente = 1` | Ainda não há uma oportunidade segura; virar à esquerda fora de uma interseção pela ação base e manter a memória. |
| 12 | `¬desvio_pendente ∧ pellet_visível ∧ ação_base_7A = front` | `front; contador ← 00; desvio_pendente ← 0` | Seguir a ação base para manter a prioridade da comida e repor o contador; avançar. |
| 13 | `¬desvio_pendente ∧ pellet_visível ∧ ação_base_7A = right` | `right; contador ← 00; desvio_pendente ← 0` | Seguir a ação base para manter a prioridade da comida e repor o contador; virar à direita. |
| 14 | `¬desvio_pendente ∧ pellet_visível ∧ ação_base_7A = behind` | `behind; contador ← 00; desvio_pendente ← 0` | Seguir a ação base para manter a prioridade da comida e repor o contador; inverter o rumo. |
| 15 | `¬desvio_pendente ∧ pellet_visível ∧ ação_base_7A = left` | `left; contador ← 00; desvio_pendente ← 0` | Seguir a ação base para manter a prioridade da comida e repor o contador; virar à esquerda. |
| 16 | `¬desvio_pendente ∧ ¬pellet_visível ∧ ação_base_7A = right ∧ contador = 00` | `right; contador ← 01; manter desvio_pendente = 0` | Registar a primeira viragem à direita sem comida visível. |
| 17 | `¬desvio_pendente ∧ ¬pellet_visível ∧ ação_base_7A = right ∧ contador = 01` | `right; contador ← 10; manter desvio_pendente = 0` | Registar a segunda viragem à direita sem comida visível. |
| 18 | `¬desvio_pendente ∧ ¬pellet_visível ∧ ação_base_7A = right ∧ contador = 10` | `right; contador ← 11; desvio_pendente ← 1` | Registar a terceira viragem e ativar o desvio para a próxima oportunidade. |
| 19 | `¬desvio_pendente ∧ ¬pellet_visível ∧ ação_base_7A = right ∧ contador = 11` | `right; contador ← 11; desvio_pendente ← 1` | Recuperar um contador já no limite, mantendo a ação base e ativando o desvio. |
| 20 | `¬desvio_pendente ∧ ¬pellet_visível ∧ ação_base_7A = front ∧ contador ∈ {00, 01, 10, 11}` | `front; manter contador e desvio_pendente = 0` | Continuar em frente não aumenta nem repõe o contador enquanto não aparece comida. |
| 21 | `¬desvio_pendente ∧ ¬pellet_visível ∧ ação_base_7A = left ∧ contador ∈ {00, 01, 10, 11}` | `left; manter contador e desvio_pendente = 0` | Virar à esquerda não aumenta nem repõe o contador enquanto não aparece comida. |
| 22 | `¬desvio_pendente ∧ ¬pellet_visível ∧ ação_base_7A = behind ∧ contador ∈ {00, 01, 10, 11}` | `behind; manter contador e desvio_pendente = 0` | Inverter o rumo não aumenta nem repõe o contador enquanto não aparece comida. |

## Resultados obtidos

Avg score: 202.26

Std deviation: 80.8603264895709

Won games: 11 / 100

## Melhorias a fazer

[a preencher depois de testar no mapa original]

# Modelo 9 — Modelo 6 com alternância após três viragens à direita

## Âmbito

Este modelo parte do Modelo 6 e preserva as suas regras de procura de comida, aviso antecipado, fuga urgente e viragem preventiva em corredores perigosos. Acrescenta uma memória de três bits para reduzir ciclos de viragens à direita quando não há comida visível.

Quando o Modelo 6 escolhe virar à direita e não há pellets visíveis nos quatro eixos, o contador aumenta uma unidade. Ao chegar a `11` (três viragens à direita), o bit de desvio fica ativo. O Pac-Man mantém o comportamento do Modelo 6 até encontrar uma interseção onde possa virar à esquerda, desde que não haja comida nem fantasmas normais visíveis. Nessa oportunidade, vira à esquerda e limpa o bit.

A comida continua a ter prioridade: se uma pellet ficar visível, o contador é reposto a `00` e o Modelo 6 decide o movimento para a comida. Se o bit de desvio já estiver ativo, permanece ativo enquanto o Pac-Man segue a comida. O bit também permanece ativo quando ainda não existe uma oportunidade segura de virar à esquerda. Se o próprio Modelo 6 escolher virar à esquerda numa interseção, essa viragem satisfaz o desvio e limpa o bit.

A fuga a fantasmas mantém a prioridade do Modelo 6. O desvio não força uma saída à esquerda quando há um fantasma normal visível; nesses casos o Modelo 6 escolhe a ação. A interseção só é reconhecida na casa atual, quando existem pelo menos três saídas válidas. A perceção continua limitada aos quatro raios até à primeira parede: não vê através de paredes, depois de curvas ou interseções futuras.

## 1. Perce??es

| ID | Perce??o | Descri??o |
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
| P22 | `pellet_visível` | `True` se existir uma pellet normal ou super pellet em qualquer um dos quatro eixos, antes da primeira parede. |
| P23 | `fantasma_normal_visível` | `True` se existir um fantasma normal em qualquer um dos quatro eixos, antes da primeira parede. |
| P24 | `ação_base_6` | A ação que o Modelo 6 escolheria na posição atual, com as mesmas perceções de fantasmas, pellets e saídas válidas. |
| P25 | `contador_direita` | Valor dos dois bits inferiores da memória: número de viragens à direita acumuladas sem comida visível, de `00` a `11`. |
| P26 | `desvio_pendente` | Valor do bit superior da memória: `1` quando já foram acumuladas três viragens à direita e ainda falta executar uma viragem à esquerda. |

A visibilidade de pellets e fantasmas usa apenas os quatro eixos absolutos at? ? primeira parede, convertidos para as dire??es relativas ao rumo atual do Pac-Man.

## 1.1 Memória (3 bits)

O bit superior guarda o desvio pendente. Os dois bits inferiores contam viragens à direita:

| Bits | Significado |
|---|---|
| `000` | Contador em `00`; nenhum desvio pendente. |
| `001` | Uma viragem à direita acumulada; nenhum desvio pendente. |
| `010` | Duas viragens à direita acumuladas; nenhum desvio pendente. |
| `011` | O contador chegou a três; na mesma atualização, o bit superior também passa a `1`, produzindo `111`. |
| `100` | Desvio pendente ativo e contador reposto para `00` depois de aparecer comida. |
| `111` | Desvio pendente ativo; o contador fica em `11` até aparecer comida ou o desvio ser executado. |
| `101` e `110` | Estados não produzidos pelas regras deste modelo. |

O contador só aumenta quando não há comida visível e o Modelo 6 escolhe a ação relativa `right`. Quando uma pellet fica visível, os dois bits inferiores voltam a `00`, sem limpar um desvio já pendente. Se o contador chegar a `11`, o bit superior passa a `1` na mesma atualização. Enquanto o desvio estiver pendente, não se contam novas viragens à direita. Depois de executar a viragem à esquerda, os três bits voltam a `000`.

## 2. Ações

O modelo mantém as ações A1–A4 do Modelo 6:

| ID | Ação | Descrição |
|---|---|---|
| A1 | `front` | Continuar na direção atual, se possível. |
| A2 | `right` | Virar à direita relativamente à direção atual, se possível. |
| A3 | `behind` | Inverter a direção atual, se possível. |
| A4 | `left` | Virar à esquerda relativamente à direção atual, se possível. |
| A5 | `atualizar_memória` | Atualizar o contador e o bit de desvio sem alterar a ação escolhida pelo Modelo 6. |

## 3. Sistema de produções

Fase 1 — Ação base: primeiro aplicam-se as regras completas do Modelo 6 para determinar a ação base, incluindo escolha de comida segura, fuga urgente, aviso antecipado em interseções, escolha de saídas seguras e continuação em corredores.

A ação base é escolhida aplicando, por ordem, as produções completas do Modelo 6 apresentadas abaixo. Nos desempates por pontos, o Modelo 6 maximiza os pontos, prefere uma super pellet em caso de empate e usa a ordem relativa frente, direita, esquerda, trás. As linhas da tabela produzem a ação base que será depois avaliada pelas regras dos três bits.

| Prioridade | Condição | Ação base | Descrição |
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

Fase 2 — Memória: depois de determinada a ação base, aplicam-se as regras seguintes. Pellet_visível é verdadeira se existir comida em qualquer dos quatro raios até à primeira parede. Fantasma_normal_visível é verdadeiro se algum dos quatro sensores do modelo base detetar um fantasma normal. Interseção é verdadeira apenas na posição atual, com pelo menos três saídas válidas. O bit superior representa desvio_pendente; os dois bits inferiores representam contador. As prioridades desta tabela começam depois da ação base estar determinada.

| Prioridade | Condição | Ação final e atualização da memória | Descrição |
|---:|---|---|---|
| 1 | `nenhuma saída válida` | `não mover; manter memória` | A política base não escolhe ação sem saídas legais; os bits mantêm o estado atual. |
| 2 | `desvio_pendente ∧ interseção ∧ ação_base_6 = left` | `left; contador ← 00; desvio_pendente ← 0` | A ação base já escolheu esquerda na interseção; considerar o desvio cumprido, mesmo que a escolha resulte de comida ou fantasmas. |
| 3 | `desvio_pendente ∧ ¬pellet_visível ∧ ¬fantasma_normal_visível ∧ interseção ∧ left válida ∧ ação_base_6 ≠ left` | `left; contador ← 00; desvio_pendente ← 0` | Sem comida nem fantasma normal visíveis, forçar esquerda na interseção e limpar o desvio pendente. |
| 4 | `desvio_pendente ∧ pellet_visível ∧ ação_base_6 = front` | `front; contador ← 00; manter desvio_pendente = 1` | A comida mantém prioridade; avançar segundo a ação base e manter o desvio pendente. |
| 5 | `desvio_pendente ∧ pellet_visível ∧ ação_base_6 = right` | `right; contador ← 00; manter desvio_pendente = 1` | A comida mantém prioridade; virar à direita segundo a ação base e manter o desvio pendente. |
| 6 | `desvio_pendente ∧ pellet_visível ∧ ação_base_6 = behind` | `behind; contador ← 00; manter desvio_pendente = 1` | A comida mantém prioridade; inverter o rumo segundo a ação base e manter o desvio pendente. |
| 7 | `desvio_pendente ∧ pellet_visível ∧ ação_base_6 = left ∧ ¬interseção` | `left; contador ← 00; manter desvio_pendente = 1` | A comida mantém prioridade; virar à esquerda fora de uma interseção segundo a ação base e manter o desvio pendente. |
| 8 | `desvio_pendente ∧ ¬pellet_visível ∧ (fantasma_normal_visível ∨ ¬interseção ∨ ¬left válida) ∧ ação_base_6 = front` | `front; manter contador e desvio_pendente = 1` | Ainda não há uma oportunidade segura; continuar em frente pela ação base e manter a memória. |
| 9 | `desvio_pendente ∧ ¬pellet_visível ∧ (fantasma_normal_visível ∨ ¬interseção ∨ ¬left válida) ∧ ação_base_6 = right` | `right; manter contador e desvio_pendente = 1` | Ainda não há uma oportunidade segura; virar à direita pela ação base e manter a memória. |
| 10 | `desvio_pendente ∧ ¬pellet_visível ∧ (fantasma_normal_visível ∨ ¬interseção ∨ ¬left válida) ∧ ação_base_6 = behind` | `behind; manter contador e desvio_pendente = 1` | Ainda não há uma oportunidade segura; inverter o rumo pela ação base e manter a memória. |
| 11 | `desvio_pendente ∧ ¬pellet_visível ∧ (fantasma_normal_visível ∨ ¬interseção ∨ ¬left válida) ∧ ação_base_6 = left ∧ ¬interseção` | `left; manter contador e desvio_pendente = 1` | Ainda não há uma oportunidade segura; virar à esquerda fora de uma interseção pela ação base e manter a memória. |
| 12 | `¬desvio_pendente ∧ pellet_visível ∧ ação_base_6 = front` | `front; contador ← 00; desvio_pendente ← 0` | Seguir a ação base para manter a prioridade da comida e repor o contador; avançar. |
| 13 | `¬desvio_pendente ∧ pellet_visível ∧ ação_base_6 = right` | `right; contador ← 00; desvio_pendente ← 0` | Seguir a ação base para manter a prioridade da comida e repor o contador; virar à direita. |
| 14 | `¬desvio_pendente ∧ pellet_visível ∧ ação_base_6 = behind` | `behind; contador ← 00; desvio_pendente ← 0` | Seguir a ação base para manter a prioridade da comida e repor o contador; inverter o rumo. |
| 15 | `¬desvio_pendente ∧ pellet_visível ∧ ação_base_6 = left` | `left; contador ← 00; desvio_pendente ← 0` | Seguir a ação base para manter a prioridade da comida e repor o contador; virar à esquerda. |
| 16 | `¬desvio_pendente ∧ ¬pellet_visível ∧ ação_base_6 = right ∧ contador = 00` | `right; contador ← 01; manter desvio_pendente = 0` | Registar a primeira viragem à direita sem comida visível. |
| 17 | `¬desvio_pendente ∧ ¬pellet_visível ∧ ação_base_6 = right ∧ contador = 01` | `right; contador ← 10; manter desvio_pendente = 0` | Registar a segunda viragem à direita sem comida visível. |
| 18 | `¬desvio_pendente ∧ ¬pellet_visível ∧ ação_base_6 = right ∧ contador = 10` | `right; contador ← 11; desvio_pendente ← 1` | Registar a terceira viragem e ativar o desvio para a próxima oportunidade. |
| 19 | `¬desvio_pendente ∧ ¬pellet_visível ∧ ação_base_6 = right ∧ contador = 11` | `right; contador ← 11; desvio_pendente ← 1` | Recuperar um contador já no limite, mantendo a ação base e ativando o desvio. |
| 20 | `¬desvio_pendente ∧ ¬pellet_visível ∧ ação_base_6 = front ∧ contador ∈ {00, 01, 10, 11}` | `front; manter contador e desvio_pendente = 0` | Continuar em frente não aumenta nem repõe o contador enquanto não aparece comida. |
| 21 | `¬desvio_pendente ∧ ¬pellet_visível ∧ ação_base_6 = left ∧ contador ∈ {00, 01, 10, 11}` | `left; manter contador e desvio_pendente = 0` | Virar à esquerda não aumenta nem repõe o contador enquanto não aparece comida. |
| 22 | `¬desvio_pendente ∧ ¬pellet_visível ∧ ação_base_6 = behind ∧ contador ∈ {00, 01, 10, 11}` | `behind; manter contador e desvio_pendente = 0` | Inverter o rumo não aumenta nem repõe o contador enquanto não aparece comida. |

## Resultados obtidos

Avg score: 199.2

Std deviation: 79.05871235986582

Won games: 7 / 100
