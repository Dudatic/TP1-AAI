import game_engine

def ghost_up(game_state, range=4):
    pacman = game_state['pacman']
        
    visibility = 1
    while(visibility <= range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] - visibility < 0 or game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and not ghost['scared'] and ghost['y'] == pacman['y'] - visibility and ghost['x'] == pacman['x']:
                    return True
                    
            visibility += 1
    return False

def ghost_down(game_state, range=4):
    pacman = game_state['pacman']
    
    visibility = 1
    while(visibility <= range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] + visibility >= game_state['grid_size'][1] or game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and not ghost['scared'] and ghost['y'] == pacman['y'] + visibility and ghost['x'] == pacman['x']:
                    return True

            visibility += 1
    return False

def ghost_left(game_state, range=4):
    pacman = game_state['pacman']
    
    visibility = 1
    while(visibility <= range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] - visibility < 0 or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and not ghost['scared'] and ghost['y'] == pacman['y']  and ghost['x'] == pacman['x']- visibility:
                    return True
            visibility += 1
    return False

def ghost_right(game_state, range=4):
    pacman = game_state['pacman']
    
    visibility = 1
    while(visibility <= range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] + visibility >= game_state['grid_size'][0] or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and not ghost['scared'] and ghost['y'] == pacman['y']  and ghost['x'] == pacman['x'] + visibility:
                    return True
            visibility += 1
    return False


def dot_up(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] - visibility < 0 or game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']-visibility][pacman['x']] == game_engine.DOT or game_state['grid'][pacman['y']-visibility][pacman['x']] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False
    
def dot_down(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] + visibility >= game_state['grid_size'][1] or game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']+visibility][pacman['x']] == game_engine.DOT or game_state['grid'][pacman['y']+visibility][pacman['x']] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False


    
def dot_left(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] - visibility < 0 or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.DOT or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False
    
    
def dot_right(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] + visibility >= game_state['grid_size'][0] or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.DOT or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False

def _count_pellets_in_direction(game_state, direction):
    """Count dots and power pellets equally up to a wall or map edge."""
    pacman = game_state['pacman']
    grid = game_state['grid']
    dx, dy = {
        'up': (0, -1),
        'down': (0, 1),
        'left': (-1, 0),
        'right': (1, 0),
    }[direction]

    x, y = pacman['x'], pacman['y']
    pellet_count = 0
    while True:
        x += dx
        y += dy
        if y < 0 or y >= len(grid) or x < 0 or x >= len(grid[y]):
            break
        if grid[y][x] == game_engine.WALL:
            break
        if grid[y][x] in (game_engine.DOT, game_engine.POWER_PELLET):
            pellet_count += 1
    return pellet_count


def count_pellets_up(game_state):
    return _count_pellets_in_direction(game_state, 'up')


def count_pellets_down(game_state):
    return _count_pellets_in_direction(game_state, 'down')


def count_pellets_left(game_state):
    return _count_pellets_in_direction(game_state, 'left')


def count_pellets_right(game_state):
    return _count_pellets_in_direction(game_state, 'right')


def ghost_frightened_up(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] - visibility < 0 or game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y'] - visibility and ghost['x'] == pacman['x']:
                    return True
            visibility += 1
    return False

def ghost_frightened_down(game_state, range=1):
    pacman = game_state['pacman']
        
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] + visibility >= game_state['grid_size'][1] or game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y'] + visibility and ghost['x'] == pacman['x']:
                    return True

            visibility += 1
    return False

def ghost_frightened_left(game_state, range=1):
    pacman = game_state['pacman']
    
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] - visibility < 0 or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y']  and ghost['x'] == pacman['x']- visibility:
                    return True
            visibility += 1
    return False

def ghost_frightened_right(game_state, range=1):
    pacman = game_state['pacman']
        
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] + visibility >= game_state['grid_size'][0] or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y']  and ghost['x'] == pacman['x'] + visibility:
                    return True
            visibility += 1
    return False



def wall_up(game_state):
    pacman = game_state['pacman']
    
    if pacman['y'] == 0 or game_state['grid'][pacman['y'] - 1][pacman['x']] == game_engine.WALL:
        return True
    return False

def wall_down(game_state):
    pacman = game_state['pacman']
    
    if pacman['y'] == game_state['grid_size'][1]-1 or game_state['grid'][pacman['y'] + 1][pacman['x']] == game_engine.WALL:
        return True
    return False

def wall_left(game_state):
    pacman = game_state['pacman']
    
    if pacman['x'] == 0 or game_state['grid'][pacman['y']][pacman['x'] - 1] == game_engine.WALL:
        return True
    return False

def wall_right(game_state):
    pacman = game_state['pacman']
    
    if pacman['x'] == game_state['grid_size'][0]-1 or game_state['grid'][pacman['y']][pacman['x'] + 1] == game_engine.WALL:
        return True
    return False


_COMPASS_DIRECTIONS = ('up', 'right', 'down', 'left')
_RELATIVE_OFFSETS = {'front': 0, 'right': 1, 'behind': 2, 'left': 3}


def relative_to_absolute_direction(game_state, relative_direction):
    """Convert front/right/behind/left to a grid direction from current heading."""
    heading = game_state['pacman']['direction']
    if heading not in _COMPASS_DIRECTIONS:
        heading = 'right'
    index = _COMPASS_DIRECTIONS.index(heading)
    offset = _RELATIVE_OFFSETS[relative_direction]
    return _COMPASS_DIRECTIONS[(index + offset) % len(_COMPASS_DIRECTIONS)]


def relative_direction_order():
    # Prefer turns over reversing when the current path is blocked.
    return ('front', 'right', 'left', 'behind')


def ghost_relative(game_state, relative_direction, range=4):
    absolute_direction = relative_to_absolute_direction(game_state, relative_direction)
    sensors = {
        'up': ghost_up,
        'right': ghost_right,
        'down': ghost_down,
        'left': ghost_left,
    }
    return sensors[absolute_direction](game_state, range=range)


def wall_relative(game_state, relative_direction):
    absolute_direction = relative_to_absolute_direction(game_state, relative_direction)
    sensors = {
        'up': wall_up,
        'right': wall_right,
        'down': wall_down,
        'left': wall_left,
    }
    return sensors[absolute_direction](game_state)


def count_pellets_relative(game_state, relative_direction):
    absolute_direction = relative_to_absolute_direction(game_state, relative_direction)
    counters = {
        'up': count_pellets_up,
        'right': count_pellets_right,
        'down': count_pellets_down,
        'left': count_pellets_left,
    }
    return counters[absolute_direction](game_state)


def score_pellets_in_direction(game_state, direction):
    """Return (points, power pellet count) up to a wall or map edge."""
    pacman = game_state['pacman']
    grid = game_state['grid']
    dx, dy = {
        'up': (0, -1),
        'down': (0, 1),
        'left': (-1, 0),
        'right': (1, 0),
    }[direction]

    x, y = pacman['x'], pacman['y']
    points = 0
    power_pellet_count = 0
    while True:
        x += dx
        y += dy
        if y < 0 or y >= len(grid) or x < 0 or x >= len(grid[y]):
            break
        tile = grid[y][x]
        if tile == game_engine.WALL:
            break
        if tile == game_engine.DOT:
            points += game_engine.DOT_SCORE
        elif tile == game_engine.POWER_PELLET:
            points += game_engine.POWER_PELLET_SCORE
            power_pellet_count += 1
    return points, power_pellet_count


def score_pellets_relative(game_state, relative_direction):
    absolute_direction = relative_to_absolute_direction(game_state, relative_direction)
    return score_pellets_in_direction(game_state, absolute_direction)


def ghost_distance_in_direction(game_state, direction):
    """Return nearest normal ghost distance before a wall, or None if unseen."""
    pacman = game_state['pacman']
    grid = game_state['grid']
    dx, dy = {
        'up': (0, -1),
        'down': (0, 1),
        'left': (-1, 0),
        'right': (1, 0),
    }[direction]

    for distance in range(1, max(game_state['grid_size']) + 1):
        x = pacman['x'] + dx * distance
        y = pacman['y'] + dy * distance
        if y < 0 or y >= len(grid) or x < 0 or x >= len(grid[y]):
            break
        if grid[y][x] == game_engine.WALL:
            break
        if any(
            ghost['alive'] and not ghost['scared']
            and ghost['x'] == x and ghost['y'] == y
            for ghost in game_state['ghosts']
        ):
            return distance
    return None


def ghost_distance_relative(game_state, relative_direction):
    absolute_direction = relative_to_absolute_direction(game_state, relative_direction)
    return ghost_distance_in_direction(game_state, absolute_direction)


def distance_to_next_intersection_or_dead_end(game_state, relative_direction):
    """Return (steps, ends_in_dead_end) along a corridor from this position."""
    pacman = game_state['pacman']
    grid = game_state['grid']
    grid_size = game_state['grid_size']
    direction = relative_to_absolute_direction(game_state, relative_direction)
    previous = (pacman['x'], pacman['y'])
    current = game_engine.compute_new_pos(previous, direction)

    current_x, current_y = current
    if (
        current_x < 0 or current_x >= grid_size[0]
        or current_y < 0 or current_y >= grid_size[1]
        or grid[current_y][current_x] == game_engine.WALL
    ):
        return 0, False

    distance = 1
    visited = set()
    while distance <= grid_size[0] * grid_size[1]:
        if current in visited:
            return distance, False
        visited.add(current)

        exits = game_engine.get_valid_directions(current, grid, grid_size)
        onward_positions = [
            game_engine.compute_new_pos(current, exit_direction)
            for exit_direction in exits
            if game_engine.compute_new_pos(current, exit_direction) != previous
        ]
        if len(onward_positions) == 0:
            return distance, True
        if len(onward_positions) > 1:
            return distance, False

        previous, current = current, onward_positions[0]
        distance += 1

    return distance, False
