import random
from typing import List, Callable, Tuple

def tournament_selection(population: List[List[int]],
                         costs: List[float],
                         k: int = 3) -> List[int]:
    """
    Seleciona 1 indivíduo pelo torneio (minimização de custo).
    """
    idxs = random.sample(range(len(population)), k)
    best_idx = min(idxs, key=lambda i: costs[i])
    return population[best_idx][:]

def roulette_selection(population: List[List[int]],
                       costs: List[float],
                       epsilon: float = 1e-12) -> List[int]:
    """
    Seleção por roleta usando aptidão inversa ao custo:
    fitness = 1 / (cost + epsilon)
    """
    fitness = [1.0 / (c + epsilon) for c in costs]
    total = sum(fitness)
    r = random.random() * total

    acc = 0.0
    for i, f in enumerate(fitness):
        acc += f
        if acc >= r:
            return population[i][:]
    return population[-1][:]
