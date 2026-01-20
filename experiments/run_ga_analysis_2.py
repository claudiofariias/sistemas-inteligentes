# experiments/run_ga_analysis_2.py

import csv
from core.tsp_reader import read_tsp
from genetic_algorithm.ga import GAConfig, run_ga
from genetic_algorithm.selection import tournament_selection, roulette_selection
from genetic_algorithm.crossover import ox_crossover
from genetic_algorithm.mutation import inversion_mutation

cities = read_tsp("data/st70.tsp")

SELECTIONS = {
    "torneio": tournament_selection,
    "roleta": roulette_selection
}

N_RUNS = 30
output_file = "results/logs/ga_st70_analysis2.csv"

TOTAL_RUNS = len(SELECTIONS) * N_RUNS
current_run = 1

print("[INFO] Iniciando experimento AG – Análise 2 (Seleção)")
print(f"[INFO] Total de execuções: {TOTAL_RUNS}")

with open(output_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["run", "parameter", "value", "best_cost", "exec_time"])
    f.flush()

    run_id = 1
    for name, sel_fn in SELECTIONS.items():
        for r in range(N_RUNS):

            config = GAConfig(
                pop_size=150,
                generations=500,
                crossover_rate=0.9,
                mutation_rate=0.05,
                elite_rate=0.05,
                tournament_k=3
            )

            result = run_ga(
                cities,
                config,
                selection_fn=sel_fn,
                crossover_fn=ox_crossover,
                mutation_fn=inversion_mutation
            )

            writer.writerow([
                run_id,
                "selection",
                name,
                result["best_cost"],
                result["exec_time"]
            ])
            f.flush()

            print(
                f"[AG | Analysis 2] "
                f"Execução {current_run}/{TOTAL_RUNS} | "
                f"Seleção={name} | "
                f"Best={result['best_cost']:.2f}"
            )

            run_id += 1
            current_run += 1

print("[INFO] Experimento AG – Análise 2 finalizado com sucesso")
