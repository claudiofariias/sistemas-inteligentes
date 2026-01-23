# second_algorithm/aco.py

import random
import time
from core.distance import euclidean_distance
from core.route_cost import route_cost

def run_aco(
    cities,
    n_ants=50,
    n_iterations=200,
    alpha=1.0,
    beta=5.0,
    evaporation_rate=0.5,
    seed=None
):
    if seed is not None:
        random.seed(seed)

    start_time = time.time()
    n_cities = len(cities)

    # Matriz de Distância
    distance_matrix = [[euclidean_distance(cities[i], cities[j]) for j in range(n_cities)] for i in range(n_cities)]
    
    # Matriz de Feromônio
    pheromone = [[1.0 for _ in range(n_cities)] for _ in range(n_cities)]
    
    # Heurística (1 / distância)
    heuristic = [[1.0 / (distance_matrix[i][j] + 1e-10) for j in range(n_cities)] for i in range(n_cities)]

    best_route = None
    best_cost = float("inf")
    
    history_best = []
    history_avg = []

    for iteration in range(n_iterations):
        all_routes = []
        all_costs = []

        for ant in range(n_ants):
            start_city = random.randint(0, n_cities - 1)
            route = [start_city]
            visited = set(route)

            while len(route) < n_cities:
                current_city = route[-1]
                probabilities = []
                candidates = []
                
                # Otimização: calcular probabilidades apenas para não visitados
                for city in range(n_cities):
                    if city not in visited:
                        candidates.append(city)
                        tau = pheromone[current_city][city] ** alpha
                        eta = heuristic[current_city][city] ** beta
                        probabilities.append(tau * eta)

                total = sum(probabilities)
                if total == 0:
                    next_city = random.choice([c for c in range(n_cities) if c not in visited])
                else:
                    probabilities = [p / total for p in probabilities]
                    # random.choices retorna lista, pegamos o primeiro
                    next_city = random.choices(candidates, weights=probabilities, k=1)[0]

                route.append(next_city)
                visited.add(next_city)

            cost = route_cost(route, cities)
            all_routes.append(route)
            all_costs.append(cost)

            if cost < best_cost:
                best_cost = cost
                best_route = route[:]

        # Coleta de estatísticas da iteração
        iter_best = min(all_costs)
        iter_avg = sum(all_costs) / len(all_costs)
        history_best.append(best_cost) # Geralmente plotamos o melhor global até o momento ou o da iteração. O melhor global é mais suave.
        history_avg.append(iter_avg)

        # Evaporação
        for i in range(n_cities):
            for j in range(n_cities):
                pheromone[i][j] *= (1 - evaporation_rate)

        # Depósito de Feromônio (Elitist strategy: reforça apenas as rotas da iteração)
        for route, cost in zip(all_routes, all_costs):
            deposit = 1.0 / cost
            for i in range(n_cities):
                a = route[i]
                b = route[(i + 1) % n_cities]
                pheromone[a][b] += deposit
                pheromone[b][a] += deposit

    exec_time = time.time() - start_time

    return {
        "best_route": best_route,
        "best_cost": best_cost,
        "history_best": history_best,
        "history_avg": history_avg,
        "exec_time": exec_time,
        "config": f"ants={n_ants}_alpha={alpha}_beta={beta}"
    }