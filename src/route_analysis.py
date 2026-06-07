from collections import Counter
from src.data_loader import load_route_data

def analyze_routes():

    route_data = load_route_data()

    print("\nDATASET ANALYSIS")
    print("-" * 50)

    print("Total Routes:", len(route_data))

    stop_counts = []

    scores = []

    for route_id, route in route_data.items():

        stop_counts.append(
            len(route["stops"])
        )

        scores.append(
            route["route_score"]
        )

    print(
        "Average Stops:",
        round(sum(stop_counts)/len(stop_counts),2)
    )

    print("Minimum Stops:", min(stop_counts))
    print("Maximum Stops:", max(stop_counts))

    print("\nRoute Score Distribution")

    counter = Counter(scores)

    for score, count in counter.items():
        print(score, ":", count)