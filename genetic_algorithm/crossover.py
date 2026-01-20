import random
from typing import List, Tuple

def ox_crossover(parent1: List[int], parent2: List[int]) -> Tuple[List[int], List[int]]:
    """
    Order Crossover (OX) para permutação.
    """
    n = len(parent1)
    a, b = sorted(random.sample(range(n), 2))

    def make_child(p1, p2):
        child = [-1] * n
        child[a:b+1] = p1[a:b+1]
        fill = [gene for gene in p2 if gene not in child]
        j = 0
        for i in range(n):
            if child[i] == -1:
                child[i] = fill[j]
                j += 1
        return child

    return make_child(parent1, parent2), make_child(parent2, parent1)

def pmx_crossover(parent1: List[int], parent2: List[int]) -> Tuple[List[int], List[int]]:
    """
    Partially Mapped Crossover (PMX) para permutação.
    """
    n = len(parent1)
    a, b = sorted(random.sample(range(n), 2))

    def make_child(p1, p2):
        child = [-1] * n
        child[a:b+1] = p1[a:b+1]

        mapping = {p2[i]: p1[i] for i in range(a, b+1)}

        for i in range(a, b+1):
            gene = p2[i]
            if gene not in child:
                pos = i
                while True:
                    mapped = mapping.get(gene, None)
                    if mapped is None:
                        break
                    gene = mapped
                    pos = p2.index(gene)
                    if child[pos] == -1:
                        break
                child[pos] = p2[i]

        for i in range(n):
            if child[i] == -1:
                child[i] = p2[i]
        return child

    return make_child(parent1, parent2), make_child(parent2, parent1)
