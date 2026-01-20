# core/distance.py
import math

def euclidean_distance(city_a, city_b):
    return math.sqrt(
        (city_a['x'] - city_b['x']) ** 2 +
        (city_a['y'] - city_b['y']) ** 2
    )
