def compare_algorithms(nn_distance, ga_distance):

    print("\nALGORITHM COMPARISON")
    print("-" * 50)

    print(f"Nearest Neighbor : {nn_distance:.4f}")
    print(f"Genetic Algorithm: {ga_distance:.4f}")

    improvement = (
        (nn_distance - ga_distance)
        / nn_distance
    ) * 100

    print(
        f"Improvement (%): {improvement:.2f}"
    )