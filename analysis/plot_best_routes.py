# analysis/plot_best_routes.py
import os
import matplotlib.pyplot as plt
from core.tsp_reader import read_tsp
from genetic_algorithm.ga import GAConfig, run_ga
from genetic_algorithm.selection import tournament_selection
from genetic_algorithm.crossover import ox_crossover
from genetic_algorithm.mutation import inversion_mutation

# Configuração "Campeã" (ajustada baseada no que costuma ser bom)
CONFIG = GAConfig(
    pop_size=200, generations=1000, 
    crossover_rate=0.9, mutation_rate=0.05, 
    elite_rate=0.05, tournament_k=3, seed=42
)

INSTANCES = ["st70", "eil101", "ch130"]
FIGURES_DIR = "results/figures/"

def plot_and_save_route(cities, route, filename, title):
    x = [cities[i]['x'] for i in route] + [cities[route[0]]['x']]
    y = [cities[i]['y'] for i in route] + [cities[route[0]]['y']]

    plt.figure(figsize=(8, 6))
    plt.plot(x, y, 'o-', mfc='r', mec='k', markersize=5, linewidth=1, label='Rota')
    # Destacar inicio
    plt.plot(x[0], y[0], 'D', color='green', markersize=8, label='Início')
    
    plt.title(f"{title}\nCusto: {route_cost(route, cities):.2f}")
    plt.legend()
    plt.grid(True, linestyle=":")
    
    path = os.path.join(FIGURES_DIR, filename)
    plt.savefig(path)
    plt.close()
    print(f"[MAPA] Salvo em: {path}")

# Pequena função auxiliar de custo só para o plot
def route_cost(route, cities):
    d = 0
    for i in range(len(route)):
        c1 = cities[route[i]]
        c2 = cities[route[(i+1)%len(route)]]
        d += ((c1['x']-c2['x'])**2 + (c1['y']-c2['y'])**2)**0.5
    return d

if __name__ == "__main__":
    print("[INFO] Gerando mapas das melhores rotas (pode demorar um pouco)...")
    
    for name in INSTANCES:
        print(f"   > Processando {name}...")
        cities = read_tsp(f"data/{name}.tsp")
        
        # Rodar GA para pegar uma rota boa
        result = run_ga(
            cities, CONFIG, 
            tournament_selection, ox_crossover, inversion_mutation
        )
        
        plot_and_save_route(
            cities, result['best_route'], 
            f"map_route_{name}.png", 
            f"Melhor Rota Encontrada - {name}"
        )