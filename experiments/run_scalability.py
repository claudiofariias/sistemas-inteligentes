# experiments/run_scalability.py

import csv
from core.tsp_reader import read_tsp
from genetic_algorithm.ga import GAConfig, run_ga
from genetic_algorithm.selection import tournament_selection
from genetic_algorithm.crossover import ox_crossover
from genetic_algorithm.mutation import inversion_mutation

INSTANCES = {
    "st70": "data/st70.tsp",
    "eil101": "data/eil101.tsp",
    "ch130": "data/ch130.tsp"
}

N_RUNS = 30
output_file = "results/logs/ga_scalability.csv"

TOTAL_RUNS = len(INSTANCES) * N_RUNS
current_run = 1

print("[INFO] Iniciando experimento AG – Análise de Escalabilidade")
print(f"[INFO] Total de execuções: {TOTAL_RUNS}")

with open(output_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["run", "instance", "n_cities", "best_cost", "exec_time"])
    f.flush()

    run_id = 1
    for name, path in INSTANCES.items():
        cities = read_tsp(path)

        print(f"[INFO] Iniciando instância {name} ({len(cities)} cidades)")

        for r in range(N_RUNS):
            config = GAConfig(
                pop_size=200,
                generations=800 if len(cities) > 100 else 500,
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
                name,
                len(cities),
                result["best_cost"],
                result["exec_time"]
            ])
            f.flush()

            print(
                f"[AG | Scalability] "
                f"Execução {current_run}/{TOTAL_RUNS} | "
                f"Instância={name} | "
                f"Cidades={len(cities)} | "
                f"Best={result['best_cost']:.2f}"
            )

            run_id += 1
            current_run += 1

print("[INFO] Experimento AG – Escalabilidade finalizado com sucesso")
