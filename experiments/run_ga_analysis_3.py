# experiments/run_ga_analysis_3.py
import csv
from core.tsp_reader import read_tsp
from genetic_algorithm.ga import GAConfig, run_ga
from genetic_algorithm.selection import tournament_selection
from genetic_algorithm.crossover import ox_crossover
from genetic_algorithm.mutation import inversion_mutation, swap_mutation

cities = read_tsp("data/st70.tsp")

# PDF exige testar operadores e taxas (1% vs 5%)
MUTATION_OPS = {
    "inversion": inversion_mutation,
    "swap": swap_mutation
}
MUTATION_RATES = [0.01, 0.05]
N_RUNS = 30

output_file = "results/logs/ga_st70_analysis3.csv"

print("[INFO] Iniciando experimento AG – Análise 3 (Mutação)")

with open(output_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["run", "mutation_type", "rate", "best_cost", "exec_time"])
    
    run_id = 1
    for m_name, m_fn in MUTATION_OPS.items():
        for rate in MUTATION_RATES:
            print(f"   > Rodando {m_name} com taxa {rate}...")
            for r in range(N_RUNS):
                config = GAConfig(
                    pop_size=100,      # Valor fixo razoável definido nas análises anteriores
                    generations=500,
                    crossover_rate=0.9,
                    mutation_rate=rate,
                    elite_rate=0.05,
                    tournament_k=3
                )
                
                result = run_ga(
                    cities, config,
                    selection_fn=tournament_selection,
                    crossover_fn=ox_crossover,
                    mutation_fn=m_fn
                )
                
                writer.writerow([run_id, m_name, rate, result["best_cost"], result["exec_time"]])
                run_id += 1

print("[INFO] Experimento AG – Análise 3 finalizado.")