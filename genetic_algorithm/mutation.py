import random
from typing import List

def swap_mutation(route: List[int]) -> List[int]:
    """
    Troca duas cidades.
    """
    n = len(route)
    i, j = random.sample(range(n), 2)
    r = route[:]
    r[i], r[j] = r[j], r[i]
    return r

def inversion_mutation(route: List[int]) -> List[int]:
    """
    Inverte um segmento.
    """
    n = len(route)
    a, b = sorted(random.sample(range(n), 2))
    r = route[:]
    r[a:b+1] = reversed(r[a:b+1])
    return r
