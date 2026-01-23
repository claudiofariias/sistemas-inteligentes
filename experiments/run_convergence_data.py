# experiments/run_convergence_data.py
# ------------------------------------------------------------------
# Script auxiliar para geração de dados de Convergência.
#
# Objetivo:
# Executar rodadas únicas e controladas (com seed fixa) dos algoritmos
# para capturar o histórico passo a passo (geração a geração) da
# melhor solução e da média da população.
#
# Os arquivos CSV gerados por este script são utilizados para plotar
# os gráficos de linha (Line Plots) que mostram a velocidade de
# aprendizado e a estabilidade dos algoritmos.
# ------------------------------------------------------------------

import csv
import os
from core.tsp_reader import read_tsp
from genetic_algorithm.ga import GAConfig, run_ga
from genetic_algorithm.selection import tournament_selection
from genetic_algorithm.crossover import ox_crossover
from genetic_algorithm.mutation import inversion_mutation
from second_algorithm.aco import run_aco

# Garante que o diretório de saída existe para evitar erros de "File not found"
os.makedirs("results/logs", exist_ok=True)

# Carrega a instância st70 para os testes de convergência
cities = read_tsp("data/st70.tsp")

def save_convergence_data(filename, history_best, history_avg):
    """
    Função utilitária para salvar o histórico de execução em CSV.
    
    Args:
        filename (str): Nome do arquivo de saída.
        history_best (list): Lista com o melhor custo de cada geração.
        history_avg (list): Lista com o custo médio de cada geração.
    """
    filepath = os.path.join("results/logs", filename)
    
    with open(filepath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["generation", "best_cost", "avg_cost"])
        
        # Itera simultaneamente sobre as duas listas usando zip
        for gen, (best, avg) in enumerate(zip(history_best, history_avg)):
            writer.writerow([gen, best, avg])
            
    print(f"[OK] Dados de convergência salvos em: {filepath}")

# ---------------------------------------------------------
# 1. GA - Com Elitismo (Cenário Ideal)
# ---------------------------------------------------------
print("[INFO] Rodando GA COM Elitismo para capturar convergência...")

# Usamos seed=42 para garantir que o gráfico seja reproduzível e "bonito" para o relatório
config_elite = GAConfig(
    pop_size=100, 
    generations=500, 
    crossover_rate=0.9, 
    mutation_rate=0.05, 
    elite_rate=0.05,    # Elitismo ativado (5%)
    tournament_k=3, 
    seed=42
)

res_elite = run_ga(
    cities, 
    config_elite, 
    tournament_selection, 
    ox_crossover, 
    inversion_mutation
)

save_convergence_data(
    "ga_st70_elitism_convergence.csv", 
    res_elite["history_best"], 
    res_elite["history_avg"]
)

# ---------------------------------------------------------
# 2. GA - Sem Elitismo (Cenário de Controle)
# ---------------------------------------------------------
print("[INFO] Rodando GA SEM Elitismo para demonstrar instabilidade...")

config_no_elite = GAConfig(
    pop_size=100, 
    generations=500, 
    crossover_rate=0.9, 
    mutation_rate=0.05, 
    elite_rate=0.0,     # Elitismo desativado (0%)
    tournament_k=3, 
    seed=42
)

res_no_elite = run_ga(
    cities, 
    config_no_elite, 
    tournament_selection, 
    ox_crossover, 
    inversion_mutation
)

save_convergence_data(
    "ga_st70_no_elitism_convergence.csv", 
    res_no_elite["history_best"], 
    res_no_elite["history_avg"]
)

# ---------------------------------------------------------
# 3. ACO - Convergência Padrão
# ---------------------------------------------------------
print("[INFO] Rodando ACO para capturar curva de aprendizado...")

res_aco = run_aco(
    cities, 
    n_ants=50, 
    n_iterations=200, 
    alpha=1.0, 
    beta=5.0, 
    evaporation_rate=0.5, 
    seed=42
)

save_convergence_data(
    "aco_st70_convergence.csv", 
    res_aco["history_best"], 
    res_aco["history_avg"]
)

print("[INFO] Todos os dados de convergência foram gerados com sucesso.")