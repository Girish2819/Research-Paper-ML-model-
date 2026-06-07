import matplotlib.pyplot as plt
from src.data_loader import load_route_data

def plot_stop_distribution():

    route_data = load_route_data()

    stop_counts = []

    for route in route_data.values():
        stop_counts.append(len(route["stops"]))

    plt.figure(figsize=(10,6))
    plt.hist(stop_counts, bins=30)

    plt.title("Distribution of Stops per Route")
    plt.xlabel("Stops")
    plt.ylabel("Number of Routes")

    plt.savefig("plots/stops_distribution.png")
    plt.close()

    print("Graph saved: plots/stops_distribution.png")


def plot_first_route():

    route_data = load_route_data()

    route_id = list(route_data.keys())[0]

    route = route_data[route_id]

    stops = route["stops"]

    depot_x = []
    depot_y = []

    stop_x = []
    stop_y = []

    for stop_id, stop in stops.items():

        if stop["type"] == "Station":
            depot_x.append(stop["lng"])
            depot_y.append(stop["lat"])

        else:
            stop_x.append(stop["lng"])
            stop_y.append(stop["lat"])

    plt.figure(figsize=(10,8))

    plt.scatter(stop_x, stop_y, s=10)

    plt.scatter(
        depot_x,
        depot_y,
        s=100,
        marker="*"
    )

    plt.title("Amazon Route Visualization")

    plt.xlabel("Longitude")
    plt.ylabel("Latitude")

    plt.savefig("plots/route_visualization.png")

    plt.close()

    print("Graph saved: plots/route_visualization.png")