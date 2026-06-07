from src.data_loader import load_route_data
from src.metrics import route_distance


def nearest_neighbor_for_route(stops):

    import math

    def distance(lat1, lon1, lat2, lon2):
        return math.sqrt(
            (lat1 - lat2) ** 2 +
            (lon1 - lon2) ** 2
        )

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

    route = [depot[0]]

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

        route.append(nearest[0])

        current = nearest

        unvisited.remove(nearest)

    route.append(depot[0])

    return route


def two_opt(route, stops):

    best_route = route
    best_distance = route_distance(
        route,
        stops
    )

    improved = True

    while improved:

        improved = False

        for i in range(1, len(route)-2):

            for k in range(i+1, len(route)-1):

                candidate = (
                    best_route[:i]
                    + best_route[i:k+1][::-1]
                    + best_route[k+1:]
                )

                candidate_distance = route_distance(
                    candidate,
                    stops
                )

                if candidate_distance < best_distance:

                    best_route = candidate
                    best_distance = candidate_distance
                    improved = True

    return best_distance


def evaluate_routes(num_routes=20):

    route_data = load_route_data()

    route_ids = list(route_data.keys())[:num_routes]

    improvements = []

    for route_id in route_ids:

        stops = route_data[route_id]["stops"]

        nn_route = nearest_neighbor_for_route(
            stops
        )

        nn_distance = route_distance(
            nn_route,
            stops
        )

        opt_distance = two_opt(
            nn_route,
            stops
        )

        improvement = (
            (nn_distance - opt_distance)
            / nn_distance
        ) * 100

        improvements.append(
            improvement
        )

        print(
            route_id,
            f"{improvement:.2f}%"
        )

    avg = sum(improvements) / len(improvements)

    print("\nAverage Improvement:",
          round(avg, 2),
          "%")