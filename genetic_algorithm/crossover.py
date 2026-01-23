# genetic_algorithm/crossover.py
# ------------------------------------------------------------------
# Módulo responsável pelos operadores de cruzamento (recombinação).
# Contém algoritmos específicos para problemas de permutação (como o PCV),
# garantindo que os filhos gerados sejam rotas válidas (sem duplicatas).
# ------------------------------------------------------------------

import random
from typing import List, Tuple

def ox_crossover(parent1: List[int], parent2: List[int]) -> Tuple[List[int], List[int]]:
    """
    Realiza o Order Crossover (OX1).

    Este operador constrói filhos preservando a ordem relativa dos genes de um pai
    e preenchendo as lacunas com os genes do outro pai na ordem em que aparecem.
    É excelente para o TSP pois preserva sub-rotas (adjacências).

    Mecanismo:
    1. Seleciona-se um sub-segmento aleatório do Pai 1 e copia para o Filho.
    2. As posições restantes são preenchidas com os genes do Pai 2,
       excluindo aqueles que já estão no Filho, mantendo a ordem original do Pai 2.

    Args:
        parent1 (List[int]): A rota do primeiro pai.
        parent2 (List[int]): A rota do segundo pai.

    Returns:
        Tuple[List[int], List[int]]: Uma tupla contendo os dois filhos gerados.
    """
    n = len(parent1)
    # Escolhe dois pontos de corte aleatórios
    a, b = sorted(random.sample(range(n), 2))

    def make_child(p1, p2):
        # Inicializa o filho com marcadores vazios (-1)
        child = [-1] * n
        
        # Copia o segmento do primeiro pai (herança de sub-rota)
        child[a:b+1] = p1[a:b+1]
        
        # Prepara a lista de preenchimento usando os genes do segundo pai
        # que ainda não estão presentes no filho (preservando a ordem de p2)
        fill = [gene for gene in p2 if gene not in child]
        
        # Preenche as posições vazias
        j = 0
        for i in range(n):
            if child[i] == -1:
                child[i] = fill[j]
                j += 1
        return child

    # Retorna dois filhos, alternando quem é o "pai base" do segmento
    return make_child(parent1, parent2), make_child(parent2, parent1)

def pmx_crossover(parent1: List[int], parent2: List[int]) -> Tuple[List[int], List[int]]:
    """
    Realiza o Partially Mapped Crossover (PMX).

    Este operador utiliza um mapeamento de troca para preservar posições absolutas
    e resolver conflitos de duplicidade. Tende a preservar a posição dos genes
    melhor que o OX, mas pode quebrar mais adjacências.

    Mecanismo:
    1. Copia um segmento do Pai 1 para o Filho.
    2. Identifica quais genes do segmento correspondente do Pai 2 não foram copiados.
    3. Para cada gene faltante, procura sua posição de destino através de um
       mapeamento (mapa de trocas) derivado do segmento copiado.
    4. Copia o restante dos genes do Pai 2 diretamente.

    Args:
        parent1 (List[int]): A rota do primeiro pai.
        parent2 (List[int]): A rota do segundo pai.

    Returns:
        Tuple[List[int], List[int]]: Uma tupla contendo os dois filhos gerados.
    """
    n = len(parent1)
    a, b = sorted(random.sample(range(n), 2))

    def make_child(p1, p2):
        child = [-1] * n
        
        # Copia o segmento do Pai 1 (Zona de Cruzamento)
        child[a:b+1] = p1[a:b+1]

        # Cria o mapa de relação entre os genes do segmento: p2 -> p1
        mapping = {p2[i]: p1[i] for i in range(a, b+1)}

        # Resolve conflitos para os genes do Pai 2 que estão na zona de cruzamento
        for i in range(a, b+1):
            gene = p2[i]
            # Se o gene do Pai 2 ainda não está no filho (não foi copiado de p1)
            if gene not in child:
                pos = i
                while True:
                    # Encontra para onde esse gene foi "empurrado" pelo mapeamento
                    mapped = mapping.get(gene, None)
                    if mapped is None:
                        break
                    gene = mapped
                    # Encontra a posição original desse gene mapeado no Pai 2
                    try:
                        pos = p2.index(gene)
                    except ValueError:
                         break
                    # Se a posição encontrada estiver livre, paramos
                    if child[pos] == -1:
                        break
                # Insere o gene na posição livre resolvida
                if 0 <= pos < n:
                    child[pos] = p2[i]

        # Preenche o restante das posições vazias com os genes originais do Pai 2
        for i in range(n):
            if child[i] == -1:
                child[i] = p2[i]
        return child

    return make_child(parent1, parent2), make_child(parent2, parent1)