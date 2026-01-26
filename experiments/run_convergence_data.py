from genetic_algorithm.ga import run_genetic_algorithm
from ant_colony.aco import run_aco
from third_algorithm.simulated_annealing import simulated_annealing
from core.tsp_loader import load_tsp
import csv


def save_convergence(filename, data):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["iteration", "best_cost"])
        for i, cost in enumerate(data):
            writer.writerow([i + 1, cost])


def run():
    cities = load_tsp("data/st70.tsp")

    # Genetic Algorithm
    _, _, ga_convergence = run_genetic_algorithm(cities)
    save_convergence(
        "results/logs/ga_st70_convergence.csv",
        ga_convergence
    )

    # Ant Colony Optimization
    _, _, aco_convergence = run_aco(cities)
    save_convergence(
        "results/logs/aco_st70_convergence.csv",
        aco_convergence
    )

    # Simulated Annealing
    _, _, sa_convergence = simulated_annealing(cities)
    save_convergence(
        "results/logs/sa_st70_convergence.csv",
        sa_convergence
    )


if __name__ == "__main__":
    run()
