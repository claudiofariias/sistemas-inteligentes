# experiments/run_aco_analysis.py

import csv
from core.tsp_reader import read_tsp
from second_algorithm.aco import run_aco

cities = read_tsp("data/st70.tsp")

ALPHAS = [0.5, 1.0, 2.0]
BETAS = [2.0, 5.0]
N_RUNS = 30

output_file = "results/logs/aco_st70_analysis.csv"

TOTAL_RUNS = len(ALPHAS) * len(BETAS) * N_RUNS
current_run = 1

print("[INFO] Iniciando experimento ACO – Análises Paramétricas (α, β)")
print(f"[INFO] Total de execuções: {TOTAL_RUNS}")

with open(output_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["run", "parameter", "value", "best_cost", "exec_time"])
    f.flush()

    run_id = 1
    for alpha in ALPHAS:
        for beta in BETAS:
            for r in range(N_RUNS):

                result = run_aco(
                    cities=cities,
                    n_ants=50,
                    n_iterations=200,
                    alpha=alpha,
                    beta=beta,
                    evaporation_rate=0.5
                )

                writer.writerow([
                    run_id,
                    "alpha_beta",
                    f"{alpha}_{beta}",
                    result["best_cost"],
                    result["exec_time"]
                ])
                f.flush()

                print(
                    f"[ACO | Analysis] "
                    f"Execução {current_run}/{TOTAL_RUNS} | "
                    f"α={alpha} | β={beta} | "
                    f"Best={result['best_cost']:.2f}"
                )

                run_id += 1
                current_run += 1

print("[INFO] Experimento ACO finalizado com sucesso")
