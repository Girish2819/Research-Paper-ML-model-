import random

from src.data_loader import load_route_data
from src.metrics import route_distance


# ---------- INITIAL ROUTE ----------

def get_route_data():

    route_data = load_route_data()

    route_id = list(route_data.keys())[0]

    stops = route_data[route_id]["stops"]

    depot = None
    customers = []

    for stop_id, stop in stops.items():

        if stop["type"] == "Station":
            depot = stop_id
        else:
            customers.append(stop_id)

    return stops, depot, customers


# ---------- FITNESS ----------

def fitness(route, stops):

    return 1 / (
        route_distance(route, stops) + 1e-9
    )


# ---------- ORDERED CROSSOVER ----------

def ordered_crossover(parent1, parent2):

    size = len(parent1)

    start, end = sorted(
        random.sample(range(size), 2)
    )

    child = [None] * size

    child[start:end] = parent1[start:end]

    ptr = 0

    for gene in parent2:

        if gene not in child:

            while child[ptr] is not None:
                ptr += 1

            child[ptr] = gene

    return child


# ---------- MUTATION ----------

def mutate(route, rate=0.10):

    route = route.copy()

    if random.random() < rate:

        i, j = random.sample(
            range(len(route)),
            2
        )

        route[i], route[j] = (
            route[j],
            route[i]
        )

    return route


# ---------- TOURNAMENT ----------

def tournament(population,
               scores,
               k=5):

    candidates = random.sample(
        list(zip(population, scores)),
        k
    )

    candidates.sort(
        key=lambda x: x[1],
        reverse=True
    )

    return candidates[0][0]


# ---------- MAIN GA ----------

def run_ga():

    stops, depot, customers = get_route_data()

    population_size = 100

    generations = 200

    elite_size = 10

    population = []

    for _ in range(population_size):

        chromosome = customers.copy()

        random.shuffle(chromosome)

        population.append(chromosome)

    best_distance = float("inf")
    best_route = None

    for generation in range(generations):

        scores = []

        for chromosome in population:

            full_route = (
                [depot]
                + chromosome
                + [depot]
            )

            scores.append(
                fitness(
                    full_route,
                    stops
                )
            )

        ranked = sorted(
            zip(population, scores),
            key=lambda x: x[1],
            reverse=True
        )

        current_best = ranked[0][0]

        current_distance = route_distance(
            [depot]
            + current_best
            + [depot],
            stops
        )

        if current_distance < best_distance:

            best_distance = current_distance

            best_route = current_best

        new_population = [
            chromosome
            for chromosome, _
            in ranked[:elite_size]
        ]

        while len(new_population) < population_size:

            parent1 = tournament(
                population,
                scores
            )

            parent2 = tournament(
                population,
                scores
            )

            child = ordered_crossover(
                parent1,
                parent2
            )

            child = mutate(child)

            new_population.append(child)

        population = new_population

        if generation % 20 == 0:

            print(
                f"Generation {generation}: "
                f"{best_distance:.4f}"
            )

    final_route = (
        [depot]
        + best_route
        + [depot]
    )

    return final_route, best_distance