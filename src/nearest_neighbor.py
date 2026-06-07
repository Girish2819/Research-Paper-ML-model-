import math
from src.data_loader import load_route_data


def distance(lat1, lon1, lat2, lon2):
    return math.sqrt(
        (lat1 - lat2) ** 2 +
        (lon1 - lon2) ** 2
    )


def nearest_neighbor_route():

    route_data = load_route_data()

    route_id = list(route_data.keys())[0]

    route = route_data[route_id]

    stops = route["stops"]

    depot = None
    customers = []

    for stop_id, stop in stops.items():

        if stop["type"] == "Station":
            depot = (
                stop_id,
                stop["lat"],
                stop["lng"]
            )

        else:
            customers.append(
                (
                    stop_id,
                    stop["lat"],
                    stop["lng"]
                )
            )

    current = depot

    unvisited = customers.copy()

    route_sequence = [depot[0]]

    total_distance = 0

    while unvisited:

        nearest = min(
            unvisited,
            key=lambda x:
            distance(
                current[1],
                current[2],
                x[1],
                x[2]
            )
        )

        total_distance += distance(
            current[1],
            current[2],
            nearest[1],
            nearest[2]
        )

        route_sequence.append(nearest[0])

        current = nearest

        unvisited.remove(nearest)

    total_distance += distance(
        current[1],
        current[2],
        depot[1],
        depot[2]
    )

    route_sequence.append(depot[0])

    return route_sequence, total_distance