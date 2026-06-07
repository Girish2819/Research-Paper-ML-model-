import matplotlib.pyplot as plt
from src.data_loader import load_route_data
from src.nearest_neighbor import nearest_neighbor_route


def plot_optimized_route():

    route_data = load_route_data()

    route_id = list(route_data.keys())[0]

    stops = route_data[route_id]["stops"]

    route_sequence, total_distance = nearest_neighbor_route()

    x = []
    y = []

    for stop_id in route_sequence:

        stop = stops[stop_id]

        x.append(stop["lng"])
        y.append(stop["lat"])

    plt.figure(figsize=(10,8))

    plt.plot(x, y)

    plt.scatter(x, y, s=15)

    plt.title(
        "Nearest Neighbor Optimized Route"
    )

    plt.xlabel("Longitude")
    plt.ylabel("Latitude")

    plt.savefig(
        "plots/optimized_route.png"
    )

    plt.close()

    print(
        "Saved: plots/optimized_route.png"
    )