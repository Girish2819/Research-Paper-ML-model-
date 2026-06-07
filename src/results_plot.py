import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "results/results.csv"
)

plt.figure(figsize=(12,6))

plt.plot(
    range(len(df)),
    df["ImprovementPercent"]
)

plt.xlabel("Route Index")
plt.ylabel("Improvement (%)")

plt.title(
    "Improvement Achieved by 2-Opt Optimization"
)

plt.grid(True)

plt.savefig(
    "plots/improvement_plot.png"
)

print("Saved plot")