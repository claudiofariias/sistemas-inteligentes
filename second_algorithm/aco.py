# second_algorithm/aco.py
# ------------------------------------------------------------------
# Módulo principal da Otimização por Colônia de Formigas (ACO).
# Implementa uma meta-heurística baseada em inteligência de enxame,
# onde agentes artificiais constroem soluções probabilísticas guiadas
# por trilhas de feromônio e informação heurística local.
# ------------------------------------------------------------------

import random
import time
from core.distance import euclidean_distance
from core.route_cost import route_cost

def run_aco(
    cities,
    n_ants=50,
    n_iterations=200,
    alpha=1.0,
    beta=5.0,
    evaporation_rate=0.5,
    seed=None
):
    """
    Executa o algoritmo Ant Colony Optimization (ACO) para o TSP.

    O algoritmo segue a variação "Ant System" (AS), onde:
    1. As formigas constroem rotas baseadas na regra de transição aleatória proporcional.
    2. O feromônio evapora globalmente a cada iteração.
    3. Todas as formigas depositam feromônio inversamente proporcional ao custo da rota.

    Args:
        cities (list[dict]): Lista de cidades com coordenadas.
        n_ants (int): Número de formigas (agentes) por iteração.
        n_iterations (int): Critério de parada (número de ciclos).
        alpha (float): Peso do Feromônio (importância do rastro histórico).
                       alpha > 1 intensifica a explotação.
        beta (float): Peso da Heurística (importância da distância local).
                      beta > 1 intensifica a busca gulosa.
        evaporation_rate (float): Taxa de evaporação (0.0 a 1.0).
                                  Controla o esquecimento de trilhas antigas.
        seed (int, optional): Semente para reprodutibilidade.

    Returns:
        dict: Estatísticas da execução, incluindo:
              - best_route, best_cost
              - history_best, history_avg (para gráficos de convergência)
              - exec_time
    """
    if seed is not None:
        random.seed(seed)

    start_time = time.time()
    n_cities = len(cities)

    # ---------------------------------------------------------
    # 1. Pré-cálculo de Matrizes (Otimização de Performance)
    # ---------------------------------------------------------
    
    # Matriz de Distância (Adjacência): Evita recalcular distâncias repetidamente
    distance_matrix = [
        [euclidean_distance(cities[i], cities[j]) for j in range(n_cities)] 
        for i in range(n_cities)
    ]
    
    # Matriz de Feromônio (Tau): Inicializada com valor base (1.0)
    # Representa a memória coletiva da colônia.
    pheromone = [[1.0 for _ in range(n_cities)] for _ in range(n_cities)]
    
    # Matriz Heurística (Eta): Inverso da distância (1 / d_ij)
    # Representa a visibilidade local (é melhor ir para cidades mais próximas).
    # Adicionamos 1e-10 para evitar divisão por zero (caso a distância seja 0).
    heuristic = [
        [1.0 / (distance_matrix[i][j] + 1e-10) for j in range(n_cities)] 
        for i in range(n_cities)
    ]

    best_route = None
    best_cost = float("inf")
    
    # Históricos para análise de convergência
    history_best = []
    history_avg = []

    # ---------------------------------------------------------
    # 2. Loop Principal (Gerações / Iterações)
    # ---------------------------------------------------------
    for iteration in range(n_iterations):
        all_routes = []
        all_costs = []

        # Cada formiga constrói uma solução completa
        for ant in range(n_ants):
            start_city = random.randint(0, n_cities - 1)
            route = [start_city]
            visited = set(route)

            # Construção passo a passo da rota
            while len(route) < n_cities:
                current_city = route[-1]
                probabilities = []
                candidates = []
                
                # Calcula a probabilidade de transição para cidades não visitadas
                # Fórmula: P_ij = (tau_ij^alpha) * (eta_ij^beta)
                for city in range(n_cities):
                    if city not in visited:
                        candidates.append(city)
                        tau = pheromone[current_city][city] ** alpha
                        eta = heuristic[current_city][city] ** beta
                        probabilities.append(tau * eta)

                total = sum(probabilities)
                
                # Seleção da próxima cidade (Roleta viciada)
                if total == 0:
                    # Fallback raro: escolha uniforme se probabilidades forem nulas
                    next_city = random.choice([c for c in range(n_cities) if c not in visited])
                else:
                    # Normaliza probabilidades
                    probabilities = [p / total for p in probabilities]
                    # Escolhe baseado nos pesos calculados
                    next_city = random.choices(candidates, weights=probabilities, k=1)[0]

                route.append(next_city)
                visited.add(next_city)

            # Avalia a solução construída
            cost = route_cost(route, cities)
            all_routes.append(route)
            all_costs.append(cost)

            # Atualiza o melhor global (Best-so-far)
            if cost < best_cost:
                best_cost = cost
                best_route = route[:]

        # ---------------------------------------------------------
        # 3. Atualização de Feromônios (Global)
        # ---------------------------------------------------------
        
        # Estatísticas da iteração
        iter_avg = sum(all_costs) / len(all_costs)
        history_best.append(best_cost) 
        history_avg.append(iter_avg)

        # A) Evaporação: Reduz a intensidade de todas as trilhas
        # Isso permite esquecer soluções ruins antigas e evita convergência prematura.
        for i in range(n_cities):
            for j in range(n_cities):
                pheromone[i][j] *= (1 - evaporation_rate)

        # B) Depósito de Feromônio: Reforça as trilhas utilizadas nesta iteração
        # Quanto menor o custo, maior o depósito (1 / custo).
        for route, cost in zip(all_routes, all_costs):
            deposit = 1.0 / cost
            for i in range(n_cities):
                a = route[i]
                b = route[(i + 1) % n_cities]
                # Atualização simétrica (grafo não direcionado)
                pheromone[a][b] += deposit
                pheromone[b][a] += deposit

    exec_time = time.time() - start_time

    return {
        "best_route": best_route,
        "best_cost": best_cost,
        "history_best": history_best,
        "history_avg": history_avg,
        "exec_time": exec_time,
        "config": f"ants={n_ants}_alpha={alpha}_beta={beta}"
    }