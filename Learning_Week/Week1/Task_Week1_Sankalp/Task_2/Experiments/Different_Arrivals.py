import pandas as pd

from Helpers.Generator import generate_jobs
from Helpers.Simulator import simulate
from Helpers.Metrics import calculate_metrics

arrival_ranges = [60, 100, 200]

variation_results = []

for max_arrival in arrival_ranges:

    for seed in range(100):

        jobs = generate_jobs(seed, max_arrival)

        for algorithm in ["FIFO", "EDF"]:

            results = simulate(jobs, algorithm)
            metrics = calculate_metrics(results)

            metrics["Algorithm"] = algorithm
            metrics["Arrival Range"] = f"0-{max_arrival}"

            variation_results.append(metrics)


variation_df = pd.DataFrame(variation_results)

final_comparison = variation_df.groupby(
    ["Arrival Range", "Algorithm"]
)[
    ["Mean Lateness", "Maximum Lateness",
     "Total Tardiness", "Late Jobs"]
].mean()

print("Comparison across arrival-time ranges:")
print(final_comparison)
