# experiments/run_convergence_data.py

import csv
import os
from core.tsp_reader import read_tsp
from genetic_algorithm.ga import GAConfig, run_ga
from genetic_algorithm.selection import tournament_selection
from genetic_algorithm.crossover import ox_crossover
from genetic_algorithm.mutation import inversion_mutation
from second_algorithm.aco import run_aco

# Certificar que a pasta existe
os.makedirs("results/logs", exist_ok=True)

cities = read_tsp("data/st70.tsp")

def save_convergence_data(filename, history_best, history_avg):
    filepath = os.path.join("results/logs", filename)
    with open(filepath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["generation", "best_cost", "avg_cost"])
        for gen, (best, avg) in enumerate(zip(history_best, history_avg)):
            writer.writerow([gen, best, avg])
    print(f"[OK] Arquivo gerado: {filepath}")

# ---------------------------------------------------------
# 1. GA - Com Elitismo (5%)
# ---------------------------------------------------------
print("[INFO] Rodando GA COM Elitismo para convergência...")
config_elite = GAConfig(
    pop_size=100, generations=500, crossover_rate=0.9, 
    mutation_rate=0.05, elite_rate=0.05, tournament_k=3, seed=42
)
res_elite = run_ga(cities, config_elite, tournament_selection, ox_crossover, inversion_mutation)
save_convergence_data("ga_st70_elitism_convergence.csv", res_elite["history_best"], res_elite["history_avg"])

# ---------------------------------------------------------
# 2. GA - Sem Elitismo (0%)
# ---------------------------------------------------------
print("[INFO] Rodando GA SEM Elitismo para convergência...")
config_no_elite = GAConfig(
    pop_size=100, generations=500, crossover_rate=0.9, 
    mutation_rate=0.05, elite_rate=0.0, tournament_k=3, seed=42
)
res_no_elite = run_ga(cities, config_no_elite, tournament_selection, ox_crossover, inversion_mutation)
save_convergence_data("ga_st70_no_elitism_convergence.csv", res_no_elite["history_best"], res_no_elite["history_avg"])

# ---------------------------------------------------------
# 3. ACO - Convergência (st70)
# ---------------------------------------------------------
print("[INFO] Rodando ACO para convergência...")
# Nota: ACO retorna histórico se você atualizou o arquivo aco.py conforme instruções anteriores
res_aco = run_aco(
    cities, n_ants=50, n_iterations=200, 
    alpha=1.0, beta=5.0, evaporation_rate=0.5, seed=42
)
save_convergence_data("aco_st70_convergence.csv", res_aco["history_best"], res_aco["history_avg"])

print("[INFO] Todos os dados de convergência foram gerados.")