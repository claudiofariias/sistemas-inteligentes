# second_algorithm/pheromone.py
# ------------------------------------------------------------------
# Módulo responsável pelo gerenciamento da Matriz de Feromônios.
# O feromônio representa a memória coletiva da colônia, sendo atualizado
# dinamicamente com base na qualidade das soluções encontradas (reforço)
# e na passagem do tempo (evaporação).
# ------------------------------------------------------------------

class PheromoneMatrix:
    """
    Classe que encapsula a lógica e a estrutura de dados da matriz de feromônios.
    
    Serve como uma abstração para a 'memória estigmérgica' do sistema, onde
    as formigas modificam o ambiente para influenciar o comportamento das outras.

    Attributes:
        matrix (List[List[float]]): Grade N x N onde matrix[i][j] armazena
                                    a intensidade do feromônio na aresta entre i e j.
    """

    def __init__(self, n_cities, initial_value=1.0):
        """
        Inicializa a matriz de feromônios com um valor base uniforme.

        Args:
            n_cities (int): Número total de cidades do problema.
            initial_value (float, optional): Intensidade inicial do rastro.
                                             Deve ser > 0 para que as probabilidades
                                             iniciais de transição não sejam nulas.
        """
        self.matrix = [
            [initial_value for _ in range(n_cities)]
            for _ in range(n_cities)
        ]

    def evaporate(self, rate):
        """
        Aplica a evaporação global em todas as trilhas de feromônio.
        
        A evaporação é um mecanismo de 'esquecimento' crucial para evitar 
        que o algoritmo convirja prematuramente para máximos locais, permitindo
        que caminhos antigos e menos eficientes percam atratividade.

        Args:
            rate (float): Taxa de evaporação (rho), entre 0.0 e 1.0.
                          Ex: 0.5 significa que 50% do rastro desaparece a cada ciclo.
        """
        for i in range(len(self.matrix)):
            for j in range(len(self.matrix)):
                self.matrix[i][j] *= (1 - rate)

    def deposit(self, route, value):
        """
        Deposita feromônio nas arestas que compõem uma rota específica.

        No ACO padrão, a quantidade 'value' depositada é inversamente proporcional
        ao custo da rota (Q / L_k), reforçando mais intensamente os caminhos curtos.

        Args:
            route (List[int]): A sequência de cidades visitadas pela formiga.
            value (float): A quantidade de feromônio a ser adicionada (delta_tau).
        """
        for i in range(len(route)):
            a = route[i]
            # Conecta a cidade atual à próxima, usando módulo para fechar o ciclo
            b = route[(i + 1) % len(route)]
            
            # Atualização simétrica: como o grafo é não-direcionado,
            # o feromônio em A->B é o mesmo que em B->A.
            self.matrix[a][b] += value
            self.matrix[b][a] += value