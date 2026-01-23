# experiments/run_ga_analysis_4.py
# ------------------------------------------------------------------
# Script de execução do Experimento 4: Análise de Elitismo.
#
# Objetivo:
# Avaliar o impacto da preservação da elite (melhores indivíduos) na
# convergência do algoritmo.
#
# Configurações testadas:
# 1. 0.0 (0%): Sem elitismo (substituição geracional total). Risco de perder boas soluções.
# 2. 0.05 (5%): Elitismo conservador. Preserva o topo sem dominar a população.
# 3. 0.10 (10%): Elitismo agressivo. Pode acelerar convergência mas reduzir diversidade.
# ------------------------------------------------------------------

import csv
from core.tsp_reader import read_tsp
from genetic_algorithm.ga import GAConfig, run_ga
from genetic_algorithm.selection import tournament_selection
from genetic_algorithm.crossover import ox_crossover
from genetic_algorithm.mutation import inversion_mutation

# Carrega a instância de teste padrão
cities = read_tsp("data/st70.tsp")

# Definição das taxas de elitismo exigidas na especificação do projeto
ELITE_RATES = [0.0, 0.05, 0.10]

# Número de execuções independentes para validade estatística
N_RUNS = 30
output_file = "results/logs/ga_st70_analysis4.csv"

# Cálculo para feedback de progresso
TOTAL_RUNS = len(ELITE_RATES) * N_RUNS
current_run = 1

print("[INFO] Iniciando experimento AG – Análise 4 (Taxa de Elitismo)")
print(f"[INFO] Total de execuções planejadas: {TOTAL_RUNS}")

with open(output_file, "w", newline="") as f:
    writer = csv.writer(f)
    
    # Cabeçalho do CSV focado na variável de interesse: elite_rate
    writer.writerow(["run", "elite_rate", "best_cost", "exec_time"])
    
    run_id = 1
    
    # Loop principal: Itera sobre as taxas de elitismo
    for rate in ELITE_RATES:
        print(f"   > Iniciando bloco: Taxa de Elitismo {rate*100:.1f}%...")
        
        for r in range(N_RUNS):
            # Configuração fixa baseada nos melhores parâmetros encontrados nas análises anteriores:
            # - População: 100
            # - Gerações: 500
            # - Mutação: 5% (Inversão)
            # - Seleção: Torneio
            config = GAConfig(
                pop_size=100, 
                generations=500, 
                crossover_rate=0.9, 
                mutation_rate=0.05, 
                elite_rate=rate,      # Variável de teste atual
                tournament_k=3
            )
            
            result = run_ga(
                cities, 
                config,
                selection_fn=tournament_selection,
                crossover_fn=ox_crossover,
                mutation_fn=inversion_mutation
            )
            
            # Registra os resultados
            writer.writerow([
                run_id, 
                rate, 
                result["best_cost"], 
                result["exec_time"]
            ])
            f.flush() # Garante a escrita imediata no disco

            # Feedback visual a cada 10 execuções
            if r % 10 == 0:
                 print(
                    f"[AG | Analysis 4] "
                    f"Execução {current_run}/{TOTAL_RUNS} | "
                    f"Elite={rate:.2f} | "
                    f"Best={result['best_cost']:.2f}"
                )
            
            run_id += 1
            current_run += 1

print(f"[INFO] Experimento finalizado. Resultados salvos em: {output_file}")