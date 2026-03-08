import random

# ============================================================
# EXAMPLE 1: Function Optimization
# f(x) = -(x - 5)^2 + 25
# ============================================================

def fitness_function(x):
    """Objective function: f(x) = -(x - 5)^2 + 25"""
    return -(x - 5) ** 2 + 25

def evolution_strategies_1d(pop_size, generations, mu, sigma=0.5):
    """
    (mu, lambda) Evolution Strategy to maximize f(x) = -(x - 5)^2 + 25.
    """
    lam = pop_size

    # Step 1: Initialize a random population (real numbers between 0 and 10)
    population = [random.uniform(0, 10) for _ in range(lam)]

    print("\nInitial Population:")
    print(f"[{', '.join(f'{x:.2f}' for x in population)}]")

    # Step 2: Evaluate fitness
    fitness_values = [fitness_function(x) for x in population]

    print("\nFitness Values:")
    print(f"[{', '.join(f'{f:.2f}' for f in fitness_values)}]")
    print()

    # Evolution loop
    for gen in range(1, generations + 1):
        paired = list(zip(population, fitness_values))
        paired.sort(key=lambda p: p[1], reverse=True)
        parents = [ind for ind, _ in paired[:mu]]

        # Step 3: Generate offspring using mutation
        offspring = []
        for _ in range(lam):
            parent = random.choice(parents)
            child = parent + random.gauss(0, sigma)
            child = max(0, min(10, child))
            offspring.append(child)

        offspring_fitness = [fitness_function(x) for x in offspring]

        # Step 4: Select best for next generation
        population = offspring
        fitness_values = offspring_fitness

        # Step 5: Print best of each generation
        best_idx = fitness_values.index(max(fitness_values))
        print(f"Generation {gen:>2} Best: x = {population[best_idx]:.2f}  Fitness = {fitness_values[best_idx]:.2f}")

    best_index = fitness_values.index(max(fitness_values))
    best_x = population[best_index]
    best_fitness = fitness_values[best_index]

    print(f"\nBest Solution Found:")
    print(f"x = {best_x:.2f}")
    print(f"Fitness = {best_fitness:.2f}")


# ============================================================
# EXAMPLE 2: Engineering Parameter Optimization
# Car Engine Design — maximize fuel efficiency
# Variables: x1 = fuel injection rate,
#            x2 = air intake level,
#            x3 = combustion timing
# ============================================================

def engine_fitness(params):
    """
    Simulated fuel efficiency function for a car engine.

    Optimal parameters (hidden target):
      x1 = 3.0  (fuel injection rate)
      x2 = 6.0  (air intake level)
      x3 = 4.5  (combustion timing)

    Maximum fuel efficiency = 100 km/L (theoretical best)
    """
    x1, x2, x3 = params
    # Efficiency drops as parameters deviate from optimal values
    efficiency = 100 - 2 * (x1 - 3.0) ** 2 - 1.5 * (x2 - 6.0) ** 2 - 3 * (x3 - 4.5) ** 2
    return efficiency

def evolution_strategies_engine(pop_size, generations, mu, sigma=0.3):
    """
    (mu, lambda) Evolution Strategy to optimize car engine parameters.
    """
    lam = pop_size
    num_params = 3
    param_names = ["Fuel Injection Rate", "Air Intake Level", "Combustion Timing"]
    bounds = [(0, 6), (0, 12), (0, 9)]  # Bounds for each parameter

    # Step 1: Initialize random population of 3D solutions
    population = []
    for _ in range(lam):
        individual = [random.uniform(bounds[j][0], bounds[j][1]) for j in range(num_params)]
        population.append(individual)

    print("\nInitial Population:")
    for i, ind in enumerate(population):
        print(f"  Solution {i + 1}: [{ind[0]:.2f}, {ind[1]:.2f}, {ind[2]:.2f}]")

    # Step 2: Evaluate fitness
    fitness_values = [engine_fitness(ind) for ind in population]

    print("\nInitial Fitness Values (Fuel Efficiency in km/L):")
    for i, (ind, fit) in enumerate(zip(population, fitness_values)):
        print(f"  Solution {i + 1}: [{ind[0]:.2f}, {ind[1]:.2f}, {ind[2]:.2f}]  ->  {fit:.2f} km/L")
    print()

    # Evolution loop
    for gen in range(1, generations + 1):
        paired = list(zip(population, fitness_values))
        paired.sort(key=lambda p: p[1], reverse=True)
        parents = [ind for ind, _ in paired[:mu]]

        # Step 3: Generate offspring using mutation (add small random noise)
        offspring = []
        for _ in range(lam):
            parent = random.choice(parents)
            child = []
            for j in range(num_params):
                val = parent[j] + random.gauss(0, sigma)
                val = max(bounds[j][0], min(bounds[j][1], val))
                child.append(val)
            offspring.append(child)

        offspring_fitness = [engine_fitness(ind) for ind in offspring]

        # Step 4: Select best for next generation
        population = offspring
        fitness_values = offspring_fitness

        # Step 5: Print best of each generation
        best_idx = fitness_values.index(max(fitness_values))
        best = population[best_idx]
        print(f"Generation {gen:>2} Best: [{best[0]:.2f}, {best[1]:.2f}, {best[2]:.2f}]  "
              f"Efficiency = {fitness_values[best_idx]:.2f} km/L")

    # Final best solution
    best_index = fitness_values.index(max(fitness_values))
    best_solution = population[best_index]
    best_fitness = fitness_values[best_index]

    print(f"\nBest Engine Parameters Found:")
    for name, val in zip(param_names, best_solution):
        print(f"  {name}: {val:.2f}")
    print(f"\nBest Fuel Efficiency: {best_fitness:.2f} km/L")


def run_example_1():
    """Example 1: Function Optimization."""
    print("EXAMPLE 1: Function Optimization")
    print("Objective: Maximize f(x) = -(x - 5)^2 + 25")
    print("Population Size = 5, Generations = 20")
    print("-" * 60)
    evolution_strategies_1d(pop_size=5, generations=20, mu=2, sigma=0.5)


def run_example_2():
    """Example 2: Engineering Parameter Optimization."""
    print("EXAMPLE 2: Engineering Parameter Optimization")
    print("Objective: Optimize car engine parameters for maximum fuel efficiency")
    print("Variables: x1 = Fuel Injection Rate, x2 = Air Intake Level, x3 = Combustion Timing")
    print("Population Size = 10, Generations = 30")
    print("-" * 60)
    evolution_strategies_engine(pop_size=10, generations=30, mu=4, sigma=0.3)


def main():
    print("EVOLUTION STRATEGIES (ES) ALGORITHM")
    print("=" * 60)
    print("Choose an example to run:")
    print("  1 - Function Optimization: f(x) = -(x - 5)^2 + 25")
    print("  2 - Engineering Parameter Optimization (Car Engine)")
    print("=" * 60)

    choice = input("Enter your choice (1 or 2): ").strip()
    print()

    if choice == '1':
        run_example_1()
    elif choice == '2':
        run_example_2()
    else:
        print("Invalid choice. Please enter 1 or 2.")


if __name__ == "__main__":
    main()
