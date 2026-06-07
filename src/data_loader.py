import json

def load_route_data():
    with open("data/route_data.json", "r") as f:
        return json.load(f)

def load_actual_sequences():
    with open("data/actual_sequences.json", "r") as f:
        return json.load(f)