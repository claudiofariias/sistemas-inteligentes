# experiments/run_ga_analysis_3.py
# ------------------------------------------------------------------
# Script de execução do Experimento 3: Análise de Mutação.
#
# Objetivo:
# 1. Comparar operadores: Troca (Swap) vs Inversão (Inversion).
#    - Hipótese: Inversão deve ser superior no TSP pois preserva arestas
#      adjacentes (sub-rotas), funcionando como um movimento 2-opt.
# 2. Comparar taxas: 1% (0.01) vs 5% (0.05).
#    - Hipótese: Taxas muito baixas podem causar estagnação; taxas altas
#      podem transformar o AG em uma busca aleatória.
# ------------------------------------------------------------------

import csv
from core.tsp_reader import read_tsp
from genetic_algorithm.ga import GAConfig, run_ga
from genetic_algorithm.selection import tournament_selection
from genetic_algorithm.crossover import ox_crossover
from genetic_algorithm.mutation import inversion_mutation, swap_mutation

# Carrega a instância de teste padrão
cities = read_tsp("data/st70.tsp")

# Definição dos Operadores a serem testados
MUTATION_OPS = {
    "inversion": inversion_mutation,
    "swap": swap_mutation
}

# Definição das Taxas de Mutação (1% e 5%)
MUTATION_RATES = [0.01, 0.05]

# Número de execuções para validade estatística
N_RUNS = 30

output_file = "results/logs/ga_st70_analysis3.csv"

# Cálculo do total de execuções para feedback
TOTAL_RUNS = len(MUTATION_OPS) * len(MUTATION_RATES) * N_RUNS
current_run = 1

print("[INFO] Iniciando experimento AG – Análise 3 (Operadores e Taxas de Mutação)")
print(f"[INFO] Total de execuções planejadas: {TOTAL_RUNS}")

with open(output_file, "w", newline="") as f:
    writer = csv.writer(f)
    
    # O cabeçalho inclui colunas específicas para o tipo e a taxa de mutação
    writer.writerow(["run", "mutation_type", "rate", "best_cost", "exec_time"])
    f.flush()
    
    run_id = 1
    
    # Loop principal: Itera sobre os tipos de mutação
    for m_name, m_fn in MUTATION_OPS.items():
        # Loop secundário: Itera sobre as taxas
        for rate in MUTATION_RATES:
            
            print(f"   > Iniciando bloco: {m_name} com taxa {rate}...")
            
            for r in range(N_RUNS):
                # Fixamos os demais parâmetros (População=100, Gerações=500)
                # baseados em um "bom senso" adquirido nas análises anteriores,
                # para isolar apenas o efeito da mutação.
                config = GAConfig(
                    pop_size=100,
                    generations=500,
                    crossover_rate=0.9,
                    mutation_rate=rate,     # Variável de teste atual
                    elite_rate=0.05,
                    tournament_k=3
                )
                
                result = run_ga(
                    cities, 
                    config,
                    selection_fn=tournament_selection,
                    crossover_fn=ox_crossover,
                    mutation_fn=m_fn        # Função de mutação atual
                )
                
                # Registra os resultados
                # A coluna 'config' do gráfico será derivada de 'mutation_type' e 'rate'
                writer.writerow([
                    run_id, 
                    m_name, 
                    rate, 
                    result["best_cost"], 
                    result["exec_time"]
                ])
                f.flush() # Garante a escrita no disco

                # Feedback visual a cada 5 execuções para não poluir demais o log
                if r % 5 == 0:
                     print(
                        f"[AG | Analysis 3] "
                        f"Execução {current_run}/{TOTAL_RUNS} | "
                        f"Op={m_name} | Rate={rate} | "
                        f"Best={result['best_cost']:.2f}"
                    )
                
                run_id += 1
                current_run += 1

print(f"[INFO] Experimento finalizado. Resultados salvos em: {output_file}")