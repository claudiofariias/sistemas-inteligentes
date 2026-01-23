# experiments/run_ga_analysis_1.py
# ------------------------------------------------------------------
# Script de execução do Experimento 1: Análise de Sensibilidade (População vs Gerações).
#
# Objetivo:
# Avaliar como o tamanho da população e o número de gerações impactam a qualidade
# da solução final e o tempo de execução. Busca-se o "trade-off" ideal entre
# exploração (população maior) e custo computacional.
#
# Metodologia:
# - Grid Search combinando POP_SIZES e GENERATIONS.
# - 30 execuções independentes por configuração para validade estatística.
# - Registro dos dados em CSV para geração posterior de Boxplots.
# ------------------------------------------------------------------

import csv
from core.tsp_reader import read_tsp
from genetic_algorithm.ga import GAConfig, run_ga
from genetic_algorithm.selection import tournament_selection
from genetic_algorithm.crossover import ox_crossover
from genetic_algorithm.mutation import inversion_mutation

# Carrega a instância de teste padrão (st70: 70 cidades)
cities = read_tsp("data/st70.tsp")

# Definição do Espaço de Busca (Grid Search)
POP_SIZES = [50, 100, 200]
GENERATIONS = [300, 500]

# Número de execuções repetidas para garantir relevância estatística (Teorema Central do Limite)
N_RUNS = 30

output_file = "results/logs/ga_st70_analysis1.csv"

# Cálculo do progresso total para feedback visual
TOTAL_RUNS = len(POP_SIZES) * len(GENERATIONS) * N_RUNS
current_run = 1

print("[INFO] Iniciando experimento AG – Análise 1 (População e Gerações)")
print(f"[INFO] Total de execuções planejadas: {TOTAL_RUNS}")

# Abre o arquivo CSV em modo de escrita ('w')
with open(output_file, mode="w", newline="") as f:
    writer = csv.writer(f)
    
    # Escreve o cabeçalho do arquivo de log
    # 'parameter' e 'value' são genéricos para facilitar o plot no pandas/seaborn depois
    writer.writerow(["run", "parameter", "value", "best_cost", "exec_time"])
    f.flush()

    run_id = 1
    
    # Loop aninhado para cobrir todas as combinações de parâmetros
    for pop in POP_SIZES:
        for gen in GENERATIONS:
            for r in range(N_RUNS):
                
                # Configura o algoritmo com a combinação atual
                config = GAConfig(
                    pop_size=pop,
                    generations=gen,
                    crossover_rate=0.9,
                    mutation_rate=0.05,
                    elite_rate=0.05,
                    tournament_k=3
                )

                # Executa o AG com configuração padrão de operadores (Torneio, OX, Inversão)
                result = run_ga(
                    cities,
                    config,
                    selection_fn=tournament_selection,
                    crossover_fn=ox_crossover,
                    mutation_fn=inversion_mutation
                )

                # Registra os resultados no CSV
                # A coluna 'value' combina "Pop_Gen" (ex: "50_300") para agrupar no gráfico
                writer.writerow([
                    run_id,
                    "pop_gen",
                    f"{pop}_{gen}",
                    result["best_cost"],
                    result["exec_time"]
                ])
                f.flush() # Força a gravação no disco imediatamente

                # Feedback de progresso no terminal
                print(
                    f"[AG | Analysis 1] "
                    f"Execução {current_run}/{TOTAL_RUNS} | "
                    f"Pop={pop} | Gen={gen} | "
                    f"Best={result['best_cost']:.2f}"
                )

                run_id += 1
                current_run += 1

print(f"[INFO] Experimento finalizado. Resultados salvos em: {output_file}")