# analysis/convergence_plots.py
# ------------------------------------------------------------------
# Módulo responsável pela geração de Gráficos de Convergência (Line Plots).
#
# Objetivo:
# Visualizar a evolução temporal dos algoritmos.
# Plota duas curvas fundamentais:
# 1. "Melhor Solução" (Best): Mostra a qualidade da solução encontrada até o momento.
#    Deve ser monotonicamente decrescente (em algoritmos com elitismo).
# 2. "Média da População" (Avg): Mostra o estado geral da população.
#    Ajuda a diagnosticar perda de diversidade genética.
# ------------------------------------------------------------------

import os
import pandas as pd
import matplotlib.pyplot as plt

# Definição de diretórios
RESULTS_DIR = "results/logs/"
FIGURES_DIR = "results/figures/"
os.makedirs(FIGURES_DIR, exist_ok=True)


def plot_convergence(csv_file, title, output_name):
    """
    Gera e salva um gráfico de linha comparando o Melhor Custo vs Custo Médio
    ao longo das gerações/iterações.
    """
    path = os.path.join(RESULTS_DIR, csv_file)

    if not os.path.exists(path):
        print(f"[ERRO] Arquivo não encontrado: {path}")
        return

    df = pd.read_csv(path)

    plt.figure(figsize=(10, 6))
    plt.plot(df["generation"], df["best_cost"],
             label="Melhor Solução (Best)", linewidth=2)

    plt.plot(df["generation"], df["avg_cost"],
             label="Média da População (Avg)",
             linestyle="--", alpha=0.7)

    plt.xlabel("Geração / Iteração")
    plt.ylabel("Custo da Rota (Distância Euclidiana)")
    plt.title(title)
    plt.legend()
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.tight_layout()

    output_path = os.path.join(FIGURES_DIR, output_name)
    plt.savefig(output_path)
    plt.close()
    print(f"[PLOT] Gráfico salvo: {output_path}")


def plot_convergence_sa(csv_file, title, output_name):
    """
    Gera e salva um gráfico de convergência para algoritmos sem população
    (ex: Simulated Annealing), plotando apenas o Melhor Custo.
    """
    path = os.path.join(RESULTS_DIR, csv_file)

    if not os.path.exists(path):
        print(f"[ERRO] Arquivo não encontrado: {path}")
        return

    df = pd.read_csv(path)

    plt.figure(figsize=(10, 6))
    plt.plot(df["iteration"], df["best_cost"],
             label="Melhor Solução (Best)",
             linewidth=2)

    plt.xlabel("Iteração")
    plt.ylabel("Custo da Rota (Distância Euclidiana)")
    plt.title(title)
    plt.legend()
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.tight_layout()

    output_path = os.path.join(FIGURES_DIR, output_name)
    plt.savefig(output_path)
    plt.close()
    print(f"[PLOT] Gráfico salvo: {output_path}")


if __name__ == "__main__":
    # --------------------------------------------------------------
    # GERAÇÃO DOS GRÁFICOS DE CONVERGÊNCIA
    # --------------------------------------------------------------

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

    # 4. Simulated Annealing
    plot_convergence_sa(
        csv_file="sa_st70_convergence.csv",
        title="Convergência Simulated Annealing (st70)",
        output_name="convergence_sa_st70.png"
    )
