import json

print("Loading route data...")

with open("data/route_data.json", "r") as f:
    route_data = json.load(f)

# Select first route only
route_id = list(route_data.keys())[0]

small_route = {
    route_id: route_data[route_id]
}

with open("data/small_route.json", "w") as f:
    json.dump(small_route, f)

print("Saved route:", route_id)