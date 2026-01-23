# experiments/run_aco_analysis.py
# ------------------------------------------------------------------
# Script de execução do Experimento ACO: Análise de Sensibilidade (Alpha e Beta).
#
# Objetivo:
# Avaliar como os parâmetros de controle de transição influenciam a busca:
# - Alpha (α): Peso do rastro de feromônio (importância da experiência passada).
# - Beta (β): Peso da heurística (importância da distância local/visibilidade).
#
# Configurações testadas:
# - Alpha: 0.5 (fraco), 1.0 (padrão), 2.0 (forte explotação).
# - Beta: 2.0 (heurística moderada), 5.0 (heurística forte - padrão em literatura).
# ------------------------------------------------------------------

import csv
from core.tsp_reader import read_tsp
from second_algorithm.aco import run_aco

# Carrega a instância de teste padrão
cities = read_tsp("data/st70.tsp")

# Definição do Grid de Parâmetros
ALPHAS = [0.5, 1.0, 2.0]
BETAS = [2.0, 5.0]

# Execuções repetidas para validade estatística
N_RUNS = 30

output_file = "results/logs/aco_st70_analysis.csv"

# Cálculo do total para feedback
TOTAL_RUNS = len(ALPHAS) * len(BETAS) * N_RUNS
current_run = 1

print("[INFO] Iniciando experimento ACO – Análises Paramétricas (α, β)")
print(f"[INFO] Total de execuções planejadas: {TOTAL_RUNS}")

with open(output_file, "w", newline="") as f:
    writer = csv.writer(f)
    
    # Cabeçalho do CSV
    # 'parameter' será 'alpha_beta' e 'value' será algo como '1.0_5.0'
    writer.writerow(["run", "parameter", "value", "best_cost", "exec_time"])
    f.flush()

    run_id = 1
    
    # Loop aninhado para cobrir todas as combinações (Grid Search)
    for alpha in ALPHAS:
        for beta in BETAS:
            for r in range(N_RUNS):

                # Executa o ACO com os parâmetros fixos de colônia (50 formigas, 200 iter)
                # e os parâmetros variáveis de transição (alpha, beta).
                result = run_aco(
                    cities=cities,
                    n_ants=50,
                    n_iterations=200,
                    alpha=alpha,            # Variável de teste 1
                    beta=beta,              # Variável de teste 2
                    evaporation_rate=0.5
                )

                # Registra o resultado combinado para facilitar o plot
                writer.writerow([
                    run_id,
                    "alpha_beta",
                    f"{alpha}_{beta}",
                    result["best_cost"],
                    result["exec_time"]
                ])
                f.flush()

                # Feedback visual
                print(
                    f"[ACO | Analysis] "
                    f"Execução {current_run}/{TOTAL_RUNS} | "
                    f"α={alpha} | β={beta} | "
                    f"Best={result['best_cost']:.2f}"
                )

                run_id += 1
                current_run += 1

print(f"[INFO] Experimento finalizado. Resultados salvos em: {output_file}")