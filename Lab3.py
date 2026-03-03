#!/usr/bin/env python
# coding: utf-8

# In[24]:


#task1
import math
import random

def calculate_strength(value):
    return math.log2(value + 1) + (value / 10)

def calculate_utility(max_value, min_value):
    random_sign = (-1) ** random.randint(0, 1)
    random_offset = random_sign * random.randint(1, 10) / 10
    return (calculate_strength(max_value) - calculate_strength(min_value) + random_offset)

def minimax(depth, maximizing_player, alpha, beta, max_value, min_value, max_depth=5):
    if depth == max_depth:
        return calculate_utility(max_value, min_value)
    
    if maximizing_player:
        best_value = -math.inf
        for _ in range(2):  
            value = minimax(depth + 1, False, alpha, beta, max_value, min_value, max_depth)
            best_value = max(best_value, value)
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return best_value
    else:
        best_value = math.inf
        for _ in range(2): 
            value = minimax(depth + 1, True, alpha, beta, max_value, min_value, max_depth)
            best_value = min(best_value, value)
            beta = min(beta, value)
            if alpha >= beta:
                break
        return best_value

def simulate_games(starting_player, carlsen_strength, caruana_strength, num_games=4):
    results = []
    for game_num in range(num_games):
        is_carlsen_max = (starting_player == 0 and game_num % 2 == 0) or (starting_player == 1 and game_num % 2 == 1)
        max_value = carlsen_strength if is_carlsen_max else caruana_strength
        min_value = caruana_strength if is_carlsen_max else carlsen_strength

        utility = minimax(0, True, -math.inf, math.inf, max_value, min_value)
        if utility > 0:
            winner = "Magnus Carlsen"
        elif utility < 0:
            winner = "Fabiano Caruana"
        else:
            winner = "Draw"
        results.append((winner, utility))
    
    carlsen_wins = sum(1 for result in results if result[0] == "Magnus Carlsen")
    caruana_wins = sum(1 for result in results if result[0] == "Fabiano Caruana")
    draws = sum(1 for result in results if result[0] == "Draw")
    
    overall_winner = "Magnus Carlsen" if carlsen_wins > caruana_wins else "Fabiano Caruana" if caruana_wins > carlsen_wins else "Draw"
    
 
    print("Game Results:")
    for i, (winner, utility) in enumerate(results, 1):
        print(f"Game {i}: Winner: {winner}, Utility Value: {utility:.2f}")
    print("\nOverall Summary:")
    print(f"Magnus Carlsen Wins: {carlsen_wins}")
    print(f"Fabiano Caruana Wins: {caruana_wins}")
    print(f"Draws: {draws}")
    print(f"Overall Winner: {overall_winner}")

if __name__ == "__main__":
    starting_player = int(input("Enter the starting player for game 1 (0 for Carlsen, 1 for Caruana): "))
    carlsen_strength = float(input("Enter the base strength for Magnus Carlsen: "))
    caruana_strength = float(input("Enter the base strength for Fabiano Caruana: "))
    simulate_games(starting_player, carlsen_strength, caruana_strength)


# In[ ]:





# In[ ]:





# In[25]:


#task2

import math
import random

def calculate_strength(x):
    return math.log2(x + 1) + x / 10

def calculate_utility(max_value, min_value):
    random_component = ((-1) ** random.randint(0, 1)) * random.randint(1, 10) / 10
    return calculate_strength(max_value) - calculate_strength(min_value) + random_component

def minimax(depth, is_maximizing, alpha, beta, max_value, min_value, max_depth=5):
    if depth == max_depth:
        return calculate_utility(max_value, min_value)
    
    if is_maximizing:
        best_value = -float('inf')
        for _ in range(2): 
            value = minimax(depth + 1, False, alpha, beta, max_value, min_value, max_depth)
            best_value = max(best_value, value)
            alpha = max(alpha, best_value)
            if beta <= alpha:
                break
        return best_value
    else:
        best_value = float('inf')
        for _ in range(2):  
            value = minimax(depth + 1, True, alpha, beta, max_value, min_value, max_depth)
            best_value = min(best_value, value)
            beta = min(beta, best_value)
            if beta <= alpha:
                break
        return best_value

def mind_control_minimax(depth, is_maximizing, alpha, beta, max_value, min_value, max_depth=5):
    if depth == max_depth:
        return calculate_utility(max_value, min_value)
    
    if is_maximizing:
        best_value = -float('inf')
        for _ in range(2):  
            value = mind_control_minimax(depth + 1, False, alpha, beta, max_value, min_value, max_depth)
            best_value = max(best_value, value)
            alpha = max(alpha, best_value)
            if beta <= alpha:
                break
        return best_value
    else:
        best_value = float('inf')
        for _ in range(2):
            value = mind_control_minimax(depth + 1, True, alpha, beta, max_value, min_value, max_depth)
            best_value = min(best_value, value)
            beta = min(beta, best_value)
            if beta <= alpha:
                break
        return best_value

def run_simulation():
    # Gather input values
    first_player = int(input("Enter who goes first (0 for Light, 1 for L): "))
    mind_control_cost = float(input("Enter the cost of using Mind Control: "))
    light_base_strength = float(input("Enter base strength for Light: "))
    l_base_strength = float(input("Enter base strength for L: "))
    
    if first_player == 0:
        max_value, min_value = light_base_strength, l_base_strength
    else:
        max_value, min_value = l_base_strength, light_base_strength
    
    value_without_mc = minimax(0, True, -float('inf'), float('inf'), max_value, min_value)
    value_with_mc = mind_control_minimax(0, True, -float('inf'), float('inf'), max_value, min_value)
    value_with_mc_cost = value_with_mc - mind_control_cost
    
    print(f"Minimax value without Mind Control: {value_without_mc:.2f}")
    print(f"Minimax value with Mind Control: {value_with_mc:.2f}")
    print(f"Minimax value with Mind Control after cost: {value_with_mc_cost:.2f}")
    
    if value_without_mc > 0 and value_with_mc_cost <= value_without_mc:
        print("Light should NOT use Mind Control as the position is already winning.")
    elif value_without_mc <= 0 and value_with_mc_cost > 0:
        print("Light should use Mind Control.")
    else:
        print("Light should NOT use Mind Control as the position is losing either way.")

if __name__ == "__main__":
    run_simulation()


# In[ ]:




