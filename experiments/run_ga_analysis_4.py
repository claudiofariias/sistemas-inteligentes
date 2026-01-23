# experiments/run_ga_analysis_4.py
import csv
from core.tsp_reader import read_tsp
from genetic_algorithm.ga import GAConfig, run_ga
from genetic_algorithm.selection import tournament_selection
from genetic_algorithm.crossover import ox_crossover
from genetic_algorithm.mutation import inversion_mutation

cities = read_tsp("data/st70.tsp")

# PDF exige: Somente filhos (0%), Elitismo 5%, Elitismo 10%
ELITE_RATES = [0.0, 0.05, 0.10]
N_RUNS = 30
output_file = "results/logs/ga_st70_analysis4.csv"

print("[INFO] Iniciando experimento AG – Análise 4 (Elitismo)")

with open(output_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["run", "elite_rate", "best_cost", "exec_time"])
    
    run_id = 1
    for rate in ELITE_RATES:
        print(f"   > Rodando Elitismo: {rate*100}%...")
        for r in range(N_RUNS):
            config = GAConfig(
                pop_size=100, 
                generations=500, 
                crossover_rate=0.9, 
                mutation_rate=0.05, 
                elite_rate=rate,
                tournament_k=3
            )
            
            result = run_ga(
                cities, config,
                selection_fn=tournament_selection,
                crossover_fn=ox_crossover,
                mutation_fn=inversion_mutation
            )
            
            writer.writerow([run_id, rate, result["best_cost"], result["exec_time"]])
            run_id += 1

print("[INFO] Experimento AG – Análise 4 finalizado.")