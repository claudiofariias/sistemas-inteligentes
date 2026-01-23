# second_algorithm/ant.py
# ------------------------------------------------------------------
# Módulo que define o agente "Formiga" (Ant) para o algoritmo ACO.
# A formiga é um agente construtivo que constrói uma solução (rota)
# passo a passo, mantendo uma memória das cidades já visitadas.
# ------------------------------------------------------------------

class Ant:
    """
    Representa uma formiga individual no algoritmo de Otimização por Colônia de Formigas.
    
    Cada formiga funciona como um agente construtor que:
    1. Inicia em uma cidade aleatória.
    2. Constrói uma solução completa (rota) movendo-se de cidade em cidade.
    3. Mantém uma lista tabu (memória) das cidades visitadas para evitar ciclos.

    Attributes:
        route (List[int]): A sequência de cidades visitadas até o momento.
        visited (Set[int]): Um conjunto (hash set) das cidades visitadas para
                            verificação rápida (O(1)) de disponibilidade.
    """

    def __init__(self, start_city):
        """
        Inicializa a formiga posicionando-a na cidade de partida.

        Args:
            start_city (int): O índice da cidade onde a formiga começa sua jornada.
        """
        # A rota começa com a cidade inicial
        self.route = [start_city]
        
        # A lista de visitados é iniciada para garantir que não voltemos à origem imediatamente
        self.visited = {start_city}

    def visit_city(self, city):
        """
        Registra o movimento da formiga para uma nova cidade.
        Atualiza tanto a rota sequencial quanto o conjunto de cidades visitadas.

        Args:
            city (int): O índice da próxima cidade a ser visitada.
        """
        self.route.append(city)
        self.visited.add(city)