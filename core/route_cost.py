# core/route_cost.py
from core.distance import euclidean_distance

def route_cost(route, cities):
    """
    route: lista de índices das cidades (ex: [0, 3, 2, 1])
    cities: lista de cidades retornada pelo read_tsp
    """
    total_distance = 0.0
    num_cities = len(route)

    for i in range(num_cities):
        city_a = cities[route[i]]
        city_b = cities[route[(i + 1) % num_cities]]  # retorno ao início
        total_distance += euclidean_distance(city_a, city_b)

    return total_distance

