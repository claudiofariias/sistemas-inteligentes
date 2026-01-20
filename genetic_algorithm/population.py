import random
from typing import List

def create_random_route(n_cities: int) -> List[int]:
    route = list(range(n_cities))
    random.shuffle(route)
    return route

def initialize_population(pop_size: int, n_cities: int) -> List[List[int]]:
    return [create_random_route(n_cities) for _ in range(pop_size)]
