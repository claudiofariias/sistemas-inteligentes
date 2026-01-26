import csv
import random
from third_algorithm.simulated_annealing import simulated_annealing
from core.tsp_reader import read_tsp


random.seed(42)

INSTANCES = ["st70"]
NEIGHBOR_METHODS = ["swap", "inversion"]
COOLING_RATES = [0.995, 0.99]
EXECUTIONS = 30

OUTPUT_FILE = "results/logs/sa_st70_analysis.csv"


def run():
    print("=== Iniciando análise paramétrica do Simulated Annealing (st70) ===")
    print(f"Vizinhanças: {NEIGHBOR_METHODS}")
    print(f"Cooling rates: {COOLING_RATES}")
    print(f"Execuções por configuração: {EXECUTIONS}")
    print(f"Arquivo de saída: {OUTPUT_FILE}\n")

    print("Carregando instância st70 (data/st70.tsp)...")
    cities = read_tsp("data/st70.tsp")

    with open(OUTPUT_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "instance",
            "neighbor_method",
            "cooling_rate",
            "execution",
            "best_cost"
        ])

        for method in NEIGHBOR_METHODS:
            print(f"\n--- Vizinhança: {method} ---")
            for rate in COOLING_RATES:
                print(f"  Cooling rate: {rate}")

                for exec_id in range(1, EXECUTIONS + 1):
                    print(
                        f"    Execução {exec_id}/{EXECUTIONS}...",
                        end=" "
                    )

                    _, best_cost, _ = simulated_annealing(
                        cities,
                        cooling_rate=rate,
                        neighbor_method=method
                    )

                    writer.writerow([
                        "st70",
                        method,
                        rate,
                        exec_id,
                        best_cost
                    ])

                    print(f"melhor custo = {best_cost}")

    print("\n=== Análise paramétrica do SA finalizada com sucesso ===")


if __name__ == "__main__":
    run()
