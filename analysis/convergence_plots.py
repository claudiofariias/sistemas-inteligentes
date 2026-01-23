# analysis/convergence_plots.py

import os
import pandas as pd
import matplotlib.pyplot as plt

RESULTS_DIR = "results/logs/"
FIGURES_DIR = "results/figures/"
os.makedirs(FIGURES_DIR, exist_ok=True)

def plot_convergence(csv_file, title, output_name):
    """
    Gera gráfico de convergência (melhor e média por geração).
    """
    path = os.path.join(RESULTS_DIR, csv_file)
    
    if not os.path.exists(path):
        print(f"[ERRO] Arquivo não encontrado: {path}")
        print("Certifique-se de rodar 'python -m experiments.run_convergence_data' primeiro.")
        return

    df = pd.read_csv(path)

    plt.figure(figsize=(10, 6))
    plt.plot(df["generation"], df["best_cost"], label="Melhor Solução (Best)", color="blue", linewidth=2)
    plt.plot(df["generation"], df["avg_cost"], label="Média da População (Avg)", color="orange", linestyle="--", alpha=0.7)

    plt.xlabel("Geração / Iteração")
    plt.ylabel("Custo da Rota (Distância)")
    plt.title(title)
    plt.legend()
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.tight_layout()

    output_path = os.path.join(FIGURES_DIR, output_name)
    plt.savefig(output_path)
    plt.close()
    print(f"[PLOT] Gráfico salvo em: {output_path}")


if __name__ == "__main__":

    # 1. GA com Elitismo
    plot_convergence(
        csv_file="ga_st70_elitism_convergence.csv",
        title="Convergência AG - Com Elitismo (st70)",
        output_name="convergence_ag_elitism_st70.png"
    )

    # 2. GA sem Elitismo
    plot_convergence(
        csv_file="ga_st70_no_elitism_convergence.csv",
        title="Convergência AG - Sem Elitismo (st70)",
        output_name="convergence_ag_no_elitism_st70.png"
    )

    # 3. ACO
    plot_convergence(
        csv_file="aco_st70_convergence.csv",
        title="Convergência ACO (st70)",
        output_name="convergence_aco_st70.png"
    )