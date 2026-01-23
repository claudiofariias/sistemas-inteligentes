# core/visualization.py
# ------------------------------------------------------------------
# Módulo responsável pela visualização gráfica das soluções.
# Utiliza a biblioteca Matplotlib para plotar as cidades e as rotas
# encontradas pelos algoritmos no plano cartesiano 2D.
# ------------------------------------------------------------------

import matplotlib.pyplot as plt

def plot_route(cities, route, title="Rota do Caixeiro Viajante"):
    """
    Plota a rota do Caixeiro Viajante em um gráfico 2D.
    
    A função desenha os pontos (cidades) e as arestas que formam o ciclo,
    garantindo visualmente que a rota é fechada (retorna ao início).

    Args:
        cities (list[dict]): Lista de cidades contendo as coordenadas 'x' e 'y'.
        route (list[int]): Lista ordenada de índices representando o caminho percorrido.
        title (str, optional): Título a ser exibido no topo do gráfico. 
                               Default é "Rota do Caixeiro Viajante".
    
    Returns:
        None: A função exibe o gráfico em uma janela interativa (plt.show()).
    """
    # Constrói as listas de coordenadas X e Y na ordem da rota
    # Adiciona o primeiro ponto ao final para fechar o ciclo visualmente
    x = [cities[i]['x'] for i in route] + [cities[route[0]]['x']]
    y = [cities[i]['y'] for i in route] + [cities[route[0]]['y']]

    plt.figure(figsize=(8, 6))
    
    # Plota a linha conectando os pontos e marca cada cidade com um círculo ('o')
    plt.plot(x, y, marker='o', linestyle='-', color='b', markersize=5, alpha=0.7)
    
    # Destaca a cidade de partida (índice 0 da rota) em vermelho para referência
    start_city = cities[route[0]]
    plt.plot(start_city['x'], start_city['y'], marker='D', color='r', markersize=7, label='Início')

    plt.title(title)
    plt.xlabel("Coordenada X")
    plt.ylabel("Coordenada Y")
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.show()