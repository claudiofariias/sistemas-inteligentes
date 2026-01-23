# experiments/run_ga_analysis_2.py
# ------------------------------------------------------------------
# Script de execução do Experimento 2: Análise de Operadores de Seleção.
#
# Objetivo:
# Comparar o desempenho de dois métodos clássicos de seleção:
# 1. Torneio (Tournament): Baseado em competição direta (pressão ajustável via k).
# 2. Roleta (Roulette): Baseado em probabilidade proporcional à aptidão.
#
# A hipótese é que o Torneio ofereça melhor convergência para o TSP devido
# à capacidade de manter pressão seletiva constante, enquanto a Roleta pode
# sofrer com problemas de escala de fitness (diferenças pequenas de custo
# geram probabilidades muito parecidas).
# ------------------------------------------------------------------

import csv
from core.tsp_reader import read_tsp
from genetic_algorithm.ga import GAConfig, run_ga
from genetic_algorithm.selection import tournament_selection, roulette_selection
from genetic_algorithm.crossover import ox_crossover
from genetic_algorithm.mutation import inversion_mutation

# Carrega a instância de teste padrão
cities = read_tsp("data/st70.tsp")

# Dicionário mapeando os nomes (para o log) às funções reais
SELECTIONS = {
    "torneio": tournament_selection,
    "roleta": roulette_selection
}

# Configurações fixas para isolar a variável "Seleção"
N_RUNS = 30
output_file = "results/logs/ga_st70_analysis2.csv"

TOTAL_RUNS = len(SELECTIONS) * N_RUNS
current_run = 1

print("[INFO] Iniciando experimento AG – Análise 2 (Métodos de Seleção)")
print(f"[INFO] Total de execuções planejadas: {TOTAL_RUNS}")

with open(output_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["run", "parameter", "value", "best_cost", "exec_time"])
    f.flush()

    run_id = 1
    
    # Itera sobre os métodos de seleção definidos
    for name, sel_fn in SELECTIONS.items():
        for r in range(N_RUNS):

            # Utilizamos uma configuração fixa e robusta (baseada em testes anteriores)
            # para garantir que a única variável de mudança seja o método de seleção.
            config = GAConfig(
                pop_size=150,       # Tamanho médio-alto para boa diversidade
                generations=500,    # Número suficiente para convergência
                crossover_rate=0.9,
                mutation_rate=0.05,
                elite_rate=0.05,
                tournament_k=3      # Usado apenas se a função for 'torneio'
            )

            result = run_ga(
                cities,
                config,
                selection_fn=sel_fn,       # Injeta a função de seleção atual
                crossover_fn=ox_crossover, # Fixa o crossover (OX)
                mutation_fn=inversion_mutation # Fixa a mutação (Inversion)
            )

            # Registra o resultado
            # A coluna 'value' armazena o nome do método (ex: "torneio")
            writer.writerow([
                run_id,
                "selection",
                name,
                result["best_cost"],
                result["exec_time"]
            ])
            f.flush()

            print(
                f"[AG | Analysis 2] "
                f"Execução {current_run}/{TOTAL_RUNS} | "
                f"Seleção={name} | "
                f"Best={result['best_cost']:.2f}"
            )

            run_id += 1
            current_run += 1

print(f"[INFO] Experimento finalizado. Resultados salvos em: {output_file}")