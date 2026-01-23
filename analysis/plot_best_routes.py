# analysis/plot_best_routes.py
# ------------------------------------------------------------------
# Script de geração dos Mapas de Rotas (Visualização Espacial).
#
# Objetivo:
# Gerar representações visuais das melhores rotas encontradas para cada
# instância (st70, eil101, ch130).
#
# Importância:
# Permite uma análise qualitativa da solução. Visualmente, é fácil identificar
# ineficiências graves, como "cruzamentos de arestas" (crossing edges),
# que indicam que a solução ainda pode ser otimizada (via 2-opt, por exemplo).
# ------------------------------------------------------------------

import os
import matplotlib.pyplot as plt
from core.tsp_reader import read_tsp
from genetic_algorithm.ga import GAConfig, run_ga
from genetic_algorithm.selection import tournament_selection
from genetic_algorithm.crossover import ox_crossover
from genetic_algorithm.mutation import inversion_mutation

# Configuração "Campeã"
# Utilizamos parâmetros robustos (muitas gerações, população alta) para
# garantir que o gráfico mostre uma solução de alta qualidade visual,
# servindo como exemplo do potencial do algoritmo.
CONFIG = GAConfig(
    pop_size=200, 
    generations=1000, 
    crossover_rate=0.9, 
    mutation_rate=0.05, 
    elite_rate=0.05, 
    tournament_k=3, 
    seed=42  # Seed fixa para garantir que o mapa seja sempre o mesmo no relatório
)

INSTANCES = ["st70", "eil101", "ch130"]
FIGURES_DIR = "results/figures/"

def route_cost(route, cities):
    """
    Função auxiliar local para recalcular o custo exato da rota para exibição no título.
    """
    d = 0
    for i in range(len(route)):
        c1 = cities[route[i]]
        c2 = cities[route[(i+1)%len(route)]]
        d += ((c1['x']-c2['x'])**2 + (c1['y']-c2['y'])**2)**0.5
    return d

def plot_and_save_route(cities, route, filename, title):
    """
    Plota a rota no plano 2D e salva como imagem PNG.
    
    Args:
        cities (list): Lista de dicionários com coords das cidades.
        route (list): Lista de índices representando a ordem de visita.
        filename (str): Nome do arquivo de saída.
        title (str): Título do gráfico.
    """
    # Constrói as listas de coordenadas.
    # Adicionamos o primeiro ponto ao final (+ [cities[route[0]]...]) 
    # para que o matplotlib desenhe a linha fechando o ciclo (retorno à origem).
    x = [cities[i]['x'] for i in route] + [cities[route[0]]['x']]
    y = [cities[i]['y'] for i in route] + [cities[route[0]]['y']]

    plt.figure(figsize=(8, 6))
    
    # Plota as arestas (linhas) e os nós (círculos)
    # 'o-': linha sólida com marcadores circulares
    plt.plot(x, y, 'o-', mfc='r', mec='k', markersize=5, linewidth=1, label='Rota')
    
    # Destaca a cidade de partida/chegada com um Diamante Verde ('D')
    plt.plot(x[0], y[0], 'D', color='green', markersize=8, label='Início/Fim')
    
    # Calcula o custo para exibir no título
    cost = route_cost(route, cities)
    plt.title(f"{title}\nCusto Total: {cost:.2f}")
    
    plt.legend()
    plt.grid(True, linestyle=":")
    plt.tight_layout()
    
    path = os.path.join(FIGURES_DIR, filename)
    plt.savefig(path)
    plt.close()
    print(f"[MAPA] Gráfico salvo em: {path}")

if __name__ == "__main__":
    print("[INFO] Gerando mapas das melhores rotas (Isso pode demorar alguns segundos)...")
    
    for name in INSTANCES:
        print(f"   > Processando instância: {name}...")
        cities = read_tsp(f"data/{name}.tsp")
        
        # Executa o AG para encontrar uma rota digna de plotagem
        result = run_ga(
            cities, CONFIG, 
            tournament_selection, ox_crossover, inversion_mutation
        )
        
        # Gera o gráfico
        plot_and_save_route(
            cities, 
            result['best_route'], 
            f"map_route_{name}.png", 
            f"Melhor Rota Encontrada (AG) - {name}"
        )

    print("[INFO] Geração de mapas finalizada.")