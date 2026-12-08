import game_engine
import pygame
import pacman_perceptions
import random
import numpy as np

def keyboard_controller(game_state):
    direction = None
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_state['running'] = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                direction = 'up'
            elif event.key == pygame.K_DOWN:
                direction = 'down'
            elif event.key == pygame.K_LEFT:
                direction = 'left'
            elif event.key == pygame.K_RIGHT:
                direction = 'right'
                
    pacman = game_state['pacman']
    grid = game_state['grid']
    grid_size = game_state['grid_size']
    
    if (direction is None and not game_engine.PACMAN_CONTINUOUS_MOTION) or direction in game_engine.get_valid_directions((pacman['x'],pacman['y']), grid, grid_size):
        pacman['previous_direction'] = pacman['direction']
        pacman['direction'] = direction
            
    elif direction is not None and direction not in game_engine.get_valid_directions((pacman['x'],pacman['y']), grid, grid_size):
        #pacman['previous_direction'] = pacman['direction']
        pacman['next_direction'] = direction
        
    elif direction is None and game_engine.PACMAN_CONTINUOUS_MOTION and pacman['next_direction'] in game_engine.get_valid_directions((pacman['x'],pacman['y']), grid, grid_size):
        pacman['previous_direction'] = pacman['direction']

        pacman['direction'] = pacman['next_direction']
        pacman['next_direction'] = None
        
def random_walk(agent, game_state):
    grid = game_state['grid']
    grid_size = game_state['grid_size']
    directions = game_engine.get_valid_directions((agent['x'],agent['y']), grid, grid_size)
    if len(directions)>1 and agent['direction'] is not None and game_engine.opposite_direction(agent['direction']) in directions:
        directions.remove(game_engine.opposite_direction(agent['direction']))

    agent['direction'] = random.choice(directions)
    

def stationary_agent(ghost, game_state):
    pass
    
#ACTIONS
def up(game_state):
    game_engine.set_pacman_direction(game_state,'up')
    
def down(game_state):
    game_engine.set_pacman_direction(game_state,'down')
    
def left(game_state):
    game_engine.set_pacman_direction(game_state,'left')
    
def right(game_state):
    game_engine.set_pacman_direction(game_state,'right')


def relative_direction_order():
    return pacman_perceptions.relative_direction_order()


MODEL_1_DIRECTION_PRIORITY = ('front', 'left', 'right', 'behind')


def set_pacman_relative_direction(game_state, relative_direction):
    absolute_direction = pacman_perceptions.relative_to_absolute_direction(
        game_state, relative_direction
    )
    game_engine.set_pacman_direction(game_state, absolute_direction)


def _choose_relative_ghost_escape(game_state, valid, ghosts, direction_priority=None):
    """Choose a legal direction without a sensed normal ghost, if possible."""
    if not any(ghosts.values()) or not valid:
        return None

    priority = direction_priority or relative_direction_order()
    for relative_direction in priority:
        absolute_direction = pacman_perceptions.relative_to_absolute_direction(
            game_state, relative_direction
        )
        if absolute_direction in valid and not ghosts[relative_direction]:
            return absolute_direction

    # If every legal direction has a sensed ghost, keep the choice deterministic.
    for relative_direction in priority:
        absolute_direction = pacman_perceptions.relative_to_absolute_direction(
            game_state, relative_direction
        )
        if absolute_direction in valid:
            return absolute_direction
    return None


def _choose_relative_direction_by_score(game_state, candidates):
    """Maximize pellet points, then prefer routes containing a power pellet."""
    values = {
        relative: pacman_perceptions.score_pellets_relative(game_state, relative)
        for relative in candidates
    }
    best_score = max(points for points, _ in values.values())
    tied = [
        relative for relative, (points, _) in values.items()
        if points == best_score
    ]
    tied_with_power_pellet = [
        relative for relative in tied if values[relative][1] > 0
    ]
    if tied_with_power_pellet:
        tied = tied_with_power_pellet

    return next(
        relative for relative in relative_direction_order()
        if relative in tied
    )


def pacman_model_1(game_state):
    """Model 1: evade normal ghosts using directions relative to Pac-Man."""
    pacman = game_state['pacman']
    valid = game_engine.get_valid_directions(
        (pacman['x'], pacman['y']), game_state['grid'], game_state['grid_size']
    )
    if not valid:
        return

    ghosts = {
        relative: pacman_perceptions.ghost_relative(game_state, relative, range=4)
        for relative in relative_direction_order()
    }
    walls = {
        relative: pacman_perceptions.wall_relative(game_state, relative)
        for relative in relative_direction_order()
    }

    # Relative versions of the ghost-avoidance productions.
    rules = [
        (ghosts['front'] and walls['behind'] and walls['right'], 'left'),
        (ghosts['front'] and walls['behind'] and walls['left'], 'right'),
        (ghosts['front'] and walls['behind'], 'left'),
        (ghosts['front'], 'behind'),
        (ghosts['behind'] and walls['front'] and walls['right'], 'left'),
        (ghosts['behind'] and walls['front'] and walls['left'], 'right'),
        (ghosts['behind'] and walls['front'], 'left'),
        (ghosts['behind'], 'front'),
        (ghosts['left'] and walls['right'] and walls['behind'], 'front'),
        (ghosts['left'] and walls['right'] and walls['front'], 'behind'),
        (ghosts['left'] and walls['right'], 'front'),
        (ghosts['left'], 'right'),
        (ghosts['right'] and walls['left'] and walls['behind'], 'front'),
        (ghosts['right'] and walls['left'] and walls['front'], 'behind'),
        (ghosts['right'] and walls['left'], 'front'),
        (ghosts['right'], 'left'),
    ]
    for condition, relative_action in rules:
        absolute_action = pacman_perceptions.relative_to_absolute_direction(
            game_state, relative_action
        )
        if condition and absolute_action in valid:
            game_engine.set_pacman_direction(game_state, absolute_action)
            return

    escape_direction = _choose_relative_ghost_escape(
        game_state, valid, ghosts, MODEL_1_DIRECTION_PRIORITY
    )
    if escape_direction is not None:
        game_engine.set_pacman_direction(game_state, escape_direction)
    elif pacman['direction'] in valid:
        game_engine.set_pacman_direction(game_state, pacman['direction'])
    else:
        for relative_direction in MODEL_1_DIRECTION_PRIORITY:
            absolute_direction = pacman_perceptions.relative_to_absolute_direction(
                game_state, relative_direction
            )
            if absolute_direction in valid:
                game_engine.set_pacman_direction(game_state, absolute_direction)
                return


def pacman_model_2(game_state):
    """Model 2: evade normal ghosts, then seek the richest relative corridor."""
    pacman = game_state['pacman']
    valid = game_engine.get_valid_directions(
        (pacman['x'], pacman['y']), game_state['grid'], game_state['grid_size']
    )
    if not valid:
        return

    ghosts = {
        relative: pacman_perceptions.ghost_relative(game_state, relative, range=4)
        for relative in relative_direction_order()
    }
    walls = {
        relative: pacman_perceptions.wall_relative(game_state, relative)
        for relative in relative_direction_order()
    }

    # Model 2 keeps its own relative ghost-avoidance productions.
    ghost_rules = [
        (ghosts['front'] and walls['behind'] and walls['right'], 'left'),
        (ghosts['front'] and walls['behind'] and walls['left'], 'right'),
        (ghosts['front'] and walls['behind'], 'left'),
        (ghosts['front'], 'behind'),
        (ghosts['behind'] and walls['front'] and walls['right'], 'left'),
        (ghosts['behind'] and walls['front'] and walls['left'], 'right'),
        (ghosts['behind'] and walls['front'], 'left'),
        (ghosts['behind'], 'front'),
        (ghosts['left'] and walls['right'] and walls['behind'], 'front'),
        (ghosts['left'] and walls['right'] and walls['front'], 'behind'),
        (ghosts['left'] and walls['right'], 'front'),
        (ghosts['left'], 'right'),
        (ghosts['right'] and walls['left'] and walls['behind'], 'front'),
        (ghosts['right'] and walls['left'] and walls['front'], 'behind'),
        (ghosts['right'] and walls['left'], 'front'),
        (ghosts['right'], 'left'),
    ]
    for condition, relative_action in ghost_rules:
        absolute_action = pacman_perceptions.relative_to_absolute_direction(
            game_state, relative_action
        )
        if condition and absolute_action in valid:
            game_engine.set_pacman_direction(game_state, absolute_action)
            return

    escape_direction = _choose_relative_ghost_escape(game_state, valid, ghosts)
    if escape_direction is not None:
        game_engine.set_pacman_direction(game_state, escape_direction)
        return

    if len(valid) < 3:
        front_direction = pacman_perceptions.relative_to_absolute_direction(
            game_state, 'front'
        )
        if front_direction in valid:
            set_pacman_relative_direction(game_state, 'front')
        else:
            for relative_direction in relative_direction_order():
                absolute_direction = pacman_perceptions.relative_to_absolute_direction(
                    game_state, relative_direction
                )
                if absolute_direction in valid:
                    set_pacman_relative_direction(game_state, relative_direction)
                    return
        return

    relative_valid = [
        relative for relative in relative_direction_order()
        if pacman_perceptions.relative_to_absolute_direction(game_state, relative) in valid
    ]
    pellets_by_relative = {
        relative: pacman_perceptions.count_pellets_relative(game_state, relative)
        for relative in relative_valid
    }
    most_pellets = max(pellets_by_relative.values())
    chosen_relative = next(
        relative for relative in relative_direction_order()
        if relative in pellets_by_relative and pellets_by_relative[relative] == most_pellets
    )
    set_pacman_relative_direction(game_state, chosen_relative)


def pacman_model_3(game_state):
    """Model 3: seek pellets on safe exits at intersections, even under pursuit."""
    pacman = game_state['pacman']
    valid = game_engine.get_valid_directions(
        (pacman['x'], pacman['y']), game_state['grid'], game_state['grid_size']
    )
    if not valid:
        return

    ghosts = {
        relative: pacman_perceptions.ghost_relative(game_state, relative, range=4)
        for relative in relative_direction_order()
    }
    walls = {
        relative: pacman_perceptions.wall_relative(game_state, relative)
        for relative in relative_direction_order()
    }

    # During a pursuit, prefer food only on a legal exit with no sensed ghost.
    if any(ghosts.values()) and len(valid) >= 3:
        safe_food_directions = [
            relative for relative in relative_direction_order()
            if pacman_perceptions.relative_to_absolute_direction(
                game_state, relative
            ) in valid
            and not ghosts[relative]
            and pacman_perceptions.count_pellets_relative(game_state, relative) > 0
        ]
        if safe_food_directions:
            pellets_by_relative = {
                relative: pacman_perceptions.count_pellets_relative(game_state, relative)
                for relative in safe_food_directions
            }
            most_pellets = max(pellets_by_relative.values())
            chosen_relative = next(
                relative for relative in relative_direction_order()
                if relative in pellets_by_relative
                and pellets_by_relative[relative] == most_pellets
            )
            set_pacman_relative_direction(game_state, chosen_relative)
            return

    # If there is no safe food choice, apply Model 2's ghost-avoidance rules.
    ghost_rules = [
        (ghosts['front'] and walls['behind'] and walls['right'], 'left'),
        (ghosts['front'] and walls['behind'] and walls['left'], 'right'),
        (ghosts['front'] and walls['behind'], 'left'),
        (ghosts['front'], 'behind'),
        (ghosts['behind'] and walls['front'] and walls['right'], 'left'),
        (ghosts['behind'] and walls['front'] and walls['left'], 'right'),
        (ghosts['behind'] and walls['front'], 'left'),
        (ghosts['behind'], 'front'),
        (ghosts['left'] and walls['right'] and walls['behind'], 'front'),
        (ghosts['left'] and walls['right'] and walls['front'], 'behind'),
        (ghosts['left'] and walls['right'], 'front'),
        (ghosts['left'], 'right'),
        (ghosts['right'] and walls['left'] and walls['behind'], 'front'),
        (ghosts['right'] and walls['left'] and walls['front'], 'behind'),
        (ghosts['right'] and walls['left'], 'front'),
        (ghosts['right'], 'left'),
    ]
    for condition, relative_action in ghost_rules:
        absolute_action = pacman_perceptions.relative_to_absolute_direction(
            game_state, relative_action
        )
        if condition and absolute_action in valid:
            game_engine.set_pacman_direction(game_state, absolute_action)
            return

    escape_direction = _choose_relative_ghost_escape(game_state, valid, ghosts)
    if escape_direction is not None:
        game_engine.set_pacman_direction(game_state, escape_direction)
        return

    if len(valid) < 3:
        front_direction = pacman_perceptions.relative_to_absolute_direction(
            game_state, 'front'
        )
        if front_direction in valid:
            set_pacman_relative_direction(game_state, 'front')
        else:
            for relative_direction in relative_direction_order():
                absolute_direction = pacman_perceptions.relative_to_absolute_direction(
                    game_state, relative_direction
                )
                if absolute_direction in valid:
                    set_pacman_relative_direction(game_state, relative_direction)
                    return
        return

    relative_valid = [
        relative for relative in relative_direction_order()
        if pacman_perceptions.relative_to_absolute_direction(game_state, relative) in valid
    ]
    pellets_by_relative = {
        relative: pacman_perceptions.count_pellets_relative(game_state, relative)
        for relative in relative_valid
    }
    most_pellets = max(pellets_by_relative.values())
    chosen_relative = next(
        relative for relative in relative_direction_order()
        if relative in pellets_by_relative and pellets_by_relative[relative] == most_pellets
    )
    set_pacman_relative_direction(game_state, chosen_relative)


def pacman_model_4(game_state):
    """Model 4: maximize pellet points, preferring power pellets on ties."""
    pacman = game_state['pacman']
    valid = game_engine.get_valid_directions(
        (pacman['x'], pacman['y']), game_state['grid'], game_state['grid_size']
    )
    if not valid:
        return

    ghosts = {
        relative: pacman_perceptions.ghost_relative(game_state, relative, range=4)
        for relative in relative_direction_order()
    }
    walls = {
        relative: pacman_perceptions.wall_relative(game_state, relative)
        for relative in relative_direction_order()
    }

    # Like Model 3, seek food during a pursuit only on safe exits at intersections.
    if any(ghosts.values()) and len(valid) >= 3:
        safe_food_directions = [
            relative for relative in relative_direction_order()
            if pacman_perceptions.relative_to_absolute_direction(
                game_state, relative
            ) in valid
            and not ghosts[relative]
            and pacman_perceptions.score_pellets_relative(
                game_state, relative
            )[0] > 0
        ]
        if safe_food_directions:
            chosen_relative = _choose_relative_direction_by_score(
                game_state, safe_food_directions
            )
            set_pacman_relative_direction(game_state, chosen_relative)
            return

    # If there is no safe food choice, apply Model 3's ghost-avoidance rules.
    ghost_rules = [
        (ghosts['front'] and walls['behind'] and walls['right'], 'left'),
        (ghosts['front'] and walls['behind'] and walls['left'], 'right'),
        (ghosts['front'] and walls['behind'], 'left'),
        (ghosts['front'], 'behind'),
        (ghosts['behind'] and walls['front'] and walls['right'], 'left'),
        (ghosts['behind'] and walls['front'] and walls['left'], 'right'),
        (ghosts['behind'] and walls['front'], 'left'),
        (ghosts['behind'], 'front'),
        (ghosts['left'] and walls['right'] and walls['behind'], 'front'),
        (ghosts['left'] and walls['right'] and walls['front'], 'behind'),
        (ghosts['left'] and walls['right'], 'front'),
        (ghosts['left'], 'right'),
        (ghosts['right'] and walls['left'] and walls['behind'], 'front'),
        (ghosts['right'] and walls['left'] and walls['front'], 'behind'),
        (ghosts['right'] and walls['left'], 'front'),
        (ghosts['right'], 'left'),
    ]
    for condition, relative_action in ghost_rules:
        absolute_action = pacman_perceptions.relative_to_absolute_direction(
            game_state, relative_action
        )
        if condition and absolute_action in valid:
            game_engine.set_pacman_direction(game_state, absolute_action)
            return

    escape_direction = _choose_relative_ghost_escape(game_state, valid, ghosts)
    if escape_direction is not None:
        game_engine.set_pacman_direction(game_state, escape_direction)
        return

    if len(valid) < 3:
        front_direction = pacman_perceptions.relative_to_absolute_direction(
            game_state, 'front'
        )
        if front_direction in valid:
            set_pacman_relative_direction(game_state, 'front')
        else:
            for relative_direction in relative_direction_order():
                absolute_direction = pacman_perceptions.relative_to_absolute_direction(
                    game_state, relative_direction
                )
                if absolute_direction in valid:
                    set_pacman_relative_direction(game_state, relative_direction)
                    return
        return

    relative_valid = [
        relative for relative in relative_direction_order()
        if pacman_perceptions.relative_to_absolute_direction(game_state, relative) in valid
    ]
    chosen_relative = _choose_relative_direction_by_score(game_state, relative_valid)
    set_pacman_relative_direction(game_state, chosen_relative)


##---TP1---
PACMAN_MODEL_IN_USE = 4


PACMAN_MODELS = {
    1: pacman_model_1,
    2: pacman_model_2,
    3: pacman_model_3,
    4: pacman_model_4,
}


def pacman_reactive_agent(game_state):
    """Run the selected numbered Pac-Man model."""
    policy = PACMAN_MODELS.get(PACMAN_MODEL_IN_USE)
    if policy is None:
        raise ValueError(f"Pac-Man model {PACMAN_MODEL_IN_USE} is not registered")
    policy(game_state)


def blinky_agent(ghost, game_state):
    #moves towards pacman
    pacman = game_state['pacman']
    grid = game_state['grid']
    grid_size = game_state['grid_size']


    directions = game_engine.get_valid_directions((ghost['x'],ghost['y']), grid, grid_size)    
    op = game_engine.opposite_direction(ghost['direction'])
    if len(directions)>1 and op in directions:    
        directions.remove(op)
    
    curr_pos = (ghost['x'],ghost['y'])
    best_pos = game_engine.compute_new_pos(curr_pos, directions[0])
    best_dist = game_engine.manhattan_distance(best_pos, (pacman['x'],pacman['y']))
    best_dir = directions[0]
    
    for dir in directions:
        cand_pos = game_engine.compute_new_pos(curr_pos, dir)
        cand_dist = game_engine.manhattan_distance(cand_pos, (pacman['x'],pacman['y']))
        
        if cand_dist < best_dist:
            best_dist = cand_dist
            best_pos = cand_pos
            best_dir = dir
    ghost['direction'] = best_dir
    
    
def pinky_agent(ghost, game_state):
    #moves to 4 cells in front of pacman
    pacman = game_state['pacman']
    grid = game_state['grid']
    grid_size = game_state['grid_size']

    target_pos = game_engine.compute_new_pos((pacman['x'],pacman['y']), pacman['direction'], 4)

    directions = game_engine.get_valid_directions((ghost['x'],ghost['y']), grid, grid_size)    
    op = game_engine.opposite_direction(ghost['direction'])
    if len(directions)>1 and op in directions:    
        directions.remove(op)
    
    curr_pos = (ghost['x'],ghost['y'])
    best_pos = game_engine.compute_new_pos(curr_pos, directions[0])
    best_dist = game_engine.manhattan_distance(best_pos, target_pos)
    best_dir = directions[0]
    
    for dir in directions:
        cand_pos = game_engine.compute_new_pos(curr_pos, dir)
        cand_dist = game_engine.manhattan_distance(cand_pos, target_pos)
        
        if cand_dist < best_dist:
            best_dist = cand_dist
            best_pos = cand_pos
            best_dir = dir
    ghost['direction'] = best_dir

    
def inky_agent(ghost, game_state):
    random_walk(ghost, game_state)
    
def clyde_agent(ghost, game_state):
    #moves towards pacman if far, otherwise moves randomly
    pacman = game_state['pacman']
    dist = game_engine.manhattan_distance((ghost['x'],ghost['y']), (pacman['x'],pacman['y']))
    if dist > 5:
        blinky_agent(ghost, game_state)
    else:
        random_walk(ghost, game_state)
    


def run_away_from_pacman(ghost, game_state):
    pacman = game_state['pacman']
    grid = game_state['grid']
    grid_size = game_state['grid_size']


    directions = game_engine.get_valid_directions((ghost['x'],ghost['y']), grid, grid_size)    
    op = game_engine.opposite_direction(ghost['direction'])
    if len(directions)>1 and op in directions:    
        directions.remove(op)
        
    curr_pos = (ghost['x'],ghost['y'])
    best_pos = game_engine.compute_new_pos(curr_pos, directions[0])
    best_dist = game_engine.manhattan_distance(best_pos, (pacman['x'],pacman['y']))
    best_dir = directions[0]
    
    for dir in directions:
        cand_pos = game_engine.compute_new_pos(curr_pos, dir)
        cand_dist = game_engine.manhattan_distance(cand_pos, (pacman['x'],pacman['y']))
        
        if cand_dist > best_dist:
            best_dist = cand_dist
            best_pos = cand_pos
            best_dir = dir
    ghost['direction'] = best_dir
    
    


def get_neighbours(s, valid_positions):
    valid_neighbours = []
    xs, ys = valid_positions[s]
    for x in (xs-1, xs, xs+1):
        for y in (ys-1, ys, ys+1):
            if (x, y) in valid_positions:
                valid_neighbours.append(valid_positions.index((x,y)))
    return valid_neighbours
            

    
    
