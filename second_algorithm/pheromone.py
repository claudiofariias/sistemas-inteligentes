# second_algorithm/pheromone.py

class PheromoneMatrix:
    """
    Estrutura conceitual da matriz de feromônios do ACO.
    """

    def __init__(self, n_cities, initial_value=1.0):
        self.matrix = [
            [initial_value for _ in range(n_cities)]
            for _ in range(n_cities)
        ]

    def evaporate(self, rate):
        for i in range(len(self.matrix)):
            for j in range(len(self.matrix)):
                self.matrix[i][j] *= (1 - rate)

    def deposit(self, route, value):
        for i in range(len(route)):
            a = route[i]
            b = route[(i + 1) % len(route)]
            self.matrix[a][b] += value
            self.matrix[b][a] += value
