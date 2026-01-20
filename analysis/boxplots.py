# analysis/boxplots.py

import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

RESULTS_DIR = "results/logs/"
FIGURES_DIR = "results/figures/"
os.makedirs(FIGURES_DIR, exist_ok=True)

def boxplot_from_csv(csv_file, title, xlabel, ylabel, output_name):
    df = pd.read_csv(os.path.join(RESULTS_DIR, csv_file))

    plt.figure(figsize=(8, 6))
    sns.boxplot(
        data=df,
        x="value",
        y="best_cost"
    )
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.tight_layout()

    plt.savefig(os.path.join(FIGURES_DIR, output_name))
    plt.close()


if __name__ == "__main__":

    # 🔹 AG — Seleção: Roleta vs Torneio
    boxplot_from_csv(
        csv_file="ga_st70_analysis2.csv",
        title="AG – Comparação dos Métodos de Seleção (st70)",
        xlabel="Método de Seleção",
        ylabel="Custo da Melhor Rota",
        output_name="boxplot_ag_selecao_st70.png"
    )

    # 🔹 AG — População x Gerações
    boxplot_from_csv(
        csv_file="ga_st70_analysis1.csv",
        title="AG – População e Critério de Parada (st70)",
        xlabel="População_Gerações",
        ylabel="Custo da Melhor Rota",
        output_name="boxplot_ag_pop_gen_st70.png"
    )

    # 🔹 ACO — Parâmetros alpha e beta
    boxplot_from_csv(
        csv_file="aco_st70_analysis.csv",
        title="ACO – Análise Paramétrica (α, β) – st70",
        xlabel="Configuração α_β",
        ylabel="Custo da Melhor Rota",
        output_name="boxplot_aco_alpha_beta_st70.png"
    )
