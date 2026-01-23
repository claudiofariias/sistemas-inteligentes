# second_algorithm/__init__.py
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
    evaporation_rate=0.5
):
    """
    Ant Colony Optimization (ACO) para o Problema do Caixeiro Viajante.

    Retorno:
    {
        "best_route": list[int],
        "best_cost": float,
        "exec_time": float
    }
    """

    start_time = time.time()
    n_cities = len(cities)

    # -----------------------------
    # MATRIZ DE DISTÂNCIA
    # -----------------------------
    distance_matrix = [
        [
            euclidean_distance(cities[i], cities[j])
            for j in range(n_cities)
        ]
        for i in range(n_cities)
    ]

    # -----------------------------
    # FEROMÔNIO INICIAL
    # -----------------------------
    pheromone = [
        [1.0 for _ in range(n_cities)]
        for _ in range(n_cities)
    ]

    # -----------------------------
    # HEURÍSTICA (1 / distância)
    # -----------------------------
    heuristic = [
        [
            1.0 / (distance_matrix[i][j] + 1e-10)
            for j in range(n_cities)
        ]
        for i in range(n_cities)
    ]

    best_route = None
    best_cost = float("inf")

    # -----------------------------
    # LOOP PRINCIPAL DO ACO
    # -----------------------------
    for _ in range(n_iterations):
        all_routes = []
        all_costs = []

        for _ in range(n_ants):
            start_city = random.randint(0, n_cities - 1)
            route = [start_city]
            visited = set(route)

            while len(route) < n_cities:
                current_city = route[-1]
                probabilities = []

                for city in range(n_cities):
                    if city in visited:
                        probabilities.append(0.0)
                    else:
                        tau = pheromone[current_city][city] ** alpha
                        eta = heuristic[current_city][city] ** beta
                        probabilities.append(tau * eta)

                total = sum(probabilities)
                if total == 0:
                    next_city = random.choice(
                        [c for c in range(n_cities) if c not in visited]
                    )
                else:
                    probabilities = [p / total for p in probabilities]
                    next_city = random.choices(
                        range(n_cities), weights=probabilities, k=1
                    )[0]

                route.append(next_city)
                visited.add(next_city)

            cost = route_cost(route, cities)

            all_routes.append(route)
            all_costs.append(cost)

            if cost < best_cost:
                best_cost = cost
                best_route = route[:]

        # -----------------------------
        # EVAPORAÇÃO DO FEROMÔNIO
        # -----------------------------
        for i in range(n_cities):
            for j in range(n_cities):
                pheromone[i][j] *= (1 - evaporation_rate)

        # -----------------------------
        # DEPÓSITO DE FEROMÔNIO
        # -----------------------------
        for route, cost in zip(all_routes, all_costs):
            for i in range(n_cities):
                a = route[i]
                b = route[(i + 1) % n_cities]
                pheromone[a][b] += 1.0 / cost
                pheromone[b][a] += 1.0 / cost

    exec_time = time.time() - start_time

    return {
        "best_route": best_route,
        "best_cost": best_cost,
        "exec_time": exec_time
    }
