# genetic_algorithm/ga.py
# ------------------------------------------------------------------
# Módulo principal do Algoritmo Genético (AG).
# Orquestra todo o processo evolutivo: inicialização, avaliação,
# seleção, cruzamento, mutação e substituição de gerações.
# ------------------------------------------------------------------

import time
import random
from dataclasses import dataclass
from typing import Callable, Dict, List, Tuple, Optional

from core.route_cost import route_cost
from genetic_algorithm.population import initialize_population
from genetic_algorithm.elitism import apply_elitism

@dataclass
class GAConfig:
    """
    Classe de configuração para armazenar os hiperparâmetros do AG.
    Centraliza os ajustes do experimento.

    Attributes:
        pop_size (int): Tamanho da população (número de indivíduos).
        generations (int): Critério de parada (número máximo de iterações).
        crossover_rate (float): Probabilidade de ocorrer cruzamento (0.0 a 1.0).
        mutation_rate (float): Probabilidade de ocorrer mutação em um filho (0.0 a 1.0).
        elite_rate (float): Porcentagem da população preservada via elitismo.
        tournament_k (int): Tamanho do torneio (apenas se usar seleção por torneio).
        seed (int, optional): Semente aleatória para reprodutibilidade.
    """
    pop_size: int = 200
    generations: int = 500
    crossover_rate: float = 0.9
    mutation_rate: float = 0.05
    elite_rate: float = 0.05
    tournament_k: int = 3
    seed: Optional[int] = None

def evaluate_population(population: List[List[int]], cities: List[dict]) -> List[float]:
    """
    Calcula o custo (aptidão inversa) de todos os indivíduos da população.

    Args:
        population (List[List[int]]): Lista de rotas (indivíduos).
        cities (List[dict]): Dados das cidades para cálculo de distância.

    Returns:
        List[float]: Lista contendo o custo total de cada rota na mesma ordem.
    """
    return [route_cost(ind, cities) for ind in population]

def run_ga(cities: List[dict],
           config: GAConfig,
           selection_fn: Callable[..., List[int]],
           crossover_fn: Callable[[List[int], List[int]], Tuple[List[int], List[int]]],
           mutation_fn: Callable[[List[int]], List[int]]) -> Dict:
    """
    Executa o Algoritmo Genético para resolver o Problema do Caixeiro Viajante.

    Fluxo de Execução:
    1. Inicializa a população aleatoriamente.
    2. Avalia a aptidão (custo) de cada indivíduo.
    3. Preserva a elite (melhores indivíduos).
    4. Gera novos indivíduos através de Seleção -> Cruzamento -> Mutação.
    5. Repete o processo até atingir o número máximo de gerações.

    Args:
        cities (List[dict]): Lista de cidades (o problema a ser resolvido).
        config (GAConfig): Objeto contendo os parâmetros de execução.
        selection_fn (Callable): Função de seleção (ex: tournament_selection).
        crossover_fn (Callable): Função de cruzamento (ex: ox_crossover).
        mutation_fn (Callable): Função de mutação (ex: inversion_mutation).

    Returns:
        Dict: Um dicionário contendo os resultados e estatísticas da execução:
            - "best_route": A melhor rota encontrada.
            - "best_cost": O custo da melhor rota.
            - "history_best": Lista com o melhor custo de cada geração (convergência).
            - "history_avg": Lista com o custo médio de cada geração.
            - "exec_time": Tempo total de execução em segundos.
    """
    # Define a semente para garantir resultados reproduzíveis, se fornecida
    if config.seed is not None:
        random.seed(config.seed)

    n_cities = len(cities)
    
    # 1. População Inicial
    population = initialize_population(config.pop_size, n_cities)

    history_best = []
    history_avg = []

    t0 = time.time()

    # Loop principal das gerações
    for gen in range(config.generations):
        # 2. Avaliação (Fitness)
        costs = evaluate_population(population, cities)
        
        # Coleta estatísticas da geração atual
        best_cost = min(costs)
        avg_cost = sum(costs) / len(costs)

        history_best.append(best_cost)
        history_avg.append(avg_cost)

        # 3. Elitismo (Preservação dos melhores)
        elites, _ = apply_elitism(population, costs, config.elite_rate)

        # A nova população começa com a elite
        new_population = elites[:]

        # 4. Reprodução (preenche o restante da população)
        while len(new_population) < config.pop_size:
            # Seleção dos Pais
            # O código abaixo verifica dinamicamente se a função precisa do parâmetro 'k' (torneio)
            kwargs = {}
            if "tournament" in selection_fn.__name__:
                kwargs["k"] = config.tournament_k
            
            p1 = selection_fn(population, costs, **kwargs)
            p2 = selection_fn(population, costs, **kwargs)

            # Cruzamento (Crossover)
            if random.random() < config.crossover_rate:
                c1, c2 = crossover_fn(p1, p2)
            else:
                # Se não houver cruzamento, os filhos são clones dos pais
                c1, c2 = p1[:], p2[:]

            # Mutação
            if random.random() < config.mutation_rate:
                c1 = mutation_fn(c1)
            if random.random() < config.mutation_rate:
                c2 = mutation_fn(c2)

            # Adiciona os filhos à nova população
            new_population.append(c1)
            if len(new_population) < config.pop_size:
                new_population.append(c2)

        # Atualiza a população para a próxima geração
        population = new_population

    # Avaliação Final (pós-loop) para garantir o retorno da melhor solução encontrada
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