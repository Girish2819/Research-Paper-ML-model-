import random

from src.data_loader import load_route_data
from src.metrics import route_distance
from src.two_opt import run_two_opt


# --------------------------------------------------
# ORDERED CROSSOVER (OX)
# --------------------------------------------------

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


# --------------------------------------------------
# MUTATION
# --------------------------------------------------

def mutate(route, mutation_rate=0.10):

    route = route.copy()

    if random.random() < mutation_rate:

        i, j = random.sample(
            range(len(route)),
            2
        )

        route[i], route[j] = (
            route[j],
            route[i]
        )

    return route


# --------------------------------------------------
# TOURNAMENT SELECTION
# --------------------------------------------------

def tournament_selection(
    population,
    fitness_scores,
    k=5
):

    selected = random.sample(
        list(zip(population, fitness_scores)),
        k
    )

    selected.sort(
        key=lambda x: x[1],
        reverse=True
    )

    return selected[0][0]


# --------------------------------------------------
# FITNESS
# --------------------------------------------------

def fitness(
    chromosome,
    stops,
    depot
):

    full_route = (
        [depot]
        + chromosome
        + [depot]
    )

    return 1 / (
        route_distance(
            full_route,
            stops
        )
        + 1e-9
    )


# --------------------------------------------------
# MEMETIC GA
# --------------------------------------------------

def run_memetic_ga():

    route_data = load_route_data()

    route_id = list(
        route_data.keys()
    )[0]

    stops = route_data[
        route_id
    ]["stops"]

    # Best route from 2-opt
    nn_distance, opt_distance, base_route = run_two_opt()

    print(
        f"Starting from 2-Opt route: "
        f"{opt_distance:.6f}"
    )

    depot = base_route[0]

    # Remove depot from chromosome
    customers = base_route[1:-1]

    population_size = 100
    generations = 200
    elite_size = 10

    population = []

    # ----------------------------------
    # Create initial population
    # ----------------------------------

    for _ in range(population_size):

        chromosome = customers.copy()

        for _ in range(5):

            i, j = random.sample(
                range(len(chromosome)),
                2
            )

            chromosome[i], chromosome[j] = (
                chromosome[j],
                chromosome[i]
            )

        population.append(
            chromosome
        )

    best_chromosome = customers.copy()

    best_distance = route_distance(
        base_route,
        stops
    )

    # ----------------------------------
    # Evolution
    # ----------------------------------

    for generation in range(
        generations
    ):

        fitness_scores = []

        for chromosome in population:

            fitness_scores.append(
                fitness(
                    chromosome,
                    stops,
                    depot
                )
            )

        ranked = sorted(
            zip(
                population,
                fitness_scores
            ),
            key=lambda x: x[1],
            reverse=True
        )

        current_best = ranked[0][0]

        current_route = (
            [depot]
            + current_best
            + [depot]
        )

        current_distance = (
            route_distance(
                current_route,
                stops
            )
        )

        if current_distance < best_distance:

            best_distance = (
                current_distance
            )

            best_chromosome = (
                current_best.copy()
            )

        if generation % 20 == 0:

            print(
                f"Generation {generation}: "
                f"{best_distance:.6f}"
            )

        # Elitism
        new_population = [
            chromosome.copy()
            for chromosome, _
            in ranked[:elite_size]
        ]

        while len(
            new_population
        ) < population_size:

            parent1 = (
                tournament_selection(
                    population,
                    fitness_scores
                )
            )

            parent2 = (
                tournament_selection(
                    population,
                    fitness_scores
                )
            )

            child = (
                ordered_crossover(
                    parent1,
                    parent2
                )
            )

            child = mutate(child)

            new_population.append(
                child
            )

        population = (
            new_population
        )

    best_route = (
        [depot]
        + best_chromosome
        + [depot]
    )

    return (
        best_route,
        best_distance
    )