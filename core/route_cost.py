# core/route_cost.py
# ------------------------------------------------------------------
# Módulo responsável pela avaliação de soluções (indivíduos).
# Contém a Função de Aptidão (Fitness Function) principal do projeto.
# ------------------------------------------------------------------

from core.distance import euclidean_distance

def route_cost(route, cities):
    """
    Calcula o custo total (distância percorrida) de uma rota específica.
    Esta função atua como a 'Fitness Function' inversa: quanto menor o custo, melhor a solução.

    A função percorre a sequência de cidades e soma as distâncias entre elas,
    incluindo o retorno da última cidade para a primeira (fechando o ciclo).

    Args:
        route (list[int]): Lista ordenada contendo os índices das cidades visitadas.
                           Exemplo: [0, 5, 2, 8, 1, ...]
        cities (list[dict]): Lista completa contendo os dados (id, x, y) de todas as cidades.
                             Geralmente obtida via `tsp_reader.read_tsp`.

    Returns:
        float: A distância total acumulada do percurso completo (ciclo Hamiltoniano).
    """
    total_distance = 0.0
    num_cities = len(route)

    for i in range(num_cities):
        # Obtém a cidade atual na sequência
        city_a = cities[route[i]]
        
        # Obtém a próxima cidade. 
        # O uso de modulo (%) garante que, ao chegar no último índice, 
        # o próximo seja o índice 0, fechando o ciclo do caixeiro.
        city_b = cities[route[(i + 1) % num_cities]]
        
        total_distance += euclidean_distance(city_a, city_b)

    return total_distance