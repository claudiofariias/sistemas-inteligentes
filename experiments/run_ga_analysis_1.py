# experiments/run_ga_analysis_1.py

import csv
from core.tsp_reader import read_tsp
from genetic_algorithm.ga import GAConfig, run_ga
from genetic_algorithm.selection import tournament_selection
from genetic_algorithm.crossover import ox_crossover
from genetic_algorithm.mutation import inversion_mutation

cities = read_tsp("data/st70.tsp")

POP_SIZES = [50, 100, 200]
GENERATIONS = [300, 500]
N_RUNS = 30

output_file = "results/logs/ga_st70_analysis1.csv"

TOTAL_RUNS = len(POP_SIZES) * len(GENERATIONS) * N_RUNS
current_run = 1

print("[INFO] Iniciando experimento AG – Análise 1")
print(f"[INFO] Total de execuções: {TOTAL_RUNS}")

with open(output_file, mode="w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["run", "parameter", "value", "best_cost", "exec_time"])
    f.flush()

    run_id = 1
    for pop in POP_SIZES:
        for gen in GENERATIONS:
            for r in range(N_RUNS):
                config = GAConfig(
                    pop_size=pop,
                    generations=gen,
                    crossover_rate=0.9,
                    mutation_rate=0.05,
                    elite_rate=0.05,
                    tournament_k=3
                )

                result = run_ga(
                    cities,
                    config,
                    selection_fn=tournament_selection,
                    crossover_fn=ox_crossover,
                    mutation_fn=inversion_mutation
                )

                writer.writerow([
                    run_id,
                    "pop_gen",
                    f"{pop}_{gen}",
                    result["best_cost"],
                    result["exec_time"]
                ])
                f.flush()

                print(
                    f"[AG | Analysis 1] "
                    f"Execução {current_run}/{TOTAL_RUNS} | "
                    f"Pop={pop} | Gen={gen} | "
                    f"Best={result['best_cost']:.2f}"
                )

                run_id += 1
                current_run += 1

print("[INFO] Experimento AG – Análise 1 finalizado com sucesso")
