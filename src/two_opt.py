from src.data_loader import load_route_data
from src.nearest_neighbor import nearest_neighbor_route
from src.metrics import route_distance


def two_opt_swap(route, i, k):
    return (
        route[:i]
        + route[i:k+1][::-1]
        + route[k+1:]
    )


def run_two_opt():

    route_data = load_route_data()

    route_id = list(route_data.keys())[0]

    stops = route_data[route_id]["stops"]

    best_route, nn_distance = nearest_neighbor_route()

    best_distance = route_distance(
        best_route,
        stops
    )

    improved = True

    while improved:

        improved = False

        for i in range(1, len(best_route)-2):

            for k in range(i+1, len(best_route)-1):

                new_route = two_opt_swap(
                    best_route,
                    i,
                    k
                )

                new_distance = route_distance(
                    new_route,
                    stops
                )

                if new_distance < best_distance:

                    best_route = new_route

                    best_distance = new_distance

                    improved = True

    return (
        nn_distance,
        best_distance,
        best_route
    )