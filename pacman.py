import game_engine
import agents
import numpy as np
import random

if __name__ == "__main__":
    #ghost order: 'Blinky', 'Pinky', 'Inky', 'Clyde'

    #---Test---
    '''
    pacman_policy = agents.keyboard_controller #use the arrow keys to control pacman
    ghost_policies = [agents.random_walk for _ in range(4)] 
    frightened_ghost_policies = [agents.random_walk for _ in range(4)]
    game_engine.main(pacman_policy, ghost_policies, frightened_ghost_policies, map_file='maps/originalClassic.txt')
    '''
    #---TP1---
    scores = np.zeros(100)
    won_games = 0
    for i in range(100):
        random.seed(i+1)
        pacman_policy = agents.pacman_reactive_agent    
        ghost_policies = [agents.blinky_agent, agents.pinky_agent, agents.inky_agent, agents.clyde_agent] 
        frightened_ghost_policies = [agents.run_away_from_pacman for _ in range(4)]
        score, won = game_engine.main(
            pacman_policy,
            ghost_policies,
            frightened_ghost_policies,
            map_file='maps/originalClassic.txt',
            return_won=True,
        )
        scores[i] = score
        won_games += int(won)

    print()
    print("RESULTADOS:")
    print("Average score:", np.mean(scores))
    print("Standard deviation:", np.std(scores))
    print(f"Won games: {won_games} / {len(scores)}")
