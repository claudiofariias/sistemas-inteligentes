# analysis/boxplots.py

import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

RESULTS_DIR = "results/logs/"
FIGURES_DIR = "results/figures/"
os.makedirs(FIGURES_DIR, exist_ok=True)

def boxplot_from_csv(csv_file, title, xlabel, ylabel, output_name, x_col="value"):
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
    Compara GA vs ACO nas 3 instâncias (Boxplot agrupado).
    """
    ga_path = os.path.join(RESULTS_DIR, "ga_scalability.csv")
    aco_path = os.path.join(RESULTS_DIR, "aco_scalability.csv")

    if not os.path.exists(ga_path) or not os.path.exists(aco_path):
        print("[AVISO] Faltam arquivos de escalabilidade (ga_scalability.csv ou aco_scalability.csv).")
        return

    df_ga = pd.read_csv(ga_path)
    df_ga["Algorithm"] = "GA"
    
    df_aco = pd.read_csv(aco_path)
    df_aco["Algorithm"] = "ACO"

    # Concatenar
    df_final = pd.concat([df_ga, df_aco], ignore_index=True)

    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df_final, x="instance", y="best_cost", hue="Algorithm", palette="coolwarm")
    
    plt.title("Comparação GA vs ACO - Qualidade da Solução")
    plt.xlabel("Instância (Dataset)")
    plt.ylabel("Melhor Custo (Distância)")
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.tight_layout()

    plt.savefig(os.path.join(FIGURES_DIR, "boxplot_comparison_ga_aco.png"))
    plt.close()
    print("[PLOT] Gráfico salvo: boxplot_comparison_ga_aco.png")


if __name__ == "__main__":
    # 1. Análise 1: População e Gerações
    boxplot_from_csv("ga_st70_analysis1.csv", "AG: População e Gerações", "Config (Pop_Gen)", "Custo", "boxplot_ag_analise1.png")

    # 2. Análise 2: Seleção
    boxplot_from_csv("ga_st70_analysis2.csv", "AG: Método de Seleção", "Método", "Custo", "boxplot_ag_analise2_selecao.png")

    # 3. Análise 3: Mutação (Tipo e Taxa)
    # Dica: Podemos concatenar tipo e taxa para o eixo X
    path_mut = os.path.join(RESULTS_DIR, "ga_st70_analysis3.csv")
    if os.path.exists(path_mut):
        df = pd.read_csv(path_mut)
        df["config"] = df["mutation_type"] + " (" + df["rate"].astype(str) + ")"
        plt.figure(figsize=(10, 6))
        sns.boxplot(data=df, x="config", y="best_cost", palette="Set3")
        plt.title("AG: Operadores de Mutação")
        plt.tight_layout()
        plt.savefig(os.path.join(FIGURES_DIR, "boxplot_ag_analise3_mutacao.png"))
        plt.close()
        print("[PLOT] Gráfico salvo: boxplot_ag_analise3_mutacao.png")

    # 4. Análise 4: Elitismo
    boxplot_from_csv("ga_st70_analysis4.csv", "AG: Taxa de Elitismo", "Taxa de Elitismo", "Custo", "boxplot_ag_analise4_elitismo.png", x_col="elite_rate")

    # 5. ACO: Parâmetros Alpha/Beta
    boxplot_from_csv("aco_st70_analysis.csv", "ACO: Parâmetros Alpha e Beta", "Config (Alpha_Beta)", "Custo", "boxplot_aco_analise_params.png")

    # 6. Comparação Final (Escalabilidade)
    plot_scalability_comparison()