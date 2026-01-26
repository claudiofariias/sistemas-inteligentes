import csv
import random
from third_algorithm.simulated_annealing import simulated_annealing
from core.tsp_reader import read_tsp


random.seed(42)

INSTANCES = {
    "st70": "data/st70.tsp",
    "eil101": "data/eil101.tsp",
    "ch130": "data/ch130.tsp"
}

EXECUTIONS = 30
OUTPUT_FILE = "results/logs/sa_scalability.csv"


def run():
    print("=== Iniciando experimento de escalabilidade: Simulated Annealing ===")
    print(f"Instâncias: {list(INSTANCES.keys())}")
    print(f"Execuções por instância: {EXECUTIONS}")
    print(f"Arquivo de saída: {OUTPUT_FILE}\n")

    with open(OUTPUT_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "instance",
            "execution",
            "best_cost"
        ])

        for name, path in INSTANCES.items():
            print(f"\nCarregando instância {name} ({path})...")
            cities = read_tsp(path)

            for exec_id in range(1, EXECUTIONS + 1):
                print(f"[{name}] Execução {exec_id}/{EXECUTIONS}...", end=" ")

                _, best_cost, _ = simulated_annealing(cities)

                writer.writerow([
                    name,
                    exec_id,
                    best_cost
                ])

                print(f"melhor custo = {best_cost}")

    print("\n=== Experimento de escalabilidade (SA) finalizado com sucesso ===")


if __name__ == "__main__":
    run()
