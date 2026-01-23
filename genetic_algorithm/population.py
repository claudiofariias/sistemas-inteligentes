# genetic_algorithm/population.py
# ------------------------------------------------------------------
# Módulo responsável pela inicialização da população do Algoritmo Genético.
# Define como os indivíduos (soluções candidatas) são criados no início
# do processo evolutivo, garantindo aleatoriedade e validade das rotas.
# ------------------------------------------------------------------

import random
from typing import List

def create_random_route(n_cities: int) -> List[int]:
    """
    Gera uma única solução aleatória (indivíduo) para o problema.
    
    A solução é representada como uma permutação dos índices das cidades,
    garantindo que cada cidade seja visitada exatamente uma vez.
    
    Args:
        n_cities (int): O número total de cidades na instância do problema.
        
    Returns:
        List[int]: Uma lista contendo uma permutação aleatória de 0 a n_cities-1.
                   Exemplo: [0, 4, 2, 1, 3] para n_cities=5.
    """
    # Cria uma lista ordenada [0, 1, 2, ..., n-1]
    route = list(range(n_cities))
    
    # Embaralha a lista in-place para criar uma permutação aleatória
    random.shuffle(route)
    return route

def initialize_population(pop_size: int, n_cities: int) -> List[List[int]]:
    """
    Cria a população inicial completa para o Algoritmo Genético.
    
    Gera 'pop_size' indivíduos aleatórios independentes. Uma população inicial
    com boa diversidade é crucial para evitar convergência prematura.
    
    Args:
        pop_size (int): O número de indivíduos (rotas) a serem criados.
        n_cities (int): O número de cidades do problema.
        
    Returns:
        List[List[int]]: Uma lista contendo 'pop_size' rotas, onde cada rota
                         é uma lista de inteiros permutados.
    """
    return [create_random_route(n_cities) for _ in range(pop_size)]