#!/usr/bin/env python
# coding: utf-8

# In[19]:


#task-01
import random

def genetic_algorithm(init_population, hist_prices, generations=10, population_size=4, mutation_rate=0.05):
    def calculate_fitness(chromosome, price_changes, initial_capital=1000):
        capital = initial_capital
        trade_percent = chromosome['trade_size'] / 100
        stop_loss = chromosome['stop_loss'] / 100
        take_profit = chromosome['take_profit'] / 100
        
        for change in price_changes:
            trade_amount = capital * trade_percent
            if change >= take_profit:
                capital += trade_amount * take_profit
            elif change <= -stop_loss:
                capital -= trade_amount * stop_loss
            else:
                capital += trade_amount * change
        return capital - initial_capital

    def crossover(parent1, parent2):
        split = random.randint(1, len(parent1) - 1)
        keys = list(parent1.keys())
        child1 = {}
        child2 = {}
        for i in range(len(keys)):
            key = keys[i]
            if i < split:
                child1[key] = parent1[key]
                child2[key] = parent2[key]
            else:
                child1[key] = parent2[key]
                child2[key] = parent1[key]
        return child1, child2

    def mutate(chromosome):
        for key in chromosome:
            if random.random() < mutation_rate:
                chromosome[key] = max(1.0, min(99.0, chromosome[key] + random.uniform(-0.5, 0.5)))
                chromosome[key] = round(chromosome[key], 2)
        return chromosome

    population = [dict(individual) for individual in init_population]

    for _ in range(generations):
        fitness_scores = [calculate_fitness(individual, hist_prices) for individual in population]
        best_index = fitness_scores.index(max(fitness_scores))
        new_population = [population[best_index]]

        while len(new_population) < population_size:
            parent1, parent2 = random.choices(population, k=2)
            child1, child2 = crossover(parent1, parent2)
            new_population.append(mutate(child1))
            if len(new_population) < population_size:
                new_population.append(mutate(child2))

        population = new_population

    fitness_scores = [calculate_fitness(individual, hist_prices) for individual in population]
    best_index = fitness_scores.index(max(fitness_scores))
    return population[best_index], fitness_scores[best_index]


if __name__ == "__main__":
    population_size = 4
    initial_population = [
        {
            "stop_loss": random.randint(1, 100),
            "take_profit": random.randint(1, 100),
            "trade_size": random.randint(1, 100),
        }
        for _ in range(population_size)
    ]

    historical_prices = [-1.2, 3.4, -0.8, 2.1, -2.5, 1.7, -0.3, 5.8, -1.1, 3.5]
    generations = 10

    best_strategy, final_profit = genetic_algorithm(initial_population, historical_prices, generations)
    print("Optimized Strategy:")
    print(f"Stop Loss: {best_strategy['stop_loss']:.1f}, Take Profit: {best_strategy['take_profit']:.1f}, Trade Size: {best_strategy['trade_size']:.1f}")
    print(f"Final Profit: {final_profit:.1f}")


# In[ ]:





# In[20]:


#task-02
import random

def generate_initial_population(pop_size, precision=2):
    population = []
    for _ in range(pop_size):
        stop_loss = round(random.uniform(1, 99), precision)
        take_profit = round(random.uniform(1, 99), precision)
        trade_size = round(random.uniform(1, 99), precision)
        population.append({
            "stop_loss": stop_loss,
            "take_profit": take_profit,
            "trade_size": trade_size
        })
    return population

def uniform_crossover(parent1, parent2):
    child1, child2 = {}, {}

    for key in parent1:
        child1[key], child2[key] = (parent1[key], parent2[key]) if random.random() < 0.5 else (parent2[key], parent1[key])

    return child1, child2

def mutate(child, mutation_rate=0.05, precision=2):
    for key in child:
        if random.random() < mutation_rate:
            
            mutation_value = round(random.uniform(-0.5, 0.5), precision)
            child[key] = round(max(1.0, min(99.0, child[key] + mutation_value)), precision)
    return child

def two_point_crossover(parent1, parent2):
    point1 = random.randint(1, len(parent1) - 2)
    point2 = random.randint(point1 + 1, len(parent1) - 1)

    child1 = parent1[:point1] + parent2[point1:point2] + parent1[point2:]
    child2 = parent2[:point1] + parent1[point1:point2] + parent2[point2:]

    return child1, child2


def chromosome_to_string(chromosome):
    return f"{int(round(chromosome['stop_loss'] * 10)):02d}{int(round(chromosome['take_profit'] * 10)):02d}{int(round(chromosome['trade_size'] * 10)):02d}"

def string_to_chromosome(s):
    stop_loss = int(s[:2]) / 10
    take_profit = int(s[2:4]) / 10
    trade_size = int(s[4:6]) / 10
    return {'stop_loss': stop_loss, 'take_profit': take_profit, 'trade_size': trade_size}

def part2(initial_population):
    p1, p2 = random.sample(initial_population, 2)
    
    s1 = chromosome_to_string(p1)
    s2 = chromosome_to_string(p2)
    
    c1, c2 = two_point_crossover(s1, s2)
    
    return [string_to_chromosome(c1), string_to_chromosome(c2)]

if __name__ == "__main__":
    population_size = 4
    precision = 3  

    population = generate_initial_population(population_size, precision)

    offspring = part2(population)

    print("\nPart 2 - Two-point Crossover Result:")
    for i, child in enumerate(offspring, 1):
        sl = child['stop_loss']
        tp = child['take_profit']
        ts = child['trade_size']
        print(f"Child {i}: [Stop Loss: {sl:.{precision}f}, Take Profit: {tp:.{precision}f}, Trade Size: {ts:.{precision}f}]")


# In[ ]:




