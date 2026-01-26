import random
import math
import time
from core.route_cost import route_cost


def generate_initial_solution(num_cities):
    solution = list(range(num_cities))
    random.shuffle(solution)
    return solution


def get_neighbor(solution, method="swap"):
    neighbor = solution[:]
    i, j = random.sample(range(len(solution)), 2)

    if method == "swap":
        neighbor[i], neighbor[j] = neighbor[j], neighbor[i]

    elif method == "inversion":
        if i > j:
            i, j = j, i
        neighbor[i:j] = reversed(neighbor[i:j])

    return neighbor


def simulated_annealing(
    cities,
    initial_temp=1000,
    cooling_rate=0.995,
    min_temp=1e-3,
    neighbor_method="swap",
    max_time=None
):
    start_time = time.time()

    num_cities = len(cities)

    current_solution = generate_initial_solution(num_cities)
    current_cost = route_cost(current_solution, cities)

    best_solution = current_solution[:]
    best_cost = current_cost

    temperature = initial_temp
    convergence = []

    while temperature > min_temp:
        if max_time and (time.time() - start_time) > max_time:
            break

        neighbor = get_neighbor(current_solution, neighbor_method)
        neighbor_cost = route_cost(neighbor, cities)
        delta = neighbor_cost - current_cost

        if delta < 0 or random.random() < math.exp(-delta / temperature):
            current_solution = neighbor
            current_cost = neighbor_cost

            if current_cost < best_cost:
                best_solution = current_solution[:]
                best_cost = current_cost

        convergence.append(best_cost)
        temperature *= cooling_rate

    return best_solution, best_cost, convergence
