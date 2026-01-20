# core/visualization.py
import matplotlib.pyplot as plt

def plot_route(cities, route, title="Rota do Caixeiro Viajante"):
    x = [cities[i]['x'] for i in route] + [cities[route[0]]['x']]
    y = [cities[i]['y'] for i in route] + [cities[route[0]]['y']]

    plt.figure(figsize=(8, 6))
    plt.plot(x, y, marker='o')
    plt.title(title)
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)
    plt.show()
