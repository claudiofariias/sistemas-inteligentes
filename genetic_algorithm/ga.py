import time
import random
from dataclasses import dataclass
from typing import Callable, Dict, List, Tuple, Optional

from core.route_cost import route_cost
from genetic_algorithm.population import initialize_population
from genetic_algorithm.elitism import apply_elitism

@dataclass
class GAConfig:
    pop_size: int = 200
    generations: int = 500
    crossover_rate: float = 0.9
    mutation_rate: float = 0.05
    elite_rate: float = 0.05
    tournament_k: int = 3
    seed: Optional[int] = None

def evaluate_population(population: List[List[int]], cities: List[dict]) -> List[float]:
    return [route_cost(ind, cities) for ind in population]

def run_ga(cities: List[dict],
           config: GAConfig,
           selection_fn: Callable[..., List[int]],
           crossover_fn: Callable[[List[int], List[int]], Tuple[List[int], List[int]]],
           mutation_fn: Callable[[List[int]], List[int]]) -> Dict:
    """
    Retorna um dicionário com:
    - best_route, best_cost
    - history_best, history_avg
    - exec_time
    """
    if config.seed is not None:
        random.seed(config.seed)

    n_cities = len(cities)
    population = initialize_population(config.pop_size, n_cities)

    history_best = []
    history_avg = []

    t0 = time.time()

    for gen in range(config.generations):
        costs = evaluate_population(population, cities)
        best_cost = min(costs)
        avg_cost = sum(costs) / len(costs)

        history_best.append(best_cost)
        history_avg.append(avg_cost)

        elites, _ = apply_elitism(population, costs, config.elite_rate)

        new_population = elites[:]

        while len(new_population) < config.pop_size:
            # Seleção (com suporte a torneio e roleta)
            # Torneio precisa de k; roleta ignora parâmetros extras se você não passar
            p1 = selection_fn(population, costs, **({"k": config.tournament_k} if "tournament" in selection_fn.__name__ else {}))
            p2 = selection_fn(population, costs, **({"k": config.tournament_k} if "tournament" in selection_fn.__name__ else {}))

            # Cruzamento
            if random.random() < config.crossover_rate:
                c1, c2 = crossover_fn(p1, p2)
            else:
                c1, c2 = p1[:], p2[:]

            # Mutação
            if random.random() < config.mutation_rate:
                c1 = mutation_fn(c1)
            if random.random() < config.mutation_rate:
                c2 = mutation_fn(c2)

            new_population.append(c1)
            if len(new_population) < config.pop_size:
                new_population.append(c2)

        population = new_population

    # Avaliação final
    final_costs = evaluate_population(population, cities)
    best_idx = min(range(len(population)), key=lambda i: final_costs[i])
    best_route = population[best_idx][:]
    best_cost = final_costs[best_idx]

    exec_time = time.time() - t0

    return {
        "best_route": best_route,
        "best_cost": best_cost,
        "history_best": history_best,
        "history_avg": history_avg,
        "exec_time": exec_time,
        "config": config,
        "n_cities": n_cities
    }
