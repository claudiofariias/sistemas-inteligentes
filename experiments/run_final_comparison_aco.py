# experiments/run_final_comparison_aco.py

import csv
from core.tsp_reader import read_tsp
from second_algorithm.aco import run_aco

# Instâncias para o teste de escalabilidade e comparação cruzada
INSTANCES = {
    "st70": "data/st70.tsp",
    "eil101": "data/eil101.tsp",
    "ch130": "data/ch130.tsp"
}

N_RUNS = 30
output_file = "results/logs/aco_scalability.csv"

print("[INFO] Iniciando experimento ACO – Comparação Final / Escalabilidade")

with open(output_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["run", "instance", "n_cities", "best_cost", "exec_time"])
    
    run_id = 1
    for name, path in INSTANCES.items():
        cities = read_tsp(path)
        print(f"   > Rodando ACO para {name} ({len(cities)} cidades)...")
        
        # Parâmetros fixos para a comparação (baseados na literatura ou testes anteriores)
        # st70 é rápido, ch130 é mais lento. O ACO é computacionalmente pesado.
        n_ants = 50
        n_iter = 200  # Se estiver muito lento, você pode reduzir para 100
        
        for r in range(N_RUNS):
            result = run_aco(
                cities=cities,
                n_ants=n_ants,
                n_iterations=n_iter,
                alpha=1.0, 
                beta=5.0, 
                evaporation_rate=0.5
            )
            
            writer.writerow([
                run_id, 
                name, 
                len(cities), 
                result["best_cost"], 
                result["exec_time"]
            ])
            f.flush()
            run_id += 1

print("[INFO] Experimento ACO Finalizado.")