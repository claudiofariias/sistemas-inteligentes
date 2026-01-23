# genetic_algorithm/mutation.py
# ------------------------------------------------------------------
# Módulo responsável pelos operadores de mutação.
# A mutação introduz diversidade genética na população, evitando que o
# algoritmo fique preso em mínimos locais (estagnação).
# ------------------------------------------------------------------

import random
from typing import List

def swap_mutation(route: List[int]) -> List[int]:
    """
    Realiza a Mutação por Troca (Swap Mutation).

    Este operador seleciona aleatoriamente duas posições distintas na rota
    e troca as cidades que ocupam essas posições.

    Características:
    - Introduz uma pequena perturbação na solução.
    - Afeta apenas as conexões (arestas) ligadas às duas cidades trocadas.
    - É útil para ajustes finos, mas pode ter dificuldade em "desentrelaçar" rotas complexas.

    Args:
        route (List[int]): A rota original (indivíduo) a ser mutada.

    Returns:
        List[int]: Uma nova rota (cópia) com as duas cidades trocadas.
    """
    n = len(route)
    # Seleciona dois índices aleatórios distintos
    i, j = random.sample(range(n), 2)
    
    r = route[:]
    # Realiza a troca (swap)
    r[i], r[j] = r[j], r[i]
    return r

def inversion_mutation(route: List[int]) -> List[int]:
    """
    Realiza a Mutação por Inversão (Inversion Mutation).

    Este operador seleciona um sub-segmento aleatório da rota e inverte
    a ordem das cidades dentro desse segmento.

    Características:
    - É equivalente a um movimento "2-opt" (técnica clássica para TSP).
    - Muito eficaz para remover cruzamentos de arestas no plano 2D.
    - Geralmente apresenta melhor desempenho que o swap para problemas geométricos.

    Args:
        route (List[int]): A rota original a ser mutada.

    Returns:
        List[int]: Uma nova rota (cópia) com o segmento invertido.
    """
    n = len(route)
    # Seleciona dois pontos de corte aleatórios e ordena para definir o intervalo [a, b]
    a, b = sorted(random.sample(range(n), 2))
    
    r = route[:]
    # Inverte o slice da lista compreendido entre a e b
    r[a:b+1] = reversed(r[a:b+1])
    return r