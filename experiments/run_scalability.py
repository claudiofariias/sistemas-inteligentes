# experiments/run_scalability.py
# ------------------------------------------------------------------
# Script de execução do Experimento de Escalabilidade (AG).
#
# Objetivo:
# Avaliar o desempenho e a robustez do Algoritmo Genético em instâncias
# de tamanhos crescentes (Pequena, Média e Grande).
#
# Instâncias TSPLIB selecionadas:
# 1. st70 (70 cidades): Base de referência.
# 2. eil101 (101 cidades): Teste de médio porte.
# 3. ch130 (130 cidades): Teste de maior complexidade combinatória.
# ------------------------------------------------------------------

import csv
from core.tsp_reader import read_tsp
from genetic_algorithm.ga import GAConfig, run_ga
from genetic_algorithm.selection import tournament_selection
from genetic_algorithm.crossover import ox_crossover
from genetic_algorithm.mutation import inversion_mutation

# Definição das instâncias a serem processadas
INSTANCES = {
    "st70": "data/st70.tsp",
    "eil101": "data/eil101.tsp",
    "ch130": "data/ch130.tsp"
}

# Número de execuções para validade estatística
N_RUNS = 30
output_file = "results/logs/ga_scalability.csv"

# Cálculo para feedback de progresso
TOTAL_RUNS = len(INSTANCES) * N_RUNS
current_run = 1

print("[INFO] Iniciando experimento AG – Análise de Escalabilidade")
print(f"[INFO] Total de execuções planejadas: {TOTAL_RUNS}")

with open(output_file, "w", newline="") as f:
    writer = csv.writer(f)
    
    # Cabeçalho do CSV: Inclui o nome da instância e o número de cidades
    # para permitir correlação entre tamanho do problema (N) e tempo/custo.
    writer.writerow(["run", "instance", "n_cities", "best_cost", "exec_time"])
    f.flush()

    run_id = 1
    
    # Itera sobre cada instância do dicionário
    for name, path in INSTANCES.items():
        # Lê os dados da instância atual
        cities = read_tsp(path)
        n_cities = len(cities)

        print(f"[INFO] Carregando instância: {name} ({n_cities} cidades)...")

        for r in range(N_RUNS):
            # Configuração Adaptativa:
            # Para instâncias maiores (>100 cidades), aumentamos o número de gerações
            # para dar mais tempo ao algoritmo de convergir.
            generations_adaptive = 800 if n_cities > 100 else 500
            
            config = GAConfig(
                pop_size=200,             # População maior para garantir diversidade em espaços grandes
                generations=generations_adaptive,
                crossover_rate=0.9,
                mutation_rate=0.05,
                elite_rate=0.05,
                tournament_k=3
            )

            # Executa o AG com a melhor combinação de operadores identificada anteriormente
            result = run_ga(
                cities,
                config,
                selection_fn=tournament_selection, # Torneio mostrou-se superior
                crossover_fn=ox_crossover,         # OX preserva melhor as arestas
                mutation_fn=inversion_mutation     # Inversão corrige cruzamentos (2-opt)
            )

            # Registra os resultados
            writer.writerow([
                run_id,
                name,
                n_cities,
                result["best_cost"],
                result["exec_time"]
            ])
            f.flush()

            # Feedback visual
            print(
                f"[AG | Scalability] "
                f"Execução {current_run}/{TOTAL_RUNS} | "
                f"Instância={name} | "
                f"Best={result['best_cost']:.2f}"
            )

            run_id += 1
            current_run += 1

print("[INFO] Experimento AG – Escalabilidade finalizado com sucesso")