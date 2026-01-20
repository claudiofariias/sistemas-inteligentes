# analysis/convergence_plots.py

import os
import pandas as pd
import matplotlib.pyplot as plt

RESULTS_DIR = "results/logs/"
FIGURES_DIR = "results/figures/"
os.makedirs(FIGURES_DIR, exist_ok=True)

def plot_convergence(csv_file, title, output_name):
    """
    Gera gráfico de convergência (melhor e média por geração),
    agregando múltiplas execuções pela média.
    """
    df = pd.read_csv(os.path.join(RESULTS_DIR, csv_file))

    # Média por geração considerando todas as execuções
    grouped = df.groupby("generation").agg({
        "best_cost": "mean",
        "avg_cost": "mean"
    }).reset_index()

    plt.figure(figsize=(9, 6))
    plt.plot(grouped["generation"], grouped["best_cost"], label="Melhor solução")
    plt.plot(grouped["generation"], grouped["avg_cost"], label="Média da população")

    plt.xlabel("Geração")
    plt.ylabel("Custo da Rota")
    plt.title(title)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(os.path.join(FIGURES_DIR, output_name))
    plt.close()


if __name__ == "__main__":

    # 🔹 AG — Convergência com elitismo (exemplo)
    plot_convergence(
        csv_file="ga_st70_elitism_convergence.csv",
        title="AG – Convergência com Elitismo (st70)",
        output_name="convergence_ag_elitism_st70.png"
    )

    # 🔹 AG — Convergência sem elitismo (exemplo)
    plot_convergence(
        csv_file="ga_st70_no_elitism_convergence.csv",
        title="AG – Convergência sem Elitismo (st70)",
        output_name="convergence_ag_no_elitism_st70.png"
    )

    # 🔹 (Opcional) AG — Seleção torneio vs roleta
    plot_convergence(
        csv_file="ga_st70_tournament_convergence.csv",
        title="AG – Convergência (Seleção por Torneio)",
        output_name="convergence_ag_tournament_st70.png"
    )

    plot_convergence(
        csv_file="ga_st70_roulette_convergence.csv",
        title="AG – Convergência (Seleção por Roleta)",
        output_name="convergence_ag_roulette_st70.png"
    )
