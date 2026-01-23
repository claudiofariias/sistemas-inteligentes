# genetic_algorithm/elitism.py
# ------------------------------------------------------------------
# Módulo responsável pela estratégia de Elitismo.
# O elitismo garante que as melhores soluções encontradas em uma geração
# sejam preservadas inalteradas para a próxima, garantindo que a qualidade
# da melhor solução nunca diminua (convergência monotônica).
# ------------------------------------------------------------------

from typing import List, Tuple

def apply_elitism(population: List[List[int]],
                  costs: List[float],
                  elite_rate: float) -> Tuple[List[List[int]], List[float]]:
    """
    Seleciona os melhores indivíduos da população atual para serem preservados.

    A função ordena a população baseada no custo (menor é melhor) e seleciona
    uma porcentagem superior definida por 'elite_rate'.

    Importante:
    Os indivíduos selecionados são copiados (deep copy via slicing [:]).
    Isso impede que modificações futuras (como mutação na nova geração)
    afetem os indivíduos de elite originais.

    Args:
        population (List[List[int]]): A população atual de rotas.
        costs (List[float]): Lista de custos correspondentes a cada indivíduo.
        elite_rate (float): A proporção da população a ser preservada (0.0 a 1.0).
                            Ex: 0.05 preserva os top 5%.

    Returns:
        Tuple[List[List[int]], List[float]]:
            - Uma lista contendo as cópias das rotas de elite.
            - Uma lista com os custos dessas rotas.
            Retorna listas vazias se elite_rate <= 0.
    """
    # Se a taxa for zero ou negativa, não há elitismo
    if elite_rate <= 0:
        return [], []

    # Calcula quantos indivíduos serão preservados (pelo menos 1 se a taxa > 0)
    n_elite = max(1, int(len(population) * elite_rate))

    # Obtém os índices ordenados pelo custo (do menor para o maior)
    idx_sorted = sorted(range(len(population)), key=lambda i: costs[i])

    # Seleciona os índices dos 'n_elite' melhores
    elite_idx = idx_sorted[:n_elite]

    # Cria cópias independentes das rotas (crucial para evitar referência)
    elites = [population[i][:] for i in elite_idx]
    
    # Coleta os custos correspondentes
    elite_costs = [costs[i] for i in elite_idx]

    return elites, elite_costs