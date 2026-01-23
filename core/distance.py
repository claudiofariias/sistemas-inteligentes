# core/distance.py
# ------------------------------------------------------------------
# Módulo utilitário para cálculos geométricos e métricas de distância.
# Centraliza a lógica de cálculo de custo entre nós do grafo (cidades).
# ------------------------------------------------------------------

import math

def euclidean_distance(city_a, city_b):
    """
    Calcula a distância euclidiana (linha reta) entre duas cidades no plano cartesiano 2D.

    Utiliza a fórmula padrão da geometria analítica:
    d = sqrt((x_a - x_b)^2 + (y_a - y_b)^2)

    Args:
        city_a (dict): Dicionário representando a primeira cidade.
                       Espera-se que contenha as chaves 'x' e 'y' (coordenadas).
        city_b (dict): Dicionário representando a segunda cidade.
                       Espera-se que contenha as chaves 'x' e 'y'.

    Returns:
        float: O valor escalar da distância entre os dois pontos.
    """
    return math.sqrt(
        (city_a['x'] - city_b['x']) ** 2 +
        (city_a['y'] - city_b['y']) ** 2
    )