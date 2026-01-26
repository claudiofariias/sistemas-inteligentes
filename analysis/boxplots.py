# analysis/boxplots.py
# ------------------------------------------------------------------
# Módulo responsável pela geração de Boxplots (Diagramas de Caixa).
#
# Objetivo:
# Visualizar a distribuição estatística dos resultados (30 execuções).
# O Boxplot é fundamental para analisar a estabilidade e robustez dos
# algoritmos, mostrando mediana, quartis e outliers.
# ------------------------------------------------------------------

import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Diretórios
RESULTS_DIR = "results/logs/"
FIGURES_DIR = "results/figures/"
os.makedirs(FIGURES_DIR, exist_ok=True)


def boxplot_from_csv(csv_file, title, xlabel, ylabel, output_name, x_col="value"):
    """
    Gera um Boxplot genérico a partir de um arquivo CSV.
    """
    path = os.path.join(RESULTS_DIR, csv_file)

    if not os.path.exists(path):
        print(f"[AVISO] Arquivo {csv_file} não encontrado. Pulei este gráfico.")
        return

    df = pd.read_csv(path)

    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x=x_col, y="best_cost", palette="Set2")

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.tight_layout()

    plt.savefig(os.path.join(FIGURES_DIR, output_name))
    plt.close()
    print(f"[PLOT] Gráfico salvo: {output_name}")


def plot_scalability_comparison():
    """
    Gera o gráfico de comparação final: GA vs ACO vs SA.
    """
    ga_path = os.path.join(RESULTS_DIR, "ga_scalability.csv")
    aco_path = os.path.join(RESULTS_DIR, "aco_scalability.csv")
    sa_path = os.path.join(RESULTS_DIR, "sa_scalability.csv")

    if not (os.path.exists(ga_path) and os.path.exists(aco_path) and os.path.exists(sa_path)):
        print("[AVISO] Faltam arquivos de escalabilidade (GA, ACO ou SA).")
        return

    df_ga = pd.read_csv(ga_path)
    df_ga["Algorithm"] = "GA"

    df_aco = pd.read_csv(aco_path)
    df_aco["Algorithm"] = "ACO"

    df_sa = pd.read_csv(sa_path)
    df_sa["Algorithm"] = "SA"

    df_final = pd.concat([df_ga, df_aco, df_sa], ignore_index=True)

    plt.figure(figsize=(10, 6))
    sns.boxplot(
        data=df_final,
        x="instance",
        y="best_cost",
        hue="Algorithm",
        palette="coolwarm"
    )

    plt.title("Comparação GA vs ACO vs SA - Qualidade da Solução")
    plt.xlabel("Instância (Dataset)")
    plt.ylabel("Melhor Custo (Distância)")
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.tight_layout()

    plt.savefig(os.path.join(FIGURES_DIR, "boxplot_comparison_ga_aco_sa.png"))
    plt.close()
    print("[PLOT] Gráfico salvo: boxplot_comparison_ga_aco_sa.png")


if __name__ == "__main__":
    # --------------------------------------------------------------
    # ANÁLISES DO ALGORITMO GENÉTICO (AG)
    # --------------------------------------------------------------

    boxplot_from_csv(
        "ga_st70_analysis1.csv",
        "AG: População e Gerações",
        "Config (Pop_Gen)",
        "Custo",
        "boxplot_ag_analise1.png"
    )

    boxplot_from_csv(
        "ga_st70_analysis2.csv",
        "AG: Método de Seleção",
        "Método",
        "Custo",
        "boxplot_ag_analise2_selecao.png"
    )

    path_mut = os.path.join(RESULTS_DIR, "ga_st70_analysis3.csv")
    if os.path.exists(path_mut):
        df = pd.read_csv(path_mut)
        df["config"] = df["mutation_type"] + " (" + df["rate"].astype(str) + ")"

        plt.figure(figsize=(10, 6))
        sns.boxplot(data=df, x="config", y="best_cost", palette="Set3")
        plt.title("AG: Operadores de Mutação")
        plt.xlabel("Operador (Taxa)")
        plt.ylabel("Melhor Custo")
        plt.grid(True, linestyle=":", alpha=0.6)
        plt.tight_layout()
        plt.savefig(os.path.join(FIGURES_DIR, "boxplot_ag_analise3_mutacao.png"))
        plt.close()
        print("[PLOT] Gráfico salvo: boxplot_ag_analise3_mutacao.png")

    boxplot_from_csv(
        "ga_st70_analysis4.csv",
        "AG: Taxa de Elitismo",
        "Taxa de Elitismo",
        "Custo",
        "boxplot_ag_analise4_elitismo.png",
        x_col="elite_rate"
    )

    # --------------------------------------------------------------
    # ACO
    # --------------------------------------------------------------

    boxplot_from_csv(
        "aco_st70_analysis.csv",
        "ACO: Parâmetros Alpha e Beta",
        "Config (Alpha_Beta)",
        "Custo",
        "boxplot_aco_analise_params.png"
    )

    # --------------------------------------------------------------
    # SIMULATED ANNEALING (SA)
    # --------------------------------------------------------------

    path_sa = os.path.join(RESULTS_DIR, "sa_st70_analysis.csv")
    if os.path.exists(path_sa):
        df = pd.read_csv(path_sa)
        df["config"] = df["neighbor_method"] + " (" + df["cooling_rate"].astype(str) + ")"

        plt.figure(figsize=(10, 6))
        sns.boxplot(data=df, x="config", y="best_cost", palette="Set1")

        plt.title("SA: Análise Paramétrica (st70)")
        plt.xlabel("Configuração (Vizinhança + Cooling Rate)")
        plt.ylabel("Melhor Custo")
        plt.grid(True, linestyle=":", alpha=0.6)
        plt.tight_layout()

        plt.savefig(os.path.join(FIGURES_DIR, "boxplot_sa_analise_parametrica.png"))
        plt.close()
        print("[PLOT] Gráfico salvo: boxplot_sa_analise_parametrica.png")

    # --------------------------------------------------------------
    # COMPARAÇÃO FINAL (ESCALABILIDADE)
    # --------------------------------------------------------------

    plot_scalability_comparison()
