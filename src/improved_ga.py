import random

from src.data_loader import load_route_data
from src.nearest_neighbor import nearest_neighbor_route
from src.metrics import route_distance


def swap_mutation(route):

    route = route.copy()

    i, j = random.sample(
        range(1, len(route)-1),
        2
    )

    route[i], route[j] = route[j], route[i]

    return route


def run_improved_ga():

    route_data = load_route_data()

    route_id = list(route_data.keys())[0]

    stops = route_data[route_id]["stops"]

    nn_route, nn_distance = nearest_neighbor_route()

    best_route = nn_route.copy()

    best_distance = nn_distance

    generations = 1000

    for _ in range(generations):

        candidate = swap_mutation(
            best_route
        )

        candidate_distance = route_distance(
            candidate,
            stops
        )

        if candidate_distance < best_distance:

            best_route = candidate

            best_distance = candidate_distance

    return (
        nn_distance,
        best_distance,
        best_route
    )