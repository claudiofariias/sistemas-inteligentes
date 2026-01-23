# analysis/boxplots.py
# ------------------------------------------------------------------
# Módulo responsável pela geração de Boxplots (Diagramas de Caixa).
#
# Objetivo:
# Visualizar a distribuição estatística dos resultados (30 execuções).
# O Boxplot é fundamental para analisar a estabilidade e robustez dos
# algoritmos, mostrando mediana, quartis e outliers, indo além de
# apenas mostrar o "melhor valor".
# ------------------------------------------------------------------

import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Definição de diretórios de entrada (logs) e saída (imagens)
RESULTS_DIR = "results/logs/"
FIGURES_DIR = "results/figures/"
os.makedirs(FIGURES_DIR, exist_ok=True)

def boxplot_from_csv(csv_file, title, xlabel, ylabel, output_name, x_col="value"):
    """
    Gera um Boxplot genérico a partir de um arquivo CSV.

    Args:
        csv_file (str): Nome do arquivo CSV dentro da pasta results/logs.
        title (str): Título do gráfico.
        xlabel (str): Rótulo do eixo X.
        ylabel (str): Rótulo do eixo Y.
        output_name (str): Nome do arquivo de imagem a ser salvo.
        x_col (str): Nome da coluna do CSV usada para o eixo X (categorias).
    """
    path = os.path.join(RESULTS_DIR, csv_file)
    
    # Verificação de segurança para evitar falhas se o experimento não foi rodado
    if not os.path.exists(path):
        print(f"[AVISO] Arquivo {csv_file} não encontrado. Pulei este gráfico.")
        return

    # Carrega dados usando Pandas
    df = pd.read_csv(path)

    # Configuração da plotagem com Seaborn
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x=x_col, y="best_cost", palette="Set2")
    
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.tight_layout()

    # Salva e limpa a figura para liberar memória
    plt.savefig(os.path.join(FIGURES_DIR, output_name))
    plt.close()
    print(f"[PLOT] Gráfico salvo: {output_name}")

def plot_scalability_comparison():
    """
    Gera o gráfico de comparação final: GA vs ACO.
    
    Lógica:
    1. Lê os arquivos de escalabilidade de ambos os algoritmos.
    2. Adiciona uma coluna identificadora 'Algorithm'.
    3. Concatena os DataFrames.
    4. Usa o parâmetro 'hue' do Seaborn para agrupar as barras lado a lado.
    """
    ga_path = os.path.join(RESULTS_DIR, "ga_scalability.csv")
    aco_path = os.path.join(RESULTS_DIR, "aco_scalability.csv")

    if not os.path.exists(ga_path) or not os.path.exists(aco_path):
        print("[AVISO] Faltam arquivos de escalabilidade (ga_scalability.csv ou aco_scalability.csv).")
        return

    # Leitura e rotulagem
    df_ga = pd.read_csv(ga_path)
    df_ga["Algorithm"] = "GA"
    
    df_aco = pd.read_csv(aco_path)
    df_aco["Algorithm"] = "ACO"

    # Fusão dos dados
    df_final = pd.concat([df_ga, df_aco], ignore_index=True)

    plt.figure(figsize=(10, 6))
    
    # O parametro 'hue' cria a distinção de cores entre GA e ACO para cada instância
    sns.boxplot(data=df_final, x="instance", y="best_cost", hue="Algorithm", palette="coolwarm")
    
    plt.title("Comparação GA vs ACO - Qualidade da Solução (30 Execuções)")
    plt.xlabel("Instância (Dataset)")
    plt.ylabel("Melhor Custo (Distância)")
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.tight_layout()

    plt.savefig(os.path.join(FIGURES_DIR, "boxplot_comparison_ga_aco.png"))
    plt.close()
    print("[PLOT] Gráfico salvo: boxplot_comparison_ga_aco.png")


if __name__ == "__main__":
    # 1. Análise 1: População e Gerações
    boxplot_from_csv(
        "ga_st70_analysis1.csv", 
        "AG: População e Gerações", 
        "Config (Pop_Gen)", 
        "Custo", 
        "boxplot_ag_analise1.png"
    )

    # 2. Análise 2: Seleção
    boxplot_from_csv(
        "ga_st70_analysis2.csv", 
        "AG: Método de Seleção", 
        "Método", 
        "Custo", 
        "boxplot_ag_analise2_selecao.png"
    )

    # 3. Análise 3: Mutação (Tipo e Taxa)
    # Lógica customizada: Precisamos combinar duas colunas (Tipo e Taxa)
    # para formar um rótulo único no Eixo X.
    path_mut = os.path.join(RESULTS_DIR, "ga_st70_analysis3.csv")
    if os.path.exists(path_mut):
        df = pd.read_csv(path_mut)
        # Cria coluna combinada. Ex: "swap (0.01)"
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
    else:
        print("[AVISO] Arquivo de mutação não encontrado.")

    # 4. Análise 4: Elitismo
    boxplot_from_csv(
        "ga_st70_analysis4.csv", 
        "AG: Taxa de Elitismo", 
        "Taxa de Elitismo", 
        "Custo", 
        "boxplot_ag_analise4_elitismo.png", 
        x_col="elite_rate"
    )

    # 5. ACO: Parâmetros Alpha/Beta
    boxplot_from_csv(
        "aco_st70_analysis.csv", 
        "ACO: Parâmetros Alpha e Beta", 
        "Config (Alpha_Beta)", 
        "Custo", 
        "boxplot_aco_analise_params.png"
    )

    # 6. Comparação Final (Escalabilidade)
    plot_scalability_comparison()