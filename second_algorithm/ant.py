# second_algorithm/ant.py

class Ant:
    """
    Representa uma formiga no ACO.
    Usado para fins conceituais e explicativos.
    """

    def __init__(self, start_city):
        self.route = [start_city]
        self.visited = {start_city}

    def visit_city(self, city):
        self.route.append(city)
        self.visited.add(city)
