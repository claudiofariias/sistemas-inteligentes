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

    Args:
        csv_file (str): Nome do arquivo CSV de entrada (gerado por run_convergence_data.py).
        title (str): Título do gráfico.
        output_name (str): Nome do arquivo de imagem (.png) de saída.
    """
    path = os.path.join(RESULTS_DIR, csv_file)
    
    # Verificação de segurança: os dados de convergência precisam existir
    if not os.path.exists(path):
        print(f"[ERRO] Arquivo não encontrado: {path}")
        print("DICA: Certifique-se de rodar 'python -m experiments.run_convergence_data' antes deste script.")
        return

    # Carrega os dados históricos
    df = pd.read_csv(path)

    plt.figure(figsize=(10, 6))
    
    # Plota a curva da Melhor Solução (Foco principal da otimização)
    plt.plot(df["generation"], df["best_cost"], label="Melhor Solução (Best)", color="blue", linewidth=2)
    
    # Plota a curva da Média (Diagnóstico de diversidade)
    # Linha tracejada para diferenciar visualmente
    plt.plot(df["generation"], df["avg_cost"], label="Média da População (Avg)", color="orange", linestyle="--", alpha=0.7)

    plt.xlabel("Geração / Iteração")
    plt.ylabel("Custo da Rota (Distância Euclidiana)")
    plt.title(title)
    plt.legend()
    
    # Grid leve para facilitar a leitura de valores
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.tight_layout()

    # Salva o gráfico
    output_path = os.path.join(FIGURES_DIR, output_name)
    plt.savefig(output_path)
    plt.close()
    print(f"[PLOT] Gráfico de convergência salvo em: {output_path}")


if __name__ == "__main__":
    # Gera os três gráficos principais solicitados no relatório

    # 1. GA com Elitismo: Espera-se uma curva azul "lisa" que nunca sobe.
    plot_convergence(
        csv_file="ga_st70_elitism_convergence.csv",
        title="Convergência AG - Com Elitismo (st70)",
        output_name="convergence_ag_elitism_st70.png"
    )

    # 2. GA sem Elitismo: Espera-se uma curva azul ruidosa (pode piorar de uma geração para outra).
    # Este gráfico serve para justificar a necessidade do elitismo.
    plot_convergence(
        csv_file="ga_st70_no_elitism_convergence.csv",
        title="Convergência AG - Sem Elitismo (st70)",
        output_name="convergence_ag_no_elitism_st70.png"
    )

    # 3. ACO: Geralmente converge mais rápido nas primeiras iterações devido à heurística gulosa.
    plot_convergence(
        csv_file="aco_st70_convergence.csv",
        title="Convergência ACO (st70)",
        output_name="convergence_aco_st70.png"
    )