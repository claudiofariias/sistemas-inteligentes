import csv
import random
from third_algorithm.simulated_annealing import simulated_annealing
from core.tsp_reader import read_tsp

random.seed(42)

OUTPUT_FILE = "results/logs/sa_st70_convergence.csv"


def run():
    print("=== Gerando convergência do Simulated Annealing (st70) ===")

    cities = read_tsp("data/st70.tsp")

    _, best_cost, convergence = simulated_annealing(
        cities,
        cooling_rate=0.995,
        neighbor_method="inversion"
    )

    with open(OUTPUT_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["iteration", "best_cost"])

        for i, cost in enumerate(convergence):
            writer.writerow([i, cost])

    print(f"[OK] Convergência salva em {OUTPUT_FILE}")
    print(f"Melhor custo final: {best_cost}")


if __name__ == "__main__":
    run()
