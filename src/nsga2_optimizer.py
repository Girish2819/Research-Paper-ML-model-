import random
import statistics

from src.data_loader import load_route_data
from src.metrics import route_distance
from src.two_opt import run_two_opt


def edge_lengths(route, stops):

    lengths = []

    for i in range(len(route)-1):

        a = stops[route[i]]
        b = stops[route[i+1]]

        d = (
            (a["lat"] - b["lat"])**2
            +
            (a["lng"] - b["lng"])**2
        ) ** 0.5

        lengths.append(d)

    return lengths


def objective_values(route, stops):

    distance = route_distance(
        route,
        stops
    )

    lengths = edge_lengths(
        route,
        stops
    )

    variance = statistics.variance(
        lengths
    )

    return distance, variance


def dominates(a, b):

    return (
        a[0] <= b[0]
        and
        a[1] <= b[1]
        and
        (
            a[0] < b[0]
            or
            a[1] < b[1]
        )
    )


def run_nsga2():

    route_data = load_route_data()

    route_id = list(
        route_data.keys()
    )[0]

    stops = route_data[
        route_id
    ]["stops"]

    _, _, base_route = run_two_opt()

    population = []

    for _ in range(100):

        route = base_route.copy()

        for _ in range(5):

            i, j = random.sample(
                range(
                    1,
                    len(route)-1
                ),
                2
            )

            route[i], route[j] = (
                route[j],
                route[i]
            )

        population.append(route)

    pareto = []

    objectives = []

    for route in population:

        objectives.append(
            objective_values(
                route,
                stops
            )
        )

    for i in range(
        len(population)
    ):

        dominated = False

        for j in range(
            len(population)
        ):

            if i == j:
                continue

            if dominates(
                objectives[j],
                objectives[i]
            ):

                dominated = True
                break

        if not dominated:

            pareto.append(
                (
                    population[i],
                    objectives[i]
                )
            )

    return pareto