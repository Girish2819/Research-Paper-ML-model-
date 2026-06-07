import random
import math
from src.data_loader import load_route_data


def distance(a, b):
    return math.sqrt(
        (a["lat"] - b["lat"]) ** 2 +
        (a["lng"] - b["lng"]) ** 2
    )


def route_distance(route, stops):
    total = 0

    for i in range(len(route) - 1):
        total += distance(
            stops[route[i]],
            stops[route[i + 1]]
        )

    return total


def crossover(parent1, parent2):

    size = len(parent1)

    start, end = sorted(
        random.sample(range(size), 2)
    )

    child = [None] * size

    child[start:end] = parent1[start:end]

    ptr = 0

    for city in parent2:

        if city not in child:

            while child[ptr] is not None:
                ptr += 1

            child[ptr] = city

    return child


def mutate(route, mutation_rate=0.05):

    if random.random() < mutation_rate:

        i, j = random.sample(
            range(len(route)),
            2
        )

        route[i], route[j] = route[j], route[i]

    return route


def run_ga():

    route_data = load_route_data()

    route_id = list(route_data.keys())[0]

    stops = route_data[route_id]["stops"]

    depot = None
    customers = []

    for sid, stop in stops.items():

        if stop["type"] == "Station":
            depot = sid

        else:
            customers.append(sid)

    population_size = 50
    generations = 100

    population = []

    for _ in range(population_size):

        route = customers.copy()

        random.shuffle(route)

        population.append(route)

    for _ in range(generations):

        population.sort(
            key=lambda r:
            route_distance(
                [depot] + r + [depot],
                stops
            )
        )

        new_population = population[:10]

        while len(new_population) < population_size:

            p1 = random.choice(
                population[:20]
            )

            p2 = random.choice(
                population[:20]
            )

            child = crossover(
                p1,
                p2
            )

            child = mutate(child)

            new_population.append(child)

        population = new_population

    best = population[0]

    best_route = [depot] + best + [depot]

    best_distance = route_distance(
        best_route,
        stops
    )

    return best_route, best_distance