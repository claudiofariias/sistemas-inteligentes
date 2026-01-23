# genetic_algorithm/selection.py
# ------------------------------------------------------------------
# Módulo responsável pelos operadores de seleção do Algoritmo Genético.
# Define estratégias para escolher os indivíduos que irão se reproduzir,
# privilegiando aqueles com melhor aptidão (menor custo).
# ------------------------------------------------------------------

import random
from typing import List, Callable, Tuple

def tournament_selection(population: List[List[int]],
                         costs: List[float],
                         k: int = 3) -> List[int]:
    """
    Realiza a Seleção por Torneio (Tournament Selection).

    Neste método, 'k' indivíduos são escolhidos aleatoriamente da população
    e competem entre si. O indivíduo com o menor custo (melhor aptidão)
    vence o torneio e é selecionado para reprodução.

    A pressão seletiva pode ser ajustada alterando o valor de 'k':
    valores maiores aumentam a chance de selecionar apenas os melhores.

    Args:
        population (List[List[int]]): A população atual de rotas.
        costs (List[float]): Lista contendo o custo (distância) de cada rota correspondente.
        k (int, optional): O tamanho do torneio (número de competidores). Padrão é 3.

    Returns:
        List[int]: Uma cópia da rota vencedora do torneio.
    """
    # Amostra k índices aleatórios da população
    idxs = random.sample(range(len(population)), k)
    
    # Encontra o índice que possui o menor custo dentre os amostrados
    best_idx = min(idxs, key=lambda i: costs[i])
    
    # Retorna uma cópia da rota vencedora para evitar referências compartilhadas
    return population[best_idx][:]

def roulette_selection(population: List[List[int]],
                       costs: List[float],
                       epsilon: float = 1e-12) -> List[int]:
    """
    Realiza a Seleção por Roleta (Roulette Wheel / Fitness Proportionate Selection).

    A probabilidade de um indivíduo ser selecionado é proporcional à sua aptidão.
    Como o Problema do Caixeiro Viajante é de MINIMIZAÇÃO (menor distância é melhor),
    a aptidão (fitness) é calculada como o inverso do custo:
        fitness = 1 / (custo + epsilon)

    Args:
        population (List[List[int]]): A população atual de rotas.
        costs (List[float]): Lista contendo o custo de cada rota.
        epsilon (float, optional): Um valor pequeno para evitar divisão por zero 
                                   caso o custo seja 0. Padrão é 1e-12.

    Returns:
        List[int]: Uma cópia da rota selecionada pela roleta.
    """
    # Transforma custo (minimização) em fitness (maximização)
    fitness = [1.0 / (c + epsilon) for c in costs]
    
    total = sum(fitness)
    
    # Sorteia um valor entre 0 e a soma total das aptidões
    r = random.random() * total

    acc = 0.0
    for i, f in enumerate(fitness):
        acc += f
        # Se o acumulado ultrapassar o valor sorteado, este é o escolhido
        if acc >= r:
            return population[i][:]
            
    # Fallback de segurança (raramente atingido devido a precisão flutuante)
    return population[-1][:]