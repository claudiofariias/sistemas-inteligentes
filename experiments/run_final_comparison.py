# experiments/run_final_comparison_aco.py
# ------------------------------------------------------------------
# Script de execução do Experimento Final: Comparação e Escalabilidade (ACO).
#
# Objetivo:
# Executar o algoritmo ACO nas mesmas instâncias utilizadas no teste de
# escalabilidade do AG (st70, eil101, ch130) para permitir uma comparação
# direta de desempenho (Qualidade da Solução vs Tempo de Execução).
#
# Parâmetros:
# Foram fixados os melhores parâmetros identificados na análise anterior:
# Alpha=1.0, Beta=5.0, Evaporação=0.5.
# ------------------------------------------------------------------

import csv
from core.tsp_reader import read_tsp
from second_algorithm.aco import run_aco

# Instâncias de teste (Pequena, Média e Grande)
INSTANCES = {
    "st70": "data/st70.tsp",
    "eil101": "data/eil101.tsp",
    "ch130": "data/ch130.tsp"
}

# Número de execuções para validade estatística
N_RUNS = 30
output_file = "results/logs/aco_scalability.csv"

print("[INFO] Iniciando experimento ACO – Comparação Final / Escalabilidade")

with open(output_file, "w", newline="") as f:
    writer = csv.writer(f)
    
    # Cabeçalho padrão para análise de escalabilidade
    writer.writerow(["run", "instance", "n_cities", "best_cost", "exec_time"])
    
    run_id = 1
    
    # Itera sobre as instâncias de complexidade crescente
    for name, path in INSTANCES.items():
        cities = read_tsp(path)
        print(f"   > Rodando ACO para {name} ({len(cities)} cidades)...")
        
        # Definição de esforço computacional:
        # ACO é quadraticamente mais pesado que o AG devido à atualização da matriz.
        # Mantemos 50 formigas e 200 iterações como um bom balanço entre
        # tempo de execução viável e qualidade de convergência.
        n_ants = 50
        n_iter = 200 
        
        for r in range(N_RUNS):
            result = run_aco(
                cities=cities,
                n_ants=n_ants,
                n_iterations=n_iter,
                alpha=1.0,           # Melhor configuração encontrada (equilíbrio)
                beta=5.0,            # Heurística forte (padrão de literatura)
                evaporation_rate=0.5
            )
            
            # Registra os resultados
            writer.writerow([
                run_id, 
                name, 
                len(cities), 
                result["best_cost"], 
                result["exec_time"]
            ])
            f.flush()
            run_id += 1

print("[INFO] Experimento ACO Finalizado com sucesso.")