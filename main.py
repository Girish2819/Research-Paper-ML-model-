from src.nsga2_optimizer import run_nsga2

pareto = run_nsga2()

print("\nNSGA-II RESULTS")
print("-" * 50)

print(
    "Pareto Solutions:",
    len(pareto)
)

for i, (_, obj) in enumerate(
    pareto[:10]
):

    print(
        f"Solution {i+1}"
    )

    print(
        "Distance:",
        round(obj[0], 6)
    )

    print(
        "Variance:",
        round(obj[1], 6)
    )

    print()