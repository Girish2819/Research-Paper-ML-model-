import math

def euclidean_distance(a, b):
    return math.sqrt(
        (a["lat"] - b["lat"])**2 +
        (a["lng"] - b["lng"])**2
    )

def route_distance(route, stops):

    total = 0

    for i in range(len(route)-1):

        total += euclidean_distance(
            stops[route[i]],
            stops[route[i+1]]
        )

    return total