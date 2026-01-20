from typing import List, Tuple

def apply_elitism(population: List[List[int]],
                  costs: List[float],
                  elite_rate: float) -> Tuple[List[List[int]], List[float]]:
    """
    Retorna (elite_population, elite_costs) com os melhores indivíduos.
    elite_rate em [0,1].
    """
    if elite_rate <= 0:
        return [], []
    n_elite = max(1, int(len(population) * elite_rate))
    idx_sorted = sorted(range(len(population)), key=lambda i: costs[i])
    elite_idx = idx_sorted[:n_elite]
    elites = [population[i][:] for i in elite_idx]
    elite_costs = [costs[i] for i in elite_idx]
    return elites, elite_costs
